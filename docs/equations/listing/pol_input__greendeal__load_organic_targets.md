# pol_input/greendeal/load_organic_targets.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/pol_input/greendeal/load_organic_targets.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 2 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [172-177](#e1) | `p_organicAreaTargetCrops` | `capri_mod.supply.equations.greendeal.load_organic_targets.p_organicTargetScale` | departure |
| [183-185](#e2) | `p_organicAreaTarget` | `capri_mod.supply.equations.greendeal.load_organic_targets.p_organicAreaTarget` | departure |

<a id="e1"></a>
## p_organicAreaTargetCrops (l. 172-177)

CAPRI-MOD: `capri_mod/supply/equations/greendeal/load_organic_targets.py`, `p_organicTargetScale`: The scaling of CAPRI's targets to the ambition, (orgTarg - 12) / (25 - 12) (orgTarg in %, here the share x 100; 12 the 2021 DG AGRI outlook, 25 the reference target), at least 0.

```gams
  p_organicAreaTargetCrops(ms, ngrp)
* scale down in case of a reduced target (for 2025-2030) in a transition phase
* NOTE: 12% was the assummption in the 2021 DG agri outlook
         = (%orgTarg%-12)/(25-12)
         * sum((geo,EUROSTAT_crops) $ (crops_to_ngrp(EUROSTAT_crops,ngrp) $ geo_to_ms(geo, ms)),
                p_organicTargetMS(geo,EUROSTAT_crops)) /100;
```

Departures from CAPRI: at least 0 (CAPRI's negative below 12%).

<a id="e2"></a>
## p_organicAreaTarget (l. 183-185)

CAPRI-MOD: `capri_mod/supply/equations/greendeal/load_organic_targets.py`, `p_organicAreaTarget`: p_organicAreaTarget(ms) and p_organicAreaTargetCrops(ms, ngrp): a target in percentage points scaled to the ambition, as a share within 0 and 1; a NUTS 2 region takes its member state's (l. 185, 188), VEGE and the organic crops not mapped to a group the UAA target (l. 187, 270-271), the others their group's (l. 266-267).

```gams
p_organicAreaTarget(ms)      = (%orgTarg%-12)/(25-12)
                             * sum( geo_to_ms(geo, ms), p_organicTargetUAA(geo)) /100;
p_organicAreaTarget(srnuts2) = sum(ms $ map_rr(ms,srnuts2), p_organicAreaTarget(ms));
```

Departures from CAPRI: held within 0 and 1; VEGE takes the UAA target even where its group has one (CAPRI's only where it has none, l. 187; organic_ngrp_class).
