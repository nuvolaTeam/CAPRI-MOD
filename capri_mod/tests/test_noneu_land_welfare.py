"""CAPRI's land owners' welfare in the non-EU market regions (reports/welfare.gms l. 345-400, %supremaMrk% on; register
DEP-43): its formula on CAPRI's own data (noneu_land_elas_2030.csv, noneu_land_market_2030.csv: p_elasLU, the trend point's land
and rents, the input price index) and its Green Deal step's rents gives the step's ProfitLandUse per region and land
type (capri_data/validation/greendeal_2030/noneu_landuse_welfare.csv, CAPRI's dataOut)."""
from pathlib import Path

import pandas as pd

from capri_mod.market.equations.welfare import p_cnstLU, p_hessLU, p_welfareRes_ProfitLanduse
from capri_mod.market.welfare import LU_ELA

DATA = Path(__file__).resolve().parents[2] / "capri_data"


def test_the_land_owners_surplus_is_capris_in_its_green_deal_step():
    el = pd.read_csv(DATA / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "noneu_land_elas_2030.csv", keep_default_na=False)
    lm = pd.read_csv(DATA / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "noneu_land_market_2030.csv", keep_default_na=False)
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


def test_the_fede_rows_land_columns_close_capris_profit_function():
    """The FEDE row's land columns (2 December 2026, register DEP-43): with the FEDE row turned as reports/welfare.gms
    l. 301-302 turn it and the land rows as the market has them, FEDE's line integral (its turned row, the model's
    ProfitFeed part) plus p_welfareRes_ProfitAgr_landRows with prod_land["FEDE"] = -g_lF (the land rows' FEDE
    coefficient by the Hessian's symmetry, as _welfare_agr_land builds it) gives CAPRI's F'(p1) - F'(p0) over the FEDE
    and land rows. FEDE and 2 land types, a symmetric netput Hessian."""
    import numpy as np
    from capri_mod.market.equations.welfare import p_welfareRes_ProfitAgr_landRows
    rng = np.random.default_rng(11)
    n, I = 3, 1.27
    A = rng.normal(size=(n, n))
    Hm = A @ A.T                                         # the market's Hessian: FEDE (0) and two land rows, symmetric
    cm = rng.normal(size=n) * 10
    p0 = rng.uniform(0.5, 2.0, size=n)
    p1 = p0 * rng.uniform(0.9, 1.1, size=n)
    T = np.array([-1.0, 1.0, 1.0])                       # welfare.gms l. 301-302: the FEDE row turned
    Hw, cw = T[:, None] * Hm, T * cm
    F = lambda p: cw @ p + 0.5 * p @ Hw @ p
    capri = (F(p1) - F(p0)) * I * 0.001
    P0, dP = p0 * I, (p1 - p0) * I
    g = Hm / I
    qF0 = cw[0] + Hw[0] @ p0                             # FEDE's (turned) quantity at the base
    L_F = (qF0 + 0.5 * Hw[0] @ (p1 - p0)) * dP[0] * 0.001
    names = ["FEDE", "l1", "l2"]
    L0 = {names[l]: float(cm[l] + Hm[l] @ p0) for l in (1, 2)}
    rent0 = {names[l]: float(P0[l]) for l in (1, 2)}
    d_rent = {names[l]: float(dP[l]) for l in (1, 2)}
    rows = {names[l]: {"FEDE": float(g[l, 0] * P0[0])} for l in (1, 2)}
    rho = {"FEDE": float(p1[0] / p0[0])}
    H_land = {(names[a], names[b]): float(g[a, b]) for a in (1, 2) for b in (1, 2)}
    prod_land = {"FEDE": {l: -rows[l]["FEDE"] / float(P0[0]) for l in rows}}
    got = L_F + p_welfareRes_ProfitAgr_landRows(L0, rent0, d_rent, rows, rho, H_land, prod_land, {"FEDE": float(P0[0])},
                                                rho, 1.0)
    assert abs(got - capri) < 1e-12 * max(1.0, abs(capri)), (got, capri)


def test_the_farms_profit_per_product_is_capris_in_its_reference_run():
    """CAPRI's attribution of the farms' profit to the netputs (reports/welfare.gms l. 289-339; register DEP-43) on the
    model's tables (WelfareMixin._welfare_xx1_params: the market supply Hessian, the constants by arm/cal_cnst_terms.gms,
    CAPRI's label order) and the prices of CAPRI's 2030 reference of the Green Deal group gives that run's PROFITAGR
    per product and land type (capri_data/validation/greendeal_2030/noneu_profitagr.csv, CAPRI's dataOut), in every
    region without a supply model in CAPRI; Switzerland's raw milk excepted (the tables carry no support for it)."""
    from capri_mod.market.equations.welfare import p_welfareRes_ProfitAgr_XX1
    from capri_mod.market.welfare import WelfareMixin
    from capri_mod.market.inputs import MarketInputs

    class _M(WelfareMixin):
        def _inp(self):
            return MarketInputs()
    P = _M()._welfare_xx1_params()
    # CAPRI's regions with supply models (RMSSUP: Norway, the UK, Turkey, the Western Balkans) report their supply
    # models' profit (welfare.gms l. 360-380); the model has their market function only (a registered difference)
    pr = pd.read_csv(DATA / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "noneu_market_prod_2030.csv", keep_default_na=False)
    rmssup = set(pr.rms[pr.rmssup.astype(int) == 1])
    chk = pd.read_csv(DATA / "validation" / "greendeal_2030" / "noneu_profitagr.csv", keep_default_na=False)
    chk = chk[chk.run == "ref"]
    n_reg = n_cells = 0
    worst = {}
    for rms, d in P.items():
        c = chk[chk.rms == rms].set_index("capri_x")
        if c.empty or rms in rmssup:
            continue
        ps_y = dict(d["ps0"])
        for z in d["order"]:
            if z in c.index and c.at[z, "ppri"] != "":
                ps_y[z] = float(c.at[z, "ppri"]) / d["inpe"]
        W = p_welfareRes_ProfitAgr_XX1(d["order"], d["cnst"], d["hess"], d["ps0"], ps_y, d["inpe"], d["q0"],
                                       d["ppri0"], d["XX"])
        rel = 0.0
        for z, w in W.items():
            if z in c.index and not (rms == "CH" and z == "MILK"):
                ref = float(c.at[z, "profitagr"])
                rel = max(rel, abs(w - ref) / max(1.0, abs(ref)))
                n_cells += 1
        worst[rms] = rel
        n_reg += 1
    bad = {k: v for k, v in worst.items() if v > 1e-5}
    assert n_reg >= 45 and n_cells > 1500, (n_reg, n_cells)
    assert not bad, sorted(bad.items(), key=lambda t: -t[1])[:8]


def test_the_runs_report_gives_capris_profit_per_product_at_its_prices():
    """WelfareMixin._welfare_agr_xx1, the report the market solve writes (MarketEquilibrium.welfare_products), at
    market price ratios, rent changes (the land solve's) and a raw milk ratio (the dairy block's) that give CAPRI's
    reference prices: CAPRI's PROFITAGR per product and land type, in the trade regions that are one CAPRI region
    without a supply model in CAPRI (Switzerland's raw milk excepted, as above)."""
    from types import SimpleNamespace
    from capri_mod.market.welfare import WelfareMixin
    from capri_mod.market.inputs import MarketInputs
    pr = pd.read_csv(DATA / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "noneu_market_prod_2030.csv", keep_default_na=False)
    rmssup = set(pr.rms[pr.rmssup.astype(int) == 1])
    chk = pd.read_csv(DATA / "validation" / "greendeal_2030" / "noneu_profitagr.csv", keep_default_na=False)
    chk = chk[chk.run == "ref"]

    class _M(WelfareMixin):
        EU, SUP = (), ()

        def _inp(self):
            return MarketInputs()
    m = _M()
    P = m._welfare_xx1_params()
    per_tr = {}
    for rms, d in P.items():
        per_tr.setdefault(d["tr"], []).append(rms)
    one = {tr: v[0] for tr, v in per_tr.items() if len(v) == 1 and v[0] not in rmssup}
    ratios, rents, milk = {}, {}, {}
    for tr, rms in one.items():
        d = P[rms]
        c = chk[chk.rms == rms].set_index("capri_x")
        for z in d["order"]:
            if z not in c.index or c.at[z, "ppri"] == "":
                continue
            p1, p0, sp = float(c.at[z, "ppri"]), d["ppri0"][z], d["supp"].get(z, 0.0)
            if z in d["lands"]:
                rents.setdefault(rms, {})[z] = p1 - p0
            elif z == "MILK":
                milk[tr] = 1.0 + (p1 - p0) / (p0 - sp)
            else:
                ratios.setdefault(tr, {})[d["code"][z]] = 1.0 + (p1 - p0) / (p0 - sp)
    m.ev = SimpleNamespace(land_now=True, dairy_world_last={tr: {"z": [v - 1.0]} for tr, v in milk.items()})
    m.land_by_type = lambda land: rents
    m._dairy_world_params = lambda: {tr: {"iM": 0} for tr in milk}
    r = pd.DataFrame.from_dict(ratios, orient="index").reindex(list(one)).fillna(1.0)
    t = m._welfare_agr_xx1(r)
    n, worst = 0, 0.0
    for (tr, z), v in t["ProfitAgr"].items():
        rms = one.get(tr)
        c = chk[chk.rms == rms].set_index("capri_x") if rms else None
        if c is None or z not in c.index or (rms == "CH" and z == "MILK"):
            continue
        ref = float(c.at[z, "profitagr"])
        worst = max(worst, abs(float(v) - ref) / max(1.0, abs(ref)))
        n += 1
    assert len(one) >= 30 and n > 1000, (len(one), n)
    assert worst < 1e-5, worst
