r"""CAPREG's base-year priors of the fertiliser distribution (fert/ferttrm_bas.gms l. 70-230; CAPRI star 3.0, capreg.gms
l. 2110, the base-year task): the means over the years around the base year (AYEARS) of the time series task's
estimates, per member state, for the manure trade among regions, the nutrient availability factors, the distribution
to the crop groups and the mineral application rates. The gamma and beta parameters the three batincludes derive from
them (fert/set_manure_trade_priors.gms, fert/set_nutavailfact_priors.gms, supply/set_fert_priors.gms) belong to the
estimation (R2 of the base-year port plan) and are not here.

The symbols, as CAPRI holds them in results/fert/priFertDist_<CC><BAS>.gdx (on the raw set as Parquet), are dicts:

    p_priFertDist        {(region, stat, distPos, fnut, ngrp, year): value}
    p_priNutAvailFact    {(region, stat, distPos, fout, year): value}
    p_priMinRate         {(region, stat, ngrp, fnut, year): value}
    p_priorMTrade        {(region, stat, fout, year): value}
    p_manureExportsToThirdCountries {(region, fout, year): value}

year a string ("2016", "BAS", "Y"; CAPRI's SIMYY, upper case as the GDX holds it). Each function returns the records
it assigns (CAPRI's left-hand side), to be merged into the symbol by the caller, so that a function is CAPRI's
statement and nothing else.

CAPRI's averages divide the sum over AYEARS by the number of years with a non-zero entry (GAMS's $-condition on the
count; a zero record is absent in GAMS), so a year without an estimate does not pull the mean down. A mean of 0 (the
years' entries cancel, e.g. the manure trade's posterior modes -3.6e-15 and +3.6e-15) is no record, as in GAMS. Every
statement runs over the member state's regions (CAPRI's RUNR: the member state, its NUTS 1 regions, its regional
units; ferttrm_bas.gms l. 73-78), given as runr.
"""
from __future__ import annotations

from collections import defaultdict


def AYEARS(bas_year: int) -> tuple[str, ...]:
    r"""The years whose estimates make the base year's priors: the base year and the years either side.

    CAPRI's GAMS (capreg.gms l. 197-200):

        option kill=AYEARS;
        AYEARS(SIMYY) $ (CALYEA(SIMYY) eq CALYEA("BAS")-1) = YES;
        AYEARS(SIMYY) $ (CALYEA(SIMYY) eq CALYEA("BAS")  ) = YES;
        AYEARS(SIMYY) $ (CALYEA(SIMYY) eq CALYEA("BAS")+1) = YES;
    """
    return tuple(str(y) for y in (bas_year - 1, bas_year, bas_year + 1))


def _mean_over_years(sym: dict, stat: str, years: tuple, stat_pos: int, year_pos: int, runr) -> dict:
    """{key without stat and year: sum over years of sym / number of years with a non-zero entry} for the records of
    sym whose stat is `stat` and whose region (the key's first element) is in runr (CAPRI's SUM(AYEARS, x) /
    SUM(AYEARS $ x, 1)); a mean of 0 is left out (no record in GAMS)."""
    tot, n = defaultdict(float), defaultdict(int)
    ys, rr = set(years), set(runr)
    for k, v in sym.items():
        if k[stat_pos] != stat or k[year_pos] not in ys or v == 0 or k[0] not in rr:
            continue
        rest = tuple(x for i, x in enumerate(k) if i not in (stat_pos, year_pos))
        tot[rest] += float(v)
        n[rest] += 1
    return {r: tot[r] / n[r] for r in tot if tot[r] != 0}


def _put(rest: tuple, stat: str, year: str, stat_pos: int, year_pos: int) -> tuple:
    """The full key of a record: rest with stat at stat_pos and year at year_pos."""
    k = list(rest)
    for pos, val in sorted(((stat_pos, stat), (year_pos, year))):
        k.insert(pos, val)
    return tuple(k)


# ----------------------------------------------------------------------------------------------------------------------
# the manure trade among regions (%ManureTradeNEW% on)
# ----------------------------------------------------------------------------------------------------------------------
def p_priorMTrade_bas(p_priorMTrade: dict, ayears: tuple, runr) -> dict:
    r"""The manure trade's prior mode and standard deviation at "bas": the means over AYEARS of the time series task's
    posterior modes and prior standard deviations (records (region, stat, fout, year)).

    CAPRI's GAMS (fert/ferttrm_bas.gms l. 92-103):

    *     Prior mode is the average posterior mode of the time series estimation
      p_priorMTrade(runr,"priMode",FOUT,"bas")
          $ sum(AYEARS $ p_priorMTrade(runr,"postMode",FOUT,AYEARS), 1)
          = sum(AYEARS, p_priorMTrade(runr,"postMode",FOUT,AYEARS))
          / sum(AYEARS $ p_priorMTrade(runr,"postMode",FOUT,AYEARS), 1);

    *     Prior sdev is (simply...) the average prior sdev of the time series estimation
      p_priorMTrade(runr,"sdev",FOUT,"bas")
          $ sum(AYEARS $ p_priorMTrade(runr,"sdev",FOUT,AYEARS), 1)
          = sum(AYEARS, p_priorMTrade(runr,"sdev",FOUT,AYEARS))
          / sum(AYEARS $ p_priorMTrade(runr,"sdev",FOUT,AYEARS), 1);
    """
    out = {_put(r, "priMode", "BAS", 1, 3): v
           for r, v in _mean_over_years(p_priorMTrade, "postMode", ayears, 1, 3, runr).items()}
    out.update({_put(r, "sdev", "BAS", 1, 3): v
                for r, v in _mean_over_years(p_priorMTrade, "sdev", ayears, 1, 3, runr).items()})
    return out


def p_manureExportsToThirdCountries_bas(p_manureExportsToThirdCountries: dict, ayears: tuple, runr) -> dict:
    r"""The manure exports to third countries at "bas": their mean over AYEARS (records (region, fout, year)).

    CAPRI's GAMS (fert/ferttrm_bas.gms l. 105-109):

    *     Extra-EU trade is base year average
      p_manureExportsToThirdCountries(runr,fout,"bas")
          $ sum(AYEARS $ p_manureExportsToThirdCountries(runr,FOUT,AYEARS), 1)
          = sum(AYEARS, p_manureExportsToThirdCountries(runr,FOUT,AYEARS))
          / sum(AYEARS $ p_manureExportsToThirdCountries(runr,FOUT,AYEARS), 1);
    """
    tot, n = defaultdict(float), defaultdict(int)
    rr = set(runr)
    for (r, f, y), v in p_manureExportsToThirdCountries.items():
        if y in ayears and v != 0 and r in rr:
            tot[(r, f)] += float(v)
            n[(r, f)] += 1
    return {(r, f, "BAS"): tot[(r, f)] / n[(r, f)] for (r, f) in tot if tot[(r, f)] != 0}


# ----------------------------------------------------------------------------------------------------------------------
# the nutrient availability factors
# ----------------------------------------------------------------------------------------------------------------------
def p_priNutAvailFact_bas(p_priNutAvailFact: dict, ayears: tuple, runr) -> dict:
    r"""The nutrient availability factors' priors at "bas" (records (region, stat, distPos, fout, year)): the mode the
    mean over AYEARS of the years' prior modes; accuracy, minimum, maximum and weight their means where the mode is set.

    CAPRI's GAMS (fert/ferttrm_bas.gms l. 119-150):

    * --- For mode, take simple average over the underlying years
      p_priNutAvailFact(RUNR,"priMode",distpos,fout,"bas")
        $ SUM( AYEARS $ p_priNutAvailFact(RUNR,"priMode",distpos,fout,AYEARS), 1)
        = SUM( AYEARS, p_priNutAvailFact(RUNR,"priMode",distpos,fout,AYEARS))
        / SUM( AYEARS $ p_priNutAvailFact(RUNR,"priMode",distpos,fout,AYEARS), 1);

    * --- For accuracy, take simple average over the underlying years
    *     Note that we have to have accuracy, min and max if we have mode, so
    *     we deliberately do not check for existence. We WANT to see div0!
      p_priNutAvailFact(RUNR,"accuracy",distpos,fout,"bas")
        $ p_priNutAvailFact(RUNR,"priMode",distpos,fout,"bas")
        = SUM( AYEARS, p_priNutAvailFact(RUNR,"accuracy",distpos,fout,AYEARS))
        / SUM( AYEARS $ p_priNutAvailFact(RUNR,"accuracy",distpos,fout,AYEARS), 1);

      p_priNutAvailFact(RUNR,"priMin",distpos,fout,"bas") $ p_priNutAvailFact(RUNR,"priMode",distpos,fout,"bas")
        = SUM( AYEARS, p_priNutAvailFact(RUNR,"priMin",distpos,fout,AYEARS))
        / SUM( AYEARS $ p_priNutAvailFact(RUNR,"priMin",distpos,fout,AYEARS), 1);

      p_priNutAvailFact(RUNR,"priMax",distpos,fout,"bas") $ p_priNutAvailFact(RUNR,"priMode",distpos,fout,"bas")
        = SUM( AYEARS, p_priNutAvailFact(RUNR,"priMax",distpos,fout,AYEARS))
        / SUM( AYEARS $ p_priNutAvailFact(RUNR,"priMax",distpos,fout,AYEARS), 1);

      p_priNutAvailFact(RUNR,"weight",distpos,fout,"bas") $ p_priNutAvailFact(RUNR,"priMode",distpos,fout,"bas")
        = SUM( AYEARS, p_priNutAvailFact(RUNR,"weight",distpos,fout,AYEARS))
        / SUM( AYEARS $ p_priNutAvailFact(RUNR,"weight",distpos,fout,AYEARS), 1);

    CAPRI divides by zero where a mode has no accuracy, minimum, maximum or weight in any of the years ("We WANT to see
    div0!"); here that stops with an error naming the record."""
    mode = _mean_over_years(p_priNutAvailFact, "priMode", ayears, 1, 4, runr)
    out = {_put(r, "priMode", "BAS", 1, 4): v for r, v in mode.items()}
    for stat in ("accuracy", "priMin", "priMax", "weight"):
        m = _mean_over_years(p_priNutAvailFact, stat, ayears, 1, 4, runr)
        for r in mode:
            if r not in m:
                raise ZeroDivisionError(f"p_priNutAvailFact {r}: a prior mode at 'bas' but no {stat} in {ayears} "
                                        "(CAPRI's division by zero, fert/ferttrm_bas.gms l. 125-127)")
            out[_put(r, stat, "BAS", 1, 4)] = m[r]
    return out


# ----------------------------------------------------------------------------------------------------------------------
# the distribution to the crop groups
# ----------------------------------------------------------------------------------------------------------------------
def region_ngrp_fnut_missing(DATA: dict, p_priFertDist: dict, cact_to_ngrp: dict, ayears: tuple, regions) -> list:
    r"""The (region, ngrp, fnut) with a need for the nutrient but no estimate in any of AYEARS: CAPRI stops there.

    CAPRI's GAMS (fert/ferttrm_bas.gms l. 164-176):

      loop((runr,fnut,ngrp) $ sum(cact_to_ngrp(mcact,ngrp), data(runr,mcact,"levl","y")*data(runr,mcact,fnut,"y")),
          if(sum((distPos,ayears) $ p_priFertDist(runr,"postMode",distpos,fnut,ngrp,AYEARS), 1) eq 0,
              region_ngrp_fnut(runr,ngrp,FNUT) = yes;
              ...
              abort "Error in %system.fn%: Some crop group has a fertilization need, but no priors were found in the
                     time series.", region_ngrp_fnut;
          );
      );

    DATA {(region, column, row): value} at "Y"; cact_to_ngrp {ngrp: crop activities}."""
    have = {(k[0], k[3], k[4]) for k, v in p_priFertDist.items() if k[1] == "postMode" and k[5] in ayears and v != 0}
    fnuts = sorted({k[3] for k in p_priFertDist})
    out = []
    for r in regions:
        for f in fnuts:
            for g, acts in cact_to_ngrp.items():
                need = sum(DATA.get((r, a, "LEVL"), 0.0) * DATA.get((r, a, f), 0.0) for a in acts)
                if need and (r, f, g) not in have:
                    out.append((r, g, f))
    return out


def p_priFertDist_bas(p_priFertDist: dict, ayears: tuple, runr) -> dict:
    r"""The distribution's priors at "bas" (records (region, stat, distPos, fnut, ngrp, year)): the mode the mean over
    AYEARS of the years' posterior modes, the accuracy 1 (a weak prior).

    CAPRI's GAMS (fert/ferttrm_bas.gms l. 180-197):

    * --- General case: set prior mode to the average posterior mode across the relevant time series years.
      p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"bas")
        $ SUM( AYEARS $ p_priFertDist(runr,"postMode",distpos,fnut,ngrp,AYEARS), 1)
        = SUM( AYEARS, p_priFertDist(runr,"postMode",distpos,fnut,ngrp,AYEARS))
        / SUM( AYEARS $ p_priFertDist(runr,"postMode",distpos,fnut,ngrp,AYEARS), 1);
    ...
    * --- Assume a weak prior, i.e. a low accuracy (large variance)
      p_priFertDist(runr,"accuracy",distpos,fnut,ngrp,"bas") $ p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"bas")
        = 1;
    """
    mode = _mean_over_years(p_priFertDist, "postMode", ayears, 1, 5, runr)
    out = {_put(r, "priMode", "BAS", 1, 5): v for r, v in mode.items()}
    out.update({_put(r, "accuracy", "BAS", 1, 5): 1.0 for r in mode})
    return out


# ----------------------------------------------------------------------------------------------------------------------
# the mineral application rates
# ----------------------------------------------------------------------------------------------------------------------
def p_priMinRate_bas(p_priMinRate: dict, ayears: tuple, runr) -> dict:
    r"""The mineral application rates' priors at "BAS" and their copy to "Y" (records (region, stat, ngrp, fnut,
    year)): the mode the mean over AYEARS of the years' posterior modes, the accuracy and the weight their means, the
    standard deviation mode / accuracy.

    CAPRI's GAMS (fert/ferttrm_bas.gms l. 208-235):

      p_priMinRate(runr,"priMode",ngrp,fnut,"BAS")
        $ SUM( AYEARS $ p_priMinRate(runr,"postMode",ngrp,fnut,AYEARS), 1)
        = SUM( AYEARS, p_priMinRate(runr,"postMode",ngrp,fnut,AYEARS))
        / SUM( AYEARS $ p_priMinRate(runr,"postMode",ngrp,fnut,AYEARS), 1);

      p_priMinRate(runr,"accuracy",ngrp,fnut,"bas") $ p_priMinRate(runr,"priMode",ngrp,fnut,"bas")
        = SUM( AYEARS, p_priMinRate(runr,"accuracy",ngrp,fnut,AYEARS))
        / SUM( AYEARS $ p_priMinRate(runr,"accuracy",ngrp,fnut,AYEARS), 1);

      p_priMinRate(runr,"sDev",ngrp,fnut,"bas") $ p_priMinRate(runr,"priMode",ngrp,fnut,"bas")
        = p_priMinRate(runr,"priMode",ngrp,fnut,"bas")/p_priMinRate(runr,"accuracy",ngrp,fnut,"bas");

    * --- Objective function weights are now also needed
      p_priMinRate(runr,"weight",ngrp,fnut,"bas") $ p_priMinRate(runr,"priMode",ngrp,fnut,"bas")
        = SUM( AYEARS, p_priMinRate(runr,"weight",ngrp,fnut,AYEARS))
        / SUM( AYEARS $ p_priMinRate(runr,"weight",ngrp,fnut,AYEARS), 1);

      p_priMinRate(runr,fertDistStats,ngrp,fnut,"Y") = p_priMinRate(runr,fertDistStats,ngrp,fnut,"BAS");

    The last statement copies every statistic at "BAS" to "Y", the ones read with the file too (fertDistStats); the
    caller does that on the merged symbol (p_priMinRate_y). As above, a mode without accuracy or weight stops (CAPRI's
    division by zero). The GDX holds the standard deviation as "sdev": CAPRI's labels are case-insensitive."""
    mode = _mean_over_years(p_priMinRate, "postMode", ayears, 1, 4, runr)
    out = {_put(r, "priMode", "BAS", 1, 4): v for r, v in mode.items()}
    for stat in ("accuracy", "weight"):
        m = _mean_over_years(p_priMinRate, stat, ayears, 1, 4, runr)
        for r in mode:
            if r not in m:
                raise ZeroDivisionError(f"p_priMinRate {r}: a prior mode at 'BAS' but no {stat} in {ayears} "
                                        "(CAPRI's division by zero, fert/ferttrm_bas.gms l. 217-219)")
            out[_put(r, stat, "BAS", 1, 4)] = m[r]
    for r in mode:
        out[_put(r, "sdev", "BAS", 1, 4)] = out[_put(r, "priMode", "BAS", 1, 4)] / out[_put(r, "accuracy", "BAS", 1, 4)]
    return out


def p_priMinRate_y(p_priMinRate: dict) -> dict:
    r"""Every statistic of the mineral application rates at "BAS" copied to "Y" (records (region, stat, ngrp, fnut,
    year)).

    CAPRI's GAMS (fert/ferttrm_bas.gms l. 235):

      p_priMinRate(runr,fertDistStats,ngrp,fnut,"Y") = p_priMinRate(runr,fertDistStats,ngrp,fnut,"BAS");
    """
    return {k[:4] + ("Y",): v for k, v in p_priMinRate.items() if k[4] == "BAS"}


def v_manureShare_fx(v_manureShare, RUNR, NGRP, A, L: dict | None = None) -> None:
    r"""The manure shares fixed at the estimation's levels after the base-year estimation, before the store: the
    stored posterior's bounds of a share are its level (fert/store_ferttrm_results.gms l. 86-88 read .lo and .up).

    CAPRI's GAMS (fert/ferttrm_bas.gms l. 241-245):

          LOOP(Y,
        $batinclude 'fert\ferttrm_cor_tj.gms' 1 Y
          );
        *
          v_manureShare.FX(RUNR,NGRP,A) = v_manureShare.L(RUNR,NGRP,A);

    v_manureShare: the state's GamsVar (fert_mod.FertDistState.var("v_manureShare")), changed in place over RUNR x NGRP x
    A (the regions of the estimation: the member state, its NUTS 1 regions, its units); L, when given, the levels
    {(region, ngrp, a): level} to fix at (the estimation's after its aggregation), else the variable's. A share without
    a level is fixed at 0, as GAMS's .L of it is 0. Departures from CAPRI: none."""
    levels = dict(v_manureShare.L) if L is None else dict(L)
    for r in RUNR:
        for g in NGRP:
            for a in A:
                v_manureShare.fx((r, g, a), levels.get((r, g, a), 0.0))
