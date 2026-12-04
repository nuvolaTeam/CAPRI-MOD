# water/irri_yields.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/water/irri_yields.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [180-193](#e1) | `DATA` | `capri_mod.supply.equations.fertned.DATA_FNUT_yield` | departure |

<a id="e1"></a>
## DATA (l. 180-193)

CAPRI-MOD: `capri_mod/supply/equations/fertned.py`, `DATA_FNUT_yield`: DATA(RS, crop, FNUT, "Y"): the nutrient (N, P2O5, K2O) in the crop's outputs per ha, kg per ha; the removal of e_EXPPRD and the base of NUTNED_'s need.

The quote also cites [fert/fertned.gms](fert__fertned.md).

```gams
   DATA(RS,%pacts%,FNUT,%Y%) $ (p_dataCopy(RS,%pacts%,"LEVL",%Y%) $ p_dataCopy(RS,%pacts%,"O_HP",%Y%))
        = MIN(MAXF(FNUT)*(1 + 1 $ doubleMaxf(%pacts%))
$iftheni.wats3 defined MWAggAct
                            + (1 /(sum(map_aa(MWAggAct,%pacts%),p_dataCopy(RS,MWAggAct,"IRSH",%Y%)
                                                           +(1-p_dataCopy(RS,MWAggAct,"IRSH",%Y%))
                                                           *p_dataCopy(RS,MWAggAct,"YRATIO",%Y%)))-1)
                            $ (ru(rs) $ sum(map_aa(MWAggAct,%pacts%),p_dataCopy(RS,MWAggAct,"IRSH",%Y%)))
$endif.wats3
            ,SUM( PACT_TO_Y(%pacts%,curRows),
                MAX(15.0,  p_dataCopy(RS,%pacts%,"O_HP",%Y%)*0.001 * p_cropNeed(RS,curRows,FNUT,%Y%)
                         + p_dataCopy(RS,%pacts%,"STRA",%Y%)*0.001 * p_cropNeed(RS,"STRA",FNUT,%Y%))));
```

Departures from CAPRI: the water module's term (inside $iftheni defined MWAggAct, in fertned's second call from water/irri_yields.gms) is not in the model, which has no water module in the supply models (CAPRI's 'Use water module in supply models', off in its reference runs); otherwise none.
