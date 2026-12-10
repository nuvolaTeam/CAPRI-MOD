r"""CAPRI's priors of the nutrient availability factors (fert/set_nutavailfact_priors.gms; CAPRI star 3.0): the
statistics of the source year copied to "Y" and the standard deviation from the mode and the accuracy. CAPREG's
base-year task calls it with the regions RUNR, sourceStat "priMode" and the source year "BAS"
(fert/ferttrm_bas.gms l. 153); CAPMOD's baseline and simulation call it too.

p_priNutAvailFact {(region, stat, distPos, fout, year): value}; returns the records it assigns.
"""
from __future__ import annotations


def p_priNutAvailFact_y(p_priNutAvailFact: dict, regions, source_stat: str, source_year: str) -> dict:
    r"""The availability factors' priors at "Y" from the source year, and their standard deviation.

    CAPRI's GAMS (fert/set_nutavailfact_priors.gms l. 37-51, 69-76):

    p_priNutAvailFact(%regions%,"priMode",distpos,fout,"Y")
       = p_priNutAvailFact(%regions%,"%sourceStat%",distpos,fout,%sourceYear%);
    p_priNutAvailFact(%regions%,"priMin",distpos,fout,"Y") $ p_priNutAvailFact(%regions%,"priMode",distpos,fout,"Y")
       = p_priNutAvailFact(%regions%,"priMin",distpos,fout,%sourceYear%);
    p_priNutAvailFact(%regions%,"priMax",distpos,fout,"Y") $ p_priNutAvailFact(%regions%,"priMode",distpos,fout,"Y")
       = p_priNutAvailFact(%regions%,"priMax",distpos,fout,%sourceYear%);
    p_priNutAvailFact(%regions%,"accuracy",distpos,fout,"Y") $ p_priNutAvailFact(%regions%,"priMode",distpos,fout,"Y")
       = p_priNutAvailFact(%regions%,"accuracy",distpos,fout,%sourceYear%);
    p_priNutAvailFact(%regions%,"priFamily",distpos,fout,"Y") $ p_priNutAvailFact(%regions%,"priMode",distpos,fout,"Y")
       = p_priNutAvailFact(%regions%,"priFamily",distpos,fout,%sourceYear%);
    p_priNutAvailFact(%regions%,"weight",distpos,fout,"Y") $ p_priNutAvailFact(%regions%,"priMode",distpos,fout,"Y")
       = p_priNutAvailFact(%regions%,"weight",distpos,fout,%sourceYear%);
    ...
    * --- Raise an error if there is mode but no accuracy
    if(sum((%regions%,distpos,fout,ngrp) $ [         p_priNutAvailFact(%regions%,"priMode",distpos,FOUT,"Y")
                                            and (not p_priNutAvailFact(%regions%,"accuracy",distpos,FOUT,"Y"))], 1),
        ...
        abort "There is a prior mode for some nutrient availability factor, but no accuracy assigned. ..."
        );
    p_priNutAvailFact(%regions%,"sDev",distpos,FOUT,"Y") $ p_priNutAvailFact(%regions%,"priMode",distpos,FOUT,"Y")
       = p_priNutAvailFact(%regions%,"priMode",distpos,FOUT,"Y")
       / p_priNutAvailFact(%regions%,"accuracy",distpos,FOUT,"Y");

    The first statement assigns every (region, distPos, fout), so a mode absent at the source year removes the one at
    "Y"; the caller replaces the symbol's "Y" records of these regions by the result."""
    rr = set(regions)
    src = {(k[0], k[2], k[3]): v for k, v in p_priNutAvailFact.items()
           if k[0] in rr and k[1] == source_stat and k[4] == source_year and v != 0}
    out = {}
    for (r, d, f), mode in src.items():
        out[(r, "priMode", d, f, "Y")] = mode
        for stat in ("priMin", "priMax", "accuracy", "priFamily", "weight"):
            v = p_priNutAvailFact.get((r, stat, d, f, source_year), 0.0)
            if v:
                out[(r, stat, d, f, "Y")] = v
        acc = out.get((r, "accuracy", d, f, "Y"), 0.0)
        if not acc:
            raise ValueError(f"There is a prior mode for some nutrient availability factor, but no accuracy assigned: "
                             f"{(r, d, f)} (fert/set_nutavailfact_priors.gms l. 63-68)")
        out[(r, "sDev", d, f, "Y")] = mode / acc
    return out
