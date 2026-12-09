r"""CAPRI's market balances (supply/supply_model.gms l. 4543-4615): SUPBAL_, the balance of each output and input of
the region.

CAPRI's GAMS statement of each equation is in the docstring of the function that writes it (the project lead's
decision of 19 November 2026); this docstring keeps the block's overview, notation and departures.

Written: SUPBAL_ for the non-tradable fodder (CAPRI's FODDO: grass, fodder maize, other fodder), the fodder balances
of the regional QP (supply/livestock.py _fodder_rows, rows "fodder_<feed>") and their equalities in the regional NLP
(CapriRegionalNLP.__init__, with FEDUSE_'s feed use). For the tradable outputs and inputs SUPBAL_ defines the sales
v_netPutQuant, which the model substitutes into the objective: each activity's outputs at their prices in its net
revenue (supply_module._compute_net_revenues), the feeds bought at their prices in QUADRF_ (objective.py), the young
animals at the change of their prices (INPANI_'s use per head; supply/livestock.py _apply_young_animal_prices).

In this project's notation, for a fodder f with its crop c (area x_c, usable fodder u_c per ha) and the animals a
(herd h_a, use per head t_a; in the NLP the flexible part FEDUSE_'s F / 1000):

    SUPBAL_ (fodder):  sum_a t_a h_a - u_c x_c = G,   G the base gap (base rations x base herds - u_c x base area)

Departures from CAPRI (docs/FODDER_BALANCE.md): u_c is CAPRI's base fodder use over the base fodder area (its on-farm
share, p_onFarmShare, and the base yield embedded; CAPRI's production moves with v_yldMit); the base gap G is held as a
constant (K36, K46: CAPRI's baseline holds its balances); the QP's right-hand side has a tolerance of 1e-9 x the row's
scale.
"""
from __future__ import annotations

import numpy as np


def SUPBAL_fodder(width, use, crops):
    r"""SUPBAL_(r, FODDO) (l. 4551-4611) as the regional QP's fodder balance row over width columns: the use per head
    on the animals' columns (use: {column: t per head}), minus the output on the producing columns (crops: {column: t
    per unit}: the usable fodder per ha of the fodder crops, or the milk for feeding per head of the cows and the milk
    sheep and goats, CAPRI's COMF and SGMF). The right-hand side: SUPBAL_fodder_rhs.

    CAPRI's GAMS, SUPBAL_ (l. 4551-4611):

        SUPBAL_(RUNR_OMS_IN_SUPBAL(RUNR,OMS) %addtimedim%)  ..
    *
    *                                      --- sales or purchases
    *                                          (exemption: fodder which is not tradeable)
    *
             v_netPutQuant(RUNR,OMS)    $ ( (NOT FODDO(OMS)) or ((p_PMPStep1 eq 1) $ (NOT SAMEAS(OMS,"STRA")))
                                             or (p_exoDemand(RUNR,"UVAG",OMS) $ (p_PMPStep1 eq 1)))
    *
    *                                      --- young animals needed in regions
    *                                          (defined in equation INPANIE_)
    *
             + v_youngAnimUse(RUNR,OMS)  $ OMYANI(OMS)
    *
    *                                      --- non-tradable feed use (FGRA,FOFA ...)           (Foodi    OMS)
    *                                          (defined in equation FEDUSE_)  1:1 relation for  FGRA  to GRAS, FMAI to MAIF ....
             + SUM((FEED_TO_O(FODDI,OMS)), v_feedQuantReg(RUNR,FODDI  %addtimedim%))
    *
    *                                      --- feed use of tradables bulks (FCER,FPRO ...)
    *                                          (defined in equation FEDUSE_)
             +  v_feedQuantReg(RUNR,OMS %addtimedim%) $ feedRows(OMS)
    $iftheni.Pes29 %PEST_DISAGG%==ON
             + v_pestiQuantReg(RUNR,OMS)  $ pesModDis(OMS)
    *
    $endif.Pes29
             + p_exoDemand(RUNR,"DEMD",OMS)
    *
                                =E=
    *
    *                                      --- total output: activity level * output coefficient
    *                                      ---               * technology factor for alternative
    *
            SUM( (MPACT,A) $ (PACT_TO_O(MPACT,OMS) $ p_technFact(RUNR,MPACT,"LEVL",A)),
                v_actLevl(RUNR,MPACT,A) * (%data%(RUNR,MPACT,OMS,"Y")
    $iftheni.till6 %ghgAbatement%==on
    *      --- mitigation effect on yield considered
                 * v_yldMit(RUNR,MPACT)
    $endif.till6
    *      --- endogenous pesticide use considered
    $iftheni.Pes1 %PEST_DISAGG%==ON
                 * (1 +(v_yldPestFac(RUNR,mPact,A)-1) $ (v_yldPestFac.range(RUNR,mPact,A) $ cact(mpact)))
    $endif.Pes1
                 * (p_technFact(RUNR,MPACT,OMS,A)+1.) * 0.001)
    $iftheni.icow7 %ghgAbatement%==on
    *                                          -- possible modification by mitigation option genet_rep that reduces replacement rate
                 * (1+v_Miti(RUNR,MPACT,"genet_rep","anyFemCat")*p_ghgMiti(RUNR,MPACT,"genet_rep","othImpact","BEEF")
                                                               $ (PACT_TO_I(MPACT,"ICOW") $ SAMEAS(OMS,"BEEF")))
    *                                          -- possible modification by mitigation option genet_yld that increases milk yields
                 * (1+v_Miti(RUNR,MPACT,"genet_yld","mlkYld")*p_ghgMiti(RUNR,MPACT,"genet_yld","othImpact","COMI")
                                                               $ (PACT_TO_Y(MPACT,"COMI") $ SAMEAS(OMS,"COMI")))
    $endif.icow7
               )
    *                                      --- keep seed and v_lossQuant in
    *                                      --- constant proportion
    *
                                                   * (1. - p_onFarmShare(RUNR,OMS))
    $ifi %consLCA% == ON     - p_addLoss(RUNR,OMS) * (1. - p_onFarmShare(RUNR,OMS))
    ;
    """
    row = np.zeros(width)
    for j, t in use.items():
        row[j] = t
    for j, u in crops.items():
        row[j] -= float(u)              # an animal can produce and use the milk for feeding (SHGM: SGMF and FSGM)
    return row


def SUPBAL_fodder_split(t_head, rel):
    r"""SUPBAL_fodder's coefficient of a split column (1000 heads moved from the high to the low CAPRI activity of a
    model animal) in a milk-for-feeding balance: the output side, -(t per head of the model animal) x rel, rel = (o_low -
    o_high) / o_animal of CAPRI's DATA per head (dairy_intensity's dcomf_rel for DCOL and DCOH's COMF). With the members'
    herds x_low = s X + z and x_high = (1 - s) X - z, x_low o_low + x_high o_high = X o_animal + z o_animal rel at the
    base shares, as SUPBAL_split_outputs for the tradable outputs. CAPRI's GAMS: SUPBAL_fodder's docstring.

    Departures from CAPRI: o_animal is the model animal's output per head (milk_for_feeding_2030.csv, CAPRI's DCOW per
    head) and rel CAPRI's per head of its activities; the sum is CAPRI's where o_animal is the activities' average at
    the base shares."""
    return -float(t_head) * float(rel)


def SUPBAL_fodder_rhs(row_base, x0, scale):
    r"""SUPBAL_fodder's right-hand side: the balance's gap at the base (the row at the base rations, row_base, at the
    base levels x0) + 1e-9 x the row's scale (a tolerance; not in CAPRI). CAPRI's GAMS: SUPBAL_fodder's docstring."""
    return float(row_base @ x0) + 1e-9 * scale


def SUPBAL_straw_rhs(row_base, x0, scale):
    r"""The straw balance's right-hand side (SUPBAL_ for STRA with FEDUSE_'s straw losses, KNOWN_ISSUES K211): CAPRI's,
    0 (fed straw - usable straw <= -p_exoDemand(DEMD, STRA), which CAPRI sets for MAIF only), with the losses
    v_lossQuant(STRA) as the slack between 0 and infinity; where the model's base rations feed more straw than the
    region's usable straw at the base levels, the base gap (row_base @ x0) instead, so the base point stays feasible (a
    guard, not in CAPRI: CAPRI's data hold FEDM <= GROF - 0.9 LOSF); + 1e-9 x the row's scale (a tolerance; not in
    CAPRI).

    CAPRI's GAMS (supply/supply_model.gms l. 789-803):

           FEDUSE_(RUNR,FEED %addtimedim%) $ ( v_feedQuantReg.LO(RUNR,FEED %addtimedim%) ne v_feedQuantReg.UP(RUNR,FEED %addtimedim%) ) ..
        *
        *    ---  add up feed use over animals and alternatives (endogenous input coefficient in kg times
        *         herd size in 1000 animals), scaling to define feed use in 1000 t
        *
             SUM( (MAACT,A) $ p_maxFeedShare(RUNR,MAACT,A,FEED %addtimedim%),
        *
                 v_feedInpCoeff(RUNR,MAACT,A,FEED %addtimedim%)*v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%) ) / 1000.
        *
        *     --- permit some variation of straw v_lossQuant
        *
                              + v_lossQuant(RUNR,"STRA" %addtimedim%) $ SAMEAS(FEED,"FSTR")
                              + v_lossQuant(RUNR,"COMF" %addtimedim%) $ SAMEAS(FEED,"FCOM")
        *
                          =E= v_feedQuantReg(RUNR,FEED %addtimedim%);

    and (supply/prep_sim.gms l. 214-218):

        *
        *       --- at extremum, all the straw can be used for feeding and all can be lost
        *
                v_lossQuant.LO(%regions%,"STRA") = 0;
                v_lossQuant.UP(%regions%,"STRA") = inf;
    """
    return max(0.0, float(row_base @ x0)) + 1e-9 * scale


def SUPBAL_fodder_use(row_scaled, v_feedQuantReg, inv_rs):
    r"""SUPBAL_ for a non-tradable fodder in the regional NLP, scaled by the row's scale rs: the QP's row (its animals'
    cells replaced, the fixed feeds' FEDUSE_ on the herd columns) / rs, + the flexible feeds' FEDUSE_ sum (CAPRI's
    v_feedQuantReg, 1000 t) / rs; the builder makes it an equality at the right-hand side / rs. CAPRI's GAMS:
    SUPBAL_fodder's docstring."""
    return row_scaled + v_feedQuantReg * inv_rs


def SUPBAL_split_outputs(z, per_head, rel):
    r"""SUPBAL_'s total output of an animal's two CAPRI activities, the part of a split column, per output: z, the
    heads moved from the high to the low activity (1000 model heads; the members' herds x_low = s X + z and x_high =
    (1 - s) X - z, supply/livestock.py), changes output o by z x o's output per head of the model animal x CAPRI's
    (DATA(low, o) - DATA(high, o)) / DATA(animal, o) (dairy_intensity.csv's dcomi_rel and dbeef_rel for DCOL and
    DCOH; cattle_intensity.csv's dbeef_rel for the bulls', heifers' and calves' splits).

    CAPRI's GAMS, SUPBAL_'s total output (supply/supply_model.gms l. 4585-4595):

        SUM( (MPACT,A) $ (PACT_TO_O(MPACT,OMS) $ p_technFact(RUNR,MPACT,"LEVL",A)),
            v_actLevl(RUNR,MPACT,A) * (%data%(RUNR,MPACT,OMS,"Y")
$iftheni.till6 %ghgAbatement%==on
*      --- mitigation effect on yield considered
             * v_yldMit(RUNR,MPACT)
$endif.till6
*      --- endogenous pesticide use considered
$iftheni.Pes1 %PEST_DISAGG%==ON
             * (1 +(v_yldPestFac(RUNR,mPact,A)-1) $ (v_yldPestFac.range(RUNR,mPact,A) $ cact(mpact)))
$endif.Pes1
             * (p_technFact(RUNR,MPACT,OMS,A)+1.) * 0.001)

    Notation: with x_m CAPRI's v_actLevl of the two activities and o_m their DATA(r, m, o, "Y") per head,
    x_low o_low + x_high o_high = X (s o_low + (1 - s) o_high) + z (o_low - o_high) = X o_a + z o_a rel_o, o_a the
    animal's output per head at the base shares s and rel_o = (o_low - o_high) / o_a. The first part is the model
    animal's own (level x output per head, regional_supply/solve.py); this function returns the second, {o: z o_a
    rel_o} (1000 t).

    Departures from CAPRI: o_a is the model animal's output per head (livestock_output_by_product_coef, CAPRI's
    production over the model's heads) and rel_o CAPRI's per head of its activities; the sum is CAPRI's where o_a is
    the activities' average at the base shares."""
    return {o: float(z) * float(per_head[o]) * float(rel[o]) for o in per_head}


def SUPBAL_netPutShare(p_onFarmShare):
    r"""SUPBAL_(r, OMS)'s share of an output's production that reaches the net put v_netPutQuant, the sales LINEAR_
    values at UVAG (l. 4642): the production less the seed and losses CAPRI keeps "in constant proportion"
    (KNOWN_ISSUES K265). The regional model takes it on every term of an output's value in the objective (the crops'
    and animals' net revenues, the yields' changes within a solve, the technology mix and split columns), as CAPRI's
    net put carries it on every term of the production.

    CAPRI's GAMS, SUPBAL_ (l. 4551-4611; the output term, l. 4582-4609):

        SUPBAL_(RUNR_OMS_IN_SUPBAL(RUNR,OMS) %addtimedim%)  ..
             v_netPutQuant(RUNR,OMS) $ ...
             + ...
                                =E=
            SUM( (MPACT,A) $ (PACT_TO_O(MPACT,OMS) $ p_technFact(RUNR,MPACT,"LEVL",A)),
                v_actLevl(RUNR,MPACT,A) * (%data%(RUNR,MPACT,OMS,"Y") ... * (p_technFact(RUNR,MPACT,OMS,A)+1.) * 0.001)
    *                                      --- keep seed and v_lossQuant in
    *                                      --- constant proportion
                                                   * (1. - p_onFarmShare(RUNR,OMS))

    with p_onFarmShare the member state's (SEDF + SEDM + LOSF) / GROF at "CUR" (supply/pmp.gms l. 41-49;
    capri_mod/supply/equations/pmp.py p_onFarmShare; onfarm_share_<year>.csv).

    In this project's notation: the net put's share of the production, 1 - s.

    Departures from CAPRI: none. (A share above 1, seed and losses above the production, is CAPRI's NEG_OUTPUT: its
    simulation fixes the producing activities, supply/prep_sim.gms l. 338-349, as the model does,
    region_build._uncalibrated.)"""
    return 1.0 - float(p_onFarmShare)
