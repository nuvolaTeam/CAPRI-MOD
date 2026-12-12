"""CAPRI's land-use-change estimation of the market model outside the EU (luc_market: arm/market_model.gms
LinkLuWithShares_, luClassInitial_, luClassFinal_, FocLUC_, derivativeOfGammaLUC_, l. 1918-1990; on with REPORTS_ENV,
capmod/set_global_variables.gms l. 395). Per non-EU market region without supply models, the 36 land transitions
between CAPRI's six UNFCCC land classes (FORE, ARTIF, CROP, WETLND, GRSLND, RESLND) are the mode of a gamma posterior
given the initial land per class (the initial land-use year) and the final land per class (the market's land types
at the simulated point, linked to the classes by the shares p_shFstInSecMrk).

Sources: the project lead's sim_ini_21730 (the raw set's results/simini/sim_ini_21730, read as the listings of
tools/build/build_simini_reference.py and build_capri_sets_reference.py: tools/lib/raw_set.reference_listing; from
capri_sources/reference until 9 December 2026): p_lucPriorMrk (alpha, beta, lower, upper, mode, initialLandUse and the years "observed"
and "initialLandUse" of World/calyea), p_shFstInSecMrk, DATA (CAL land of the market's land types, INLW at CUR, the
transitions at CAL) and CAPRI's sets (LUCpos, luClass, luc_from_luClass, luc_to_luClass). The annual factor of the off-diagonal transitions is the observed year minus the initial year
(arm/prep_market.gms l. 178: 2030 - 2025 = 5 in this run, the initial land use read from the 2025 baseline file,
nondefaultLUfileMrk); the diagonal's is 1. sim_ini's own p_lucAnnualFac (1 everywhere) is written before
prep_market sets it and is not used.

Outputs (the year's folder, named with the year; capri_data/2017/market until 5 December 2026):
  luc_market_priors.csv   rms, lucpos, from_class, to_class, annual_factor, alpha, beta, lower, upper, level_cal
                          (level_cal: CAPRI's transition at its 2030 calibration point, DATA LEVL CAL; the start
                          point, as CAPRI's v_lucpos.l = DATA CUR, arm/define_land_params.gms l. 1098)
  luc_market_classes.csv  rms, luclass, initial_kha (p_lucPriorMrk initialLandUse), inlw_kha (DATA INLW LEVL CUR)
  luc_market_shares.csv   rms, target, source, share (p_shFstInSecMrk: the land classes and ARAC, GRAS, TGRS as
                          shares of the market's land types)
  luc_market_land_bas.csv rms, cols, bas_kha: DATA(rms, cols, "LEVL", "BAS") of the classes and GRAS, GRSLND, ARAC,
                          FRUN, which the market's call of envind/calc_lulucf_carbon.gms reads (capmod.gms l. 588;
                          p_landshare's condition on GRSLND at BAS, l. 70-105; capri_mod/market/lulucf.py)

Check (the build stops otherwise): capri_mod/market/luc.py solved at CAPRI's CAL land reproduces CAPRI's CAL
transitions in every region (relative to max(|level|, 1e-3), at most 1e-4: CONOPT's own tolerance in the data), the
initial and final balances hold, and the final land per class from the shares equals CAPRI's DATA CAL of the class.
The shares as CAPRI's define_land_params.gms computes them (l. 767-806, p_shFstInSecMrk_at) reproduce sim_ini's at CAL.

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above, the three files named _2030 in
capri_data/baselines/capri_greendeal_ref/1730/market (luc_market_land_bas.csv, of no year, stays in capri_data/2017/
market). 2017, the base year, the three named _2017 in capri_data/2017/market. CAPRI's ex-post market (%BAS% = %SIM%,
arm/prep_market.gms l. 162-176) takes the initial land use DATA(RMS, luClass, "LEVL", "BAS") and the annual factor
observed - initial = 0, which leaves the changes without weight; as the supply side's LUC at the base year (KNOWN_ISSUES
K252, the project lead's "Ok, seems good" of 4 December 2026: CAPREG's one-year step, supply/prep_sim_luc.gms l. 177,
207-208), the base year takes a one-year step: annual factor 1, the transitions' start CAPRI's base data's
DATA(RMS, lucpos, "LEVL", "BAS") (sim_ini_21730's, the market's base data), the initial land per class the base land
less the base transitions' net change of the year (the land a year before; CAPREG's INI_i = sum_j T_ij where its
transitions sum to its land, which the market's base data do not exactly: 0.003% of the land), INLW at "BAS", the shares p_shFstInSecMrk by CAPRI's
formulas at the base point (its "CAL" entries at "BAS": CAPRI's ex-post market calibration is at the base year), and
the 2030 calibration's gamma priors (alpha, beta, lower, upper; the project lead's choice (b) for the market's terms,
4 December 2026, by analogy: CAPRI's ex-post priors come from its market calibration at the base year, in no file in
hand). The base year's check is a report: CAPRI's base-year transitions are data, not a solution of the priors.

    python tools/build/build_luc_market.py [--year 2030 | 2017]
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))
sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib",)]
from raw_set import reference_listing  # noqa: E402  (sim_ini_21730 on the raw set)
from capri_mod.csvio import read_csv, to_csv  # noqa: E402

MKT = DATA_DIR / "2017" / "market"
LAND_BAS = MKT / "luc_market_land_bas.csv"
#: the columns of the market call's base levels (calc_lulucf_carbon's data_bas)
BAS_COLS = ("FORE", "ARTIF", "CROP", "WETLND", "GRSLND", "RESLND", "GRAS", "ARAC", "FRUN")
#: the market's land types the classes are linked from (luMrkMod's own levels; LandSupplyMNL_'s six and INLW)
LAND_TYPES = ("FORE", "ARTIF", "OLND", "TCRP", "FODFAL", "FRUN", "INLW")
#: CAPRI's tolerance for the check against its calibration point (CONOPT's solution in the data)
CHECK_TOL = 1e-4


#: CAPRI's luAddUnfccc (sets.gms l. 272-276, 2403-2405): the UNFCCC classes added for the link
LU_ADD_UNFCCC = ("WETLND", "GRSLND", "RESLND")


def p_shFstInSecMrk_at(lv: dict, regs, col: str) -> dict:
    """CAPRI's shares of the UNFCCC classes in the market's land types, {(rms, target, source): share}, as
    arm/define_land_params.gms writes them with its "CAL" data read at col (the base year: "BAS"):

        p_shFstInSecMrk(RMS,"FORE","FORE")  $ (NOT RMSSUP(RMS))   = 1 $data(RMS,"FORE","LEVL","CAL");
        ... ARTIF/ARTIF, CROP/FRUN, CROP/TGRS, CROP/TCRP, ARAC/TGRS, ARAC/TCRP, GRSLND/GRAS, WETLND/INLW alike;
        p_shFstInSecMrk(RMS,"RESLND","OLND") = data(RMS,"reslnd","LEVL","BAS") / data(RMS,"olnd","LEVL","BAS");
        p_shFstInSecMrk(RMS,"WETLND","OLND") = (data(RMS,"wetlnd","LEVL","BAS")-data(RMS,"inlw","LEVL","BAS"))
                                               / data(RMS,"olnd","LEVL","BAS");
        p_shFstInSecMrk(RMS,"GRSLND","OLND") = (data(RMS,"Grslnd","LEVL","BAS")-data(RMS,"GRAS","LEVL","BAS"))
                                               / data(RMS,"olnd","LEVL","BAS");
        p_shFstInSecMrk(RMS,"RESLND","OLND") $ (not WETLND/OLND and not GRSLND/OLND) = 1;
        p_shFstInSecMrk("TAW",LuAddUNfccc,"OLND") = the mean of CHN's, JAP's and SKOR's, normalised to sum 1;
        p_shFstInSecMrk(RMS,"GRAS","fodfal") = data(RMS,"GRAS","LEVL","cal") / data(RMS,"fodfal","LEVL","cal");
        p_shFstInSecMrk(RMS,"tgrs","fodfal") = 1 - p_shFstInSecMrk(RMS,"GRAS","fodfal");

    (l. 767-806, each conditional on the data named; GAMS keeps no zero). lv: {(rms, col_, period): level}."""
    g = lambda r, c, y: float(lv.get((r, c, y), 0.0) or 0.0)                       # noqa: E731
    out = {}
    for r in regs:
        for t_, s_ in (("FORE", "FORE"), ("ARTIF", "ARTIF"), ("CROP", "FRUN"), ("CROP", "TGRS"), ("CROP", "TCRP"),
                       ("ARAC", "TGRS"), ("ARAC", "TCRP"), ("GRSLND", "GRAS"), ("WETLND", "INLW")):
            if g(r, s_, col):
                out[(r, t_, s_)] = 1.0
        ol = g(r, "OLND", "BAS")
        if ol and g(r, "RESLND", "BAS"):
            out[(r, "RESLND", "OLND")] = g(r, "RESLND", "BAS") / ol
        if ol and g(r, "WETLND", "BAS"):
            out[(r, "WETLND", "OLND")] = (g(r, "WETLND", "BAS") - g(r, "INLW", "BAS")) / ol
        if ol and g(r, "GRSLND", "BAS"):
            out[(r, "GRSLND", "OLND")] = (g(r, "GRSLND", "BAS") - g(r, "GRAS", "BAS")) / ol
        if not out.get((r, "WETLND", "OLND")) and not out.get((r, "GRSLND", "OLND")):
            out[(r, "RESLND", "OLND")] = 1.0
    if "TAW" in regs:
        m = {c: sum(out.get((k, c, "OLND"), 0.0) for k in ("CHN", "JAP", "SKOR")) / 3 for c in LU_ADD_UNFCCC}
        tot = sum(m.values())
        for c in LU_ADD_UNFCCC:
            out.pop(("TAW", c, "OLND"), None)
            if m[c] / tot:
                out[("TAW", c, "OLND")] = m[c] / tot
    for r in regs:
        if g(r, "FODFAL", col):
            gf = g(r, "GRAS", col) / g(r, "FODFAL", col)
            if gf:
                out[(r, "GRAS", "FODFAL")] = gf
        if 1.0 - out.get((r, "GRAS", "FODFAL"), 0.0):
            out[(r, "TGRS", "FODFAL")] = 1.0 - out.get((r, "GRAS", "FODFAL"), 0.0)
    return {k: v for k, v in out.items() if v}


def main(year: int = 2030):
    from _year_io import ypath
    PRIORS, CLASSES, SHARES = (ypath(f"market/luc_market_{n}_{{SIMY}}.csv", year) for n in ("priors", "classes", "shares"))
    P = read_csv(reference_listing("p_lucPriorMrk"), keep_default_na=False)
    SH = read_csv(reference_listing("p_shFstInSecMrk"), keep_default_na=False)
    D = read_csv(reference_listing("DATA"), keep_default_na=False, usecols=["d0", "d1", "d2", "d3", "value"])
    pos = list(read_csv(reference_listing("LUCpos"), keep_default_na=False).d0)
    cls = list(read_csv(reference_listing("luClass"), keep_default_na=False).d0)
    fr = read_csv(reference_listing("luc_from_luClass"), keep_default_na=False)
    fr = fr[fr.d1.isin(cls)].set_index("d0").d1.to_dict()
    to = read_csv(reference_listing("luc_to_luClass"), keep_default_na=False).set_index("d0").d1.to_dict()
    yrs = P[(P.d1 == "World") & (P.d2 == "calyea")].set_index("d0").value.astype(float)
    off = float(yrs["observed"] - yrs["initialLandUse"])
    pr = P[P.d3 == "T"].pivot_table(index=["d1", "d2"], columns="d0", values="value", aggfunc="first")
    fam = pr["distributionFamily"].dropna().unique()
    if len(fam) != 1:
        raise SystemExit(f"distribution families {fam}: only CAPRI's gamma density is ported (every transition has a "
                         f"positive mode in sim_ini_21730)")
    lev = D[D.d2 == "LEVL"]
    cal = {(t.d0, t.d1): float(t.value) for t in lev[lev.d3 == "CAL"].itertuples(index=False)}
    cur = {(t.d0, t.d1): float(t.value) for t in lev[lev.d3 == "CUR"].itertuples(index=False)}
    bas = {(t.d0, t.d1): float(t.value) for t in lev[lev.d3 == "BAS"].itertuples(index=False)}
    y_ = {(t.d0, t.d1): float(t.value) for t in lev[lev.d3 == "Y"].itertuples(index=False)}
    regs = sorted(set(P[P.d0 == "alpha"].d1))
    lv_all = {(t.d0, t.d1, t.d3): float(t.value) for t in lev.itertuples(index=False)}
    # the port of CAPRI's shares, checked against sim_ini's at its calibration point
    sh_cal = p_shFstInSecMrk_at(lv_all, regs, "CAL")
    sh_ref = {(t.d0, t.d1, t.d2): float(t.value) for t in SH[SH.d0.isin(regs) & (SH.d1 != "meanFromEU")].itertuples(index=False)}
    d_sh = max([abs(sh_cal.get(k, 0.0) - sh_ref.get(k, 0.0)) for k in set(sh_cal) | set(sh_ref)] or [0.0])
    if d_sh > 1e-9:
        raise SystemExit(f"p_shFstInSecMrk_at at CAL differs from sim_ini's shares by {d_sh:g}")
    base = int(year) != 2030                             # the base year's one-year step (the docstring)
    if base:
        sh_bas = p_shFstInSecMrk_at(lv_all, regs, "BAS")
    rows_p, rows_c, rows_s = [], [], []
    for r in regs:
        for p in pos:
            a, b, lo, up = (float(pr.at[(r, p), k]) for k in ("alpha", "beta", "lower", "upper"))
            if base:
                rows_p.append((r, p, fr[p], to[p], 1.0, a, b, lo, up, bas.get((r, p), 0.0)))
            else:
                rows_p.append((r, p, fr[p], to[p], 1.0 if fr[p] == to[p] else off, a, b, lo, up, cal.get((r, p), 0.0)))
        for c in cls:
            if base:
                rows_c.append((r, c, sum(bas.get((r, p), 0.0) for p in pos if fr[p] == c), bas.get((r, "INLW"), 0.0)))
            else:
                rows_c.append((r, c, float(pr.at[(r, c), "initialLandUse"]) if (r, c) in pr.index else 0.0,
                               cur.get((r, "INLW"), 0.0)))
        if base:
            rows_s += [(r, t_, s_, v) for (r_, t_, s_), v in sorted(sh_bas.items()) if r_ == r]
        else:
            for t in SH[(SH.d0 == r) & (SH.d1 != "meanFromEU")].itertuples(index=False):
                rows_s.append((r, t.d1, t.d2, float(t.value)))
    pri = pd.DataFrame(rows_p, columns=["rms", "lucpos", "from_class", "to_class", "annual_factor", "alpha", "beta",
                                        "lower", "upper", "level_cal"])
    clas = pd.DataFrame(rows_c, columns=["rms", "luclass", "initial_kha", "inlw_kha"])
    shr = pd.DataFrame(rows_s, columns=["rms", "target", "source", "share"])
    if base:
        # the land a year before the base point: the base land per class (the shares at the base data's land types, as
        # the model's LinkLuWithShares_ gives it at the base point) less the net change of the base data's transitions
        # of the year, INI_i = FIN_i + sum_j T_ij - sum_k T_ki, so the two balances hold together (sum INI = sum FIN);
        # CAPREG's own step, INI_i = sum_j T_ij with FIN_j = sum_i T_ij, is this where its transitions sum to its land
        from capri_mod.market.luc import LucParams as _LP, final_classes as _fc
        _prm = _LP.from_frames(pri, clas, shr)
        ini = {}
        for r in regs:
            fin = _fc(_prm.regions[r], {u: bas.get((r, u), 0.0) for u in LAND_TYPES if u != "INLW"})
            for c in cls:
                ini[(r, c)] = (fin[c] + sum(bas.get((r, p), 0.0) for p in pos if fr[p] == c)
                               - sum(bas.get((r, p), 0.0) for p in pos if to[p] == c))
        clas["initial_kha"] = [ini[(r, c)] for r, c in zip(clas.rms, clas.luclass)]
    PRIORS.parent.mkdir(parents=True, exist_ok=True)
    to_csv(pri, PRIORS, index=False)
    to_csv(clas, CLASSES, index=False)
    to_csv(shr, SHARES, index=False)
    lb = pd.DataFrame([(r, c, bas[(r, c)]) for r in regs for c in BAS_COLS if bas.get((r, c))],
                      columns=["rms", "cols", "bas_kha"])
    if not base:                                         # of no year: written once
        to_csv(lb, LAND_BAS, index=False)
    # CAPRI's market call reads the transitions at "Y" (arm/prep_market.gms l. 189: reg_lu_emi CO2SOI); the priors keep
    # CAL: the two are the same here, checked
    dy = max((abs(cal.get((r, p), 0.0) - y_.get((r, p), 0.0)) for r in regs for p in pos), default=0.0)
    if dy > 1e-9:
        raise SystemExit(f"DATA LEVL of the transitions at Y and CAL differ by {dy:g}")
    print(f"wrote {PRIORS.relative_to(ROOT)} ({len(regs)} regions x {len(pos)} transitions, annual factor "
          f"{1 if base else off:g}), "
          f"{CLASSES.relative_to(ROOT)}, {SHARES.relative_to(ROOT)} ({len(shr)} shares)"
          + ("" if base else f", {LAND_BAS.relative_to(ROOT)} ({len(lb)} levels)"))
    # the check: the port at CAPRI's calibration point
    from capri_mod.market.luc import LucParams, final_classes, solve_region
    prm = LucParams.from_frames(pri, clas, shr)
    worst, wfin = (0.0, "", ""), (0.0, "", "")
    pt = bas if base else cal
    for r in regs:
        land = {u: pt.get((r, u), 0.0) for u in LAND_TYPES if u != "INLW"}
        fin = final_classes(prm.regions[r], land)
        for c in cls:
            dv = abs(fin[c] - pt.get((r, c), 0.0)) / max(1.0, pt.get((r, c), 0.0))
            if dv > wfin[0]:
                wfin = (dv, r, c)
            if dv > 1e-6 and not base:
                raise SystemExit(f"{r} {c}: the shares give {fin[c]:.6f}, CAPRI's DATA CAL {cal.get((r, c), 0.0):.6f}")
        x, info = solve_region(prm.regions[r], fin)
        ref = prm.regions[r]["level_cal"]
        rel = np.abs(x - ref) / np.maximum(np.abs(ref), 1e-3)
        k = int(np.argmax(rel))
        if rel[k] > worst[0]:
            worst = (float(rel[k]), r, prm.regions[r]["pos"][k])
        if info["residual"] > CHECK_TOL * max(1.0, float(np.max(prm.regions[r]["initial"]))):
            raise SystemExit(f"{r}: balances not met ({info['residual']:.3g})")
    if base:
        print(f"  the base year: the shares at the base land against CAPRI's DATA BAS classes, worst relative deviation "
              f"{wfin[0]:.2e} ({wfin[1]} {wfin[2]}); the one-year step's solution against the base data's transitions "
              f"{worst[0]:.2e} ({worst[1]} {worst[2]}), reported (the data are not a solution of the priors)")
        return
    print(f"  the port at CAPRI's CAL land against CAPRI's CAL transitions: worst relative deviation {worst[0]:.2e} "
          f"({worst[1]} {worst[2]})")
    if worst[0] > CHECK_TOL:
        raise SystemExit("the land-use-change port does not reproduce CAPRI's calibration point")


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2030, choices=(2030, 2017))
    main(ap.parse_args().year)
