r"""CAPRI's cost of the mitigation options (supply/supply_model.gms l. 4984-5116): GHG_Mit_Cost_, by the base each
option's cost is charged on.

CAPRI's GAMS statement of each equation is in the docstring of the function that writes it (the project lead's
decision of 19 November 2026); this docstring keeps the block's overview, notation and departures.

The options' upper bounds are CAPRI's TotMitFertMin_ and TotMitFertMan_ (supply_model.gms l. 4150-4160; each option's
maximum share; the model has one target per option, so the sum over N2OSYN and N2OSYN2 is the share) and, for the catch
crops, the bound CAPRI sets on every option's share, v_Miti.up = MaxShare (supply/set_miti_bounds.gms l. 30-34; star
3.0 has no row for it: the July 2026 release adds Tot_soilCov_); written as the variables' bounds, they have no
function:

   TotMitFertMin_(RUNR,gainsTechFert) $ sum(R_RAGG(RUNR,MSACT) $ mitiTech_map(MSACT,"cropMiti",gainsTechFert,"N2OSYN"),1)..
      Sum(R_RAGG(RUNR,MSACT) $ mitiTech_map(MSACT,"cropMiti",gainsTechFert,"N2OSYN"),
         v_Miti(RUNR,"cropMiti", gainsTechFert,"N2OSYN") + v_Miti(RUNR,"cropMiti", gainsTechFert,"N2OSYN2"))
    =L=  p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"N2OSYN","MaxShare");

   TotMitFertMan_(RUNR,gainsTechFert) $ sum(R_RAGG(RUNR,MSACT) $ mitiTech_map(MSACT,"cropMiti",gainsTechFert,"N2OSYN"),1)..
      Sum(R_RAGG(RUNR,MSACT) $ mitiTech_map(MSACT,"cropMiti",gainsTechFert,"N2OMAN"),
         v_Miti(RUNR,"cropMiti", gainsTechFert,"N2OMAN") + v_Miti(RUNR,"cropMiti", gainsTechFert,"N2OMAN2"))
    =L=  p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"N2OMAN","MaxShare");

   (supply/set_miti_bounds.gms l. 30-34)
        v_Miti.up(%REGIONS%,PACT,allMitiTech,mitiTarget)
         $ sum( (R_RAGG(%REGIONS%,NUTS0),mitiTech_map(NUTS0,PACT,allMitiTech,mitiTarget))  $ (not sameas(allMitiTech,"NOC")),1)
         = sum( (R_RAGG(%REGIONS%,NUTS0),mitiTech_map(NUTS0,PACT,allMitiTech,mitiTarget)),
                    p_ghgMiti(%REGIONS%,PACT,allMitiTech,mitiTarget,"MaxShare")
                  + p_ghgMiti(NUTS0,PACT,allMitiTech,mitiTarget,"MaxShare") $ (NOT p_ghgMiti(%REGIONS%,PACT,allMitiTech,mitiTarget,"MaxShare")));

Written so far: the manure options' part (K183): the fertiliser options aimed at applied manure (mitiTarget in
targFertMan: the nitrification inhibitor on manure, NITR_INH with target N2OMAN); and the mineral fertiliser options'
base (targFertSyn: the purchases, K175), on which the regional NLP's fertilisation block charges their cost; the
tillage options' base (the tillage area, GHG_Mit_Cost_till) and the urea substitution's (the purchases,
GHG_Mit_Cost_ureaSubst; 21 November 2026); the buffer strips' and the landscape features' rows (buffer_, the
landscape-feature limits LscpFeatWood_, LscpFeatGrsy_, LscpFeatAll_, LscpFeatArea_; 28 November 2026).

"""
from __future__ import annotations


def GHG_Mit_Cost_targFertMan(v_ManureNPK_tail, v_Miti, costPar_lin, costPar_sqr, NMAN, EmiCalMan=0.0):
    """The manure options' part of GHG_Mit_Cost_(r) (l. 4984-5116, the targFertMan base l. 5070-5075), kEUR (the
    regional objective's unit).

    CAPRI's GAMS, GHG_Mit_Cost_ (the standard version, l. 4984-5116; the parts per share and the targFertMan base,
    l. 5070-5075; the other bases left out here):

            GHG_Mit_Cost_(RUNR).. v_GHG_Mit_Cost(RUNR)  =E=

             sum{(R_RAGG(RUNR,MSACT),mitiTech_map(MSACT,PACT,allMitiTech,mitiTarget)),

        *         - first part is the observed accounting cost per activity level

                  [ (   p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"costParLin")
                      + p_ghgMiti(MSACT,PACT,allMitiTech,mitiTarget,"costParLin")
                      $ (NOT p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"costParLin"))) * v_Miti(RUNR,PACT,allMitiTech,mitiTarget)

        *         ... except for the option GENET_REP which is expressed relative to the young cow price, see envind\breeding.gms

                  * (1                                                                              $ (NOT SAMEAS(allMitiTech,"Genet_rep"))
                    +(%data%(MSACT,"UVAG","YCOW",%timedim%) $ (not p_useUvagScen) + (p_uvagScen(MSACT,"YCOW") $ p_useUvagScen) )
                                                                                                    $      SAMEAS(allMitiTech,"Genet_rep") )

        *         - second part is the observed component quadratic in mitigation shares  (mitigation option AD_anCh)

                  + .5 * (  p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"costParSqr")
                         +  p_ghgMiti(MSACT,PACT,allMitiTech,mitiTarget,"costParSqr")
                         $ (NOT p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"costParSqr"))) * sqr(v_Miti(RUNR,PACT,allMitiTech,mitiTarget))

        *         - third part is the observed accounting revenues per activity level (mitigation option AD_anCh)

                  - (   p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"revenue")
                     + p_ghgMiti(MSACT,PACT,allMitiTech,mitiTarget,"revenue")
                     $ (NOT p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"revenue"))) * v_Miti(RUNR,PACT,allMitiTech,mitiTarget)

        *         - fourth part is the unobserved component linear in mitigation shares

                  + (   p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"pmpParLin")
                      + p_ghgMiti(MSACT,PACT,allMitiTech,mitiTarget,"pmpParLin")
                      $ (NOT p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"pmpParLin"))) * v_Miti(RUNR,PACT,allMitiTech,mitiTarget)

        *         - sixth part is the unobserved component quadratic in mitigation shares

                  + .5 * (  p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"pmpParSqr")
                         +  p_ghgMiti(MSACT,PACT,allMitiTech,mitiTarget,"pmpParSqr")
                         $ (NOT p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"pmpParSqr"))) * sqr(v_Miti(RUNR,PACT,allMitiTech,mitiTarget))

        *         - seventh part is a deduction of subsidies linear in mitigation shares

                  - (   p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"subsidy")
                      + p_ghgMiti(MSACT,PACT,allMitiTech,mitiTarget,"subsidy")
                      $ (NOT p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"subsidy"))) * v_Miti(RUNR,PACT,allMitiTech,mitiTarget)

                    ]
            ...
                    + (v_ManureNPK(RUNR,"NITF") * (1 + v_incEmiAppl(RUNR)) * (1 + sum(gainsTechFert,
                                                    ((p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"othImpact","NMAN")+p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"othImpact","EmiCalMan"))
                                                    + (p_ghgMiti(MSACT,"cropMiti",gainsTechFert,"othImpact","NMAN")+p_ghgMiti(MSACT,"cropMiti",gainsTechFert,"othImpact","EmiCalMan"))
                                                    $ (not (p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"othImpact","NMAN")+p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"othImpact","EmiCalMan"))))
                                                    * v_Miti(RUNR,"cropmiti",gainsTechFert,"N2OMAN"))))
                                                    $ (sameas(PACT,"cropMiti") and sum(gainsTechFert $ sameas(allMitiTech,gainsTechFert),1) and sum(targFertMan $ sameas(mitiTarget,targFertMan),1))
            ...

    Other sources: l. 976-1036 (InclEmiAppl_), l. 927-947 and 954-970 (ManureNPK_, manExportOrAppl_); EmiCalMan: envind/ghgMiti.gms
    l. 942-959.

    In this project's notation (per region r, summed over the options o with a targFertMan target):

        cost_r = sum_o [ c1_o s_o + 0.5 c2_o s_o^2 ] x ManureNPK_r x (1 + incEmiAppl_r) x (1 + sum_o (NMAN_o + EmiCalMan_o) s_o)

    s_o = v_Miti(r, cropMiti, o, N2OMAN); c1, c2 = costParLin + pmpParLin - subsidy and costParSqr + pmpParSqr (CAPRI's
    accounting and calibrated parts, per t of manure N); (1 + incEmiAppl_r) = the manure N at the tail (excreted less the
    housing and storage losses and the housing runoff) over the manure N net of all gaseous losses (InclEmiAppl_), so
    ManureNPK x (1 + incEmiAppl) is the manure N at the tail, net of the trade. EmiCalMan = 0: CAPRI computes it inside
    $ontext/$offtext (ghgMiti.gms l. 942-959).

    Departures from CAPRI: the manure trade enters at the tail (CAPRI scales ManureNPK, net of the trade, by the region's own tail
    factor); equal where the traded manure has the region's own loss ratio. One option here; the options of the region
    together (the inhibitor on manure and fertiliser timing on manure, CAPRI's targFertMan options of the Green Deal
    group) in GHG_Mit_Cost_targFertMan_opts.

    Arguments: v_ManureNPK_tail = the fertilisation block's manure N pool, fertDistExcr_'s right-hand side (the animals'
    manure N applied, excreted less the housing and storage losses and the housing runoff, with the N the ammonia
    options keep and the manure trade), t; v_Miti the option's share; costPar_lin, costPar_sqr the calibrated terms per
    t of manure N (EUR); NMAN the option's othImpact NMAN (after CAPRI's restMitFert)."""
    return (v_ManureNPK_tail / 1000.0) * (1 + (NMAN + EmiCalMan) * v_Miti) \
        * (costPar_lin * v_Miti + 0.5 * costPar_sqr * v_Miti * v_Miti)


def GHG_Mit_Cost_targFertMan_opts(v_ManureNPK_tail, v_Miti, costPar_lin, costPar_sqr, NMAN):
    """GHG_Mit_Cost_targFertMan over the region's options on applied manure o (the inhibitor on manure, fertiliser
    timing on manure): (ManureNPK_tail / 1000) x (1 + sum_o NMAN_o s_o) x sum_o (c1_o s_o + 0.5 c2_o s_o^2), kEUR, the
    base's factor CAPRI's sum over gainsTechFert (l. 5070-5075); EmiCalMan 0. Sequences v_Miti, costPar_lin,
    costPar_sqr, NMAN of equal length (floats or CasADi expressions).

    CAPRI's GAMS of GHG_Mit_Cost_: GHG_Mit_Cost_targFertMan's docstring. Departures from CAPRI: as
    GHG_Mit_Cost_targFertMan's (the manure trade at the tail)."""
    fac = 1
    cost = 0
    for s_, c1_, c2_, nm_ in zip(v_Miti, costPar_lin, costPar_sqr, NMAN):
        fac = fac + nm_ * s_
        cost = cost + c1_ * s_ + 0.5 * c2_ * s_ * s_
    return (v_ManureNPK_tail / 1000.0) * fac * cost


def GHG_Mit_Cost_targFertSyn(v_netPutQuant, inv_1000, cost_base):
    """The mineral fertiliser options' part of GHG_Mit_Cost_(r) (l. 4984-5116, the targFertSyn base l. 5064-5069),
    kEUR: P / 1000 x cost_base, P the N purchases (t), cost_base = sum_o [c1_o s_o + 0.5 c2_o s_o^2] x (1 + sum_o
    (NMIN_o + EmiCalMin_o) s_o) (CapriRegionalNLP._abatement_block, K175).

    The targFertSyn base (l. 5064-5069), the mineral N purchases scaled by the options' effect on the N need met:

                - (v_netPutQuant(RUNR,"NITF") * (1 + sum(gainsTechFert,
                                                ((p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"othImpact","NMIN")+p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"othImpact","EmiCalMin"))
                                                + (p_ghgMiti(MSACT,"cropMiti",gainsTechFert,"othImpact","NMIN")+p_ghgMiti(MSACT,"cropMiti",gainsTechFert,"othImpact","EmiCalMin"))
                                                $ (not (p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"othImpact","NMIN")+p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"othImpact","EmiCalMin"))))
                                                * v_Miti(RUNR,"cropmiti",gainsTechFert,"N2OSYN"))))
                                                $ (sameas(PACT,"cropMiti") and sum(gainsTechFert $ sameas(allMitiTech,gainsTechFert),1) and sum(targFertSyn $ sameas(mitiTarget,targFertSyn),1))

    In this project's notation (the options o with a targFertSyn target, N2OSYN; P = - v_netPutQuant(NITF), the
    purchases, t):

        cost_r = P / 1000 x sum_o [ c1_o s_o + 0.5 c2_o s_o^2 ] x (1 + sum_o (NMIN_o + EmiCalMin_o) s_o)

    the bracket and the factor composed in CapriRegionalNLP._abatement_block (its pending term), the product with the
    purchases in the fertilisation block (GHG_Mit_Cost_targFertSyn).

    GHG_Mit_Cost_'s parts per share (CAPRI's GAMS): GHG_Mit_Cost_targFertMan's docstring.
    """
    return v_netPutQuant * inv_1000 * cost_base


def TotMit_(v_Miti):
    r"""TotMit_(r, PACT, mitiTarget) (l. 4116-4124) with the option "no control" (NOC) eliminated: the options' shares of
    one group sum to at most 1 (CAPRI: with NOC's share, to exactly 1; NOC = 1 - the sum >= 0). v_Miti: the group's
    shares; the row <= 1.

    CAPRI's GAMS, TotMit_ (l. 4116-4124):

        TotMit_(RUNR,PACT,mitiTarget) $ sum((R_RAGG(RUNR,MSACT),mitiTech_map(MSACT,PACT,AllMitiTech,mitiTarget)),1)..
           sum((R_RAGG(RUNR,MSACT),mitiTech_map(MSACT,PACT,AllMitiTech,mitiTarget))
                                                         $ ((not sum(SupplTechTot,sameas(SupplTechTot,AllMitiTech)))
                                                         and (not sum(buffabov1,sameas(buffabov1,AllMitiTech)))),
            v_Miti(RUNR,PACT,AllMitiTech,mitiTarget))
        =e= 1;

    Departures from CAPRI: none in substance: the option no control (NOC) is eliminated, so the row is the options' sum
    <= 1 (NOC = 1 - the sum >= 0) where CAPRI's is the sum with NOC = 1; the same feasible shares.
    """
    return sum(v_Miti)


def GHG_Mit_Cost_herd(stock_w, v_actLevl, c1, c2_half, d):
    r"""GHG_Mit_Cost_ of the ammonia options, charged on the herd (l. 5035-5044: v_actLevl x p_animProdDays / 365, the
    animal stock), per option: stock_w x v_actLevl x (c1 d + c2_half d^2), with d = s - s0 the share's change from its
    base (initial) share. stock_w: the places per unit of the activity x the sub-activity's weight; c1, c2_half: the
    calibrated cost terms at the base share (supply.ammonia_techs). Vectors over the options (the builder sums).

    CAPRI's GAMS, GHG_Mit_Cost_'s herd base (l. 5035-5044; the parts per share: GHG_Mit_Cost_targFertMan's docstring):

            * [   sum(A $ (p_technFact(RUNR,PACT,"LEVL",A) $ AACT(PACT)),
                  v_actLevl(RUNR,PACT,A)
                  * ( (p_animProdDays(RUNR,PACT,"T")/365)                  $ (not SupplTech(allMitiTech))
                    + (p_animReq(RUNR,PACT,"T","DRMA" %addtimedim%) * p_animProdDays(RUNR,PACT,"T") / 1000
                        * p_emisFeed(RUNR,PACT,"T",allMitiTech,"ShrOfDM")) $ ( (sameas(allMitiTech,"Line_Tot") or sameas(allMitiTech,"Nitr_Tot") or sameas(allMitiTech,"3NOP_Tot"))
                                                                             $ catact(PACT)
                                                                             $ mitiTech_map(MSACT,PACT,allMitiTech,"CH4ENT")))
                     )

    Departures from CAPRI: in form only: the cost is written around the base shares s0, c1 (s - s0) + 0.5 c2 (s - s0)^2, which is CAPRI's
    c1' s + 0.5 c2 s^2 with c1' = c1 - c2 s0 up to a constant.
    """
    return stock_w * v_actLevl * (c1 * d + c2_half * d * d)


def Tot_MitFert_(NMIN, v_Miti):
    r"""Tot_MitFert_(r) (l. 4138-4145): the fertiliser options' N saving, sum_o v_Miti(o) x NMIN(o), the left-hand side
    less 1 (the row <= max(v_cropNutNeedMultFact + p_OverFertMarkUp, 1) - 1, the spec's "ecap"). The same sum is
    NUTNED_'s mineral N factor's term (1 + sum v_Miti NMIN; nutrients.py NUTNED_availFact). NMIN, v_Miti: per option,
    in the options' order.

    CAPRI's GAMS, Tot_MitFert_ (l. 4138-4145):

       Tot_MitFert_(RUNR) $ (sum((R_RAGG(RUNR,MSACT),gainsTechFert,mitiTech_map(MSACT,"cropMiti",gainsTechFert,"N2OSYN")),1))..
          Sum((gainsTechFert, R_RAGG(RUNR,MSACT)) $ mitiTech_map(MSACT,"cropMiti",gainsTechFert,"N2OSYN"),
             v_Miti(RUNR,"cropMiti", gainsTechFert,"N2OSYN")
          * ( p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"othImpact","NMIN")
            + p_ghgMiti(MSACT,"cropMiti",gainsTechFert,"othImpact","NMIN")
            $ (not p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"othImpact","NMIN")))) + 1
        =L= max(v_cropNutNeedMultFact.l(RUNR,"NITF","T") + p_OverFertMarkUp,1);

    Departures from CAPRI: none: the function returns the left-hand side less 1, which the caller bounds by
    max(v_cropNutNeedMultFact + p_OverFertMarkUp, 1) - 1.
    """
    eff = 0
    for nm, s in zip(NMIN, v_Miti):
        eff = eff + nm * s
    return eff


def GHG_Mit_Cost_perShare(c1, c2_half, v_Miti):
    """GHG_Mit_Cost_'s cost per unit of the base, summed over options charged on one base (l. 4984-5116): sum_o
    c1_o s_o + 0.5 c2_o s_o^2 (c1 = costParLin + pmpParLin - subsidy, c2_half = 0.5 (costParSqr + pmpParSqr)); in the
    options' order.

    CAPRI's GAMS of the parts per share: GHG_Mit_Cost_targFertMan's docstring.
    """
    cost = 0
    for a, b, s in zip(c1, c2_half, v_Miti):
        cost = cost + (a * s + b * s * s)
    return cost


def GHG_Mit_Cost_targFertSyn_factor(NMIN_EmiCalMin, v_Miti):
    """The targFertSyn base's factor less 1 (l. 5064-5069): sum_o (NMIN_o + EmiCalMin_o) v_Miti_o, in the options'
    order.

    CAPRI's GAMS: GHG_Mit_Cost_targFertSyn's docstring.
    """
    f = 0
    for e, s in zip(NMIN_EmiCalMin, v_Miti):
        f = f + e * s
    return f


def GHG_Mit_Cost_targFertSyn_base(cost_perShare, factor):
    """The mineral fertiliser options' cost per t of N purchased (l. 5064-5069): the options' cost per share x (1 + the
    factor); the purchases multiply it in GHG_Mit_Cost_targFertSyn (the fertilisation block)."""
    return cost_perShare * (1 + factor)


def GHG_Mit_Cost_targFertMan_excr(W, c1, c2_half, v_Miti):
    """The inhibitor on manure's cost where the regional NLP has no N fertilisation block: on the excreted manure N W
    (kt), W x (c1 s + c2_half s^2). DEPARTURE from CAPRI's targFertMan base (ManureNPK x (1 + incEmiAppl) x (1 + NMAN s),
    GHG_Mit_Cost_targFertMan), which needs the block's manure N pool."""
    return W * (c1 * v_Miti + c2_half * v_Miti * v_Miti)


def GHG_Mit_Cost_catc(uaaEqu, c1, c2_half, v_Miti):
    r"""GHG_Mit_Cost_ of winter cover (the catch crops) and of the buffer strips (each class and target), charged on the
    UAA (l. 5053-5056): uaaEqu x (c1 m + c2_half m^2), kEUR; c1 = costParLin + pmpParLin (+ the calibration's linear
    term), c2_half = 0.5 pmpParSqr. uaaEqu is the current land with the option a choice, CAPRI's v_actLevl(uaaEqu)
    (K186, premiums.py).

    CAPRI's GAMS, GHG_Mit_Cost_'s UAA base (l. 5053-5056; the parts per share: GHG_Mit_Cost_targFertMan's docstring):

                + v_actLevl(RUNR,"uaaEqu","T") $ (    sameas(PACT,"CATC")
                                                  or (sameas(PACT,"uaarmiti") and sum(mitiTechNLim $ sameas(allMitiTech,mitiTechNLim),1))
                                                  or (sameas(PACT,"cropMiti") and sum(mitiTechBuff $ sameas(allMitiTech,mitiTechBuff),1))
                                                  or (sameas(PACT,"cropMiti") and sum(mitiTechBiod $ sameas(allMitiTech,mitiTechBiod),1)))

    Departures from CAPRI: none.
    """
    return uaaEqu * (c1 * v_Miti + c2_half * v_Miti * v_Miti)


def GHG_Mit_Cost_till(tillset_levl, c1, c2_half, v_Miti):
    r"""The tillage options' part of GHG_Mit_Cost_(r) (l. 4984-5116, the tillage base l. 5077-5080), kEUR: the tillage
    area (1000 ha) x (c1 m + c2_half m^2), c1 = costParLin + pmpParLin (+ the calibration's linear term), c2_half =
    0.5 pmpParSqr (envind/tillage.gms; tools/build/build_tillage_options.py), m = v_Miti(cropMiti, tech, CO2SEQ).

    CAPRI's GAMS, GHG_Mit_Cost_'s tillage base (l. 5077-5080; the parts per share: GHG_Mit_Cost_targFertMan's
    docstring):

        *           ... or in case of tillage measures and biochar by arable land use

                     + (sum((A,MCACT) $ (%data%(runr,mcact,"tillset","y") and p_technFact(RUNR,mcact,"LEVL",A)),v_actLevl(RUNR,MCACT,A)))
                      $ (sameas(PACT,"cropMiti") and sum(mitiTechTill $ sameas(allMitiTech,mitiTechTill),1))

    In this project's notation, L = sum over the tillage crops c (CFACTOR_ARAB; DATA(r, c, TILLSET, Y) = 1, envind/
    tillage.gms l. 324) of their levels x_c:

        cost_r = L x sum_o [c1_o m_o + 0.5 c2_o m_o^2]

    Departures from CAPRI: none (the model's crops are CAPRI's crops of the set, definitions.TILLAGE_CROPS)."""
    return tillset_levl * (c1 * v_Miti + c2_half * v_Miti * v_Miti)


def GHG_Mit_Cost_ureaSubst(v_netPutQuant, inv_1000, cost_perShare):
    r"""The urea substitution's part of GHG_Mit_Cost_(r) (l. 4984-5116, its base l. 5063), kEUR: the mineral N bought
    (t) / 1000 x (c1 v + 0.5 c2 v^2), c1 = costParLin + pmpParLin (+ the calibration's linear term), c2 = pmpParSqr
    (envind/ammo_tech.gms; tools/build/build_urea_subst_option.py), v = v_Miti(cropMiti, UreaSubst, NH3SYN).

    CAPRI's GAMS, GHG_Mit_Cost_'s UreaSubst base (l. 5063; the parts per share: GHG_Mit_Cost_targFertMan's docstring):

                - v_netPutQuant(RUNR,"NITF")                                                        $ (sameas(PACT,"cropMiti") and sameas(allMitiTech,"UreaSubst"))

    In this project's notation, P = - v_netPutQuant(NITF) the purchases (t): cost_r = P / 1000 x [c1 v + 0.5 c2 v^2].
    Departures from CAPRI: none (the base is the purchases alone, without the fertiliser options' factor of their
    targFertSyn base, l. 5064-5069)."""
    return v_netPutQuant * inv_1000 * cost_perShare


def GHG_Mit_Cost_legSh(v_actLevl_OFAR, c1, c2_half, v_Miti):
    r"""The legume share's part of GHG_Mit_Cost_(r) (l. 4984-5116, its base l. 5058-5059), kEUR: OFAR's level (1000 ha)
    x (c1 v + c2_half v^2), c1 = costParLin + pmpParLin (+ the calibration's linear term), c2_half = 0.5 pmpParSqr
    (envind/leg_share.gms; tools/build/build_legsh_option.py), v = v_Miti(OFAR, LegSh, BioFix).

    CAPRI's GAMS, GHG_Mit_Cost_'s OFAR base (l. 5058-5059; the parts per share: GHG_Mit_Cost_targFertMan's docstring):

        *           ... or simply the activity level for increased legume share in temporary grasland or rice measures
                    + sum(A $ p_technFact(RUNR,PACT,"LEVL",A),v_actLevl(RUNR,PACT,A))                   $ (sameas(PACT,"OFAR") or sameas(PACT,"PARI"))

    In this project's notation, X the level of OFAR (its technologies summed; the technology mix column moves area
    between them, not the level): cost_r = X x [c1 v + 0.5 c2 v^2]. Departures from CAPRI: none."""
    return v_actLevl_OFAR * (c1 * v_Miti + c2_half * v_Miti * v_Miti)


def GHG_Mit_Cost_supplementSlack(v_Miti_heads_sq_over_X, DRMA_days, v_supplementSlack):
    r"""The penalty on the ration fat limit's slack in GHG_Mit_Cost_(r) (l. 5103-5112), kEUR: 999999 x the linseed's
    share squared x the herd x the dry-matter intake per head (t) x the slack (SupplementPerc_, equations/supply_model/
    feeding.py; only where linseed is used: 0 at v = 0).

    CAPRI's GAMS, GHG_Mit_Cost_ (l. 5103-5112):

        *         - special penalty part to control total fat content of feed intake
        *
           + sum{(R_RAGG(RUNR,MSACT),mitiTech_map(MSACT,AACT,"Line_Tot",mitiTarget),A) $ p_technFact(RUNR,AACT,"LEVL",A),
        *                   soft constraint shall only be active if Line_Tot is used (e.g. not in reference scenario):
                            sqr(v_Miti(RUNR,AACT,"Line_Tot",mitiTarget))
                           * v_actLevl(RUNR,AACT,A)
                           * p_animReq(RUNR,AACT,"T","DRMA" %addtimedim%) * p_animProdDays(RUNR,AACT,"T") / 1000
                           * v_supplementSlack(RUNR,AACT,"Line_Tot")
                           * 999999}

    In this project's notation, z the heads adopting linseed (1000 head; the model's linseed column, supply/livestock.py
    _genetics_columns), X the herd, D the dry-matter intake per head and year (kg; CAPRI's p_animReq(DRMA) x
    p_animProdDays), s the slack: CAPRI's v_Miti^2 v_actLevl = (z / X)^2 X = z^2 / X, which the caller passes (at the
    current herd since 23 November 2026; before, z^2 / X0 at the herd's base level, register DEP-53):
    penalty = 999999 z^2 / X x D / 1000 x s.

    Departures from CAPRI: none: CAPRI's v_Miti^2 v_actLevl is passed as z^2 / X (the heads adopting over the herd) per
    model animal, or s_m^2 h_m per CAPRI activity with the supplements per member (regional_nlp/supplement_members.py).
    """
    return 999999.0 * v_Miti_heads_sq_over_X * DRMA_days / 1000.0 * v_supplementSlack


def buffer_(v_wide, v_narrow):
    r"""buffer_(r, mitiTechBuff, mitiTechBuff1, targNitr) for ord(mitiTechBuff) > ord(mitiTechBuff1): a wider class only
    on land with the narrower one, v_wide - v_narrow <= 0 (the row's form; every pair of classes, not only the
    neighbours).

    CAPRI's GAMS (supply/supply_model.gms l. 4226-4230):

        * --- wider buffer strips only on land with narrower buffer strips

            buffer_(RUNR,mitiTechBuff,mitiTechBuff1,targNitr) $ (ord(mitiTechBuff) > ord(mitiTechBuff1))..

             v_miti(RUNR,"cropMiti",mitiTechBuff,targNitr) =L= v_miti(RUNR,"cropMiti",mitiTechBuff1,targNitr);

    Departures from CAPRI: none."""
    return v_wide - v_narrow


def LscpFeat_buffArea(v_Miti, cropyld):
    r"""The buffer strips' part of LscpFeatWood_, LscpFeatGrsy_ and LscpFeatAll_: sum over the classes and targets of
    v_Miti x othImpact cropyld (the strips' share of the UAA, twice: one strip serves both targets); the rows divide it
    by 4 (half the strips woody, half grassy) or 2. v_Miti, cropyld: sequences over (class, target).

    CAPRI's GAMS (supply/supply_model.gms l. 4254-4255):

        *   we assume 50% of buffer strips to be woody landscape features
            sum((mitiTechBuff,targNitr),v_miti(RUNR,"cropMiti",mitiTechBuff,targNitr) * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","cropyld")) / 4

    Departures from CAPRI: none."""
    out = 0
    for v, c in zip(v_Miti, cropyld):
        out = out + v * c
    return out


def LscpFeatWood_(A_buff, v_Miti_wood):
    r"""LscpFeatWood_'s left-hand side: half the buffer strips' area (A_buff / 4, LscpFeat_buffArea) plus the woody
    landscape features' shares (hedge, othWood); the right-hand side is max(0.06, the same at the initial shares), the
    caller's. v_Miti_wood: a sequence (floats or CasADi expressions; empty without the features).

    CAPRI's GAMS (supply/supply_model.gms l. 4250-4259):

        * --- share of woody landscape features should be below limit supposed to increase biodiversity (6% of uaar)

            LscpFeatWood_(RUNR)..

        *   we assume 50% of buffer strips to be woody landscape features
            sum((mitiTechBuff,targNitr),v_miti(RUNR,"cropMiti",mitiTechBuff,targNitr) * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","cropyld")) / 4
            + sum(mitiTechWood,v_miti(RUNR,"cropMiti",mitiTechWood,"BioDiv"))
            =L= max(0.06,
            sum((mitiTechBuff,targNitr),p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,targNitr,"iniShare") * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","cropyld")) / 4
            + sum(mitiTechWood,p_ghgMiti(RUNR,"cropMiti",mitiTechWood,"BioDiv","iniShare")));

    Departures from CAPRI: none."""
    out = A_buff / 4.0
    for v in v_Miti_wood:
        out = out + v
    return out


def LscpFeatGrsy_(A_buff, v_Miti_grsy):
    r"""LscpFeatGrsy_'s left-hand side: half the buffer strips' area (A_buff / 4) plus the grassy landscape features'
    shares (flowStrip, fieldMarg, othGras); the right-hand side max(0.06, the same at the initial shares).

    CAPRI's GAMS (supply/supply_model.gms l. 4261-4270):

        * --- share of grassy landscape features should be below limit supposed to increase biodiversity ((due to loss of evidence we assume similar value as for woody features)

            LscpFeatGrsy_(RUNR)..

        *   we assume 50% of buffer strips to be grassy landscape features
            sum((mitiTechBuff,targNitr),v_miti(RUNR,"cropMiti",mitiTechBuff,targNitr) * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","cropyld")) / 4
            + sum(mitiTechGrsy,v_miti(RUNR,"cropMiti",mitiTechGrsy,"BioDiv"))
            =L= max(0.06,
            sum((mitiTechBuff,targNitr),p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,targNitr,"iniShare") * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","cropyld")) / 4
            + sum(mitiTechGrsy,p_ghgMiti(RUNR,"cropMiti",mitiTechGrsy,"BioDiv","iniShare")));

    Departures from CAPRI: none."""
    out = A_buff / 4.0
    for v in v_Miti_grsy:
        out = out + v
    return out


def LscpFeatAll_(A_buff, v_Miti_biod):
    r"""LscpFeatAll_'s left-hand side: the buffer strips' area (A_buff / 2) plus all landscape features' shares; the
    right-hand side max(0.1, the same at the initial shares).

    CAPRI's GAMS (supply/supply_model.gms l. 4272-4280):

        * --- share of landscape features should be below 10% of UAAR

            LscpFeatAll_(RUNR)..

            sum((mitiTechBuff,targNitr),v_miti(RUNR,"cropMiti",mitiTechBuff,targNitr) * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","cropyld")) / 2
            + sum(mitiTechBiod,v_miti(RUNR,"cropMiti",mitiTechBiod,"BioDiv"))
            =L= max(0.1,
            sum((mitiTechBuff,targNitr),p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,targNitr,"iniShare") * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","cropyld")) / 2
            + sum(mitiTechBiod,p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"BioDiv","iniShare")));

    Departures from CAPRI: none."""
    out = A_buff / 2.0
    for v in v_Miti_biod:
        out = out + v
    return out


def LscpFeatArea_(SETA_FLOOR, dA, uaaEqu, setf_levl):
    r"""LscpFeatArea_(r): the set-aside floor plus the landscape features and buffer strips added above their initial
    shares within the set-aside activities, outside the baseline: SETA_FLOOR + dA x uaaEqu - setf_levl <= 0 (the
    row's form). dA: sum over the classes and targets of (v_Miti - IniShare) x cropyld / 2, plus the sum over the
    landscape features of (v_Miti - IniShare); setf_levl: the levels of
    setfPact (ISET, GSET, TSET, VSET, FALL: the model's VSET and FALL); SETA_FLOOR: DATA(r, SETA, FLOOR, Y), 1000 ha.

    CAPRI's GAMS (supply/supply_model.gms l. 2324-2345):

        * --- area of landscape elements and buffer strips together may not exceed vset and oset
        $iftheni.basset not %baseline%==ON
            LscpFeatArea_(RUNR)$[sum((A,setfPact) $ p_technFact(RUNR,setfPact,"LEVL",A),v_actLevl.up(runr,setfPact,A))]..

        *    note that we use only the part above iniShare because we do not know whether the initially present landscape features are part of the UAAR
        *    moreover, we should not disturb the activity levels in the reference scenario
           %data%(RUNR,"SETA","FLOOR","Y")
        $iftheni.abaset %ghgAbatement%==on
            + [sum((mitiTechBuff,targNitr),(v_miti(RUNR,"cropMiti",mitiTechBuff,targNitr)
        $ifi not %premCapMitTech% == on   - p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,targNitr,"iniShare"))
        $ifi %premCapMitTech% == on       - p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,targNitr,"iniShareNoAECM"))
             * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","cropyld") / 2)
            + sum(mitiTechBiod,(v_miti(RUNR,"cropMiti",mitiTechBiod,"BioDiv")
        $ifi not %premCapMitTech% == on   - p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"BioDiv","iniShare"))
        $ifi %premCapMitTech% == on       - p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"BioDiv","iniShareNoAECM"))
            )]
            * v_actLevl(runr,"uaaEqu","t")
        $endif.abaset
            =L= sum((A,setfPact) $ p_technFact(RUNR,setfPact,"LEVL",A),v_actLevl(runr,setfPact,A));
        $endif.basset
        ;
        *$offtext

    Departures from CAPRI: DATA(r, SETA, FLOOR, Y) is set by CAPRI's CAP 2023-2027 GAECs (scen/Premiums/Greening/
    cap_2023_2027_GAECs.gms l. 42, the agri-environment schemes' landscape-feature areas), which the model does not
    have: the caller's, 0 (register DEP-8)."""
    return SETA_FLOOR + dA * uaaEqu - setf_levl
