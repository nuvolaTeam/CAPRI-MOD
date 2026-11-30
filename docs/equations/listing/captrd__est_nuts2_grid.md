# captrd/est_nuts2_grid.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/est_nuts2_grid.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 9 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [53-54](#e1) | `V_EstV_l_SUGB_SUGB` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid.V_EstV_l_SUGB_SUGB` | ported |
| [57-62](#e2) | `V_EstV_lo_GROF_tries` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid.V_EstV_lo_GROF_tries` | ported |
| [64-69](#e3) | `V_EstV_up_GROF_tries` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid.V_EstV_up_GROF_tries` | ported |
| [71-76](#e4) | `V_EstV_l_GROF_SUGB` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid.V_EstV_l_GROF_SUGB` | ported |
| [78-94](#e5) | `V_EstV_SUGB_LEVL` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid.V_EstV_SUGB_LEVL` | departure |
| [96-100](#e6) | `V_EstV_lo_GROF_tries` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid.V_EstV_lo_GROF_tries` | ported |
| [102-106](#e7) | `V_EstV_up_GROF_tries` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid.V_EstV_up_GROF_tries` | ported |
| [109-110](#e8) | `V_EstV_LOSF_STRA` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid.V_EstV_LOSF_STRA` | ported |
| [121](#e9) | `V_EstV_lo_RSET` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid.V_EstV_lo_RSET` | departure |

<a id="e1"></a>
## V_EstV_l_SUGB_SUGB (l. 53-54)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid.py`, `V_EstV_l_SUGB_SUGB`: V_EstV.L of sugar beet's yield with data: the middle of its bounds.

```gams
v_estV.L(Rest,"SUGB","SUGB",exAnte) $ p_data(Rest,"SUGB","SUGB","nObs")
 = 0.5*v_estV.Lo(Rest,"SUGB","SUGB",exAnte)+0.5*v_estV.UP(Rest,"SUGB","SUGB",exAnte) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._grid_again).

<a id="e2"></a>
## V_EstV_lo_GROF_tries (l. 57-62)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid.py`, `V_EstV_lo_GROF_tries`: V_EstV.LO of sugar beet's and milk's production at its lower bound with a multiplier after 3 tries: x (1 - 0.01 n)^n.

```gams
v_estV.LO(Rest,"GROF","SUGB",exAnte) $ (    v_estV.M(Rest,"GROF","SUGB",exAnte)
                                        $ v_estV.L(Rest,"SUGB","SUGB",exAnte)
                                        $ (v_estV.LO(Rest,"GROF","SUGB",exAnte) eq v_estV.L(Rest,"GROF","SUGB",exAnte))
                                        $ P_DATA(Rest,"GROF","SUGB","nObs")
                                        $ (nRepeatedSolves(%REGIOND%) > 3))
    = v_estV.LO(Rest,"GROF","SUGB",exAnte) * (1 - (0.01 * nRepeatedSolves(%REGIOND%)))**nRepeatedSolves(%REGIOND%);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._grid_again).

<a id="e3"></a>
## V_EstV_up_GROF_tries (l. 64-69)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid.py`, `V_EstV_up_GROF_tries`: V_EstV.UP of sugar beet's and milk's production at its upper bound with a multiplier after 3 tries: x (1 + 0.01 n)^n.

```gams
v_estV.UP(Rest,"GROF","SUGB",exAnte) $ (     v_estV.M(Rest,"GROF","SUGB",exAnte)
                                        $ v_estV.L(Rest,"SUGB","SUGB",exAnte)
                                        $ (v_estV.UP(Rest,"GROF","SUGB",exAnte) eq v_estV.L(Rest,"GROF","SUGB",exAnte))
                                        $ P_DATA(Rest,"GROF","SUGB","nObs")
                                        $ (nRepeatedSolves(%REGIOND%) > 3))
    = v_estV.UP(Rest,"GROF","SUGB",exAnte) * (1 + (0.01 * nRepeatedSolves(%REGIOND%)))**nRepeatedSolves(%REGIOND%);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._grid_again).

<a id="e4"></a>
## V_EstV_l_GROF_SUGB (l. 71-76)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid.py`, `V_EstV_l_GROF_SUGB`: V_EstV.L of a region's sugar beet production under the quota: its quota's share of the member state's production.

```gams
v_estV.L(Rest,"GROF","SUGB",exAnte) $ (    P_result(MS,"QUTS","SUGB",exAnte,"p_data")
                                       $ (CALYEA(exAnte) Ge 2006)
                                       $ v_estV.L(Rest,"SUGB","SUGB",exAnte)
                                       $ P_DATA(Rest,"GROF","SUGB","nObs"))
                                   = P_result(Rest,"QUTS","SUGB",exAnte,"p_data") * P_Result(MS,"GROF","SUGB",exAnte,"Step3")
                                                                       / P_result(MS,"QUTS","SUGB",exAnte,"p_data") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._grid_again).

<a id="e5"></a>
## V_EstV_SUGB_LEVL (l. 78-94)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid.py`, `V_EstV_SUGB_LEVL`: V_EstV.LO, .UP and .L of a region's sugar beet area: its production's over the yield (t per ha).

```gams
v_estV.UP(Rest,"SUGB","LEVL",exAnte) $ (P_result(MS,"QUTS","SUGB",exAnte,"p_data")
                                     $ (CALYEA(exAnte) Ge 2006)
                                     $ v_estV.l(Rest,"SUGB","SUGB",exAnte)
                                     $ P_DATA(Rest,"SUGB","LEVL","nObs"))
                                   =  v_estV.UP(Rest,"GROF","SUGB",exAnte) / (v_estV.l(Rest,"SUGB","SUGB",exAnte)/1000) ;

v_estV.LO(Rest,"SUGB","LEVL",exAnte) $ (P_result(MS,"QUTS","SUGB",exAnte,"p_data")
                                     $ (CALYEA(exAnte) Ge 2006)
                                     $ v_estV.l(Rest,"SUGB","SUGB",exAnte)
                                     $ P_DATA(Rest,"SUGB","LEVL","nObs"))
                                   =  v_estV.LO(Rest,"GROF","SUGB",exAnte) / (v_estV.l(Rest,"SUGB","SUGB",exAnte)/1000) ;

v_estV.L(Rest,"SUGB","LEVL",exAnte) $ (P_result(MS,"QUTS","SUGB",exAnte,"p_data")
                                    $ (CALYEA(exAnte) Ge 2006)
                                    $ v_estV.L(Rest,"SUGB","SUGB",exAnte)
                                    $ P_DATA(Rest,"SUGB","LEVL","nObs"))
                                            =  v_estV.L(Rest,"GROF","SUGB",exAnte) / (v_estV.L(Rest,"SUGB","SUGB",exAnte)/1000) ;
```

Departures from CAPRI: the port's x 0.001 for CAPRI's / 1000; the domain condition in the caller (estimate_nuts2._grid_again).

<a id="e6"></a>
## V_EstV_lo_GROF_tries (l. 96-100)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid.py`, `V_EstV_lo_GROF_tries`: V_EstV.LO of sugar beet's and milk's production at its lower bound with a multiplier after 3 tries: x (1 - 0.01 n)^n.

```gams
v_estV.LO(Rest,"GROF","COMI",exAnte) $ (v_estV.M(Rest,"GROF","COMI",exAnte)
                                     $ (v_estV.LO(Rest,"GROF","COMI",exAnte) eq v_estV.L(Rest,"GROF","COMI",exAnte))
                                     $ P_DATA(Rest,"GROF","COMI","nObs")
                                     $ (nRepeatedSolves(%REGIOND%) > 3))
    = v_estV.LO(Rest,"GROF","COMI",exAnte) * (1 - (0.01 * nRepeatedSolves(%REGIOND%)))**nRepeatedSolves(%REGIOND%);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._grid_again).

<a id="e7"></a>
## V_EstV_up_GROF_tries (l. 102-106)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid.py`, `V_EstV_up_GROF_tries`: V_EstV.UP of sugar beet's and milk's production at its upper bound with a multiplier after 3 tries: x (1 + 0.01 n)^n.

```gams
v_estV.UP(Rest,"GROF","COMI",exAnte) $ (v_estV.M(Rest,"GROF","COMI",exAnte)
                                     $ (v_estV.UP(Rest,"GROF","COMI",exAnte) eq v_estV.L(Rest,"GROF","COMI",exAnte))
                                     $ P_DATA(Rest,"GROF","COMI","nObs")
                                     $ (nRepeatedSolves(%REGIOND%) > 3))
    = v_estV.UP(Rest,"GROF","COMI",exAnte) * (1 + (0.01 * nRepeatedSolves(%REGIOND%)))**nRepeatedSolves(%REGIOND%);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._grid_again).

<a id="e8"></a>
## V_EstV_LOSF_STRA (l. 109-110)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid.py`, `V_EstV_LOSF_STRA`: V_EstV.LO and .UP of straw's losses: free above zero. Returns (lo, up).

```gams
v_estV.LO(Rest,"LOSF","STRA",exante) = 0;
v_estV.UP(Rest,"LOSF","STRA",exante) = inf;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._grid_again).

<a id="e9"></a>
## V_EstV_lo_RSET (l. 121)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid.py`, `V_EstV_lo_RSET`: V_EstV.LO of a set-aside activity's level below 0.01: zero.

```gams
v_estV.LO(rEst,RSET,"LEVL",exAnte) $ ( (v_estV.LO(rEst,RSET,"LEVL",exAnte) lt 0.01) ) = 0;
```

Departures from CAPRI: CAPRI sets it inside if (p_farmModelisRunning eq 1, ...) (l. 112), for the farm types only; the port applies it to the NUTS 2 regions too (as it did before this module: a finding, not changed here).
