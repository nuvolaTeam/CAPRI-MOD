# capmod/define_stepWeights.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/capmod/define_stepWeights.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 2 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [40-41](#e1) | `p_stepWeights` | `capri_mod.market.equations.manuremarket.simu_manure_market.p_stepWeights_average` | the module's |
| [47-52](#e2) | `p_stepWgtSpecial` | `capri_mod.coupling.equations.define_stepweights.p_stepWgtSpecial` | departure |

<a id="e1"></a>
## p_stepWeights (l. 40-41)

CAPRI-MOD: `capri_mod/market/equations/manuremarket/simu_manure_market.py`, `p_stepWeights_average`: The step-weighted average of the last steps' values use (the latest first) with CAPRI's weights wts (the latest first), normalised over the steps available, sum w x / sum w: a region's manure value near or below zero (l. 76-78) and the pool prices sent back to the supply models (p_exoDemand, l. 222-227). A float.

```gams
p_stepWeights(STEP1) $ SUM(STEP2, p_stepWeights(STEP2))
      =  p_stepWeights(STEP1)/SUM(STEP2, p_stepWeights(STEP2));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/manuremarket/simu_manure_market.py](#m-capri-mod-market-equations-manuremarket-simu-manure-market-py)).

<a id="e2"></a>
## p_stepWgtSpecial (l. 47-52)

CAPRI-MOD: `capri_mod/coupling/equations/define_stepweights.py`, `p_stepWgtSpecial`: p_stepWgtSpecial(MS, rows, stepx) before the normalisation: at the step k the weight of step j, max(0, 1 - srt (k + 1 - j)) for j = 0 (TRD, the baseline) to k (a list over j).

```gams
p_stepWgtSpecial(MS,rows,stepx) $ ( (stepx.pos LE (step.pos+1))
                                  $ p_stepWgtSpecial(ms,rows,"srt")  )
                         = MAX(0,1. - p_stepWgtSpecial(ms,rows,"srt") * (2+step.pos-stepx.pos)) ;
p_stepWgtSpecial(MS,rows,stepx) $ SUM(STEPx1, p_stepWgtSpecial(MS,rows,stepx1))

      =  p_stepWgtSpecial(MS,rows,stepx)/ SUM(STEPx1, p_stepWgtSpecial(MS,rows,stepx1));
```

In CAPRI-MOD's notation: w_j = max(0, 1 - srt (k + 1 - j)), j = stepx.pos - 1 (stepx's first element TRD). Departures from CAPRI: the normalisation (l. 50-52) applied by the caller to the weighted average (sum w v / sum w; CAPRI's sum (w / sum w) v: the same value up to rounding).

Departures from CAPRI: the normalisation (l. 50-52) applied by the caller to the weighted average (sum w v / sum w; CAPRI's sum (w / sum w) v: the same value up to rounding).

## The modules' departures

The departures the modules' docstrings state for their blocks, for the entries above that state none of their own.

<a id="m-capri-mod-market-equations-manuremarket-simu-manure-market-py"></a>
### capri_mod/market/equations/manuremarket/simu_manure_market.py

Departures from CAPRI: the weights over the steps the model keeps (CAPRI's are conditioned on a change in the step, p_iterChg); the fall-back price of a missing manure value (l. 50-66) in the caller.
