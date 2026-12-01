# captrd/aggreg_and_report.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/aggreg_and_report.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 35 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [70-71](#e1) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_MAPR_HFCS` | ported |
| [73-77](#e2) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_HCOS_HFCS_MS` | ported |
| [79-81](#e3) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_HCOM_HFCS_MS` | ported |
| [89-92](#e4) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_DGAgri_REGAGG` | ported |
| [116-119](#e5) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_sum_REGAGG` | ported |
| [132-134](#e6) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_INHA_rows_REGAGG` | ported |
| [139-141](#e7) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_EXPE_REGAGG` | ported |
| [147-150](#e8) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_IO_REGAGG` | ported |
| [152-153](#e9) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_YILD_REGAGG` | ported |
| [159-160](#e10) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_UVAG` | ported |
| [162-163](#e11) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_UVAD` | ported |
| [165-166](#e12) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_CCSP` | ported |
| [170-172](#e13) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_TOOU_REGAGG` | ported |
| [176-179](#e14) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_HCOS_HFCS_regAgg` | ported |
| [203-204](#e15) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_OAGG` | ported |
| [208-209](#e16) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_S1COM_HFCS` | ported |
| [217](#e17) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_INHA_OAGG` | ported |
| [222-223](#e18) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_CSSP_OAGG` | ported |
| [233-234](#e19) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_PROD_act` | ported |
| [241-242](#e20) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_PIGL00_Herd_ExpostT` | ported |
| [243-246](#e21) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_PIGL00_Herd_exanteT` | ported |
| [254-255](#e22) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_Days_REGAGG` | ported |
| [256-257](#e23) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_PIGF_YDays_REGAGG` | ported |
| [262-264](#e24) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_ActAggT_LEVL` | ported |
| [266-268](#e25) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_ActAggT_HERD` | ported |
| [270-271](#e26) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_ActAggT_DAYS` | ported |
| [274-276](#e27) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_ActAggT_TOOU` | ported |
| [279-280](#e28) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_ActAggT_PROD` | ported |
| [282-283](#e29) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_ActAggT_YILD` | ported |
| [290-291](#e30) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_PRIC` | ported |
| [293](#e31) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_DEMD` | ported |
| [294](#e32) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_DOMM` | ported |
| [296](#e33) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_NTRD` | ported |
| [298-299](#e34) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_PROD_O` | ported |
| [301](#e35) | `P_Result` | `capri_mod.pipeline.captrd.equations.aggreg_and_report.p_result_Lst_Expost_meta` | ported |

<a id="e1"></a>
## P_Result (l. 70-71)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_MAPR_HFCS`: MAPR.HFCS of a member state in an ex-ante year: isoglucose made from the maize processed (PRCI.MAIZ) at the coefficient of MAIZ (0.6, baseline/load_aglink2023dgAgri.gms l. 44-47).

```gams
P_Result(MSincl,"MAPR","HFCS",ExAnte,Scen)
 = P_Result(MSincl,"PRCI","MAIZ",ExAnte,Scen) * p_coefHFCS("MAIZ");
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e2"></a>
## P_Result (l. 73-77)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_HCOS_HFCS_MS`: HCOS.HFCS of a member state in an ex-ante year: the isoglucose share of sweetener consumption, DG AGRI's of the Aglink regions CurEuropAgg the member belongs to (MS_TO_RMSAGG), summed over them.

```gams
   P_Result(MSincl,"HCOS","HFCS",ExAnte,Scen)
    = SUM(MS_TO_RMSAGG(MSincl,CurEuropAgg), P_Result(CurEuropAgg,"HCOS","HFCS",ExAnte,"DGAgri")
*                    - Special case PRCI (for HFCS) has been entered as an expert support => no DG agri support on MS level
                                          + SUM(Lst_DGAgri, P_Result(CurEuropAgg,"HCOS","HFCS",Lst_DGAgri,"DGAgri"))
                                          $ (OrdT(exAnte) GT OrdT("%lst_dgagri%")));
```

Departures from CAPRI: none in the arithmetic: the sum over the member's aggregates is CAPRI's (a member of two of CurEuropAgg, as EU014000 and EU27yr19, would get the sum of both shares; DG AGRI's data of the reference run hold no HCOS.HFCS, so the sum is zero there); the loops in the caller (aggreg_report.aggreg_and_report).

<a id="e3"></a>
## P_Result (l. 79-81)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_HCOM_HFCS_MS`: HCOM.HFCS of a member state in an ex-ante year: the isoglucose consumption from the sugar consumption and the share, HCOM.SUGA x s / (1 - s).

```gams
P_Result(MSincl,"HCOM","HFCS",ExAnte,Scen)
 = P_Result(MSincl,"HCOM","SUGA",ExAnte,Scen)
 * P_Result(MSincl,"HCOS","HFCS",ExAnte,Scen)/(1-P_Result(MSincl,"HCOS","HFCS",ExAnte,Scen));
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e4"></a>
## P_Result (l. 89-92)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_DGAgri_REGAGG`: DGAgri of a regional aggregate (the market balance positions and the activity levels): its own where it has one, otherwise the sum of its members'.

```gams
P_Result(REGAGG,MrkBalee,S_RowsEst,YearsCur,"DGAgri")
 = P_Result(REGAGG,MrkBalee,S_RowsEst,YearsCur,"DGAgri")
   + SUM(REGAGG_FROM_MS(REGAGG,MS), P_Result(MS,MrkBalee,S_RowsEst,YearsCur,"DGAgri"))
   $ (NOT P_Result(REGAGG,MrkBalee,S_RowsEst,YearsCur,"DGAgri"));
```

Departures from CAPRI: none in the arithmetic (the same rule for LEVL, l. 97-100); the loops in the caller (aggreg_report.aggreg_and_report).

<a id="e5"></a>
## P_Result (l. 116-119)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_sum_REGAGG`: A regional aggregate's position as the sum of its member states' (REGAGG_FROM_MS): DGAgri1 (l. 94-95, 102-103), the activity levels and the population (l. 116-119), the market balance positions (l. 125-126), the herds (l. 249-252).

```gams
P_Result(REGAGG,S_ColsEst,"LEVL",Years,Scen)
   = SUM(REGAGG_FROM_MS(REGAGG,MS), P_Result(MS,S_ColsEst,"LEVL",Years,Scen));
P_Result(REGAGG,"INHA","LEVL",Years,Scen)
   = SUM(REGAGG_FROM_MS(REGAGG,MS), P_Result(MS,"INHA","LEVL",Years,Scen));
```

Departures from CAPRI: none in the arithmetic; the same sum for the statements of l. 94-95, 102-103, 125-126 and 249-252; the loops in the caller (aggreg_report.aggreg_and_report).

<a id="e6"></a>
## P_Result (l. 132-134)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_INHA_rows_REGAGG`: Per caput consumption of a regional aggregate (INHA of a row other than LEVL): the members' weighted by their population. terms: (INHA of the row, INHA.LEVL) per member; inha_levl: the aggregate's INHA.LEVL.

```gams
P_Result(REGAGG,"INHA",S_RowsEst,Years,Scen)  $ ((NOT SAMEAS(S_RowsEst,"LEVL")) $ P_Result(REGAGG,"INHA","LEVL",Years,Scen))
   = SUM(REGAGG_FROM_MS(REGAGG,MS), P_Result(MS,"INHA",S_RowsEst,Years,Scen)*P_Result(MS,"INHA","LEVL",Years,Scen))
   / P_Result(REGAGG,"INHA","LEVL",Years,Scen);
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e7"></a>
## P_Result (l. 139-141)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_EXPE_REGAGG`: Per caput expenditure of a regional aggregate (EXPE): the members' weighted by their population. terms: (EXPE, INHA.LEVL) per member; inha_levl: the aggregate's INHA.LEVL.

```gams
P_Result(REGAGG,"EXPE",S_RowsEst,Years,Scen)  $ (P_Result(REGAGG,"HCOM",S_RowsEst,Years,Scen) $ P_Result(REGAGG,"INHA","LEVL",Years,Scen))
   = SUM(REGAGG_FROM_MS(REGAGG,MS), P_Result(MS,"EXPE",S_RowsEst,Years,Scen)* P_Result(MS,"INHA","LEVL",Years,Scen))
   / P_Result(REGAGG,"INHA","LEVL",Years,Scen);
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e8"></a>
## P_Result (l. 147-150)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_IO_REGAGG`: An input or output coefficient of an activity of a regional aggregate (PACT_TO_IO): the members' weighted by their activity levels. terms: (LEVL, the coefficient) per member; levl: the aggregate's LEVL.

```gams
P_Result(REGAGG,MPACT,S_RowsEst,Years,Scen)  $ (PACT_TO_IO(MPACT,S_RowsEst)
   and (P_Result(REGAGG,MPACT,"LEVL",Years,Scen)GT eps))
   = SUM(REGAGG_FROM_MS(REGAGG,MS), P_Result(MS,MPACT,"LEVL",Years,Scen)*
     P_Result(MS,MPACT,S_RowsEst,Years,Scen)) / P_Result(REGAGG,MPACT,"LEVL",Years,Scen);
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e9"></a>
## P_Result (l. 152-153)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_YILD_REGAGG`: YILD of an activity of a regional aggregate: the sum of its output coefficients (PACT_TO_Y).

```gams
P_Result(REGAGG,MPACT,"YILD",Years,Scen)  $  P_Result(REGAGG,MPACT,"LEVL",Years,Scen)
 = SUM(PACT_TO_Y(MPACT,O), P_Result(REGAGG,MPACT,O,Years,Scen));
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e10"></a>
## P_Result (l. 159-160)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_UVAG`: UVAG, the unit value at the farm gate: EAAG / GROF x 1000 (the regional aggregates' rows, l. 159-160; the product groups of the aggregates and member states, l. 214-215).

```gams
P_Result(REGAGG,"UVAG",S_RowsEst,Years,Scen) $ P_Result(REGAGG,"GROF",S_RowsEst,Years,Scen)
   = P_Result(REGAGG,"EAAG",S_RowsEst,Years,Scen) / P_Result(REGAGG,"GROF",S_RowsEst,Years,Scen) * 1000.;
```

Departures from CAPRI: none in the arithmetic (the same for the groups, l. 214-215); the loops in the caller (aggreg_report.aggreg_and_report).

<a id="e11"></a>
## P_Result (l. 162-163)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_UVAD`: UVAD, the consumer price: EXPE / INHA x 1000 (per caput expenditure over per caput consumption; the regional aggregates' rows, l. 162-163; the groups, l. 219-220).

```gams
P_Result(REGAGG,"UVAD",S_RowsEst,Years,Scen)  $ P_Result(REGAGG,"INHA",S_RowsEst,Years,Scen)
   =  P_Result(REGAGG,"EXPE",S_RowsEst,Years,Scen)/P_Result(REGAGG,"INHA",S_RowsEst,Years,Scen) * 1000.;
```

Departures from CAPRI: none in the arithmetic (the same for the groups, l. 219-220); the loops in the caller (aggreg_report.aggreg_and_report).

<a id="e12"></a>
## P_Result (l. 165-166)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_CCSP`: The consumer price margin UVAD - UVAG of a regional aggregate's row. CAPRI writes it to the column "CCSP", not to CSSP, the column of the estimation (S_ColsEst) and of the groups (l. 222-223): the aggregates' rows get no CSSP and the reporting (ColsOut) has no CCSP.

```gams
P_Result(REGAGG,"CCSP",S_RowsEst,Years,Scen)  $ (P_Result(REGAGG,"UVAG",S_RowsEst,Years,Scen) and P_Result(REGAGG,"UVAD",S_RowsEst,Years,Scen))
   = P_Result(REGAGG,"UVAD",S_RowsEst,Years,Scen)  - P_Result(REGAGG,"UVAG",S_RowsEst,Years,Scen);
```

Departures from CAPRI: none: the column CCSP is kept as coded (CAPRI-ERROR, a typo of CSSP; KNOWN_ISSUES); the loops in the caller (aggreg_report.aggreg_and_report).

<a id="e13"></a>
## P_Result (l. 170-172)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_TOOU_REGAGG`: TOOU, the revenue of an activity of a regional aggregate: its input and output coefficients (PACT_TO_IO) valued at the aggregate's UVAG, x 0.001. terms: (the coefficient, UVAG of the row).

```gams
P_Result(REGAGG,MPACT,"TOOU",Years,Scen)  $ P_Result(REGAGG,MPACT,"LEVL",Years,Scen)
   = SUM( S_RowsEst $ PACT_TO_IO(MPACT,S_RowsEst), P_Result(REGAGG,MPACT,S_RowsEst,Years,Scen) *
     P_Result(REGAGG,"UVAG",S_RowsEst,Years,Scen)) * 0.001;
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e14"></a>
## P_Result (l. 176-179)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_HCOS_HFCS_regAgg`: HCOS.HFCS of a regional aggregate in an ex-ante year: isoglucose over isoglucose and sugar consumption.

```gams
P_Result(regAgg,"HCOS","HFCS",ExAnte,Scen)
   $(P_Result(regAgg,"HCOM","HFCS",ExAnte,Scen)+P_Result(regAgg,"HCOM","SUGA",ExAnte,Scen))
   = P_Result(regAgg,"HCOM","HFCS",ExAnte,Scen)
   /(P_Result(regAgg,"HCOM","HFCS",ExAnte,Scen)+P_Result(regAgg,"HCOM","SUGA",ExAnte,Scen))
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e15"></a>
## P_Result (l. 203-204)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_OAGG`: A market balance position of a product group (OAGG) where it has none: the sum over the group's rows (R_T_OAGG), for the regional aggregates and the member states.

```gams
P_Result(ROut,MrkBaleE,OAGG,Years,Scen) $ (NOT P_Result(ROut,MrkBaleE,OAGG,Years,Scen))
     = SUM(R_T_OAGG(OAGG,ROWS),  P_Result(ROut,MrkBaleE,ROWS,Years,Scen));
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e16"></a>
## P_Result (l. 208-209)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_S1COM_HFCS`: S1COM.HFCS, the self-sufficiency of isoglucose: production over consumption.

```gams
P_Result(rOut,"S1COM","HFCS",ExAnte,Scen) $ P_Result(rOut,"HCOM","HFCS",ExAnte,Scen)
 = P_Result(rOut,"MAPR","HFCS",ExAnte,Scen)/P_Result(rOut,"HCOM","HFCS",ExAnte,Scen);
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e17"></a>
## P_Result (l. 217)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_INHA_OAGG`: Per caput consumption of a product group: the sum over its rows.

```gams
P_Result(ROut,"INHA" ,OAGG,Years,Scen)    = SUM(R_T_OAGG(OAGG,ROWS),  P_Result(ROut,"INHA" ,ROWS,Years,Scen));
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e18"></a>
## P_Result (l. 222-223)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_CSSP_OAGG`: CSSP of a product group: UVAD - UVAG.

```gams
P_Result(ROut,"CSSP",OAGG,Years,Scen) $ (P_Result(ROut,"UVAD",OAGG,Years,Scen) and P_Result(ROut,"UVAG",OAGG,Years,Scen))
    = P_Result(ROut,"UVAD",OAGG,Years,Scen) - P_Result(ROut,"UVAG",OAGG,Years,Scen);
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e19"></a>
## P_Result (l. 233-234)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_PROD_act`: PROD of an estimated column: LEVL x YILD x 0.001 (also for BASM).

```gams
P_Result(ROut,S_ColsEst,"PROD",Years,Scen)
    = P_Result(ROut,S_ColsEst,"LEVL",Years,Scen) * P_Result(ROut,S_ColsEst,"YILD",Years,Scen) * 0.001;
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e20"></a>
## P_Result (l. 241-242)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_PIGL00_Herd_ExpostT`: The piglets' herd in an ex-post year: the piglets produced (GROF.YPIG) x the days a piglet is kept (PIGF.YDAYS of p_data) / 365.

```gams
P_Result(MS,"PIGL00","Herd",ExpostT,Scen)
  =   P_Result(MS,"GROF","YPIG",ExpostT,Scen)  * P_Result(MS,"PIGF","YDAYS",ExpostT,"p_data") / 365;
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e21"></a>
## P_Result (l. 243-246)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_PIGL00_Herd_exanteT`: The piglets' herd in an ex-ante year without data: as l. 241-242 with PIGF.YDAYS of BAST, or of BASM without BAST.

```gams
P_Result(MS,"PIGL00","Herd",exanteT,Scen)
  =   P_Result(MS,"GROF","YPIG",exanteT,Scen)
  *  ( P_Result(MS,"PIGF","YDAYS",exanteT,"BAST")
     + P_Result(MS,"PIGF","YDAYS",exanteT,"BASM") $ (not P_Result(MS,"PIGF","YDAYS",exanteT,"BAST")))/ 365;
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e22"></a>
## P_Result (l. 254-255)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_Days_REGAGG`: DAYS of an animal activity of a regional aggregate: Herd / LEVL x 365.

```gams
P_Result(REGAGG,MAACT,"Days",Years,Scen) $ P_Result(REGAGG,MAACT,"LEVL",Years,Scen)
  = P_Result(REGAGG,MAACT,"Herd",Years,Scen) / P_Result(REGAGG,MAACT,"LEVL",Years,Scen) *365;
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e23"></a>
## P_Result (l. 256-257)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_PIGF_YDays_REGAGG`: PIGF.YDays of a regional aggregate: the piglets' herd / GROF.YPIG x 365.

```gams
P_Result(REGAGG,"PIGF","YDays",Years,Scen) $ P_Result(REGAGG,"GROF","YPIG",Years,Scen)
  = P_Result(REGAGG,"PIGL00","Herd",Years,Scen) / P_Result(REGAGG,"GROF","YPIG",Years,Scen) *365;
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e24"></a>
## P_Result (l. 262-264)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_ActAggT_LEVL`: LEVL of an activity aggregate (ActAggT) where it has none: the sum over its members (P_T_ActAgg), for PIGS plus the piglets produced, GROF.YPIG (the caller passes 0 for the other aggregates).

```gams
P_Result(ROut,ActAggT,"LEVL",Years,Scen) $ (NOT P_Result(ROut,ActAggT,"LEVL",Years,Scen))
  =  SUM(P_T_ActAgg(OUTPtrd,ActAggT),P_Result(ROut,OUTPtrd,"LEVL",Years,Scen))
  +  P_Result(Rout,"GROF","YPIG",Years,Scen) $ SAMEAS(ActAggT,"PIGS");
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e25"></a>
## P_Result (l. 266-268)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_ActAggT_HERD`: HERD of an activity aggregate: the sum over its members, for PIGS plus the piglets' herd.

```gams
P_Result(Rout,ActAggT,"HERD",Years,Scen) $ P_Result(Rout,ActAggT,"LEVL",Years,Scen)
  =  SUM(P_T_ActAgg(OUTPtrd,ActAggT),P_Result(Rout,OUTPtrd,"HERD",Years,Scen))
  +  P_Result(Rout,"PIGL00","HERD",Years,Scen) $ SAMEAS(ActAggT,"PIGS");
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e26"></a>
## P_Result (l. 270-271)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_ActAggT_DAYS`: DAYS of an activity aggregate: HERD / LEVL x 365.

```gams
P_Result(Rout,ActAggT,"DAYS",Years,Scen) $ P_Result(Rout,ActAggT,"LEVL",Years,Scen)
  = P_Result(Rout,ActAggT,"HERD",Years,Scen)/P_Result(Rout,ActAggT,"LEVL",Years,Scen) * 365;
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e27"></a>
## P_Result (l. 274-276)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_ActAggT_TOOU`: TOOU of an activity aggregate: the members' weighted by their levels. terms: (LEVL, TOOU) per member.

```gams
P_Result(ROut,ActAggT,"TOOU",Years,Scen) $ P_Result(ROut,ActAggT,"LEVL",Years,Scen)
   =  SUM(P_T_ActAgg(OUTPtrd,ActAggT),P_Result(ROut,OUTPtrd,"LEVL",Years,Scen)*P_Result(ROut,OUTPtrd,"TOOU",Years,Scen))
                  / P_Result(ROut,ActAggT,"LEVL",Years,Scen);
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e28"></a>
## P_Result (l. 279-280)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_ActAggT_PROD`: PROD of an activity aggregate: the sum over its members.

```gams
P_Result(ROut,ActAggT,"PROD",Years,Scen)
   =  SUM(P_T_ActAgg(OUTPtrd,ActAggT),P_Result(ROut,OUTPtrd,"PROD",Years,Scen));
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e29"></a>
## P_Result (l. 282-283)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_ActAggT_YILD`: YILD of an activity aggregate: PROD / LEVL x 1000.

```gams
P_Result(ROut,ActAggT,"YILD",Years,Scen) $ P_Result(ROut,ActAggT,"LEVL",Years,Scen)
   = P_Result(ROut,ActAggT,"PROD",Years,Scen)/P_Result(ROut,ActAggT,"LEVL",Years,Scen) * 1000;
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e30"></a>
## P_Result (l. 290-291)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_PRIC`: PRIC of an estimated column: TOOU / YILD x 1000.

```gams
P_Result(ROut,S_ColsEst,"PRIC",Years,Scen) $ P_Result(ROut,S_ColsEst,"YILD",Years,Scen)
   = P_Result(ROut,S_ColsEst,"TOOU",Years,Scen)/P_Result(ROut,S_ColsEst,"YILD",Years,Scen) * 1000.;
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e31"></a>
## P_Result (l. 293)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_DEMD`: DEMD: the domestic use as estimated (DOMM before its re-aggregation), for every result position.

```gams
P_Result(ROut,"DEMD",RowsOut,Years,respos) = P_Result(ROut,"DOMM",RowsOut,Years,respos) ;
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e32"></a>
## P_Result (l. 294)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_DOMM`: DOMM re-aggregated from its components (DOMPOS).

```gams
P_Result(ROut,"DOMM",RowsOut,Years,Scen) = SUM(DOMPOS, P_Result(Rout,DOMPOS,RowsOut,Years,Scen));
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e33"></a>
## P_Result (l. 296)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_NTRD`: NTRD: EXPT - IMPT.

```gams
P_Result(ROut,"NTRD",RowsOut,Years,Scen) = P_Result(ROut,"EXPT",RowsOut,Years,Scen) - P_Result(ROut,"IMPT",RowsOut,Years,Scen);
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).

<a id="e34"></a>
## P_Result (l. 298-299)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_PROD_O`: PROD of an output row: GROF (l. 298); of a secondary product: MAPR (l. 299).

```gams
P_Result(ROut,"PROD",O,Years,Scen)    = P_Result(ROUT,"GROF",O,Years,Scen);
P_Result(ROut,"PROD",SECO,Years,Scen) = P_Result(ROUT,"MAPR",SECO,Years,Scen);
```

Departures from CAPRI: none in the arithmetic (the caller passes MAPR for SECO, l. 299); the loops in the caller (aggreg_report.aggreg_and_report).

<a id="e35"></a>
## P_Result (l. 301)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aggreg_and_report.py`, `p_result_Lst_Expost_meta`: The EU's Lst_Expost.meta: the last ex-post year as a calendar year (OrdT(t) = t, timesets.py).

```gams
P_Result("EU","Lst_Expost","meta",Years,"Step3") = 2000 + (OrdT("Lst_Expost")-OrdT("2000"));
```

Departures from CAPRI: none in the arithmetic; the domain, the $-conditions and the loops over the sets in the caller (aggreg_report.aggreg_and_report).
