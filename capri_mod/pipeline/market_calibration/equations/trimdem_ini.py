r"""The a priori demand elasticities of one region from a hierarchical system of Allen elasticities of substitution
and the literature (arm/trimdem_ini.gms, included per region by arm/trim_elas.gms l. 602).

The region's data come as dictionaries keyed by CAPRI's labels:
  qx, price    p_qx(RMS, X0) and p_price(RMS, X0) of the products with a quantity and of INPE (trim_elas.gms l. 556-579)
  valueSum     p_valueSum(RMS), the income per head
  budgetShare  p_budgetShare(RMS, XX1) of the products and INPE
  litUpd       p_demElasLitUpd(RMS, elaType, X0G) {(elaType, good): value}
Every statement is a parallel assignment (GAMS's documentation, "Indexed Assignments"): its right-hand side and its
condition read the values from before it. The groups are run in CAPRI's order (G1: the nine groups, TOPL, FULL).
"""
from __future__ import annotations

from capri_mod.pipeline.market_calibration.equations.trimdem_decl import G0elem, G1elem, p_AllenElasSubs_STD

#: p_sourceWgtDelta("CH", Sources) (trimdem_ini.gms l. 309-310): Switzerland's shift of the sources' weights
P_SOURCE_WGT_DELTA = {("CH", "LIT"): -0.45, ("CH", "STD"): +0.45}
#: the literature's own price elasticities CAPRI sets for Switzerland with %dem_elas_ch% off (l. 289-291)
P_ELAHIERA_LIT_CH = {"CHES": -0.3264, "FRMI": -0.3414, "TWIN": -0.6510}


def _members(X_TO_GRP_: set, g: str) -> list:
    return [x for (x, gg) in sorted(X_TO_GRP_) if gg == g]


def _groups_of(X_TO_GRP_: set, x: str) -> list:
    """The G0 groups x belongs to (SUM(G0 $ X_TO_GRP(X0G,G0), ...))."""
    return [g for (xx, g) in X_TO_GRP_ if xx == x and g in G0elem]


def p_allenElasSubs_STD_group(aes: dict, G1: str, DO: list, X_TO_GRP_: set) -> dict:
    r"""The standard Allen elasticities of substitution for the group G1's products DO, after the groups' table.

    CAPRI's GAMS (trimdem_ini.gms l. 62-120):

         p_allenElasSubs("STD",X0G,Y0G) $ (NOT X_TO_GRP(X0G,"TOPL")) = 0. ;
         p_allenElasSubs("STD",X0G,Y0G) $ ((not sameas(X0G,Y0G)) AND DO(X0G) AND DO(Y0G)
                                           AND X_TO_GRP(X0G,"FISH") AND X_TO_GRP(Y0G,"FISH")) = .6;
         p_allenElasSubs("STD",X0G,Y0G) $ (... "MEAT" ...) = .6;
         p_allenElasSubs("STD","POUM",Y0G) $ ( (not sameas("POUM",Y0G))  AND DO(Y0G) AND X_TO_GRP(Y0G,"MEAT")) = .7;
         p_allenElasSubs("STD",Y0G,"POUM") $ p_allenElasSubs("STD","POUM",Y0G) = p_allenElasSubs("STD","POUM",Y0G);
         p_allenElasSubs("STD",X0G,Y0G) $ (... "MICE" ...) = .4;
         p_allenElasSubs("STD",X0G,Y0G) $ ( (not sameas(X0G,Y0G)) $ DO(X0G) $ DO(Y0G) $ X_TO_GRP(Y0G,"MICE")
                                           $ (sameas("COCM",X0G) or sameas("CASE",X0G))) = .6;
         p_allenElasSubs("STD",Y0G,X0G) $ (sameas("COCM",X0G) or sameas("CASE",X0G)) = p_allenElasSubs("STD",X0G,Y0G);
         p_allenElasSubs("STD","EGGS",Y0G) $ ( (not sameas("EGGS",Y0G))  AND DO(Y0G) AND X_TO_GRP(Y0G,"MICE")) = .2;
         p_allenElasSubs("STD",Y0G,"EGGS") $ p_allenElasSubs("STD","EGGS",Y0G) = p_allenElasSubs("STD","EGGS",Y0G);
         p_allenElasSubs("STD",X0G,Y0G) $ (... "FTOI" ...) = 2.;
         p_allenElasSubs("STD","BUTT",Y0G) $ ( (not sameas("BUTT",Y0G))  AND DO(Y0G) AND X_TO_GRP(Y0G,"FTOI"))  = .15;
         p_allenElasSubs("STD",Y0G,"BUTT") $ p_allenElasSubs("STD","BUTT",Y0G) = p_allenElasSubs("STD","BUTT",Y0G);
         p_allenElasSubs("STD",X0G,Y0G) $ (... "BEVE" ...) = .8;
         p_allenElasSubs("STD",X0G,Y0G) $ (... "SUGG" ...) = .15;
    *        ---- use symmetry for completion
         p_allenElasSubs("STD",Y0G,X0G) $ p_allenElasSubs("STD",X0G,Y0G) = p_allenElasSubs("STD",X0G,Y0G);
    *        --- default for Allen subsitution elasticities is 10:
         p_allenElasSubs("STD",X0G,Y0G) $ (    (not sameas(X0G,Y0G)) AND DO(X0G) AND DO(Y0G)
                                          AND (NOT p_allenElasSubs("STD",X0G,Y0G))
                                          AND (NOT (SAMEAS(G1,"TOPL")))) = .5;

    aes: {(x, y): value}, the values left by the previous group (the groups' rows are kept, the products' set to 0)."""
    a = {k: v for k, v in aes.items() if (k[0], "TOPL") in X_TO_GRP_ and v}
    do = list(DO)
    in_g = {g: {x for x in do if (x, g) in X_TO_GRP_} for g in ("FISH", "MEAT", "MICE", "FTOI", "BEVE", "SUGG")}

    def within(g, v):
        for x in in_g[g]:
            for y in in_g[g]:
                if x != y:
                    a[(x, y)] = v

    def set_(k, v):
        if v:
            a[k] = v
        else:
            a.pop(k, None)

    def row_then_col(x, v, g):
        for y in in_g[g]:
            if y != x:
                a[(x, y)] = v
        before = dict(a)
        for y in [yy for (xx, yy) in before if xx == x]:
            set_((y, x), before[(x, y)])

    within("FISH", .6)
    within("MEAT", .6)
    row_then_col("POUM", .7, "MEAT")
    within("MICE", .4)
    for x in ("COCM", "CASE"):
        if x in do:
            for y in in_g["MICE"]:
                if y != x:
                    a[(x, y)] = .6
    before = dict(a)                       # p_allenElasSubs("STD",Y0G,X0G) $ (COCM or CASE) = ...(X0G,Y0G), every Y0G
    for x in ("COCM", "CASE"):
        for (xx, y) in list(before):
            if xx == x:
                set_((y, x), before[(x, y)])
        for (y, xx) in list(before):
            if xx == x and (x, y) not in before:
                a.pop((y, x), None)
    row_then_col("EGGS", .2, "MICE")
    within("FTOI", 2.)
    row_then_col("BUTT", .15, "FTOI")
    within("BEVE", .8)
    within("SUGG", .15)
    before = dict(a)
    for (x, y), v in before.items():
        set_((y, x), v)
    if G1 != "TOPL":
        before = dict(a)
        for x in do:
            for y in do:
                if x != y and not before.get((x, y), 0.0):
                    a[(x, y)] = .5
    return a


def trimdem_ini(RMS: str, X0_, X_TO_GRP_: set, qx: dict, price: dict, valueSum: float, budgetShare: dict,
                litUpd: dict, XX_, XX1_) -> dict:
    r"""p_oriElas(RMS, XX0, XX1) of one region, {(x, j): value}: the weighted average of the literature's and the
    standard elasticities, made Marshallian.

    CAPRI's GAMS (trimdem_ini.gms l. 17-336), in the blocks below:

       p_budShare(X0) $ p_valueSum(RMS) = p_price(rms,X0)*p_qx(RMS,X0) /p_valueSum(RMS);
       LOOP(G1 ,
         p_groupExpe(G1) = 0.;
         p_budShare(G1)  = 0.;
         DO(X0G) = 0.0;
         DO(X0G) $ ( p_budShare(X0G) AND X_TO_GRP(X0G,G1)) = 1.0;
         if  ( not sameas(G1,"FULL") ,
             p_qx(RMS,G1)    = SUM (X0G $ X_TO_GRP(X0G,G1), p_qx(RMS,X0G) * p_price(RMS,X0G));
             p_price(RMS,G1) = 1.0;
             p_groupExpe(G1)   = SUM(X0G $ X_TO_GRP(X0G,G1), p_qx(RMS,X0G) * p_price(RMS,X0G) );
             p_expeSharesInGroup(X0G) $ (p_groupExpe(G1) AND X_TO_GRP(X0G,G1))
                         = p_qx(RMS,X0G) * p_price(rms,X0G) / p_groupExpe(G1);
             p_budShare(G1) = p_groupExpe(G1)/p_valueSum(RMS);
             [the Allen elasticities: p_allenElasSubs_STD_group]
             p_elaHiera(RMS,X0G,Y0G,"STD") $ (DO(X0G) AND DO(Y0G) ) = p_allenElasSubs("STD",X0G,Y0G)* p_expeSharesInGroup(Y0G);
             p_elaHiera(RMS,X0G,X0G,"STD") $ ( DO(X0G) ) = -SUM (Y0G , p_elaHiera(RMS,X0G,Y0G,"STD"));
             p_elaHiera(RMS,X0G,"INCE","LIT")
                  $ (   DO(X0G) $ p_demElasLitUpd(RMS,"EXPD",X0G)
                    $  ((SUM(G0 $ X_TO_GRP(X0G,G0),p_demElasLitUpd(RMS,"EXPD",G0)) $ (NOT SAMEAS(G1,"TOPL"))) or SAMEAS(G1,"TOPL"))
                    $  (NOT SAMEAS(G1,"RESG")))
               = p_demElasLitUpd(RMS,"EXPD",X0G)
                 /( SUM(G0 $ X_TO_GRP(X0G,G0),p_demElasLitUpd(RMS,"EXPD",G0)) $ (NOT SAMEAS(G1,"TOPL"))
                   +1.                                                        $ SAMEAS(G1,"TOPL")      );
             p_elaHiera(RMS,X0G,"INCE","LIT") $ ( DO(X0G) AND (NOT p_elaHiera(RMS,X0G,"INCE","LIT")) )
                  = (1- SUM(Y0G $ DO(Y0G), p_elaHiera(RMS,Y0G,"INCE","LIT")* p_expeSharesInGroup(Y0G)))/
                        SUM(Y0G $ (DO(Y0G) AND (NOT p_elaHiera(RMS,Y0G,"INCE","LIT"))) , p_expeSharesInGroup(Y0G));
             p_elaHiera(RMS,X0G,"INCE","LIT") $ DO(X0G)
                  = p_elaHiera(RMS,X0G,"INCE","LIT") /SUM(DO(Y0G), p_elaHiera(RMS,Y0G,"INCE","LIT")* p_expeSharesInGroup(Y0G));
             p_elaHiera(RMS,X0G,X0G,"LIT") $ (DO(X0G) AND (NOT SAMEAS(X0G,"RESG")) AND p_demElasLitUpd(RMS,"PRIC",X0G))
                 = MIN(-.01,p_demElasLitUpd(RMS,"PRIC",X0G)
                          - p_expeSharesInGroup(X0G) * p_elaHiera(RMS,X0G,"INCE","LIT") * (1 - .5 $ SAMEAS(G1,"TOPL"))
                           *( SUM(G0 $ X_TO_GRP(X0G,G0), p_demElasLitUpd(RMS,"PRIC",G0)
                                                         -.5* p_budShare(G0)* p_demElasLitUpd(RMS,"EXPD",G0)) $ (NOT SAMEAS(G1,"TOPL"))
                             -1.                                                                              $ SAMEAS(G1,"TOPL")      ));
             p_stdFactor $ SAMEAS(G1,"TOPL")
                = SUM(Y0G $ (DO(Y0G) AND (NOT SAMEAS(Y0G,"RESG"))), p_elaHiera(RMS,Y0G,Y0G,"LIT")*p_expeSharesInGroup(Y0G))
                / SUM(Y0G $ (DO(Y0G) AND (NOT SAMEAS(Y0G,"RESG"))), p_elaHiera(RMS,Y0G,Y0G,"STD")*p_expeSharesInGroup(Y0G));
             p_elaHiera(RMS,X0G,Y0G,"STD") $ (DO(X0G) AND DO(Y0G) AND SAMEAS(G1,"TOPL"))
                = p_elaHiera(RMS,X0G,Y0G,"STD") * p_stdFactor;
           else
             [the full system: _full_system]
           );
       );
       [Switzerland, the sources' weights, the conversion: below]
    """
    budShare = {x: price.get(x, 0.0) * qx.get(x, 0.0) / valueSum for x in X0_} if valueSum else {}
    budShare = {x: v for x, v in budShare.items() if v}
    q, p = dict(qx), dict(price)
    LIT, STD = {}, {}                                   # p_elaHiera(RMS, X0G, X1Gall, "LIT" | "STD")
    expShare, groupExpe = {}, {}
    aes = {k: v for k, v in p_AllenElasSubs_STD.items()}
    stdFactor = 0.0

    def nz(d, k, v):
        if v:
            d[k] = v
        else:
            d.pop(k, None)

    for G1 in G1elem:
        groupExpe[G1] = 0.0
        budShare.pop(G1, None)
        members = _members(X_TO_GRP_, G1)
        DO = [x for x in members if budShare.get(x, 0.0)]
        if G1 == "FULL":
            _full_system(DO, X_TO_GRP_, LIT, STD, expShare)
            continue
        ge = sum(q.get(x, 0.0) * p.get(x, 0.0) for x in members)
        nz(q, G1, ge)
        p[G1] = 1.0
        groupExpe[G1] = ge
        if ge:
            for x in members:
                nz(expShare, x, q.get(x, 0.0) * p.get(x, 0.0) / ge)
        nz(budShare, G1, ge / valueSum)
        aes = p_allenElasSubs_STD_group(aes, G1, DO, X_TO_GRP_)
        for x in DO:                                    # STD cross from the AES
            for y in DO:
                nz(STD, (x, y), aes.get((x, y), 0.0) * expShare.get(y, 0.0))
        before = dict(STD)                              # homogeneity: the own
        for x in DO:
            nz(STD, (x, x), -sum(v for (a, _b), v in before.items() if a == x))
        # elasticities wrt group expenditure, from the literature
        before = dict(LIT)
        if G1 != "RESG":
            for x in DO:
                up = litUpd.get(("EXPD", x), 0.0)
                if not up:
                    continue
                if G1 == "TOPL":
                    LIT[(x, "INCE")] = up / 1.0
                else:
                    s = sum(litUpd.get(("EXPD", g), 0.0) for g in _groups_of(X_TO_GRP_, x))
                    if s:
                        nz(LIT, (x, "INCE"), up / s)
        before = dict(LIT)                              # adding up for the missing ones
        missing = [x for x in DO if not before.get((x, "INCE"), 0.0)]
        if missing:
            num = 1.0 - sum(before.get((y, "INCE"), 0.0) * expShare.get(y, 0.0) for y in DO)
            den = sum(expShare.get(y, 0.0) for y in missing)
            for x in missing:
                nz(LIT, (x, "INCE"), num / den)
        before = dict(LIT)                              # scaling for the adding up
        if DO:
            den = sum(before.get((y, "INCE"), 0.0) * expShare.get(y, 0.0) for y in DO)
            for x in DO:
                nz(LIT, (x, "INCE"), before.get((x, "INCE"), 0.0) / den)
        before = dict(LIT)                              # own price: Marshallian (Frisch) to within group Hicksian
        for x in DO:
            if x == "RESG" or not litUpd.get(("PRIC", x), 0.0):
                continue
            if G1 == "TOPL":
                grp = -1.0
            else:
                grp = sum(litUpd.get(("PRIC", g), 0.0) - .5 * budShare.get(g, 0.0) * litUpd.get(("EXPD", g), 0.0)
                          for g in _groups_of(X_TO_GRP_, x))
            v = min(-.01, litUpd[("PRIC", x)] - expShare.get(x, 0.0) * before.get((x, "INCE"), 0.0)
                    * (1.0 - (.5 if G1 == "TOPL" else 0.0)) * grp)
            nz(LIT, (x, x), v)
        if G1 == "TOPL":
            dd = [y for y in DO if y != "RESG"]
            stdFactor = (sum(LIT.get((y, y), 0.0) * expShare.get(y, 0.0) for y in dd)
                         / sum(STD.get((y, y), 0.0) * expShare.get(y, 0.0) for y in dd))
            for x in DO:
                for y in DO:
                    nz(STD, (x, y), STD.get((x, y), 0.0) * stdFactor)
    return _ori_elas(RMS, X0_, XX_, XX1_, LIT, STD, budgetShare)


def _full_system(DO: list, X_TO_GRP_: set, LIT: dict, STD: dict, expShare: dict) -> None:
    r"""The last group, the full system: the integrated elasticities of the products (LIT and STD changed in place).

    CAPRI's GAMS (trimdem_ini.gms l. 225-279):

    *        --- Integrated own price Hicksians based on LIT
             p_elaHiera(RMS,X0,X0,"LIT") $ ( DO(X0) )
               =  p_elaHiera(RMS,X0,"INCE","LIT")
                  * SUM(G0 $ X_TO_GRP(X0,G0), p_elaHiera(RMS,G0,G0,"LIT")) * p_expeSharesInGroup(X0)
               + p_elaHiera(RMS,X0,X0,"LIT")
               + p_elaHiera(RMS,X0,X0,"STD") $ (NOT p_elaHiera(RMS,X0,X0,"LIT")) ;
             LOOP ( (G0,G01) ,
                p_elaHiera(RMS,X0,Y0,"STD") $ ( X_TO_GRP(X0,G0) AND X_TO_GRP(Y0,G01) AND DO(X0) AND DO(Y0) )
                 = p_elaHiera(RMS,X0,"INCE","LIT") * p_elaHiera(RMS,G0,G01,"STD") * p_expeSharesInGroup(Y0)
                 + p_elaHiera(RMS,X0,Y0,"STD") $ SAMEAS(G0,G01) ;
             );
             p_elaHiera(RMS,X0,"INCE","LIT") $ DO(X0)
               = p_elaHiera(RMS,X0,"INCE","LIT") * SUM (G0 $ X_TO_GRP(X0,G0), p_elaHiera(RMS,G0,"INCE","LIT"));
               p_elaHiera(RMS,X0,Y0,"STD") $ (( not sameas(X0,Y0)) AND DO(X0) AND DO(Y0) AND (p_elaHiera(RMS,X0,Y0,"STD") LT 0.))
                = 5.E-4;
    """
    def nz(d, k, v):
        if v:
            d[k] = v
        else:
            d.pop(k, None)

    before = dict(LIT)
    for x in DO:
        v = (before.get((x, "INCE"), 0.0) * sum(before.get((g, g), 0.0) for g in _groups_of(X_TO_GRP_, x))
             * expShare.get(x, 0.0) + before.get((x, x), 0.0) + (STD.get((x, x), 0.0) if not before.get((x, x), 0.0) else 0.0))
        nz(LIT, (x, x), v)
    grp = {x: _groups_of(X_TO_GRP_, x) for x in DO}
    for g0 in G0elem:
        for g01 in G0elem:
            before = dict(STD)
            for x in DO:
                if g0 not in grp[x]:
                    continue
                for y in DO:
                    if g01 not in grp[y]:
                        continue
                    v = (LIT.get((x, "INCE"), 0.0) * before.get((g0, g01), 0.0) * expShare.get(y, 0.0)
                         + (before.get((x, y), 0.0) if g0 == g01 else 0.0))
                    nz(STD, (x, y), v)
    before = dict(LIT)
    for x in DO:
        nz(LIT, (x, "INCE"), before.get((x, "INCE"), 0.0) * sum(before.get((g, "INCE"), 0.0) for g in grp[x]))
    before = dict(STD)
    for x in DO:
        for y in DO:
            if x != y and before.get((x, y), 0.0) < 0.0:
                STD[(x, y)] = 5.e-4


def _ori_elas(RMS: str, X0_, XX_, XX1_, LIT: dict, STD: dict, budgetShare: dict) -> dict:
    r"""The sources' average as p_oriElas, Marshallian (p_useHicksians 0).

    CAPRI's GAMS (trimdem_ini.gms l. 285-336, with %dem_elas_ch% off):

    p_elaHiera(RMS_CAL,"CHES","CHES","LIT") $ sameas(RMS_CAL,"CH") = -0.3264;
    p_elaHiera(RMS_CAL,"FRMI","FRMI","LIT") $ sameas(RMS_CAL,"CH") = -0.3414;
    p_elaHiera(RMS_CAL,"TWIN","TWIN","LIT") $ sameas(RMS_CAL,"CH") = -0.6510;
      p_sourceWeights(X0,X1,"LIT") $ p_elaHiera(RMS,X0,X1,"LIT") = 0.95;
      p_sourceWeights(X0,X1,"STD") $ p_elaHiera(RMS,X0,X1,"STD") = 1- p_sourceWeights(X0,X1,"LIT");
      p_sourceWgtDelta("CH","LIT") = -0.45;
      p_sourceWgtDelta("CH","STD") = +0.45;
      p_elaHiera(RMS,X0,X1,"ORI") $ SUM(Sources $ p_elaHiera(RMS,X0,X1,Sources), p_sourceWeights(X0,X1,Sources))
         = SUM(Sources $ p_elaHiera(RMS,X0,X1,Sources),(p_sourceWeights(X0,X1,Sources)+p_sourceWgtDelta(RMS,Sources))
                                                       *p_elaHiera(RMS,X0,X1,Sources))/
          SUM(Sources $ p_elaHiera(RMS,X0,X1,Sources), (p_sourceWeights(X0,X1,Sources)+p_sourceWgtDelta(RMS,Sources)));
      [p_useHicksians = 0: no elimination of the tiny ones]
      p_oriElas(RMS,XX0,XX1) = SUM((X0,X1) $ (SAMEAS(X0,XX0) AND SAMEAS(X1,XX1)), p_elaHiera(RMS,X0,X1,"ORI")) ;
      p_oriElas(RMS,"INPE","INCE") = (1. - SUM(XX, p_oriElas(RMS,XX,"INCE") * p_budgetShare(RMS,XX)))/p_budgetShare(RMS,"INPE") ;
      p_oriElas(RMS,XX0,XX1) $ (p_oriElas(RMS,XX0,"INCE") AND p_budgetShare(RMS,XX1) AND (NOT p_useHicksians))
          =  p_oriElas(RMS,XX0,XX1) - p_oriElas(RMS,XX0,"INCE")*p_budgetShare(RMS,XX1) ;
      p_oriElas(RMS,XX0,YY0) $ (NOT (p_budgetShare(RMS,XX0) AND p_budgetShare(RMS,YY0))) = 0. ;
    """
    if RMS == "CH":
        for x, v in P_ELAHIERA_LIT_CH.items():
            LIT[(x, x)] = v
    X1 = set(XX_) | {"INCE", "INPE"}
    ori = {}
    for x in X0_:
        for j in X1:
            num = den = 0.0
            for src, d in (("LIT", LIT), ("STD", STD)):
                v = d.get((x, j), 0.0)
                if not v:
                    continue
                w = 0.95 if src == "LIT" else 1.0 - (0.95 if LIT.get((x, j), 0.0) else 0.0)
                w += P_SOURCE_WGT_DELTA.get((RMS, src), 0.0)
                num += w * v
                den += w
            if den:
                ori[(x, j)] = num / den
    xx1 = set(XX1_)
    ori = {(x, j): v for (x, j), v in ori.items() if j in xx1 and v}
    ince_inpe = (1.0 - sum(ori.get((x, "INCE"), 0.0) * budgetShare.get(x, 0.0) for x in XX_)) / budgetShare["INPE"]
    if ince_inpe:
        ori[("INPE", "INCE")] = ince_inpe
    else:
        ori.pop(("INPE", "INCE"), None)
    before = dict(ori)
    for x in X0_:
        ix = before.get((x, "INCE"), 0.0)
        if not ix:
            continue
        for j in XX1_:
            if budgetShare.get(j, 0.0):
                v = before.get((x, j), 0.0) - ix * budgetShare[j]
                if v:
                    ori[(x, j)] = v
                else:
                    ori.pop((x, j), None)
    xx0 = set(X0_)
    for (x, j) in list(ori):
        if j in xx0 and not (budgetShare.get(x, 0.0) and budgetShare.get(j, 0.0)):
            del ori[(x, j)]
    return ori
