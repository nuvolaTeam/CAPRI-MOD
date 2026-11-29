# supply/define_manure_trade_costs.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/supply/define_manure_trade_costs.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [68-71](#e1) | `p_manureBuyCostSlope` | `capri_mod.supply.equations.define_manure_trade_costs.p_manureBuyCostSlope` | departure |

<a id="e1"></a>
## p_manureBuyCostSlope (l. 68-71)

CAPRI-MOD: `capri_mod/supply/equations/define_manure_trade_costs.py`, `p_manureBuyCostSlope`: p_manureBuyCostSlope(regions, FOUT): the quadratic cost slope of the manure traded, EUR 50 per t for each 1% of the region's manure supply traded (slope: supply.manure_pool_slope, 0.05 in the model's EUR 1000 and t); the sale the same (p_manureSellCostSlope, l. 71).

```gams
p_manureBuyCostSlope(%regions%,FOUT)$(p_manureSupply(%regions%,FOUT,"GROF"))
   =  50/{p_manureSupply(%regions%,FOUT,"GROF")/100};

p_manureSellCostSlope(%regions%,FOUT)   =  p_manureBuyCostSlope(%regions%,FOUT);
```

In CAPRI-MOD's notation: s = 50 / (GROF / 100). Departures from CAPRI: the manure supply net of the base trade where the base trade is the region's (supply.manure_base_trade "capri", K167; the caller's GROF).

Departures from CAPRI: the manure supply net of the base trade where the base trade is the region's (supply.manure_base_trade "capri", K167; the caller's GROF).
