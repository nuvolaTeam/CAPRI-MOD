r"""The calibration of the human consumption's Generalised Leontief demand system, per region at the calibration
point (arm/trim_elas.gms l. 540-843, "trim human consumption elasticities"; CAPRI loops over BASCAL other than "BAS",
so over "CAL" only).

For one region: the calibration point (demand_point), the literature's elasticities updated to the point's income
(p_DemelasLitUpd), the a priori elasticities (trimdem_ini.trimdem_ini, then p_oriElas_trim_elas), the start values and
bounds of m_trimDem (m_trimDem_start_and_bounds), the solve (trim_elas_collect_solution.solve_loop_m_trimDem) and the
stored parameters (store_demand). Every statement is a parallel assignment (GAMS's documentation, "Indexed
Assignments"); labels upper case.
"""
from __future__ import annotations

import math

from capri_mod.feed.equations.fedtrm_mod_pw import GamsVar, free_var


def demand_point(RMS: str, DATA: dict, XX_, XXBiof) -> dict:
    r"""The region's calibration point: {"qx", "price": {product or "INPE": value}, "valueSum": income per head,
    "budgetShare": {product or "INPE": share}}. DATA: {(region, col, row): value} at the point ("CAL"), with col
    "HCON", "CPRI", "INCE", "INHA" (CAPRI's DATA(RMS, "HCon", XX, BASCAL) ...).

    CAPRI's GAMS (trim_elas.gms l. 556-579):

        p_qx(RMS,XX)       =  (DATA(RMS,"HCon",XX,BASCAL)/DATA(RMS,"INHA","Levl",BASCAL)) * 1000.;
        p_qx(RMS,XX)  $ (p_qx(RMS,XX) le 1.E-10) = 0;
        p_price(RMS,XX)    =  (DATA(RMS,"Cpri",XX,BASCAL)/1000.) $ p_qx(RMS,XX);
        p_price(RMS,"MILK")            = 0;
        p_price(RMS,XXBiof)            = 0;
        p_qx(RMS,XX) $ (NOT p_price(RMS,XX)) = 0;
        p_valueSum(RMS)         = DATA(RMS,"Ince","Levl",BASCAL)/DATA(RMS,"INHA","Levl",BASCAL);
        P_budgetShare(RMS,XX)  = p_qx(RMS,XX)*p_price(RMS,XX)/p_valueSum(RMS);
        P_budgetShare(RMS,"Inpe")  = 1. - SUM(XX, P_budgetShare(RMS,XX));
        p_price(RMS,"Inpe")    = DATA(RMS,"Cpri","Inpe",BASCAL)/1000.;
        p_qx(RMS,"Inpe")       = (P_budgetShare(RMS,"Inpe") * p_valueSum(RMS))/p_price(RMS,"Inpe");
    """
    inha = DATA[(RMS, "INHA", "LEVL")]
    qx, price = {}, {}
    for x in XX_:
        q = DATA.get((RMS, "HCON", x), 0.0) / inha * 1000.
        if q <= 1e-10:
            continue
        p = DATA.get((RMS, "CPRI", x), 0.0) / 1000.
        if x == "MILK" or x in XXBiof or not p:
            continue
        qx[x], price[x] = q, p
    valueSum = DATA[(RMS, "INCE", "LEVL")] / inha
    share = {x: qx[x] * price[x] / valueSum for x in qx}
    share["INPE"] = 1. - sum(share.values())
    price["INPE"] = DATA[(RMS, "CPRI", "INPE")] / 1000.
    qx["INPE"] = share["INPE"] * valueSum / price["INPE"]
    return {"qx": qx, "price": price, "valueSum": valueSum, "budgetShare": share}


def p_DemelasLitUpd(RMS: str, p_demElaLit: dict, X0G, valueSum: float, valueSum_BAS: float, p_slope: dict,
                    p_R2: dict, p_nObs: dict) -> dict:
    r"""The literature's elasticities shifted to the point's income per head, {(elaType, good): value}.

    CAPRI's GAMS (trim_elas.gms l. 586-600):

           p_DemelasLitUpd(RMS,"EXPD",X0G) $ p_demElaLit(RMS,"EXPD",X0G)
              = MIN(p_demElaLit(RMS,"EXPD",X0G)*2.0,MAX(p_demElaLit(RMS,"EXPD",X0G)*0.1,p_demElaLit(RMS,"EXPD",X0G)
                 + p_slope("EXPD",X0G)
                           *log( p_valueSum(RMS) / [DATA(RMS,"Ince","Levl","BAS")/DATA(RMS,"INHA","Levl","BAS")] )
                 $ ((p_R2("EXPD",X0G) GT 0.2) $ (p_slope("EXPD",X0G) LT 0)  $ (p_nobs("EXPD",X0G) GT 20) )            ));
           p_DemelasLitUpd(RMS,"PRIC",X0G) $ p_demElaLit(RMS,"PRIC",X0G)
              = MAX(p_demElaLit(RMS,"PRIC",X0G)*2.0,MIN(p_demElaLit(RMS,"PRIC",X0G)*0.1,p_demElaLit(RMS,"PRIC",X0G)
                 + p_slope("PRIC",X0G)
                           *log( p_valueSum(RMS) / [DATA(RMS,"Ince","Levl","BAS")/DATA(RMS,"INHA","Levl","BAS")] )
                 $ ((p_R2("PRIC",X0G) GT 0.2) $ (p_slope("PRIC",X0G) NE 0)  $ (p_nobs("PRIC",X0G) GT 20) )          ));
    """
    out = {}
    lg = math.log(valueSum / valueSum_BAS)
    for g in X0G:
        e = p_demElaLit.get((RMS, "EXPD", g), 0.0)
        if e:
            s = p_slope.get(("EXPD", g), 0.0)
            add = s * lg if (p_R2.get(("EXPD", g), 0.0) > 0.2 and s < 0 and p_nObs.get(("EXPD", g), 0.0) > 20) else 0.0
            out[("EXPD", g)] = min(e * 2.0, max(e * 0.1, e + add))
        e = p_demElaLit.get((RMS, "PRIC", g), 0.0)
        if e:
            s = p_slope.get(("PRIC", g), 0.0)
            add = s * lg if (p_R2.get(("PRIC", g), 0.0) > 0.2 and s != 0 and p_nObs.get(("PRIC", g), 0.0) > 20) else 0.0
            out[("PRIC", g)] = max(e * 2.0, min(e * 0.1, e + add))
    return {k: v for k, v in out.items() if v}


def p_oriElas_trim_elas(ori: dict, qx: dict, price: dict, budgetShare: dict, XX_, XX1_, XXGRP_XX, XCERE, XMEAT) -> dict:
    r"""The a priori elasticities completed and corrected, {(x, j): value} (after trimdem_ini).

    CAPRI's GAMS (trim_elas.gms l. 615-683):

    *     --- estimate missing elasticies from bugdet weighted avg in the same group
            p_oriElas(RMS,XX,YY1) $ ((NOT p_oriElas(RMS,XX,YY1)) and (SAMEAS(XX,YY1) or SAMEAS(YY1,"Ince"))
                                   and SUM(XXGRP_XX(XXGRP,YY) $ XXGRP_XX(XXGRP,XX), p_oriElas(RMS,YY,YY1)*P_budgetShare(RMS,YY)))
               =    SUM(XXGRP_XX(XXGRP,YY) $ XXGRP_XX(XXGRP,XX), p_oriElas(RMS,YY,YY1) * P_budgetShare(RMS,YY))
                  / SUM(XXGRP_XX(XXGRP,YY) $ (XXGRP_XX(XXGRP,XX) and p_oriElas(RMS,YY,YY1)), P_budgetShare(RMS,YY));
    *     --- estimate own price elasticiy from average relation to expenditure elasticity where this is known
            p_maxOwnElas(RMS) = SMAX(XX1 $ (p_oriElas(RMS,XX1,XX1) AND p_qx(RMS,XX1)), ABS(p_oriElas(RMS,XX1,XX1)));
            p_oriElas(RMS,XX1,XX1) $ ((NOT p_oriElas(RMS,XX1,XX1)) and p_oriElas(RMS,XX1,"INCE") and p_qx(RMS,XX1)
                                 and (SUM(YY1 $ (p_oriElas(RMS,YY1,YY1) and p_oriElas(RMS,YY1,"INCE")),1)))
               = -  MIN(p_maxOwnElas(RMS),
                        SUM(YY1 $ (p_oriElas(RMS,YY1,YY1) and p_oriElas(RMS,YY1,"INCE")), ABS(p_oriElas(RMS,YY1,YY1)/p_oriElas(RMS,YY1,"INCE")))
                       /SUM(YY1 $ (p_oriElas(RMS,YY1,YY1) and p_oriElas(RMS,YY1,"INCE")), 1)
                       *ABS(p_oriElas(RMS,XX1,"INCE")));
    *     --- Marshall own price elasticities should be -0.05 or smaller (not Giffen goods)
            p_oriElas(RMS,XX1,XX1)    $ p_oriElas(RMS,XX1,XX1) = MIN(p_oriElas(RMS,XX1,XX1),-0.05)   $ p_qx(RMS,XX1);
    *     --- Income elasiticities are assumed to be positive and stronger then -0.1 %
            p_oriElas(RMS,XX1,"Ince") $ p_oriElas(RMS,XX1,"Ince") = MAX(-0.1,p_oriElas(RMS,XX1,"Ince")) $ p_qx(RMS,XX1);
    *     --- cross-price elasticities for meats should be bigger then the 50% of own price elasticities divided by the # of meats
            p_oriElas(RMS,XMEAT,XMEAT1) $ (NOT SAMEAS(XMEAT,XMEAT1))
                 =     MAX(p_oriElas(RMS,XMEAT, XMEAT1),-0.5 * (p_oriElas(RMS,XMEAT,XMEAT))/CARD(XMEAT)) * 0.5
                    +  MAX(p_oriElas(RMS,XMEAT,XMEAT1), -0.5 * (p_oriElas(RMS,XMEAT1,XMEAT1))/CARD(XMEAT)) * 0.5;
    *     --- cross-price elasticities for cereals should be bigger then 50% of own price elasticities divided by the # of cereals
            p_oriElas(RMS,XCERE,XCERE1) $ (NOT SAMEAS(XCERE,XCERE1))
                 =     MAX(p_oriElas(RMS,XCERE,XCERE1),-0.5 * (p_oriElas(RMS,XCERE,XCERE))/CARD(XCERE)) * 0.5
                    +  MAX(p_oriElas(RMS,XCERE,XCERE1), -0.5 * (p_oriElas(RMS,XCERE1,XCERE1))/CARD(XCERE)) * 0.5;
    *     --- the income elasticity for the non-agr. product is re-calculated from the adding up condition for income elasticities
            p_oriElas(RMS,"Inpe","Ince") =
               (1. - SUM(XX $ P_budgetShare(RMS,XX), p_oriElas(RMS,XX,"Ince") * P_budgetShare(RMS,XX))) / P_budgetShare(RMS,"Inpe");
    *     --- the price reaction of the non-agr. product are re-calculated from the symmetry condition
            p_oriElas(RMS,"Inpe",XX1) $ p_qx(RMS,XX1)
               = (p_oriElas(RMS,XX1,"Inpe") + p_oriElas(RMS,XX1,"Ince") * P_budgetShare(RMS,"Inpe")) * p_qx(RMS,XX1) / p_price(RMS,"Inpe")
                   * p_price(RMS,XX1) / p_qx(RMS,"Inpe")
                    - p_oriElas(RMS,"Inpe","Ince") * P_budgetShare(RMS,XX1);
    *     --- own price reaction of the non-agr. product are re-calculated from homogeneity condition
            p_oriElas(RMS,"Inpe","Inpe") = -SUM(YY1 $ (NOT SAMEAS("Inpe",YY1)), p_oriElas(RMS,"Inpe",YY1));
    """
    o = {k: v for k, v in ori.items() if v}

    def put(k, v):
        if v:
            o[k] = v
        else:
            o.pop(k, None)

    groups_of = {}
    for g, x in XXGRP_XX:
        groups_of.setdefault(x, []).append(g)
    members = {}
    for g, x in XXGRP_XX:
        members.setdefault(g, []).append(x)
    before = dict(o)
    for x in XX_:
        for j in (x, "INCE"):
            if before.get((x, j), 0.0):
                continue
            pairs = [(g, y) for g in groups_of.get(x, []) for y in members[g]]
            num = sum(before.get((y, j), 0.0) * budgetShare.get(y, 0.0) for g, y in pairs)
            if not num:
                continue
            den = sum(budgetShare.get(y, 0.0) for g, y in pairs if before.get((y, j), 0.0))
            put((x, j), num / den)
    before = dict(o)
    own = [abs(before[(x, x)]) for x in XX1_ if before.get((x, x), 0.0) and qx.get(x, 0.0)]
    maxOwn = max(own) if own else 0.0
    known = [y for y in XX1_ if before.get((y, y), 0.0) and before.get((y, "INCE"), 0.0)]
    if known:
        ratio = sum(abs(before[(y, y)] / before[(y, "INCE")]) for y in known) / len(known)
        for x in XX1_:
            if not before.get((x, x), 0.0) and before.get((x, "INCE"), 0.0) and qx.get(x, 0.0):
                put((x, x), -min(maxOwn, ratio * abs(before[(x, "INCE")])))
    before = dict(o)
    for x in XX1_:
        if before.get((x, x), 0.0):
            put((x, x), min(before[(x, x)], -0.05) if qx.get(x, 0.0) else 0.0)
    before = dict(o)
    for x in XX1_:
        if before.get((x, "INCE"), 0.0):
            put((x, "INCE"), max(-0.1, before[(x, "INCE")]) if qx.get(x, 0.0) else 0.0)
    for S in (XMEAT, XCERE):
        before = dict(o)
        n = float(len(S))
        for a in S:
            for b in S:
                if a == b:
                    continue
                v = before.get((a, b), 0.0)
                put((a, b), max(v, -0.5 * before.get((a, a), 0.0) / n) * 0.5 + max(v, -0.5 * before.get((b, b), 0.0) / n) * 0.5)
    put(("INPE", "INCE"), (1. - sum(o.get((x, "INCE"), 0.0) * budgetShare[x] for x in XX_ if budgetShare.get(x, 0.0)))
        / budgetShare["INPE"])
    before = dict(o)
    for j in XX1_:
        if not qx.get(j, 0.0):
            continue
        v = ((before.get((j, "INPE"), 0.0) + before.get((j, "INCE"), 0.0) * budgetShare["INPE"]) * qx[j] / price["INPE"]
             * price[j] / qx["INPE"] - before.get(("INPE", "INCE"), 0.0) * budgetShare.get(j, 0.0))
        put(("INPE", j), v)
    before = dict(o)
    put(("INPE", "INPE"), -sum(v for (a, b), v in before.items() if a == "INPE" and b != "INPE"))
    return o



def calories_income_bounds(valueSum: float, inflationFactor: float, BASCAL: str = "CAL") -> tuple[float, float]:
    r"""The bounds of the total calories' income elasticity.

    CAPRI's GAMS (trim_elas.gms l. 780-783):

            v_ela.lo(RMS,"Calories","INCE")
               = MIN(0.10,1.5-sqrt(p_valueSum(RMS)/20000 * (1 $ SAMEAS(BASCAL,"BAS") +  (1/P_inflationFactor(RMS)) $ SAMEAS(BASCAL,"CAL"))));
            v_ela.up(RMS,"Calories","INCE") = MAX(0.50,v_ela.lo(RMS,"Calories","INCE")*5);
    """
    f = 1.0 if BASCAL == "BAS" else 1.0 / inflationFactor
    lo = min(0.10, 1.5 - math.sqrt(valueSum / 20000 * f))
    return lo, max(0.50, lo * 5)


def m_trimDem_start_and_bounds(pt: dict, ori: dict, XX1_, XCERE, p_calContent: dict, inflationFactor: float) -> dict:
    r"""The variables of m_trimDem with their start values and bounds (CAPRI's .L, .LO, .UP), as GamsVar per name:
    v_ela {(x, j)}, v_GLDemF, v_GLDemG {()}, V_B {(x, y)}, v_GLparD {(x,)}, v_GLDemGi {(x,)}, v_GLDemGij {(x, y)}.
    pt: demand_point's result; ori: the a priori elasticities; the products of the region are those with a quantity.

    CAPRI's GAMS (trim_elas.gms l. 690-783):

            v_ela.l(RMS,XX1,YY1) = p_oriElas(RMS,XX1,YY1);
            v_ela.fx(RMS,XX1,YY1) $ ( (NOT p_qx(RMS,XX1)) or ((NOT p_qx(RMS,YY1))) and (NOT SAMEAS(YY1,"ince")) ) = 0;
            v_GLDemG.LO(RMS) = 1.E-6;
            v_GLDemG.FX(RMS) = 10000;
            v_GLDemF.LO(RMS) = 0.1 * p_valueSum(RMS);
            v_GLDemF.UP(RMS) = p_valueSum(RMS) * 0.99;
            V_B.LO(RMS,XX1,YY1) $ (NOT SAMEAS(XX1,YY1)) = 0;
            V_B.L (RMS,XX1,YY1) = +0.5;
            V_B.L (RMS,XX1,XX1) = -1.;
            v_GLparD.FX(RMS,XX1) $ (NOT p_qx(RMS,XX1)) = 0;
            v_GLparD.LO(RMS,XX1) $ p_qx(RMS,XX1) = -(p_qx(RMS,XX1)+0.1) * 10.;
            v_GLparD.L(RMS,XX1)  $ p_qx(RMS,XX1) =  (p_qx(RMS,XX1)+0.1) * 0.90;
            v_GLparD.UP(RMS,XX1) $ p_qx(RMS,XX1) = +(p_qx(RMS,XX1)+0.1) * 10.;
            v_GLparD.UP(RMS,XCERE) $ p_qx(RMS,XCERE) = +(p_qx(RMS,XCERE)+0.1) * 0.8;
            [no start from an earlier calibration: the file %fileNameToRead% is not read (see the module's notes)]
            v_GLparD.FX(RMS,XX1)  $ ( (NOT p_qx(RMS,XX1)) ) = 0;
            V_B.FX(RMS,XX1,YY1) $ ( (NOT p_qx(RMS,XX1)) OR (NOT p_qx(RMS,YY1)) ) = 0;
            v_GLDemF.L(RMS) = SUM( XX1, v_GLparD.L(RMS,XX1) * p_price(RMS,XX1));
            v_GLDemG.L(RMS) = SUM( (XX1,YY1)  $ (p_qx(RMS,XX1) and p_qx(RMS,YY1)),
                                (V_B.l(RMS,XX1,YY1) $ ( XX1.pos LE YY1.pos ) + V_B.l(RMS,YY1,XX1) $ ( XX1.pos GT YY1.pos ))
                                * SQRT(p_price(RMS,XX1)*p_price(RMS,YY1)) );
            v_GLDemGi.l(RMS,XX1) $ p_qx(RMS,XX1) = SUM( YY1 $ p_qx(RMS,YY1), (V_B.l ...) * SQRT(p_price(RMS,YY1)/p_price(RMS,XX1)));
            v_GLDemGij.L(RMS,XX1,YY1) $ (p_qx(RMS,XX1) AND p_qx(RMS,YY1))
                    =   ((V_B.l ...) * 0.5/SQRT( p_price(RMS,YY1) * p_price(RMS,XX1))) $ (NOT SAMEAS(XX1,YY1))
                    +  ( - 0.5 * SUM(ZZ1 $ (p_qx(RMS,ZZ1) and (NOT SAMEAS(ZZ1,XX1))), (V_B.l ...) * SQRT( p_price(RMS,ZZ1)))
                         * p_price(RMS,XX1)**(-1.5)) $ SAMEAS(XX1,YY1);
            v_ela.l(RMS,XX1,YY1) $ (p_qx(RMS,XX1) and p_qx(RMS,YY1) and v_GLDemG.L(RMS))
                 =  ( (v_GLDemGij.L/v_GLDemG.L - v_GLDemGi.l(XX1)*v_GLDemGi.l(YY1) / SQR(v_GLDemG.L)) * (p_valueSum-v_GLDemF.L)
                      -v_GLDemGi.l(XX1)/v_GLDemG.L * v_GLparD.L(YY1)) * p_price(YY1)/p_qx(XX1);
            v_ela.l(RMS,XX1,"Ince") $ (p_qx(RMS,XX1) and v_GLDemG.L(RMS)) = v_GLDemGi.l(RMS,XX1) / v_GLDemG.L(RMS) * p_valueSum(RMS)/p_qx(RMS,XX1);
            v_ela.l(RMS,"Calories",YY1) = SUM(XX1 $ p_qx(RMS,XX1), p_calContent(XX1)*p_qx(RMS,XX1)*v_ela.l(RMS,XX1,YY1))
                                         /SUM(XX1 $ p_qx(RMS,XX1), p_calContent(XX1)*p_qx(RMS,XX1));
            v_ela.lo(RMS,XX1,YY1) = -10;
            v_ela.up(RMS,XX1,YY1) = +10;
            v_ela.lo(RMS,XX1,"Ince") $ p_qx(RMS,XX1) = -0.1;
            v_ela.lo(RMS,XX1,"Ince") $ (p_oriElas(RMS,XX1,"INCE") GT 0) = 0.1 * min(1.5,p_oriElas(RMS,XX1,"INCE"));
            v_ela.up(RMS,XX1,"Ince")     $ p_qx(RMS,XX1)    =  MIN((abs(p_oriElas(RMS,XX1,"INCE"))+0.50)*1.5,1.25);
            v_ela.up(RMS,xcere,"Ince")   $ p_qx(RMS,xcere)  =  MIN((abs(p_oriElas(RMS,xcere,"INCE"))+0.50)*1.50,0.80);
            v_ela.up(RMS,"WHEP","Ince")  $ p_qx(RMS,"WHEP") =  MIN((abs(p_oriElas(RMS,"WHEP","INCE"))+0.50)*1.50,0.50);
            v_ela.up(RMS,"CASE","Ince")  $ p_qx(RMS,"CASE") =  MAX((abs(p_oriElas(RMS,"CASE","INCE"))+0.50)*1.50,0.50);
            v_ela.lo(RMS,XX1,"Ince") $ p_qx(RMS,XX1) = MIN(v_ela.lo(RMS,XX1,"Ince"),v_ela.up(RMS,XX1,"Ince")*0.1);
            v_ela.up(RMS,XX1,XX1) = -0.15;
            [v_ela.lo/.up(RMS,"Calories","INCE"): calories_income_bounds]

    The bounds -10 and +10 overwrite the .FX of the elasticities of the products without a quantity (GAMS sets the
    bounds, the level stays 0): those variables appear in no row of the region's model but the calorie elasticities',
    whose variables appear nowhere else, so they are left out with those rows (see trim_elas_decl.m_trimDem). The
    product order of V_B (XX1.pos) is XX1_'s, CAPRI's UEL order.
    """
    qx, price, Y = pt["qx"], pt["price"], pt["valueSum"]
    pos = {x: i for i, x in enumerate(XX1_)}
    Q = sorted(qx, key=pos.__getitem__)
    v_ela, F, G, B, D = GamsVar(lo0=-10., up0=10.), free_var(), free_var(), free_var(), free_var()
    Gi, Gij = free_var(), free_var()
    for x in Q:
        for j in Q + ["INCE"]:
            v_ela.L[(x, j)] = ori.get((x, j), 0.0)
    G.fx((), 10000.)
    F.LO[()], F.UP[()] = 0.1 * Y, Y * 0.99
    for x in Q:
        for y in Q:
            if pos[x] <= pos[y]:
                if x != y:
                    B.LO[(x, y)] = 0.0
                B.L[(x, y)] = -1. if x == y else 0.5
        D.LO[(x,)], D.L[(x,)], D.UP[(x,)] = -(qx[x] + 0.1) * 10., (qx[x] + 0.1) * 0.90, (qx[x] + 0.1) * 10.
        if x in XCERE:
            D.UP[(x,)] = (qx[x] + 0.1) * 0.8
    F.L[()] = sum(D.L[(x,)] * price[x] for x in Q)

    def b(x, y):
        return B.L[(x, y) if pos[x] <= pos[y] else (y, x)]

    G_l = sum(b(x, y) * math.sqrt(price[x] * price[y]) for x in Q for y in Q)
    for x in Q:
        Gi.L[(x,)] = sum(b(x, y) * math.sqrt(price[y] / price[x]) for y in Q)
    gij = {}
    for x in Q:
        for y in Q:
            if x != y:
                gij[(x, y)] = Gij.L[(x, y)] = b(x, y) * 0.5 / math.sqrt(price[y] * price[x])
            else:
                gij[(x, x)] = -0.5 * sum(b(x, z) * math.sqrt(price[z]) for z in Q if z != x) * price[x] ** (-1.5)
    if G_l:
        for x in Q:
            for y in Q:
                v_ela.L[(x, y)] = ((gij[(x, y)] / G_l - Gi.L[(x,)] * Gi.L[(y,)] / G_l ** 2) * (Y - F.L[()])
                                   - Gi.L[(x,)] / G_l * D.L[(y,)]) * price[y] / qx[x]
            v_ela.L[(x, "INCE")] = Gi.L[(x,)] / G_l * Y / qx[x]
    cal = sum(p_calContent.get(x, 0.0) * qx[x] for x in Q)
    v_ela.L[("CALORIES", "INCE")] = (sum(p_calContent.get(x, 0.0) * qx[x] * v_ela.L[(x, "INCE")] for x in Q) / cal
                                     if cal else 0.0)
    for x in Q:
        lo = -0.1
        if ori.get((x, "INCE"), 0.0) > 0:
            lo = 0.1 * min(1.5, ori[(x, "INCE")])
        a = abs(ori.get((x, "INCE"), 0.0))
        up = min((a + 0.50) * 1.5, 1.25)
        if x in XCERE:
            up = min((a + 0.50) * 1.50, 0.80)
        if x == "WHEP":
            up = min((a + 0.50) * 1.50, 0.50)
        if x == "CASE":
            up = max((a + 0.50) * 1.50, 0.50)
        v_ela.LO[(x, "INCE")], v_ela.UP[(x, "INCE")] = min(lo, up * 0.1), up
        v_ela.UP[(x, x)] = -0.15
    lo, up = calories_income_bounds(Y, inflationFactor)
    v_ela.LO[("CALORIES", "INCE")], v_ela.UP[("CALORIES", "INCE")] = lo, up
    return {"Q": Q, "pos": pos, "v_ela": v_ela, "v_GLDemF": F, "v_GLDemG": G, "V_B": B, "v_GLparD": D,
            "v_GLDemGi": Gi, "v_GLDemGij": Gij}


def store_demand(Q, pos, v: dict) -> dict:
    r"""The stored parameters of the region at "CAL": {"p_pdGL": {(x,)}, "p_pbGL": {(x, y)}, "p_elasDem": {(x, j)}}.

    CAPRI's GAMS (trim_elas.gms l. 824-829):

           p_pdGL(RMS_CAL,XX1,BASCAL)       = v_GLparD.L(RMS_CAL,XX1) $ p_qx(RMS_CAL,XX1);
           p_pbGL(RMS_CAL,XX1,YY1,BASCAL)   = V_B.l(RMS_CAL,XX1,YY1) $ ( (XX1.pos LE YY1.pos ) and p_qx(RMS_CAL,XX1) and p_qx(RMS_CAL,YY1));
           p_elasDem(RMS_CAL,XX1,YY1,BASCAL)    =  v_ela.l(RMS_CAL,XX1,YY1)    $ (p_qx(RMS_CAL,XX1) and p_qx(RMS_CAL,YY1));
           p_elasDem(RMS_CAL,XX1,"INCE",BASCAL) =  v_ela.l(RMS_CAL,XX1,"INCE") $  p_qx(RMS_CAL,XX1);
    """
    out = {"p_pdGL": {}, "p_pbGL": {}, "p_elasDem": {}}
    for x in Q:
        out["p_pdGL"][(x,)] = v["v_GLparD"].l((x,))
        for y in Q:
            if pos[x] <= pos[y]:
                out["p_pbGL"][(x, y)] = v["V_B"].l((x, y))
            out["p_elasDem"][(x, y)] = v["v_ela"].l((x, y))
        out["p_elasDem"][(x, "INCE")] = v["v_ela"].l((x, "INCE"))
    return {k: {kk: vv for kk, vv in d.items() if vv} for k, d in out.items()}
