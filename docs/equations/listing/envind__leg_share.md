# envind/leg_share.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/leg_share.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 4 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [33-36](#e1) | `p_ghgMiti` | `capri_mod.supply.equations.leg_share.othImpact_BioFix_LegSh_full` | ported |
| [40-42](#e2) | `p_ghgMiti` | `capri_mod.supply.equations.leg_share.LegSh_costPar` | ported |
| [45-47](#e3) | `p_ghgMiti` | `capri_mod.supply.equations.leg_share.othImpact_BioFix_LegSh` | ported |
| [80-83](#e4) | `p_ghgMiti` | `capri_mod.supply.equations.leg_share.othImpact_CO2SEQ_LegSh` | ported |

<a id="e1"></a>
## p_ghgMiti (l. 33-36)

CAPRI-MOD: `capri_mod/supply/equations/leg_share.py`, `othImpact_BioFix_LegSh_full`: p_ghgMiti(RS, OFAR, LegSh, othImpact, bioFix) before its normalisation: OFAR's fixation rate with the temporary grassland's rate raised to at least 0.2 x 0.75 (a legume share of 20% at the legumes' rate) (l. 31-36).

```gams
p_ghgMiti(RS,"OFAR","LegSh","othImpact","bioFix") $ ( sum(map_rr(ms,rs),MitiTech_map(MS,"OFAR","LegSh","bioFix"))
                                                    $ sum(map_rr(ms,rs),p_nfixRate_gras(ms)) )
   =  sum(map_rr(ms,rs),max(0.2*0.75,p_nfixRate_gras(MS))  * (1.-DATA(RS,"FLEG","LEVL","BAS"))
                      + p_nitrFact("RALL","FLEG","BioFix") * (   DATA(RS,"FLEG","LEVL","BAS")));
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_ghgMiti (l. 40-42)

CAPRI-MOD: `capri_mod/supply/equations/leg_share.py`, `LegSh_costPar`: p_ghgMiti(RS, OFAR, LegSh, bioFix, mitiCostfPars) of a region: the member state's parameter on the temporary grassland part of OFAR (l. 38-42).

```gams
p_ghgMiti(RS,"OFAR","LegSh","bioFix",mitiCostfPars) $ sum(map_rr(ms,rs),MitiTech_map(MS,"OFAR","LegSh","bioFix"))
 = sum(map_rr(ms,rs),p_ghgMiti(MS,"OFAR","LegSh","bioFix",mitiCostfPars) * (1.-DATA(RS,"FLEG","LEVL","BAS")))
;
```

In CAPRI-MOD's notation: par(r) = par(m) (1 - s(r)). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e3"></a>
## p_ghgMiti (l. 45-47)

CAPRI-MOD: `capri_mod/supply/equations/leg_share.py`, `othImpact_BioFix_LegSh`: p_ghgMiti(RS, OFAR, LegSh, othImpact, BioFix): the relative change of OFAR's fixation at v = 1 (l. 44-47).

```gams
p_ghgMiti(RS,"OFAR","LegSh","othImpact","BioFix") $ ( sum(map_rr(ms,rs),MitiTech_map(MS,"OFAR","LegSh","bioFix"))
                                                    $ sum(map_rr(ms,rs),p_nitrFact(MS,"OFAR","BioFix")))
 =   p_ghgMiti(RS,"OFAR","LegSh","othImpact","BioFix") / sum(map_rr(ms,rs),p_nitrFact(MS,"OFAR","BioFix")) - 1;
```

Departures from CAPRI: none.

<a id="e4"></a>
## p_ghgMiti (l. 80-83)

CAPRI-MOD: `capri_mod/supply/equations/leg_share.py`, `othImpact_CO2SEQ_LegSh`: p_ghgMiti(RU, OFAR, LegSh, othImpact, CO2SEQ): the soil carbon of a higher legume share in temporary grassland (t CO2 per ha of OFAR at the option's full share), 0.4 t C per ha and year (Animal Change D 7.3, CAPRI's comment l. 75-78) for the share of OFAR that is temporary grassland, scaled down where the grassland's fixation rate is already above 0.05; the carbon balance's legume term (reports/calc_cbalance.gms l. 766-768; capri_mod/environmental/ carbon_balance.py), where the member state has the option.

```gams
p_ghgMiti(RU,"OFAR","LegSh","othImpact","CO2SEQ")  $ sum(map_rr(ms,ru),MitiTech_map(MS,"OFAR","LegSh","bioFix"))
   = 0.4 * 20 / Max(20,CALYEA("20%SIM%")-CALYEA("BAS")) * sum(map_rr(ms,ru),(1.-DATA(RU,"FLEG","LEVL","BAS"))
   * (max(0.75 * 0.2,p_nfixRate_gras(MS)) - p_nfixRate_gras(MS))
   / (max(0.75 * 0.2,p_nfixRate_gras(MS)) - 0.05)) * 44/12;
```

In CAPRI-MOD's notation: 0.4 x 20 / max(20, sim - BAS) x (1 - s) (max(0.15, g) - g) / (max(0.15, g) - 0.05) x 44/12, s the fodder legume share of OFAR at BAS, g the member state's grassland fixation rate. Departures from CAPRI: none.

Departures from CAPRI: none.
