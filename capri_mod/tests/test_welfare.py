"""CAPRI's welfare report (reports/welfare.gms; capri_mod/market/welfare.py, audit M7)."""
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

DATA = Path(__file__).resolve().parents[2] / "capri_data" / "2017" / "market"
#: the 2030 run's market inputs (the GL demand of CAPRI's 2030 calibration, KNOWN_ISSUES K253)
DATA30 = Path(__file__).resolve().parents[2] / "capri_data" / "baselines" / "capri_greendeal_ref" / "1730" / "market"


def _gl_entry(rms="DE000000"):
    g = pd.read_csv(DATA30 / "gl_demand_goods_2030.csv", keep_default_na=False, na_values=[""])
    bb = pd.read_csv(DATA30 / "gl_demand_b_2030.csv")
    rg = pd.read_csv(DATA30 / "gl_demand_regions_2030.csv").set_index("rms")
    gg = g[g.rms == rms]
    names = list(gg.good)
    idx = {n: k for k, n in enumerate(names)}
    B = np.zeros((len(names), len(names)))
    for i_, j_, v in bb[bb.rms == rms][["i", "j", "b"]].itertuples(index=False):
        B[idx[i_], idx[j_]] = v
        B[idx[j_], idx[i_]] = v
    return {"B": B, "d": gg.d.to_numpy(float), "p0": gg.cpri.to_numpy(float) / 1000.0,
            "Y": float(rg.at[rms, "Y"]), "inha": float(rg.at[rms, "inha"])}, idx


def test_gl_money_metric_is_capri_equivalent_variation():
    """CSSP (welfare.gms l. 95-140): for a small price change of one good the money metric is minus the demand times
    the price change (Roy/Shephard); for a larger one it is above that (substitution); with several prices moving
    CAPRI's good-by-good sum stays close to the exact equivalent variation e(P0, u1) - Y of the GL system."""
    from capri_mod.market.welfare import WelfareMixin
    from capri_mod.market.demand import DemandMixin
    e, idx = _gl_entry()
    x0 = DemandMixin._gl_eval(e, e["p0"], 1.0) * 1000.0 / e["inha"]          # kg per head
    for g in ("PORK", "CHES"):
        k = idx[g]
        for h, tol in ((1e-4, 1e-4), (0.05, None)):
            p = e["p0"].copy()
            p[k] *= 1.0 + h
            ev = float(WelfareMixin._gl_money_metric(e, p).sum())
            lin = -x0[k] * e["p0"][k] * h
            if tol is not None:
                assert abs(ev / lin - 1.0) < tol
            else:
                assert lin < ev < 0.0
    rng = np.random.default_rng(0)
    p = e["p0"] * (1.0 + 0.1 * rng.standard_normal(len(e["p0"])))
    p[idx["INPE"]] = e["p0"][idx["INPE"]]
    seq = float(WelfareMixin._gl_money_metric(e, p).sum())
    G = lambda q: float(np.sqrt(q) @ e["B"] @ np.sqrt(q))
    exact = float(e["d"] @ e["p0"] + G(e["p0"]) * (e["Y"] - e["d"] @ p) / G(p) - e["Y"])
    assert abs(seq - exact) < 1e-2 * abs(exact)


def test_dairy_profit_is_the_integral_of_its_nq_function():
    """ProfitDairy (welfare.gms l. 205-260): the netput Hessian of each member state's block (products out, raw milk
    in) is symmetric, so the trapezoid over the block's linear DairyNQ_ is the exact integral along any path:
    a numerical line integral of the netputs over the margins agrees; a higher cheese price raises the dairies'
    profit, a higher raw milk price lowers it."""
    from capri_mod.market.dairy import DairyMixin
    from capri_mod.market.welfare import WelfareMixin

    class _D(DairyMixin):
        pass
    dp = pd.read_csv(DATA.parents[1] / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "dairy_processing_2030.csv")
    hh = pd.read_csv(DATA.parents[1] / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "dairy_hessian_2030.csv")
    ms = "FR000000"
    g = dp[dp.ms == ms].set_index("item")
    a = _D()._dairy_algebra([(g, {(e.row, e.col): e.h for e in hh[hh.ms == ms].itertuples()}, None)])
    ix = a["ix"]
    sgn = np.ones(len(a["items"]))
    sgn[a["iM"]] = -1.0
    z1 = np.zeros(a["G"].shape[1])
    z1[ix["CHES"]], z1[ix["MILK"]], z1[a["iF"]], z1[ix["BUTT"]] = 0.03, 0.02, -0.01, 0.05
    # line integral along z(t) = t z1, t in [0, 1] (Simpson, exact for the quadratic)
    ts = np.linspace(0.0, 1.0, 101)
    f = [float(np.sum(sgn * (a["Q0"] + a["G"] @ (t * z1)) * (a["Mm"] @ z1))) for t in ts]
    num = float(np.sum((f[:-1] + np.array(f[1:])) / 2.0) * (ts[1] - ts[0]))
    assert abs(WelfareMixin._dairy_profit(a, z1) - num) < 1e-6 * abs(num)
    z = np.zeros_like(z1); z[ix["CHES"]] = 0.01
    assert WelfareMixin._dairy_profit(a, z) > 0.0
    z = np.zeros_like(z1); z[ix["MILK"]] = 0.01
    assert WelfareMixin._dairy_profit(a, z) < 0.0


@pytest.mark.slow
def test_market_welfare_at_base_and_after_a_supply_shock():
    """The market's report at its base supply: CAPRI's levels, i.e. its base values (welfare_base_2030.csv: no change
    at the calibration point), tariffs and quota rents (the EU collects tariffs); the EU's consumer surplus is CAPRI's
    2030 reference level (household expenditure at the calibration prices); with 10% less EU beef the EU beef price
    rises, the EU's consumers lose and Brazil's farms gain."""
    from capri_mod.data.loaders import load_all_data
    from capri_mod.market.market_module import MarketModule
    mm = MarketModule(load_all_data(str(Path(__file__).resolve().parents[2] / "capri_data")))
    # CAPRI's base supply as a run passes it: one row per member state (the dairy block reads raw milk per member state;
    # until 12 November 2026 the two EU blocks' totals, whose milk no dairy received)
    exo = mm.capri_base_supply_rows()
    EU_ROWS = [r for r in exo.index if mm.eu_region_of_country(r) is not None]
    EU = list(mm.EU)                                           # CAPRI's two EU blocks (since 3 November 2026)
    eq0 = mm.solve(exogenous_supply=exo)
    # the second solve keeps the run's calibration (CAPRI's market calibration: calibrated once per run at CAPRI's calibration point)
    weu = lambda w, c: float(w.loc[EU, c].sum())                  # the EU's welfare: its blocks' sum
    w0 = eq0.welfare
    assert list(w0.columns) == list(mm.WELFARE_COMPONENTS) + ["Welfare"]
    assert np.isfinite(w0.to_numpy()).all()
    assert weu(w0, "TariffRev") > 0.0
    base = mm._welfare_base()
    for reg in w0.index:
        for c in mm.WELFARE_COMPONENTS:
            if c not in ("TariffRev", "TRQRents", "ProfitLandUse"):
                assert abs(w0.at[reg, c] - base.get(reg, {}).get(c, 0.0)) < 1e-6 * max(1.0, abs(w0.at[reg, c])), (reg, c)
    # the land owners at the calibration rents: their rent income at the trend point, land x rent of the types with an
    # own-rent elasticity (CAPRI's reports/welfare.gms l. 397-398, $ p_hessLU(RMS, luEla, luEla)), per trade region;
    # none for the EU (its supply models' ProfitLandUse)
    D = Path(__file__).resolve().parents[2] / "capri_data" / "2017" / "market"
    lm = pd.read_csv(D.parents[1] / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "noneu_land_market_2030.csv",
                     keep_default_na=False)
    el = pd.read_csv(D.parents[1] / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "noneu_land_elas_2030.csv",
                     keep_default_na=False)
    own = set(zip(el.rms[(el.lu == el.lu1) & (el.elas != 0.0)], el.lu[(el.lu == el.lu1) & (el.elas != 0.0)]))
    lm = lm[[(r, u) in own and a != 0.0 and b != 0.0 for r, u, a, b in zip(lm.rms, lm.lu, lm.land_kha, lm.rent)]]
    inc = (lm.land_kha * lm.rent * 0.001).groupby(lm.trade_region).sum()
    for reg in ("BRA", "USA", "CHN"):
        assert abs(w0.at[reg, "ProfitLandUse"] - inc[reg]) < 1e-6 * inc[reg], (reg, w0.at[reg, "ProfitLandUse"], inc[reg])
    assert weu(w0, "ProfitLandUse") == 0.0
    from capri_mod.tests._sources import read_source
    ref = read_source(Path(__file__).resolve().parents[2] / "capri_data" / "sources" / "raw" / "capri" / "results" / "ref2030_welfare.parquet")
    ref = ref[(ref["col"].str.upper() == "CSSP") & (ref["row"].str.upper() == "INCE")].set_index("region")["value"]
    gl = pd.read_csv(DATA30 / "gl_demand_goods_2030.csv")
    eu_rms = sorted(set(gl.loc[gl.model_region == "EU27", "rms"]))
    assert abs(weu(w0, "CSSP") - float(ref.reindex(eu_rms).sum())) < 1e-6 * weu(w0, "CSSP")
    exo1 = exo.copy()
    exo1.loc[EU_ROWS, "BEEF"] *= 0.9
    eq1 = mm.solve(exogenous_supply=exo1)
    w1 = eq1.welfare
    assert eq1.domestic_prices.at["EU27", "BEEF"] > eq0.domestic_prices.at["EU27", "BEEF"]
    assert weu(w1, "CSSP") < weu(w0, "CSSP")
    # dearer beef: the farms of the beef exporters without supply models gain
    assert w1.at["BRA", "ProfitAgr"] > w0.at["BRA", "ProfitAgr"]
