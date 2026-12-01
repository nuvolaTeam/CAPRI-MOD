# captrd/define_stats_and_supports.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/define_stats_and_supports.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 37 quoted blocks, 0 of them equations; 13 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [47-49](#e1) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Step1` | ported |
| [118-123](#e2) | `p_data` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_data_wVarErr` | departure |
| [129-132](#e3) | `p_data` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_data_wVarErr` | departure |
| [177-179](#e4) | `p_data` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_data_wR2` | ported |
| [195-199](#e5) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_NTRD_Support` | ported |
| [203-212](#e6) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Support` | departure |
| [217-221](#e7) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Support_MCACT_yield` | departure |
| [226-238](#e8) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Support_yield` | ported |
| [242-246](#e9) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Support_NoYieldDrop` | ported |
| [254-266](#e10) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Support_SLGW` | ported |
| [272-281](#e11) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Support_UAAR` | ported |
| [285-286](#e12) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Support_GRSACT` | departure |
| [290-291](#e13) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Support_reqfcnlim_lo` | ported |
| [290-291](#e14) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Support_reqfcnlim_new` | departure |
| [292-293](#e15) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Support_reqfcnlim_new` | departure |
| [292-293](#e16) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Support_reqfcnlim_up` | ported |
| [298-299](#e17) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Support_feed` | departure |
| [314-315](#e18) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Support_feed` | departure |
| [318-319](#e19) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Support_ReqsT` | ported |
| [327-329](#e20) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_wVarErr` | departure |
| [355-356](#e21) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_UVAG_Support` | departure |
| [406-419](#e22) | `p_cocoSupport` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_cocoSupport_Absolute` | departure |
| [437-439](#e23) | `p_cocoSupport` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_cocoSupport_TrustLevl` | ported |
| [444-447](#e24) | `p_cocoSupport` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_cocoSupport_TrustLevl_derived` | ported |
| [449-451](#e25) | `p_cocoSupport` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_cocoSupport_TrustLevl_levl_yield` | ported |
| [453-456](#e26) | `p_cocoSupport` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_cocoSupport_TrustLevl_levl_yield` | ported |
| [490-492](#e27) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Expert_rmAggSup` | ported |
| [494-507](#e28) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Expert` | ported |
| [511-514](#e29) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.P_Result_HCOM_COMI_expert` | ported |
| [517-519](#e30) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_ExpertSupprt_HCOM_COMI_TrustLevl` | ported |
| [530-537](#e31) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_coco` | ported |
| [604-606](#e32) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_Support_Expert` | ported |
| [618-622](#e33) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_MCACT_LEVL_Support` | departure |
| [631-633](#e34) | `P_Result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.P_Result_SUGB_trade` | ported |
| [637-645](#e35) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_TrustLevl` | ported |
| [647-650](#e36) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_wVarErr_TrustLevl` | ported |
| [655-663](#e37) | `p_result` | `capri_mod.pipeline.captrd.equations.define_stats_and_supports.p_result_wVarErr_DOMPOS` | ported |

<a id="e1"></a>
## p_result (l. 47-49)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Step1`: p_result(., YearsEst, "Step1"): the trend line's value a + b t^c at the years YearsEst, where nObs > 0.

```gams
p_result(Rest,S_ColsEst,S_RowsEst,YearsEst,"Step1") $ p_data(Rest,S_ColsEst,S_RowsEst,"nObs")
   = p_aTrend(Rest,S_ColsEst,S_RowsEst)
     + p_bTrend(Rest,S_ColsEst,S_RowsEst) * p_trend(YearsEst)**p_cTrend(Rest,S_ColsEst,S_RowsEst);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step1, supports, final_supports, expert_support, dairy_supports, coco_supports).

<a id="e2"></a>
## p_data (l. 118-123)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_data_wVarErr`: p_data(., "wVarErr"): the error variance, the weighted squared residuals over the observations over nW - 1 where nObs > 2; 0.25 x wAve^2 where nObs is 1 or 2.

```gams
p_data(Rest,S_ColsEst,S_RowsEst,"wVarErr") $ (p_data(Rest,S_ColsEst,S_RowsEst,"nObs") GT 2)
   = SUM(exPostT $ p_data(Rest,S_ColsEst,S_RowsEst,exPostT),
     SQR(p_data(Rest,S_ColsEst,S_RowsEst,exPostT)
     - p_aTrend(Rest,S_ColsEst,S_RowsEst)
     - p_bTrend(Rest,S_ColsEst,S_RowsEst) * p_trend(exPostT)**p_cTrend(Rest,S_ColsEst,S_RowsEst))
      * p_Trend(exPostT) ) / (p_data(Rest,S_ColsEst,S_RowsEst,"nW")-1);
```

Departures from CAPRI: FIX-12 by default (above); otherwise none in the arithmetic; the domain condition and the loops over the sets in the caller (step1, supports, final_supports, expert_support, dairy_supports, coco_supports).

<a id="e3"></a>
## p_data (l. 129-132)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_data_wVarErr`: p_data(., "wVarErr"): the error variance, the weighted squared residuals over the observations over nW - 1 where nObs > 2; 0.25 x wAve^2 where nObs is 1 or 2.

```gams
p_data(Rest,S_ColsEst,S_RowsEst,"wVarErr")
   $ ((p_data(Rest,S_ColsEst,S_RowsEst,"nObs") eq 1)
      or (p_data(Rest,S_ColsEst,S_RowsEst,"nObs") eq 2))
   = SQR(p_data(Rest,S_ColsEst,S_RowsEst,"wAve")) * 0.25;
```

Departures from CAPRI: FIX-12 by default (above); otherwise none in the arithmetic; the domain condition and the loops over the sets in the caller (step1, supports, final_supports, expert_support, dairy_supports, coco_supports).

<a id="e4"></a>
## p_data (l. 177-179)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_data_wR2`: p_data(., "wR2"): max(0, 1 - (wVarErr / wVar) $ wVar), where nObs > 0 (GAMS binds the $ to the ratio: where wVar = 0, constant series, wR2 is 1).

```gams
p_data(Rest,S_ColsEst,S_RowsEst,"wR2") $ p_data(Rest,S_ColsEst,S_RowsEst,"nObs")
   = MAX(0.,1. - (p_data(Rest,S_ColsEst,S_RowsEst,"wVarErr")/
     p_data(Rest,S_ColsEst,S_RowsEst,"wVar")) $ p_data(Rest,S_ColsEst,S_RowsEst,"wVar"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (step1, supports, final_supports, expert_support, dairy_supports, coco_supports).

<a id="e5"></a>
## p_result (l. 195-199)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_NTRD_Support`: p_result(Rest, "NTRD", S_RowsEst, ExAnte, "Support") of a series with observations: the base (BAST, else BASM) and Step1 weighted by wR2 (no floor: net trade may be negative).

```gams
p_result(Rest,"NTRD",S_RowsEst,ExAnte,"Support") $ P_Data(Rest,"NTRD",S_RowsEst,"nObs")
 = (  p_data(Rest,"NTRD",S_RowsEst,"BAST")
    + p_data(Rest,"NTRD",S_RowsEst,"BASM") $ (NOT p_data(Rest,"NTRD",S_RowsEst,"BAST")))
                                                  * (1.-p_data(Rest,"NTRD",S_RowsEst,"wR2"))
 + p_result(Rest,"NTRD",S_RowsEst,Exante,"STEP1") * p_data(Rest,"NTRD",S_RowsEst,"wR2");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (supports.supports).

<a id="e6"></a>
## p_result (l. 203-212)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Support`: p_result(Rest, S_ColsEst, S_RowsEst, ExAnte, "Support") of the other series with observations: the base and Step1 weighted by wR2, at least 0.1% of the base (the whole base for CSSP with a negative BASM).

```gams
p_result(Rest,S_ColsEst,S_RowsEst,ExAnte,"Support")
  $ (P_Data(Rest,S_ColsEst,S_RowsEst,"nObs") $ (NOT SAMEAS(S_ColsEst,"NTRD")))
  = MAX(( P_Data(Rest,S_ColsEst,S_RowsEst,"BAST")
         +P_Data(Rest,S_ColsEst,S_RowsEst,"BASM") $ (NOT p_data(Rest,S_ColsEst,S_RowsEst,"BAST")))
        *(0.001+0.999 $ (SAMEAS(S_ColsEst,"CSSP") and (P_Data(Rest,S_ColsEst,S_RowsEst,"BASM") LT 0))),

        ( P_Data(Rest,S_ColsEst,S_RowsEst,"BAST")
         +P_Data(Rest,S_ColsEst,S_RowsEst,"BASM") $ (NOT p_data(Rest,S_ColsEst,S_RowsEst,"BAST")))
                                                          * (1.-P_Data(Rest,S_ColsEst,S_RowsEst,"wR2"))
      + p_result(Rest,S_ColsEst,S_RowsEst,Exante,"STEP1") *P_Data(Rest,S_ColsEst,S_RowsEst,"wR2"));
```

Departures from CAPRI: the port writes 1.0 for CAPRI's 0.001 + 0.999; the domain condition and the loops in the caller (supports.supports).

<a id="e7"></a>
## p_result (l. 217-221)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Support_MCACT_yield`: p_result(Rest, MCACT, O, ExAnte, "Support") of the crops' yields: the best three yields BSY and Step1 weighted by the square root of wR2, at least 0.1% of the base.

```gams
p_result(Rest,MCACT,O,ExAnte,"Support") $ (PACT_TO_Y(MCACT,O) $ p_data(Rest,MCACT,O,"nObs"))
   = MAX((P_Data(Rest,MCACT,O,"BAST")
         +P_Data(Rest,MCACT,O,"BASM") $ (NOT P_Data(Rest,MCACT,O,"BAST")))*0.001,
       P_Data(Rest,MCACT,O,"BSY")            * (1.-SQRT(p_data(Rest,MCACT,O,"wR2")))
     + p_result(Rest,MCACT,O,Exante,"STEP1") *     SQRT(p_data(Rest,MCACT,O,"wR2"))   );
```

Departures from CAPRI: the port takes the root of wR2 clipped at zero (wR2 is not negative: MAX(0., ...), l. 177); the domain condition and the loops in the caller (supports.supports).

<a id="e8"></a>
## p_result (l. 226-238)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Support_yield`: p_result(Rest, ., ., ExAnte, "Support") of the yields (PACT_TO_Y): within 2.5% a year of the base, dt the years since BAST (else BAS).

```gams
p_result(Rest,S_ColsEst,S_RowsEst,ExAnte,"Support")
   $ (PACT_TO_Y(S_ColsEst,S_RowsEst) $ p_data(Rest,S_ColsEst,S_RowsEst,"nObs"))
   = MAX(MIN(p_result(Rest,S_ColsEst,S_RowsEst,ExAnte,"Support"),
     (P_Data(Rest,S_ColsEst,S_RowsEst,"BAST")
     +P_Data(Rest,S_ColsEst,S_RowsEst,"BASM") $ (NOT P_Data(Rest,S_ColsEst,S_RowsEst,"BAST")))
     *1.025
     **(OrdT(Exante)-OrdT("BAST") $ (    P_DATA(Rest,S_ColsEst,S_RowsEst,"BAST"))
                    -OrdT("BAS")  $ (NOT P_DATA(Rest,S_ColsEst,S_RowsEst,"BAST")))),
     (P_Data(Rest,S_ColsEst,S_RowsEst,"BAST")
     +P_Data(Rest,S_ColsEst,S_RowsEst,"BASM") $ (NOT P_Data(Rest,S_ColsEst,S_RowsEst,"BAST")))
     *0.975
     **(OrdT(Exante)-OrdT("BAST") $ (    P_DATA(Rest,S_ColsEst,S_RowsEst,"BAST"))
                    -OrdT("BAS")  $ (NOT P_DATA(Rest,S_ColsEst,S_RowsEst,"BAST"))));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (supports.supports).

<a id="e9"></a>
## p_result (l. 242-246)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Support_NoYieldDrop`: p_result(Rest, NoYieldDrop, ., ExAnte, "Support") of their yields: not below the base.

```gams
p_result(Rest,NoYieldDrop,S_RowsEst,ExAnte,"Support")
   $ (PACT_TO_Y(NoYieldDrop,S_RowsEst) $ p_data(Rest,NoYieldDrop,S_RowsEst,"nObs"))
   = MAX(p_result(Rest,NoYieldDrop,S_RowsEst,ExAnte,"Support"),
         (P_Data(Rest,NoYieldDrop,S_RowsEst,"BAST")
         +P_Data(Rest,NoYieldDrop,S_RowsEst,"BASM") $ (NOT P_Data(Rest,NoYieldDrop,S_RowsEst,"BAST"))));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (supports.supports).

<a id="e10"></a>
## p_result (l. 254-266)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Support_SLGW`: p_result(Rest, BreedAct, "SLGW", ExAnte, "Support"): within 0.2% a year of BASM (p_useBAST is 0), d0 the years since BAS.

```gams
p_result(Rest,BreedAct,"SLGW",ExAnte,"Support")
   $ p_data(Rest,BreedAct,"SLGW","nObs")
   = MAX(MIN(p_result(Rest,BreedAct,"SLGW",ExAnte,"Support"),
     (P_Data(Rest,BreedAct,"SLGW","BAST")*p_useBAST
     +P_Data(Rest,BreedAct,"SLGW","BASM") $ (NOT P_Data(Rest,BreedAct,"SLGW","BAST")*p_useBAST))
     *1.002
     **(OrdT(Exante)-OrdT("BAST") $ (    P_DATA(Rest,BreedAct,"SLGW","BAST")*p_useBAST)
                    -OrdT("BAS")  $ (NOT P_DATA(Rest,BreedAct,"SLGW","BAST")*p_useBAST))),
     (P_Data(Rest,BreedAct,"SLGW","BAST")*p_useBAST
     +P_Data(Rest,BreedAct,"SLGW","BASM") $ (NOT P_Data(Rest,BreedAct,"SLGW","BAST")*p_useBAST))
     *0.998
     **(OrdT(Exante)-OrdT("BAST") $ (    P_DATA(Rest,BreedAct,"SLGW","BAST")*p_useBAST)
                    -OrdT("BAS")  $ (NOT P_DATA(Rest,BreedAct,"SLGW","BAST")*p_useBAST)));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (supports.supports).

<a id="e11"></a>
## p_result (l. 272-281)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Support_UAAR`: p_result(Rest, "UAAR", "LEVL", ExAnte, "Support"): at most the base, at least the base x 0.998^n, n = OrdT(Exante) - OrdT("BAST").

```gams
p_result(Rest,"UAAR","LEVL",ExAnte,"Support")
   $ (  (  p_data(Rest,"UAAR","LEVL","BAST")
         + p_data(Rest,"UAAR","LEVL","BASM") $ (NOT p_data(Rest,"UAAR","LEVL","BAST") ))
      $ p_result(Rest,"UAAR","LEVL",ExAnte,"Support"))
   = MAX(MIN(  p_data(Rest,"UAAR","LEVL","BAST")
             + p_data(Rest,"UAAR","LEVL","BASM") $ (NOT p_data(Rest,"UAAR","LEVL","BAST") ),
               p_result(Rest,"UAAR","LEVL",ExAnte,"Support")),
         (   p_data(Rest,"UAAR","LEVL","BAST")
           + p_data(Rest,"UAAR","LEVL","BASM") $ (NOT p_data(Rest,"UAAR","LEVL","BAST") ))
         * (0.998**(OrdT(Exante)-OrdT("BAST")-OrdT("BAS") $ (NOT OrdT("BAST"))) ));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (supports.supports).

<a id="e12"></a>
## p_result (l. 285-286)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Support_GRSACT`: p_result(Rest, GRSACT, "LEVL", ExAnte, "Support"): grassland at least 90% of BASM (no nObs condition).

```gams
p_result(Rest,GRSACT,"LEVL",ExAnte,"Support") = MAX(p_data(Rest,GRSACT,"LEVL","BASM")*0.9,
                                                    p_result(Rest,GRSACT,"LEVL",ExAnte,"Support") );
```

Departures from CAPRI: a series without a support counts as 0 (the port's NaN); the loops in the caller (supports.supports).

<a id="e13"></a>
## p_result (l. 290-291)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Support_reqfcnlim_lo`: p_result(Rest, ., DAYS / DAILY, ExAnte, "Support") where the activity's level has observations: at least 99% of the requirement function's lower limit.

```gams
p_result(Rest,s_ColsEst,s_RowsEst,ExAnte,"Support") $ (p_reqfcnlim(s_ColsEst,s_RowsEst,"lo") $ p_data(Rest,s_ColsEst,"LEVL","nObs"))
  = MAX(p_result(Rest,s_ColsEst,s_RowsEst,ExAnte,"Support"),0.99*p_reqfcnlim(s_ColsEst,s_RowsEst,"lo"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (supports.supports).

<a id="e14"></a>
## p_result (l. 290-291)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Support_reqfcnlim_new`: p_result(Rest, ., DAYS / DAILY, ExAnte, "Support") of a series without observations of its own, where the activity's level has them: 99% of the lower limit, at most 101% of the upper one (up None: none).

```gams
p_result(Rest,s_ColsEst,s_RowsEst,ExAnte,"Support") $ (p_reqfcnlim(s_ColsEst,s_RowsEst,"lo") $ p_data(Rest,s_ColsEst,"LEVL","nObs"))
  = MAX(p_result(Rest,s_ColsEst,s_RowsEst,ExAnte,"Support"),0.99*p_reqfcnlim(s_ColsEst,s_RowsEst,"lo"));
```

Departures from CAPRI: the port gives the series its support directly (CAPRI's max with a zero support, then the upper limit); the domain condition in the caller (supports.supports).

<a id="e15"></a>
## p_result (l. 292-293)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Support_reqfcnlim_new`: p_result(Rest, ., DAYS / DAILY, ExAnte, "Support") of a series without observations of its own, where the activity's level has them: 99% of the lower limit, at most 101% of the upper one (up None: none).

```gams
p_result(Rest,s_ColsEst,s_RowsEst,ExAnte,"Support") $ (p_reqfcnlim(s_ColsEst,s_RowsEst,"up") $ p_data(Rest,s_ColsEst,"LEVL","nObs"))
  = MIN(p_result(Rest,s_ColsEst,s_RowsEst,ExAnte,"Support"),1.01*p_reqfcnlim(s_ColsEst,s_RowsEst,"up"));
```

Departures from CAPRI: the port gives the series its support directly (CAPRI's max with a zero support, then the upper limit); the domain condition in the caller (supports.supports).

<a id="e16"></a>
## p_result (l. 292-293)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Support_reqfcnlim_up`: p_result(Rest, ., DAYS / DAILY, ExAnte, "Support"): at most 101% of the upper limit.

```gams
p_result(Rest,s_ColsEst,s_RowsEst,ExAnte,"Support") $ (p_reqfcnlim(s_ColsEst,s_RowsEst,"up") $ p_data(Rest,s_ColsEst,"LEVL","nObs"))
  = MIN(p_result(Rest,s_ColsEst,s_RowsEst,ExAnte,"Support"),1.01*p_reqfcnlim(s_ColsEst,s_RowsEst,"up"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (supports.supports).

<a id="e17"></a>
## p_result (l. 298-299)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Support_feed`: p_result(Rest, MPACT, Feed, ExAnte, "Support") of the feed input coefficients, and of GROF of the feed aggregates without variance: BASM.

```gams
p_result(Rest,MPACT,Feed,ExAnte,"Support") $ p_data(Rest,MPACT,Feed,"nObs")
   = p_data(Rest,MPACT,Feed,"BASM");
```

Departures from CAPRI: the member states' 0.1 x BASM where the region has none (l. 301-302) is not ported: the regional rows need the member states' values; the domain condition in the caller (supports.supports).

<a id="e18"></a>
## p_result (l. 314-315)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Support_feed`: p_result(Rest, MPACT, Feed, ExAnte, "Support") of the feed input coefficients, and of GROF of the feed aggregates without variance: BASM.

```gams
p_result(Rest,"GROF",Feed,ExAnte,"Support") $ (p_data(Rest,"GROF",Feed,"nObs") $ (NOT p_data(Rest,"GROF",Feed,"wVar")))
   = p_data(Rest,"GROF",Feed,"BASM");
```

Departures from CAPRI: the member states' 0.1 x BASM where the region has none (l. 301-302) is not ported: the regional rows need the member states' values; the domain condition in the caller (supports.supports).

<a id="e19"></a>
## p_result (l. 318-319)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Support_ReqsT`: p_result(Rest, MPACT, ReqsT, ExAnte, "Support") of the requirement scalers with a function: 1.

```gams
p_result(Rest,MPACT,ReqsT,ExAnte,"Support")
   $ (p_data(Rest,MPACT,ReqsT,"Const")  + p_data(Rest,MPACT,ReqsT,"Slope"))  = 1.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (supports.supports).

<a id="e20"></a>
## p_result (l. 327-329)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_wVarErr`: p_result(Rest, S_ColsEst, S_RowsEst, exAnte, "wVarErr") of the series with observations: the error variance, at least 5% of |wAve| but for the requirements and feed.

```gams
p_result(Rest,S_ColsEst,S_RowsEst,exAnte,"wVarErr") $ p_data(Rest,S_ColsEst,S_RowsEst,"nObs")
   = MAX(ABS(p_data(Rest,S_ColsEst,S_RowsEst,"wAve"))*0.05 $ ( (NOT SUM(SAMEAS(S_RowsEst,ReqST),1)) and (NOT SUM(SAMEAS(S_RowsEst,Feed),1))),
          p_data(Rest,S_ColsEst,S_RowsEst,"wVarErr"));
```

Departures from CAPRI: with floor_squared (setting captrd.variance_floor_squared, CAPRI-ERROR-FIX) the floor is (0.05 |wAve|)^2, a variance, where CAPRI takes 0.05 |wAve|, a level; the domain condition in the caller (supports.supports).

<a id="e21"></a>
## p_result (l. 355-356)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_UVAG_Support`: p_result(MS, "UVAG", S_RowsEst, exAnte, "Support") with DG AGRI's scaled price: DGAgri1.

```gams
p_result(MS,"UVAG",S_RowsEst,exAnte,"Support") $ p_result(MS,"UVAG",S_RowsEst,exAnte,"DGAgri1")
  = p_result(MS,"UVAG",S_RowsEst,exAnte,"DGAgri1");
```

Departures from CAPRI: its wVarErr (l. 358-365) is the estimation's, not ported; the domain condition in the caller (supports.uvag_from_dgagri1).

<a id="e22"></a>
## p_cocoSupport (l. 406-419)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_cocoSupport_Absolute`: p_cocoSupport(Rest, ., ., ExAnteD, "Absolute"): the nowcast year's data, where the column takes COCO's data (or the row is raw milk), the row does, and the series has observations or is a biofuel position.

```gams
   p_cocoSupport(Rest,S_ColsEst,S_RowsEst,ExAnteD,"Absolute")
*        no reason to exclude p_data for colsNoCoco if data are really coming from capreg, not coco,
     $[( ((not colsNoCoco(S_ColsEst)) or ( (ordT(exanteD) LE ordT("Lst_Expost"))
*                                        ... and do not deviate extremely from BAS:
                                        $ p_dataPositionIsOk("closeToBas",Rest,S_ColsEst,S_RowsEst,ExAnteD) )
*        also no reason to exclude COMI/SGMI because they are not steered by poslo_+posup_
         or MLKO(S_RowsEst))
*        ... but no exceptions for set.REQST (handled by regression on yields):
       $ (not rowsNoCoco(S_RowsEst))
*        do not introduce expert supports from coco without Nobs (say because BAS was empty)
        $ (   p_data(Rest,S_ColsEst,S_RowsEst,"nObs")
           or bioColsCoco(s_colsest) or bioRowsCoco(s_rowsest))
        ) $ p_result(Rest,S_ColsEst,S_RowsEst,exAnteD,"P_Data")]
     = p_result(Rest,S_ColsEst,S_RowsEst,exAnteD,"P_Data") ;
```

Departures from CAPRI: the flag closeToBas (l. 395-403) assigns itself and is never set; the port drops it; the domain condition in the caller (coco_supports.coco_supports).

<a id="e23"></a>
## p_cocoSupport (l. 437-439)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_cocoSupport_TrustLevl`: p_cocoSupport(Rest, ., ., exAnteD, "TrustLevl") of a nowcast.

```gams
p_cocoSupport(Rest,S_ColsEst,S_RowsEst,exAnteD,"TrustLevl")
    $ p_cocoSupport(Rest,S_ColsEst,S_RowsEst,ExAnteD,"Absolute")
   = 7 ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco_supports.coco_supports).

<a id="e24"></a>
## p_cocoSupport (l. 444-447)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_cocoSupport_TrustLevl_derived`: p_cocoSupport(Rest, ., ., exAnteD, "TrustLevl") of the positions only derived from COCO's data (EAAG, TOOU).

```gams
p_cocoSupport(Rest,S_ColsEst,S_RowsEst,exAnteD,"TrustLevl")
  $(  p_cocoSupport(Rest,S_ColsEst,S_RowsEst,ExAnteD,"Absolute")
    $ (onlyDerivedCocoCols(S_ColsEst) or onlyDerivedCocoRows(S_RowsEst)) )
   = .5 ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco_supports.coco_supports).

<a id="e25"></a>
## p_cocoSupport (l. 449-451)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_cocoSupport_TrustLevl_levl_yield`: p_cocoSupport(Rest, ., "LEVL" / yields, exAnteD, "TrustLevl"): the activity levels and the yields.

```gams
p_cocoSupport(Rest,S_ColsEst,"LEVL",exAnteD,"TrustLevl")
  $( p_cocoSupport(Rest,S_ColsEst,"LEVL",ExAnteD,"Absolute"))
   = 10 ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco_supports.coco_supports).

<a id="e26"></a>
## p_cocoSupport (l. 453-456)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_cocoSupport_TrustLevl_levl_yield`: p_cocoSupport(Rest, ., "LEVL" / yields, exAnteD, "TrustLevl"): the activity levels and the yields.

```gams
p_cocoSupport(Rest,S_ColsEst,S_RowsEst,exAnteD,"TrustLevl")
   $(  p_cocoSupport(Rest,S_ColsEst,S_RowsEst,ExAnteD,"Absolute")
    $ (PACT_TO_Y(S_ColsEst,S_RowsEst)) )
   = 10 ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco_supports.coco_supports).

<a id="e27"></a>
## p_result (l. 490-492)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Expert_rmAggSup`: p_result(rmAggSup, S_ColsEst, S_RowsEst, exAnte, "Expert"): the Absolute.

```gams
p_result(rmAggSup,S_ColsEst,S_RowsEst,exAnte,"Expert")
  $ p_ExpertSupprt(rmAggSup,S_ColsEst,S_RowsEst,exAnte,"Absolute")
    = p_ExpertSupprt(rmAggSup,S_ColsEst,S_RowsEst,exAnte,"Absolute") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_support.expert).

<a id="e28"></a>
## p_result (l. 494-507)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Expert`: p_result(Rest, S_ColsEst, S_RowsEst, exAnte, "Expert"): the Absolute, else (1 + PercentChange / 100) x BASM.

```gams
   p_result(Rest,S_ColsEst,S_RowsEst,exAnte,"Expert")
     $ (p_ExpertSupprt(Rest,S_ColsEst,S_RowsEst,exAnte,"Absolute")
     or p_ExpertSupprt(Rest,S_ColsEst,S_RowsEst,exAnte,"PercentChange"))
     =
*       -- absolute number is given

          p_ExpertSupprt(Rest,S_ColsEst,S_RowsEst,exAnte,"Absolute")
          $ p_ExpertSupprt(Rest,S_ColsEst,S_RowsEst,exAnte,"Absolute")

*       -- percentage change against base year is given

       + (1+p_ExpertSupprt(Rest,S_ColsEst,S_RowsEst,exAnte,"PercentChange")/100)
          * p_data(Rest,S_ColsEst,S_RowsEst,"BASM")
          $ p_ExpertSupprt(Rest,S_ColsEst,S_RowsEst,exAnte,"PercentChange");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_support.expert).

<a id="e29"></a>
## P_Result (l. 511-514)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `P_Result_HCOM_COMI_expert`: P_Result(rEst, "HCOM", "COMI", exanteT, "expert"): the share of direct sales times GROF.COMI's expert support (its trend support where it has none).

```gams
P_Result(rEst,"HCOM","COMI",exanteT,"expert") $ P_Result(rEst,"share","COMI",exanteT,"support1")
   =  P_Result(rEst,"share","COMI",exanteT,"support1")
   *( P_Result(rEst,"GROF","COMI",exanteT,"expert")
    + P_Result(rEst,"GROF","COMI",exanteT,"support") $ (not P_Result(rEst,"GROF","COMI",exanteT,"expert")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.hcom_expert).

<a id="e30"></a>
## p_ExpertSupprt (l. 517-519)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_ExpertSupprt_HCOM_COMI_TrustLevl`: p_ExpertSupprt(Rest, "HCOM", "COMI", exAnteT, "TrustLevl"): 5 where the share is above 0.0001, else 1 (every region and ex-ante year: GAMS assigns it without a condition).

```gams
p_ExpertSupprt(Rest,"HCOM","COMI",exAnteT,"TrustLevl")
 = 5  $ (P_Result(rEst,"share","COMI",exanteT,"support1") gt .0001)
 + 1  $ (P_Result(rEst,"share","COMI",exanteT,"support1") le .0001);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (dairy_supports.hcom_expert).

<a id="e31"></a>
## p_result (l. 530-537)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_coco`: p_result(rest, ., ., ExAnteD, "coco"): the nowcast, where the column takes COCO's data or the year is ex post (or the row is raw milk), and the row does.

```gams
   p_result(rest,S_ColsEst,S_RowsEst,ExAnteD,"coco")
*        no reason to exclude p_data for colsNoCoco if data are really coming from capreg, not coco:
     $(  ((not colsNoCoco(S_ColsEst)) or (ordT(exanteD) LE ordT("Lst_Expost"))
         or MLKO(S_RowsEst))
*        ... but no exceptions for set.REQST (handled by regression on yields):
       $ (not rowsNoCoco(S_RowsEst))
       $ p_result(rest,S_ColsEst,S_RowsEst,exAnteD,"P_Data"))
     = p_cocoSupport(rest,S_ColsEst,S_RowsEst,ExAnteD,"Absolute") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (coco_supports.coco_supports).

<a id="e32"></a>
## p_result (l. 604-606)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_Support_Expert`: p_result(Rest, S_ColsEst, S_RowsEst, exAnte, "Support") with an Expert: the Expert.

```gams
p_result(Rest,S_ColsEst,S_RowsEst,exAnte,"Support")
  $ p_result(Rest,S_ColsEst,S_RowsEst,exAnte,"Expert")
  = p_result(Rest,S_ColsEst,S_RowsEst,exAnte,"Expert");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (final_supports.overwrite).

<a id="e33"></a>
## p_result (l. 618-622)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_MCACT_LEVL_Support`: p_result(Rest, MCACT, "LEVL", ExAnte, "Support") above 1E-12: the crop areas scaled to close 67% of their gap to UAAR.

```gams
p_result(Rest,MCACT,"LEVL",ExAnte,"Support") $ ( (p_result(Rest,MCACT,"LEVL",ExAnte,"Support") GT 1.E-12)
                                                $ p_result(Rest,"UAAR","LEVL",ExAnte,"Support"))
  =  p_result(Rest,MCACT,"LEVL",Exante,"Support")
  *  (0.67*p_result(Rest,"UAAR","LEVL",ExAnte,"Support")+0.33*SUM(MCACT1, p_result(Rest,MCACT1,"LEVL",ExAnte,"Support")))
  /  SUM(MCACT1, p_result(Rest,MCACT1,"LEVL",ExAnte,"Support"));
```

Departures from CAPRI: the port writes 1 - 0.67 for CAPRI's 0.33 and multiplies the area by the factor (CAPRI multiplies, then divides; the last digit may differ); the domain condition and the loops in the caller (final_supports.mcact_scale).

<a id="e34"></a>
## P_Result (l. 631-633)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `P_Result_SUGB_trade`: P_Result(MS, tradeEst, "SUGB", ExAnte, "support" / "expert"): the sugar beet trade at BAST, else BASM.

```gams
P_Result(MS,tradeEst,"SUGB",ExAnte,respos) $ (SAMEAS(respos,"support") or SAMEAS(respos,"expert"))
    =   P_Result(MS,tradeEst,"SUGB",ExAnte,"BAST") + P_Result(MS,tradeEst,"SUGB",ExAnte,"BASM")
                                                 $ (NOT P_Result(MS,tradeEst,"SUGB",ExAnte,"BAST"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_support.sugb_trade).

<a id="e35"></a>
## p_result (l. 637-645)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_TrustLevl`: p_result(Rest, S_ColsEst, S_RowsEst, exAnte, "TrustLevl") with an Expert: COCO's trust level, else the expert support's, else 10.

```gams
p_result(Rest,S_ColsEst,S_RowsEst,exAnte,"TrustLevl")
$ p_result(Rest,S_ColsEst,S_RowsEst,exAnte,"Expert")
  = p_cocoSupport(Rest,S_ColsEst,S_RowsEst,ExAnte,"TrustLevl")
  + p_ExpertSupprt(Rest,S_ColsEst,S_RowsEst,exAnte,"TrustLevl")
  $ (NOT p_cocoSupport(Rest,S_ColsEst,S_RowsEst,ExAnte,"TrustLevl") )
  + 10
  $ (NOT (  p_cocoSupport(Rest,S_ColsEst,S_RowsEst,ExAnte,"TrustLevl")
         or p_ExpertSupprt(Rest,S_ColsEst,S_RowsEst,exAnte,"TrustLevl")))
  ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (expert_support.trust).

<a id="e36"></a>
## p_result (l. 647-650)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_wVarErr_TrustLevl`: p_result(Rest, S_ColsEst, S_RowsEst, exAnte, "wVarErr") with a trust level: (max(0.1, |Expert|) x 0.05 / 3 x 10 / TrustLevl)^2.

```gams
p_result(Rest,S_ColsEst,S_RowsEst,exAnte,"wVarErr")
  $ p_result(Rest,S_ColsEst,S_RowsEst,ExAnte,"TrustLevl")
  = SQR(MAX(.1,abs(p_result(Rest,S_ColsEst,S_RowsEst,ExAnte,"Expert"))) * 0.05 / 3 *
              (10/p_result(Rest,S_ColsEst,S_RowsEst,exAnte,"TrustLevl")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (final_supports.wvarerr).

<a id="e37"></a>
## p_result (l. 655-663)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/define_stats_and_supports.py`, `p_result_wVarErr_DOMPOS`: p_result(MS, DOMPOS, ., exAnte, "wVarErr") of the domestic use components with a support but no external one, where DOMM has one: x 10, between those of trust levels 1 and 1E-4.

```gams
   p_result(MS,s_ColsEst,S_RowsEst,exAnte,"wVarErr") $ (   P_Result(MS,s_ColsEst,s_rowsEst,exAnte,"Support")
                                                        $  (NOT SUM(external $ P_Result(MS,s_ColsEst,s_rowsEst,ExAnte,external),1))
                                                        $  SUM(external $ P_Result(MS,"DOMM",s_rowsEst,ExAnte,external),1)
                                                        $  DOMPOS(s_ColsEst)    )
     = MIN(MAX(p_result(MS,s_ColsEst,S_RowsEst,exAnte,"wVarErr") * 10,
*              implied trustlevel should be small (lower than 1) ...
               SQR(p_result(MS,s_ColsEst,S_RowsEst,ExAnte,"support") * 0.05 / 3 * (10/1))),
*          ... but larger than 1.E-4
           SQR(p_result(MS,s_ColsEst,S_RowsEst,ExAnte,"support") * 0.05 / 3 * (10/1.E-4))) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (final_supports.domm_wvarerr).
