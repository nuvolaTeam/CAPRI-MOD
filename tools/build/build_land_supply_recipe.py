"""capri-mod's own land supply terms at a calibration year: the port of CAPRI's estimation of the land owner's cost
function with the Trustee land market (supply/cal_land_nests.gms l. 286-757, supply/declare_calibration_models_for_land_supply.gms,
supply/define_tuples_land_supply_estimation.gms, supply/solve_land_supply_estimation.gms), as CAPMOD's calibration
of the supply models runs it (Trustee land on, the calibration runs' META).

Per CAPRI region, from the calibration point's levels of the six market land types (landTypesMrk: GRAS, ARAC, FRUN,
FORE, ARTIF, OLND; sets.gms l. 3041) and their rents:

 1. the rents (cal_land_nests.gms l. 176-280): ARAC, FRUN and GRAS from CAPRI's rent function (build_pmp_recipe.
    pmp_step_rents), the agricultural mean rent, ARTIF, FORE and OLND relative to it, the total land rent;
 2. the priors of the land supply elasticities (l. 291-575): JS Ay's estimates (dat/capreg/prior_ela_lnd.gdx), gap
    filled from the member state's mean, from similar regions (land use shares of CAPREG's time series around the
    base year), from assumed Allen elasticities of transformation, and from rules of thumb; their standard errors; the
    densities (normal; gamma for the positive own elasticities);
 3. the highest posterior density estimate (m_land_supply_estim): the quadratic terms p_pmpQuadLandTypes of the six
    land types (all six, also those without land in the region: CAPRI's Hessian of the land owner's Lagrangian holds
    every market land type, declare_calibration_models_for_land_supply.gms l. 102), definite through a reinforced
    Cholesky factorisation (diagonal x 0.9), and the posterior elasticities of the levels with respect to the rents.
    CAPRI deletes the terms of the land types without land after the estimation (cal_land_nests.gms l. 676-680);
    their effect on the other land types' posterior elasticities stays, and those enter the crops' PMP terms through
    p_landNestElasContrib (l. 729).

Output (capri_data/sources/intermediate/baseline_pmp/): recipe_<Y>_quad_landtypes.parquet (the terms of the land types
with land, CAPRI's p_pmpQuadLandTypes) and recipe_<Y>_land_posterior_ela.parquet (v_posterior_elasticity).

    python tools/build/build_land_supply_recipe.py [--year 2030 | 2040 | 2050] [--regions MT000000,...]
"""
from __future__ import annotations

import argparse
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "tools" / "build"), str(ROOT / "tools" / "lib")]
import build_pmp_recipe as B  # noqa: E402
from _model_regions import national_code  # noqa: E402
from _sources_io import write_source  # noqa: E402

RAW_REPO = "nuvolaTeam/capri-mod-raw"
SRC = B.SRC
#: landTypesMrk with the Trustee land market, in CAPRI's order (sets.gms l. 3041)
landTypesMrk = ["GRAS", "ARAC", "FRUN", "FORE", "ARTIF", "OLND"]
#: the agricultural ones (landTypesAgr among the market land types) and grassland (landTypesGrs)
landTypesAgrMrk = ["GRAS", "ARAC", "FRUN"]
#: p_landMarketScale (supply/def_supply_model_par.gms l. 61)
p_landMarketScale = B.LAND_SCALE
#: %baseYear% of CAPMOD's calibration: the three years around it (declare_calibration_models_for_land_supply.gms l.
#: 28-31) for the land use shares of the similar regions
BASE_YEAR = 2017
#: TABLE p_AllenElasTrans (declare_calibration_models_for_land_supply.gms l. 59-66): assumed Allen elasticities of
#: transformation (the empty diagonal is zero)
p_AllenElasTrans = {
    ("ARAC", "FRUN"): -2.0, ("ARAC", "GRAS"): -3.0, ("ARAC", "FORE"): -1.0, ("ARAC", "OLND"): -3.0, ("ARAC", "ARTIF"): -0.01,
    ("FRUN", "ARAC"): -2.0, ("FRUN", "GRAS"): -1.0, ("FRUN", "FORE"): -0.5, ("FRUN", "OLND"): -1.5, ("FRUN", "ARTIF"): -0.01,
    ("GRAS", "ARAC"): -3.0, ("GRAS", "FRUN"): -1.0, ("GRAS", "FORE"): -1.0, ("GRAS", "OLND"): -3.0, ("GRAS", "ARTIF"): -0.01,
    ("FORE", "ARAC"): -1.0, ("FORE", "FRUN"): -0.5, ("FORE", "GRAS"): -1.0, ("FORE", "OLND"): -2.0, ("FORE", "ARTIF"): -0.01,
    ("OLND", "ARAC"): -3.0, ("OLND", "FRUN"): -1.5, ("OLND", "GRAS"): -3.0, ("OLND", "FORE"): -2.0, ("OLND", "ARTIF"): -0.01,
    ("ARTIF", "ARAC"): -0.01, ("ARTIF", "FRUN"): -0.01, ("ARTIF", "GRAS"): -0.01, ("ARTIF", "FORE"): -0.01,
    ("ARTIF", "OLND"): -0.01,
}
#: the estimation's retries (solve_land_supply_estimation.gms: if ( p_trials(nuts0_and_2) > 10, ... last solve, a
#: feasible point accepted) and the solver's states counted as optimal (CONOPT's modelstat le 2)
MAX_TRIALS = 10
OPTIMAL = ("Solve_Succeeded", "Solved_To_Acceptable_Level")
# the acronyms of p_ela_lnd(..., "sourceEla") (l. 33-44)
RAW, IMPUTED_MEAN, IMPUTED_SIMIL, IMPUTED_ALLEN, IMPUTED_THUMB, PENDING = "raw", "imputedMean", "imputedSimil", \
    "imputedAllen", "imputedThumb", -1


# ---------------------------------------------------------------------------------------------------------------------
# 1. the rents of the market land types
# ---------------------------------------------------------------------------------------------------------------------
def land_rents(ydat: dict) -> tuple[dict, dict, dict]:
    """({land type: level}, {land type: d_area}, p_totalLandRent {"sum", "perHa"}) of one region at the calibration
    point.

    *   (l. 205-232: ARAC, FRUN, GRAS from the rent function, UAAR's rent recomputed after GRAS's MIN; build_pmp_recipe.
    *   pmp_step_rents)
      data(%regions%,"uaar","d_area","y")
         = SUM(landTypesMrk $ landTypesAgr(landTypesMrk),
               data(%regions%,landTypesMrk,"d_area","y")*data(%regions%,landTypesMrk,"levl","y"))
         / data(%regions%,"uaar","levl","y");
      data(%regions%,"artif","d_area","y") $ (data(%regions%,"artif","levl","y") )
        = Max(20*data(%regions%,"uaar","d_area","y"),10*data(%regions%,"frun","d_area","y"));
      data(%regions%,"fore","d_area","y") $ (data(%regions%,"fore","levl","y") )
        = 0.1*data(%regions%,"uaar","d_area","y");
      data(%regions%,"fore","d_area","y") $ (data(%regions%,"gras","d_area","y") gt 0)
        = Min(data(%regions%,"fore","d_area","y"), .5*data(%regions%,"gras","d_area","y"));
      data(%regions%,"olnd","d_area","y") $ (data(%regions%,"olnd","levl","y") )
        = 0.1*data(%regions%,"fore","d_area","y");
      p_totalLandRent(%regions%,"sum") $ sum(landTypesMrk, data(%regions%,landTypesMrk,"levl","y"))
        = sum(landTypesMrk, data(%regions%,landTypesMrk,"levl","y") * data(%regions%,landTypesMrk,"d_area","y"));
      p_totalLandRent(%regions%,"perHa") $ p_totalLandRent(%regions%,"sum")
        = p_totalLandRent(%regions%,"sum") / sum(landTypesMrk, data(%regions%,landTypesMrk,"levl","y"))  ;
    """
    lev = {t: float(ydat.get((t, "LEVL"), 0.0) or 0.0) for t in landTypesMrk}
    lev = {t: (v if v > 0 else 0.0) for t, v in lev.items()}
    r = B.pmp_step_rents(ydat)
    d_area = {t: float(r.get(t, 0.0)) if lev[t] > 0 else 0.0 for t in landTypesAgrMrk}
    uaar_lev = sum(lev[t] for t in landTypesAgrMrk)
    uaar = sum(d_area[t] * lev[t] for t in landTypesAgrMrk) / uaar_lev if uaar_lev > 0 else 0.0
    d_area["ARTIF"] = max(20.0 * uaar, 10.0 * d_area["FRUN"]) if lev["ARTIF"] > 0 else 0.0
    d_area["FORE"] = 0.1 * uaar if lev["FORE"] > 0 else 0.0
    if d_area["GRAS"] > 0:
        d_area["FORE"] = min(d_area["FORE"], 0.5 * d_area["GRAS"])
    d_area["OLND"] = 0.1 * d_area["FORE"] if lev["OLND"] > 0 else 0.0
    tot = sum(lev[t] * d_area[t] for t in landTypesMrk)
    per_ha = tot / sum(lev.values()) if tot else 0.0
    return lev, d_area, {"sum": tot, "perHa": per_ha}


# ---------------------------------------------------------------------------------------------------------------------
# 2. the priors
# ---------------------------------------------------------------------------------------------------------------------
def p_ela_lnd_capri() -> dict:
    """{(region, landtype, landtype1, statistic): value} of JS Ay's estimates (dat/capreg/prior_ela_lnd.gdx,
    p_ela_lnd_capri), statistics in lower case (GAMS labels are case-insensitive: "MEAN" is "mean")."""
    from huggingface_hub import hf_hub_download
    d = pd.read_parquet(hf_hub_download(RAW_REPO, "capri/dat/capreg/prior_ela_lnd/p_ela_lnd_capri.parquet",
                                        repo_type="dataset"))
    return {(r.d1, r.d2, r.d3, str(r.d4).lower()): float(r.value) for r in d.itertuples()}


def p_datalnd(nuts0: list[str]) -> dict:
    """{region: {land type: level}} of CAPREG's time series around the base year (Capreg_tseries/<CC>_17, DATA(r,
    landTypesMrk, "LEVL", year) for year in threeyears), averaged over the three years:

      P_DATALND(Nuts0_and_2,landTypesMrk,levlSet,"bas")
        = sum(threeyears,P_DATALND(Nuts0_and_2,landTypesMrk,levlSet,threeyears))/card(threeyears);   (l. 359-360)
    """
    import pyarrow.dataset as ds
    from huggingface_hub import hf_hub_download
    years = [str(BASE_YEAR - 1), str(BASE_YEAR), str(BASE_YEAR + 1)]
    out = defaultdict(dict)
    for n0 in nuts0:
        cc = "TUR" if n0.startswith("TU") else n0[:2]
        f = hf_hub_download(RAW_REPO, f"capri/results/capreg/Capreg_tseries/{cc}_17/DATA.parquet", repo_type="dataset")
        t = ds.dataset(f).to_table(filter=ds.field("d2").isin(landTypesMrk) & (ds.field("d3") == "LEVL")
                                   & ds.field("d4").isin(years)).to_pandas()
        for (reg, lt), s in t.groupby(["d1", "d2"]).value.sum().items():
            out[reg][lt] = float(s) / len(years)
    return out


def priors(regions: list[str], ms: str, raw: dict, lev: dict, d_area: dict, total_rent: dict, nuts0_all: list[str],
           datalnd_cache: dict) -> tuple[dict, dict]:
    """p_ela_lnd(r, i, j, stat) for the member state ms's regions (its own code among them), stat in mean, sde, and
    the sources: cal_land_nests.gms l. 291-529 (the Trustee land branch)."""
    S = ("mean", "sde")
    ela = {}                       # (r, i, j, stat) -> value
    src = {}                       # (r, i, j) -> source
    # all regions with JS Ay's estimates:
    #   p_ela_lnd(nuts0_and_2,landTypesMrk,landTypesMrk1,selStats) = p_ela_lnd_capri(nuts0_and_2,...,selStats);
    for (r, i, j, s), v in raw.items():
        if s in S and v:
            ela[(r, i, j, s)] = v
    L = lambda r, t: lev.get(r, {}).get(t, 0.0)
    #   p_ela_lnd(%regions%,i,j,"sourceEla") $ p_ela_lnd(%regions%,i,j,"mean") = raw;                     (l. 312-313)
    for r in regions:
        for i in landTypesMrk:
            for j in landTypesMrk:
                if ela.get((r, i, j, "mean")):
                    src[(r, i, j)] = RAW
    # -- Unweighted country average as first fall back option                                              (l. 315-327)
    #   p_ela_lnd(%MSACT%,i,j,selStats) $ ( SUM(map_rr(%MSACT%,srNUTS2) $ ( p_ela_lnd(srNUTS2,i,j,selStats)
    #       $ data(srNUTS2,i,"levl","y") $ data(srNUTS2,j,"levl","y")),1) $ data(%MSACT%,i,"levl","y") $ data(%MSACT%,j,"levl","y"))
    #     = SUM(map_rr(%MSACT%,srNUTS2) $ (data(srNUTS2,i,..) $ data(srNUTS2,j,..)), p_ela_lnd(srNUTS2,i,j,selStats))
    #     / SUM(map_rr(%MSACT%,srNUTS2) $ (p_ela_lnd(srNUTS2,i,j,selStats) $ data(srNUTS2,i,..) $ data(srNUTS2,j,..)),1);
    nuts2 = [r for r in regions if r != ms]
    for i in landTypesMrk:
        for j in landTypesMrk:
            for s in S:
                if not (L(ms, i) and L(ms, j)):
                    continue
                both = [r for r in nuts2 if L(r, i) and L(r, j)]
                have = [r for r in both if ela.get((r, i, j, s))]
                if have:
                    ela[(ms, i, j, s)] = sum(ela.get((r, i, j, s), 0.0) for r in both) / len(have)
    #   p_ela_lnd(%regions%,i,j,selStats) $ ((NOT p_ela_lnd(%regions%,i,j,selStats)) $ data(%regions%,i,..) $ data(%regions%,j,..))
    #      = SUM(map_rr(%MSACT%,%regions%), p_ela_lnd(%MSACT%,i,j,selStats));                              (l. 329-332)
    for r in nuts2:
        for i in landTypesMrk:
            for j in landTypesMrk:
                for s in S:
                    if not ela.get((r, i, j, s)) and L(r, i) and L(r, j) and ela.get((ms, i, j, s)):
                        ela[(r, i, j, s)] = ela[(ms, i, j, s)]
    #   p_ela_lnd(%regions%,i,j,"sourceEla") $ [p_ela_lnd(..,"mean") and (not (sourceEla eq raw))] = imputedMean; (l. 334-337)
    for r in regions:
        for i in landTypesMrk:
            for j in landTypesMrk:
                if ela.get((r, i, j, "mean")) and src.get((r, i, j)) != RAW:
                    src[(r, i, j)] = IMPUTED_MEAN
    # -- Weighted average from similar regions                                                              (l. 338-410)
    #   p_ela_lnd(%regions%,i,j,"sourceEla") $ ((not p_ela_lnd(%regions%,i,j,"mean")) $ data(%regions%,i,"levl","y")) = -1;
    for r in regions:
        for i in landTypesMrk:
            for j in landTypesMrk:
                if not ela.get((r, i, j, "mean")) and L(r, i):
                    src[(r, i, j)] = PENDING
    if any(v == PENDING for v in src.values()):
        #   nuts0read(nuts0) $ (sum(map_rr(nuts0,%regions%),1)
        #                     or sum((map_rrt(nuts0,srnuts2,"fix"),landTypesMrk),abs(p_ela_lnd(srnuts2,landTypesMrk,landTypesMrk,"mean")))) = yes;
        own = {r for (r, i, j, s) in ela if i == j and s == "mean"}
        nuts0read = [n0 for n0 in nuts0_all if n0 == ms or any(national_code(r) == n0 and r != n0 for r in own)]
        missing = [n0 for n0 in nuts0read if n0 not in datalnd_cache]
        if missing:
            datalnd_cache.update({n0: None for n0 in missing})
            for reg, v in p_datalnd(missing).items():
                datalnd_cache.setdefault("__regions__", {})[reg] = v
        dl = {reg: v for reg, v in datalnd_cache.get("__regions__", {}).items()
              if national_code(reg) in nuts0read or reg in nuts0read}
        #   p_similar_reg(nuts0_and_2,"top",LandTypesMrk) $ sum(LandTypesMrk1,p_dataLnd(nuts0_and_2,LandTypesMrk1,"Levl","bas"))
        #     = p_dataLnd(nuts0_and_2,LandTypesMrk,"Levl","bas") / sum(LandTypesMrk1,p_dataLnd(nuts0_and_2,LandTypesMrk1,"Levl","bas"));
        top = {}
        for reg, v in dl.items():
            tot = sum(v.get(t, 0.0) for t in landTypesMrk)
            if tot:
                top[reg] = {t: v.get(t, 0.0) / tot for t in landTypesMrk}
        #   p_similar_reg(a, b, LT) $ (shares of a and b $ (p_dataLnd(a,LT) or p_dataLnd(b,LT)) $ %regions%(a))
        #     = 1-sqrt( abs[ top(a,LT) - top(b,LT)] / sqrt[ top(a,LT) + top(b,LT) ]) + eps;
        def sim(a, b, t):
            if a not in top or b not in top or not (dl[a].get(t, 0.0) or dl[b].get(t, 0.0)):
                return 0.0
            sa, sb = top[a][t], top[b][t]
            return 1.0 - math.sqrt(abs(sa - sb) / math.sqrt(sa + sb))
        # GAMS's indexed assignment is parallel (GAMS's documentation, "Indexed Assignments": the right-hand side reads
        # a copy of its symbols taken before the statement): a region filled by this statement is no similar region of
        # another one (until 11 December 2026 the regions filled earlier counted, an element-by-element reading)
        pool = sorted({r for (r, i, j, s) in ela} | set(regions))
        ela_before = dict(ela)
        for a in regions:
            for i in landTypesMrk:
                for j in landTypesMrk:
                    if src.get((a, i, j)) != PENDING:
                        continue
                    for s in S:
                        num = den = 0.0
                        for b in pool:
                            if b == a:
                                continue
                            v = ela_before.get((b, i, j, s))
                            if not v:
                                continue
                            w = sim(a, b, i) * sim(a, b, j)
                            num += v * w
                            den += w
                        if den:
                            ela[(a, i, j, s)] = num / den
        #   sourceEla $ [mean $ (sourceEla eq -1) $ not raw $ not imputedMean] = imputedSimil;
        for a in regions:
            for i in landTypesMrk:
                for j in landTypesMrk:
                    if ela.get((a, i, j, "mean")) and src.get((a, i, j)) == PENDING:
                        src[(a, i, j)] = IMPUTED_SIMIL
    # -- Allen elasticities of transformation                                                               (l. 412-475)
    #   sourceEla $ ((not mean) $ data(%regions%,i,"levl","y")) = -1;
    for r in regions:
        for i in landTypesMrk:
            for j in landTypesMrk:
                if not ela.get((r, i, j, "mean")) and L(r, i):
                    src[(r, i, j)] = PENDING
    if any(v == PENDING for v in src.values()):
        for r in regions:
            #   P_rentSh(%regions%,LT) $ p_totalLandRent(%regions%,"sum") = DATA(LT,"Levl")*data(LT,"d_area")/p_totalLandRent("sum");
            tot = total_rent.get(r, {}).get("sum", 0.0)
            rsh = {t: L(r, t) * d_area.get(r, {}).get(t, 0.0) / tot for t in landTypesMrk} if tot else {}
            #   p_allenElasTrans = .2 * p_allenElasTrans;
            #   p_ela_lnd(%regions%,i,j,"mean") $ (DATA(i,"Levl") $ DATA(j,"Levl") $ (not sameas(i,j)))
            #     = p_allenElasTrans(i,j) * P_rentSh(%regions%,j);
            for i in landTypesMrk:
                for j in landTypesMrk:
                    if i != j and L(r, i) and L(r, j):
                        ela[(r, i, j, "mean")] = 0.2 * p_AllenElasTrans.get((i, j), 0.0) * rsh.get(j, 0.0)
            #   p_ela_lnd(%regions%,i,i,"mean") $ DATA(i,"Levl") = -SUM(j $ (not sameas(j,i)), p_ela_lnd(%regions%,i,j,"mean"));
            for i in landTypesMrk:
                if L(r, i):
                    ela[(r, i, i, "mean")] = -sum(ela.get((r, i, j, "mean"), 0.0) for j in landTypesMrk if j != i)
            #   sourceEla $ [mean $ (sourceEla eq -1) $ not raw $ not imputedMean] = imputedAllen;
            for i in landTypesMrk:
                for j in landTypesMrk:
                    if ela.get((r, i, j, "mean")) and src.get((r, i, j)) == PENDING:
                        src[(r, i, j)] = IMPUTED_ALLEN
    # -- Rules of thumb                                                                                      (l. 476-492)
    for r in regions:
        for i in landTypesMrk:
            for j in landTypesMrk:
                m_ = ela.get((r, i, j, "mean"), 0.0)
                if ((not m_) or (m_ < 0 and i == j)) and L(r, i) and L(r, j):
                    src[(r, i, j)] = IMPUTED_THUMB
                    #   own: 0.1 - 0.05 $ (mean lt 0); cross: -.05
                    ela[(r, i, j, "mean")] = (0.1 - (0.05 if m_ < 0 else 0.0)) if i == j else -0.05
    # -- Standard errors                                                                                     (l. 502-518)
    for r in regions:
        for i in landTypesMrk:
            for j in landTypesMrk:
                m_ = ela.get((r, i, j, "mean"), 0.0)
                s_ = src.get((r, i, j))
                if s_ == IMPUTED_THUMB:
                    ela[(r, i, j, "sde")] = 5.0 * abs(m_)
                if s_ == IMPUTED_MEAN:
                    ela[(r, i, j, "sde")] = 2.0 * ela.get((r, i, j, "sde"), 0.0)
                if i == "OLND" or j == "OLND":
                    ela[(r, i, j, "sde")] = 5.0 * abs(m_)
                if not ela.get((r, i, j, "sde")) and m_:
                    ela[(r, i, j, "sde")] = 5.0 * abs(m_)
    return ela, src


def prior_densities(r: str, ela: dict, lev: dict) -> list[tuple]:
    """[(i, j, family, parameters)] of region r: CAPRI's p_priorsLandTypesEla (l. 525-575) and the tuples
    (define_tuples_land_supply_estimation.gms).

      mode = p_ela_lnd(mean); relativeStandardError $ mean = sde / abs(mean);
      distributionFamily $ data(i,"levl") = normalDensity; diagonal $ (mode gt 0 and data(i,"levl")) = gammaDensity;
      standardError = relativeStandardError * abs(mode); variance = sqr(standardError);
      normal: mean = mode;  gamma: temporary = (sqrt(sqr(mode)*(sqr(mode)+4*variance))+sqr(mode))/(2*variance);
                                   alpha = temporary + 1; beta = temporary / mode
    """
    out = []
    for i in landTypesMrk:
        if not lev.get(i, 0.0):
            continue
        for j in landTypesMrk:
            mode = ela.get((r, i, j, "mean"), 0.0)
            rse = ela.get((r, i, j, "sde"), 0.0) / abs(mode) if mode else 0.0
            var = (rse * abs(mode)) ** 2
            if i == j and mode > 0:
                tmp = (math.sqrt(mode ** 2 * (mode ** 2 + 4 * var)) + mode ** 2) / (2 * var) if var else float("inf")
                out.append((i, j, "gamma", {"alpha": tmp + 1.0, "beta": tmp / mode, "mode": mode}))
            else:
                out.append((i, j, "normal", {"mean": mode, "variance": var}))
    return out


# ---------------------------------------------------------------------------------------------------------------------
# 3. the estimation
# ---------------------------------------------------------------------------------------------------------------------
def m_land_supply_estim(lev: dict, d_area: dict, dens: list[tuple], start: dict | None = None) -> dict:
    """The highest posterior density estimate of one region's land owner cost function (m_land_supply_estim,
    declare_calibration_models_for_land_supply.gms):

      e_d2L_dlevl_dlevl(runr,i,j).. v_d2L_dlevl_dlevl(runr,i,j) =E= -v_pmpQuadLandTypes(runr,i,j)*p_landMarketScale;
      e_Hes: the bordered Hessian ((d2L_dlevl_dlevl, -1), (-1, 0)) over hes_row = jac_row = ("levl", landTypesMrk),
             ("mu", "Arto");
      e_iHes(runr,hes_row,hes_col).. sum(hes_colrow, v_iHes(runr,hes_row,hes_colrow)*v_Hes(runr,hes_colrow,hes_col)) =E= 1 $ p_identHes;
      e_dlevl_dr(runr,i,j).. v_dlevl_dr(runr,i,j) =E= -sum(k, v_iHes(runr,"levl",i,"levl",k)*p_dF_dr(runr,k,j));
      e_posterior_elasticity(runr,i,j) $ data(i,"levl").. v_posterior_elasticity =E= v_dlevl_dr(i,j)*data(j,"d_area")/data(i,"levl");
      e_logPostDensLandElas.. v_logPosteriorEla =E=
          sum(normalDistEla, -sqr(v_posterior_elasticity - mean)/variance)
         +sum(gammaDistEla, - beta * v_posterior_elasticity + (alpha - 1) * log(v_posterior_elasticity));
      e_cholesky(runr,hes_row,hes_col) $ innerHes(hes_col,hes_row)..
          -v_hes(runr,hes_row,hes_col)*(1 - 0.1 $ pmpDiagonal(hes_row,hes_col)) =E= sum(hes_colrow, v_U(runr,hes_colrow,hes_row)*v_U(runr,hes_colrow,hes_col));
      v_pmpQuadLandTypes.lo(i,i) = 1.e-3;  v_posterior_elasticity.lo(gammaDistEla) = 1E-10;

    The Jacobian's equations (e_F: the land owner's first-order conditions at the fixed levels) only define the
    constant terms v_pmpCnstLandTypes; the quadratic terms follow from U: Q(i,j) = (U'U)(i,j) / (p_landMarketScale x
    (0.9 on the diagonal)). U upper triangular in the order of landTypesMrk. Start as CAPRI's: Q = 100 on the diagonal,
    -5 off it (cal_land_nests.gms l. 637-638), its reinforced Cholesky factor."""
    import casadi as ca
    T = landTypesMrk
    n = len(T)
    idx = [(a, b) for a in range(n) for b in range(a, n)]
    u = ca.SX.sym("U", len(idx))
    U = ca.SX.zeros(n, n)
    for k, (a, b) in enumerate(idx):
        U[a, b] = u[k]
    G = U.T @ U
    Q = ca.SX.zeros(n, n)
    for a in range(n):
        for b in range(n):
            Q[a, b] = G[a, b] / (p_landMarketScale * (0.9 if a == b else 1.0))
    H = ca.SX.zeros(n + 1, n + 1)
    for a in range(n):
        for b in range(n):
            H[a, b] = -Q[a, b] * p_landMarketScale
        H[a, n] = -1.0
        H[n, a] = -1.0
    iH = ca.inv(H)
    post = {}
    for a, i in enumerate(T):
        if not lev.get(i, 0.0):
            continue
        for b, j in enumerate(T):
            post[(i, j)] = -iH[a, b] * d_area.get(j, 0.0) / lev[i]
    obj = 0
    g, lbg = [], []
    for i, j, fam, p in dens:
        e = post[(i, j)]
        if fam == "normal":
            if p["variance"] > 0:
                obj += -(e - p["mean"]) ** 2 / p["variance"]
        else:
            obj += -p["beta"] * e + (p["alpha"] - 1.0) * ca.log(e)
            g.append(e)
            lbg.append(1e-10)
    for a in range(n):                                      # v_pmpQuadLandTypes.lo(i,i) = 1.e-3
        g.append(Q[a, a])
        lbg.append(1e-3)
    # start: CAPRI's guessed terms, their reinforced Cholesky factor
    if start is None:
        Q0 = np.full((n, n), -5.0) + np.eye(n) * 105.0
    else:
        Q0 = np.array([[start[(T[a], T[b])] for b in range(n)] for a in range(n)])
    M0 = Q0 * p_landMarketScale * np.where(np.eye(n) > 0, 0.9, 1.0)
    U0 = np.linalg.cholesky(M0).T
    x0 = [U0[a, b] for (a, b) in idx]
    solver = ca.nlpsol("m_land_supply_estim", "ipopt", {"x": u, "f": -obj, "g": ca.vertcat(*g)},
                       {"ipopt.print_level": 0, "print_time": False, "ipopt.tol": 1e-10, "ipopt.max_iter": 5000})
    res = solver(x0=x0, lbg=lbg, ubg=[ca.inf] * len(g))
    # solve_land_supply_estimation.gms: "retry if infeasible or non-optimal (helped in several cases)", from the end
    # point, until optimal or p_trials > 10 (the last trial's point accepted)
    trials = 0
    while solver.stats()["return_status"] not in OPTIMAL and trials < MAX_TRIALS:
        res = solver(x0=res["x"], lbg=lbg, ubg=[ca.inf] * len(g))
        trials += 1
    uv = np.array(res["x"]).ravel()
    fQ = ca.Function("Q", [u], [Q])
    fP = ca.Function("P", [u], [ca.vertcat(*[post[k] for k in post])])
    Qv = np.array(fQ(uv))
    Pv = np.array(fP(uv)).ravel()
    return {"status": solver.stats()["return_status"], "objective": -float(res["f"]), "trials": trials + 1,
            "Q": {(T[a], T[b]): float(Qv[a, b]) for a in range(n) for b in range(n)},
            "posterior": {k: float(v) for k, v in zip(post, Pv)}}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, choices=(2030, 2040, 2050), default=2030)
    ap.add_argument("--regions", default="", help="CAPRI regions to estimate (default all)")
    ap.add_argument("--out-dir", type=Path, default=SRC)
    a = ap.parse_args()
    Y = a.year
    ydat, B._RENTS[Y] = B.calibration_point(Y)
    regions_all = sorted(c for c in ydat if c[4:] == "0000" or c.endswith("000000"))
    by_ms = defaultdict(list)
    for c in regions_all:
        by_ms[national_code(c)].append(c)
    want = set(a.regions.split(",")) if a.regions else None
    raw = p_ela_lnd_capri()
    nuts0_all = sorted(by_ms)
    cache = {}
    tq, tp = [], []
    for ms, regs in sorted(by_ms.items()):
        if want and not (set(regs) & want):
            continue
        regs = sorted(set(regs) | {ms})
        lev, d_area, tr = {}, {}, {}
        for r in regs:
            lev[r], d_area[r], tr[r] = land_rents(ydat.get(r, {}))
        ela, src = priors(regs, ms, raw, lev, d_area, tr, nuts0_all, cache)
        for r in regs:
            if want and r not in want:
                continue
            if not any(lev[r].values()):
                continue
            dens = prior_densities(r, ela, lev[r])
            out = m_land_supply_estim(lev[r], d_area[r], dens)
            print(f"{r}: {out['status']}, log posterior {out['objective']:.4f}", flush=True)
            tq += [(r, i, j, v) for (i, j), v in out["Q"].items() if lev[r][i] and lev[r][j]]
            tp += [(r, i, j, v) for (i, j), v in out["posterior"].items()]
    write_source(pd.DataFrame(tq, columns=["region", "landtype1", "landtype2", "value"]),
                 a.out_dir / f"recipe_{Y}_quad_landtypes.parquet", index=False)
    write_source(pd.DataFrame(tp, columns=["region", "landtype1", "landtype2", "value"]),
                 a.out_dir / f"recipe_{Y}_land_posterior_ela.parquet", index=False)
    print(f"land supply recipe {Y}: {len({r[0] for r in tq})} regions")


if __name__ == "__main__":
    main()
