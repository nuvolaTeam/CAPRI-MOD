r"""CAPRI's priors of the manure trade among regions (fert/set_manure_trade_priors.gms; CAPRI star 3.0, %ManureTradeNEW%
on): the density family per region and manure output, its variance, and the statistics of the source year copied to
"y". CAPREG's base-year task calls it with RUNR, sourceStat "priMode" and the source year "bas" (fert/ferttrm_bas.gms
l. 113); CAPMOD's baseline and simulation call it too.

p_priorMTrade {(region, stat, fout, year): value}; the families are CAPRI's acronyms, here the strings "normDens",
"gammaDens", "spikeDens" under stat "priFamily". p_manureExportsToThirdCountries {(region, fout, year): value}.
"""
from __future__ import annotations


def p_priorMTrade_y(p_priorMTrade: dict, p_manureExportsToThirdCountries: dict, regions, nuts0, source_stat: str,
                    source_year: str) -> tuple[dict, dict]:
    r"""The manure trade's priors at "y" and the exports to third countries at "y": (p_priorMTrade's records for the
    source year and "y", p_manureExportsToThirdCountries' records at "y"). nuts0: the member states (their trade is a
    spike prior).

    CAPRI's GAMS (fert/set_manure_trade_priors.gms l. 40-131, without the error checks and displays):

        setNormPrior(%regions%,FOUT,%sourceYear%)
            = yes $ p_priorMTrade(%regions%,"sDev",FOUT,%sourceYear%);
        setGammaPrior(%regions%,FOUT,%sourceYear%)
            = no;
        setSpikePrior(%regions%,FOUT,%sourceYear%) = yes $ nuts0(%regions%);
    $ifi %baseline%_%envConst%==on_on  setSpikePrior(%regions%,FOUT,%sourceYear%) $ nuts0(%regions%) = no ;
        ...
        p_priorMTrade(%regions%,"var",FOUT,%sourceYear%)
            $ setNormPrior(%regions%,FOUT,%sourceYear%)
            = sqr(p_priorMTrade(%regions%,"sDev",FOUT,%sourceYear%));
        p_priorMTrade(%regions%,"priFamily",FOUT,%sourceYear%)
            $ setNormPrior(%regions%,FOUT,%sourceYear%)
            =   normDens;
        ... (CASE 2, gamma: setGammaPrior is empty)
        p_priorMTrade(%regions%,"priFamily",FOUT,%sourceYear%)
            $ setSpikePrior(%regions%,FOUT,%sourceYear%)
            = spikeDens;
    * --- Set mode and accuracy for current year
        p_priorMTrade(%regions%,fertDistStats,FOUT,"y")
            = p_priorMTrade(%regions%,fertDistStats,FOUT,%sourceYear%);
        p_priorMTrade(%regions%,"priMode",FOUT,"y")
            = p_priorMTrade(%regions%,"%sourceStat%",FOUT,%sourceYear%);
    *  --- Extra EU trade is just fixed to forecast
       p_manureExportsToThirdCountries(%regions%,fout,"y")
          = p_manureExportsToThirdCountries(%regions%,fout,%sourceYear%)

    The base year has %baseline% off, so the member states keep the spike prior. The source year's records are
    returned changed (var, priFamily) as CAPRI writes them there, then copied to "y"."""
    rr, n0 = set(regions), set(nuts0)
    src = {k: v for k, v in p_priorMTrade.items() if k[0] in rr and k[3] == source_year}
    fouts = sorted({k[2] for k in p_priorMTrade})
    for r in sorted(rr):
        for f in fouts:
            sdev = src.get((r, "sdev", f, source_year), 0.0)
            if sdev:                                        # CASE 1: a normal density
                src[(r, "var", f, source_year)] = sdev * sdev
                src[(r, "priFamily", f, source_year)] = "normDens"
            if r in n0:                                     # CASE 3: a spike at the mode
                src[(r, "priFamily", f, source_year)] = "spikeDens"
    out = dict(src)
    for (r, stat, f, _y), v in src.items():
        out[(r, stat, f, "y")] = v
    for r in sorted(rr):
        for f in fouts:
            mode = src.get((r, source_stat, f, source_year), 0.0)
            if mode:
                out[(r, "priMode", f, "y")] = mode
            else:
                out.pop((r, "priMode", f, "y"), None)
    third = {(r, f, "y"): v for (r, f, y), v in p_manureExportsToThirdCountries.items() if r in rr and y == source_year}
    return out, third
