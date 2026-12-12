"""CAPRI's LULUCF block of the market model for its regions without supply models (lulucf_market; capri_mod/market/
lulucf.py, capri_mod/market/equations/market_model/lulucf.py): the rows at CAPRI's 2030 reference against CAPRI's
reported items, the GLUC cost per ha in the land rents, and no block without a price."""
from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pandas as pd
import pytest

from capri_mod.market import lulucf as ML
from capri_mod.market.equations.market_model import lulucf as L
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
MKT = DATA_DIR / "2017" / "market"
VAL = DATA_DIR / "validation" / "lulucf_market_2030" / "capri_ref_lulucf_market.csv"
GASES = ("CO2BIO", "CO2SOI", "N2OSOI", "CO2BUR", "CH4BUR", "N2OBUR", "CO2HIS", "CH4HIS", "GLUC")


def _block_at_capris_reference():
    from capri_mod.market.luc import LucParams
    B30 = MKT.parents[1] / "baselines" / "capri_greendeal_ref" / "1730" / "market"     # the 2030 run's (K253)
    P = LucParams.from_frames(*(pd.read_csv(B30 / n, keep_default_na=False) for n in
                                ("luc_market_priors_2030.csv", "luc_market_classes_2030.csv",
                                 "luc_market_shares_2030.csv"))).regions
    lm = pd.read_csv(MKT.parents[1] / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "noneu_land_market_2030.csv")
    RS = sorted(P)
    data_t = {}
    for r in RS:
        lv = ML.land_levels(P[r], {x.lu: float(x.land_kha) for x in lm[lm.rms == r].itertuples()})
        data_t.update({(r, k): float(lv[k]) for k in ML.DATA_T_COLS if lv.get(k)})
    bas = pd.read_csv(MKT / "luc_market_land_bas.csv")
    coef = ML.market_call(RS, data_t, {(t.rms, t.cols): float(t.bas_kha) for t in bas.itertuples()})
    v = pd.read_csv(VAL)
    lev = {(t.rms, t.cols): float(t.value) for t in v[v["item"] == "LEVL"].itertuples()}
    grof = {(t.rms, t.item): float(t.value) for t in v[v.cols == "GROF"].itertuples()}
    out = {}
    for r in RS:
        a = ML.region_accounts(r, coef, {lp: lev.get((r, lp), 0.0) for lp in P[r]["pos"]},
                               {k: lev.get((r, k), 0.0) for k in ML.DATA_T_COLS},
                               ML.reg_lu_emi(coef, r, dict(zip(P[r]["pos"], P[r]["level_cal"]))), 0.0,
                               bool(data_t.get((r, "FRUN"))), bool(data_t.get((r, "GRAS"))))
        tot = dict(a["total"], GLUC=sum(a["GLUC"].values()))
        out[r] = {g: (tot.get(g, 0.0), grof.get((r, g))) for g in GASES}
    return out


def test_the_rows_at_capris_2030_reference():
    """At CAPRI's 2030 reference (its market regions' land and transitions, dataOut), with the coefficients of the
    market's call of calc_lulucf_carbon at the calibration: the soil carbon CO2 and N2O and the burning equal CAPRI's
    reported items (43, 43, 10 regions within 1e-9). CO2BIO and the histosols differ by the forms of CAPRI's report
    (sol_market's calc_lulucf_carbon call): its CO2BIO weights the biomass with the classes' climate shares (p_sharClim)
    where bioMassPerHaMrk_ takes the JRC classes' (p_sharClimLuJRC), and its CO2HIS and CH4HIS sum the transitions into
    a class (calc_lulucf_carbon.gms l. 620-631) where GWPCO2HISMrkLU_ takes the class's land (v_land CROP, GRAS): within
    7% and 15% here (as the supply side's rows against the report, environmental/lulucf.py)."""
    out = _block_at_capris_reference()
    rel = lambda b, c: abs(b - c) / max(1.0, abs(c))  # noqa: E731
    for g, n in (("CO2SOI", 43), ("N2OSOI", 43), ("CO2BUR", 10), ("CH4BUR", 10), ("N2OBUR", 10)):
        got = [rel(*v[g]) for v in out.values() if v[g][1] is not None]
        assert len(got) == n and max(got) < 1e-9, g
    assert max(rel(*v["CO2BIO"]) for v in out.values()) < 0.07
    assert max(rel(*v[g]) for v in out.values() for g in ("CO2HIS", "CH4HIS") if v[g][1] is not None) < 0.15


def test_the_gluc_cost_per_ha_and_the_rents():
    # glucCostPerHa_: EUR 2 per t x 300 kt over 1000 kha = EUR 0.6 per ha; none without area
    assert L.glucCostPerHa_(2.0, 300.0, 1000.0) == pytest.approx(0.6)
    assert L.glucCostPerHa_(2.0, 300.0, 0.0) == 0.0
    cost = {"CROP": 3.0, "GRSLND": -1.0, "FORE": -5.0, "WETLND": 2.0, "RESLND": 0.5}
    shares = {"GRAS": {"FODFAL": 0.9}, "TGRS": {"FODFAL": 0.1}, "FORE": {"FORE": 1.0},
              "GRSLND": {"OLND": 0.5}, "WETLND": {"OLND": 0.03}, "RESLND": {"OLND": 0.47}}
    # rentFromProdpriceLand_'s terms: TCRP and FRUN cropland's; FODFAL its GRAS and TGRS shares'
    assert ML.land_type_cost("TCRP", cost, shares) == pytest.approx(3.0)
    assert ML.land_type_cost("FODFAL", cost, shares) == pytest.approx(0.9 * -1.0 + 0.1 * 3.0)
    # rentForForeOlndArtif_'s: the classes' costs at their shares of the type
    assert ML.land_type_cost("FORE", cost, shares) == pytest.approx(-5.0)
    assert ML.land_type_cost("OLND", cost, shares) == pytest.approx(0.5 * -1.0 + 0.03 * 2.0 + 0.47 * 0.5)
    # the rents of the land block less the cost: the free types' change added as before
    import casadi as ca
    from capri_mod.market.equations.market_model.land import rentFromProdpriceLand_
    r = rentFromProdpriceLand_([10.0, 20.0, 30.0], [1, 2], ca.DM([1.0, 2.0]), [0.5, -1.0, 2.0])
    assert np.allclose(np.asarray(ca.DM(r)).ravel(), [9.5, 22.0, 30.0])
    r0 = rentFromProdpriceLand_([10.0, 20.0, 30.0], [1, 2], ca.DM([1.0, 2.0]))
    assert np.allclose(np.asarray(ca.DM(r0)).ravel(), [10.0, 21.0, 32.0])


def test_the_land_levels_take_the_rents_less_the_cost():
    """The block's and the report's land (luc.noneu_land_levels) is LandSupplyMNL_ at the land solve's rents:
    rentFromProdpriceLand_'s and rentForForeOlndArtif_'s, less the land types' GLUC cost per ha."""
    from capri_mod.market.equations.market_model.land import LandSupplyMNL_levels
    from capri_mod.market.luc import LucMixin
    d = {"lu": ["FORE", "OLND", "TCRP"], "free": [2], "avail": 100.0, "alu": np.array([0.1, -0.2, 0.3]),
         "B": np.array([[0.02, 0.0, 0.0], [0.0, 0.03, 0.0], [0.0, 0.0, 0.01]]), "rent0": np.array([20.0, 2.0, 300.0])}
    m = SimpleNamespace(_noneu_land_params=lambda: {"R": d})
    m.noneu_land_levels_region = lambda *a: LucMixin.noneu_land_levels_region(m, *a)
    gc = {"R": np.array([-4.0, 3.0, 8.0])}
    got = LucMixin.noneu_land_levels(m, {"R": np.array([5.0])}, gc)["R"]
    want = LandSupplyMNL_levels(100.0, d["alu"], d["B"], np.array([24.0, -1.0, 297.0]))
    assert [got[u] for u in d["lu"]] == pytest.approx(list(want), rel=1e-14)
    # without a cost the rents of the land block alone
    got0 = LucMixin.noneu_land_levels(m, {"R": np.array([5.0])})["R"]
    want0 = LandSupplyMNL_levels(100.0, d["alu"], d["B"], np.array([20.0, 2.0, 305.0]))
    assert [got0[u] for u in d["lu"]] == pytest.approx(list(want0), rel=1e-14)


def test_the_land_shares_and_the_classes_cost():
    ls = L.landshareMrk_({"FRUN": 10.0, "ARAC": 90.0, "CROP": 100.0, "GRAS": 30.0, "GRSLND": 40.0})
    assert ls == pytest.approx({"FRUN": 0.1, "ARAC": 0.9, "GRAS": 0.75, "SHRU": 0.25})
    # GWPglucMrkLu_: the gases at their GWP per class
    g = L.GWPglucMrkLu_({"CO2BIO": {"CROP": 10.0}, "CH4HIS": {"CROP": 1.0}}, lambda gas: 25.0 if gas == "CH4HIS" else 1.0)
    assert g == pytest.approx({"CROP": 35.0})


def test_no_block_without_a_price():
    """CAPRI fixes v_glucCostPerHa at 0 without a price (arm/set_start_val.gms l. 721-723): no cost in the rents, the
    land markets' solve as without the block."""
    m = SimpleNamespace(seen=SimpleNamespace(gluc_tax_noneu=0.0), ev=SimpleNamespace(gluc_cost_now={"ARG": [1.0]}),
                        noneu_land_solve=lambda ratio, milk, fede, start: {"ARG": "solved"})
    assert ML.LulucfMarketMixin.noneu_land_gluc_solve(m, None) == ({"ARG": "solved"}, 0.0)
    assert m.ev.gluc_cost_now is None


def test_the_scenario_field():
    from capri_mod.policy.policy_module import PolicyScenario
    from capri_mod.scenarios.definition import Shocks
    assert PolicyScenario(name="x").lur_tax_non_eu == 0.0
    assert Shocks(lur_tax_non_eu=1.25).lur_tax_non_eu == 1.25


def test_capris_lulucf_price_rule(tmp_path):
    """CAPRI's Green Deal file (pol_input/greendeal/oth_pol.gms l. 70-83, 183-200, 307): with mitisec "lulu" or
    "aglu" the LULUCF price is 2.5% of the agricultural one, the market regions' at the buy-in's share of it; with
    "agri" (the file's setting) none; the prices not given twice; a buy-in only where the non-EU agriculture's
    measures are not needed."""
    from capri_mod.scenarios import definition as D
    assert D.Shocks(carbon_tax=40.0).gluc_prices() == (0.0, 0.0)
    assert D.Shocks(carbon_tax=40.0, mitisec="aglu").gluc_prices() == pytest.approx((1.0, 0.0))
    assert D.Shocks(carbon_tax=40.0, mitisec="lulu", buyin=0.5).gluc_prices() == pytest.approx((1.0, 0.5))
    assert D.Shocks(lur_tax=2.0, lur_tax_non_eu=3.0).gluc_prices() == (2.0, 3.0)
    with pytest.raises(ValueError):
        D.Shocks(carbon_tax=40.0, mitisec="aglu", lur_tax=1.0)
    with pytest.raises(ValueError):
        D.Shocks(carbon_tax=40.0, mitisec="aglu", buyin=0.5)
    (tmp_path / "x").mkdir()
    (tmp_path / "x" / "settings.toml").write_text("")
    sc = D.to_policy_scenario(D.ScenarioDef(name="x", kind="scenario", reference="ref_star3",
                                            shocks={"carbon_tax": 40.0, "mitisec": "lulu", "buyin": 0.5}), tmp_path)
    assert (sc.carbon_tax, sc.lur_tax, sc.lur_tax_non_eu) == pytest.approx((40.0, 1.0, 0.5))


def test_the_gluc_cost_at_its_fixed_point_with_the_land(base_market):
    """noneu_land_gluc_solve at the base prices with EUR 10 per t on the market regions' GLUC: in every region the
    cost per ha in the rents equals glucCostPerHa_'s at the land it gives (within market.lulucf_tol) and the land
    market clears there; Brazil at EUR 75, where Newton's method from no cost does not settle, along the price."""
    mm = base_market
    one = pd.DataFrame(1.0, index=mm.regions, columns=mm.commodities)
    seen0, gc0, jac0, acc0 = mm.seen.gluc_tax_noneu, mm.ev.gluc_cost_now, mm.ev.gluc_jac, mm.ev.lulucf_now
    try:
        mm.seen.gluc_tax_noneu, mm.ev.gluc_cost_now, mm.ev.gluc_jac = 10.0, None, None
        land, _ = mm.noneu_land_gluc_solve(one)
        assert len(mm.ev.gluc_cost_now) == 45
        for r, gc in mm.ev.gluc_cost_now.items():
            _, c = mm.lulucf_region(r, land[r], gc, 10.0)
            assert np.max(np.abs(c - gc) / np.maximum(np.abs(c), 1.0)) < 1e-6, r
            dr = mm.noneu_land_region(r, one, start=land[r], gc=gc)
            assert np.allclose(dr, land[r], rtol=0, atol=1e-8), r
        base = mm.noneu_land_base("BRA", one)
        with pytest.raises(RuntimeError):
            mm._gluc_fixed_point("BRA", one, base, None, None, 75.0, 1e-6, 30, {})
        dr, gc, _ = mm._gluc_continuation("BRA", one, base, None, 75.0, 1e-6, 30, {})
        _, c = mm.lulucf_region("BRA", dr, gc, 75.0)
        assert np.max(np.abs(c - gc) / np.maximum(np.abs(c), 1.0)) < 1e-6
    finally:
        mm.seen.gluc_tax_noneu, mm.ev.gluc_cost_now, mm.ev.gluc_jac, mm.ev.lulucf_now = seen0, gc0, jac0, acc0


def test_the_marginal_cost_form(base_market):
    """Beyond CAPRI (market.lulucf_cost_form "marginal", register BEYOND-14): the land types' cost per ha keeps
    CAPRI's total cost of the region's GLUC (sum_u L_u gc_u = perton E), forest's cost below the agricultural types'
    in Brazil, and its fixed point with the land settles from no cost."""
    from capri_mod.settings import override
    mm = base_market
    one = pd.DataFrame(1.0, index=mm.regions, columns=mm.commodities)
    lu = mm._noneu_land_params()["BRA"]["lu"]
    lv = mm.noneu_land_levels_region("BRA")
    with override({"market.lulucf_cost_form": "marginal"}):
        gc = mm.gluc_marginal_cost("BRA", lv, 10.0)
        E = sum(mm.lulucf_accounts_at("BRA", lv, 10.0, 1e-12)["GLUC"].values())
        assert float(np.dot([lv[u] for u in lu], gc)) == pytest.approx(10.0 * E, rel=1e-6)
        assert gc[lu.index("FORE")] < min(gc[lu.index(u)] for u in ("TCRP", "FODFAL", "OLND"))
        base = mm.noneu_land_base("BRA", one)
        dr, g, _ = mm._gluc_fixed_point("BRA", one, base, None, None, 10.0, 1e-6, 30, {})
        _, c = mm.lulucf_region("BRA", dr, g, 10.0)
        assert np.max(np.abs(c - g) / np.maximum(np.abs(c), 1.0)) < 1e-6
