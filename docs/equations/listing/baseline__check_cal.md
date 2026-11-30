# baseline/check_cal.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/baseline/check_cal.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [36-45](#e1) | `check_cal_pestiCaliProblems` | `capri_mod.supply.equations.pesti_test.check_cal_pestiCaliProblems` | ported |

<a id="e1"></a>
## check_cal_pestiCaliProblems (l. 36-45)

CAPRI-MOD: `capri_mod/supply/equations/pesti_test.py`, `check_cal_pestiCaliProblems`: The calibration's check of the yield factors: the crop-technologies whose yield factor is off 1 by more than 1e-4 at the calibrated model's base point, reported as a warning (CAPRI displays them and goes on).

```gams
* --- If disaggregate pesticides are active test if pmp step 1 gave as expected all v_yldPestFac close to 1
*
$iftheni.pes39 %pest_disagg%==on
  option kill = pestiCaliProblems_map;
  pestiCaliProblems_map(runr,mCACT,A) $ (abs(v_yldPestFac.l(runr,MCACT,A)-1) gt 1e-4) = yes;
  if(card(pestiCaliProblems_map),
     display "#####  WARNING: Pesticide calibration had problem cases in %system.fn%, line %system.incline%. #####";
     display "#####  Inspect listing from pmp step 1 model m_capmod and perhaps an earlier warning from cal_pesti.gms  #####";
     display "#####  Problem cases identified:",pestiCaliProblems_map ;
    );
```

In CAPRI-MOD's notation: v_yldPestFac {(crop, technology): y}; returns the sorted keys with |y - 1| > 1e-4 (pestiCaliProblems_map). Departures from CAPRI: none.

Departures from CAPRI: none.
