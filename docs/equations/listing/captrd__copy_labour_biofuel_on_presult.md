# captrd/copy_labour_biofuel_on_presult.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/copy_labour_biofuel_on_presult.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 10 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [25](#e1) | `p_data` | `capri_mod.pipeline.captrd.equations.copy_labour_biofuel_on_presult.p_data_GROF_ILAB_BASM` | ported |
| [30](#e2) | `p_data` | `capri_mod.pipeline.captrd.equations.copy_labour_biofuel_on_presult.p_data_GROF_LABP_BASM` | ported |
| [32-34](#e3) | `p_result` | `capri_mod.pipeline.captrd.equations.copy_labour_biofuel_on_presult.p_result_GROF_LABP_Step3` | ported |
| [36-38](#e4) | `p_result` | `capri_mod.pipeline.captrd.equations.copy_labour_biofuel_on_presult.p_result_GROF_LABT_Step3` | ported |
| [40](#e5) | `p_result` | `capri_mod.pipeline.captrd.equations.copy_labour_biofuel_on_presult.p_result_GROF_LABF_Step3` | ported |
| [44-45](#e6) | `p_result` | `capri_mod.pipeline.captrd.equations.copy_labour_biofuel_on_presult.p_result_GROF_ILAB_Step1` | ported |
| [49-50](#e7) | `p_result` | `capri_mod.pipeline.captrd.equations.copy_labour_biofuel_on_presult.p_result_PACT_ILAB_Step3` | ported |
| [54](#e8) | `p_result` | `capri_mod.pipeline.captrd.equations.copy_labour_biofuel_on_presult.p_result_PACT_LABT_Step3` | ported |
| [58-59](#e9) | `p_result` | `capri_mod.pipeline.captrd.equations.copy_labour_biofuel_on_presult.p_result_fossilFuels_Step3` | ported |
| [63-64](#e10) | `p_result` | `capri_mod.pipeline.captrd.equations.copy_labour_biofuel_on_presult.p_result_INHA_LEVL_Step3` | ported |

<a id="e1"></a>
## p_data (l. 25)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/copy_labour_biofuel_on_presult.py`, `p_data_GROF_ILAB_BASM`: p_data(Rest, "GROF", ILAB, "BASM"): labour (LABT, LABF, LABP) of the base year from the activities' coefficients and levels, in 1000 hours.

```gams
p_data(rEst,"GROF",ILAB,"BASM") = SUM(MPACT, p_data(rEst,MPACT,ILAB,"BASM") * p_data(rEst,MPACT,"LEVL","BASM")) * 0.001;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step3_copies.copy).

<a id="e2"></a>
## p_data (l. 30)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/copy_labour_biofuel_on_presult.py`, `p_data_GROF_LABP_BASM`: p_data(Rest, "GROF", "LABP", "BASM"): paid labour, total less family labour.

```gams
p_data(rEst,"GROF","LABP","BASM") = p_data(rEst,"GROF","LABT","BASM") -  p_data(rEst,"GROF","LABF","BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step3_copies.copy).

<a id="e3"></a>
## p_result (l. 32-34)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/copy_labour_biofuel_on_presult.py`, `p_result_GROF_LABP_Step3`: p_result(Rest, "GROF", "LABP", exAnte, "Step3"): paid labour at the trend of LABN (its Step3 over its BASM).

```gams
p_result(rEst,"GROF","LABP",exAnte,"Step3")
   = p_data(rEst,"GROF","LABP","BASM") * SUM(MAP_RR(MS,rEst) $ p_data(MS,"GROF","LABN","BASM") ,
                                                      p_result(MS,"GROF","LABN",exAnte,"Step3")/p_data(MS,"GROF","LABN","BASM"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step3_copies.copy).

<a id="e4"></a>
## p_result (l. 36-38)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/copy_labour_biofuel_on_presult.py`, `p_result_GROF_LABT_Step3`: p_result(Rest, "GROF", "LABT", exAnte, "Step3"): total labour at the trend of LABO (its Step3 over its BASM).

```gams
p_result(rEst,"GROF","LABT",exAnte,"Step3")
   = p_data(rEst,"GROF","LABT","BASM") * SUM(MAP_RR(MS,rEst) $ p_data(MS,"GROF","LABO","BASM"),
                                                      p_result(MS,"GROF","LABO",exAnte,"Step3")/p_data(MS,"GROF","LABO","BASM"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step3_copies.copy).

<a id="e5"></a>
## p_result (l. 40)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/copy_labour_biofuel_on_presult.py`, `p_result_GROF_LABF_Step3`: p_result(Rest, "GROF", "LABF", exAnte, "Step3"): family labour, total less paid labour.

```gams
p_result(rEst,"GROF","LABF",exAnte,"Step3") = p_result(rEst,"GROF","LABT",exAnte,"Step3") - p_result(rEst,"GROF","LABP",exAnte,"Step3");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step3_copies.copy).

<a id="e6"></a>
## p_result (l. 44-45)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/copy_labour_biofuel_on_presult.py`, `p_result_GROF_ILAB_Step1`: p_result(Rest, "GROF", ILAB, exAnte, "Step1"): labour at the base year's coefficients and the result's levels.

```gams
p_result(rEst,"GROF",ILAB,exAnte,"Step1")
   =  SUM(MPACT, p_data(rEst,MPACT,ILAB,"BASM") * p_result(rEst,MPACT,"LEVL",exAnte,"Step3")) * 0.001;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step3_copies.copy).

<a id="e7"></a>
## p_result (l. 49-50)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/copy_labour_biofuel_on_presult.py`, `p_result_PACT_ILAB_Step3`: p_result(Rest, PACT, ILAB, exAnte, "Step3"): an activity's labour coefficient scaled so that the activities' labour adds up to GROF's (where Step1 is nonzero).

```gams
p_result(rEst,PACT,ILAB,exAnte,"Step3") $ p_result(rEst,"GROF",ILAB,exAnte,"Step1")
   =  p_data(rEst,PACT,ILAB,"BASM") * p_result(rEst,"GROF",ILAB,exAnte,"Step3")/p_result(rEst,"GROF",ILAB,exAnte,"Step1");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step3_copies.copy).

<a id="e8"></a>
## p_result (l. 54)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/copy_labour_biofuel_on_presult.py`, `p_result_PACT_LABT_Step3`: p_result(Rest, PACT, "LABT", exAnte, "Step3"): an activity's total labour, family plus paid.

```gams
p_result(rEst,PACT,"LABT",exAnte,"Step3") = p_result(rEst,PACT,"LABF",exAnte,"Step3") + p_result(rEst,PACT,"LABP",exAnte,"Step3");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step3_copies.copy).

<a id="e9"></a>
## p_result (l. 58-59)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/copy_labour_biofuel_on_presult.py`, `p_result_fossilFuels_Step3`: p_result(Rest, cols, fossilFuels, exAnte, "Step3"): the fossil fuels' positions at the expert supports.

```gams
p_result(rEst,cols,fossilFuels,exAnte,"Step3") $  p_result(rEst,cols,fossilFuels,exAnte,"Expert")
                                               =  p_result(rEst,cols,fossilFuels,exAnte,"Expert");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step3_copies.copy).

<a id="e10"></a>
## p_result (l. 63-64)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/copy_labour_biofuel_on_presult.py`, `p_result_INHA_LEVL_Step3`: p_result(Rest, "INHA", "LEVL", exAnte, "Step3"): the population, the exogenous series.

```gams
p_result(rEst,"INHA","LEVL",exAnte,"Step3") $  p_result(rEst,"INHA","LEVL",exAnte,"p_data")
                                            =  p_result(rEst,"INHA","LEVL",exAnte,"p_data");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step3_copies.copy).
