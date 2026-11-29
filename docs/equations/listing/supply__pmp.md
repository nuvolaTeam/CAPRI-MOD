# supply/pmp.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/supply/pmp.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [41-49](#e1) | `p_onFarmShare` | `capri_mod.supply.equations.pmp.p_onFarmShare` | ported |

<a id="e1"></a>
## p_onFarmShare (l. 41-49)

CAPRI-MOD: `capri_mod/supply/equations/pmp.py`, `p_onFarmShare`: p_onFarmShare(RS, OMS): the share of a region's output OMS used or lost on the farm: for any output but straw its member state's seed (SEDF, SEDM) and losses (LOSF) over its production (GROF), for straw 0.9 of the region's own losses over its production.

```gams
p_onFarmShare(RS,OMS) =
                     SUM(MAP_RR(MS,RS) $ DATA(MS,"GROF",OMS,"CUR"),
                        (DATA(MS,"SEDF",OMS,"CUR")
                        +DATA(MS,"SEDM",OMS,"CUR")
                        +DATA(MS,"LOSF",OMS,"CUR")
                           )/DATA(MS,"GROF",OMS,"CUR")) $ (NOT SAMEAS(OMS,"STRA"))

                    +   (DATA(RS,"LOSF","STRA","CUR") * 0.9
                        /DATA(RS,"GROF","STRA","CUR")) $ (SAMEAS(OMS,"STRA") and DATA(RS,"GROF","STRA","CUR"));
```

In CAPRI-MOD's notation: s = (SEDF + SEDM + LOSF) / GROF of the member state (0 without its production), for straw s = 0.9 LOSF / GROF of the region; the items at "CUR", the simulation year's data (the base year: at "BAS"; 2030: sim_ini_21730's DATA at "TRD", from which the baseline's "CUR" starts: the seed bought, SEDM, has no value at "Y" there, so "Y" serves only the outputs without it, the fodders).

Departures from CAPRI: none.
