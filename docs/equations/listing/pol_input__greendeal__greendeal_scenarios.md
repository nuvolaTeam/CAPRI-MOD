# pol_input/greendeal/greendeal_scenarios.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/pol_input/greendeal/greendeal_scenarios.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [120-123](#e1) | `p_baselineDataout_UAAR` | `capri_mod.supply.equations.greendeal.landscape.p_baselineDataout_UAAR` | departure |

<a id="e1"></a>
## p_baselineDataout_UAAR (l. 120-123)

CAPRI-MOD: `capri_mod/supply/equations/greendeal/landscape.py`, `p_baselineDataout_UAAR`: p_baselineDataout(ru, "", "UAAR", "LEVL", simy): the baseline's UAAR that the landscape floor (DATA_FALL_FLOOR) and the fallow's bound under it (set_supply_bounds.py v_actLevl_up_FALL) are sized on. CAPRI reads it from its baseline run's results; here the run's base, the calibration point the baseline reproduces: the land types without slack (CAPRI's landTypesNoSlak ARAC, GRAS, FRUN, whose sum is CAPRI's UAAR) at the land market's base areas (landTypesNoSlak_base, {type: kha}); a region without land-market data takes its crops' base areas (crops_base, the activities on those land types). Returns kha.

```gams
parameter p_baselineDataout(rall, dim5_filt, cols, rows_filt, year_filt) "Baseline parameter for Greendeal policy definition";
option kill = p_baselineDataout;
execute_load "%results_out%\capmod\%baselineScen%.gdx", p_baselineDataout=DATAOUT;
```

Departures from CAPRI: the base for the baseline's result. At 2030 the land market's base areas add up to CAPRI's UAAR in all 236 regions (within 1e-11 kha); the model's own 2030 baseline (ckpt15r) reproduces them but in NL410000 (5.2 kha) and four Turkish regions (1.1-1.6 kha). Until 5 December 2026 the floor was sized on the region's land data (ARABLE + PERMANENT + GRASSLAND + FALLOW of land_availability.csv, projected), 3-4% below CAPRI's UAAR in BG010000 and AT120000 (KNOWN_ISSUES K258).
