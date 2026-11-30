"""CAPRI's fixings of small cells in the market solve (market.capri_small_cells): the supply regions' feed per product
(arm/simu_calibration_to_supply.gms l. 116-130, equations/simu_calibration_to_supply.v_feedQuant_fixed)."""
import numpy as np

from capri_mod.market.equations.simu_calibration_to_supply import v_feedQuant_fixed


def test_small_feed_cells_are_fixed_where_small_now_and_at_the_trend():
    cur = np.array([0.05, 0.08, 3.0, 12.0, 0.0])
    trd = np.array([0.40, 0.70, 2.5, 11.0, 0.0])
    fix = v_feedQuant_fixed(cur, trd)
    # 0.05 kt (trend 0.40) fixed; 0.08 kt with a trend of 0.70 not; the large ones free; the empty product fixed at 0
    assert fix.tolist() == [True, False, False, False, True]


def test_a_bulk_with_at_most_one_free_product_releases_its_fixed_ones():
    cur = np.array([0.05, 0.02, 4.0, 0.0])
    trd = np.array([0.20, 0.10, 3.0, 0.0])
    fix = v_feedQuant_fixed(cur, trd)
    # one product left free (4.0): the small ones with use above 1e-6 are released; the empty product stays fixed
    assert fix.tolist() == [False, False, False, True]


def test_small_human_consumption_cells_are_held_at_their_calibration_point():
    """CAPRI's v_consQuant.FX where HCon <= 0.1 (1000 t; arm/set_start_val.gms l. 177; demand_ad.v_consQuant_fixed):
    the cell's sum takes the fixed good at its calibration point (e["x0"]) instead of its GL demand (gl_fixed_adjust),
    in NumPy and in CasADi alike."""
    import casadi as ca
    from capri_mod.market.demand_ad import gl_fixed_adjust, v_consQuant_fixed
    assert v_consQuant_fixed([0.05, 0.1, 0.11, 0.0]).tolist() == [True, True, False, True]
    groups = {"R1": [{"col": np.array([0, 1, -1]), "x0": np.array([0.08, 5.0, 2.0]),
                      "fix_hc": np.array([True, False, False])}]}
    cells, slices = [(0, 0), (0, 1)], [(0, 3)]
    x = np.array([0.09, 5.2, 2.1])                      # the GL demands at the prices: the small good moved 0.01
    h = np.array([0.09, 5.2])
    out = gl_fixed_adjust(groups, ["R1"], cells, slices, h, x, np.maximum)
    assert np.allclose(out, [0.08, 5.2])
    xs = ca.SX.sym("x", 3)
    hs = ca.vertcat(xs[0], xs[1])
    f = ca.Function("f", [xs], gl_fixed_adjust(groups, ["R1"], cells, slices, [hs[0], hs[1]], xs, ca.fmax))
    assert np.allclose([float(v) for v in f(x)], [0.08, 5.2])


def test_small_processing_cells_are_fixed_at_their_level():
    """CAPRI's v_procQuant.FX where its level (DATA(RMS, "Proc", XX, "CUR") above 1e-8) is at most 0.1 kt
    (arm/set_start_val.gms l. 37; equations/set_start_val.v_procQuant_fixed); the model leaves the cell's rows of
    ProcNQ_'s Hessian out, so its ProcFudge_ returns the level (ProcFudge_(q0, q0) = q0 to 1e-10)."""
    from capri_mod.market.equations.set_start_val import v_procQuant_fixed
    from capri_mod.market.equations.market_model.processing import ProcFudge_
    assert v_procQuant_fixed([0.0, 5e-9, 0.1, 0.1001, 3.0]).tolist() == [True, True, True, False, False]
    for q0 in (0.004, 0.08, 0.1):
        assert abs(ProcFudge_(q0, q0) - q0) < 1e-10


def test_small_production_cells_are_fixed_as_capri_does():
    """CAPRI's V_prodQuant.fx where DATA(RMS, "Prod", XX, "CUR") is at most 0.1 kt, at most 0.01 kt for raw milk and the
    dairy products (MLK), the young animals never (arm/set_start_val.gms l. 140-141; equations/set_start_val
    V_prodQuant_fixed)."""
    from capri_mod.market.equations.set_start_val import V_prodQuant_fixed
    assert V_prodQuant_fixed([0.0, 0.05, 0.1, 0.1001, -1e-8], False).tolist() == [True, True, True, False, True]
    assert V_prodQuant_fixed([0.005, 0.01, 0.05], True).tolist() == [True, True, False]
    assert V_prodQuant_fixed([0.05, 0.05], False, [True, False]).tolist() == [False, True]


def test_the_supply_rows_of_the_fixed_cells_are_left_out():
    """With market.capri_small_cells the market supply functions lose the rows of CAPRI's fixed cells
    (SupplyFixingsMixin._prodnq_rows; ProdNQ_'s domain needs a free production, arm/market_model.gms l. 1529-1541): at
    the 2030 base, outside the EU, Ethiopia's FPRI (0.078 kt) and Bosnia's OAQU (0.086 kt); in the EU's other oils and
    fish, Cyprus's and Malta's FFIS (0.069 and 0.054 kt). Their production stays at the base; the other rows and the
    columns of the fixed products stay. Bosnia's CITR (0.099999 kt) is a supply-model product of a CAPRI region with
    supply models: CAPRI re-bounds it before every market solve (simu_calibration_to_supply.gms l. 395-410, K230), so
    l. 140-141 does not hold it."""
    from capri_mod.market.market_module import MarketModule
    from capri_mod.settings import override

    def params(on):
        mm = MarketModule.__new__(MarketModule)
        mm.EU, mm.regions = (), ["ETH", "WBA"]
        mm.eu_region_of_ms = lambda ms: "EU"
        with override({"market.capri_small_cells": on}):
            return mm._prod_fixed(), mm._noneu_nq_params(), mm._eu_market_supply_nq_params(), mm._eu_ms_supply_nq()[0]
    fixed, on, eu_on, ms_on = params(True)
    assert {c for c in fixed if c[1] not in ("WMIO", "BUTT", "SMIP", "CASE", "WHEP", "COCM", "CHES", "FRMI", "CREM")} >= {
        ("ETH", "FPRI"), ("BA000000", "OAQU"), ("CY000000", "FFIS"), ("MT000000", "FFIS")}
    assert not any(c[0] in ("ETH", "BA000000") and c not in {("ETH", "FPRI"), ("BA000000", "OAQU")} for c in fixed)
    none, off, eu_off, ms_off = params(False)
    assert none == frozenset()
    assert "FPRI" in off["ETH"]["rows"] and "FPRI" not in on["ETH"]["rows"]
    assert on["ETH"]["rows"]["OATS"] == off["ETH"]["rows"]["OATS"]          # the column of FPRI stays in the others
    assert "FPRI" in on["ETH"]["rows"]["OATS"]
    # Bosnia's rows are summed into the Western Balkans' with the other CAPRI regions' (their rows stay)
    assert on["WBA"]["rows"].get("OAQU") != off["WBA"]["rows"].get("OAQU")
    assert on["WBA"]["rows"]["CITR"] == off["WBA"]["rows"]["CITR"]
    # the EU's fish: Cyprus's and Malta's FFIS rows out of the sum, the other member states' in
    cy = sum(h for (x, y), h in ms_off["CY000000"].items() if x == "FFIS")
    mt = sum(h for (x, y), h in ms_off["MT000000"].items() if x == "FFIS")
    assert not any(x == "FFIS" for x, _ in ms_on.get("CY000000", {})) and abs(cy) > 0
    s_on = sum(h for (x, y), h in eu_on["EU"].items() if x == "FFIS")
    s_off = sum(h for (x, y), h in eu_off["EU"].items() if x == "FFIS")
    assert abs(s_off - s_on - cy - mt) < 1e-9 * max(1.0, abs(s_off))


def test_the_small_non_eu_feed_cells_keep_their_level():
    """CAPRI's v_feedQuant.Fx at the start where DATA(RMS, "Feed", XX, "CUR") is at most 0.5 kt, outside the supply
    regions, whose per-loop rule replaces it (arm/set_start_val.gms l. 193; equations/set_start_val
    v_feedQuant_fixed_start): with market.capri_small_cells the non-EU feed functions (FeedMixin._noneu_feed_params)
    have no terms for those cells (FeedNQ_'s domain needs a free cell), so their feed stays at the base: at the 2030 base
    nine cells, seven of them with terms (Belgium's and Kazakhstan's FENI, Switzerland's SMIP, Ethiopia's RYEM,
    Nigeria's WMIO, Taiwan's SUNC, Vietnam's RAPE); Argentina's RAPC and Morocco's FENI have none in CAPRI's Hessian
    (l. 188's case). The other cells' terms stay."""
    from capri_mod.market.equations.set_start_val import v_feedQuant_fixed_start
    from capri_mod.market.market_module import MarketModule
    from capri_mod.settings import override
    assert v_feedQuant_fixed_start([0.2, 0.5, 0.51, 3.0], [False, False, False, False]).tolist() == [True, True, False,
                                                                                                    False]
    assert v_feedQuant_fixed_start([0.2], [True]).tolist() == [False]

    def params(on):
        mm = MarketModule.__new__(MarketModule)
        with override({"market.capri_small_cells": on}):
            return mm._noneu_feed_params()["rms"]
    on, off = params(True), params(False)
    small = sorted((r, x) for r, d in off.items() for x, q in d["feed0"].items() if q <= 0.5)
    assert len(small) == 9
    with_terms = [c for c in small if off[c[0]]["terms"].get(c[1])]
    assert len(with_terms) == 7 and ("BEL", "FENI") in with_terms and ("ARG", "RAPC") not in with_terms
    for r, x in small:
        assert not on[r]["terms"].get(x)
    assert on["ARG"]["terms"]["SOYC"] == off["ARG"]["terms"]["SOYC"]
