# capmod/price_forecast.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/capmod/price_forecast.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 10 quoted blocks, 0 of them equations; 8 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [81-91](#e1) | `p_itemsInIters` | `capri_mod.coupling.equations.price_forecast.p_itemsInIters_UVAG` | departure |
| [103-116](#e2) | `p_iterChg` | `capri_mod.coupling.equations.price_forecast.p_iterChg_UVAG` | departure |
| [103-123](#e3) | `p_iterChg` | `capri_mod.coupling.equations.price_forecast.p_iterChg` | departure |
| [127-141](#e4) | `p_iterChg` | `capri_mod.coupling.equations.price_forecast.p_iterChg_quantity` | departure |
| [317-318](#e5) | `p_iterChg` | `capri_mod.coupling.equations.price_forecast.p_iterChg_NO000000` | ported |
| [345-346](#e6) | `p_iterChg` | `capri_mod.coupling.equations.price_forecast.p_iterChg_TOT_MAX` | departure |
| [354-355](#e7) | `p_iterChg` | `capri_mod.coupling.equations.price_forecast.p_iterChg_TOT` | departure |
| [370-371](#e8) | `p_iterChg` | `capri_mod.coupling.equations.price_forecast.p_iterChg_TOT_MAX_CUR` | departure |
| [374](#e9) | `p_iterChg_TOT_MAX_CUR_ghgAbatement` | `capri_mod.coupling.equations.price_forecast.p_iterChg_TOT_MAX_CUR_ghgAbatement` | ported |
| [376-383](#e10) | `if` | `capri_mod.coupling.equations.price_forecast.DATA_UVAG_forecast` | departure |

<a id="e1"></a>
## p_itemsInIters (l. 81-91)

CAPRI-MOD: `capri_mod/coupling/equations/price_forecast.py`, `p_itemsInIters_UVAG`: p_itemsInIters(REGAGGU, "UVAG", IOE, STEP): an aggregate's price, its members' prices weighted by their first step's production, over the members producing now and more than 10 x p_minAbsProdIterChg in the first step (sequences over the members in the same order; UVAG None where a member has no price); None without weight.

```gams
    p_itemsInIters(REGAGGU,"uvag",IOE,STEP)
      = SUM(MAP_RR(REGAGGU,MS) $ (     p_itemsInIters(MS,"grof",IOE,STEP)
                                    $ (p_itemsInIters(MS,"grof",IOE,"S1") gt p_minAbsProdIterChg * 10 )),
                p_itemsInIters(MS,"grof",IOE,"S1"));
*
*   --- Second step: value divivded by aggregated selling/budying quantities
*
    p_itemsInIters(REGAGGU,"UVAG",IOE,STEP) $ p_itemsInIters(REGAGGU,"UVAG",IOE,STEP)
      = SUM(MAP_RR(REGAGGU,MS) $ (     p_itemsInIters(MS,"UVAG",IOE,STEP)
                                    $ (p_itemsInIters(MS,"grof",IOE,"S1") gt p_minAbsProdIterChg * 10)),
          p_itemsInIters(MS,"grof",IOE,"S1")*p_itemsInIters(MS,"UVAG",IOE,STEP))/p_itemsInIters(REGAGGU,"UVAG",IOE,STEP);
```

In CAPRI-MOD's notation: P_A = sum_m q1_m P_m / sum_m q1_m. Departures from CAPRI: the members with a price and production now in both sums (CAPRI's weight sum asks for production, the value sum for a price; the members with production have a price in the model).

Departures from CAPRI: the members with a price and production now in both sums (CAPRI's weight sum asks for production, the value sum for a price; the members with production have a price in the model).

<a id="e2"></a>
## p_iterChg (l. 103-116)

CAPRI-MOD: `capri_mod/coupling/equations/price_forecast.py`, `p_iterChg_UVAG`: p_iterChg(REGAGG, IOE, STEP) of an aggregate's price: the change where both prices are set, the aggregate produces more than 10 x p_minAbsProdIterChg (grof, the sum of its members', l. 93) and the price moved by more than p_minAbsPriceIterChg; None otherwise.

```gams
    p_iterChg(REGAGG,IOE,STEP) $ (
                                    p_itemsInIters(REGAGG,"UVAG",IOE,STEP)
                                  $ (   p_itemsInIters(REGAGG,"UVAG",IOE,STEP-1) $ (step.pos GT 1)
                                      + p_itemsInIters(REGAGG,"UVAG",IOE,"TRD")  $ (step.pos EQ 1))
*                                          changes are only taken into account if the total quantities
*                                          are 10 times above the change threshold:
                                  $  (    (p_itemsInIters(REGAGG,"grof",IOE,STEP) GT p_minAbsProdIterChg*10)
                                       or (p_itemsInIters(REGAGG,"Prod",IOE,STEP) gt p_minAbsFeedIterChg*10)
                                     )
                                  $  ( ABS(   p_itemsInIters(REGAGG,"UVAG",IOE,STEP)
                                            - p_itemsInIters(REGAGG,"UVAG",IOE,STEP-1) $ (step.pos GT 1)
                                            - p_itemsInIters(REGAGG,"UVAG",IOE,"TRD")  $ (step.pos EQ 1)
                                            ) GT p_minAbsPriceIterChg)
                                  )
```

Departures from CAPRI: the first step not compared with TRD (the first step has no change, the caller's); the condition on "Prod" above 10 x p_minAbsFeedIterChg (a feed's own production) left out.

<a id="e3"></a>
## p_iterChg (l. 103-123)

CAPRI-MOD: `capri_mod/coupling/equations/price_forecast.py`, `p_iterChg`: p_iterChg(R, row, STEP): an item's relative change against the step before, % (0 where both are 0).

```gams
    p_iterChg(REGAGG,IOE,STEP) $ (
                                    p_itemsInIters(REGAGG,"UVAG",IOE,STEP)
                                  $ (   p_itemsInIters(REGAGG,"UVAG",IOE,STEP-1) $ (step.pos GT 1)
                                      + p_itemsInIters(REGAGG,"UVAG",IOE,"TRD")  $ (step.pos EQ 1))
*                                          changes are only taken into account if the total quantities
*                                          are 10 times above the change threshold:
                                  $  (    (p_itemsInIters(REGAGG,"grof",IOE,STEP) GT p_minAbsProdIterChg*10)
                                       or (p_itemsInIters(REGAGG,"Prod",IOE,STEP) gt p_minAbsFeedIterChg*10)
                                     )
                                  $  ( ABS(   p_itemsInIters(REGAGG,"UVAG",IOE,STEP)
                                            - p_itemsInIters(REGAGG,"UVAG",IOE,STEP-1) $ (step.pos GT 1)
                                            - p_itemsInIters(REGAGG,"UVAG",IOE,"TRD")  $ (step.pos EQ 1)
                                            ) GT p_minAbsPriceIterChg)
                                  )

       = 2*(ABS(  p_itemsInIters(REGAGG,"UVAG",IOE,STEP)
                - p_itemsInIters(REGAGG,"UVAG",IOE,STEP-1) $ (step.pos GT 1)
                - p_itemsInIters(REGAGG,"UVAG",IOE,"TRD") $ (step.pos EQ 1))
           /ABS(  p_itemsInIters(REGAGG,"UVAG",IOE,STEP)
                + p_itemsInIters(REGAGG,"UVAG",IOE,STEP-1) $ (step.pos GT 1)
                + p_itemsInIters(REGAGG,"UVAG",IOE,"TRD") $ (step.pos EQ 1))) * 100.;
```

In CAPRI-MOD's notation: c = 200 |x1 - x0| / |x1 + x0|. Departures from CAPRI: 200 x a / b (CAPRI's 2 (a / b) x 100: the same value up to rounding); the absolute value of the sum also for production and feed (CAPRI's without it, l. 139, 159: their quantities are positive).

Departures from CAPRI: 200 x a / b (CAPRI's 2 (a / b) x 100: the same value up to rounding); the absolute value of the sum also for production and feed (CAPRI's without it, l. 139, 159: their quantities are positive).

<a id="e4"></a>
## p_iterChg (l. 127-141)

CAPRI-MOD: `capri_mod/coupling/equations/price_forecast.py`, `p_iterChg_quantity`: p_iterChg(MS, row, STEP) of a member state's production (OM_OUTPUT) or feed use (FEED, without straw; fodder set to 0, l. 145, by the caller's items): the larger of the row's change so far and this one, where both quantities are set and they moved by more than the threshold (p_minAbsProdIterChg, p_minAbsFeedIterChg); None otherwise.

```gams
p_iterChg(MS,OM_OUTPUT,STEP) $ (
                                 p_itemsInIters(MS,"grof",OM_OUTPUT,STEP)
                                 $ (  p_itemsInIters(MS,"grof",OM_OUTPUT,STEP-1)  $ (step.pos GT 1)
                                    + p_itemsInIters(MS,"grof",OM_OUTPUT,"TRD")   $ (step.pos EQ 1))
                                 $ (abs(   p_itemsInIters(MS,"grof",OM_OUTPUT,STEP)
                                         - p_itemsInIters(MS,"grof",OM_OUTPUT,STEP-1) $ (step.pos GT 1)
                                         - p_itemsInIters(MS,"grof",OM_OUTPUT,"TRD")  $ (step.pos EQ 1)
                                         ) GT p_minAbsProdIterChg) )
   = MAX(p_iterChg(MS,OM_OUTPUT,STEP),
        2*ABS(p_itemsInIters(MS,"grof",OM_OUTPUT,STEP)
               - p_itemsInIters(MS,"grof",OM_OUTPUT,STEP-1) $ (step.pos GT 1)
               - p_itemsInIters(MS,"grof",OM_OUTPUT,"TRD") $ (step.pos EQ 1))
            /(   p_itemsInIters(MS,"grof",OM_OUTPUT,STEP)
               + p_itemsInIters(MS,"grof",OM_OUTPUT,STEP-1) $ (step.pos GT 1)
               + p_itemsInIters(MS,"grof",OM_OUTPUT,"TRD") $ (step.pos EQ 1)) * 100.);
```

Departures from CAPRI: the first step not compared with TRD (the caller's); the feeds are the traded bulks (FEED_TRD, the model's items: fodder and straw out).

<a id="e5"></a>
## p_iterChg (l. 317-318)

CAPRI-MOD: `capri_mod/coupling/equations/price_forecast.py`, `p_iterChg_NO000000`: p_iterChg("NO000000", ROWS, STEP) = 0 from the 15th step (Turkey's the same): whether the member state's changes are dropped at the step.

```gams
p_iterChg("NO000000",ROWS,STEP) $ (ORD(step) ge 15) = 0;
p_iterChg("TUR",ROWS,STEP)      $ (ORD(step) ge 15) = 0;
```

Departures from CAPRI: none (the step from which, 15, the caller's setting).

<a id="e6"></a>
## p_iterChg (l. 345-346)

CAPRI-MOD: `capri_mod/coupling/equations/price_forecast.py`, `p_iterChg_TOT_MAX`: p_iterChg("TOT", "MAX", STEP): the step's largest change over the rows without the young animals (and without manure, which the model's rows do not have), at least 1 at the first step.

```gams
p_iterChg("TOT","MAX",STEP) $ (NOT CARD(REGAGG))   = SMAX(MS,p_iterChg(MS,"MAX",STEP));
p_iterChg("TOT","MAX",STEP) $ CARD(REGAGG)         = SMAX(REGAGG,p_iterChg(REGAGG,"MAX",STEP));
```

Departures from CAPRI: the largest over the rows' largest (p_iterChg_TOT; the same value).

<a id="e7"></a>
## p_iterChg (l. 354-355)

CAPRI-MOD: `capri_mod/coupling/equations/price_forecast.py`, `p_iterChg_TOT`: p_iterChg("TOT", ROWS, STEP): a row's largest change over the member states and aggregates (the aggregates' own and their members', l. 321), 0 where none has one.

```gams
p_iterChg("TOT",ROWS,STEP)  $ (NOT CARD(REGAGG))   = SMAX(MS,    p_iterChg(MS,    ROWS,STEP));
p_iterChg("TOT",ROWS,STEP)  $ (CARD(REGAGG))       = SMAX(REGAGG,p_iterChg(REGAGG,ROWS,STEP));
```

Departures from CAPRI: the largest over all regions at once (CAPRI's over the aggregates, each the larger of its own and its members' l. 321: the same largest).

<a id="e8"></a>
## p_iterChg (l. 370-371)

CAPRI-MOD: `capri_mod/coupling/equations/price_forecast.py`, `p_iterChg_TOT_MAX_CUR`: p_iterChg("TOT", "MAX", "CUR"): the step's largest change where more than two rows changed by more than p_minIterChg, else 0 (the loop goes on while it exceeds p_minIterChg, capmod.gms l. 1369); the first step always goes on.

```gams
p_iterChg("TOT","MAX","CUR") $ (step.pos GT 1)
    = p_iterChg("TOT","MAX",STEP) $ (SUM(ROWS $ (p_iterChg("TOT",ROWS,STEP) gt p_minIterChg),1) GT 2);
```

Departures from CAPRI: the first step's value its maximum (CAPRI leaves CUR as it was, the loop's start: it goes on).

<a id="e9"></a>
## p_iterChg_TOT_MAX_CUR_ghgAbatement (l. 374)

CAPRI-MOD: `capri_mod/coupling/equations/price_forecast.py`, `p_iterChg_TOT_MAX_CUR_ghgAbatement`: p_iterChg("TOT", "MAX", "CUR") with %ghgAbatement% on: at least 1 in the first three steps, so the loop goes on through them whatever the changes.

```gams
$ifi %ghgAbatement% == on p_iterChg("TOT","MAX","CUR") $ (step.pos le 3) = MAX(p_iterChg("TOT","MAX","CUR"),1);
```

Departures from CAPRI: none.

<a id="e10"></a>
## if (l. 376-383)

CAPRI-MOD: `capri_mod/coupling/equations/price_forecast.py`, `DATA_UVAG_forecast`: DATA(RMSSUP, "UVAG", XX, "Y") of CAPRI's price forecast: the weighted average of the market's prices of the last steps (values, the latest first; floats or pandas Series), the weights 0.55 / 0.30 / 0.15, from the 20th step 0.4 / 0.3 / 0.2 / 0.1 (define_stepWeights.gms, the latest first), normalised over the steps available.

```gams
    if( card(stepsWithWeights) and p_iterChg("TOT","MAX","CUR"),
*
*    --- the price for the next iteration is a weigthed average of the prices simulated for the
*        same year in previous iterations
*
      DATA(MS,"UVAG",UVAN_P,"Y") $ (DATA(MS,"UVAG",UVAN_P,"Y") or p_itemsInIters(MS,"UVAG",uvan_p,"TRD"))
             = SUM(stepsWithWeights,
                            p_itemsInIters(MS,"UVAG",UVAN_P,stepsWithWeights) * p_stepWeights(stepsWithWeights));
```

Departures from CAPRI: the weighted sum divided by the weights available (CAPRI's weights normalised first, define_stepWeights.gms l. 40-41: the same value up to rounding).
