r"""CAPRI's premiums block (supply/supply_model.gms l. 1879-2015): the CAP's greening and conditionality rows and the
winter cover requirement.

CAPRI's GAMS statement of each equation is in the docstring of the function that writes it (the project lead's
decision of 19 November 2026); this docstring keeps the block's overview and departures.

Written so far: the catch crops' rows of the regional NLP (CapriRegionalNLP._abatement_block, ghgAbatement on): the
winter cover requirement (winterCover_), the catch crop area from the option's share (catcMiti_) and the catch crops'
term in the ecological set-aside (ecoSetAside_; its other terms: capri_regional_nlp.py "CAP greening"). The catch
crops' lower bound, e_minCoverCrops (set_aside.py's block, l. 2350-2352), and their upper bound, the bound CAPRI sets
on every option's share (v_Miti.up = MaxShare, supply/set_miti_bounds.gms l. 30-34; mitigation.py's docstring), are the
share's bounds.

CAPRI star 3.0 lists ecoSetAside_ and cropDivGreening_ in its model without a condition (supply/
supply_model_e_list_linear.gms l. 231-232), so both rows are in its 2030 reference and its Green Deal step, whose
results report their marginals (dataOut D_ecoSetAside and D_cropDivGreening; KNOWN_ISSUES K187); the model writes both
rows, as CAPRI (supply.env_const true). The July 2026 release lists them only with envConst on (its l. 235-236), which
the Green Deal step does not set (pol_input/greendeal/refpol_endotech_all_sup.gms: the $exit at l. 398 comes before its
setglobal envConst on at l. 408).

In this project's notation: m the catch crops' share of the UAA (v_Miti(CATC, winterCov, co2seq)), U the region's UAA
(spec catc "uaa"), y the activity levels.

The land of the catch crops (KNOWN_ISSUES K186, ported 21 November 2026): with the option a choice (CAPRI's
%ghgAbatement% on without FixMiti: the emission tax runs) catcMiti_ and GHG_Mit_Cost_ take the current land, sum over
landTypesNoSlak of v_actLevl, in the NLP the land market's columns (the fertilisation block's land) written as U +
(L - L0), L0 their base sum, so that the base is the calibration's (U and L0 measured within 7.4e-5 of U, K186);
the winterCover_ row, the ecoSetAside_ term and the BioFix N in fertDistCres_ take the catch crop area that gives.
With the share held (the Green Deal group's FixMiti, CAPRI's reference form, K170 and K188) CATC is CAPRI's free
activity and m its level over U, a fixed scaling.

One porting difference from CAPRI's equations: winterCover_'s limit. CAPRI's is DATA(UAAR) plus the fallow floor; the
model's is max(U + the fallow floor, the base cover + m0 U), whose max() is not in CAPRI (it keeps the base point
feasible where the data would break the inequality).
"""
from __future__ import annotations

import numpy as np


def catcMiti_(uaaEqu, v_Miti):
    r"""catcMiti_(r) (l. 2005-2010): the catch crop area, v_actLevl(CATC) = v_Miti(CATC, winterCov, co2seq) x the land
    (1000 ha); uaaEqu the current land with the option a choice, U with the share held (the module's docstring).

    CAPRI's GAMS, catcMiti_ (l. 2005-2010):

        catcMiti_(runr) ..
    $ifi      %catcmiti_operator%==g v_actlevl(runr,"CATC","T") =g=
    $ifi  not %catcmiti_operator%==g v_actlevl(runr,"CATC","T") =e=
          v_miti(runr,"CATC","winterCov","co2seq")* sum(landTypesNoSlak, v_actLevl(RUNR,landTypesNoSlak,"T"));

    Departures from CAPRI: none where the option is a choice (the current land, KNOWN_ISSUES K186); with the share held
    (the Green Deal group's FixMiti) CATC is CAPRI's free activity and the share its level over U, a fixed scaling (the
    module's docstring).
    """
    return uaaEqu * v_Miti


def winterCover_(v_coverCrops, v_actLevl_CATC, inv_uaa):
    r"""winterCover_(r) (l. 1979-1992) as the NLP's row: the regular crops' winter cover plus the catch crops at most
    the UAA (+ the fallow floor), (sum_c p_winterCoverShare(c) v_actLevl(c) + v_actLevl(CATC)) / U <= (UAAR + floor) / U.
    v_coverCrops: the crops' winter cover (the spec's row coefficients on y); v_actLevl_CATC: catcMiti_; inv_uaa: 1 / U.

    CAPRI's GAMS, winterCover_ (l. 1979-1992):

        winterCover_(runr) ..
          %data%(runr,"UAAR","LEVL","Y")  - SUM( (mcact,A) $ p_technFact(runr,mcact,"LEVL",A),
                           v_actLevl(runr,mcact,A) * p_winterCoverShare(runr,mcact))
          + (%data%(RUNR,"FALL","FLOOR","Y") $ (%data%(RUNR,"FALL","FLOOR","Y") gt eps))
                                =G= v_actLevl(runr,"CATC","T") ;

    Departures from CAPRI: the limit is max(U + the fallow floor, the base cover + m0 U) where CAPRI's is
    DATA(UAAR) plus the fallow floor: the max() keeps the base point feasible where the data would break the inequality
    (the module's docstring); the row is divided by U. p_winterCoverShare as CAPRI's runs have it (supply.winter_cover_share
    "capri": the shares as given, define_greening_limits.gms's fill undone by envind/cover_crops.gms's re-read of the
    data, abatement.py _wcs_col; "filled" the
    model's earlier reading; register FIX-18, the row on the current UAA, withdrawn on 2 December 2026: with CAPRI's own
    shares its Green Deal solution holds the row in all 271 units).
    """
    return (v_coverCrops + v_actLevl_CATC) * inv_uaa


def ecoSetAside_catc(row, weight, v_Miti):
    r"""The catch crops' term of ecoSetAside_(r) (l. 1937-1973): CATC is in setaEco, the eligible side, at CAPRI's
    greening weight p_DPgreeningWeight(CATC); in the NLP's scaled row (the eligible side subtracted), row - weight x m,
    weight = p_DPgreeningWeight(CATC) x U / the row's scale. ecoSetAside_ is a row of CAPRI star 3.0's model in the 2030
    reference and the Green Deal step (K187, the module's docstring).

    CAPRI's GAMS, ecoSetAside_ (l. 1937-1973):

       ecoSetAside_(runr) $  (
                                    p_DPGreeningLimits(runr,"ecoSetAside")
                                  $ %data%(runr,"ARAB","LEVL","Y")) ..
    $iftheni.efabasis2 not %greening_efabasis% == ARAB
        SUM( (arbAct,A) $ (p_technFact(runr,arbAct,"LEVL",A)),
                           v_actLevl(runr,arbAct,A) * 0.01 * p_DPGreeningLimits(runr,"ecoSetAside")
                           /(1.-0.01 * p_DPGreeningLimits(runr,"ecoSetAside")))
    $else.efabasis2
        SUM( (annualCrops,A) $ (p_technFact(runr,annualCrops,"LEVL",A)),
                           v_actLevl(runr,annualCrops,A) * 0.01 * p_DPGreeningLimits(runr,"ecoSetAside")
                           /(1.-0.01 * p_DPGreeningLimits(runr,"ecoSetAside")))
    $endif.efabasis2
          =L=
        SUM( (setaEco,A) $ p_technFact(RUNR,setaEco,"LEVL",A),
              v_actLevl(RUNR,setaEco,A) * p_DPgreeningWeight(runr,setaEco)
              * (1 - (1-DATA(RUNR,"FLEG","LEVL","Y"))$(SAMEAS(setaeco,"OFAR"))) )
             ;

    Departures from CAPRI: none: the catch crops' term of CAPRI's row at its weight.
    """
    return row - weight * v_Miti


def overShotEntl_(width, cols, hist_cols):
    r"""overShotEntl_(r, scheme, DDTarget) (l. 1891-1892) with sumEntl_ (l. 1885-1889) substituted, the endogenous
    entitlement limit as the QP's row over width + 1 columns (the last the overshoot o >= 0, 1000 ha): the crop columns
    (CAPRI's MCACT; cols) + the idled histosols (iHisCr, iHisGr are MCACT; hist_cols) - o <= the region's trend area
    (the builder's right-hand side, policy/def_endCut.gms). CAPRI has one overshoot per cut scheme with the same limit;
    the model's one column carries their sum (supply/policy.py _entitlement_columns). Returns the row.

    CAPRI's GAMS, sumEntl_ and overShotEntl_ (l. 1885-1892):

       sumEntl_(RUNR,PSDPAY_cutEndog,DDTarget) $ (p_entlLimit(RUNR,PSDPAY_cutEndog,DDTarget,"Limit")) ..
           v_sumEntl(RUNR,PSDPAY_cutEndog,DDTarget)
                =E= sum( (DDReg_MPACT(DDTarget,MPACT),A) $ p_technFact(RUNR,mpact,"LEVL",A),
                                v_actLevl(RUNR,mpact,A));
       overShotEntl_(RUNR,PSDPAY_cutEndog,DDTarget)   $ p_entlLimit(RUNR,PSDPAY_cutEndog,DDTarget,"Limit") ..
          v_overShotEntl(RUNR,PSDPAY_cutEndog,DDTarget) =G= v_sumEntl(RUNR,PSDPAY_cutEndog,DDTarget) - p_entlLimit(RUNR,PSDPAY_cutEndog,DDTarget,"Limit");

    Departures from CAPRI: in form: one overshoot column for CAPRI's cut schemes with the same limit, carrying their
    summed cost (each scheme's overshoot is max(0, the sum - the limit) at the optimum, so the problem is the same);
    sumEntl_ substituted.
    """
    row = np.zeros(width + 1)
    row[cols] = 1.0
    for j in hist_cols:
        row[int(j)] = 1.0
    row[-1] = -1.0
    return row


def permGrasGreening_(gras_cols, hist_grass_col, base_grass):
    r"""permGrasGreening_(r) (l. 1902-1904): the permanent grassland (CAPRI's GRSACT: GRAE, GRAI, IHISGR, FALLGR; the
    model's grassland columns and its idled grassland histosol column) at least its base area GRAE + GRAI
    (policy/define_greening_limits.gms l. 139-140), as the NLP's CAP rule in the upper-bound form: coefficients -1, the
    right-hand side -base x (1 - 1e-9) (a tolerance; not in CAPRI), the row's scale the base. Returns the rule's
    {"row", "rhs", "scale"} (supply/policy.py; CapriRegionalNLP's "CAP greening" rows write it).

    CAPRI's GAMS, permGrasGreening_ (l. 1902-1904):

       permGrasGreening_(RUNR) $ (p_DPGreeningLimits(runr,"permGras")) ..
           sum((GRSACT,A) $ [DDREG_MPACT("ddGreen",GRSACT) and p_technFact(runr,GRSACT,"LEVL",A)], v_actLevl(runr,GRSACT,A) ) =G= p_DPGreeningLimits(runr,"permGras");

    Departures from CAPRI: the right-hand side x (1 - 1e-9), a tolerance not in CAPRI; otherwise none.
    """
    row = [(j, -1.0) for j in gras_cols] + ([(int(hist_grass_col), -1.0)] if hist_grass_col is not None else [])
    return {"row": row, "rhs": -base_grass * (1 - 1e-9), "scale": base_grass}

