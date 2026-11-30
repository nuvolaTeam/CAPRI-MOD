# fert/calc_nexport.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/fert/calc_nexport.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [44](#e1) | `CRPR_EXPT_COMI` | `capri_mod.projection.equations.calc_nexport.CRPR_EXPT_COMI` | departure |

<a id="e1"></a>
## CRPR_EXPT_COMI (l. 44)

CAPRI-MOD: `capri_mod/projection/equations/calc_nexport.py`, `CRPR_EXPT_COMI`: The cow milk's term of a ruminant's N export per head (CRPR_EXPT), 0.0054 kg N per kg of cow milk COMI (CAPRI's 0.0054, from FAO 2018's protein content).

```gams
+ (DATA(RS,MRUMI,"COMI",%yr%) * 0.0054) $ PACT_TO_O(MRUMI,"COMI")
```

In CAPRI-MOD's notation: N_milk = 0.0054 x COMI. Departures from CAPRI: the projection adds the term of the yield's change (COMI the change of milk per head) to the base N export per head (the outputs other than milk scale linearly with the yield).

Departures from CAPRI: the projection adds the term of the yield's change (COMI the change of milk per head) to the base N export per head (the outputs other than milk scale linearly with the yield).
