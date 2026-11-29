# captrd/prep_data_for_estimation.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/prep_data_for_estimation.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 65 quoted blocks, 0 of them equations; 5 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [34](#e1) | `P_DATA` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.P_DATA_PADM_SUGA_expost` | ported |
| [35](#e2) | `P_DATA` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.P_DATA_PADM_SUGA_2008` | ported |
| [36](#e3) | `P_DATA` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.P_DATA_PADM_SUGA_2009` | ported |
| [38-42](#e4) | `LOOP` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_UVAG_SUGA` | ported |
| [45-47](#e5) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_BASM_weighted` | ported |
| [52](#e6) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_removed` | ported |
| [53](#e7) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_removed` | ported |
| [55](#e8) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_removed` | ported |
| [56](#e9) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_removed` | ported |
| [58](#e10) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_removed` | ported |
| [61](#e11) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_removed` | ported |
| [65](#e12) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_removed` | ported |
| [66](#e13) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_removed` | ported |
| [67](#e14) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_removed` | ported |
| [68](#e15) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_removed` | ported |
| [86](#e16) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_group_sum` | ported |
| [90-91](#e17) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_group_sum` | ported |
| [93-94](#e18) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_group_sum` | ported |
| [98-102](#e19) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_SLGW` | ported |
| [104-106](#e20) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_SLGW_BASM` | ported |
| [111-112](#e21) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_SHGM_SLGW_mean` | ported |
| [119-122](#e22) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_SHGM_SLGW_low` | ported |
| [129-132](#e23) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_SHGM_BASM` | ported |
| [134-139](#e24) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_SHGM_BASM` | ported |
| [141-142](#e25) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_removed` | ported |
| [143](#e26) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_removed` | ported |
| [149-150](#e27) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_UVAG` | ported |
| [152-153](#e28) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_EAAG` | ported |
| [157-158](#e29) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_group_sum` | ported |
| [161-167](#e30) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_DOMM` | ported |
| [169-170](#e31) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_UVAG` | ported |
| [172-173](#e32) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_UVAD` | ported |
| [175-176](#e33) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_TOOU` | ported |
| [178-180](#e34) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_NTRD` | ported |
| [186-187](#e35) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_group_sum` | ported |
| [188](#e36) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_foodSh` | ported |
| [189](#e37) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_foodSh` | ported |
| [191-192](#e38) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_CSSP` | ported |
| [194-195](#e39) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_EXPE` | ported |
| [197-198](#e40) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_group_sum` | ported |
| [202-203](#e41) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_LU` | ported |
| [209-210](#e42) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_nObs_nW` | departure |
| [215-216](#e43) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_nObs_excluded` | ported |
| [217-218](#e44) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_nObs_excluded` | ported |
| [221](#e45) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_nObs_excluded` | ported |
| [222](#e46) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_nObs_excluded` | ported |
| [226](#e47) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_nObs_excluded` | ported |
| [227](#e48) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_nObs_excluded` | ported |
| [233-234](#e49) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_WAve` | ported |
| [241-246](#e50) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_wVar` | ported |
| [255-256](#e51) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_BAS` | ported |
| [258-259](#e52) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_BAS` | ported |
| [263-264](#e53) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_BAS_PACT_TO_IO` | ported |
| [275](#e54) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_feed_removed` | ported |
| [276](#e55) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_feed_removed` | ported |
| [279](#e56) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_feed_nObs` | ported |
| [280](#e57) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_feed_BAS` | ported |
| [281-282](#e58) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_feed_small` | ported |
| [283-284](#e59) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_feed_small` | ported |
| [295-296](#e60) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_feed_nObs` | ported |
| [297-298](#e61) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_feed_BAS` | ported |
| [305-306](#e62) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_BSY` | departure |
| [308-309](#e63) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_BSY` | departure |
| [311-314](#e64) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_BSY` | departure |
| [316-317](#e65) | `p_data` | `capri_mod.pipeline.captrd.equations.prep_data_for_estimation.p_data_BSY` | departure |

<a id="e1"></a>
## P_DATA (l. 34)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `P_DATA_PADM_SUGA_expost`: P_DATA(MS, "PADM", "SUGA", ExpostT) with a sugar quota: the administrative price.

```gams
P_DATA(MS,"PADM","SUGA",ExpostT) $ P_DATA(MS,"QUTS","SUGA",ExpostT)= 631;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e2"></a>
## P_DATA (l. 35)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `P_DATA_PADM_SUGA_2008`: P_DATA(MS, "PADM", "SUGA", "2008") with a quota.

```gams
P_DATA(MS,"PADM","SUGA","2008") $ P_DATA(MS,"QUTS","SUGA","2008")= 541.5;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e3"></a>
## P_DATA (l. 36)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `P_DATA_PADM_SUGA_2009`: P_DATA(MS, "PADM", "SUGA", ExpostT) with a quota from 2009.

```gams
P_DATA(MS,"PADM","SUGA",ExpostT) $ (P_DATA(MS,"QUTS","SUGA",ExpostT) and (ORDT(ExpostT) GE ORDT("2009"))) = 404.4;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e4"></a>
## LOOP (l. 38-42)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_UVAG_SUGA`: p_data(MS, "UVAG", "SUGA", YEARS) without one (a loop over the ex-post years): the year's PADM plus the year before's margin of the price over PADM.

```gams
LOOP(years $ expostT(years),
    p_data(MS,"UVAG","SUGA",YEARS) $ (    (NOT p_data(MS,"UVAG","SUGA",YEARS))
                                      $ p_data(MS,"UVAG","SUGA",YEARS-1)
                                      $ p_data(MS,"PADM","SUGA",YEARS-1))
    = p_data(MS,"PADM","SUGA",YEARS) + (p_data(MS,"UVAG","SUGA",YEARS-1) - p_data(MS,"PADM","SUGA",YEARS-1));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e5"></a>
## p_data (l. 45-47)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_BASM_weighted`: p_data(MS, "UVAG", "SUGA", "BASM"): the base years' price weighted by MAPR.SUGA. Returns (the weighted mean, the weights' sum) per region (0 where the weights sum to 0).

```gams
p_data(MS,"UVAG","SUGA","BASM") $ SUM(BASYRSM, p_data(MS,"MAPR","SUGA",BASYRSM))
    = SUM(BASYRSM, p_data(MS,"UVAG","SUGA",BASYRSM)*p_data(MS,"MAPR","SUGA",BASYRSM))
    / SUM(BASYRSM, p_data(MS,"MAPR","SUGA",BASYRSM));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare._basm_weighted).

<a id="e6"></a>
## p_data (l. 52)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_removed`: p_data(Rest, ., ., YEARS) of the series CAPTRD does not use: removed (MAPR of the outputs with GROF, CATT, UAAR, the manure rows, the nutrients but INCE, LOSF.ICOW, the feed rows but GROF, the market balances of products and secondary products without production or imports around the base year, PRCY without MAPR; the base years' ILAM and YLAM and SHGM.SLGW flagged as outliers).

```gams
p_data(Rest,"MAPR",O,YEARS) $ p_data(Rest,"GROF",O,YEARS) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e7"></a>
## p_data (l. 53)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_removed`: p_data(Rest, ., ., YEARS) of the series CAPTRD does not use: removed (MAPR of the outputs with GROF, CATT, UAAR, the manure rows, the nutrients but INCE, LOSF.ICOW, the feed rows but GROF, the market balances of products and secondary products without production or imports around the base year, PRCY without MAPR; the base years' ILAM and YLAM and SHGM.SLGW flagged as outliers).

```gams
p_data(Rest,COLS,"CATT",YEARS) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e8"></a>
## p_data (l. 55)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_removed`: p_data(Rest, ., ., YEARS) of the series CAPTRD does not use: removed (MAPR of the outputs with GROF, CATT, UAAR, the manure rows, the nutrients but INCE, LOSF.ICOW, the feed rows but GROF, the market balances of products and secondary products without production or imports around the base year, PRCY without MAPR; the base years' ILAM and YLAM and SHGM.SLGW flagged as outliers).

```gams
p_data(Rest,"UAAR",ROWS,YEARS) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e9"></a>
## p_data (l. 56)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_removed`: p_data(Rest, ., ., YEARS) of the series CAPTRD does not use: removed (MAPR of the outputs with GROF, CATT, UAAR, the manure rows, the nutrients but INCE, LOSF.ICOW, the feed rows but GROF, the market balances of products and secondary products without production or imports around the base year, PRCY without MAPR; the base years' ILAM and YLAM and SHGM.SLGW flagged as outliers).

```gams
p_data(Rest,COLS,FOUT,YEARS)   = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e10"></a>
## p_data (l. 58)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_removed`: p_data(Rest, ., ., YEARS) of the series CAPTRD does not use: removed (MAPR of the outputs with GROF, CATT, UAAR, the manure rows, the nutrients but INCE, LOSF.ICOW, the feed rows but GROF, the market balances of products and secondary products without production or imports around the base year, PRCY without MAPR; the base years' ILAM and YLAM and SHGM.SLGW flagged as outliers).

```gams
p_data(Rest,NCNC,ROWS,YEARS_BASM) $ (not sameas(rows,"INCE")) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e11"></a>
## p_data (l. 61)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_removed`: p_data(Rest, ., ., YEARS) of the series CAPTRD does not use: removed (MAPR of the outputs with GROF, CATT, UAAR, the manure rows, the nutrients but INCE, LOSF.ICOW, the feed rows but GROF, the market balances of products and secondary products without production or imports around the base year, PRCY without MAPR; the base years' ILAM and YLAM and SHGM.SLGW flagged as outliers).

```gams
p_data(Rest,"LOSF","ICOW",YEARS) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e12"></a>
## p_data (l. 65)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_removed`: p_data(Rest, ., ., YEARS) of the series CAPTRD does not use: removed (MAPR of the outputs with GROF, CATT, UAAR, the manure rows, the nutrients but INCE, LOSF.ICOW, the feed rows but GROF, the market balances of products and secondary products without production or imports around the base year, PRCY without MAPR; the base years' ILAM and YLAM and SHGM.SLGW flagged as outliers).

```gams
p_data(Rest,MrkBalee,FEED,YEARS) $ (NOT SAMEAS(MrkBalee,"GROF")) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e13"></a>
## p_data (l. 66)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_removed`: p_data(Rest, ., ., YEARS) of the series CAPTRD does not use: removed (MAPR of the outputs with GROF, CATT, UAAR, the manure rows, the nutrients but INCE, LOSF.ICOW, the feed rows but GROF, the market balances of products and secondary products without production or imports around the base year, PRCY without MAPR; the base years' ILAM and YLAM and SHGM.SLGW flagged as outliers).

```gams
p_data(Rest,MrkBale,O,YEARS)     $ (SUM(BASYRS5, p_data(Rest,"GROF",O,BASYRS5) + p_data(REST,"IMPT",O,BASYRS5)) EQ 0.)       = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e14"></a>
## p_data (l. 67)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_removed`: p_data(Rest, ., ., YEARS) of the series CAPTRD does not use: removed (MAPR of the outputs with GROF, CATT, UAAR, the manure rows, the nutrients but INCE, LOSF.ICOW, the feed rows but GROF, the market balances of products and secondary products without production or imports around the base year, PRCY without MAPR; the base years' ILAM and YLAM and SHGM.SLGW flagged as outliers).

```gams
p_data(Rest,MrkBale,SECO,YEARS)  $ (SUM(BASYRS5, p_data(Rest,"MAPR",SECO,BASYRS5) + p_data(REST,"IMPT",SECO,BASYRS5)) EQ 0.) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e15"></a>
## p_data (l. 68)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_removed`: p_data(Rest, ., ., YEARS) of the series CAPTRD does not use: removed (MAPR of the outputs with GROF, CATT, UAAR, the manure rows, the nutrients but INCE, LOSF.ICOW, the feed rows but GROF, the market balances of products and secondary products without production or imports around the base year, PRCY without MAPR; the base years' ILAM and YLAM and SHGM.SLGW flagged as outliers).

```gams
p_data(Rest,"PRCY",SECO,YEARS)  $ (NOT p_data(Rest,"MAPR",SECO,YEARS)) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e16"></a>
## p_data (l. 86)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_group_sum`: p_data(Rest, ., ., YEARS_BASM) of an aggregate: its members summed (UAAR from the crops, the crop groups' levels, the product groups' market balances, INHA of CERE and MEAS, EXPE.LEVL).

```gams
p_data(Rest,"UAAR","LEVL",ExpostT) = SUM(MCACT, p_data(Rest,MCACT,"LEVL",ExpostT));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e17"></a>
## p_data (l. 90-91)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_group_sum`: p_data(Rest, ., ., YEARS_BASM) of an aggregate: its members summed (UAAR from the crops, the crop groups' levels, the product groups' market balances, INHA of CERE and MEAS, EXPE.LEVL).

```gams
p_data(Rest,GRPC,"LEVL","BASM")
 = SUM(CROPC_TO_G(CACT,GRPC), p_data(Rest,CACT,"LEVL","BASM"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e18"></a>
## p_data (l. 93-94)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_group_sum`: p_data(Rest, ., ., YEARS_BASM) of an aggregate: its members summed (UAAR from the crops, the crop groups' levels, the product groups' market balances, INHA of CERE and MEAS, EXPE.LEVL).

```gams
p_data(Rest,GRPC,"LEVL",ExpostT)
 = SUM(CROPC_TO_G(CACT,GRPC), p_data(Rest,CACT,"LEVL",ExpostT));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e19"></a>
## p_data (l. 98-102)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_SLGW`: p_data(Rest, breedAct, "SLGW", expostT): the meat of the female breeding animals over their young animals, in kg.

```gams
p_data(Rest,breedAct,"SLGW",expostT) $ ( SUM(PACT_TO_I(breedAct,IYANI),p_data(Rest,breedAct,IYANI,expostT))
                                       $ p_data(Rest,breedAct,"LEVL",expostT)  )

 = SUM(PACT_TO_O(breedAct,MEAT) ,p_data(Rest,breedAct,MEAT,expostT))
 / SUM(PACT_TO_I(breedAct,IYANI),p_data(Rest,breedAct,IYANI,expostT))*1000;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e20"></a>
## p_data (l. 104-106)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_SLGW_BASM`: p_data(Rest, breedAct, "SLGW", "BASM"): the mean of the nonzero BASYRSM values (0 without one).

```gams
p_data(Rest,breedAct,"SLGW","BASM") $ SUM(BASYRSM $ p_data(Rest,breedAct,"SLGW",BASYRSM),1)
    = SUM(BASYRSM, p_data(Rest,breedAct,"SLGW",BASYRSM))
    / SUM(BASYRSM $ p_data(Rest,breedAct,"SLGW",BASYRSM),1);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare._basm_mean).

<a id="e21"></a>
## p_data (l. 111-112)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_SHGM_SLGW_mean`: p_data(Rest, "SHGM", "SLGW", "mean"): the mean over the ex-post years with a value.

```gams
p_data(Rest,"SHGM","SLGW","mean") $ SUM(ExpostT $ p_data(Rest,"SHGM","SLGW",ExpostT),1)
    = SUM(ExpostT, p_data(Rest,"SHGM","SLGW",ExpostT))/SUM(ExpostT $ p_data(Rest,"SHGM","SLGW",ExpostT),1);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e22"></a>
## p_data (l. 119-122)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_SHGM_SLGW_low`: p_data(Rest, "SHGM", "SLGW", BASYRSM) below 15% of the mean: the mean.

```gams
p_data(Rest,"SHGM","SLGW",BASYRSM)
    $  ((p_data(Rest,"SHGM","SLGW","mean") gt 0)
 $  (p_data(Rest,"SHGM","SLGW",BASYRSM) lt (.15*p_data(Rest,"SHGM","SLGW","mean"))))
 = p_data(Rest,"SHGM","SLGW","mean");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e23"></a>
## p_data (l. 129-132)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_SHGM_BASM`: p_data(Rest, "SHGM" .SLGW / ., ILAM / YLAM, "BASM") where a base year is flagged as an outlier: the mean over the base years not flagged.

```gams
p_data(Rest,"SHGM","SLGW","BASM")
    $ ( sum(basyrsm $ (p_data(Rest,"SHGM","SLGW",BASYRSM) eq -999),1) $ p_data(Rest,"SHGM","SLGW","BASM"))
    = sum(basyrsm $ (p_data(Rest,"SHGM","SLGW",BASYRSM) ne -999),p_data(Rest,"SHGM","SLGW",BASYRSM))
    / sum(basyrsm $ (p_data(Rest,"SHGM","SLGW",BASYRSM) ne -999),1);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare._shgm_basm).

<a id="e24"></a>
## p_data (l. 134-139)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_SHGM_BASM`: p_data(Rest, "SHGM" .SLGW / ., ILAM / YLAM, "BASM") where a base year is flagged as an outlier: the mean over the base years not flagged.

```gams
p_data(Rest,cols,rows,"BASM")
   $ ( sum(basyrsm $ (p_data(Rest,"SHGM","SLGW",BASYRSM) eq -999),1)
      $ (sameas(rows,"ILAM") or sameas(rows,"YLAM"))
      $ p_data(Rest,"SHGM","SLGW","BASM"))
    = sum(basyrsm $ (p_data(Rest,"SHGM","SLGW",BASYRSM) ne -999),p_data(Rest,cols,rows,BASYRSM))
    / sum(basyrsm $ (p_data(Rest,"SHGM","SLGW",BASYRSM) ne -999),1);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare._shgm_basm).

<a id="e25"></a>
## p_data (l. 141-142)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_removed`: p_data(Rest, ., ., YEARS) of the series CAPTRD does not use: removed (MAPR of the outputs with GROF, CATT, UAAR, the manure rows, the nutrients but INCE, LOSF.ICOW, the feed rows but GROF, the market balances of products and secondary products without production or imports around the base year, PRCY without MAPR; the base years' ILAM and YLAM and SHGM.SLGW flagged as outliers).

```gams
p_data(Rest,cols,rows,BASYRSM)
    $ (  (sameas(rows,"ILAM") or sameas(rows,"YLAM")) $ (p_data(Rest,"SHGM","SLGW",BASYRSM) eq -999)) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e26"></a>
## p_data (l. 143)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_removed`: p_data(Rest, ., ., YEARS) of the series CAPTRD does not use: removed (MAPR of the outputs with GROF, CATT, UAAR, the manure rows, the nutrients but INCE, LOSF.ICOW, the feed rows but GROF, the market balances of products and secondary products without production or imports around the base year, PRCY without MAPR; the base years' ILAM and YLAM and SHGM.SLGW flagged as outliers).

```gams
p_data(Rest,"SHGM","SLGW",BASYRSM) $ (p_data(Rest,"SHGM","SLGW",BASYRSM) eq -999) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e27"></a>
## p_data (l. 149-150)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_UVAG`: p_data(Rest, "UVAG", ., YEARS_BASM) with GROF and EAAG (and of the product groups): the unit value, EAAG over GROF in EUR/t.

```gams
p_data(Rest,"UVAG",S_RowsEst,YEARS_BASM) $ (p_data(Rest,"GROF",S_RowsEst,YEARS_BASM) $ p_data(Rest,"EAAG",S_RowsEst,YEARS_BASM))
     = p_data(Rest,"EAAG",S_RowsEst,YEARS_BASM)/p_data(Rest,"GROF",S_RowsEst,YEARS_BASM) * 1000.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e28"></a>
## p_data (l. 152-153)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_EAAG`: p_data(Rest, "EAAG", S_RowsEst, YEARS_BASM): the unit value times GROF.

```gams
p_data(Rest,"EAAG",S_RowsEst,YEARS_BASM)
   = p_data(Rest,"UVAG",S_RowsEst,YEARS_BASM) * p_data(Rest,"GROF",S_RowsEst,YEARS_BASM) * 0.001;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e29"></a>
## p_data (l. 157-158)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_group_sum`: p_data(Rest, ., ., YEARS_BASM) of an aggregate: its members summed (UAAR from the crops, the crop groups' levels, the product groups' market balances, INHA of CERE and MEAS, EXPE.LEVL).

```gams
p_data(MS,MrkBaleE,GRPR,YEARS_BASM)
 = SUM(ROWS_TO_G(ROWS,GRPR),  p_data(MS,MrkBaleE,Rows,YEARS_BASM));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e30"></a>
## p_data (l. 161-167)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_DOMM`: p_data(MS, "DOMM", ROWS, YEARS_BASM): the domestic uses of at least 1E-12 summed (where they and DOMM are given, or DOMM is negative but for the young animals' rows).

```gams
   p_data(MS,"DOMM",ROWS,YEARS_BASM)  $ (   ( SUM(DOMPOS $ (p_data(MS,DOMPOS,ROWS,YEARS_BASM) GE 1.E-12), p_data(MS,DOMPOS,ROWS,YEARS_BASM))
                                            $ p_data(MS,"DOMM",ROWS,YEARS_BASM))
*                                       also remove DOMM<0 stemming from negative STCM that have been deleted
                                        or  ((p_data(MS,"DOMM",ROWS,YEARS_BASM) lt 0) $ (not OYANI_ROWS(rows))))
*                    prevent  unplanned assignment of 1.E-14
*                    and thus fixation to zero in fix_est:
     = SUM(DOMPOS $ (p_data(MS,DOMPOS,ROWS,YEARS_BASM) GE 1.E-12), p_data(MS,DOMPOS,ROWS,YEARS_BASM));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e31"></a>
## p_data (l. 169-170)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_UVAG`: p_data(Rest, "UVAG", ., YEARS_BASM) with GROF and EAAG (and of the product groups): the unit value, EAAG over GROF in EUR/t.

```gams
p_data(Rest,"UVAG",GRPR   ,YEARS_BASM) $ p_data(Rest,"GROF",GRPR,YEARS_BASM)
  = p_data(Rest,"EAAG",GRPR,YEARS_BASM)/p_data(Rest,"GROF",GRPR,YEARS_BASM) * 1000;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e32"></a>
## p_data (l. 172-173)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_UVAD`: p_data(MS, "UVAD", GRPR, YEARS_BASM): the consumer price, EXPE over HCOM in EUR/t.

```gams
p_data(MS,"UVAD",GRPR   ,YEARS_BASM) $ p_data(MS,"HCOM",GRPR,YEARS_BASM)
  = p_data(MS,"EXPE",GRPR,YEARS_BASM)/p_data(MS,"HCOM",GRPR,YEARS_BASM) * 1000;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e33"></a>
## p_data (l. 175-176)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_TOOU`: p_data(MS, MPACT, "TOOU", YEARS_BASM): the activity's outputs valued at their unit values, in 1000 EUR.

```gams
p_data(MS,MPACT,"TOOU",YEARS_BASM)  =
   SUM(PACT_TO_O(MPACT,S_RowsEst), p_data(MS,MPACT,S_RowsEst,YEARS_BASM) * p_data(MS,"UVAG",S_RowsEst,YEARS_BASM)) * 0.001;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e34"></a>
## p_data (l. 178-180)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_NTRD`: p_data(MS, "NTRD", S_RowsEst, YEARS_BASM): exports less imports.

```gams
p_data(MS,"NTRD",S_RowsEst,YEARS_BASM) =
      p_data(MS,"EXPT",S_RowsEst,YEARS_BASM)
    - p_data(MS,"IMPT",S_RowsEst,YEARS_BASM);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e35"></a>
## p_data (l. 186-187)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_group_sum`: p_data(Rest, ., ., YEARS_BASM) of an aggregate: its members summed (UAAR from the crops, the crop groups' levels, the product groups' market balances, INHA of CERE and MEAS, EXPE.LEVL).

```gams
p_data(MS,"INHA",grpr,YEARS_BASM) $ (sameas(grpr,"CERE") or sameas(grpr,"MEAS"))
   = sum(rows_to_g(rows,grpr),p_data(MS,"INHA",ROWS,YEARS_BASM));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e36"></a>
## p_data (l. 188)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_foodSh`: p_data(MS, "foodSh", "cere" / "meas", YEARS_BASM): soft wheat's, beef's.

```gams
p_data(MS,"foodSh","cere",YEARS_BASM) = p_data(MS,"foodSh","swhe",YEARS_BASM);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e37"></a>
## p_data (l. 189)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_foodSh`: p_data(MS, "foodSh", "cere" / "meas", YEARS_BASM): soft wheat's, beef's.

```gams
p_data(MS,"foodSh","meas",YEARS_BASM) = p_data(MS,"foodSh","beef",YEARS_BASM);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e38"></a>
## p_data (l. 191-192)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_CSSP`: p_data(MS, "CSSP", ROWS, YEARS_BASM): the consumer subsidy equivalent, UVAD less UVAG.

```gams
p_data(MS,"CSSP",ROWS,YEARS_BASM) $ (p_data(MS,"UVAD",ROWS,YEARS_BASM) $ p_data(MS,"UVAG",ROWS,YEARS_BASM))
   = p_data(MS,"UVAD",ROWS,YEARS_BASM) - p_data(MS,"UVAG",ROWS,YEARS_BASM);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e39"></a>
## p_data (l. 194-195)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_EXPE`: p_data(MS, "EXPE", ROWS, YEARS_BASM): the expenditure per head.

```gams
p_data(MS,"EXPE",ROWS,YEARS_BASM) $ ( p_data(MS,"HCOM",ROWS,YEARS_BASM) $ p_data(MS,"INHA","LEVL",YEARS_BASM))
   = p_data(MS,"UVAD",ROWS,YEARS_BASM)*p_data(MS,"HCOM",ROWS,YEARS_BASM)/p_data(MS,"INHA","LEVL",YEARS_BASM);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e40"></a>
## p_data (l. 197-198)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_group_sum`: p_data(Rest, ., ., YEARS_BASM) of an aggregate: its members summed (UAAR from the crops, the crop groups' levels, the product groups' market balances, INHA of CERE and MEAS, EXPE.LEVL).

```gams
p_data(MS,"EXPE","LEVL",YEARS_BASM)
   = SUM(Rows $ ( NOT (SAMEAS(Rows,"LEVL") or GRPR(ROWS))), p_data(MS,"EXPE",Rows,YEARS_BASM));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e41"></a>
## p_data (l. 202-203)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_LU`: p_data(Rest, "LU", "LEVL", YEARS_BASM) with UAAR: the livestock units per hectare.

```gams
p_data(Rest,"LU","LEVL",YEARS_BASM) $ p_data(REST,"UAAR","LEVL",YEARS_BASM)
   = SUM(MAACT $ p_data(REST,MAACT,"LEVL",YEARS_BASM), p_data(REST,MAACT,"LEVL",YEARS_BASM) * p_LUUnits(MAACT))/p_data(REST,"UAAR","LEVL",YEARS_BASM);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (prepare.prep_for_estimation).

<a id="e42"></a>
## p_data (l. 209-210)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_nObs_nW`: p_data(., "nObs" / "nW"): the number of observations and their summed weights p_trend. Returns (nObs, nW).

```gams
p_data(Rest,S_ColsEst,S_RowsEst,"nObs")  = SUM(ExpostT $ p_data(Rest,S_ColsEst,S_RowsEst,ExpostT), 1.);
p_data(Rest,S_ColsEst,S_RowsEst,"nW")    = SUM(ExpostT $ p_data(Rest,S_ColsEst,S_RowsEst,ExpostT), p_trend(ExpostT));
```

Departures from CAPRI: the BASM and the INHA / DOMM exclusions (l. 215-227) are the caller's: it passes nObs and nW where they change them (step1.prestats).

<a id="e43"></a>
## p_data (l. 215-216)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_nObs_excluded`: p_data(Rest, ., ., "nObs" / "nW"): 0 where the series has no BASM (and is no biofuel COCO position), for INHA.LEVL and for DOMM of the young animals.

```gams
p_data(Rest,S_ColsEst,S_RowsEst,"nObs") $ (NOT (   p_data(Rest,S_ColsEst,S_RowsEst,"BASM")
                                                or bioColsCoco(s_colsest) or bioRowsCoco(s_rowsest) )) =0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e44"></a>
## p_data (l. 217-218)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_nObs_excluded`: p_data(Rest, ., ., "nObs" / "nW"): 0 where the series has no BASM (and is no biofuel COCO position), for INHA.LEVL and for DOMM of the young animals.

```gams
p_data(Rest,S_ColsEst,S_RowsEst,"nW")   $ (NOT (   p_data(Rest,S_ColsEst,S_RowsEst,"BASM")
                                                or bioColsCoco(s_colsest) or bioRowsCoco(s_rowsest) )) =0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e45"></a>
## p_data (l. 221)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_nObs_excluded`: p_data(Rest, ., ., "nObs" / "nW"): 0 where the series has no BASM (and is no biofuel COCO position), for INHA.LEVL and for DOMM of the young animals.

```gams
p_data(Rest,"INHA","LEVL","nObs") = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e46"></a>
## p_data (l. 222)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_nObs_excluded`: p_data(Rest, ., ., "nObs" / "nW"): 0 where the series has no BASM (and is no biofuel COCO position), for INHA.LEVL and for DOMM of the young animals.

```gams
p_data(Rest,"INHA","LEVL","nW") = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e47"></a>
## p_data (l. 226)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_nObs_excluded`: p_data(Rest, ., ., "nObs" / "nW"): 0 where the series has no BASM (and is no biofuel COCO position), for INHA.LEVL and for DOMM of the young animals.

```gams
p_data(Rest,"DOMM",OYANI,"nObs") = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e48"></a>
## p_data (l. 227)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_nObs_excluded`: p_data(Rest, ., ., "nObs" / "nW"): 0 where the series has no BASM (and is no biofuel COCO position), for INHA.LEVL and for DOMM of the young animals.

```gams
p_data(Rest,"DOMM",OYANI,"nW") = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e49"></a>
## p_data (l. 233-234)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_WAve`: p_data(., "WAve"): the weighted mean over all ex-post years (zeros add nothing), where nW is nonzero.

```gams
p_data(Rest,S_ColsEst,S_RowsEst,"WAve") $ p_data(Rest,S_ColsEst,S_RowsEst,"nW") =
    SUM(ExpostT, p_data(Rest,S_ColsEst,S_RowsEst,ExpostT)*p_trend(ExpostT))/p_data(Rest,S_ColsEst,S_RowsEst,"nW");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (prepare.prep_for_estimation, statistics.statistics, step1.prestats).

<a id="e50"></a>
## p_data (l. 241-246)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_wVar`: p_data(., "wVar"): the weighted variance over the observations over nW - 1, where nObs > 2; at most 1E-20 in size set to 0.

```gams
   p_data(Rest,S_ColsEst,S_RowsEst,"wVar") $ (p_data(Rest,S_ColsEst,S_RowsEst,"nObs") GT 2)
*pw120411      = SUM(ExpostT, SQR(p_data(Rest,S_ColsEst,S_RowsEst,ExpostT)-p_data(Rest,S_ColsEst,S_RowsEst,"wAve"))*p_trend(ExpostT) )
      = SUM(ExpostT $ p_data(Rest,S_ColsEst,S_RowsEst,ExpostT),
                  SQR(p_data(Rest,S_ColsEst,S_RowsEst,ExpostT)-p_data(Rest,S_ColsEst,S_RowsEst,"wAve"))*p_trend(ExpostT) )
      / (p_data(Rest,S_ColsEst,S_RowsEst,"nW")-1);
   p_data(Rest,S_ColsEst,S_RowsEst,"wVar") $ (ABS(p_data(Rest,S_ColsEst,S_RowsEst,"wVar")) LE 1.E-20) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (prepare.prep_for_estimation, statistics.statistics, step1.prestats).

<a id="e51"></a>
## p_data (l. 255-256)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_BAS`: p_data(Rest, ., ., "BAS") of a series with observations: the number of BASYRS5 years with a value, then their sum over it (the mean of the observed base years).

```gams
p_data(Rest,S_ColsEst,S_RowsEst,"BAS") $ p_data(Rest,S_ColsEst,S_RowsEst,"nObs")
   = SUM(BASYRS5 $ p_data(Rest,S_ColsEst,S_RowsEst,BASYRS5), 1.);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e52"></a>
## p_data (l. 258-259)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_BAS`: p_data(Rest, ., ., "BAS") of a series with observations: the number of BASYRS5 years with a value, then their sum over it (the mean of the observed base years).

```gams
p_data(Rest,S_ColsEst,S_RowsEst,"BAS") $  p_data(Rest,S_ColsEst,S_RowsEst,"BAS")
  = SUM(BASYRS5, p_data(Rest,S_ColsEst,S_RowsEst,BASYRS5))/p_data(Rest,S_ColsEst,S_RowsEst,"BAS");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e53"></a>
## p_data (l. 263-264)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_BAS_PACT_TO_IO`: p_data(Rest, MPACT, ., "BAS") of an activity's inputs and outputs where its level has a BAS: the base years' values weighted by its levels (GAMS: a zero level sum divides by zero; the port gives NaN).

```gams
p_data(Rest,MPACT,S_RowsEst,"BAS") $ ( S_ColsEst(MPACT) $  p_data(Rest,MPACT,"LEVL","BAS") $ PACT_TO_IO(MPACT,S_RowsEst)) =
  SUM(BASYRS5, p_data(Rest,MPACT,S_RowsEst,BASYRS5)*p_data(Rest,MPACT,"LEVL",BASYRS5))/SUM(BASYRS5, p_data(Rest,MPACT,"LEVL",BASYRS5));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e54"></a>
## p_data (l. 275)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_feed_removed`: p_data(Rest, MAACT, FEED, "BASM") at most 1E-4, or where the country has none: removed.

```gams
p_data(Rest,MAACT,FEED,"BASM")     $ (p_data(REST,MAACT,Feed,"BASM") LE 1.E-4)               = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e55"></a>
## p_data (l. 276)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_feed_removed`: p_data(Rest, MAACT, FEED, "BASM") at most 1E-4, or where the country has none: removed.

```gams
p_data(Rest,MAACT,FEED,"BASM")     $ (NOT SUM(MAP_RR(MS,Rest),         p_data(MS,MAACT,Feed,"BASM")))     = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e56"></a>
## p_data (l. 279)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_feed_nObs`: p_data(Rest, MAACT, FEED, "nObs") where the country has the coefficient and the animal is estimated, and GROF's of a feed row where some animal has nObs: 1.

```gams
p_data(Rest,MAACT,FEED,"nObs") $ (SUM(MAP_RR(MS,Rest), p_data(MS,MAACT,Feed,"BASM"))  $ p_data(Rest,MAACT,"LEVL","nObs")) = 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e57"></a>
## p_data (l. 280)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_feed_BAS`: p_data(Rest, MAACT .FEED / "GROF" .FEED, "BAS"): BASM (where the country has the coefficient; GROF's where it has none).

```gams
p_data(Rest,MAACT,FEED,"BAS")  $ SUM(MAP_RR(MS,Rest), p_data(MS,MAACT,Feed,"BASM")) = p_data(Rest,MAACT,Feed,"BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e58"></a>
## p_data (l. 281-282)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_feed_small`: p_data(Rest, MAACT, FEED, "BAS" / "BASM") with nObs and none of its own: 0.1% of the country's BASM.

```gams
p_data(Rest,MAACT,FEED,"BAS")  $ (p_data(Rest,MAACT,FEED,"nObs") $ (NOT p_data(Rest,MAACT,FEED,"BAS")))
   = SUM(MAP_RR(MS,Rest), p_data(MS,MAACT,Feed,"BASM")) * 0.001;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e59"></a>
## p_data (l. 283-284)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_feed_small`: p_data(Rest, MAACT, FEED, "BAS" / "BASM") with nObs and none of its own: 0.1% of the country's BASM.

```gams
p_data(Rest,MAACT,FEED,"BASM") $ (p_data(Rest,MAACT,FEED,"nObs") $ (NOT p_data(Rest,MAACT,FEED,"BASM")))
   = SUM(MAP_RR(MS,Rest), p_data(MS,MAACT,Feed,"BASM")) * 0.001;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e60"></a>
## p_data (l. 295-296)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_feed_nObs`: p_data(Rest, MAACT, FEED, "nObs") where the country has the coefficient and the animal is estimated, and GROF's of a feed row where some animal has nObs: 1.

```gams
p_data(Rest,"GROF",FEED,"nObs") $ ( (NOT p_data(Rest,"GROF",FEED,"nObs")) $ SUM(MAACT, p_data(Rest,MAACT,FEED,"nObs")))
   = 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e61"></a>
## p_data (l. 297-298)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_feed_BAS`: p_data(Rest, MAACT .FEED / "GROF" .FEED, "BAS"): BASM (where the country has the coefficient; GROF's where it has none).

```gams
p_data(Rest,"GROF",FEED,"BAS")  $ ( (NOT p_data(Rest,"GROF",FEED,"BAS"))  $ SUM(MAACT, p_data(Rest,MAACT,FEED,"nObs")))
   = p_data(Rest,"GROF",FEED,"BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (statistics.statistics).

<a id="e62"></a>
## p_data (l. 305-306)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_BSY`: p_data(Rest, MPACT, ., "BSY") of the yields where the activity has a level BAS: the mean of the three highest distinct yields over EIGHTLST (GAMS's "1", "2", "3"), at least BAS; none without a first.

```gams
p_data(Rest,MPACT,S_RowsEst,"1") $ ( S_ColsEst(MPACT) $ p_data(Rest,MPACT,"LEVL","BAS") $ PACT_TO_Y(MPACT,S_RowsEst))
  =  SMAX(EIGHTLST, p_data(Rest,MPACT,S_RowsEst,EIGHTLST));
```

Departures from CAPRI: the helpers "1", "2", "3" (and their removal, l. 319-321) are locals; the domain condition in the caller (statistics.statistics).

<a id="e63"></a>
## p_data (l. 308-309)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_BSY`: p_data(Rest, MPACT, ., "BSY") of the yields where the activity has a level BAS: the mean of the three highest distinct yields over EIGHTLST (GAMS's "1", "2", "3"), at least BAS; none without a first.

```gams
p_data(Rest,MPACT,S_RowsEst,"2") $ ( S_ColsEst(MPACT) $ p_data(Rest,MPACT,"LEVL","BAS") $ PACT_TO_Y(MPACT,S_RowsEst))
 =  SMAX(EIGHTLST $ (p_data(Rest,MPACT,S_RowsEst,EIGHTLST) ne p_data(Rest,MPACT,S_RowsEst,"1")), p_data(Rest,MPACT,S_RowsEst,EIGHTLST));
```

Departures from CAPRI: the helpers "1", "2", "3" (and their removal, l. 319-321) are locals; the domain condition in the caller (statistics.statistics).

<a id="e64"></a>
## p_data (l. 311-314)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_BSY`: p_data(Rest, MPACT, ., "BSY") of the yields where the activity has a level BAS: the mean of the three highest distinct yields over EIGHTLST (GAMS's "1", "2", "3"), at least BAS; none without a first.

```gams
p_data(Rest,MPACT,S_RowsEst,"3") $ ( S_ColsEst(MPACT) $ p_data(Rest,MPACT,"LEVL","BAS") $ PACT_TO_Y(MPACT,S_RowsEst))
 =  SMAX(EIGHTLST $ (   (p_data(Rest,MPACT,S_RowsEst,EIGHTLST) ne p_data(Rest,MPACT,S_RowsEst,"1"))
                      $ (p_data(Rest,MPACT,S_RowsEst,EIGHTLST) ne p_data(Rest,MPACT,S_RowsEst,"2"))),
                                          p_data(Rest,MPACT,S_RowsEst,EIGHTLST));
```

Departures from CAPRI: the helpers "1", "2", "3" (and their removal, l. 319-321) are locals; the domain condition in the caller (statistics.statistics).

<a id="e65"></a>
## p_data (l. 316-317)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/prep_data_for_estimation.py`, `p_data_BSY`: p_data(Rest, MPACT, ., "BSY") of the yields where the activity has a level BAS: the mean of the three highest distinct yields over EIGHTLST (GAMS's "1", "2", "3"), at least BAS; none without a first.

```gams
p_data(Rest,MPACT,S_RowsEst,"BSY") $ (p_data(Rest,MPACT,S_RowsEst,"1") $ PACT_TO_Y(MPACT,S_RowsEst))
  = MAX( (p_data(Rest,MPACT,S_RowsEst,"1")+p_data(Rest,MPACT,S_RowsEst,"2")+p_data(Rest,MPACT,S_RowsEst,"3"))/3,p_data(Rest,MPACT,S_RowsEst,"BAS"));
```

Departures from CAPRI: the helpers "1", "2", "3" (and their removal, l. 319-321) are locals; the domain condition in the caller (statistics.statistics).
