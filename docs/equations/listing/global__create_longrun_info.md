# global/create_longrun_info.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/global/create_longrun_info.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 3 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [91-95](#e1) | `P_capregData` | `capri_mod.pipeline.captrd.equations.create_longrun_info.P_capregData_UVAP` | ported |
| [98](#e2) | `p_dataMarket` | `capri_mod.pipeline.captrd.equations.create_longrun_info.p_dataMarket_PROD` | ported |
| [100-102](#e3) | `P_capregData` | `capri_mod.pipeline.captrd.equations.create_longrun_info.P_capregData_PROD` | ported |

<a id="e1"></a>
## P_capregData (l. 91-95)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/create_longrun_info.py`, `P_capregData_UVAP`: P_capregData(NUTS0, "UVAP", rows, threeYearAv) without a value: 2002's moved by UVAD + PRII's change from 2002.

```gams
P_capregData(NUTS0,"UVAP",rows,threeYearAv) $ (not P_capregData(NUTS0,"UVAP",rows,threeYearAv)
                                        and (P_capregData(NUTS0,"UVAD",rows,"2002") + P_capregData(NUTS0,"PRII",rows,"2002")))
 = P_capregData(NUTS0,"UVAP",rows,"2002")
   * (P_capregData(NUTS0,"UVAD",rows,threeYearAv) + P_capregData(NUTS0,"PRII",rows,threeYearAv))
   / (P_capregData(NUTS0,"UVAD",rows,"2002") + P_capregData(NUTS0,"PRII",rows,"2002"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (prepare_capreg, prepare_datamarket)).

<a id="e2"></a>
## p_dataMarket (l. 98)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/create_longrun_info.py`, `p_dataMarket_PROD`: p_dataMarket(RMAll, "PROD", rows, SIMYY) without a value: MAPR.

```gams
p_dataMarket(RMAll,"PROD",rows,SIMYY) $ (NOT p_dataMarket(RMAll,"PROD",rows,SIMYY)) = p_dataMarket(RMAll,"MAPR",rows,SIMYY);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (prepare_capreg, prepare_datamarket)).

<a id="e3"></a>
## P_capregData (l. 100-102)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/create_longrun_info.py`, `P_capregData_PROD`: P_capregData(NUTS0, "PROD", rows, SIMYY) without a value: GROF (MAPR for the secondary products, SECOM).

```gams
P_capregData(NUTS0,"PROD",rows,SIMYY) $ (NOT P_capregData(NUTS0,"PROD",rows,SIMYY))
 = P_capregData(NUTS0,"GROF",rows,SIMYY) $ (NOT SECOM(ROWS))
 + P_capregData(NUTS0,"MAPR",rows,SIMYY) $      SECOM(ROWS) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (prepare_capreg, prepare_datamarket)).
