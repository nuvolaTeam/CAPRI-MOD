"""CAPRI's land owners' welfare in the non-EU market regions (reports/welfare.gms l. 345-400, %supremaMrk% on; register
DEP-43): its formula on CAPRI's own data (noneu_land_elas.csv, noneu_land_market.csv: p_elasLU, the trend point's land
and rents, the input price index) and its Green Deal step's rents gives the step's ProfitLandUse per region and land
type (capri_data/validation/greendeal_2030/noneu_landuse_welfare.csv, CAPRI's dataOut)."""
from pathlib import Path

import pandas as pd

from capri_mod.market.equations.welfare import p_cnstLU, p_hessLU, p_welfareRes_ProfitLanduse
from capri_mod.market.welfare import LU_ELA

DATA = Path(__file__).resolve().parents[2] / "capri_data"


def test_the_land_owners_surplus_is_capris_in_its_green_deal_step():
    el = pd.read_csv(DATA / "2017" / "market" / "noneu_land_elas.csv", keep_default_na=False)
    lm = pd.read_csv(DATA / "2017" / "market" / "noneu_land_market.csv", keep_default_na=False)
    chk = pd.read_csv(DATA / "validation" / "greendeal_2030" / "noneu_landuse_welfare.csv", keep_default_na=False)
    n = moved = 0
    worst = 0.0
    for rms, g in lm.groupby("rms"):
        e = el[el.rms == rms]
        cg = chk[chk.rms == rms].set_index("lu")
        if e.empty or cg.empty:
            continue
        lev, rnt = dict(zip(g.lu, g.land_kha)), dict(zip(g.lu, g.rent))
        L = [u for u in LU_ELA if lev.get(u) and rnt.get(u)]
        inpe = float(e.inpe.iloc[0])
        H = {(a, b): p_hessLU(v, lev[a], rnt[b], inpe) for a, b, v in zip(e.lu, e.lu1, e.elas)
             if a in L and b in L and v != 0.0}
        c = {a: p_cnstLU(lev[a], {b: h for (a_, b), h in H.items() if a_ == a}, rnt, inpe) for a in L}
        sim = {u: float(cg.at[u, "d_area"]) for u in L}
        W = p_welfareRes_ProfitLanduse(L, lev, rnt, sim, inpe, H, c)
        for u in L:
            ref = float(cg.at[u, "profit_landuse"])
            worst = max(worst, abs(W[u] - ref) / max(1.0, abs(ref)))
            moved += abs(sim[u] - rnt[u]) > 1e-9 * abs(rnt[u])
        n += 1
    assert n == 45
    assert moved > 50, "the step moves the free rents: the check covers the change, not only the base"
    assert worst < 1e-12, worst


def test_the_rents_shift_in_the_universes_order_not_the_declared_one():
    """The loop's order matters (the cross terms): the declared order would miss CAPRI's numbers."""
    assert LU_ELA == ("FORE", "ARTIF", "OLND", "TCRP", "FODFAL", "FRUN")


def test_the_land_rows_complete_capris_profit_function_in_both_signs():
    """p_welfareRes_ProfitAgr_landRows added to the products' line integrals gives CAPRI's F(p1) - F(p0) over the
    products' and the land rows (reports/welfare.gms l. 296-328): with the land rows as the market has them (sign 1,
    CAPRI's code) and turned back (sign -1). A symmetric netput Hessian of 3 products and 2 land types; the market
    turns the land rows (arm/market1.gms l. 593)."""
    import numpy as np
    from capri_mod.market.equations.welfare import p_welfareRes_ProfitAgr_landRows
    rng = np.random.default_rng(7)
    nP, nL, I = 3, 2, 1.27
    n = nP + nL
    A = rng.normal(size=(n, n))
    Hn = A @ A.T                                         # netputs: a convex profit function
    cn = rng.normal(size=n) * 10
    p0 = rng.uniform(1.0, 3.0, size=n)
    p1 = p0 * rng.uniform(0.9, 1.1, size=n)
    land = list(range(nP, n))
    T = np.ones(n)
    T[land] = -1.0
    Hm, cm = T[:, None] * Hn, T * cn                      # the market's: the land rows turned
    q = lambda p: cm + Hm @ p                             # the market's quantities, land positive
    P0, P1 = p0 * I, p1 * I
    dP = P1 - P0
    prod_part = sum((q(p0)[z] + 0.5 * (Hm[z] @ (p1 - p0))) * dP[z] for z in range(nP)) * 0.001
    names = [f"x{i}" for i in range(n)]
    g = Hm / I
    L0 = {names[l]: float(q(p0)[l]) for l in land}
    rent0 = {names[l]: float(P0[l]) for l in land}
    d_rent = {names[l]: float(dP[l]) for l in land}
    rows = {names[l]: {names[y]: float(g[l, y] * P0[y]) for y in range(nP)} for l in land}
    rho = {names[y]: float(P1[y] / P0[y]) for y in range(nP)}
    H_land = {(names[a], names[b]): float(g[a, b]) for a in land for b in land}
    prod_land = {names[z]: {names[l]: float(g[z, l]) for l in land} for z in range(nP)}
    P0d = {names[z]: float(P0[z]) for z in range(nP)}
    for sign, Hw, cw in ((1.0, Hm, cm), (-1.0, Hn, cn)):
        F = lambda p: cw @ p + 0.5 * p @ Hw @ p
        capri = (F(p1) - F(p0)) * I * 0.001
        got = prod_part + p_welfareRes_ProfitAgr_landRows(L0, rent0, d_rent, rows, rho, H_land, prod_land, P0d, rho,
                                                          sign)
        assert abs(got - capri) < 1e-12 * max(1.0, abs(capri)), (sign, got, capri)
