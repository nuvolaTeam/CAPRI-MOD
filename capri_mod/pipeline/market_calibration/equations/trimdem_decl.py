r"""CAPRI's sets and literature elasticities of the demand calibration (arm/trimdem_decl.gms), with the regression of
the literature elasticities on income (global/regres_demela_on_income.gms).

GAMS semantics followed throughout: an indexed assignment is parallel (GAMS's documentation, "Indexed Assignments":
the right-hand side and the condition read a copy of the symbols taken before the statement); an absent record is 0;
"gt eps" is "> 0". Labels are upper case (GAMS's labels are case-insensitive: CAPRI's "EU_West" is "EU_WEST").

The group sets, the map of the products to their groups (X_TO_GRP) and the standard Allen elasticities of substitution
between the groups (p_AllenElasSubs "STD") are CAPRI's code, kept here as CAPRI's code writes them.
"""
from __future__ import annotations

import math

#: SET G0elem "Demand groups without artificial groups TOPL & FULL" (trimdem_decl.gms l. 15-25)
G0elem = ("BRCE", "MEAT", "FRVP", "MICE", "FTOI", "BEVE", "SUGG", "FISH", "RESG")
#: SET G1elem "Demand groups with artificial groups TOPL & FULL" (l. 27-31), the order of CAPRI's LOOP(G1, ...)
G1elem = G0elem + ("TOPL", "FULL")
#: SET elaTypes "Types of demand elasticity information from the literature" (l. 177)
elaTypes = ("EXPD", "PRIC")

#: SET X_TO_GRP(X0G,X1Gall) "I belongs to food group G1" (l. 99-158), the products' part: product -> group
X_TO_GRP_ITEMS = {
    "WHEA": "BRCE", "BARL": "BRCE", "MAIZ": "BRCE", "RYEM": "BRCE", "OATS": "BRCE", "OCER": "BRCE", "RICE": "BRCE",
    "SOYA": "BRCE", "SUNF": "BRCE", "RAPE": "BRCE",
    "SUGA": "SUGG", "TEXT": "SUGG", "FPRI": "SUGG", "FENI": "SUGG", "SOYC": "SUGG", "SUNC": "SUGG", "RAPC": "SUGG",
    "TOBA": "BEVE", "TWIN": "BEVE", "COFF": "BEVE", "TEAS": "BEVE", "COCO": "BEVE",
    "POTA": "FRVP", "PULS": "FRVP", "APPL": "FRVP", "CITR": "FRVP", "TAGR": "FRVP", "OFRU": "FRVP", "TOMA": "FRVP",
    "TABO": "FRVP", "OVEG": "FRVP",
    "BEEF": "MEAT", "PORK": "MEAT", "SGMT": "MEAT", "POUM": "MEAT",
    "OLIO": "FTOI", "PLMO": "FTOI", "SOYO": "FTOI", "SUNO": "FTOI", "RAPO": "FTOI", "OTHO": "FTOI", "BUTT": "FTOI",
    "EGGS": "MICE", "MILK": "MICE", "FRMI": "MICE", "CHES": "MICE", "CREM": "MICE", "SMIP": "MICE", "WHEP": "MICE",
    "CASE": "MICE", "WMIO": "MICE", "COCM": "MICE",
    "FFIS": "FISH", "SFIS": "FISH", "OAQU": "FISH",
    "INPE": "RESG",
}

#: TABLE p_AllenElasSubs "STD" (l. 270-281): the standard Allen elasticities of substitution between the groups, upper
#: triangle as written (CAPRI completes the lower one by symmetry in trimdem_ini.gms)
p_AllenElasSubs_STD = {
    ("BRCE", "MEAT"): 2., ("BRCE", "FRVP"): 4., ("BRCE", "MICE"): 2., ("BRCE", "FTOI"): 2., ("BRCE", "BEVE"): 2.,
    ("BRCE", "SUGG"): 1., ("BRCE", "FISH"): 2., ("BRCE", "RESG"): .1,
    ("MEAT", "FRVP"): 6., ("MEAT", "MICE"): 8., ("MEAT", "FTOI"): 6., ("MEAT", "BEVE"): 6., ("MEAT", "SUGG"): 1.,
    ("MEAT", "FISH"): 8., ("MEAT", "RESG"): .2,
    ("FRVP", "MICE"): 6., ("FRVP", "FTOI"): 2., ("FRVP", "BEVE"): 6., ("FRVP", "SUGG"): 1., ("FRVP", "FISH"): 6.,
    ("FRVP", "RESG"): .2,
    ("MICE", "FTOI"): 6., ("MICE", "BEVE"): 6., ("MICE", "SUGG"): 1., ("MICE", "FISH"): 8., ("MICE", "RESG"): .2,
    ("FTOI", "BEVE"): 2., ("FTOI", "SUGG"): 1., ("FTOI", "FISH"): 6., ("FTOI", "RESG"): .1,
    ("BEVE", "SUGG"): 1., ("BEVE", "FISH"): 6., ("BEVE", "RESG"): .2,
    ("SUGG", "FISH"): 1., ("SUGG", "RESG"): .1,
    ("FISH", "RESG"): .2,
}


def X0(XX_def) -> tuple:
    """SET X0(X0G) "Demand side products without income and groups" / SET.XX_def, INPE / (l. 64-68)."""
    return tuple(XX_def) + ("INPE",)


def X_TO_GRP(XX_def) -> set:
    """SET X_TO_GRP(X0G,X1Gall) (l. 99-158): {(member, group)}: each product in its group, INPE in RESG, every group
    in TOPL ((SET.G0).TOPL) and every product and INPE in FULL ((SET.X0).FULL)."""
    out = {(x, g) for x, g in X_TO_GRP_ITEMS.items()}
    out |= {(g, "TOPL") for g in G0elem}
    out |= {(x, "FULL") for x in X0(XX_def)}
    return out


def p_logIncPerCap(DATA_INCE_PerCap_BAS: dict, RMS) -> dict:
    r"""The log of the income per head at the base year, {region: value}.

    CAPRI's GAMS (trimdem_decl.gms l. 224):

      p_logIncPerCap(RMS,"CUR")  $ (DATA(RMS,"INCE","PerCap","BAS") gt eps) = log(DATA(RMS,"INCE","PerCap","BAS")) ;
    """
    return {r: math.log(DATA_INCE_PerCap_BAS[r]) for r in RMS if DATA_INCE_PerCap_BAS.get(r, 0.0) > 0.0}


def regres_demela_on_income(p_demEla: dict, elaReg, elaGoods, p_logIncPerCap_: dict) -> dict:
    r"""The regression of the literature's elasticities on the log of the income per head, per type and good:
    {"p_nObs" | "p_R2" | "p_slope" | "p_const": {(elaType, good): value}} (the statistics CAPRI keeps).

    CAPRI's GAMS (global/regres_demela_on_income.gms l. 39-93, called with p_demElaLit RMS X1G):

      p_nObs(elaTypes,%elaGoods%)  = SUM(%elaReg% $ (ABS(%p_demEla%(%elaReg%,elaTypes,%elaGoods%) ) gt eps), 1.);
      p_sumX(...)  = SUM(%elaReg% $ (...), p_logIncPerCap(%elaReg%,"CUR"));
      p_sumY(...)  = SUM(%elaReg% $ (...), %p_demEla%(%elaReg%,elaTypes,%elaGoods%));
      p_sumXX(...) = SUM(%elaReg% $ (...), p_logIncPerCap(%elaReg%,"CUR")*p_logIncPerCap(%elaReg%,"CUR"));
      p_sumYY(...) = SUM(%elaReg% $ (...), %p_demEla%(...)*%p_demEla%(...));
      p_sumXY(...) = SUM(%elaReg% $ (...), %p_demEla%(...)*p_logIncPerCap(%elaReg%,"CUR"));
      p_varY(...)  = (p_nObs*p_sumYY - SQR(p_sumY)) $ ((p_nObs gt 2) and (p_sumYY gt 1.E-9));
      p_varX(...)  = (p_nObs*p_sumXX - SQR(p_sumX)) $ ((p_nObs gt 2) and (p_sumYY gt 1.E-9));
    * --- uncorrected R squared
      p_R2(...)    = SQR( (p_nObs*p_sumXY - p_sumX*p_sumY) /SQRT(p_varX*p_varY)) $ ( (p_varX*p_varY) gt eps);
    * --- adjusted R squared
      p_R2(...)    = MAX(0,(1 - (1-p_R2) * (p_nObs-1)/(p_nObs-1-1))) $  ( (p_nObs-1-1) > 0);
      p_X1(...)    = (p_sumXY  - p_sumX*p_sumY / p_nObs) $ p_nObs;
      p_X2(...)    = (p_sumXX  - p_sumX*p_sumX / p_nObs) $ p_nObs;
    * --- linear parameters
      p_slope(...) = (p_X1/p_X2) $ (p_X2 $ p_nObs);
      p_const(...) $ p_nObs = (p_sumY - p_slope * p_sumX) / p_nObs;
    """
    out = {"p_nObs": {}, "p_R2": {}, "p_slope": {}, "p_const": {}}
    for t in elaTypes:
        for g in elaGoods:
            obs = [r for r in elaReg if abs(p_demEla.get((r, t, g), 0.0)) > 0.0]
            n = float(len(obs))
            if not n:
                continue
            xs = [p_logIncPerCap_.get(r, 0.0) for r in obs]
            ys = [p_demEla[(r, t, g)] for r in obs]
            sx, sy = sum(xs), sum(ys)
            sxx = sum(x * x for x in xs)
            syy = sum(y * y for y in ys)
            sxy = sum(x * y for x, y in zip(xs, ys))
            ok = n > 2 and syy > 1e-9
            vy = (n * syy - sy * sy) if ok else 0.0
            vx = (n * sxx - sx * sx) if ok else 0.0
            r2 = ((n * sxy - sx * sy) / math.sqrt(vx * vy)) ** 2 if vx * vy > 0.0 else 0.0
            r2 = max(0.0, 1.0 - (1.0 - r2) * (n - 1.0) / (n - 2.0)) if n - 2.0 > 0 else 0.0
            x1 = sxy - sx * sy / n
            x2 = sxx - sx * sx / n
            slope = x1 / x2 if x2 else 0.0
            out["p_nObs"][(t, g)] = n
            if r2:
                out["p_R2"][(t, g)] = r2
            if slope:
                out["p_slope"][(t, g)] = slope
            const = (sy - slope * sx) / n
            if const:
                out["p_const"][(t, g)] = const
    return out


def p_demElaLit_trimdem_decl(p_demElaLit: dict, RMS, RMSSUP, MAP_RR, X0_, DATA_BAS: dict, p_slope: dict,
                             p_R2: dict) -> tuple[dict, dict]:
    r"""The literature's elasticities as the demand calibration takes them, and the base year's income per head of
    EU_WEST where CAPRI derives it: (p_demElaLit {(region, elaType, good): value}, DATA_BAS with it).
    DATA_BAS: {(region, "INCE" | "INHA", "LEVL" | "PERCAP"): value} at "BAS"; MAP_RR: {(aggregate, member)}.

    CAPRI's GAMS (trimdem_decl.gms l. 229-257):

    * --- Assume an low income and price elasticity for sugar ...
      p_demElaLit(RMS,"EXPD","SUGG") = .5* p_demElaLit(RMS,"EXPD","BRCE") ;
      p_demElaLit(RMS,"PRIC","SUGG") = .5* p_demElaLit(RMS,"PRIC","BRCE") ;
    * ---  ... and similarity of WHEP and WMIO in demand
      p_demElaLit(RMS,"EXPD","WHEP") = p_demElaLit(RMS,"EXPD","WMIO") ;
      p_demElaLit(RMS,"PRIC","WHEP") = p_demElaLit(RMS,"PRIC","WMIO") ;
    *  --- In case of gaps for disaggregate items try to estimate them from income:
      p_demElaLit("EU_West","EXPD",X0) $ SUM(MAP_RR("EU_West",RMS) $ p_demElaLit(RMS,"EXPD",X0),1)
         = SUM(MAP_RR("EU_West",RMSSUP), p_demElaLit(RMSSUP,"EXPD",X0))
         / SUM(MAP_RR("EU_West",RMSSUP) $ p_demElaLit(RMSSUP,"EXPD",X0),1);
      DATA("EU_West","INCE","PerCap","BAS") $ ( (NOT DATA("EU_West","INCE","PerCap","BAS"))
                                    $ SUM(MAP_RR("EU_West",RMSSUP) $ DATA(RMSSUP,"INCE","LEVL","BAS"), DATA(RMSSUP,"INHA","LEVL","BAS")))
         = SUM(MAP_RR("EU_West",RMSSUP) $ DATA(RMSSUP,"INHA","LEVL","BAS"), DATA(RMSSUP,"INCE","LEVL","BAS"))
         / SUM(MAP_RR("EU_West",RMSSUP) $ DATA(RMSSUP,"INCE","LEVL","BAS"), DATA(RMSSUP,"INHA","LEVL","BAS"));
      p_demElaLit(RMS,"EXPD",X0) $ ( (NOT p_demElaLit(RMS,"EXPD",X0)) $ sum(Y0, p_demElaLit(RMS,"EXPD",Y0)) $ p_demElaLit("EU_West","EXPD",X0)
                                   $ DATA(RMS,"INCE","PerCap","BAS") $ DATA("EU_West","INCE","PerCap","BAS"))
         =   p_demElaLit("EU_West","EXPD",X0)
          +  p_slope("EXPD",X0) * (log(DATA(RMS,"INCE","PerCap","BAS")) - log(DATA("EU_West","INCE","PerCap","BAS")))
          $ (p_R2("EXPD",X0) GT 0.2);
    * --- Very low income elasticities for direct sales of raw milk, and milk at dairy (X0Gf any HCOM.MILK)
      p_demElaLit(RMS,"EXPD","COMI") = .05;
      p_demElaLit(RMS,"EXPD","SGMI") = .05;
      p_demElaLit(RMS,"EXPD","MILK") = .05;
    """
    e = {k: v for k, v in p_demElaLit.items() if v}
    D = dict(DATA_BAS)
    EUW = "EU_WEST"

    def put(k, v):
        if v:
            e[k] = v
        else:
            e.pop(k, None)

    for r in RMS:
        for t in elaTypes:
            put((r, t, "SUGG"), .5 * e.get((r, t, "BRCE"), 0.0))
        for t in elaTypes:
            put((r, t, "WHEP"), e.get((r, t, "WMIO"), 0.0))
    members = [m for (a, m) in MAP_RR if a == EUW]
    rms, rmssup = set(RMS), set(RMSSUP)
    for x in X0_:
        if sum(1 for m in members if m in rms and e.get((m, "EXPD", x), 0.0)):
            num = sum(e.get((m, "EXPD", x), 0.0) for m in members if m in rmssup)
            den = sum(1 for m in members if m in rmssup and e.get((m, "EXPD", x), 0.0))
            put((EUW, "EXPD", x), num / den)
    if not D.get((EUW, "INCE", "PERCAP"), 0.0):
        den = sum(D.get((m, "INHA", "LEVL"), 0.0) for m in members if m in rmssup and D.get((m, "INCE", "LEVL"), 0.0))
        if den:
            num = sum(D.get((m, "INCE", "LEVL"), 0.0) for m in members if m in rmssup and D.get((m, "INHA", "LEVL"), 0.0))
            D[(EUW, "INCE", "PERCAP")] = num / den
    pc_euw = D.get((EUW, "INCE", "PERCAP"), 0.0)
    before = dict(e)                                     # the parallel assignment's copy
    for r in RMS:
        has_any = sum(before.get((r, "EXPD", y), 0.0) for y in X0_)
        pc = D.get((r, "INCE", "PERCAP"), 0.0)
        for x in X0_:
            if (not before.get((r, "EXPD", x), 0.0)) and has_any and before.get((EUW, "EXPD", x), 0.0) and pc and pc_euw:
                v = before[(EUW, "EXPD", x)]
                if p_R2.get(("EXPD", x), 0.0) > 0.2:
                    v += p_slope.get(("EXPD", x), 0.0) * (math.log(pc) - math.log(pc_euw))
                put((r, "EXPD", x), v)
    for r in RMS:
        for g in ("COMI", "SGMI", "MILK"):
            e[(r, "EXPD", g)] = .05
    return e, D
