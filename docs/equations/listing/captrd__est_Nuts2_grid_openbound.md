# captrd/est_Nuts2_grid_openbound.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/est_Nuts2_grid_openbound.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 22 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [40-43](#e1) | `V_EstV_fx_FEED` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_fx_FEED` | ported |
| [50-54](#e2) | `V_EstV_up_FEED_fixed` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_up_FEED_fixed` | ported |
| [58-79](#e3) | `V_EstV_up_coef` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_up_coef` | ported |
| [81-113](#e4) | `V_EstV_lo_coef` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_lo_coef` | ported |
| [118-124](#e5) | `V_EstV_REQST` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_REQST` | ported |
| [132-137](#e6) | `V_EstV_up_LEVL_open` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_up_LEVL_open` | ported |
| [144-151](#e7) | `V_EstV_lo_LEVL_open` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_lo_LEVL_open` | ported |
| [153-156](#e8) | `V_EstV_lo_LEVL_floor` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_lo_LEVL_floor` | ported |
| [160-165](#e9) | `V_EstV_lo_LEVL_ms` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_lo_LEVL_ms` | ported |
| [169-174](#e10) | `V_EstV_up_LEVL_ms` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_up_LEVL_ms` | ported |
| [178-181](#e11) | `V_EstV_lo_LEVL_zero` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_lo_LEVL_zero` | ported |
| [186-192](#e12) | `V_EstV_up_GROF_open` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_up_GROF_open` | ported |
| [194-199](#e13) | `V_EstV_lo_GROF_open` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_lo_GROF_open` | ported |
| [204-237](#e14) | `V_EstV_GROF_range` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_GROF_range` | departure |
| [243-247](#e15) | `V_EstV_up_GROF_fodder` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_up_GROF_fodder` | ported |
| [249-253](#e16) | `V_EstV_lo_GROF_fodder` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_lo_GROF_fodder` | ported |
| [255-257](#e17) | `V_EstV_fx_young_animals` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_fx_young_animals` | ported |
| [260-261](#e18) | `V_EstV_fx_no_ms_level` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_fx_no_ms_level` | ported |
| [265-269](#e19) | `V_EstV_lo_LOSF` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_lo_LOSF` | ported |
| [271-276](#e20) | `V_EstV_up_LOSF` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_up_LOSF` | ported |
| [282-284](#e21) | `V_EstV_fx_land` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_fx_land` | ported |
| [287-292](#e22) | `V_EstV_lo_ARTIF` | `capri_mod.pipeline.captrd.equations.est_nuts2_grid_openbound.V_EstV_lo_ARTIF` | departure |

<a id="e1"></a>
## V_EstV_fx_FEED (l. 40-43)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_fx_FEED`: V_EstV.FX of a feed coefficient the member state's feed balance blocks, after 60 tries: its support.

```gams
v_estV.FX(Rest,mPact,Feed,exAnte) $ ( (ABS(SUM(RaggEst,%FEEDI%.M(RaggEst,mPact,FEED,exAnte))) gt eps)
                                    $ p_data(Rest,mPact,FEED,"nObs")
                                    $ (nRepeatedSolves(%REGIOND%) > 60))
     = P_Result(Rest,mPact,Feed,exAnte,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e2"></a>
## V_EstV_up_FEED_fixed (l. 50-54)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_up_FEED_fixed`: V_EstV.UP of a fixed feed coefficient the feed balance blocks: opened to max(1.5 x, + 1).

```gams
v_estV.UP(Rest,mPact,Feed,exAnte) $ ( (ABS(SUM(RaggEst,%FEEDI%.M(RaggEst,mPact,FEED,exAnte))) gt eps)
                                    $ (v_estV.LO(Rest,mPact,Feed,exAnte) eq v_estV.UP(Rest,mPact,Feed,exAnte))
                                    $ p_data(Rest,mPact,FEED,"nObs")
                                    )
    = MAX(v_estV.LO(Rest,mPact,Feed,exAnte) * 1.5,v_estV.LO(Rest,mPact,Feed,exAnte)+1.0);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e3"></a>
## V_EstV_up_coef (l. 58-79)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_up_coef`: V_EstV.UP of a coefficient or requirement at its upper bound with a multiplier: + max(0.1, 25%).

```gams
     v_estV.UP(Rest,mPact,S_RowsEst,exAnte)      $ (
*
*          --- and the variable is at its upper bounds, or no iteration (pre-triangular error, variable may not have been moved)
*
                                                 (  (v_estV.UP(Rest,mPact,S_RowsEst,exAnte) EQ v_estV.L(Rest,mPact,S_RowsEst,exAnte))

*          --- or the requirement equation is binding, and we deal with a requirement
                                                  or SUM(REQST $ SAMEAS(REQST,S_RowsEst), ABS(REQS_.M(Rest,mPact,REQST,exAnte))))
*
*          --- and the solver has attached a marginal value (i.e.the bound contributes to the infeasibilities ..)
*
                                                 $ ((ABS(v_estV.M(Rest,mPact,S_RowsEst,exAnte)) GT EPS) or (%MODELTRD%.iterusd EQ 0))
*
*          --- an input or output coefficient or a animal requirement with observations in the base
*
                                                 $ (PACT_TO_IO(mPact,S_RowsEst) or ReqST(S_RowsEst))
*
                                                 $ p_data(Rest,mPact,S_RowsEst,"nObs")
*
                                                    )

           = v_estV.UP(Rest,mPact,S_RowsEst,exAnte) + MAX(0.1,0.25*ABS(v_estV.UP(Rest,mPact,S_RowsEst,exAnte)));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e4"></a>
## V_EstV_lo_coef (l. 81-113)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_lo_coef`: V_EstV.LO of a coefficient or requirement at its lower bound with a multiplier: - max(0.1, 25% of it; 5% for a yield, 100% for a feed), at least zero; - max(0.1, 25%) for a negative base (not a requirement).

```gams
     v_estV.LO(Rest,mPact,S_RowsEst,exAnte)      $ (

*
*          --- prevent drops in yields during the first 30 trials for main output coefficients and for activities where the yields
*              are not supposed to decrease
                                                 ( (nRepeatedSolves(%REGIOND%) > 30) or (NOT PACT_TO_Y(mPact,S_RowsEst))
                                                      or (NOT noYieldDrop(mPact)) or SAMEAS(S_RowsEst,"COMI"))
*
*          --- and the variable is at its lower bounds, or no iteration (pre-triangular error, variable may not have been moved)
*
                                                $  (  (v_estV.LO(Rest,mPact,S_RowsEst,exAnte) EQ v_estV.L(Rest,mPact,S_RowsEst,exAnte))

*          --- or the requirement equation is binding, and we deal with a requirement
                                                  or SUM(REQST $ SAMEAS(REQST,S_RowsEst), ABS(REQS_.M(Rest,mPact,REQST,exAnte))))
*
*          --- and the solver has attached a marginal value (i.e. the bound contributes to the infeasibilities ..)
*
                                                 $ ((ABS(v_estV.M(Rest,mPact,S_RowsEst,exAnte)) GT EPS) or (%MODELTRD%.iterusd EQ 0))

*
*          --- an input or output coefficient or a animal requirement with observations in the base
*
                                                 $(PACT_TO_IO(mPact,S_RowsEst) or ReqST(S_RowsEst))
*
                                                 $ p_data(Rest,mPact,S_RowsEst,"nObs")
                                                  )

           = MAX(0,v_estV.LO(Rest,mPact,S_RowsEst,exAnte) - MAX(0.1,(0.25-0.20 $ PACT_TO_Y(mPact,S_RowsEst)
                                                                         +0.75 $ SUM(SAMEAS(FEED,S_RowsEst),1)  ) * ABS(v_estV.LO(Rest,mPact,S_RowsEst,exAnte))))
                     $ ( (p_data(Rest,mPact,S_RowsEst,"BASM") GE 0) or REQST(S_RowsEst))

                +  (v_estV.LO(Rest,mPact,S_RowsEst,exAnte) - MAX(0.1,0.25*ABS(v_estV.LO(Rest,mPact,S_RowsEst,exAnte))))
                     $ ( (p_data(Rest,mPact,S_RowsEst,"BASM") LT 0) and (NOT REQST(S_RowsEst)));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e5"></a>
## V_EstV_REQST (l. 118-124)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_REQST`: V_EstV.LO and .UP of a requirement below 25 tries: within [min(0.1, up), 10]. Returns (lo, up).

```gams
     v_estV.LO(Rest,mPact,REQST,exAnte) $ (p_data(Rest,mPact,REQST,"nObs") $ (nRepeatedSolves(%REGIOND%) < 25))
        = Min(10,Max(MIN(0.1,v_estV.UP(Rest,mPact,REQST,exAnte)),v_estV.LO(Rest,mPact,REQST,exAnte)));
*
*    --- during the first 25 trials, requirement corrections cannot exceed factor 10
*
     v_estV.UP(Rest,mPact,REQST,exAnte) $ (p_data(Rest,mPact,REQST,"nObs") $ (nRepeatedSolves(%REGIOND%) < 25))
        = MIN(10,v_estV.UP(Rest,mPact,REQST,exAnte));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e6"></a>
## V_EstV_up_LEVL_open (l. 132-137)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_up_LEVL_open`: V_EstV.UP of a level at its upper bound with a multiplier after 10 tries: x 1.25, at least + 0.1.

```gams
v_estV.UP(Rest,S_ColsEst,"LEVL",exAnte)      $ ( (ABS(v_estV.M(Rest,S_ColsEst,"LEVL",exAnte)) GT EPS) and (nRepeatedSolves(%REGIOND%) > 10)
                                                  $   (    (v_estV.UP(Rest,S_ColsEst,"LEVL",exAnte) EQ v_estV.L(Rest,S_ColsEst,"LEVL",exAnte))
                                                         or (%MODELTRD%.iterusd EQ 0))
                                                  $ p_data(Rest,S_ColsEst,"LEVL","nObs")
                                                         )
      = MAX(v_estV.UP(Rest,S_ColsEst,"LEVL",exAnte)*1.25,v_estV.UP(Rest,S_ColsEst,"LEVL",exAnte)+0.1);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e7"></a>
## V_EstV_lo_LEVL_open (l. 144-151)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_lo_LEVL_open`: V_EstV.LO of a level at its lower bound with a multiplier after 10 tries (UAAR after 20): x 0.75 (UAAR x 0.99), at least - 0.1 below, the floor 1e-5 where the bound was at least that.

```gams
v_estV.LO(Rest,S_ColsEst,"LEVL",exAnte)      $ ((ABS(v_estV.M(Rest,S_ColsEst,"LEVL",exAnte)) GT EPS) and (nRepeatedSolves(%REGIOND%) > 10)
                                              $  ( (NOT SAMEAS(S_ColsEst,"UAAR")) or (nRepeatedSolves(%REGIOND%) > 20))
                                              $  (    (v_estV.LO(Rest,S_ColsEst,"LEVL",exAnte) EQ v_estV.L(Rest,S_ColsEst,"LEVL",exAnte))
                                                    or (%MODELTRD%.iterusd EQ 0))
                                              $ p_data(Rest,S_ColsEst,"LEVL","nObs"))

      = MAX(1.E-5 $ (v_estV.LO(Rest,S_ColsEst,"LEVL",exAnte) ge 1.E-5),
             MIN(v_estV.LO(Rest,S_ColsEst,"LEVL",exAnte)*(0.75 + 0.24 $ SAMEAS(S_ColsEst,"UAAR")),v_estV.LO(Rest,S_ColsEst,"LEVL",exAnte)-0.1));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e8"></a>
## V_EstV_lo_LEVL_floor (l. 153-156)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_lo_LEVL_floor`: V_EstV.LO of a level: the floor 1e-5 where the bound was at least that, at most the upper bound.

```gams
v_estV.LO(Rest,S_ColsEst,"LEVL",exAnte)  $ p_data(Rest,S_ColsEst,"LEVL","nObs")
      = MIN(v_estV.UP(Rest,S_ColsEst,"LEVL",exAnte),
           MAX(1.E-5 $ (v_estV.LO(Rest,S_ColsEst,"LEVL",exAnte) ge 1.E-5),
               v_estV.LO(Rest,S_ColsEst,"LEVL",exAnte)));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e9"></a>
## V_EstV_lo_LEVL_ms (l. 160-165)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_lo_LEVL_ms`: V_EstV.LO of a region's level where the member state's level is below the regions' lower bounds: at most 80% of its average over the regions.

```gams
v_estV.LO(Rest,S_ColsEst,"LEVL",exante) $ ( ( sum(RaggEst, v_estV.l(RaggEst,S_colsEst,"LEVL",exAnte))
                                               lt sum(Rest1 $ v_estV.LO(Rest1,S_ColsEst,"LEVL",exante),
                                                              v_estV.LO(Rest1,S_ColsEst,"LEVL",exante)))
                                           $ p_data(Rest,S_ColsEst,"LEVL","nObs"))
  = Min(v_estV.LO(Rest,S_ColsEst,"LEVL",exante),
       sum(RaggEst, v_estV.l(RaggEst,S_colsEst,"LEVL",exAnte)) / card(Rest) * 0.8);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e10"></a>
## V_EstV_up_LEVL_ms (l. 169-174)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_up_LEVL_ms`: V_EstV.UP of a region's level where the member state's level is above the regions' upper bounds: at least 120% of its average over the regions.

```gams
v_estV.UP(Rest,S_ColsEst,"LEVL",exante) $ (( sum(RaggEst, v_estV.l(RaggEst,S_colsEst,"LEVL",exAnte))
                                               gt sum(Rest1 $ v_estV.UP(Rest1,S_ColsEst,"LEVL",exante),
                                                              v_estV.UP(Rest1,S_ColsEst,"LEVL",exante)))
                                           $ p_data(Rest,S_ColsEst,"LEVL","nObs"))
  = Max(v_estV.UP(Rest,S_ColsEst,"LEVL",exante),
       sum(RaggEst, v_estV.l(RaggEst,S_colsEst,"LEVL",exAnte)) / card(Rest) * 1.2);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e11"></a>
## V_EstV_lo_LEVL_zero (l. 178-181)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_lo_LEVL_zero`: V_EstV.LO of a level at the floor 1e-5 after 20 tries: zero.

```gams
v_estV.LO(Rest,S_ColsEst,"LEVL",exAnte)  $ ( (v_estV.LO(Rest,S_ColsEst,"LEVL",exAnte) eq 1.E-5)
                                             $  (nRepeatedSolves(%REGIOND%) > 20)
                                             $ p_data(Rest,S_ColsEst,"LEVL","nObs")
                                             ) = 0 ;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e12"></a>
## V_EstV_up_GROF_open (l. 186-192)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_up_GROF_open`: V_EstV.UP of a production at its upper bound with a multiplier: x 2, at least + 0.1.

```gams
v_estV.UP(Rest,"GROF",S_RowsEst,exAnte)      $ ( (ABS(v_estV.M(Rest,"GROF",S_RowsEst,exAnte)) GT EPS)
                                             $   (   (v_estV.UP(Rest,"GROF",S_RowsEst,exAnte) EQ v_estV.L(Rest,"GROF",S_RowsEst,exAnte))
                                                or (%MODELTRD%.iterusd EQ 0)
                                                )
                                             $ p_data(Rest,"GROF",s_RowsEst,"nObs")
                                                )
      = MAX(v_estV.UP(Rest,"GROF",S_RowsEst,exAnte)*2.0,v_estV.UP(Rest,"GROF",S_RowsEst,exAnte)+0.1);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e13"></a>
## V_EstV_lo_GROF_open (l. 194-199)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_lo_GROF_open`: V_EstV.LO of a production at its lower bound with a multiplier: x 0.5, at least - 0.1 below, not below zero.

```gams
v_estV.LO(Rest,"GROF",S_RowsEst,exAnte)      $ ((ABS(v_estV.M(Rest,"GROF",S_RowsEst,exAnte)) GT EPS)
                                          $   (    (v_estV.LO(Rest,"GROF",S_RowsEst,exAnte) EQ v_estV.L(Rest,"GROF",S_RowsEst,exAnte))
                                                or (%MODELTRD%.iterusd EQ 0))
                                          $ p_data(Rest,"GROF",s_RowsEst,"nObs")
                                                )
      = MAX(0,MIN(v_estV.LO(Rest,"GROF",S_RowsEst,exAnte)*0.5,v_estV.LO(Rest,"GROF",S_RowsEst,exAnte)-0.1));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e14"></a>
## V_EstV_GROF_range (l. 204-237)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_GROF_range`: V_EstV.LO and .UP of a production without a multiplier: at least the range its activities' levels' and coefficients' bounds give (as estimate_nuts2.gms l. 234-253).

```gams
v_estV.LO(Rest,"GROF",S_RowsEst,exante) $  ( (NOT (ABS(v_estV.M(Rest,"GROF",S_RowsEst,exAnte)) GT EPS))
          $ SUM(mPact $ (
                        p_data(Rest,mPact,S_RowsEst,"nObs")
                      $ p_data(Rest,mPact,"LEVL","nObs")
                      $ PACT_TO_IO(mPact,S_RowsEst)),1)
           $ p_data(Rest,"GROF",S_RowsEst,"nObs"))
      = MIN(v_estV.LO(Rest,"GROF",S_RowsEst,exante),
          SUM(mPact $ ( p_data(Rest,mPact,S_RowsEst,"nObs") $ p_data(Rest,mPact,"LEVL","nObs") $ PACT_TO_IO(mPact,S_RowsEst)),
                             (   MIN(v_estV.LO(Rest,mPact,"LEVL",exAnte),v_estV.UP(Rest,mPact,"LEVL",exAnte))
                                   $ (v_estV.LO(Rest,mPact,S_RowsEst,exAnte) GT 0)
                               + MAX(v_estV.LO(Rest,mPact,"LEVL",exAnte),v_estV.UP(Rest,mPact,"LEVL",exAnte))
                                   $ (v_estV.LO(Rest,mPact,S_RowsEst,exAnte) LT 0))
                                 * v_estV.LO(Rest,mPact,S_RowsEst,exAnte)
                                 * (   0.99 $ (v_estV.LO(Rest,mPact,S_RowsEst,exAnte) GT 0)
                                     + 1.01 $ (v_estV.LO(Rest,mPact,S_RowsEst,exAnte) LT 0)))/1000);

v_estV.UP(Rest,"GROF",S_RowsEst,exante) $ ( (NOT (ABS(v_estV.M(Rest,"GROF",S_RowsEst,exAnte)) GT EPS))
        $ SUM(mPact $ ( p_data(Rest,mPact,S_RowsEst,"nObs")
                    $ p_data(Rest,mPact,"LEVL","nObs")
                    $ PACT_TO_IO(mPact,S_RowsEst)),1)
           $ p_data(Rest,"GROF",S_RowsEst,"nObs"))

      = MAX(v_estV.UP(Rest,"GROF",S_RowsEst,exante),
             SUM(mPact $ (  p_data(Rest,mPact,S_RowsEst,"nObs")
                          $ p_data(Rest,mPact,"LEVL","nObs")
                          $ PACT_TO_IO(mPact,S_RowsEst)),

                             (   MAX(v_estV.LO(Rest,mPact,"LEVL",exAnte),v_estV.UP(Rest,mPact,"LEVL",exAnte))
                                    $ (v_estV.LO(Rest,mPact,S_RowsEst,exAnte) GT 0)
                               + MIN(v_estV.LO(Rest,mPact,"LEVL",exAnte),v_estV.UP(Rest,mPact,"LEVL",exAnte))
                                    $ (v_estV.LO(Rest,mPact,S_RowsEst,exAnte) LT 0))
                                 * v_estV.UP(Rest,mPact,S_RowsEst,exAnte)
                                 * (   0.99 $ (v_estV.LO(Rest,mPact,S_RowsEst,exAnte) LT 0)
                                     + 1.01 $ (v_estV.LO(Rest,mPact,S_RowsEst,exAnte) GT 0)))/1000 +1.);
```

Departures from CAPRI: the port's x 0.001 for CAPRI's / 1000 (estimate_nuts2.V_EstV_GROF); the domain condition and the activities in the caller (estimate_nuts2._open_bounds).

<a id="e15"></a>
## V_EstV_up_GROF_fodder (l. 243-247)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_up_GROF_fodder`: V_EstV.UP of a fodder's production with data: at least the summed upper bounds of its linked fodder.

```gams
v_estV.UP(Rest,"GROF",FODDI,exAnte) $ p_data(Rest,"GROF",FODDI,"nObs")
     = MAX(v_estV.UP(Rest,"GROF",FODDI,exAnte),SUM(feed_to_O(FODDI,FODDO), v_estV.UP(Rest,"GROF",FODDO,exAnte)));

v_estV.UP(Rest,"GROF",FODDO,exAnte) $ p_data(Rest,"GROF",FODDO,"nObs")
     = MAX(v_estV.UP(Rest,"GROF",FODDO,exAnte),SUM(feed_to_O(FODDI,FODDO), v_estV.UP(Rest,"GROF",FODDI,exAnte)));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e16"></a>
## V_EstV_lo_GROF_fodder (l. 249-253)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_lo_GROF_fodder`: V_EstV.LO of a fodder's production with data: at most the summed lower bounds of its linked fodder.

```gams
v_estV.LO(Rest,"GROF",FODDI,exAnte) $ p_data(Rest,"GROF",FODDI,"nObs")
  = MIN(v_estV.LO(Rest,"GROF",FODDI,exAnte),SUM(feed_to_O(FODDI,FODDO), v_estV.LO(Rest,"GROF",FODDO,exAnte)));

v_estV.LO(Rest,"GROF",FODDO,exAnte) $ p_data(Rest,"GROF",FODDO,"nObs")
  = MIN(v_estV.LO(Rest,"GROF",FODDO,exAnte),SUM(feed_to_O(FODDI,FODDO), v_estV.LO(Rest,"GROF",FODDI,exAnte)));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e17"></a>
## V_EstV_fx_young_animals (l. 255-257)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_fx_young_animals`: V_EstV.FX of the fixed young-animal coefficients: 1000 a head.

```gams
v_estV.FX(Rest,FIX_YAI,IYANI,Exante) $ (PACT_TO_I(FIX_YAI,IYANI) $ p_data(Rest,FIX_YAI,"LEVL","nObs")) = 1000;

v_estV.FX(Rest,FIX_YAO,OYANI,Exante) $ (PACT_TO_O(FIX_YAO,OYANI) $ p_data(Rest,FIX_YAO,"LEVL","nObs")) = 1000;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e18"></a>
## V_EstV_fx_no_ms_level (l. 260-261)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_fx_no_ms_level`: V_EstV.FX of an activity's positions where the member state's result has no level: zero.

```gams
v_estV.FX(Rest,mPact,S_RowsEst,exAnte) $ ( (NOT SUM(RaggEst, P_Result(RaggEst,mPact,"LEVL",exAnte,"Step3")))
                                            $ p_data(Rest,mPact,S_RowsEst,"nObs")) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e19"></a>
## V_EstV_lo_LOSF (l. 265-269)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_lo_LOSF`: V_EstV.LO of a fodder's losses: 90% of its production's lower bound at the member state's loss rate.

```gams
v_estV.LO(Rest,"LOSF",losfFromCoco2,exAnte) $ ( (v_estV.LO(Rest,"GROF",losfFromCoco2,exAnte) ge 0)
                                             $ (v_estV.range(Rest,"GROF",losfFromCoco2,exAnte) gt 0))
   = .9 * v_estV.LO(Rest,"GROF",losfFromCoco2,exAnte)
   * SUM(MSEst $ ESTP(MSEst,"GROF",losfFromCoco2,exAnte),
                  ESTP(MSEST,"LOSF",losfFromCoco2,exAnte)/ESTP(MSEst,"GROF",losfFromCoco2,exAnte));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e20"></a>
## V_EstV_up_LOSF (l. 271-276)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_up_LOSF`: V_EstV.UP of a fodder's losses: 110% of its production's upper bound at the member state's loss rate.

```gams
v_estV.UP(Rest,"LOSF",losfFromCoco2,exAnte) $ (   (v_estV.UP(Rest,"GROF",losfFromCoco2,exAnte) ge 0)
                                             $ (v_estV.UP(Rest,"GROF",losfFromCoco2,exAnte) lt inf)
                                             $ (v_estV.range(Rest,"GROF",losfFromCoco2,exAnte) gt 0))
   = 1.1 * v_estV.UP(Rest,"GROF",losfFromCoco2,exAnte)
   * SUM(MSEst $ ESTP(MSEst,"GROF",losfFromCoco2,exAnte),
                  ESTP(MSEST,"LOSF",losfFromCoco2,exAnte)/ESTP(MSEst,"GROF",losfFromCoco2,exAnte));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e21"></a>
## V_EstV_fx_land (l. 282-284)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_fx_land`: V_EstV.FX of the fixed land uses ARTO, INLW and KITC: their base.

```gams
v_estV.FX(REST,"ARTO","LEVL",exAnte) = P_DATA(REST,"ARTO","LEVL","BASM");
v_estV.FX(REST,"INLW","LEVL",exAnte) = P_DATA(REST,"INLW","LEVL","BASM");
v_estV.FX(REST,"KITC","LEVL",exAnte) = P_DATA(REST,"KITC","LEVL","BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the regions and the sets and the bounds it reads in the caller (estimate_nuts2._open_bounds).

<a id="e22"></a>
## V_EstV_lo_ARTIF (l. 287-292)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/est_nuts2_grid_openbound.py`, `V_EstV_lo_ARTIF`: V_EstV.LO of a region's artificial land: 99% of the smaller of the national change applied to its base and the land left beside the inland waters and UAAR's lower bound (as estimate_nuts2.gms l. 361-366).

```gams
v_estV.LO(REST,"ARTIF","LEVL",exAnte) = .99 * min( P_DATA(REST,"ARTIF","LEVL","BASM")
                                                  *P_Result(MS,"ARTIF","LEVL",ExAnte,"Step3")
                                                  /P_DATA(MS,"ARTIF","LEVL","BASM"),
                                                   P_DATA(REST,"ARTO","LEVL","BASM")
                                                  -P_DATA(Rest,"INLW","LEVL","BASM")
                                                  -v_estV.lo(Rest,"UAAR","LEVL",exAnte))    ;
```

Departures from CAPRI: only where the member state's base is nonzero (CAPRI would divide by zero); the domain in the caller (estimate_nuts2._open_bounds).
