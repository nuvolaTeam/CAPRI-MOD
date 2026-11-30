# pol_input/greendeal/organic_area.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/pol_input/greendeal/organic_area.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [176-181](#e1) | `DATA` | `capri_mod.supply.equations.greendeal.organic_area.DATA_Yild_percentageChange` | departure |

<a id="e1"></a>
## DATA (l. 176-181)

CAPRI-MOD: `capri_mod/supply/equations/greendeal/organic_area.py`, `DATA_Yild_percentageChange`: DATA(ms, organicCrops, "Yild", "percentageChange") before the target's scaling: the organic yield gap of the member state's PESETA region and the crop's product group, the Central-European (CEN) one where it has none; as a fraction (0 where neither is set; NaN is no value).

```gams
DATA(ms,organicCrops,"Yild","percentageChange")
  = sum(ms2peseta(ms,pesetaRegion),
       sum(pact2yieldGap(organicCrops,yieldGapProd), p_organicYieldGap(pesetaRegion,yieldGapProd)
                                                   + p_organicYieldGap("CEN",yieldGapProd)
                                                   $ (not p_organicYieldGap(pesetaRegion,yieldGapProd))
                                                   ))
```

Departures from CAPRI: the gap's absolute value / 100 (a fraction); the scaling with the crop's target (l. 191-193) the caller's. The factor as CAPRI's code has it. A possible CAPRI error (reported 27 November 2026, not changed): inputs/pest_cor.gms l. 215-243 calibrates the pesticides' avoided damage to 45% of this gap (p_pestiEffectsByKultur = -0.45 x gap), the part the module's yield factor carries; the comment here asks to reduce the gap by that share, which leaves 55%, while the code keeps 45%. gap_share (the setting supply.pest_organic_gap_share): "capri", x 0.45 as coded (the default); "complement", x 0.55 (asked of Bonn).
