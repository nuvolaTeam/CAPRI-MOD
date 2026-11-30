"""CAPRI's GWP rows in the regional NLP under an emission tax (supply.ghg_tax_form "capri_rows", the default since 30
November 2026; register DEP-11; capri_mod/supply/regional_nlp/gwp_rows.py)."""
import pytest

from capri_mod.settings import current as _settings

REGION = "IR010000"


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_gwp_rows_equal_the_accounts_at_a_tax_solution():
    """At the solution of a carbon-tax run (EUR 50 per t CO2-eq, CAPRI's p_carbonTax(ru, "GGWP")) the rows the regional
    NLP prices (GWPCH4ENT_; the manure N rows GWPN2OMAN_, GWPN2OAPP_, GWPN2OGRA_ and GWPN2OAMM_'s manure term) equal
    the environmental accounts' items on the same solution (ghg_enteric; ghg_rows_n2oman + ghg_rows_n2oamm), as
    CAPRI's v_CO2EquEmis are its accounts' (supply/supply_model.gms l. 3074-3092, 4717-4724). The leaching row
    (GWPN2OLEA_) is CAPRI's as written and differs from the accounts by p_share_NMAN's factor (register DEP-11), so it
    is not compared here."""
    from capri_mod.model import CAPRIModel
    from capri_mod.scenarios.scenarios import carbon_tax_scenario
    from pathlib import Path
    assert str(_settings().get("supply.ghg_tax_form")) == "capri_rows"
    m = CAPRIModel(data_dir=str(Path(__file__).resolve().parents[2] / "capri_data"), verbose=False)
    m.run(scenario="BASELINE", regions=[REGION], max_outer_iter=2)
    m.run(custom_scenario=carbon_tax_scenario(50.0), regions=[REGION], max_outer_iter=2)
    res = m.seen.last_supply_results[REGION]
    rows = res.gwp_rows
    assert rows and "CH4ENT" in rows, rows
    ind = m.env_module.compute_indicators(res)
    ent = float(ind.ghg_enteric)
    assert ent > 0 and abs(float(rows["CH4ENT"]) - ent) <= 1e-9 * ent, (rows["CH4ENT"], ent)
    assert "N2OMAN" in rows and "N2OAMM" in rows, sorted(rows)
    man = float(ind.ghg_rows_n2oman) + float(ind.ghg_rows_n2oamm)
    got = float(rows["N2OMAN"]) + float(rows["N2OAMM"])
    assert man > 0 and abs(got - man) <= 1e-9 * man, (got, man)


@pytest.mark.slow
@pytest.mark.no_market_hessian
def test_the_leaching_rows_auxiliary_variables_leave_the_solution(tmp_path, monkeypatch):
    """GWPN2OLEA_'s sums and leaching share as auxiliary variables (regional_nlp/aux_vars.py, CAPRI's v_nitrBalance(Leach)
    as a variable): the regional problem of a carbon-tax solve (IR010000, EUR 50) solved with them and with the
    expressions written out gives the same objective and rows, with a Hessian of the Lagrangian several times smaller
    (the carbon-tax checkpoint ran out of memory with the dense one, 30 November 2026)."""
    import pickle
    import numpy as np
    from pathlib import Path
    from capri_mod.model import CAPRIModel
    from capri_mod.scenarios.scenarios import carbon_tax_scenario
    from capri_mod.supply.capri_regional_nlp import CapriRegionalNLP
    from capri_mod.supply.regional_nlp import aux_vars as AV
    monkeypatch.setenv("CAPRI_NLP_DUMP", str(tmp_path))
    m = CAPRIModel(data_dir=str(Path(__file__).resolve().parents[2] / "capri_data"), verbose=False)
    m.run(scenario="BASELINE", regions=[REGION], max_outer_iter=2)
    m.run(custom_scenario=carbon_tax_scenario(50.0), regions=[REGION], max_outer_iter=1)
    d = pickle.load(open(tmp_path / f"{REGION}.pkl", "rb"))
    assert (d["spec"].get("gwp_rows") or {}).get("lea"), "no leaching row in the tax problem"
    out = {}
    for form in ("aux", "plain"):
        if form == "plain":
            monkeypatch.setattr(AV.NLPAuxBlock, "_aux", lambda self, e, n: e)
        N = CapriRegionalNLP(d["spec"])
        r = N.solve(N.start(np.asarray(d["x_start"], float)), tol=1e-10)
        assert r["success"], (form, r["status"])
        g = dict(zip(N.gwp_items, np.asarray(N.f_gwp(r["x"]), float).ravel()))
        out[form] = (r["f"], g, N._derivatives()["hess_lag"].n_instructions(), N.aux_off)
    (fa, ga, ha, oa), (fp, gp, hp, op) = out["aux"], out["plain"]
    assert oa is not None and op is None
    assert abs(fa - fp) <= 1e-9 * max(1.0, abs(fp)), (fa, fp)
    for k in ("CH4ENT", "N2OMAN", "N2OAMM", "N2OLEA"):
        assert abs(ga[k] - gp[k]) <= 1e-7 * max(1.0, abs(gp[k])), (k, ga[k], gp[k])
    assert ha < hp, (ha, hp)
