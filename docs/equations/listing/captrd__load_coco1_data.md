# captrd/load_coco1_data.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/load_coco1_data.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 54 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [46](#e1) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_removed` | ported |
| [68](#e2) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_removed` | ported |
| [72-73](#e3) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_removed` | ported |
| [76-79](#e4) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_HERD` | ported |
| [87-90](#e5) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_LOSF` | ported |
| [95-107](#e6) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_FEDM` | departure |
| [108-111](#e7) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_NETF` | ported |
| [112-113](#e8) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_DOMM` | ported |
| [117-120](#e9) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_MAPR` | ported |
| [124-130](#e10) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_flag` | ported |
| [134-139](#e11) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_flag` | ported |
| [143-146](#e12) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.BASM_mean` | ported |
| [156-174](#e13) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_Splitacts` | departure |
| [179-183](#e14) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_SETF` | ported |
| [190-193](#e15) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_VSET` | ported |
| [198-203](#e16) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_UVAG` | ported |
| [208-211](#e17) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.BASM_mean` | ported |
| [213-216](#e18) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.BASM_mean` | ported |
| [222-227](#e19) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_removed` | ported |
| [229-233](#e20) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_removed` | ported |
| [240-247](#e21) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_removed` | ported |
| [253-285](#e22) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_from_COCO` | ported |
| [290-295](#e23) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_GROF_flag` | ported |
| [299-302](#e24) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_EAAG_flag` | ported |
| [304-310](#e25) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_LEVL_flag` | ported |
| [330-332](#e26) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_BIOF` | ported |
| [333](#e27) | `dataMS` | `capri_mod.pipeline.captrd.equations.load_coco1_data.dataMS_removed` | ported |
| [335-342](#e28) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_bio` | ported |
| [343-349](#e29) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_bio` | ported |
| [352](#e30) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_copy` | ported |
| [364-365](#e31) | `p_biofuelData` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_biofuelData_NAGR` | ported |
| [370-371](#e32) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_copy` | ported |
| [372-374](#e33) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_copy` | ported |
| [375-376](#e34) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_copy` | ported |
| [380-383](#e35) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.BASM_mean` | ported |
| [385-388](#e36) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.BASM_mean` | ported |
| [392-394](#e37) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_copy` | ported |
| [396-398](#e38) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_copy` | ported |
| [402-404](#e39) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_UVAD_biofuels` | ported |
| [408-410](#e40) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_copy` | ported |
| [412-414](#e41) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_copy` | ported |
| [418-419](#e42) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_copy` | ported |
| [420-421](#e43) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_copy` | ported |
| [493-495](#e44) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_NAGR_default` | ported |
| [497-499](#e45) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_default` | ported |
| [502-506](#e46) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_default` | ported |
| [508-512](#e47) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_default` | ported |
| [514-519](#e48) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_BIOF_stock` | ported |
| [521-526](#e49) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_BIOF_stock` | ported |
| [530-532](#e50) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_default` | ported |
| [535-539](#e51) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_MAPR_DDGS` | ported |
| [544](#e52) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_removed` | ported |
| [548](#e53) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_removed` | ported |
| [551](#e54) | `p_data` | `capri_mod.pipeline.captrd.equations.load_coco1_data.p_data_copy` | ported |

<a id="e1"></a>
## dataMS (l. 46)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_removed`: dataMS(MS, 'COCO1', ., ., years): removed (UVAD; the years without COCO UAAR; MAPR where a raw product has no PRCM; recent GROF and levels where the NUTS 2 regions have none; the flags of positions other than GROF where GROF is given; HCOM of the biofuels, rebooked to BIOF).

```gams
dataMS(MS,'coco1',delCocoCols,ROWS,Years) = 0.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e2"></a>
## dataMS (l. 68)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_removed`: dataMS(MS, 'COCO1', ., ., years): removed (UVAD; the years without COCO UAAR; MAPR where a raw product has no PRCM; recent GROF and levels where the NUTS 2 regions have none; the flags of positions other than GROF where GROF is given; HCOM of the biofuels, rebooked to BIOF).

```gams
dataMS(MS,cocoitem,Cols,ROWS,years) $ (NOT usable_years(MS,Years)) = 0.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e3"></a>
## dataMS (l. 72-73)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_removed`: dataMS(MS, 'COCO1', ., ., years): removed (UVAD; the years without COCO UAAR; MAPR where a raw product has no PRCM; recent GROF and levels where the NUTS 2 regions have none; the flags of positions other than GROF where GROF is given; HCOM of the biofuels, rebooked to BIOF).

```gams
dataMS(MS,"coco1","MAPR",ROWS,years) $ ( sum(PRCD(ROWS,ROWS1) $ (NOT dataMS(MS,"coco1","PRCM",ROWS1,years)) ,1)
                                       $ (NOT SAMEAS(ROWS,"MILK"))) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e4"></a>
## dataMS (l. 76-79)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_HERD`: dataMS(MS, "coco1", AACT, "HERD", years) without one: the level times the days over 365.

```gams
dataMS(MS,"coco1",AACT,"HERD",years) $ ( (NOT dataMS(MS,"coco1",AACT,"HERD",years))
                                       $      dataMS(MS,"coco1",AACT,"DAYS",years)
                                       $      dataMS(MS,"coco1",AACT,"LEVL",years))
   = dataMS(MS,"coco1",AACT,"LEVL",years)*dataMS(MS,"coco1",AACT,"DAYS",years)/365;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e5"></a>
## dataMS (l. 87-90)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_LOSF`: dataMS(MS, 'COCO1', 'LOSF', losfFromCoco2, exPostT): GROF at p_data's loss share of BASM.

```gams
dataMS(MS,'COCO1','LOSF',losfFromCoco2,exPostT) $ (  dataMS(MS,'COCO1','GROF',losfFromCoco2,exPostT)
                                                  $ P_data(MS,'GROF',losfFromCoco2,'BASM'))
      = dataMS(MS,'COCO1','GROF',losfFromCoco2,exPostT)
      * P_data(MS,'LOSF',losfFromCoco2,'BASM')/ P_data(MS,'GROF',losfFromCoco2,'BASM');
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e6"></a>
## dataMS (l. 95-107)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_FEDM`: dataMS(MS, 'COCO1', 'FEDM', losfFromCoco2, exPostT): production plus imports less the other uses, not below zero.

```gams
dataMS(MS,'COCO1','FEDM',losfFromCoco2,exPostT) $ dataMS(MS,'COCO1','GROF',losfFromCoco2,exPostT)
      = max(0, dataMS(MS,'COCO1','GROF',losfFromCoco2,exPostT)
             + dataMS(MS,'COCO1','IMPT',losfFromCoco2,exPostT)
             - dataMS(MS,'COCO1','SEDM',losfFromCoco2,exPostT)
             - dataMS(MS,'COCO1','SEDF',losfFromCoco2,exPostT)
             - dataMS(MS,'COCO1','INDM',losfFromCoco2,exPostT)
             - dataMS(MS,'COCO1','PRCM',losfFromCoco2,exPostT)
             - dataMS(MS,'COCO1','BIOF',losfFromCoco2,exPostT)
             - dataMS(MS,'COCO1','HCOM',losfFromCoco2,exPostT)
             - dataMS(MS,'COCO1','LOSM',losfFromCoco2,exPostT)
             - dataMS(MS,'COCO1','LOSF',losfFromCoco2,exPostT)
             - dataMS(MS,'COCO1','EXPT',losfFromCoco2,exPostT)
             - dataMS(MS,'COCO1','STCM',losfFromCoco2,exPostT));
```

Departures from CAPRI: the port subtracts the uses' sum, CAPRI each use in turn (the last digit may differ); the domain condition and the loops in the caller (coco.prepare_country).

<a id="e7"></a>
## dataMS (l. 108-111)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_NETF`: dataMS(MS, 'COCO1', 'NETF', losfFromCoco2, exPostT): GROF less seed and losses, not below zero.

```gams
dataMS(MS,'COCO1','NETF',losfFromCoco2,exPostT) $ dataMS(MS,'COCO1','GROF',losfFromCoco2,exPostT)
      = Max(0, dataMS(MS,'COCO1','GROF',losfFromCoco2,exPostT)
             - dataMS(MS,'COCO1','SEDF',losfFromCoco2,exPostT)
             - dataMS(MS,'COCO1','LOSF',losfFromCoco2,exPostT));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e8"></a>
## dataMS (l. 112-113)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_DOMM`: dataMS(MS, 'COCO1', 'DOMM', losfFromCoco2, exPostT): the domestic uses (DOMM's set) summed, not below zero.

```gams
dataMS(MS,'COCO1','DOMM',losfFromCoco2,exPostT) $  dataMS(MS,'COCO1','GROF',losfFromCoco2,exPostT)
      = max(0,sum(DOMM, dataMS(MS,'COCO1',DOMM,losfFromCoco2,exPostT))) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e9"></a>
## dataMS (l. 117-120)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_MAPR`: dataMS(MS, 'COCO1', 'MAPR', ROWS_LOAD, exPostT) without one, where p_data has MAPR around the base year: NETF.

```gams
dataMS(MS,'COCO1','MAPR',ROWS_LOAD,exPostT) $ (  SUM(BASYRS5,p_data(MS,"MAPR",ROWS_LOAD,BASYRS5))
                                               $ (NOT dataMS(MS,'COCO1','MAPR',ROWS_LOAD,exPostT) )
                                               $ dataMS(MS,'COCO1','NETF',ROWS_LOAD,exPostT))
 = dataMS(MS,'COCO1','NETF',ROWS_LOAD,exPostT);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e10"></a>
## dataMS (l. 124-130)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_flag`: dataMS(MS, 'COCO1', MrkBaleE / Cols_Load, ROWS_LOAD / 'LEVL', exAnteD) without one, where COCO has the series: a near-zero flag.

```gams
   dataMS(MS,'COCO1',MrkBaleE,ROWS_LOAD,exAnteD) $ (   SUM((years1),dataMS(MS,'COCO1',MrkBaleE,ROWS_LOAD,years1))
*                                              these may be empty in exAnteD as they are EAA residuals:
                                                    $ (NOT (SAMEAS('OANI',ROWS_LOAD) or SAMEAS('OCRO',ROWS_LOAD)) )
                                                    $ (NOT colsNoCoco(MrkBaleE))
                                                    $ usable_years(MS,exAnteD)
                                                    $ (NOT dataMS(MS,'COCO1',MrkBaleE,ROWS_LOAD,exAnteD) ))
    = 1E-13;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e11"></a>
## dataMS (l. 134-139)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_flag`: dataMS(MS, 'COCO1', MrkBaleE / Cols_Load, ROWS_LOAD / 'LEVL', exAnteD) without one, where COCO has the series: a near-zero flag.

```gams
   dataMS(MS,'COCO1',Cols_Load,'LEVL',exAnteD) $ (  SUM((years1),dataMS(MS,'COCO1',Cols_Load,'LEVL',years1))
*                                              these may be empty in exAnteD as they are EAA residuals:
                                                  $ usable_years(MS,exAnteD)
                                                  $ (NOT (SAMEAS('OANI',Cols_LOAD) or SAMEAS('OCRO',Cols_LOAD)) )
                                                  $ (NOT dataMS(MS,'COCO1',Cols_Load,'LEVL',exAnteD) ))
    = 1E-13;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e12"></a>
## dataMS (l. 143-146)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `BASM_mean`: dataMS(MS, 'COCO1', ., ., "BASM") and the non-EU countries' biofuel p_data(MSnoEU28, ., ., "BASM"): the mean of the nonzero BASYRSM values.

```gams
dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,"BASM")
   $  sum(BasYrsM $ dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,BasYrsM), 1.)
 = sum(BasYrsM, dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,BasYrsM))
  /sum(BasYrsM $ dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,BasYrsM), 1.) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country, coco.apply_country).

<a id="e13"></a>
## dataMS (l. 156-174)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_Splitacts`: dataMS(MS, 'COCO1', Splitacts, ROWS_LOAD, years) without one: the aggregate's (DACT) times p_data's share of its BASM where p_data's BASM lies in (0, 2 x the aggregate's), else the difference added (at least 1E-12 where the two BASM sum above 1E-12).

```gams
   dataMS(MS,'COCO1',Splitacts,ROWS_LOAD,years) $ (  SUM(DACT_TO_PACT(DACT,Splitacts),dataMS(MS,'COCO1',DACT,ROWS_LOAD,"BASM"))
                                                   $ (NOT dataMS(MS,'COCO1',Splitacts,ROWS_LOAD,years))
                                                   $ usable_years(MS,years)
                                                   $ p_data(MS,Splitacts,ROWS_LOAD,"BASM"))
    = SUM(DACT_TO_PACT(DACT,Splitacts),dataMS(MS,'COCO1',DACT,ROWS_LOAD,years))
    *     ( p_data(MS,Splitacts,ROWS_LOAD,"BASM")
           / SUM(DACT_TO_PACT(DACT,Splitacts),dataMS(MS,'COCO1',DACT,ROWS_LOAD,"BASM")))
           $ (    (  (p_data(MS,Splitacts,ROWS_LOAD,"BASM") LT SUM(DACT_TO_PACT(DACT,Splitacts),2*dataMS(MS,'COCO1',DACT,ROWS_LOAD,"BASM")))
                   $ (p_data(MS,Splitacts,ROWS_LOAD,"BASM") GT 0)))

*       if corection factor would be dangerous (too large or zero) take correcting difference
*       ... but variables initialised positive should stay positive:
     +  MAX(1E-12, SUM(DACT_TO_PACT(DACT,Splitacts),dataMS(MS,'COCO1',DACT,ROWS_LOAD,years))
                 + p_data(MS,Splitacts,ROWS_LOAD,"BASM")
                 - SUM(DACT_TO_PACT(DACT,Splitacts),dataMS(MS,'COCO1',DACT,ROWS_LOAD,"BASM")))
                  $ (  ( NOT (  (p_data(MS,Splitacts,ROWS_LOAD,"BASM") LT SUM(DACT_TO_PACT(DACT,Splitacts),2*dataMS(MS,'COCO1',DACT,ROWS_LOAD,"BASM")))
                              $ (p_data(MS,Splitacts,ROWS_LOAD,"BASM") GT 0)))
                     $ ((  SUM(DACT_TO_PACT(DACT,Splitacts),dataMS(MS,'COCO1',DACT,ROWS_LOAD,"BASM"))
                         + p_data(MS,Splitacts,ROWS_LOAD,"BASM")) GT 1E-12));
```

Departures from CAPRI: the port compares with 2 x the sum of the aggregate's BASM, CAPRI with the sum of 2 x each; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e14"></a>
## dataMS (l. 179-183)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_SETF`: dataMS(MS, 'COCO1', SETF components, ROWS_LOAD, years): FALL's change from its BASM times p_data's BASM.

```gams
dataMS(MS,'COCO1',COLS,ROWS_LOAD,years) $ (  P_T_ActAgg(COLS,"SETF") $ p_data(MS,COLS,ROWS_LOAD,"BASM")
                                           $ usable_years(MS,years)
                                           $ dataMS(MS,'COCO1',"FALL",ROWS_LOAD,"BASM"))
 = dataMS(MS,'COCO1',"FALL",ROWS_LOAD,years)/dataMS(MS,'COCO1',"FALL",ROWS_LOAD,"BASM")
 * p_data(MS,COLS,ROWS_LOAD,"BASM") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e15"></a>
## dataMS (l. 190-193)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_VSET`: dataMS(MS, 'COCO1', 'VSET', 'LEVL', years) in ExAnteD: at most p_data's BASM.

```gams
dataMS(MS,'COCO1','VSET','LEVL',years) $ (  p_data(MS,'VSET','LEVL','BASM')
                                          $ usable_years(MS,years) and ExAnteD(YEARS)
                                          $ dataMS(MS,'COCO1','VSET','LEVL',years) )
 = MIN(p_data(MS,'VSET','LEVL','BASM'), dataMS(MS,'COCO1','VSET','LEVL',years) );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e16"></a>
## dataMS (l. 198-203)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_UVAG`: dataMS(MS, 'COCO1', 'UVAG', ROWS_LOAD, years): UVAP's change from its BASM times p_data's BASM.

```gams
dataMS(MS,'COCO1','UVAG',ROWS_LOAD,years) $ ( SUM(BASYRS5,p_data(MS,"UVAG",ROWS_LOAD,BASYRS5))
                                             $ usable_years(MS,years)
                                             $   p_data(MS,"UVAG",ROWS_LOAD,"BASM")
                                             $ dataMS(MS,'COCO1',"UVAP",ROWS_LOAD,"BASM"))
 = dataMS(MS,'COCO1',"UVAP",ROWS_LOAD,years)/dataMS(MS,'COCO1',"UVAP",ROWS_LOAD,"BASM")
 * p_data(MS,"UVAG",ROWS_LOAD,"BASM") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e17"></a>
## dataMS (l. 208-211)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `BASM_mean`: dataMS(MS, 'COCO1', ., ., "BASM") and the non-EU countries' biofuel p_data(MSnoEU28, ., ., "BASM"): the mean of the nonzero BASYRSM values.

```gams
dataMS(MS,'COCO1',MPACT,ROWS_LOAD,"BASM")
   $  (sum(BasYrsM $ dataMS(MS,'COCO1',MPACT,ROWS_LOAD,BasYrsM), 1.) $ (DMPACT(MPACT) or P_T_ActAgg(MPACT,"SETF")))
 = sum(BasYrsM, dataMS(MS,'COCO1',MPACT,ROWS_LOAD,BasYrsM))
  /sum(BasYrsM $ dataMS(MS,'COCO1',MPACT,ROWS_LOAD,BasYrsM), 1.) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country, coco.apply_country).

<a id="e18"></a>
## dataMS (l. 213-216)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `BASM_mean`: dataMS(MS, 'COCO1', ., ., "BASM") and the non-EU countries' biofuel p_data(MSnoEU28, ., ., "BASM"): the mean of the nonzero BASYRSM values.

```gams
dataMS(MS,'COCO1',"UVAG",ROWS_LOAD,"BASM")
   $  sum(BasYrsM $ dataMS(MS,'COCO1',"UVAG",ROWS_LOAD,BasYrsM), 1.)
 = sum(BasYrsM, dataMS(MS,'COCO1',"UVAG",ROWS_LOAD,BasYrsM))
  /sum(BasYrsM $ dataMS(MS,'COCO1',"UVAG",ROWS_LOAD,BasYrsM), 1.) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country, coco.apply_country).

<a id="e19"></a>
## dataMS (l. 222-227)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_removed`: dataMS(MS, 'COCO1', ., ., years): removed (UVAD; the years without COCO UAAR; MAPR where a raw product has no PRCM; recent GROF and levels where the NUTS 2 regions have none; the flags of positions other than GROF where GROF is given; HCOM of the biofuels, rebooked to BIOF).

```gams
   dataMS(MS,"COCO1","GROF",O,years) $  (  (NOT SUM((map_rr(MS,NT2),BasYrsM), p_data(NT2,"GROF",O,BasYrsM)))
*                                          single region MS are no problem:
                                         $ (SUM(map_rr(MS,NT2),1) GT 1)
                                         $ usable_years(MS,years)
                                         $ (not exPost(years)))
      = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e20"></a>
## dataMS (l. 229-233)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_removed`: dataMS(MS, 'COCO1', ., ., years): removed (UVAD; the years without COCO UAAR; MAPR where a raw product has no PRCM; recent GROF and levels where the NUTS 2 regions have none; the flags of positions other than GROF where GROF is given; HCOM of the biofuels, rebooked to BIOF).

```gams
dataMS(MS,"COCO1",MPACT,"LEVL",years) $ (  (NOT SUM((map_rr(MS,NT2),BasYrsM), p_data(NT2,MPACT,"LEVL",BasYrsM)))
                                         $ (SUM(map_rr(MS,NT2),1) GT 1)
                                         $ usable_years(MS,years)
                                         $ (not exPost(years)))
   = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e21"></a>
## dataMS (l. 240-247)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_removed`: dataMS(MS, 'COCO1', ., ., years): removed (UVAD; the years without COCO UAAR; MAPR where a raw product has no PRCM; recent GROF and levels where the NUTS 2 regions have none; the flags of positions other than GROF where GROF is given; HCOM of the biofuels, rebooked to BIOF).

```gams
dataMS(MS,'COCO1',MrkBaleE,ROWS_LOAD,exAnteD) $ (   (NOT SUM(MrkBaleE1 $ (  (NOT SAMEAS(MrkBaleE1,'GROF'))
                                                                          $ (dataMS(MS,'COCO1',MrkBaleE,ROWS_LOAD,exAnteD) GT 1.E-12)),1))
                                                 $  SUM((years1),dataMS(MS,'COCO1',MrkBaleE,ROWS_LOAD,years1))
                                                 $  (dataMS(MS,'COCO1','GROF',ROWS_LOAD,exAnteD) GT 1.E-12)
                                                 $  (NOT colsNoCoco(MrkBaleE))
                                                 $  (NOT sameas(MrkBaleE,'GROF'))
                                                 $  usable_years(MS,exAnteD))
 = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e22"></a>
## p_data (l. 253-285)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_from_COCO`: p_data(MS, COLS_LOAD, ROWS_LOAD, years) of the usable years after the ex-post ones: COCO's times p_data's BASM over COCO's where that factor lies in (0, 2), else COCO's plus the difference of the BASM (as it is where the sum is negative, 0 below 1E-13, at least 1E-13).

```gams
   p_data(MS,COLS_LOAD,ROWS_LOAD,years) $ (  (not exPost(years))
                                           $ usable_years(MS,years)
                                           $ dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,years)
                                           $ (dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,"BASM") or (p_data(MS,COLS_LOAD,ROWS_LOAD,"BASM") EQ 0)))
    = dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,years)
    * (p_data(MS,COLS_LOAD,ROWS_LOAD,"BASM")/dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,"BASM"))
                  $      (    (  (p_data(MS,COLS_LOAD,ROWS_LOAD,"BASM") GT 0)
*                                                                            Factor 2 appeared to be the largest acceptable factor:
                               $ (p_data(MS,COLS_LOAD,ROWS_LOAD,"BASM") LT (2*dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,"BASM")))))


*       Correcting difference with conditionals if correction factor would be dangerous (too large or zero):

*             case 1: for NTRD that does not require further measures:
     +(       ( dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,years)
              + p_data(MS,COLS_LOAD,ROWS_LOAD,"BASM")
              - dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,"BASM"))
              $ ( (dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,years)+ p_data(MS,COLS_LOAD,ROWS_LOAD,"BASM")) LT 0)

*             case 2: variables zero (<1E-13) according to coco and res_04 should stay zero:
        +     0
              $ (  ((dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,years)+ p_data(MS,COLS_LOAD,ROWS_LOAD,"BASM")) GE 0)
                 $ ((dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,years)+ p_data(MS,COLS_LOAD,ROWS_LOAD,"BASM")) LT 1E-13))

*             case 3: variables initialised positive should stay positive:
        +     MAX(1E-13, ( dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,years)
                         + p_data(MS,COLS_LOAD,ROWS_LOAD,"BASM")
                         - dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,"BASM")))
              $ ( (dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,years)+ p_data(MS,COLS_LOAD,ROWS_LOAD,"BASM")) GE 1E-13)

       )           $     (NOT (  (p_data(MS,COLS_LOAD,ROWS_LOAD,"BASM") GT 0)
                               $ (p_data(MS,COLS_LOAD,ROWS_LOAD,"BASM") LT (2*dataMS(MS,'COCO1',COLS_LOAD,ROWS_LOAD,"BASM")))))
                              ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e23"></a>
## p_data (l. 290-295)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_GROF_flag`: p_data(MS, "GROF", O, years) above 1E-13 without a producing activity: 1E-13 where some activity has a level, else removed.

```gams
   p_data(MS,"GROF",O,years) $  (  (NOT SUM(PACT_TO_O(MPACT,O) $ (p_data(MS,MPACT,"LEVL",years) GT 2E-13),1))
                                 $ usable_years(MS,years)
                                 $ (p_data(MS,"GROF",O,years) GT 1E-13)
                                 $ (not exPost(years)))
*             If LEVL is exactly zero and hence may be estimated, so should be GROF
      = 1E-13 $ SUM(PACT_TO_O(MPACT,O) $ p_data(MS,MPACT,"LEVL",years),1);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e24"></a>
## p_data (l. 299-302)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_EAAG_flag`: p_data(MS, "EAAG", O, years) where GROF is that flag: the flag.

```gams
p_data(MS,"EAAG",O,years) $  (  (not exPost(years))
                              $ usable_years(MS,years)
                              $ (p_data(MS,"GROF",O,years) EQ 1E-13))
   = 1E-13 ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e25"></a>
## p_data (l. 304-310)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_LEVL_flag`: p_data(MS, MPACT, "LEVL", years) above 1E-13 without an output (set-aside excepted): 1E-13 where some output has GROF, else removed.

```gams
   p_data(MS,MPACT,"LEVL",years) $  (  (NOT SUM(PACT_TO_O(MPACT,O) $ (p_data(MS,"GROF",O,years) GT 2E-13),1))
                                     $ usable_years(MS,years)
                                     $ (p_data(MS,MPACT,"LEVL",years) GT 1E-13)
                                     $ (NOT P_T_ActAgg(MPACT,"SETF"))
                                     $ (not exPost(years)))
*             If GROF is exactly zero and hence may be estimated, so should be LEVL
      = 1E-13 $ SUM(PACT_TO_O(MPACT,O) $ p_data(MS,"GROF",O,years),1);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e26"></a>
## dataMS (l. 330-332)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_BIOF`: dataMS(MS, 'COCO1', 'BIOF', biofuels, expostT_basm): plus HCOM (the biofuels' consumption booked to BIOF).

```gams
dataMS(MS,'COCO1','BIOF',biofuels,expostT_basm) $ dataMS(MS,'COCO1','HCOM',biofuels,expostT_basm)
   = dataMS(MS,'COCO1','BIOF',biofuels,expostT_basm)
   + dataMS(MS,'COCO1','HCOM',biofuels,expostT_basm);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e27"></a>
## dataMS (l. 333)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `dataMS_removed`: dataMS(MS, 'COCO1', ., ., years): removed (UVAD; the years without COCO UAAR; MAPR where a raw product has no PRCM; recent GROF and levels where the NUTS 2 regions have none; the flags of positions other than GROF where GROF is given; HCOM of the biofuels, rebooked to BIOF).

```gams
dataMS(MS,'COCO1','HCOM',biofuels,expostT_basm) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country).

<a id="e28"></a>
## p_data (l. 335-342)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_bio`: p_data(MS, BioColsCoco / ., ROWS_LOAD / bioROWSCoco, expostT_basm): COCO's biofuel positions, 1E-13 where COCO has none but some country has the position after 2002 (and COCO UAAR).

```gams
   p_data(MS,BioColsCoco,ROWS_LOAD,expostT_basm) =dataMS(MS,'COCO1',BioColsCoco,ROWS_LOAD,expostT_basm)
*                                                near zero assingment prevents that non-zero data are invented later
                                                 + 1E-13 $ (  (not dataMS(MS,'COCO1',BioColsCoco,ROWS_LOAD,expostT_basm))
                                                            $  sum((bioExpostYears,MS1) $ dataMS(MS1,'COCO1',BioColsCoco,ROWS_LOAD,bioExpostYears),1)
                                                            $  dataMS(MS,"COCO1","UAAR","LEVL",expostT_basm)
*                                                           but near zero PRCB or PRCBY give weird projections in bio_trend.gms:
                                                            $  (not (sameas(bioColsCoco,"PRCB") or sameas(bioColsCoco,"PRCBY")))
                                                            $  bioExpostYears(expostT_basm));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e29"></a>
## p_data (l. 343-349)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_bio`: p_data(MS, BioColsCoco / ., ROWS_LOAD / bioROWSCoco, expostT_basm): COCO's biofuel positions, 1E-13 where COCO has none but some country has the position after 2002 (and COCO UAAR).

```gams
   p_data(MS,COLS_LOAD,bioROWSCoco,expostT_basm) $ (not sameas(cols_load,"uvad"))
                                                 =dataMS(MS,'COCO1',COLS_LOAD,bioROWSCoco,expostT_basm)
*                                                near zero assingment prevents that non-zero data are invented later
                                                 + 1E-13 $ (  (not dataMS(MS,'COCO1',COLS_LOAD,bioROWSCoco,expostT_basm))
                                                            $  sum((bioExpostYears,MS1) $ dataMS(MS1,'COCO1',COLS_LOAD,bioROWSCoco,bioExpostYears),1)
                                                            $  dataMS(MS,"COCO1","UAAR","LEVL",expostT_basm)
                                                            $  bioExpostYears(expostT_basm));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e30"></a>
## p_data (l. 352)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_copy`: p_data(., ., ., expostT_basm / Years): taken over (the fuels' UVAG from COCO's UVAP; the non-EU countries' biofuel positions from fao_agg's p_biofuelData; their fossil fuels' UVAD from CPRI; the biofuels' UVAG and UVAP from PPRI and PMRK; PRCB, PRCBY; GLYC's prices; HCOM of the fuels from DOMM).

```gams
p_data(MS,"UVAG",fuels,expostT_basm) =dataMS(MS,'COCO1',"UVAP",fuels,expostT_basm);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e31"></a>
## p_biofuelData (l. 364-365)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_biofuelData_NAGR`: p_biofuelData(MSnoEU28, "NAGR", biofuels, years): plus the exogenous demand.

```gams
p_biofuelData(MSnoEU28,"NAGR",biofuels,years) = p_biofuelData(MSnoEU28,"NAGR",biofuels,years)
  + p_biofuelData(MSnoEU28,"EXOG",biofuels,years);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e32"></a>
## p_data (l. 370-371)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_copy`: p_data(., ., ., expostT_basm / Years): taken over (the fuels' UVAG from COCO's UVAP; the non-EU countries' biofuel positions from fao_agg's p_biofuelData; their fossil fuels' UVAD from CPRI; the biofuels' UVAG and UVAP from PPRI and PMRK; PRCB, PRCBY; GLYC's prices; HCOM of the fuels from DOMM).

```gams
p_data(MSnoEU28,BioColsCoco,rows,expostT_basm) $ (abs(p_data(MSnoEU28,BioColsCoco,rows,expostT_basm)) le 1e-13)
  = p_biofuelData(MSnoEU28,BioColsCoco,rows,expostT_basm);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e33"></a>
## p_data (l. 372-374)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_copy`: p_data(., ., ., expostT_basm / Years): taken over (the fuels' UVAG from COCO's UVAP; the non-EU countries' biofuel positions from fao_agg's p_biofuelData; their fossil fuels' UVAD from CPRI; the biofuels' UVAG and UVAP from PPRI and PMRK; PRCB, PRCBY; GLYC's prices; HCOM of the fuels from DOMM).

```gams
p_data(MSnoEU28,cols,bioROWSCoco,expostT_basm) $ (abs(p_data(MSnoEU28,cols,bioROWSCoco,expostT_basm)) le 1e-13)
  = p_biofuelData(MSnoEU28,cols,bioROWSCoco,expostT_basm)
  ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e34"></a>
## p_data (l. 375-376)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_copy`: p_data(., ., ., expostT_basm / Years): taken over (the fuels' UVAG from COCO's UVAP; the non-EU countries' biofuel positions from fao_agg's p_biofuelData; their fossil fuels' UVAD from CPRI; the biofuels' UVAG and UVAP from PPRI and PMRK; PRCB, PRCBY; GLYC's prices; HCOM of the fuels from DOMM).

```gams
p_data(MSnoEU28,"UVAD",fosfuels,expostT_basm)  $ (abs(p_data(MSnoEU28,"UVAD",fosfuels,expostT_basm)) le 1e-13)
  = p_data(MSnoEU28,"CPRI",fosfuels,expostT_basm);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e35"></a>
## p_data (l. 380-383)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `BASM_mean`: dataMS(MS, 'COCO1', ., ., "BASM") and the non-EU countries' biofuel p_data(MSnoEU28, ., ., "BASM"): the mean of the nonzero BASYRSM values.

```gams
p_data(MSnoEU28,BioColsCoco,rows,"BASM") $ (  (abs(p_data(MSnoEU28,BioColsCoco,rows,"BASM")) le 1.e-13)
                                            $ sum(BASYRSM $(p_data(MSnoEU28,BioColsCoco,rows,BASYRSM)),1))
  = sum(BASYRSM,p_data(MSnoEU28,BioColsCoco,rows,BASYRSM))
       /sum(BASYRSM $(p_data(MSnoEU28,BioColsCoco,rows,BASYRSM)),1) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country, coco.apply_country).

<a id="e36"></a>
## p_data (l. 385-388)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `BASM_mean`: dataMS(MS, 'COCO1', ., ., "BASM") and the non-EU countries' biofuel p_data(MSnoEU28, ., ., "BASM"): the mean of the nonzero BASYRSM values.

```gams
p_data(MSnoEU28,cols,bioROWSCoco,"BASM") $ ( (abs(p_data(MSnoEU28,cols,bioROWSCoco,"BASM")) le 1.e-13)
                                           $ sum(BASYRSM $(p_data(MSnoEU28,cols,bioROWSCoco,BASYRSM)),1))
  = sum(BASYRSM,p_data(MSnoEU28,cols,bioROWSCoco,BASYRSM))
       /sum(BASYRSM $(p_data(MSnoEU28,cols,bioROWSCoco,BASYRSM)),1) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.prepare_country, coco.apply_country).

<a id="e37"></a>
## p_data (l. 392-394)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_copy`: p_data(., ., ., expostT_basm / Years): taken over (the fuels' UVAG from COCO's UVAP; the non-EU countries' biofuel positions from fao_agg's p_biofuelData; their fossil fuels' UVAD from CPRI; the biofuels' UVAG and UVAP from PPRI and PMRK; PRCB, PRCBY; GLYC's prices; HCOM of the fuels from DOMM).

```gams
p_data(MS,"UVAG",biofuels,expostT_basm) $ ((abs(p_data(MS,"UVAG",biofuels,expostT_basm)) le 1.e-13)
                                          $ p_biofuelData(MS,"PPRI",biofuels,expostT_basm))
  = p_biofuelData(MS,"PPRI",biofuels,expostT_basm);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e38"></a>
## p_data (l. 396-398)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_copy`: p_data(., ., ., expostT_basm / Years): taken over (the fuels' UVAG from COCO's UVAP; the non-EU countries' biofuel positions from fao_agg's p_biofuelData; their fossil fuels' UVAD from CPRI; the biofuels' UVAG and UVAP from PPRI and PMRK; PRCB, PRCBY; GLYC's prices; HCOM of the fuels from DOMM).

```gams
p_data(MS,"UVAP",biofuels,expostT_basm) $ ( (abs(p_data(MS,"UVAP",biofuels,expostT_basm)) le 1.e-13)
                                          $ p_biofuelData(MS,"PMRK",biofuels,expostT_basm))
  = p_biofuelData(MS,"PMRK",biofuels,expostT_basm);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e39"></a>
## p_data (l. 402-404)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_UVAD_biofuels`: p_data(MS, "UVAD", biofuels, expostT_basm) without one: the market price plus the consumption tax.

```gams
p_data(MS,"UVAD",biofuels,expostT_basm) $ ( (not p_data(MS,"UVAD",biofuels,expostT_basm))
                                          $ p_data(MS,"UVAP",biofuels,expostT_basm))
  = p_data(MS,"UVAP",biofuels,expostT_basm)+ p_data(MS,"CTAX",biofuels,expostT_basm);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e40"></a>
## p_data (l. 408-410)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_copy`: p_data(., ., ., expostT_basm / Years): taken over (the fuels' UVAG from COCO's UVAP; the non-EU countries' biofuel positions from fao_agg's p_biofuelData; their fossil fuels' UVAD from CPRI; the biofuels' UVAG and UVAP from PPRI and PMRK; PRCB, PRCBY; GLYC's prices; HCOM of the fuels from DOMM).

```gams
p_data(MS,"PRCB",biostock,expostT_basm) $ ( (p_data(MS,"PRCB",biostock,expostT_basm) le 1.e-13)
                                          $ p_biofuelData(MS,"PRCB",biostock,expostT_basm))
  = p_biofuelData(MS,"PRCB",biostock,expostT_basm);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e41"></a>
## p_data (l. 412-414)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_copy`: p_data(., ., ., expostT_basm / Years): taken over (the fuels' UVAG from COCO's UVAP; the non-EU countries' biofuel positions from fao_agg's p_biofuelData; their fossil fuels' UVAD from CPRI; the biofuels' UVAG and UVAP from PPRI and PMRK; PRCB, PRCBY; GLYC's prices; HCOM of the fuels from DOMM).

```gams
p_data(MS,"PRCBY",biostock,expostT_basm) $ ( (p_data(MS,"PRCBY",biostock,expostT_basm)  le 1.e-13)
                                           $ p_biofuelData(MS,"PRCBY",biostock,expostT_basm))
  = p_biofuelData(MS,"PRCBY",biostock,expostT_basm);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e42"></a>
## p_data (l. 418-419)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_copy`: p_data(., ., ., expostT_basm / Years): taken over (the fuels' UVAG from COCO's UVAP; the non-EU countries' biofuel positions from fao_agg's p_biofuelData; their fossil fuels' UVAD from CPRI; the biofuels' UVAG and UVAP from PPRI and PMRK; PRCB, PRCBY; GLYC's prices; HCOM of the fuels from DOMM).

```gams
p_data(MS,"UVAG","GLYC",expostT_basm) $ (p_data(MS,"UVAG","GLYC",expostT_basm) le 1.e-13)
  = p_biofuelData(MS,"UVAG","GLYC",expostT_basm);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e43"></a>
## p_data (l. 420-421)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_copy`: p_data(., ., ., expostT_basm / Years): taken over (the fuels' UVAG from COCO's UVAP; the non-EU countries' biofuel positions from fao_agg's p_biofuelData; their fossil fuels' UVAD from CPRI; the biofuels' UVAG and UVAP from PPRI and PMRK; PRCB, PRCBY; GLYC's prices; HCOM of the fuels from DOMM).

```gams
p_data(MS,"UVAP","GLYC",expostT_basm) $ (p_data(MS,"UVAP","GLYC",expostT_basm) le 1.e-13)
  = p_biofuelData(MS,"UVAP","GLYC",expostT_basm);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e44"></a>
## p_data (l. 493-495)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_NAGR_default`: p_data(MS, "NAGR", SECO_BIOF, expostT_basm) from 2000 without one.

```gams
p_data(MS,"NAGR",SECO_BIOF,expostT_basm) $ (    ((ORDT(expostT_basm) GE ORDT("2000")) or SAMEAS(expostT_basm,"BASM"))
                                            $ (NOT p_data(MS,"NAGR",SECO_BIOF,expostT_basm))
                                            ) = 1E-15;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e45"></a>
## p_data (l. 497-499)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_default`: p_data(MS, MAPR / DOMM / BIOF, SECO_BIOF / potentialStocks, expostT_basm) from 2000 without one (DOMM and BIOF without production or imports; the potential stocks with DOMM).

```gams
p_data(MS,"MAPR",SECO_BIOF,expostT_basm) $ (    ((ORDT(expostT_basm) GE ORDT("2000")) or SAMEAS(expostT_basm,"BASM"))
                                            $ (NOT p_data(MS,"MAPR",SECO_BIOF,expostT_basm))
                                            ) = 1E-14;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e46"></a>
## p_data (l. 502-506)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_default`: p_data(MS, MAPR / DOMM / BIOF, SECO_BIOF / potentialStocks, expostT_basm) from 2000 without one (DOMM and BIOF without production or imports; the potential stocks with DOMM).

```gams
p_data(MS,"DOMM",SECO_BIOF,expostT_basm) $ (    ((ORDT(expostT_basm) GE ORDT("2000")) or SAMEAS(expostT_basm,"BASM"))
                                            $ (p_data(MS,"MAPR",SECO_BIOF,expostT_basm) LT 1E-13)
                                            $ (p_data(MS,"IMPT",SECO_BIOF,expostT_basm) LT 1E-13)
                                            $ (NOT p_data(MS,"DOMM",SECO_BIOF,expostT_basm))
                                            ) = 1E-14;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e47"></a>
## p_data (l. 508-512)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_default`: p_data(MS, MAPR / DOMM / BIOF, SECO_BIOF / potentialStocks, expostT_basm) from 2000 without one (DOMM and BIOF without production or imports; the potential stocks with DOMM).

```gams
p_data(MS,"BIOF",SECO_BIOF,expostT_basm) $ (    ((ORDT(expostT_basm) GE ORDT("2000")) or SAMEAS(expostT_basm,"BASM"))
                                            $ (p_data(MS,"MAPR",SECO_BIOF,expostT_basm) LT 1E-13)
                                            $ (p_data(MS,"IMPT",SECO_BIOF,expostT_basm) LT 1E-13)
                                            $ (NOT p_data(MS,"BIOF",SECO_BIOF,expostT_basm))
                                            ) = 1E-14;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e48"></a>
## p_data (l. 514-519)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_BIOF_stock`: p_data(MS, "BIOF", "SWHE" / "RAPO", expostT_basm) where no stock is used: the biofuel's production over the extraction rate.

```gams
p_data(MS,"BIOF","SWHE",expostT_basm) $ (  (sum(STOCK_TO_FUEL(potentialStocks,"BIOE"),
                                                p_data(MS,"BIOF",potentialStocks,expostT_basm)) LT 1E-12)
                                         $ (p_data(MS,"MAPR","BIOE",expostT_basm) LT 1E-12)
                                         $ p_data(MS,"DOMM","SWHE",expostT_basm)
                                         $ ((ORDT(expostT_basm) GE ORDT("2000")) or SAMEAS(expostT_basm,"BASM")))
    = p_data(MS,"MAPR","BIOE",expostT_basm)/P_ExtrRates("BIOE","SWHE");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e49"></a>
## p_data (l. 521-526)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_BIOF_stock`: p_data(MS, "BIOF", "SWHE" / "RAPO", expostT_basm) where no stock is used: the biofuel's production over the extraction rate.

```gams
p_data(MS,"BIOF","RAPO",expostT_basm) $ (  (sum(STOCK_TO_FUEL(potentialStocks,"BIOD"),
                                                p_data(MS,"BIOF",potentialStocks,expostT_basm)) LT 1E-12)
                                         $ (p_data(MS,"MAPR","BIOD",expostT_basm) LT 1E-12)
                                         $ ((ORDT(expostT_basm) GE ORDT("2000")) or SAMEAS(expostT_basm,"BASM"))
                                         $ p_data(MS,"DOMM","RAPO",expostT_basm))
                                      = p_data(MS,"MAPR","BIOD",expostT_basm)/P_ExtrRates("BIOD","RAPO");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e50"></a>
## p_data (l. 530-532)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_default`: p_data(MS, MAPR / DOMM / BIOF, SECO_BIOF / potentialStocks, expostT_basm) from 2000 without one (DOMM and BIOF without production or imports; the potential stocks with DOMM).

```gams
p_data(MS,"BIOF",potentialStocks,expostT_basm) $ (  ((ORDT(expostT_basm) GE ORDT("2000")) or SAMEAS(expostT_basm,"BASM"))
                                                  $ (NOT p_data(MS,"BIOF",potentialStocks,expostT_basm))
                                                  $ p_data(MS,"DOMM",potentialStocks,expostT_basm)) = 1E-14;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e51"></a>
## p_data (l. 535-539)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_MAPR_DDGS`: p_data(MS, "MAPR", "DDGS", expostT_basm) without one: the stocks' BIOF times their DDGS by-product coefficients.

```gams
p_data(MS,"MAPR","DDGS",expostT_basm) $ (  (sum(STOCK_TO_FUEL(potentialStocks,"BIOE"),
                                                p_data(MS,"BIOF",potentialStocks,expostT_basm)) LT 1E-12)
                                         $ (NOT p_data(MS,"MAPR","DDGS",expostT_basm))
                                         $ ((ORDT(expostT_basm) GE ORDT("2000")) or SAMEAS(expostT_basm,"BASM")))
    = SUM(STOCK_TO_BY(potentialStocks,"DDGS"),p_data(MS,"BIOF",potentialStocks,expostT_basm)*p_ByProduct("DDGS",potentialStocks));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e52"></a>
## p_data (l. 544)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_removed`: p_data(MS / Rest, ., ., years): removed (the years without COCO UAAR but the population; GROF of the secondary products).

```gams
p_data(MS,COLS,ROWS,years) $ ((NOT usable_years(MS,years)) $ (NOT (SAMEAS(COLS,"INHA") $ SAMEAS(ROWS,"LEVL"))))= 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e53"></a>
## p_data (l. 548)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_removed`: p_data(MS / Rest, ., ., years): removed (the years without COCO UAAR but the population; GROF of the secondary products).

```gams
p_data(Rest,"GROF",SECOM,YEARS) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).

<a id="e54"></a>
## p_data (l. 551)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_coco1_data.py`, `p_data_copy`: p_data(., ., ., expostT_basm / Years): taken over (the fuels' UVAG from COCO's UVAP; the non-EU countries' biofuel positions from fao_agg's p_biofuelData; their fossil fuels' UVAD from CPRI; the biofuels' UVAG and UVAP from PPRI and PMRK; PRCB, PRCBY; GLYC's prices; HCOM of the fuels from DOMM).

```gams
p_data(Rest,'HCOM',FUEL_ROWS,Years) = p_data(Rest,'DOMM',FUEL_ROWS,Years);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco.apply_country).
