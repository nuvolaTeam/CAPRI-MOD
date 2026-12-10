r"""CAPRI's priors of the fertiliser distribution (supply/set_fert_priors.gms; CAPRI star 3.0), the part the estimation
model m_fertDist reads: the source year's mode copied to "y" (no residues to permanent groups, no prior where the group
needs nothing), the accuracy, family and maximum, the normalised gamma density's parameters and the plain one's. The
beta densities of the regulations, the inner model's starts and bounds (l. 263 on) belong to the inner model that
CAPMOD solves, not to the estimation. CAPREG's base-year task calls the file with RUNR, sourceStat "priMode" and the
source year "BAS" (fert/ferttrm_bas.gms l. 202); its workStep is "Build database", so the assertion that priMode has a
priModePerHa (l. 166-186, $iftheni.database) is not compiled, and the base year's files hold no priModePerHa at "BAS":
the mode stays the source year's (the re-computation per ha, l. 208-221, needs priModePerHa).

p_priFertDist {(region, stat, distPos, fnut, ngrp, year): value}; DATA {(region, column, row): value} at "Y";
CACT_TO_NGRP {ngrp: crops}; returns the records at "y" it assigns.
"""
from __future__ import annotations

import math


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
        norm_beta = acc * acc / 2.0 * (1.0 + math.sqrt(1.0 + 4.0 / (acc * acc)))
        var = (mode / acc) ** 2
        beta = 1.0 / (2.0 * var) * (mode + math.sqrt(mode * mode + 4.0 * var))
        out[(r, "normMode", d, f, g, "Y")] = 1.0
        out[(r, "normBeta", d, f, g, "Y")] = norm_beta
        out[(r, "normAlpha", d, f, g, "Y")] = norm_beta * norm_beta / (acc * acc)
        out[(r, "var", d, f, g, "Y")] = var
        out[(r, "beta", d, f, g, "Y")] = beta
        out[(r, "alpha", d, f, g, "Y")] = beta * beta * var
    return out
