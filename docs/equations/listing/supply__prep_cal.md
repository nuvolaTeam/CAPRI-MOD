# supply/prep_cal.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/supply/prep_cal.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [118-119](#e1) | `p_dualGreening` | `capri_mod.supply.equations.prep_cal.p_dualGreening` | departure |

<a id="e1"></a>
## p_dualGreening (l. 118-119)

CAPRI-MOD: `capri_mod/supply/equations/prep_cal.py`, `p_dualGreening`: p_dualGreening(regions, GRAS): the permanent grassland rule's dual at the calibration point, minus the gap between the arable and the grassland rent (EUR/ha; the rule's multiplier its absolute value).

```gams
p_dualGreening(%regions%,GRAS)$[activeGreeningMeasures("permGras")]
  =- ABS((DATA(%regions%,"ARAB","D_AREA","Y") - DATA(%regions%,"GRAS","D_AREA","Y")));
```

Departures from CAPRI: the rents CAPRI's assumed land rents (cal_land_nests.gms; the caller's); the multiplier fixed in the calibration's fit (CAPRI's term in GRAE's linear terms, l. 127-132, the same first-order condition).
