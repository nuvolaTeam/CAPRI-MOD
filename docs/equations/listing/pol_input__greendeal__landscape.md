# pol_input/greendeal/landscape.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/pol_input/greendeal/landscape.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 3 quoted blocks, 0 of them equations; 3 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [54-57](#e1) | `data` | `capri_mod.supply.equations.greendeal.landscape.DATA_FALL_FLOOR` | departure |
| [54-57](#e2) | `data` | `capri_mod.supply.equations.greendeal.landscape.p_baselineDataout_UAAR` | departure |
| [75-90](#e3) | `p_DPGreeningLimits` | `capri_mod.supply.equations.greendeal.landscape.p_DPGreeningLimits_cropDiv` | departure |

<a id="e1"></a>
## data (l. 54-57)

CAPRI-MOD: `capri_mod/supply/equations/greendeal/landscape.py`, `DATA_FALL_FLOOR`: DATA(ru, "FALL", "FLOOR", SIMY): the fallow floor, the requested share over the 10% target (lndscpTarg / 10) x the member state's missing share of UAA x UAAR, plus the existing set-aside (SETF).

```gams
  data(ru,"FALL","FLOOR","%simy%") $ p_baselineDataout(ru,"","UAAR","LEVL","%simy%")
*     In a transition phase (say for 2025) we may specify targets lower thn 10%:
    = %lndscpTarg%/10*p_setAsideTarget(ru) * p_baselineDataout(ru,"","UAAR","LEVL","%simy%")
      + p_baselineDataout(ru,"","SETF","LEVL","%simy%");
```

In CAPRI-MOD's notation: F = (s / 0.10) (m / 100) UAAR + SETF (s the share, m the missing share in points). Departures from CAPRI: UAAR and SETF the model's base (CAPRI's baseline dataout; UAAR p_baselineDataout_UAAR).

Departures from CAPRI: UAAR and SETF the model's base (CAPRI's baseline dataout; UAAR p_baselineDataout_UAAR).

<a id="e2"></a>
## data (l. 54-57)

CAPRI-MOD: `capri_mod/supply/equations/greendeal/landscape.py`, `p_baselineDataout_UAAR`: p_baselineDataout(ru, "", "UAAR", "LEVL", simy): the baseline's UAAR that the landscape floor (DATA_FALL_FLOOR) and the fallow's bound under it (set_supply_bounds.py v_actLevl_up_FALL) are sized on. CAPRI reads it from its baseline run's results; here the run's base, the calibration point the baseline reproduces: the land types without slack (CAPRI's landTypesNoSlak ARAC, GRAS, FRUN, whose sum is CAPRI's UAAR) at the land market's base areas (landTypesNoSlak_base, {type: kha}); a region without land-market data takes its crops' base areas (crops_base, the activities on those land types). Returns kha.

```gams
data(ru,"FALL","FLOOR","%simy%") $ p_baselineDataout(ru,"","UAAR","LEVL","%simy%")
  = %lndscpTarg%/10*p_setAsideTarget(ru) * p_baselineDataout(ru,"","UAAR","LEVL","%simy%")
    + p_baselineDataout(ru,"","SETF","LEVL","%simy%");
```

Departures from CAPRI: the base for the baseline's result. At 2030 the land market's base areas add up to CAPRI's UAAR in all 236 regions (within 1e-11 kha); the model's own 2030 baseline (ckpt15r) reproduces them but in NL410000 (5.2 kha) and four Turkish regions (1.1-1.6 kha). Until 5 December 2026 the floor was sized on the region's land data (ARABLE + PERMANENT + GRASSLAND + FALLOW of land_availability.csv, projected), 3-4% below CAPRI's UAAR in BG010000 and AT120000 (KNOWN_ISSUES K258).

<a id="e3"></a>
## p_DPGreeningLimits (l. 75-90)

CAPRI-MOD: `capri_mod/supply/equations/greendeal/landscape.py`, `p_DPGreeningLimits_cropDiv`: p_DPGreeningLimits(RU, "cropDiv") under the fallow floor: the smaller of the limit and the Shannon index with the floor added to every group's area and to the annual area (X the groups' areas, T the annual area), so that the rising fallow land does not make the rule infeasible (the caller applies it where the floor is above 0).

```gams
p_DPGreeningLimits(RU,"cropDiv") $  (activeGreeningMeasures("cropDiv")
                                 $   data(ru,"FALL","FLOOR","%simy%"))

= min( p_DPGreeningLimits(RU,"cropDiv"),

  -sum(cropDivGrps $ SUM(cropDivGrps_mCact(cropDivGrps,annualCrops), DATA(RU,annualCrops,"LEVL","Y")),

        (SUM(cropDivGrps_mCact(cropDivGrps,annualCrops),DATA(RU,annualCrops,"LEVL","Y"))
        + data(ru,"FALL","FLOOR","%simy%"))
         /(DATA(RU,"Annc","LEVL","Y") + data(ru,"FALL","FLOOR","%simy%"))

      * LOG((SUM(cropDivGrps_mCact(cropDivGrps,annualCrops), DATA(RU,annualCrops,"LEVL","Y"))
                         + data(ru,"FALL","FLOOR","%simy%"))
         /(DATA(RU,"Annc","LEVL","Y") + data(ru,"FALL","FLOOR","%simy%")))
      ))
 ;
```

In CAPRI-MOD's notation: H0 = min(H0, - sum_g (X_g + F)/(T + F) log((X_g + F)/(T + F))). Departures from CAPRI: the groups' areas with the model's floors under the logs (the caller's), T their sum.

Departures from CAPRI: the groups' areas with the model's floors under the logs (the caller's), T their sum.
