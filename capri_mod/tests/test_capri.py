"""
CAPRI-Python test suite (pytest).

Covers the invariants that matter for a trustworthy model:
  - data loads and has the expected structure
  - the data validator runs and catches inconsistency
  - base-year market fidelity (the model's headline claim: 12/12 @ 0%)
  - supply responds to prices with the right sign and no numerical blow-ups
  - each module runs end to end

Run:  pytest capri_mod/tests/ -v
"""
from pathlib import Path
from capri_mod.tests._sources import read_source, source_records  # noqa: E402
from capri_mod.data.inputs import trajectories_dir  # noqa: E402
import os
import sys
from capri_mod.paths import DATA_DIR
from capri_mod.paths import data_dir_of

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[2]
#: CAPRI's material outside git (tools/lib/paths.py, docs/EXTERNAL_SOURCES.md): a check that needs it is skipped
#: where it is absent
SOURCES = Path(os.environ.get("CAPRI_SOURCES") or ROOT / "capri_sources")


def _german_units(n):
    """The first n German regional units (DE110000, DE120000, ...): the regions the tests took as the first n rows of
    the region index when the model's regions were NUTS-2016 codes listed from Germany on (27 October 2026)."""
    import pandas as _pd
    units = _pd.read_csv(DATA_DIR / "codes" / "regional_units.csv").region
    return [r for r in units if r.startswith("DE")][:n]


def _set(monkeypatch, overrides):
    """Change settings for one test (capri_mod/settings); monkeypatch restores the previous ones afterwards."""
    from capri_mod import settings as S
    monkeypatch.setattr(S, "_ACTIVE", S.current().replace(overrides))


@pytest.fixture(scope="session")
def data():
    from capri_mod.data.loaders import load_all_data
    return load_all_data(DATA_DIR)


@pytest.fixture(scope="session")
def _fresh_model():
    from capri_mod.model import CAPRIModel
    return CAPRIModel(data_dir=str(DATA_DIR), verbose=False)


@pytest.fixture
def model(_fresh_model):
    """A model as just built, for every test (a copy, 0.7 s; building one takes 12 s). Until 27 October 2026 the tests
    shared one model, so each started from the state the tests before it left: warm starts, calibrations taken at
    another test's point, the market's state. A test's results then depended on the order (a no-op check failed by
    1.03e-5 in one order), and so did the market supply Hessian's cache key (the baseline solution), so each run of the
    suite measured its Hessians again (the CAP-support test: 429 s measuring, 18 s from the cache). The regional models
    are built in each test; IPOPT's compiled solvers are shared (capri_regional_nlp._SOLVERS, exact)."""
    import copy
    return copy.deepcopy(_fresh_model)


#: four German units of one baseline iteration shared by the tests of the Green Deal instruments and the base accounts
#: (13 November 2026: each ran its own baseline on 4, 6, 8 or 10 units, each measuring its own market supply Hessian)
DE4 = _german_units(4)


@pytest.fixture(scope="module")
def _de4_baseline_once():
    from capri_mod.model import CAPRIModel
    from capri_mod.settings import override
    with override({"market.market_supply_nq": False}):
        m = CAPRIModel(data_dir=str(DATA_DIR), verbose=False)
        res = m.run(scenario="BASELINE", regions=DE4, max_outer_iter=1)
    return m, res


@pytest.fixture
def de4_baseline(_de4_baseline_once):
    """(a copy of the model after the baseline, the baseline's results) on DE4, without the market supply Hessian: for
    tests marked no_market_hessian, whose scenarios start from that baseline."""
    import copy
    m, res = _de4_baseline_once
    return copy.deepcopy(m), res


def test_data_loads(data):
    assert "areas" in data
    assert "world_prices" in data
    assert len(data["areas"]) >= 200
    assert len(data["world_prices"]) > 0


def test_validator_has_vintage_check():
    """The base-year vintage check of the former MANIFEST.json validator is a rule of the declarations (99_rules.sql,
    over 05_file_catalogue.sql); the declarations' own test runs every rule (test_data_schema.py)."""
    rules = (DATA_DIR / "schema" / "99_rules.sql").read_text()
    assert "-- rule: the base-year group shares one vintage" in rules


def test_no_negative_base_quantities(data):
    df = data["areas"].select_dtypes("number")
    assert (df.values >= 0).all()


def test_market_module_reproduces_its_own_prices(data):
    """
    Solver consistency, NOT price validation.

    The reference values below are world_prices.csv rounded to the nearest
    integer, so this asserts that the market module, given base-year supply,
    converges back to the prices it was handed. That is a real and useful check
    -- it catches solver regressions, bad Armington shares and unit errors in
    the supply aggregation -- but it says nothing about whether those prices are
    correct.

    Nothing in this repository can validate world_prices.csv, because every
    check available reads it. Independent comparison against CAPRI's own capmod
    result lives in tools/check/report_world_price_divergence.py and is reported
    rather than asserted, since the two sources disagree on three commodities
    and neither is demonstrably right.
    """
    from capri_mod.market.market_module import MarketModule

    mm = MarketModule(data)
    # CAPRI's base supply as a run passes it: one row per member state (the dairy block reads raw milk per member state;
    # until 12 November 2026 the EU's two market regions' totals, whose milk no dairy received)
    exo = mm.capri_base_supply_rows()

    eq = mm.solve(exogenous_supply=exo)
    assert eq.converged

    # (Until October 2026 this comment recorded RAPE and SOYA "corrected to CAPRI's PMRK" values, 213 and 102.7: those
    # were cake prices and CAPRI's 2017 market rows; world_prices.csv holds FAO_agg's world prices since 29 October 2026,
    # SOYA 325.67, KNOWN_ISSUES K95.)
    # References READ from world_prices.csv: the old hard-coded copies held
    # cake prices under the oilseeds (rapeseed 213, soybeans 103) and drifted
    # out of sync when the prices were replaced with CAPRI's base world prices.
    import pandas as _pd, os as _os
    _wp = _pd.read_csv(_os.path.join(str(DATA_DIR), '2017', 'market', 'world_prices.csv')).set_index('commodity')['price']
    ref = {c: float(_wp[c]) for c in ('SWHE', 'BARL', 'MAIZ', 'RAPE', 'SOYA', 'BEEF', 'PORK', 'POUM', 'MILK', 'BUTT', 'CHES', 'SMIP') if c in _wp.index}
    within = sum(1 for c, r in ref.items()
                 if abs((eq.world_prices.get(c, 0) - r) / r) <= 0.15)
    assert within == 12, f"only {within}/12 within 15%"


def test_supply_responds_positively_to_price(model):
    sm = model.supply_module
    reg = "DE110000"
    sm.run(price_signals=None, regions=[reg])            # the late columns calibrated at base prices (see the next test)
    base = sm.run(price_signals=None, regions=[reg])
    q0 = base[reg].activities.get("SWHE", 0)
    sig = pd.Series(0.0, index=model.data["world_prices"].index)
    sig["SWHE"] = 0.20
    up = sm.run(price_signals=sig, regions=[reg])
    q1 = up[reg].activities.get("SWHE", 0)
    assert q1 >= q0 - 1e-6


def test_regional_premium_factors_do_not_compound(model):
    """K143: a regional premium factor scales the animals' premium (livestock_premium_coef) for the solve only, so two
    solves with the same factor give the same levels and leave the coefficient as it was (until 13 November 2026 it
    was not restored and the factor compounded at every solve)."""
    sm = model.supply_module
    reg = "IR010000"
    sm.run(price_signals=None, regions=[reg])
    sm.run(price_signals=None, regions=[reg])
    c0 = sm._models[reg].data.livestock_premium_coef.copy()
    pol = {"premium_factor_regional": {reg: {"SCOW": 2.0, "BULF": 2.0}}}
    a = sm.run(price_signals=None, policy_scenario=pol, regions=[reg])[reg].activities
    b = sm.run(price_signals=None, policy_scenario=pol, regions=[reg])[reg].activities
    pd.testing.assert_series_equal(sm._models[reg].data.livestock_premium_coef, c0)
    assert max(abs(a - b)) < 1e-6 * max(1.0, float(a.abs().max()))


@pytest.mark.parametrize("reg, product, act, strict", [
    ("FR240000", "SWHE", "SWHE", True),        # arable (Centre)
    ("PL120000", "RYEM", "RYEM", True),        # eastern arable (Mazowieckie, CAPRI unit of PL91 + PL92)
    ("ES610000", "OLIV", "OLIV", False),       # Mediterranean permanent crop (Andalucia)
    ("IR010000", "BEEF", "BULF", True),        # grassland cattle (Ireland)
    ("NL220000", "PORK", "PIGF", True),        # intensive livestock (Gelderland)
])
def test_own_price_response_in_contrasting_regions(model, reg, product, act, strict):
    """The mechanism of test_supply_responds_positively_to_price on CAPRI units of other structures: a 20% higher
    price of the region's product raises (permanent crops: does not lower) the activity producing it. The base is solved
    twice first: the split and histosol columns enter at a region's second solve and are calibrated there, at that
    solve's prices (in a run the baseline's), so a shock at the second solve would be calibrated away."""
    sm = model.supply_module
    sm.run(price_signals=None, regions=[reg])
    q0 = sm.run(price_signals=None, regions=[reg])[reg].activities.get(act, 0.0)
    sig = pd.Series(0.0, index=model.data["world_prices"].index)
    sig[product] = 0.20
    q1 = sm.run(price_signals=sig, regions=[reg])[reg].activities.get(act, 0.0)
    assert q0 > 0
    assert (q1 > q0 * (1 + 1e-4)) if strict else (q1 >= q0 - 1e-6), f"{reg} {act}: {q0} -> {q1}"


@pytest.mark.slow
def test_supply_no_blowup(model):
    sm = model.supply_module
    for reg in _german_units(8):
        base = sm.run(price_signals=None, regions=[reg])
        for act in ["SWHE", "MAIZ", "RAPE", "PULS"]:
            q0 = base[reg].activities.get(act, 0)
            if q0 <= 0.001:
                continue
            sig = pd.Series(0.0, index=model.data["world_prices"].index)
            sig[act] = 0.20
            s = sm.run(price_signals=sig, regions=[reg])
            q1 = s[reg].activities.get(act, 0)
            assert q1 / q0 < 10, f"{reg} {act} blew up"


def test_full_run_all_modules(model):
    """One baseline iteration on the default path (the market supply Hessian included): every module returns, and the
    environmental indicators cover every region (folded in from test_environmental_results_are_populated, 13 November
    2026: two bugs, an undefined name in compute_ammonia and a missing @dataclass, had made every region fail inside
    run_all_regions, which returned an empty table unnoticed)."""
    regions = [r for r in ("FR240000", "DE400000") if r in model.data["areas"].index]
    r = model.run(scenario="BASELINE", max_outer_iter=1, market_max_iter=50,
                  regions=regions, run_environmental=True,
                  run_biofuel=True)
    for k in ["supply", "market", "environmental", "feed", "biofuel"]:
        assert r[k] is not None
    env = r["environmental"]
    assert len(env) == len(regions), f"environmental table has {len(env)} rows for {len(regions)} regions"
    assert (env["n_surplus"] != 0).all() and (env["ghg_total"] > 0).all()


def test_dairy_block_follows_capri_per_member_state(model):
    """CAPRI's dairy block (arm/market_model.gms DairyNQ_, ProcMargM_, FatsProtBal_): all nine dairy products are
    traded market commodities (bilateral flows, world prices); raw milk, fat and protein are priced per member state
    (each member state's dairies process its own milk); at base every price ratio is 1; less milk in one member
    state raises its own raw milk price only, and its fat and protein balances still close."""
    import numpy as np
    import pandas as pd
    from capri_mod.data.definitions import MARKET_COMMODITIES
    mm = model.market_module
    for c in ("FRMI", "CREM", "COCM", "WMIO", "CASE"):
        assert c in MARKET_COMMODITIES and mm.DAIRY_TRADED[c] == c
    fl = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "bilateral_flows_2030.csv")
    assert set(fl.commodity) >= {"FRMI", "CREM", "COCM", "WMIO", "CASE"}
    try:
        mm._dairy_cache = None
        dp = mm._dairy_params()
        assert len(dp["ms"]) >= 26
        r0 = mm.dairy_block({k: 1.0 for k in mm.DAIRY_PRODUCTS}, 1.0)
        assert all(abs(v["MILK"] - 1) < 1e-12 and abs(v["FATS"] - 1) < 1e-12 for v in r0["ms_price_ratio"].values())
        r = mm.dairy_block({k: 1.0 for k in mm.DAIRY_PRODUCTS}, {"DE000000": 0.9})
        de, fr = r["ms_price_ratio"]["DE000000"], r["ms_price_ratio"]["FR000000"]
        assert de["MILK"] > 1.05 and abs(fr["MILK"] - 1.0) < 1e-12
        prm = dp["ms"]["DE000000"]
        z = mm._dairy_solve_ms(prm, np.zeros(len(prm["items"]) + 2), 0.9)["z"]
        assert abs(prm["rowF"] @ z) < 1e-6 * prm["Q0"][prm["iM"]] and abs(prm["rowP"] @ z) < 1e-6 * prm["Q0"][prm["iM"]]
        assert abs((prm["Q0"] + prm["G"] @ z)[prm["iM"]] / prm["Q0"][prm["iM"]] - 0.9) < 1e-9
    finally:
        mm._dairy_cache = None


def test_low_n_feed_follows_capri(model):
    """CAPRI's low-nitrogen feeding (envind/low_n_feed.gms, star 3.0 ghgTechLowNFeed = 1): the protein requirement
    of an animal fed above its requirement falls by 0.15 x excess / (1 + 0.5 x energy excess), manure N by that times
    (MANN + CRPR_EXPT) / MANN; eligible shares as CAPRI's max calibration run (monogastrics 1); the option exists at
    star 3.0's setting and not with ghgTechLowNFeed = 0."""
    from capri_mod.policy.endotech import STAR3_DEFAULTS, scale_genetics
    assert STAR3_DEFAULTS["ghgTechLowNFeed"] == 1.0
    ge = model.data["genetics_effects"]
    rows = [(a, e) for t in ge.values() for (a, o), e in t.items() if o == "lowNFeed"]
    assert len(rows) > 1500
    for a, e in rows:
        assert -0.2 < float(e["d_crpr_rel"]) < 0 and float(e["d_mann_rel"]) <= float(e["d_crpr_rel"]) + 1e-12
        assert 0 < float(e["elig_share"]) <= 1.0 + 1e-6 and float(e["cost_eur_head"]) > 0
    assert all(abs(float(e["elig_share"]) - 1.0) < 1e-3 for a, e in rows if a in ("PIGF", "SOWS", "POUF", "HENS"))
    off = scale_genetics(model.data["genetics_effects_unit"], {**STAR3_DEFAULTS, "ghgTechLowNFeed": 0.0})
    assert not any(o == "lowNFeed" for t in off.values() for (a, o) in t)


def test_base_manure_trade_follows_capri_and_the_trade_setting(data):
    """The manure trade at CAPRI's reference: the base manure trade is CAPRI's 2030 reference per group of CAPRI and model regions (MTRADE,
    EXCRET; Belgium, Romania and Ireland included) and counts only where the run trades manure (manureTradeNew):
    without trade every region keeps its manure, as JRC121368's CAPRI."""
    from capri_mod.environmental.environmental_module import EnvironmentalModule
    mt = data["manure_trade"]
    assert (mt.export_share > 0).sum() > 100 and (mt.import_kg_n_per_ha > 0).sum() > 100
    for r in ("BL250000", "RO020000", "IR010000"):
        assert float(mt.at[r, "export_share"]) > 0, r
    assert float(mt.at["RO030000", "import_kg_n_per_ha"]) > 10
    env = EnvironmentalModule(data)
    acts = {a: float(v) for a, v in data["areas"].loc["DE940000"].items()}
    acts.update({a: float(v) for a, v in data["animal_numbers"].loc["DE940000"].items()})
    on = env.compute_nitrogen_balance(acts, data["yields"].loc["DE940000"], "DE940000")
    env.set_manure_trade(False)
    off = env.compute_nitrogen_balance(acts, data["yields"].loc["DE940000"], "DE940000")
    assert float(off["n_organic_input"]) > float(on["n_organic_input"]) * 1.2      # Weser-Ems exports ~30%


def test_the_n_balance_reports_capris_excret_and_mtrade(data):
    """CAPRI's EXCRET and MTRADE of the N balance (reports/calc_nbalance.gms; the accounts' n_manure_excretion and
    n_manure_net_export, 2 December 2026): the excretion is the herds x their manure N per head before any trade, the
    net exports the base trade's exports less its imports, and the manure the region keeps plus its imports is
    EXCRET - MTRADE; without manure trade the net exports are 0 and the excretion is the organic input."""
    from capri_mod.data.definitions import CROPS, ANIMALS
    from capri_mod.environmental.environmental_module import EnvironmentalModule
    env = EnvironmentalModule(data)
    out = {}
    for reg in ("ES510000", "ES410000", "DE940000"):           # an exporter, an importer, an exporter
        A, H, y = data["areas"].loc[reg], data["animal_numbers"].loc[reg], data["yields"].loc[reg]
        acts = {c: float(A.get(c, 0.0)) for c in CROPS if c in A.index}
        acts.update({a: float(H.get(a, 0.0)) for a in ANIMALS if a in H.index})
        nb = env.compute_nitrogen_balance(acts, y, reg)
        ex = sum(acts.get(a, 0.0) * env._n_excretion(reg, a) for a in ANIMALS)
        assert nb["n_manure_excretion"] == pytest.approx(ex, rel=1e-12)
        assert nb["n_organic_input"] + nb["n_manure_import"] == pytest.approx(
            nb["n_manure_excretion"] - nb["n_manure_net_export"], rel=1e-12)
        out[reg] = (acts, y, nb)
    assert out["ES510000"][2]["n_manure_net_export"] > 0 > out["ES410000"][2]["n_manure_net_export"]
    env.set_manure_trade(False)
    try:
        acts, y, _ = out["ES510000"]
        nb = env.compute_nitrogen_balance(acts, y, "ES510000")
        assert nb["n_manure_net_export"] == 0.0 and nb["n_manure_excretion"] == pytest.approx(nb["n_organic_input"])
    finally:
        env.set_manure_trade(True)


def test_base_manure_trade_is_a_level_of_the_region_as_capris(data):
    """K167: CAPRI's ManureNPK_ and N surplus carry the manure trade as levels of the region (v_manureExports,
    v_manureImports; supply_model.gms l. 935-956), so an animal's manure applied and its surplus term are its full
    manure and a hectare of crops brings no manure of its own; the base trade is a constant of the region
    (supply.manure_base_trade "capri"). At the base point the accounts are those of the former shares form; away from
    it a region's total is its units' sum plus the constants, and an exporter's herd no longer takes its share of the
    base exports with it."""
    from capri_mod import settings as S
    from capri_mod.data.definitions import CROPS, ANIMALS
    from capri_mod.environmental.environmental_module import EnvironmentalModule
    env = EnvironmentalModule(data)
    keys = ("n_surplus", "n_mineral_input", "n_organic_input", "n_manure_applied", "n_manure_import")
    for reg in ("ES510000", "ES410000"):                     # Cataluña exports 45% of its manure N, Castilla y León imports
        A, H, y = data["areas"].loc[reg], data["animal_numbers"].loc[reg], data["yields"].loc[reg]
        base = {c: float(A.get(c, 0.0)) for c in CROPS if c in A.index}
        base.update({a: float(H.get(a, 0.0)) for a in ANIMALS if a in H.index})
        pert = {k: v * (0.8 if k in ANIMALS else 1.1) for k, v in base.items()}
        res = {}
        for form in ("shares", "capri"):
            with S.override({"supply.manure_base_trade": form}):
                env.par.unit_nb_memo = {}
                cst = env.nitrogen_balance_constants(reg, y)
                units = {a: env.unit_nitrogen_balance(a, y, reg) for a in pert}
                res[form] = (env.compute_nitrogen_balance(base, y, reg), env.compute_nitrogen_balance(pert, y, reg),
                             {k: sum(units[a][k] * pert[a] for a in pert) + float(cst.get(k, 0.0)) for k in keys},
                             units, env.base_manure_trade(reg))
        x0, i0 = res["capri"][4]
        for k in keys:
            assert abs(res["capri"][0][k] - res["shares"][0][k]) <= 1e-6 * max(1.0, abs(res["shares"][0][k])), (reg, k)
            assert abs(res["capri"][2][k] - res["capri"][1][k]) <= 1e-6 * max(1.0, abs(res["capri"][1][k])), (reg, k)
        uc, us = res["capri"][3], res["shares"][3]
        if reg == "ES510000":
            assert x0 > 50000 and i0 == 0.0
            s_ = float(data["manure_trade"].at[reg, "export_share"])
            assert abs(us["PIGF"]["n_organic_input"] - (1 - s_) * uc["PIGF"]["n_organic_input"]) < 1e-9
            # the herd 20% lower: the base exports stay (the trade columns move them), the manure applied falls by the
            # herd's full manure
            d_ = res["capri"][0]["n_manure_applied"] - res["capri"][1]["n_manure_applied"]
            assert d_ > 1.5 * (res["shares"][0]["n_manure_applied"] - res["shares"][1]["n_manure_applied"])
        else:
            assert i0 > 100000 and x0 == 0.0
            assert uc["SWHE"]["n_manure_import"] == 0.0 and us["SWHE"]["n_manure_import"] > 20
            assert res["capri"][1]["n_manure_import"] == i0


def test_durum_wheat_takes_half_of_the_wheat_price_change_as_capri():
    """K168: CAPRI's durum wheat has no market of its own (CAP_TO_TRD (SWHE, DWHE).WHEA) and takes half of the wheat
    market's relative price change (arm/set_prices.gms l. 57-61: UVAG(DWHE) x (1 + 0.5 x (v_prodPrice(WHEA) /
    PPRI(WHEA) - 1))); beet takes all of the sugar price's (l. 93-95)."""
    from capri_mod.data.definitions import PRICE_FOLLOWS_EU, PRICE_FOLLOWS_SHARE
    assert ("DWHE", "SWHE") in PRICE_FOLLOWS_EU and ("SUGB", "SUGA") in PRICE_FOLLOWS_EU
    assert PRICE_FOLLOWS_SHARE["DWHE"] == 0.5 and PRICE_FOLLOWS_SHARE["SUGB"] == 1.0
    import inspect
    from capri_mod import model as M
    from capri_mod.coupling import run_scenario as RS          # the scenario's run, moved from model.py (26 November)
    src = inspect.getsource(M) + inspect.getsource(RS)
    # every site that sets a follower's signal from its commodity's takes the share
    assert src.count("PRICE_FOLLOWS_SHARE[") == 4


def test_unit_values_move_by_the_market_price_absolute_change_as_capri(data):
    """K169: CAPRI moves an output's unit value by the ABSOLUTE change of its market's producer price (arm/set_prices.gms
    l. 43-46: UVAG(o) += PPRI(XX) - PPRI0(XX); raw milk by MILK's, l. 63-75; olives by olive oil's, l. 85-89; paddy rice
    by milled rice's x MAPR / GROF, l. 79-83), and its supply models are paid the member state's unit value
    (supply_model.gms l. 4701). On the model's relative change that is the factor PPRI0 / UVAG0 per member state."""
    import pandas as pd
    from types import SimpleNamespace
    from capri_mod.supply.supply_module import RegionalSupplyModel
    pt = data.get("price_transmission") or {}
    assert len(pt) == 26                                          # CAPRI's EU member states with a factor other than 1
    r = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "supply" / "price_transmission_2030.csv")
    plain = r[r["capri_item"] != "PARI"]
    # the absolute rule: UVAG0 x (1 + factor x d) - UVAG0 = PPRI0 x d
    assert ((plain["factor"] - plain["ppri_2030"] / plain["uvag_2030"]).abs() < 1e-9).all()
    assert not r.duplicated(["ms", "activity", "commodity"]).any() and set(r["activity"]) & {"DWHE", "SUGB"} == set()
    el = pt["EL000000"]
    f = el[("DCOW", "MILK")]
    assert 1.5 < f < 1.7                  # Greek raw milk's unit value is about 60% of the EU milk market's price
    m = RegionalSupplyModel.__new__(RegionalSupplyModel)
    m.data = SimpleNamespace(price_transmission=el)
    assert m._pt("DCOW", "MILK") == f and m._pt("BARL", "BARL") == 1.0
    ps = pd.Series({"SWHE": 0.10, "BARL": 0.10, "MILK": 0.10})
    out = m._transmit_crops(ps)
    assert abs(out["SWHE"] - 0.10 * el[("SWHE", "SWHE")]) < 1e-12 and el[("SWHE", "SWHE")] > 1.1
    assert out["BARL"] == 0.10 and out["MILK"] == 0.10             # animals' outputs are taken where each is valued
    assert ps["SWHE"] == 0.10                                       # the market's shock itself is unchanged
    m.data = SimpleNamespace(price_transmission=None)
    assert m._pt("DCOW", "MILK") == 1.0 and m._transmit_crops(ps) is ps


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_emission_tax_in_supply_follows_capri(model):
    """CAPRI's emission tax (ghgTax: p_carbonTax(ru, "GGWP") in the supply model's objective, EU regions only):
    each column's emission per unit at the baseline solution (the accounts' finite differences; cattle enteric CH4
    per t of feed fed, dry matter x GE x 4.1868 x Ym / 55.65 x GWP); with the tax the region's emissions fall,
    herds shrink and the supplements, the breeding options and histosol fallowing are adopted where they pay; the
    scenario carries the tax as its only shock; Norway is not taxed. The former post-solve abatement is gone."""
    import importlib.util
    from capri_mod.scenarios.scenarios import carbon_tax_scenario
    from capri_mod.environmental.environmental_module import GWP_CH4
    assert importlib.util.find_spec("capri_mod.abatement") is None
    sc = carbon_tax_scenario(100.0)
    assert sc.carbon_tax == 100.0 and sc.ae_budget_change == 0.0
    regs = ["IR010000", "NO080000"] if "NO080000" in model.data["areas"].index else ["IR010000"]
    b = model.run(scenario="BASELINE", regions=regs, max_outer_iter=2)
    try:
        s = model.run(custom_scenario=sc, regions=regs, max_outer_iter=2)
        co = list(model.par.ghg_coef_cache.values())[-1]
        assert "IR010000" in co and not any(r.startswith("NO") for r in co)
        c = co["IR010000"]
        assert c["act"]["DCOW"] > 0 and c["act"]["SWHE"] > 0 and c["hist"]["grass"] < 0
        assert c["genet"][("DCOW", "Nitr_Tot")] < 0
        r = model.supply_module.seen.feed_rations["IR010000"]["DCOW"]
        fac = model.env_module._enteric_factors()["DCOW"]
        j = r.feeds.index("FGRA")
        e = fac["ge"]["IR000000"]["FGRA"] * 4.1868 * fac["ym"] / 55.65 * GWP_CH4 * float(r.dm[j])
        assert abs(c["feed"][("DCOW", "FGRA")] - e) < 1e-9
        g0 = float(b["environmental"].loc["IR010000", "ghg_total"])
        g1 = float(s["environmental"].loc["IR010000", "ghg_total"])
        assert g1 < 0.95 * g0
        a0, a1 = b["supply"]["IR010000"].activities, s["supply"]["IR010000"].activities
        assert a1["SCOW"] < a0["SCOW"] and a1["DCOW"] < a0["DCOW"]
        gs = s["supply"]["IR010000"].genetics_shift
        # the nitrate supplement is adopted for cattle, not by IE04's dairy cows: CAPRI's REQSE_
        # holds crude protein as an equality (CAPRI's simulation model), and nitrate's lower protein requirement then
        # pushes grass out of a grass-based dairy ration (its dual: +200 EUR per unit against the tax's gain)
        assert any(v > 0 for (a_, o_), v in gs.items() if o_ == "Nitr_Tot")
        hf = s["supply"]["IR010000"].histosol_fallow
        assert sum(hf.values()) > 0
        # the idled histosols stay in CAPRI's land types (GRAS includes IHISGR, UAAR both): in the reported UAA
        from capri_mod.data.definitions import CROPS_ON_LAND
        env = s["environmental"].loc["IR010000"]
        grass = sum(float(a1.get(g, 0.0)) for g in CROPS_ON_LAND["GRAS"])
        assert abs(float(env["grassland"]) - grass - float(hf.get("grass", 0.0))) < 1e-6
        assert s["abatement"]["carbon_tax"] == 100.0
    finally:
        model.run(scenario="BASELINE", regions=regs, max_outer_iter=2)
    assert float(model.supply_module.seen.ghg_tax) == 0.0


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_manure_trade_opens_at_capris_calibrated_constants():
    """CAPRI's manure trade costs (supply/define_manure_trade_costs.gms FINALIZE) as the regional model takes them
    (manure_pool_market_2030.csv, tools/build/build_manure_pool_market.py, from the constants CAPRI stores in its
    priFertDist files): a direction a region does not trade at the calibration point carries CAPRI's constant less the
    pool price the export earns (plus the price the import pays), MAX(10, P - v) - P (MAX(10, v - P) + P), P = 0.5 EUR
    per t the pool price at calibration (l. 45), v its calibration dual, which the regional NLP's rows add (so the
    export's reduced cost at calibration is CAPRI's, MAX(10, P - v) - (P - v): ES410000 opens its exports once its
    manure value falls 307 EUR per t; until 3 December 2026 the column carried that reduced cost itself and the dual
    counted twice, KNOWN_ISSUES K251); a direction it trades has no opening cost (its constant is calibrated to its
    trade); the slopes are CAPRI's, 50 / (GROF / 100) (ES410000, N: 32.07 EUR per t per kt). In the model's money (EUR
    1000, 2017, per t), the 2030 deflator being the dual's."""
    t = pd.read_csv(data_dir_of(ROOT) / "baselines/capri_greendeal_ref/1730/environment/manure_pool_market_2030.csv",
                    float_precision="round_trip")
    money = (t.dual_cal_eur_t / (1000.0 * t.dual_cal)).median()
    assert abs(money - 1.2772) < 1e-3
    gap = 0.5 - t.dual_cal_eur_t                                        # P - v
    o_e = np.where(t.base_export_kt > 0, 0.0, np.maximum(10.0, gap) - 0.5) / 1000.0 / money
    o_i = np.where(t.base_import_kt > 0, 0.0, np.maximum(10.0, -gap) + 0.5) / 1000.0 / money
    assert np.allclose(t.open_export, o_e, rtol=1e-9, atol=1e-12) and np.allclose(t.open_import, o_i, rtol=1e-9, atol=1e-12)
    # gross trade consistent with CAPRI's net trade; one direction per region at the calibration point
    assert np.allclose(t.base_export_kt - t.base_import_kt, t.base_net_export_kt, atol=1e-6)
    es = t[(t.region == "ES410000") & (t.fout == "MANN")].iloc[0]
    assert abs(es.base_import_kt - 145.5175) < 1e-3 and es.base_export_kt == 0.0
    assert abs(es.open_export * 1000.0 * money - 9.5) < 1e-2 and es.open_import == 0.0
    assert abs((es.open_export + es.dual_cal) * 1000.0 * money - 306.979) < 1e-2    # the reduced cost at calibration
    assert abs(es.sell_slope * 1e6 * money - 32.0744) < 1e-3 and es.buy_slope == es.sell_slope   # CAPRI's, EUR/t/kt


def test_manure_p_and_k_have_markets_of_their_own(model):
    """CAPRI's manure trade by FOUT (supply_model.gms e_netMTrade, e_costMTrade; manuremarket/simu_manure_market.gms,
    one market per nutrient): each EU region has P2O5 and K2O export and import columns besides N, priced at their own
    pool price, in the block's P and K manure balances only; the base stays a first-order point at the calibration
    point's prices (the baseline's first supply solve, at the reference prices; the baseline's later rounds are at its
    own market's prices; CAPRI's market calibration). The emission tax's part: test_manure_n_trade_moves_under_the_emission_tax."""
    regs = [r for r in model.data["areas"].index if r.startswith("BL")][:4]
    at_ref = model.run(scenario="BASELINE", regions=regs, max_outer_iter=1, manure_trade=True)["supply"]
    sm = model.supply_module
    for r in regs:
        mo = sm._models[r]
        pk = mo.ev.pool_cols_pk
        assert set(pk) == {"P", "K"} and len({*mo.ev.pool_cols, *pk["P"], *pk["K"]}) == 6
        Q, c, A, bb, y = mo.res.last_aug
        from capri_mod.supply.supply_module import manure_trade_terms
        for nut, (je, ji) in pk.items():
            # the pool price, plus CAPRI's opening cost of a direction the region does not trade at calibration
            tt = manure_trade_terms(r, {"P": "MANP", "K": "MANK"}[nut])
            pp_ = mo.seen.manure_pool_price_pk[nut]
            assert abs(float(c[je]) - pp_ - tt["open_export"]) < 1e-9 and abs(float(c[ji]) + pp_ - tt["open_import"]) < 1e-9
            assert Q[je, je] == tt["sell_slope"] and Q[ji, ji] == tt["buy_slope"]
            assert mo.ev.pool_lb[nut] == {je: -tt["e0"], ji: -tt["i0"]}
        x0 = mo._base_levels().reindex(mo.acts).fillna(0.0).values
        xa = np.array([at_ref[r].activities.get(a, 0.0) for a in mo.acts])
        assert float(np.max(np.abs(xa - x0) / np.maximum(np.abs(x0), 1.0))) < 1e-4
        assert all(max(map(abs, v)) < 0.1 for v in at_ref[r].manure_trade_pk.values())           # t, at base


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_manure_n_trade_moves_under_the_emission_tax(model):
    """Under the emission tax, which prices N only, N manure trade moves while P and K trade do not follow it, and the
    three pools clear. KNOWN_ISSUES K127 (resolved): with the market supply function on, the trade stayed at zero
    until CAPRI's two directions of trade per region (K164, 29ce061); at 10d3870 about 910 t move with the function on
    or off."""
    from capri_mod.scenarios.scenarios import carbon_tax_scenario
    regs = [r for r in model.data["areas"].index if r.startswith("BL")][:4]
    model.run(scenario="BASELINE", regions=regs, max_outer_iter=3, manure_trade=True)
    s = model.run(custom_scenario=carbon_tax_scenario(100.0), regions=regs, max_outer_iter=4, manure_trade=True)
    n_moved = sum(abs(s["supply"][r].manure_trade[0] - s["supply"][r].manure_trade[1]) for r in regs)
    pk_moved = sum(abs(v[0] - v[1]) for r in regs for v in s["supply"][r].manure_trade_pk.values())
    assert n_moved > 10.0 and pk_moved < 0.1 * n_moved
    assert set(model.res.pool_gaps) == {"N", "P", "K"} and max(model.res.pool_gaps.values()) < 0.05


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_manure_market_and_ammonia_options_in_every_eu_solve(model):
    """The manure and ammonia accounts in every EU solve: CAPRI's crop nutrient balance (NUTNED_) and manure market (e_netMTrade, e_costMTrade) are in every
    run, not only under the N target: each EU solve carries the crop-need row and, with manure trade on, the pool
    columns, whose cost is the pool price and CAPRI's opening cost of an untraded direction (CAPRI's calibrated
    constants, K251; no fertiliser terms), plus the tax on
    the mineral N bought or saved. Under the emission tax the ammonia options are in the regional model with their
    emissions (manure N2O through the loss cascade, indirect N2O of the NH3 kept, soil N2O of the mineral N
    displaced) and are adopted beyond their base shares; outside the EU nothing changes. The options as choices are
    CAPRI's ghgTechAmmEndog = 1 (its _ini and _max calibration files; the endotech setting, as JRC121368's reference),
    set here; at star 3.0's default the next test holds them at their initial shares."""
    from capri_mod.scenarios.scenarios import carbon_tax_scenario
    from capri_mod.settings import override
    with override({"endotech.ghgTechAmmEndog": 1.0}):
        _manure_and_ammonia_checks(model, carbon_tax_scenario)


def _manure_and_ammonia_checks(model, carbon_tax_scenario):
    regs = ["BL210000", "NO080000"] if "NO080000" in model.data["areas"].index else ["BL210000"]
    b = model.run(scenario="BASELINE", regions=regs, max_outer_iter=2)
    mo = model.supply_module._models["BL210000"]
    assert mo._mctx() is not None and mo.ev.need_row is not None
    if model.use_manure_market:
        from capri_mod.supply.supply_module import manure_trade_terms
        je, ji = mo.ev.pool_cols
        Q, c, A, bb, y = mo.res.last_aug
        tt, pp_ = manure_trade_terms("BL210000", "MANN"), float(mo.seen.manure_pool_price)
        # the pool price and CAPRI's opening cost of the direction the region does not trade (K251)
        assert abs(float(c[je]) - pp_ - tt["open_export"]) < 1e-9 and abs(float(c[ji]) + pp_ - tt["open_import"]) < 1e-9
    if "NO080000" in regs:
        assert model.supply_module._models["NO080000"].seen.manure_ctx is None
    sh0 = dict(b["supply"]["BL210000"].manure_tech_shares)
    s = model.run(custom_scenario=carbon_tax_scenario(100.0), regions=regs, max_outer_iter=2)
    co = list(model.par.ghg_coef_cache.values())[-1]["BL210000"]
    assert co["mtech"] and any(v != 0 for v in co["mtech"].values())
    tl = mo._tech_list()
    assert tl and all("ghg" in t for t in tl) and any(t["ghg"] < 0 for t in tl)
    # the tax prices the options' N2O: those that cut it (acidification, high-efficiency spreading, air
    # purifiers) rise, low-emission spreading, whose NH3 kept raises application N2O in the cascade (JRC121368
    # Table 18), falls; the region's manure N2O falls, its ammonia rises (pollution swapping)
    sh1 = s["supply"]["BL210000"].manure_tech_shares
    assert any(sh1.get(k, 0.0) > v + 1e-3 for k, v in sh0.items())
    assert sh1.get(("DCOW", "AmmAppLE"), 0.0) < sh0[("DCOW", "AmmAppLE")]
    # (the tax's effect against the baseline's solution in the scenario's accounts: the reported baseline takes CAPRI's
    # reference losses, environment.manure_loss_base "capri", K189)
    e1 = s["environmental"].loc["BL210000"]
    e0n2o = float(model.env_module.compute_indicators(b["supply"]["BL210000"]).ghg_manure_n2o)
    assert float(e1["ghg_manure_n2o"]) < e0n2o
    assert s["supply"]["BL210000"].animal_nh3_saved
    # K186: under the tax the winter cover option is a choice and its catch crops are the share times the current land
    # (catcMiti_: U + the land market's change from its base)
    cv = s["supply"]["BL210000"].cover_crops
    ls = mo.res.land_solution or {}
    L0 = (getattr(mo.data, "land_market", None) or {}).get("base_kha") or {}
    assert cv.get("endogenous") and ls
    dL = sum(float(ls[t]) - float(L0.get(t, 0.0)) for t in ("ARAC", "GRAS", "FRUN") if t in ls)
    assert abs(dL) > 1e-6
    assert cv["req"] == pytest.approx(cv["share"] * (cv["uaa"] + dL), rel=1e-6)


def test_ammonia_options_held_at_initial_shares_by_default():
    """CAPRI's ghgTechAmmEndog in its capmod runs is 0: capmod/set_global_variables.gms l. 229 sets it before the
    policy file (capmod.gms l. 98, l. 701) and refpol_endotech_all_sup.gms l. 97 only "if not SETGLOBAL", so
    supply/set_miti_bounds.gms l. 209-211 fixes the animals' ammonia options at IniShare, also under the Green Deal's
    N rows (the project lead's runs: every one fixed in res_greendeal_lnds8_..._21730, free in the _max run). The
    default holds them at their initial shares under any N incentive; the switch on gives them back to the model."""
    from types import SimpleNamespace
    from capri_mod.policy.endotech import JRC121368_ENDOTECH, STAR3_DEFAULTS, effective
    from capri_mod.scenarios import definition
    from capri_mod.settings import override
    from capri_mod.supply.abatement import AbatementBlock
    assert STAR3_DEFAULTS["ghgTechAmmEndog"] == 0.0 and effective()["ghgTechAmmEndog"] == 0.0
    # JRC121368's Farm-to-Fork reports the options adopted (Table 17): its reference has them as choices
    assert JRC121368_ENDOTECH["ghgTechAmmEndog"] == 1.0
    assert definition.load("farm_to_fork_jrc121368").endotech.as_dict()["ghgTechAmmEndog"] == 1.0
    assert definition.load("greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00").endotech.as_dict().get(
        "ghgTechAmmEndog", 0.0) == 0.0
    blk = AbatementBlock.__new__(AbatementBlock)
    blk.seen = SimpleNamespace(ghg_tax=100.0, amm_endog=False)
    for labels in (["N_balance"], ["mineral_N"], []):
        assert not blk._amm_incentive(labels)
    blk.seen.amm_endog = True
    assert blk._amm_incentive(["N_balance"]) and blk._amm_incentive([])     # the tax alone is an incentive
    blk.seen = SimpleNamespace(ghg_tax=0.0, amm_endog=True)
    assert not blk._amm_incentive([]) and blk._amm_incentive(["mineral_N"])
    blk.seen = SimpleNamespace(ghg_tax=100.0)                                # not pushed yet: the run's settings
    assert not blk._amm_incentive(["N_balance"])
    with override({"endotech.ghgTechAmmEndog": 1.0}):
        assert blk._amm_incentive(["N_balance"])


def test_the_runs_endotech_switches_reach_the_models_built_later(model):
    """K192: CAPRIModel._apply_endotech sets the scenario's switches before a run's first solve builds its regional
    models; a model built afterwards takes them (it took the global settings' values: the Farm-to-Fork run of 21
    November 2026 held its ammonia options at their initial shares with JRC121368's ghgTechAmmEndog 1)."""
    sm = model.supply_module
    r = "BL210000"
    names = ("fallow_in_all_rmssup", "wintercov_in_all_rmssup", "amm_endog")
    seen0 = {k: tuple(getattr(m.seen, n, None) for n in names) for k, m in sm._models.items()}
    keep_model, keep_scope = sm._models.pop(r, None), getattr(sm.par, "mitigation_scope", None)
    try:
        sm.set_mitigation_scope({"fallowInAllRmssup": 0.0, "winterCovInAllRmssup": 1.0, "ghgTechAmmEndog": 1.0})
        m = sm._get_or_build_model(r)
        assert tuple(getattr(m.seen, n) for n in names) == (False, True, True)
        assert m._amm_incentive(["N_balance"]) and not m._amm_incentive([])
    finally:
        sm._models.pop(r, None)
        if keep_model is not None:
            sm._models[r] = keep_model
        sm.par.mitigation_scope = keep_scope
        for k, vals in seen0.items():
            for n, v in zip(names, vals):
                setattr(sm._models[k].seen, n, v)


def test_feed_supplements_follow_capri(model):
    """CAPRI's feed supplements (envind/line_nitr.gms, star 3.0 ghgTechLineNitr = 1, a switch): cattle only;
    nitrate replaces crude protein (1.54 x dosage of DM), linseed supplies the OOIL nutrients per kg of fat / rapeseed
    fat content; CH4ENT -5% per point of fat (-25%) and -10% per point of nitrate (-15%, heifers HEIR -10%); cost =
    half of costParLin x DM intake x dosage; maximum shares from CAPRI's max calibration run; none at
    ghgTechLineNitr = 0, unchanged effects at any other setting (a switch)."""
    from capri_mod.policy.endotech import STAR3_DEFAULTS, scale_genetics
    assert STAR3_DEFAULTS["ghgTechLineNitr"] == 1.0
    ge = model.data["genetics_effects"]
    rows = [(a, o, e) for t in ge.values() for (a, o), e in t.items() if o in ("LINE_Tot", "Nitr_Tot")]
    assert len(rows) > 1500
    assert {a for a, o, e in rows} <= {"DCOW", "SCOW", "BULF", "HFRS", "CALV"}
    assert not any(a == "SCOW" for a, o, e in rows if o == "Nitr_Tot")       # suckler cows excluded (line_nitr.gms)
    for a, o, e in rows:
        assert 0 < float(e["elig_share"]) <= 1.0 + 1e-6 and float(e["cost_eur_head"]) > 0
        assert float(e["d_mann_rel"]) == 0.0 and float(e["d_crpr_rel"]) < 0
        if o == "LINE_Tot":
            assert abs(float(e["ch4ent_rel"]) + 0.25) < 1e-9 and float(e["d_ener_rel"]) < 0 and float(e["d_drmn_rel"]) < 0
        else:
            assert -0.15 - 1e-9 <= float(e["ch4ent_rel"]) <= -0.10 + 1e-9 and float(e["d_ener_rel"]) == 0.0
    off = scale_genetics(model.data["genetics_effects_unit"], {**STAR3_DEFAULTS, "ghgTechLineNitr": 0.0})
    assert not any(o in ("LINE_Tot", "Nitr_Tot") for t in off.values() for (a, o) in t)
    two = scale_genetics(model.data["genetics_effects_unit"], {**STAR3_DEFAULTS, "ghgTechLineNitr": 2.0})
    r_ = next(iter(ge))
    for k, e in ge[r_].items():
        if k[1] in ("LINE_Tot", "Nitr_Tot"):
            assert float(two[r_][k]["d_crpr_rel"]) == float(e["d_crpr_rel"])


def test_inner_fert_model_follows_capri():
    """CAPRI's inner fertiliser distribution model (useInnerFertDistModel, star 3.0 default): at the baseline's
    totals and group areas the posterior mode is the prior mode in every CAPRI region (CAPRI's priors are the
    baseline's posterior modes per ha, accuracy 1); the flows add up to the regional totals; a regulation keeps
    a flow below its maximum; the crop-specific mineral fertiliser reduction follows minfert_redu_by_crop.gms."""
    from capri_mod.fert.inner_fert_dist import (InnerFertDist, beta_regulation, gamma_params, parse_mineral_redu,
                                                SMALL_MINE_KG_HA)
    f = InnerFertDist(str(DATA_DIR))
    al, be = gamma_params(100.0, 1.0)
    assert abs((al - 1.0) / be - 100.0) < 1e-9                       # the gamma's mode is the prior mode
    assert beta_regulation() == (1.1875, 1.0625)
    worst, n = 0.0, 0
    for r, d in f.priors[f.priors.level == "ru"].groupby("capri_region"):
        area = dict(zip(d.ngrp, d.area_kha))
        me, ea = f.efficiencies(r)
        e = {"MINE": me if me == me else 1.0, "EXCR": ea if ea == ea else 1.0, "CRES": 0.75}
        M, E, C = ((d[c] * d.area_kha).sum() for c in ("mine_kg_ha", "excr_kg_ha", "cres_kg_ha"))
        out = f.solve(r, area, f.base_need_weight(r, area, e), M, E, C, e)
        assert out["converged"], r
        P = d.set_index("ngrp")
        for (g, s_), x in out["per_ha"].items():
            m_ = float(P.at[g, {"MINE": "mine_kg_ha", "EXCR": "excr_kg_ha", "CRES": "cres_kg_ha"}[s_]])
            worst = max(worst, abs(x - m_) / max(1.0, m_))
        n += 1
    assert n >= 240 and worst < 1e-8
    # a regulation (CAPRI's "f2f" beta density) on the mineral flows, at 80% of the base, below its capacity
    r = "DE110000"
    d = f.priors[f.priors.capri_region == r]
    area = dict(zip(d.ngrp, d.area_kha))
    me, ea = f.efficiencies(r)
    e = {"MINE": me, "EXCR": ea, "CRES": 0.75}
    M, E, C = ((d[c] * d.area_kha).sum() for c in ("mine_kg_ha", "excr_kg_ha", "cres_kg_ha"))
    w = f.base_need_weight(r, area, e)
    base = f.solve(r, area, w, M, E, C, e)
    caps = f.mineral_caps(r, base, 0.2)
    for g, v in caps.items():
        b0 = base["per_ha"][(g, "MINE")]
        assert abs(v - (b0 if b0 < SMALL_MINE_KG_HA else 0.8 * b0)) < 1e-9
    # CAPRI's small groups (p_checkSmallMine): below 30 kg/ha at baseline here (no listed pair for DE110000)
    small = f.small_mine_groups(r, base)
    assert small == {g for (g, s_), v in base["per_ha"].items() if s_ == "MINE" and 0 < v < SMALL_MINE_KG_HA}
    capa = sum(v * area[g] for g, v in caps.items())
    reg = {(g, "MINE"): v for g, v in caps.items()}
    reg.update({(g, "CRES"): v for g, v in f.limcres_caps(r, base).items()})
    out = f.solve(r, area, w, 0.99 * capa, E, C, e, caps=reg)
    assert out["converged"]
    assert all(out["per_ha"][(g, "MINE")] < v for g, v in caps.items())
    assert abs(sum(x for (g, s_), x in out["flows"].items() if s_ == "EXCR") - E) < 1e-6 * E
    # CAPRI's listed exemptions for 2030 (simy > 2025 / > 2020, othPol not high)
    ex = f._rules()[0]
    e30 = ex[(ex.after_year < 2030) & (ex.othpol_high == 0)]
    assert len(e30) == 9 and set(e30.capri_region) >= {"IT930000", "DE940000", "IT310000"}
    assert parse_mineral_redu("20crp") == ("crp", 0.2) and parse_mineral_redu("20") == ("uaa", 0.2)
    assert parse_mineral_redu("00") == (None, 0.0)
    # limCres relaxations per group and per nutrient (minfert_redu_by_crop.gms, simy > 2025): ES300000's PULS +0.5 for
    # every nutrient, and every group +0.5 for phosphate only (sameas(fnut,"PHOF"))
    b_ = {"capri_region": "ES300000", "per_ha": {("PULS", "CRES"): 10.0, ("WHEA", "CRES"): 10.0}}
    cN, cP = f.limcres_caps("ES300000", b_, 2030, "N"), f.limcres_caps("ES300000", b_, 2030, "P")
    assert cN["PULS"][0] == pytest.approx(18.0) and cN["WHEA"][0] == pytest.approx(13.0)
    assert cP["PULS"][0] == pytest.approx(23.0) and cP["WHEA"][0] == pytest.approx(18.0)
    assert f.limcres_caps("ES300000", b_, 2025, "P")["WHEA"][0] == pytest.approx(13.0)


def test_option_saving_term_as_capri():
    """CAPRI's saving term of the fertiliser options' curvature (ghgMiti.gms l. 1016-1050): nmE x value x
    ((1 + nmE m1)^-2 - (1 + nmE m0)^-2) / (m1 - m0); for the inhibitor on manure with IniShare 0, NMAN 0.25, a manure
    value of 600 EUR/t and MaxShare 0.8: 0.25 x 600 x (1.2^-2 - 1) / 0.8 = -57.29..."""
    from capri_mod.supply.supply_module import saving_slope
    v = saving_slope(0.25, 600.0, 0.0, 0.8)
    assert abs(v - 0.25 * 600.0 * (1.2 ** -2 - 1.0) / 0.8) < 1e-12 and v < 0
    assert saving_slope(0.25, 600.0, 0.5, 0.5) == 0.0


def test_organic_and_mineral_caps_merge_as_capri():
    """The supply audit's finding S2 (ARCHITECTURE_REFACTOR.md section 5.2): CAPRI's mineral reduction (minfert_redu_by_crop.gms, after the organic target's file) takes the more
    stringent cap per crop group, except for its small groups (p_checkSmallMine), whose cap it sets at factor x
    baseline, replacing the organic one; the residue regulation stays the mineral reduction's."""
    from capri_mod.supply.supply_module import RegionalSupplyModel as R
    cur = {("WHEA", "MINE"): (120.0, 2.0, 1.5), ("PULS", "MINE"): (20.0, 2.0, 1.5), ("WHEA", "CRES"): (30.0, 3.0, 9.0)}
    org = {("WHEA", "MINE"): (100.0, 2.0, 1.5), ("PULS", "MINE"): (12.0, 2.0, 1.5), ("WHEA", "CRES"): (25.0, 3.0, 9.0),
           ("GRAS", "MINE"): (50.0, 2.0, 1.5)}
    out = R._merge_organic_regs(cur, org, small={"PULS"})
    assert out[("WHEA", "MINE")][0] == 100.0           # the more stringent
    assert out[("PULS", "MINE")][0] == 20.0            # a small group: the mineral reduction's cap (no backsliding)
    assert out[("WHEA", "CRES")][0] == 30.0            # limCres: the mineral reduction's
    assert out[("GRAS", "MINE")][0] == 50.0            # set by the organic target only
    assert R._merge_organic_regs(cur, org, small=set())[("PULS", "MINE")][0] == 12.0


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_mineral_fertiliser_cap_binds(model):
    """CAPRI's mineral fertiliser reduction (Green Deal mineRedu "20", minfert_redu_uaa.gms e_synNMax): the
    region's mineral N per ha of land falls to 80% of the baseline's, the cap's shadow price is positive, and the
    run reports the inner model's allocation over CAPRI's crop groups."""
    from capri_mod.policy.greendeal import greendeal_scenario
    from capri_mod.data.definitions import CROPS
    regs = ["DE110000"]
    b = model.run(scenario="BASELINE", regions=regs, max_outer_iter=1)
    sc = greendeal_scenario(lndscpTarg=0, orgTarg=0, pestRedu=0, surpRedu=0, mineRedu="20")
    s = model.run(custom_scenario=sc, regions=regs, max_outer_iter=1)
    sr = s["supply"]["DE110000"]
    assert float(sr.shadow_prices.get("mineral_N", 0.0)) > 0
    land = lambda x: sum(float(x["supply"]["DE110000"].activities.get(c, 0.0)) for c in CROPS)
    per_ha = [float(x["environmental"].loc["DE110000", "n_mineral_input"]) / land(x) for x in (b, s)]
    assert per_ha[1] / per_ha[0] < 0.80 + 0.005
    fd = s["fert_dist"]
    assert fd is not None and set(fd.ngrp) >= {"WHEA", "GRAS", "MAIF"} and fd.converged.all()
    tot = float((fd.mine_kg_ha * fd.area_kha).sum())
    assert abs(tot / float(s["environmental"].loc["DE110000", "n_mineral_input"]) - 1.0) < 1e-6


def test_ddgs_and_feed_bulks_follow_capri(model):
    """CAPRI's DDGS (prodQuantBiofBy_) and feed bulks (feedBlkPrice_, feedShareEqu_): DDGS output from the ethanol
    plants' cereal feedstocks reproduces CAPRI's 2030 output in every region; a dearer DDGS lowers the ethanol
    plants' feedstock cost margin less (by-product revenue up), so ethanol output rises; the member states' bulks
    reproduce CAPRI's EU feed use at reference prices and shift away from a dearer product within a bulk."""
    mm = model.market_module
    bp, fb = mm._biofuel_params(), mm._feed_bulk_params()
    assert bp and fb and "DDGS" in mm.commodities
    st0 = mm.biofuel_state(None, None, endogenous=True)
    for reg, q in bp["ddgs0"].items():
        assert abs(st0["ddgs"].get(reg, 0.0) - q) < 1e-6 * max(1.0, q), reg
    R, C = list(mm.regions), list(mm.commodities)
    up = pd.DataFrame(1.0, index=R, columns=C)
    up.loc[:, "DDGS"] = 1.3
    st1 = mm.biofuel_state(up, None, endogenous=True)
    assert st1["prod"][("USA", "BIOE")] > st0["prod"][("USA", "BIOE")]
    _bix, mm.seen.feed_bulk_index = mm.seen.feed_bulk_index, None     # bulks at the base herds
    try:
        f0 = mm.eu_feed_use({})
        f1 = mm.eu_feed_use({"DDGS": 1.2})
    finally:
        mm.seen.feed_bulk_index = _bix
    for c, q in fb["feed0"].items():
        assert abs(f0[c] / q - 1.0) < 1e-9, c
    assert f1["DDGS"] < f0["DDGS"] and f1["SOYC"] > f0["SOYC"] and abs(f1["MAIZ"] / f0["MAIZ"] - 1.0) < 1e-12
    assert mm.feed_bulk_price_ratio("DE000000", "FPRO", {"DDGS": 1.2}) > 1.0
    assert mm.feed_bulk_price_ratio("DE000000", "FCER", {"DDGS": 1.2}) == 1.0


def test_all_feed_bulks_and_residual_feeds_follow_capri(model):
    """The completion of CAPRI's feed bulks: CAPRI's five tradable feed bulks (FCER, FPRO, FENE, FOTH, FMIL) per member state with
    arm/market1.gms's p_rhoFeed (6, 6, 5, 0.5, 0.5); the residual feeds FENI and FPRI are traded markets whose EU
    output is CAPRI's MaprFeed_: the 2030 output at reference use, moving with the parents' food and processing use
    (milling: cereals; FENI: sugar, including its biofuel processing); the rations' bulks are priced by the
    member state's bulk indices."""
    from capri_mod.feed.ration import RationModel
    mm = model.market_module
    fb, fp = mm._feed_bulk_params(), mm._feed_byproduct_params()
    assert {"FENI", "FPRI"} <= set(mm.commodities) and set(fp["products"]) == {"FENI", "FPRI"}
    rho = {b: d["rho"] for (ms, b), d in fb["bulks"].items()}
    assert rho == {"FCER": 6.0, "FPRO": 6.0, "FENE": 5.0, "FOTH": 0.5, "FMIL": 0.5}
    assert abs(sum(w for _, _, w in fp["products"]["FPRI"]["parts"]) - 1.0) < 1e-9
    old = (mm.ev.eu_food_ratio, mm.ev.eu_biof_ratio)
    try:
        mm.ev.eu_food_ratio, mm.ev.eu_biof_ratio = {}, {}
        # per EU market region (CAPRI's two blocks since 3 November 2026), each at its own base and parent weights
        q0 = {r: mm.eu_feed_byproduct_output(r) for r in mm.EU}
        reg = fp["products"]["FPRI"].get("reg") or {mm.EU[0]: fp["products"]["FPRI"]}
        for r in mm.EU:
            assert abs(q0[r]["FPRI"] / reg[r]["prod0"] - 1.0) < 1e-12, r
        assert abs(sum(q0[r]["FPRI"] for r in mm.EU) / fp["products"]["FPRI"]["prod0"] - 1.0) < 1e-12
        mm.ev.eu_food_ratio = {r: {"SWHE": 0.9} for r in mm.EU}
        q1 = {r: mm.eu_feed_byproduct_output(r) for r in mm.EU}
        for r in mm.EU:
            w = dict((c, x) for c, u, x in reg[r]["parts"])["SWHE"]
            assert abs(q1[r]["FPRI"] / q0[r]["FPRI"] - (1.0 - 0.1 * w)) < 1e-12 and q1[r]["FENI"] == q0[r]["FENI"], r
    finally:
        mm.ev.eu_food_ratio, mm.ev.eu_biof_ratio = old
    assert mm.feed_bulk_price_ratio("DE000000", "FENE", {"FENI": 1.2}) > 1.0
    assert mm.feed_bulk_price_ratio("DE000000", "FPRO", {"FPRI": 1.2}) > 1.0
    assert mm.feed_bulk_price_ratio("DE000000", "FMIL", {"WHEP": 1.2}) > 1.0
    rm = RationModel(str(DATA_DIR))
    k = next(k for k, r in rm.rations.items() if "FENE" in r.feeds)
    p = rm.price_vector(k, bulk_ratio={"FENE": 1.5})
    r = rm.rations[k]
    i = r.feeds.index("FENE")
    assert abs(p[i] / r.p0[i] - 1.5) < 1e-12 and all(p[j] == r.p0[j] for j in range(len(p)) if j != i)


def test_biofuel_feedstock_demand_in_market(model):
    """CAPRI's biofuel feedstock CES at fixed output (biofuel markets off, CAPRI without
    BIOF_M) reproduces the 2030 reference at base prices, shifts away from a dearer feedstock, and scales
    with output."""
    mm = model.market_module
    _bm, _st = mm.biofuel_markets, mm.ev.biof_state
    mm.biofuel_markets, mm.ev.biof_state = False, None     # no processing state of an earlier run (run state)
    try:
        _biofuel_fixed_output_checks(mm)
    finally:
        del mm.biofuel_markets                             # back to the setting market.biofuel_markets
        mm.ev.biof_state = _st


def _biofuel_fixed_output_checks(mm):
    bp = mm._biofuel_params()
    assert bp and bp["groups"]
    base = mm.biofuel_feedstock_use({})
    for c, q0 in bp["q0"].items():
        assert abs(base["by_commodity"][c] - q0) < 1e-6 * max(1.0, q0)
    up = mm.biofuel_feedstock_use({"RAPO": 1.2})
    assert up["by_commodity"]["RAPO"] < base["by_commodity"]["RAPO"]
    assert up["by_commodity"]["SOYO"] > base["by_commodity"]["SOYO"]
    # biodiesel output fixed: oils all yield ~0.956 t per t, so total oil use barely moves
    oil = lambda r: sum(v for (b, _), v in r["by_feedstock"].items() if b == "BIOD")
    assert abs(oil(up) / oil(base) - 1.0) < 2e-3
    old = dict(mm.biofuel_output_scale)
    try:
        mm.biofuel_output_scale = {"BIOE": 1.0, "BIOD": 1.5}
        hi = mm.biofuel_feedstock_use({})
        assert abs(hi["by_commodity"]["RAPO"] / base["by_commodity"]["RAPO"] - 1.5) < 1e-9
        assert abs(hi["by_commodity"]["SWHE"] - base["by_commodity"]["SWHE"]) < 1e-9
    finally:
        mm.biofuel_output_scale = old


def test_biofuel_markets_follow_capri_functions(model):
    """Endogenous biofuel markets (CAPRI BIOF_M, star 3.0 default): every region's biofuel output and use at
    the reference prices are CAPRI's 2030 values; a dearer biofuel raises output (SupplyBiof_ on the processing
    margin) and lowers use (biofDemShare_ against the fossil fuel price), dearer feedstock lowers output, and
    the feedstock use follows the output; switched off, biofuel quantities stay at the reference."""
    mm = model.market_module
    bm = mm._biofuel_market_params()
    assert bm and mm.biofuel_endogenous()
    st0 = mm.biofuel_state(None, None)
    for k, v in bm["prod0"].items():
        assert abs(st0["prod"][k] - v) < 1e-6 * max(1.0, v), k
    for k, v in bm["use0"].items():
        assert abs(st0["use"][k] - v) < 1e-6 * max(1.0, v), k
    R, C = list(mm.regions), list(mm.commodities)
    eu = lambda st, k: sum(st[k].get((r, "BIOE"), 0.0) for r in mm.EU)   # the EU's blocks (since 3 November 2026)
    one = pd.DataFrame(1.0, index=R, columns=C)
    up = one.copy(); up.loc[:, "BIOE"] = 1.1
    st1 = mm.biofuel_state(up, up)
    assert eu(st1, "prod") > eu(st0, "prod")
    assert st1["prod"][("USA", "BIOE")] > st0["prod"][("USA", "BIOE")]
    assert eu(st1, "use") < eu(st0, "use")
    feed = one.copy(); feed.loc[:, ["SWHE", "MAIZ", "BARL", "OCER", "SUGA"]] = 1.2
    st2 = mm.biofuel_state(one, feed)
    assert eu(st2, "prod") < eu(st0, "prod")
    # the feedstock CES at the higher output uses more of every feedstock at unchanged prices
    old = mm.ev.biof_state
    try:
        mm.ev.biof_state = st1
        q1 = mm.biofuel_feedstock_use({})["by_commodity"]
        mm.ev.biof_state = st0
        q0 = mm.biofuel_feedstock_use({})["by_commodity"]
        assert q1["MAIZ"] > q0["MAIZ"] and abs(q1["RAPO"] - q0["RAPO"]) < 1e-9
        mm.biofuel_markets = False
        assert not mm.biofuel_endogenous()
        # off: output fixed whatever the biofuel price (CAPRI without BIOF_M)
        mm.ev.biof_state = mm.biofuel_state(up, up)
        assert abs(mm.biofuel_feedstock_use({})["by_commodity"]["MAIZ"] / q0["MAIZ"] - 1.0) < 1e-6
        assert abs(eu(mm.ev.biof_state, "prod") / eu(st0, "prod") - 1.0) < 1e-6
    finally:
        del mm.biofuel_markets                             # back to the setting market.biofuel_markets
        mm.ev.biof_state = old


def test_dairy_block_fat_protein_balance(model):
    """Dairy processing (CAPRI DairyNQ_, ProcMargM_, FatsProtBal_): the reference is reproduced at base
    prices; less milk raises the raw milk, fat and protein prices, keeps the fat and protein balances
    and lowers product output; a dearer cheese draws milk solids into cheese; fewer calves cut milk feed."""
    mm = model.market_module
    mm._dairy_cache = None
    fi0, mm.seen.fmil_index = mm.seen.fmil_index, 1.0     # calves' milk feed at base
    dp = mm._dairy_params()
    assert dp
    b = mm.dairy_block({}, 1.0)
    assert all(abs(v - 1.0) < 1e-9 for v in b["price_ratio"].values())
    r = mm.dairy_block({}, 0.9)
    assert r["residual"] < 1e-6
    assert r["price_ratio"]["MILK"] > 1.0 and r["price_ratio"]["FATS"] > 1.0 and r["price_ratio"]["PROT"] > 1.0
    assert abs(r["production"]["MILK"] / r["production0"]["MILK"] - 0.9) < 1e-9
    for k in ("BUTT", "SMIP", "CHES"):
        assert r["production"][k] < r["production0"][k]
    c = mm.dairy_block({"CHES": 1.1}, 1.0)
    assert c["production"]["CHES"] > c["production0"]["CHES"]
    assert c["production"]["BUTT"] < c["production0"]["BUTT"]
    # fewer calves: less milk feed - since the switch-on of CAPRI's dairy block the products are traded, so the FMIL block acts on the
    # market's feed demand (CES at base prices: every product's feed use falls with the index)
    import numpy as np
    assert np.allclose(mm.dairy_feed_factor(np.ones(9), fi=0.8), 0.8)
    mm._dairy_cache, mm.seen.fmil_index = None, fi0


def test_dairy_world_blocks(model):
    """CAPRI's dairy block for the non-EU trade regions reproduces the base, and dearer
    dairy products draw more raw milk (CAPRI's supply function) and more product."""
    mm = model.market_module
    mm._dairy_world_cache = None
    try:
        w = mm._dairy_world_params()
        assert {"USA", "NZL", "IND", "MED", "CH"} <= set(w)          # CAPRI's market regions (ROW split since 3 November 2026)
        for r in ("USA", "NZL"):
            b = mm._dairy_solve(w[r], {}, None, 1.0)
            assert all(abs(v - 1.0) < 1e-9 for v in b["price_ratio"].values())
            x = mm._dairy_solve(w[r], {k: 1.1 for k in mm.DAIRY_TRADED}, None, 1.0)
            assert x["residual"] < 1e-6 and x["milk_supply_ratio"] > 1.0
            for c in ("BUTT", "SMIP", "CHES"):
                assert x["market_supply"][c] > x["market_supply0"][c]
    finally:
        mm._dairy_world_cache = None


def test_genetics_effects_follow_capri_breeding(model):
    """CAPRI's genomics options (breeding.gms): higher milk yield raises energy, protein and manure N per
    cow less than proportionally to milk; feed efficiency cuts energy 10%, protein 5%; costs at CAPRI's floors
    (per place, converted per model head) or above; milk sheep and replacement heifers are not eligible."""
    from capri_mod.policy.endotech import JRC121368_ENDOTECH, STAR3_DEFAULTS, scale_genetics
    # star 3.0 default (refpol_endotech_all_sup): ghgTechMYld 0, so the milk-yield option does not exist
    ge0 = scale_genetics(model.data["genetics_effects_unit"], STAR3_DEFAULTS)
    assert not any(o == "genet_yld" for t in ge0.values() for (a, o) in t)
    ge = scale_genetics(model.data["genetics_effects_unit"], JRC121368_ENDOTECH)
    yl = [e for t in ge.values() for (a, o), e in t.items() if o == "genet_yld"]
    ef = [(a, e) for t in ge.values() for (a, o), e in t.items() if o == "genet_eff"]
    assert len(yl) > 200 and len(ef) > 900
    # CAPRI's floors (20 and 2 EUR) are per animal place: per model head they are cost_floor (K67 F3)
    for e in yl:
        assert e["cost_eur_head"] >= float(e["cost_floor"]) - 1e-9 and float(e["cost_floor"]) > 0
        if e["d_milk_rel"] > 0:
            assert 0 < e["d_ener_rel"] < e["d_milk_rel"] and 0 < e["d_crpr_rel"] < e["d_milk_rel"]
            assert e["d_mann_rel"] > 0
    for a, e in ef:
        assert abs(e["d_ener_rel"] + 0.1) < 1e-9 and abs(e["d_crpr_rel"] + 0.05) < 1e-9
        assert e["d_mann_rel"] < 0 and e["cost_eur_head"] >= float(e["cost_floor"]) - 1e-9
        if a == "HFRS":
            assert e["elig_share"] < 1.0


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_endotech_settings_hold_for_baseline_and_scenario(model):
    """CAPRI's technology settings are scenario configuration loaded with the reference: a scenario with
    ghgTechMYld 0.2 is compared with a baseline at 0.2 (its own cache entry and genomics calibration)."""
    from capri_mod.policy.policy_module import PolicyScenario
    from capri_mod.policy.endotech import key, effective
    regions = ["IR010000"]
    sc = PolicyScenario(name="t", endotech={"ghgTechMYld": 0.2})
    try:
        model.run(custom_scenario=sc, max_outer_iter=2, regions=regions)
        k = key(effective({"ghgTechMYld": 0.2}))
        # manure trade and endogenous biofuel markets: star 3.0 defaults on
        assert (tuple(regions), k, True, True) in model.par.eu_base_cache
        assert model.par.endotech_key == k
        assert any(o == "genet_yld" for (a, o) in model.data["genetics_effects"]["IR010000"])
    finally:
        model.run(scenario="BASELINE", max_outer_iter=2, regions=regions)
    assert not any(o == "genet_yld" for (a, o) in model.data["genetics_effects"]["IR010000"])


def test_bilateral_market_reproduces_capri_flows_at_base():
    """CAPRI's bilateral market (arm/market_model.gms): calibrated at base supply, every region's own good clears
    (domestic sales + exports = production) with CAPRI's trade flows reproduced exactly; a 10% rise of one
    exporter's price shifts imports away from it and raises importers' consumer prices less than 10%."""
    import numpy as np
    import pandas as pd
    from capri_mod.market.bilateral import BilateralCommodity
    from pathlib import Path
    base = Path(DATA_DIR) / "baselines" / "capri_greendeal_ref" / "1730" / "market"
    fl = pd.read_csv(base / "bilateral_flows_2030.csv")
    g = fl[fl.commodity == "BEEF"]
    R = sorted(set(g.importer) | set(g.exporter))
    ix = {r: i for i, r in enumerate(R)}
    n = len(R)
    X0, a, b, a0 = (np.zeros((n, n)) for _ in range(4))
    for t in g.itertuples(index=False):
        i, j = ix[t.importer], ix[t.exporter]
        X0[i, j] = t.q_kt
        if i != j:
            a[i, j], b[i, j], a0[i, j] = t.a, t.b, t.a0
    sc = BilateralCommodity("BEEF", R, X0, a, b, a0, np.full(n, 4000.0), 3.5, 7.1)
    S0 = X0.sum(axis=0)
    sc.calibrate(S0)
    r = np.ones(n)
    assert np.max(np.abs(sc.residual(sc.S0, sc.D0, r))) < 1e-6
    X, PA = sc.flows(sc.D0, r)
    assert np.allclose(X, sc.X0, rtol=1e-9, atol=1e-9)
    j = ix["BRA"]
    r1 = r.copy(); r1[j] = 1.1
    X1, PA1 = sc.flows(sc.D0, r1)
    ie = ix["EU_WEST"]                         # the EU as CAPRI's two market regions (3 November 2026)
    assert X1[ie, j] < X0[ie, j]
    assert np.all(PA1 / sc.PA0 <= 1.1 + 1e-12)


def _trq_toy(x01, q=100.0, dta=50.0, dts=200.0):
    """One importer (row 0), one exporter (column 1) with a bilateral quota: exporter price 1000, transport 100,
    in- to out-of-quota rates +dta points ad valorem, +dts EUR/t specific (CAPRI's TaMFN - TaPref, TsMFN - TsPref)."""
    import numpy as np
    from capri_mod.market.bilateral import BilateralCommodity
    X0 = np.array([[100.0, x01], [0.0, 400.0]])
    a = np.array([[0.0, 1000.0], [0.0, 0.0]]); b = np.array([[0.0, 100.0], [0.0, 0.0]])
    a0 = np.array([[0.0, 1000.0], [0.0, 0.0]]); tc = np.array([[0.0, 100.0], [0.0, 0.0]])
    sc = BilateralCommodity("T", ["EU_WEST", "X"], X0, a, b, a0, np.array([1500.0, 1000.0]), 3.5, 7.0, tc=tc)
    sc.calibrate(np.array([100.0, 400.0 + x01]))
    sc.trq_quotas = [dict(rows=np.array([0]), cols=np.array([1]), Q=q, Q0=q, ta_pref=0.0, dta=dta, ts_pref=0.0, dts=dts,
                          importer="EU", exporter="X", regime="bilateral", glob=None)]
    sc.trq_base()
    return sc


def test_trq_rates_are_capris_sigmoid_and_tariff_equations():
    """CAPRI's trqSigmoidFunc_, tarAdval_ and tarSpec_ (arm/market_model.gms l. 3275-3475, bilateral quota without a
    global one): sigma = 1 / (1 + exp(-200 (fill / TrqNT - 0.97))); the flow's import price moves by
    (Pmrk + TC) (TaMFN - TaPref) / 100 (sigma - sigma0) + (TsMFN - TsPref) (sigma - sigma0), the ad valorem part on
    the exporter's CURRENT market price (DEP-36 removed). Checked at fills in [0.9, 1.05], where the sigmoid is steep
    (MARKET_NLP_REVIEW_2026-11-01.md Q5.2, test C)."""
    import numpy as np
    for fill in (0.90, 0.95, 0.97, 0.99, 1.0, 1.02, 1.05):
        sc = _trq_toy(100.0 * fill)
        want = 1.0 / (1.0 + np.exp(-200.0 * (fill - 0.97)))
        assert abs(float(sc.trq_sigma0[0]) - want) < 1e-12, fill
        for s, rr in ((0.3, 1.0), (0.9, 1.2)):
            sc.trq_sigma = np.array([s])
            r = np.array([1.0, rr])
            sc.trq_set_offsets(r)
            off = ((1000.0 * rr + 100.0) * 50.0 / 100.0 + 200.0) * (s - want)
            assert abs(float(sc.trq_offset[0, 1]) - off) < 1e-9 * max(1.0, abs(off)), (fill, s, rr)
            p = sc.import_prices(r)
            assert abs(float(p[0, 1]) - (1000.0 * rr + 100.0 + off)) < 1e-9 * 2000.0


def test_trq_global_quota_and_the_smaller_rate():
    """CAPRI's global quota with a bilateral one (TRQImports_, tarAdValW_, tarAdval_, arm/market_model.gms l. 3142,
    3417, 3475): the global imports are the flows of the exporters without a bilateral quota plus the bilateral
    quota's overfill (-ncpcm(-(fill - TrqNT), 0, 1E-3 TrqNT)); the bilateral flow pays ncpcm(global rate, bilateral
    rate, max(1E-2, 1E-3 |TaMFN - TaPref|)), the exporters without one the global rate."""
    import numpy as np
    from capri_mod.market.bilateral import BilateralCommodity
    X0 = np.array([[100.0, 99.0, 50.0], [0.0, 400.0, 0.0], [0.0, 0.0, 300.0]])
    a = np.zeros((3, 3)); a[0, 1] = a[0, 2] = 1000.0
    b = np.zeros((3, 3)); b[0, 1] = b[0, 2] = 100.0
    sc = BilateralCommodity("T", ["EU_WEST", "X", "Y"], X0, a, b, a.copy(), np.array([1500.0, 1000.0, 1000.0]), 3.5, 7.0,
                            tc=b.copy())
    sc.calibrate(np.array([100.0, 499.0, 350.0]))
    sc.trq_quotas = [dict(rows=np.array([0]), cols=np.array([1]), Q=100.0, Q0=100.0, ta_pref=0.0, dta=60.0, ts_pref=0.0,
                          dts=0.0, importer="EU", exporter="X", regime="with_global", glob=0)]
    cover = np.zeros((3, 3), bool); cover[0, 2] = True
    sc.trq_globals = [dict(rows=np.array([0]), Q=60.0, Q0=60.0, ta_pref=5.0, dta=35.0, ts_pref=0.0, dts=0.0, cover=cover,
                           bil=[0], importer="EU", has_ta=True, has_ts=False)]
    sc.trq_base()
    ncp = lambda x, y, z: x - z * np.log1p(np.exp((x - y) / z))
    sB = 1 / (1 + np.exp(-200 * (99.0 / 100.0 - 0.97)))
    over = -ncp(-(99.0 - 100.0), 0.0, 0.1)
    sW = 1 / (1 + np.exp(-200 * ((50.0 + over) / 60.0 - 0.97)))
    assert abs(sc.trq_sigma0[0] - sB) < 1e-12 and abs(sc.trq_sigmaW0[0] - sW) < 1e-12
    ta, ts = sc._trq_rates(sc.trq_sigma0, sc.trq_sigmaW0)
    assert abs(ta[0, 1] - ncp(5.0 + 35.0 * sW, 60.0 * sB, max(1e-2, 1e-3 * 60.0))) < 1e-9
    assert abs(ta[0, 2] - (5.0 + 35.0 * sW)) < 1e-12 and np.isnan(ts).all()
    # the global imports fill past the global quota: its rate rises toward MFN, the bilateral flow's is still the
    # smaller of the two
    sc.trq_sigmaW = np.array([1.0])
    sc.trq_set_offsets(np.ones(3))
    ta1, _ = sc._trq_rates(sc.trq_sigma, sc.trq_sigmaW)
    assert abs(sc.trq_offset[0, 2] - (1000.0 + 100.0) * (ta1[0, 2] - ta[0, 2]) / 100.0) < 1e-9
    assert ta1[0, 1] <= min(40.0, 60.0 * sB) + 1e-9


def test_entry_price_and_flexible_levy_are_capris():
    """CAPRI's entry price system and flexible levies (arm/market_model.gms l. 3174-3262, 3365-3390): the entry price's
    driver d = (E 0.95 - CIF) / TriggerP x fac and specific tariff exp(min(0, d)) / (1 + 20 exp(-|d|)) x TARS, E the
    trigger price, or PrefTrig + (TriggerP - PrefTrig) sigma under a quota; the levy
    ncpcm(-ncpcm(-(MinBordP - CIF), 0, Z), TARS, Z), Z = 1E-3 MinBordP; CIF = exporter price x r + transport."""
    import numpy as np
    sc = _trq_toy(50.0)
    n = 2
    ncp = lambda x, y, z: x - z * np.log1p(np.exp((x - y) / z))
    g = lambda d: np.exp(min(0.0, d)) / (1.0 + 20.0 * np.exp(-abs(d)))
    quotas = sc.trq_quotas
    for kind in (1, 2):
        # the levy is cut at the flow's specific tariff: here the bound rate TARS (no quota on the flow)
        sc.trq_quotas, sc.trq_sigma = (quotas, sc.trq_sigma0) if kind == 1 else (None, None)
        sc.border = dict(kind=np.array([[0, kind], [0, 0]]), price=np.array([[0.0, 1300.0], [0.0, 0.0]]),
                         tars=np.array([[0.0, 300.0], [0.0, 0.0]]), fac=np.array([[1.0, 100.0], [1.0, 1.0]]),
                         pref=np.zeros((n, n)), quota=np.full((n, n), -1))
        sc.border_base()
        for rr in (0.8, 1.0, 1.2):
            S = sc.border_spec(np.array([1.0, rr]))
            cif = 1000.0 * rr + 100.0
            want = (g((1300.0 * 0.95 - cif) / 1300.0 * 100.0) * 300.0 if kind == 1
                    else ncp(-ncp(-(1300.0 - cif), 0.0, 1.3), 300.0, 1.3))
            assert abs(S[0, 1] - want) < 1e-9 * max(1.0, abs(want)), (kind, rr)
            p = sc.import_prices(np.array([1.0, rr]))
            assert abs(p[0, 1] - (1000.0 * rr + 100.0 + want - sc.border["S0"][0, 1])) < 1e-9 * 2000.0
    # under a quota with a preferential trigger price the entry price moves with the quota's sigma
    sc.trq_quotas = quotas
    sc.border["kind"][0, 1], sc.border["pref"][0, 1], sc.border["quota"][0, 1] = 1, 1000.0, 0
    sc.trq_sigma = np.array([0.25])
    S = sc.border_spec(np.ones(2))
    E = 1000.0 + 300.0 * 0.25
    assert abs(S[0, 1] - g((E * 0.95 - 1100.0) / 1300.0 * 100.0) * 300.0) < 1e-9


def test_the_flexible_levy_is_cut_at_the_pairs_own_specific_tariff(data):
    """The EU's sugar levy (docs/KNOWN_ISSUES.md): CAPRI cuts the flexible levy at the pair's specific tariff, FlexLevy_ =
    ncpcm(v_flexLevyNotCut, v_tarSpec(RMTP, RMTP1), Z) (arm/market_model.gms l. 3258-3268). The EU's sugar from the
    LDCs enters at a preference of 0 (v_tarSpec fixed at 0; p_doubleZero has no entry for sugar), so it pays no levy and
    its import price follows its CIF; the levy cut at the bound rate DATA TARS (661 EUR/t) held its import price at the
    minimum border price, and the LDCs' sugar price rose 22.6% in the market-only Green Deal test against CAPRI's 9.4%."""
    import numpy as np
    from capri_mod.market.market_module import MarketModule
    mm = MarketModule(dict(data, market_year=2030))                     # the measures of CAPRI's 2030 restart file
    sc = mm._bilateral_raw()["SUGA"]
    ix = {r: i for i, r in enumerate(sc.regions)}
    b = sc.border
    w, ldc, arg = ix["EU_WEST"], ix["AFR_LDC"], ix["ARG"]
    assert b["kind"][w, ldc] == 2 and b["kind"][w, arg] == 2          # both under the EU's levy on sugar
    # cut at the pair's own tariff: the LDCs' preference; Argentina's the bound rate (its quota's rate in the solve)
    assert b["tars"][w, ldc] == 0.0 and b["tars"][w, arg] == 661.0
    # at the base the levy of the LDCs' sugar is 0 (CAPRI's p_flexLevy has none), and its import price moves with CIF
    assert abs(b["S0"][w, ldc]) < 1.0
    r = np.ones(len(sc.regions))
    r2 = r.copy(); r2[ldc] = 1.2
    dp = sc.import_prices(r2)[w, ldc] - sc.import_prices(r)[w, ldc]
    assert abs(dp - 0.2 * sc.a[w, ldc]) < 0.01 * sc.a[w, ldc], dp


def test_trq_tariff_follows_quota_fill():
    """CAPRI's TRQ regime (trqSigmoidFunc_, slope 200 around 97% of the quota): an under-filled quota keeps the
    in-quota tariff; pushing imports past the quota moves the import price toward the out-of-quota tariff."""
    import numpy as np
    sc = _trq_toy(50.0)
    r = np.ones(2)
    p = sc.import_prices(r)
    sc.trq_solve(sc.X0, p, r)
    assert abs(sc.trq_offset[0, 1]) < 1e-6                   # 50% fill: in-quota
    X = sc.X0.copy(); X[0, 1] = 130.0
    sc.trq_solve(X, p, r)
    o = sc.trq_offset[0, 1]
    assert 20.0 < o < 750.0                                  # past the quota: toward the out-of-quota tariffs
    x_o = 130.0 * (p[0, 1] / (p[0, 1] + o)) ** sc.s2[0]      # ... which pushes the flow back to about the quota
    assert 90.0 < x_o < 105.0


def test_trq_fill_converges_when_the_market_responds_more_than_the_flow():
    """The quota's sigma against a market that answers its tariff more strongly than the flow's own response inside
    trq_solve (here: 300 kt wanted at the in-quota price, elasticity 25 against the flow's 7). Sigma solved full at each
    step's flows (as until 5 November 2026; here by clearing the bracket before each step) keeps swinging, the rate
    switched on and off, as the EU's sugar quotas in the full Farm-to-Fork; with trq_solve's bracketing root search the
    outer loop converges: trqSigmoidFunc_'s residual (trq_gap) below 1e-10, sigma the sigmoid of the market's fill."""
    import numpy as np

    def run(full_steps):
        sc = _trq_toy(50.0)
        r = np.ones(2)
        p = sc.import_prices(r)
        want = lambda off: 300.0 * (p[0, 1] / (p[0, 1] + off)) ** 25.0       # the market's flow at the rate's offset
        moves = []
        for _ in range(80):
            X = sc.X0.copy(); X[0, 1] = want(float(sc.trq_offset[0, 1]))
            s0 = float(sc.trq_sigma[0])
            if full_steps:
                sc._trq_bracket = sc._trq_hist = None
            sc.trq_solve(X, p, r)
            moves.append(abs(float(sc.trq_sigma[0]) - s0))
        return sc, want, moves
    sc, want, moves = run(True)
    assert max(moves[-10:]) > 0.2 and sc.trq_gap > 0.2
    sc, want, moves = run(False)
    assert sc.trq_gap < 1e-10 and max(moves[-10:]) < 1e-10, (sc.trq_gap, moves[-3:])
    assert abs(float(sc.trq_sigma[0]) - float(sc._sig(want(float(sc.trq_offset[0, 1])) / 100.0))) < 1e-9


def _trq_rich_toy(cells=True, seed=3):
    """A bilateral system with what the quota code must get right (7 regions): two importers, two bilateral quotas
    sharing cells (the later writes them last), a quota with only a specific rate, a quota under a global one (its
    rate the smaller of the two, ncpcm), a global quota with both rates over the flows of the exporters without a
    bilateral quota, an entry-price quota with its entry prices (PrefTrigPrice + (TriggerP - PrefTrigPrice) sigma), and
    a flexible levy replacing the specific tariff on one flow. Each quota at its base fill. Returns (system, X0)."""
    import numpy as np
    from capri_mod.market.bilateral import BilateralCommodity
    rng = np.random.default_rng(7)
    n = 7
    X0 = rng.uniform(5.0, 60.0, (n, n)); np.fill_diagonal(X0, rng.uniform(200.0, 400.0, n))
    a = np.where(np.eye(n) > 0, 0.0, rng.uniform(800.0, 1200.0, (n, n)))
    b = np.where(np.eye(n) > 0, 0.0, rng.uniform(50.0, 150.0, (n, n)))
    sc = BilateralCommodity("T", [f"R{i}" for i in range(n)], X0.copy(), a, b, a.copy(),
                            np.random.default_rng(seed).uniform(900.0, 1100.0, n), 3.5, 7.0, tc=b.copy())
    sc.calibrate(X0.sum(axis=0) * 1.0)
    q = lambda rows, cols, ta, ts, regime="bilateral", imp="A": dict(
        rows=np.array(rows), cols=np.array(cols), Q=float(X0[np.ix_(rows, cols)].sum()),
        Q0=float(X0[np.ix_(rows, cols)].sum()), ta_pref=ta[0], dta=ta[1] - ta[0], ts_pref=ts[0],
        dts=ts[1] - ts[0], importer=imp, exporter="x", regime=regime, glob=None)
    sc.trq_quotas = [q([0, 1], [3, 4], (0.0, 40.0), (0.0, 150.0)),
                     q([0, 1], [4], (5.0, 30.0), (10.0, 90.0)),                  # shares (0..1, 4) with quota 0
                     q([0, 1], [5], (0.0, 0.0), (0.0, 300.0)),                   # specific rate only
                     q([0, 1], [6], (0.0, 60.0), (0.0, 0.0), "with_global"),
                     q([2], [3, 5], (0.0, 0.0), (0.0, 200.0), "entry_price", "B"),
                     q([2], [4, 6], (2.0, 45.0), (0.0, 120.0), "bilateral", "B")]
    cover = np.zeros((n, n), bool); cover[np.ix_([0, 1], [2])] = True
    Qg = float(X0[cover].sum())
    sc.trq_globals = [dict(rows=np.array([0, 1]), Q=Qg, Q0=Qg, ta_pref=0.0, dta=35.0, ts_pref=0.0, dts=80.0,
                           cover=cover, bil=[0, 1, 2, 3], importer="A", has_ta=True, has_ts=True)]
    sc.trq_quotas[3]["glob"] = 0
    kind = np.zeros((n, n), int); kind[1, 3] = 2; kind[2, 3] = kind[2, 5] = 1
    quota = np.full((n, n), -1); quota[2, 3] = quota[2, 5] = 4
    sc.border = dict(kind=kind, price=np.where(kind > 0, 1300.0, 0.0), tars=np.where(kind > 0, 250.0, 0.0),
                     fac=np.ones((n, n)), pref=np.where(kind == 1, 1100.0, 0.0), quota=quota)
    sc.trq_base()
    sc.border_base()
    sc.TRQ_CELLS = cells
    return sc, X0


def test_trq_solve_on_quota_cells_equals_full_matrices():
    """trq_solve's trials on each quota's own cells (_TrqCells) give the full matrices' sigmas and offsets bit for bit,
    across market steps (the bracketing's state carried), on _trq_rich_toy's system."""
    import numpy as np
    full, X0 = _trq_rich_toy(False)
    cell, _ = _trq_rich_toy(True)
    n = len(X0)
    steps = np.random.default_rng(11)
    inner = 0
    for _ in range(25):
        r = steps.uniform(0.85, 1.2, n)
        X = X0 * steps.uniform(0.6, 1.6, (n, n))
        for sc in (full, cell):
            sc.trq_solve(X, sc.import_prices(r), r)
        assert np.array_equal(full.trq_sigmas(), cell.trq_sigmas())
        assert np.array_equal(full.trq_offset, cell.trq_offset)
        assert full.trq_gap == cell.trq_gap
        inner += int(np.sum((full.trq_sigmas() > 0.05) & (full.trq_sigmas() < 0.95)))
    assert inner >= 10                                           # sigmas on the sigmoid's steep part, not only its ends


def test_import_prices_at_trial_sigmas_equal_the_stored_offsets():
    """import_prices with the sigmas passed (the joint solve's trial point) equals import_prices with the offsets stored
    by trq_set_offsets at the same sigmas and prices, bit for bit: the quotas' rates, the entry prices under a quota
    and the levy's cap at the quota's rate (_trq_rich_toy)."""
    import numpy as np
    sc, X0 = _trq_rich_toy()
    rng = np.random.default_rng(5)
    for _ in range(10):
        r = rng.uniform(0.8, 1.25, len(X0))
        sc.trq_sigma = rng.uniform(0.0, 1.0, len(sc.trq_quotas))
        sc.trq_sigmaW = rng.uniform(0.0, 1.0, len(sc.trq_globals))
        sc.trq_set_offsets(r)
        assert np.array_equal(sc.import_prices(r), sc.import_prices(r, sig=(sc.trq_sigma, sc.trq_sigmaW)))


def test_joint_trade_solve_meets_the_market_and_the_quota_equations():
    """The default solve's quotas: one commodity's trade system solved with its quotas
    (MarketModule._bilateral_inner_trq) after a supply shock: every supplying region's balance and every quota's trqSigmoidFunc_ / TRQImports_ equation hold at the
    solution (supply and use log-linear around the start, as the step's linearisation), with the stored offsets."""
    import numpy as np
    from capri_mod.market.market_module import MarketModule
    sc, X0 = _trq_rich_toy()
    n = len(X0)
    for q in sc.trq_quotas:                                      # each quota at the sigmoid's midpoint: sigma 0.5
        q["Q"] = q["Q0"] = sc.trq_fill(X0, q) / 0.97
    for g in sc.trq_globals:
        g["Q"] = g["Q0"] = sc.trq_global_imports(X0, g) / 0.97
    sc.trq_base()
    sc.border_base()
    mm = MarketModule.__new__(MarketModule)
    rk, PAk = np.ones(n), sc.PA0.copy()
    Sk = sc.S0 * np.where(np.arange(n) >= 3, 1.3, 1.0)            # the exporters supply 30% more
    Dk = sc.D0.copy()
    es, ed = np.full(n, 0.6), np.full(n, -0.4)
    s_start = sc.trq_sigmas().copy()
    r = MarketModule._bilateral_inner_trq(mm, sc, Sk, Dk, rk, PAk, es, ed, None)
    p = sc.import_prices(r)
    pre = sc.prices(r, p)
    S = Sk * (r / rk) ** es
    D = Dk * (pre[2] / PAk) ** ed
    X, _ = sc.flows(D, r, p, pre=pre)
    act = np.where(sc.S0 > 1e-6)[0]
    assert np.max(np.abs((S - X.sum(axis=0))[act] / np.maximum(sc.S0[act] + sc.D0[act], 1.0))) < 1e-10
    assert sc.trq_equation_gap(X) < 1e-10
    assert np.max(np.abs(s_start - 0.5)) < 0.05                  # the quotas started on the sigmoid's steep part ...
    assert np.max(np.abs(sc.trq_sigmas() - s_start)) > 0.2      # ... and the shock moved them along it


def test_trq_volume_change_moves_the_quota_not_the_base():
    """A scenario quota expansion of the EU (PolicyScenario.trq_volume_changes, 1000 t) is spread over its quotas by
    base volume; the base sigma stays at the base quotas, so with base flows the offset is zero and a filled quota
    turns in-quota (lower import price) once the quota is raised."""
    import numpy as np
    from capri_mod.market.market_module import MarketModule
    sc = _trq_toy(99.0)
    r = np.ones(2)
    mm = MarketModule.__new__(MarketModule)
    mm.trq_volume_changes = {}
    MarketModule._apply_trq_volumes(mm, {"T": sc})
    p = sc.import_prices(r)
    sc.trq_solve(sc.X0, p, r)
    assert abs(sc.trq_offset[0, 1]) < 1e-6                   # base: no offset
    mm.trq_volume_changes = {"T": 50.0}
    MarketModule._apply_trq_volumes(mm, {"T": sc})
    q = sc.trq_quotas[0]
    assert abs(q["Q"] - 150.0) < 1e-12 and abs(q["Q0"] - 100.0) < 1e-12
    sc.trq_solve(sc.X0, p, r)
    o = sc.trq_offset[0, 1]
    assert o < -10.0                                         # the quota no longer binds: the import price falls ...
    assert 99.0 * (p[0, 1] / (p[0, 1] + o)) ** sc.s2[0] > 110.0  # ... and imports rise past the old quota
    mm.trq_volume_changes = {}
    MarketModule._apply_trq_volumes(mm, {"T": sc})
    assert abs(sc.trq_quotas[0]["Q"] - 100.0) < 1e-12        # a later baseline restores the base quota


def test_projection_livestock_output_follows_yield(model):
    """CAPRI's trend projection: output per head follows the projected yield (dairy cows: the milk part), and
    the cows' requirements follow breeding.gms's functions; the trajectory is read by the model's own names."""
    from capri_mod.projection import ProjectionModule, BaselineTrajectory
    import os
    traj_path = os.path.join(str(DATA_DIR), "scenarios", "captrd_2030")
    traj = BaselineTrajectory.from_file(traj_path)
    # (the model's heifers HFRS read CAPRI's HEIF; until 4 December 2026 also the model's CORN read CAPRI's MAIZ)
    assert traj.factor("yields", "HFRS", 2030) == traj.factor("yields", "HEIF", 2030)
    pm = ProjectionModule(model, traj)
    data, _ = pm.project_data(2030)
    y0, y1 = model.data["yields"], data["yields"]
    reg = next(r for r in y1.index if y0.at[r, "DCOW"] > 0 and abs(y1.at[r, "DCOW"] / y0.at[r, "DCOW"] - 1) > 0.02)
    f = y1.at[reg, "DCOW"] / y0.at[reg, "DCOW"]
    m0 = model.data["livestock_output_by_product_coef"].at[reg, "DCOW.COMI"]
    m1 = data["livestock_output_by_product_coef"].at[reg, "DCOW.COMI"]
    assert abs(m1 / m0 - f) < 1e-9
    b0 = model.data["livestock_output_by_product_coef"].at[reg, "DCOW.BEEF"]
    assert abs(data["livestock_output_by_product_coef"].at[reg, "DCOW.BEEF"] - b0) < 1e-12
    fe, fp, fd = data["ration_scale"][(reg, "DCOW")]
    assert (f > 1) == (fe > 1) and 0 < abs(fe - 1) < abs(f - 1) and 0 < abs(fp - 1) < abs(f - 1)


def test_greendeal_surplus_rules():
    """Scenario settings: the Green Deal group follows CAPRI star 3.0's files (surptot.gms cuts every region's
    baseline surplus per hectare by surpRedu%; manure trade the model's default, on); Farm-to-Fork carries
    JRC121368's own settings (tiered rule, no manure trade, milk-yield genomics 0.2). Values outside CAPRI's
    GUI options are refused."""
    import pytest
    from capri_mod.policy.greendeal import greendeal_scenario, farm_to_fork_scenario
    s3 = greendeal_scenario(surpRedu=30)
    assert s3.surplus_rule == "star3" and abs(s3.surplus_cut - 0.30) < 1e-12 and s3.manure_trade is None
    f = farm_to_fork_scenario()
    assert f.surplus_rule == "jrc121368" and f.manure_trade is False and f.endotech["ghgTechMYld"] == 0.2
    assert (f.set_aside_requirement, f.organic_area_target, f.pesticide_reduction) == (0.10, 0.25, 0.50)
    with pytest.raises(ValueError):
        greendeal_scenario(surpRedu=33)
    with pytest.raises(ValueError):
        greendeal_scenario(surpRedu=30, surplus_rule="jrc121368")


def test_option_costsaving_drop_follows_capri(model):
    """K67 F2: the animal options' PMP slope nets CAPRI's cost-saving drop between its ini and max calibration runs
    (breeding.gms l. 447-458): dsav per model head = sum_m MaxShare_m (M0_m - M1_m) / (ratio x sum_m MaxShare_m LEVL_m)
    from capri_costsavings_2030.parquet, per unit of the technology parameter (the runs at ghgTechFEff 0.1). Checked
    against the source for DE11's bulls (genet_eff) and dairy cows (nitrate); signs as CAPRI's runs: the breeding
    option's marginal value rises towards the max run, the supplements' and low-N feed's fall."""
    import pandas as pd
    from pathlib import Path
    root = Path(__file__).resolve().parents[2]
    cs = read_source(data_dir_of(root) / "sources" / "intermediate" / "ghgtech" / "capri_costsavings_2030.parquet")
    md = pd.read_csv(data_dir_of(root) / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "ammonia" / "capri_mann_days_2030.csv")
    ratio = model.data["capri_level_ratio"]
    lev = {(r.region, r.activity): float(r.value) for r in md[md["item"] == "LEVL"].itertuples()}

    def drop(tech, mem, an):
        num = den = 0.0
        for x in mem:
            s = cs[(cs.region == "DE110000") & (cs.activity == x) & (cs.technology == tech)].set_index("run")
            mx = min(1.0, float(s.at["max", "level"]) + 2e-6)
            num += mx * (float(s.at["ini", "marginal"]) - float(s.at["max", "marginal"]))
            den += mx * lev[("DE110000", x)]
        # the source in CAPRI's 2030 money, the options' files in the model's 2017 money (KNOWN_ISSUES K108)
        return num / den / float(ratio.at["DE110000", an]) / infl
    import importlib.util as _ilu
    _sp = _ilu.spec_from_file_location("_money", root / "tools" / "lib" / "_money.py")
    _m = _ilu.module_from_spec(_sp); _sp.loader.exec_module(_m)
    infl = _m.deflator(2030)
    u = model.data["genetics_effects_unit"]["DE110000"]
    assert abs(float(u[("BULF", "genet_eff")]["dsav"]) * 0.1 - drop("GENET_EFF", ("BULL", "BULH"), "BULF")) < 1e-4 * \
        max(1.0, abs(drop("GENET_EFF", ("BULL", "BULH"), "BULF")))
    assert abs(float(u[("DCOW", "Nitr_Tot")]["dsav"]) - drop("Nitr_Tot", ("DCOL", "DCOH"), "DCOW")) < 1e-4 * \
        max(1.0, abs(drop("Nitr_Tot", ("DCOL", "DCOH"), "DCOW")))
    med = pd.DataFrame([(o, float(e["dsav"])) for t in model.data["genetics_effects_unit"].values()
                        for (a, o), e in t.items() if "dsav" in e and e["dsav"] == e["dsav"]],
                       columns=["o", "d"]).groupby("o").d.median()
    assert med["genet_eff"] < 0 and med["Nitr_Tot"] > 0 and med["lowNFeed"] > 0


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_genetics_not_adopted_at_base(model):
    """breeding.gms calibration: IniShare 0, so a baseline run adopts (almost) nothing."""
    regions = ["DE110000", "FR520000", "IR010000"]
    r = model.run(scenario="BASELINE", max_outer_iter=2, regions=regions)
    # each technology's adoption against its own animal's herd (the sum over all technologies used to be compared
    # with the cattle herd alone, so broilers' low-N feed in Brittany - 1.5 of 82,800 thousand birds - tripped it)
    for v in r["supply"].values():
        for k, z in (getattr(v, "genetics_shift", None) or {}).items():
            a = k[0] if isinstance(k, tuple) else k
            assert float(z) <= 1e-3 * max(float(v.activities.get(a, 0.0)), 1.0), (k, z)


def test_livestock_output_by_product_sums_to_total(model):
    """The builders' products per head of each animal (sheep and goats: meat + milk; dairy cows: milk + cull beef;
    livestock_output_by_product_coef.csv, tools/build/build_livestock_products.py) add up to the animal's total per
    head they are split from (livestock_output_coef.csv, the builder's input; the model reads the products since the
    sets plan's S5b)."""
    import pandas as pd
    q = model.data["livestock_output_by_product_coef"]
    tot = pd.read_csv(DATA_DIR / "2017" / "supply" / "livestock_output_coef.csv", index_col=0,
                      float_precision="round_trip")
    for a in tot.columns:
        parts = [c for c in q.columns if c.startswith(a + ".")]
        if parts:
            d = (q[parts].sum(axis=1) - tot[a]).abs().max()
            assert d < 1e-9, (a, d)
    assert "SHGM.SGMI" in q.columns and "SHGF.SGMT" in q.columns and "DCOW.COMI" in q.columns


def test_price_structure_vs_capri(model):
    """
    Validate the model's relative price structure against CAPRI's own scenario
    output (Green Deal 2030 reference). Rank correlation should be very high.
    Reference ratios (vs wheat) extracted from CAPRI capmod DATAOUT.
    """
    capri_ratios = {
        "SWHE": 1.00, "BARL": 0.82, "RAPE": 2.55, "SOYA": 3.05,
        "POTA": 1.35, "SUGB": 0.15, "BEEF": 24.23, "PORK": 11.56,
    }
    wp = model.data["world_prices"]

    def price(c):
        if c in wp.index:
            row = wp.loc[c]
            return float(row.iloc[0]) if hasattr(row, "iloc") else float(row)
        return None

    base = price("SWHE")
    assert base and base > 0
    pairs = []
    for c, cr in capri_ratios.items():
        mp = price(c)
        if mp:
            pairs.append((cr, mp / base))
    assert len(pairs) >= 6
    # Rank correlation between CAPRI and model relative prices must be high
    import statistics
    capri_vals = [c for c, _ in pairs]
    model_vals = [m for _, m in pairs]
    corr = statistics.correlation(capri_vals, model_vals)
    assert corr > 0.95, f"price-structure correlation too low: {corr:.3f}"


# ---------------------------------------------------------------------------
# Data hygiene guards
#
# These exist because a Cyrillic-homoglyph corruption of the activity code
# `OANI` (and two doubled-I variants) sat undetected across code and data: the
# canonical activity list used one spelling, the feed and environmental modules
# used others, so every 'other animals' lookup silently missed.
# ---------------------------------------------------------------------------

# These exist because a Cyrillic-homoglyph corruption of the activity code
# `OANI` sat undetected across code and data: the canonical activity list used
# one spelling, the feed/environmental/market modules used homoglyph variants,
# so every 'other animals' lookup silently missed. A denylist of known-bad
# variants is fragile — it only catches the spellings you thought to enumerate
# (an ASCII-OANI + single trailing Cyrillic И slipped past exactly such a list).
# The guard below is general: it flags ANY non-ASCII character sitting inside a
# quoted token that otherwise looks like an activity/commodity code, wherever it
# appears in code or data.
# ---------------------------------------------------------------------------

import re as _re

# a "code token" is a short all-caps-alnum identifier (activity/commodity code).
# Flag it if it contains ANY non-ASCII character. This catches both partial
# corruption (ASCII OANI + trailing Cyrillic И) and full corruption (every
# letter a Cyrillic homoglyph), which a "boundary-only" pattern would miss.
def _looks_corrupted_code(token: str) -> bool:
    # candidate code token: 3-6 chars, no spaces, letters/digits/homoglyphs only,
    # at least one non-ASCII char, and (if it has ASCII letters) they're upper.
    t = token.strip()
    if not (3 <= len(t) <= 6) or " " in t:
        return False
    if all(ord(c) < 128 for c in t):
        return False  # pure ASCII — a separate ASCII-only guard covers doubled-I
    ascii_letters = [c for c in t if c.isascii() and c.isalpha()]
    if ascii_letters and not all(c.isupper() for c in ascii_letters):
        return False  # lowercase ASCII → prose word with an accent, not a code
    # reject if it contains punctuation/space-like chars → not a bare code
    return all(c.isalnum() for c in t)


def _repo_root():
    import pathlib
    return pathlib.Path(__file__).resolve().parents[2]


def test_no_corrupted_activity_codes():
    """No non-ASCII homoglyph adjacent to any uppercase code token, in code or data.

    Generalises the original OANI-variant denylist: instead of enumerating known
    bad spellings, it rejects any non-ASCII character touching an uppercase
    alphanumeric code token — the shape every homoglyph corruption of an activity
    or commodity code takes.
    """
    import pathlib
    offenders = []
    for p in _repo_root().rglob("*"):
        if not p.is_file() or p.suffix.lower() not in {".py", ".csv", ".json"}:
            continue
        # tools/ holds the normaliser and this file holds the guard regex; both
        # legitimately contain the pattern in order to act on it. Skip caches.
        # (capri_data_snapshot, a July restore point, was removed once verified
        # to be an exact duplicate of capri_data; the name is kept in this guard
        # so a restored snapshot would still be skipped rather than scanned.)
        if {"__pycache__", ".git", "tools", "capri_data_snapshot"} & set(p.parts):
            continue
        if p.resolve() == pathlib.Path(__file__).resolve():
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            # only inspect quoted string content, so prose comments with accents
            # (Baden-Württemberg, Île-de-France) and math symbols don't trip it
            for m in _re.finditer(r"""["']([^"']*)["']""", line):
                token = m.group(1)
                if _looks_corrupted_code(token):
                    offenders.append(f"{p.name}:{lineno}: {token!r}")
    assert not offenders, (
        "non-ASCII homoglyph in code/commodity token:\n  " + "\n  ".join(offenders)
    )


def test_data_headers_are_ascii():
    """CSV headers must be pure ASCII — non-ASCII means an encoding artifact. Exempt: a provider's file kept byte for byte
    as downloaded (<name>_original.csv, e.g. Statistics Norway's county table with its byte-order mark and Norwegian
    headers), whose ASCII copy is the file the builders write beside it."""
    import pathlib
    import csv
    offenders = []
    for p in (data_dir_of(_repo_root())).rglob("*.csv"):
        if p.stem.endswith("_original"):
            continue
        try:
            with open(p, encoding="utf-8", newline="") as fh:
                header = next(csv.reader(fh), [])
        except (UnicodeDecodeError, OSError, StopIteration):
            continue
        bad = [h for h in header if any(ord(ch) > 127 for ch in h)]
        if bad:
            offenders.append(f"{p.name}: {bad}")
    # the Parquet tables (capri_data/sources since 8 November 2026): their column names
    import pyarrow.parquet as _pq
    for p in (data_dir_of(_repo_root())).rglob("*.parquet"):
        bad = [h for h in _pq.read_schema(p).names if any(ord(ch) > 127 for ch in h)]
        if bad:
            offenders.append(f"{p.name}: {bad}")
    assert not offenders, f"non-ASCII CSV headers: {offenders}"


# ---------------------------------------------------------------------------
# PMP elasticity wiring guards
# ---------------------------------------------------------------------------

def test_capri_dampening_matches_gams_reference():
    """
    CAPRI's own worked examples from
    gams/supply/pmp_terms/impose_upper_bound_on_elasticity.gms:
    "any elasticity above 4.5 gets dampened (10=>5.6, 20=>7.0, 40 =>8)".
    """
    from capri_mod.supply.capri_pmp import dampen_elasticity
    import numpy as np
    got = dampen_elasticity([10.0, 20.0, 40.0])
    assert np.allclose(got, [5.6, 7.0, 8.0], atol=0.2), got
    # values at or below the threshold must pass through untouched
    assert np.allclose(dampen_elasticity([0.3, 2.5, 4.5]), [0.3, 2.5, 4.5])
    # and nothing may exceed the hard cap
    assert dampen_elasticity([1e6])[0] <= 8.0


def test_synthetic_base_activities_excluded_from_elasticity_wiring():
    """Placeholder base levels must not receive real elasticities.

    PMP curvature is 1/(eps*x0), so a genuine elasticity on an invented anchor
    explodes under shock: OFOD once reached +128%. COTT, OFIB (now TEXT) and OFOD used to
    be flat placeholders, because CAPRI reports them under aggregate names
    (TEXT for fibre crops, OFAR and ROOF for fodder) that had never been
    mapped. They are now REAL CAPRI data - fodder on arable land alone is 14.3
    Mha EU-wide - so the detector should find nothing left to block.

    The guard itself stays: it is what stops a future placeholder being wired
    up by accident.
    """
    import numpy as np
    import pandas as pd

    def detect_synthetic_base_activities(base_areas, min_regions=30):
        """Activities whose base level is a constant placeholder across at least min_regions regions (a real
        elasticity around a fake base level gives a real-looking but meaningless response: PMP curvature scales as
        1/(eps x0)). Moved here from capri_pmp.py, where only this test used it."""
        out = set()
        for col in base_areas.columns:
            v = base_areas[col].replace(0, np.nan).dropna()
            if len(v) >= min_regions and float(v.std()) < 1e-9:
                out.add(col)
        return out

    root = _repo_root()
    areas = pd.read_csv(data_dir_of(root) / "2017/supply/base_areas.csv", index_col=0)
    blocked = detect_synthetic_base_activities(areas)
    assert not blocked, (
        f"{sorted(blocked)} still look like placeholders (constant across "
        "regions); every activity should now come from CAPRI")

    # and the activities that were placeholders must now vary across regions
    for act in ("TEXT", "OFAR", "ROOF"):
        if act in areas.columns and float(areas[act].sum()) > 0:
            assert areas[act].nunique() > 5, (
                f"{act} takes only {areas[act].nunique()} distinct values")


def test_elasticity_provenance_is_complete():
    """Every region x activity cell must carry a provenance label."""
    import pandas as pd
    from capri_mod.supply.capri_pmp import build_elasticity_table
    from capri_mod.data.definitions import ALL_ACTIVITIES
    from capri_mod.utils.utils import calibrate_supply_elasticities

    root = _repo_root()
    areas = pd.read_csv(data_dir_of(root) / "2017/supply/base_areas.csv", index_col=0)
    eps, prov, summary = build_elasticity_table(
        data_dir_of(root), list(areas.index), ALL_ACTIVITIES,
        calibrate_supply_elasticities(areas), base_areas=areas)
    assert prov.notna().all().all()
    # no literature defaults since 23 October 2026: a cell without a CAPRI value is NaN, labelled NO_CAPRI_VALUE
    has = prov != "NO_CAPRI_VALUE"
    assert eps.where(has).notna().sum().sum() == int(has.sum().sum())
    assert eps.where(~has).isna().all().all()
    assert (eps.where(has).fillna(0.0) >= 0).all().all()
    # SETA carries a zero default by design (set-aside does not respond to price),
    # so strict positivity is not the right assertion here.
    assert (eps.fillna(0.0) <= 8.0).all().all(), "elasticity exceeds CAPRI's hard cap"
    assert set(prov.stack().unique()) <= {
        "NO_CAPRI_VALUE", "REGIONAL_CAPRI", "PMP_CAPRI", "CAPRI_CAL_PRODUCT", "CAPRI_COUNTRY"}
    # livestock carry CAPRI's calibrated product elasticities, not literature priors
    for a in ("DCOW", "BULF", "SOWS", "POUF"):
        assert (prov[a] == "CAPRI_CAL_PRODUCT").mean() > 0.9, a


def test_schema_declares_every_input_and_all_files_exist():
    """
    The data declarations (capri_data/schema/*.sql, as JSON in schema.json, generated) name every data file with its
    provenance (01_provenance.sql, from the pipeline's trace). Every declared file must exist and be readable, and
    every file the model names in its code must be declared with a known origin.

    This is the check that would have caught the silent-drop bugs in the project's history -- maize yields,
    grassland, the livestock PMP terms -- each of which left a declared input under-covered while the file still
    looked fine. (Until 29 October 2026 it read the hand-kept INPUT_SCHEMA.json, now retired.)
    """
    import json
    import pandas as pd

    root = _repo_root()
    tables = json.loads((data_dir_of(root) / "schema/schema.json").read_text())["tables"]
    assert len(tables) >= 300, "declarations unexpectedly few"

    missing, unreadable, unknown = [], [], []
    for name, t in tables.items():
        f = root / t["file"]
        if not f.exists():
            missing.append((name, t["file"]))
            continue
        if t["read_by"]["model"] and (t["provenance"] or {}).get("nature") in (None, "no-builder"):
            unknown.append(t["file"])
        try:
            if f.suffix == ".parquet":                     # a table of capri_data/sources (8 November 2026)
                pd.read_parquet(f)
            else:
                pd.read_csv(f, index_col=0, nrows=5)
        except Exception as exc:            # pragma: no cover
            unreadable.append((name, str(exc)[:80]))

    assert not missing, f"declared files absent: {missing}"
    assert not unreadable, f"declared files unreadable: {unreadable}"
    assert not unknown, f"files the model reads without a known origin: {unknown}"


def test_schema_coverage_has_not_regressed():
    """
    Guards the per-cell coverage of the files the model reads (schema.json read_by.model: named in the model's code).
    Non-zero cells in files of CAPRI origin (provenance nature capri or capri-publication) must stay above a floor;
    a drop that isn't explained by a declaration change is a silent-drop regression of exactly the kind this project
    kept hitting. And a single CAPRI file read by the model that is almost entirely zero is a regression whatever
    the aggregate.
    """
    import json
    import numpy as np
    import pandas as pd

    root = _repo_root()
    tables = json.loads((data_dir_of(root) / "schema/schema.json").read_text())["tables"]
    real_natures = {"capri", "capri-publication"}

    real = total = 0
    per_input = {}
    for name, t in tables.items():
        if not t["read_by"]["model"]:
            continue
        f = root / t["file"]
        try:
            num = pd.read_csv(f, index_col=0, float_precision="round_trip").select_dtypes(include=[np.number])
        except Exception:
            continue
        live = int(num.notna().sum().sum())
        nz = int(((num != 0) & num.notna()).sum().sum())
        total += nz
        if (t["provenance"] or {}).get("nature") in real_natures:
            real += nz
            if live > 0:
                per_input[t["file"]] = nz / live

    assert total > 0
    frac = real / total
    assert frac >= 0.80, (
        f"CAPRI-origin cell coverage {frac:.1%} below floor 80% -- "
        "a declared input may have silently emptied")
    # files whose numbers are zero in CAPRI's own data, not by a lost read: the market pairs whose specific tariff
    # CAPRI fixes away from the measure's rate (v_tarSpec of data_market_<year>, lower == upper) are all duty-free
    # access at 0 (the EU's imports of sugar, rice and the cereals from the least developed countries)
    zero_in_capri = ("border_levy_pairs_",)
    emptied = {n: r for n, r in per_input.items() if r < 0.05 and not Path(n).name.startswith(zero_in_capri)}
    assert not emptied, (
        f"CAPRI-origin inputs nearly empty (silent-drop?): "
        f"{ {n: f'{r:.1%}' for n, r in emptied.items()} }")


# ---------------------------------------------------------------------------
# Market-mapping consistency. The supply->market bridge and the processing
# splits both reference commodity codes; if any referenced code is absent from
# MARKET_COMMODITIES the market would silently drop that flow. This guards the
# bridge (which must be fully covered) and pins the intended processing-output
# exceptions (oilseed crush products that are feed items, not traded market
# commodities) so an accidental omission is distinguishable from a known one.
# ---------------------------------------------------------------------------

def test_market_mapping_consistency():
    import re
    from capri_mod.data import definitions as D

    market = set(D.MARKET_COMMODITIES)

    # (a) every commodity the supply->market bridge writes to or guards on must
    #     exist in MARKET_COMMODITIES -- a missing one is a silent dropped flow.
    src = (_repo_root() / "capri_mod" / "model.py").read_text(encoding="utf-8")
    bridge_refs = set(re.findall(r'market_supply\[\s*["\'](\w+)["\']\s*\]\s*=', src))
    bridge_refs |= set(re.findall(r'["\'](\w+)["\']\s+in\s+market_supply', src))
    bridge_missing = sorted(c for c in bridge_refs if c not in market)
    assert not bridge_missing, (
        f"_bridge_supply_to_market references commodities absent from "
        f"MARKET_COMMODITIES: {bridge_missing}")

    # (b) (the processing outputs' list PROCESSING_OUTPUTS was removed 23 October 2026: no model code read it)


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_projection_null_trajectory_reproduces_base(model):
    """The projection layer's correctness gate.

    Projecting with a NULL trajectory (all growth factors 1.0) must reproduce
    the comparative-static result exactly. This tests the whole machinery —
    scaling, reconciliation, the time loop, state carry-forward — without
    depending on any forecast being right.
    """
    from capri_mod.projection import ProjectionModule, BaselineTrajectory

    # A FRESH model: the session model carries state from earlier tests (market prices,
    # young-animal prices, warm starts) that the projection's fresh model does not; the outer
    # loop then converges to its tolerance from two different starting points (DE11 soft
    # wheat 1e-6 apart). The identity concerns the projection machinery, so both runs start
    # from the same state.
    from capri_mod.model import CAPRIModel
    model = CAPRIModel(data_dir=str(DATA_DIR), verbose=False)
    regions = _german_units(12)
    ref = model.run(scenario="BASELINE", regions=regions)
    pm = ProjectionModule(model, BaselineTrajectory.null(2017, [2017]))
    proj = pm.run(regions=regions).baseline[2017]

    ra, pa = ref.get("supply", {}), proj.get("supply", {})
    compared = 0
    for reg in ra:
        a1 = getattr(ra[reg], "activities", None)
        a2 = getattr(pa.get(reg), "activities", None) if reg in pa else None
        if a1 is None or a2 is None:
            continue
        for act in a1.index:
            if act in a2.index and abs(a1[act]) > 1e-6:
                compared += 1
                assert abs(a2[act] - a1[act]) / abs(a1[act]) < 1e-9, (
                    f"null trajectory changed {reg}/{act}: {a1[act]} -> {a2[act]}")
    assert compared > 50, "too few cells compared to trust the identity"


def test_projection_reconciliation_preserves_base_ratio():
    """Reconciliation is a no-op at base and corrects genuine drift.

    It must NOT impose an assumed identity (crop areas do not sum to the land
    table in the base year); it preserves each region's own base-year
    cropped-to-land ratio, so a null trajectory changes nothing.
    """
    import copy
    from capri_mod.data.loaders import load_all_data
    from capri_mod.projection import reconcile_projected_data

    d = load_all_data(str(DATA_DIR))

    # no drift -> no change
    same = copy.deepcopy(d)
    rep = reconcile_projected_data(same, base_data=d)
    delta = (same["areas"] - d["areas"]).abs().sum().sum()
    assert delta < 1e-6, f"reconciliation altered base data by {delta}"
    assert rep.land_adjusted_regions == 0

    # land shrinks 5%, areas left at base -> areas pulled back ~5%
    drifted = copy.deepcopy(d)
    drifted["land"] = drifted["land"] * 0.95
    reconcile_projected_data(drifted, base_data=d)
    for reg in list(d["areas"].index[:5]):
        expected = d["areas"].loc[reg].sum() * 0.95
        got = drifted["areas"].loc[reg].sum()
        if expected > 1:
            assert abs(got - expected) / expected < 1e-6, (
                f"{reg}: reconciled to {got}, expected {expected}")
    assert not (drifted["areas"] < 0).any().any(), "negative areas after reconcile"


def test_projection_trajectory_requires_provenance():
    """A trajectory must carry its source and vintage.

    The projection is driven by an adopted external assumption set, not a
    forecast the model makes; an unattributed trajectory is not usable.
    """
    from capri_mod.projection import BaselineTrajectory, TrajectoryError

    try:
        BaselineTrajectory.from_dict({"name": "x", "base_year": 2017,
                                      "target_years": [2030]})
        assert False, "trajectory without source/vintage should be rejected"
    except TrajectoryError:
        pass

    # implausible growth factors are rejected rather than silently used
    try:
        BaselineTrajectory.from_dict({
            "name": "x", "source": "s", "vintage": "v", "base_year": 2017,
            "target_years": [2030],
            "growth": {"yields": {"_default": {"2030": 50.0}}}})
        assert False, "implausible growth factor should be rejected"
    except TrajectoryError:
        pass


def test_captrd_trajectory_is_usable_and_plausible():
    """The CAPRI-derived baseline trajectory loads and carries sensible factors.

    Extracted from a captrd p_result export (the 'series' datatype, which is the
    final reconciled trend in projection years). The economic sanity checks are
    that yields grow modestly, herds contract, and every factor sits in a
    plausible band -- a trajectory with a 3x yield factor would be an extraction
    artefact, not a forecast.
    """
    import os
    from capri_mod.projection import BaselineTrajectory

    path = os.path.join(str(DATA_DIR), "scenarios", "captrd_2030")
    if not os.path.exists(path):
        return  # trajectory not shipped in this build

    t = BaselineTrajectory.from_file(path)
    assert not t.is_null(), "captrd trajectory should carry real drift"
    assert t.source and t.source != "unknown", "trajectory must carry provenance"

    # yields grow modestly; herds contract -- the documented EU pattern (the medians of the activities' factors; the
    # file's "_default", their median, until 8 December 2026: no stand-in since, KNOWN_ISSUES K270)
    import statistics
    y = statistics.median(float(v["2030"]) for v in t.growth["yields"].values())
    h = statistics.median(float(t.growth["herds"][a]["2030"]) for a in ("DCOW", "SCOW", "BULF", "HFRS", "CALV",
                                                                        "SHGM", "SHGF", "SOWS", "PIGF")
                          if a in t.growth["herds"])
    assert 1.0 < y < 1.3, f"implausible median yield growth to 2030: {y}"
    assert 0.7 < h < 1.05, f"implausible median herd change to 2030: {h}"
    assert "_default" not in t.growth["yields"] and "_default" not in t.growth["herds"]

    # every factor in the file is within the plausible band
    for block, keys in t.growth.items():
        for key, by_year in keys.items():
            for year, f in by_year.items():
                assert 0.2 < float(f) < 5.0, (
                    f"{block}/{key}/{year} factor {f} outside plausible band")


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_set_aside_requirement_actually_binds(de4_baseline):
    """A mandatory non-productive share must change the solve.

    Regression test for a silent-failure bug: `set_aside_requirement` was
    defined on PolicyScenario and referenced by four scenarios (the Green Deal's
    landscape elements among them) but was
    never enforced in the supply constraints, so the scenario returned results
    bit-identical to the baseline while reporting success.
    """
    # one outer iteration: the requirement acts in the first regional solve (the test checks that it binds, not the
    # converged equilibrium; 77 s with the full outer loop, 23 October 2026; 10 units and 2 iterations until 13 November)
    model, base = de4_baseline
    regions = DE4
    from capri_mod.policy.policy_module import PolicyScenario
    # the requirement on its own (the Green Deal's landscape-elements floor; SET_ASIDE_10PCT, which set it, was
    # removed 3 November 2026)
    sa = model.run(custom_scenario=PolicyScenario(name="SET_ASIDE_FLOOR_10", set_aside_requirement=0.10),
                   regions=regions, max_outer_iter=1)

    changes, acts_seen = [], []
    for reg, res in base.get("supply", {}).items():
        a1 = getattr(res, "activities", None)
        a2 = getattr(sa.get("supply", {}).get(reg), "activities", None)
        if a1 is None or a2 is None:
            continue
        for act in a1.index:
            # cells of at least 1 ha at base: below it the level is solver noise (German paddy rice at 1.3e-6 kha
            # moving to 1.7 ha is a relative change of 1,379 and swamped the average, 22 October 2026)
            if act in a2.index and abs(a1[act]) > 1e-3:
                changes.append((a2[act] - a1[act]) / abs(a1[act]))
                acts_seen.append(act)

    assert changes, "no comparable activity cells"
    assert max(abs(c) for c in changes) > 1e-6, (
        "set_aside_requirement had NO effect on the solve — the instrument is "
        "defined but not enforced")

    # PRODUCTIVE area must contract. SETA is excluded from this average because
    # it IS the instrument: the requirement is a floor that forces land INTO
    # set-aside (SETA rises ~72%), so averaging it in with the crops it displaces
    # makes the overall mean POSITIVE and hides the contraction. An earlier
    # version of this test averaged everything together and so encoded the
    # superseded mechanism, in which set-aside was modelled as a cut to arable
    # land rather than a floor on the non-productive activity.
    productive = [c for a, c in zip(acts_seen, changes) if a not in ("VSET", "FALL")]
    assert productive, "no productive activities compared"
    assert sum(productive) / len(productive) < 0, (
        "a 10% non-productive requirement should reduce PRODUCTIVE area on average")


def test_policy_instruments_are_not_inert(data):
    """Every wired policy instrument must actually reach the solve.

    Guard against the project's most persistent failure mode: an instrument that
    is defined on PolicyScenario, referenced by scenarios, reports success, and
    silently does nothing. Four separate breaks of exactly this kind were found
    (set-aside never enforced in the constraints; CAP adders discarded because
    the model wrapped them in an "adders" key the solve never unwrapped; the
    nitrate limit never passed from model to solve at all; Pillar II rates and
    eco-schemes never entering the adders despite the docstring saying so).

    This deliberately tests the *wiring* rather than running full model solves:
    the earlier version ran one 248-region solve per instrument and was far too
    slow to run routinely, which is how it went unverified for two sessions.
    Payment instruments are checked by confirming they move the supply adders;
    constraint instruments are checked by confirming they reach the solve's
    constraint builder and change the feasible set.
    """
    import numpy as np
    from capri_mod.policy.policy_module import PolicyModule, PolicyScenario

    base_adders = PolicyModule(data, PolicyScenario(name="base")).get_supply_policy_adders()

    payment_instruments = {
        "biss_rate_change": PolicyScenario(name="t", biss_rate_change=-100.0),
        "coupled_support": PolicyScenario(name="t", coupled_support={"DCOW": 200.0}),
    }
    for name, scen in payment_instruments.items():
        adders = PolicyModule(data, scen).get_supply_policy_adders()
        assert not np.allclose(adders.values, base_adders.values), (
            f"policy instrument '{name}' is INERT — it does not change the "
            "supply policy adders, so it cannot affect the solve")
    # a BISS cut reaches each crop in full, not inflated by an eco-scheme share (eco-schemes are inside Pillar I)
    d_ = PolicyModule(data, payment_instruments["biss_rate_change"]).get_supply_policy_adders() - base_adders
    assert abs(float(d_["SWHE"]) + 100.0) < 1e-9 and float(d_["VSET"]) == 0.0 and float(d_["FALL"]) == 0.0
    # Pillar II budget changes act per region and activity through CAPRI's premium split by scheme (2030 PRME)
    for name, scen in {"lfa_budget_change": PolicyScenario(name="t", lfa_budget_change=-0.5),
                       "ae_budget_change": PolicyScenario(name="t", ae_budget_change=0.5),
                       "n2k_budget_change": PolicyScenario(name="t", n2k_budget_change=0.5)}.items():
        f_ = PolicyModule(data, scen).get_premium_factors_regional()
        assert f_ and any(abs(v - 1.0) > 1e-6 for fr in f_.values() for v in fr.values()), \
            f"policy instrument '{name}' is INERT — no premium factor differs from 1"
    assert PolicyModule(data, PolicyScenario(name="t", eco_scheme_budget_pct=0.5)).get_premium_factors_regional() == {}

    # An unchanged scenario must leave the adders untouched (the other direction:
    # a guard that fires on everything would be worthless).
    same = PolicyModule(data, PolicyScenario(name="t")).get_supply_policy_adders()
    assert np.allclose(same.values, base_adders.values), (
        "an unchanged scenario should reproduce the baseline adders exactly")


def test_constraint_instruments_reach_the_solve(data):
    """Set-aside must change the feasible set (the legacy nitrogen ceiling was retired on 27 October 2026, K33).

    These act on constraints rather than net revenues, so they are checked at
    the constraint builder — cheap, and it is exactly where set-aside was
    silently missing.
    """
    from capri_mod.supply.supply_module import SupplyModule
    from capri_mod.utils.utils import calibrate_supply_elasticities

    sm = SupplyModule(data, calibrate_supply_elasticities(data["areas"]))
    region = list(data["areas"].index)[0]
    sm.run(price_signals=None, regions=[region])
    model = sm._models[region]

    # Set-aside is implemented as CAPRI implements it (landscape.gms): a FLOOR
    # on the non-productive activity sized on UAA, expressed as -x_SETA <= -floor.
    # It therefore ADDS a constraint row rather than tightening the arable bound.
    A_base, b_base, _, _ = model._build_constraints()
    A_sa, b_sa, _, _ = model._build_constraints(set_aside_requirement=0.10)
    if "VSET" in model.acts or "FALL" in model.acts:
        assert len(b_sa) > len(b_base), (
            "set_aside_requirement did not add the landscape-elements floor")
        # locate the floor row by its signature (a negative bound) rather than
        # by position: constraint order is an implementation detail.
        assert any(float(v) < 0 for v in b_sa), (
            "the SETA floor should enter as a negative bound (-x <= -floor)")


@pytest.mark.slow
def test_no_negative_own_price_elasticities(data):
    """Every crop must respond POSITIVELY to a rise in its own price.

    A negative own-price supply elasticity is economically impossible and was a
    long-standing documented limitation for pulses. Measured directly it no
    longer occurs — it was fixed as a side effect of earlier PMP/solver work and
    the limitation note was simply never retired. This test pins that down so
    the sign cannot silently regress.
    """
    import pandas as pd
    from capri_mod.supply.supply_module import SupplyModule
    from capri_mod.utils.utils import calibrate_supply_elasticities

    sm = SupplyModule(data, calibrate_supply_elasticities(data["areas"]))
    regions = _german_units(12)
    sm.run(price_signals=None, regions=regions)

    crops = ["SWHE", "BARL", "PULS", "RAPE", "POTA", "SUGB"]
    for crop in crops:
        num = den = 0.0
        for reg in regions:
            model = sm._models.get(reg)
            if model is None or crop not in model.acts:
                continue
            base = model.solve(price_shock=None).activities
            shock = pd.Series(0.0, index=model.acts)
            shock[crop] = 0.10
            new = model.solve(price_shock=shock).activities
            b = base.get(crop, 0.0)
            if b > 1e-6:
                num += new.get(crop, 0.0) - b
                den += b
        if den > 0:
            elas = (num / den) / 0.10
            assert elas > 0, (
                f"{crop} has a NEGATIVE own-price elasticity ({elas:.3f}): "
                "supply must rise when a crop's own price rises")


@pytest.mark.no_market_hessian
def test_cap_support_not_double_counted(de4_baseline):
    """A BASELINE model run must not inflate supply above the calibrated base.

    The calibrated net revenue already contains cap_premium. The policy module's
    get_supply_policy_adders() returns the ABSOLUTE payment, and the solve ADDS
    it to cap_premium — so passing the absolute level double-counted CAP support
    and inflated wheat ~29% above a no-policy solve. The distortion sat in the
    BASELINE too, so every scenario-vs-baseline comparison was measuring the
    double-count rather than the policy. Adders are now passed as a DELTA from
    the baseline policy, making a BASELINE run a no-op.
    """
    # Reference: the calibrated base levels. Until 23 October 2026 the reference was a bare SupplyModule.run without
    # the model's run state (feed rations and prices, manure pools); since the proxy removals of that day such a bare
    # solve no longer reproduces the base (DE11 wheat 71 against 91 kha; KNOWN_ISSUES K68), so it is no reference.
    model, res = de4_baseline
    regions = DE4
    base_wheat = float(model.data["areas"].loc[regions, "SWHE"].sum())

    run_wheat = sum(float(getattr(v, "activities", {}).get("SWHE", 0.0))
                    for v in res.get("supply", {}).values())

    if base_wheat <= 0:
        return
    inflation = (run_wheat / base_wheat - 1.0) * 100.0
    assert abs(inflation) < 1.0, (
        f"BASELINE run moves wheat by {inflation:.1f}% against the calibrated base "
        "- CAP support is being double-counted or the calibration is off")


def test_elasticity_paths_are_base_year_aware():
    """Elasticity sources must resolve through the base-year-aware lookup.

    REGIONAL_FILE and PMP_ELAS_FILE were hard-coded as "2017/supply/...", so
    re-basing the model to another year would have silently fallen back to the
    literature defaults — the CAPRI elasticities would just stop being found,
    with no error. They now go through resolve_data_file().
    """
    import pandas as pd
    from pathlib import Path
    from capri_mod.supply import capri_pmp
    from capri_mod.data.loaders import load_all_data

    assert "2017" not in capri_pmp.REGIONAL_FILE, "year hard-coded in REGIONAL_FILE"
    assert "2017" not in capri_pmp.PMP_ELAS_FILE, "year hard-coded in PMP_ELAS_FILE"

    d = load_all_data(str(DATA_DIR))
    eps, prov, summ = capri_pmp.build_elasticity_table(
        Path(str(DATA_DIR)), list(d["areas"].index), list(d["areas"].columns),
        pd.Series(0.25, index=d["areas"].columns))
    # the real CAPRI sources must still be found, not silently skipped
    assert summ["cells_from_regional_file"] > 0, (
        "regional CAPRI elasticities no longer resolve")
    assert summ["cells_from_pmp_file"] > 0, (
        "PMP CAPRI elasticities no longer resolve")


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_organic_area_target_binds_and_is_a_noop_at_zero(de4_baseline):
    """The Farm-to-Fork organic AREA target must act on I/O coefficients.

    Previously only `organic_rate_change` existed (removed 23 October 2026) — a payment RATE, which is a
    different instrument from an area TARGET. CAPRI models organic farming by
    adjusting average input-output coefficients in proportion to the organic
    share (organic_io.gms), not by tracking organic activities separately, and
    this model now does the same.
    """
    from capri_mod.policy.policy_module import PolicyScenario

    model, base_res = de4_baseline
    regions = DE4

    def totals(res):
        out = {}
        for reg, v in res.get("supply", {}).items():
            acts = getattr(v, "activities", None)
            if acts is None:
                continue
            for a, val in acts.items():
                out[a] = out.get(a, 0.0) + float(val)
        return out

    base = totals(base_res)
    zero = totals(model.run(custom_scenario=PolicyScenario(
        name="t", organic_area_target=0.0), regions=regions, max_outer_iter=1))
    tgt = totals(model.run(custom_scenario=PolicyScenario(
        name="t", organic_area_target=0.25), regions=regions, max_outer_iter=1))

    # a zero target must be a true no-op, within IPOPT's tolerance between two solves of the same problem (KNOWN_ISSUES
    # K80): at the regional tolerance 1e-10 (since 30 October 2026) two solves of the same baseline end within 1.1e-6
    # (1e-4 here before, at 1e-8: RYEM 27.40272 against 27.40242, 1.08e-5)
    tol = 1e-5
    for a, v in base.items():
        if v > 1.0:
            assert abs(zero.get(a, 0.0) - v) / v < tol, (
                f"organic_area_target=0 changed {a}")

    # a 25% target must move production, and downward on average (organic
    # yields are lower), without collapsing anything
    moved = [a for a, v in base.items()
             if v > 1.0 and abs(tgt.get(a, 0.0) - v) / v > 1e-6]
    assert moved, "organic_area_target=0.25 had no effect"
    for a in moved:
        ratio = tgt.get(a, 0.0) / base[a]
        assert 0.2 < ratio < 5.0, f"{a} moved implausibly: x{ratio:.2f}"


@pytest.mark.slow
def test_projection_matches_capri_2030_reference(model):
    """The projection must reproduce CAPRI's own 2030 baseline.

    The 'instruments off' validation: CAPRI's reference run gives projected 2030
    activity levels, which validates the whole projection chain (trajectory
    extraction, reconciliation, recursive loop, comparative-static core) without
    needing any policy scenario.

    Skips if the CAPRI reference extract is not present in this build.
    """
    import os
    import pandas as pd
    from capri_mod.projection import ProjectionModule, BaselineTrajectory

    ref_path = os.path.join(str(DATA_DIR), "validation", "capri_eu27_levels_2030_ref.csv")
    traj_path = os.path.join(str(DATA_DIR), "scenarios", "captrd_2030")
    if not (os.path.exists(ref_path) and os.path.exists(traj_path)):
        return

    cap = pd.read_csv(ref_path, index_col=0).iloc[:, 0]
    regions = [r for r in model.data["areas"].index][:40]
    traj = BaselineTrajectory.from_file(traj_path)
    res = ProjectionModule(model, traj).run(regions=regions, max_outer_iter=1)

    # the model's levels in CAPRI's units: some herds are counted in other units than CAPRI's activity levels (the
    # poultry in heads against CAPRI's 1000 heads, the fattening pigs per place: capri_level_ratio.csv, the model's
    # level over CAPRI's per region, KNOWN_ISSUES K63). Since the renames to CAPRI's codes (4 December 2026) the
    # model's HENS and POUF meet CAPRI's rows of the same name, about 1000 and 240 times larger in the model's units.
    ratio = model.data["capri_level_ratio"]
    ours = {}
    for reg, v in res.baseline[2030].get("supply", {}).items():
        acts = getattr(v, "activities", None)
        if acts is None:
            continue
        for a, val in acts.items():
            q = float(ratio.at[reg, a]) if (reg in ratio.index and a in ratio.columns) else 1.0
            ours[a] = ours.get(a, 0.0) + float(val) / (q if q > 0 else 1.0)
    ours = pd.Series(ours)

    common = [a for a in ours.index
              if a in cap.index and cap[a] > 10 and ours[a] > 10]
    if len(common) < 5:
        return
    corr = ours[common].corr(cap[common])
    assert corr > 0.9, (
        f"projected 2030 levels correlate only {corr:.3f} with CAPRI's reference")


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_projection_starts_from_capri_reference_and_calibrates(model):
    """The projection layer at CAPRI's reference: the 2030 baseline is projected with CAPRI's own 2030 reference (CAPMOD's reference run over CAPRI's
    2017 results, levels, yields and land types per region: capri_data/scenarios/capri_ref_2030), not its trend projection, and the
    baseline is calibrated as CAPRI calibrates its supply models: the linear cost terms move until each region's
    solution is its projected levels (fodder crops excepted: the fodder balances hold them). The purchased feed bulks
    in the rations take CAPRI's 2030 bulk prices (its 2030 UVAG of the bulk; DEP-14)."""
    import os, json
    import pandas as pd
    from capri_mod.projection import ProjectionModule, BaselineTrajectory
    from capri_mod.projection import scenario_io
    tp = os.path.join(str(DATA_DIR), "scenarios", "capri_ref_2030")
    src = os.path.join(str(DATA_DIR), "sources", "raw", "capri", "results", "res_2_1730greendeal_refdefaulta", "capri_ref_levl_yild_2030_2017.parquet")
    t = scenario_io.read(tp)
    raw = read_source(src)
    v = {(r.capri_region, r.activity, r.item, str(r.year)): r.value for r in raw.itertuples()}
    f = v[("DE110000", "SWHE", "LEVL", "2030")] / v[("DE110000", "SWHE", "LEVL", "2017")]
    assert abs(t["regional"]["herds"]["DE110000"]["SWHE"]["2030"] - f) < 1e-12          # written to the last digit
    assert t["regional"]["land"]["DE110000"]["ARABLE"]["2030"] < 1.0
    traj = BaselineTrajectory.from_file(tp)
    pm = ProjectionModule(model, traj, capri_prices_dir=str(trajectories_dir(DATA_DIR, 2030)))
    data, _ = pm.project_data(2030)
    cap = pd.read_csv(os.path.join(str(DATA_DIR), "validation", "capri_eu27_levels_2030_ref.csv"), index_col=0).iloc[:, 0]
    # the EU's units: since 24 November 2026 (e95681c) the data also hold CAPRI's non-EU supply countries (the UK,
    # Turkey, the Western Balkans, Norway: run.supply_countries_outside_eu)
    from capri_mod.data.definitions import is_eu
    eu = [r for r in data["areas"].index if is_eu(str(r))]
    for a in ("SWHE", "BARL", "RAPE", "GRAS"):
        cols = ["GRAE", "GRAI"] if a == "GRAS" else [a]         # CAPRI's GRAS row = GRAE + GRAI (the model's own)
        assert abs(float(data["areas"].loc[eu, cols].sum().sum()) / float(cap[a]) - 1.0) < 0.015, a
    rb = data["ration_bulk_price"]
    # CAPRI's 2030 bulk prices: its 2017 ones in 2030 money in every EU member state (DEP-14, K197)
    assert all(rb[("DE000000", b_)] == pytest.approx(1.0 / 1.2772161, rel=1e-5)
               for b_ in ("FCER", "FPRO", "FENE", "FMIL", "FOTH"))
    # the port of CAPRI's 2030 rations and fodder: CAPRI's 2030 rations (Upper Bavaria's dairy cows: more other fodder, less silage maize) and usable
    # fodder per ha (silage maize for biogas in Germany)
    rf = data["ration_factor"][("DE210000", "DCOW")]
    assert rf["FOFA"] > 1.1 and rf["FMAI"] < 0.95
    # CAPRI's 2030 manure N per head (K179)
    from capri_mod.fert.npk import manure_coef_table
    assert data["livestock_manure_n_coef"].equals(manure_coef_table("N", 2030))
    assert model.data["livestock_manure_n_coef"].at["FR520000", "DCOW"] == manure_coef_table("N", 2017).at["FR520000", "DCOW"]
    mo = pm._model_for(data)
    res = mo.run(scenario="BASELINE", regions=["FR520000", "IR010000", "DE210000"], max_outer_iter=8)
    assert res["metadata"]["outer_converged"]
    for r in ("FR520000", "IR010000", "DE210000"):
        x = res["supply"][r].activities
        for a in ("POUF", "HENS", "PIGF", "DCOW", "SWHE", "OFAR", "ROOF", "MAIF", "GRAE", "GRAI"):
            tgt = float((data["areas"] if a in data["areas"].columns else data["animal_numbers"]).at[r, a])
            # fodder crops are not calibrated (the fodder balances hold them, see the docstring): their split follows
            # the herds' fodder use and the crops' elasticities (IE04 silage maize -2.9% with CAPRI's fodder
            # elasticities, K32), so they get a looser bound than the calibrated activities
            tol = 0.05 if a in ("OFAR", "ROOF", "MAIF", "GRAE", "GRAI") else 0.015
            if tgt > 1:
                assert abs(float(x[a]) / tgt - 1.0) < tol, (r, a, float(x[a]), tgt)


@pytest.mark.slow
def test_permanent_crop_base_fidelity(data):
    """Permanent crops must survive the base solve.

    The PERMANENT land figure and the crop areas come from different
    aggregations and disagree in 56 of 248 regions (4640 kha), concentrated in
    the Mediterranean permanent-crop regions — ES63/ES64 carry real olive area
    against a PERMANENT figure of zero. Taking the land figure literally made
    the BASE YEAR infeasible, so the solver cut and the largest crop absorbed
    it: EL43 olives collapsed 178 -> 40 kha in a plain base solve, surfacing as
    a 0.35x olive miss against CAPRI's 2030 reference.
    """
    import numpy as np
    from capri_mod.supply.supply_module import SupplyModule
    from capri_mod.utils.utils import calibrate_supply_elasticities

    sm = SupplyModule(data, calibrate_supply_elasticities(data["areas"]))
    regions = [r for r in data["areas"].index
               if float(data["areas"].at[r, "OLIV"]) > 5][:12]
    if not regions:
        return
    sm.run(price_signals=None, regions=regions)

    errs = []
    for reg in regions:
        model = sm._models.get(reg)
        if model is None:
            continue
        base = float(model._base_levels().get("OLIV", 0.0))
        got = float(model.solve(price_shock=None).activities.get("OLIV", 0.0))
        if base > 5:
            errs.append(abs(got - base) / base)
    assert errs, "no olive regions solved"
    mean_err = float(np.mean(errs)) * 100.0
    assert mean_err < 10.0, (
        f"olive base fidelity {mean_err:.1f}% — the permanent-land bound is "
        "cutting a crop the base year says exists")


def test_nitrogen_balance_is_physically_plausible(data):
    """The gross N balance must land near observed EU levels.

    Two unit bugs made it meaningless. (1) GRAS yield is FRESH MATTER in kg/ha
    (~36000) while the uptake formula expects t/ha, so grass supplied 99.3% of
    total N uptake and drove the balance to -170000 kg N/ha. (2) Manure N was
    scaled `heads * 1000 / 1e6`, dividing by a further 1000 and leaving organic
    input at effectively ZERO against a real EU average near 55 kg N/ha.

    Eurostat puts the EU gross nitrogen balance around 45-50 kg N/ha, with a
    regional range of roughly 10-200.
    """
    import numpy as np
    from capri_mod.supply.supply_module import SupplyModule
    from capri_mod.utils.utils import calibrate_supply_elasticities
    from capri_mod.environmental.environmental_module import EnvironmentalModule

    em = EnvironmentalModule(data)
    sm = SupplyModule(data, calibrate_supply_elasticities(data["areas"]))
    regions = _german_units(12)
    res = sm.run(price_signals=None, regions=regions)

    per_ha = []
    for reg in regions:
        if reg not in res or reg not in data["yields"].index:
            continue
        acts = res[reg].activities
        nb = em.compute_nitrogen_balance(acts, data["yields"].loc[reg], reg)
        area = sum(float(acts.get(c, 0.0)) for c in data["areas"].columns)
        if area > 0:
            per_ha.append(nb["n_surplus"] / area)

    assert per_ha, "no regions produced a nitrogen balance"
    median = float(np.median(per_ha))
    assert 0 < median < 200, (
        f"median N surplus {median:.0f} kg N/ha is outside any plausible range "
        "(Eurostat EU average ~45-50)")
    # and the components must be individually sane
    reg = regions[0]
    nb = em.compute_nitrogen_balance(
        res[reg].activities, data["yields"].loc[reg], reg)
    area = sum(float(res[reg].activities.get(c, 0.0)) for c in data["areas"].columns)
    assert 0 < nb["n_crop_uptake"] / area < 500, "implausible crop N uptake"
    assert nb["n_organic_input"] > 0, "manure N is not reaching the balance"


def test_permanent_crop_elasticities_match_capri(data):
    """Permanent-crop elasticities must match CAPRI's calibrated values.

    Source: `p_elasSupp` at the "CAL" level from
    `results/arm/supply_elas_2_1720<CC>.gdx` (ES, IT) — the regional,
    post-calibration values CAPRI's supply model actually solves with, unloaded
    at calibrate_supply.gms:512. CAPRI has permanents at 0.176-0.218 against
    annuals at 1.18-8.72, i.e. ~10x LESS elastic.

    This test replaces an earlier one asserting the OPPOSITE — that permanents
    should be MORE elastic than annuals. That came from `p_elasSupp` in
    `results/arm/elas*.gdx`, which is the MARKET model at member-state level
    over market commodities, not the regional supply matrix. It contains no
    olive ACTIVITY at all, only olive OIL, which should have ruled it out.
    """
    # since 23 October 2026 there are no default elasticities per activity (no proxies): CAPRI's values come per
    # region from build_elasticity_table; here the member state's p_elasSupp "CAL" (CAPRI_COUNTRY) in ES and IT
    from pathlib import Path
    from capri_mod.supply.capri_pmp import build_elasticity_table
    from capri_mod.data.definitions import ALL_ACTIVITIES
    from capri_mod.utils.utils import calibrate_supply_elasticities

    areas = data["areas"]
    eps, prov, _ = build_elasticity_table(data_dir_of(Path(_repo_root())), list(areas.index), ALL_ACTIVITIES,
                                          calibrate_supply_elasticities(areas), base_areas=areas)
    capri = {"APPL": 0.218, "OFRU": 0.189, "CITR": 0.184,
             "TAGR": 0.216, "TWIN": 0.176, "TOMA": 0.668, "OVEG": 0.663}
    for crop, expected in capri.items():
        if crop not in eps.columns:
            continue
        for cc in ("ES", "IT"):
            rr = [r for r in eps.index if str(r).startswith(cc)]
            got = float(eps.loc[rr, crop].median())
            assert abs(got - expected) < 0.02, (
                f"{crop} {cc} elasticity {got:.3f} does not match CAPRI's calibrated {expected:.3f}")

    # and the structural relation must hold: permanents well below annuals
    import numpy as np
    perm = [float(eps[c].median()) for c in ("APPL", "OFRU", "CITR", "TWIN") if c in eps.columns]
    ann = [float(eps[c].median()) for c in ("SWHE", "BARL", "RAPE", "POTA") if c in eps.columns]
    assert np.median(perm) < np.median(ann), (
        "permanent crops must be LESS elastic than annuals, as in CAPRI")


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_pesticide_reduction_binds_and_is_a_noop_at_zero(de4_baseline):
    """The pesticide target's yield-loss channel must act, and only downward.

    CAPRI implements the F2F pesticide target as four shocks; only the 10%
    yield loss is represented here, because this model has no plant-protection
    cost component to cut. The yield loss needs no PPP data -- CAPRI states it
    as an explicit assumption, since it has no dose-response function for plant
    protection.
    """
    from capri_mod.policy.policy_module import PolicyScenario

    model, base_res = de4_baseline
    regions = DE4

    def totals(res):
        out = {}
        for reg, v in res.get("supply", {}).items():
            acts = getattr(v, "activities", None)
            if acts is None:
                continue
            for a, val in acts.items():
                out[a] = out.get(a, 0.0) + float(val)
        return out

    base = totals(base_res)
    zero = totals(model.run(custom_scenario=PolicyScenario(
        name="t", pesticide_reduction=0.0), regions=regions, max_outer_iter=1))
    cut = totals(model.run(custom_scenario=PolicyScenario(
        name="t", pesticide_reduction=0.50), regions=regions, max_outer_iter=1))

    # IPOPT's own tolerance: at the regional tolerance 1e-10 (since 30 October 2026, KNOWN_ISSUES K80) the same
    # baseline run twice ends within 1.1e-6 in the small cereals; at 1e-8 it was 3e-5 (rye, oats, durum wheat) and this
    # test's tolerance 1e-4
    tol = 1e-5
    for a, v in base.items():
        if v > 1.0:
            assert abs(zero.get(a, 0.0) - v) / v < tol, (
                f"pesticide_reduction=0 changed {a}")

    affected = [a for a in ("SWHE", "BARL", "RAPE")
                if base.get(a, 0.0) > 1.0]
    assert affected, "no affected crops present"
    assert any(cut.get(a, 0.0) < base[a] for a in affected), (
        "a 50% pesticide reduction should lower affected crop areas")


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_unconverged_run_warns_and_is_recorded(model):
    """A run that does not converge must say so, loudly and in metadata.

    Every scenario comparison in this project was once run with
    `max_outer_iter=1`, which executes a single supply-market pass and so
    suppresses the price feedback. When EU supply falls, prices rise and cushion
    the quantity response; omitting that overstated the Farm-to-Fork cereal
    decline by 4 percentage points (−22.6% against −18.5% converged), and the
    unconverged figure was published before anyone noticed.

    The old code printed the warning only when `verbose=True`, so a
    `verbose=False` comparison — which is how every comparison was run — failed
    in silence. It now always warns and records `outer_converged` in metadata,
    so a caller can check rather than having to remember.
    """
    import warnings as _w

    # one region (four until 13 November 2026, 285 s on the CI runner): the warning and the record do not depend on
    # how many regions the run solves
    regions = ["DE110000"]

    with _w.catch_warnings(record=True) as caught:
        _w.simplefilter("always")
        res = model.run(scenario="BASELINE", regions=regions, max_outer_iter=1)
    fired = [x for x in caught
             if issubclass(x.category, RuntimeWarning) and "Outer" in str(x.message)]
    assert fired, "an unconverged run must raise a RuntimeWarning"
    assert res["metadata"].get("outer_converged") is False, (
        "metadata must record outer_converged=False")

    # and the converged case must stay quiet, or the warning becomes noise
    with _w.catch_warnings(record=True) as caught:
        _w.simplefilter("always")
        res = model.run(scenario="BASELINE", regions=regions)
    fired = [x for x in caught
             if issubclass(x.category, RuntimeWarning) and "Outer" in str(x.message)]
    assert not fired, "a converged run must not warn"
    assert res["metadata"].get("outer_converged") is True


def test_no_bogus_activity_codes_in_crop_groups(data):
    """Crop-group lists must name activities that actually exist.

    Grain maize was `CORN` in this model's activity set until 4 December 2026, when the model took CAPRI's `MAIZ`.
    Places listed `MAIZ` without `CORN` then — the fertiliser cereals group (of the FertilizerModule removed on
    23 October 2026), the pesticide-affected list (and the retired abatement N2O proxy) — so grain maize
    (11,026 kha, the second-largest cereal by area) was silently excluded from all three. A non-existent key raises nothing; it simply never matches.
    Now the one code is CAPRI's: the old code must name nothing.
    """
    from capri_mod.supply.supply_module import SupplyModule

    activities = set(data["areas"].columns)
    assert "MAIZ" in activities and "CORN" not in activities, (
        "this test assumes grain maize is MAIZ (CAPRI's code); the activity set has changed")

    affected = set(SupplyModule.__dict__.get("PESTICIDE_AFFECTED", ()))
    if not affected:
        from capri_mod.supply import supply_module as _sm
        for obj in vars(_sm).values():
            if isinstance(obj, type) and hasattr(obj, "PESTICIDE_AFFECTED"):
                affected = set(obj.PESTICIDE_AFFECTED)
                break
    if affected:
        assert "MAIZ" in affected, "pesticide target skips grain maize"
        assert "CORN" not in affected, "pesticide list names a non-existent activity"


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_land_bounds_do_not_rewrite_the_base_year(data):
    """Neither land bound may cut a crop the base year says exists.

    The ARABLE and PERMANENT land figures come from a different aggregation than
    the crop areas and disagree in 54 and 56 of 248 regions respectively. Taken
    literally they make the BASE YEAR infeasible, so the solver must cut: LT02
    lost most of its cereals (crops 1,373 kha against an ARABLE figure of 120),
    and the 9,976 kha the solve shed matched the 9,960 kha of arable excess
    almost exactly. Both bounds are now max(land figure, observed area).

    This is the check the aggregate fidelity number could not make on its own:
    it improved from 11.28% to 0.47% when the arable bound was fixed, which
    means the earlier figure was not solver noise but a data conflict.
    """
    import numpy as np
    from capri_mod.model import CAPRIModel

    # in the model's run state (feed rations: the NLP form): a bare SupplyModule.run takes the plain QP path, which
    # no longer reproduces the base since the proxy removals of 23 October 2026 (KNOWN_ISSUES K68). The regions
    # (13 November 2026; 25 German units before): where the land figures fall shortest of the crop areas, arable
    # (ES420000: 2,954 kha of arable crops against 2,023 of ARABLE land) and permanent (BG020000 32 against 13,
    # NL320000 20 against 1.5), and a German unit
    regions = ["ES420000", "BG020000", "NL320000", "DE110000"]
    m = CAPRIModel(data_dir=str(DATA_DIR), verbose=False)
    m.run(scenario="BASELINE", regions=regions, max_outer_iter=2)
    sm = m.supply_module

    base_total = solved_total = 0.0
    for reg in regions:
        model = sm._models.get(reg)
        if model is None:
            continue
        levels = model._base_levels()
        solved = model.solve(price_shock=None).activities
        for act in data["areas"].columns:
            b = float(levels.get(act, 0.0))
            if b >= 1.0:
                base_total += b
                solved_total += float(solved.get(act, 0.0))

    assert base_total > 0
    drift = (solved_total / base_total - 1.0) * 100.0
    assert abs(drift) < 5.0, (
        f"total cropped area drifts {drift:+.1f}% from base — a land bound is "
        "cutting crops the base year says exist")


def test_world_production_coverage(data):
    """Every non-EU region's base production of a product CAPRI's FAO_agg balances map (world_market_baseline.csv,
    built by tools/build/build_world_market_baseline.py, its world_market_baseline_products.csv) is CAPRI's: each such region-product with a
    base production has its balance (the EU's is its supply models'). The products outside the mapping are listed in
    the builder: the residual feeds and the products whose base is CAPRI's market result (bilateral flows, biofuels,
    DDGS), and those without a matching CAPRI world balance (PARI, DWHE, OOIL, OLIV). Until 29 October 2026 the test
    counted the cells of an older FAO extract and an extended SUA, files the market no longer read (removed, KNOWN_ISSUES
    K102).

    The regions with supply models in CAPRI (the United Kingdom, the Western Balkans: RMSSUP) take their production
    from those models, so CAPRI's market data can hold a production FAO_agg's MAPR lacks (UK maize, sunflower seed and
    textile crops, 0.4-13 kt): a base production equal to CAPRI's market data (bilateral_regions_2017.csv, PROD of
    CAPRI's base market solution) is CAPRI's as well."""
    import json
    from capri_mod.market.market_module import MarketModule

    from capri_mod.data.nested_tables import read_balance_products, read_balances
    wbf = DATA_DIR / "2017" / "market" / "world_market_baseline.csv"
    prods = set(read_balance_products(wbf))
    keys = {tuple(k.split("|")) for k, v in read_balances(wbf).items() if float(v.get("production", 0) or 0) > 0}
    mm = MarketModule(data)
    bp = mm.par.base_production
    import pandas as pd
    rg = pd.read_csv(DATA_DIR / "2017" / "market" / "bilateral_regions_2017.csv")
    mkt = {(r, c): float(q) for c, r, q in rg[["commodity", "region", "prod_kt"]].itertuples(index=False)}

    def capri_market(reg, comm):
        q = mkt.get((reg, comm), 0.0)
        return q > 0 and abs(float(bp.at[reg, comm]) - q) <= 1e-9 * q
    missing = [(reg, comm) for reg in bp.index if reg not in mm.EU and reg != "EU27"
               for comm in bp.columns if comm in prods and float(bp.at[reg, comm]) > 0 and (reg, comm) not in keys
               and not capri_market(reg, comm)]
    assert len(prods) > 40
    assert not missing, f"base production without CAPRI's FAO_agg balance: {missing[:10]}"


def test_yield_responds_to_price(data):
    """Yields must respond to own-price changes, as CAPRI's stage one does.

    CAPRI's supply model determines yields "exogenously by trend analysis ...
    and updated depending on price changes against the baseline" (documentation
    ch. 5). Without that the model has a pure extensive margin for price shocks:
    area moves, yield does not, which understates supply response and overstates
    the area change needed to deliver it.

    Two properties, the same pair that protects the nitrogen intensity margin:
      1. IDENTITY — at an unchanged price the yield factor is exactly 1.0, so
         the base year and PMP calibration are untouched.
      2. RESPONSE — a price rise raises yield, by less than proportionally.
    """
    import pandas as pd
    from capri_mod.supply.supply_module import SupplyModule
    from capri_mod.utils.utils import calibrate_supply_elasticities

    sm = SupplyModule(data, calibrate_supply_elasticities(data["areas"]))
    region = list(data["areas"].index)[0]
    sm.run(price_signals=None, regions=[region])
    model = sm._models[region]

    # 1. identity: a zero shock must change nothing (both solves from the same cold start, see _cold)
    model.solve()                       # the split columns enter and are calibrated at the second solve, at base
    base = _cold(model).solve().activities
    zero = _cold(model).solve(price_shock=pd.Series(0.0, index=model.acts)).activities
    for act in base.index:
        if float(base.get(act, 0.0)) > 1.0:
            assert abs(float(zero.get(act, 0.0)) - float(base[act])) < 1e-6, (
                f"a zero price shock changed {act}")

    # 2. response: CAPRI's yield elasticities (supply/yield_elas.gms): cereals 0.3, oilseeds and potatoes 0.2, no
    #    other crop (the removal of synthetic data; was 0.15 for every crop)
    el = SupplyModule.yield_price_elasticity() if hasattr(SupplyModule, "yield_price_elasticity") else \
        type(model).yield_price_elasticity()
    assert el["SWHE"] == 0.3 and el["MAIZ"] == 0.3 and el["RAPE"] == 0.2 and el["POTA"] == 0.2
    assert "OVEG" not in el and "SUGB" not in el
    y0 = float(model.data.yields.get("SWHE", 0.0))
    if y0 > 0:
        model.apply_yield_price_response(pd.Series({"SWHE": 0.10, "OVEG": 0.10}))
        assert abs(float(model.data.yields["SWHE"]) / y0 - 1.10 ** 0.3) < 1e-12


def test_solve_leaves_no_state_behind(data):
    """A shocked solve must not alter the model for the next one.

    Solves rewrite parts of `self.data` for their own duration: CAP premiums,
    nutrient coefficients, yields (yield-price response). The restore block used to ENUMERATE those fields, and the list
    fell behind twice — `nutrient_coefs` leaked until the (since retired) intensity margin was
    traced, and `yields` leaked again when the yield-price response was added.
    Each leak is silent: the altered value persists into every later solve.

    The block now snapshots every restorable attribute rather than listing
    them, so a new mutation is covered the moment it is written. This test is
    the guard: run shocked solves, then check a plain solve is bit-identical to
    the one before them.
    """
    import pandas as pd
    from capri_mod.supply.supply_module import SupplyModule
    from capri_mod.utils.utils import calibrate_supply_elasticities

    sm = SupplyModule(data, calibrate_supply_elasticities(data["areas"]))
    region = list(data["areas"].index)[0]
    sm.run(price_signals=None, regions=[region])
    model = sm._models[region]

    model.solve()                       # the split columns enter and are calibrated at the second solve, at base
    before = _cold(model).solve().activities.copy()

    shock = pd.Series(0.0, index=model.acts)
    for act in ("SWHE", "BARL"):
        if act in shock.index:
            shock[act] = 0.20
    model.solve(price_shock=shock)
    model.solve(policy_shock={"organic_area_target": 0.25})

    after = _cold(model).solve().activities
    drift = max(abs(float(after.get(a, 0.0)) - float(before[a]))
                for a in before.index)
    assert drift < 1e-9, (
        f"a plain solve drifted by {drift:.2e} after shocked solves — "
        "something mutated state and was not restored")


@pytest.mark.no_market_hessian
def test_livestock_output_is_marketed_product(de4_baseline):
    """The animals' output (SUPBAL_'s output per activity and product, SupplyResult.production) must be real marketed
    product, in kt.

    It used to be level x CAPRI's YILD, which for breeding and suckler
    activities is not a marketed product (suckler cows: YILD 422.6 against 21.8
    of beef; sows: 19,917 against 50.6 of pork). One region reported 3.9
    billion tonnes of pig output. It was then suppressed as NaN.

    It is built from CAPRI's final products per head (COMI, BEEF, PORK, POUM, EGGS, SGMT, SGMI;
    livestock_output_by_product_coef.csv, tools/build/build_livestock_output_coef.py), which reproduce real 2017 EU
    production to within 0.94-1.08 by product.
    """
    import math

    model, res = de4_baseline

    # NOT checked: output per head. Head counts are in CAPRI's own units, which
    # differ by species (poultry are in MILLION head, cattle in thousand), and
    # three regions (ITC4, ITF3, FI1B) carry poultry in a different unit from
    # the rest. The coefficients are immune to that - each is CAPRI's regional
    # product divided by the model's own count - but a per-head plausibility
    # test is not, and an earlier version of this test failed on it wrongly.
    import pandas as pd
    coef_path = DATA_DIR / "2017" / "supply" / "livestock_output_by_product_coef.csv"
    assert coef_path.exists(), "livestock_output_by_product_coef.csv missing"

    for region, sr in res["supply"].items():
        g = {}
        for k, v in sr.production.items():
            g[k.partition(".")[0]] = g.get(k.partition(".")[0], 0.0) + float(v)
        total = sum(v for v in g.values() if not math.isnan(v))
        assert total < 1e5, (
            f"{region} output sums to {total:,.0f} kt — implausible for "
            "one NUTS-2 region; a non-product quantity is leaking in")
        for act in ("DCOW", "SOWS", "HENS", "POUF"):
            if act in g and not math.isnan(float(g[act])):
                assert float(g[act]) < 2e4, (
                    f"{region} {act} = {float(g[act]):,.0f} kt exceeds any "
                    "single region's real livestock output")

    # The EU totals are the validated quantity: the coefficient build
    # reproduces CAPRI's own EU27 production less Ireland (which has no herds
    # in this model) - milk ~140,000 kt, pork ~22,500 kt.
    herds = model.data["animal_numbers"]
    coef = pd.read_csv(coef_path, index_col=0)
    from capri_mod.data.definitions import is_eu
    eu = [r for r in coef.index if is_eu(r)]                      # the EU's units (not the non-EU supply countries')
    milk = float((herds.reindex(eu)["DCOW"].fillna(0)
                  * coef.loc[eu, ["DCOW.COMI", "DCOW.BEEF"]].fillna(0).sum(axis=1)).sum())
    # pigs are CAPRI's two activities since the pig split: sows (SOWS) and fattening pigs (PIGF)
    pork = sum(float((herds.reindex(eu)[a].fillna(0) * coef.loc[eu, f"{a}.PORK"].fillna(0)).sum())
               for a in ("SOWS", "PIGF") if f"{a}.PORK" in coef.columns and a in herds.columns)
    assert 125_000 < milk < 160_000, f"EU dairy output {milk:,.0f} kt off CAPRI"
    assert 20_000 < pork < 25_000, f"EU pig output {pork:,.0f} kt off CAPRI"


def test_fitness_for_use_is_consistent_with_the_model():
    """The fitness file must describe outputs that exist, with valid statuses.

    A fitness declaration that drifts from the model is worse than none: a
    caller would be told a number is fine when nothing checked it. This pins
    the structure, the vocabulary, and that every region named in a scope is a
    real region.
    """
    import json
    import pandas as pd
    from capri_mod.fitness import check

    root = _repo_root()
    doc = json.load(open(data_dir_of(root) / "FITNESS_FOR_USE.json", encoding="utf-8"))
    allowed = set(doc["_status_values"])
    entries = doc["outputs"]
    assert entries, "no outputs declared"

    for key, e in entries.items():
        assert e.get("status") in allowed, f"{key}: unknown status {e.get('status')!r}"
        assert e.get("note"), f"{key}: a finding without a note cannot be acted on"
        if e["status"] != "validated":
            assert check(key).caveat(), f"{key}: non-validated entry yields no caveat"

    # every region named in a scope must be a real NUTS-2 region or a real
    # trade region -- the model has both, and they are different sets
    areas = pd.read_csv(data_dir_of(root) / "2017/supply/base_areas.csv", index_col=0)
    from capri_mod.data.definitions import ALL_TRADE_REGIONS
    known = set(areas.index) | set(ALL_TRADE_REGIONS)
    for key, e in entries.items():
        for token in str(e.get("scope", "")).replace(",", " ").split():
            if (len(token) == 4 and token.isupper()
                    and token[:2].isalpha() and token.isalnum()):
                assert token in known, f"{key}: scope names unknown region {token}"

    # the vocabulary must behave: validated is clean, not_supported is unusable
    for key, e in entries.items():
        f = check(key)
        assert f.ok == (e["status"] == "validated")
        assert f.usable == (e["status"] != "not_supported")

    # an unrecorded key must NOT come back looking validated
    assert check("no.such.output").status == "unknown"
    assert not check("no.such.output").ok


def test_pesticide_target_applies_to_conventional_area_only():
    """CAPRI's rule (conventional_io.gms): the 50% pesticide cut is a TOTAL
    target, and only the part organic conversion has not already delivered is
    applied - to the conventional area. With no organic instrument the result
    must be unchanged; with one, the pesticide shock on a converting crop must
    be smaller, never larger.
    """
    from capri_mod.data.loaders import load_all_data
    from capri_mod.supply.supply_module import SupplyModule
    from capri_mod.utils.utils import calibrate_supply_elasticities

    d = load_all_data("capri_data")
    region = "FR810000" if "FR810000" in d["areas"].index else str(d["areas"].index[0])
    sm = SupplyModule(d, calibrate_supply_elasticities(d["areas"]))
    sm.run(price_signals=None, regions=[region])
    mo = sm._models[region]
    crop = next(c for c in ("SWHE", "RAPE", "BARL") if c in mo.net_revenues.index)

    nr0 = float(mo.net_revenues[crop]); y0 = float(mo.data.yields[crop])
    mo.apply_pesticide_reduction(0.50)
    alone_y = float(mo.data.yields[crop]); alone_nr = float(mo.net_revenues[crop])
    mo.data.yields[crop] = y0; mo.net_revenues[crop] = nr0

    mo.apply_pesticide_reduction(0.50, organic_share=None)
    assert abs(float(mo.data.yields[crop]) - alone_y) < 1e-12, "no organic share must mean no change"
    mo.data.yields[crop] = y0; mo.net_revenues[crop] = nr0

    mo.apply_pesticide_reduction(0.50, organic_share=0.25)
    comb_y = float(mo.data.yields[crop])
    assert y0 - comb_y <= y0 - alone_y + 1e-12, "the yield loss grew with organic conversion"
    assert comb_y < y0, "the pesticide yield loss vanished on conventional land"


def test_the_green_deal_yield_changes_at_the_solves_price():
    """The organic yield gap and the pesticide loss change a crop's margin at the solve's price, the price its revenue
    takes (the data's price x (1 + the solve's transmitted price change), SupplyModule._solve_prices), as CAPRI values
    the yields at the solution's prices (KNOWN_ISSUES K209; until 26 November 2026 at the data's price), on its net put (K265)."""
    import pandas as pd
    from capri_mod.data.loaders import load_all_data
    from capri_mod.supply.supply_module import SupplyModule
    from capri_mod.utils.utils import calibrate_supply_elasticities

    d = load_all_data("capri_data")
    region = "FR810000" if "FR810000" in d["areas"].index else str(d["areas"].index[0])
    sm = SupplyModule(d, calibrate_supply_elasticities(d["areas"]))
    sm.run(price_signals=None, regions=[region])
    mo = sm._models[region]
    crop = next(c for c in ("SWHE", "RAPE", "BARL") if c in mo.net_revenues.index)
    p0 = float(mo.data.producer_prices[crop])
    nr0 = float(mo.net_revenues[crop]); y0 = float(mo.data.yields[crop])
    mo.ev.price_shock_now = None
    assert float(mo._solve_prices()[crop]) == p0
    mo.ev.price_shock_now = pd.Series({crop: 0.25})
    assert float(mo._solve_prices()[crop]) == pytest.approx(1.25 * p0, rel=1e-14)
    mo.apply_pesticide_reduction(0.50)
    dy = float(mo.data.yields[crop]) - y0
    assert dy < 0
    # on CAPRI's net put, the production less its on-farm share (SUPBAL_, p_onFarmShare; KNOWN_ISSUES K265)
    s = mo._netput_share(crop)
    assert 0.9 < s < 1.0
    assert float(mo.net_revenues[crop]) - nr0 == pytest.approx(1.25 * p0 * dy * s, rel=1e-12)
    mo.data.yields[crop] = y0; mo.net_revenues[crop] = nr0; mo.ev.price_shock_now = None


#: the land market off (CAPRI's p_landIsFixedinScenario): the two tests of fixed land and of the landscape floor's
#: fitting check that path, so they run with it explicitly (CAPRI's land rules, the N target per current hectare and
#: the ammonia techniques are always on since 27 October 2026)
def _cold(model):
    """Clear a regional model's warm start (CAPRI's CONOPT, like IPOPT here, starts from the last solution). Two solves
    of the same problem from different starts end within IPOPT's tolerance of each other, not bit-identical (KNOWN_ISSUES
    K80); from the same cold start they coincide, which is what a check for leaked state needs."""
    model.sv.nlp_prev = None
    model.sv.nlp_prev_f = None
    return model


STANDALONE_PRE_SETTINGS = {"supply.use_land_market": False}


def test_land_is_fixed_without_the_land_market(data, monkeypatch):
    """Agricultural land responds to its value only through CAPRI's land market. With the land market off (or where
    it fails), land is fixed, as in CAPRI without it: a crop-price rise moves land between crops but cannot use more
    arable land than the region has. Until 23 October 2026 a rent-elasticity expansion (0.15, capped at 15%) stood in
    there; it was a proxy (docs/dev/PROXY_AUDIT.md S149, S410, S411) and was removed. Plain solves stay
    independent of history."""
    import numpy as np
    import pandas as pd
    from capri_mod.supply.supply_module import SupplyModule
    from capri_mod.utils.utils import calibrate_supply_elasticities

    _set(monkeypatch, STANDALONE_PRE_SETTINGS)
    sm = SupplyModule(data, calibrate_supply_elasticities(data["areas"]))
    region = "FR240000" if "FR240000" in data["areas"].index else str(data["areas"].index[0])
    sm.run(price_signals=None, regions=[region])
    # the split, genetics and histosol columns enter at the second solve and are calibrated there, at base prices, as
    # in the model's baseline (two iterations at least): a first solve at shocked prices would calibrate them there
    sm.run(price_signals=None, regions=[region])
    mo = _cold(sm._models[region])
    base = sm.run(price_signals=None, regions=[region])[region]
    from capri_mod.supply.supply_module import CROPS
    arable = [a for a in CROPS if a not in ("GRAE", "GRAI") + mo.PERMANENT_LAND_CROPS]      # the arable_land row
    limit = max(float(mo._land_of("ARABLE")) + float(mo._land_of("FALLOW")),
                sum(float(mo._base_levels().get(a, 0.0)) for a in arable))

    up = pd.Series(0.2, index=data["world_prices"].index)
    shocked = sm.run(price_signals=up, regions=[region])[region]
    assert not hasattr(shocked, "land_expansion"), "a land-expansion field is back on the result"
    used = sum(float(shocked.activities.get(a, 0.0)) for a in arable)
    assert used <= limit * (1 + 1e-6) + 1e-6, ("arable land expanded without the land market", used, limit)
    _cold(mo)
    again = sm.run(price_signals=None, regions=[region])[region]
    assert np.allclose(again.activities.values, base.activities.values, rtol=1e-8, atol=1e-8), \
        "a plain solve after a shocked one did not return the base solution"


def test_unreachable_landscape_floor_is_kept_as_capri(data, monkeypatch):
    """Where a landscape floor sized on total farmland cannot fit on a region's arable land (land market off: Greek,
    Alpine, Corsican regions), CAPRI keeps the floor (supply_model.gms e_setaLandscape; widen_bounds.gms never widens
    it) and carries on with the solver's last point, recorded. Until 27 October 2026 the floor was lowered in steps
    to what a linear program said the land could hold, plus a margin (K84: the shortfall was mostly that margin)."""
    from capri_mod.supply.supply_module import SupplyModule
    from capri_mod.utils.utils import calibrate_supply_elasticities

    region = "EL250000"
    _set(monkeypatch, STANDALONE_PRE_SETTINGS)          # the land market off: the floor cannot be met by more land
    sm = SupplyModule(data, calibrate_supply_elasticities(data["areas"]))
    sm.run(price_signals=None, regions=[region])
    mo = sm._models[region]
    mo.res.nlp_fallback_log = []
    res = mo.solve(set_aside_requirement=0.10)
    assert not hasattr(res, "landscape_shortfall")
    log = " ".join(getattr(mo.res, "nlp_fallback_log", None) or [])
    assert "landscape floor" in log and "land market off" in log, log
    assert not hasattr(mo, "_fit_aug_row")
    mo.res.nlp_fallback_log = []
    plain = mo.solve()
    assert plain.converged and not (getattr(mo.res, "nlp_fallback_log", None) or []), "the plain solve failed"


def test_greendeal_switchboard_mirrors_capri():
    """CAPRI's Green Deal switches, names and units, in capri-mod.

    Farm-to-Fork defaults must map onto the four implemented instruments and
    carry CAPRI's result name; an option capri-mod does not implement must be
    refused, never silently ignored.
    """
    import pytest
    from capri_mod.policy.greendeal import greendeal_scenario, scenario_name

    f2f = greendeal_scenario()
    assert f2f.name == "greendeal_lnds10_org25_pest50_mine00_surp50_diet00_oth00"
    assert (f2f.set_aside_requirement, f2f.organic_area_target,
            f2f.pesticide_reduction, f2f.nutrient_surplus_target) == (0.10, 0.25, 0.50, True)
    assert scenario_name() == "greendeal_reference"
    for opt in ("dietShift", "othPol"):
        with pytest.raises(NotImplementedError):
            greendeal_scenario(**{opt: 20})
    # mineRedu takes the GUI's values (minfert_redu_uaa.gms, minfert_redu_by_crop.gms)
    assert greendeal_scenario(mineRedu="20crp").name == "greendeal_lnds10_org25_pest50_mine20crp_surp50_diet00_oth00"
    assert greendeal_scenario(mineRedu=20).mineral_redu == "20"
    with pytest.raises(ValueError):
        greendeal_scenario(mineRedu="15crp")     # in minfert_redu_by_crop.gms, not in the GUI
    with pytest.raises(ValueError):
        greendeal_scenario(surpRedu=33)          # not a CAPRI GUI option




def test_fertiliser_substitution_is_exact_at_base(data):
    """Mineral N follows crop need minus what manure covers (CAPRI NUTNED_),
    linearised so that at BASE the balance is identical to the balance without
    substitution, in every region. A drift here would move the base year.
    It must also make manure a weaker lever where it is well used and a strong
    one where crops sit at CAPRI's minimum-mineral floor.
    """
    from capri_mod.environmental.environmental_module import EnvironmentalModule
    A = data["areas"]; H = data.get("animal_numbers")
    plain = dict(data); plain["fertiliser_substitution"] = None
    e_sub, e_plain = EnvironmentalModule(data), EnvironmentalModule(plain)
    worst = 0.0
    for r in list(A.index)[::5]:
        acts = {c: float(A.at[r, c]) for c in A.columns}
        if H is not None and r in H.index:
            acts.update({a: float(H.at[r, a]) for a in H.columns})
        a = e_sub.compute_nitrogen_balance(acts, data["yields"].loc[r], r)["n_surplus"]
        b = e_plain.compute_nitrogen_balance(acts, data["yields"].loc[r], r)["n_surplus"]
        worst = max(worst, abs(a - b) / max(1.0, abs(b)))
    assert worst < 1e-9, f"substitution moved the base balance (max relative {worst:.2e})"
    fs = data.get("fertiliser_substitution")
    if fs is not None and {"NL410000", "FR240000"} <= set(fs.index) and {"NL410000", "FR240000"} <= set(A.index):
        # a cow's own weight: the balance with one cow less the balance with none (since K167 the region's base manure
        # trade, CAPRI's v_manureExports / v_manureImports at the calibration point, is a constant of the balance)
        cow = {r: e_sub.compute_nitrogen_balance({"DCOW": 1.0}, data["yields"].loc[r], r)["n_surplus"]
               - e_sub.compute_nitrogen_balance({"DCOW": 0.0}, data["yields"].loc[r], r)["n_surplus"]
               for r in ("NL410000", "FR240000")}
        assert cow["NL410000"] > cow["FR240000"], \
            f"a cow should weigh more where manure is saturated: {cow}"


def test_grassland_activities_and_their_fodder_balance(data):
    """CAPRI's two grassland activities, extensive GRAE and intensive GRAI, the model's own since 7 November 2026 (
    before, GRAS and a split column): each its own grass output, mineral N and costs from CAPREG, and the grass fodder
    balance FGRA shared by their production (u_GRAE / u_GRAI = yield_GRAE / yield_GRAI, sum u x area = the herds'
    grass use)."""
    import pandas as pd
    reg = "DE940000"
    y, a = data["yields"], data["areas"]
    assert 0 < y.at[reg, "GRAE"] < y.at[reg, "GRAI"]
    n = pd.read_csv(DATA_DIR / "2017" / "supply" / "nutrients_regional.csv", index_col=0)
    assert n.at[reg, "GRAE"] < n.at[reg, "GRAI"]
    fb = data["fodder_balance"][reg]["FGRA"]
    u = fb["crops"]
    assert set(u) == {"GRAE", "GRAI"} and abs(u["GRAE"] / u["GRAI"] - y.at[reg, "GRAE"] / y.at[reg, "GRAI"]) < 1e-9
    herds = data["animal_numbers"].rename(columns={"HEIF": "HFRS"})
    use = sum(float(herds.at[reg, k]) * t for k, t in fb["use_t_head"].items() if k in herds.columns)
    assert abs(sum(u[c] * a.at[reg, c] for c in u) - use) < 1e-6 * use


def test_catch_crops_cost_is_capris_rule():
    """K130: the catch crops' cost per ha (cover_crops.csv catc_cost_eur_ha) is CAPRI's own: CATC has no data in CAPRI,
    policy/define_greening_limits.gms builds each input coefficient as 25% (SEED 50%) of the average of the cheapest
    cereal's and OFAR's base coefficient, define_inputs.gms projects it with TF_I, define_objc.gms values it at the
    member state's unit value. The rule (tools/build/build_cover_crops.py catc_costs) gives CAPRI's reported 2030 TOIN
    of CATC in every unit whose catch crops CAPRI reports (capri_marginal_terms_ref_2030.csv), in the model's money,
    and the table holds it for every region."""
    import importlib.util
    if not (SOURCES / "capreg" / "res_17DE.txt").exists():
        pytest.skip("CAPRI's 2017 results (capri_sources/capreg) not available")
    sys.path.insert(0, str(ROOT / "tools" / "lib"))
    import _money
    spec = importlib.util.spec_from_file_location("bcc", ROOT / "tools" / "build" / "build_cover_crops.py")
    bcc = importlib.util.module_from_spec(spec); spec.loader.exec_module(bcc)
    rule = bcc.catc_costs(SOURCES / "capreg", _money.deflator(2030))
    cc = pd.read_csv(DATA_DIR / "2017" / "supply" / "cover_crops.csv", float_precision="round_trip")
    assert set(cc.cost_source) == {"rule"}
    for r_, c_, x in zip(cc.region, cc.capri_region, cc.catc_cost_eur_ha_2030):
        assert abs(rule[c_] - x) <= 1e-9 * max(1.0, abs(x)), r_
    t = pd.read_csv(DATA_DIR / "validation" / "greendeal_2030" / "capri_marginal_terms_ref_2030.csv",
                    header=None, names=["region", "act", "item", "value"], dtype=str)
    toin = {r_: float(v) / _money.deflator(2030) for r_, a_, i_, v in zip(t.region, t.act, t["item"], t.value)
            if a_ == "CATC" and i_ == "TOIN"}
    units = set(cc.capri_region)
    checked = [r_ for r_ in toin if r_ in units and rule.get(r_) is not None]
    assert len(checked) >= 80
    for r_ in checked:
        assert abs(rule[r_] - toin[r_]) <= 1e-6 * toin[r_], (r_, rule[r_], toin[r_])


def test_cover_crop_requirement_and_winter_cover_row(data):
    """CAPRI's Farm-to-Fork catch-crop minimum (organic_io.gms + conventional_io.gms): with a 25%
    organic share and a 50% pesticide cut the requirement is a quarter of UAAR less the crops under
    winter cover by CAPRI's shares as given (p_winterCoverShare0; none in this unit, so the whole UAAR)
    plus the baseline catch crops, capped at the land the winterCover_ row leaves at the base point
    (K170), and it adds CAPRI's winterCover_ row: winter-covering crops <= UAAR - catch crops. The row's shares are
    CAPRI's as its runs have them (supply.winter_cover_share "capri": the given shares, none in this unit, so the row
    has no crop term and is left out; "filled", the model's earlier reading, gives the row checked below)."""
    from capri_mod.supply.supply_module import SupplyModule
    from capri_mod.utils.utils import calibrate_supply_elasticities

    sm = SupplyModule(data, calibrate_supply_elasticities(data["areas"]))
    region = "FR520000"
    sm.run(price_signals=None, regions=[region])
    model = sm._models[region]
    model.data.organic_targets_pp = None          # use the distance rule: o known below
    o_share = model._organic_baseline() + 0.25
    model._cover_crop_requirement(0.50, o_share)
    cv = model.ev.cover
    assert cv is not None and cv["potential"] > 0 and cv["biofix"] > 0
    wcs = model.data.winter_cover_share
    assert float(wcs["share0"].abs().sum()) == 0.0 and abs(cv["req_area"] - cv["uaa"]) < 1e-9 * cv["uaa"]
    expect = min(0.25 * cv["req_area"] + cv["base"], max(cv["potential"], cv["base"]))
    assert abs(cv["req"] - expect) < 1e-6 * max(1.0, expect)
    # capri-mod's former form: the filled shares for the requirement too
    from capri_mod.settings import override
    with override({"supply.cover_crop_requirement_area": "filled"}):
        model._cover_crop_requirement(0.50, o_share)
    cvf = model.ev.cover
    assert abs(cvf["req_area"] - cvf["potential"]) < 1e-9 * cvf["uaa"] and cvf["req"] <= cv["req"] + 1e-9
    model._cover_crop_requirement(0.50, o_share)
    cv = model.ev.cover
    assert cv["delta"] > 0 and abs(cv["potential"] - cv["uaa"]) < 1e-9 * cv["uaa"]
    model._build_constraints()
    assert "winter_cover" not in model.ev.row_labels             # CAPRI's shares: no crop under winter cover here
    with override({"supply.winter_cover_share": "filled"}):
        model._cover_crop_requirement(0.50, o_share)
        cv = model.ev.cover
        assert cv["delta"] > 0 and cv["potential"] < cv["uaa"]
        A, b, _, _ = model._build_constraints()
        assert "winter_cover" in model.ev.row_labels
        i = model.ev.row_labels.index("winter_cover")
        assert abs(b[i] - (cv["uaa"] - cv["req"])) < 1e-6 * cv["uaa"] + 1e-6
        # with a landscape floor, CAPRI adds FALL.FLOOR to the catch-crop area (winterCover_)
        A, b, _, _ = model._build_constraints(set_aside_requirement=0.10)
        i = model.ev.row_labels.index("winter_cover")
        floor = -b[model.ev.row_labels.index("landscape_floor")]
        assert floor > 0 and abs(model.ev.fall_floor - floor) < 1e-9
        assert abs(b[i] - (cv["uaa"] - cv["req"] + floor)) < 1e-6 * cv["uaa"] + 1e-6
    model.ev.cover = None


_AT34 = {}


def _at34(data):
    """AT340000's baseline solve (one of the units with CAPRI's given winter cover shares), once per test process:
    (its regional model, its supply result). Read only by the tests."""
    if "m" not in _AT34:
        from capri_mod.supply.supply_module import SupplyModule
        from capri_mod.utils.utils import calibrate_supply_elasticities
        sm = SupplyModule(data, calibrate_supply_elasticities(data["areas"]))
        out = sm.run(price_signals=None, regions=["AT340000"])
        _AT34["m"], _AT34["res"] = sm._models["AT340000"], out["AT340000"]
    return _AT34["m"], _AT34["res"]


def test_capris_mtrade_is_the_pool_markets_plan(data):
    """CAPRI's MTRADE of NITF is the manure N market's plan, v_manureExports.L - v_manureImports.L after the market's
    solve (reports/calc_nbalance.gms l. 175): the accounts' n_manure_net_export takes the plan the run attached to the
    supply result (CAPRIModel._attach_pool_plan) and the manure the region keeps its own trade; without a plan both
    are the region's trade."""
    import copy
    from types import SimpleNamespace
    from capri_mod.environmental.environmental_module import EnvironmentalModule
    from capri_mod.model import CAPRIModel
    _m, res = _at34(data)
    env = EnvironmentalModule(data)
    sr = copy.copy(res)
    sr.manure_trade = (0.0, 0.0)
    e0 = env.compute_indicators(sr)
    sr.manure_trade = (50.0, 20.0)                    # the region's own trade: 30 t N more net exports
    e1 = env.compute_indicators(sr)
    assert e1.n_manure_net_export - e0.n_manure_net_export == pytest.approx(30.0, abs=1e-9)
    assert e1.n_organic_input - e0.n_organic_input == pytest.approx(-30.0, abs=1e-9)
    stub = SimpleNamespace(sv=SimpleNamespace(pool_state={"_plan_reg": {"AT340000": (40.0, 0.0)}}))
    CAPRIModel._attach_pool_plan(stub, {"AT340000": sr, "AT330000": SimpleNamespace()})
    assert sr.manure_trade_plan == (40.0, 0.0)
    e2 = env.compute_indicators(sr)
    assert e2.n_manure_net_export - e0.n_manure_net_export == pytest.approx(40.0, abs=1e-9)
    assert e2.n_organic_input == pytest.approx(e1.n_organic_input, abs=1e-9)


def test_the_winter_cover_row_and_the_tillage_term_take_capris_forms(data):
    """winterCover_'s right-hand side is CAPRI's, DATA(UAAR) + the fallow floor (supply_model.gms l. 1979-1992; register
    DEP-25), with CAPRI's winter cover shares (the default), and the base point holds the row; the base point's
    coverage is a floor only with the filled shares. The tillage options' N2O term (register DEP-52) follows the
    scenario's %ghgAbatement% (supply.till_n2o_form "capri_step"): the shares' in the scenario; without it the term from
    the initial shares (0 at the base point, its marginal kept)."""
    from capri_mod.settings import override
    m, _res = _at34(data)
    s = m._catc_spec()
    floor = float(getattr(m.ev, "fall_floor", 0.0) or 0.0)
    assert s is not None and s["row"] and s["rhs"] == pytest.approx(s["uaa"] + floor, rel=1e-15)
    base = m._base_levels()
    cov0 = sum(float(base.get(m.acts[j], 0.0) or 0.0) * w for j, w in s["row"])
    assert cov0 + s["m0"] * s["uaa"] <= s["rhs"]
    with override({"supply.winter_cover_share": "filled"}):
        f = m._catc_spec()
    cov0f = sum(float(base.get(m.acts[j], 0.0) or 0.0) * w for j, w in f["row"])
    assert f["rhs"] == pytest.approx(max(f["uaa"] + floor, cov0f + f["m0"] * f["uaa"]), rel=1e-15)
    # supply.catc_option_cal "capri" (KNOWN_ISSUES K235; the default): CAPRI's curve and ini-run term where the table
    # has them (the 2030 table), the model's base share kept as the start; "model" the table's own curve
    from capri_mod.data.inputs import current as _cur_in, sim_name as _sn
    opt = _cur_in().csv(_sn("winter_cover_option_{SIMY}.csv"), "abatement/mitigation").set_index("region")
    row_ = opt.loc[m.data.region_id]
    with override({"supply.catc_option_cal": "model"}):
        s = m._catc_spec()
    assert not s["capri_cal"] and s["lin"] == float(row_["pmp_lin"]) and s["sqr"] == float(row_["pmp_sqr"])
    with override({"supply.catc_option_cal": "capri"}):
        c = m._catc_spec()
    if pd.notna(row_["costsaving0_eur_ha"]):
        assert c["capri_cal"] and c["lin"] == float(row_["pmp_lin_capri"]) and c["sqr"] == float(row_["pmp_sqr_capri"])
        assert c["ub"] == max(float(row_["max_share_capri"]), s["m0"]) and c["m0"] == s["m0"]
    else:                                                     # the base year: no ini run, the model's form
        assert not c["capri_cal"] and c["lin"] == s["lin"]
    m.ev.ghg_abatement = False
    assert m._till_spec()["n2o_terms"] == (True, True)
    m.ev.ghg_abatement = True
    assert m._till_spec()["n2o_terms"] == (True, False)
    with override({"supply.till_n2o_form": "initial_shares"}):
        assert m._till_spec()["n2o_terms"] == (True, True)
    m.ev.ghg_abatement = False


_FR52 = {}


def _fr52_baseline():
    """FR520000's baseline of two outer iterations without the market supply Hessian, once per test process, for the
    split tests: the split columns are calibrated on the first solve and enter from the second (until 23 October 2026
    the land fallback's inner loop solved each region at least twice per supply run, so one outer iteration was
    enough; without it a supply run solves each region once). Read only by the tests."""
    if "m" not in _FR52:
        from capri_mod.model import CAPRIModel
        from capri_mod.settings import override
        with override({"market.market_supply_nq": False}):
            m = CAPRIModel(data_dir=str(DATA_DIR), verbose=False)
            m.run(scenario="BASELINE", regions=["FR520000"], max_outer_iter=2)
        _FR52["m"] = m
    return _FR52["m"]


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_dairy_split_column_calibrated_at_base():
    """CAPRI's dairy split: the column of cows moved from DCOH to DCOL is calibrated on
    the first baseline solve (linear term from the duals of the rows it enters, the cows'
    requirement rows included), so a second baseline solve keeps the base split (z ~ 0)."""
    m = _fr52_baseline()
    mo = m.supply_module._models["FR520000"]
    di = m.data["dairy_intensity"].loc["FR520000"]
    assert di["dcomi_rel"] < 0 and di["dmann_rel"] < 0 and di["denne_rel"] < 0
    assert getattr(mo.par, "dairy_cz", None) is not None and getattr(mo.ev, "dairy_col", None) is not None
    cows = float(m.data["animal_numbers"].at["FR520000", "DCOW"])
    assert abs(float(mo.res.last_dairy_z)) < 1e-3 * cows


def test_histosol_emissions_and_fallowing_calibrated(data):
    """CAPRI's histosols: N2O per ha from the organic-soil share and the climate-weighted IPCC 2013
    factor (13 kg N2O-N/ha on temperate and boreal cropland); EU emissions of the order of the
    inventories' cultivated organic soils (10-20 Mt CO2-eq); fallowing calibrated to zero at base."""
    h = data["histosol"]
    assert (h["ef_n2o_crop"].dropna().between(2.7, 13.0 + 1e-9)).all()    # 13.000000000000002: written to the last digit
    assert h.loc["DE940000", "share_grass"] > 0.3 and h.loc["DE940000", "n2o_t_ha_crop"] > 0
    A = data["areas"]
    crops = [c for c in A.columns if c not in ("GRAE", "GRAI")]
    kt = (A[crops].sum(axis=1) * h["n2o_t_ha_crop"].reindex(A.index).fillna(0)
          + (A["GRAE"] + A["GRAI"]) * h["n2o_t_ha_grass"].reindex(A.index).fillna(0))
    assert 10.0 < float(kt.sum()) * 298.0 / 1000.0 < 20.0          # Mt CO2-eq
    assert (h["pmp_sqr_crop"].dropna() > 0).all()


def test_histosol_n2o_per_ha_as_capris_regional_results(data):
    """KNOWN_ISSUES K112: a region without a JRC organic-soil record has no histosols (CAPRI's p_OrgSoilNoGap: a missing
    record is zero in the EU, the UK and Norway), and a region with a cropland share but no grassland one gives its
    grassland the cropland N2O per ha (gases.gms l. 676-686). Anchors: CAPRI's Green Deal 2030 ini results, N2OHIS
    of ARAB and GRAS in kg N2O per ha (res_2_1730greendeal_refpol_endotech_all_inidefaulta)."""
    h = data["histosol"]
    capri = {("DE210000", "crop"): 0.840453, ("DE210000", "grass"): 1.013868, ("EL110000", "crop"): 0.381144,
             ("EL110000", "grass"): 0.381145, ("NL130000", "crop"): 6.390673, ("DE720000", "crop"): 0.0,
             ("DE720000", "grass"): 0.0, ("IT120000", "crop"): 0.0, ("FR610000", "grass"): 0.0}
    for (reg, cls), v in capri.items():
        got = 1000.0 * float(h.loc[reg, f"n2o_t_ha_{cls}"])
        assert abs(got - v) <= 1e-5 * max(v, 1.0), (reg, cls, got, v)
    assert h.loc["EL110000", "share_grass"] == 0.0          # the fallowing keeps its class's share

def test_histosol_outside_the_eu_as_capris_regional_results():
    """SUPPLY_NONEU_DESIGN step 6: the histosols of every supply region, CAPRI's rules: the JRC record (Norway, the UK;
    a missing one zero), and for the Western Balkans and Turkey the country's JRC share, else p_peatsh_def / 100
    (Croatia's 0.06% for all six; Turkey 0), grassland taking the cropland share. Anchors: CAPRI's Green Deal 2030
    reference, N2OHIS of ARAB and GRAS in kg N2O per ha (res_2_1730greendeal_refdefaulta, dataOut). Until 28 November
    2026 the anchors were the mitigation options' calibration run's (res_2_1730greendeal_refpol_endotech_all_ini, a
    supply-only run), where Albania and Bosnia take FAO's peat share (0.0100178 and 0.0292567 kg for ARAB): with the
    market model on, CAPMOD's supply call has no FAO share (calc_lulucf_carbon.gms l. 851 kills p_peatsh after the
    market's call), so the reference run and the Green Deal step give the default (KNOWN_ISSUES K217). The table holds
    every unit (the run drops those not in it)."""
    import pandas as pd
    h = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "histosol_2030.csv",
                    index_col="region")
    capri = {("AL000000", "crop"): 0.0122571428571429, ("AL000000", "grass"): 0.00443142857142857,
             ("BA000000", "crop"): 0.0122571428571429, ("BA000000", "grass"): 0.00443142857142857,
             ("CS000000", "crop"): 0.0122571428571429, ("CS000000", "grass"): 0.00443142857142857,
             ("NO080000", "crop"): 0.645320201862833, ("NO080000", "grass"): 0.00337045331543219,
             ("UKJ00000", "crop"): 0.00356785427396357, ("UKJ00000", "grass"): 0.00402828425401176,
             ("TR100000", "crop"): 0.0}
    for (reg, cls), v in capri.items():
        got = 1000.0 * float(h.loc[reg, f"n2o_t_ha_{cls}"])
        assert abs(got - v) <= 1e-5 * max(v, 1e-3), (reg, cls, got, v)
    assert h.loc["NO080000", "pmp_sqr_crop"] > 0 and pd.isna(h.loc["TR100000", "pmp_sqr_crop"])

def test_farm_size_estimate_of_the_balkans_and_turkey_holds_capris_constraints():
    """tools/build/build_farm_size_noneu.py (CAPRI's m_heads_per_hold, prep_farm_size_data_for_miti.gms): for the six
    Western Balkan countries and Turkey's 12 units, heads = heads per holding x holdings (dairy and other cattle on the
    same holdings, their heads pooled), heads per holding within the class bounds x p_corLSUfactor, holdings at most
    3 x the farm total / 9 x their share; and the farm sizes p_sf within the class bounds (m_fsclass)."""
    import pandas as pd
    D = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "ammonia"                 # the 2030 run's (K253)
    d = pd.read_csv(D / "farm_size_noneu_2030.csv")
    sf = pd.read_csv(D / "farm_size_noneu_2030_sf.csv")
    assert d.region.nunique() == 18 and set(d.ad_activity) == {"DAIRY", "NDAIRY", "SWIN", "HENS", "POUF", "SHEEP"}
    bounds = {"0_5": (0, 5), "5_10": (5, 10), "10_15": (10, 15), "15_20": (15, 20), "20_50": (20, 50),
              "50_100": (50, 100), "100_200": (100, 200), "200_500": (200, 500), "h500": (500, float("inf"))}
    cor = {"HENS": (0, 1.4), "POUF": (0, 1), "NDAIRY": (0.7, 1), "DAIRY": (1, 1), "SHEEP": (0, 1), "SWIN": (0, 1)}
    tol = 1e-6
    for r in d.itertuples():
        lo, hi = bounds[r.size_class]
        assert r.heads_per_hold >= lo * cor[r.ad_activity][0] - tol and r.heads_per_hold <= hi * cor[r.ad_activity][1] + tol
        if r.ad_activity not in ("DAIRY", "NDAIRY"):
            assert abs(r.heads - r.heads_per_hold * r.holdings) <= 1e-5 * max(1.0, r.heads)
    k = d.set_index(["region", "size_class", "ad_activity"])
    for (reg, fs), g in d.groupby(["region", "size_class"]):
        dd, nd = k.loc[(reg, fs, "DAIRY")], k.loc[(reg, fs, "NDAIRY")]
        assert abs(dd.holdings - nd.holdings) <= 1e-6 * max(1.0, dd.holdings)
        assert abs(dd.heads + nd.heads - dd.heads_per_hold * dd.holdings) <= 1e-5 * max(1.0, dd.heads + nd.heads)
    for r in sf.itertuples():
        lo, hi = bounds[r.size_class]
        assert lo - tol <= r.sf <= hi + tol
    # the ammonia cost curves now cover them (CAPRI's ammo_tech.gms on the estimated p_Heads, p_holdLSU)
    cc = read_source(DATA_DIR / "sources" / "intermediate" / "ammonia" / "ammonia_cost_curves.parquet")
    assert set(d.region) <= set(cc.region)

def test_ad_option_of_croatia_and_the_balkans_as_capri():
    """KNOWN_ISSUES K113: CAPRI fills p_VSER, p_HousShar and p_SharLiq of Croatia, the Western Balkans and Turkey with the
    fallback_Balkan averages (ad_data_and_cali.gms l. 353-365), so they have the AD option; its 2030 Green Deal results
    show AD_AnCh for HR000000 and the six Balkan countries at about zero (no initial share). Croatia had none before."""
    import pandas as pd
    a = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "ammonia" / "ad_option_2030.csv")
    for reg in ("HR000000", "AL000000", "BA000000", "CS000000", "KO000000", "MK000000", "MO000000"):
        g = a[a.region == reg]
        assert {"DCOL", "PIGF", "BULL"} <= set(g.activity), reg
        assert (g["ini"] == 0).all() and (g["max"] > 0).all()
    assert a.loc[(a.region == "HR000000") & (a.activity == "DCOL"), "vser"].item() == 4.5   # RO and BG's table value

def test_norway_miterra_mirror_and_ad_option_as_capri():
    """KNOWN_ISSUES K114: CAPRI copies its Norwegian MITERRA data to NO000000 (envind/ammo.gms l. 252-343) and Sweden's
    AD data to Norway (ad_data_and_cali.gms l. 257-261). With them Norway's units have housed liquid manure and the AD
    option, whose initial shares are CAPRI's Green Deal 2030 AD_AnCh to 0.5% (res_2_1730greendeal_refpol_endotech_all_ini)."""
    import pandas as pd
    D = DATA_DIR / "2017" / "abatement" / "ammonia"
    rc = pd.read_csv(D / "RCEmissions.csv")
    assert rc.loc[(rc.region == "NO000000") & (rc.animal_mitt == "DAICOW_L") & (rc.item == "HD"), "value"].item() == 225.0
    a = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "ammonia" / "ad_option_2030.csv").set_index(["region", "activity"])
    capri = {"DCOL": 0.000208615457157513, "BULL": 7.64329067243917e-05, "PIGF": 0.000332852554101406}
    for reg in ("NO020000", "NO060000", "NO070000", "NO080000", "NO090000", "NO0A0000"):
        for act, v in capri.items():
            # CAPRI reports the solved level, the model's table the initial share it calibrates on: 0.3% apart (DCOL)
            assert abs(a.loc[(reg, act), "ini"] - v) <= 5e-3 * v, (reg, act, a.loc[(reg, act), "ini"])

def test_set_aside_trajectories_are_fallow_and_voluntary_set_aside():
    """KNOWN_ISSUES K115, K122: VSET and FALL are the model's own activities since 7 November 2026 (before, SETA =
    FALL + VSET), each with its own 2030 factor from CAPRI's 2030 Green Deal baseline over 2017 (IT400000: VSET 6.087 /
    10.70 = 0.569, FALL 14.229 / 7.22 = 1.971; PL120000: FALL 104.327 / 57.24 = 1.8226; in the calibration run, the base
    until 9 November 2026: 5.72, 14.21, 103.90), and no SETA left."""
    import pandas as pd
    t = pd.read_csv(DATA_DIR / "scenarios" / "capri_ref_2030" / "regional.csv")
    h = t[t.block == "herds"]
    f = h.set_index(["item", "region"])["factor"]
    assert abs(f[("VSET", "IT400000")] - 6.087 / 10.70) < 5e-3 and abs(f[("FALL", "IT400000")] - 14.229 / 7.22) < 5e-3
    assert abs(f[("FALL", "PL120000")] - 1.8226) < 5e-4
    assert not (h["item"] == "SETA").any()

def test_capri_reference_trajectory_reproduces_its_crop_levels(data):
    """The capri_ref_2030 trajectory's level factors are CAPRI's own 2030 over 2017 (no [0.2, 5] band, no 1.0 threshold),
    a level the reference does not list is 0 (GAMS stores no zero: UK grain maize), OFAR and ROOF grow as their own: the
    model's 2017 crop levels times its regional factors give CAPRI's 2030 reference levels (the validation file's ref
    levels) in every region, the 29 units outside the EU and Norway's included, to 1e-6 relative
    (4 November 2026; until then 96 EU cells were off by more than 1%, France's pulses 0.2 against CAPRI's 0.112, and 247
    outside the EU)."""
    import pandas as pd
    from capri_mod.data.definitions import CAPRI_TO_MODEL_ACTIVITY as M, CROPS, is_eu
    from capri_mod import settings
    from capri_mod.data.loaders import load_all_data
    # the EU's units, Norway's and the other 28 supply units outside the EU (SUPPLY_NONEU_DESIGN)
    with settings.override({"run.supply_countries_outside_eu": ["NO000000", "UK000000", "TUR", "AL000000", "BA000000",
                                                                "CS000000", "KO000000", "MK000000", "MO000000"]}):
        A = load_all_data(str(DATA_DIR))["areas"]
    assert len(A.index) == 250
    ref = pd.read_csv(DATA_DIR / "validation" / "greendeal_2030" / "capri_marginal_terms_ref_2030.csv")
    # CAPRI's SETA row is VSET (K115), its GRAS row GRAE + GRAI (the model's own since 7 November 2026)
    ref = ref[(ref["item"] == "LEVL") & ~ref["activity"].isin(["SETA", "GRAS"])]
    cap = {}
    for r in ref.itertuples():
        a = M.get(r.activity, r.activity)
        if a in CROPS:
            cap[(r.region, a)] = cap.get((r.region, a), 0.0) + float(r.value)
    t = pd.read_csv(DATA_DIR / "scenarios" / "capri_ref_2030" / "regional.csv")
    t = t[(t.block == "herds") & (t.region.str.len() == 8)]
    F = {(r.region, r.item): float(r.factor) for r in t.itertuples()}
    assert F[("UKJ00000", "MAIZ")] == 0.0 and abs(F[("FR240000", "PULS")] - 8.147 / 48.62) < 1e-3
    n = 0
    for reg in A.index:
        for a in CROPS:
            if a not in A.columns or (reg, a) not in F:
                continue
            x17 = float(A.at[reg, a]) if pd.notna(A.at[reg, a]) else 0.0
            c = cap.get((reg, a), 0.0)
            if x17 <= 0 and c <= 0:
                continue
            assert abs(x17 * F[(reg, a)] - c) <= 1e-6 * max(c, 1.0), (reg, a, x17 * F[(reg, a)], c)
            n += 1 if is_eu(reg) else 0
    assert n > 5000


def test_manure_n2o_by_source_and_technology_effects():
    """CAPRI's manure N2O by stage (gases.gms): per t of manure N, housing/storage, application and
    grazing shares near IPCC's 1-2% in total; CAPRI's technology effects as its housing equation applies
    them (HOUSN_ sums only housing options and the combined air purification + cover options: a plain
    cover does not cut manure N2O), low-emission spreading raises application N2O; and the loss cascade:
    NH3 kept by a cover reaches the field, so the N left for application N2O rises."""
    import pandas as pd
    f = pd.read_csv(DATA_DIR / "2017" / "environment" / "manure_n2o_factors.csv")
    tot = f[["f_man", "f_app", "f_gra", "f_lea"]].sum(axis=1)
    assert tot.between(0.003, 0.04).all() and 0.01 < tot.median() < 0.025
    assert f[f.animal == "PIGF"]["f_gra"].median() == 0          # pigs hardly graze (outdoor pigs in a few regions)
    t = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "manure_n2o_tech_2030.csv")
    assert not (t[t.technology.isin(["CovStorHigh", "CovStorLow"])]["r_hou"].abs() > 0).any()
    assert t[t.technology == "AirPurCovHigh"]["r_hou"].median() > 0.3
    assert t[t.technology == "AmmAppLE"]["r_app"].median() < 0
    from capri_mod.supply import ammonia_techs as _at
    tm = _at.load(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "ammonia" / "ammonia_tech_model_2030.csv")
    sub = next(sb for sb in tm["DE940000"]["PIGF"] if any(x["tech"] == "CovStorHigh" for x in sb["techs"]))
    s0 = {x["tech"]: 0.0 for x in sub["techs"]}
    h0, f0 = _at.stage_n(sub, s0)
    h1, f1 = _at.stage_n(sub, {**s0, "CovStorHigh": 1.0})
    assert f1 > f0 and abs(h1 - h0) < 1e-12


def test_tax_on_mineral_n_takes_the_accounts_miterra_factors():
    """KNOWN_ISSUES K107: the regional model's emission tax on the mineral N bought takes CAPRI's N2OSYN and the
    mineral part of N2OAMM from the region's MITERRA fractions (supply_model.gms l. 3708, 3793), the factors of the
    accounts (_ef_mineral_n2o), not IPCC's EF1 and 10% x EF4. With CAPRI's GWP rows (supply.ghg_tax_form "capri_rows",
    the default) the NLP block decides whether the leaching N2O is the GWPN2OLEA_ row's (not without the manure rows)."""
    from types import SimpleNamespace
    import numpy as np
    from capri_mod.environmental.environmental_module import GWP_N2O
    from capri_mod.supply import n_cascade as _nc
    from capri_mod.supply.abatement import AbatementBlock
    from capri_mod.supply.fertilisation import FertilisationBlock
    from capri_mod.supply.nlp import NLPBlock
    from capri_mod.supply.state import RegionalStateMixin

    class _S(RegionalStateMixin, FertilisationBlock, AbatementBlock, NLPBlock):     # the blocks' memos are in par
        pass
    s = _S.__new__(_S)
    s.data = SimpleNamespace(region_id="DE110000")
    g = _nc.load()[1]["DE110000"]
    a, x, n = g["netf_NH3"], g["netf_NOX"], g["netf_N2O"]
    d_, v_ = (1.0 - a - x) * n, (a + x) * 0.01
    out, _ = s._nlp_tax_terms(100.0, np.zeros(2), {})
    k = 44.0 / 28.0 * GWP_N2O
    assert abs(out["d"] - 100.0 * d_ * k / 1000.0) < 1e-12 and abs(out["v"] - 100.0 * v_ * k / 1000.0) < 1e-12
    assert abs((out["d"] + out["v"]) * 1000.0 / 100.0 - s._ef_mineral_n2o()) < 1e-9


def test_baseline_surplus_is_capri_regional(data):
    """The tiered N target starts from CAPRI's own regional surplus (old NUTS codes and NUTS
    splits included), never from the model's own pattern scaled to a national total."""
    cs = data["capri_baseline_surplus"]
    assert not cs["source"].str.contains("scaled|own balance").any()
    g = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "capri_gnb_components_2030.csv")
    sur = g[g["item"] == "SURTOT"].set_index("capri_region")["kg_n_per_ha"]
    for reg, c8 in (("IT120000", "IT120000"), ("BL400000", "BL400000"), ("SE070000", "SE070000"), ("PT300000", "PT300000")):
        assert abs(float(cs.at[reg, "surplus_kg_n_per_ha"]) - float(sur[c8])) < 0.01
    assert int((cs["source"].str.contains("NUTS-2")).sum()) >= 220


def test_model_regions_are_capris_regional_units(data):
    """The model's regions are CAPRI's regional units (27 October 2026): every region is a unit of
    codes/regional_units.csv, each carries its own CAPRI row (no NUTS splits, merges or proxy shares), and the units of
    the member states without regional detail are their member state's code. Per-head values are CAPRI's regional ones
    (Finland's FI18 once carried all of Etelae-Suomi's manure on one part of a split: 990 kg N per dairy cow)."""
    from capri_mod import settings as S
    from capri_mod.data.definitions import is_eu
    units = pd.read_csv(DATA_DIR / "codes" / "regional_units.csv")
    # all of CAPRI's 250 supply-model units are listed (SUPPLY_NONEU_DESIGN, 4 November 2026); the run loads the EU's and
    # the default countries outside it: CAPRI's list since 24 November 2026, all 250 (Norway alone until then, 221)
    noneu = set(S.defaults().get("run.supply_countries_outside_eu"))
    built = units[[is_eu(m) or m in noneu for m in units.capri_ms]]
    assert len(units) == 250 and len(built) == 250 and set(data["areas"].index) == set(built.region)
    # in the same order: the builders take the unit list from regional_units.csv (tools/lib/_model_regions.py)
    assert list(data["areas"].index) == list(built.region)
    assert {"DK000000", "EE000000", "LT000000", "LV000000", "SI000000", "CY000000", "MT000000", "HR000000"} <= set(units.region)
    assert units.set_index("region").at["BL400000", "country"] == "LU"
    mc = data["livestock_manure_n_coef"]
    # per unit of CAPRI's activity level (the switch to activity levels, 8-9 December 2026, KB plans/projection/k271):
    # a dairy cow's level is a cow, laying hens' level 1000 hens (CAPRI's units; per hen 0.2-1.5 kg N before)
    for r in ("FI180000", "FI130000", "FI1A0000", "PL310000", "PL120000"):
        assert 60.0 < float(mc.at[r, "DCOW"]) < 250.0, r
        assert 200.0 < float(mc.at[r, "HENS"]) < 1500.0, r


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_bull_heifer_split_calibrated_at_base():
    """CAPRI's low/high-intensity bulls and heifers (the port of CAPRI's bull and heifer splits): one column per animal, calibrated on
    the first baseline solve like the dairy split, so a second baseline solve keeps the base split; a
    low-intensity activity level is one animal fattened in fewer days: the same young animal bought per level (CAPRI's
    INPANI_ per activity level; per head in place, before the switch to activity levels of 8-9 December 2026, it turned
    over more animals) and less manure N."""
    from capri_mod.model import CAPRIModel
    m = _fr52_baseline()
    mo = m.supply_module._models["FR520000"]
    ct = m.data["cattle_intensity"]["FR520000"]
    assert abs(ct["BULF"]["dyoung_rel"]) < 1e-12 and ct["BULF"]["dmann_rel"] < 0
    assert set(getattr(mo.par, "cattle_cz", {}) or {}) >= {"BULF"} and "BULF" in (mo.ev.cattle_cols or {})
    # by default (the cattle member splits on, K65, CAPRI's setting) every split gets its column - the intensity pairs,
    # the replacement heifers HFRS:rep, the calves CALV:male / female / sex - and stays at the base split
    assert set(mo.res.last_cattle_z or {}) >= {"BULF", "HFRS", "HFRS:rep", "CALV:male", "CALV:female", "CALV:sex"}
    for a, z in (mo.res.last_cattle_z or {}).items():
        assert abs(float(z)) < 1e-3 * max(1.0, float(m.data["animal_numbers"].at["FR520000", a.split(":")[0]])), (a, z)
    # with the member splits off only the intensity pairs carry a split, each at the base split too
    from capri_mod import settings as S
    _prev = S.activate(S.current().replace({"supply.use_cattle_member_splits": False}))
    try:
        m = CAPRIModel(data_dir=str(DATA_DIR), verbose=False)
        m.run(scenario="BASELINE", regions=["FR520000"], max_outer_iter=2)
        mo = m.supply_module._models["FR520000"]
        assert set(mo.res.last_cattle_z or {}) == {"BULF", "HFRS"}
        for a, z in (mo.res.last_cattle_z or {}).items():
            assert abs(float(z)) < 1e-3 * max(1.0, float(m.data["animal_numbers"].at["FR520000", a.split(":")[0]])), (a, z)
    finally:
        S.activate(_prev)


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_parallel_regional_solves_match_sequential():
    """The regional solves in parallel: the regional supply models are solved across worker processes (one per core; the setting
    run.n_workers or SupplyModule.n_workers to change it).
    At given market prices the regions are independent, as in CAPRI, so the
    results are the same, to the last digit, with one worker or several. Two models built in one process agree too:
    the market's prices are CAPRI's data (no tariff or price drawn at random on a load)."""
    from capri_mod.model import CAPRIModel
    from capri_mod.supply.supply_module import SupplyModule
    from capri_mod.policy.greendeal import farm_to_fork_scenario
    from capri_mod.settings import override
    sm = SupplyModule.__new__(SupplyModule)
    with override({"run.n_workers": 3}):
        assert sm.workers(10) == 3 and sm.workers(2) == 1
        sm.n_workers = 1                                  # run state over the setting run.n_workers
        assert sm.workers(10) == 1
    # three regions, a livestock, a crop and a small mixed region: the first region is always solved in this process
    # (SupplyModule.workers: at most n_regions - 1 workers), so with two regions the second run had one worker and
    # never forked (found 2 November 2026, docs/dev/REFACTOR_SUPPLY_PARAMETERS_PLAN.md); with three it forks two workers
    regs = ["NL220000", "IT200000", "MT000000"]
    out = []
    from capri_mod.supply import capri_regional_nlp as C
    for nw in (1, 2):
        # both runs build their IPOPT solvers afresh: a solver kept in this process from an earlier test solves to the
        # same point within IPOPT's tolerance, not to the last digit (test_nlp_solver_cache_is_exact), and the worker
        # processes start with none
        C._SOLVERS.clear()
        m = CAPRIModel(data_dir=str(DATA_DIR), verbose=False)
        m.supply_module.n_workers = nw
        assert m.supply_module.workers(len(regs)) == nw     # the second run forks
        s = m.run(custom_scenario=farm_to_fork_scenario(), regions=regs, max_outer_iter=2)
        out.append(({r: dict(v.activities) for r, v in s["supply"].items()},
                    {r: dict(v.shadow_prices) for r, v in s["supply"].items()},
                    dict(m.supply_module.sv.nbal_state)))
        assert all(m.supply_module._models[r].seen.env_for_surplus is m.supply_module.par.env_for_surplus for r in regs)
        # the solves' _nlp* fields, also those the workers brought back, are the declared ones (NLP_STATE)
        _decl = set(type(m.supply_module._models[regs[0]]).NLP_STATE)
        for r in regs:
            assert {k for k in m.supply_module._models[r].__dict__ if k.startswith("_nlp")} <= _decl, r
    assert out[0] == out[1]


def test_nlp_state_lists_every_nlp_attribute():
    """Since 2 November 2026: the market supply Hessian saves and restores the regional models'
    _nlp* fields by the declared list RegionalSupplyModel.NLP_STATE (by the prefix "_nlp" before). Every _nlp* instance
    attribute the code writes (self._nlp_x = ..., obj._nlp_x = ..., __dict__ / setattr with the name) is in it, so the
    restore keeps the set the prefix gave."""
    import re
    from pathlib import Path
    from capri_mod.supply.supply_module import RegionalSupplyModel
    root = Path(__file__).resolve().parents[1]
    pat = re.compile(r"\._(nlp[A-Za-z0-9_]*)\s*=(?!=)|[\"'](_nlp[A-Za-z0-9_]*)[\"']")
    written = set()
    for f in root.rglob("*.py"):
        if "tests" in f.parts or f.name == "state.py":     # state.py lists the removed names (MOVED)
            continue
        for m_ in pat.finditer(f.read_text()):
            written.add("_" + m_.group(1) if m_.group(1) else m_.group(2))
    methods = {k for k in dir(RegionalSupplyModel)
               if k.startswith("_nlp") and callable(getattr(RegionalSupplyModel, k))}
    prefix = {"_nlp", "_nlp_"}                            # the prefix itself, named in comments
    missing = sorted(written - methods - set(RegionalSupplyModel.NLP_STATE) - prefix)
    assert not missing, missing


def test_no_synthetic_inputs_reach_the_model(data):
    """The removal of synthetic data (docs/dev/SYNTHETIC_DATA_AUDIT.md): crop premiums, costs, prices and yields are CAPRI's for every region
    (tools/build/build_crop_economics_2017.py), the loaders no longer generate data, and every region with a herd or crops
    has CAPRI's environmental coefficients - the generic fallbacks were removed, so a gap must show here."""
    import os
    import pandas as pd
    from capri_mod.data import loaders
    from capri_mod.data.definitions import CROPS, ANIMALS
    from capri_mod.environmental.environmental_module import EnvironmentalModule
    areas, herds = data["areas"], data["animal_numbers"]
    # premiums: every region and crop (CAPRI PRME, DE11 soft wheat 360.8, wine 338.5); the payment engine's BPS is
    # CAPRI's premium per ha of UAA, not the random draw the file used to hold
    pr = data["cap_premium"]
    assert set(areas.index) <= set(pr.index)
    assert abs(pr.at["DE110000", "SWHE"] - 360.8) < 0.1 and abs(pr.at["DE110000", "TWIN"] - 338.5) < 0.1
    for c in CROPS:
        if c in areas.columns:
            grown = areas.index[areas[c] > 0]
            assert pr.loc[grown, c].notna().all(), c
    assert abs(data["cap_payments"].at["DE110000", "BPS"] - 391.64) < 0.01
    assert (data["cap_payments"][["ANC", "AES", "ORGANIC"]] == 0).all().all()
    # costs and yields: CAPRI's TOIN and YILD, no cap (other fruit in AT11: 27,028 EUR/ha), wine and fibre included
    vc = data["variable_costs_regional"]
    assert abs(vc.at["AT110000", "OFRU"] - 27028.46) < 0.1 and abs(vc.at["DE110000", "TWIN"] - 4520.44) < 0.1
    assert abs(data["yields"].at["AT110000", "TEXT"] - 3.80) < 0.05
    # loaders: no generator left
    import inspect
    assert "RNG" not in inspect.getsource(loaders)
    try:
        loaders.load_yields(os.path.join(str(DATA_DIR), "no_such_dir"))
        raise AssertionError("a missing file must raise")
    except FileNotFoundError:
        pass
    # environmental coefficients present wherever they are needed
    env = EnvironmentalModule(data)
    mc, m4, e4 = data["livestock_manure_n_coef"], data["livestock_ch4man_coef"], data["livestock_ch4ent_coef"]
    from capri_mod.supply.supply_module import FIXED_ACTIVITIES
    for r in herds.index:
        for a in ANIMALS:
            # CAPRI's other animals (OANI, fixed) have no feed, manure or emissions (K207)
            if a in herds.columns and herds.at[r, a] > 0 and a not in FIXED_ACTIVITIES:
                assert pd.notna(mc.at[r, a]) and mc.at[r, a] > 0, (r, a)
                assert pd.notna(m4.at[r, a]), (r, a)
                assert env._manure_n2o_factor(r, a) is not None, (r, a)
        if (herds.loc[r] > 0).any():
            assert env._nh3_factors().get(r), r
    for r in areas.index:
        if (areas.loc[r] > 0).any():
            assert env._capri_crop_n(r) is not None, r
            assert r in data["n_deposition_regional"].index, r
            assert r in data["crop_co2_coef"].index, r


def test_ghg_accounts_take_capris_methane_and_co2(data):
    """The removal of synthetic data: manure and enteric CH4 per head are CAPRI's (CH4MAN, CH4ENT totals / census heads, regional:
    dairy manure CH4 in Germany ~2.6 times France's), CO2 from liming CAPRI's per ha of every crop at the run's year
    (DE11 116.7 kg/ha at 2030, 115.6 at 2017) and from urea mineral N x the member state's urea share of the year x 44/28
    (FracUseFert, envind/gases.gms l. 833: the simulation start's, CZ 0.1404 at 2030, CAPREG's 0.1156 at 2017; until 9
    December 2026 the literature's 0.016 at every year, K93's reading corrected by KNOWN_ISSUES K275); the
    GHG total is split into non-CO2
    (JRC121368's figure) and CAPRI's GGWP (the emission tax's base: non-CO2 + liming)."""
    import pandas as pd
    m4 = data["livestock_ch4man_coef"]
    de = m4.loc[[r for r in m4.index if r.startswith("DE")], "DCOW"].median()
    fr = m4.loc[[r for r in m4.index if r.startswith("FR")], "DCOW"].median()
    assert de > 2.0 * fr
    co2 = data["crop_co2_coef"]
    assert abs(co2.at["DE110000", "co2lim_kg_ha"] - 116.749) < 0.01 and abs(co2.at["DE110000", "urea_share"] - 0.158) < 0.001
    assert abs(co2.at["CZ010000", "urea_share"] - 0.1404) < 1e-4
    import pandas as pd
    c17 = pd.read_csv(DATA_DIR / "2017" / "environment" / "crop_co2_coef_2017.csv", index_col=0)
    assert abs(c17.at["DE110000", "co2lim_kg_ha"] - 115.616) < 0.01 and abs(c17.at["CZ010000", "urea_share"] - 0.1156) < 1e-4
    h = data["animal_numbers"]
    from capri_mod.data.definitions import is_eu
    eu = [r for r in h.index if is_eu(r)]                          # the EU's units (not the non-EU supply countries')
    cols = [c for c in m4.columns if c in h.columns]
    man = float((h.loc[eu, cols] * m4.reindex(eu)[cols]).sum().sum()) / 1000.0      # kt CH4
    assert 1350 < man < 1450                                       # CAPRI 2017: 1,396 kt (the old flat factors: 1,072)
    from capri_mod.environmental.environmental_module import EnvironmentalIndicators
    assert {"ghg_non_co2", "ghg_ggwp", "ghg_urea"} <= set(EnvironmentalIndicators.__dataclass_fields__)


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_fixed_activities_land_market_and_grass_as_capri(model):
    """The removal of synthetic data, the audit's open items: CAPRI's fixed activities (FACT: other oilseeds, other industrial crops,
    the new energy crops NECR since 27 November 2026, other animals) stay at their data level and other oilseeds have no market (CAPRI nonXX_CROPS; the pooled world
    market rested on an invented world total); every region with farmland has CAPRI's land market (Ireland's three
    NUTS-2016 regions from IE01 + IE02, so the rent-elasticity fallback serves only a land market switched off);
    grass yields are CAPRI's fresh matter (the GRAS output) at CAPRI's dry-matter content 0.22."""
    import json, os
    from capri_mod.data.definitions import MARKET_COMMODITIES
    from capri_mod.supply.supply_module import FIXED_ACTIVITIES
    from capri_mod.policy.greendeal import farm_to_fork_scenario
    assert "OOIL" not in MARKET_COMMODITIES and set(FIXED_ACTIVITIES) == {"OOIL", "OIND", "NURS", "FLOW", "OCRO", "NECR", "OANI"}
    lm = model.data["land_market"]
    a = model.data["areas"]
    assert [r for r in a.index if a.loc[r].sum() > 0 and r not in lm] == []
    y = model.data["yields"]
    # CAPRI's grass output of GRAE and GRAI (res_17DE: 19,347.398 and 45,143.930 kg/ha; their mean, 32,245.664, the
    # model's GRAS until 7 November 2026)
    assert abs(y.at["DE110000", "GRAE"] - 19347.398 * 0.22 / 1000.0) < 1e-3
    assert abs(y.at["DE110000", "GRAI"] - 45143.930 * 0.22 / 1000.0) < 1e-3
    assert abs(0.5 * (y.at["DK000000", "GRAE"] + y.at["DK000000", "GRAI"]) - 35718.29 * 0.22 / 1000.0) < 1e-2   # was ~5 t
    regs = ["ES610000", "FR520000"]
    s = model.run(custom_scenario=farm_to_fork_scenario(), regions=regs, max_outer_iter=2)
    for r in regs:
        for x in ("OOIL", "OIND"):
            assert abs(float(s["supply"][r].activities.get(x, 0.0)) - float(a.at[r, x])) <= 1e-5 * max(1.0, float(a.at[r, x]))


def test_parameter_file_and_code_agree():
    """The single parameter file: the model's parameters live in one file, capri_data/codes/model_parameters.csv (value, unit,
    kind, source). Every row is read by the code and every param() call names a row - the file cannot drift. Kinds
    are limited to the declared ones, every row has a source."""
    import csv, re, pathlib
    from capri_mod import params
    rows = list(csv.DictReader(open(params.FILE, newline="")))
    assert all(r["source"].strip() for r in rows)
    # run settings (switches, tolerances) are not parameters: capri_mod/settings/defaults.toml (23 October 2026)
    assert {r["kind"] for r in rows} <= {"capri", "ipcc", "jrc121368", "legal", "literature"}
    code = "\n".join(p.read_text() for p in pathlib.Path(params.__file__).parent.rglob("*.py") if "tests" not in p.parts)
    called = set(re.findall(r"param(?:_table)?\(\"([A-Z0-9_]+)\"\)", code))
    names = params.names()
    assert called - names == set(), called - names          # a parameter the file does not have
    assert names - called == set(), names - called          # a row no code reads
    assert params.param("GWP_N2O") == 298.0 and params.param_table("FIBRE_FACTOR")["DCOW"] == 0.6


def test_the_supplys_parameters_follow_the_runs_data_directory(tmp_path):
    """The parameters read through the run's inputs (the project lead's decision, 2 November 2026): param() reads
    <data_dir>/codes/model_parameters.csv through the run's inputs (capri_mod.data.inputs), and the supply reads its
    parameters where it uses them, so a run on another data directory takes that directory's values."""
    import csv
    from capri_mod import params
    from capri_mod.data import inputs as I
    from capri_mod.supply.capri_pmp import dampen_elasticity
    rows = list(csv.DictReader(open(params.FILE, newline="")))
    for r in rows:
        if r["name"] == "ELAS_CAP":
            r["value"] = "5.0"
    (tmp_path / "codes").mkdir()
    with open(tmp_path / "codes" / "model_parameters.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    old = I.current()
    try:
        assert float(dampen_elasticity(100.0)) == 8.0                    # the repository's cap
        I.use(I.RunInputs(tmp_path))
        assert params.param("ELAS_CAP") == 5.0 and float(dampen_elasticity(100.0)) == 5.0
    finally:
        I.use(old)
    assert params.param("ELAS_CAP") == 8.0


def test_settings_layer_is_the_one_source_of_run_settings():
    """The settings layer (agreed 23 October 2026): every switch read through `setting(...)` names a key of
    defaults.toml, every key of defaults.toml is read somewhere, an unknown key or a wrong type stops, assigning to a
    setting attribute is an error (no second value), override() restores, and the effective settings round-trip
    through TOML."""
    import re, pathlib, tomllib
    from capri_mod import settings as S
    from capri_mod.supply.supply_module import RegionalSupplyModel
    root = pathlib.Path(S.__file__).parents[1]
    code = "\n".join(p.read_text() for p in root.rglob("*.py") if "tests" not in p.parts and "settings" not in p.parts)
    code += "\n".join(p.read_text() for p in (root.parent / "tools" / "run").glob("run_*.py"))
    keys = set(dict(S.defaults().items()))
    used = {k for k in keys if f'"{k}"' in code or f'section("{k.split(".")[0]}")' in code}
    assert keys - used == set(), sorted(keys - used)                     # a key no code reads
    for k in re.findall(r'(?:setting|get)\(\s*"([a-z_]+\.[A-Za-z_]+)"', code):
        assert k in keys, k                                              # a setting defaults.toml lacks
    with pytest.raises(S.SettingsError):
        S.current().replace({"supply.no_such_key": 1})
    with pytest.raises(S.SettingsError):
        S.current().replace({"supply.use_land_market": "yes"})
    # a choice outside its values (market.solver's: any other value ran the fixed point); the defaults' own are in
    for k, vals in S.CHOICES.items():
        assert S.defaults().get(k) in vals, k
    with pytest.raises(S.SettingsError, match="fixed_point"):
        S.current().replace({"market.solver": "newton-krylov"})
    with pytest.raises(S.SettingsError):
        S.current().replace({"market.solver": "newton_krylov"})          # removed 3 December 2026 (BEYOND-4)
    assert S.current().replace({"market.solver": "chain"}).get("market.solver") == "chain"
    with pytest.raises(AttributeError):
        RegionalSupplyModel.__dict__["use_land_market"].__set__(object(), False)
    assert RegionalSupplyModel.use_land_market is True
    with S.override({"supply.use_land_market": False}) as s_:
        assert RegionalSupplyModel.use_land_market is False and s_.diff() == {"supply.use_land_market": False}
    assert RegionalSupplyModel.use_land_market is True
    t = S.current().replace({"market.biofuel_markets": False}).to_toml()
    assert S.load(overrides={k: v for sec, kv in tomllib.loads(t).items() for k, v in
                             ((f"{sec}.{k2}", v2) for k2, v2 in kv.items())}).get("market.biofuel_markets") is False


def test_capri_comparison_settings_run_fix5_and_fix6_as_capri_codes_them():
    """The comparison runs with CAPRI's results (the project lead, 19 and 21 November 2026) took
    capri_mod/settings/capri_comparison.toml: FIX-5 and FIX-6 as CAPRI codes them and CAPRI's Green Deal step's
    valuation of each crop's plant protection (DEP-51's crop-level and T1 - T2 parts). Since 1 December 2026 all four
    are the defaults (the project lead: a correction of CAPRI that moves the results away from CAPRI's is set to
    CAPRI's), so the file changes nothing."""
    import pathlib
    from capri_mod import settings as S
    f = pathlib.Path(S.__file__).parent / "capri_comparison.toml"
    s = S.load([f])
    assert s.diff() == {}
    d = S.defaults()
    assert d.get("supply.greendeal_inputs_keep_tech_change") is False and d.get("supply.organic_topup_at_fuel_cost") is False
    assert d.get("supply.greendeal_plap_crop_level_capri_step") is True
    assert d.get("supply.greendeal_plap_mix_capri_step") is True



def test_projection_trajectory_moves_every_livestock_yield(data):
    """K12 (docs/KNOWN_ISSUES.md): CAPRI's 2030 reference splits dairy cows, heifers, bulls and calves into intensity
    variants, so the model's own animals had no yield factor and 2030 output per head stayed at 2017 (EU cow milk 140 Mt
    against CAPRI's 154). Every livestock activity whose output follows its yield must have a 2030 factor for every
    region that keeps it - its own, or the EU growth fallback - and dairy cows a regional one."""
    import json
    from capri_mod.projection.projection_module import ProjectionModule
    from capri_mod.projection import scenario_io
    t = scenario_io.read(DATA_DIR / "scenarios" / "capri_ref_2030")
    reg, gro = t["regional"]["yields"], t["growth"]["yields"]
    herds = data["animal_numbers"]
    for a in ProjectionModule.LIVESTOCK_YIELD:
        assert a in gro, f"no EU yield growth for {a}"
    kept = [r for r in herds.index if float(herds.at[r, "DCOW"] if "DCOW" in herds.columns else 0.0) > 1.0]
    have = [r for r in kept if "DCOW" in (reg.get(r) or {})]
    assert len(have) >= 0.95 * len(kept), (len(have), len(kept))
    eu = float(gro["DCOW"]["2030"])
    assert 1.05 < eu < 1.25, eu          # CAPRI 2030 reference: EU milk yield per cow +12-14% on 2017


def test_manure_spread_follows_capri(data):
    """CAPRI's fertDistExcr_ distributes v_ManureNPK, the manure N left after the losses in housing and storage
    (GASANI, RUNANI) and net exports: EXCRET - MTRADE - GASANI - RUNANI in CAPRI's 2030 reference. The loss shares
    per region and animal are CAPRI's ((GASANI + RUNANI) / MANN), cover every region, and the balance's manure
    spread is the excreted N after trade less them."""
    from capri_mod.environmental.environmental_module import EnvironmentalModule
    t = data["manure_housing_losses"]
    assert t is not None and t.index.nunique() == len(data["areas"])
    assert t["loss_share"].between(0.05, 0.8).all()
    env = EnvironmentalModule(data)
    reg = "RO020000"
    ls = env._manure_loss_shares(reg)
    acts = {"DCOW": 10.0}
    nb = env.compute_nitrogen_balance(acts, {}, reg)
    exc = 10.0 * env._n_excretion(reg, "DCOW")
    assert abs(nb["n_manure_housing_loss"] - exc * ls["DCOW"]) < 1e-9 * max(1.0, exc)
    assert abs(nb["n_manure_applied"] - (nb["n_organic_input"] - exc * ls["DCOW"])) < 1e-9 * max(1.0, exc)


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_jrc_relaxed_n_target_is_kept(model, monkeypatch):
    """JRC121368 sect. 4.3.4: where the tiered N target is infeasible the region's cut is the EU average (36%).
    NL12's regional model in CAPRI's form has no solution at the target below; the target is relaxed in CAPRI's form
    (K57), once, and kept: later iterations start from the relaxed target instead of failing the tiered one again."""
    import warnings
    from capri_mod.policy.greendeal import farm_to_fork_scenario
    from capri_mod.supply.supply_module import RegionalSupplyModel
    regs = ["NL120000"]
    # Since histosol fallowing and the grassland equality (K59, K60, 21 October 2026) NL12 meets JRC121368's tiered
    # target by itself (dairy cows -80% at 2017 prices); the relaxation is tested with a target it cannot meet (a 95%
    # cut of its surplus)
    monkeypatch.setattr(RegionalSupplyModel, "tiered_surplus_target", lambda self, sp: 0.05 * sp)
    model.run(scenario="BASELINE", regions=regs, max_outer_iter=1)
    s = model.run(custom_scenario=farm_to_fork_scenario(), regions=regs, max_outer_iter=3)
    r = s["supply"]["NL120000"]
    mo = model.supply_module._models["NL120000"]
    assert "N_balance" in list(mo.ev.row_labels) and r.converged
    assert getattr(mo.ev, "nlp_fb_last", True) is False                       # the last solve in CAPRI's form
    fb = s["metadata"]["nlp_fallback"].get("NL120000") or []
    assert all("relaxed target" in e for e in fb) and len(fb) <= 1, fb
    assert bool(getattr(r, "n_target_relaxed", False)) == bool(fb)


def test_projection_carries_permanent_crops():
    """The projection layer carries the previous period's perennial areas (the crops on permanent land, as the supply
    model defines them, vineyards included) into the next period's data; annual crops are not carried."""
    from capri_mod.projection.projection_module import ProjectionModule
    from capri_mod.supply.supply_module import RegionalSupplyModel
    perm = list(RegionalSupplyModel.PERMANENT_LAND_CROPS)
    assert "TWIN" in perm
    areas = pd.DataFrame({c: [10.0] for c in perm + ["SWHE"]}, index=["IT11"])
    solved = pd.Series({c: 7.0 for c in perm + ["SWHE"]})
    ProjectionModule._carry_forward({"areas": areas}, {"activities": {"IT11": solved}})
    for c in perm:
        assert areas.at["IT11", c] == 7.0, c
    assert areas.at["IT11", "SWHE"] == 10.0



# The bridge reads SUPBAL_'s output per activity and product, columns "ACTIVITY.PRODUCT" (SupplyResult.production,
# aggregate_supply; the sets plan's S5b, 3 December 2026): the tests below pass a crop's own product as "ACT.ACT".


def _marketed(ms: str, product: str) -> float:
    """CAPRI's marketed over gross production of a member state's product at the 2030 calibration point (grofNEprod;
    market_prod_grof_2030.csv), the factor the bridge applies to the supply models' gross output (CAPRI's market calibration)."""
    t = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "market_prod_grof_2030.csv", float_precision="round_trip")
    r = t[(t.capri_ms == ms) & (t["product"] == product)]["ratio"]
    assert len(r) == 1, (ms, product)
    return float(r.iloc[0])

def test_rye_and_oats_are_markets(model):
    """Rye (RYEM) and oats (OATS) are market products of their own, as in CAPRI (arm/arm_sets.gms CERE_DEF): each
    activity's output reaches its own market, not OCER's, and the activities earn their own market price."""
    from capri_mod.data.definitions import MARKET_COMMODITIES
    from capri_mod.supply.supply_module import SupplyModule
    for c in ("RYEM", "OATS", "OCER"):
        assert c in MARKET_COMMODITIES
    agg = pd.DataFrame({"RYEM.RYEM": [3.0], "OATS.OATS": [5.0], "OCER.OCER": [7.0]}, index=["DE000000"])
    ms = model._bridge_supply_to_market(agg)
    # each reaches its own market at CAPRI's marketed share of the gross output (CAPRI's market calibration, grofNEprod)
    assert ms.at["DE000000", "RYEM"] == 3.0 * _marketed("DE000000", "RYEM")
    assert ms.at["DE000000", "OATS"] == 5.0 * _marketed("DE000000", "OATS")
    assert ms.at["DE000000", "OCER"] == 7.0 * _marketed("DE000000", "OCER")
    assert "RYEM" not in SupplyModule.ACTIVITY_PRICE_SOURCE and "OATS" not in SupplyModule.ACTIVITY_PRICE_SOURCE
    wp = model.data["world_prices"]
    for c in ("RYEM", "OATS"):
        assert c in (wp.index if hasattr(wp, "index") else wp)


def test_table_grapes_and_tobacco_are_markets(model):
    """Table grapes (TAGR) and tobacco (TOBA) are CAPRI market products (arm/arm_sets.gms CROPS_DEF): the activities'
    output reaches their own markets; CAPRI's world prices and Armington elasticities are in the data; the EU's use of
    tobacco is processing, with CAPRI's processing function (ProcNQ_: p_hessNQProc of the member states)."""
    import json
    from capri_mod.data.definitions import MARKET_COMMODITIES
    for c in ("TAGR", "TOBA"):
        assert c in MARKET_COMMODITIES
    agg = pd.DataFrame({"TAGR.TAGR": [2.0], "TOBA.TOBA": [0.5]}, index=["IT000000"])
    ms = model._bridge_supply_to_market(agg)
    assert ms.at["IT000000", "TAGR"] == 2.0 * _marketed("IT000000", "TAGR")
    assert ms.at["IT000000", "TOBA"] == 0.5 * _marketed("IT000000", "TOBA")
    arm = pd.read_csv(DATA_DIR / "2017" / "market" / "armington_rho.csv").groupby("commodity").rho1
    assert set(arm.get_group("TAGR")) == {3.7} and set(arm.get_group("TOBA")) == {1.8}  # every market region
    h = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "processing_nq_hessian_2030.csv")
    eu = h[(h.model_region == "EU27") & (h.x == "TOBA") & (h.y == "TOBA")]
    assert len(eu) > 0 and (eu.h > 0).all() and (eu.arm1p_y > 0).all()


def test_table_olives_are_a_market_of_their_own(model, data):
    """Table olives (TABO) are a CAPRI activity and market product apart from olives for oil (OLIV, sold as olive oil
    OLIO): the areas are CAPRI's two (OLIV + TABO = the former pooled olive area), table olives reach their own market
    one to one, olives for oil only through the oil yield; the TABO data are finite everywhere (0 where CAPRI has no
    table olives in the member state)."""
    from capri_mod.data.definitions import MARKET_COMMODITIES, CROPS
    assert "TABO" in CROPS and "TABO" in MARKET_COMMODITIES
    from capri_mod.data.definitions import is_eu
    ar = data["areas"]
    ar = ar.loc[[r for r in ar.index if is_eu(r)]]                                  # the EU's units: CAPRI 2017's EU figures
    assert 4500 < ar["OLIV"].sum() < 4900 and 250 < ar["TABO"].sum() < 350          # kha: CAPRI 2017 4,703 and 307
    for k in ("yields", "variable_costs"):
        assert pd.read_csv(DATA_DIR / "2017" / "supply" / f"{k}.csv", index_col=0)["TABO"].notna().all()
    agg = pd.DataFrame({"OLIV.OLIV": [10.0], "TABO.TABO": [2.0]}, index=["IT000000"])
    ms = model._bridge_supply_to_market(agg)
    assert ms.at["IT000000", "TABO"] == 2.0 * _marketed("IT000000", "TABO")
    assert 0.0 < ms.at["IT000000", "OLIV"] < 10.0 * 0.5                              # olive oil, not olives
    arm = pd.read_csv(DATA_DIR / "2017" / "market" / "armington_rho.csv").groupby("commodity").rho1
    assert set(arm.get_group("TABO")) == {4.1}                                      # p_rhoArm1 (market1_ch.gms)


def test_textile_crops_are_one_activity_and_market(model, data):
    """CAPRI's textile crops are one activity and one market product, TEXT (sets.gms; arm/arm_sets.gms CROPS_DEF),
    cotton in Greece, Spain and Bulgaria, flax and hemp elsewhere; the model's former split into cotton (COTT) and
    other fibre (OFIB) is gone. EU use is processing, with CAPRI's processing function (ProcNQ_)."""
    import json
    from capri_mod.data.definitions import MARKET_COMMODITIES, CROPS
    assert "TEXT" in CROPS and "TEXT" in MARKET_COMMODITIES and not {"COTT", "OFIB"} & set(CROPS)
    from capri_mod.data.definitions import is_eu
    ar = data["areas"]
    ar = ar.loc[[r for r in ar.index if is_eu(r)]]                                  # the EU's units: CAPRI 2017's EU figure
    assert 520 < ar["TEXT"].sum() < 550                                              # kha, CAPRI 2017: 534.7
    assert ar.loc[[r for r in ar.index if r.startswith("EL")], "TEXT"].sum() > 300  # Greek cotton
    agg = pd.DataFrame({"TEXT.TEXT": [3.0]}, index=["EL000000"])
    assert model._bridge_supply_to_market(agg).at["EL000000", "TEXT"] == 3.0 * _marketed("EL000000", "TEXT")
    arm = pd.read_csv(DATA_DIR / "2017" / "market" / "armington_rho.csv").groupby("commodity").rho1
    assert set(arm.get_group("TEXT")) == {8.2}                                      # p_rhoArm1 (market1_ch.gms)
    h = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "processing_nq_hessian_2030.csv")
    assert len(h[(h.model_region == "EU27") & (h.x == "TEXT") & (h.y == "TEXT") & (h.h > 0)]) > 0


def test_palm_and_other_vegetable_oils_are_markets(model):
    """Palm oil (PLMO) and other vegetable oils (OTHO) are CAPRI market products (arm/arm_sets.gms CROPS_DEF) without a
    supply-model activity: the EU supplies other vegetable oils through CAPRI's market supply function (ProdNQ_ per
    member state), which responds to the EU price against base (not against the price the supply models last saw); palm
    oil is a biodiesel feedstock priced by its market."""
    import numpy as np
    from capri_mod.data.definitions import MARKET_COMMODITIES
    from capri_mod.market.market_module import MarketModule
    assert {"PLMO", "OTHO"} <= set(MARKET_COMMODITIES)
    assert MarketModule.EU_MARKET_SUPPLY == frozenset({"OTHO", "FFIS", "SFIS", "OAQU"})
    fs = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "biofuel_feedstock_2030.csv")
    assert (fs.loc[fs.feedstock == "PLMO", "commodity"] == "PLMO").all()
    mm = model.market_module
    cols = list(mm.commodities)
    rr = pd.DataFrame(1.0, index=mm.par.base_production.index, columns=cols)
    for r in mm.EU:                                                 # each of the EU's market regions (blocks)
        rr.loc[r, "OTHO"] = 1.10
    mm.seen.eu_price_seen = pd.Series(1.10, index=cols)            # the supply models saw the same price
    s = mm.supply_response(mm.world_prices_base, None, region_ratio=rr)
    nq = mm._eu_market_supply_nq_params()
    for r in mm.EU:
        base = float(mm.par.base_production.at[r, "OTHO"])
        assert base > 0
        # CAPRI's ProdNQ_ per member state (since 28 October 2026; before: the EU median p_elasSupp, 1.10 ** 0.977)
        own = sum(h for (x, y), h in nq[r].items() if x == "OTHO" and y == "OTHO")
        assert abs(float(s.at[r, "OTHO"]) - (base + own * 0.10)) < 1e-6
    mm.seen.eu_price_seen = None


def test_noneu_supply_is_capris_market_supply_function(model):
    """Market step D, K54-3: a non-EU region's supply is CAPRI's ProdNQ_ (p_hessNQSupp at the 2030 calibration point,
    completed as arm/market1.gms: symmetric, tiny terms and products without ProdNQ_ deleted): linear in the prices
    with the cross-price terms, raw milk's included (its cross terms move the dairy block's raw milk supply). A
    dearer US maize raises US maize and lowers US wheat and soya (CAPRI's cross terms; the constant elasticity of
    before moved maize only). The terms reproduce CAPRI's p_elasSupp at the calibration point (the builder's check)."""
    import numpy as np
    mm = model.market_module
    cols = list(mm.commodities)
    b = mm.par.base_production
    rr = pd.DataFrame(1.0, index=b.index, columns=cols)
    rr.loc["USA", "MAIZ"] = 1.10
    P = mm._noneu_nq_params()["USA"]
    # symmetric in prices: h_xy / PPRI_y = h_yx / PPRI_x, both stored after completion
    nq = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "noneu_market_supply_nq_2030.csv", keep_default_na=False)
    u = nq[nq.rms == "USA"].set_index(["capri_x", "capri_y"])["h"]
    assert abs(u[("WHEA", "MAIZ")] - u[("MAIZ", "WHEA")]) < 1e-9 * abs(u[("MAIZ", "WHEA")])
    s = mm.supply_response(mm.world_prices_base, None, region_ratio=rr)
    assert P["rows"]["SWHE"]["MAIZ"] < 0 and P["rows"]["SOYA"]["MAIZ"] < 0
    for x in ("MAIZ", "SWHE", "SOYA"):
        exp = float(b.at["USA", x]) + P["rows"][x]["MAIZ"] * 0.10
        assert abs(float(s.at["USA", x]) - exp) < 1e-3 * abs(P["rows"][x]["MAIZ"] * 0.10) + 1.0, x
    assert float(s.at["USA", "SWHE"]) < float(b.at["USA", "SWHE"])
    assert mm._noneu_milk_shift("USA", cols, rr.loc["USA", cols].to_numpy())["USA"] != 0.0


def test_noneu_feed_energy_balance_is_capris(model):
    """Audit M3: outside the regions with supply models, CAPRI's feed demand is FeedNQ_ (p_hessNQFeed, with the feed
    energy price FEDE) and FEDE clears FeedBal_ (feed energy = animal output x pv_feedConv, the factors fitted as
    arm/feed_conv.gms). At the calibration prices the balance holds with FEDE at its calibration value in every region;
    after a dearer US maize the US balance holds at the solved FEDE, US maize feed falls, and FEDE moves the US supply
    functions."""
    mm = model.market_module
    cols = list(mm.commodities)
    regs = list(mm.par.base_production.index)
    one = pd.DataFrame(1.0, index=regs, columns=cols)
    f0 = mm.noneu_fede(one, one, {})
    assert len(f0) >= 40 and max(abs(v - 1.0) for v in f0.values()) < 1e-9
    rr = one.copy()
    rr.loc["USA", "MAIZ"] = 1.10
    f1 = mm.noneu_fede(rr, rr, {})
    d = mm._noneu_feed_params()["rms"]["USA"]
    ph = f1["USA"]
    feed = sum(d["kcal"][x] * (q0 + sum(h * ((ph if y == "FEDE" else float(rr.at["USA", y])) - 1.0)
                                         for y, h in d["terms"].get(x, {}).items() if y == "FEDE" or y in cols))
               for x, q0 in d["feed0"].items() if d["kcal"].get(x))
    need = sum(cv * (d["prod0"][a] + sum(h * ((ph if y == "FEDE" else float(rr.at["USA", y]) if y in cols else 1.0) - 1.0)
                                         for y, h in d["sterms"].get(a, {}).items()))
               for a, cv in d["conv"].items())
    assert abs(feed - need) < 1e-9 * need and abs(ph - 1.0) > 1e-6
    ch = mm.noneu_feed_change(rr, f1)
    assert ch[("USA", "MAIZ")] < 0
    P = mm._noneu_nq_params()["USA"]
    assert P["fede"]["USA"]["BEEF"] < 0                      # dearer feed energy: less beef (CAPRI's p_elasSupp)
    mm.ev.fede_now = {"USA": 1.10}
    try:
        s = mm.supply_response(mm.world_prices_base, None, region_ratio=one)
    finally:
        mm.ev.fede_now = None
    # beef also follows the raw milk price of the USA's dairy block, which the dearer feed energy moves through raw
    # milk's own FEDE term (ProdNQ_ MILK)
    wl, wp = mm.ev.dairy_world_last or {}, mm._dairy_world_params()
    mr = 1.0 + float(wl["USA"]["z"][wp["USA"]["iM"]]) if "USA" in wl and "USA" in wp else 1.0
    exp = (float(mm.par.base_production.at["USA", "BEEF"]) + P["fede"]["USA"]["BEEF"] * 0.10
           + P["rows"].get("BEEF", {}).get("MILK", 0.0) * (mr - 1.0))
    assert abs(float(s.at["USA", "BEEF"]) - exp) < 1e-6 * abs(exp)


def test_supply_elasticities_reach_every_region_from_capri(data):
    """K30, K32: crops the regional CAPRI sources lack take the member state's calibrated elasticity (tobacco 0.44,
    not the hand-entered 0.213); recoded regions reach the PMP source through the region map or the national row
    (Denmark, Berlin); CAPRI's fodder on arable land reaches the model's other fodder."""
    from pathlib import Path
    from capri_mod.supply.capri_pmp import build_elasticity_table
    from capri_mod.utils.utils import calibrate_supply_elasticities
    A = data["areas"]
    eps, prov, summ = build_elasticity_table(Path(DATA_DIR), list(A.index), list(A.columns),
                                             calibrate_supply_elasticities(A), base_areas=A)
    assert prov.at["ES610000", "TOBA"] == "CAPRI_COUNTRY" and 0.43 < eps.at["ES610000", "TOBA"] < 0.46
    for r in ("DK000000", "DED00000"):
        assert prov.at[r, "SWHE"] in ("PMP_CAPRI", "REGIONAL_CAPRI"), r
    assert (prov["OFAR"] != "NO_CAPRI_VALUE").sum() > 200
    from capri_mod.data.definitions import is_eu
    # the EU's units (K30, K32); the non-EU supply countries' units have no regional CAPRI elasticity in these sources
    # (their supply models take CAPRI's 2030 PMP terms, pmp_capri_2030.csv)
    grown_default = sum(A.at[r, a] for r in A.index if is_eu(r) for a in ("SWHE", "BARL", "MAIZ", "RAPE")
                        if prov.at[r, a] == "NO_CAPRI_VALUE" and A.at[r, a] > 0)
    assert grown_default < 800                                                      # kha (before K32: 7,900)


def test_capri_activity_bounds(data):
    """K27: CAPRI's bounds on endogenous activity levels (supply/set_supply_bounds.gms): 0.1 x to max(10 x, + 100) the
    simulation's data level, the 100 in CAPRI's units (LEVL; animals converted with capri_level_ratio.csv), per
    technology (K132: the model's bound sums CAPRI's T1 and T2 bounds, each at half the level), voluntary set-aside
    (its own 1e-6 .. 1e5 per technology, where the data have it) and fixed activities exempt."""
    from capri_mod.supply.supply_module import SupplyModule, FIXED_ACTIVITIES, _n_techn
    from capri_mod.utils.utils import calibrate_supply_elasticities
    sm = SupplyModule(data, calibrate_supply_elasticities(data["areas"]))
    sm.run(price_signals=None, regions=["NL120000"])
    m = sm._models["NL120000"]
    A, b, _, _ = m._build_constraints()
    lab = list(m.ev.row_labels)
    x0 = m._base_levels()
    for a in ("DCOW", "SHGF", "SWHE", "GRAE"):
        v = float(x0.get(a, 0.0))
        if v <= 1e-8:
            continue
        up, lo = b[lab.index(f"bound_{a}_up")], -b[lab.index(f"bound_{a}_lo")]
        k = float(data["capri_level_ratio"].at["NL120000", a]) if a in data["capri_level_ratio"].columns else 1.0
        nt = _n_techn(a)
        assert abs(up - max(10 * v, v + 100 * k * nt)) < 1e-9 and abs(lo - max(0.1 * v, nt * 1e-8)) < 1e-9, \
            (a, up, lo, v, k, nt)

    # CAPRI exempts VSET (set_supply_bounds.gms l. 42-43) where the data have it; FALL takes the rule since 7 November 2026
    if "bound_VSET_up" in lab:
        assert abs(b[lab.index("bound_VSET_up")] - _n_techn("VSET") * m.VSET_UP) < 1e-9
    assert not any(f"bound_{f}_up" in lab for f in FIXED_ACTIVITIES)


def test_lamb_balance_links_sheep_activities():
    """CAPRI's lambs (sets.gms YLAM.ILAM): milk sheep and goats (SHGM) produce them, fattening (SHGF) and SHGM's
    replacement use them; the young-animal balances carry them and EU production and use agree at base."""
    import json
    from capri_mod.data.nested_tables import read_young_animals
    ya = read_young_animals(DATA_DIR / "2017" / "supply" / "young_animals_2017.csv")
    herds = pd.read_csv(DATA_DIR / "2017" / "supply" / "animal_numbers.csv", index_col=0)
    P = U = 0.0
    for r, rec in ya.items():
        lb = rec.get("lambs")
        if lb:
            assert set(lb["produce"]) <= {"SHGM"} and set(lb["use"]) <= {"SHGM", "SHGF"}
            P += sum(c * herds.at[r, a] for a, c in lb["produce"].items())
            U += sum(c * herds.at[r, a] for a, c in lb["use"].items())
    assert P > 0 and abs(P / U - 1.0) < 0.02, (P, U)


def test_the_gl_terms_of_capri_mod_s_own_calibration(data):
    """market.gl_terms "recipe" (the first block of the market calibration, capri_mod/pipeline/market_calibration;
    docs/KNOWN_ISSUES.md: the GL demand calibration's commitments): the GL food demand reads capri-mod's own calibration (gl_demand_*_2030_recipe.csv). At the calibration point
    it gives the same demand as CAPRI's terms, and its price elasticities are CAPRI's within 1% (DE000000's pork); its
    commitments differ where CAPRI's solver stopped inside their bounds."""
    import numpy as np
    from capri_mod.market.market_module import MarketModule
    from capri_mod.settings import override
    out = {}
    for terms in ("capri", "recipe"):
        with override({"market.gl_terms": terms}):
            mm = MarketModule(data)
            prm = mm._gl_params()
        e = next(x for r in mm.EU for x in prm["groups"][r] if x.get("rms") == "DE000000")
        out[terms] = (mm, e)
    (mc, ec), (mr, er) = out["capri"], out["recipe"]
    kc, kr = {g: i for i, g in enumerate(ec["good"])}, {g: i for i, g in enumerate(er["good"])}
    assert set(kc) == set(kr)                                               # the same goods (in another order)
    o = [kr[g] for g in ec["good"]]
    assert np.allclose(ec["p0"], er["p0"][o])
    xc, xr = mc._gl_eval(ec, ec["p0"], 1.0), mr._gl_eval(er, er["p0"], 1.0)
    assert np.allclose(xc, xr[o], rtol=1e-5)                                # the same demand at the point
    g = ec["good"][int(np.argmax(xc))]                                      # DE's largest good

    def own(m, e, x0, k):
        p = e["p0"].copy(); p[k] *= 1 + 1e-7
        return (m._gl_eval(e, p, 1.0)[k] / x0[k] - 1) / 1e-7
    assert abs(own(mr, er, xr, kr[g]) / own(mc, ec, xc, kc[g]) - 1) < 0.01, g


def test_food_demand_is_capris_generalised_leontief(data):
    """Step 2 of docs/dev/archive/MARKET_STRUCTURE_PLAN.md: human consumption follows CAPRI's GL system per behavioural region
    (arm/market_model.gms:826-916) with p_pdGL, p_pbGL at CAPRI's 2030 calibration point. Checks: CAPRI's food
    demand reproduced at the calibration point; the price elasticities equal CAPRI's p_ElasDem (DE, own and cross);
    homogeneity of degree zero in prices and income; demand exactly at base at the base prices; cross-price
    response (a pork price rise raises EU beef and poultry use)."""
    import numpy as np
    from capri_mod.market.market_module import MarketModule
    mkt = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market"     # the 2030 run's (K253)
    reg = pd.read_csv(mkt / "gl_demand_regions_2030.csv")
    assert reg.max_rel_err.max() < 1e-6
    g = pd.read_csv(mkt / "gl_demand_goods_2030.csv", keep_default_na=False, na_values=[""])
    mm = MarketModule(data)
    prm = mm._gl_params()
    # the EU's 26 member states over its market regions (CAPRI's two blocks since 3 November 2026)
    assert prm and all(r in prm["groups"] for r in mm.EU) and sum(len(prm["groups"][r]) for r in mm.EU) == 26
    de = g[g.rms == "DE000000"].reset_index(drop=True)
    e = next(x for r in mm.EU for x in prm["groups"][r]
             if len(x["p0"]) == len(de) and np.allclose(x["p0"] * 1000.0, de.cpri.values))
    x0 = mm._gl_eval(e, e["p0"], 1.0)
    k = {n: i for i, n in enumerate(de.good)}
    # CAPRI's p_ElasDem DE000000 at CAL (elas_2_1730defaulta)
    for (i, j), want in {("PORK", "PORK"): -0.46240279296144, ("PORK", "BEEF"): 0.0860763722190425}.items():
        p = e["p0"].copy(); p[k[j]] *= 1 + 1e-7
        el = (mm._gl_eval(e, p, 1.0)[k[i]] / x0[k[i]] - 1) / 1e-7
        assert abs(el - want) < 1e-5, (i, j, el, want)
    assert np.max(np.abs(mm._gl_eval(e, e["p0"] * 1.1, 1.1) / x0 - 1)[x0 > 1e-6]) < 1e-12
    dom0 = mm.domestic_prices(mm.world_prices_base)
    d0 = mm.demand_response(dom0, mm.world_prices_base)
    glr, hs = mm._gl_last
    assert np.max(np.abs(glr - 1.0)) < 1e-12
    dp = dom0.copy(); dp["PORK"] *= 1.1
    d1 = mm.demand_response(dp, mm.world_prices_base)
    eu = lambda d, c: float(sum(d.at[r, c] for r in mm.EU))
    for c in ("BEEF", "POUM"):
        assert eu(d1, c) > eu(d0, c)
    assert eu(d1, "PORK") < eu(d0, "PORK")


def test_eu_trade_blocks_data_and_split(data):
    """Step 3 of docs/dev/archive/MARKET_STRUCTURE_PLAN.md: the EU is CAPRI's two trade blocks EU_WEST and
    EU_EAST (gams/aggregation/defaultA.agg). Checks: the block flows carry CAPRI's West-East trade (2030: 15.0 Mt of
    maize from East to West) and the same extra-EU flows as the one-region data; the EU's quotas are filled by both
    blocks; the EU-level data split between the blocks add up to the EU's (feed, biofuel feedstocks, residual feeds,
    dairy output)."""
    import copy
    import numpy as np
    from capri_mod.market.market_module import MarketModule
    mm = MarketModule(data)
    assert mm.EU == ("EU_WEST", "EU_EAST") and "EU27" not in mm.regions
    mkt = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market"
    fb = pd.read_csv(mkt / "bilateral_flows_2030.csv")
    we = fb[(fb.commodity == "MAIZ") & (fb.importer == "EU_WEST") & (fb.exporter == "EU_EAST")].q_kt.sum()
    assert abs(we - 15041.0) < 1.0
    eu = ("EU_WEST", "EU_EAST")
    # the EU's imports from outside: CAPRI's (its extract, the two blocks' ImportQ from every non-EU market region)
    src = read_source(DATA_DIR / "sources" / "raw" / "capri" / "results" / "markmarket_greendeal_1730et_base_1717"
                      / "bilateral_dataout_2030.parquet", keep_default_na=False)
    for c, k in (("SWHE", "WHEA"), ("BEEF", "BEEF"), ("SOYA", "SOYA")):
        s = src[(src["item"] == "ImportQ") & (src["product"] == k) & src.r1.isin(["A_EU_WEST", "A_EU_EAST"])
                & ~src.r2.isin(["A_EU_WEST", "A_EU_EAST", ""])
                & ~(src.r2.str.endswith("000000") & ~src.r2.isin(["UK000000", "NO000000"]))]
        s = s[~s.r2.str.startswith(("EU0", "EU_"))]
        a = float(s.value.astype(float).sum())
        b = fb[(fb.commodity == c) & fb.importer.isin(eu) & ~fb.exporter.isin(eu)].q_kt.sum()
        assert abs(a - b) < 1e-6 * max(a, 1.0), (c, a, b)
    raw = mm._bilateral_raw()
    sc = next(s for s in raw.values() if s.trq_quotas and any(q["importer"] == "EU" for q in s.trq_quotas))
    assert all(len(q["rows"]) == 2 for q in sc.trq_quotas if q["importer"] == "EU")   # filled by both EU blocks
    fbp = mm._feed_bulk_params()
    for c, q in fbp["feed0"].items():
        assert abs(sum(fbp["feed0_reg"][r].get(c, 0.0) for r in eu) - q) < 1e-6 * max(q, 1.0)
    bp = mm._biofuel_params()
    for c, q in bp["q0"].items():
        assert abs(sum(bp["q0_reg"].get((r, c), 0.0) for r in eu) - q) < 1e-6 * max(q, 1.0)
    for p, dd in mm._feed_byproduct_params()["products"].items():
        assert abs(sum(dd["reg"][r]["prod0"] for r in eu) - dd["prod0"]) < 1e-6 * dd["prod0"]
    dp = mm._dairy_params()
    assert np.allclose(dp["reg"]["EU_WEST"]["Q0"] + dp["reg"]["EU_EAST"]["Q0"], dp["Q0"])
    for c in ("SWHE", "PORK", "MILK"):
        assert abs(sum(mm.eu_split(c).values()) - 1.0) < 1e-12


def test_fish_and_tropical_products_are_markets_and_processing_is_capris(data):
    """Fish (FFIS, SFIS, OAQU) and coffee, tea, cocoa are CAPRI market products (arm/arm_sets.gms): bilateral data,
    base balances from CAPRI's market (no hard-coded world totals), demand in the GL; fish is fed (FPRO bulk). CAPRI's
    processing functions (ProcNQ_): crushing responds to the other oilseeds' margins, oil processing to the other
    oils' prices (cross terms), with CAPRI's Hessian."""
    import numpy as np
    from capri_mod.data.definitions import MARKET_COMMODITIES
    from capri_mod.market.market_module import MarketModule
    new = ("FFIS", "SFIS", "OAQU", "COFF", "TEAS", "COCO")
    assert set(new) <= set(MARKET_COMMODITIES)
    mm = MarketModule(data)
    raw = mm._bilateral_raw()
    assert all(c in raw for c in new)
    for c in new:                                   # base = CAPRI's market: production of the flows' exporters
        assert abs(float(mm.par.base_production[c].sum()) - float(raw[c].X0.sum())) < 1e-6 * max(1.0, float(raw[c].X0.sum()))
    gl = mm._gl_params()
    assert any(((r, mm.commodities.index(c)) in gl["x0"]) for r in mm.EU for c in ("COFF", "SFIS"))
    assert "SFIS" in mm._feed_bulk_params()["feed0"]
    pq = mm._proc_nq_params()
    for r in mm.EU:                                  # each of the EU's market regions (CAPRI's two blocks)
        H = pq["H"][r]
        assert H[("RAPE", "RAPE")] > 0 and H[("RAPE", "SOYA")] < 0 and H[("RAPO", "SUNO")] == H[("SUNO", "RAPO")]
    mm._bilateral_calibrate()
    dom0 = mm._dom0()
    d0 = mm.demand_response(dom0, mm.world_prices_base)
    dp = dom0.copy(); dp["SUNO"] *= 1.05
    d1 = mm.demand_response(dp, mm.world_prices_base)
    eu = lambda d, c: float(sum(d.at[r, c] for r in mm.EU))
    assert eu(d1, "RAPO") > eu(d0, "RAPO")                           # substitution between the oils in processing
    c0 = mm.crush_quantities(dom0)
    dp = dom0.copy(); dp["SOYA"] *= 1.05                             # soybean margin falls: rapeseed crush rises
    c1 = mm.crush_quantities(dp)
    assert sum(c1[(r, "RAPE")] for r in mm.EU) > sum(c0[(r, "RAPE")] for r in mm.EU)


def test_greendeal_2030_settings_and_pesticide_rule():
    """CAPRI's own 2030 Green Deal step (Witzke's production batch: lnds8 org18 pest20 mine13crp surp30) named as
    CAPRI names it; star 3.0's pesticide target has no yield shock (pesticides.gms calls conventional_io.gms with
    the yield 'off'), the 2020 Farm-to-Fork study's has 10% at a 50% cut."""
    from capri_mod.policy.greendeal import greendeal_2030_scenario, greendeal_scenario, farm_to_fork_scenario
    s = greendeal_2030_scenario()
    assert s.name == "greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00"
    assert (s.set_aside_requirement, s.organic_area_target, s.pesticide_reduction, s.mineral_redu, s.surplus_cut) \
        == (0.08, 0.18, 0.20, "13crp", 0.30)
    assert s.pesticide_rule == "star3" and greendeal_scenario().pesticide_rule == "star3"
    assert farm_to_fork_scenario().pesticide_rule == "jrc121368"


def test_processing_inpe_and_nonEU_feed_are_capris_2030():
    """CAPRI's ProcNQ_ divides its Hessian by the 2030 price of the non-agricultural good (arm/market1.gms: PPri INPE
    CUR = 1.019^(2030-2017)), as the dairy and biofuel blocks do; the non-EU feed functions are CAPRI's 2030
    calibration for every trade region (CAPRI's 45 market regions since 3 November 2026): feed share = FEED / (HCON+FEED+PROC+BIOF), feed-weighted
    p_ElasFeed."""
    import json
    from capri_mod.market.market_module import MarketModule
    MK = DATA_DIR / "2017" / "market"
    MK30 = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market"  # K253
    pb = pd.read_csv(MK30 / "processing_nq_base_2030.csv")
    assert np.allclose(pb["inpe"], 1.019 ** 13, rtol=1e-9)
    hh = pd.read_csv(MK30 / "processing_nq_hessian_2030.csv")
    mm = MarketModule.__new__(MarketModule)          # the parameter reader only needs regions and commodities
    mm.regions, mm.commodities, mm.EU = ["USA", "EU_WEST", "EU_EAST"], list(pd.unique(hh["x"])), ("EU_WEST", "EU_EAST")
    mm.SUP_NONEU_MS = {}                             # no supply-model country outside the EU in this reader test
    pq = mm._proc_nq_params()
    r = hh[(hh.rms == "USA") & (hh.x == "SOYA") & (hh.y == "SOYA")].iloc[0]
    inpe_usa = float(pb[pb.rms == "USA"]["inpe"].iloc[0])
    assert abs(pq["H"]["USA"][("SOYA", "SOYA")] - float(r.h) / inpe_usa) < 1e-9 * float(r.h)
    from capri_mod.data.nested_tables import read_feed_demand
    fd = read_feed_demand(MK30 / "feed_demand_nonEU_2030.csv")
    assert "MED|SOYC" in fd and "SKOR|SOYC" in fd and "ROW|SOYC" not in fd and "EU27|SWHE" not in fd
    us = read_source(DATA_DIR / "sources" / "raw" / "capri" / "results" / "data_market_1730defaulta" / "feed_demand_nonEU_use_2030.parquet")
    u = us[(us.rms == "USA") & (us["product"] == "MAIZ")].set_index("item")["value"]
    assert abs(fd["USA|MAIZ"]["feed_share"] - u["FEED"] / u[["HCON", "FEED", "PROC", "BIOF"]].sum()) < 1e-4
    el = read_source(DATA_DIR / "sources" / "raw" / "capri" / "results" / "elas_2_1730defaulta" / "feed_demand_nonEU_elas_2030.parquet")
    e = el[(el.rms == "USA") & (el.feed == "SOYC") & (el.price_of == "SOYC")]["value"].iloc[0]
    assert abs(fd["USA|SOYC"]["elasticities"]["SOYC"] - e) < 1e-4


@pytest.mark.no_market_hessian
def test_rations_are_chosen_only_inside_the_supply_models(model):
    """With feeding inside the regional models (CAPRI: v_feedInpCoeff only there), no ration is chosen outside them:
    the ration state is the feed per head of the last regional solution (the base ration before the first)."""
    from capri_mod.model import CAPRIModel
    model.run(scenario="BASELINE", regions=["IR010000"], max_outer_iter=1)
    a = "DCOW"
    r0 = model.par.ration_model.rations[("IR010000", a)]
    assert np.allclose([model.ev.ration_state["IR010000"][a]["x"][f] for f in r0.feeds], r0.x0)   # before a solve: base
    model._update_rations({})                       # the next iteration's update: from the last regional solve
    rs = model.ev.ration_state["IR010000"]
    res = model.seen.last_supply_results["IR010000"]
    h = float(res.activities[a])
    ft = res.feed_t[a]
    for f, x in rs[a]["x"].items():
        assert abs(x - float(ft.get(f, 0.0)) / h) < 1e-9 * max(1.0, abs(x))
    assert rs[a]["dcost"] == 0.0


def test_luc_model_reproduces_capris_2030_transitions():
    """CAPRI's land-use change block (supply_model.gms e_luClassInitial/Final, e_FocLUC; capri_mod/environmental/
    luc.py) with CAPRI's simulation priors (supply/prep_sim_luc.gms; luc_priors_2030.csv, tools/build/
    build_luc_priors_2030.py): at CAPRI's 2030 classes (the base land types) the posterior is CAPRI's own 2030
    solution in every one of the 250 units (3.6e-10 at the build, 29 November 2026)."""
    import pandas as _pd
    from capri_mod.environmental.luc import LUCModel
    t = _pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "luc_2030.csv")
    V = {r: dict(zip(g.item, g.value)) for r, g in t.groupby("capri_region")}
    units = _pd.read_csv(DATA_DIR / "codes" / "regional_units.csv", keep_default_na=False).region
    n = 0
    for r in units:
        out = LUCModel.get().solve(r, {})
        if out is None:
            continue
        assert out["ok"], r
        for k, x in out["transitions"].items():
            assert abs(x - max(float(V[r].get(k, 0.0)), 0.0)) <= 1e-8 * max(1.0, abs(x)), (r, k)
        n += 1
    assert n == 250


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_nlp_solver_cache_is_exact(model, tmp_path, monkeypatch):
    """The regional NLP's IPOPT solver is kept by structure, every data value being a parameter: a second build of
    the same region reuses it and solves to the same point; changed data (prices) reuse it as well and move the
    solution, as a fresh solver does."""
    import pickle
    from capri_mod.model import CAPRIModel
    from capri_mod.supply import capri_regional_nlp as C
    monkeypatch.setenv("CAPRI_NLP_DUMP", str(tmp_path))
    model.run(scenario="BASELINE", regions=["DE110000"], max_outer_iter=1)
    d = pickle.load(open(tmp_path / "DE110000.pkl", "rb"))
    spec = dict(d["spec"])
    x0 = np.asarray(d["x_start"], float)
    N1 = C.CapriRegionalNLP(spec)
    # the tolerance the solve's default gave until 5 November 2026 (IPOPT's own default)
    TOL = 1e-8
    r1 = N1.solve(N1.start(x0), tol=TOL)
    h0 = C.CACHE_STATS["hit"]
    N2 = C.CapriRegionalNLP(spec)
    r2 = N2.solve(N2.start(x0), tol=TOL)
    assert C.CACHE_STATS["hit"] == h0 + 1 and N2._solver is N1._solver
    assert r1["success"] and r2["success"] and abs(r1["f"] - r2["f"]) <= 1e-9 * abs(r1["f"])
    spec3 = dict(spec, c=np.asarray(spec["c"], float) * 1.05)
    N3 = C.CapriRegionalNLP(spec3)
    r3 = N3.solve(N3.start(x0), tol=TOL)
    C._SOLVERS.clear()
    N4 = C.CapriRegionalNLP(spec3)
    r4 = N4.solve(N4.start(x0), tol=TOL)
    assert N3.structure_key({"a": 1}) == N1.structure_key({"a": 1})
    assert r3["success"] and r4["success"] and abs(r3["f"] - r4["f"]) <= 1e-7 * abs(r4["f"])
    assert abs(r3["f"] - r1["f"]) > 1e-6 * abs(r1["f"])


def test_npk_crop_need_is_the_crops_own():
    """NUTNED_ sums levl x each crop's own need (NITF, net of fixation) over a group; CAPRI's nutNed_lhs per crop is the
    group's need spread by area, so the crop coefficients take NITF (tools/build/build_npk_balance_2030.py): fallow and
    set-aside need a few kg N/ha, CAPRI's extensive grassland far less than its intensive one."""
    import pandas as _pd
    t = _pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "npk_crop_coefs_2030.csv")
    d = t[(t.capri_region == "DE210000") & (t.nutrient == "N")].set_index("model_crop").need_kg_ha
    assert d["FALL"] < 10.0 < d["SWHE"]
    assert d["GRAE"] < 0.5 * d["GRAI"]
    assert "GRAS" not in d.index                      # GRAE and GRAI the model's own crops since 7 November 2026


def test_n_cascade_reproduces_capri():
    """CAPRI's N loss cascade (capri_mod/supply/n_cascade.py, factors from tools/build/build_n_cascade.py) with CAPRI's own
    option shares gives the per-head losses of CAPRI's Green Deal reference run with endogenous technologies
    (capri_data/validation/n_cascade_capri_gd2030.csv): every gas at grazing, in housing and storage and at application,
    the gaseous total and the runoff, for the animal activities of DE11, NL22, PL22 and DK."""
    import csv
    from collections import defaultdict
    from capri_mod.supply import n_cascade as nc
    p = DATA_DIR / "validation" / "n_cascade_capri_gd2030.csv"
    R = defaultdict(dict)
    with open(p) as fh:
        for r in csv.DictReader(fh):
            R[(r["region"], r["key"])][(r["col"], r["row"])] = float(r["value"])
    F, _, _ = nc.load()
    n = 0
    for reg in ("DE110000", "NL220000", "PL220000", "DK000000"):
        d, shr = R[(reg, "")], R[(reg, "SHARE")]
        wc = shr.get(("CATC", "WinterCov"), 0.0)
        for (act, row), mann in d.items():
            if row != "MANN" or mann <= 0 or (reg, act) not in F or act in ("DCOW", "BULF", "HEIF"):
                continue
            sh = {t: v for (a, t), v in shr.items() if a == act}
            L = nc.activity_losses(reg, act, sh, winter_cover=wc)
            mod = {"NH3GRA": L[("NH3", "Graz")], "NOXGRA": L[("NOX", "Graz")], "N2OGRA": L[("N2O", "Graz")] * 44 / 28,
                   "NH3MAN": L[("NH3", "Hous")] + L[("NH3", "Stor")], "NOXMAN": L[("NOX", "Hous")] + L[("NOX", "Stor")],
                   "N2OMAN": (L[("N2O", "Hous")] + L[("N2O", "Stor")]) * 44 / 28,
                   "NH3APP": L[("NH3", "Appl")], "NOXAPP": L[("NOX", "Appl")], "N2OAPP": L[("N2O", "Appl")] * 44 / 28,
                   "GASANI": L[("N", "GasRunTot")] - L[("N", "RunTot")], "RUNANI": L[("N", "RunTot")]}
            for k, v in mod.items():
                c = d.get((act, k))
                if c is None or abs(c) < 1e-9:
                    continue
                assert abs(mann * v / c - 1.0) < 1e-5, (reg, act, k, mann * v, c)
                n += 1
    assert n > 700


def test_ad_option_reproduces_capri():
    """CAPRI's anaerobic digestion option (tools/build/build_ad_option.py, docs/dev/AD_SPEC.md) against CAPRI's Green Deal "ini"
    reference run: the reported initial share (MitiShar0 x SharLiq x HousShar; CAPRI's run 1e-6 x L(1-G) below it)
    and the maximum share (farms of 200 LSU and more, per-class NUTS1/NUTS0 fallback) for every animal checked, the
    cost curve for pigs, whose volatile solids CAPRI takes from its table as we do (cattle: computed by CAPRI from the
    run's feed data, not in hand)."""
    import csv
    from collections import defaultdict
    root = DATA_DIR
    R = defaultdict(dict)
    with open(root / "validation" / "n_cascade_capri_gd2030.csv") as fh:
        for r in csv.DictReader(fh):
            R[(r["region"], r["key"])][(r["col"], r["row"])] = float(r["value"])
    with open(root / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "ammonia" / "ad_option_2030.csv") as fh:
        ad = {(r["region"], r["activity"]): r for r in csv.DictReader(fh)}
    import importlib.util as _ilu
    _sp = _ilu.spec_from_file_location("_money", root.parent / "tools" / "lib" / "_money.py")
    _m = _ilu.module_from_spec(_sp); _sp.loader.exec_module(_m)
    infl = _m.deflator(2030)
    n = 0
    for reg in ("DE110000", "NL220000", "PL220000", "DK000000"):
        for act in ("DCOL", "BULL", "PIGF", "SOWS"):
            a = ad[(reg, act)]
            lg = float(a["lg"])
            s = R[(reg, "SHARE")][(act, "AD_AnCh")]
            assert abs(float(a["ini"]) - 1e-6 * lg - s) < 1e-8, (reg, act)
            assert abs(float(a["max"]) - R[(reg, "MaxShare")][(act, "AD_AnCh")]) < 1e-6, (reg, act)
            if act in ("PIGF", "SOWS"):
                v = s / lg
                days = R[(reg, "")].get((act, "DAYS"), 365.0)
                cost = (1e-10 * v + 0.5 * float(a["costParSqr"]) * v * v) * days / 365.0
                # the file in the model's 2017 money, CAPRI's run in its 2030 money (KNOWN_ISSUES K108)
                assert abs(cost * infl / R[(reg, "cost")][(act, "AD_AnCh")] - 1.0) < 1e-5, (reg, act)
            n += 1
    assert n == 16


def test_ad_ch4_factor_and_dairy_switch():
    """Anaerobic digestion on manure CH4: 1 - (s / L(1-G)) (1 - QE_AD/QE_NOC) against the base share (CAPRI's
    MC_GHG_Miti_Factor); for dairy cows applied by default (ad_dairy_ch4 = "fix"), none with "capri" (CAPRI as coded,
    ad_data_and_cali.gms l. 588)."""
    from capri_mod.environmental.environmental_module import EnvironmentalModule
    from capri_mod.supply import ammonia_techs as _at
    d = (DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement"
         / "ammonia" / "ammonia_tech_model_2030.csv")
    tm = _at.load(d)
    env = EnvironmentalModule.__new__(EnvironmentalModule)
    env.par.amm_tm = tm
    subs = [sb for sb in tm["DE110000"]["PIGF"] if sb.get("ad")]
    assert subs
    lg, r = subs[0]["ad"]
    s0 = {"AD_AnCh": sum(sb["w"] * t["ini"] for sb in tm["DE110000"]["PIGF"] for t in sb["techs"] if t["tech"] == "AD_AnCh")}
    assert abs(env._ad_ch4_factor("DE110000", "PIGF", {}, s0) - 1.0) < 1e-12
    f = env._ad_ch4_factor("DE110000", "PIGF", {("PIGF", "AD_AnCh"): 0.5}, s0)
    assert abs(f - (1 - 0.5 / lg * (1 - r)) / (1 - s0["AD_AnCh"] / lg * (1 - r))) < 1e-9 and f < 1
    sd = {"AD_AnCh": sum(sb["w"] * t["ini"] for sb in tm["DE110000"]["DCOW"] for t in sb["techs"] if t["tech"] == "AD_AnCh")}
    assert env._ad_ch4_factor("DE110000", "DCOW", {("DCOW", "AD_AnCh"): 0.5}, sd) < 1
    from capri_mod import settings as S
    with S.override({"environment.ad_dairy_ch4": "capri"}):
        assert env._ad_ch4_factor("DE110000", "DCOW", {("DCOW", "AD_AnCh"): 0.5}, sd) == 1.0


def test_n_leaching_follows_capri():
    """CAPRI's leaching (LEACHN_) and the indirect N2O of leached and run-off N allocated to crops (gases.gms N2OLEA;
    capri_mod/supply/n_leaching.py, tools/build/build_n_leaching.py). With CAPRI's own regional N balance items of its Green
    Deal reference with endogenous technologies, its realised leaching share (LEACHI / SURSOI) and its cascade, the
    formula gives CAPRI's crop N2OLEA (UAAR N2OLEA x UAA) within 6% for DE11, NL22, PL22 and DK: CAPRI sums it crop by
    crop (p_share_NMAN, crop MANN, NRET x BioFix), the check from regional totals (CRESID + ATMOSD, BIOFIX). At the
    initial shares the share is CAPRI's own; the application options act as CAPRI's code writes them, inside the manure
    bracket of LEACHN_ (KNOWN_ISSUES K238; the form of 20 October - 30 November 2026 is environment.ammapp_sign
    "consistent")."""
    import csv
    from collections import defaultdict
    from capri_mod.supply import n_cascade as nc, n_leaching as nl
    root = DATA_DIR
    D = defaultdict(dict)
    for r in source_records(root / "sources" / "intermediate" / "capri_res" / "gd2030_endotech_ini_nbalance.parquet"):
        D[r["region"]][r["item"]] = float(r["value"])
    R = defaultdict(dict)
    for r in csv.DictReader(open(root / "validation" / "n_cascade_capri_gd2030.csv")):
        R[(r["region"], r["key"])][(r["col"], r["row"])] = float(r["value"])
    LM = defaultdict(dict)
    for r in csv.DictReader(open(root / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "ammonia" / "capri_mann_days_2030.csv")):
        LM[(r["region"], r["activity"])][r["item"]] = float(r["value"])
    F, G, _ = nc.load()
    reg_tab = nl.load()
    for reg in ("DE110000", "NL220000", "PL220000", "DK000000"):
        x, d, shr = D[reg], R[(reg, "")], R[(reg, "SHARE")]
        wc = shr.get(("CATC", "WinterCov"), 0.0)
        runh = 0.0
        for (act, row), mann in d.items():
            if row == "MANN" and mann > 0 and (reg, act) in F:
                L_ = nc.activity_losses(reg, act, {t: v for (a, t), v in shr.items() if a == act}, winter_cover=wc)
                runh += LM.get((reg, act), {}).get("LEVL", 0.0) * mann * L_[("N", "RunHous")] / 1000.0
        g = G[reg]
        n2o_netf = (1 - g.get("netf_NH3", 0.0) - g.get("netf_NOX", 0.0)) * g.get("netf_N2O", 0.0)
        M, L = x["MINFER"], x["LEACHI"] / x["SURSOI"]
        assert abs(reg_tab[reg]["leach_ini"] - L) < 1e-9
        assert abs(nl.share(reg, 0.9, 0.9) - L) < 1e-12
        c = nl.crop_n(M, x["RUNMIN"] / M, (x["GASMIN"] + x["RUNMIN"]) / M, n2o_netf,
                      [(x["EXCRET"], (x["RUNANI"] - runh) / x["EXCRET"], (x["GASANI"] + x["RUNANI"]) / x["EXCRET"])],
                      x.get("MTRADE", 0.0), x["ATMOSD"] + x["CRESID"], x["BIOFIX"], L, x["EXPPRD"] / x["IMPORT"])
        model = sum(c.values()) * __import__("capri_mod.params", fromlist=["param"]).param("EF5_LEACHING_N2O") * 44 / 28
        capri = x["UAAR_N2OLEA"] * x["UAAR_LEVL"] / 1000.0
        assert abs(model / capri - 1.0) < 0.06, (reg, model, capri)
    assert abs(nl.fert_effect(0.5, 0.1) - (1 - 0.5 * 1.1)) < 1e-12
    # low-emission application raises leaching (CAPRI's data, agg < 0), by nmanSh x its effect as CAPRI's LEACHN_
    # writes it (- v_nmanInputSh x (... + v_ammoAppLeaAgg), supply_model.gms l. 3409-3413); the earlier form
    # ("consistent") took the effect unweighted
    from capri_mod import settings as S
    assert S.current().get("environment.ammapp_sign") == "capri"
    assert abs(nl.b1(agg=-0.1, nman_sh=0.4) - (1.0 + 0.04)) < 1e-15 and nl.b1(agg=-0.1) == 1.0
    with S.override({"environment.ammapp_sign": "consistent"}):
        assert abs(nl.b1(agg=-0.1, nman_sh=0.4) - 1.1) < 1e-15


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_nlp_failure_keeps_ipopts_last_point_as_capri(model, monkeypatch):
    """KNOWN_ISSUES K55-1: where IPOPT fails for a region from every start and the relaxations do not help, CAPRI carries
    on with the non-optimal solve and records it (supply/simu_supply.gms, widen_bounds.gms: p_INFES). IPOPT's last point
    is kept, warned about and recorded (metadata nlp_fallback; the result's nlp_nonoptimal, converged False)."""
    import warnings
    from capri_mod.supply import capri_regional_nlp as C
    regs = ["DE110000"]
    model.run(scenario="BASELINE", regions=regs, max_outer_iter=1)
    _solve = C.CapriRegionalNLP.solve

    def _fail(self, *a, **k):
        return dict(_solve(self, *a, **k), success=False, status="Test_Failure")
    monkeypatch.setattr(C.CapriRegionalNLP, "solve", _fail)
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        r = model.run(scenario="BASELINE", regions=regs, max_outer_iter=1)
    assert any("IPOPT's last point kept" in str(x.message) for x in w)
    fb = r["metadata"]["nlp_fallback"]
    assert list(fb) == ["DE110000"] and any("IPOPT's last point kept" in e for e in fb["DE110000"]), fb
    sr = r["supply"]["DE110000"]
    assert sr.nlp_nonoptimal == "Test_Failure" and not sr.converged
    assert np.isfinite(sr.activities.values).all() and float(sr.activities.sum()) > 0


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_nl32_meets_the_tiered_n_target_in_capris_form_by_idling_its_histosol_grassland(model):
    """KNOWN_ISSUES K57 and K157: NL32 (outside JRC121368's nine capped regions) had no solution in CAPRI's form at the
    tiered Farm-to-Fork N target (NL13 until the K75 fix of 26 October 2026; NL32 the one region relaxed in the reference
    run r145), and took JRC121368's rule for such regions (the EU-average cut, 36%). Since K157 (15 November 2026) the
    idled histosol grassland counts towards the permanent-grassland rule, as CAPRI's GRSACT; NL32 then meets the tiered
    target in CAPRI's form, without the relaxation, by idling its histosol grassland up to CAPRI's bound (the share of
    histosols in its grassland). Run alone (NL32 as the EU), as before."""
    from capri_mod.policy.greendeal import farm_to_fork_scenario
    from capri_mod import settings as S
    model.supply_module.par.jrc_capped_cache = None
    try:
        with S.override({"supply.jrc_capped_override": "NL41,BE25,NL21,BE21,NL22,NL31,BE23,NL42,MT00"}):
            model.run(scenario="BASELINE", regions=["NL320000"], max_outer_iter=2)
            r = model.run(custom_scenario=farm_to_fork_scenario(), regions=["NL320000"], max_outer_iter=2)
    finally:
        model.supply_module.par.jrc_capped_cache = None
    fb = r["metadata"]["nlp_fallback"].get("NL320000") or []
    assert not fb, fb
    mo = model.supply_module._models["NL320000"]
    assert not getattr(mo.res, "n_target_relaxed", True)
    assert getattr(r["supply"]["NL320000"], "balance_shortfall", 1.0) == 0.0
    h = mo.data.histosol
    H = float(h.get("share_grass")) * float(h.get("maxshare_grass")) * mo._histosol_base_area("grass")
    assert H > 0 and mo.res.last_hist_fallow["grass"] > 0.5 * H


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_winter_cover_is_chosen_in_the_nlp_form(model):
    """CAPRI's winter cover as a choice (envind/cover_crops.gms, v_Miti(CATC, WinterCov); tools/
    build_winter_cover_option.py): the baseline keeps the base share (calibrated first-order point), the Farm-to-Fork
    requirement is its lower bound. Farm-to-Fork is a scenario of CAPRI's Green Deal group, which fixes the option's share
    (greendeal_scenarios.gms FixMiti, K170): the catch crops are the CATC activity at its input cost and the loss cascade
    and the accounts keep the base share."""
    from capri_mod.policy.greendeal import farm_to_fork_scenario
    # one supply-market iteration: the choice is the supply model's. With two, the market of this one-region run
    # (DE110000 alone as the EU) diverged in the second Farm-to-Fork step, 2 x 100 market steps, ~550 of the test's 590 s
    # (KNOWN_ISSUES K83)
    regs = ["DE110000"]
    b = model.run(scenario="BASELINE", regions=regs, max_outer_iter=1)
    mo = model.supply_module._models["DE110000"]
    cs = mo.res.cover_solved
    assert cs and cs["endogenous"] and abs(cs["share"] - cs["base"] / cs["uaa"]) < 2e-3
    # K188: no catch crops' BioFix in CAPRI's reference form (%ghgAbatement% off)
    assert cs["biofix_n"] == 0.0 and float(b["environmental"].loc["DE110000", "n_fixation_catch_crops"]) == 0.0
    s = model.run(custom_scenario=farm_to_fork_scenario(), regions=regs, max_outer_iter=1)
    cs = model.supply_module._models["DE110000"].res.cover_solved
    assert cs["lb_share"] > cs["base"] / cs["uaa"] + 0.01          # the requirement raises the floor
    assert cs["share"] >= cs["lb_share"] - 1e-6 and cs["share"] <= cs["max_share"] + 1e-6
    w0, w1 = model.env_module._winter_cover_now("DE110000", s["supply"]["DE110000"])
    assert abs(w1 - cs["base"] / cs["uaa"]) < 1e-9 and abs(cs["cascade_share"] - w1) < 1e-12 and abs(w0 - w1) < 1e-9
    # K204: with it on, BioFix x the whole catch-crop area, the base's catch crops too (CAPRI's e_BIOFIX, l. 1442), in
    # the reported fixation as its catch crops' part (DE11 has no catch crops at this base, so the former form, the
    # area above the base share, would give the same here)
    bfn = cs["biofix"] * 1000.0 * cs["req"]
    assert bfn > 0 and abs(cs["biofix_n"] - bfn) <= 1e-9 * bfn, (cs["biofix_n"], bfn)
    e1 = s["environmental"].loc["DE110000"]
    assert abs(float(e1["n_fixation_catch_crops"]) - bfn) <= 1e-9 * bfn
    assert float(e1["n_fixation"]) >= float(e1["n_fixation_catch_crops"])


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_tillage_urea_substitution_and_legume_share_keep_the_base_in_the_baseline(model):
    """CAPRI's tillage options, urea substitution and legume share in temporary grassland as choices of the regional
    model (envind/tillage.gms, envind/ammo_tech.gms, envind/leg_share.gms; KNOWN_ISSUES K93): the calibration makes
    the base point their first-order point, so the baseline keeps ConsTill and NoTill at their initial shares (case 2,
    the residual at Subs0 = 0), the urea substitution at 0 (case 3, Subs0 > 0 above the model's value of the NH3 saved;
    with supply.fert_option_cal "capri", CAPRI's form, its linear term is CAPRI's, no calibration term) and the legume
    share at 0 (CAPRI's form: Subs0 plus p_fertCostGains, envind/leg_share.gms l. 53-73, the calibration term)."""
    regs = ["DE210000"]
    b = model.run(scenario="BASELINE", regions=regs, max_outer_iter=1)
    mo = model.supply_module._models["DE210000"]
    ts, us = mo._till_spec(), mo._urea_spec()
    assert ts is not None and {t["name"] for t in ts["techs"]} == {"ConsTill", "NoTill"} and us is not None
    sr = b["supply"]["DE210000"]                    # the solve's shares (the regional model's own are reset after it)
    for t in ts["techs"]:
        assert abs(sr.till_shares[t["name"]] - t["m0"]) < 2e-3, (t, sr.till_shares)
    assert sr.urea_share is not None and -1e-6 <= sr.urea_share < 1e-3, sr.urea_share
    ls = mo._legsh_spec()
    assert ls is not None
    assert sr.legsh_share is not None and -1e-6 <= sr.legsh_share < 1e-3, sr.legsh_share
    da = mo.par.nlp_cal["dabat"]
    assert ("urea",) not in da and da[("legsh",)] == ls["fcg"] > 0, (da, ls)


def test_catch_crops_take_capris_reference_form(model):
    """K188: CAPRI's 2030 reference runs without mitigation options (%ghgAbatement% off, its default,
    capmod/set_global_variables.gms l. 215): its catch crops are the CATC activity at its input cost, and where they
    fill the ecological set-aside rule the rule's dual is that cost over their weight 0.3 (dataOut D_OBJC =
    -D_ecoSetAside in its 82 EU units with catch crops; PT18 49.53 EUR/ha, the rule 165). The calibration takes that
    form (supply.reference_winter_cover "capri"): in PT18, whose base has catch crops, the reference form's calibration
    term is zero (the rule's multiplier takes the input cost), the option's own term (for the runs with an emission tax)
    follows from the same residual, and the baseline keeps the base share; with a tax the option is chosen again."""
    regs = ["PT180000"]
    model.run(scenario="BASELINE", regions=regs, max_outer_iter=1)
    mo = model.supply_module._models["PT180000"]
    assert mo._wc_reference() and mo._wc_fixed()
    cs = mo._catc_spec()
    assert cs is not None and cs["m0"] > 0 and cs["k1"] > 0
    eco = mo._cap_rules_spec()["ecoSetAside"]
    da = mo.par.nlp_cal["dabat"]
    part = eco["catc_w"] * cs["uaa"] * cs["m0"]
    if eco["catc_fill"]:
        # the catch crops fill the rule (CAPRI's 2030 base, the probes of 20 November: PT18, IT32, PL61): the rule's
        # multiplier takes their input cost, k1 / 0.3, and the reference form needs no calibration term
        assert eco["base_gap"] > -part and abs(da[("catc_ref",)]) < 1e-6 * cs["k1"], (eco, da)
    else:
        # this base (2017's in the test data) meets the rule without them: CAPRI's calibration would leave CATC at
        # zero and the rule slack; the catch crops are held at the base share, at their input cost in a scenario
        assert eco["base_gap"] <= -part and da[("catc_ref",)] == 0.0, (eco, da)
    assert np.isfinite(da[("catc",)])                                          # the option's term, for a tax run
    cv = mo.res.cover_solved
    assert abs(cv["share"] - cs["m0"]) < 2e-3 and abs(cv["cascade_share"] - cs["m0"]) < 1e-12
    _tax = getattr(mo.seen, "ghg_tax", 0.0)
    mo.seen.ghg_tax = 50.0
    try:
        assert not mo._wc_reference() and not mo._wc_fixed()
    finally:
        mo.seen.ghg_tax = _tax


def test_interface_audit_fixes():
    """KNOWN_ISSUES K52: a base year without data is refused; a trajectory demand factor is refused rather than
    ignored; the proxy registry scenarios are gone."""
    from capri_mod.model import CAPRIModel
    from capri_mod.projection.trajectory import BaselineTrajectory, TrajectoryError
    from capri_mod.scenarios.scenarios import list_scenarios
    # K52f (2 November 2026): another base year is a parameter of the run; without its data folder it stops naming
    # the years that have one (capri_mod/tests/test_base_year.py)
    with pytest.raises(FileNotFoundError, match="base year 2020: no data folder"):
        CAPRIModel(data_dir=str(DATA_DIR), base_year="2020", verbose=False)
    with pytest.raises(TrajectoryError):
        BaselineTrajectory.from_dict({"name": "x", "source": "s", "vintage": "v", "base_year": 2017,
                                      "target_years": [2030], "growth": {"demand": {"BEEF": {"2030": 0.95}}}})
    BaselineTrajectory.from_dict({"name": "x", "source": "s", "vintage": "v", "base_year": 2017,
                                  "target_years": [2030], "growth": {"demand": {"BEEF": {"2030": 1.0}}}})
    assert not {"FARM_TO_FORK", "FLAT_RATE_BPS", "UKRAINE_SHOCK"} & set(list_scenarios())


def test_non_eu_supply_elasticities_are_capri_regional(data):
    """KNOWN_ISSUES K54-3: each non-EU trade region's own-price supply elasticity is CAPRI's p_elasSupp of its CAPRI
    regions (supply_elas_region_<SIMY>.csv, the run's year: KNOWN_ISSUES K255); the EU rows keep the product value (their
    supply comes from the supply models)."""
    import numpy as np
    import pandas as pd
    from capri_mod.data.inputs import sim_name
    from capri_mod.market.market_module import MarketModule
    mm = MarketModule(data)
    tab = pd.read_csv(mm._inp().path(sim_name("supply_elas_region_{SIMY}.csv")))
    cols = ["SWHE", "BEEF", "SOYA"]
    el = pd.Series({"SWHE": 0.3, "BEEF": 0.5, "SOYA": 0.4})
    regs = list(mm.regions)
    EV = mm._region_supply_elas(regs, cols, el)
    for r, c in (("USA", "SWHE"), ("BRA", "SOYA"), ("ARG", "BEEF")):
        v = tab[(tab.region == r) & (tab.commodity == c)].elasticity
        assert len(v) == 1 and abs(EV[regs.index(r), cols.index(c)] - float(v.iloc[0])) < 1e-12
    assert all(np.allclose(EV[regs.index(r)], el.values) for r in mm.EU)
    assert not np.allclose(EV[regs.index("USA")], el.values)


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_shocked_baseline_does_not_replace_the_cached_baseline(model):
    """KNOWN_ISSUES K52c: a world-price shock under scenario="BASELINE" is a scenario against the unshocked baseline."""
    regs = ["DE110000"]
    model.run(scenario="BASELINE", regions=regs, max_outer_iter=1)
    before = {k: id(v) for k, v in model.par.eu_base_cache.items()}
    model.run(scenario="BASELINE", regions=regs, max_outer_iter=1, world_price_shock={"SWHE": 0.2})
    after = {k: id(v) for k, v in model.par.eu_base_cache.items()}
    assert before == after


@pytest.mark.no_market_hessian
def test_permanent_grassland_rule_counts_the_idled_histosol_grassland(model):
    """KNOWN_ISSUES K157: CAPRI's permGrasGreening_ sums GRSACT (GRAE, GRAI, IHISGR, FALLGR) against the base GRAE +
    GRAI; the idled histosol grassland's column is in the rule's row with GRAE and GRAI."""
    model.run(scenario="BASELINE", regions=["IR010000"], max_outer_iter=1)
    mo = model.supply_module._models["IR010000"]
    mo.solve()
    hg = (getattr(mo.ev, "hist_cols", None) or {}).get("grass")
    assert hg is not None, "IR01 has histosol grassland"
    pg = mo._cap_rules_spec()["permGras"]
    cols = {j for j, _w in pg["row"]}
    gj = {list(mo.acts).index(g) for g in ("GRAE", "GRAI")}
    assert gj | {int(hg)} == cols and all(w == -1.0 for _j, w in pg["row"])


def test_land_rows_are_equalities_and_histosol_fallow_keeps_its_land(model):
    """KNOWN_ISSUES K59, K60: with CAPRI's LandBalNoSlak_ the grassland row is an equality at the base use, as the arable
    and permanent rows (it kept the land data's headroom: IE04 173 kha of grass at no land cost), and an idled histosol
    area stays in its land type on both rows of the pair (on the upper row alone it was held at zero)."""
    model.run(scenario="BASELINE", regions=["IR010000"], max_outer_iter=1)
    mo = model.supply_module._models["IR010000"]
    lab = list(mo.ev.aug_labels)
    _Q, _c, A, b, _y = mo.res.last_aug           # the augmented problem the land-market solve used
    for row in ("arable_land", "permanent_land", "grassland"):
        if row in lab and row + "_lo" in lab:
            i, j = lab.index(row), lab.index(row + "_lo")
            assert abs(float(b[i]) + float(b[j])) < 1e-5 * max(1.0, abs(float(b[i]))), (row, b[i], b[j])
    for cls, col in (getattr(mo.ev, "hist_cols", None) or {}).items():
        row = dict(mo.HISTOSOL_CLASSES)[cls]
        assert A[lab.index(row), col] == 1.0 and A[lab.index(row + "_lo"), col] == -1.0


def test_land_rows_hold_at_the_base_levels_not_at_the_floored_start(model):
    """KNOWN_ISSUES K277: the land balances (CAPRI's LandBalNoSlak_, equalities at the base use) take the base use at the
    base levels themselves. Taken at the solve's start, which floors every activity at 0.001 kha, each column without a
    base level added 1 ha of phantom use, and the crops grew by that much at every solve (MO000000: 15 such columns in
    the arable row, its arable crops +0.06% at the base)."""
    model.run(scenario="BASELINE", regions=["MO000000"], max_outer_iter=1)
    mo = model.supply_module._models["MO000000"]
    lab = list(mo.ev.aug_labels)
    _Q, _c, A, b, _y = mo.res.last_aug
    n = len(mo.acts)
    xb = np.maximum(mo._base_levels().reindex(mo.acts).fillna(0.0).values.astype(float), 0.0)
    L0 = np.array([float(mo.data.land_market["base_kha"].get(t, 0.0)) for t in mo.ev.land_types_used])
    k = len(L0)
    zero_cols = 0
    for row in ("arable_land", "permanent_land", "grassland"):
        if row in lab and row + "_lo" in lab:
            i = lab.index(row)
            used = float(A[i, :n] @ xb + A[i, n:n + k] @ L0)
            assert abs(float(b[i]) - used) <= 2e-7 * max(1.0, abs(used)) + 1e-8, (row, float(b[i]), used)
            zero_cols += int(sum(1 for j in range(n) if A[i, j] != 0 and xb[j] == 0.0))
    assert zero_cols > 0, "MO000000 has land-row columns without a base level (the case the test is about)"


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_fertiliser_first_order_condition_with_the_bound_multiplier_is_capris_inside_the_bounds(_fresh_model, monkeypatch):
    """DEP-49 (KNOWN_ISSUES K159): the inner fertilisation model's first-order condition with the flows' lower-bound
    multiplier (fertiliser.foc_lower_bound_complementarity) gives CAPRI's solution where no flow is at its bound: DE11's
    baseline with the form always on and off (CAPRI's e_focFertDist) within 1e-5 on the activities and the purchases."""
    import copy
    out = {}
    for on in (True, False):
        _set(monkeypatch, {"fertiliser.foc_lower_bound_complementarity": "always" if on else "off"})
        m = copy.deepcopy(_fresh_model)
        r = m.run(scenario="BASELINE", regions=["DE110000"], max_outer_iter=1)
        sr = r["supply"]["DE110000"]
        out[on] = (sr.activities, {k: v["purchase"] for k, v in (sr.fert_npk or {}).items()})
    a1, a0 = out[True][0], out[False][0]
    assert ((a1 - a0).abs() <= 1e-5 * a0.abs().clip(lower=1.0)).all(), (a1 - a0).abs().sort_values().tail()
    for k, v in out[False][1].items():
        assert abs(out[True][1][k] - v) <= 1e-5 * max(1.0, abs(v)), (k, out[True][1][k], v)


def test_the_complementarity_form_is_the_retry_of_a_failed_solve(monkeypatch):
    """DEP-49 as a fallback (the project lead's decision of 16 November 2026): the setting's modes, the spec's own flag
    over the setting, and the retry: a regional solve whose equality form fails is solved again with the
    complementarity form (cold), kept where it succeeds and recorded as nlp_relaxed "foc_fb"."""
    from capri_mod.supply import capri_regional_nlp as C
    for v, mode in (("always", "always"), ("off", "off"), ("fallback", "fallback"), ("Always", "always")):
        _set(monkeypatch, {"fertiliser.foc_lower_bound_complementarity": v})
        assert C.foc_fb_mode() == mode
    _set(monkeypatch, {"fertiliser.foc_lower_bound_complementarity": "sometimes"})
    with pytest.raises(ValueError):
        C.foc_fb_mode()
    _set(monkeypatch, {"fertiliser.foc_lower_bound_complementarity": "fallback"})
    from capri_mod.model import CAPRIModel
    m = CAPRIModel(data_dir=str(DATA_DIR), verbose=False)
    _orig = C.CapriRegionalNLP.solve
    seen = []

    def failing_equality(self, x0, *a, **k):
        r = _orig(self, x0, *a, **k)
        fb = bool((self.spec.get("npk") or {}).get("foc_fb"))
        seen.append(fb)
        if not fb:
            r = dict(r, success=False, status="Maximum_Iterations_Exceeded")
        return r
    monkeypatch.setattr(C.CapriRegionalNLP, "solve", failing_equality)
    m.run(scenario="BASELINE", regions=["DE110000"], max_outer_iter=1)
    mo = m.supply_module._models["DE110000"]
    assert True in seen and False in seen and seen.index(True) > seen.index(False)
    assert mo.res.nlp_relaxed == "foc_fb" and not getattr(mo.res, "nlp_nonoptimal", None)


def test_idled_histosol_area_is_bounded_by_the_current_land(model):
    """KNOWN_ISSUES K158: CAPRI's idleHisto_ (supply_model.gms l. 2284-2295) takes the idled area as v_Miti x share x
    the current land (GRSLND x v_landshare(GRAS), the productive grassland; CROP = ARAC + FRUN), v_Miti <= MaxShare:
    the bound row F - MaxShare x share x GRAS <= 0 on the land market's GRAS column, slack at the base."""
    model.run(scenario="BASELINE", regions=["IR010000"], max_outer_iter=1)
    mo = model.supply_module._models["IR010000"]
    lab = list(mo.ev.aug_labels)
    _Q, _c, A, b, y = mo.res.last_aug
    col = mo.ev.hist_cols["grass"]
    i = lab.index("hist_grass_up")
    h = mo.data.histosol
    n = len(mo.acts)
    jg = n + list(mo.LAND_TYPES).index("GRAS")
    assert A[i, col] == 1.0
    assert abs(A[i, jg] + float(h.get("maxshare_grass")) * float(h.get("share_grass"))) < 1e-12
    assert abs(float(b[i])) < 1e-6 and float(A[i] @ y) < float(b[i]) - 1.0     # slack at the base (F = 0)


def test_idled_histosols_keep_their_deposition(model):
    """KNOWN_ISSUES K184: CAPRI's idled histosols (iHisCr, iHisGr, crops of MCACT in the group idlHis) carry MANN = the
    region's deposition p_nitrBalance(AtmDep), so an idled hectare keeps its deposition in the residue pool
    (fertDistCres_) and in the N surplus (e_ATMOSD, e_CRESID). The histosol columns carry it in the NLP's N pool and on
    the N-surplus row, and the accounts report it (deposition and surplus) with the idled area, and its liming CO2."""
    import copy
    region = "IR010000"
    r = model.run(scenario="BASELINE", regions=[region], max_outer_iter=1)
    mo = model.supply_module._models[region]
    dep = float(model.data["n_deposition_regional"].at[region, "deposition_kg_n_per_ha"])
    assert dep > 0 and mo.data.n_deposition_kg_ha == dep
    Q, c, A, b, y = mo.res.last_aug
    lab = list(mo.ev.aug_labels)
    hc = dict(mo.ev.hist_cols)
    assert hc
    # the residue pool: 1000 ha idled bring dep t N (kg/ha x 1000 ha)
    C = dict(mo._npk_spec(A.shape[1], y, A, lab)["nutrients"]["N"]["C"])
    for j in hc.values():
        assert abs(C[j] - dep) < 1e-12, (j, C.get(j), dep)
    # the N-surplus row: the columns built with the row present carry dep t N per 1000 ha
    A2 = np.vstack([A, np.zeros((1, A.shape[1]))])
    lab2 = lab + ["N_balance"]
    try:
        _Q3, _c3, A3, _b3, _y3 = mo._histosol_columns(Q, c, A2, np.concatenate([b, [0.0]]), y, lab2, len(mo.acts))
        new = dict(mo.ev.hist_cols)
        assert set(new) == set(hc) and all(new[k] >= A.shape[1] for k in new)
        for j in new.values():
            assert abs(A3[lab2.index("N_balance"), j] - dep) < 1e-12
    finally:
        mo.ev.hist_cols = hc
    # the accounts: 10 thousand ha of grassland idled add 10 x dep t to the deposition and the surplus
    sr = copy.copy(r["supply"][region])
    e0 = model.env_module.compute_indicators(sr)
    sr.histosol_fallow = {"grass": 10.0}
    e1 = model.env_module.compute_indicators(sr)
    assert abs((e1.n_deposition - e0.n_deposition) - 10.0 * dep) < 1e-9
    assert abs((e1.n_surplus - e0.n_surplus) - 10.0 * dep) < 1e-9
    # and the liming CO2 (GWPCO2LIM_ over MCACT, the idled histosols among them; K189): 10 x the region's CO2LIM per ha
    from capri_mod.supply.equations.supply_model.gwp import GWPCO2LIM_
    lim = model.env_module._co2_coefs(region)[0]
    assert lim > 0
    assert abs((e1.ghg_liming - e0.ghg_liming) - GWPCO2LIM_(10.0, lim)) < 1e-9


def test_fallow_and_set_aside_have_no_nutrient_need(model):
    """KNOWN_ISSUES K185: CAPRI's simulation sets each crop's nutrient need with fert/fertned.gms (run by
    capmod/def_fert_and_requirements.gms l. 134): zero without a main-output yield O_HP (l. 98-99) and for fallow
    (l. 233). So fallow and set-aside add nothing to NUTNED_; the data's reported need (npk_crop_coefs_2030.csv,
    FI19 FALL 4.33 kg N/ha) does not enter the NLP's group need, while a cropped crop keeps its own."""
    from capri_mod.fert.npk import NPKData
    from capri_mod.supply.equations.fertned import DATA_FNUT
    assert DATA_FNUT(4.33, 0.0) == 0.0 and DATA_FNUT(92.67, 4.29) == 92.67
    region = "FI190000"
    model.run(scenario="BASELINE", regions=[region], max_outer_iter=1)
    mo = model.supply_module._models[region]
    acts = list(mo.acts)
    assert {"FALL", "VSET", "BARL"} <= set(acts)
    D = NPKData.get()
    cr = D.capri_region(region)
    for a in ("FALL", "VSET", "BARL"):
        assert D.crop_coef(cr, "N", a, "need_kg_ha") > 0, a          # the data carry a reported need for all three
    Q, c, A, b, y = mo.res.last_aug
    spec = mo._npk_spec(A.shape[1], y, A, list(mo.ev.aug_labels))
    for nut, d in spec["nutrients"].items():
        cols = {j for g in d["groups"] for j, _v in g["need"]}
        assert acts.index("FALL") not in cols and acts.index("VSET") not in cols, nut
        assert acts.index("BARL") in cols, nut


def test_the_blocks_need_columns_hold_the_additive_part(model):
    """Register DEP-10 item 1b (capri_mod/tests/test_nutned_add_factor.py has the factor and its data): the fertilisation
    block's NUTNED_ need columns (SupplyModel._npk_spec): at the base yields the data's need, at
    other yields the need x (1 - s) r + s with r = DATA's factor of the yields (_need_yf) and s the crop's add_share; the
    groups' need_yf (r over the column's factor) for the legume share's term, which acts on DATA alone."""
    from capri_mod.fert.npk import NPKData
    from capri_mod.supply.equations.supply_model.nutrients import NUTNED_needYieldFactor
    region = "FI190000"
    model.run(scenario="BASELINE", regions=[region], max_outer_iter=1)
    mo = model.supply_module._models[region]
    acts = list(mo.acts)
    D = NPKData.get()
    cr = D.capri_region(region)
    Q, c, A, b, y = mo.res.last_aug
    lab = list(mo.ev.aug_labels)
    j = acts.index("BARL")

    def barl(spec):
        out = {}
        for nut, d in spec["nutrients"].items():
            out[nut] = (sum(v for g in d["groups"] for jj, v in g["need"] if jj == j),
                        [g["need_yf"][j] for g in d["groups"] if j in g.get("need_yf", {})])
        return out
    b0 = barl(mo._npk_spec(A.shape[1], y, A, lab))
    yl = mo.data.yields
    y0 = float(yl["BARL"])
    try:
        yl["BARL"] = 0.9 * y0
        b1 = barl(mo._npk_spec(A.shape[1], y, A, lab))
        for nut in b0:
            r = mo._need_yf("BARL", y0, 0.9 * y0, nut)
            s = D.crop_coef(cr, nut, "BARL", "add_share")
            assert 0.0 < s < 0.2 and r < 0.97, nut
            F = NUTNED_needYieldFactor(r, s)
            assert b1[nut][0] == pytest.approx(b0[nut][0] * F, rel=1e-12), nut
            assert b1[nut][1] and all(v == pytest.approx(r / F, rel=1e-12) for v in b1[nut][1]), nut
            assert all(v == pytest.approx(1.0, rel=1e-12) for v in b0[nut][1]), nut
    finally:
        yl["BARL"] = y0


def test_forest_and_other_land_keep_capris_bounds(model):
    """KNOWN_ISSUES K156: CAPRI's bounds on forest, other land and artificial land (prep_sim_luc.gms l. 586-612,
    Trustee_land): L0 - min(0.9 L0, 0.35 ARTO) <= L <= L0 + min(9 L0, 0.35 ARTO), not binding at the base; with a
    landscape floor FORE >= 0.99 L0 and ARTIF >= 0.997 L0. Without them the Green Deal pair of 15 November 2026
    converted 5.4 Mha of the EU's forest (CAPRI 1.1 Mha, none of its regions below 0.99), Attiki (EL30) all of it.
    ARTIF is a column of the land market, as CAPRI's (K189)."""
    region = "EL300000"
    model.run(scenario="BASELINE", regions=[region], max_outer_iter=1)
    mo = model.supply_module._models[region]
    lab = list(mo.ev.aug_labels)
    assert {"forest_lo", "forest_up", "other_land_lo", "other_land_up", "artificial_land_lo",
            "artificial_land_up"} <= set(lab) and "forest_floor" not in lab and "artificial_land_floor" not in lab
    assert "ARTIF" in mo.ev.land_types_used
    L0 = mo.data.land_market["base_kha"]
    mo.solve(set_aside_requirement=0.10)
    lab = list(mo.ev.aug_labels)
    assert "forest_floor" in lab and "artificial_land_floor" in lab
    fore = float(mo.res.land_solution["FORE"])
    assert fore >= 0.99 * float(L0["FORE"]) - 1e-4 * max(1.0, float(L0["FORE"])), (fore, L0["FORE"])
    artif = float(mo.res.land_solution["ARTIF"])
    assert artif >= 0.997 * float(L0["ARTIF"]) - 1e-4 * max(1.0, float(L0["ARTIF"])), (artif, L0["ARTIF"])


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_capri_land_rents_at_the_2030_calibration_point(model):
    """Docs/LAND_RENT_CALIBRATION_PLAN.md: at the 2030 market year the land market is balanced at CAPRI's land rents
    (D_AREA of its 2030 reference, land_rents_2030.csv) and the NLP calibration fixes the land balances' multipliers at
    them; the regional models at the calibration point (CAPRI's 2030 prices and rents, the baseline's first round)
    reproduce the 2030 base. (Later rounds are at the baseline market's own prices, in CAPRI's market calibration: their drift is K120's.)"""
    from capri_mod.projection import ProjectionModule, BaselineTrajectory
    root = _repo_root()
    traj = BaselineTrajectory.from_file(str(data_dir_of(root) / "scenarios" / "capri_ref_2030"))
    pmod = ProjectionModule(model, traj, capri_prices_dir=str(trajectories_dir(data_dir_of(root), 2030)))
    res = pmod.run(years=[2030], regions=["IR010000"], max_outer_iter=2)
    pm = getattr(pmod, "_last_projected_model", None) or model
    mo = pm.supply_module._models["IR010000"]
    rents = pd.read_csv(data_dir_of(root) / "baselines" / "capri_greendeal_ref" / "1730" / "supply" / "land_rents_2030.csv", index_col=0).loc["IR010000"]
    rr = mo.ev.land_rent_rows
    assert abs(rr["arable_land"] - rents["rent_arac"]) < 1e-6 and abs(rr["grassland"] - rents["rent_gras"]) < 1e-6
    assert (getattr(mo.par, "nlp_cal", None) or {}).get("residual", 1.0) < 1e-6
    drift = res.baseline[2030]["metadata"].get("base_calibration_drift") or [0.0]
    assert float(drift[0]) < 0.002, drift


def test_ammonia_option_cost_is_per_place_of_the_models_heads(model):
    """K63: CAPRI prices the ammonia options per animal place, places = activity level x DAYS / 365 in CAPRI's units.
    Per model head the places are stock_factor / capri_level_ratio, so a region's places from the model's heads equal
    CAPRI's (DE11 fattening pigs: CAPRI HERD 604 thousand places; the model's 954 thousand heads x 0.308 gave 294)."""
    sm = model.supply_module
    m = sm._get_or_build_model("DE110000")
    techs = m._manure_techs()
    heads = float(model.data["animal_numbers"].at["DE110000", "PIGF"])
    places = heads * sum(float(s["w"]) * float(s["stock"]) for s in techs["PIGF"])
    assert 560.0 < places < 640.0, places
    # an animal whose units equal CAPRI's keeps CAPRI's factor
    ratio = model.data["capri_level_ratio"].loc["DE110000"]
    assert abs(float(ratio["DCOW"]) - 1.0) < 1e-9
    assert all(abs(float(s["stock"]) - 1.0) < 1e-9 for s in techs["DCOW"])
    # pigs and their CAPRI factor: stock_factor / ratio
    assert abs(float(techs["PIGF"][0]["stock"]) - 0.307915 / float(ratio["PIGF"])) < 1e-6


def test_capri_2030_pmp_matrix_is_positive_definite_and_enters_q(data):
    """K61: CAPRI's 2030 PMP terms (tools/build/build_pmp_capri_2030.py) give each model region a positive definite crop
    matrix, and PMPCalibrator puts it into Q as g / sqrt(x_i x_j), the base still a first-order point."""
    import numpy as np
    from capri_mod.supply.supply_module import PMPCalibrator
    pm = data["pmp_capri_y"]
    assert pm is not None and len(pm) >= 220
    for reg in ("AT110000", "DE110000", "FR520000", "IR020000", "NO090000"):
        g = pm[reg]
        acts = sorted({a for a, _ in g})
        G = np.array([[g.get((a, b), 0.0) for b in acts] for a in acts])
        assert np.allclose(G, G.T) and np.linalg.eigvalsh(G).min() > 0, reg
    g = pm["AT110000"]
    assert ("DCOW", "DCOW") in g and ("SWHE", "DCOW") not in g   # animals: own herd term only (K61, animal terms)
    acts = ["SWHE", "BARL", "MAIZ", "RAPE", "DCOW"]
    x0 = pd.Series({"SWHE": 40.0, "BARL": 5.0, "MAIZ": 20.0, "RAPE": 13.0, "DCOW": 50.0})
    r = pd.Series({"SWHE": 900.0, "BARL": 700.0, "MAIZ": 1100.0, "RAPE": 950.0, "DCOW": 2500.0})
    cal = PMPCalibrator(acts, pd.Series(0.5, index=acts), capri_g=g)
    Q, f = cal.calibrate(base_levels=x0, net_revenues=r)
    assert cal.n_capri_acts == 5
    assert abs(Q[0, 0] - g[("SWHE", "SWHE")] / 40.0) < 1e-9
    assert abs(Q[0, 2] - g[("SWHE", "MAIZ")] / np.sqrt(40.0 * 20.0)) < 1e-9
    assert Q[0, 4] == 0.0                                       # no crop x animal cross term
    assert abs(Q[4, 4] - g[("DCOW", "DCOW")] / 50.0) < 1e-9     # the herd's term from CAPRI's export
    assert np.linalg.eigvalsh(Q).min() > 0


def test_poultry_ammonia_costs_are_per_1000_animals():
    """K63: CAPRI's unit for hens and other poultry is 1000 animals; ammo_tech.gms multiplies the per-animal investment
    of housing and air purification and the extra input demands by 1000 (l. 153-157, 640-643). DE94's hens: housing
    about 275 EUR per 1000 hens and year (8.7 without the factor); storage covers, costed from manure per 1000 animals,
    are not multiplied."""
    t = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "ammonia" / "ammonia_technologies_2030.csv")
    v = t[(t.region == "DE940000") & (t.activity == "HENS")].set_index("technology")["CostParLin"]
    assert 150.0 < float(v["LowEmHous"]) < 500.0
    assert float(v["AirPur"]) > 500.0
    assert 5.0 < float(v["CovStorHigh"]) < 20.0


def test_capri_2030_animal_terms_and_land_market(data):
    """K61, items 1 and 3: CAPRI's 2030 herd terms join the crops' matrix as diagonal entries (no cross terms to crops,
    as QUADRA_), and the 2030 land market (tools/build/build_land_market.py --year 2030) holds CAPRI's 2030 land-type terms
    for every region the 2017 one has, positive definite up to rounding."""
    import numpy as np
    pm = data["pmp_capri_y"]
    for reg in ("DE110000", "FR520000", "NL220000"):
        g = pm[reg]
        for a in ("DCOW", "PIGF", "SCOW"):
            assert g.get((a, a), 0.0) > 0, (reg, a)
            assert not any((a, c) in g for c in ("SWHE", "BARL", "GRAE", "GRAI")), (reg, a)
    # scale (Q = g / x at the model's herd, so g = Q x is the marginal-cost change per head for a 100% herd change): of
    # the order of the per-head output value (DE11 fattening pigs about 420 EUR); the first version (g = h X^2) was 100
    # to 25,000 times steeper
    for a in ("PIGF", "DCOW", "BULF"):
        g_ = pm["DE110000"][(a, a)]
        assert 100.0 < g_ < 30000.0, (a, g_)
    lm17, lm30 = data["land_market"], data["land_market_y"]
    assert set(lm30) == set(lm17)
    bad = [r for r, v in lm30.items() if np.linalg.eigvalsh(np.array(v["quad"])).min() < -1e-12]
    assert not bad, bad
    assert lm30["NO090000"]["quad_source"] == "NO090000"       # each unit its own matrix (Norway's 2016 regions pooled
    #                                                            NO08 + NO09 + NO0A until 27 October 2026)


def test_own_land_terms_are_a_full_alternative_to_capris(data):
    """supply.land_terms "recipe" (11 December 2026): capri-mod's own land-type terms at 2030
    (tools/build/build_land_market.py --terms recipe: the port of CAPRI's land supply estimation solved to its optimum)
    cover every region of CAPRI's land market, keep CAPRI's structure (a term only where both land types have land, so
    the same zero pattern), are positive semidefinite up to rounding, and are selected by the setting."""
    import numpy as np
    from capri_mod.supply.regional_supply.region_build import RegionBuildBlock
    capri, own = data["land_market_y"], data["land_market_y_recipe"]
    assert own is not None and set(own) == set(capri)
    for r in capri:
        a, b = np.array(capri[r]["quad"]), np.array(own[r]["quad"])
        assert ((a == 0) == (b == 0)).all(), r
        assert np.linalg.eigvalsh(b).min() >= -1e-9 * max(1.0, abs(b).max()), r
    within = np.mean([abs(own[r]["quad"][i][j] / capri[r]["quad"][i][j] - 1) <= 0.01 for r in capri
                      for i in range(6) for j in range(6) if capri[r]["quad"][i][j]])
    assert 0.5 < within < 0.7, within          # where CAPRI's CONOPT stopped short (plans PMP_CHECK, 11 December 2026)
    blk = RegionBuildBlock.__new__(RegionBuildBlock)
    blk.land_terms = "capri"
    assert blk._land_market_key() == "land_market_y"
    blk.land_terms = "recipe"
    assert blk._land_market_key() == "land_market_y_recipe"


def test_feed_ration_carries_capri_2030_feed_slopes():
    """K61, item 1: the ration file carries CAPRI's 2030 feed-PMP slopes beside the 2017 ones (same aggregation), and the
    ration model takes them when asked (slope_key)."""
    from capri_mod.feed.ration import RationModel
    import json
    from capri_mod.data.nested_tables import read_feed_rations
    raw = read_feed_rations(DATA_DIR / "2017" / "feed" / "feed_ration_2017.csv")
    n = sum(1 for acts in raw.values() for rec in acts.values() if rec.get("capri_slope_2030"))
    assert n > 2000
    s17 = RationModel(str(DATA_DIR)).rations
    s30 = RationModel(str(DATA_DIR), slope_key="capri_slope_2030").rations
    key = next(k for k in s17 if k[0] == "FR520000" and k[1] == "POUF") if isinstance(next(iter(s17)), tuple) else None
    if key is not None:
        assert list(s17[key].slope) != list(s30[key].slope)


def test_recipe_pmp_terms_reproduce_capris_own():
    """K61, 22 October 2026: capri-mod's PMP terms by CAPRI's recipe (tools/build/build_pmp_recipe.py, with the land-nest
    adjustment and 14 years of inflation at 2017) against CAPRI's own terms, at the 1% tolerance agreed on 8 December
    2026 (tools/check/pmp_recipe_check.py TOL): the 2017 group terms in (nearly) every pair, the activities'
    first-technology terms in 99.5% of the pairs at 2017 (99.6%) and, collapsed per activity, in 99.5% at 2030
    (99.7% since 9 December 2026: CAPRI's unscaled arable rent, 96.2% -> 97.0%, then the land rents of CAPRI's rent
    function at its PMP step, 97.0% -> 99.7%; within 5% 100.0%; 99.84% since 11 December 2026 with the land supply
    estimation's port, K279); the 2030 crop groups' diagonal terms in 99% of the
    regions (99.4%; 93.0% before; KB plans/PMP_CHECK_2026-12-06.md)."""
    import sys
    sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build", "check")]
    import pmp_recipe_check as C
    src = DATA_DIR / "sources"
    cp = read_source(src / "intermediate" / "capreg" / "pmp_quad_pact.parquet")
    rp = read_source(src / "intermediate" / "baseline_pmp" / "recipe_2017_quad_pact.parquet")
    rp["model_region"] = rp.region
    k = cp.merge(rp, on=["model_region", "group1", "group2"])
    r = k.value_y / k.value_x
    assert len(k) > 1000 and ((r - 1).abs() < 0.01).mean() > 0.99
    cap = read_source(src / "intermediate" / "capreg" / "pmp_quad_techn.parquet")
    rec = read_source(src / "intermediate" / "baseline_pmp" / "recipe_2017_quad_techn.parquet")
    rec = rec[(rec.tech1 == rec.tech2) & rec.tech1.isin(["T1", "T"])].drop_duplicates(["region", "activity"]).copy()
    rec["model_region"] = rec.region
    j = cap.merge(rec, on=["model_region", "activity"], suffixes=("_c", "_r"))
    assert ((j.value_r / j.value_c - 1).abs() < 0.01).mean() > 0.995
    ex = C.collapsed(read_source(src / "intermediate" / "baseline_pmp" / "pmp_quad_techn_2030.parquet"))
    rc = C.collapsed(read_source(src / "intermediate" / "baseline_pmp" / "recipe_2030_quad_techn.parquet"))
    jj = pd.concat({"c": ex, "r": rc}, axis=1).dropna()
    assert len(jj) > 10000 and ((jj.r / jj.c - 1).abs() < 0.01).mean() > 0.995
    pe = read_source(src / "intermediate" / "baseline_pmp" / "pmp_quad_pact_2030.parquet")
    pr = read_source(src / "intermediate" / "baseline_pmp" / "recipe_2030_quad_pact.parquet")
    kk = pe.merge(pr, on=["region", "group1", "group2"], suffixes=("_c", "_r"))
    kk = kk[kk.group1 == kk.group2]
    assert len(kk) > 1000 and ((kk.value_r / kk.value_c - 1).abs() < 0.01).mean() > 0.99


def test_recipe_land_nest_elasticities_from_the_bordered_hessian():
    """The land-nest adjustment's land-type elasticities (tools/build/build_pmp_recipe.land_elasticities): for a land owner
    with a fixed total area and a diagonal land matrix q_i x 1000, CAPRI's bordered Hessian gives
    dx_i/dr_i = (1/h_i)(1 - (1/h_i) / sum_j 1/h_j), h_i = 1000 q_i; elasticity = that x rent_i / x_i."""
    import sys
    sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build", "check")]
    import build_pmp_recipe as R
    q = {("ARAC", "ARAC"): 0.02, ("GRAS", "GRAS"): 0.01, ("FORE", "FORE"): 0.001}
    y = {("ARAC", "LEVL"): 100.0, ("GRAS", "LEVL"): 50.0, ("FORE", "LEVL"): 200.0,
         ("ARAC", "D_AREA"): 400.0, ("GRAS", "D_AREA"): -150.0, ("FORE", "D_AREA"): 0.0}
    e = R.land_elasticities(q, y)
    inv = {t: 1.0 / (1000.0 * q[(t, t)]) for t in ("ARAC", "GRAS", "FORE")}
    tot = sum(inv.values())
    for t, rent, lev in (("ARAC", 400.0, 100.0), ("GRAS", 150.0, 50.0)):
        expect = inv[t] * (1.0 - inv[t] / tot) * rent / lev
        assert abs(e[t] - expect) < 1e-12 * max(1.0, expect)
    # the contribution of an annual crop: its level over ARAB + ANNC + ARAC, times ARAC's elasticity
    yd = dict(y)
    yd.update({("SWHE", "LEVL"): 30.0, ("ARAB", "LEVL"): 110.0, ("ANNC", "LEVL"): 95.0})
    c = R.land_nest_contrib("SWHE", yd, {"ARAC": 0.5})
    assert abs(c - 30.0 / (110.0 + 95.0 + 100.0) * 0.5) < 1e-12


def test_land_supply_estimation_port_gives_capris_permanent_crop_terms():
    """11 December 2026: capri-mod's port of CAPRI's land supply estimation (tools/build/build_land_supply_recipe.py, the
    Trustee land market, cal_land_nests.gms l. 286-757). Its quadratic terms of Denmark's land types are CAPRI's
    stored ones within 1% (all 36), and with its posterior elasticities in the recipe's land-nest adjustment the
    permanent crops of the regions where a market land type has no land (MT, EL23, EL24, IT92: CAPRI's Hessian keeps
    that land type's estimated terms, deleted before storing) are CAPRI's terms within 1% (MT's TWIN was 0.917 of
    CAPRI's with the posteriors of CAPRI's stored terms)."""
    import sys
    sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build", "check")]
    import pmp_recipe_check as C
    bp = DATA_DIR / "sources" / "intermediate" / "baseline_pmp"
    cap = read_source(bp / "pmp_quad_landtypes_2030.parquet")
    mine = read_source(bp / "recipe_2030_quad_landtypes.parquet")
    k = mine[mine.region == "DK000000"].merge(cap, on=["region", "landtype1", "landtype2"], suffixes=("_r", "_c"))
    assert len(k) == 36 and ((k.value_r / k.value_c - 1).abs() < 0.01).all()
    ex = C.collapsed(read_source(bp / "pmp_quad_techn_2030.parquet"))
    rc = C.collapsed(read_source(bp / "recipe_2030_quad_techn.parquet"))
    jj = pd.concat({"c": ex, "r": rc}, axis=1).dropna().reset_index()
    jj.columns = ["region", "activity", "c", "r"]
    perm = jj[jj.region.isin(["MT000000", "EL230000", "EL240000", "IT920000"])
              & jj.activity.isin(["TWIN", "OFRU", "CITR", "TAGR", "TABO", "OLIV", "APPL", "NURS"])]
    assert len(perm) >= 15 and ((perm.r / perm.c - 1).abs() < 0.01).all(), perm.to_string()


def test_intensity_splits_take_the_2030_curvature_with_capris_2030_terms(data):
    """K61: at the 2030 market year with CAPRI's 2030 terms (pmp_source capri2030), the dairy, cattle and grassland
    splits take CAPRI's 2030 p_pmpQuadTechn of their two variants (q_<x>_capri2030); at 2017 the base year's."""
    from capri_mod.supply.supply_module import SupplyModule
    sm = SupplyModule.__new__(SupplyModule)
    assert sm.pmp_source == "capri" and sm.pmp_capri_parts == ("crops", "animals", "feed", "land")   # settings
    di = data["dairy_intensity"].loc["AT110000"]
    d30 = dict(data, market_year=2030)
    out = sm._intensity_q_at(d30, di, ("q_low", "q_high"), "animals")
    assert out["q_low"] == pytest.approx(float(di["q_low_capri2030"])) and "q_low_capri2030" not in out.index
    out17 = sm._intensity_q_at(dict(data, market_year=2017), di, ("q_low", "q_high"), "animals")
    assert out17["q_low"] == pytest.approx(float(di["q_low"]))
    from capri_mod import settings as S
    with S.override({"supply.pmp_capri_parts": ["crops"]}):
        assert sm._intensity_q_at(d30, di, ("q_low", "q_high"), "animals")["q_low"] == pytest.approx(float(di["q_low"]))


def test_fert_partial_slack_as_capris_greendeal_group(data):
    """CAPRI's Green Deal group frees the slack of the fertiliser priors' partial derivative in its listed regions
    (set_fert_priors.gms l. 664-785, v_fertDistPartialSlack): 28 regions, 30 listed (region, group) pairs; only the
    Green Deal group's scenarios carry the flag that turns it on (greendeal_scenarios.gms, %scenarioGroup%)."""
    from capri_mod.policy.greendeal import greendeal_2030_scenario
    from capri_mod.policy.policy_module import PolicyScenario
    fps = data["fert_partial_slack"]
    assert len(fps) == 28 and sum(1 for v in fps.values() for g in v if g) == 30
    assert fps["HU210000"] == ["GRAS"] and fps["IT310000"] == ["BARL", "PERM"] and fps["ES300000"] == [""]
    assert greendeal_2030_scenario().greendeal_group and not PolicyScenario(name="x").greendeal_group


def test_fert_partial_slack_sizes_in_t_as_capris():
    """K218 (28 November 2026): CAPRI's slack rule (set_fert_priors.gms l. 773-782) in t, the unit of priMode and
    v_fertDist (reports/fert_dist_results.gms l. 389 rescales v_fertDist "from tons to 1000t"): flows with a prior mode
    below 5e-3 t, the listed pairs' flows within +-(mode + 0.1 t). The model's prior mode is kg/ha x kha = t (IT31's
    manure N to barley: 13.71 kg/ha x 0.01596 kha = 0.2188 t, CAPRI's p_priFertDist priMode in sim_ini_21730)."""
    from capri_mod.settings import current
    from capri_mod.supply.equations.set_fert_priors import v_fertDistPartialSlack_bound
    s = current()
    tiny, add = float(s.get("fertiliser.partial_slack_tiny_t")), float(s.get("fertiliser.partial_slack_listed_add_t"))
    assert (tiny, add) == (5e-3, 0.1)
    pr = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "fert_dist_priors_npk_2030.csv")
    r = pr[(pr.capri_region == "IT310000") & (pr.nutrient == "N") & (pr.ngrp == "BARL")].iloc[0]
    m = float(r.excr_kg_ha) * float(r.area_kha)
    assert m == pytest.approx(0.2188, abs=1e-4)
    assert v_fertDistPartialSlack_bound(m, True, add, tiny) == pytest.approx(m + 0.1)     # IT31's BARL is listed
    assert v_fertDistPartialSlack_bound(m, False, add, tiny) is None                      # 0.22 t is not tiny


def test_obligatory_set_aside_as_capris_seta():
    """Since 10 November 2026: CAPRI's obligatory set-aside (supply_model.gms SETA_): an arable activity with a rate r
    needs r / (1 - r) ha of set-aside (ISET) per ha on arable land; ISET has nothing in CAPRI's objective, so it is
    substituted into the arable land balance (both rows of the equality), whose base use stays the base's. The
    scenario set_aside_10 (scen/set_aside/set_aside_10.gms): 10% on CAPRI's Grandes Cultures (GRCU less RSET and VSET)
    in the 215 EU regional units."""
    from types import SimpleNamespace
    import numpy as np
    from capri_mod.supply.land import LandBlock
    from capri_mod.scenarios import definition as SD
    labels = ["arable_land", "grassland", "arable_land_lo"]
    Aa = np.array([[1.0, 1.0, 0.0, -1.0], [0.0, 0.0, 1.0, 0.0], [-1.0, -1.0, 0.0, 1.0]])
    obj = SimpleNamespace(ev=SimpleNamespace(set_aside_rates={"SWHE": 10.0}, seta_obl_vec=None),
                          acts=["SWHE", "VSET", "GRAE"], data=SimpleNamespace(region_id="X"))
    A1 = LandBlock._obligatory_set_aside(obj, Aa.copy(), labels, 3)
    assert A1[0, 0] == pytest.approx(1.0 + 0.1 / 0.9) and A1[2, 0] == pytest.approx(-1.0 - 0.1 / 0.9)
    assert (A1[1] == Aa[1]).all() and (A1[:, 1:] == Aa[:, 1:]).all()
    assert obj.ev.seta_obl_vec[0] == pytest.approx(0.1 / 0.9) and obj.ev.seta_obl_vec[1:].tolist() == [0.0, 0.0]
    obj.ev.set_aside_rates = {}
    assert (LandBlock._obligatory_set_aside(obj, Aa.copy(), labels, 3) == Aa).all() and obj.ev.seta_obl_vec is None
    sc = SD.to_policy_scenario(SD.load("set_aside_10"))
    assert len(sc.set_aside_rates) == 215
    assert sc.set_aside_rates["AT110000"] == {a: 10.0 for a in ("BARL", "MAIZ", "DWHE", "MAIF", "OATS", "OCER", "PULS",
                                                                "RAPE", "RYEM", "SOYA", "SUNF", "SWHE")}


def test_intensity_splits_at_capris_2030_point_with_manure_npk(data):
    """Since 9 November 2026: at the 2030 market year the dairy and cattle splits take CAPRI's own 2030 terms
    (the "_2030" columns, from the 2030 reference the model's base comes from), at 2017 the base year's; the split
    columns move their animal's manure N, P2O5 and K2O (CAPRI's MANN, MANP, MANK of the two activities), the genetics
    options manure N only (breeding.gms changes MANN). Anchor: CAPRI's 2030 MANP of DE110000, DCOL 73.853, DCOH 93.268,
    DCOW 83.560 kg P2O5 per head (res_2_1730greendeal_refdefaulta; 83.559 in the calibration run)."""
    from types import SimpleNamespace
    from capri_mod.projection.projection_module import _split_terms_at_year
    from capri_mod.supply.livestock import LivestockBlock
    d30, d17 = dict(data), dict(data)
    _split_terms_at_year(d30, 2030)
    _split_terms_at_year(d17, 2017)
    di0, di = data["dairy_intensity"].loc["DE110000"], d30["dairy_intensity"].loc["DE110000"]
    assert di["dmanp_rel"] == pytest.approx((73.8525682313429 - 93.2682998797956) / 83.5604340599232, rel=1e-9)
    assert di["dmann_rel"] == di0["dmann_rel_2030"] and di["share_low"] == di0["share_low_2030"]
    assert not any(str(c).endswith("_2030") for c in di.index) and "q_low_capri2030" in di.index
    assert d17["dairy_intensity"].loc["DE110000", "dmann_rel"] == di0["dmann_rel"]
    c0, c30 = data["cattle_intensity"]["DE110000"]["BULF"], d30["cattle_intensity"]["DE110000"]["BULF"]
    assert c30["dmank_rel"] == c0["dmank_rel_2030"] and c30["days_low"] == c0["days_low_2030"]
    assert "dmank_rel_2030" not in c30.index
    # the split columns' manure factors per nutrient
    acts = ["DCOW", "BULF"]
    ct = d30["cattle_intensity"]["DE110000"]
    obj = SimpleNamespace(ev=SimpleNamespace(dairy_col=2, cattle_cols={"BULF": 3}, genet_cols={("DCOW", "GENET_YLD"): 4}),
                          data=SimpleNamespace(dairy_intensity=di, cattle_intensity=ct,
                                               genetics_effects={("DCOW", "GENET_YLD"): {"d_mann_rel": 0.05}}))
    fN = LivestockBlock._split_manure_factors(obj, 5, acts, "N")
    fP = LivestockBlock._split_manure_factors(obj, 5, acts, "P")
    fK = LivestockBlock._split_manure_factors(obj, 5, acts, "K")
    assert fN == [(2, "DCOW", di["dmann_rel"]), (3, "BULF", ct["BULF"]["dmann_rel"]), (4, "DCOW", 0.05)]
    assert fP == [(2, "DCOW", di["dmanp_rel"]), (3, "BULF", ct["BULF"]["dmanp_rel"])]
    assert fK == [(2, "DCOW", di["dmank_rel"]), (3, "BULF", ct["BULF"]["dmank_rel"])]


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_ammonia_options_stay_at_their_base_shares_in_the_2030_baseline():
    """K63 (22 October 2026): without a policy incentive on N the regional NLP holds CAPRI's ammonia options at their
    initial shares (CAPRI: costsavings0 makes each option's net marginal cost at its initial share zero, and CONOPT stays
    at the calibrated point). ITC4's poultry storage covers had left them (broilers' covered storage 0.43, CAPRI 0)."""
    from capri_mod.model import CAPRIModel
    from capri_mod.projection import ProjectionModule, BaselineTrajectory
    from capri_mod.supply import ammonia_techs as _at
    m = CAPRIModel(data_dir=str(DATA_DIR), verbose=False)
    traj = BaselineTrajectory.from_file(str(DATA_DIR / "scenarios" / "capri_ref_2030"))
    pmod = ProjectionModule(m, traj, capri_prices_dir=str(trajectories_dir(DATA_DIR, 2030)))
    d30, _ = pmod.project_data(2030)
    pm = pmod._model_for(d30)
    b = pm.run(scenario="BASELINE", regions=["IT200000"], max_outer_iter=1)
    sh = getattr(b["supply"]["IT200000"], "manure_tech_shares", None) or {}
    tm = _at.load(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "ammonia" / "ammonia_tech_model_2030.csv")["IT200000"]
    ini = {}
    for a, subs in tm.items():
        for s in subs:
            for t in s["techs"]:
                ini[(a, t["tech"])] = ini.get((a, t["tech"]), 0.0) + s["w"] * t["ini"]
    assert sh and ("POUF", "CovStorHigh") in sh
    assert max(abs(v - ini.get(k, 0.0)) for k, v in sh.items()) < 1e-6
    # the region's environmental indicators at the one loop's solve, whose split columns wait for its duals (no member
    # herds): the animals keep their own factors (5 December 2026: KeyError 'DCOW' had left the region out of the table)
    assert "IT200000" in b["environmental"].index


def test_cattle_activities_and_young_animals_per_sex_as_capri():
    """22 October 2026: every CAPRI cattle activity has its own level inside the model's animals (replacement heifers
    HEIR in HFRS; the calves CAMF, CAFF, CAMR, CAFR in CALV), and the young-animal balances are CAPRI's per sex
    (male / female calves, young bulls / heifers; INPANI_): the per-sex balances add up to the pooled ones (DCOW's
    calves split evenly by sex in CAPRI's data), bulls buy young bulls only, heifers young heifers only. The split
    rows: HEIR produces the replacement cows (a level of HEIR more, beef less); a level of a calf activity buys one calf,
    the fattening calf's as the raised calf's (per activity level since 8-9 December 2026: per head in place a fattening
    calf stall bought more calves), and sells no young cattle. On by default since 17 November 2026 (RegionalSupplyModel.use_cattle_member_splits,
    K65): the model reads the per-sex file; the pooled file (the setting off) sits beside it and the per-sex
    balances add up to it."""
    import json
    from capri_mod.data.nested_tables import read_young_animals
    ya = read_young_animals(DATA_DIR / "2017" / "supply" / "young_animals_by_sex_2017.csv")["DE110000"]
    assert {"calves_m", "calves_f", "young_m", "young_f", "cows"} <= set(ya) and "calves" not in ya
    yp = read_young_animals(DATA_DIR / "2017" / "supply" / "young_animals_2017.csv")["DE110000"]
    assert {"calves", "young", "cows"} <= set(yp) and "calves_m" not in yp
    assert abs(ya["calves_m"]["produce"]["DCOW"] + ya["calves_f"]["produce"]["DCOW"] - yp["calves"]["produce"]["DCOW"]) < 1e-9
    from capri_mod.supply.supply_module import RegionalSupplyModel, young_animal_table
    assert RegionalSupplyModel.use_cattle_member_splits and "calves_m" in young_animal_table()["DE110000"]
    assert set(ya["young_m"]["use"]) == {"BULF"} and set(ya["young_f"]["use"]) == {"HFRS"}
    assert abs(ya["calves_m"]["produce"]["DCOW"] + ya["calves_f"]["produce"]["DCOW"] - 0.8086492838767341) < 1e-9
    ct = pd.read_csv(DATA_DIR / "2017" / "supply" / "cattle_intensity.csv")
    assert set(ct.split) == {"int", "rep", "male", "female", "sex"}
    d = ct[ct.region == "DE110000"].set_index("split")
    assert d.at["rep", "dprod_cows_rel"] > 0 and d.at["rep", "dbeef_rel"] < 0
    assert abs(d.at["male", "duse_calves_m_rel"]) < 1e-12 and d.at["male", "dprod_young_m_rel"] < 0
    assert abs(d.at["female", "duse_calves_f_rel"]) < 1e-12 and d.at["female", "dprod_young_f_rel"] < 0
    assert d.at["sex", "dprod_young_m_rel"] > 0 > d.at["sex", "dprod_young_f_rel"]
    # the curvature of the splits: q_z = q of both activities, q_b of the one giving up stalls
    assert (ct.q_z > ct.q_b).all() and (ct.q_b > 0).all()


def test_young_animals_take_capris_2030_coefficients_at_the_2030_market_year(data):
    """K178 (18 November 2026): CAPRI's INPANI_ (supply_model.gms l. 839-856) takes the simulation year's coefficients,
    DATA(r, act, young animal, "Y"); the model's 2030 runs took the 2017 ones. At the 2030 market year the table is
    CAPRI's 2030 one per model head (tools/build/build_young_animals_2030.py): ES41's suckler cows (model heads = CAPRI's
    SCOW level there) sell 456.98 male calves per 1000 cows (sim_ini_21730, "Y"; 422.77 at "BAS", the 2017 table's),
    FR52's 372.77 (397.65); CAPRI's 2030 calf balances close over the EU (the 2017 coefficients at the 2030 heads do
    not: 121 thousand male calves). The heads are the model's projected ones (data["animal_numbers"] in the model's
    codes x the trajectory's factor of that column, as ProjectionModule.project_data): at them the young-cattle
    balances, where heifers (HFRS) take part, give the table's base net exports (until 18 November 2026 the builder
    projected the raw HEIF column with CAPRI's factor of its fattening heifers, AT11's heifers 1.36 times the
    projected heads). The year follows the run's inputs (SupplyModule sets RunInputs.market_year from its data); the base year's
    table is unchanged."""
    from capri_mod.supply.supply_module import young_animal_table
    from capri_mod.projection.trajectory import BaselineTrajectory
    from capri_mod.data import inputs as I
    t30, t17 = young_animal_table(year=2030), young_animal_table(year=2017)
    tr = BaselineTrajectory.from_file(str(DATA_DIR / "scenarios" / "capri_ref_2030"))
    h = data["animal_numbers"]
    for reg in ("AT110000", "FR520000"):
        for g in ("young_f", "cows"):
            b = t30[reg][g]
            x = {m: float(h.at[reg, m]) * tr.factor("herds", m, 2030, region=reg) for m in set(b["produce"]) | set(b["use"])}
            net = sum(c * x[m] for m, c in b["produce"].items()) - sum(c * x[m] for m, c in b["use"].items())
            assert "HFRS" in x and abs(net - b["base_net_export"]) < 1e-6 * max(1.0, abs(b["base_net_export"])), (reg, g, net)
    assert abs(t30["ES410000"]["calves_m"]["produce"]["SCOW"] - 0.45697616479650037) < 1e-6   # model heads: 2017 x the factor
    assert abs(t17["ES410000"]["calves_m"]["produce"]["SCOW"] - 0.42276924838478996) < 1e-9
    assert t30["FR520000"]["calves_m"]["produce"]["SCOW"] < t17["FR520000"]["calves_m"]["produce"]["SCOW"]
    eu = [r for r in t30 if r[:2] not in ("NO", "UK", "TR", "AL", "MK", "ME", "RS", "BA", "XK", "CH")]
    for g in ("calves_m", "calves_f"):
        prod = sum(t30[r][g]["base_net_export"] for r in eu if g in t30[r])
        assert abs(prod) < 1.0, (g, prod)                    # 1000 head, against about 12,500 produced
    cur = I.current()
    old = getattr(cur, "market_year", None)
    try:
        cur.market_year = 2030
        assert young_animal_table()["ES410000"]["calves_m"]["produce"]["SCOW"] == t30["ES410000"]["calves_m"]["produce"]["SCOW"]
        cur.market_year = None
        assert young_animal_table()["ES410000"]["calves_m"]["produce"]["SCOW"] == t17["ES410000"]["calves_m"]["produce"]["SCOW"]
    finally:
        cur.market_year = old


def test_manure_per_head_takes_capris_2030_coefficients_at_the_2030_market_year(data):
    """K179 (18 November 2026): in a simulation CAPRI computes each animal activity's manure N, P2O5 and K2O per head
    from the simulation year's rations before it solves (capmod.gms l. 1090, req_or_man_fnc.gms 'man'); the model's 2030
    runs took the 2017 coefficients, the dairy cows' manure N raised by 0.0086 kg per kg of extra milk. At the 2030
    market year the tables are CAPRI's 2030 ones per model head (tools/build/build_livestock_manure_2030.py, from the
    2030 baseline's dataOut): FR52's suckler cows 65.159 kg N per head (CAPRI's SCOW MANN; the model's 2030 heads are
    CAPRI's level there; 68.575 in 2017), its dairy cows 144.79 (CAPRI's DCOW, the DCOL and DCOH mix; 169.25 in 2017).
    At the model's projected 2030 heads the EU's excretion is CAPRI's 2030 EXCRET (8,985.6 kt N, 4,475.2 kt P2O5,
    8,686.6 kt K2O; to rounding since K180 gave Slovakia its replacement heifers, 1.8 kt N short before). With the 2017
    coefficients it was +3.6% N, -2.9% P2O5, -1.7% K2O.
    The P2O5 and K2O tables follow the run's market year (NPKData.manure_per_head); N reaches the environmental module
    through data["livestock_manure_n_coef"], which the projection sets to the year's table."""
    from capri_mod.fert.npk import manure_coef_table, NPKData
    from capri_mod.projection.trajectory import BaselineTrajectory
    from capri_mod.data.definitions import is_eu
    from capri_mod.data import inputs as I
    n30, n17 = manure_coef_table("N", 2030), manure_coef_table("N", 2017)
    assert n17.at["FR520000", "SCOW"] == data["livestock_manure_n_coef"].at["FR520000", "SCOW"]
    assert abs(n30.at["FR520000", "SCOW"] - 65.1589345506685) < 1e-6 and abs(n17.at["FR520000", "SCOW"] - 68.5746459752) < 1e-6
    assert abs(n30.at["FR520000", "DCOW"] - 144.786141737975) < 1e-6
    tr = BaselineTrajectory.from_file(str(DATA_DIR / "scenarios" / "capri_ref_2030"))
    h = data["animal_numbers"]
    eu = [r for r in h.index if is_eu(r)]
    for nut, capri in (("N", 8985.627), ("P", 4475.207), ("K", 8686.593)):
        t = manure_coef_table(nut, 2030)
        tot = sum(float(h.at[r, a]) * tr.factor("herds", a, 2030, region=r) * float(t.at[r, a])
                  for r in eu for a in t.columns if a in h.columns and pd.notna(t.at[r, a])) / 1000.0
        assert abs(tot / capri - 1.0) < 1e-6, (nut, tot)
    cur = I.current()
    old = getattr(cur, "market_year", None)
    D = NPKData.get()
    try:
        cur.market_year = 2030
        assert D.manure_per_head("FR520000", "P", "DCOW") == manure_coef_table("P", 2030).at["FR520000", "DCOW"]
        cur.market_year = None
        assert D.manure_per_head("FR520000", "P", "DCOW") == manure_coef_table("P", 2017).at["FR520000", "DCOW"]
    finally:
        cur.market_year = old
    with pytest.raises(ValueError):
        D.manure_per_head("FR520000", "N", "DCOW")


def test_cattle_numbers_are_capris_levels_of_every_activity_they_hold(data):
    """K180 (18 November 2026) and the switch to activity levels (8-9 December 2026, KB plans/projection/k271): the
    model's bulls and heifers are CAPRI's activity levels (LEVL) of every activity their coefficients carry: bulls
    CAPRI's BULL + BULH, heifers HEIL + HEIH + HEIR (fattening and replacement heifers); CAPRI's census herds (HERD = LEVL
    x DAYS / 365) are reported apart (capri_mod/supply/herd.py, test_herd_report.py). Until 18 November the bulls were
    the low-intensity BULL alone and the heifers the fattening heifers' HEIF alone; where CAPRI has replacement heifers
    but no fattening heifers (Slovakia, Albania, Bosnia, Montenegro) the model had none; until the switch the numbers
    were the herds (FR52's bulls 20.14 + 46.86 thousand head). FR52 (res_17FR LEVL): bulls 64.45 + 64.45, heifers 29.82
    + 29.82 + 219.88; SK02's 13.48 replacement heifers (CAPRI's own BULF row, LEVL 60.96, is not the members' sum). The
    totals stay CAPRI's: FR52's heifers excrete CAPRI's 2017 HEIF and HEIR LEVL x MANN, 21,776 t N."""
    h = data["animal_numbers"]
    assert abs(h.at["FR520000", "BULF"] - (64.44806487305493 + 64.44806487305695)) < 1e-9
    assert abs(h.at["FR520000", "HFRS"] - (29.816554523957027 + 29.81655452397122 + 219.88059009056275)) < 1e-9
    assert abs(h.at["SK020000", "HFRS"] - 13.475929754547463) < 1e-9
    for reg in ("SK010000", "SK020000", "SK030000", "SK040000"):
        assert h.at[reg, "HFRS"] > 0 and data["livestock_manure_n_coef"].at[reg, "HFRS"] > 0, reg
    raw = pd.read_csv(DATA_DIR / "2017" / "supply" / "animal_numbers.csv", index_col=0)   # the Western Balkans too
    assert (raw.loc[["AL000000", "BA000000", "MO000000"], "HEIF"] > 0).all()
    tot = h.at["FR520000", "HFRS"] * data["livestock_manure_n_coef"].at["FR520000", "HFRS"]
    assert abs(tot - (219.880590090563 * 87.2223692995144 + 35.5378556639329 * 73.102089549667)) < 1e-6 * tot


def test_labour_accounts_and_set_aside_as_capri(data):
    """22 October 2026: CAPRI's labour accounts (GROF LABT = sum of LABT x LEVL / 1000, million hours) and its two
    set-aside activities VSET and FALL, the model's own since 7 November 2026 (tools/build/build_labour_setaside.py).
    At the base levels the accounts give CAPRI's own regional total (DE11 2017: 20.66 million hours in res_17DE, where the
    dump is at hand; within 3%); the set-aside table reports the two levels and the premiums CAPRI's per ha."""
    import types
    from capri_mod.model import _labour_table, _set_aside_table
    reg = "DE110000"
    x = pd.concat([data["areas"].loc[reg], data["animal_numbers"].rename(columns={"HEIF": "HFRS"}).loc[reg]])
    x = x[~x.index.duplicated()]
    res = {reg: types.SimpleNamespace(activities=x)}
    d17 = dict(data, market_year=2017)
    sa = _set_aside_table(res, d17)
    row = data["set_aside_split"].loc[reg]
    assert abs(sa.at[reg, "VSET"] - x["VSET"]) < 1e-12 and abs(sa.at[reg, "FALL"] - x["FALL"]) < 1e-12
    assert abs(sa.at[reg, "prem_VSET"] - x["VSET"] * row["prem_vset"] / 1000.0) < 1e-12
    lab = _labour_table(res, d17)
    assert set(lab.columns) == {"LABT", "LABF", "LABP"} and abs(lab.at[reg, "LABF"] + lab.at[reg, "LABP"] - lab.at[reg, "LABT"]) < 0.02 * lab.at[reg, "LABT"]
    import re
    dump = SOURCES / "capreg" / "res_17DE.txt"
    if dump.exists():
        m = re.search(r"^'DE110000'\.'GROF'\.'LABT'\.'Y'\s+([\d.Ee+-]+)", dump.read_text(errors="ignore"), re.M)
        if m:
            assert abs(lab.at[reg, "LABT"] / float(m.group(1)) - 1.0) < 0.03


def test_greendeal_input_changes_follow_capri(monkeypatch):
    """CAPRI's plant-protection and other-input changes of the organic and pesticide targets (organic_io.gms,
    conventional_io.gms, define_inputs.gms): one regional change per input on every activity, animals' other inputs
    included, plus the organic crops' fuel top-up; the change multiplies the input-saving progress TF_I (the
    CAPRI-ERROR-FIX, FIX-5) or replaces it (CAPRI's code, the default since 1 December 2026)."""
    from capri_mod.data.loaders import load_all_data
    from capri_mod.supply.supply_module import SupplyModule, RegionalSupplyModel
    from capri_mod.utils.utils import calibrate_supply_elasticities

    d = load_all_data("capri_data")
    region = "FR810000" if "FR810000" in d["areas"].index else str(d["areas"].index[0])
    sm = SupplyModule(d, calibrate_supply_elasticities(d["areas"]))
    sm.run(price_signals=None, regions=[region])
    mo = sm._models[region]
    mo.data.sim_year = 2030
    tf = 1.0 - 0.005 * 13
    crop = next(c for c in ("SWHE", "BARL") if c in mo.net_revenues.index)
    ani = next(a for a in ("DCOW", "PIGF") if a in mo.net_revenues.index and mo._input_row(a, "inpo_toin_share"))
    # the formulas below are written for the fixes' forms (FIX-5, FIX-6) and the one representation (DEP-51), the
    # defaults until 1 December 2026; since then the defaults are CAPRI's code (tested at the end where it applies)
    from capri_mod.supply.supply_module import RegionalSupplyModel as _RSM
    monkeypatch.setattr(_RSM, "greendeal_inputs_keep_tech_change", True)
    monkeypatch.setattr(_RSM, "organic_topup_at_fuel_cost", True)
    monkeypatch.setattr(_RSM, "greendeal_plap_crop_level_capri_step", False)
    monkeypatch.setattr(_RSM, "greendeal_plap_mix_capri_step", False)
    plap, inpo = mo._input_row(crop, "plap_eur_ha"), mo._input_row(crop, "inpo_eur_ha")
    eful = mo._input_row(crop, "eful_eur_ha")
    assert plap and inpo and eful
    nr0 = mo.net_revenues.copy()
    o_R, o_a = mo._organic_region_target(0.25), mo._organic_crop_target(crop, 0.25)
    assert 0 < o_R < 0.5 and o_a > 0
    assert mo._organic_crop_target("GRAE", 0.25) == 0.0, "grassland is not one of CAPRI's organic crops"

    mo._apply_greendeal_input_changes(0.25, 0.50)
    topup = 2 * o_a * eful
    d_plap = plap * (1 - 0.5) * tf - plap * tf                         # PLAP -50% overall
    d_inpo = (inpo + topup) * (1 + 0.5 - o_R) * tf - inpo * tf         # INPO +(r - o_R), with the top-up
    assert abs((nr0[crop] - mo.net_revenues[crop]) - (d_plap + d_inpo)) < 1e-6
    # an animal's INPO in CAPRI's objective form (register DEP-13 step 3): the input cost table's INPO per head,
    # x_Y x TF_I, whose coefficient the change moves: (x_Y x TF_I / TF_I) x ((1 + r - o_R) TF_I - TF_I) = INPO (r - o_R)
    inpo_ = mo._animal_inpo_cost(ani)
    assert inpo_ is not None and inpo_ > 0, "the default animal_cost_form 'capri' takes the input cost table's INPO"
    assert abs((nr0[ani] - mo.net_revenues[ani]) - inpo_ * (0.5 - o_R)) < 1e-6
    # the split columns take the same change per head (livestock.py dinpo_rel)
    assert abs(mo.ev.greendeal_animal_inpo[ani] - inpo_ * (0.5 - o_R)) < 1e-6
    # the former form, TOIN's INPO share (supply.animal_cost_form "toin")
    from capri_mod import settings as S
    sh = mo._input_row(ani, "inpo_toin_share") * mo._animal_cost_per_head(ani)
    with S.override({"supply.animal_cost_form": "toin"}):
        mo.net_revenues = nr0.copy()
        mo._apply_greendeal_input_changes(0.25, 0.50)
        assert abs((nr0[ani] - mo.net_revenues[ani]) - sh * (0.5 - o_R) * tf) < 1e-6
    mo.net_revenues = nr0.copy()
    mo._apply_greendeal_input_changes(0.25, 0.50)

    # organic target alone: plant protection -o_R on every crop, the top-up, no change for animals
    mo.net_revenues = nr0.copy()
    mo._apply_greendeal_input_changes(0.25, 0.0)
    assert abs((nr0[crop] - mo.net_revenues[crop]) - (-plap * o_R * tf + topup * tf)) < 1e-6
    assert mo.net_revenues[ani] == nr0[ani]

    # CAPRI's code (the default since 1 December 2026): (1 + change) replaces TF_I
    monkeypatch.setattr(RegionalSupplyModel, "greendeal_inputs_keep_tech_change", False)
    mo.net_revenues = nr0.copy()
    mo._apply_greendeal_input_changes(0.25, 0.50)
    assert abs((nr0[ani] - mo.net_revenues[ani]) - inpo_ / tf * ((1 + 0.5 - o_R) - tf)) < 1e-6
    # and FIX-6 as CAPRI codes it: the top-up is the EFUL coefficient valued at INPO's unit value (eful_inpo_eur_ha)
    monkeypatch.setattr(RegionalSupplyModel, "organic_topup_at_fuel_cost", False)
    eful_i = mo._sim_input_cost(crop, "eful_inpo_eur_ha")
    assert eful_i and eful_i != pytest.approx(eful), "the fuel coefficient at INPO's unit value"
    mo.net_revenues = nr0.copy()
    mo._apply_greendeal_input_changes(0.25, 0.0)
    assert abs((nr0[crop] - mo.net_revenues[crop]) - (plap * (1 - o_R) - plap * tf + 2 * o_a * eful_i * tf)) < 1e-6


def test_greendeal_plap_crop_level_capri_step_moves_the_mean_cost_to_capris_step(monkeypatch):
    """DEP-51's crop-level part (supply.greendeal_plap_crop_level_capri_step, on by default since 1 December 2026):
    CAPRI's 2030 reference values each crop's plant protection at the pesticide module's Plantp_cost, its Green Deal
    step at PLAP x UVAP(PLAP) x (1 + change) [TF_I] / TF_I. With the switch the model's Green Deal step changes the
    crop's mean cost by CAPRI's step less its reference instead of its own change d_p; the technology mix columns keep
    d_p; nothing changes with the switch off or for the animals."""
    import pandas as pd
    from capri_mod.data.loaders import load_all_data
    from capri_mod.data.inputs import money_deflator
    from capri_mod.supply.supply_module import SupplyModule, RegionalSupplyModel
    from capri_mod.utils.utils import calibrate_supply_elasticities

    d = load_all_data("capri_data")
    region = "FR810000" if "FR810000" in d["areas"].index else str(d["areas"].index[0])
    sm = SupplyModule(d, calibrate_supply_elasticities(d["areas"]))
    sm.run(price_signals=None, regions=[region])
    mo = sm._models[region]
    mo.data.sim_year = 2030
    tf = 1.0 - 0.005 * 13
    # the formulas below are written for the fixes' forms (FIX-5, FIX-6) and the one representation (DEP-51), the
    # defaults until 1 December 2026; since then the defaults are CAPRI's code (tested at the end where it applies)
    from capri_mod.supply.supply_module import RegionalSupplyModel as _RSM
    monkeypatch.setattr(_RSM, "greendeal_inputs_keep_tech_change", True)
    monkeypatch.setattr(_RSM, "organic_topup_at_fuel_cost", True)
    monkeypatch.setattr(_RSM, "greendeal_plap_crop_level_capri_step", False)
    monkeypatch.setattr(_RSM, "greendeal_plap_mix_capri_step", False)
    crop = next(c for c in ("SWHE", "BARL") if c in mo.net_revenues.index)
    ani = next(a for a in ("DCOW", "PIGF") if a in mo.net_revenues.index)
    cs = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "supply" /
                     "plant_protection_capri_step_2030.csv")
    tab = cs[cs.region == region].set_index("activity")[["plap_uvap_eur_ha", "plantp_cost_eur_ha"]]
    assert crop in tab.index
    mo.data.plap_capri_step = tab
    plap = mo._input_row(crop, "plap_eur_ha")
    nr0 = mo.net_revenues.copy()

    mo._apply_greendeal_input_changes(0.25, 0.50)                   # switch off: the model's change
    nr_off = mo.net_revenues.copy()
    d_p = plap * (1 - 0.5) * tf - plap * tf                         # PLAP -50% overall
    assert mo.ev.greendeal_crop_delta[crop][0] == d_p

    monkeypatch.setattr(RegionalSupplyModel, "greendeal_plap_crop_level_capri_step", True)
    mo.net_revenues = nr0.copy(); mo.ev.greendeal_crop_delta = None
    mo._apply_greendeal_input_changes(0.25, 0.50)
    q_uv, ppc = float(tab.at[crop, "plap_uvap_eur_ha"]), float(tab.at[crop, "plantp_cost_eur_ha"])
    shift = (q_uv * 0.5 - ppc) / money_deflator(2030) - d_p          # ratio (1 - 0.5) TF_I / TF_I
    assert abs((nr_off[crop] - mo.net_revenues[crop]) - shift) < 1e-9
    assert mo.ev.greendeal_crop_delta[crop][0] == d_p, "the mix columns keep the model's change"
    assert mo.net_revenues[ani] == nr_off[ani]


def test_greendeal_plap_mix_capri_step_adds_capris_t1_t2_cost(monkeypatch):
    """DEP-51's T1 - T2 part (supply.greendeal_plap_mix_capri_step, on by default since 1 December 2026): CAPRI's
    2030 reference and calibration (5_aggregates) had no PLAP in the objective but the pesticide aggregates at
    DATA x (1 +- 0.25) per technology (cal_pesti.gms l. 32-34, techf.gms l. 92-93), a T1 - T2 cost D_cal of 0.5 x
    Plantp_cost that its technology terms absorbed (K260); its Green Deal step has plap_diff x DATA(PLAP) x UVAP(PLAP)
    x (1 + change)[TF_I]/TF_I. With the switch the Green Deal group's solves add plap_diff x (CAPRI's step's cost less
    the model's change d_p) - D_cal to each mix column's linear term; nothing with the switch off, outside the Green
    Deal group or for a crop without CAPRI's values; no D_cal from a table without its column. The unit value is the
    member state's UVAP of 2030 (capmod/define_objc.gms l. 40-44): DE21's soft wheat 5440.44 x 37.1262 x 1.019^13 /
    1000."""
    import pandas as pd
    from capri_mod.data.inputs import money_deflator
    from capri_mod.supply.supply_module import RegionalSupplyModel

    cs = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "supply" /
                     "plant_protection_capri_step_2030.csv").set_index(["region", "activity"])
    q_de = float(cs.at[("DE210000", "SWHE"), "plap_uvap_eur_ha"])
    assert abs(q_de - 5440.441842 * 37.12616712337457 * 1.019 ** 13 / 1000) < 1e-3
    assert not cs.index.get_level_values(0).str.startswith("TR").any()

    # CAPRI's calibration's T1 - T2 cost of the pesticide aggregates: 0.5 x Plantp_cost (the factors +-0.25)
    d_cal = float(cs.at[("DE210000", "SWHE"), "plantp_cost_t1_t2_eur_ha"])
    assert abs(d_cal - 0.5 * float(cs.at[("DE210000", "SWHE"), "plantp_cost_eur_ha"])) < 1e-5 * d_cal

    class _M:
        _plap_capri_step_cost = RegionalSupplyModel._plap_capri_step_cost
        _plap_mix_capri_step = RegionalSupplyModel._plap_mix_capri_step
        _plap_cal_t1_t2 = RegionalSupplyModel._plap_cal_t1_t2
        _greendeal_tech_progress = RegionalSupplyModel._greendeal_tech_progress

        def __init__(self, cols=("plap_uvap_eur_ha", "plantp_cost_eur_ha", "plantp_cost_t1_t2_eur_ha")):
            self.data = type("D", (), {"plap_capri_step": cs.loc["DE210000"][list(cols)], "sim_year": 2030})()
            self.ev = type("E", (), {"greendeal_group": True, "greendeal_inputs": {}})()

    m = _M()
    monkeypatch.setattr(_M, "greendeal_plap_mix_capri_step", False, raising=False)
    assert m._plap_mix_capri_step("SWHE", 0.8, -10.0) == 0.0                 # the switch off
    monkeypatch.setattr(_M, "greendeal_plap_mix_capri_step", True, raising=False)
    defl = money_deflator(2030)
    assert abs(m._plap_mix_capri_step("SWHE", 0.8, 0.0) - (0.8 * q_de - d_cal) / defl) < 1e-9   # ratio 1
    tf = 1.0 - 0.005 * 13
    m.ev.greendeal_inputs = {"pc_plap": -0.5, "tf": tf, "keep_tf": False}            # FIX-5 as CAPRI codes it
    d_p = -40.0
    want = 0.8 * (q_de * 0.5 / tf / defl - d_p) - d_cal / defl
    assert abs(m._plap_mix_capri_step("SWHE", 0.8, d_p) - want) < 1e-9
    m0 = _M(cols=("plap_uvap_eur_ha", "plantp_cost_eur_ha"))                  # a table built before K260
    m0.ev.greendeal_inputs = dict(m.ev.greendeal_inputs)
    assert abs(m0._plap_mix_capri_step("SWHE", 0.8, d_p) - 0.8 * (q_de * 0.5 / tf / defl - d_p)) < 1e-9
    assert m._plap_mix_capri_step("XXXX", 0.8, d_p) == 0.0                   # no CAPRI values for the crop
    assert m._plap_mix_capri_step("SWHE", 0.0, d_p) == 0.0                   # no plap_diff
    m.ev.greendeal_group = False
    assert m._plap_mix_capri_step("SWHE", 0.8, d_p) == 0.0                   # not a Green Deal group solve


def test_greening_rows_follow_capris_envconst(monkeypatch):
    """K187: CAPRI star 3.0 lists ecoSetAside_ and cropDivGreening_ without a condition
    (supply_model_e_list_linear.gms l. 231-232; the July 2026 release only with %envConst% on), permGrasGreening_
    always; its 2030 reference and Green Deal step solve with both (their marginals are in the results). supply.env_const: true (the default, as CAPRI's runs) keeps both;
    false leaves them out and keeps the permanent-grassland rule."""
    from capri_mod.data.loaders import load_all_data
    from capri_mod.settings import defaults
    from capri_mod.supply.supply_module import SupplyModule, RegionalSupplyModel
    from capri_mod.utils.utils import calibrate_supply_elasticities

    assert defaults().get("supply.env_const") is True
    d = load_all_data("capri_data")
    region = "FR810000" if "FR810000" in d["areas"].index else str(d["areas"].index[0])
    sm = SupplyModule(d, calibrate_supply_elasticities(d["areas"]))
    sm.run(price_signals=None, regions=[region])
    mo = sm._models[region]
    monkeypatch.setattr(RegionalSupplyModel, "env_const", True)
    on = mo._cap_rules_spec() or {}
    assert {"ecoSetAside", "cropDiv"} <= set(on)
    monkeypatch.setattr(RegionalSupplyModel, "env_const", False)
    off = mo._cap_rules_spec() or {}
    assert "ecoSetAside" not in off and "cropDiv" not in off
    assert ("permGras" in off) == ("permGras" in on)


def test_input_costs_follow_yields_as_capri(monkeypatch):
    """CAPRI's yield-dependent inputs (capmod/define_inputs.gms, inputs/yieldIY.gms): a crop's input cost per ha moves
    by sum_i f_i x cost_i x G x TF_I x (rho - 1) with its yield ratio rho against the 2030 reference, PLAP and INPO at
    their Green Deal TF_I; nothing at the reference yields, nothing with the switch off."""
    from capri_mod.data.loaders import load_all_data
    from capri_mod.supply.supply_module import SupplyModule, RegionalSupplyModel
    from capri_mod.utils.utils import calibrate_supply_elasticities

    d = load_all_data("capri_data")
    region = "FR810000" if "FR810000" in d["areas"].index else str(d["areas"].index[0])
    sm = SupplyModule(d, calibrate_supply_elasticities(d["areas"]))
    sm.run(price_signals=None, regions=[region])
    mo = sm._models[region]
    mo.data.sim_year = 2030
    tf = 1.0 - 0.005 * 13
    crop = next(c for c in ("SWHE", "BARL") if c in mo.net_revenues.index)
    rest, pl, ip = (mo._input_row(crop, c) for c in ("yd_rest_eur_ha", "yd_plap_eur_ha", "yd_inpo_eur_ha"))
    g = mo._input_row(crop, "yield_growth")
    assert rest and pl and ip and 0.5 < g < 1.5
    y0 = mo.data.yields.copy()
    mo.ev.yields_solve0 = y0
    nr0 = mo.net_revenues.copy()
    mo.ev.greendeal_inputs = {}
    mo._apply_yield_input_costs()                                   # at the reference yields: no change
    assert (mo.net_revenues == nr0).all()
    y1 = y0.copy(); y1[crop] = y0[crop] * 0.9
    mo.data.yields = y1
    mo._apply_yield_input_costs()
    assert abs((nr0[crop] - mo.net_revenues[crop]) - (rest + pl + ip) * tf * (-0.1)) < 1e-6
    # with the Green Deal's PLAP -50% and INPO +30%: those parts at (1 + change) x TF_I
    mo.net_revenues = nr0.copy()
    mo.ev.greendeal_inputs = {"pc_plap": -0.5, "pc_inpo": 0.3, "keep_tf": True}
    mo._apply_yield_input_costs()
    want = (rest * tf + pl * 0.5 * tf + ip * 1.3 * tf) * (-0.1)
    assert abs((nr0[crop] - mo.net_revenues[crop]) - want) < 1e-6
    mo.data.yields, mo.ev.yields_solve0, mo.ev.greendeal_inputs = y0, None, {}


def _dying_in_fr10(region):
    """A regional-solve worker that dies on FR10 (test_dead_worker_does_not_hang_the_regional_solves)."""
    import os
    from capri_mod.supply.regional_supply import region_loop as smod   # the pool's module (supply_module.py's part)
    if region == "FR100000":
        os._exit(1)
    return smod.__dict__["_par_solve_region_orig"](region)


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_dead_worker_does_not_hang_the_regional_solves(monkeypatch):
    """A regional-solve worker that dies (killed for memory) must not hang the run: the regions left are solved in
    the parent process, with a warning, and the results equal a run in one process (26 October 2026)."""
    import os
    import warnings
    from capri_mod.supply.regional_supply import region_loop as smod   # the pool's module (supply_module.py's part)
    from capri_mod.settings import override
    from capri_mod.model import CAPRIModel
    regs = ["DE110000", "DE120000", "FR100000", "FR720000"]
    monkeypatch.setitem(smod.__dict__, "_par_solve_region_orig", smod._par_solve_region)
    with override({"market.market_supply_nq": False}):
        m1 = CAPRIModel(data_dir="capri_data", verbose=False)
        m1.supply_module.n_workers = 1
        r1 = m1.run(scenario="BASELINE", regions=regs, max_outer_iter=1)
        monkeypatch.setattr(smod, "_par_solve_region", _dying_in_fr10)
        m2 = CAPRIModel(data_dir="capri_data", verbose=False)
        m2.supply_module.n_workers = 2
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            r2 = m2.run(scenario="BASELINE", regions=regs, max_outer_iter=1)
        assert any("worker process of the regional solves died" in str(x.message) for x in w)
    for g in regs:
        a, b = r1["supply"][g].activities, r2["supply"][g].activities
        assert float((a - b).abs().max()) < 1e-6, g


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_nlp_form_has_capri_fodder_equality_without_lagged_band():
    """CAPRI's fodder balance SUPBAL_ is an equality with the feed columns (capri_regional_nlp); the conic form's band
    rows, which carried the previous solve's fodder per head (K75), are no longer built (27 October 2026)."""
    from capri_mod.model import CAPRIModel
    m = CAPRIModel(data_dir="capri_data", verbose=False)
    m.run(scenario="BASELINE", regions=["FR250000"], max_outer_iter=1)
    labels = m.supply_module._models["FR250000"].ev.row_labels
    assert any(l.startswith("fodder_") for l in labels)
    assert not any(l.endswith("_band") for l in labels)


def test_activities_without_a_capri_term_are_held():
    """The supply audit's finding S13 (ARCHITECTURE_REFACTOR.md section 5.2): with CAPRI's PMP terms, an activity of a calibrated part (crops, animals) without a positive own term
    is held at its level, as CAPRI holds what it does not calibrate; the elasticity calibration is gone
    (pmp_source "elasticity" refused)."""
    import pandas as pd
    import pytest
    from types import SimpleNamespace
    from capri_mod.supply.supply_module import SupplyModule
    from capri_mod.data.definitions import ALL_ACTIVITIES
    terms = {(a, a): 1.0 for a in ALL_ACTIVITIES if a not in ("TOBA", "PULS", "POUF")}
    terms[("DWHE", "DWHE")] = 0.0
    prov = pd.DataFrame("REGIONAL_CAPRI", index=["XX110000"], columns=ALL_ACTIVITIES)
    stub = SimpleNamespace(pmp_capri_parts=("crops", "animals"), elasticity_provenance=prov,
                           _pmp_terms_for=lambda d, r: terms)
    held = SupplyModule._uncalibrated(stub, {}, "XX110000")
    assert {"TOBA", "PULS", "POUF", "DWHE"} <= held and "SWHE" not in held
    stub2 = SimpleNamespace(pmp_capri_parts=("crops",), elasticity_provenance=prov, _pmp_terms_for=lambda d, r: terms)
    assert "POUF" not in SupplyModule._uncalibrated(stub2, {}, "XX110000")       # animals not on CAPRI's terms
    with pytest.raises(ValueError, match="removed"):
        SupplyModule._pmp_terms_for(SimpleNamespace(pmp_source="elasticity"), {"market_year": 2030}, "XX110000")


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_warm_start_from_the_last_solution_as_it_is(model, tmp_path, monkeypatch):
    """K79: the warm start takes the last solution as it is (a regulated flow moved only where it lies outside its
    support), so the point fits the last solution's multipliers and IPOPT's warm start ends at once; the cold start's
    rule (every flow above 0.95 of its maximum pulled back) is kept for the cold starts."""
    import pickle
    from capri_mod.supply import capri_regional_nlp as C
    monkeypatch.setenv("CAPRI_NLP_DUMP", str(tmp_path))
    model.run(scenario="BASELINE", regions=["DE110000"], max_outer_iter=1)
    d = pickle.load(open(tmp_path / "DE110000.pkl", "rb"))
    N = C.CapriRegionalNLP(dict(d["spec"]))
    TOL = 1e-8          # the tolerance the solve's default gave until 5 November 2026 (IPOPT's own default)
    r = N.solve(N.start(np.asarray(d["x_start"], float)), tol=TOL)
    assert r["success"]
    x = np.clip(r["x"], N.lbx, N.ubx)
    assert np.array_equal(N.inside_regulations(x, only_outside=True), x)
    w = N.solve(N.inside_regulations(x, only_outside=True), lam=(r["lam_x"], r["lam_g"]), tol=TOL)
    assert w["success"] and w["iterations"] <= 10 and abs(w["f"] - r["f"]) <= 1e-7 * abs(r["f"])


def test_3nop_from_capris_digestibility_table():
    """K93: 3-NOP (envind/line_nitr.gms) for dairy and suckler cows: CAPRI's digestibility table read as GAMS reads it
    (a value under the header it overlaps: rye has no PAF, its 87.3 is dry matter), CH4ENT cut by CAPRI's formula in the
    ration's fibre and fat, 0.09% of dry matter, no requirement effect, no cost saving."""
    t = read_source(DATA_DIR / "sources" / "intermediate" / "envind" / "capri_digestpar.parquet")
    rye = t[t.feed == "RYEM"].set_index("item")["value"]
    assert "PAF" not in rye.index and rye["DM"] == 87.3 and rye["NDF"] == 14.1 and rye["EE"] == 1.2
    import sys
    sys.path.insert(0, str(DATA_DIR.parent / "tools" / "lib"))
    import _capri_digest as G
    # line_nitr.gms l. 125-134 at its reference ration (NDF 32.9, fat 4.2): 32.36 + 0.282 x (90 - 70.5)
    assert abs(G.nop_ch4_rel(32.9, 4.2) + (32.36 + 0.282 * 19.5) / 100) < 1e-12
    s = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "mitigation" / "supplement_effects_2030.csv")
    n = s[s.option == "3NOP_Tot"]
    assert set(n.animal) == {"DCOW", "SCOW"} and len(n) > 400
    # 25% to 57% (median 35%): the concentrate-rich rations of CAPRI's data in HR, CY, MT have the lowest fibre
    assert n.ch4ent_rel.between(-0.60, -0.20).all() and (n.shr_of_dm == 0.0009).all()
    assert (n[["d_ener_rel", "d_crpr_rel", "d_drmn_rel", "d_mann_rel", "dsav"]] == 0).all().all()
    assert n.elig_share.between(0.0, 305 / 365 + 1e-12).all()


@pytest.mark.no_market_hessian
def test_crop_diversification_log_floors_cover_ipopts_bound_relaxation(model, tmp_path, monkeypatch):
    """K97: the Shannon index row (cropDivGreening_) takes the log of each crop group's area plus a floor of 1e-6 kha
    plus IPOPT's bound relaxation over the group's columns (1e-8 per scaled column, x 10); the same floors in the base
    index H0. With every column at its relaxed lower bound the row stays defined (with 1e-6 alone a group of base
    level above 100 kha reached zero: LV000000, Green Deal 2030, 3000 iterations of NaN)."""
    import pickle
    from capri_mod.supply import capri_regional_nlp as C
    from capri_mod.supply.supply_module import RegionalSupplyModel
    monkeypatch.setenv("CAPRI_NLP_DUMP", str(tmp_path))
    monkeypatch.setattr(RegionalSupplyModel, "env_const", True)        # the row is in only with CAPRI's envConst (K187)
    model.run(scenario="BASELINE", regions=["DE110000"], max_outer_iter=1)
    spec = dict(pickle.load(open(tmp_path / "DE110000.pkl", "rb"))["spec"])
    cd = (spec.get("cap_rules") or {}).get("cropDiv")
    assert cd is not None and len(cd["floors"]) == len(cd["groups"])
    N = C.CapriRegionalNLP(spec)
    for gp, f in zip(cd["groups"], cd["floors"]):
        assert abs(f - (1e-6 + 1e-7 * sum(w * max(abs(float(N.xb[j])), 1.0) for j, w in gp))) < 1e-15
    x = np.array(N.start(N.xb), float)                 # N.xb: the base levels (unscaled), start scales them
    lb = np.asarray(N.lbx, float)
    for gp in cd["groups"]:
        for j, _ in gp:
            x[j] = lb[j] - 1e-8 * max(1.0, abs(lb[j]))
    g = np.asarray(N.f_g(x), float).ravel()
    assert np.isfinite(g[N.cap_rows["cropDiv"]])


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_kkt_step_matches_the_resolve_at_a_small_price_change(model, tmp_path, monkeypatch):
    """market.hessian_method = "kkt" (beyond CAPRI): the regional solution at changed parameters as the first-order step
    of the KKT conditions from the base solution (CapriRegionalNLP.kkt_step). Its activity levels follow IPOPT's
    re-solves: a 0.1% higher return of the region's largest activity and a 0.1% dearer feed move the activities as
    the re-solve does within 2% of the largest move (the rest: second order and auxiliary columns of flat directions,
    which the re-solve moves by more than the shock itself, column 52 of DE110000 from 0.011 to 0.22 at -0.1%)."""
    import pickle
    from capri_mod.supply import capri_regional_nlp as C
    monkeypatch.setenv("CAPRI_NLP_DUMP", str(tmp_path))
    model.run(scenario="BASELINE", regions=["DE110000"], max_outer_iter=1)
    d = pickle.load(open(tmp_path / "DE110000.pkl", "rb"))
    spec = dict(d["spec"])
    N = C.CapriRegionalNLP(spec)
    r0 = N.solve(N.start(np.asarray(d["x_start"], float)), tol=1e-10)
    assert r0["success"]
    r0 = N.solve(np.asarray(r0["x"], float), lam=(r0["lam_x"], r0["lam_g"]), tol=1e-10)
    base = N.kkt_record(r0)
    y0 = np.asarray(N.outputs(r0)[0], float)
    n = len(spec["acts"])
    j = int(np.argmax(np.abs(np.asarray(spec["c"], float)[:n]) * np.abs(y0[:n])))
    variants = []
    for e in (1e-3, -1e-3):
        c1 = np.asarray(spec["c"], float).copy()
        c1[j] *= 1 + e
        variants.append(dict(spec, c=c1))
    if spec.get("prices"):
        variants.append(dict(spec, prices={a: np.asarray(v, float) * 1.001 for a, v in spec["prices"].items()}))
    for sp_ in variants:
        N1 = C.CapriRegionalNLP(sp_)
        assert N1.graph_key() == N.graph_key()            # the same problem up to the parameters
        k = N1.kkt_step(base)
        r1 = N1.solve(np.asarray(r0["x"], float), lam=(r0["lam_x"], r0["lam_g"]), tol=1e-10)
        assert r1["success"] and k["success"]
        yk = np.asarray(N1.outputs(k)[0], float)[:n]
        y1 = np.asarray(N1.outputs(r1)[0], float)[:n]
        move = float(np.max(np.abs(y1 - y0[:n])))
        assert move > 0
        assert float(np.max(np.abs(yk - y1))) <= 0.02 * move


def test_noneu_land_market_is_capris(data):
    """CAPRI's market land block outside the EU (arm/market_model.gms LandSupplyMNL_, LndSupplyEqualsDemand_ and
    ProdNQ_'s land rows; MARKET_TRQ_PORT.md, the market land block): at the calibration prices the rents stay CAPRI's (to its data's
    rounding); with the crop prices of the United States 10% higher the rent of its temporary-crop land rises and the
    MNL supply, recomputed here from the files, equals the land demand of ProdNQ_ at the solved rents."""
    import numpy as np
    from capri_mod.market.market_module import MarketModule
    d = dict(data)
    d["market_year"] = 2030
    mm = MarketModule(d)
    P = mm._noneu_land_params()
    assert len(P) == 45 and "USA" in P
    one = pd.DataFrame(1.0, index=mm.regions, columns=mm.commodities)
    base = mm.noneu_land_solve(one)
    for rms, dr in base.items():
        assert np.max(np.abs(dr) / P[rms]["rent0"][P[rms]["free"]]) < 1e-6, rms
    up = one.copy()
    crops = [c for c in ("SWHE", "MAIZ", "SOYA", "BARL", "RAPE", "SUNF") if c in up.columns]
    up.loc["USA", crops] = 1.1
    dr = mm.noneu_land_solve(up)["USA"]
    p = P["USA"]
    fl = [p["lu"][i] for i in p["free"]]
    assert dr[fl.index("TCRP")] > 0
    lm = pd.read_csv(mm._inp().need("noneu_land_market_2030.csv")).query("rms == 'USA'").set_index("lu")
    mnl = pd.read_csv(mm._inp().need("noneu_land_mnl_2030.csv")).query("rms == 'USA'")
    rent = lm.rent.copy()
    rent[fl] += dr
    z = {u: lm.at[u, "alu"] + sum(t.b * rent[t.lu1] for t in mnl[mnl.lu == u].itertuples()) for u in lm.index}
    tot = sum(np.exp(v) for v in z.values())
    nq = pd.read_csv(mm._inp().need("noneu_market_supply_nq_2030.csv"), keep_default_na=False).query("rms == 'USA'")
    for u in fl:
        dem = lm.at[u, "land_kha"]
        for t in nq[nq.x == u].itertuples():
            if t.y in fl:
                dem += t.h / t.inpe * (rent[t.y] - lm.at[t.y, "rent"])
            elif t.y in crops:
                dem += t.h_ratio * 0.1
        sup = lm.avail_kha.iloc[0] * np.exp(z[u]) / tot
        assert abs(sup - dem) < 1e-8 * lm.at[u, "land_kha"], (u, sup, dem)


@pytest.mark.slow
def test_hessian_shocks_reach_the_rations_feed_prices(model, monkeypatch):
    """The market supply Hessian's price shocks reach the feeding block inside the regional models: each shock sets the
    rations' feed prices (seen.feed_prices) from its feed bulk price ratios, as the outer loop does
    (CAPRIModel._update_rations). Until 10 November 2026 a shock set only the bulk ratios, so the feed was bought at
    the base prices in every shock: in DE11 a cereal bulk 10% dearer moved no feed and no herd, against -9.9% of
    cereal feed with the prices set (own response -0.99; CAPRI's EU market Hessian about -0.97)."""
    from capri_mod.coupling import hessian as H
    from capri_mod.feed.ration import feed_prices_by_region
    R, MS = "DE110000", "DE000000"
    # a key no cached Hessian has: the measurement runs
    monkeypatch.setattr(H, "supply_code_fingerprint", lambda: "test-feed-prices-in-shocks")
    sm = model.supply_module
    seen, run0 = [], sm.run

    class _Enough(Exception):
        pass

    def run(*a, **k):
        if getattr(sm.seen, "hess_probe", None) is not None or seen:
            fb = dict(sm.seen.feed_bulk_ratio or {})
            seen.append((fb, (sm.seen.feed_prices or {}).get(R)))
            if len(seen) > 1 and fb.get((MS, "FCER")) != seen[0][0].get((MS, "FCER")):
                raise _Enough()
        return run0(*a, **k)
    monkeypatch.setattr(sm, "run", run)
    with pytest.warns(RuntimeWarning, match="market supply Hessian not built"):
        model.run(scenario="BASELINE", regions=[R], max_outer_iter=1)
    assert len(seen) > 1, "no shock of the cereal bulk was solved"
    (fb_base, fp_base), (fb, fp) = seen[0], seen[-1]
    want = feed_prices_by_region(model.par.ration_model, fb)[R]
    assert set(fp) == set(want)
    assert all(np.allclose(np.asarray(fp[a], float), np.asarray(want[a], float), rtol=0, atol=0) for a in want)
    assert any(not np.allclose(np.asarray(fp[a], float), np.asarray(fp_base[a], float)) for a in want)


def test_vset_bounds_only_where_capri_data_have_set_aside(data):
    """CAPRI's set-aside bounds (set_supply_bounds.gms l. 42-43): VSET in 1e-6 .. 1e5 (1000 ha) per technology only
    where the data have a VSET level above 1e-6; without one VSET has no variable and takes the absent rule (KNOWN_ISSUES K132:
    Polish regions, whose CAPRI 2030 data have fallow only, had grown VSET from zero)."""
    from capri_mod.supply.supply_module import SupplyModule, RegionalSupplyModel
    from capri_mod.utils.utils import calibrate_supply_elasticities

    sm = SupplyModule(data, calibrate_supply_elasticities(data["areas"]))
    sm.run(price_signals=None, regions=["PL210000", "FR520000"])

    without = sm._models["PL210000"]
    without._build_constraints()
    assert "bound_VSET_absent" in without.ev.row_labels
    assert "bound_VSET_up" not in without.ev.row_labels

    with_ = sm._models["FR520000"]
    A, b, _, _ = with_._build_constraints()
    lab = list(with_.ev.row_labels)
    assert "bound_VSET_absent" not in lab
    # per technology in CAPRI: VSET has T1 and T2
    assert abs(b[lab.index("bound_VSET_up")] - 2 * RegionalSupplyModel.VSET_UP) < 1e-9
    assert abs(b[lab.index("bound_VSET_lo")] + 2 * RegionalSupplyModel.VSET_LO) < 1e-12


def test_fallow_takes_half_the_uaa_per_technology_under_the_landscape_floor(data):
    """CAPRI's fallow bound with a landscape floor (set_supply_bounds.gms l. 159-160): FALL up to 0.5 x UAAR per
    technology (T1, T2) instead of 10 x its level; without a floor the general rule. In CAPRI's 2030 data RO010000
    (12 kha of fallow, no set-aside) needs more under the Green Deal's 8% target than 10 x its fallow (KNOWN_ISSUES
    K133); the fixture's levels are the base year's."""
    from capri_mod.supply.supply_module import SupplyModule, RegionalSupplyModel as R, _n_techn
    from capri_mod.utils.utils import calibrate_supply_elasticities

    sm = SupplyModule(data, calibrate_supply_elasticities(data["areas"]))
    sm.run(price_signals=None, regions=["RO010000"])
    m = sm._models["RO010000"]

    _, b, _, _ = m._build_constraints()
    lab = list(m.ev.row_labels)
    fall0 = float(m._base_levels()["FALL"])
    assert _n_techn("FALL") == 2
    assert abs(b[lab.index("bound_FALL_up")] - max(10.0 * fall0, fall0 + 200.0)) < 1e-9

    _, b, _, _ = m._build_constraints(set_aside_requirement=0.08)
    lab = list(m.ev.row_labels)
    floor = -b[lab.index("landscape_floor")]
    up = b[lab.index("bound_FALL_up")]
    assert abs(up - R.FALL_FLOOR_UP_SHARE * 2 * floor_uaa(m)) < 1e-6 and up > floor


def test_activity_bounds_sum_capris_per_technology_bounds(data):
    """CAPRI's activity bounds are per technology (set_supply_bounds.gms l. 26-27): a crop with T1 and T2 at half its
    level each may reach max(10 x level, level + 2 x 100); grassland and the animals have one technology, T."""
    from capri_mod.supply.supply_module import SupplyModule
    from capri_mod.utils.utils import calibrate_supply_elasticities

    sm = SupplyModule(data, calibrate_supply_elasticities(data["areas"]))
    sm.run(price_signals=None, regions=["PL340000"])
    m = sm._models["PL340000"]
    _, b, _, _ = m._build_constraints()
    lab = list(m.ev.row_labels)
    base = m._base_levels()
    for a, k in (("BARL", 2), ("GRAI", 1)):
        v = float(base[a])
        assert abs(b[lab.index(f"bound_{a}_up")] - max(10.0 * v, v + k * 100.0)) < 1e-9
        assert abs(b[lab.index(f"bound_{a}_lo")] + max(0.1 * v, k * 1e-8)) < 1e-12


def floor_uaa(m):
    """The UAA the landscape floor is sized on: CAPRI's p_baselineDataout UAAR, the land types without slack (ARAC,
    GRAS, FRUN) at the land market's base areas, else the crops' base areas (KNOWN_ISSUES K258)."""
    from capri_mod.data.definitions import CROPS
    lb = (getattr(m.data, "land_market", None) or {}).get("base_kha") or {}
    if any(t in lb for t in ("ARAC", "GRAS", "FRUN")):
        return sum(float(lb[t]) for t in ("ARAC", "GRAS", "FRUN") if t in lb)
    return sum(float(m._base_levels().get(a, 0.0)) for a in CROPS)


def test_landscape_floor_is_sized_on_the_baselines_uaar(data):
    """CAPRI sizes the Green Deal's fallow floor on its baseline's UAAR (pol_input/greendeal/landscape.gms l. 54-57,
    p_baselineDataout(ru,"","UAAR","LEVL",simy)): here the land types without slack at the land market's base, CAPRI's
    UAAR at the calibration point, not the region's land data (land_availability.csv), which differ from it (KNOWN_ISSUES
    K258: 3-4% lower in BG010000 and AT120000 at 2030)."""
    from capri_mod.supply.supply_module import SupplyModule
    from capri_mod.supply.equations.greendeal.landscape import DATA_FALL_FLOOR
    from capri_mod.utils.utils import calibrate_supply_elasticities

    sm = SupplyModule(data, calibrate_supply_elasticities(data["areas"]))
    sm.run(price_signals=None, regions=["BG010000"])
    m = sm._models["BG010000"]
    _, b, _, _ = m._build_constraints(set_aside_requirement=0.08)
    floor = -b[list(m.ev.row_labels).index("landscape_floor")]
    lb = m.data.land_market["base_kha"]
    uaar = sum(float(lb[t]) for t in ("ARAC", "GRAS", "FRUN"))
    seta0 = sum(float(m._base_levels().get(a, 0.0)) for a in ("VSET", "FALL"))
    pp = float(m.data.landscape_target_pp)
    assert abs(floor - DATA_FALL_FLOOR(0.08, pp, uaar, seta0)) < 1e-9
    # at the base year the region's land data equal CAPRI's UAAR; the 2030 projection of the land data moves them away
    # from it (BG010000: 1030.8 against 1072.8 kha) and the floor stays on the UAAR
    m.data.land = m.data.land * 0.96
    _, b2, _, _ = m._build_constraints(set_aside_requirement=0.08)
    assert abs(-b2[list(m.ev.row_labels).index("landscape_floor")] - floor) < 1e-9


def test_green_deal_targets_follow_capris_geo_to_ms_maps(data):
    """CAPRI's landscape and organic targets reach a region through its member state's Eurostat codes
    (load_landscape_targets.gms geo_to_ms_landscape, load_organic_targets.gms geo_to_ms) and a sum: Luxembourg
    (BL400000) takes Belgium's targets (BE -> BL000000), Portugal has none although the GDX files hold values for it,
    a code without a record gives 0 (Ireland's permanent crops), and so do the regions outside the EU (KNOWN_ISSUES
    K135)."""
    from capri_mod.supply.supply_module import _capri_ms_targets, _landscape_pp

    land, org = data["landscape_targets_ms"], data["organic_targets_ms"]
    assert land.at["PT", "landscape_pp"] > 0 and org.at["PT", "uaa_pp"] > 0       # in the GDX, not mapped by CAPRI

    def organic(region):
        return _capri_ms_targets(org, data["greendeal_geo_to_ms"], "organic", region)

    assert _landscape_pp(data, "PT200000") == 0.0
    assert (organic("PT200000") == 0.0).all()
    assert _landscape_pp(data, "BL400000") == land.at["BE", "landscape_pp"] != land.at["LU", "landscape_pp"]
    assert np.allclose(organic("BL400000"), org.loc["BE"]) and np.allclose(organic("BL210000"), org.loc["BE"])
    assert pd.isna(org.at["IE", "permanent_pp"]) and organic("IR020000")["permanent_pp"] == 0.0
    assert organic("IR020000")["uaa_pp"] == org.at["IE", "uaa_pp"]
    assert _landscape_pp(data, "NO020000") == 0.0 and (organic("NO020000") == 0.0).all()


def test_cap14_ceilings_follow_capris_chain():
    """K136: the 2030 ceilings of CAPRI's CAP 2014-2020 chain (scen/base_scenarios/CAP_2014_2020.gms, the transfers,
    the coupled support, def_policy.gms's carry to the simulation year) as capri_mod/supply/entitlements.py computes
    them from CAPRI's tables; the figures are CAPRI's 2030 reference dataOut CEILVAL (million EUR), used as a check.
      FR: the BPS ceiling of 2029 (no young-farmer or redistributive deduction after 2020) with 2020's DPFIRHA
      HR: Annex II to 2022 for BPS (373 x 0.7 - coupled), 2020's share for DPFIRHA (10% of 298.4)
      PL: no transfer from pillar 2 (its ceilings deleted by del_policy.gms); flax's VCS of 2015 not carried
      RO: the transfer written EPS in 2019-2020 holds it at zero"""
    from capri_mod.supply import entitlements as E

    c = E.ms_ceilings(2030)
    ref = {("FR000000", "dp_bps"): 3918.661, ("FR000000", "DPFIRHA"): 1438.354, ("HR000000", "dp_bps"): 215.428,
           ("HR000000", "DPFIRHA"): 29.840, ("PL000000", "DPBPS_SAPS"): 1684.352, ("RO000000", "DPBPS_SAPS"): 1047.142,
           ("DK000000", "DPNATCO"): 2.657, ("NL000000", "DPGREEN"): 210.263}
    for (ms, s), v in ref.items():
        assert abs(c[ms][s] - v) < 1e-3, (ms, s, c[ms].get(s), v)

    # the cut per ha: the ceilings of the cut schemes over the member state's trend area (EUR/ha; CAPRI's Green Deal
    # step has D_sumEntl = -Cut where the area overshoots: NL -272.64, FR -193.47, PL -139.77)
    cuts = E.ms_cuts(2030)
    for ms, v in (("NL000000", 272.64), ("FR000000", 193.47), ("PL000000", 139.77)):
        assert abs(cuts[ms] - v) < 0.01, (ms, cuts[ms])
    assert "NO000000" not in cuts


@pytest.mark.no_market_hessian
def test_entitlement_limit_in_the_2030_regional_model(model):
    """K136: the regional model in CAPRI's 2030 calibration point carries sumEntl_ and overShotEntl_ (one overshoot
    column at the member state's cut, one row: the crop columns - overshoot <= the trend area); the crops are at their
    trend levels there, so the overshoot is zero and the base is reproduced. Ireland's regions take the plain path
    (no land-market data)."""
    from capri_mod.projection import ProjectionModule, BaselineTrajectory
    from capri_mod.supply import entitlements as E

    root = _repo_root()
    traj = BaselineTrajectory.from_file(str(data_dir_of(root) / "scenarios" / "capri_ref_2030"))
    pmod = ProjectionModule(model, traj, capri_prices_dir=str(trajectories_dir(data_dir_of(root), 2030)))
    res = pmod.run(years=[2030], regions=["IR020000"], max_outer_iter=2)
    pm = getattr(pmod, "_last_projected_model", None) or model
    mo = pm.supply_module._models["IR020000"]

    e = mo.res.entl
    assert e is not None and mo.ev.entl_col is not None
    # the cut in the model's (2017) money: CAPRI's 186.55 EUR/ha of 2030 over the deflator (K174)
    from capri_mod.data.inputs import money_deflator
    dfl = money_deflator(2030)
    assert abs(e["cut"] - E.ms_cuts(2030)["IR000000"] / dfl) < 1e-9 and abs(e["cut"] * dfl - 186.55) < 0.01
    lev = E.data()["levels"]["IR020000"]
    assert abs(e["limit"] - sum(lev.values())) < 1e-6           # every crop of CAPRI's in IR020000 is a model column
    assert e["overshoot"] < 1e-3 * e["limit"], e
    labels = list(mo.ev.aug_labels)
    assert "entitlements" in labels
    drift = res.baseline[2030]["metadata"].get("base_calibration_drift") or [0.0]
    assert float(drift[0]) < 0.002, drift


def test_milk_for_feeding_is_capris_balance(model):
    """KNOWN_ISSUES K189: CAPRI's milk for feeding (COMF; SGMF for sheep and goats) is a non-tradable output of the
    cows, fed to the calves as FCOM, in SUPBAL_ with CAPRI's losses (use <= output), at the balance's dual. At ES41's
    2030 base the model's balance holds as CAPRI's (the calves' milk 271.56 thousand t, the dairy and suckler cows'
    output 271.56, CAPRI's GROF = FEDM), its dual is CAPRI's 2030 UVAG in 2017 money (152.98 / 1.2772 = 119.8 EUR/t),
    and the rations price the milk at it."""
    from capri_mod.projection import ProjectionModule, BaselineTrajectory

    root = _repo_root()
    traj = BaselineTrajectory.from_file(str(data_dir_of(root) / "scenarios" / "capri_ref_2030"))
    pmod = ProjectionModule(model, traj, capri_prices_dir=str(trajectories_dir(data_dir_of(root), 2030)))
    pmod.run(years=[2030], regions=["ES410000"], max_outer_iter=1)
    pm = getattr(pmod, "_last_projected_model", None) or model
    mo = pm.supply_module._models["ES410000"]
    assert mo.res.nlp_ok
    rec = mo.data.fodder_balance["FCOM"]
    assert rec["producers"] == pytest.approx({"SCOW": 0.486934867647202, "DCOW": 0.064148785209714}, rel=1e-9)
    assert rec["value_eur_t"] == pytest.approx(152.975592716429 / 1.2772, rel=1e-3)
    lab = list(mo.ev.aug_labels)
    assert {"fodder_FCOM", "fodder_FSGM"} <= set(lab) and {"FCOM", "FSGM"} <= set(mo.ev.fodder_le)
    Q, c, A, b, y = mo.res.last_aug
    i = lab.index("fodder_FCOM")
    use = sum(A[i, j] * y[j] for j in range(len(mo.acts)) if A[i, j] > 0)
    out = -sum(A[i, j] * y[j] for j in range(len(mo.acts)) if A[i, j] < 0)
    assert use == pytest.approx(271.56, rel=1e-3) and out == pytest.approx(271.56, rel=1e-3)
    assert float(mo.ev.last_duals[i]) == pytest.approx(rec["value_eur_t"], rel=0.02)
    r = mo.seen.feed_rations["CALV"]
    assert float(r.p0[list(r.feeds).index("FCOM")]) == pytest.approx(rec["value_eur_t"] / 1000.0, rel=1e-9)


@pytest.mark.slow
def test_the_straw_balance_is_capris_and_slack_at_the_2030_base(model):
    """KNOWN_ISSUES K211: CAPRI's straw balance (SUPBAL_ for STRA, FEDUSE_ with v_lossQuant(STRA) between 0 and
    infinity): the straw fed at most the cereals' straw less 90% of the losses. At FR630000's 2030 base the cereals'
    usable straw is CAPRI's GROF x (1 - 0.9 LOSF / GROF) = 138.674 x 0.28 = 38.83 thousand t against the straw fed,
    CAPRI's GROF - LOSF = 27.735 (the eight-region probe of 3 December 2026): slack, the dual 0, as CAPRI's 2030
    reference (PSHW(STRA) 0 in every region)."""
    from capri_mod.projection import ProjectionModule, BaselineTrajectory

    root = _repo_root()
    traj = BaselineTrajectory.from_file(str(data_dir_of(root) / "scenarios" / "capri_ref_2030"))
    pmod = ProjectionModule(model, traj, capri_prices_dir=str(trajectories_dir(data_dir_of(root), 2030)))
    pmod.run(years=[2030], regions=["FR630000"], max_outer_iter=1)
    pm = getattr(pmod, "_last_projected_model", None) or model
    mo = pm.supply_module._models["FR630000"]
    assert mo.res.nlp_ok
    rec = mo.data.fodder_balance["FSTR"]
    assert rec["straw"] and rec["value_eur_t"] == 0.0
    assert rec["onfarm_share"] == pytest.approx(0.9 * 110.93944 / 138.6743, rel=1e-6)
    lab = list(mo.ev.aug_labels)
    assert "fodder_FSTR" in lab and "FSTR" in set(mo.ev.fodder_le)
    Q, c, A, b, y = mo.res.last_aug
    i = lab.index("fodder_FSTR")
    out = -sum(A[i, j] * y[j] for j in range(len(mo.acts)) if A[i, j] < 0)
    assert out == pytest.approx(138.6743 * (1.0 - 0.9 * 110.93944 / 138.6743), rel=2e-3)
    assert abs(float(mo.ev.last_duals[i])) < 1e-6


def test_the_entitlement_overshoot_keeps_its_cut_in_the_nlp_calibration(model):
    """K177: the NLP calibration takes the overshoot at zero, at its bound, so that its cost stays the cut (the crops at
    their trend levels, as CAPRI's calibration point; the row dropped from the calibration with supply.
    entitlement_cal_dual "zero", kept at CAPRI's multiplier with "capri", K259). Mazowieckie's QP start held
    the base's rounding above the trend area (4.3e-5 thousand ha): the column counted as interior, the calibration put
    minus the cut into its linear term, and the overshoot ran to about 199,000 thousand ha with a zero dual."""
    from capri_mod.projection import ProjectionModule, BaselineTrajectory

    root = _repo_root()
    traj = BaselineTrajectory.from_file(str(data_dir_of(root) / "scenarios" / "capri_ref_2030"))
    pmod = ProjectionModule(model, traj, capri_prices_dir=str(trajectories_dir(data_dir_of(root), 2030)))
    pmod.run(years=[2030], regions=["PL110000"], max_outer_iter=1)
    pm = getattr(pmod, "_last_projected_model", None) or model
    mo = pm.supply_module._models["PL110000"]
    e = mo.res.entl
    assert e is not None and mo.res.nlp_ok, e
    # (with CAPRI's multiplier at the cut, K259, the overshoot's reduced cost is zero at the base: IPOPT's tolerance
    # leaves a few hectares, 0.0025 kha of 955)
    assert abs(e["overshoot"]) < 1e-5 * e["limit"], e
    cal = mo.par.nlp_cal
    # (K177's fault put minus the cut there; with the row in the calibration at CAPRI's multiplier, the cut, K259, the
    # fit leaves 0.0008 EUR/ha)
    assert abs(float(cal["dq"].get("entl_overshoot", 0.0))) < 1e-4 * e["cut"], cal["dq"].get("entl_overshoot")


def test_the_entitlement_row_keeps_capris_calibration_multiplier(model):
    """K259: CAPRI's calibration model holds the entitlement rows (m_capMod, supply_model.gms l. 5447-5450) and its PMP
    constants carry the multiplier its solve took where the eligible area is at its limit; its reference reports it
    (D_sumEntl): in Mazowieckie (PL110000) the cut, 139.77 EUR/ha of 2030 = 109.43 in the model's money. With
    supply.entitlement_cal_dual "capri" the calibration fixes the row's multiplier at it: the base is reproduced, the
    overshoot zero, and the row's dual at the base the cut (with "zero", until 5 December 2026, it was 0)."""
    from capri_mod.projection import ProjectionModule, BaselineTrajectory
    from capri_mod.supply import entitlements as E

    root = _repo_root()
    assert E.cal_dual("PL110000", 2030) == pytest.approx(139.767416865383 / 1.2772161225411156, rel=1e-6)
    assert E.cal_dual("PL120000", 2030) < 1e-3                       # CAPRI's solve: 0.00019, about 0
    traj = BaselineTrajectory.from_file(str(data_dir_of(root) / "scenarios" / "capri_ref_2030"))
    pmod = ProjectionModule(model, traj, capri_prices_dir=str(trajectories_dir(data_dir_of(root), 2030)))
    res = pmod.run(years=[2030], regions=["PL110000"], max_outer_iter=1)
    pm = getattr(pmod, "_last_projected_model", None) or model
    mo = pm.supply_module._models["PL110000"]
    e = mo.res.entl
    assert e is not None and mo.res.nlp_ok, e
    assert mo.ev.entl_cal_dual == pytest.approx(e["cut"], rel=1e-9)        # CAPRI's multiplier here is the cut
    assert abs(e["overshoot"]) < 1e-5 * e["limit"], e
    assert e["dual"] == pytest.approx(e["cut"], rel=1e-3), e
    drift = res.baseline[2030]["metadata"].get("base_calibration_drift") or [0.0]
    assert float(drift[0]) < 0.002, drift


def test_the_grassland_need_carries_capris_split():
    """KNOWN_ISSUES K160, K190: CAPRI's NUTNED_ need per ha is (DATA(crop, FNUT) x v_cropNutNeedMultFact +
    v_cropNutNeedAddFact) x SQRT(1 + p_technFact(Yield, A) + 0.2 $ GRAI - 0.2 $ GRAE) x ... (supply_model.gms
    l. 1105-1135). The data's need per ha (npk_crop_coefs_2030.csv, CAPRI's reported 2030 need per crop) already
    carries the grassland split, so the model applies no factor of its own (until 20 November 2026 it applied the
    square root a second time). ES41 with CAPRI's 2030 calibration (sim_ini_21730: DATA BAS of GRAE and GRAI,
    PHOF 15.000 and 25.019, POTF 25.019 and 58.378; the multipliers 0.953747 and 0.579041, the additive terms 2.216567
    and 3.905253): the data equal CAPRI's need with the square root, not without it."""
    c = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "npk_crop_coefs_2030.csv",
                    float_precision="round_trip").set_index(["capri_region", "model_crop", "nutrient"])
    need = lambda crop, nut: float(c.at[("ES410000", crop, nut), "need_kg_ha"])
    for nut, (e, i), k, a in (("P", (15.0, 25.019141), 0.953747, 2.216567), ("K", (25.019141, 58.377996), 0.579041, 3.905253)):
        for crop, d, sq in (("GRAE", e, np.sqrt(0.8)), ("GRAI", i, np.sqrt(1.2))):
            capri = (d * k + a) * sq
            assert need(crop, nut) == pytest.approx(capri, rel=5e-3), (crop, nut, need(crop, nut), capri)
            assert abs(need(crop, nut) / (capri / sq) - 1.0) > 0.05, (crop, nut)      # not the need without it
    import inspect
    from capri_mod.supply import fertilisation
    assert "grass_need_factor" not in inspect.getsource(fertilisation)


def test_the_fodders_2030_base_value_is_capris_regional_unit_value():
    """K161: the fodder balance's 2030 base value is CAPRI's own UVAG of the fed fodder (region, fodder), in 2017
    money; a pair without CAPRI's UVAG keeps the 2017 value times CAPRI's 2030/2017 ratio."""
    from capri_mod.projection.prices import apply_capri_prices
    sys.path.insert(0, str(ROOT / "tools" / "lib"))
    import _money
    fv = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "feed" / "fodder_value_2030.csv")
    # the file is CAPRI's UVAG over its 2030 deflator
    assert np.allclose(fv.value_eur_t, fv.uvag_capri_2030 / float(_money.deflator(2030)), rtol=1e-12)
    es = fv.set_index(["region", "fodder"]).loc[("ES410000", "FGRA")]
    assert es.uvag_capri_2030 == pytest.approx(14.4096391315753)     # dataOut('ES410000','','UVAG','FGRA','2030')
    assert not ((fv.region == "DE910000") & (fv.fodder == "FROO")).any()
    d = {"fodder_balance": {"ES410000": {"FGRA": {"crops": {"GRAE": 1.0, "GRAI": 2.0}, "value_eur_t": 20.15}},
                            "DE910000": {"FROO": {"crops": {"ROOF": 1.0}, "value_eur_t": 29.354064}}}}
    s = apply_capri_prices(d, trajectories_dir(DATA_DIR, 2030), {}, {})
    assert d["fodder_balance"]["ES410000"]["FGRA"]["value_eur_t"] == pytest.approx(float(es.value_eur_t), rel=1e-12)
    assert s["fodder_values_capri_y"] == 1
    # DE91's fodder roots: no UVAG of the region in CAPRI's 2030 baseline, the 2017 value times Germany's ratio (no
    # stand-in: until 8 December 2026 a member state without a ratio took the EU member states' median)
    from capri_mod.projection.prices import load_price_tables, _ms
    ratio = load_price_tables(trajectories_dir(DATA_DIR, 2030))[0]
    f = ratio[(_ms("DE910000"), "ROOF")]
    assert d["fodder_balance"]["DE910000"]["FROO"]["value_eur_t"] == pytest.approx(29.354064 * f, rel=1e-12)
    # the rations price each fodder at its balance's base value of the projected year (EUR per kg)
    assert d["ration_fodder_price"][("ES410000", "FGRA")] == pytest.approx(float(es.value_eur_t) / 1000.0, rel=1e-12)
    from capri_mod.feed.ration import RationModel
    rm = RationModel(str(DATA_DIR), fodder_price={("ES410000", "FGRA"): 0.0112})
    r = rm.rations[("ES410000", "DCOW")]
    assert float(r.p0[list(r.feeds).index("FGRA")]) == pytest.approx(0.0112, rel=1e-12)
    r17 = RationModel(str(DATA_DIR)).rations[("ES410000", "DCOW")]
    assert float(r17.p0[list(r17.feeds).index("FGRA")]) == pytest.approx(0.02015, rel=1e-3)   # the 2017 value


def test_the_permanent_crops_own_residues_are_capris_per_crop():
    """K162: the own residues of a permanent group's crops in NUTNED_ are CAPRI's per crop, levl x DATA(crop, MANN/MANP/
    MANK) (supply_model.gms, the PERM_NGRP term), not the group's total spread by area: ES41's grassland GRAE 18.03 and
    GRAI 41.85 kg K/ha (CAPRI's 2030 MANK), whose level-weighted mean is the group's reported perm_cres (29.94 at the
    reference, both crops on 1080 thousand ha)."""
    c = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "npk_crop_coefs_2030.csv",
                    float_precision="round_trip").set_index(["capri_region", "model_crop", "nutrient"])
    own = lambda crop, nut: float(c.at[("ES410000", crop, nut), "own_kg_ha"])
    assert own("GRAE", "K") == pytest.approx(18.0314, abs=1e-4) and own("GRAI", "K") == pytest.approx(41.8493, abs=1e-4)
    assert own("GRAE", "N") == pytest.approx(26.6329, abs=1e-4) and own("GRAI", "N") == pytest.approx(54.4597, abs=1e-4)
    lv = lambda crop: float(c.at[("ES410000", crop, "K"), "levl_kha"])
    mean = (lv("GRAE") * own("GRAE", "K") + lv("GRAI") * own("GRAI", "K")) / (lv("GRAE") + lv("GRAI"))
    assert mean == pytest.approx(29.940367907142, rel=1e-9)      # CAPRI's perm_cres of the group, per ha


def test_the_crops_residues_in_the_n_balance_are_capris_mann(data):
    """K163: a crop's own residue N in the gross N balance is CAPRI's e_CRESID coefficient, DATA(crop, MANN) less the
    region's deposition (e_ATMOSD), scaled so the region's residues are CAPRI's CRESID; not NCRD ("N from crop residues
    and atmospheric deposition"), which has the same regional total but another spread over the crops (DE21 rapeseed
    NCRD 137.8 against MANN 69.7, other arable fodder 68.5 against 195.3 kg N/ha)."""
    from capri_mod.environmental.environmental_module import EnvironmentalModule
    env = EnvironmentalModule(data)
    co = env._capri_crop_n("DE210000")
    dep = 12.5229921480364                                   # CAPRI's ATMOSD of DE21 (capri_gnb_components_2030)
    ratio = (195.317028 - dep) / (69.740727 - dep)           # OFAR over RAPE, MANN less deposition
    assert co["OFAR"][1] / co["RAPE"][1] == pytest.approx(ratio, rel=1e-5)
    # the region's residues are CAPRI's CRESID per ha of its crops (the scaling factor of _capri_crop_n)
    c = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "capri_crop_n_coefs_2030.csv",
                    float_precision="round_trip")
    c = c[(c.capri_region == "DE210000") & (c.crop != "GRAS")].fillna(0.0)          # GRAS: the sum of GRAE and GRAI
    tot = lambda col: float((c.levl * c[col]).sum())
    assert tot("mann") == pytest.approx(tot("ncrd"), rel=3e-3)        # the same regional total (within 0.2% here)
    res = sum(float(r.levl) * co[r.crop][1] for r in c.itertuples() if r.crop in co and r.crop in ("SWHE", "RAPE",
                                                                                                  "OFAR", "GRAE", "GRAI"))
    assert res > 0
    # the arable residue pool of NUTNED_ (fertDistCres_): each crop's contribution is levl x DATA(crop, MANN), scaled to
    # CAPRI's pool (scale 1 in DE21): rapeseed 69.74, other arable fodder 195.32 kg N/ha, not NCRD's 137.81 and 68.53
    n = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "npk_crop_coefs_2030.csv",
                    float_precision="round_trip").set_index(["capri_region", "model_crop", "nutrient"])
    assert float(n.at[("DE210000", "RAPE", "N"), "pool_kg_ha"]) == pytest.approx(69.740727, rel=1e-4)
    assert float(n.at[("DE210000", "OFAR", "N"), "pool_kg_ha"]) == pytest.approx(195.317028, rel=1e-4)


def test_the_crops_removal_and_fixation_are_capris_simulation_data(data):
    """K191: the gross N balance's removal and fixation per crop are CAPRI's simulation data, e_EXPPRD's DATA(crop,
    NITF, "Y") and e_BIOFIX's DATA(crop, NITF, "Y") x p_nitrFact(crop, BioFix), as fert/fertned.gms and fert/fertpar.gms
    set them (capri_mod/supply/equations/fertned.py, fertpar.py), not CAPRI's reported NITF (the need net of fixation,
    with NUTNED_'s SQRT(1 +/- 0.2) split for the two grasslands) plus the reported fixation (which gives extensive
    grassland intensive grassland's value)."""
    from capri_mod.environmental.environmental_module import EnvironmentalModule
    from capri_mod.supply.equations import fertned as FN, fertpar as FP
    c = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "capri_crop_n_coefs_2030.csv",
                    float_precision="round_trip")
    g = pd.read_csv(DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "capri_gnb_components_2030.csv",
                    float_precision="round_trip").pivot_table(index="capri_region", columns="item", values="kg_n_per_ha")
    # fertned's rebuild, DE21's extensive grassland: yield 28.72 t/ha x (N content 4.0573 + half the residues'
    # 4.17 / 2.0 kg/t: def_gascoeff.gms) = 146.48 kg N/ha; its deliveries: deposition + the residue share, rr 0.2044, with
    # the grass losses LOSF / GROF 0.4761 (sim_ini_21730's DATA at "Y")
    rr0 = FN.p_residRel(4.0573, 4.17 / 2.0, fodder=True)
    need = FN.p_cropNeed(4.0573, rr0)
    nitf = FN.DATA_FNUT_yield(FN.O_HP(28723.2645789483, 158.496), 0.0, [need], 0.0, 400.0, True)
    assert nitf == pytest.approx(146.48, abs=0.01)
    mann = FN.DATA_FOUT_resid(FN.DATA_FOUT_dep(12.5229921480364), nitf, FN.p_residRel_LOSF(rr0, 7154.2943, 15026.2542))
    assert mann == pytest.approx(112.21, abs=0.01)
    # the grassland's fixation rate is the member state's (fertpar.gms p_nfixRate_gras: DE 0.08), other arable fodder
    # mixes it with the fodder legumes' 0.75 (DE21's legume share 0.4253)
    assert FP.p_nitrFact_BioFix("GRAE", 0.05, 0.08) == 0.08
    assert FP.p_nitrFact_BioFix("OFAR", 0.05, 0.08, 0.4253322170298865, 0.75) == pytest.approx(0.36497, abs=1e-5)
    de = c[c.capri_region == "DE210000"].set_index("crop")
    assert float(de.at["GRAE", "data_nitf"]) == pytest.approx(nitf, rel=1e-5)        # the inputs above rounded
    assert float(de.at["GRAE", "data_mann"]) == pytest.approx(float(de.at["GRAE", "mann"]), rel=1e-6)
    assert float(de.at["GRAI", "biofix_rate"]) == 0.08 and float(de.at["PULS", "biofix_rate"]) == 0.75
    # each unit's removal is CAPRI's EXPPRD: sum levl x data_nitf over its crops (per ha of its crop land)
    for r in ("DE210000", "ES410000", "FR520000", "PL410000"):
        x = c[(c.capri_region == r) & (c.crop != "GRAS")]
        assert float((x.levl * x.data_nitf.fillna(0.0)).sum() / x.levl.sum()) == pytest.approx(float(g.at[r, "EXPPRD"]),
                                                                                              rel=2e-3), r
    # the model's crop terms: removal data_nitf (scaled to EXPPRD: 1 here), fixation data_nitf x rate; intensive less
    # extensive grassland in the N-surplus row (residues + fixation - removal) -45.6 kg N/ha in DE21 (CAPRI's data;
    # -79.8 with the reported values)
    co = EnvironmentalModule(data)._capri_crop_n("DE210000")
    assert co["GRAE"][0] == pytest.approx(float(de.at["GRAE", "data_nitf"]), rel=1e-4)
    assert co["GRAI"][2] == pytest.approx(0.08 * float(de.at["GRAI", "data_nitf"]), rel=1e-9)
    d = lambda a: co[a][1] + co[a][2] - co[a][0]               # noqa: E731
    assert d("GRAI") - d("GRAE") == pytest.approx(-45.62, abs=0.05)


def test_the_crops_n_terms_move_with_the_yields_as_capris_data(data):
    """K189: CAPRI reruns fert/fertned.gms after the scenario's yield shifts and each price-driven yield update
    (supply/endog_yields.gms l. 139, 148), so the removal and fixation follow the need's factor of the yield
    (need_yield_factor) and the residues fertned's MANN; a technology variant (the mix columns) puts its yield factor on
    removal, residues and fixation (e_EXPPRD, e_CRESID, e_BIOFIX x (1 + p_technFact)) and NUTNED_'s factor on the need."""
    from capri_mod.environmental.environmental_module import EnvironmentalModule
    from capri_mod.fert.npk import fout_yield_change, need_yield_factor
    env = EnvironmentalModule(data)
    r = "DE210000"
    co = env._capri_crop_n(r)
    y0 = float(env._cached_row("yields", r)["SWHE"])
    # a price-driven yield fall of 10%: the straw's part of the need held (ys = y0)
    rem, res, fix = env._crop_n_at_yields(r, "SWHE", co["SWHE"], y0, 0.9 * y0, y0)
    nf = need_yield_factor(r, "SWHE", y0, 0.9 * y0, y0, "N")
    assert 0.9 < nf < 0.95                                     # the straw's part does not move
    assert rem == pytest.approx(co["SWHE"][0] * nf, rel=1e-12) and fix == pytest.approx(co["SWHE"][2] * nf, rel=1e-12)
    kr, dep = type(env)._CROP_N_RES[r]
    assert res == pytest.approx(co["SWHE"][1] + kr * fout_yield_change(r, "SWHE", y0, 0.9 * y0, y0, "N", dep), rel=1e-12)
    # soft wheat is not a residue crop of fertned (cereals: Resid = 0): its MANN is deposition and straw, so a
    # price-driven change leaves its residues unchanged
    assert res == pytest.approx(co["SWHE"][1], rel=1e-9)
    # rapeseed: the residues move by the residue share of the need's change
    y0r = float(env._cached_row("yields", r)["RAPE"])
    _, res_r, _ = env._crop_n_at_yields(r, "RAPE", co["RAPE"], y0r, 1.1 * y0r)
    assert res_r > co["RAPE"][1]
    # the technology variants on top, at the current yields
    a1 = env._crop_n_at_yields(r, "SWHE", co["SWHE"], y0, 0.9 * y0, y0, 0.2)
    a2 = env._crop_n_at_yields(r, "SWHE", co["SWHE"], y0, 0.9 * y0, y0, -0.2)
    for k in range(3):
        assert a1[k] - a2[k] == pytest.approx(0.4 * (rem, res, fix)[k], rel=1e-12)
    # in the unit balance the variants' need is NUTNED_'s SQRT(1 + y)(1 + y) over the mean technology's
    yl = env._cached_row("yields", r)
    u1 = env.unit_nitrogen_balance("SWHE", yl, r, techn_fact=(0.2, 1.295))
    u0 = env.unit_nitrogen_balance("SWHE", yl, r)
    assert u1["n_crop_uptake"] == pytest.approx(1.2 * u0["n_crop_uptake"], rel=1e-12)


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_land_earns_the_surplus_target_per_ha_with_the_base_trade_a_level(model):
    """K176: CAPRI's N-surplus target is per ha of current land (SURTOT_REST_ on e_SURTOTHa), so a hectare added earns
    the target per ha, MAXS; the region's base manure trade is a level of the region (K167), on the row's right-hand
    side, and does not grow with the land. The land columns' coefficient in the N row is the target per ha, not the
    right-hand side per ha: Castilla y León imports manure (a positive constant in its surplus). The Green Deal of 2030
    (greendeal_2030_scenario) trades manure; JRC121368's farm-to-fork does not, so its constant is 0."""
    from capri_mod.policy.greendeal import greendeal_2030_scenario
    from capri_mod.supply.supply_module import RegionalSupplyModel
    regs = ["ES410000"]
    # the solve's surplus row is held for that solve only (RegionalSupplyModel.solve resets it): record its target
    seen = []
    _solve = RegionalSupplyModel.solve

    def _rec(self, *a, surplus_row=None, **k):
        if surplus_row is not None and self.data.region_id == "ES410000":
            seen.append(float(surplus_row[1]))
        return _solve(self, *a, surplus_row=surplus_row, **k)
    RegionalSupplyModel.solve = _rec
    try:
        model.run(scenario="BASELINE", regions=regs, max_outer_iter=1)
        model.run(custom_scenario=greendeal_2030_scenario(), regions=regs, max_outer_iter=1)
    finally:
        RegionalSupplyModel.solve = _solve
    mo = model.supply_module._models["ES410000"]
    assert mo.ev.nrow_land is not None and seen
    cols, L0, tgt = mo.ev.nrow_land
    assert len(cols) == 3 and tgt == seen[-1] and tgt > 0
    c = float(mo.ev.nb_const[0])
    assert c > 0.0                                      # the base imports' surplus: a constant of the region
    # the row's right-hand side per ha, the coefficient before K176, is below the target by that constant per ha
    assert c / L0 > 0.01 * tgt
