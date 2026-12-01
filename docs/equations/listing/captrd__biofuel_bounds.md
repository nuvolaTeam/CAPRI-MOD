# captrd/biofuel_bounds.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/biofuel_bounds.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 8 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [19-24](#e1) | `V_EstV_PRCB` | `capri_mod.pipeline.captrd.equations.biofuel_bounds.V_EstV_PRCB` | departure |
| [27-28](#e2) | `V_EstV_BIOF_bioStock` | `capri_mod.pipeline.captrd.equations.biofuel_bounds.V_EstV_BIOF_bioStock` | ported |
| [31](#e3) | `V_EstV_lo_BIOF_SUGA` | `capri_mod.pipeline.captrd.equations.biofuel_bounds.V_EstV_lo_BIOF_SUGA` | ported |
| [34-45](#e4) | `V_EstV_SECO_BIOF` | `capri_mod.pipeline.captrd.equations.biofuel_bounds.V_EstV_SECO_BIOF` | ported |
| [46-47](#e5) | `V_EstV_fx_NAGR_SECG` | `capri_mod.pipeline.captrd.equations.biofuel_bounds.V_EstV_fx_NAGR_SECG` | ported |
| [51-55](#e6) | `V_EstV_NECR` | `capri_mod.pipeline.captrd.equations.biofuel_bounds.V_EstV_NECR` | ported |
| [59-61](#e7) | `V_EstV_fx_BIOF_tiny` | `capri_mod.pipeline.captrd.equations.biofuel_bounds.V_EstV_fx_BIOF_tiny` | ported |
| [64-65](#e8) | `V_EstV_fx_BIOF_CERE_MAPR_BIOE` | `capri_mod.pipeline.captrd.equations.biofuel_bounds.V_EstV_fx_BIOF_CERE_MAPR_BIOE` | ported |

<a id="e1"></a>
## V_EstV_PRCB (l. 19-24)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_bounds.py`, `V_EstV_PRCB`: V_EstV.LO and .UP of the biofuel feedstocks' processing (PRCB: 0.1% around the support) and their yields (PRCBY: fixed at the support). Returns (lo, up).

```gams
V_EstV.LO(REST,"PRCB",bioStock,exAnte)     $ (P_DATA(Rest,"PRCB",bioStock,"nObs") ) = P_Result(Rest,"PRCB",bioStock,Exante,"SUPPORT") * 0.999;
V_EstV.L(REST,"PRCB",bioStock,exAnte)      $ (P_DATA(Rest,"PRCB",bioStock,"nObs") ) = P_Result(Rest,"PRCB",bioStock,Exante,"SUPPORT") * 1;
V_EstV.UP(REST,"PRCB",bioStock,exAnte)     $ (P_DATA(Rest,"PRCB",bioStock,"nObs") ) = P_Result(Rest,"PRCB",bioStock,Exante,"SUPPORT") * 1.001;
V_EstV.LO(REST,"PRCBY",bioStock,exAnte)    $ (P_DATA(Rest,"PRCBY",bioStock,"nObs") ) = P_Result(Rest,"PRCBY",bioStock,Exante,"SUPPORT") * 1;
V_EstV.L(REST,"PRCBY",bioStock,exAnte)     $ (P_DATA(Rest,"PRCBY",bioStock,"nObs") ) = P_Result(Rest,"PRCBY",bioStock,Exante,"SUPPORT") * 1;
V_EstV.UP(REST,"PRCBY",bioStock,exAnte)    $ (P_DATA(Rest,"PRCBY",bioStock,"nObs") ) = P_Result(Rest,"PRCBY",bioStock,Exante,"SUPPORT") * 1;
```

Departures from CAPRI: the levels V_EstV.L CAPRI sets alongside (l. 20, 23) are the start point's, not set here; the domain condition in the caller (estimate_bounds._biofuel).

<a id="e2"></a>
## V_EstV_BIOF_bioStock (l. 27-28)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_bounds.py`, `V_EstV_BIOF_bioStock`: V_EstV.LO and .UP of a feedstock's biofuel use: 80% and 120% of its support. Returns (lo, up).

```gams
V_EstV.LO(REST,"BIOF",bioStock,exAnte)    $ (P_DATA(Rest,"BIOF",bioStock,"nObs") ) = P_Result(Rest,"BIOF",bioStock,Exante,"SUPPORT") * 0.8;
V_EstV.UP(REST,"BIOF",bioStock,exAnte)    $ (P_DATA(Rest,"BIOF",bioStock,"nObs") ) = P_Result(Rest,"BIOF",bioStock,Exante,"SUPPORT") * 1.2;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e3"></a>
## V_EstV_lo_BIOF_SUGA (l. 31)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_bounds.py`, `V_EstV_lo_BIOF_SUGA`: V_EstV.LO of sugar's biofuel use where sugar beet's production is fixed at zero: zero.

```gams
V_EstV.LO(REST,"BIOF","SUGA",exAnte)    $ (V_EstV.up(REST,"GROF","SUGB",exAnte) = 0) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e4"></a>
## V_EstV_SECO_BIOF (l. 34-45)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_bounds.py`, `V_EstV_SECO_BIOF`: V_EstV.LO and .UP of the biofuels' secondary products' positions around their supports (MAPR, INDM, NAGR, UVAD 5%, BIOF -0.01% and +5%, SECG 1%). Returns (lo, up).

```gams
V_EstV.LO(REST,"MAPR",SECO_BIOF,exAnte)    $ (P_DATA(Rest,"MAPR",SECO_BIOF,"nObs") ) = P_Result(Rest,"MAPR",SECO_BIOF,Exante,"SUPPORT") * 0.95;
V_EstV.UP(REST,"MAPR",SECO_BIOF,exAnte)    $ (P_DATA(Rest,"MAPR",SECO_BIOF,"nObs") ) = P_Result(Rest,"MAPR",SECO_BIOF,Exante,"SUPPORT") * 1.05;
V_EstV.LO(REST,"BIOF",SECO_BIOF,exAnte)    $ (P_DATA(Rest,"BIOF",SECO_BIOF,"nObs") ) = P_Result(Rest,"BIOF",SECO_BIOF,Exante,"SUPPORT") * 0.9999;
V_EstV.UP(REST,"BIOF",SECO_BIOF,exAnte)    $ (P_DATA(Rest,"BIOF",SECO_BIOF,"nObs") ) = P_Result(Rest,"BIOF",SECO_BIOF,Exante,"SUPPORT") * 1.05;
V_EstV.LO(REST,"INDM",SECO_BIOF,exAnte)    $ (P_DATA(Rest,"INDM",SECO_BIOF,"nObs") ) = P_Result(Rest,"INDM",SECO_BIOF,Exante,"SUPPORT") * 0.95;
V_EstV.UP(REST,"INDM",SECO_BIOF,exAnte)    $ (P_DATA(Rest,"INDM",SECO_BIOF,"nObs") ) = P_Result(Rest,"INDM",SECO_BIOF,Exante,"SUPPORT") * 1.05;
V_EstV.LO(REST,"SECG",SECO_BIOF,exAnte)    $ (P_DATA(Rest,"SECG",SECO_BIOF,"nObs") ) = P_Result(Rest,"SECG",SECO_BIOF,Exante,"SUPPORT") * 0.99;
V_EstV.UP(REST,"SECG",SECO_BIOF,exAnte)    $ (P_DATA(Rest,"SECG",SECO_BIOF,"nObs") ) = P_Result(Rest,"SECG",SECO_BIOF,Exante,"SUPPORT") * 1.01;
V_EstV.LO(REST,"NAGR",SECO_BIOF,exAnte)    $ (P_DATA(Rest,"NAGR",SECO_BIOF,"nObs") ) = P_Result(Rest,"NAGR",SECO_BIOF,Exante,"SUPPORT") * 0.95;
V_EstV.UP(REST,"NAGR",SECO_BIOF,exAnte)    $ (P_DATA(Rest,"NAGR",SECO_BIOF,"nObs") ) = P_Result(Rest,"NAGR",SECO_BIOF,Exante,"SUPPORT") * 1.05;
V_EstV.LO(REST,"UVAD",SECO_BIOF,exAnte)    $ (P_DATA(Rest,"UVAD",SECO_BIOF,"nObs") ) = P_Result(Rest,"UVAD",SECO_BIOF,Exante,"SUPPORT") * 0.95;
V_EstV.UP(REST,"UVAD",SECO_BIOF,exAnte)    $ (P_DATA(Rest,"UVAD",SECO_BIOF,"nObs") ) = P_Result(Rest,"UVAD",SECO_BIOF,Exante,"SUPPORT") * 1.05;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e5"></a>
## V_EstV_fx_NAGR_SECG (l. 46-47)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_bounds.py`, `V_EstV_fx_NAGR_SECG`: V_EstV.FX of NAGR and SECG of the biofuels' secondary products without data: zero.

```gams
V_EstV.FX(REST,"NAGR",SECO_BIOF,exAnte)    $ ( NOT P_DATA(Rest,"NAGR",SECO_BIOF,"nObs") ) = 0;
V_EstV.FX(REST,"SECG",SECO_BIOF,exAnte)    $ ( NOT P_DATA(Rest,"SECG",SECO_BIOF,"nObs") ) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e6"></a>
## V_EstV_NECR (l. 51-55)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_bounds.py`, `V_EstV_NECR`: V_EstV.LO and .UP of the energy crops' level and output (NECR, LEVL and OCRO): 5% around the support. Returns (lo, up).

```gams
V_EstV.LO(REST,"NECR","LEVL",exAnte)    $ (P_DATA(Rest,"NECR","LEVL","nObs") ) = P_Result(Rest,"NECR","LEVL",Exante,"SUPPORT") * 0.95;
V_EstV.UP(REST,"NECR","LEVL",exAnte)    $ (P_DATA(Rest,"NECR","LEVL","nObs") ) = P_Result(Rest,"NECR","LEVL",Exante,"SUPPORT") * 1.05;

V_EstV.LO(REST,"NECR","OCRO",exAnte)    $ (P_DATA(Rest,"NECR","LEVL","nObs") ) = P_Result(Rest,"NECR","OCRO",Exante,"SUPPORT") * 0.95;
V_EstV.UP(REST,"NECR","OCRO",exAnte)    $ (P_DATA(Rest,"NECR","LEVL","nObs") ) = P_Result(Rest,"NECR","OCRO",Exante,"SUPPORT") * 1.05;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e7"></a>
## V_EstV_fx_BIOF_tiny (l. 59-61)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_bounds.py`, `V_EstV_fx_BIOF_tiny`: V_EstV.FX of a biofuel position with a support of at most 1e-14: zero.

```gams
V_EstV.FX(REST,cols,rows,exAnte) $ (  (ABS(P_Result(Rest,cols,rows,Exante,"SUPPORT")) LE 1e-14)
                                    $ P_Result(Rest,cols,rows,Exante,"SUPPORT")
                                    $ (BIOFrelatedCOLS(cols) or BIOFrelatedROWS(rows))) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e8"></a>
## V_EstV_fx_BIOF_CERE_MAPR_BIOE (l. 64-65)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_bounds.py`, `V_EstV_fx_BIOF_CERE_MAPR_BIOE`: V_EstV.FX of the cereals' biofuel use and ethanol's processing below 1e-13 of support: zero.

```gams
V_EstV.FX(REST,"BIOF","CERE",exAnte) $ (P_Result(Rest,"BIOF","CERE",Exante,"SUPPORT") LT 1e-13) = 0;
V_EstV.FX(REST,"MAPR","BIOE",exAnte) $ (P_Result(Rest,"MAPR","BIOE",Exante,"SUPPORT") LT 1e-13) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).
