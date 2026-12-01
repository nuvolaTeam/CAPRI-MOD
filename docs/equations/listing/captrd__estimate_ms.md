# captrd/estimate_ms.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/estimate_ms.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 26 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [55](#e1) | `V_EstV_up_std` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_up_std` | ported |
| [60-68](#e2) | `V_EstV_lo_std` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_lo_std` | ported |
| [78-82](#e3) | `V_EstV_MPACT_LEVL` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_MPACT_LEVL` | ported |
| [108-109](#e4) | `V_EstV_lo_GROF_SUGB` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_lo_GROF_SUGB` | ported |
| [114](#e5) | `V_EstV_fx_INHA_LEVL` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_fx_INHA_LEVL` | ported |
| [120-125](#e6) | `V_EstV_lo_sugar_quota` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_lo_sugar_quota` | ported |
| [159-162](#e7) | `V_EstV_expert` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_expert` | ported |
| [258-263](#e8) | `V_EstV_up_LEVL_try` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_up_LEVL_try` | ported |
| [265-270](#e9) | `V_EstV_lo_LEVL_try` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_lo_LEVL_try` | ported |
| [281-287](#e10) | `V_EstV_lo_INCE_try` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_lo_INCE_try` | ported |
| [289-294](#e11) | `V_EstV_up_INCE_try` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_up_INCE_try` | ported |
| [298-303](#e12) | `V_EstV_lo_widen` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_lo_widen` | departure |
| [305-309](#e13) | `V_EstV_lo_widen_floor` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_lo_widen_floor` | ported |
| [311-316](#e14) | `V_EstV_up_widen` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_up_widen` | departure |
| [317-318](#e15) | `V_EstV_up_PRCY_range` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_up_PRCY_range` | ported |
| [328-329](#e16) | `V_EstV_lo_MPACT_LEVL_again` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_lo_MPACT_LEVL_again` | ported |
| [337-345](#e17) | `V_EstV_lo_OIND_OCRO` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_lo_OIND_OCRO` | ported |
| [355-360](#e18) | `V_EstV_up_MPACT_LEVL_again` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_up_MPACT_LEVL_again` | ported |
| [362](#e19) | `V_EstV_fx_INHA_LEVL_again` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_fx_INHA_LEVL_again` | ported |
| [364-365](#e20) | `V_EstV_lo_GROF_SUGB_again` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_lo_GROF_SUGB_again` | ported |
| [382-387](#e21) | `V_EstV_fx_tiny_again` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_fx_tiny_again` | ported |
| [393-398](#e22) | `V_EstV_UAAR_again` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_UAAR_again` | ported |
| [403-405](#e23) | `V_EstV_fx_land_again` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_fx_land_again` | ported |
| [408](#e24) | `V_EstV_lo_ARTIF_again` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_lo_ARTIF_again` | ported |
| [414-417](#e25) | `V_EstV_reqfcnlim_again` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_reqfcnlim_again` | ported |
| [418](#e26) | `V_EstV_fx_DAYS_again` | `capri_mod.pipeline.captrd.equations.estimate_ms.V_EstV_fx_DAYS_again` | ported |

<a id="e1"></a>
## V_EstV_up_std (l. 55)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_up_std`: V_EstV.UP of every position with data: the standard upper bound, 1e9.

```gams
v_estV.UP(MS,S_ColsEst,S_RowsEst,exAnte) $ p_data(MS,S_ColsEst,S_RowsEst,"nObs") = 1.E+9;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e2"></a>
## V_EstV_lo_std (l. 60-68)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_lo_std`: V_EstV.LO of every position with data or a support: 1% of the support, or the base's negative values of CSSP, of the OCRO and OANI rows and columns.

```gams
v_estV.lo(MS,S_ColsEst,S_RowsEst,Exante) $ (p_data(MS,S_ColsEst,S_RowsEst,"nObs")
                                            or p_result(MS,S_ColsEst,S_RowsEst,ExAnte,"Support") )

   = MAX(  p_result(MS,S_ColsEst,S_RowsEst,ExAnte,"Support") * 0.01,
         + p_data(MS,"CSSP",S_RowsEst,"BASM")  $ ((p_data(MS,"CSSP",S_RowsEst,"BASM")  LT 0) and sameas(S_ColsEst,"CSSP"))
         + p_data(MS,S_ColsEst,"OCRO","BASM")  $ ((p_data(MS,S_ColsEst,"OCRO","BASM")  LT 0) and sameas(S_RowsEst,"OCRO"))
         + p_data(MS,S_ColsEst,"OANI","BASM")  $ ((p_data(MS,S_ColsEst,"OANI","BASM")  LT 0) and sameas(S_RowsEst,"OANI"))
         + p_data(MS,"OCRO",S_RowsEst,"BASM")  $ ((p_data(MS,"OCRO",S_RowsEst,"BASM")  LT 0) and sameas(S_ColsEst,"OCRO"))
         + p_data(MS,"OANI",S_RowsEst,"BASM")  $ ((p_data(MS,"OANI",S_RowsEst,"BASM")  LT 0) and sameas(S_ColsEst,"OANI")));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e3"></a>
## V_EstV_MPACT_LEVL (l. 78-82)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_MPACT_LEVL`: V_EstV.LO and .UP of an activity's level: the lower bound, where nonzero, at least 1e-5 x the member state's NUTS 2 regions with data; the upper bound at least 1.1 x the lower.

```gams
v_estV.LO(Rest,MPACT,"LEVL",exAnte) $ (p_data(Rest,MPACT,"LEVL","nObs") and (v_estV.LO(Rest,MPACT,"LEVL",exAnte) ne 0) )
   = MAX(1.E-5*SUM(MAP_RR(Rest,SRNUTS2) $ p_data(SRNUTS2,MPACT,"LEVL","nObs"), 1),v_estV.LO(Rest,MPACT,"LEVL",exAnte));

v_estV.UP(Rest,MPACT,"LEVL",exAnte) $ p_data(Rest,MPACT,"LEVL","nObs")
   = MAX(v_estV.LO(Rest,MPACT,"LEVL",exAnte)*1.1,v_estV.UP(Rest,MPACT,"LEVL",exAnte));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e4"></a>
## V_EstV_lo_GROF_SUGB (l. 108-109)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_lo_GROF_SUGB`: V_EstV.LO of sugar beet's production under a quota (from 2006): at most the quota.

```gams
v_estV.lo(MS,"GROF","SUGB",Exante) $ ( p_data(MS,"QUTS","SUGB","BASM") and calyea(ExAnte) GE 2006)
   =  MIN(v_estV.lo(MS,"GROF","SUGB",Exante),p_result(MS,"QUTS","SUGB",Exante,"p_data")) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e5"></a>
## V_EstV_fx_INHA_LEVL (l. 114)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_fx_INHA_LEVL`: V_EstV.FX of the population: the exogenous series.

```gams
v_estV.FX(MS,"INHA","LEVL",exante) = p_result(MS,"INHA","LEVL",exante,"p_data");
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e6"></a>
## V_EstV_lo_sugar_quota (l. 120-125)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_lo_sugar_quota`: V_EstV.LO of sugar beet's level, TOOU, production, exports, domestic use and sugar's processing without a sugar quota: zero.

```gams
v_estV.lo(MS,'SUGB','LEVL',exAnte)$(not p_result(ms,'QUTS','SUGA',exAnte,"p_data")) = 0;
v_estV.lo(MS,'SUGB','TOOU',exAnte)$(not p_result(ms,'QUTS','SUGA',exAnte,"p_data")) = 0;
v_estV.lo(MS,'GROF','SUGB',exAnte)$(not p_result(ms,'QUTS','SUGA',exAnte,"p_data")) = 0;
v_estV.lo(MS,'EXPT','SUGB',exAnte)$(not p_result(ms,'QUTS','SUGA',exAnte,"p_data")) = 0;
v_estV.lo(MS,'DOMM','SUGB',exAnte)$(not p_result(ms,'QUTS','SUGA',exAnte,"p_data")) = 0;
v_estV.lo(MS,'MAPR','SUGA',exAnte)$(not p_result(ms,'QUTS','SUGA',exAnte,"p_data")) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e7"></a>
## V_EstV_expert (l. 159-162)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_expert`: V_EstV.LO or .UP of a position with an expert bound (expertlo, expertup): the expert's, as a last resort.

```gams
v_estV.lo(rEst,S_ColsEst,S_RowsEst,Exante) $ p_result(rEst,S_ColsEst,S_RowsEst,exAnte,"expertlo")
   = p_result(rEst,S_ColsEst,S_RowsEst,exAnte,"expertlo") ;
v_estV.up(rEst,S_ColsEst,S_RowsEst,Exante) $ p_result(rEst,S_ColsEst,S_RowsEst,exAnte,"expertup")
   = p_result(rEst,S_ColsEst,S_RowsEst,exAnte,"expertup") ;
```

Departures from CAPRI: none; the aglinkTightLink bounds before it (l. 127-154) are off in the reference run and not ported.

<a id="e8"></a>
## V_EstV_up_LEVL_try (l. 258-263)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_up_LEVL_try`: V_EstV.UP of an activity's level at its upper bound with a multiplier in the first five tries (not an expert's bound): twice the level.

```gams
           v_estV.UP(Rest,MPACT,"LEVL",exAnte)      $ ( (ABS(v_estV.M(Rest,MPACT,"LEVL",exAnte)) GT EPS)
                                                      $ (v_estV.UP(Rest,MPACT,"LEVL",exAnte) EQ v_estV.L(Rest,MPACT,"LEVL",exAnte))
*                                                     no early bound opening for expert bounds which may be tight on purpose
                                                      $ (not (   v_estV.UP(Rest,MPACT,"LEVL",exAnte)
                                                              eq p_result(rEst,MPAct,"LEVL",exAnte,"expertup"))))
              = v_estV.L(Rest,MPACT,"LEVL",exAnte)*2.0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).

<a id="e9"></a>
## V_EstV_lo_LEVL_try (l. 265-270)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_lo_LEVL_try`: V_EstV.LO of an activity's level at its lower bound with a multiplier in the first five tries (not an expert's bound): half the level.

```gams
           v_estV.LO(Rest,MPACT,"LEVL",exAnte)      $ ( (ABS(v_estV.M(Rest,MPACT,"LEVL",exAnte)) GT EPS)
                                                      $ (v_estV.LO(Rest,MPACT,"LEVL",exAnte) EQ v_estV.L(Rest,MPACT,"LEVL",exAnte))
*                                                     no early bound opening for expert bounds which may be tight on purpose
                                                      $ (not (   v_estV.lo(Rest,MPACT,"LEVL",exAnte)
                                                              eq p_result(rEst,MPAct,"LEVL",exAnte,"expertlo"))))
              = v_estV.L(Rest,MPACT,"LEVL",exAnte)*0.5;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).

<a id="e10"></a>
## V_EstV_lo_INCE_try (l. 281-287)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_lo_INCE_try`: V_EstV.LO of an activity's calories (INCE) at an expert's lower bound with a multiplier after five tries: x (1 - 1e-5 n)^n.

```gams
           V_EstV.LO(Rest,NCNC,"INCE",exAnte) $ (  P_DATA(Rest,NCNC,"INCE","nObs")
                                                      $ v_estV.M(Rest,NCNC,"INCE",exAnte)
                                                      $ p_result(rEst,NCNC,"INCE",exAnte,"expertlo")
                                                      $ (v_estV.LO(Rest,NCNC,"INCE",exAnte) eq v_estV.L(Rest,NCNC,"INCE",exAnte))
                                                      )
*                    Permits only 2.5% opening:
               = V_EstV.LO(Rest,NCNC,"INCE",exAnte) * (1 - (0.00001 * nRepeatedSolves(MS)))**nRepeatedSolves(MS);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).

<a id="e11"></a>
## V_EstV_up_INCE_try (l. 289-294)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_up_INCE_try`: V_EstV.UP of an activity's calories at an expert's upper bound with a multiplier after five tries: x (1 + 1e-5 n)^n.

```gams
V_EstV.UP(Rest,NCNC,"INCE",exAnte) $ (  P_DATA(Rest,NCNC,"INCE","nObs")
                                           $ v_estV.M(Rest,NCNC,"INCE",exAnte)
                                           $ p_result(rEst,NCNC,"INCE",exAnte,"expertup")
                                           $ (v_estV.UP(Rest,NCNC,"INCE",exAnte) eq v_estV.L(Rest,NCNC,"INCE",exAnte))
                                           )
    = V_EstV.UP(Rest,NCNC,"INCE",exAnte) * (1 + (0.00001 * nRepeatedSolves(MS)))**nRepeatedSolves(MS);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).

<a id="e12"></a>
## V_EstV_lo_widen (l. 298-303)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_lo_widen`: V_EstV.LO of a position at its lower bound with a multiplier after five tries: 90% of its size lower (1% for the processing yields of the secondary products), at least 0.001.

```gams
              v_estV.LO(Rest,S_ColsEst,S_RowsEst,ExAnte) $ ( (ABS(v_estV.M(Rest,S_ColsEst,S_RowsEst,ExAnte)) GT EPS)
                                             and (v_estV.LO(Rest,S_ColsEst,S_RowsEst,ExAnte) EQ v_estV.L(Rest,S_ColsEst,S_RowsEst,ExAnte)))
                 = v_estV.LO(Rest,S_ColsEst,S_RowsEst,ExAnte)
*                            try to maintain prcy in range defined in fix_est.gms:
                 - MAX(0.001,(0.9-.89 $ (sameas(s_colsest,"prcy") $ seco(s_rowsest)))
                             *ABS(v_estV.LO(Rest,S_ColsEst,S_RowsEst,ExAnte)));
```

Departures from CAPRI: CAPRI's share 0.9 - .89 is 0.010000000000000009 in floating point, the port's 0.01 (a last-digit difference, as the port had it); the domain condition and the binding bounds in the caller (estimate_nlp._widen).

<a id="e13"></a>
## V_EstV_lo_widen_floor (l. 305-309)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_lo_widen_floor`: V_EstV.LO of a position with a positive base after five tries: not below zero, and the processing yields not below 1% of their support.

```gams
              v_estV.LO(Rest,S_ColsEst,S_RowsEst,ExAnte) $ ( (p_data(Rest,S_ColsEst,S_RowsEst,"BASM") GT 0.)
                                                           $ (NOT (SAMEAS(S_ColsEst,"NTRD") or SAMEAS(S_ColsEst,"INTP"))))
                 = MAX(0.,v_estV.LO(Rest,S_ColsEst,S_RowsEst,ExAnte),
*                  ... but processing yields must not vanish because this creates a loophole to dump something into PRCM without an output via MAPR_
                      .01*P_Result(Rest,S_ColsEst,S_RowsEst,Exante,"SUPPORT") $ SAMEAS(S_ColsEst,"PRCY") );
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).

<a id="e14"></a>
## V_EstV_up_widen (l. 311-316)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_up_widen`: V_EstV.UP of a position at its upper bound with a multiplier after five tries: 90% of its size higher (1% for the processing yields of the secondary products), at least 0.001.

```gams
              v_estV.UP(Rest,S_ColsEst,S_RowsEst,ExAnte) $ ( (ABS(v_estV.M(Rest,S_ColsEst,S_RowsEst,ExAnte)) GT EPS)
                                             and (v_estV.UP(Rest,S_ColsEst,S_RowsEst,ExAnte) EQ v_estV.L(Rest,S_ColsEst,S_RowsEst,ExAnte)))
                 = v_estV.UP(Rest,S_ColsEst,S_RowsEst,ExAnte)
*                            try to maintain prcy in range defined in fix_est.gms:
                 + MAX(0.001,(0.9-.89 $ (sameas(s_colsest,"prcy") $ seco(s_rowsest)))
                             *ABS(v_estV.UP(Rest,S_ColsEst,S_RowsEst,ExAnte)));
```

Departures from CAPRI: CAPRI's 0.9 - .89 (as V_EstV_lo_widen); the domain condition and the binding bounds in the caller (estimate_nlp._widen).

<a id="e15"></a>
## V_EstV_up_PRCY_range (l. 317-318)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_up_PRCY_range`: V_EstV.UP of a processing yield not fixed: at least 1.1 x its lower bound.

```gams
v_estV.UP(Rest,S_ColsEst,S_RowsEst,ExAnte) $ ( v_estV.range(Rest,S_ColsEst,S_RowsEst,ExAnte) $ SAMEAS(S_ColsEst,"PRCY"))
   = MAX(v_estV.UP(Rest,S_ColsEst,S_RowsEst,ExAnte), 1.1*v_estV.LO(Rest,S_ColsEst,S_RowsEst,ExAnte));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).

<a id="e16"></a>
## V_EstV_lo_MPACT_LEVL_again (l. 328-329)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_lo_MPACT_LEVL_again`: V_EstV.LO of an activity's level, where nonzero, after the widening: at least 1e-5 x the member state's NUTS 2 regions with data (as l. 78-79).

```gams
v_estV.LO(Rest,MPACT,"LEVL",exAnte) $ (p_data(Rest,MPACT,"LEVL","nObs") and (v_estV.LO(Rest,MPACT,"LEVL",exAnte) ne 0) )
   = MAX(1.E-5*SUM(MAP_RR(Rest,SRNUTS2) $ p_data(SRNUTS2,MPACT,"LEVL","nObs"), 1),v_estV.LO(Rest,MPACT,"LEVL",exAnte));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).

<a id="e17"></a>
## V_EstV_lo_OIND_OCRO (l. 337-345)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_lo_OIND_OCRO`: V_EstV.LO of OIND's and OCRO's levels at their lower bound with a multiplier and without production, after 25 tries: zero.

```gams
v_estV.LO(Rest,"OIND","LEVL",exAnte)      $ ((ABS(v_estV.M(Rest,"OIND","LEVL",exAnte)) GT EPS)
                                     and (v_estV.LO(Rest,"OIND","LEVL",exAnte) EQ v_estV.L(Rest,"OIND","LEVL",exAnte))
                                     and (v_estV.L(Rest,"GROF","OIND",exAnte) eq 0))
    = 0;

v_estV.LO(Rest,"OCRO","LEVL",exAnte)      $ ((ABS(v_estV.M(Rest,"OCRO","LEVL",exAnte)) GT EPS)
                                     and (v_estV.LO(Rest,"OCRO","LEVL",exAnte) EQ v_estV.L(Rest,"OCRO","LEVL",exAnte))
                                     and (v_estV.L(Rest,"GROF","OCRO",exAnte) eq 0))
     = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).

<a id="e18"></a>
## V_EstV_up_MPACT_LEVL_again (l. 355-360)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_up_MPACT_LEVL_again`: V_EstV.UP of an activity's level not fixed and not an expert's bound: at least 1.1 x its lower bound.

```gams
           v_estV.UP(Rest,MPACT,"LEVL",exAnte) $ ( p_data(Rest,MPACT,"LEVL","nObs")
                                                 $ v_estV.range(Rest,MPACT,"LEVL",exAnte)
*                                                no general bound opening for expert bounds which may be tight on purpose
                                                 $ (not (v_estV.UP(Rest,MPACT,"LEVL",exAnte) eq p_result(rEst,MPAct,"LEVL",exAnte,"expertup")))
                                                 )
              = MAX(v_estV.LO(Rest,MPACT,"LEVL",exAnte)*1.1,v_estV.UP(Rest,MPACT,"LEVL",exAnte));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).

<a id="e19"></a>
## V_EstV_fx_INHA_LEVL_again (l. 362)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_fx_INHA_LEVL_again`: V_EstV.FX of the population after the widening: the exogenous series.

```gams
v_estV.FX(MS,"INHA","LEVL",exante) = p_result(MS,"INHA","LEVL",exante,"p_data");
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).

<a id="e20"></a>
## V_EstV_lo_GROF_SUGB_again (l. 364-365)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_lo_GROF_SUGB_again`: V_EstV.LO of sugar beet's production under a quota (from 2006) after the widening: at most the quota.

```gams
v_estV.lo(MS,"GROF","SUGB",Exante) $ ( p_data(MS,"QUTS","SUGB","BASM") and calyea(ExAnte) GE 2006)
                               =  MIN(p_result(MS,"QUTS","SUGB",Exante,"p_data"),  v_estV.lo(MS,"GROF","SUGB",Exante)) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).

<a id="e21"></a>
## V_EstV_fx_tiny_again (l. 382-387)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_fx_tiny_again`: V_EstV.FX of a position with a near-zero support and COCO value (not milk) after the widening: zero.

```gams
           v_estV.FX(REST,s_colsEst,s_rowsEst,exAnte) $ (    P_Result(Rest,s_colsEst,s_rowsEst,Exante,"SUPPORT")
                                                         and P_Result(Rest,s_colsEst,s_rowsEst,Exante,"coco")
*                                                        do not interfere with comiBounds (as COMI is only completed in coco2 and therefore preliminary)
                                                         and (not (SAMEAS(s_rowsEst,"COMI") ))
                                                         and (ABS(P_Result(Rest,s_colsEst,s_rowsEst,Exante,"SUPPORT")) lt 1e-12)
                                                         and (ABS(P_Result(Rest,s_colsEst,s_rowsEst,Exante,"coco")) lt 1e-12))  = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).

<a id="e22"></a>
## V_EstV_UAAR_again (l. 393-398)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_UAAR_again`: V_EstV.LO and .UP of UAAR after the widening (without an expert's upper bound): at most the base, falling by at most 0.2% a year. Returns (lo, up).

```gams
v_estV.UP(REST,"UAAR","LEVL",exAnte) $ ( (NOT P_Result(Rest,"UAAR","LEVL",ExAnte,"coco"))
                                       $ (not p_result(Rest,"UAAR","LEVL",ExAnte,"expertup")))
                                     = P_DATA(REST,"UAAR","LEVL","BASM");
v_estV.lO(REST,"UAAR","LEVL",exAnte) $ ( (NOT P_Result(Rest,"UAAR","LEVL",ExAnte,"coco"))
                                       $ (not p_result(Rest,"UAAR","LEVL",ExAnte,"expertup")))
                                     = P_DATA(REST,"UAAR","LEVL","BASM") * (0.998**(OrdT(exAnte)-OrdT("BAS")));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).

<a id="e23"></a>
## V_EstV_fx_land_again (l. 403-405)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_fx_land_again`: V_EstV.FX of ARTO, INLW and KITC after the widening: their base.

```gams
v_estV.FX(REST,"ARTO","LEVL",exAnte) = P_DATA(REST,"ARTO","LEVL","BASM");
v_estV.FX(REST,"INLW","LEVL",exAnte) = P_DATA(REST,"INLW","LEVL","BASM");
v_estV.FX(REST,"KITC","LEVL",exAnte) = P_DATA(REST,"KITC","LEVL","BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).

<a id="e24"></a>
## V_EstV_lo_ARTIF_again (l. 408)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_lo_ARTIF_again`: V_EstV.LO of artificial land after the widening: its base.

```gams
v_estV.LO(REST,"ARTIF","LEVL",exAnte) = P_DATA(REST,"ARTIF","LEVL","BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).

<a id="e25"></a>
## V_EstV_reqfcnlim_again (l. 414-417)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_reqfcnlim_again`: V_EstV.LO or .UP of a requirement within the requirement functions' limits after the widening (as fix_est.gms l. 675-678). Returns the new bound, or None for another bound.

```gams
v_estV.LO(Rest,MAACT,s_RowsEst,exAnte) $ (p_reqfcnlim(MAACT,s_RowsEst,"lo") $ p_data(Rest,MAACT,"LEVL","nObs"))
               = MAX(v_estV.LO(Rest,MAACT,s_RowsEst,exAnte),p_reqfcnlim(MAACT,s_RowsEst,"lo"));
v_estV.UP(Rest,MAACT,s_RowsEst,exAnte) $ (p_reqfcnlim(MAACT,s_RowsEst,"up")  $ p_data(Rest,MAACT,"LEVL","nObs"))
               = MIN(v_estV.UP(Rest,MAACT,s_RowsEst,exAnte),p_reqfcnlim(MAACT,s_RowsEst,"up"));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).

<a id="e26"></a>
## V_EstV_fx_DAYS_again (l. 418)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimate_ms.py`, `V_EstV_fx_DAYS_again`: V_EstV.FX of the days of the animal activities with 365 days after the widening.

```gams
v_estV.FX(Rest,MAACT,"DAYS",exAnte) $ AACTwith365days(MAACT) = 365;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._widen, _oind_ocro, _again).
