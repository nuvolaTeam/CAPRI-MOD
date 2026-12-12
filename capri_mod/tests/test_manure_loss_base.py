"""The manure pool's starting point (KNOWN_ISSUES K189 item 7; environment.manure_loss_base): the baseline takes CAPRI's
2030 reference losses ((GASANI + RUNANI) / MANN; ghgAbatement off there), a scenario the loss cascade at CAPRI's initial
shares, to which the N the options keep adds the cascade's change to the solution (CAPRI's scenario runs report
v_emiLoss.l, reports/calc_nbalance.gms l. 69-71)."""
import csv
from collections import defaultdict
from pathlib import Path

import pytest
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture(scope="module")
def env():
    from capri_mod.data.loaders import load_all_data
    from capri_mod.environmental.environmental_module import EnvironmentalModule
    e = EnvironmentalModule(load_all_data(DATA_DIR))
    yield e
    e.set_scenario_losses(False)


def test_baseline_takes_the_reference_and_a_scenario_the_cascade_at_initial_shares(env):
    from capri_mod.settings import override
    reg = "DE110000"
    env.set_scenario_losses(False)
    ref = dict(env._manure_loss_shares(reg))
    t = env.data["manure_housing_losses"].loc[[reg]]
    assert ref == dict(zip(t["animal"], t["loss_share"].astype(float)))
    ini = env._manure_loss_shares_ini(reg)
    assert {"DCOW", "PIGF", "HENS"} <= set(ini) <= set(ref)
    env.set_scenario_losses(True)
    try:
        sc = env._manure_loss_shares(reg)
        assert sc == {a: ini.get(a, g) for a, g in ref.items()}   # an animal without the cascade's data: the reference's
        assert sc["DCOW"] > ref["DCOW"] + 0.005                    # DE110000: 0.266 against the reference's 0.258
        with override({"environment.manure_loss_base": "reference"}):
            assert env._manure_loss_shares(reg) == ref
    finally:
        env.set_scenario_losses(False)


def test_the_cascade_at_initial_shares_is_capris_ini_run(env):
    """CAPRI's endogenous-technology ini run (the reference policy with the technologies at their initial shares,
    capri_data/validation/n_cascade_capri_gd2030.csv): (GASANI + RUNANI) / MANN of DCOL, SOWS, PIGF, HENS, POUF within
    0.0015 of the cascade at the model's initial shares; the reference's up to 0.024 away (PL220000's pigs)."""
    R = defaultdict(dict)
    with open(DATA_DIR / "validation" / "n_cascade_capri_gd2030.csv") as fh:
        for r in csv.DictReader(fh):
            if r["key"] == "":
                R[r["region"]][(r["col"], r["row"])] = float(r["value"])
    pairs = {"DCOW": "DCOL", "PIGF": "PIGF", "SOWS": "SOWS", "HENS": "HENS", "POUF": "POUF"}
    n = 0
    for reg in ("DE110000", "NL220000", "PL220000"):
        ini = env._manure_loss_shares_ini(reg)
        for a, ca in pairs.items():
            m = R[reg].get((ca, "MANN"))
            if not m or a not in ini:
                continue
            capri = (R[reg].get((ca, "GASANI"), 0.0) + R[reg].get((ca, "RUNANI"), 0.0)) / m
            assert abs(ini[a] - capri) < 0.0015, (reg, a, ini[a], capri)
            n += 1
    assert n >= 12


def test_a_scenarios_manure_pool_starts_from_the_cascade(env):
    """The accounts' manure applied (n_manure_applied, the regional models' pool through the unit balances): excreted
    less MANN x the starting share, the reference's in the baseline, the cascade's at the initial shares in a scenario;
    the unit balances' memo keeps the two apart."""
    reg = "DE110000"
    env.set_scenario_losses(False)
    exc = 10.0 * env._n_excretion(reg, "DCOW")
    b0 = env.compute_nitrogen_balance({"DCOW": 10.0}, {}, reg)
    u0 = env.unit_nitrogen_balance("DCOW", {}, reg)
    assert b0["n_manure_housing_loss"] == pytest.approx(exc * env._manure_loss_shares(reg)["DCOW"], rel=1e-12)
    env.set_scenario_losses(True)
    try:
        b1 = env.compute_nitrogen_balance({"DCOW": 10.0}, {}, reg)
        u1 = env.unit_nitrogen_balance("DCOW", {}, reg)
        g = env._manure_loss_shares_ini(reg)["DCOW"]
        assert b1["n_manure_housing_loss"] == pytest.approx(exc * g, rel=1e-12)
        assert b1["n_manure_applied"] == pytest.approx(b0["n_manure_applied"] - (b1["n_manure_housing_loss"]
                                                                                 - b0["n_manure_housing_loss"]))
        assert u1["n_manure_applied"] < u0["n_manure_applied"]
        assert b1["n_surplus"] == pytest.approx(b0["n_surplus"])            # the gross surplus: excretion in, unchanged
    finally:
        env.set_scenario_losses(False)
    assert env.unit_nitrogen_balance("DCOW", {}, reg) == u0


def test_the_runner_sets_the_starting_point_on_every_environmental_module():
    """CAPRIModel._set_scenario_losses (called by the scenario runner: False for the baseline, True for a scenario after
    its baseline): the accounts' module, the supply module (which passes it to the module it creates, region_loop.py,
    n_balances.py, region_build.py) and the supply's module where it exists."""
    from types import SimpleNamespace
    from capri_mod.model import CAPRIModel
    from capri_mod.settings import override
    calls = []
    mod = lambda tag: SimpleNamespace(set_scenario_losses=lambda on, accounts=False: calls.append((tag, on, accounts)))
    sup = SimpleNamespace(seen=SimpleNamespace(), par=SimpleNamespace(env_for_surplus=mod("supply")))
    m = SimpleNamespace(env_module=mod("accounts"), supply_module=sup)
    with override({"environment.manure_loss_base": "capri"}):
        CAPRIModel._set_scenario_losses(m, True)
        assert calls == [("accounts", True, True), ("supply", True, False)] and sup.seen.scenario_losses is True
        CAPRIModel._set_scenario_losses(m, False)
        assert calls[-2:] == [("accounts", False, True), ("supply", False, False)] and sup.seen.scenario_losses is False
    src = (ROOT / "capri_mod" / "coupling" / "run_scenario.py").read_text()
    assert src.count("self._set_scenario_losses(False)") == 1 and src.count("self._set_scenario_losses(True)") == 1


def test_the_need_factor_is_calibrated_at_the_reference_losses(env):
    """fertilisation.py's kappa (CAPRI's v_cropNutNeedMultFact, calibrated in the base) takes the pool at the reference's
    losses also where a scenario's solve comes first (at_reference): the unit balances inside at_reference are the
    baseline's, and the scenario's flag is back afterwards."""
    reg = "DE110000"
    env.set_scenario_losses(False)
    u0 = env.unit_nitrogen_balance("DCOW", {}, reg)["n_manure_applied"]
    env.set_scenario_losses(True)
    try:
        u1 = env.unit_nitrogen_balance("DCOW", {}, reg)["n_manure_applied"]
        assert u1 < u0
        assert env.at_reference(lambda: env.unit_nitrogen_balance("DCOW", {}, reg)["n_manure_applied"]) == u0
        assert env.seen.scenario_losses is True and env.unit_nitrogen_balance("DCOW", {}, reg)["n_manure_applied"] == u1
    finally:
        env.set_scenario_losses(False)
    src = (ROOT / "capri_mod" / "supply" / "fertilisation.py").read_text()
    assert 'env_.at_reference(_eN) if nut == "N" else man' in src


def test_the_accounts_baseline_takes_capris_reference_gases(env):
    """The accounts' baseline (set_scenario_losses(False, accounts=True)): the manure gases per kg excreted are CAPRI's
    2030 reference's (manure_gas_shares_ref_2030.csv: N2OMAN, NH3MAN, NOXMAN... over MANN; ghgAbatement off there), a
    scenario's the loss cascade, the supply side's module the cascade in both (it prices nothing at the baseline);
    the cascade's base point for a scenario's pool (_manure_loss_shares_ini) is the cascade's in either phase."""
    from capri_mod.settings import override
    reg = "DE210000"
    t = env.data["manure_gas_shares_ref"].loc[[reg]].set_index("animal")
    acts = {"DCOW": 10.0, "PIGF": 100.0}
    ini0 = dict(env._manure_loss_shares_ini(reg))
    env.set_scenario_losses(True, accounts=True)
    casc = env.manure_cascade_shares(reg, acts, None)
    nox_c = env.compute_nox(reg, acts, {"n_mineral_input": 0.0})["nox_manure"]
    env.set_scenario_losses(False, accounts=True)
    try:
        ref = env.manure_cascade_shares(reg, acts, None)
        r = t.loc["DCOW"]
        assert ref["DCOW"][("N2O", "Hous")] + ref["DCOW"][("N2O", "Stor")] == pytest.approx(float(r.n2o_hs), rel=1e-12)
        assert ref["DCOW"][("NH3", "Appl")] == pytest.approx(float(r.nh3_appl), rel=1e-12)
        assert ref["DCOW"][("NOX", "Graz")] == pytest.approx(float(r.nox_graz), rel=1e-12)
        # the housing runoff's N2O: RunHous x EF5 = the reference's N2OLEA / MANN (gases.gms l. 751-752)
        from capri_mod.params import param
        assert ref["DCOW"][("N", "RunHous")] * param("EF5_LEACHING_N2O") == pytest.approx(float(r.n2o_lea), rel=1e-12)
        assert ref["DCOW"] != casc["DCOW"]
        nox_r = env.compute_nox(reg, acts, {"n_mineral_input": 0.0})["nox_manure"]
        exp = sum(env._n_excretion(reg, a) * x * 1000.0 / 1e6 * float(t.loc[a, "nox_hs"]) for a, x in acts.items())
        assert nox_r == pytest.approx(exp, rel=1e-12) and nox_r != pytest.approx(nox_c, rel=1e-6)
        assert env._manure_loss_shares_ini(reg) == ini0                # the cascade's, not the reference's
        with override({"environment.manure_loss_base": "reference"}):
            assert env.manure_cascade_shares(reg, acts, None) == casc
        env.set_scenario_losses(False)                                 # the supply side's module: the cascade
        assert env.manure_cascade_shares(reg, acts, None) == casc
    finally:
        env.set_scenario_losses(False)


def test_the_reference_gas_shares_are_capris_report():
    """manure_gas_shares_ref_2030.csv against CAPRI's 2030 reference: the stages within GASANI, gas_tot + run_tot the
    manure losses table's (GASANI + RUNANI) / MANN (the builder's check), every model region."""
    from capri_mod.csvio import read_csv
    d = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment"
    t = read_csv(d / "manure_gas_shares_ref_2030.csv", keep_default_na=False)
    ml = read_csv(d / "manure_housing_losses_2030.csv", keep_default_na=False)
    j = t.merge(ml, on=["region", "animal"])
    assert len(j) == len(t) == len(ml)
    assert ((j.gas_tot + j.run_tot) - j.loss_share).abs().max() < 1e-12
    st = j[["n2o_hs", "n2o_appl", "n2o_graz", "nh3_hs", "nh3_appl", "nh3_graz", "nox_hs", "nox_appl", "nox_graz"]]
    assert (st.sum(axis=1) <= j.gas_tot + 1e-12).all() and (st >= 0).all().all()
    assert (j.n2o_lea >= 0).all()
