"""CAPRI's water database (capri_mod/water/equations/water_database.py): the trend estimates, the HPD estimate of the
crops' irrigated areas (m_hpdIrrArea), the FAOSTAT regions' rule and the base year, on small hand-made cases checked
against an independent computation."""
import numpy as np
import pandas as pd
import pytest

from capri_mod.water.equations import water_database as W


def test_trend_fill_linear_trend_with_full_fit():
    # three observations on a line (positions 1, 5, 9 of 18): a linear trend (3 <= 0.65 x 18), R2 = 1, adjusted 1
    y = np.zeros(18)
    for k in (1, 5, 9):
        y[k - 1] = 10.0 + 2.0 * k
    out = W.trend_fill(y)
    assert out[[0, 4, 8]] == pytest.approx(y[[0, 4, 8]])                        # observations kept
    for k in (2, 3, 12, 18):
        assert out[k - 1] == pytest.approx(10.0 + 2.0 * k, rel=1e-12)


def test_trend_fill_two_observations_take_the_distance_weighted_average():
    # two observations: no degree of freedom for the adjusted R2 (n - 1 - 1 = 0), so R2 = 0 and the filled value is
    # the observations' average weighted by 1 / (distance + 0.5)^2
    y = np.zeros(18)
    y[0], y[3] = 10.0, 40.0
    out = W.trend_fill(y)
    w1, w4 = 1 / 1.5 ** 2, 1 / 2.5 ** 2
    assert out[1] == pytest.approx((10 * w1 + 40 * w4) / (w1 + w4), rel=1e-12)


def test_trend_fill_quadratic_trend_and_floor():
    # more than 65% of the years observed: the quadratic trend; exact data give R2 = 1
    x = np.arange(1, 19, dtype=float)
    q = 1.0 + 0.5 * x + 0.1 * x ** 2
    y = q.copy()
    miss = [2, 6, 10, 15]                                   # 14 of 18 observed
    y[miss] = 0.0
    out = W.trend_fill(y)
    assert out[miss] == pytest.approx(q[miss], rel=1e-9)
    # a falling line below zero is floored at 0.001
    y = np.zeros(18)
    for k in (1, 2, 3):
        y[k - 1] = 30.0 - 10.0 * k + 1e-9 * k * k           # tiny curvature: R2 just below 1
    assert W.trend_fill(y)[9] == pytest.approx(0.001)


def _case(ms_target=60.0):
    """One member state (XX) with two regions and a region of a member state without data (YY, as Ireland). With
    ms_target 150 the second region's crops cannot take what the member state's target leaves them (143): the rows'
    duals are not zero, the crops without a term at their bounds."""
    units = ["XX010000", "XX020000", "YY010000"]
    nuts0_of = {"XX010000": "XX000000", "XX020000": "XX000000", "YY010000": "YY000000"}
    L = {("XX010000", "SWHE"): 100.0, ("XX010000", "MAIZ"): 50.0, ("XX010000", "ROOF"): 20.0,
         ("XX010000", "OFAR"): 30.0, ("XX010000", "SUGB"): 5.0,
         ("XX020000", "SWHE"): 80.0, ("XX020000", "MAIZ"): 40.0, ("XX020000", "ROOF"): 10.0,
         ("XX020000", "OFAR"): 10.0, ("XX020000", "POTA"): 3.0,
         ("YY010000", "BARL"): 60.0, ("YY010000", "OFAR"): 160.0, ("YY010000", "PULS"): 5.0}
    levl = pd.Series(L)
    levi = pd.Series({("XX010000", "MAIZ"): 20.0})                  # one observed crop area
    irr2 = pd.Series({"XX010000": 40.0, "XX020000": 0.0, "YY010000": 0.0})
    irr2_ms = pd.Series({"XX000000": ms_target, "YY000000": 0.0})
    uaar = pd.Series({"XX010000": 300.0, "XX020000": 200.0, "YY010000": 2000.0})
    uaar_ms = pd.Series({"XX000000": 500.0, "YY000000": 2000.0})
    obs = pd.Series({("XX010000", "MAIZ"): 1.0})
    yratio = pd.Series(0.8, index=levl.index)
    yratio[("XX020000", "POTA")] = 0.1                               # fully irrigated
    cwrt = pd.Series(3000.0, index=levl.index)
    cwrt[("XX010000", "SUGB")] = 0.0                                 # no CROPWAT requirement: no irrigation
    return units, nuts0_of, levl, levi, irr2, irr2_ms, uaar, uaar_ms, obs, yratio, cwrt


def _capri_objective(cv, rv, mv, levl, levi, irr2, irr2_ms, uaar):
    """whpd_ written out for the case (water_database.gms l. 554-583), independent of the module."""
    alloc = levi.groupby(level=0).sum()
    f = 0.0
    for m, d in irr2_ms.items():
        if d >= 1e-3:
            f += 200 * (mv[m] - d) ** 2 / d
    for r, d in irr2.items():
        if d >= 1e-3:
            f += 100 * (rv[r] - d) ** 2 / d
    for (r, c), Lv in levl.items():
        d = float(levi.get((r, c), 0.0))
        spp = Lv * max(0.001, (irr2[r] - float(alloc.get(r, 0.0))) / uaar[r])
        if d >= 1e-3:
            f += 50 * (cv[(r, c)] - d) ** 2 / max(0.001, Lv)
        elif c in W.WAGG_HIG:
            f += 10 * (cv[(r, c)] - spp) ** 2 / max(0.001, Lv)
        elif c in W.WAGG_LOW:
            f += 0.1 * (cv[(r, c)] - spp) ** 2 / max(0.001, Lv)
    return f


@pytest.mark.parametrize("ms_target", [60.0, 150.0])
def test_m_hpdIrrArea_rows_bounds_and_capris_optimum(ms_target):
    from scipy.optimize import minimize
    units, nuts0_of, levl, levi, irr2, irr2_ms, uaar, uaar_ms, obs, yratio, cwrt = _case(ms_target)
    cv, rv, mv, st = W.m_hpdIrrArea(units, nuts0_of, levl, levi, irr2, irr2_ms, uaar, uaar_ms, obs, yratio, cwrt)
    assert st == "Solved"
    # the rows: the crops add up to the region (irArea_), the regions to the member state (irAreaMS_)
    for r in units:
        assert cv[[k for k in cv.index if k[0] == r]].sum() == pytest.approx(rv[r], abs=1e-6)
    assert rv["XX010000"] + rv["XX020000"] == pytest.approx(mv["XX000000"], abs=1e-6)
    # the bounds: at most the crop's area, at least 0.001 where the region has an irrigated area; the fixed crops
    for k, Lv in levl.items():
        assert -1e-9 <= cv[k] <= Lv + 1e-9
    assert all(cv[k] >= 0.001 - 1e-9 for k in cv.index if k[0] == "XX010000" and k[1] != "SUGB")
    assert cv[("XX010000", "SUGB")] == 0.0
    assert cv[("XX020000", "POTA")] == pytest.approx(3.0)
    # CAPRI's optimum: no point of the feasible set has a lower whpd_ (an independent solve with SLSQP)
    keys = list(levl.index)
    fixed = {("XX010000", "SUGB"): 0.0, ("XX020000", "POTA"): 3.0}
    free = [k for k in keys if k not in fixed]

    def unpack(z):
        c = pd.Series(dict(zip(free, z)) | fixed)
        r = c.groupby(level=0).sum()
        return c, r, pd.Series({"XX000000": r["XX010000"] + r["XX020000"], "YY000000": r["YY010000"]})

    def f(z):
        c, r, m = unpack(z)
        return _capri_objective(c, r, m, levl, levi, irr2, irr2_ms, uaar)

    lo = [0.001 if k[0] == "XX010000" else 0.0 for k in free]
    res = minimize(f, np.array([cv[k] for k in free]) * 0.5 + 1.0, method="SLSQP",
                   bounds=list(zip(lo, [levl[k] for k in free])), options={"ftol": 1e-14, "maxiter": 2000})
    assert res.success
    port = _capri_objective(cv, rv, mv, levl, levi, irr2, irr2_ms, uaar)
    assert port <= res.fun + 1e-7 * max(1.0, abs(res.fun))
    # the terms' variables are unique: SLSQP's optimum has them where the port has them
    c2, r2, m2 = unpack(res.x)
    assert m2["XX000000"] == pytest.approx(mv["XX000000"], rel=1e-4)
    assert c2[("XX010000", "MAIZ")] == pytest.approx(cv[("XX010000", "MAIZ")], rel=1e-4)


def test_m_hpdIrrArea_crops_without_a_term_stay_closest_to_capris_starts():
    units, nuts0_of, levl, levi, irr2, irr2_ms, uaar, uaar_ms, obs, yratio, cwrt = _case()
    cv, rv, mv, st = W.m_hpdIrrArea(units, nuts0_of, levl, levi, irr2, irr2_ms, uaar, uaar_ms, obs, yratio, cwrt)
    # the second stage: min sum (v - start)^2 / L over ROOF and OFAR, start = LEVspp = L x share, so the extra
    # area the rows give them is proportional to L: the same share within a region
    for r in ("XX010000", "XX020000"):
        assert cv[(r, "ROOF")] / levl[(r, "ROOF")] == pytest.approx(cv[(r, "OFAR")] / levl[(r, "OFAR")], rel=1e-6)
    # a region without any irrigation data (Ireland's case): nothing ties its irrigated area, the crops stay at
    # CAPRI's start, the support 0.1% of their area (OFAR, PULS: no term; BARL: the low-probability term)
    for c in ("BARL", "OFAR", "PULS"):
        assert cv[("YY010000", c)] / levl[("YY010000", c)] == pytest.approx(0.001, rel=1e-5)


def test_water_fill_is_the_closest_point_with_the_total():
    from scipy.optimize import minimize
    start, den = np.array([0.1, 0.5, 2.0, 0.0]), np.array([10.0, 20.0, 5.0, 1.0])
    lo, up = np.zeros(4), np.array([10.0, 3.0, 2.5, 0.0])
    v = W._water_fill(start, den, lo, up, 9.0)
    assert v.sum() == pytest.approx(9.0, abs=1e-12)
    assert v[3] == 0.0 and v[1] == pytest.approx(3.0) and v[2] == pytest.approx(2.5)   # at their bounds
    ref = minimize(lambda z: ((z - start) ** 2 / den).sum(), start, method="SLSQP", bounds=list(zip(lo, up)),
                   constraints=[{"type": "eq", "fun": lambda z: z.sum() - 9.0}], options={"ftol": 1e-15})
    assert v == pytest.approx(ref.x, abs=1e-6)


def test_p_irriData_fao_shares():
    levl = pd.Series({("AL000000", "SWHE"): 50.0, ("AL000000", "PARI"): 2.0, ("AL000000", "OLIV"): 0.0,
                      ("TR100000", "MAIZ"): 30.0, ("BA000000", "BARL"): 20.0})
    before = pd.Series({("AL000000", "OLIV"): 0.3})
    shares = {"AL000000": 0.146, "TUR": 0.2, "BA000000": 0.002}
    ms_of = {"AL000000": "AL000000", "TR100000": "TUR", "BA000000": "BA000000"}
    levi, irsh, sh = W.p_irriData_fao(shares, levl, before, list(ms_of), ms_of)
    assert irsh[("AL000000", "SWHE")] == pytest.approx(0.146)
    assert irsh[("AL000000", "PARI")] == 1.0
    assert irsh[("AL000000", "OLIV")] == pytest.approx(0.3)            # no area: the estimate's share kept
    assert irsh[("TR100000", "MAIZ")] == pytest.approx(0.2)            # Turkey's units: TUR's share
    assert irsh[("BA000000", "BARL")] == pytest.approx(0.01)           # at least 1%
    assert levi[("AL000000", "SWHE")] == pytest.approx(0.146 * 50.0)


def test_p_irriData_bas_average_and_cap():
    idx = pd.MultiIndex.from_tuples([("R", "SWHE"), ("R", "MAIZ"), ("R", "PARI")])
    yrs = pd.DataFrame({2016: [10.0, 0.0, 5.0], 2017: [12.0, 0.0, 5.0], 2018: [0.0, 0.0, 5.0]}, index=idx)
    levi_bas = pd.Series([0.0, 7.0, 0.0], index=idx)                   # the crop water rules' BAS value (MAIZ)
    levl_bas = pd.Series([100.0, 20.0, 4.0], index=idx)
    levi, irsh = W.p_irriData_bas(yrs, levi_bas, levl_bas, (2016, 2017, 2018))
    assert levi[("R", "SWHE")] == pytest.approx(11.0)                  # the average over the years with an area
    assert levi[("R", "MAIZ")] == pytest.approx(7.0)                   # no year with an area: kept
    assert levi[("R", "PARI")] == pytest.approx(4.0)                   # at most the base area
    assert irsh[("R", "PARI")] == pytest.approx(1.0)


def test_p_irriData_fao_uaa_total_keeps_faostats_irrigated_area():
    # register FIX-20: the crops other than rice at the share keeping share x UAA, at least CAPRI's share, at most 1
    levl = pd.Series({("AL000000", "SWHE"): 50.0, ("AL000000", "PARI"): 2.0, ("AL000000", "MAIZ"): 30.0,
                      ("TR100000", "MAIZ"): 30.0})
    shares = {"AL000000": 0.146, "TUR": 0.2}
    ms_of = {"AL000000": "AL000000", "TR100000": "TUR"}
    uaar = {"AL000000": 400.0, "TR100000": 40.0}
    levi, irsh, _ = W.p_irriData_fao_uaa_total(shares, levl, uaar, pd.Series(dtype=float), list(ms_of), ms_of)
    al = sum(levi[k] for k in levi.index if k[0] == "AL000000")
    assert al == pytest.approx(0.146 * 400.0 if 0.146 * 400.0 <= 82.0 else 82.0)       # capped by the crops' area
    assert irsh[("AL000000", "PARI")] == 1.0
    assert irsh[("TR100000", "MAIZ")] == pytest.approx(0.2 * 40.0 / 30.0)            # 8 of 40 thousand ha UAA
    # never below CAPRI's share
    levi2, irsh2, _ = W.p_irriData_fao_uaa_total({"TUR": 0.2}, pd.Series({("TR100000", "MAIZ"): 30.0}),
                                                  {"TR100000": 10.0}, pd.Series(dtype=float), ["TR100000"],
                                                  {"TR100000": "TUR"})
    assert irsh2[("TR100000", "MAIZ")] == pytest.approx(0.2)
