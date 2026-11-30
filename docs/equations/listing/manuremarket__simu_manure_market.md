# manuremarket/simu_manure_market.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/manuremarket/simu_manure_market.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 6 quoted blocks, 0 of them equations; 6 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [50-64](#e1) | `if` | `capri_mod.market.equations.manuremarket.simu_manure_market.p_itemsInIters_PSHW` | departure |
| [76-78](#e2) | `p_priceFromSupMod` | `capri_mod.market.equations.manuremarket.simu_manure_market.p_stepWeights_average` | the module's |
| [85](#e3) | `p_excessSupplyFromSupMod` | `capri_mod.market.equations.manuremarket.simu_manure_market.p_excessSupplyFromSupMod` | departure |
| [87-89](#e4) | `p_mPoolSupConst` | `capri_mod.market.equations.manuremarket.simu_manure_market.p_mPoolSupConst` | the module's |
| [199-200](#e5) | `p_mTradeReport` | `capri_mod.market.equations.manuremarket.simu_manure_market.p_mTradeReport_losf` | departure |
| [222-227](#e6) | `p_exoDemand` | `capri_mod.market.equations.manuremarket.simu_manure_market.p_stepWeights_average` | the module's |

<a id="e1"></a>
## if (l. 50-64)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/simu_manure_market.py`, `p_itemsInIters_PSHW`: p_itemsInIters(RU, "PSHW", FOUT, STEP) of a region whose manure value is missing (CAPRI: EPS): the fall-back price, the price sent to it the step before where it has one (has_history), else the calibration dual; its value otherwise.

```gams
*     1. Create a suitable fall-back price
if(ord(step) eq 1,
    p_itemsInIters(RU,"PSHW",FOUT,"fallBack") = p_dualValueManureCal(ru,fout);
else
    p_itemsInIters(RU,"PSHW",FOUT,"fallBack") = p_itemsInIters(RU,"UVAG",FOUT,step-1)
*                                               take the current value form supply models if lagged UVAG is missing
                                              + p_dualValueManureCal(ru,fout) $ (not p_itemsInIters(RU,"UVAG",FOUT,step-1) );
);

*     2. Apply fall-back price if needed and make a note for the user
loop((ru,fout) $ [p_itemsInIters(RU,"PSHW",FOUT,step) eq EPS],
    p_itemsInIters(RU,"pshwReplaced",FOUT,step) = 1;
    p_itemsInIters(RU,"PSHW",FOUT,step) = p_itemsInIters(RU,"PSHW",FOUT,"fallBack");
    display "NOTE: Applied the fall-back manure price";
);
```

Departures from CAPRI: the region's price history decides (CAPRI's step number and lagged UVAG: the same where the region took part from the first step); the price sent in the model's money (minus the fee, the caller's).

<a id="e2"></a>
## p_priceFromSupMod (l. 76-78)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/simu_manure_market.py`, `p_stepWeights_average`: The step-weighted average of the last steps' values use (the latest first) with CAPRI's weights wts (the latest first), normalised over the steps available, sum w x / sum w: a region's manure value near or below zero (l. 76-78) and the pool prices sent back to the supply models (p_exoDemand, l. 222-227). A float.

```gams
p_priceFromSupMod(fout,ru) $ ((p_priceFromSupMod(fout,ru) le 1e-6) $ card(stepsWithWeights))
  = SUM(stepsWithWeights, p_itemsInIters(ru,"PSHW",FOUT,stepsWithWeights) * p_stepWeights(stepsWithWeights))
  / SUM(stepsWithWeights,                                                   p_stepWeights(stepsWithWeights));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/manuremarket/simu_manure_market.py](#m-capri-mod-market-equations-manuremarket-simu-manure-market-py)).

<a id="e3"></a>
## p_excessSupplyFromSupMod (l. 85)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/simu_manure_market.py`, `p_excessSupplyFromSupMod`: p_excessSupplyFromSupMod(ru, fout): a region's net export of manure at its last solve (the model's trade columns: the deviation from CAPRI's base trade, which the accounts hold).

```gams
p_excessSupplyFromSupMod(fout,ru) = v_netPutQuant.l(ru,fout);
```

In CAPRI-MOD's notation: z = e - i (the export and import columns). Departures from CAPRI: the deviation from the base trade (the model's columns).

Departures from CAPRI: the deviation from the base trade (the model's columns).

<a id="e4"></a>
## p_mPoolSupConst (l. 87-89)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/simu_manure_market.py`, `p_mPoolSupConst`: p_mPoolSupConst(ru, fout) (l. 87-89), the constant of a region's excess supply refitted to its last solution, z - b v. A float.

```gams
p_mPoolSupConst(ru,fout)
    = p_excessSupplyFromSupMod(fout,ru)
    - p_mPoolSupSlope(ru,fout)*p_priceFromSupMod(fout,ru);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/manuremarket/simu_manure_market.py](#m-capri-mod-market-equations-manuremarket-simu-manure-market-py)).

<a id="e5"></a>
## p_mTradeReport (l. 199-200)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/simu_manure_market.py`, `p_mTradeReport_losf`: p_mTradeReport(RU, "losf", curFout, step): the gap between the supply models' net trade of a pool and the pool market's plan, the measure of their match (the caller takes it relative to the pool's supply, the largest over the pools).

```gams
p_mTradeReport(RU,"losf",curFout,step) = p_mTradeReport(RU,"v_netPutQuant",curFout,step)
                                       - p_mTradeReport(RU,"netf",curFout,step);
```

Departures from CAPRI: per pool (CAPRI's per region, summed to the member states and TOP, l. 202-204).

<a id="e6"></a>
## p_exoDemand (l. 222-227)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/simu_manure_market.py`, `p_stepWeights_average`: The step-weighted average of the last steps' values use (the latest first) with CAPRI's weights wts (the latest first), normalised over the steps available, sum w x / sum w: a region's manure value near or below zero (l. 76-78) and the pool prices sent back to the supply models (p_exoDemand, l. 222-227). A float.

```gams
p_exoDemand(rManPool,"uvag",fout) = e_mPoolExcessSupply.m(rManPool,fout);
if( card(stepsWithWeights),
   p_exoDemand(rManPool,"uvag",fout)
      = SUM(stepsWithWeights,
           p_itemsInIters(rManPool,"PMRK",FOUT,stepsWithWeights) * p_stepWeights(stepsWithWeights));
);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/manuremarket/simu_manure_market.py](#m-capri-mod-market-equations-manuremarket-simu-manure-market-py)).

## The modules' departures

The departures the modules' docstrings state for their blocks, for the entries above that state none of their own.

<a id="m-capri-mod-market-equations-manuremarket-simu-manure-market-py"></a>
### capri_mod/market/equations/manuremarket/simu_manure_market.py

Departures from CAPRI: the weights over the steps the model keeps (CAPRI's are conditioned on a change in the step, p_iterChg); the fall-back price of a missing manure value (l. 50-66) in the caller.
