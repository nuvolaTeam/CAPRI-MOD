r"""CAPRI's fertiliser distribution estimation, its driver (fert/ferttrm_cor_tj.gms; CAPRI star 3.0), as CAPREG's
base-year task runs it (fert/ferttrm_bas.gms l. 241-243: LOOP(Y, $batinclude 'fert\ferttrm_cor_tj.gms' 1 Y)) for one
member state: here the parameters of the estimation's objective (l. 184-420). The bounds, the start and the solve loop
follow (the base-year port plan's R2b-R2d); %BASELINE% is off at the base year, so the baseline's branches of the file
are not here (CAPMOD's baseline runs them, the independence plan's 2.3).

The symbols are dicts, CAPRI's dimensions as tuple keys:

    DATA       {(region, column, row): value} at "Y" (the base-year task's state after the manure call, F3)
    p_emiLoss  {(region, activity or "NETF", matter, emission type): share}, labels upper case ("N", "GASRUNTOT")
    p_nitrFact {(region, activity or "ALL", item): value} ("BIOFIX", "NSTOCK", "DEFR")

regions: CAPRI's RUNR in RALL's order (the member state, its NUTS 1 regions, its regional units: fert/ferttrm_cor_tj.gms
l. 190-193; the farm types are not run). GAMS's indexed assignments are parallel: the right-hand side reads a copy of
its symbols taken before the statement (GAMS's documentation, "Indexed Assignments"), so a statement whose right-hand
side reads the same symbol at the member state reads the member state's value from before it (p_nutSurSoiKtMean).

CAPRI's numbers in the statements (the weights 0.16 and 0.34, the floors, the expected manure shares' deviations, the
over-fertilisation factors' means and deviations) are CAPRI's, as its code writes them; the expected manure shares per
crop group (fert/fert_mod.gms l. 79-95, p_expMeanMannShare("RALL", NGRP)) are data (p_expMeanMannShare_RALL).
"""
from __future__ import annotations

from collections import defaultdict


def _sum_levl_need(DATA: dict, region: str, crops, nutrient: str) -> float:
    """SUM(crops, DATA(region, crop, "LEVL", "Y") * DATA(region, crop, nutrient, "Y"))."""
    return sum(DATA.get((region, c, "LEVL"), 0.0) * DATA.get((region, c, nutrient), 0.0) for c in crops)


def _sum_levl(DATA: dict, region: str, crops) -> float:
    """SUM(crops, DATA(region, crop, "LEVL", "Y"))."""
    return sum(DATA.get((region, c, "LEVL"), 0.0) for c in crops)


# ----------------------------------------------------------------------------------------------------------------------
# the nutrients at tail per nutrient need
# ----------------------------------------------------------------------------------------------------------------------
def PERHA(DATA: dict, p_emiLoss: dict, regions, MCACT, FOUT_T_N) -> dict:
    r"""The organic nutrients (crops' manure applied, net of the mineral fertiliser's losses for N) per unit of the crops'
    need, {(region, fout): value}, where the region has crops.

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 195-205):

    *      --- use nutrient output per ha to correct loss factor. Assumption: the higher
    *          the organic nutrient output per ha in a region in realtion total crop needs, compared to the national average,
    *          the higher the expected v_lossQuant of nutrients
    *pw        (the item name perha is misleading as this is a percentage rather than a per ha amount)
           PERHA(RUNR,FOUT)
               = (  SUM(MCACT,  DATA(RUNR,MCACT,"LEVL","Y") * DATA(RUNR,MCACT,FOUT,"Y")*(1.-p_emiLoss(RUNR,"NETF","N","GasRunTot") $ SAMEAS(FOUT,"MANN")))
                  / SUM(MCACT,  DATA(RUNR,MCACT,"LEVL","Y") * SUM(FOUT_T_N(FOUT,FNUT),DATA(RUNR,MCACT,FNUT,"Y"))))
                                                                                         $ SUM(MCACT, DATA(RUNR,MCACT,"LEVL","Y"));
    """
    out = {}
    for r in regions:
        if not _sum_levl(DATA, r, MCACT):
            continue
        loss = p_emiLoss.get((r, "NETF", "N", "GASRUNTOT"), 0.0)
        for fout, fnut in FOUT_T_N:
            num = sum(DATA.get((r, c, "LEVL"), 0.0) * DATA.get((r, c, fout), 0.0) * (1.0 - (loss if fout == "MANN" else 0.0))
                      for c in MCACT)
            out[(r, fout)] = num / _sum_levl_need(DATA, r, MCACT, fnut)
    return out


def p_NPKmanurePerHa(DATA: dict, p_emiLoss: dict, regions, MCACT, MAACT, FOUT_T_N) -> dict:
    r"""The animals' manure at tail (net of their losses for N) per unit of the crops' need, {(region, fout): value},
    where the region has crops; a negative value stops (CAPRI's abort).

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 207-218):

    *      --- the same, but from animals solely
           p_NPKmanurePerHa(RUNR,FOUT)
               = (  SUM(MAACT,  DATA(RUNR,MAACT,"LEVL","Y") * DATA(RUNR,MAACT,FOUT,"Y") * (1.- p_emiLoss(RUNR,MAACT,"N","GasRunTot") $ SAMEAS(FOUT,"MANN")))
                  / SUM(MCACT,  DATA(RUNR,MCACT,"LEVL","Y") * SUM(FOUT_T_N(FOUT,FNUT),DATA(RUNR,MCACT,FNUT,"Y"))))
                                                $ SUM(MCACT, DATA(RUNR,MCACT,"LEVL","Y"));

           if ( SUM((RUNR,FOUT) $ (p_NPKmanurePerHa(RUNR,FOUT) lt 0),1),
              ...
              abort "Non-positive per ha results for output at tail for N,P,K at tail in %system.fn%, %system.incline%",p_NPKmanurePerHa,Data,p_emiLoss;
           );
    """
    out = {}
    for r in regions:
        if not _sum_levl(DATA, r, MCACT):
            continue
        for fout, fnut in FOUT_T_N:
            num = sum(DATA.get((r, a, "LEVL"), 0.0) * DATA.get((r, a, fout), 0.0)
                      * (1.0 - (p_emiLoss.get((r, a, "N", "GASRUNTOT"), 0.0) if fout == "MANN" else 0.0)) for a in MAACT)
            out[(r, fout)] = num / _sum_levl_need(DATA, r, MCACT, fnut)
    bad = {k: v for k, v in out.items() if v < 0}
    if bad:
        raise ValueError(f"Non-positive per ha results for output at tail for N,P,K (fert/ferttrm_cor_tj.gms l. 214-218): {bad}")
    return out


# ----------------------------------------------------------------------------------------------------------------------
# the expected surplus
# ----------------------------------------------------------------------------------------------------------------------
def p_nutSurSoiKtMean(DATA: dict, p_emiLoss: dict, p_nitrFact: dict, MS: str, regions, RU, MCACT, MAACT, FNUT,
                      FOUT_T_N, perha: dict, npk_manure_per_ha: dict) -> dict:
    r"""The expected soil surplus per region and nutrient (1000 t), {(region, fnut): value}: the member state's surplus
    per unit of need, scaled to each region's need per ha and by its organic supply, times its UAA. RU: the member
    state's regional units (MAP_RR(MS, RU)).

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 225-266):

    * ---- Expectation for surplus per ha (ago: I dont think that this is per hectare)
    *      --- Start with relative surplus at MS level (surplus in relation to nutrient need)
           p_nutSurSoiKtMean("%MSLONG%",FNUT)
              =
             (
    *           -- mineral fertilizer (corrected for NH3 losses)
                   DATA("%MSLONG%","NETF",FNUT,"Y") * (1.-p_emiLoss("%MSLONG%","NETF","N","GasRunTot") $ SAMEAS(FNUT,"NITF"))
    *           -- plus organic deliveries (corrected for NH3 losses)
               + SUM( (RU,MPACT,FOUT_T_N(FOUT,FNUT))  $ MAP_RR("%MSLONG%",RU),
                   DATA(RU,MPACT,"LEVL","Y") * DATA(RU,MPACT,FOUT,"Y")
                      * (1.-p_emiLoss(RU,MPACT,"N","GasRunTot")    $ (MAACT(MPACT) and SAMEAS(FOUT,"MANN"))
                           -p_emiLoss(RU,"NETF","N","GasRunTot")   $ (MCACT(MPACT) and SAMEAS(FOUT,"MANN")))) * 0.001
    *           -- minus nutrient need correct for biological fixation
                  - SUM( (RU,MCACT)  $ MAP_RR("%MSLONG%",RU),
                      DATA(RU,MCACT,"LEVL","Y") * DATA(RU,MCACT,FNUT,"Y")
                        * (1 - p_nitrFact(RU,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF")) * 0.001)
             )
    *           -- in relation to total nutrient need
                 / (SUM( (RU,MCACT)  $ MAP_RR("%MSLONG%",RU), DATA(RU,MCACT,"LEVL","Y") * DATA(RU,MCACT,FNUT,"Y")) * 0.001);

    *      --- expected surplus per ha in region: average surplus per kg nutrient at MS level
    *                                             times crop need per ha
    *                                             (=> expected surplus per ha if surplus per kg were uniform across regions)
    *                                             times a function of supply of total organic and animal nutrient in relation to crop needs
    *                                             (=> modification: if organic nutrients are abundant, surplus will be above MS average)
           p_nutSurSoiKtMean(RUNR,FNUT) $ DATA(RUNR,"UAAR","LEVL","Y")
            =   p_nutSurSoiKtMean("%MSLONG%",FNUT) *
                   SUM(MCACT,  DATA(RUNR,MCACT,"LEVL","Y") * DATA(RUNR,MCACT,FNUT,"Y") * 0.001)/DATA(RUNR,"UAAR","LEVL","Y")
                      * MAX(0.25,    0.50
                                  +  0.16 * SUM(FOUT_T_N(FOUT,FNUT), (PERHA(RUNR,FOUT) +0.1)/(PERHA("%MSLONG%",FOUT) +0.1))
                                  +  0.34 * SUM(FOUT_T_N(FOUT,FNUT), (p_NPKmanurePerHa(RUNR,FOUT)+0.1)/(p_NPKmanurePerHa("%MSLONG%",FOUT)+0.1 )));

    *      --- total expected surplus follows by multiplication with area
           p_nutSurSoiKtMean(RUNR,FNUT) = p_nutSurSoiKtMean(RUNR,FNUT)*DATA(RUNR,"UAAR","LEVL","Y");

    The second statement is a parallel assignment (GAMS's documentation, "Indexed Assignments": a copy of the right-hand
    side's symbols is taken before the statement): every region, the member state included, reads the member state's
    value from before it. Until 11 December 2026 the regions read the member state's new value (an element-by-element
    reading); with the parallel reading Austria's estimation lands on CAPREG's stored solution with a median relative
    gap of 8.7e-8, against 2.4e-5 before."""
    fout_of = {fnut: fout for fout, fnut in FOUT_T_N}
    mpact = tuple(MCACT) + tuple(a for a in MAACT if a not in set(MCACT))
    mcact, maact = set(MCACT), set(MAACT)
    mean = {}
    for f in FNUT:
        fout = fout_of[f]
        mineral = DATA.get((MS, "NETF", f), 0.0) * (1.0 - (p_emiLoss.get((MS, "NETF", "N", "GASRUNTOT"), 0.0) if f == "NITF" else 0.0))
        organic = 0.0
        for ru in RU:
            loss_netf = p_emiLoss.get((ru, "NETF", "N", "GASRUNTOT"), 0.0)
            for a in mpact:
                lv = DATA.get((ru, a, "LEVL"), 0.0) * DATA.get((ru, a, fout), 0.0)
                if not lv:
                    continue
                share = 1.0
                if fout == "MANN":
                    share -= (p_emiLoss.get((ru, a, "N", "GASRUNTOT"), 0.0) if a in maact else 0.0)
                    share -= (loss_netf if a in mcact else 0.0)
                organic += lv * share
        need_net = sum(DATA.get((ru, c, "LEVL"), 0.0) * DATA.get((ru, c, f), 0.0)
                       * (1.0 - (p_nitrFact.get((ru, c, "BIOFIX"), 0.0) if f == "NITF" else 0.0)) for ru in RU for c in MCACT)
        need = sum(_sum_levl_need(DATA, ru, MCACT, f) for ru in RU) * 0.001
        mean[(MS, f)] = (mineral + organic * 0.001 - need_net * 0.001) / need
    ms_mean = {f: mean[(MS, f)] for f in FNUT}          # the copy the parallel assignment reads
    for r in regions:
        uaar = DATA.get((r, "UAAR", "LEVL"), 0.0)
        if not uaar:
            continue
        for f in FNUT:
            fout = fout_of[f]
            factor = max(0.25, 0.50 + 0.16 * (perha.get((r, fout), 0.0) + 0.1) / (perha.get((MS, fout), 0.0) + 0.1)
                         + 0.34 * (npk_manure_per_ha.get((r, fout), 0.0) + 0.1) / (npk_manure_per_ha.get((MS, fout), 0.0) + 0.1))
            mean[(r, f)] = ms_mean[f] * _sum_levl_need(DATA, r, MCACT, f) * 0.001 / uaar * factor
    return {(r, f): v * DATA.get((r, "UAAR", "LEVL"), 0.0) for (r, f), v in mean.items() if r in set(regions)}


def p_nutSurSoiKtSTDE(DATA: dict, mean: dict, regions, FNUT) -> dict:
    r"""The expected soil surplus's standard deviation, {(region, fnut): value} (the baseline's addition is not here).

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 267-271):

           p_nutSurSoiKtSTDE(RUNR,FNUT) = MAX(0.05*DATA(RUNR,"UAAR","LEVL","Y"),p_nutSurSoiKtMean(RUNR,FNUT)*0.05)
    *          -- As the MS expectation rests on mineral fertiliser use which is an EFMA projection (perhaps even extrapolated)
    *             we do not want to impose this information indirectly as if it was hard data:
    $ifi %BASELINE% == on          + MAX(0.05*DATA(RUNR,"UAAR","LEVL","Y"),p_nutSurSoiKtMean(RUNR,FNUT)*0.05)*0.5
           ;
    """
    out = {}
    for r in regions:
        for f in FNUT:
            v = max(0.05 * DATA.get((r, "UAAR", "LEVL"), 0.0), mean.get((r, f), 0.0) * 0.05)
            if v:
                out[(r, f)] = v
    return out


# ----------------------------------------------------------------------------------------------------------------------
# the IFA application rates, the manure shares, the over-fertilisation factors
# ----------------------------------------------------------------------------------------------------------------------
def p_ifaStdev(IFAPOS, CACT_TO_IFAPOS: dict) -> dict:
    r"""The standard deviation of the IFA application rates' correction factor, {ifapos: value}; CACT_TO_IFAPOS
    {ifapos: crops}.

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 283-288):

           p_ifaStdev(ifapos) = 0.1;
           p_ifaStdev(ifapos) $ [sameas(ifapos,"perm") or CACT_TO_IFAPOS("GRAE",IFAPOS) or CACT_TO_IFAPOS("GRAI",IFAPOS) or CACT_TO_IFAPOS("OFAR",IFAPOS)] = 0.2;
    """
    out = {}
    for i in IFAPOS:
        crops = set(CACT_TO_IFAPOS.get(i, ()))
        out[i] = 0.2 if (i.upper() == "PERM" or crops & {"GRAE", "GRAI", "OFAR"}) else 0.1
    return out


def p_expMeanMannShare_regions(DATA: dict, MS: str, regions, NGRP, p_expMeanMannShare_RALL: dict,
                               npk_manure_per_ha: dict) -> dict:
    r"""The expected manure share per region and crop group, {(region, ngrp): value}: CAPRI's share for all regions,
    raised or lowered with the square root of the region's manure at tail per need against the member state's, and for
    grassland with the square root of the member state's grassland output per ha against the region's (at most 2).

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 293-312):

           p_expMeanMannShare(RUNR,NGRP) = p_expMeanMannShare("RALL",NGRP);
           p_expMeanMannShare(RUNR,NGRP) $ (p_NPKmanurePerHa(RUNR,"MANN") GE p_NPKmanurePerHa("%MSLONG%","MANN"))
           = p_expMeanMannShare("RALL",NGRP) + (1.-p_expMeanMannShare("RALL",NGRP))*p_expMeanMannShare("RALL",NGRP)
                                                                   * (SQRT(p_NPKmanurePerHa(RUNR,"MANN")/p_NPKmanurePerHa("%MSLONG%","MANN"))-1);
           p_expMeanMannShare(RUNR,NGRP) $ (p_NPKmanurePerHa(RUNR,"MANN") LT p_NPKmanurePerHa("%MSLONG%","MANN"))
           = p_expMeanMannShare("RALL",NGRP) * SQRT(p_NPKmanurePerHa(RUNR,"MANN")/p_NPKmanurePerHa("%MSLONG%","MANN"));

           p_expMeanMannShare(RUNR,"GRAS") $ DATA(RUNR,"GRAE","GRAS","Y")
             = MIN(2.0,p_expMeanMannShare(RUNR,"GRAS") * SQRT(DATA("%MSLONG%","GRAE","GRAS","Y")/DATA(RUNR,"GRAE","GRAS","Y")));
    """
    out = {}
    ms_m = npk_manure_per_ha.get((MS, "MANN"), 0.0)
    for r in regions:
        r_m = npk_manure_per_ha.get((r, "MANN"), 0.0)
        for g in NGRP:
            s = p_expMeanMannShare_RALL.get(g, 0.0)
            if r_m >= ms_m:
                s = s + (1.0 - s) * s * ((r_m / ms_m) ** 0.5 - 1.0)
            else:
                s = s * (r_m / ms_m) ** 0.5
            if s:
                out[(r, g)] = s
        gras = DATA.get((r, "GRAE", "GRAS"), 0.0)
        if gras and (r, "GRAS") in out:
            out[(r, "GRAS")] = min(2.0, out[(r, "GRAS")] * (DATA.get((MS, "GRAE", "GRAS"), 0.0) / gras) ** 0.5)
    return out


def p_expStdeMannShare(NGRP, p_expMeanMannShare_RALL: dict) -> dict:
    r"""The expected manure share's standard deviation per crop group, {ngrp: value}.

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 313-317):

    *  Try two-sigma rule: stde is half the share, plus a small amount to allow changing some small shares (?)
           p_expStdeMannShare(NGRP)   = (p_expMeanMannShare("RALL",NGRP)+0.1) / 2;
    * --- push the model towards high application rates of manure on grass land
           p_expStdeMannShare("GRAS") = p_expMeanMannShare("RALL","GRAS")*0.05;
    """
    out = {g: (p_expMeanMannShare_RALL.get(g, 0.0) + 0.1) / 2.0 for g in NGRP}
    out["GRAS"] = p_expMeanMannShare_RALL.get("GRAS", 0.0) * 0.05
    return out


def crop_nut_need_factor_priors(regions, FNUT) -> dict:
    r"""The over-fertilisation factors' expected means and standard deviations at the base year (p_scaleMultFac 0,
    %BASELINE% off): {"multMean", "multSTDE", "addMean", "addSTDE": {(region, fnut): value}}.

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 319-341):

           p_cropNutNeedMultFactMean(RUNR,FNUT) = 1.25 * (1+99  $ p_scaleMultFac) ;
            p_cropNutNeedMultFactSTDE(RUNR,FNUT) = 0.01* (1+99  $ p_scaleMultFac);
    $ifi %BASELINE% == on  p_cropNutNeedMultFactSTDE(RUNR,FNUT) = 0.05 * (1+99  $ p_scaleMultFac);
    * ---- Expectation for overfertilisation constant term is also uniform across regions
           p_cropNutNeedAddFactMEAN(RUNR,FNUT)  = 5;
           p_cropNutNeedAddFactSTDE(RUNR,FNUT)  = .1;

    p_scaleMultFac is 0 (fert/fert_mod.gms l. 41: scalar p_scaleMultFac /0/)."""
    keys = [(r, f) for r in regions for f in FNUT]
    return {"multMean": {k: 1.25 for k in keys}, "multSTDE": {k: 0.01 for k in keys},
            "addMean": {k: 5.0 for k in keys}, "addSTDE": {k: 0.1 for k in keys}}


def p_nutRetShare(DATA: dict, MS: str, regions, MCACT, NGRP, CACT_TO_NGRP: dict, FNUT) -> dict:
    r"""The objective's weights per region on the UAA and per crop group, {(region, "UAAR" or ngrp, fnut): weight}: 1
    where the region's or group's share in the member state's need is not zero (CAPRI computes the shares and then sets
    every non-zero one to 1). CACT_TO_NGRP {ngrp: crops}.

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 349-366):

           p_nutRetShare(RUNR,"UAAR",FNUT)
             = ( SUM(  (MCACT)      , %data%(RUNR,MCACT,"LEVL","Y")  *%data%(RUNR,MCACT, FNUT,"Y"))
                /SUM( (MCACT1), %data%("%MSLONG%",MCACT1,"LEVL","Y")*%data%("%MSLONG%",MCACT1,FNUT,"Y"))
                )*1000
               $  %data%(runr,"UAAR","LEVL","Y") ;
           p_nutRetShare(RUNR,NGRP,FNUT)
             = ( SUM( CACT_TO_NGRP(MCACT,NGRP), %data%(RUNR,MCACT,"LEVL","Y")*%data%(RUNR,MCACT,FNUT,"Y"))
                /SUM( (MCACT1),           %data%("%MSLONG%",MCACT1,"LEVL","Y")*%data%("%MSLONG%",MCACT1,FNUT,"Y"))
                )*1000
               $  %data%(runr,"UAAR","LEVL","Y") ;
           p_nutRetShare(runr,ngrp,fnut) $ p_nutRetShare(runr,ngrp,fnut) = 1;
           p_nutRetShare(runr,"UAAR",fnut) $ p_nutRetShare(runr,"UAAR",fnut) = 1;
    """
    out = {}
    for r in regions:
        if not DATA.get((r, "UAAR", "LEVL"), 0.0):
            continue
        for f in FNUT:
            if _sum_levl_need(DATA, r, MCACT, f) / _sum_levl_need(DATA, MS, MCACT, f):
                out[(r, "UAAR", f)] = 1.0
            for g in NGRP:
                if _sum_levl_need(DATA, r, CACT_TO_NGRP.get(g, ()), f) / _sum_levl_need(DATA, MS, MCACT, f):
                    out[(r, g, f)] = 1.0
    return out


def p_aggFertUseDevSTDE(MS: str, FNUT, year: int) -> dict:
    r"""The standard deviation of the national mineral use's deviation, {(MS, fnut): value}, up to 2020 (the base year's
    case; the later years' additions belong to the baseline).

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 389-390):

           p_aggFertUseDevSTDE("%MSLONG%",FNUT)  = .01;
           p_aggFertUseDevSTDE("%MSLONG%",FNUT)  $ (CALYEA("Y") GT CALYEA("2020"))
              = p_aggFertUseDevSTDE("%MSLONG%",FNUT)  + ( ... );
    """
    if year > 2020:
        raise NotImplementedError("p_aggFertUseDevSTDE after 2020: the baseline's case, not ported (l. 391-403)")
    return {(MS, f): 0.01 for f in FNUT}


#: the estimation's switches at the base year (fert/ferttrm_cor_tj.gms l. 404-407; p_scaleMultFac fert/fert_mod.gms
#: l. 41, p_manureShareUp l. 291):
#:     p_IFAReg = 1;  p_ifaON  = 0;  p_homogApplAccuracy = 0.1;  p_scaleWithNumberOfTerms = 0;  p_manureShareUp = 0;
SWITCHES = {"p_IFAReg": 1.0, "p_ifaON": 0.0, "p_homogApplAccuracy": 0.1, "p_scaleWithNumberOfTerms": 0.0,
            "p_manureShareUp": 0.0, "p_scaleMultFac": 0.0}


# ----------------------------------------------------------------------------------------------------------------------
# the aggregation of the regional units' data to the member state and its NUTS 1 regions (l. 60-183)
# ----------------------------------------------------------------------------------------------------------------------
def aggregate_to_ms_and_nuts1(DATA: dict, p_nitrFact: dict, p_emiLoss: dict, MS: str, RU, NUTS1_members: dict, MPACT,
                              MCACT, MAACT, FNUT, FOUT) -> None:
    r"""The member state's and its NUTS 1 regions' crop levels, UAA, nutrient needs, nutrient outputs, grassland yield,
    soil N stock, soil factor, biological fixation (NUTS 1 only, as CAPRI writes it) and N loss shares, from the regional
    units (farm types are not run). DATA, p_nitrFact and p_emiLoss are changed in place. RU: the member state's regional
    units (CAPRI's RUNR at this point, l. 61-62); NUTS1_members {nuts1: its regional units}.

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 103-183; the first block, l. 66-101, is for farm types):

    *      -- Second: Aggregation from NUTS2 -> MS
           DATA(MSACT,MPACT,"LEVL","Y")
             = SUM(RUNR,    DATA(RUNR,MPACT,"LEVL","Y"));
           DATA(MSACT,"UAAR","LEVL","Y")
             = SUM(MCACT, DATA(MSACT,MCACT,"LEVL","Y"));
           DATA(MSACT,MCACT,FNUT,"Y") $ DATA(MSACT,MCACT,"LEVL","Y")
             = SUM(RUNR, DATA(RUNR,MCACT,"LEVL","Y")*DATA(RUNR,MCACT,FNUT,"Y"))/DATA(MSACT,MCACT,"LEVL","Y");
           DATA(MSACT,MPACT,FOUT,"Y") $ (DATA(MSACT,MPACT,"LEVL","Y") gt eps)
             = SUM(RUNR, DATA(RUNR,MPACT,"LEVL","Y")*DATA(RUNR,MPACT,FOUT,"Y"))/DATA(MSACT,MPACT,"LEVL","Y");
           p_nitrFact("%MSLONG%",MCACT,"NStock") $ DATA("%MSLONG%",MCACT,"LEVL","Y")
              = SUM(RUNR, p_nitrFact(RUNR,MCACT,"NStock") * DATA(RUNR,MCACT,"LEVL","Y"))/DATA("%MSLONG%",MCACT,"LEVL","Y");
           p_nitrFact("%MSLONG%","ALL","DEFR") $ DATA("%MSLONG%","UAAR","LEVL","Y")
             = SUM(RUNR, p_nitrFact(RUNR,"ALL","DEFR") * DATA(RUNR,"UAAR","LEVL","Y"))/DATA("%MSLONG%","UAAR","LEVL","Y");
           p_emiLoss(MSACT,"NETF","N","GasRunTot") $ SUM((MCACT) ,DATA(MSACT,MCACT,"LEVL","Y")*DATA(MSACT,MCACT,"MANN","Y"))
               = SUM((MCACT,RUNR),DATA(RUNR,MCACT,"LEVL","Y")*DATA(RUNR,MCACT,"MANN","Y")*p_emiLoss(RUNR,"NETF","N","GasRunTot"))
               / SUM((MCACT),DATA(MSACT,MCACT,"LEVL","Y")*DATA(MSACT,MCACT,"MANN","Y"));
           p_emiLoss(MSACT,MAACT,"N","GasRunTot") $ (DATA(MSACT,MAACT,"LEVL","Y")*DATA(MSACT,MAACT,"MANN","Y"))
               = SUM(RUNR,DATA(RUNR,MAACT,"LEVL","Y")*DATA(RUNR,MAACT,"MANN","Y")*p_emiLoss(RUNR,MAACT,"N","GasRunTot"))
               / (DATA(MSACT,MAACT,"LEVL","Y")*DATA(MSACT,MAACT,"MANN","Y"));
    *      -- Third: Aggregation from NUTS2 -> NUTS1
           DATA(NUTS1,MPACT,"LEVL","Y")  $ MAP_RR("%MSLONG%",NUTS1)
             = SUM(MAP_RR(NUTS1,RUNR), DATA(RUNR,MPACT,"LEVL","Y"));
           DATA(NUTS1,MCACT,FNUT,"Y") $ (DATA(NUTS1,MCACT,"LEVL","Y") and MAP_RR("%MSLONG%",NUTS1))
             = SUM(MAP_RR(NUTS1,RUNR), DATA(RUNR,MCACT,"LEVL","Y")*DATA(RUNR,MCACT,FNUT,"Y"))/DATA(NUTS1,MCACT,"LEVL","Y");
           DATA(NUTS1,"UAAR","LEVL","Y")  $ MAP_RR("%MSLONG%",NUTS1)
             = SUM(MCACT, DATA(NUTS1,MCACT,"LEVL","Y"));
           DATA(NUTS1,MPACT,FOUT,"Y") $ ((DATA(NUTS1,MPACT,"LEVL","Y") gt eps) and  MAP_RR("%MSLONG%",NUTS1))
             = SUM(MAP_RR(NUTS1,RUNR), DATA(RUNR,MPACT,"LEVL","Y")*DATA(RUNR,MPACT,FOUT,"Y"))/DATA(NUTS1,MPACT,"LEVL","Y");
           DATA(NUTS1,"GRAE","GRAS","Y") $ (DATA(NUTS1,"GRAE","LEVL","Y") and  MAP_RR("%MSLONG%",NUTS1))
             = SUM(MAP_RR(NUTS1,RUNR), DATA(RUNR,"GRAE","LEVL","Y")*DATA(RUNR,"GRAE","GRAS","Y"))/DATA(NUTS1,"GRAE","LEVL","Y");
           p_nitrFact(NUTS1,MCACT,"NStock") ... ; p_nitrFact(NUTS1,"ALL","DEFR") ... ;
           p_nitrFact(NUTS1,MCACT,"BIOFIX") $ (DATA(NUTS1,MCACT,"LEVL","Y") and  MAP_RR("%MSLONG%",NUTS1))
              = SUM(MAP_RR(NUTS1,RUNR), p_nitrFact(RUNR,MCACT,"BIOFIX") * DATA(RUNR,MCACT,"LEVL","Y"))/DATA(NUTS1,MCACT,"LEVL","Y");
           p_emiLoss(NUTS1,"NETF","N","GasRunTot") ... ; p_emiLoss(NUTS1,MAACT,"N","GasRunTot") ... ;

    (the NUTS 1 statements as the member state's, over MAP_RR(NUTS1, RUNR)). A GAMS assignment over the whole domain
    with a $-condition on the left sets the records where the condition fails to 0 only where it is a $ on the right;
    here every condition is on the left, so a record outside it keeps its value. A member state that is its own
    regional unit (DK000000) is aggregated over itself: unchanged."""
    def _aggregate(target: str, members, ms_level: bool) -> None:
        members = tuple(members)
        if not members or (len(members) == 1 and members[0] == target):
            return
        lev = {a: sum(DATA.get((m, a, "LEVL"), 0.0) for m in members) for a in MPACT}
        for a, v in lev.items():
            DATA[(target, a, "LEVL")] = v                     # = SUM(...): a zero sum assigns 0
        DATA[(target, "UAAR", "LEVL")] = sum(lev[c] for c in MCACT)
        for c in MCACT:
            if lev[c]:
                for f in FNUT:
                    DATA[(target, c, f)] = sum(DATA.get((m, c, "LEVL"), 0.0) * DATA.get((m, c, f), 0.0) for m in members) / lev[c]
        for a in MPACT:
            if lev[a] > 0:
                for f in FOUT:
                    DATA[(target, a, f)] = sum(DATA.get((m, a, "LEVL"), 0.0) * DATA.get((m, a, f), 0.0) for m in members) / lev[a]
        if not ms_level and lev.get("GRAE"):
            DATA[(target, "GRAE", "GRAS")] = sum(DATA.get((m, "GRAE", "LEVL"), 0.0) * DATA.get((m, "GRAE", "GRAS"), 0.0)
                                                 for m in members) / lev["GRAE"]
        for c in MCACT:
            if lev[c]:
                p_nitrFact[(target, c, "NSTOCK")] = sum(p_nitrFact.get((m, c, "NSTOCK"), 0.0) * DATA.get((m, c, "LEVL"), 0.0)
                                                        for m in members) / lev[c]
                if not ms_level:
                    p_nitrFact[(target, c, "BIOFIX")] = sum(p_nitrFact.get((m, c, "BIOFIX"), 0.0) * DATA.get((m, c, "LEVL"), 0.0)
                                                            for m in members) / lev[c]
        uaar = DATA[(target, "UAAR", "LEVL")]
        if uaar:
            p_nitrFact[(target, "ALL", "DEFR")] = sum(p_nitrFact.get((m, "ALL", "DEFR"), 0.0) * DATA.get((m, "UAAR", "LEVL"), 0.0)
                                                      for m in members) / uaar
        crop_mann = sum(DATA.get((target, c, "LEVL"), 0.0) * DATA.get((target, c, "MANN"), 0.0) for c in MCACT)
        if crop_mann:
            p_emiLoss[(target, "NETF", "N", "GASRUNTOT")] = sum(
                DATA.get((m, c, "LEVL"), 0.0) * DATA.get((m, c, "MANN"), 0.0) * p_emiLoss.get((m, "NETF", "N", "GASRUNTOT"), 0.0)
                for c in MCACT for m in members) / crop_mann
        for a in MAACT:
            den = DATA.get((target, a, "LEVL"), 0.0) * DATA.get((target, a, "MANN"), 0.0)
            if den:
                p_emiLoss[(target, a, "N", "GASRUNTOT")] = sum(
                    DATA.get((m, a, "LEVL"), 0.0) * DATA.get((m, a, "MANN"), 0.0) * p_emiLoss.get((m, a, "N", "GASRUNTOT"), 0.0)
                    for m in members) / den

    _aggregate(MS, RU, True)
    for n1, members in sorted(NUTS1_members.items()):
        _aggregate(n1, members, False)


# ----------------------------------------------------------------------------------------------------------------------
# the bounds of the distribution's flows (l. 796-901)
# ----------------------------------------------------------------------------------------------------------------------
def p_priFertDist_bounds(p_priFertDist_y: dict, DATA: dict, p_nitrBalance: dict, p_nitrFact: dict, regions, MS: str,
                         RU, MCACT, CACT_TO_NGRP: dict, FOUT_T_N) -> dict:
    r"""The flows' prior minimum and maximum at "Y", {(region, "priMin" or "priMax", distPos, fnut, ngrp, "Y"): value}:
    a factor 100 either side of the mode, the crop residues' own limits, the member state's residue bounds widened to
    its units' sums. p_priFertDist_y: the priors at "Y" (set_fert_priors.p_priFertDist_y).

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 803-890):

    *      We do belive in our priors - a factor 100 "wrong" seems reasonable
           p_priFertDist(runr,"priMin",distpos,fnut,ngrp,"y") $ p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"y")
             = 0.01 * p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"y");
           p_priFertDist(runr,"priMax",distpos,fnut,ngrp,"y") $ p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"y")
             = 100 * p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"y");
    *      Introduce specific bounds for CRES
           p_priFertDist(runr,"priMax","CRES","NITF",ngrp,"y") $ p_priFertDist(runr,"priMode","CRES","NITF",ngrp,"y")
             = MIN(
    *      --- 50% of the deliveries of the crop with the highest crop residues
            SMAX(MCACT $ (NOT (SAMEAS(MCACT,"GRAE") or SAMEAS(MCACT,"GRAI"))), DATA(RUNR,MCACT,"MANN","Y"))
                   * SUM(CACT_TO_NGRP(MCACT,NGRP),DATA(RUNR,MCACT,"LEVL","Y")) * 0.5
    *      --- plus 50% of the deliveries of the very same crop
            +  SUM(CACT_TO_NGRP(MCACT,NGRP),
                 DATA(RUNR,MCACT,"LEVL","Y") * DATA(RUNR,MCACT,"MANN","Y")) * 0.5,
    *      --- but not more then the maximum 1/3 of the crops nutrient need
    *          or the 1.5 times the ammount of residues produced by the very same crop
              SUM(CACT_TO_NGRP(MCACT,NGRP),
                    DATA(RUNR,MCACT,"LEVL","Y")
                          * MAX(DATA(RUNR,MCACT,"MANN","Y")*1.5,DATA(RUNR,MCACT,"NITF","Y")*.33))) * 1.3;

           p_priFertDist(runr,"priMax","CRES",fnut,ngrp,"y") $ [p_priFertDist(runr,"priMode","CRES",fnut,ngrp,"y")
                                                                  and (NOT SAMEAS(FNUT,"NITF")) ]
            = MIN(
             SMAX(MCACT $ (NOT (SAMEAS(MCACT,"GRAE") or SAMEAS(MCACT,"GRAI"))),
                   SUM(FOUT_T_N(FOUT,FNUT),DATA(RUNR,MCACT,FOUT,"Y")))
               * SUM(CACT_TO_NGRP(MCACT,NGRP),DATA(RUNR,MCACT,"LEVL","Y") ) * 0.5
            + SUM(CACT_TO_NGRP(MCACT,NGRP),
                   DATA(RUNR,MCACT,"LEVL","Y")
                     * SUM(FOUT_T_N(FOUT,FNUT),DATA(RUNR,MCACT,FOUT,"Y"))) * 0.5,
              SUM(CACT_TO_NGRP(MCACT,NGRP),
                   DATA(RUNR,MCACT,"LEVL","Y")
                    * MAX(SUM(FOUT_T_N(FOUT,FNUT),DATA(RUNR,MCACT,FOUT,"Y")),DATA(RUNR,MCACT,FNUT,"Y")*.80)));

    *      --- 25% of the crop residues should stay on the very same crop group
           p_priFertDist(runr,"priMin","CRES",fnut,ngrp,"y") $ p_priFertDist(runr,"priMode","CRES",fnut,ngrp,"y")
             = SUM(CACT_TO_NGRP(MCACT,NGRP),
                  DATA(RUNR,MCACT,"LEVL","Y")
                     *MIN(DATA(RUNR,MCACT,FNUT,"Y") * (1-p_nitrFact(RUNR,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF")) * 0.5,
                           MAX( (p_nitrBalance(RUNR,"AtmDep") $ SAMEAS(FNUT,"NITF") * 0.5),
                               SUM(FOUT_T_N(FOUT,FNUT),DATA(RUNR,MCACT,FOUT,"Y"))*.25)));
           p_priFertDist(runr,"priMin","CRES",fnut,ngrp,"y")
              $ (p_priFertDist(runr,"priMax","CRES",fnut,ngrp,"y") le p_priFertDist(runr,"priMin","CRES",fnut,ngrp,"y"))
                = p_priFertDist(runr,"priMax","CRES",fnut,ngrp,"y")*0.1;
    *      Re-compute bound for MS to keep feasibility
           p_priFertDist(MS,"priMin","CRES",fnut,ngrp,"y") = MIN(p_priFertDist(MS,"priMin","CRES",fnut,ngrp,"y"),
                                                                 SUM(MAP_RR(MS,RU), p_priFertDist(RU,"priMin","CRES",fnut,ngrp,"y")));
           p_priFertDist(MS,"priMax","CRES",fnut,ngrp,"y") = MAX(p_priFertDist(MS,"priMax","CRES",fnut,ngrp,"y"),
                                                                 SUM(MAP_RR(MS,RU), p_priFertDist(RU,"priMax","CRES",fnut,ngrp,"y")));

    CAPRI's MS here is the run's member state (the set MS holds every member state, but the other member states have no
    residue bounds in this run)."""
    fout_of = {fnut: fout for fout, fnut in FOUT_T_N}
    no_grass = [c for c in MCACT if c not in ("GRAE", "GRAI")]
    out = {}
    for (r, stat, d, f, g, _y), mode in p_priFertDist_y.items():
        if stat != "priMode" or r not in set(regions) or not mode:
            continue
        out[(r, "priMin", d, f, g, "Y")] = 0.01 * mode
        out[(r, "priMax", d, f, g, "Y")] = 100.0 * mode
    for (r, stat, d, f, g, _y), mode in list(p_priFertDist_y.items()):
        if stat != "priMode" or d != "CRES" or r not in set(regions) or not mode:
            continue
        crops = CACT_TO_NGRP.get(g, ())
        area = sum(DATA.get((r, c, "LEVL"), 0.0) for c in crops)
        fout = fout_of[f]
        if f == "NITF":
            top = max((DATA.get((r, c, "MANN"), 0.0) for c in no_grass), default=0.0)
            out[(r, "priMax", d, f, g, "Y")] = min(
                top * area * 0.5 + sum(DATA.get((r, c, "LEVL"), 0.0) * DATA.get((r, c, "MANN"), 0.0) for c in crops) * 0.5,
                sum(DATA.get((r, c, "LEVL"), 0.0) * max(DATA.get((r, c, "MANN"), 0.0) * 1.5, DATA.get((r, c, "NITF"), 0.0) * 0.33)
                    for c in crops)) * 1.3
        else:
            top = max((DATA.get((r, c, fout), 0.0) for c in no_grass), default=0.0)
            out[(r, "priMax", d, f, g, "Y")] = min(
                top * area * 0.5 + sum(DATA.get((r, c, "LEVL"), 0.0) * DATA.get((r, c, fout), 0.0) for c in crops) * 0.5,
                sum(DATA.get((r, c, "LEVL"), 0.0) * max(DATA.get((r, c, fout), 0.0), DATA.get((r, c, f), 0.0) * 0.80)
                    for c in crops))
        atm = p_nitrBalance.get((r, "ATMDEP"), 0.0) * 0.5 if f == "NITF" else 0.0
        out[(r, "priMin", d, f, g, "Y")] = sum(
            DATA.get((r, c, "LEVL"), 0.0)
            * min(DATA.get((r, c, f), 0.0) * (1.0 - (p_nitrFact.get((r, c, "BIOFIX"), 0.0) if f == "NITF" else 0.0)) * 0.5,
                  max(atm, DATA.get((r, c, fout), 0.0) * 0.25))
            for c in crops)
        if out[(r, "priMax", d, f, g, "Y")] <= out[(r, "priMin", d, f, g, "Y")]:
            out[(r, "priMin", d, f, g, "Y")] = out[(r, "priMax", d, f, g, "Y")] * 0.1
    # the member state's residue bounds widened to its units' sums (over every key of the member state, as GAMS's
    # assignment without a condition: a missing member state record is 0)
    keys = {(d, f, g) for (r, s, d, f, g, _y) in out if d == "CRES"}
    for (d, f, g) in keys:
        lo_units = sum(out.get((u, "priMin", d, f, g, "Y"), 0.0) for u in RU)
        hi_units = sum(out.get((u, "priMax", d, f, g, "Y"), 0.0) for u in RU)
        lo = min(out.get((MS, "priMin", d, f, g, "Y"), 0.0), lo_units)
        hi = max(out.get((MS, "priMax", d, f, g, "Y"), 0.0), hi_units)
        for stat, v in (("priMin", lo), ("priMax", hi)):
            if v:
                out[(MS, stat, d, f, g, "Y")] = v
            else:
                out.pop((MS, stat, d, f, g, "Y"), None)
    return out


# ----------------------------------------------------------------------------------------------------------------------
# the other bounds at the base year (l. 440-1028; CAPREG: BASELINE, ghgAbatement and ManureTrade off,
# capreg/set_global_variables.gms l. 82; manureTradeNew and endoManAvFact on). Each function returns
# {index: (lower, upper)}; INF for an open side; "fixed" is lower == upper.
# ----------------------------------------------------------------------------------------------------------------------
INF = float("inf")
NEMIFACT = ("TypeShare", "LossHous", "LossStor", "LossAppl", "ReducFact", "Runoff", "Mineralis", "Accumul", "Leach",
            "Denitri", "BiofiltSh")          # envind/sets_ammo.gms l. 32-45


def v_emiLoss_fx(p_emiLoss: dict, regions) -> dict:
    r"""The emission loss shares fixed at their data without abatement (the variable must not be free in ManureNPK_).

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 447-448):

    $ifi not %ghgAbatement%==on    v_emiLoss.fx(RUNR,AACT,allmat,EMTYPE) = p_emiLoss(RUNR,AACT,allmat,EMTYPE);
    $ifi not %ghgAbatement%==on    v_emiLoss.fx(RUNR,"NETF",allmat,EMTYPE) = p_emiLoss(RUNR,"NETF",allmat,EMTYPE);

    Over p_emiLoss's records of the regions (a missing record is fixed at 0 by GAMS: the model fixes the variable's other
    indices at 0)."""
    rr = set(regions)
    return {k: (v, v) for k, v in p_emiLoss.items() if k[0] in rr}


def v_nitrBalance_fx(p_nitrBalance: dict, regions) -> dict:
    r"""The N balance's loss factors fixed at their data.

    CAPRI's GAMS (l. 449):

    $ifi not %ghgAbatement%==on    v_nitrBalance.fx(RUNR,nemifact) = p_nitrBalance(RUNR,nemifact);

    p_nitrBalance's items upper-cased as this module's keys."""
    return {(r, f.upper()): (p_nitrBalance.get((r, f.upper()), 0.0),) * 2 for r in regions for f in NEMIFACT}


def v_netPutQuant_bounds(DATA: dict, MS: str, regions, FNUT) -> dict:
    r"""The mineral fertiliser purchase per region (1000 t; negative): at least 10% of the member state's dose per ha of
    UAA, at most the member state's sales; Luxembourg's national data held within 2.5%.

    CAPRI's GAMS (l. 467-476, 686-693; BASELINE off):

           v_netPutQuant.UP(RUNR,FNUT)
             = -DATA("%MSLONG%","NETF",FNUT,"Y")/DATA("%MSLONG%","UAAR","LEVL","Y") * 0.001
                 * DATA(RUNR,"UAAR","LEVL","Y") * 0.1;
           v_netPutQuant.LO(RUNR,FNUT)
             = -DATA("%MSLONG%","NETF",FNUT,"Y");
           if (SAMEAS("BL000000","%MSLONG%"),
              v_netPutQuant.UP("BL400000",FNUT) $ DATA("BL400000","NETF",FNUT,"Y")
                                                    =  -.975*DATA("BL400000","NETF",FNUT,"Y");
              v_netPutQuant.LO("BL400000",FNUT) $ DATA("BL400000","NETF",FNUT,"Y")
                                                    = -1.025*DATA("BL400000","NETF",FNUT,"Y");
            );
    """
    out = {}
    uaa_ms = DATA.get((MS, "UAAR", "LEVL"), 0.0)
    for r in regions:
        for f in FNUT:
            netf = DATA.get((MS, "NETF", f), 0.0)
            up = -netf / uaa_ms * 0.001 * DATA.get((r, "UAAR", "LEVL"), 0.0) * 0.1
            out[(r, f)] = (-netf, up)
    if MS == "BL000000" and "BL400000" in set(regions):
        for f in FNUT:
            netf = DATA.get(("BL400000", "NETF", f), 0.0)
            if netf:
                out[("BL400000", f)] = (-1.025 * netf, -0.975 * netf)
    return out


def v_actLevl_fx(DATA: dict, p_technFact: dict, regions, MPACT, A) -> dict:
    r"""The activity levels fixed at the data, split by technology.

    CAPRI's GAMS (l. 718):

           v_actLevl.FX(RUNR,MPACT,A) = DATA(RUNR,MPACT,"LEVL","Y")*p_technFact(RUNR,MPACT,"LEVL",A);
    """
    out = {}
    for r in regions:
        for a in MPACT:
            lev = DATA.get((r, a, "LEVL"), 0.0)
            for t in A:
                v = lev * p_technFact.get((r, a, "LEVL", t), 0.0)
                out[(r, a, t)] = (v, v)
    return out


def scalar_bounds(regions, MS: str, NGRP, FNUT, FOUT, IFAPOS) -> dict:
    r"""The bounds the driver sets to constants: {variable: {index: (lower, upper)}}.

    CAPRI's GAMS (l. 701-724, 731-740, 789-793, 993-1003; ManureTrade off, manureTradeNew on):

           v_lossQuant.FX(RUNR,FNUT)  = 0.0;
           v_minShareMinFertCorr.UP(RUNR,NGRP,FNUT)  = 0.2;
           v_minShareMinFertCorr.LO(RUNR,NGRP,FNUT)  = 0.0;
           v_nutSurSoiKt.LO(RUNR,FNUT)          = -inf;
           v_ManureNPK.LO(RUNR,FNUT) = 1.E-8;
          v_manureImports.lo("%MSLONG%",FOUT) = 0;
          v_manureImports.up("%MSLONG%",FOUT) = inf;
          v_manureExports.lo("%MSLONG%",FOUT) = 0;
          v_manureExports.up("%MSLONG%",FOUT) = inf;
          p_csViolManTradeWgt(runr,FOUT) = 1.e6;
                          v_ManureNPKintraTrade.FX(RUNR,RUNR1) =0;
           v_ifaFertDataCorrFact.LO("%MSLONG%",IFAPOS,FNUT) =  -0.1;
           v_ifaFertDataCorrFact.UP("%MSLONG%",IFAPOS,FNUT) = 1000.0;

    v_nutSurSoiKt's upper bound and v_ManureNPK's stay the declaration's (+inf). p_csViolManTradeWgt is returned with
    the bounds as {(region, fout): weight}."""
    rs = tuple(regions)
    return {
        "v_lossQuant": {(r, f): (0.0, 0.0) for r in rs for f in FNUT},
        "v_minShareMinFertCorr": {(r, g, f): (0.0, 0.2) for r in rs for g in NGRP for f in FNUT},
        "v_nutSurSoiKt": {(r, f): (-INF, INF) for r in rs for f in FNUT},
        "v_ManureNPK": {(r, f): (1e-8, INF) for r in rs for f in FNUT},
        "v_manureImports": {(MS, o): (0.0, INF) for o in FOUT},
        "v_manureExports": {(MS, o): (0.0, INF) for o in FOUT},
        "v_ManureNPKintraTrade": {(r, r1): (0.0, 0.0) for r in rs for r1 in rs},
        "v_ifaFertDataCorrFact": {(MS, i, f): (-0.1, 1000.0) for i in IFAPOS for f in FNUT},
        "p_csViolManTradeWgt": {(r, o): 1e6 for r in rs for o in FOUT},
    }


def v_fertDist_bounds(p_priFertDist_y: dict, regions, NGRP, FNUT, DISTPOS) -> dict:
    r"""The flows: fixed at 0 unless they have a prior mode, then within the prior's minimum and maximum; the losses
    fixed at 0.

    CAPRI's GAMS (l. 888-893):

           v_fertDist.FX(RUNR,NGRP,FNUT,distpos) = 0;
           v_fertDist.fx(RUNR,ngrp,fnut,"loss")  = 0;
           v_fertDist.LO(RUNR,NGRP,FNUT,distpos) $ p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"y")
              = p_priFertDist(runr,"priMin",distpos,fnut,ngrp,"y");
           v_fertDist.UP(RUNR,NGRP,FNUT,distpos) $ p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"y")
              = p_priFertDist(runr,"priMax",distpos,fnut,ngrp,"y");

    p_priFertDist_y: the priors at "Y" with the bounds (set_fert_priors.p_priFertDist_y, p_priFertDist_bounds).
    Index (region, ngrp, fnut, distpos); DISTPOS without "loss"."""
    out = {}
    for r in regions:
        for g in NGRP:
            for f in FNUT:
                out[(r, g, f, "LOSS")] = (0.0, 0.0)
                for d in DISTPOS:
                    if p_priFertDist_y.get((r, "priMode", d, f, g, "Y")):
                        out[(r, g, f, d)] = (p_priFertDist_y.get((r, "priMin", d, f, g, "Y"), 0.0),
                                             p_priFertDist_y.get((r, "priMax", d, f, g, "Y"), 0.0))
                    else:
                        out[(r, g, f, d)] = (0.0, 0.0)
    return out


def v_nutAvailFact_bounds(p_priNutAvailFact_y: dict, regions, FOUT) -> dict:
    r"""The availability factors of the excretions and residues within their priors' range.

    CAPRI's GAMS (l. 907-911):

          v_nutAvailFactExcr.LO(RUNR,FOUT) = p_priNutAvailFact(RUNR,"priMin","excr",FOUT,"Y");
          v_nutAvailFactExcr.Up(RUNR,FOUT) = p_priNutAvailFact(RUNR,"priMax","excr",FOUT,"Y");
          v_nutAvailFactCres.LO(RUNR,FOUT) = p_priNutAvailFact(RUNR,"priMin","cres",FOUT,"Y");
          v_nutAvailFactCres.Up(RUNR,FOUT) = p_priNutAvailFact(RUNR,"priMax","cres",FOUT,"Y");

    Returns {"v_nutAvailFactExcr": {...}, "v_nutAvailFactCres": {...}}; the stat and distpos labels as in
    set_nutavailfact_priors.p_priNutAvailFact_y's keys (region, stat, distpos, fout, "Y")."""
    def get(r, s, d, o):
        return p_priNutAvailFact_y.get((r, s, d, o, "Y"), p_priNutAvailFact_y.get((r, s, d.upper(), o, "Y"), 0.0))
    return {name: {(r, o): (get(r, "priMin", d, o), get(r, "priMax", d, o)) for r in regions for o in FOUT}
            for name, d in (("v_nutAvailFactExcr", "excr"), ("v_nutAvailFactCres", "cres"))}


def v_cropNutNeed_bounds(regions, FNUT) -> dict:
    r"""The need factors' ranges (BASELINE off): the multiplicative one 1-3 (0.5-3 for P and K), the additive one 0-100
    kg per ha (-10 to 50 for P and K).

    CAPRI's GAMS (l. 920-937, 950-951):

          v_cropNutNeedMultFact.LO(RUNR,FNUT,"T") = 1.00;
          v_cropNutNeedMultFact.UP(RUNR,FNUT,"T") = 3.00;
          v_cropNutNeedAddFact.LO(RUNR,FNUT) = 0.;
          v_cropNutNeedAddFact.UP(RUNR,FNUT) = 100.;
          v_cropNutNeedMultFact.LO(RUNR,"PHOF","T") = 0.50;
          v_cropNutNeedMultFact.UP(RUNR,"PHOF","T") = 3.00;
          v_cropNutNeedAddFact.LO(RUNR,"PHOF") = -10.;
          v_cropNutNeedAddFact.UP(RUNR,"PHOF") = 50.;
          v_cropNutNeedMultFact.LO(RUNR,"POTF","T") = 0.50;
          v_cropNutNeedMultFact.UP(RUNR,"POTF","T") = 3.00;
          v_cropNutNeedAddFact.LO(RUNR,"POTF") = -10.;
          v_cropNutNeedAddFact.UP(RUNR,"POTF") = 50.;
    p_priCropNutNeedMultFact(runr,"priMin",fnut,%year%) = v_cropNutNeedMultFact.LO(runr,FNUT,"T");
    p_priCropNutNeedMultFact(runr,"priMax",fnut,%Year%) = v_cropNutNeedMultFact.UP(runr,FNUT,"T");
    """
    pk = ("PHOF", "POTF")
    return {"v_cropNutNeedMultFact": {(r, f, "T"): ((0.5 if f in pk else 1.0), 3.0) for r in regions for f in FNUT},
            "v_cropNutNeedAddFact": {(r, f): ((-10.0, 50.0) if f in pk else (0.0, 100.0)) for r in regions for f in FNUT}}


def v_manureShare_bounds(p_expMeanMannShare: dict, regions, NGRP, A, POTPHO) -> dict:
    r"""The manure shares: fixed at 0 but for the total technology of a group with an expected share (from 0.001,
    unbounded above: p_manureShareUp is 0, l. 291), and the P and K deviations within +-100.

    CAPRI's GAMS (l. 958-960, 970 (not applied), 989, 993):

           v_manureShare.FX(RUNR,NGRP,A) = 0;
           v_manureShare.LO(RUNR,NGRP,"T") $ p_expMeanMannShare(RUNR,NGRP) = 0.001;
           v_manureShare.UP(RUNR,NGRP,"T") $ p_expMeanMannShare(RUNR,NGRP) = +inf;
           v_potphoShDev.up(RUNR,NGRP,potPho) $ p_expMeanMannShare(RUNR,NGRP)= 100;
           v_potphoShDev.lo(RUNR,NGRP,potPho) $ p_expMeanMannShare(RUNR,NGRP)= -100;
    """
    share, dev = {}, {}
    for r in regions:
        for g in NGRP:
            for t in A:
                share[(r, g, t)] = (0.0, 0.0)
            if p_expMeanMannShare.get((r, g)):
                share[(r, g, "T")] = (0.001, INF)
                for p in POTPHO:
                    dev[(r, g, p)] = (-100.0, 100.0)
    return {"v_manureShare": share, "v_potphoShDev": dev}


# ----------------------------------------------------------------------------------------------------------------------
# the start values without restart files (l. 1166-1300; the restart files of fert/ (l. 1049-1148) are not in this
# project's material, and %randomStartVal% is off: the shock factor is 1)
# ----------------------------------------------------------------------------------------------------------------------
def start_values_from_priors(DATA: dict, p_technFact: dict, p_emiLoss: dict, p_priFertDist_y: dict,
                             p_priNutAvailFact_y: dict, p_cropNutNeedMultFactMean: dict, p_cropNutNeedAddFactMean: dict,
                             p_expMeanMannShare: dict, p_priorMTrade_y: dict, MS: str, regions, MPACT, MAACT,
                             LANDTYPES_TO_PACT, LANDTYPES_NO_SLAK, NGRP, FNUT, FOUT, FOUT_T_N, DISTPOS, A, POTPHO,
                             IFAPOS) -> dict:
    r"""Case 3 of the start values: the variables at the data and the priors' modes. {variable: {index: level}}.

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 1166-1206):

       if(p_fertDistStartValueCur eq 0,
          v_manExportOrAppl.l(RUNR,FOUT) $ SUM( MAACT $ p_technFact(RUNR,MAACT,"LEVL","T"),1)
             = SUM( MAACT $ p_technFact(RUNR,MAACT,"LEVL","T"),
                            DATA(RUNR,MAACT,"LEVL","Y") * %data%(RUNR,MAACT,FOUT,"Y") * (p_technFact(RUNR,MAACT,FOUT,"T")+1.)
                          * (1-v_emiLoss.l(RUNR,MAACT,"N","GasRunTot") $ SAMEAS(FOUT,"MANN")))*0.001;
          v_netPutQuant.L(RUNR,FNUT)
             = -DATA("%MSLONG%","NETF",FNUT,"Y")/DATA("%MSLONG%","UAAR","LEVL","Y") * 0.001
                 * DATA(RUNR,"UAAR","LEVL","Y");
          v_actLevl.l(RUNR,MPACT,A) $ p_technFact(RUNR,MPACT,"LEVL",A)
             = DATA(RUNR,MPACT,"LEVL","Y") * p_technFact(RUNR,MPACT,"LEVL",A);
          v_actLevl.l(RUNR,landTypesNoSlak,"T")
             = SUM( (landTypes_to_pact(landTypesNoSlak,MPACT),A)  $ p_technFact(RUNR,MPACT,"LEVL",A),
                           v_actLevl.l(RUNR,MPACT,A));
          v_ManureNPK.L(RUNR,FNUT)
              = SUM( FOUT_T_N(FOUT,FNUT), SUM( (MAACT,A) $ p_technFact(RUNR,MAACT,"LEVL",A),
                     v_actLevl.L(RUNR,MAACT,A) * DATA(RUNR,MAACT,FOUT,"Y")
                        * (p_technFact(RUNR,MAACT,FOUT,A)+1.)
                         * (1-p_emiLoss(RUNR,MAACT,"N","GasRunTot") $ SAMEAS(FOUT,"MANN") )*0.001));
          v_fertDist.L(RUNR,NGRP,FNUT,distpos)   = p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"y");
          v_nutAvailFactExcr.L(RUNR,FOUT)        = p_priNutAvailFact(RUNR,"priMode","excr",FOUT,"Y");
          v_nutAvailFactCres.L(RUNR,FOUT)        = p_priNutAvailFact(RUNR,"priMode","cres",FOUT,"Y");
          v_cropNutNeedMultFact.L(RUNR,FNUT,A)   = p_cropNutNeedMultFactMean(RUNR,FNUT);
          v_cropNutNeedAddFact.L(RUNR,FNUT)      = p_cropNutNeedAddFactMean(RUNR,FNUT);
          v_manureShare.L(RUNR,NGRP,"T")         = p_expMeanMannShare(RUNR,NGRP);
          v_potphoShDev.l(RUNR,NGRP,potPho)      = 0;
          v_ifaFertDataCorrFact.L("%MSLONG%",IFAPOS,FNUT) =  1;
    $iftheni.mtNew %ManureTradeNEW% == on
          v_manureImports.l(runr,FOUT) = max(0, -p_priorMTrade(runr,"priMode",fout,"y"));
          v_manureExports.l(runr,FOUT) = max(0,  p_priorMTrade(runr,"priMode",fout,"y"));
          v_netPutQuant.L(runr,FOUT)   = p_priorMTrade(runr,"priMode",fout,"y");
    $endif.mtNew
          p_fertDistStartValueCur = 3;
       );

    v_emiLoss.l is its fixed value, p_emiLoss (ghgAbatement off, v_emiLoss_fx). The last statement assigns
    v_netPutQuant on the manure outputs' labels (FOUT), as written; those records lie outside the nutrients'. The keys of
    p_emiLoss and p_nitrBalance are upper-cased (this module's convention); p_priorMTrade_y's stat "priMode" and year
    "y" (set_manure_trade_priors.p_priorMTrade_y); p_priNutAvailFact_y's distpos "excr", "cres" and year "Y"."""
    rs = tuple(regions)
    v = {name: {} for name in ("v_manExportOrAppl", "v_netPutQuant", "v_actLevl", "v_ManureNPK", "v_fertDist",
                               "v_nutAvailFactExcr", "v_nutAvailFactCres", "v_cropNutNeedMultFact",
                               "v_cropNutNeedAddFact", "v_manureShare", "v_potphoShDev", "v_ifaFertDataCorrFact",
                               "v_manureImports", "v_manureExports")}
    fnut_of = dict(FOUT_T_N)
    gas = lambda r, a: p_emiLoss.get((r, a, "N", "GASRUNTOT"), 0.0)        # noqa: E731
    uaa_ms = DATA.get((MS, "UAAR", "LEVL"), 0.0)
    for r in rs:
        with_t = [a for a in MAACT if p_technFact.get((r, a, "LEVL", "T"))]
        for o in FOUT:
            if with_t:
                v["v_manExportOrAppl"][(r, o)] = sum(
                    DATA.get((r, a, "LEVL"), 0.0) * DATA.get((r, a, o), 0.0) * (p_technFact.get((r, a, o, "T"), 0.0) + 1.0)
                    * (1.0 - (gas(r, a) if o == "MANN" else 0.0)) for a in with_t) * 0.001
        for f in FNUT:
            v["v_netPutQuant"][(r, f)] = (-DATA.get((MS, "NETF", f), 0.0) / uaa_ms * 0.001
                                          * DATA.get((r, "UAAR", "LEVL"), 0.0))
        for a in MPACT:
            for t in A:
                share = p_technFact.get((r, a, "LEVL", t), 0.0)
                if share:
                    v["v_actLevl"][(r, a, t)] = DATA.get((r, a, "LEVL"), 0.0) * share
        for land in LANDTYPES_NO_SLAK:
            v["v_actLevl"][(r, land, "T")] = sum(v["v_actLevl"].get((r, a, t), 0.0)
                                                 for lt, a in LANDTYPES_TO_PACT if lt == land for t in A
                                                 if p_technFact.get((r, a, "LEVL", t)))
        for f in FNUT:
            v["v_ManureNPK"][(r, f)] = sum(
                v["v_actLevl"].get((r, a, t), 0.0) * DATA.get((r, a, o), 0.0) * (p_technFact.get((r, a, o, t), 0.0) + 1.0)
                * (1.0 - (gas(r, a) if o == "MANN" else 0.0)) * 0.001
                for o in FOUT if fnut_of.get(o) == f for a in MAACT for t in A if p_technFact.get((r, a, "LEVL", t)))
        for g in NGRP:
            for f in FNUT:
                for d in DISTPOS:
                    v["v_fertDist"][(r, g, f, d)] = p_priFertDist_y.get((r, "priMode", d, f, g, "Y"), 0.0)
        for o in FOUT:
            v["v_nutAvailFactExcr"][(r, o)] = p_priNutAvailFact_y.get((r, "priMode", "excr", o, "Y"), 0.0)
            v["v_nutAvailFactCres"][(r, o)] = p_priNutAvailFact_y.get((r, "priMode", "cres", o, "Y"), 0.0)
        for f in FNUT:
            for t in A:
                v["v_cropNutNeedMultFact"][(r, f, t)] = p_cropNutNeedMultFactMean.get((r, f), 0.0)
            v["v_cropNutNeedAddFact"][(r, f)] = p_cropNutNeedAddFactMean.get((r, f), 0.0)
        for g in NGRP:
            v["v_manureShare"][(r, g, "T")] = p_expMeanMannShare.get((r, g), 0.0)
            for p in POTPHO:
                v["v_potphoShDev"][(r, g, p)] = 0.0
        for o in FOUT:
            mode = p_priorMTrade_y.get((r, "priMode", o, "y"), 0.0)
            v["v_manureImports"][(r, o)] = max(0.0, -mode)
            v["v_manureExports"][(r, o)] = max(0.0, mode)
            v["v_netPutQuant"][(r, o)] = mode
    for i in IFAPOS:
        for f in FNUT:
            v["v_ifaFertDataCorrFact"][(MS, i, f)] = 1.0
    return v


def derived_start_values(v: dict, DATA: dict, p_technFact: dict, p_emiLoss: dict, p_nitrBalance: dict,
                         p_nitrFact: dict, p_priMinRate_y: dict, MS: str, RU, regions, MCACT, MAACT, NGRP, FNUT, FOUT,
                         FOUT_T_N, A, LANDTYPES_NO_SLAK, p_ghgMiti_CATC_BioFix: dict | None = None) -> dict:
    r"""The start values derived from case 3's (v, changed in place and returned): the IFA correction per group, the
    manure trade's exports and imports from the applied-or-exported manure, and the soil balance's terms per ha.

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 1214-1300):

       v_ifaFertDataCorrFactReg.l(RUNR,NGRP,FNUT) $ [DATA(runr,ngrp,"levl","y") and p_priMinRate(runr,"priMode",ngrp,fnut,"y")]
          = (v_fertDist.l(RUNR,NGRP,FNUT,"Mine") / %data%(RUNR,NGRP,"LEVL","Y"))
             / p_priMinRate(runr,"priMode",NGRP,FNUT,"Y");
       $$iftheni.mtNew %ManureTradeNEW% == on
          v_manureExports.l(runr,fout)
             = max(0,   v_manExportOrAppl.l(RUNR,FOUT) - SUM( FOUT_T_N(FOUT,FNUT), v_ManureNPK.l(RUNR,FNUT)));
          v_manureImports.l(runr,fout)
             = max(0, - v_manExportOrAppl.l(RUNR,FOUT) + SUM( FOUT_T_N(FOUT,FNUT), v_ManureNPK.l(RUNR,FNUT)));
          v_manureNetExportHa.l(runr,fnut)
            = SUM( FOUT_T_N(FOUT,FNUT), v_manureExports.l(runr,fout) - v_manureImports.l(runr,fout))
            / sum(landTypesNoSlak,v_actLevl.l(RUNR,landTypesNoSlak,"T"))
            * 1000;
          v_manureExports.l("%MSLONG%",FOUT)
             = max(0, SUM( MAP_RR("%MSLONG%",RU), v_manureExports.l(ru,FOUT) - v_manureImports.l(ru,FOUT)));
          v_manureImports.l("%MSLONG%",FOUT)
             = max(0, SUM( MAP_RR("%MSLONG%",RU), v_manureImports.l(ru,FOUT) - v_manureExports.l(ru,FOUT)));
       $$endif.mtNew
       v_gasrunani.l(runr,fnut)
          = SUM((FOUT,MAACT) $ [FOUT_T_N(FOUT,FNUT) and p_technFact(RUNR,MAACT,"LEVL","T")],
                v_actLevl.l(RUNR,MAACT,"T") * %data%(RUNR,MAACT,FOUT,"Y")
                        *(p_technFact(RUNR,MAACT,FOUT,"T")+1.)
                        *(v_emiLoss.l(RUNR,MAACT,"N","GasRunTot") $ SAMEAS(FOUT,"MANN")))
          / sum(landTypesNoSlak, v_actLevl.l(RUNR,landTypesNoSlak,"T"));
       v_excret.l(runr,FNUT)
          = v_ManureNPK.l(RUNR,FNUT) / sum(landTypesNoSlak, v_actLevl.l(RUNR,landTypesNoSlak,"T"))* 1000
          + v_manureNetExportHa.l(runr,fnut)
          + v_gasrunani.l(runr,fnut);
       v_gasrunmin.l(runr,fnut)
          = [- v_netPutQuant.l(RUNR,FNUT) * (0+v_emiLoss.l(RUNR,"NETF","N","GasRunTot") $ SAMEAS(FNUT,"NITF"))]
          / sum(landTypesNoSlak, v_actLevl.l(RUNR,landTypesNoSlak,"T"))
          * 1000;
       v_gasres.l(runr,fnut)
          = SUM((FOUT,MCACT,A) $ [FOUT_T_N(FOUT,FNUT) and p_technFact(RUNR,MCACT,"LEVL",A)],
                v_actLevl.l(RUNR,MCACT,A)
                * %data%(RUNR,MCACT,FOUT,"Y")
                * (p_technFact(RUNR,MCACT,FOUT,A)+1.))
          * (0 + (v_emiLoss.l(RUNR,"NETF","N2O","GasTot") $ SAMEAS(FNUT,"NITF")))
          / sum(landTypesNoSlak, v_actLevl.l(RUNR,landTypesNoSlak,"T"));
       v_expprd.l(runr,fnut)
          = SUM( (MCACT,A) $ p_technFact(RUNR,MCACT,"LEVL",A), v_actLevl.l(RUNR,MCACT,A)
                      * %data%(RUNR,MCACT,FNUT,"Y") * (p_technFact(RUNR,MCACT,FNUT,A)+1.))
          / sum(landTypesNoSlak, v_actLevl.l(RUNR,landTypesNoSlak,"T"));
       v_atmosd.l(runr,FNUT)
          = SUM((MCACT,A) $p_technFact(RUNR,MCACT,"LEVL",A),
                       v_actLevl.l(RUNR,MCACT,A) * p_nitrBalance(RUNR,"AtmDep"))
          / sum(landTypesNoSlak, v_actLevl.l(RUNR,landTypesNoSlak,"T"))
          ;
       v_Cresid.l(runr,FNUT)
             = SUM( (FOUT_T_N(FOUT,FNUT),MCACT,A) $ p_technFact(RUNR,MCACT,"LEVL",A), v_actLevl.l(RUNR,MCACT,A)
                      *  %data%(RUNR,MCACT,FOUT,"Y")
                      * (p_technFact(RUNR,MCACT,FOUT,A)+1.))
             / sum(landTypesNoSlak, v_actLevl.l(RUNR,landTypesNoSlak,"T"))
             - v_atmosd.l(runr,fnut);
       v_minfert.l(runr,fnut)
          = - v_netPutQuant.l(runr,fnut) * 1000 / sum(landTypesNoSlak, v_actLevl.l(RUNR,landTypesNoSlak,"T"));
       v_biofix.l(runr,fnut)
          = (p_ghgMiti(RUNR,"CATC","WinterCov","othImpact","BioFix") * v_actLevl.l(RUNR,"catc","T")) $ SAMEAS(FNUT,"NITF")
           + SUM( (MCACT,A) $ p_technFact(RUNR,MCACT,"LEVL",A), v_actLevl.l(RUNR,MCACT,A)
                      * %data%(RUNR,MCACT,FNUT,"Y")
                      * (p_technFact(RUNR,MCACT,FNUT,A)+1.)
                     * p_nitrFact(RUNR,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF"))
          / sum(landTypesNoSlak, v_actLevl.l(RUNR,landTypesNoSlak,"T"));
       v_nutSurTot.l(RUNR,FNUT)
          = v_minfert.l(runr,fnut) + v_excret.l(runr,fnut) - v_manureNetExportHa.l(runr,fnut) + v_biofix.l(runr,fnut)
          + v_atmosd.l(runr,fnut) + v_Cresid.l(runr,fnut) - v_expprd.l(runr,fnut);
       v_nutSurSoi.l(RUNR,FNUT)
          = v_nutSurTot.l(RUNR,FNUT) - v_gasrunani.l(runr,fnut) - v_gasrunmin.l(runr,fnut) - v_gasres.l(runr,fnut);
       v_nutSurSoiKt.l(RUNR,FNUT)
          = v_nutSurSoi.l(RUNR,FNUT) * sum(landTypesNoSlak, v_actLevl.l(RUNR,landTypesNoSlak,"T")) * 0.001;

    In GAMS the per-ha terms of a region without land divide by zero (an execution error); the port raises then.
    p_ghgMiti_CATC_BioFix {region: p_ghgMiti(region, "CATC", "WinterCov", "othImpact", "BioFix")} (catch crops have no
    level at the base year: the term is 0 without it)."""
    rs, ru = tuple(regions), tuple(RU)
    fnut_of = dict(FOUT_T_N)
    act = v["v_actLevl"]
    lev = lambda r, a, t: act.get((r, a, t), 0.0)                          # noqa: E731
    for k in ("v_ifaFertDataCorrFactReg", "v_manureNetExportHa", "v_gasrunani", "v_excret", "v_gasrunmin", "v_gasres",
              "v_expprd", "v_atmosd", "v_Cresid", "v_minfert", "v_biofix", "v_nutSurTot", "v_nutSurSoi"):
        v.setdefault(k, {})
    v.setdefault("v_nutSurSoiKt", {})
    for r in rs:
        for g in NGRP:
            for f in FNUT:
                rate = p_priMinRate_y.get((r, "priMode", g, f, "Y"), 0.0)
                area = DATA.get((r, g, "LEVL"), 0.0)
                if area and rate:
                    v["v_ifaFertDataCorrFactReg"][(r, g, f)] = v["v_fertDist"].get((r, g, f, "MINE"), 0.0) / area / rate
        for o in FOUT:
            npk = v["v_ManureNPK"].get((r, fnut_of[o]), 0.0)
            v["v_manureExports"][(r, o)] = max(0.0, v["v_manExportOrAppl"].get((r, o), 0.0) - npk)
            v["v_manureImports"][(r, o)] = max(0.0, -v["v_manExportOrAppl"].get((r, o), 0.0) + npk)
    for r in rs:
        land = sum(lev(r, x, "T") for x in LANDTYPES_NO_SLAK)
        if not land:
            raise ZeroDivisionError(f"{r}: no agricultural land at the start (fert/ferttrm_cor_tj.gms l. 1235-1300)")
        for f in FNUT:
            outs = [o for o in FOUT if fnut_of.get(o) == f]
            v["v_manureNetExportHa"][(r, f)] = sum(v["v_manureExports"][(r, o)] - v["v_manureImports"][(r, o)]
                                                   for o in outs) / land * 1000.0
    for o in FOUT:
        net = sum(v["v_manureExports"].get((u, o), 0.0) - v["v_manureImports"].get((u, o), 0.0) for u in ru)
        v["v_manureExports"][(MS, o)] = max(0.0, net)
        v["v_manureImports"][(MS, o)] = max(0.0, -net)
    for r in rs:
        land = sum(lev(r, x, "T") for x in LANDTYPES_NO_SLAK)
        crops = [(c, t) for c in MCACT for t in A if p_technFact.get((r, c, "LEVL", t))]
        for f in FNUT:
            outs = [o for o in FOUT if fnut_of.get(o) == f]
            gasrunani = sum(lev(r, a, "T") * DATA.get((r, a, o), 0.0) * (p_technFact.get((r, a, o, "T"), 0.0) + 1.0)
                            * (p_emiLoss.get((r, a, "N", "GASRUNTOT"), 0.0) if o == "MANN" else 0.0)
                            for o in outs for a in MAACT if p_technFact.get((r, a, "LEVL", "T"))) / land
            excret = v["v_ManureNPK"].get((r, f), 0.0) / land * 1000.0 + v["v_manureNetExportHa"][(r, f)] + gasrunani
            gasrunmin = (-v["v_netPutQuant"].get((r, f), 0.0)
                         * (p_emiLoss.get((r, "NETF", "N", "GASRUNTOT"), 0.0) if f == "NITF" else 0.0)) / land * 1000.0
            gasres = (sum(lev(r, c, t) * DATA.get((r, c, o), 0.0) * (p_technFact.get((r, c, o, t), 0.0) + 1.0)
                          for o in outs for c, t in crops)
                      * (p_emiLoss.get((r, "NETF", "N2O", "GASTOT"), 0.0) if f == "NITF" else 0.0) / land)
            expprd = sum(lev(r, c, t) * DATA.get((r, c, f), 0.0) * (p_technFact.get((r, c, f, t), 0.0) + 1.0)
                         for c, t in crops) / land
            atmosd = sum(lev(r, c, t) * p_nitrBalance.get((r, "ATMDEP"), 0.0) for c, t in crops) / land
            cresid = sum(lev(r, c, t) * DATA.get((r, c, o), 0.0) * (p_technFact.get((r, c, o, t), 0.0) + 1.0)
                         for o in outs for c, t in crops) / land - atmosd
            minfert = -v["v_netPutQuant"].get((r, f), 0.0) * 1000.0 / land
            biofix = ((((p_ghgMiti_CATC_BioFix or {}).get(r, 0.0) * lev(r, "CATC", "T")) if f == "NITF" else 0.0)
                      + sum(lev(r, c, t) * DATA.get((r, c, f), 0.0) * (p_technFact.get((r, c, f, t), 0.0) + 1.0)
                            * (p_nitrFact.get((r, c, "BIOFIX"), 0.0) if f == "NITF" else 0.0) for c, t in crops) / land)
            tot = minfert + excret - v["v_manureNetExportHa"][(r, f)] + biofix + atmosd + cresid - expprd
            soi = tot - gasrunani - gasrunmin - gasres
            for name, val in (("v_gasrunani", gasrunani), ("v_excret", excret), ("v_gasrunmin", gasrunmin),
                              ("v_gasres", gasres), ("v_expprd", expprd), ("v_atmosd", atmosd), ("v_Cresid", cresid),
                              ("v_minfert", minfert), ("v_biofix", biofix), ("v_nutSurTot", tot), ("v_nutSurSoi", soi)):
                v[name][(r, f)] = val
            v["v_nutSurSoiKt"][(r, f)] = soi * land * 0.001
    return v


# ======================================================================================================================
# The solve loop (R2d; fert/ferttrm_cor_tj.gms l. 1482-1662)
# ======================================================================================================================
#: IPOPT's status taken as CONOPT's modelstat 2 ("locally optimal"); any other status is "not optimal" for the loop
OPTIMAL_STATUS = ("Solve_Succeeded",)
#: a row off by more than this is CONOPT's numinfes > 0 (an infeasible solve)
NUMINFES_TOL = 1e-6
#: IPOPT's settings for a try after the first: it starts where the previous try stopped, as CONOPT starts from the
#: levels; a small barrier and bound push keep IPOPT there (the feed calibration's WARM_RESOLVE_OPTIONS)
RESOLVE_OPTIONS = {"ipopt.mu_init": 1e-6, "ipopt.bound_push": 1e-9, "ipopt.bound_frac": 1e-9}


def reset_start_values(st) -> None:
    r"""The start reset at the fifth try of an infeasible model.

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 1573-1588):

       if((p_fertDistTry eq 5),
          v_fertDist.L(RUNR,NGRP,FNUT,distpos)   = p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"y");
          v_nutAvailFactExcr.L(RUNR,FOUT)        = p_priNutAvailFact(RUNR,"priMode","excr",FOUT,"Y");
          v_nutAvailFactCres.L(RUNR,FOUT)        = p_priNutAvailFact(RUNR,"priMode","cres",FOUT,"Y");
          v_cropNutNeedMultFact.L(RUNR,FNUT,A)   = p_cropNutNeedMultFactMean(RUNR,FNUT);
          v_cropNutNeedAddFact.L(RUNR,FNUT)      = p_cropNutNeedAddFactMean(RUNR,FNUT);
          v_manureShare.L(RUNR,NGRP,"T")         = p_expMeanMannShare(RUNR,NGRP);
          v_potphoShDev.l(RUNR,NGRP,potPho)      = 0;
          v_ifaFertDataCorrFact.L("%MSLONG%",IFAPOS,FNUT) =  1;
          v_ifaFertDataCorrFactReg.l(RUNR,NGRP,FNUT) $ [DATA(runr,ngrp,"levl","y") and p_priMinRate(runr,"priMode",ngrp,fnut,"y")]
             = (v_fertDist.l(RUNR,NGRP,FNUT,"Mine") / %data%(RUNR,NGRP,"LEVL","Y"))
                / p_priMinRate(runr,"priMode",NGRP,FNUT,"Y");
          p_fertDistSolutionStats(RAGG,%YEAR%,"SV-reset") = 1;
       );

    v_ifaFertDataCorrFact enters no row at the base year (p_ifaON 0): its existing levels are set."""
    for r in st.RUNR:
        for g in st.NGRP:
            for f in st.FNUT:
                for d in st.DISTPOS:
                    st.var("v_fertDist").L[(r, g, f, d)] = st.p_priFertDist.get((r, "priMode", d, f, g, "Y"), 0.0)
        for o in st.FOUT:
            for d, name in (("excr", "v_nutAvailFactExcr"), ("cres", "v_nutAvailFactCres")):
                st.var(name).L[(r, o)] = st.p_priNutAvailFact.get((r, "priMode", d, o, "Y"), 0.0)
        for f in st.FNUT:
            for t in st.A:
                st.var("v_cropNutNeedMultFact").L[(r, f, t)] = st.p_cropNutNeedMultFactMean.get((r, f), 0.0)
            st.var("v_cropNutNeedAddFact").L[(r, f)] = st.p_cropNutNeedAddFactMean.get((r, f), 0.0)
        for g in st.NGRP:
            st.var("v_manureShare").L[(r, g, "T")] = st.p_expMeanMannShare.get((r, g), 0.0)
            for p in st.POTPHO:
                st.var("v_potphoShDev").L[(r, g, p)] = 0.0
    corr = st.var("v_ifaFertDataCorrFact")
    for k in list(corr.L):
        if k[0] == st.MS:
            corr.L[k] = 1.0
    for r in st.RUNR:
        for g in st.NGRP:
            area = st.DATA.get((r, g, "LEVL"), 0.0)
            for f in st.FNUT:
                rate = st.p_priMinRate.get((r, "priMode", g, f, "Y"), 0.0)
                if area and rate:
                    st.var("v_ifaFertDataCorrFactReg").L[(r, g, f)] = \
                        st.var("v_fertDist").l((r, g, f, "MINE")) / area / rate


def widen_bounds(st, M: dict, n_widen: int) -> None:
    r"""The bounds' widening from the seventh try of an infeasible model; n_widen is the count of widenings so far,
    this one included (p_fertDistSolutionStats(RAGG,%YEAR%,"WidenBounds")), M the solve's marginals {(name, key): .M}.

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 1592-1634):

       if((p_fertDistTry gt 6),
          p_fertDistSolutionStats(RAGG,%YEAR%,"WidenBounds") = p_fertDistSolutionStats(RAGG,%YEAR%,"WidenBounds") + 1;
          v_fertDist.up(RUNR,NGRP,FNUT,distpos) $ ( ABS(v_fertDist.up(RUNR,NGRP,FNUT,distpos)) GT eps)
             = MAX(v_fertDist.up(RUNR,NGRP,FNUT,distpos) * 1.5,v_fertDist.up(RUNR,NGRP,FNUT,distpos)+0.1);
          v_fertDist.lo(RUNR,NGRP,FNUT,distpos) $ ( ABS(v_fertDist.up(RUNR,NGRP,FNUT,distpos)) GT eps)
             = MAX(0,MIN(v_fertDist.lo(RUNR,NGRP,FNUT,distpos) * .5,v_fertDist.lo(RUNR,NGRP,FNUT,distpos)-0.1));
          v_manureShare.LO(RUNR,NGRP,"T")   $ ( ABS(v_manureShare.m(RUNR,NGRP,"T"))   GT eps)
             = MAX(0.,MIN(v_manureShare.LO(RUNR,NGRP,"T") * 0.5,v_manureShare.LO(RUNR,NGRP,"T")-0.1));
          v_manureShare.UP(RUNR,NGRP,"T") $ ( SUM(NGRP1, ABS(v_manureShare.m(RUNR,NGRP1,"T")) GT eps))
             = MAX(v_manureShare.UP(RUNR,NGRP,"T") * 1.5,v_manureShare.UP(RUNR,NGRP,"T")+0.2);
          v_minShareMinFertCorr.UP(RUNR,NGRP,FNUT)   $ (ABS(v_minShareMinFertCorr.M(RUNR,NGRP,FNUT)) gt eps)
             = MIN(1.,v_minShareMinFertCorr.UP(RUNR,NGRP,FNUT)+0.1);
          v_nutAvailFactExcr.LO(RUNR,FOUT) $ ( v_nutAvailFactExcr.M(RUNR,FOUT) gt eps)
             = max(1.E-3, v_nutAvailFactExcr.LO(RUNR,FOUT) * 0.98**p_fertDistSolutionStats(RAGG,%YEAR%,"WidenBounds"));
          v_nutAvailFactExcr.UP(RUNR,FOUT) $ ( v_nutAvailFactExcr.M(RUNR,FOUT) lt 0)
             = min(0.99, v_nutAvailFactExcr.UP(RUNR,FOUT) * 1.02**p_fertDistSolutionStats(RAGG,%YEAR%,"WidenBounds"));
          v_nutAvailFactCres.LO(RUNR,FOUT) $ ( v_nutAvailFactCres.m(RUNR,FOUT) gt eps)
             = min(1.E-3, v_nutAvailFactCres.LO(RUNR,FOUT) * 0.98**p_fertDistSolutionStats(RAGG,%YEAR%,"WidenBounds"));
          v_nutAvailFactCres.UP(RUNR,FOUT) $ ( v_nutAvailFactCres.M(RUNR,FOUT) lt 0)
             = min(0.99, v_nutAvailFactCres.UP(RUNR,FOUT) * 1.02**p_fertDistSolutionStats(RAGG,%YEAR%,"WidenBounds"));
          v_cropNutNeedMultFact.LO(RUNR,FNUT,A)  $ ( ABS(v_cropNutNeedMultFact.M(RUNR,FNUT,A))  GT eps)
             = MAX(0.50, v_cropNutNeedMultFact.LO(RUNR,FNUT,A)*0.98**p_fertDistSolutionStats(RAGG,%YEAR%,"WidenBounds"));
          v_p_aggFertUseDev.UP("%MSLONG%",FNUT) $ ( (v_p_aggFertUseDev.m("%MSLONG%",FNUT) LT -eps)
                                                  $ v_p_aggFertUseDev.range("%MSLONG%",FNUT))
             = v_p_aggFertUseDev.UP("%MSLONG%",FNUT)   * 1.02**p_fertDistSolutionStats(RAGG,%YEAR%,"WidenBounds") ;
          v_p_aggFertUseDev.LO("%MSLONG%",FNUT) $ ( (v_p_aggFertUseDev.m("%MSLONG%",FNUT) GT eps)
                                                  $ v_p_aggFertUseDev.range("%MSLONG%",FNUT))
             = MAX(-.99,MIN(v_p_aggFertUseDev.LO("%MSLONG%",FNUT) - 0.01*p_fertDistSolutionStats(RAGG,%YEAR%,"WidenBounds"),
                            v_p_aggFertUseDev.LO("%MSLONG%",FNUT) * 1.02**p_fertDistSolutionStats(RAGG,%YEAR%,"WidenBounds"))) ;
       );

    GAMS's eps is the smallest number above 0, so "GT eps" is "> 0". The crop residues' lower availability bound takes
    MIN(1.E-3, ...) where the manure's takes MAX: CAPRI's code, kept."""
    W = n_widen
    Mv = lambda name, key: M.get((name, key), 0.0)  # noqa: E731
    fd = st.var("v_fertDist")
    for r in st.RUNR:
        for g in st.NGRP:
            for f in st.FNUT:
                for d in st.DISTPOS:
                    k = (r, g, f, d)
                    if abs(fd.up(k)) > 0:
                        fd.UP[k] = max(fd.up(k) * 1.5, fd.up(k) + 0.1)
                    if abs(fd.up(k)) > 0:
                        fd.LO[k] = max(0.0, min(fd.lo(k) * 0.5, fd.lo(k) - 0.1))
    ms = st.var("v_manureShare")
    for r in st.RUNR:
        any_m = any(abs(Mv("v_manureShare", (r, g1, "T"))) > 0 for g1 in st.NGRP)
        for g in st.NGRP:
            k = (r, g, "T")
            if abs(Mv("v_manureShare", k)) > 0:
                ms.LO[k] = max(0.0, min(ms.lo(k) * 0.5, ms.lo(k) - 0.1))
            if any_m:
                ms.UP[k] = max(ms.up(k) * 1.5, ms.up(k) + 0.2)
            for f in st.FNUT:
                kk = (r, g, f)
                if abs(Mv("v_minShareMinFertCorr", kk)) > 0:
                    v = st.var("v_minShareMinFertCorr")
                    v.UP[kk] = min(1.0, v.up(kk) + 0.1)
        for o in st.FOUT:
            k = (r, o)
            ex, cr = st.var("v_nutAvailFactExcr"), st.var("v_nutAvailFactCres")
            if Mv("v_nutAvailFactExcr", k) > 0:
                ex.LO[k] = max(1e-3, ex.lo(k) * 0.98 ** W)
            if Mv("v_nutAvailFactExcr", k) < 0:
                ex.UP[k] = min(0.99, ex.up(k) * 1.02 ** W)
            if Mv("v_nutAvailFactCres", k) > 0:
                cr.LO[k] = min(1e-3, cr.lo(k) * 0.98 ** W)
            if Mv("v_nutAvailFactCres", k) < 0:
                cr.UP[k] = min(0.99, cr.up(k) * 1.02 ** W)
        for f in st.FNUT:
            for t in st.A:
                k = (r, f, t)
                if abs(Mv("v_cropNutNeedMultFact", k)) > 0:
                    v = st.var("v_cropNutNeedMultFact")
                    v.LO[k] = max(0.5, v.lo(k) * 0.98 ** W)
    dev = st.var("v_p_aggFertUseDev")
    for f in st.FNUT:
        k = (st.MS, f)
        if dev.up(k) - dev.lo(k) > 0:
            if Mv("v_p_aggFertUseDev", k) < 0:
                dev.UP[k] = dev.up(k) * 1.02 ** W
            if Mv("v_p_aggFertUseDev", k) > 0:
                dev.LO[k] = max(-0.99, min(dev.lo(k) - 0.01 * W, dev.lo(k) * 1.02 ** W))


def solve_loop_m_fertDist(st, options: dict | None = None, max_seconds: float = 3600.0, cs_hard: bool = True,
                          log=None, solver: str = "uno+ipopt", phase1_marginals: bool = False) -> dict:
    r"""Solve m_fertDist until it is locally optimal, as CAPRI's loop does; the levels are left in st's variables.
    Returns the last solve's report with the loop's statistics (p_fertDistSolutionStats: Try, resUsd, SV-reset,
    WidenBounds).

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 1506-1664, the display statements left out):

       p_fertDistContinue = 1;
       m_fertDist.reslim  = 4 + card(ru);
       p_fertDistTry = 0;
       while(p_fertDistContinue,
          p_fertDistTry = p_fertDistTry + 1;
          SOLVE m_FertDist MAXIMISING v_hpdFert USING DNLP;
          option dnlp = conopt%conoptNr%;
          p_fertDistSolutionStats(RAGG,%YEAR%,"Try") = p_fertDistSolutionStats(RAGG,%YEAR%,"Try") + 1;
          p_fertDistSolutionStats(RAGG,%YEAR%,"resUsd") = p_fertDistSolutionStats(RAGG,%YEAR%,"resUsd") + m_fertDist.resUsd;
          m_fertDist.reslim = min(m_fertDist.reslim * 2, 120);
          if(m_fertDist.modelstat eq 2,
             p_fertDistContinue = 0;
             DATA(RUNR,"NETF",FNUT,"Y") $ (NOT SAMEAS(RUNR,"%MSLONG%")) = - v_netPutQuant.L(RUNR,FNUT) ;
             if(m_fertDist.solveStat eq 10, option dnlp = conopt4; ... );
          else
             if(p_fertDistSolutionStats(RAGG,%YEAR%,"resUsd") gt 3600,
                p_fertDistContinue = 0;
                abort "ERROR: Fertilizer calibration for %MSLONG% converges too slowly.", p_fertDistSolutionStats;
             );
             if(m_fertDist.numinfes gt 0,
                if((p_fertDistTry eq 5), [the start reset: reset_start_values]);
                if((p_fertDistTry gt 6), [the bounds' widening: widen_bounds]);
                if((p_fertDistTry gt 15),
                   p_fertDistContinue = 0;
                   SOLVE m_FertDist MAXIMISING v_hpdFert USING DNLP;
                   abort "ERROR: Fertilizer calibration for %MSLONG% infeasible.", p_fertDistSolutionStats;
                );
             else
                if((p_fertDistTry gt 15),
                   p_fertDistContinue = 0;
                   display "Feasible but not optimal. This solution is probably good enough.";
                else
                   if((p_fertDistTry gt 8), option dnlp = conopt4);
                   p_fertDistContinue = 1;
                );
             );
          );
       );

    The solver (solver "uno+ipopt", fert_mod.UNO_OPTIONS): Uno's filter SQP where the model has at most
    fert_mod.UNO_MAX_VARIABLES variables, from the try's start; where Uno ends infeasible (or fails), IPOPT solves the
    same try from the same start, and the member state's later tries are IPOPT's (Romania: Uno's restoration phase
    ended infeasible in every try, and CAPRI's guard on the total time stopped the loop). A feasible Uno end point
    counts as an optimal try. solver "ipopt": IPOPT alone. IPOPT's time limits per try (reslim 4 + card(ru), doubled up to 120 s) are the
    solver's pacing and not ported: IPOPT runs each try to its own end; CAPRI's switch to CONOPT 4 (a solver failure,
    or the ninth try of a feasible, not optimal model) has no counterpart. A try after the first starts at the
    previous try's levels, with RESOLVE_OPTIONS after a feasible try. An infeasible try leaves the levels where the
    try started, and the next try uses IPOPT's own start settings: IPOPT's end point of an infeasible solve is its
    restoration phase's, not CONOPT's phase-1 point near the start (Romania, 10 December 2026: continuing from it
    ended at objective -104057.6, 107 of 1,376 values within 1% of CAPRI's; from the try's start, after the same
    widenings, -101571.8 and 896). The guard on the total time (3600 s) is CAPRI's (max_seconds)."""
    import time

    from capri_mod.fert.equations import fert_mod as FM
    stats = {"Try": 0, "resUsd": 0.0, "SV-reset": 0, "WidenBounds": 0}
    p_fertDistTry = 0
    infeasible = False
    use_uno = solver == "uno+ipopt"
    while True:
        p_fertDistTry += 1
        m, obj = FM.m_fertDist(st, cs_hard)
        t0 = time.time()
        warm = p_fertDistTry > 1 and not infeasible
        start = {name: dict(v.L) for name, v in st.v.items()}
        out = None
        if use_uno and len(m.X) <= FM.UNO_MAX_VARIABLES:
            try:
                out = FM.solve_m_fertDist_uno(m, obj)
            except Exception as error:          # Uno stops with an error: IPOPT takes the try
                out = {"status": f"uno:error {error}", "max_violation": float("inf")}
            if out["max_violation"] <= NUMINFES_TOL:
                out["status"] = OPTIMAL_STATUS[0]
            else:                               # IPOPT from the try's start, and for the later tries
                use_uno = False
                for name, levels in start.items():
                    st.v[name].L = levels
                out = None
        if out is None:
            out = FM.solve_m_fertDist(m, obj, {**(options or {}), **(RESOLVE_OPTIONS if warm else {})})
        stats["Try"] += 1
        stats["resUsd"] += time.time() - t0
        if log:
            log(f"try {p_fertDistTry}: {out['status']} objective {out['objective']:.4f} "
                f"violation {out['max_violation']:.1e}")
        infeasible = out["max_violation"] > NUMINFES_TOL
        if infeasible:
            # IPOPT's end point of an infeasible try is its restoration phase's, far from a sensible start (objective
            # values of -1e8 and below): the levels go back to the try's start, CONOPT's infeasible end point being
            # its phase-1 point near the start. The marginals of the failed try still steer the widening.
            for name, levels in start.items():
                st.v[name].L = levels
            if phase1_marginals:
                # Beyond the port (K278): CONOPT's phase 1 written out (fert_mod.solve_m_fertDist_phase1). The
                # widening is steered by the marginals at the point of least infeasibility, which CAPRI takes from
                # CONOPT, instead of by those where IPOPT's restoration phase stopped. Off by default.
                ph = FM.solve_m_fertDist_phase1(m)
                out["M"] = ph["M"]
                if log:
                    log(f"   phase 1: {ph['status']} least total violation {ph['infeasibility']:.4g}, largest "
                        f"{ph['max_violation']:.1e}, {len(ph['M'])} marginals")
        if out["status"] in OPTIMAL_STATUS and not infeasible:
            for r in st.RUNR:
                if r != st.MS:
                    for f in st.FNUT:
                        st.DATA[(r, "NETF", f)] = -st.var("v_netPutQuant").l((r, f))
            break
        if stats["resUsd"] > max_seconds:
            raise RuntimeError(f"Fertilizer calibration for {st.MS} converges too slowly: {stats}")
        if infeasible:
            if p_fertDistTry == 5:
                reset_start_values(st)
                stats["SV-reset"] = 1
            if p_fertDistTry > 6:
                stats["WidenBounds"] += 1
                widen_bounds(st, out["M"], stats["WidenBounds"])
            if p_fertDistTry > 15:
                raise RuntimeError(f"Fertilizer calibration for {st.MS} infeasible: {stats}")
        elif p_fertDistTry > 15:
            break          # "Feasible but not optimal. This solution is probably good enough."
    return {**out, **stats}


def _ragg_members(RAGG, RU, MAP_RR) -> dict:
    """{aggregate: [its regional units]}: SUM(ru $ map_rr(ragg,ru), ...)."""
    return {g: [u for u in RU if (g, u) in MAP_RR] for g in RAGG}


def _weighted_mean_to_RAGG(v: dict, w_ru: dict, members: dict, keys_of_ru) -> None:
    """v(RAGG, k) $ p_weights(RAGG, k) = sum(ru $ map_rr(ragg,ru), p_weights(ru, k) * v(ru, k)) / p_weights(RAGG, k),
    p_weights(RAGG, k) = sum(ru $ map_rr(ragg,ru), p_weights(ru, k)). An aggregate whose weight is 0 keeps its level.
    keys_of_ru(ru) yields the (rest-of-key, weight-key) pairs of one unit."""
    for g, units in members.items():
        num, den = defaultdict(float), defaultdict(float)
        for u in units:
            for k, wk in keys_of_ru(u):
                w = w_ru.get((u,) + wk, 0.0)
                num[k] += w * v.get((u,) + k, 0.0)
                den[k] += w
        for k, d in den.items():
            if d:
                v[(g,) + k] = num[k] / d


def aggregate_solution_to_RAGG(L: dict, DATA: dict, p_technFact: dict, p_nitrFact: dict, MS: str, RU, NUTS1,
                               MAP_RR, MCACT, NGRP, CACT_TO_NGRP: dict, FNUT, FOUT, FOUT_T_N, PERM_NGRP, A,
                               DISTPOS) -> list:
    r"""The estimation's levels of the regional units aggregated to the member state and its NUTS 1 regions, for the
    reports and computations after the loop. L holds the levels {variable name: {key: level}} (v_actLevl,
    v_cropNutNeedMultFact, v_cropNutNeedAddFact, v_nutAvailFactExcr, v_nutAvailFactCres, v_netPutQuant, v_fertDist,
    v_emiLoss); the aggregates' levels are written into it. Returns RAGG.

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 1771-1926; %ghgAbatement% and %PEST_DISAGG% off at the base year, so
    v_yldMit, p_ghgMiti and v_yldPestFac's terms are not there):

      ragg("%MSLONG%") = yes;
      ragg(nuts1) $ map_rr("%MSLONG%",nuts1) = yes;
      ragg(nuts2) $ map_rr("%MSLONG%",nuts2) = yes;
      ragg(ru) = no;
*     --- v_cropNutNeedMultfact is weighted average of multfact for RU, with weights being the LHS of NUTNED_
      p_weights(ru,"grof",fnut)
      =
          SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ [p_technFact(RU,MCACT,"LEVL",A) and DATA(RU,MCACT,"levl","Y")],
               v_actLevl.L(RU,MCACT,A)
                  * (DATA(RU,MCACT,FNUT,"Y")
                     * (1-p_nitrFact(RU,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF"))
                     * (p_nitrFact(RU,"ALL","DEFR") $ SAMEAS(FNUT,"NITF") + 1 $ (NOT SAMEAS(FNUT,"NITF")))
                     * SQRT([1.+p_technFact(RU,MCACT,"Yield",A)
                                 + 0.2 $ SAMEAS(MCACT,"GRAI") - 0.2 $ SAMEAS(MCACT,"GRAE")] $ DATA(RU,MCACT,FNUT,"Y"))
                      *(p_technFact(RU,MCACT,FNUT,A)+1.)));
      p_weights(RAGG,"grof",fnut) = sum(ru $ map_rr(ragg,ru), p_weights(ru,"grof",fnut));
      v_cropNutNeedMultFact.L(RAGG,FNUT,A) $ p_weights(RAGG,"grof",fnut)
         = sum(ru $ map_rr(ragg,ru), p_weights(ru,"grof",fnut) * v_cropNutNeedMultFact.L(RU,FNUT,A))
         / p_weights(RAGG,"grof",fnut);
*     --- v_cropNutNeedAddfact is weighted average of v_cropNutNeedAddfact for RU, with weights being the levels
*         modified with factors on LHS of NUTNED_
      p_weights(ru,"grof",fnut)
      =
          SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ [p_technFact(RU,MCACT,"LEVL",A) and DATA(RU,MCACT,"levl","Y")],
               v_actLevl.L(RU,MCACT,A)
                     * (p_nitrFact(RU,"ALL","DEFR") $ SAMEAS(FNUT,"NITF") + 1 $ (NOT SAMEAS(FNUT,"NITF")))
                     * SQRT([1.+p_technFact(RU,MCACT,"Yield",A)
                                 + 0.2 $ SAMEAS(MCACT,"GRAI") - 0.2 $ SAMEAS(MCACT,"GRAE")] $ DATA(RU,MCACT,FNUT,"Y"))
                      *(p_technFact(RU,MCACT,FNUT,A)+1.));
      p_weights(RAGG,"grof",fnut) = sum(ru $ map_rr(ragg,ru), p_weights(ru,"grof",fnut));
      v_cropNutNeedAddFact.L(RAGG,FNUT) $ p_weights(RAGG,"grof",fnut)
         = sum(ru $ map_rr(ragg,ru), p_weights(ru,"grof",fnut) * v_cropNutNeedAddFact.L(RU,FNUT))
         / p_weights(RAGG,"grof",fnut);
*     For v_nutAvailFactExcr, the weights are the manure fertilizer flows to NUTNED_
      p_weights(RU,"grof",fout) = sum((ngrp,fnut) $ FOUT_T_N(FOUT,FNUT),  v_fertDist.L(RU,NGRP,FNUT,"Excr"));
      p_weights(RAGG,"grof",fout) = sum(ru $ map_rr(ragg,ru), p_weights(ru,"grof",fout));
      v_nutAvailFactExcr.L(RAGG,FOUT) $ p_weights(RAGG,"grof",FOUT)
         = sum(ru $ map_rr(ragg,ru), p_weights(ru,"grof",FOUT) * v_nutAvailFactExcr.L(RU,FOUT))
         / p_weights(RAGG,"grof",FOUT);
*     For v_nutAvailFactCres, the weights are total deliveries of CRES (rhs of nutned_)
      p_weights(RU,"grof",fout)
         = sum((ngrp,fnut) $ FOUT_T_N(FOUT,FNUT),
            (v_fertDist.L(RU,NGRP,FNUT,"Cres") * (1.-v_emiLoss.l(RU,"NETF","N2O","GasTot") $ SAMEAS(FNUT,"NITF") ))
                $ (NOT PERM_NGRP(NGRP))
          + SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ (p_technFact(RU,MCACT,"LEVL",A) and PERM_NGRP(NGRP)),
                       v_actLevl.L(RU,MCACT,A) * DATA(RU,MCACT,FOUT,"Y") * (p_technFact(RU,MCACT,FOUT,A)+1.)
                     * (1.-v_emiLoss.L(RU,"NETF","N2O","GasTot") $ SAMEAS(FNUT,"NITF") )));
      p_weights(RAGG,"grof",fout) = sum(ru $ map_rr(ragg,ru), p_weights(ru,"grof",fout));
      v_nutAvailFactCres.L(RAGG,FOUT) $ p_weights(RAGG,"grof",FOUT)
         = sum(ru $ map_rr(ragg,ru), p_weights(ru,"grof",FOUT) * v_nutAvailFactCres.L(RU,FOUT))
         / p_weights(RAGG,"grof",FOUT);
*     --- NetPutQuant is simple to aggregate - just adding up.
      v_netPutQuant.L(RAGG,FNUT) = SUM(RU $ MAP_RR(RAGG,RU), v_netPutQuant.L(RU,FNUT));
*     --- v_fertDist is also aggregated by simple addition
      v_fertDist.l(RAGG,NGRP,FNUT,DISTPOS) = SUM(RU $ MAP_RR(RAGG,RU), v_fertDist.l(RU,NGRP,FNUT,DISTPOS));

    The labels of DISTPOS and of v_emiLoss are upper case in the port's keys ("EXCR", "CRES", "GASTOT")."""
    RU = list(RU)
    ragg = [g for g in [MS] + [n for n in NUTS1 if (MS, n) in MAP_RR] if g not in RU]
    ragg += [u for u in sorted({u for (g, u) in MAP_RR if g == MS}) if u not in RU and u not in ragg
             and u not in NUTS1 and u != MS]
    members = _ragg_members(ragg, RU, MAP_RR)
    lev, D, tf = L["v_actLevl"], DATA, p_technFact
    emi = L.get("v_emiLoss", {})
    pairs = [(c, g) for g, crops in CACT_TO_NGRP.items() for c in crops if c in set(MCACT)]

    def shift(u, c, f, t):
        s = 1.0 + tf.get((u, c, "Yield", t), 0.0) + (0.2 if c == "GRAI" else 0.0) - (0.2 if c == "GRAE" else 0.0)
        return s ** 0.5 if D.get((u, c, f), 0.0) else 0.0

    def defr(u, f):
        return p_nitrFact.get((u, "ALL", "DEFR"), 0.0) if f == "NITF" else 1.0

    def active(u, c, t):
        return tf.get((u, c, "LEVL", t)) and D.get((u, c, "LEVL"), 0.0)

    w_mult, w_add = defaultdict(float), defaultdict(float)
    for u in RU:
        for f in FNUT:
            for c, _g in pairs:
                biofix = p_nitrFact.get((u, c, "BIOFIX"), 0.0) if f == "NITF" else 0.0
                for t in A:
                    if not active(u, c, t):
                        continue
                    common = lev.get((u, c, t), 0.0) * defr(u, f) * shift(u, c, f, t) * (tf.get((u, c, f, t), 0.0) + 1.0)
                    w_mult[(u, f)] += common * D.get((u, c, f), 0.0) * (1.0 - biofix)
                    w_add[(u, f)] += common
    _weighted_mean_to_RAGG(L["v_cropNutNeedMultFact"], w_mult, members,
                           lambda u: [((f, t), (f,)) for f in FNUT for t in A])
    _weighted_mean_to_RAGG(L["v_cropNutNeedAddFact"], w_add, members, lambda u: [((f,), (f,)) for f in FNUT])

    fd = L["v_fertDist"]
    w_excr, w_cres = defaultdict(float), defaultdict(float)
    for u in RU:
        n2o = emi.get((u, "NETF", "N2O", "GASTOT"), 0.0)
        for o, f in FOUT_T_N:
            loss = (1.0 - n2o) if f == "NITF" else 1.0
            for g in NGRP:
                w_excr[(u, o)] += fd.get((u, g, f, "EXCR"), 0.0)
                if g not in PERM_NGRP:
                    w_cres[(u, o)] += fd.get((u, g, f, "CRES"), 0.0) * loss
                else:
                    w_cres[(u, o)] += sum(lev.get((u, c, t), 0.0) * D.get((u, c, o), 0.0) * (tf.get((u, c, o, t), 0.0) + 1.0)
                                          * loss for c in CACT_TO_NGRP.get(g, ()) for t in A
                                          if tf.get((u, c, "LEVL", t)))
    _weighted_mean_to_RAGG(L["v_nutAvailFactExcr"], w_excr, members, lambda u: [((o,), (o,)) for o in FOUT])
    _weighted_mean_to_RAGG(L["v_nutAvailFactCres"], w_cres, members, lambda u: [((o,), (o,)) for o in FOUT])

    for g, units in members.items():
        for f in FNUT:
            L["v_netPutQuant"][(g, f)] = sum(L["v_netPutQuant"].get((u, f), 0.0) for u in units)
        for n in NGRP:
            for f in FNUT:
                for d in DISTPOS:
                    fd[(g, n, f, d)] = sum(fd.get((u, n, f, d), 0.0) for u in units)
    return ragg


def DATA_aggregate_MS_after_estimation(DATA: dict, L: dict, p_technFact: dict, p_nitrFact: dict, MS: str, RU,
                                       MAP_RR, MCACT, FERT_DIST, FNUT, FOUT, NGRP, CACT_TO_NGRP: dict, A) -> None:
    r"""The member state's rows per crop as the regional units' level-weighted means, its activity levels and its
    manure shares, after the estimation (the NUTS 1 regions keep theirs: the estimator ran over them). L holds the
    levels {variable name: {key: level}} (v_actLevl, v_manureShare); the member state's are written into it.

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 1966-2001, %YEAR% = "Y"):

       option kill=RAGG;
       RAGG(MS)           = YES;
       DATA(RAGG,MCACT,FERT_DIST,%YEAR%) $ DATA(RAGG,MCACT,"LEVL",%YEAR%)
         = SUM(MAP_RR(RAGG,RU),DATA(RU,MCACT,FERT_DIST,%YEAR%) * DATA(RU,MCACT,"LEVL",%YEAR%))/DATA(RAGG,MCACT,"LEVL",%YEAR%);
       DATA(RAGG,MCACT,FNUT,%YEAR%) $ DATA(RAGG,MCACT,"LEVL",%YEAR%)
         = SUM(MAP_RR(RAGG,RU),DATA(RU,MCACT,FNUT,%YEAR%) * DATA(RU,MCACT,"LEVL",%YEAR%))/DATA(RAGG,MCACT,"LEVL",%YEAR%);
       DATA(RAGG,MCACT,FOUT,%YEAR%) $ DATA(RAGG,MCACT,"LEVL",%YEAR%)
         = SUM(MAP_RR(RAGG,RU),DATA(RU,MCACT,FOUT,%YEAR%) * DATA(RU,MCACT,"LEVL",%YEAR%))/DATA(RAGG,MCACT,"LEVL",%YEAR%);
       v_actLevl.L(RAGG,MCACT,A) = SUM(MAP_RR(RAGG,RU),v_actLevl.L(RU,MCACT,A));
*      --- aggregate NITM is a regional average weighted with regional retention
       v_manureShare.scale(RAGG,NGRP,"T")
        = SUM( (RU,MCACT,A) $ (MAP_RR(RAGG,RU) AND CACT_TO_NGRP(MCACT,NGRP)),
            v_actLevl.L(RU,MCACT,A) * DATA(RU,MCACT,"NITF",%YEAR%) * (p_technFact(RU,MCACT,"NITF",A)+1.)
              * (1-p_nitrFact(RU,MCACT,"BioFix")));
       v_manureShare.FX(RAGG,NGRP,"T") $ v_manureShare.scale(RAGG,NGRP,"T")
         = SUM( (RU,MCACT,A) $ (MAP_RR(RAGG,RU) AND CACT_TO_NGRP(MCACT,NGRP)),
            v_actLevl.L(RU,MCACT,A) * DATA(RU,MCACT,"NITF",%YEAR%) * (p_technFact(RU,MCACT,"NITF",A)+1.)
              * (1-p_nitrFact(RU,MCACT,"BioFix")) * v_manureShare.l(RU,NGRP,"T"))/v_manureShare.scale(RAGG,NGRP,"T");
       v_manureShare.FX(RAGG,NGRP,A) = v_manureShare.L(RAGG,NGRP,"T");
*      --- Aggregate NITM to "calibrate" NITMTOT_ (ferttrm_mod.gms)
       DATA(RAGG,MCACT,"MINS",%YEAR%) $ (DATA(RAGG,MCACT,"NITF",%YEAR%)*DATA(RAGG,MCACT,"LEVL",%YEAR%))
           = SUM( RU $ MAP_RR(RAGG,RU), DATA(RU,MCACT,"NITF",%YEAR%)*SUM( CACT_TO_NGRP(MCACT,NGRP),
                   v_manureShare.L(RU,NGRP,"T"))*DATA(RU,MCACT,"LEVL",%YEAR%))
               / (DATA(RAGG,MCACT,"LEVL",%YEAR%)*DATA(RAGG,MCACT,"NITF",%YEAR%));

    RAGG(MS) is the run's member state (the other member states have no levels). MAP_RR holds (MS, MS): a member
    state without regions (RU the member state alone) gets its own values back. v_manureShare.scale is CAPRI's
    temporary weight (a GAMS attribute used as a parameter)."""
    units = [u for u in RU if (MS, u) in MAP_RR]
    if not units:
        return
    D, tf, lev, share = DATA, p_technFact, L["v_actLevl"], L["v_manureShare"]
    groups_of = defaultdict(list)
    for g, crops in CACT_TO_NGRP.items():
        for c in crops:
            groups_of[c].append(g)
    for rows in (FERT_DIST, FNUT, FOUT):
        for c in MCACT:
            lv = D.get((MS, c, "LEVL"), 0.0)
            if not lv:
                continue
            for w in rows:
                D[(MS, c, w)] = sum(D.get((u, c, w), 0.0) * D.get((u, c, "LEVL"), 0.0) for u in units) / lv
    for c in MCACT:
        for t in A:
            lev[(MS, c, t)] = sum(lev.get((u, c, t), 0.0) for u in units)
    for g in NGRP:
        num = den = 0.0
        for u in units:
            for c in CACT_TO_NGRP.get(g, ()):
                bio = 1.0 - p_nitrFact.get((u, c, "BIOFIX"), 0.0)
                for t in A:
                    w = lev.get((u, c, t), 0.0) * D.get((u, c, "NITF"), 0.0) * (tf.get((u, c, "NITF", t), 0.0) + 1.0) * bio
                    den += w
                    num += w * share.get((u, g, "T"), 0.0)
        if den:
            share[(MS, g, "T")] = num / den
        for t in A:
            if (MS, g, "T") in share:
                share[(MS, g, t)] = share[(MS, g, "T")]
    for c in MCACT:
        denom = D.get((MS, c, "LEVL"), 0.0) * D.get((MS, c, "NITF"), 0.0)
        if denom:
            D[(MS, c, "MINS")] = sum(D.get((u, c, "NITF"), 0.0) * sum(share.get((u, g, "T"), 0.0) for g in groups_of.get(c, ()))
                                     * D.get((u, c, "LEVL"), 0.0) for u in units) / denom


def DATA_fertiliser_balance_after_estimation(DATA: dict, L: dict, p_technFact: dict, p_nitrFact: dict,
                                             p_emiLoss: dict, MS: str, RUNR, RU, MAP_RR, MCACT, MPACT, MAACT, FNUT,
                                             FOUT, FOUT_T_N, CACT_TO_NGRP: dict, PACT_TO_Y: dict, A,
                                             base_year_or_baseline: bool = True, calc_nBalance=None) -> None:
    r"""The regions' fertiliser balance rows from the estimation's levels: the total retention (GROF of the
    nutrients) and its correction to the managed need (CORF), the purchases of mineral fertiliser (NETF), the
    internal use (INTF), the manure's output, use and losses (GROF, INTF, LOSF of MANN, MANP, MANK), its unit value
    and the animals' ammonia output (GNH3). L holds the levels {variable name: {key: level}} (v_actLevl,
    v_cropNutNeedMultFact, v_cropNutNeedAddFact, v_netPutQuant). calc_nBalance(DATA), when given, runs
    reports/calc_nbalance.gms at its place in CAPRI's order.

    CAPRI's GAMS (fert/ferttrm_cor_tj.gms l. 2063-2152, %YEAR% = "Y", %FARM_B% off):

       RUNR(Rall)                       = NO;
       RUNR("%MSLONG%")                       = YES;
       RUNR(NUTS1) $ MAP_RR("%MSLONG%",NUTS1) = YES;
       RUNR(RU) $ MAP_RR("%MSLONG%",RU)  = YES;
*      --- total nutrient retention
       DATA(RUNR,"GROF",FNUT,%YEAR%)
          = SUM( MCACT, DATA(RUNR,MCACT,"LEVL",%YEAR%)*DATA(RUNR,MCACT,FNUT,%YEAR%)) * 0.001;
*      --- correction factor: total uptake (= retention plus management factors) by total retention
       DATA(RUNR,"CORF",FNUT,%YEAR%) $ DATA(RUNR,"GROF",FNUT,%YEAR%)
         = SUM( (MCACT,A,NGRP) $ (CACT_TO_NGRP(MCACT,NGRP) and p_technFact(RUNR,MCACT,"LEVL",A)),
              v_actLevl.L(RUNR,MCACT,A) *
                 (DATA(RUNR,MCACT,FNUT,"Y") * (1-p_nitrFact(RUNR,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF"))
                    * v_cropNutNeedMultFact.L(RUNR,FNUT,A)
                   + v_cropNutNeedAddFact.L(RUNR,FNUT))
                    * (p_nitrFact(RUNR,"ALL","DEFR") $ SAMEAS(FNUT,"NITF") + 1 $ (NOT SAMEAS(FNUT,"NITF")))
                    * SQRT( SUM(PACT_TO_Y(MCACT,O), (1.+p_technFact(RUNR,MCACT,O,A)))
                            + 0.2 $ SAMEAS(MCACT,"GRAI") - 0.2 $ SAMEAS(MCACT,"GRAE"))
                    * (1.+p_technFact(RUNR,MCACT,FNUT,A))
            ) * 0.001 /DATA(RUNR,"GROF",FNUT,%YEAR%);
*      --- calculate N-balance position from results
$batinclude 'reports\calc_nBalance.gms' %YEAR%
       if ( %workingForBaseYearOrBaselineNotCapregTS% ne 1,
$batinclude 'fert\calc_managed_need.gms' %YEAR%
       else
            DATA(RUNR,"GROF",FNUT,%YEAR%) = DATA(RUNR,"GROF",FNUT,%YEAR%) * DATA(RUNR,"CORF",FNUT,%YEAR%);
       );
*      --- purchases of mineral fertiliser per region
       DATA(RUNR,"NETF",FNUT,%YEAR%)  = -v_netPutQuant.L(RUNR,FNUT);
       DATA("%MSLONG%","NETF",FNUT,%YEAR%) = SUM(MAP_RR("%MSLONG%",RU), DATA(RU,"NETF",FNUT,%YEAR%));
*      --- internal use of organic fertiliser per region
       DATA(RUNR,"INTF",FNUT,%YEAR%) = DATA(RUNR,"GROF",FNUT,%YEAR%) - DATA(RUNR,"NETF",FNUT,%YEAR%);
*      --- gross output of organic fertiliser per region
       DATA(RUNR,"GROF",FOUT,%YEAR%)
         =    SUM( (MPACT,A), v_actLevl.L(RUNR,MPACT,A)*DATA(RUNR,MPACT,FOUT,%YEAR%)*(p_technFact(RUNR,MPACT,FOUT,A)+1.)) * 0.001;
*      --- internal use of organic fertiliser per region
       DATA(RUNR,"INTF",FOUT,%YEAR%) = SUM( FOUT_T_N(FOUT,FNUT), DATA(RUNR,"INTF",FNUT,%YEAR%));
*      --- losses of organic fertiliser per region
       DATA(RUNR,"LOSF",FOUT,%YEAR%) = DATA(RUNR,"GROF",FOUT,%YEAR%) - DATA(RUNR,"INTF",FOUT,%YEAR%);
*      --- gross unit value for organic fertiliser (= value of internal used
*          at purchasing prices of mineral in relation to total output)
       DATA(RUNR,"UVAG",FOUT,%YEAR%)
           = (SUM( FOUT_T_N(FOUT,FNUT), DATA(RUNR,"UVAG",FNUT,%YEAR%)*DATA(RUNR,"INTF",FNUT,%YEAR%))
                                         / DATA(RUNR,"GROF",FOUT,%YEAR%)) $ DATA(RUNR,"GROF",FOUT,%YEAR%);
*      --- output of ammonia per animal
       DATA(RUNR,MAACT,"GNH3",%YEAR%) = DATA(RUNR,MAACT,"MANN",%YEAR%) * p_emiLoss(RUNR,MAACT,"NH3","GasTot");

    RUNR is passed in CAPRI's order (the member state, its NUTS 1 regions, its regional units). The single-year
    branch (calc_managed_need.gms, CAPREG's time series) is not ported: base_year_or_baseline must be True."""
    if not base_year_or_baseline:
        raise NotImplementedError("calc_managed_need.gms (CAPREG's time series) is not ported")
    D, tf, lev = DATA, p_technFact, L["v_actLevl"]
    mult, add, net = L["v_cropNutNeedMultFact"], L["v_cropNutNeedAddFact"], L["v_netPutQuant"]
    pairs = [(c, g) for g, crops in CACT_TO_NGRP.items() for c in crops]
    for r in RUNR:
        for f in FNUT:
            D[(r, "GROF", f)] = sum(D.get((r, c, "LEVL"), 0.0) * D.get((r, c, f), 0.0) for c in MCACT) * 0.001
    for r in RUNR:
        defr = p_nitrFact.get((r, "ALL", "DEFR"), 0.0)
        for f in FNUT:
            grof = D.get((r, "GROF", f), 0.0)
            if not grof:
                continue
            tot = 0.0
            for c, _g in pairs:
                bio = (1.0 - p_nitrFact.get((r, c, "BIOFIX"), 0.0)) if f == "NITF" else 1.0
                for t in A:
                    if not tf.get((r, c, "LEVL", t)):
                        continue
                    yld = sum(1.0 + tf.get((r, c, o, t), 0.0) for o in PACT_TO_Y.get(c, ()))
                    yld += (0.2 if c == "GRAI" else 0.0) - (0.2 if c == "GRAE" else 0.0)
                    tot += (lev.get((r, c, t), 0.0)
                            * (D.get((r, c, f), 0.0) * bio * mult.get((r, f, t), 0.0) + add.get((r, f), 0.0))
                            * (defr if f == "NITF" else 1.0) * yld ** 0.5 * (1.0 + tf.get((r, c, f, t), 0.0)))
            D[(r, "CORF", f)] = tot * 0.001 / grof
    if calc_nBalance is not None:
        calc_nBalance(D)
    for r in RUNR:
        for f in FNUT:
            D[(r, "GROF", f)] = D.get((r, "GROF", f), 0.0) * D.get((r, "CORF", f), 0.0)
    for r in RUNR:
        for f in FNUT:
            D[(r, "NETF", f)] = -net.get((r, f), 0.0)
    units = [u for u in RU if (MS, u) in MAP_RR]
    for f in FNUT:
        D[(MS, "NETF", f)] = sum(D.get((u, "NETF", f), 0.0) for u in units)
    for r in RUNR:
        for f in FNUT:
            D[(r, "INTF", f)] = D.get((r, "GROF", f), 0.0) - D.get((r, "NETF", f), 0.0)
        for o in FOUT:
            D[(r, "GROF", o)] = sum(lev.get((r, a, t), 0.0) * D.get((r, a, o), 0.0) * (tf.get((r, a, o, t), 0.0) + 1.0)
                                    for a in MPACT for t in A) * 0.001
            D[(r, "INTF", o)] = sum(D.get((r, "INTF", f), 0.0) for oo, f in FOUT_T_N if oo == o)
            D[(r, "LOSF", o)] = D[(r, "GROF", o)] - D[(r, "INTF", o)]
            g = D[(r, "GROF", o)]
            D[(r, "UVAG", o)] = (sum(D.get((r, "UVAG", f), 0.0) * D.get((r, "INTF", f), 0.0)
                                     for oo, f in FOUT_T_N if oo == o) / g) if g else 0.0
        for a in MAACT:
            D[(r, a, "GNH3")] = D.get((r, a, "MANN"), 0.0) * p_emiLoss.get((r, a, "NH3", "GASTOT"), 0.0)
