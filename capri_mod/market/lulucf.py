r"""CAPRI's LULUCF block of the market model for its regions without supply models (lulucf_market; arm/market_model.gms
l. 2001-2372, the equations in capri_mod/market/equations/market_model/lulucf.py): the coefficients of the market's
call of envind/calc_lulucf_carbon.gms (capmod.gms l. 588: the regions are their own member states, DATA the
calibration's levels), the active contributions (reg_lu_emi, arm/prep_market.gms l. 185-205) and a region's
emissions per final land class, GLUC and carbon cost per ha at its land and transitions.

The land: the market's land types (LandSupplyMNL_'s FORE, ARTIF, OLND, TCRP, FODFAL, FRUN; INLW fixed) and the classes
and ARAC, GRAS, TGRS linked by the shares p_shFstInSecMrk (LinkLuWithShares_; capri_mod/market/luc.py). At the
calibration they are CAPRI's DATA(rms, cols, "LEVL", "Y") of the 45 regions within 1.3e-13 (checked 29 November 2026
against sim_ini_21730: 629 levels).
"""
from __future__ import annotations

from typing import Dict, Iterable, Mapping, Optional

from capri_mod.market.equations.market_model import lulucf as L

#: the land the block reads besides the market's land types and INLW: the classes and the shares' targets
LINKED = ("GRAS", "TGRS", "ARAC", "CROP", "GRSLND", "WETLND", "RESLND", "FORE", "ARTIF")
#: the burning gases and the histosols' (reg_lu_emi, prep_market.gms l. 191-202)
BURN, HIS = ("CO2BUR", "CH4BUR", "N2OBUR"), ("CO2HIS", "CH4HIS")


def land_levels(d: Mapping, land: Mapping[str, float]) -> Dict[str, float]:
    """The market region's land types with INLW and the linked levels (LINKED) by LinkLuWithShares_: GRAS and TGRS
    as FODFAL's shares first, then the classes and ARAC. d: luc.LucParams' region (shares, inlw)."""
    from capri_mod.market.equations.market_model.land import LinkLuWithShares_
    lv = dict(land)
    lv["INLW"] = float(d["inlw"])
    for k in ("GRAS", "TGRS"):
        lv[k] = LinkLuWithShares_(d["shares"], lv, k)
    for k in LINKED[2:]:
        lv[k] = LinkLuWithShares_(d["shares"], lv, k)
    return lv


def market_call(regions: Iterable[str], data_t: Mapping, data_bas: Mapping, inputs: Optional[Dict[str, dict]] = None,
                sets=None) -> Dict[str, dict]:
    """calc_lulucf_carbon for the market regions (capmod.gms l. 588: RS and MSact the regions, r_ragg the identity,
    data_MSact the regions' data_t; no CORF, which prep_lulucf_carbon.gms sets for the member states only). data_t,
    data_bas {(rms, cols): level at "Y", at "BAS"} (land_levels' classes and GRAS, GRSLND, ARAC, FRUN). Returns the
    derived parameters with p_CN, p_biomassJrc and p_SOCfactorJRC (the rows' inputs)."""
    from capri_mod.environmental.equations.calc_lulucf_carbon import LulucfSets, calc_lulucf_carbon
    from capri_mod.environmental.lulucf import read_inputs
    RS = tuple(regions)
    inputs = inputs or read_inputs()
    sets = sets or LulucfSets.load()
    inp = dict(inputs, data_t=dict(data_t), data_bas=dict(data_bas), data_CORF={}, data_MSact=dict(data_t))
    out = calc_lulucf_carbon(inp, RS, RS, {r: (r,) for r in RS}, sets)
    out["p_CN"] = {r: inputs["p_CN"][r] for r in RS if r in inputs["p_CN"]}
    out["p_biomassJrc"], out["p_SOCfactorJRC"] = inputs["p_biomassJrc"], inputs["p_SOCfactorJRC"]
    return out


def reg_lu_emi(coef: Mapping, rms: str, level_y: Mapping[str, float]) -> Dict[str, set]:
    r"""The region's active contributions {gas: transitions (CO2BIO, CO2SOI, N2OSOI, the burning) or final classes (the
    histosols)}: CO2BIO where the initial or the final class has a biomass CO2 per ha, CO2SOI where CAPRI's transition
    has a level at "Y" (level_y {lucpos: 1000 ha}, its calibration), N2OSOI as CO2SOI with a C:N ratio, the burning
    where the transition has a factor, the histosols of CROP and GRSLND where the class has one.

    CAPRI's GAMS (arm/prep_market.gms l. 185-202):

@@GAMS arm/prep_market.gms 185-202@@
    """
    from capri_mod.data.definitions import capri_pairs
    b = {(it, c): v for (r, it, c), v in coef["p_BioHisBur"].items() if r == rms}
    g = lambda it, c: abs(float(b.get((it, c), 0.0) or 0.0))  # noqa: E731
    luc3 = capri_pairs("LUC_fromLU_toLU1")
    out = {"CO2BIO": {lp for lp, c0, c1 in luc3 if g("CO2BIO", c0) + g("CO2BIO", c1) > 0},
           "CO2SOI": {lp for lp, _c0, _c1 in luc3 if float(level_y.get(lp, 0.0) or 0.0)}}
    out["N2OSOI"] = set(out["CO2SOI"]) if coef["p_CN"].get(rms) else set()
    for gas in BURN:
        out[gas] = {lp for lp, _c0, _c1 in luc3 if g(gas, lp)}
    for gas in HIS:
        out[gas] = {c for c in ("CROP", "GRSLND") if g(gas, c)}
    return out


def region_accounts(rms: str, coef: Mapping, v_lucpos: Mapping[str, float], lv: Mapping[str, float],
                    active: Mapping[str, set], perton: float = 0.0, has_FRUN: bool = True,
                    has_GRAS: bool = True) -> Dict[str, object]:
    """The block's rows for one market region (the equations of market/equations/market_model/lulucf.py) at its
    transitions v_lucpos {lucpos: 1000 ha} and land lv (land_levels). The variables CAPRI fixes at the coefficients
    (arm/set_start_val.gms l. 323-331) take them; the agricultural classes' biomass CO2 per ha, their SOC factors and
    grassland's SOC are the rows' values at the land shares. perton: the region's price on GLUC (EUR per t CO2-eq).
    Returns {"by_class": {gas: {class: kt}}, "total": {gas: kt}, "GLUC": {class: kt CO2-eq}, "cost": {class: EUR per
    ha}, "landshare": {...}}."""
    from capri_mod.data.definitions import capri_pairs, capri_set
    from capri_mod.environmental.lulucf import p_globWarmPot
    CLIMZONE = capri_set("climzone")
    luClassAgr, luClassMain, mainluc = capri_set("luClassAgr"), capri_set("luClassMain"), capri_set("mainluc")
    luc3 = capri_pairs("LUC_fromLU_toLU1")
    to_cls = capri_pairs("luc_to_luClass")
    ls = L.landshareMrk_(lv, has_FRUN, has_GRAS)
    bhb = {(it, c): v for (r, it, c), v in coef["p_BioHisBur"].items() if r == rms}
    agr = [c for c in luClassAgr if bhb.get(("CO2BIO", c))]
    bhb.update({("CO2BIO", c): v for c, v in L.bioMassPerHaMrk_(
        {(j, cz): v for (r, j, cz), v in coef["p_biomassJrc"].items() if r == rms},
        {(cz, j): v for (r, cz, j), v in coef["p_sharClimLuJRC"].items() if r == rms}, ls, CLIMZONE, agr).items()})
    psc = {(cz, c, it): v for (r, cz, c, it), v in coef["p_soilCarbon"].items() if r == rms}
    vsc = {(cz, c): v for (cz, c, it), v in psc.items() if it == "SOC"}
    vsc.update(L.socGrslndMrk_(psc, ls, CLIMZONE))
    vf = {(c, cz): v for (r, c, cz), v in coef["p_SOCfactor"].items() if r == rms}
    free = [(c, cz) for (c, cz), v in vf.items() if c in luClassAgr and v and psc.get((cz, c, "climSh"))]
    vf.update(L.SOCFactorMrk_({(cz, j): v for (r, cz, j), v in coef["p_SOCfactorJRC"].items() if r == rms},
                              {cz: v for (c, cz), v in vf.items() if c == "FORE"}, ls, free))
    by = {"CO2BIO": L.GWPCO2BIOMrkLu_(v_lucpos, bhb, [t for t in luc3 if t[0] in active["CO2BIO"]]),
          "CO2SOI": L.GWPCO2SOIMrkLu_(v_lucpos, vsc, vf, psc, [t for t in luc3 if t[0] in active["CO2SOI"]],
                                      mainluc, luClassMain, CLIMZONE)}
    cn = coef["p_CN"].get(rms)
    by["N2OSOI"] = L.GWPN2OSOIMrkLu_({c: v for c, v in by["CO2SOI"].items()}, cn) if cn and active["N2OSOI"] else {}
    for gas, f in (("CO2BUR", L.GWPCO2BURMrkLu_), ("CH4BUR", L.GWPCH4BURMrkLu_), ("N2OBUR", L.GWPN2OBURMrkLu_)):
        by[gas] = f(v_lucpos, bhb, [(lp, c) for lp, c in to_cls if lp in active[gas]])
    by["CO2HIS"] = L.GWPCO2HISMrkLU_(lv, bhb, sorted(active["CO2HIS"]))
    by["CH4HIS"] = L.GWPCH4HISMrkLU_(lv, bhb, sorted(active["CH4HIS"]))
    gluc = L.GWPglucMrkLu_(by, p_globWarmPot)
    cost = {c: L.glucCostPerHa_(perton, v, lv.get(c, 0.0)) for c, v in gluc.items()} if perton else {}
    return {"by_class": by, "total": {g_: L.GWPCO2BIOMrk_(v) for g_, v in by.items()}, "GLUC": gluc, "cost": cost,
            "landshare": ls}


#: the levels of the market call's data_t (calc_lulucf_carbon's DATA(rs, cols, "LEVL", "Y"))
DATA_T_COLS = ("FORE", "ARTIF", "CROP", "WETLND", "GRSLND", "RESLND", "GRAS", "ARAC", "FRUN")


def land_type_cost(u: str, cost: Mapping[str, float], shares: Mapping[str, Mapping[str, float]]) -> float:
    """The GLUC cost per ha in the rent of land type u (EUR per ha): for TCRP, FRUN and FODFAL rentFromProdpriceLand_'s
    term, for FORE, OLND and ARTIF rentForForeOlndArtif_'s, D_AREA less its rent (the classes' costs at the shares
    p_shFstInSecMrk(class, u)). cost {class: EUR per ha}; shares {target: {source: share}} (luc.LucParams)."""
    sh = {(t, s_): float(v) for t, d in shares.items() for s_, v in d.items()}
    if u in ("TCRP", "FRUN", "FODFAL"):
        return L.rentFromProdpriceLand_glucCost(u, cost, sh)
    from capri_mod.market.luc import LU_CLASSES
    return -L.rentForForeOlndArtif_(0.0, u, cost, sh, LU_CLASSES)


class LulucfMarketMixin:
    """MarketModule's LULUCF block outside the EU (lulucf_market): the coefficients once per run (the market call at
    the calibration's land, CAPRI's DATA "Y", and the base land, luc_market_land_bas.csv), and under the scenario's
    price on the market regions' GLUC (seen.gluc_tax_noneu) the GLUC cost per ha in the land rents (ev.gluc_cost_now)
    with the block's accounts (ev.lulucf_now), at the land of the latest land solve."""

    def _lulucf_mrk(self) -> Optional[dict]:
        c = getattr(self, "_lulucf_mrk_cache", None)
        if c is not None:
            return c or None
        prm, P = self._luc_params(), self._noneu_land_params()
        bas = self._inp().csv("luc_market_land_bas.csv", required=False, keep_default_na=False)
        if prm is None or not P or bas is None:
            self._lulucf_mrk_cache = False
            return None
        lv0 = self.noneu_land_levels(None)
        RS = sorted(r for r in prm.regions if r in lv0)
        data_t = {}
        for r in RS:
            lv = land_levels(prm.regions[r], lv0[r])
            data_t.update({(r, k): float(lv[k]) for k in DATA_T_COLS if lv.get(k)})
        data_bas = {(str(t.rms), str(t.cols)): float(t.bas_kha) for t in bas.itertuples(index=False)}
        coef = market_call(RS, data_t, data_bas)
        self._lulucf_mrk_cache = {
            "RS": RS, "coef": coef,
            "active": {r: reg_lu_emi(coef, r, dict(zip(prm.regions[r]["pos"], prm.regions[r]["level_cal"]))) for r in RS},
            "flags": {r: (bool(data_t.get((r, "FRUN"))), bool(data_t.get((r, "GRAS")))) for r in RS}}
        return self._lulucf_mrk_cache

    def lulucf_region(self, r: str, dr, gc, perton: float):
        """The block's rows of market region r (region_accounts) at the land of its free rents' change dr with the
        GLUC cost per ha gc in the rents (luc.noneu_land_levels_region; None: the calibration, no cost), the
        transitions of luc_market at its final classes, and the land types' GLUC cost per ha at them (zeros without
        a price): by market.lulucf_cost_form, "capri" glucCostPerHa_ in rentFromProdpriceLand_'s and
        rentForForeOlndArtif_'s terms (land_type_cost), "marginal" gluc_marginal_cost. (accounts, the cost per ha in
        the order of the land block's types)."""
        import numpy as np
        from capri_mod.settings import current as _settings
        P = self._noneu_land_params()
        lv = self.noneu_land_levels_region(r, dr, gc)
        a = self.lulucf_accounts_at(r, lv, perton)
        lu = P[r]["lu"] if r in P else ()
        if not perton:
            return a, np.zeros(len(lu))
        if str(_settings().get("market.lulucf_cost_form")) == "marginal":
            return a, self.gluc_marginal_cost(r, lv, perton)
        d = self._luc_params().regions[r]
        return a, np.array([land_type_cost(u, a["cost"], d["shares"]) for u in lu])

    def lulucf_accounts_at(self, r: str, lv: Mapping[str, float], perton: float, luc_tol: Optional[float] = None) -> dict:
        """region_accounts of market region r at its land types lv ({FORE, ARTIF, OLND, TCRP, FODFAL, FRUN: 1000 ha}):
        the transitions of luc_market at the final classes lv gives (to luc_tol, None: market.luc_tol), the block's
        rows at them."""
        import numpy as np
        from capri_mod.market.luc import final_classes, solve_region
        from capri_mod.settings import current as _settings
        M, d = self._lulucf_mrk(), self._luc_params().regions[r]
        x, info = solve_region(d, final_classes(d, lv), tol=luc_tol)
        if info["residual"] > float(_settings().get("market.luc_accept_tol")) * max(1.0, float(np.max(d["initial"]))):
            raise RuntimeError(f"market: the land-use change of {r} did not solve (residual {info['residual']:.3g})")
        return region_accounts(r, M["coef"], dict(zip(d["pos"], (float(v) for v in x))), land_levels(d, lv),
                               M["active"][r], perton, *M["flags"][r])

    def gluc_marginal_cost(self, r: str, lv: Mapping[str, float], perton: float):
        r"""Beyond CAPRI (market.lulucf_cost_form "marginal"; register BEYOND-14): the land types' GLUC cost per ha
        from each type's marginal GLUC instead of the classes' averages (CAPRI's glucCostPerHa_). With E(L) the
        region's GLUC (kt CO2-eq; the sum of GWPglucMrkLu_ over the classes) at the land types L (the transitions
        luc_market gives at the final classes), g_u its derivative along one more ha of type u taken from all types
        in proportion to their land (the land total fixed, as the transitions' balances need), and A the land
        total:

            gc_u = perton (g_u + E / A),   g_u = dE(L + h (e_u - L / A)) / dh at h = 0,

        so that sum_u L_u gc_u = perton E, CAPRI's total cost of the region's GLUC (sum_c v_glucCostPerHa(c) v_land(c)
        = perton sum_c GLUC(c)), shared by the types as their hectares change the GLUC (the conversions an extra
        hectare needs) rather than as the class averages (which spread the conversions' GLUC over all of the class's
        land). The derivative by central differences (forward ones for a type with less land than twice the step), a
        step of market.lulucf_marginal_step of the land total (smooth down to 1e-7 since KNOWN_ISSUES K222; at 1e-4
        a small type's derivative is 4% off, Africa's ARTIF), the transitions to market.lulucf_marginal_luc_tol (at
        luc_market's own tolerance they move the derivative by about 1e-5 of itself; 29 November 2026, Brazil,
        Russia, Algeria, Taiwan). In the order of the land block's types.

        Experimental, not recommended as it stands: CAPRI's GLUC is the year's flow of the transitions, a fifth of a
        hectare's stock change per year (p_lucAnnualFac 5), so the marginal charge of a hectare's change recurs in
        every year's rent where the emission happens once. At the base prices with EUR 10 per t (29 November 2026)
        it settles in every region (9.5 s, residual 8.6e-7) but the land response is extreme: Brazil's other land
        -100%, its forest +36%, Canada's forest +70%, Russia's +52%, the regions' GLUC -134 Gt CO2-eq, several types
        below CAPRI's land bounds; CAPRI's form gives forest +22.5 million ha (+0.4% to +1.6%) and +848 Mt."""
        import numpy as np
        from capri_mod.settings import current as _settings
        lu = self._noneu_land_params()[r]["lu"]
        L = np.array([float(lv[u]) for u in lu])
        A = float(L.sum())
        tol = float(_settings().get("market.lulucf_marginal_luc_tol"))
        E = lambda v: sum(self.lulucf_accounts_at(r, dict(zip(lu, v)), perton, tol)["GLUC"].values())  # noqa: E731
        E0 = E(L)
        h = float(_settings().get("market.lulucf_marginal_step")) * A
        g = np.empty(len(lu))
        for i in range(len(lu)):
            dv = -L / A
            dv[i] += 1.0
            # forward where the type has less land than the step takes away
            g[i] = ((E(L + h * dv) - E(L - h * dv)) / (2.0 * h) if L[i] > 2.0 * h else (E(L + h * dv) - E0) / h)
        # sum_u L_u g_u is 0 for exact derivatives (the directions sum to none); the differences' error taken out so
        # that the total cost is CAPRI's exactly
        return perton * (g - float(L @ g) / A + E0 / A)

    def noneu_lulucf(self, land, perton: float) -> dict:
        """{rms: region_accounts(...)} of the market regions at the land markets' solution land ({rms: the free rents'
        change}, noneu_land_solve; None: the calibration) and the GLUC cost per ha the solve took (ev.gluc_cost_now);
        perton the price on GLUC (the cost per ha with it). {} without the block's data."""
        M = self._lulucf_mrk()
        if not M:
            return {}
        gcs = getattr(self.ev, "gluc_cost_now", None) or {}
        return {r: self.lulucf_region(r, (land or {}).get(r), gcs.get(r), perton)[0]
                for r in self._noneu_land_params() if r in M["active"]}

    def noneu_land_gluc_solve(self, ratio, milk_ratio=None, fede=None, start=None):
        r"""The land markets with CAPRI's v_glucCostPerHa (glucCostPerHa_, arm/market_model.gms l. 2357-2366) in their
        rents under a price on the market regions' GLUC: per market region the free rents' change dr that clears its
        land market (land_market.noneu_land_region) at the cost per ha gc, and gc the cost at that land
        (lulucf_region): gc = G(gc), solved per region by Newton's method on G(gc) - gc, its Jacobian by forward
        differences, kept for the next steps and solves and taken afresh where a step does not halve the residual,
        with a backtracking line search; where it does not settle from the latest cost, along the price from no cost
        (_gluc_continuation). CAPRI solves the block simultaneously with the rest of m_globMarket; a plain
        iteration gc <- G(gc) swings (Brazil at EUR 10 per t, 29 November 2026) and a damped one diverges at EUR 100
        (register DEP-44). ratio, milk_ratio, fede, start: noneu_land_solve's. Without a price (seen.gluc_tax_noneu) or
        the block's data: noneu_land_solve, no cost (CAPRI fixes v_glucCostPerHa at 0, arm/set_start_val.gms l.
        721-723). Sets ev.gluc_cost_now and ev.lulucf_now; returns (land, the largest change of the cost per ha from
        the previous solve's, relative to the cost, at least EUR 1 per ha)."""
        import numpy as np
        from capri_mod.settings import current as _settings
        perton = float(getattr(self.seen, "gluc_tax_noneu", None) or 0.0)
        M = self._lulucf_mrk() if perton else None
        if not M:
            self.ev.gluc_cost_now = None
            return self.noneu_land_solve(ratio, milk_ratio, fede, start), 0.0
        P = self._noneu_land_params()
        old = getattr(self.ev, "gluc_cost_now", None) or {}
        tol = float(_settings().get("market.lulucf_tol"))
        nmax = int(_settings().get("market.lulucf_newton_max"))
        jac = self.ev.setdefault("gluc_jac", {})
        land, gcs, acc, change, worst = {}, {}, {}, 0.0, None
        for rms, d in P.items():
            if d["tr"] not in ratio.index or not d["free"]:
                continue
            base = self.noneu_land_base(rms, ratio, milk_ratio, fede)
            st = (start or {}).get(rms)
            if rms not in M["active"]:
                land[rms] = self.noneu_land_region(rms, ratio, start=st, base=base)
                continue
            g0 = old.get(rms)
            try:
                land[rms], gcs[rms], acc[rms] = self._gluc_fixed_point(rms, ratio, base, st, g0, perton, tol, nmax,
                                                                       jac)
            except RuntimeError:
                land[rms], gcs[rms], acc[rms] = self._gluc_continuation(rms, ratio, base, st, perton, tol, nmax, jac)
            c = float(np.max(np.abs(gcs[rms] - (np.zeros_like(gcs[rms]) if g0 is None else g0))
                             / np.maximum(np.abs(gcs[rms]), 1.0)))
            if c > change:
                change, worst = c, rms
        self.ev.gluc_cost_now, self.ev.lulucf_now = gcs, acc
        self._gluc_worst = (worst, change)
        self._gluc_bounds_check(land, gcs)
        return land, change

    def _gluc_bounds_check(self, land, gcs):
        """A warning where the land of a market region under the GLUC price is below CAPRI's lower bounds on the land
        types (v_land.lo, arm/define_land_params.gms l. 593 and 602: 0.2 of the calibration's level, ARTIF 0.9), which
        the model does not impose (CAPRI's solve would meet the bound there)."""
        below = []
        for rms, gc in gcs.items():
            lv, l0 = self.noneu_land_levels_region(rms, land[rms], gc), self.noneu_land_levels_region(rms)
            below += [f"{rms} {u}" for u in lv if l0[u] and lv[u] < (0.9 if u == "ARTIF" else 0.2) * l0[u]]
        if below:
            import warnings
            warnings.warn("market: under the price on the market regions' GLUC the land of " + ", ".join(below)
                          + " is below CAPRI's lower bounds on the land types (v_land.lo, arm/define_land_params.gms l. "
                          "593 and 602), which the model does not impose", stacklevel=2)

    def _gluc_fixed_point(self, rms, ratio, base, start, gc0, perton, tol, nmax, jac):
        """noneu_land_gluc_solve's Newton for one region: (dr, gc, accounts) with |G(gc) - gc| below tol relative to
        the cost (at least EUR 1 per ha) in every land type; the line search on the Euclidean norm of G(gc) - gc in EUR
        per ha (a fixed scale: Newton's step is a descent direction for it, not for the residual relative to the
        moving cost); jac {rms: the latest Jacobian of G(gc) - gc}."""
        import numpy as np
        from capri_mod.settings import current as _settings
        n = len(self._noneu_land_params()[rms]["lu"])

        def G(g_, st_):
            dr_ = self.noneu_land_region(rms, ratio, start=st_, gc=g_, base=base)
            a_, c_ = self.lulucf_region(rms, dr_, g_, perton)
            return dr_, a_, c_

        def rel(c_, g_):
            return (c_ - g_) / np.maximum(np.abs(c_), 1.0)
        gc = np.zeros(n) if gc0 is None else np.asarray(gc0, float).copy()
        dr, a, c = G(gc, start)
        res = float(np.linalg.norm(c - gc))
        J, fresh = jac.get(rms), False
        if J is None and str(_settings().get("market.lulucf_cost_form")) == "marginal":
            # the marginal cost moves little with the land: the plain step gc <- G(gc) first (the Jacobian -I), the
            # differences' Jacobian only where it does not halve the residual
            J = -np.eye(n)
        for _ in range(nmax):
            if float(np.max(np.abs(rel(c, gc)))) < tol:
                return dr, gc, a
            if J is None:
                J, fresh = np.empty((n, n)), True
                for j in range(n):
                    h = 1e-5 * max(abs(gc[j]), 1.0)
                    e = gc.copy()
                    e[j] += h
                    J[:, j] = ((G(e, dr)[2] - e) - (c - gc)) / h
                jac[rms] = J
            step = np.linalg.lstsq(J, gc - c, rcond=None)[0]
            t, ok = 1.0, False
            while t >= 1.0 / 64:
                g1 = gc + t * step
                dr1, a1, c1 = G(g1, dr)
                r1 = float(np.linalg.norm(c1 - g1))
                if r1 < (1.0 - 1e-4 * t) * res:
                    ok = True
                    break
                t *= 0.5
            if ok:
                # a kept Jacobian taken afresh where its step does not halve the residual
                if not fresh and r1 > 0.5 * res:
                    J = None
                gc, dr, a, c, res, fresh = g1, dr1, a1, c1, r1, False
            elif fresh:
                break
            else:
                J = None
        raise RuntimeError(f"market: the GLUC cost per ha of {rms} and its land market did not settle together "
                           f"(residual {float(np.max(np.abs(rel(c, gc)))):.3g} relative to the cost)")

    def _gluc_continuation(self, rms, ratio, base, start, perton, tol, nmax, jac):
        """noneu_land_gluc_solve's fixed point of one region along the price: from no cost, each solve at a higher
        share of the price from the previous (an eighth of it, halved down to 1/512 where a solve does not settle),
        the branch of solutions that starts at the land without the price. Raises where it ends below the price:
        CAPRI's rows then have no solution near that branch (the cost per ha of a class, its GLUC over its land,
        growing faster than the cost moves the land in the rents; Algeria's and Brazil's forest above EUR 50 per t
        at the base prices, 29 November 2026)."""
        sh, step, gc, dr = 0.0, 0.125, None, start
        while sh < 1.0:
            s1 = min(1.0, sh + step)
            try:
                dr1, gc1, a1 = self._gluc_fixed_point(rms, ratio, base, dr, gc, perton * s1, tol, nmax, jac)
            except RuntimeError:
                step *= 0.5
                if step < 1.0 / 512:
                    raise RuntimeError(f"market: no GLUC cost per ha of {rms} settles with its land market at EUR "
                                       f"{perton:g} per t: along the price from no cost the solutions end near EUR "
                                       f"{perton * sh:.4g} per t (CAPRI's rows glucCostPerHa_ and LandSupplyMNL_; "
                                       f"capri_mod/market/lulucf.py)") from None
                continue
            sh, dr, gc, a = s1, dr1, gc1, a1
        return dr, gc, a
