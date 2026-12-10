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
l. 190-193; the farm types are not run). GAMS assigns a symbol element by element in the set's order, and a statement
whose right-hand side reads the same symbol at the member state sees the member state's new value once it is assigned
(p_nutSurSoiKtMean below): the functions follow that order.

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

    The second statement runs over RUNR in RALL's order, the member state first, so the regions after it read the
    member state's value that statement has just assigned (GAMS assigns element by element), as CAPRI computes it."""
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
    for r in regions:                                   # RALL's order: the member state first
        uaar = DATA.get((r, "UAAR", "LEVL"), 0.0)
        if not uaar:
            continue
        for f in FNUT:
            fout = fout_of[f]
            factor = max(0.25, 0.50 + 0.16 * (perha.get((r, fout), 0.0) + 0.1) / (perha.get((MS, fout), 0.0) + 0.1)
                         + 0.34 * (npk_manure_per_ha.get((r, fout), 0.0) + 0.1) / (npk_manure_per_ha.get((MS, fout), 0.0) + 0.1))
            mean[(r, f)] = mean[(MS, f)] * _sum_levl_need(DATA, r, MCACT, f) * 0.001 / uaar * factor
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
