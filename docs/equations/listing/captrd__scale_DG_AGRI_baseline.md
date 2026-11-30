# captrd/scale_DG_AGRI_baseline.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/scale_DG_AGRI_baseline.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 35 quoted blocks, 0 of them equations; 5 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [53-57](#e1) | `P_Data` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.P_Data_BAST` | ported |
| [62-66](#e2) | `P_Result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.P_Result_DgAgri_yield` | ported |
| [69-72](#e3) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_BAST_DGAgri` | ported |
| [86-88](#e4) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_UVAG_EU` | ported |
| [91-94](#e5) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_BAST_DGAgri` | ported |
| [98-102](#e6) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DGAgri1` | ported |
| [108-115](#e7) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DGAgri1` | ported |
| [121-128](#e8) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DGAgri1` | ported |
| [135-139](#e9) | `P_Result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DGAgri1` | ported |
| [144-150](#e10) | `P_Result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DGAgri1` | ported |
| [162-163](#e11) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_MrkBalee_tiny` | ported |
| [170-174](#e12) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_HCOM_INHA` | ported |
| [178-182](#e13) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_HCOM_DOMM` | ported |
| [208-211](#e14) | `p_data` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_data_RaggEst` | ported |
| [213-216](#e15) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_RaggEst_net` | ported |
| [221-223](#e16) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_nonneg` | ported |
| [229-235](#e17) | `p_data` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.BAST2` | ported |
| [237-243](#e18) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.BAST2` | ported |
| [250-257](#e19) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DGAgri1_BAST2` | ported |
| [264-272](#e20) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_COMI_DGAgri1` | ported |
| [279-286](#e21) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DGAgri1_BAST2` | ported |
| [302-305](#e22) | `p_data` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_data_RaggEst` | ported |
| [307-309](#e23) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_RaggEst_LEVL_net` | ported |
| [314-320](#e24) | `p_data` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.BAST2` | ported |
| [322-328](#e25) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.BAST2` | ported |
| [333-339](#e26) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DGAgri1_BAST2` | ported |
| [344-350](#e27) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DGAgri1_BAST2` | ported |
| [364-391](#e28) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DGAgri1_biofuels` | ported |
| [393-420](#e29) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DGAgri1_biofuels` | ported |
| [429-432](#e30) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DOMM_DGAgri1` | ported |
| [443](#e31) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DGAgri1_removed` | departure |
| [444](#e32) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DGAgri1_removed` | departure |
| [445](#e33) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DGAgri1_removed` | departure |
| [446](#e34) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DGAgri1_removed` | departure |
| [464](#e35) | `p_result` | `capri_mod.pipeline.captrd.equations.scale_DG_AGRI_baseline.p_result_DGAgri1_removed` | departure |

<a id="e1"></a>
## P_Data (l. 53-57)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `P_Data_BAST`: P_Data(Rest, ., ., "BAST"): the mean over the base years BasYrsT of the values at least 1E-12 in size (the tiny values of load_coco_data do not count), all the years' values summed.

```gams
  P_Data(Rest,S_ColsEst,S_RowsEst,"BAST")
*       ... but without tiny values introduced in load_coco_data to prevent other supports and trigger fixing to zero
      $( sum(BasYrsT $ (ABS(P_Data(Rest,S_ColsEst,S_RowsEst,BasYrsT)) GE 1E-12), 1.) )
    = sum(BasYrsT, P_Data(Rest,S_ColsEst,S_RowsEst,BasYrsT))
     /sum(BasYrsT $ (ABS(P_Data(Rest,S_ColsEst,S_RowsEst,BasYrsT)) GE 1E-12), 1.);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e2"></a>
## P_Result (l. 62-66)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `P_Result_DgAgri_yield`: P_Result(Rest, ., output, Years, "DgAgri") without one: the activity's YILD moved to its product.

```gams
P_Result(Rest,S_ColsEst,S_RowsEst,Years,"DgAgri") $ (  (NOT P_Result(Rest,S_ColsEst,S_RowsEst,Years,"DgAgri") )
                                                     $  P_Result(Rest,S_ColsEst,"YILD",Years,"DgAgri")
                                                     $  PACT_TO_Y(S_ColsEst,S_RowsEst)
                                                     $  PACT(S_ColsEst))
   = SUM(PACT_TO_Y(S_ColsEst,S_RowsEst),P_Result(Rest,S_ColsEst,"YILD",Years,"DgAgri"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e3"></a>
## p_result (l. 69-72)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_BAST_DGAgri`: p_result(., "BAST", "DGAgri"): the outlook's mean over the base years with a value (and so the EU aggregates' prices).

```gams
p_result(Rest,S_ColsEst,S_RowsEst,"BAST","DGAgri")
    $( sum(BasYrsT $ p_result(Rest,S_ColsEst,S_RowsEst,BasYrsT,"DGAgri"), 1.) )
  = sum(BasYrsT, p_result(Rest,S_ColsEst,S_RowsEst,BasYrsT,"DGAgri"))
  /sum(BasYrsT $ p_result(Rest,S_ColsEst,S_RowsEst,BasYrsT,"DGAgri"), 1.);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e4"></a>
## p_result (l. 86-88)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_UVAG_EU`: p_result(CurEuropAgg, "UVAG", ., Years, "DGAgri") without one: EU_WEST's prices.

```gams
p_result(CurEuropAgg,"UVAG",S_RowsEst,Years,"DGAgri")
    $( (not p_result(CurEuropAgg,"UVAG",S_RowsEst,Years,"DGAgri")))
  = sum(CurEUWestAgg, p_result(CurEUWestAgg,"UVAG",S_RowsEst,Years,"DGAgri")) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e5"></a>
## p_result (l. 91-94)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_BAST_DGAgri`: p_result(., "BAST", "DGAgri"): the outlook's mean over the base years with a value (and so the EU aggregates' prices).

```gams
p_result(CurEuropAgg,"UVAG",S_RowsEst,"BAST","DGAgri")
    $( sum(BasYrsT $ p_result(CurEuropAgg,"UVAG",S_RowsEst,BasYrsT,"DGAgri"), 1.) )
  = sum(BasYrsT, p_result(CurEuropAgg,"UVAG",S_RowsEst,BasYrsT,"DGAgri"))
  /sum(BasYrsT $ p_result(CurEuropAgg,"UVAG",S_RowsEst,BasYrsT,"DGAgri"), 1.);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e6"></a>
## p_result (l. 98-102)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DGAgri1`: p_result(., Years, "DGAgri1"): CAPRI's base (BAST) times the outlook's change against its own base, from the member state's own outlook, else its EU part's, else the EU27's (prices and yields).

```gams
p_result(Rest,Pric,S_RowsEst,ExAnte,"DGAgri1")
    $( p_result(Rest,Pric,S_RowsEst,"BAST","DGAgri") and (not SAMEAS(Pric,"PADM")))
  = p_data(Rest,Pric,S_RowsEst,"BAST")
    * p_result(Rest,Pric,S_RowsEst,ExAnte,"DGagri")
    / p_result(Rest,Pric,S_RowsEst,"BAST","DGAgri") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e7"></a>
## p_result (l. 108-115)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DGAgri1`: p_result(., Years, "DGAgri1"): CAPRI's base (BAST) times the outlook's change against its own base, from the member state's own outlook, else its EU part's, else the EU27's (prices and yields).

```gams
p_result(MS   ,Pric,S_RowsEst,ExAnte,"DGAgri1")
    $(  MAP_RR(RaggEst, MS)
      $ (not p_result(MS   ,Pric,S_RowsEst,ExAnte,"DGAgri1"))
      $ p_result(RaggEst,Pric,S_RowsEst,"BAST","DGAgri")
      $ (not SAMEAS(Pric,"PADM")))
  = p_data(MS   ,Pric,S_RowsEst,"BAST")
    * p_result(RaggEst,Pric,S_RowsEst,ExAnte,"DGagri")
    / p_result(RaggEst,Pric,S_RowsEst,"BAST","DGAgri") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e8"></a>
## p_result (l. 121-128)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DGAgri1`: p_result(., Years, "DGAgri1"): CAPRI's base (BAST) times the outlook's change against its own base, from the member state's own outlook, else its EU part's, else the EU27's (prices and yields).

```gams
p_result(MS   ,Pric,S_RowsEst,ExAnte,"DGAgri1")
    $(  MAP_RR(CurEUTopAgg, MS)
      $ (not p_result(MS   ,Pric,S_RowsEst,ExAnte,"DGAgri1"))
      $ p_result(CurEUTopAgg,Pric,S_RowsEst,"BAST","DGAgri")
      $ (not SAMEAS(Pric,"PADM")))
  = p_data(MS   ,Pric,S_RowsEst,"BAST")
    * p_result(CurEUTopAgg,Pric,S_RowsEst,ExAnte,"DGagri")
    / p_result(CurEUTopAgg,Pric,S_RowsEst,"BAST","DGAgri") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e9"></a>
## P_Result (l. 135-139)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DGAgri1`: p_result(., Years, "DGAgri1"): CAPRI's base (BAST) times the outlook's change against its own base, from the member state's own outlook, else its EU part's, else the EU27's (prices and yields).

```gams
P_Result(Rest,S_ColsEst,S_RowsEst,Years,"DgAgri1") $ (  P_Result(Rest,S_ColsEst,S_RowsEst,"BAST","DgAgri")
                                                     $  PACT_TO_Y(S_ColsEst,S_RowsEst)
                                                     $  PACT(S_ColsEst))
   = P_data(Rest,S_ColsEst,S_RowsEst,"BAST")
   * P_Result(Rest,S_ColsEst,S_RowsEst,Years,"DgAgri")/P_Result(Rest,S_ColsEst,S_RowsEst,"BAST","DgAgri");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e10"></a>
## P_Result (l. 144-150)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DGAgri1`: p_result(., Years, "DGAgri1"): CAPRI's base (BAST) times the outlook's change against its own base, from the member state's own outlook, else its EU part's, else the EU27's (prices and yields).

```gams
P_Result(MS,S_ColsEst,S_RowsEst,Years,"DgAgri1") $ (    (NOT P_Result(MS,S_ColsEst,S_RowsEst,Years,"DgAgri1") )
                                                     $  P_Result(RaggEst,S_ColsEst,S_RowsEst,"BAST","DgAgri")
                                                     $  MAP_RR(RaggEst, MS)
                                                     $  PACT_TO_Y(S_ColsEst,S_RowsEst)
                                                     $  PACT(S_ColsEst))
   = P_data(MS,S_ColsEst,S_RowsEst,"BAST")
   * P_Result(RaggEst,S_ColsEst,S_RowsEst,Years,"DgAgri")/P_Result(RaggEst,S_ColsEst,S_RowsEst,"BAST","DgAgri");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e11"></a>
## p_result (l. 162-163)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_MrkBalee_tiny`: p_result(rEst, MrkBalee, Rows, Years, "DGAgri") at most 1E-10 in size: removed.

```gams
p_result(rEst,MrkBalee,Rows,Years,"DGAgri") $ ( p_result(rEst,MrkBalee,Rows,Years,"DGAgri")
   and (ABS(p_result(rEst,MrkBalee,Rows,Years,"DGAgri")) LE 1.E-10)) = 0.0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e12"></a>
## p_result (l. 170-174)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_HCOM_INHA`: p_result(rEst, "HCOM", ., yearsCur, "DGAgri") without one: the per-head consumption (kg) x the population (1000) in 1000 t.

```gams
p_result(rEst,"HCOM",S_RowsEst,yearsCur,"DGAgri")
   $ (   p_result(rEst,"INHA",S_RowsEst,yearsCur,"DGAgri")
      $ (NOT p_result(rEst,"HCOM",S_RowsEst,yearsCur,"DGAgri")))
   = p_result(rEst,"INHA",S_RowsEst,yearsCur,"DGAgri")
     *SUM(MAP_RR(rEst,MS), p_data(MS,"INHA","LEVL",yearsCur)) * 0.001;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e13"></a>
## p_result (l. 178-182)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_HCOM_DOMM`: p_result(rEst, "HCOM", meats and EGGS, yearsCur, "DGAgri") without one: DOMM.

```gams
p_result(rEst,"HCOM",S_RowsEst,yearsCur,"DGAgri")
   $ (  (R_T_OAGG("MEAS",S_RowsEst) or SAMEAS(S_RowsEst,"EGGS"))
      $ p_result(rEst,"DOMM",S_RowsEst,yearsCur,"DGAgri")
      $ (NOT p_result(rEst,"HCOM",S_RowsEst,yearsCur,"DGAgri")))
   = p_result(rEst,"DOMM",S_RowsEst,yearsCur,"DGAgri");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e14"></a>
## p_data (l. 208-211)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_data_RaggEst`: p_data(RaggEst, ., ., yearsCur) without one, of the EU parts with an outlook: their members' (those without their own outlook) summed (market balances and levels).

```gams
p_data(RaggEst,MrkBalee,S_RowsEst,yearsCur) $(  SUM(exante, p_result(RaggEst,MrkBalee,S_RowsEst,exante,"DGAgri"))
                                              $ (NOT p_data(RaggEst,MrkBalee,S_RowsEst,yearsCur)))
  = SUM(MAP_RR(RaggEst,MS) $ (NOT p_result(MS,MrkBalee,S_RowsEst,yearsCur,"DGAgri")),
    p_data(MS,MrkBalee,S_RowsEst,yearsCur));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e15"></a>
## p_result (l. 213-216)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_RaggEst_net`: p_result(RaggEst, MrkBalee, ., yearsCur, "DGAgri"): the EU part's outlook net of its members' own.

```gams
p_result(RaggEst,MrkBalee,S_RowsEst,yearsCur,"DGAgri")
    $ p_result(RaggEst,MrkBalee,S_RowsEst,yearsCur,"DGAgri")
  = p_result(RaggEst,MrkBalee,S_RowsEst,yearsCur,"DGAgri")
  - SUM(MAP_RR(RaggEst,MS),p_result(MS,MrkBalee,S_RowsEst,yearsCur,"DGAgri"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e16"></a>
## p_result (l. 221-223)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_nonneg`: p_result(rEst, MrkBalee, ., yearsCur, "DGAgri") of the balance positions but INTP and NTRD: not below zero.

```gams
p_result(rEst,MrkBalee,S_RowsEst,yearsCur,"DGAgri")
  $ ((NOT SAMEAS(MrkBalee,"INTP")) $ (NOT SAMEAS(MrkBalee,"NTRD")))
  = MAX(0.,p_result(rEst,MrkBalee,S_RowsEst,yearsCur,"DGAgri"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e17"></a>
## p_data (l. 229-235)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `BAST2`: p_data / p_result(RaggEst, ., ., "BAST2"[, "DGAgri"]): the EU part's mean over the base years where both CAPRI and the outlook have a value.

```gams
p_data(RaggEst,MrkBalee,S_RowsEst,"BAST2")
    $ sum(BasYrsT $(  p_data(RaggEst,MrkBalee,S_RowsEst,BasYrsT)
                    $ p_result(RaggEst,MrkBalee,S_RowsEst,BasYrsT,"DGAgri")), 1)
  = sum(BasYrsT $ (p_result(RaggEst,MrkBalee,S_RowsEst,BasYrsT,"DGAgri")),
                   p_data(RaggEst,MrkBalee,S_RowsEst,BasYrsT))
    / sum(BasYrsT $(  p_data(RaggEst,MrkBalee,S_RowsEst,BasYrsT)
                    $ p_result(RaggEst,MrkBalee,S_RowsEst,BasYrsT,"DGAgri")), 1) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e18"></a>
## p_result (l. 237-243)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `BAST2`: p_data / p_result(RaggEst, ., ., "BAST2"[, "DGAgri"]): the EU part's mean over the base years where both CAPRI and the outlook have a value.

```gams
p_result(RaggEst,MrkBalee,S_RowsEst,"BAST2","DGAgri")
        $ sum(BasYrsT $(   p_result(RaggEst,MrkBalee,S_RowsEst,BasYrsT,"DGAgri")
                         $ p_data(RaggEst,MrkBalee,S_RowsEst,BasYrsT)), 1)
  = sum(BasYrsT $(p_data(RaggEst,MrkBalee,S_RowsEst,BasYrsT)),
    p_result(RaggEst,MrkBalee,S_RowsEst,BasYrsT,"DGAgri"))
        / sum(BasYrsT $ (  p_result(RaggEst,MrkBalee,S_RowsEst,BasYrsT,"DGAgri")
                         $ p_data(RaggEst,MrkBalee,S_RowsEst,BasYrsT)), 1) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e19"></a>
## p_result (l. 250-257)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DGAgri1_BAST2`: p_result(., yearsCur, "DGAgri1") of the market balances and the levels: the outlook times CAPRI's base over its own (BAST2 for the EU parts, BAST for the member states).

```gams
p_result(RaggEst,MrkBalee,S_RowsEst,yearsCur,"DGAgri1")
    $ (  p_result(RaggEst,MrkBalee,S_RowsEst,yearsCur,"DGAgri")
       $ (NOT SAMEAS(MrkBalee,"NTRD"))
       $ p_data(RaggEst,MrkBalee,S_RowsEst,"BAST2")
       $ p_result(RaggEst,MrkBalee,S_RowsEst,"BAST2","DGAgri") )
  = p_result(RaggEst,MrkBalee,S_RowsEst,yearsCur,"DGAgri")
    * p_data(RaggEst,MrkBalee,S_RowsEst,"BAST2")
    / p_result(RaggEst,MrkBalee,S_RowsEst,"BAST2","DGAgri") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e20"></a>
## p_result (l. 264-272)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_COMI_DGAgri1`: p_result(RaggEst, DOMM / PRCM, "COMI", yearsCur, "DGAgri1") without an outlook: from GROF's, at CAPRI's base over GROF's.

```gams
p_result(RaggEst,MrkBalee,"COMI",yearsCur,"DGAgri1")
    $ (  (NOT p_result(RaggEst,MrkBalee,"COMI",yearsCur,"DGAgri"))
       $ p_result(RaggEst,"GROF","COMI",yearsCur,"DGAgri")
       $ (SAMEAS(MrkBalee,"DOMM") or SAMEAS(MrkBalee,"PRCM"))
       $ p_data(RaggEst,MrkBalee,"COMI","BAST2")
       $ p_result(RaggEst,"GROF","COMI","BAST2","DGAgri") )
  = p_result(RaggEst,"GROF","COMI",yearsCur,"DGAgri")
    * p_data(RaggEst,MrkBalee,"COMI","BAST2")
    / p_result(RaggEst,"GROF","COMI","BAST2","DGAgri") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e21"></a>
## p_result (l. 279-286)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DGAgri1_BAST2`: p_result(., yearsCur, "DGAgri1") of the market balances and the levels: the outlook times CAPRI's base over its own (BAST2 for the EU parts, BAST for the member states).

```gams
p_result(MS,MrkBalee,S_RowsEst,yearsCur,"DGAgri1")
    $ (  p_result(MS,MrkBalee,S_RowsEst,yearsCur,"DGAgri")
       $ (NOT SAMEAS(MrkBalee,"NTRD"))
       $ p_data(MS,MrkBalee,S_RowsEst,"BAST")
       $ p_result(MS,MrkBalee,S_RowsEst,"BAST","DGAgri") )
  = p_result(MS,MrkBalee,S_RowsEst,yearsCur,"DGAgri")
    * p_data(MS,MrkBalee,S_RowsEst,"BAST")
    / p_result(MS,MrkBalee,S_RowsEst,"BAST","DGAgri") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e22"></a>
## p_data (l. 302-305)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_data_RaggEst`: p_data(RaggEst, ., ., yearsCur) without one, of the EU parts with an outlook: their members' (those without their own outlook) summed (market balances and levels).

```gams
p_data(RaggEst,S_ColsEst,"LEVL",yearsCur) $(  SUM(ExAnte,p_result(RaggEst,S_ColsEst,"LEVL",Exante,"DGAgri"))
                                            $ (NOT p_data(RaggEst,S_ColsEst,"LEVL",yearsCur)))
  = SUM(MAP_RR(RaggEst,MS) $ (NOT p_result(MS,S_ColsEst,"LEVL",yearsCur,"DGAgri")),
    p_data(MS,S_ColsEst,"LEVL",yearsCur));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e23"></a>
## p_result (l. 307-309)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_RaggEst_LEVL_net`: p_result(RaggEst, ., "LEVL", yearsCur, "DGAgri"): the EU part's level net of its members' own, not below zero.

```gams
p_result(RaggEst,S_ColsEst,"LEVL",yearsCur,"DGAgri")
   = MAX(0,p_result(RaggEst,S_ColsEst,"LEVL",yearsCur,"DGAgri")
     -SUM(MAP_RR(RaggEst,MS),p_result(MS,S_ColsEst,"LEVL",yearsCur,"DGAgri")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e24"></a>
## p_data (l. 314-320)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `BAST2`: p_data / p_result(RaggEst, ., ., "BAST2"[, "DGAgri"]): the EU part's mean over the base years where both CAPRI and the outlook have a value.

```gams
p_data(RaggEst,S_ColsEst,"LEVL","BAST2")
    $ sum(BasYrsT $(  p_data(RaggEst,S_ColsEst,"LEVL",BasYrsT)
                    $ p_result(RaggEst,S_ColsEst,"LEVL",BasYrsT,"DGAgri")), 1)
  = sum(BasYrsT $(p_result(RaggEst,S_ColsEst,"LEVL",BasYrsT,"DGAgri")),
    p_data(RaggEst,S_ColsEst,"LEVL",BasYrsT))
    / sum(BasYrsT $(  p_data(RaggEst,S_ColsEst,"LEVL",BasYrsT)
                    $ p_result(RaggEst,S_ColsEst,"LEVL",BasYrsT,"DGAgri")), 1) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e25"></a>
## p_result (l. 322-328)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `BAST2`: p_data / p_result(RaggEst, ., ., "BAST2"[, "DGAgri"]): the EU part's mean over the base years where both CAPRI and the outlook have a value.

```gams
p_result(RaggEst,S_ColsEst,"LEVL","BAST2","DGAgri")
    $ sum(BasYrsT $ (  p_result(RaggEst,S_ColsEst,"LEVL",BasYrsT,"DGAgri")
                     $ p_data(RaggEst,S_ColsEst,"LEVL",BasYrsT)), 1)
  = sum(BasYrsT $(p_data(RaggEst,S_ColsEst,"LEVL",BasYrsT)),
    p_result(RaggEst,S_ColsEst,"LEVL",BasYrsT,"DGAgri"))
    / sum(BasYrsT $(  p_result(RaggEst,S_ColsEst,"LEVL",BasYrsT,"DGAgri")
                    $ p_data(RaggEst,S_ColsEst,"LEVL",BasYrsT)), 1) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e26"></a>
## p_result (l. 333-339)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DGAgri1_BAST2`: p_result(., yearsCur, "DGAgri1") of the market balances and the levels: the outlook times CAPRI's base over its own (BAST2 for the EU parts, BAST for the member states).

```gams
p_result(RaggEst,S_ColsEst,"LEVL",yearsCur,"DGAgri1")
    $ (  p_result(RaggEst,S_ColsEst,"LEVL",yearsCur,"DGAgri")
       $ p_data(RaggEst,S_ColsEst,"LEVL","BAST2")
       $ p_result(RaggEst,S_ColsEst,"LEVL","BAST2","DGAgri") )
  = p_result(RaggEst,S_ColsEst,"LEVL",yearsCur,"DGAgri")
    * p_data(RaggEst,S_ColsEst,"LEVL","BAST2")
    / p_result(RaggEst,S_ColsEst,"LEVL","BAST2","DGAgri") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e27"></a>
## p_result (l. 344-350)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DGAgri1_BAST2`: p_result(., yearsCur, "DGAgri1") of the market balances and the levels: the outlook times CAPRI's base over its own (BAST2 for the EU parts, BAST for the member states).

```gams
p_result(MS,S_ColsEst,"LEVL",yearsCur,"DGAgri1")
    $ (  p_result(MS,S_ColsEst,"LEVL",yearsCur,"DGAgri")
       $ p_data(MS,S_ColsEst,"LEVL","BAST")
       $ p_result(MS,S_ColsEst,"LEVL","BAST","DGAgri") )
  = p_result(MS,S_ColsEst,"LEVL",yearsCur,"DGAgri")
    * p_data(MS,S_ColsEst,"LEVL","BAST")
    / p_result(MS,S_ColsEst,"LEVL","BAST","DGAgri") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e28"></a>
## p_result (l. 364-391)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DGAgri1_biofuels`: p_result(RaggEst, ., fuels / BIOF, yearsCur, "DGAgri1"): the outlook times CAPRI's base over its own where the factor lies in (0, 2); else the difference added (at least 1E-13 where not both negative).

```gams
  p_result(RaggEst,MrkBalee,fuels,yearsCur,"DGAgri1")
    $ ( p_result(RaggEst,MrkBalee,fuels,yearsCur,"DGAgri")
      $ p_result(RaggEst,MrkBalee,fuels,"BAST2","DGAgri")
      )

    = p_result(RaggEst,MrkBalee,fuels,yearsCur,"DGAgri")

*  relative diff. between CAPRI and AGLINK historical data added (last expost year)
    * (p_data(RaggEst,MrkBalee,fuels,"BAST2")/p_result(RaggEst,MrkBalee,fuels,"BAST2","DGAgri"))
    $ ( (p_data(RaggEst,MrkBalee,fuels,"BAST2") gt 0)
      $ ((p_data(RaggEst,MrkBalee,fuels,"BAST2")/p_result(RaggEst,MrkBalee,fuels,"BAST2","DGAgri")) lt 2))

*  Correcting difference with conditionals if correction factor would be dangerous (too large or zero):

*             case 1: for NTRD that does not require further measures:
    +(( p_result(RaggEst,MrkBalee,fuels,yearsCur,"DGAgri")
      + p_data(RaggEst,MrkBalee,fuels,"BAST2")- p_result(RaggEst,MrkBalee,fuels,"BAST2","DGAgri"))
    $ ((p_data(RaggEst,MrkBalee,fuels,"BAST2")+ p_result(RaggEst,MrkBalee,fuels,"BAST2","DGAgri")) lt 0)

*             case 3: variables initialised positive should stay positive:
    +max(1.e-13, p_result(RaggEst,MrkBalee,fuels,yearsCur,"DGAgri")
                +(p_data(RaggEst,MrkBalee,fuels,"BAST2")- p_result(RaggEst,MrkBalee,fuels,"BAST2","DGAgri")))
    $ ((p_data(RaggEst,MrkBalee,fuels,"BAST2")+ p_result(RaggEst,MrkBalee,fuels,"BAST2","DGAgri")) ge 0)
      )
    $ (not ( (p_data(RaggEst,MrkBalee,fuels,"BAST2") gt 0)
           $ ((p_data(RaggEst,MrkBalee,fuels,"BAST2")/p_result(RaggEst,MrkBalee,fuels,"BAST2","DGAgri")) lt 2)))

   ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e29"></a>
## p_result (l. 393-420)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DGAgri1_biofuels`: p_result(RaggEst, ., fuels / BIOF, yearsCur, "DGAgri1"): the outlook times CAPRI's base over its own where the factor lies in (0, 2); else the difference added (at least 1E-13 where not both negative).

```gams
  p_result(RaggEst,"BIOF",s_rowsEst,yearsCur,"DGAgri1")
    $ ( p_result(RaggEst,"BIOF",s_rowsEst,yearsCur,"DGAgri")
      $ p_result(RaggEst,"BIOF",s_rowsEst,"BAST2","DGAgri")
      )

    = p_result(RaggEst,"BIOF",s_rowsEst,yearsCur,"DGAgri")

*  relative diff. between CAPRI and AGLINK historical data added (last expost year)
    * (p_data(RaggEst,"BIOF",s_rowsEst,"BAST2")/p_result(RaggEst,"BIOF",s_rowsEst,"BAST2","DGAgri"))
    $ ( (p_data(RaggEst,"BIOF",s_rowsEst,"BAST2") gt 0)
      $ ((p_data(RaggEst,"BIOF",s_rowsEst,"BAST2")/p_result(RaggEst,"BIOF",s_rowsEst,"BAST2","DGAgri")) lt 2))

*  Correcting difference with conditionals if correction factor would be dangerous (too large or zero):

*             case 1: for NTRD that does not require further measures:
    +((  p_result(RaggEst,"BIOF",s_rowsEst,yearsCur,"DGAgri")
      +  p_data(RaggEst,"BIOF",s_rowsEst,"BAST2")- p_result(RaggEst,"BIOF",s_rowsEst,"BAST2","DGAgri"))
    $ ((p_data(RaggEst,"BIOF",s_rowsEst,"BAST2")+ p_result(RaggEst,"BIOF",s_rowsEst,"BAST2","DGAgri")) lt 0)

*             case 3: variables initialised positive should stay positive:
    +max(1.e-13, p_result(RaggEst,"BIOF",s_rowsEst,yearsCur,"DGAgri")
                +(p_data(RaggEst,"BIOF",s_rowsEst,"BAST2")- p_result(RaggEst,"BIOF",s_rowsEst,"BAST2","DGAgri")))
    $ ((p_data(RaggEst,"BIOF",s_rowsEst,"BAST2")+ p_result(RaggEst,"BIOF",s_rowsEst,"BAST2","DGAgri")) ge 0)
      )
    $ (not ( (p_data(RaggEst,"BIOF",s_rowsEst,"BAST2") gt 0)
           $ ((p_data(RaggEst,"BIOF",s_rowsEst,"BAST2")/p_result(RaggEst,"BIOF",s_rowsEst,"BAST2","DGAgri")) lt 2)))

   ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e30"></a>
## p_result (l. 429-432)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DOMM_DGAgri1`: p_result(RaggEst, "DOMM", ., yearsCur, "DGAgri1"): the EU part's DOMM from its positions (DOMPOS).

```gams
p_result(RaggEst,"DOMM",S_RowsEst,yearsCur,"DGAgri1")
   $ (  SUM(DOMPOS, p_result(RaggEst,DOMPOS,S_RowsEst,yearsCur,"DGAgri1"))
      $ p_result(RaggEst,"DOMM",S_RowsEst,yearsCur,"DGAgri1"))
   = SUM(DOMPOS, p_result(RaggEst,DOMPOS,S_RowsEst,yearsCur,"DGAgri1"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (scale_dgagri.scale).

<a id="e31"></a>
## p_result (l. 443)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DGAgri1_removed`: p_result(., yearsCur, "DGAgri1") of seed and losses (SEDF, SEDM, LOSF, LOSM), and of the EU27: removed.

```gams
p_result(Rest,"SEDF",S_RowsEst,yearsCur,"DGAgri1")     = 0;
```

Departures from CAPRI: reg_cols_rows_dropAglink2014 (l. 456) is empty in the reference run and not ported; the domain in the caller (scale_dgagri.scale).

<a id="e32"></a>
## p_result (l. 444)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DGAgri1_removed`: p_result(., yearsCur, "DGAgri1") of seed and losses (SEDF, SEDM, LOSF, LOSM), and of the EU27: removed.

```gams
p_result(Rest,"SEDM",S_RowsEst,yearsCur,"DGAgri1")     = 0;
```

Departures from CAPRI: reg_cols_rows_dropAglink2014 (l. 456) is empty in the reference run and not ported; the domain in the caller (scale_dgagri.scale).

<a id="e33"></a>
## p_result (l. 445)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DGAgri1_removed`: p_result(., yearsCur, "DGAgri1") of seed and losses (SEDF, SEDM, LOSF, LOSM), and of the EU27: removed.

```gams
p_result(Rest,"LOSF",S_RowsEst,yearsCur,"DGAgri1")     = 0;
```

Departures from CAPRI: reg_cols_rows_dropAglink2014 (l. 456) is empty in the reference run and not ported; the domain in the caller (scale_dgagri.scale).

<a id="e34"></a>
## p_result (l. 446)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DGAgri1_removed`: p_result(., yearsCur, "DGAgri1") of seed and losses (SEDF, SEDM, LOSF, LOSM), and of the EU27: removed.

```gams
p_result(Rest,"LOSM",S_RowsEst,yearsCur,"DGAgri1")     = 0;
```

Departures from CAPRI: reg_cols_rows_dropAglink2014 (l. 456) is empty in the reference run and not ported; the domain in the caller (scale_dgagri.scale).

<a id="e35"></a>
## p_result (l. 464)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/scale_DG_AGRI_baseline.py`, `p_result_DGAgri1_removed`: p_result(., yearsCur, "DGAgri1") of seed and losses (SEDF, SEDM, LOSF, LOSM), and of the EU27: removed.

```gams
p_result(CurEUTopAgg,S_ColsEst,S_RowsEst,yearsCur,"DGAgri1") = 0 ;
```

Departures from CAPRI: reg_cols_rows_dropAglink2014 (l. 456) is empty in the reference run and not ported; the domain in the caller (scale_dgagri.scale).
