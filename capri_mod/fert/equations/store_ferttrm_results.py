r"""The store of the fertiliser estimation's results (fert/store_ferttrm_results.gms, star 3.0): the posteriors and
the bounds of the estimated parameters at a target year ("BAS" after CAPREG's base-year estimation, fert/ferttrm_bas.gms
l. 257; the simulation year after CAPMOD's baseline estimation), which CAPRI writes to results/fert/priFertDist_<CC>...
and the baseline reads as its priors.

The levels L {variable name: {key: level}} are the estimation's after its aggregation to the member state and NUTS 1
(ferttrm_cor_tj.aggregate_solution_to_RAGG); the bounds are the state's variables' (st.var(name).lo / .up). Labels:
CAPRI's statements' ("CRES", "EXCR", "postMode", ...). Each record is {(region, stat, ..., targetYear): value}, a 0 not
stored (GAMS).
"""
from __future__ import annotations


def _put(out: dict, name: str, key, value) -> None:
    if value:
        out.setdefault(name, {})[key] = value


def store_ferttrm_results(st, L: dict, RUNR, targetYear: str, p_priFertDist_priMode: dict,
                          p_useInnerFertDistModel: float, endoManAvFact: bool = True,
                          ManureTradeNEW: bool = True) -> dict:
    r"""The parameters CAPRI stores after an estimation, {parameter: {key: value}}, for the regions RUNR.

    CAPRI's GAMS (fert/store_ferttrm_results.gms l. 30-151):

        p_priNutAvailFact(runr,"postMode","CRES",FOUT,%targetYear%) = v_nutAvailFactCres.L(runr,FOUT);
        p_priNutAvailFact(runr,"postMode","EXCR",FOUT,%targetYear%) = v_nutAvailFactExcr.L(runr,FOUT);
        p_priNutAvailFact(runr,"postMin","CRES",FOUT,%targetYear%) = v_nutAvailFactCres.LO(runr,FOUT);
        p_priNutAvailFact(runr,"postMax","CRES",FOUT,%targetYear%) = v_nutAvailFactCres.UP(runr,FOUT);
        p_priNutAvailFact(runr,"postMin","EXCR",FOUT,%targetYear%) = v_nutAvailFactExcr.LO(runr,FOUT);
        p_priNutAvailFact(runr,"postMax","EXCR",FOUT,%targetYear%) = v_nutAvailFactExcr.UP(runr,FOUT);

        p_cropNutNeedMultFact(runr,FNUT,A,%targetYear%) = v_cropNutNeedMultFact.L(runr,FNUT,A);
        p_priCropNutNeedMultFact(runr,"sDev",fnut,%targetYear%) = P_cropNutNeedMultFactSTDE(RUNR,FNUT);
        p_priCropNutNeedMultFact(runr,"priMode",fnut,%targetYear%) = P_cropNutNeedMultFactMean(RUNR,FNUT);
        p_priCropNutNeedMultFact(runr,"postMode",fnut,%targetYear%) = v_cropNutNeedMultFact.L(runr,FNUT,"T");
        p_priCropNutNeedMultFact(runr,"postMin",fnut,%targetYear%) = v_cropNutNeedMultFact.LO(runr,FNUT,"T");
        p_priCropNutNeedMultFact(runr,"postMax",fnut,%targetYear%) = v_cropNutNeedMultFact.UP(runr,FNUT,"T");
        p_priCropNutNeedMultFact(runr,"accuracy",fnut,%targetYear%)
           $ p_priCropNutNeedMultFact(runr,"sDev",fnut,%targetYear%)
           = p_priCropNutNeedMultFact(runr,"priMode",fnut,%targetYear%)
           / p_priCropNutNeedMultFact(runr,"sDev",fnut,%targetYear%);

        p_cropNutNeedAddFact(runr,FNUT,%targetYear%)    = v_cropNutNeedAddFact.L(runr,FNUT);
        p_priCropNutNeedAddFact(runr,"sDev",fnut,%targetYear%) = P_cropNutNeedAddFactSTDE(RUNR,FNUT);
        p_priCropNutNeedAddFact(runr,"priMode",fnut,%targetYear%) = P_cropNutNeedAddFactMean(RUNR,FNUT);
        p_priCropNutNeedAddFact(runr,"postMode",fnut,%targetYear%) = v_cropNutNeedAddFact.L(runr,FNUT);
        p_priCropNutNeedAddFact(runr,"postMin",fnut,%targetYear%) = v_cropNutNeedAddFact.LO(runr,FNUT);
        p_priCropNutNeedAddFact(runr,"postMax",fnut,%targetYear%) = v_cropNutNeedAddFact.UP(runr,FNUT);
        p_priCropNutNeedAddFact(runr,"accuracy",fnut,%targetYear%)
           $ p_priCropNutNeedAddFact(runr,"sDev",fnut,%targetYear%)
           = p_priCropNutNeedAddFact(runr,"priMode",fnut,%targetYear%)
           / p_priCropNutNeedAddFact(runr,"sDev",fnut,%targetYear%);

        p_priManNShare(runr,"priMode",NGRP,%targetYear%) = p_expMeanMannShare(RUNR,NGRP);
        p_priManNShare(runr,"sDev",NGRP,%targetYear%) = p_expStdeMannShare(NGRP);
        p_priManNShare(runr,"postMode",NGRP,%targetYear%) = v_manureShare.l(RUNR,NGRP,"T");
        p_priManNShare(runr,"postMin",NGRP,%targetYear%) = v_manureShare.lo(RUNR,NGRP,"T");
        p_priManNShare(runr,"postMax",NGRP,%targetYear%) = v_manureShare.up(RUNR,NGRP,"T");
        p_priManNShare(runr,"accuracy",NGRP,%targetYear%)
           $ p_priManNShare(runr,"sDev",NGRP,%targetYear%)
           = p_priManNShare(runr,"priMode",NGRP,%targetYear%)
           / p_priManNShare(runr,"sDev",NGRP,%targetYear%);

        p_priMinRate(runr,"postMode",ngrp,fnut,%targetYear%) $ p_priMinRate(runr,"priMode",ngrp,fnut,"Y")
           = v_ifaFertDataCorrFactReg.l(runr,ngrp,FNUT)*p_priMinRate(runr,"priMode",ngrp,fnut,"Y");
        p_priMinRate(runr,"postMin",ngrp,fnut,%targetYear%) $ p_priMinRate(runr,"priMode",ngrp,fnut,"Y")
           = v_ifaFertDataCorrFactReg.lo(runr,ngrp,FNUT)*p_priMinRate(runr,"priMode",ngrp,fnut,"Y");
        p_priMinRate(runr,"postMax",ngrp,fnut,%targetYear%) $ p_priMinRate(runr,"priMode",ngrp,fnut,"Y")
           = v_ifaFertDataCorrFactReg.up(runr,ngrp,FNUT)*p_priMinRate(runr,"priMode",ngrp,fnut,"Y");

        p_ManureNPKintraTrade(runr,runr1,%targetYear%)  = v_ManureNPKintraTrade.L(runr,runr1);

        p_priFertDist(runr,"priMin",distpos,fnut,ngrp,%targetYear%) $ p_priFertDist(runr,"priMode",distpos,fnut,ngrp,%targetYear%)
           = p_priFertDist(runr,"priMin",distpos,fnut,ngrp,"y");
        p_priFertDist(runr,"priMax",distpos,fnut,ngrp,%targetYear%) $ p_priFertDist(runr,"priMode",distpos,fnut,ngrp,%targetYear%)
           = p_priFertDist(runr,"priMax",distpos,fnut,ngrp,"y");
        p_priFertDist(runr,"postMode",distpos,fnut,ngrp,%targetYear%) $ p_priFertDist(runr,"priMode",distpos,fnut,ngrp,%targetYear%)
           = v_fertDist.l(runr,ngrp,fnut,distpos);
        p_priFertDist(runr,"postMin",distpos,fnut,ngrp,%targetYear%) $ p_priFertDist(runr,"priMode",distpos,fnut,ngrp,%targetYear%)
           = v_fertDist.lo(runr,ngrp,fnut,distpos);
        p_priFertDist(runr,"postMax",distpos,fnut,ngrp,%targetYear%) $ p_priFertDist(runr,"priMode",distpos,fnut,ngrp,%targetYear%)
           = v_fertDist.up(runr,ngrp,fnut,distpos);
        p_priFertDist(runr,"postModePerHa",distpos,fnut,ngrp,%targetYear%)
             $ sum(mcact $ cact_to_ngrp(mcact,ngrp), data(runr,mcact,"levl","y"))
             = p_priFertDist(runr,"postMode",distpos,fnut,ngrp,%targetYear%)
             / sum(mcact $ cact_to_ngrp(mcact,ngrp), data(runr,mcact,"levl","y"));

        p_storedFertModuleSettings("manureTradeNew")     = 0;
        p_storedFertModuleSettings("innerFertDistModel") = p_useInnerFertDistModel;
        p_storedFertModuleSettings("endoManAvFact") = 0
        $ifi %endoManAvFact%==on +1
        ;

        $iftheni.mtNew %ManureTradeNEW% == on
           p_ManureNPKintraTrade(runr,runr1,%targetYear%)  = v_ManureNPKintraTrade.L(runr,runr1);
           p_priorMTrade(runr,"postMode",FOUT,%targetYear%)= v_manureExports.L(runr,FOUT) - v_manureImports.L(runr,FOUT);
           p_manureExports(runr,FOUT,%targetYear%)         = v_manureExports.L(runr,FOUT);
           p_manureImports(runr,FOUT,%targetYear%)         = v_manureImports.L(runr,FOUT);
           p_storedFertModuleSettings("manureTradeNew")     = 1;
        $endif.mtNew

        p_priFertDist(rall,fertDistStats,distPos,fnut,ngrp,"y") = 0;
        p_priNutAvailFact(runr,fertDistStats,distpos,FOUT,"y") = 0;

    (the comments of the GAMS left out). p_priFertDist_priMode: the target year's prior modes {(region, distpos,
    fnut, ngrp): mode} (ferttrm_bas.gms's means, capri_mod/pipeline/capreg/equations/ferttrm_bas.py); the "y" records
    are the state's (st.p_priFertDist). The last two statements empty the state's "y" records for the next year:
    the caller's (CAPRI's state is global). Departures from CAPRI: none."""
    y = targetYear
    out: dict = {}
    lev = lambda name, key: L.get(name, {}).get(key, 0.0)  # noqa: E731
    lo = lambda name, key: st.var(name).lo(key)  # noqa: E731
    up = lambda name, key: st.var(name).up(key)  # noqa: E731
    for r in RUNR:
        for o in st.FOUT:
            for pos, var in (("CRES", "v_nutAvailFactCres"), ("EXCR", "v_nutAvailFactExcr")):
                _put(out, "p_priNutAvailFact", (r, "postMode", pos, o, y), lev(var, (r, o)))
                _put(out, "p_priNutAvailFact", (r, "postMin", pos, o, y), lo(var, (r, o)))
                _put(out, "p_priNutAvailFact", (r, "postMax", pos, o, y), up(var, (r, o)))
        for f in st.FNUT:
            for t in st.A:
                _put(out, "p_CropNutNeedMultFact", (r, f, t, y), lev("v_cropNutNeedMultFact", (r, f, t)))
            for name, var, key, mean, stde in (
                    ("p_priCropNutNeedMultFact", "v_cropNutNeedMultFact", (r, f, "T"), st.p_cropNutNeedMultFactMean,
                     st.p_cropNutNeedMultFactSTDE),
                    ("p_priCropNutNeedAddFact", "v_cropNutNeedAddFact", (r, f), st.p_cropNutNeedAddFactMean,
                     st.p_cropNutNeedAddFactSTDE)):
                sdev, mode = stde.get((r, f), 0.0), mean.get((r, f), 0.0)
                _put(out, name, (r, "sdev", f, y), sdev)
                _put(out, name, (r, "priMode", f, y), mode)
                _put(out, name, (r, "postMode", f, y), lev(var, key))
                _put(out, name, (r, "postMin", f, y), lo(var, key))
                _put(out, name, (r, "postMax", f, y), up(var, key))
                if sdev:
                    _put(out, name, (r, "accuracy", f, y), mode / sdev)
            _put(out, "p_CropNutNeedAddFact", (r, f, y), lev("v_cropNutNeedAddFact", (r, f)))
        for g in st.NGRP:
            mode, sdev = st.p_expMeanMannShare.get((r, g), 0.0), st.p_expStdeMannShare.get(g, 0.0)
            _put(out, "p_priManNShare", (r, "priMode", g, y), mode)
            _put(out, "p_priManNShare", (r, "sdev", g, y), sdev)
            _put(out, "p_priManNShare", (r, "postMode", g, y), lev("v_manureShare", (r, g, "T")))
            _put(out, "p_priManNShare", (r, "postMin", g, y), lo("v_manureShare", (r, g, "T")))
            _put(out, "p_priManNShare", (r, "postMax", g, y), up("v_manureShare", (r, g, "T")))
            if sdev:
                _put(out, "p_priManNShare", (r, "accuracy", g, y), mode / sdev)
            for f in st.FNUT:
                prior = st.p_priMinRate.get((r, "priMode", g, f, "Y"), 0.0)
                if prior:
                    key = (r, g, f)
                    _put(out, "p_priMinRate", (r, "postMode", g, f, y), lev("v_ifaFertDataCorrFactReg", key) * prior)
                    _put(out, "p_priMinRate", (r, "postMin", g, f, y), lo("v_ifaFertDataCorrFactReg", key) * prior)
                    _put(out, "p_priMinRate", (r, "postMax", g, f, y), up("v_ifaFertDataCorrFactReg", key) * prior)
                for d in st.DISTPOS:
                    if not p_priFertDist_priMode.get((r, d, f, g), 0.0):
                        continue
                    for stat in ("priMin", "priMax"):
                        _put(out, "p_priFertDist", (r, stat, d, f, g, y),
                             st.p_priFertDist.get((r, stat, d, f, g, "Y"), 0.0))
                    key = (r, g, f, d)
                    mode_post = lev("v_fertDist", key)
                    _put(out, "p_priFertDist", (r, "postMode", d, f, g, y), mode_post)
                    _put(out, "p_priFertDist", (r, "postMin", d, f, g, y), lo("v_fertDist", key))
                    _put(out, "p_priFertDist", (r, "postMax", d, f, g, y), up("v_fertDist", key))
                    area = sum(st.DATA.get((r, c, "LEVL"), 0.0) for c in st.CACT_TO_NGRP.get(g, ()))
                    if area:
                        _put(out, "p_priFertDist", (r, "postModePerHa", d, f, g, y), mode_post / area)
        for r1 in RUNR:
            _put(out, "p_ManureNPKintraTrade", (r, r1, y), lev("v_ManureNPKintraTrade", (r, r1)))
        if ManureTradeNEW:
            for o in st.FOUT:
                ex, im = lev("v_manureExports", (r, o)), lev("v_manureImports", (r, o))
                _put(out, "p_priorMTrade", (r, "postMode", o, y), ex - im)
                _put(out, "p_manureExports", (r, o, y), ex)
                _put(out, "p_manureImports", (r, o, y), im)
    out["p_storedFertModuleSettings"] = {"manureTradeNew": 1.0 if ManureTradeNEW else 0.0,
                                         "innerFertDistModel": p_useInnerFertDistModel,
                                         "endoManAvFact": 1.0 if endoManAvFact else 0.0}
    return out
