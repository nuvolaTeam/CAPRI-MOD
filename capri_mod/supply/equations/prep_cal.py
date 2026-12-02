r"""CAPRI's preparation of the calibration (supply/prep_cal.gms, star 3.0): the permanent grassland rule's dual at the
calibration point; the feed coefficients left free in the calibration step and the requirements' duals they set
(KNOWN_ISSUES K243).

capri_mod/supply/policy.py (PolicyBlock._cap_rules_spec) calls p_dualGreening; capri_mod/supply/capri_regional_nlp.py
(CapriRegionalNLP.calibrate) fixes the rule's multiplier at it. capri_mod/feed/ration.py (Ration) calls p_ordFeed and
REQSE_M (supply.feed_ration_duals "capri"): the energy and protein values that calibrate the feeds' PMP constants.
"""
from __future__ import annotations


def p_dualGreening(D_AREA_ARAB, D_AREA_GRAS):
    r"""p_dualGreening(regions, GRAS): the permanent grassland rule's dual at the calibration point, minus the gap
    between the arable and the grassland rent (EUR/ha; the rule's multiplier its absolute value).

    CAPRI's GAMS (supply/prep_cal.gms l. 118-119):

          p_dualGreening(%regions%,GRAS)$[activeGreeningMeasures("permGras")]
            =- ABS((DATA(%regions%,"ARAB","D_AREA","Y") - DATA(%regions%,"GRAS","D_AREA","Y")));

    Departures from CAPRI: the rents CAPRI's assumed land rents (cal_land_nests.gms; the caller's); the multiplier
    fixed in the calibration's fit (CAPRI's term in GRAE's linear terms, l. 127-132, the same first-order
    condition)."""
    return -abs(D_AREA_ARAB - D_AREA_GRAS)


def p_ordFeed(feeds, FEED, FODDI):
    r"""p_ordFeed(regions, MAACT, A, FEED): the feeds whose coefficients stay free in CAPRI's calibration step, all
    others fixed at the base ration: the activity's first two marketable feeds (CAPRI's FEED order), with fodder
    (FODDI, in order) up to two where it has fewer. feeds: the activity's feeds (p_maxFeedShare non-zero); returns
    them in that order.

    CAPRI's GAMS (supply/prep_cal.gms l. 195-243):

        *
        * --- fix feed input coefficients during calibration step
        *
          v_feedInpCoeff.FX(%regions%,MAACT,A,FEED) $ ( p_maxFeedShare(%regions%,MAACT,A,FEED) AND v_actLevl.L(%regions%,MAACT,A)  )
             = v_feedInpCoeff.L(%regions%,MAACT,A,FEED);
        *
        * --- exemption: first two marketable feed input coefficients,
        *                these two are implictly determined by energy and crude protein
        *                equality restrictions
        *
           option kill=p_ordFeed;
        *
        *  --- first, only for marketable feed
        *
           LOOP(FEED $ (NOT FODDI(FEED)),
              p_ordFeed(%regions%,MAACT,A,"LEVL") $ p_maxFeedShare(%regions%,MAACT,A,FEED)
                = p_ordFeed(%regions%,MAACT,A,"LEVL") + 1;

              p_ordFeed(%regions%,MAACT,A,FEED)
                 $ (p_maxFeedShare(%regions%,MAACT,A,FEED) and (p_ordFeed(%regions%,MAACT,A,"LEVL") le 2))
                = 1;
           );
        *
        *  --- if an activity uses only fodder,
        *      add those
        *
           LOOP(FODDI,
              p_ordFeed(%regions%,MAACT,A,"LEVL") $ p_maxFeedShare(%regions%,MAACT,A,FODDI)
                = p_ordFeed(%regions%,MAACT,A,"LEVL") + 1;

              p_ordFeed(%regions%,MAACT,A,FODDI)
                 $ (p_maxFeedShare(%regions%,MAACT,A,FODDI) and (p_ordFeed(%regions%,MAACT,A,"LEVL") le 2))
                = 1;
           );


        *
        *  --- remove bounds for the first two marketable feed input
        *      coefficients
        *

           v_feedInpCoeff.LO(%regions%,MAACT,A,FEED) $ p_ordFeed(%regions%,MAACT,A,FEED)
             = 0;

           v_feedInpCoeff.UP(%regions%,MAACT,A,FEED) $ p_ordFeed(%regions%,MAACT,A,FEED)
             = -p_animReq(%regions%,MAACT,A,"DRMX")*10.*p_animProdDays(%regions%,MAACT,A)
                   /SUM(MS1 $ MAP_RR(MS1,%regions%), DATA(MS1,"DRMA",FEED,"Y"));

           option kill=p_ordFeed;

    In this project's notation: the activity's non-fodder feeds in FEED's order, the first two, then its fodders in
    FODDI's order up to two in all. Departures from CAPRI: none (the order is CAPRI's set order, sim_ini_21730's FEED
    and FODDI, capri_data/codes/capri; the loops run in it)."""
    out = [f for f in FEED if f not in FODDI and f in feeds][:2]
    return out + [f for f in FODDI if f in feeds][:max(0, 2 - len(out))]


def REQSE_M(price, content):
    r"""REQSE_.M(regions, MAACT, A, REQMSE) at the calibration point, per unit of the nutrient: with all feed
    coefficients fixed but the free ones (p_ordFeed), the requirements' duals are those that price each free feed at
    its cost (the feed PMP terms are set after this step, from v_feedInpCoeff.M: pmp_terms/define_const_pmp_param.gms l. 126-138).
    price: {feed: EUR per kg} of the free feeds (a marketable feed's price, a fodder's the dual of its balance);
    content: {nutrient: {feed: content per kg}} of the requirements present (ENNE, CRPR). Returns {nutrient: dual}, by
    least squares where the system is not square (an activity with one free feed or one requirement), else exact.

    CAPRI's GAMS (supply/supply_model.gms l. 557-578, the requirement rows):

        *
        *        --- constraint that requirement of animals must be covered by feeding
        *            equality restrictions (energy, protein)
        *
             REQSE_(RUNR,MAACT,A,REQMSE %addtimedim%) $ (  p_animReq(RUNR,MAACT,A,REQMSE %addtimedim%) $ p_technFact(RUNR,MAACT,"LEVL",A) ) ..
        *
        *                                      --- animal requirements per activity level and day
                 (v_animReq(RUNR,MAACT,A,REQMSE %addtimedim%)  $ p_trimFeed + p_animReq(RUNR,MAACT,A,REQMSE %addtimedim%) $ (Not p_trimFeed))

        $iftheni.lnf6 %ghgAbatement%==on
        *                                          -- considering a possible modification by mitigation option lowNFeed
                     * (1 + v_Miti(RUNR,MAACT,"lowNFeed","N2OEXCR")*p_ghgMiti(RUNR,MAACT,"lowNFeed","othImpact","CRPR") $ SAMEAS(REQMSE,"CRPR"))
        *                                          -- consider a reduction of energy need by option genet_eff:
                     * (1 + v_Miti(RUNR,MAACT,"genet_eff","rumFedEff")*p_ghgMiti(RUNR,MAACT,"genet_eff","othImpact",REQMSE) )
        *                                          -- consider a modification by mitigation option mlkYld
                     * (1 + v_Miti(RUNR,MAACT,"genet_yld","mlkYld")*p_ghgMiti(RUNR,MAACT,"genet_yld","othImpact",REQMSE) $ PACT_TO_Y(MAACT,"COMI"))
        $endif.lnf6
                     * p_animProdDays(RUNR,MAACT,A %addtimedim%)
        *                                      --- are covered by feeding of feedingstuff
                    -  SUM(FEED $ p_maxFeedShare(RUNR,MAACT,A,FEED %addtimedim%),
                             v_feedInpCoeff(RUNR,MAACT,A,FEED %addtimedim%)
                                * SUM(R_RAGG(RUNR,MSACT),%data%(MSACT,REQMSE,FEED,%timedim%)))

    The first-order condition of a free coefficient v_feedInpCoeff(f), interior (the objective's feed cost the price
    per kg, the rows' duals REQSE_.M per unit of the nutrient):

        price_f = sum_q REQSE_.M_q x content_q,f      (f in p_ordFeed)

    (the feed additives' terms of the rows that follow, l. 580-600, hold no feed coefficient). In this project's
    notation: lam = solve(C, p) with C[f, q] the contents and p the prices of the free feeds (two feeds, energy and
    protein: exact). Departures from CAPRI: none in the rule; the dry-matter rows (REQSN_, CAPRI's
    inequalities) are left out as CAPRI's calibration has them non-binding at the trimmed requirements (the model's
    ration widens a binding one by 1e-6, capri_mod/feed/ration.py)."""
    import numpy as np
    fs = list(price)
    qs = [q for q in content if any(abs(float(content[q].get(f, 0.0))) > 0 for f in fs)]
    if not fs or not qs:
        return {}
    C = np.array([[float(content[q].get(f, 0.0)) for q in qs] for f in fs])
    p = np.array([float(price[f]) for f in fs])
    if C.shape[0] == C.shape[1] and abs(np.linalg.det(C)) > 1e-12 * max(1.0, float(np.abs(C).max()) ** 2):
        lam = np.linalg.solve(C, p)
    else:
        lam = np.linalg.lstsq(C, p, rcond=None)[0]
    return dict(zip(qs, (float(v) for v in lam)))
