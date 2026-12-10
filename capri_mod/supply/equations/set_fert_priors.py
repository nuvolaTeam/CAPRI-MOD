r"""CAPRI's priors of the inner fertiliser distribution model (supply/set_fert_priors.gms, star 3.0): the gamma
priors' parameters and the beta densities of the "regulations".

capri_mod/fert/inner_fert_dist.py (gamma_params, beta_regulation) and capri_mod/supply/fertilisation.py call these.
p_priFertDist_y is the part the estimation model m_fertDist reads (l. 59-258): the source year's mode copied to "y",
the accuracy, family and maximum, the gamma parameters; CAPREG's base-year task calls the file with RUNR, sourceStat
"priMode" and source year "BAS" (fert/ferttrm_bas.gms l. 202). The regulations' mode share (0.75 of the maximum, l. 297-299) and accuracy (0.25, l. 303-306; 10 for limCres, l.
320-323) are the parameters FERT_REGU_MODE_SHARE and FERT_REGU_ACCURACY (data read). The gamma prior of the regional
NLP is supply_model/inner_fert.py's gamma_prior (the normalised form).
"""
from __future__ import annotations

from math import sqrt


def p_priFertDist_var(priMode, accuracy):
    r"""p_priFertDist(regions, "var", distpos, fnut, ngrp, "y"): the gamma prior's variance, (mode / accuracy)^2.

    CAPRI's GAMS (supply/set_fert_priors.gms l. 242-244):

        p_priFertDist(%regions%,"var",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
            =   sqr(p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
                   /p_priFertDist(%regions%,"accuracy",distpos,fnut,ngrp,"y") );

    Departures from CAPRI: none."""
    return (priMode / accuracy) ** 2


def p_priFertDist_beta(priMode, var):
    r"""p_priFertDist(regions, "beta", ...): the gamma prior's rate, (mode + sqrt(mode^2 + 4 var)) / (2 var).

    CAPRI's GAMS (supply/set_fert_priors.gms l. 247-251):

        p_priFertDist(%regions%,"beta",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
            =   1/(2*p_priFertDist(%regions%,"var",distpos,fnut,ngrp,"y"))
            *[ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
              + sqrt(   sqr(p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y"))
                      + 4*p_priFertDist(%regions%,"var",distpos,fnut,ngrp,"y") ) ];

    Departures from CAPRI: (m + sqrt) / (2 var) (CAPRI's 1 / (2 var) x (m + sqrt): the same value up to rounding)."""
    return (priMode + sqrt(priMode * priMode + 4.0 * var)) / (2.0 * var)


def p_priFertDist_alpha(beta, var):
    r"""p_priFertDist(regions, "alpha", ...): the gamma prior's shape, beta^2 var.

    CAPRI's GAMS (supply/set_fert_priors.gms l. 254-256):

        p_priFertDist(%regions%,"alpha",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
            =   sqr(p_priFertDist(%regions%,"beta",distpos,fnut,ngrp,"y"))
              *     p_priFertDist(%regions%,"var",distpos,fnut,ngrp,"y");

    Departures from CAPRI: none."""
    return beta * beta * var


def p_priFertDistRegu_beta1(mode_over_max, accuracy):
    r"""p_priFertDistRegu(fertDistRegulation, regions, "beta1", fnut, ngrp, "y"): the regulation density's first
    parameter, mode / max x accuracy + 1 (mode_over_max: the mode as a share of the maximum, per ha with
    %priModePerHa% on, on totals otherwise, l. 349-353).

    CAPRI's GAMS (supply/set_fert_priors.gms l. 328-332):

        p_priFertDistRegu(fertDistRegulation,%regions%,"beta1",fnut,ngrp,"y")
            $ p_priFertDistRegu(fertDistRegulation,%regions%,"priModePerHa",fnut,ngrp,"y")
            =   p_priFertDistRegu(fertDistRegulation,%regions%,"priModePerHa",fnut,ngrp,"y")
            /   p_priFertDistRegu(fertDistRegulation,%regions%,"priMaxPerHa",fnut,ngrp,"y")
            *   p_priFertDistRegu(fertDistRegulation,%regions%,"accuracy",fnut,ngrp,"y")+1;

    Departures from CAPRI: the ratio mode / max given (its mode share; the same value)."""
    return mode_over_max * accuracy + 1.0


def p_priFertDistRegu_beta2(accuracy, beta1):
    r"""p_priFertDistRegu(fertDistRegulation, regions, "beta2", fnut, ngrp, "y"): accuracy + 2 - beta1 (l. 356-359 the
    same without %priModePerHa%).

    CAPRI's GAMS (supply/set_fert_priors.gms l. 335-338):

        p_priFertDistRegu(fertDistRegulation,%regions%,"beta2",fnut,ngrp,"y")
            $ p_priFertDistRegu(fertDistRegulation,%regions%,"priModePerHa",fnut,ngrp,"y")
            =   (p_priFertDistRegu(fertDistRegulation,%regions%,"accuracy",fnut,ngrp,"y") + 2)
            -   p_priFertDistRegu(fertDistRegulation,%regions%,"beta1",fnut,ngrp,"y");

    Departures from CAPRI: none."""
    return accuracy + 2.0 - beta1


def v_fertDistPartialSlack_bound(priMode, listed, extra, tiny):
    r"""The bound of v_fertDistPartialSlack(regions, fnut, ngrp, distpos) in a region of CAPRI's Green Deal group
    (curNuts2, the caller's condition): a flow with a prior mode below 5e-3 t (tiny, fertiliser.partial_slack_tiny_t)
    or of a listed (region, group) pair (listed, extraSlackRegion_to_ngrp) has its slack within +-(its prior mode +
    0.1 t for the listed pairs: extra, fertiliser.partial_slack_listed_add_t); None for the others and for a flow
    without a prior mode (fixed at 0, l. 668: no slack).

    Units: priMode is in t, as v_fertDist (reports/fert_dist_results.gms l. 389 rescales v_fertDist "from tons to
    1000t"; priMode = priModePerHa, kg/ha, x the group's level, 1000 ha, set_fert_priors.gms l. 211-219), so CAPRI's
    5e-3 is 5 kg and its 0.1 is 0.1 t (until 28 November 2026 the settings had them as 1000 t, KNOWN_ISSUES K218).

    CAPRI's GAMS (supply/set_fert_priors.gms l. 773-782):

        v_fertDistPartialSlack.lo(%regions%,fnut,ngrp,distpos) $ [ p_priFertDist(%regions%,"priMode",distPos,fnut,ngrp,"Y")
                                                                 $ curNuts2(%regions%)
                                                                 $ (   (p_priFertDist(%regions%,"priMode",distPos,fnut,ngrp,"Y") lt 5e-3)
                                                                    or extraSlackRegion_to_ngrp(%regions%,ngrp) ) ]
          = -1.*p_priFertDist(%regions%,"priMode",distPos,fnut,ngrp,"Y") -.1 $ extraSlackRegion_to_ngrp(%regions%,ngrp);
        v_fertDistPartialSlack.up(%regions%,fnut,ngrp,distpos) $ [ p_priFertDist(%regions%,"priMode",distPos,fnut,ngrp,"Y")
                                                                 $ curNuts2(%regions%)
                                                                 $ (   (p_priFertDist(%regions%,"priMode",distPos,fnut,ngrp,"Y") lt 5e-3)
                                                                    or extraSlackRegion_to_ngrp(%regions%,ngrp) ) ]
          = 1.*p_priFertDist(%regions%,"priMode",distPos,fnut,ngrp,"Y") + .1 $ extraSlackRegion_to_ngrp(%regions%,ngrp);

    Departures from CAPRI: none (the one bound serves both sides, -bound and +bound, as CAPRI's lo and up)."""
    m = float(priMode)
    if m == 0.0 or not (m < tiny or listed):
        return None
    return m + (extra if listed else 0.0)


def p_priFertDist_normBeta(accuracy):
    r"""p_priFertDist(regions, "normBeta", ...): the normalised gamma prior's rate (mode 1).

    CAPRI's GAMS (supply/set_fert_priors.gms l. 230-232):

        p_priFertDist(%regions%,"normBeta",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
            =   sqr(p_priFertDist(%regions%,"accuracy",distpos,fnut,ngrp,"y")) / 2
            * [ 1 + sqrt(1 + 4/sqr(p_priFertDist(%regions%,"accuracy",distpos,fnut,ngrp,"y")) )];

    Departures from CAPRI: none."""
    return accuracy * accuracy / 2.0 * (1.0 + sqrt(1.0 + 4.0 / (accuracy * accuracy)))


def p_priFertDist_normAlpha(normBeta, accuracy):
    r"""p_priFertDist(regions, "normAlpha", ...): the normalised gamma prior's shape.

    CAPRI's GAMS (supply/set_fert_priors.gms l. 234-236):

        p_priFertDist(%regions%,"normAlpha",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
            =   sqr(p_priFertDist(%regions%,"normBeta",distpos,fnut,ngrp,"y"))
              / sqr(p_priFertDist(%regions%,"accuracy",distpos,fnut,ngrp,"y"));

    Departures from CAPRI: none."""
    return normBeta * normBeta / (accuracy * accuracy)


def p_priFertDist_y(p_priFertDist: dict, DATA: dict, regions, source_stat: str, source_year: str, CACT_TO_NGRP: dict,
                    PERM_NGRP) -> dict:
    r"""The distribution's priors at "y" from the source year (the mode, the mode per ha, the accuracy, the family, the
    maximum), with the gamma parameters.

    CAPRI's GAMS (supply/set_fert_priors.gms l. 59-95, the checks l. 103-160 as errors, l. 197-258):

    p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
        = p_priFertDist(%regions%,"%sourceStat%",distpos,fnut,ngrp,%sourceYear%);
    p_priFertDist(%regions%,"priModePerHa",distpos,fnut,ngrp,"y")
        = p_priFertDist(%regions%,"%sourceStat%perHa",distpos,fnut,ngrp,%sourceYear%);
    * --- Ensure that there are no crop residues to permanent crops, PERM_NGRP
    p_priFertDist(%regions%,"priMode","cres",fnut,PERM_NGRP,"y") = 0;
    p_priFertDist(%regions%,"priModeperHa","cres",fnut,PERM_NGRP,"y") = 0;
    * --- Delete priors if there are no receiving crops
    loop(%regions%,
        loop(fnut,
            loop(ngrp $ sum(distPos, p_priFertDist(%regions%,"priMode",distPos,fnut,ngrp,"y")),
                if(sum(CACT_TO_NGRP(MCACT,NGRP), DATA(%regions%,MCACT,"LEVL","Y")*DATA(%regions%,MCACT,fnut,"Y")) eq 0,
                    ...
                    p_priFertDist(%regions%,"priMode",distPos,fnut,ngrp,"y") = 0;
                    p_priFertDist(%regions%,"priModePerHa",distPos,fnut,ngrp,"y") = 0;
                );
            );
        );
    );
    * --- Read accuracy for the loaded priors
    p_priFertDist(%regions%,"accuracy",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
        = p_priFertDist(%regions%,"accuracy",distpos,fnut,ngrp,%sourceYear%);
    * --- Read prior family for the loaded priors
    p_priFertDist(%regions%,"priFamily",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
        = p_priFertDist(%regions%,"priFamily",distpos,fnut,ngrp,%sourceYear%);
    * --- Read prior max for the loaded priors
    p_priFertDist(%regions%,"priMax",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
        = p_priFertDist(%regions%,"priMax",distpos,fnut,ngrp,%sourceYear%);
    ...
    p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priModePerHa",distpos,fnut,ngrp,"y")
        = p_priFertDist(%regions%,"priModePerHa",distpos,fnut,ngrp,"y")
        * SUM(CACT_TO_NGRP(MCACT,NGRP), data(%regions%,mcact,"levl","Y"));
    ...
    p_priFertDist(%regions%,"normMode",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y") = 1;
    p_priFertDist(%regions%,"normBeta",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
        =   sqr(p_priFertDist(%regions%,"accuracy",distpos,fnut,ngrp,"y")) / 2
        * [ 1 + sqrt(1 + 4/sqr(p_priFertDist(%regions%,"accuracy",distpos,fnut,ngrp,"y")) )];
    p_priFertDist(%regions%,"normAlpha",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
        =   sqr(p_priFertDist(%regions%,"normBeta",distpos,fnut,ngrp,"y"))
          / sqr(p_priFertDist(%regions%,"accuracy",distpos,fnut,ngrp,"y"));
    p_priFertDist(%regions%,"var",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
        =   sqr(p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
               /p_priFertDist(%regions%,"accuracy",distpos,fnut,ngrp,"y") );
    p_priFertDist(%regions%,"beta",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
        =   1/(2*p_priFertDist(%regions%,"var",distpos,fnut,ngrp,"y"))
        *[ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
          + sqrt(   sqr(p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y"))
                  + 4*p_priFertDist(%regions%,"var",distpos,fnut,ngrp,"y") ) ];
    p_priFertDist(%regions%,"alpha",distpos,fnut,ngrp,"y") $ p_priFertDist(%regions%,"priMode",distpos,fnut,ngrp,"y")
        =   sqr(p_priFertDist(%regions%,"beta",distpos,fnut,ngrp,"y"))
          *     p_priFertDist(%regions%,"var",distpos,fnut,ngrp,"y");

    The first two statements assign every key of the regions (a mode absent at the source year leaves none at "y");
    the caller replaces the symbol's "y" records of these regions by the result. The labels "y" and "Y" are the same
    to GAMS; the result uses "Y"."""
    rr, perm = set(regions), set(PERM_NGRP)
    out = {}
    for k, v in p_priFertDist.items():
        r, stat, d, f, g, y = k
        if r not in rr or y != source_year or not v:
            continue
        if stat == source_stat:
            out[(r, "priMode", d, f, g, "Y")] = v
        elif stat == source_stat + "PerHa":
            out[(r, "priModePerHa", d, f, g, "Y")] = v
    for k in [k for k in out if k[2] == "CRES" and k[4] in perm]:
        del out[k]
    for (r, f, g) in sorted({(k[0], k[3], k[4]) for k in out if k[1] == "priMode"}):
        if sum(DATA.get((r, c, "LEVL"), 0.0) * DATA.get((r, c, f), 0.0) for c in CACT_TO_NGRP.get(g, ())) == 0:
            for k in [k for k in out if (k[0], k[3], k[4]) == (r, f, g)]:
                del out[k]
    modes = [k for k in out if k[1] == "priMode"]
    for k in modes:
        r, _s, d, f, g, _y = k
        for stat in ("accuracy", "priFamily", "priMax"):
            v = p_priFertDist.get((r, stat, d, f, g, source_year), 0.0)
            if v:
                out[(r, stat, d, f, g, "Y")] = v
        per_ha = out.get((r, "priModePerHa", d, f, g, "Y"), 0.0)
        if per_ha:
            out[k] = per_ha * sum(DATA.get((r, c, "LEVL"), 0.0) for c in CACT_TO_NGRP.get(g, ()))
        acc = out.get((r, "accuracy", d, f, g, "Y"), 0.0)
        if not acc:
            raise ValueError(f"There is a prior mode for some nutrient flow, but no accuracy assigned: {k} "
                             "(supply/set_fert_priors.gms l. 197-202)")
        mode = out[k]
        norm_beta = p_priFertDist_normBeta(acc)
        var = p_priFertDist_var(mode, acc)
        beta = p_priFertDist_beta(mode, var)
        out[(r, "normMode", d, f, g, "Y")] = 1.0
        out[(r, "normBeta", d, f, g, "Y")] = norm_beta
        out[(r, "normAlpha", d, f, g, "Y")] = p_priFertDist_normAlpha(norm_beta, acc)
        out[(r, "var", d, f, g, "Y")] = var
        out[(r, "beta", d, f, g, "Y")] = beta
        out[(r, "alpha", d, f, g, "Y")] = p_priFertDist_alpha(beta, var)
    return out
