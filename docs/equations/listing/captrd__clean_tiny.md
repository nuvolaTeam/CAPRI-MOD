# captrd/clean_tiny.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/clean_tiny.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 26 quoted blocks, 0 of them equations; 3 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [22](#e1) | `p_tinyR` | `capri_mod.pipeline.captrd.equations.clean_tiny.p_tinyR` | ported |
| [26-43](#e2) | `p_result` | `capri_mod.pipeline.captrd.equations.clean_tiny.p_result_Tiny` | ported |
| [59](#e3) | `p_result` | `capri_mod.pipeline.captrd.equations.clean_tiny.p_result_Tiny` | ported |
| [62-83](#e4) | `V_EstV_keep` | `capri_mod.pipeline.captrd.equations.clean_tiny.V_EstV_keep` | ported |
| [85-89](#e5) | `P_Result` | `capri_mod.pipeline.captrd.equations.clean_tiny.P_Result_wVarErr_kept` | departure |
| [94-96](#e6) | `p_result` | `capri_mod.pipeline.captrd.equations.clean_tiny.p_result_Support_down` | ported |
| [100-103](#e7) | `P_Result` | `capri_mod.pipeline.captrd.equations.clean_tiny.P_Result_NTRD_Support` | ported |
| [108-110](#e8) | `p_result` | `capri_mod.pipeline.captrd.equations.clean_tiny.p_result_Support_up` | ported |
| [113-116](#e9) | `V_EstV_up_tiny` | `capri_mod.pipeline.captrd.equations.clean_tiny.V_EstV_up_tiny` | ported |
| [121-123](#e10) | `p_result` | `capri_mod.pipeline.captrd.equations.clean_tiny.p_result_Support_down` | ported |
| [127-128](#e11) | `p_result` | `capri_mod.pipeline.captrd.equations.clean_tiny.p_result_Support_down` | ported |
| [132-133](#e12) | `p_result` | `capri_mod.pipeline.captrd.equations.clean_tiny.p_result_Support_down` | ported |
| [137-140](#e13) | `p_result` | `capri_mod.pipeline.captrd.equations.clean_tiny.p_result_Support_down` | ported |
| [144-148](#e14) | `p_result` | `capri_mod.pipeline.captrd.equations.clean_tiny.p_result_Support_down` | ported |
| [152-154](#e15) | `p_result` | `capri_mod.pipeline.captrd.equations.clean_tiny.p_result_Support_down` | ported |
| [158-159](#e16) | `p_result` | `capri_mod.pipeline.captrd.equations.clean_tiny.p_result_Support_down` | ported |
| [164-166](#e17) | `p_result` | `capri_mod.pipeline.captrd.equations.clean_tiny.p_result_Support_up` | ported |
| [168-171](#e18) | `V_EstV_up_tiny` | `capri_mod.pipeline.captrd.equations.clean_tiny.V_EstV_up_tiny` | ported |
| [176-184](#e19) | `V_EstV_fx_flagged` | `capri_mod.pipeline.captrd.equations.clean_tiny.V_EstV_fx_flagged` | ported |
| [189-195](#e20) | `V_EstV_lo_pulled` | `capri_mod.pipeline.captrd.equations.clean_tiny.V_EstV_lo_pulled` | ported |
| [200-207](#e21) | `V_EstV_lo_MrkBaleE_GRPR` | `capri_mod.pipeline.captrd.equations.clean_tiny.V_EstV_lo_MrkBaleE_GRPR` | ported |
| [210-215](#e22) | `V_EstV_lo_GRPC` | `capri_mod.pipeline.captrd.equations.clean_tiny.V_EstV_lo_GRPC` | ported |
| [220-232](#e23) | `V_EstV_UVAG_GRPR` | `capri_mod.pipeline.captrd.equations.clean_tiny.V_EstV_UVAG_GRPR` | ported |
| [237-247](#e24) | `V_EstV_l_planned` | `capri_mod.pipeline.captrd.equations.clean_tiny.V_EstV_l_planned` | departure |
| [253-257](#e25) | `P_Result` | `capri_mod.pipeline.captrd.equations.clean_tiny.P_Result_wVarErr_flagged` | departure |
| [260-263](#e26) | `P_Result` | `capri_mod.pipeline.captrd.equations.clean_tiny.P_Result_wVarErr_NTRD` | ported |

<a id="e1"></a>
## p_tinyR (l. 22)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `p_tinyR`: p_tinyR: p_tiny x the square root of the member state's NUTS 2 regions.

```gams
p_tinyR = p_tiny*SQRT(SUM(MAP_RR(Rest,NT2),1));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e2"></a>
## p_result (l. 26-43)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `p_result_Tiny`: p_result(., "SupportTiny" / "wVarErrTiny" / "Step3Tiny" / "loTiny" / "upTiny"): Solve2's support, variance, level (of the positions with observations, DOMM.DDGS not, or a support) and finite bounds kept for the restore; the support set to Step3Tiny (l. 59).

```gams
     p_result(Rest,S_ColsEst,S_RowsEst,ExAnte,"SupportTiny") = p_result(Rest,S_ColsEst,S_RowsEst,ExAnte,"Support");
     P_Result(Rest,S_ColsEst,S_RowsEst,exAnte,"wVarErrTiny") = P_Result(Rest,S_ColsEst,S_RowsEst,exAnte,"wVarErr") ;
     P_Result(Rest,S_ColsEst,S_RowsEst,ExAnte,"Step3Tiny")  = v_estV.L(Rest,S_ColsEst,S_RowsEst,Exante)
                                                          $ (  ( p_data(Rest,S_ColsEst,S_RowsEst,"nObs")
*                                                              DOMM.DDGS is only activated in DOMM_ or SSQS_ if there is a support:
*                                                              => entries on v_estv may stem from old restart files
                                                               $ (NOT (sameas(S_ColsEst,"DOMM") $ sameas(S_RowsEst,"DDGS"))))
                                                            or p_result(Rest,S_ColsEst,S_RowsEst,ExAnte,"Support"));
     p_result(Rest,S_ColsEst,S_RowsEst,ExAnte,"loTiny")
        = v_estV.LO(Rest,S_ColsEst,S_RowsEst,Exante) $ ( (   p_data(Rest,S_ColsEst,S_RowsEst,"nObs")
                                                        or p_result(Rest,S_ColsEst,S_RowsEst,ExAnte,"Support"))
                                                     $ (v_estV.LO(Rest,S_ColsEst,S_RowsEst,Exante) GT -INF))
                                                        ;
     p_result(Rest,S_ColsEst,S_RowsEst,ExAnte,"upTiny")
        = v_estV.UP(Rest,S_ColsEst,S_RowsEst,Exante) $ ( (   p_data(Rest,S_ColsEst,S_RowsEst,"nObs")
                                                        or p_result(Rest,S_ColsEst,S_RowsEst,ExAnte,"Support"))
                                                     $ (v_estV.UP(Rest,S_ColsEst,S_RowsEst,Exante) LT INF))
                                                        ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e3"></a>
## p_result (l. 59)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `p_result_Tiny`: p_result(., "SupportTiny" / "wVarErrTiny" / "Step3Tiny" / "loTiny" / "upTiny"): Solve2's support, variance, level (of the positions with observations, DOMM.DDGS not, or a support) and finite bounds kept for the restore; the support set to Step3Tiny (l. 59).

```gams
p_result(Rest,S_Colsest,S_RowsEst,ExAnte,"Support") = p_result(Rest,S_Colsest,S_RowsEst,ExAnte,"Step3Tiny");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e4"></a>
## V_EstV_keep (l. 62-83)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `V_EstV_keep`: V_EstV.UP and .LO of a bounded position whose bounds are apart: within 0.5% of its level, at most 3 p_tiny away (not below zero for a positive level); a zero level fixes it at zero. Returns (lo, up).

```gams
     v_estV.UP(Rest,S_ColsEst,S_RowsEst,exAnte) $ ( (  (v_estV.UP(Rest,S_ColsEst,S_RowsEst,exAnte) LT inf)
                                                    or (v_estV.LO(Rest,S_ColsEst,S_RowsEst,exAnte) GT -inf))
                                                  $ (  p_result(MS,S_ColsEst,S_RowsEst,ExAnte,"upTiny")
                                                    GT p_result(MS,S_ColsEst,S_RowsEst,ExAnte,"loTiny")))
       = MAX(1.005*v_estV.l(Rest,S_ColsEst,S_RowsEst,exAnte),.995*v_estV.l(Rest,S_ColsEst,S_RowsEst,exAnte),
*            The maximum adjustment of tiny values will be p_tiny/2, like in rounding to p_tiny.
*            => other variables may need to adjust to preserve market balances.
*            Allowing a larger adjustment than p_tiny helps to clean RowsTiny=LEVL, because:
*            1) p_tinyR>p_tiny for MS with several NUTS2
*            2) Typically YILD>1000kg/ha, say 10000kg/ha => removing a LEVL=.1 requires removing GROF=10*.1=1.0 in the example.
*            The "cost" of rigorous cleaning of LEVL are thus larger adjustments in other positions.
             v_estV.l(Rest,S_ColsEst,S_RowsEst,exAnte)+3*p_tiny)
         $ v_estV.l(Rest,S_ColsEst,S_RowsEst,exAnte);

     v_estV.LO(Rest,S_ColsEst,S_RowsEst,exAnte) $ ( (  (v_estV.UP(Rest,S_ColsEst,S_RowsEst,exAnte) LT inf)
                                                    or (v_estV.LO(Rest,S_ColsEst,S_RowsEst,exAnte) GT -inf))
                                                  $ (  p_result(MS,S_ColsEst,S_RowsEst,ExAnte,"upTiny")
                                                    GT p_result(MS,S_ColsEst,S_RowsEst,ExAnte,"loTiny")))
       = MIN(1.005*v_estV.l(Rest,S_ColsEst,S_RowsEst,exAnte),.995*v_estV.l(Rest,S_ColsEst,S_RowsEst,exAnte),
*            In spite of some leeway, positive items must not become negative:
             MAX(v_estV.l(Rest,S_ColsEst,S_RowsEst,exAnte)-3*p_tiny,-inf $ ( v_estV.l(Rest,S_ColsEst,S_RowsEst,exAnte) lt 0)))
         $ v_estV.l(Rest,S_ColsEst,S_RowsEst,exAnte);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e5"></a>
## P_Result (l. 85-89)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `P_Result_wVarErr_kept`: P_Result(., "wVarErr") of the kept positions with a support: trust level 2, at least 0.01.

```gams
     P_Result(Rest,S_ColsEst,S_RowsEst,exAnte,"wVarErr") $ ( ( P_Result(Rest,S_ColsEst,S_RowsEst,ExAnte,"Support"))
                                                           $ (  p_result(MS,S_ColsEst,S_RowsEst,ExAnte,"upTiny")
                                                             GT p_result(MS,S_ColsEst,S_RowsEst,ExAnte,"loTiny")))
*                                                   corresponds to low trustlevl = 2:
     = MAX(SQR(P_Result(Rest,S_ColsEst,S_RowsEst,ExAnte,"Support") * 0.05 / 3 * (10/2)),.01);
```

Departures from CAPRI: the port computes support x (0.05 / 3) x 10 / 2 where CAPRI writes support x 0.05 / 3 x (10 / 2) (the order of operations may differ in the last digit); the domain condition in the caller (clean_tiny.clean).

<a id="e6"></a>
## p_result (l. 94-96)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `p_result_Support_down`: p_result(., "Support") of a position pulled to zero: -1 (below p_tiny / 2 or p_tinyR / 2, and passed on from the levels to GROF, EAAG, fodder FEDM and DOMM, the market positions without imports, INHA and EXPE, the fodder inputs).

```gams
p_result(Rest,ColsTiny,S_RowsEst,ExAnte,"Support") $ (  (p_result(Rest,ColsTiny,S_RowsEst,ExAnte,"Step3Tiny") LT (p_tiny/2))
                                                     $  (p_result(Rest,ColsTiny,S_RowsEst,ExAnte,"Step3Tiny") GT 0)  )
    = -1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e7"></a>
## P_Result (l. 100-103)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `P_Result_NTRD_Support`: P_Result(., "NTRD", ., "Support") where exports or imports are pulled to zero: the flagged trade's net.

```gams
P_Result(Rest,"NTRD",S_RowsEst,exAnte,"Support") $ ( (   (p_result(Rest,"EXPT",S_RowsEst,ExAnte,"Support")  EQ -1)
                                                     or  (p_result(Rest,"IMPT",S_RowsEst,ExAnte,"Support")  EQ -1) )
                                                   $ (v_estV.UP(MS,"NTRD",S_RowsEst,Exante) GT v_estV.LO(MS,"NTRD",S_RowsEst,Exante) ))
= MAX(0,p_result(Rest,"EXPT",S_RowsEst,ExAnte,"Support"))  - MAX(0,p_result(Rest,"IMPT",S_RowsEst,ExAnte,"Support"))  ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e8"></a>
## p_result (l. 108-110)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `p_result_Support_up`: p_result(., "Support") of a position between p_tiny / 2 and p_tiny (p_tinyR for RowsTiny): +1, pulled up.

```gams
p_result(Rest,ColsTiny,S_RowsEst,ExAnte,"Support") $ ( (p_result(Rest,ColsTiny,S_RowsEst,ExAnte,"Step3Tiny") GE (p_tiny/2))
                                                     $ (p_result(Rest,ColsTiny,S_RowsEst,ExAnte,"Step3Tiny") LE p_tiny))
    = 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e9"></a>
## V_EstV_up_tiny (l. 113-116)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `V_EstV_up_tiny`: V_EstV.UP of a position pulled up, not fixed: p_tiny (p_tinyR for RowsTiny).

```gams
v_estV.UP(Rest,ColsTiny,S_RowsEst,exAnte) $ ( (p_result(Rest,ColsTiny,S_RowsEst,ExAnte,"Step3Tiny") GE (p_tiny/2))
                                            $ (p_result(Rest,ColsTiny,S_RowsEst,ExAnte,"Step3Tiny") LE p_tiny)
                                            $ (v_estV.UP(Rest,ColsTiny,S_RowsEst,exAnte) GT v_estV.LO(Rest,ColsTiny,S_RowsEst,exAnte)))
    = p_tiny;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e10"></a>
## p_result (l. 121-123)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `p_result_Support_down`: p_result(., "Support") of a position pulled to zero: -1 (below p_tiny / 2 or p_tinyR / 2, and passed on from the levels to GROF, EAAG, fodder FEDM and DOMM, the market positions without imports, INHA and EXPE, the fodder inputs).

```gams
p_result(Rest,S_ColsEst,RowsTiny,ExAnte,"Support") $ ( (p_result(Rest,S_ColsEst,RowsTiny,ExAnte,"Step3Tiny") LT (p_tinyR/2))
                                                     $ (p_result(Rest,S_ColsEst,RowsTiny,ExAnte,"Step3Tiny") GT 0))
    = -1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e11"></a>
## p_result (l. 127-128)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `p_result_Support_down`: p_result(., "Support") of a position pulled to zero: -1 (below p_tiny / 2 or p_tinyR / 2, and passed on from the levels to GROF, EAAG, fodder FEDM and DOMM, the market positions without imports, INHA and EXPE, the fodder inputs).

```gams
p_result(Rest,"GROF",S_RowsEst,ExAnte,"Support") $ (SUM(PACT_TO_Y(S_ColsEst,S_RowsEst),p_result(Rest,S_ColsEst,"LEVL",ExAnte,"Support"))  EQ -1)
    = -1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e12"></a>
## p_result (l. 132-133)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `p_result_Support_down`: p_result(., "Support") of a position pulled to zero: -1 (below p_tiny / 2 or p_tinyR / 2, and passed on from the levels to GROF, EAAG, fodder FEDM and DOMM, the market positions without imports, INHA and EXPE, the fodder inputs).

```gams
p_result(Rest,"EAAG",S_RowsEst,ExAnte,"Support") $ (p_result(Rest,"GROF",S_RowsEst,ExAnte,"Support")  EQ -1)
    = -1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e13"></a>
## p_result (l. 137-140)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `p_result_Support_down`: p_result(., "Support") of a position pulled to zero: -1 (below p_tiny / 2 or p_tinyR / 2, and passed on from the levels to GROF, EAAG, fodder FEDM and DOMM, the market positions without imports, INHA and EXPE, the fodder inputs).

```gams
p_result(Rest,"FEDM",FODF,ExAnte,"Support") $ (p_result(Rest,"GROF",FODF,ExAnte,"Support")  EQ -1)
    = -1;
p_result(Rest,"DOMM",FODF,ExAnte,"Support") $ (p_result(Rest,"GROF",FODF,ExAnte,"Support")  EQ -1)
    = -1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e14"></a>
## p_result (l. 144-148)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `p_result_Support_down`: p_result(., "Support") of a position pulled to zero: -1 (below p_tiny / 2 or p_tinyR / 2, and passed on from the levels to GROF, EAAG, fodder FEDM and DOMM, the market positions without imports, INHA and EXPE, the fodder inputs).

```gams
p_result(Rest,S_ColsEst,S_RowsEst,ExAnte,"Support") $ (  (   (p_result(Rest,"GROF",S_RowsEst,ExAnte,"Support")  EQ -1)
                                                          or (p_result(Rest,"MAPR",S_RowsEst,ExAnte,"Support")  EQ -1))
                                                      $  (p_result(Rest,"IMPT",S_RowsEst,ExAnte,"Support")  LE 0)
                                                      $ (DOMPOS(S_ColsEst) or SAMEAS("DOMM",S_ColsEst)  or SAMEAS("EXPT",S_COlsEst)))
    = -1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e15"></a>
## p_result (l. 152-154)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `p_result_Support_down`: p_result(., "Support") of a position pulled to zero: -1 (below p_tiny / 2 or p_tinyR / 2, and passed on from the levels to GROF, EAAG, fodder FEDM and DOMM, the market positions without imports, INHA and EXPE, the fodder inputs).

```gams
p_result(Rest,s_colsEst,S_RowsEst,ExAnte,"Support") $ ( (p_result(Rest,"HCOM",S_RowsEst,ExAnte,"Support")  EQ -1)
                                                      $ (SAMEAS(S_ColsEst,"INHA") or SAMEAS(S_ColsEst,"EXPE")))
    = -1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e16"></a>
## p_result (l. 158-159)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `p_result_Support_down`: p_result(., "Support") of a position pulled to zero: -1 (below p_tiny / 2 or p_tinyR / 2, and passed on from the levels to GROF, EAAG, fodder FEDM and DOMM, the market positions without imports, INHA and EXPE, the fodder inputs).

```gams
p_result(Rest,ColsTinyFodd,Foddi,ExAnte,"Support") $ (SUM(FEDACT_TO_FODDI(FEDACT,FODDI),p_result(Rest,Fedact,"LEVL",ExAnte,"Support"))  EQ -1)
    = -1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e17"></a>
## p_result (l. 164-166)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `p_result_Support_up`: p_result(., "Support") of a position between p_tiny / 2 and p_tiny (p_tinyR for RowsTiny): +1, pulled up.

```gams
p_result(Rest,S_ColsEst,RowsTiny,ExAnte,"Support") $ ( (p_result(Rest,S_ColsEst,RowsTiny,ExAnte,"Step3Tiny") GE (p_tinyR/2))
                                                     $ (p_result(Rest,S_ColsEst,RowsTiny,ExAnte,"Step3Tiny") LE p_tinyR))
    = 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e18"></a>
## V_EstV_up_tiny (l. 168-171)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `V_EstV_up_tiny`: V_EstV.UP of a position pulled up, not fixed: p_tiny (p_tinyR for RowsTiny).

```gams
v_estV.UP(Rest,S_ColsEst,RowsTiny,exAnte) $ ( (p_result(Rest,S_ColsEst,RowsTiny,ExAnte,"Step3Tiny") GE (p_tinyR/2))
                                            $ (p_result(Rest,S_ColsEst,RowsTiny,ExAnte,"Step3Tiny") LE p_tinyR)
                                            $ (v_estV.UP(Rest,S_ColsEst,RowsTiny,exAnte) GT v_estV.LO(Rest,S_ColsEst,RowsTiny,exAnte)))
    = p_tinyR;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e19"></a>
## V_EstV_fx_flagged (l. 176-184)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `V_EstV_fx_flagged`: V_EstV.FX of the yields of flagged outputs and activities and the unit values of flagged outputs: their level.

```gams
     v_estV.fx(Rest,Pact,S_RowsEst,exAnte) $ ( (   (p_result(Rest,"GROF",S_RowsEst,ExAnte,"Support") EQ -1)
                                                or (p_result(Rest,Pact,"LEVL",ExAnte,"Support") EQ -1))
                                             $ PACT_TO_O(Pact,S_RowsEst) $ S_ColsEst(PACT))
         = v_estV.l(Rest,Pact,S_RowsEst,exAnte) ;

*    --- same for UVAGs

     v_estV.fx(Rest,"UVAG",S_RowsEst,exAnte) $ (p_result(Rest,"GROF",S_RowsEst,ExAnte,"Support") EQ -1)
         = v_estV.l(Rest,"UVAG",S_RowsEst,exAnte) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e20"></a>
## V_EstV_lo_pulled (l. 189-195)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `V_EstV_lo_pulled`: V_EstV.LO of a position pulled to zero (the -1 not its own level), not fixed: zero.

```gams
     v_estV.LO(Rest,s_ColsEst,S_RowsEst,exAnte)  $ (  (p_result(Rest,s_colsEst,S_RowsEst,ExAnte,"Support") EQ -1)
*                                                  indicator that the "-1" is not the original value:
                                                   $  (  p_result(Rest,S_Colsest,S_RowsEst,ExAnte,"Support")
                                                      NE p_result(Rest,S_Colsest,S_RowsEst,ExAnte,"Step3Tiny"))
                                                   $  (  v_estV.UP(Rest,s_ColsEst,S_RowsEst,exAnte)
                                                      GT v_estV.LO(Rest,s_ColsEst,S_RowsEst,exAnte)))
         = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e21"></a>
## V_EstV_lo_MrkBaleE_GRPR (l. 200-207)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `V_EstV_lo_MrkBaleE_GRPR`: V_EstV.LO of a market balance position's group when a component is pulled to zero: within 1% of its level, at most 10 p_tiny away (not below zero for a positive level).

```gams
     v_estV.LO(Rest,MrkBaleE,GRPR,exAnte) $ ( SUM(ROWS_TO_G(s_ROWSest,GRPR) $ ( p_data(Rest,MrkBaleE,s_RowsEst,"nObs")
                                                                              $ (P_Result(Rest,MrkBaleE,S_RowsEst,ExAnte,"Support") EQ -1)),1)
                                            $ (v_estV.UP(Rest,MrkBaleE,GRPR,exAnte) GT v_estV.LO(Rest,MrkBaleE,GRPR,exAnte)))

       = MIN(1.01*v_estV.l(Rest,MrkBaleE,GRPR,exAnte),.99*v_estV.l(Rest,MrkBaleE,GRPR,exAnte),
*            In spite of some leeway, positive items must not become negative:
             MAX(v_estV.l(Rest,MrkBaleE,GRPR,exAnte)-10*p_tiny,-inf $ ( v_estV.l(Rest,MrkBaleE,GRPR,exAnte) lt 0)))
         $ v_estV.l(Rest,MrkBaleE,GRPR,exAnte);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e22"></a>
## V_EstV_lo_GRPC (l. 210-215)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `V_EstV_lo_GRPC`: V_EstV.LO of a crop group's level when a crop is pulled to zero: within 1% of its level, at most 10 p_tinyR away, not below zero.

```gams
v_estV.LO(Rest,GRPC,"LEVL",exAnte) $ ( SUM(CROPC_TO_G(MCACT,GRPC) $ ( p_data(Rest,MCACT,"LEVL","nObs")
                                                                    $ (P_Result(Rest,MCACT,"LEVL",ExAnte,"Support") EQ -1 )), 1)
                                     $ (v_estV.UP(Rest,GRPC,"LEVL",exAnte) GT v_estV.LO(Rest,GRPC,"LEVL",exAnte)))

  = MIN(1.01*v_estV.l(Rest,GRPC,"LEVL",exAnte),.99*v_estV.l(Rest,GRPC,"LEVL",exAnte),MAX(v_estV.l(Rest,GRPC,"LEVL",exAnte)-10*p_tinyR,0))
    $ v_estV.l(Rest,GRPC,"LEVL",exAnte);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e23"></a>
## V_EstV_UVAG_GRPR (l. 220-232)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `V_EstV_UVAG_GRPR`: V_EstV.LO and .UP of a group's unit value when a component's EAAG is pulled to zero: 1% or 1 around its level (not below zero). Returns (lo, up).

```gams
v_estV.LO(Rest,"UVAG",GRPR,exAnte) $ ( SUM(ROWS_TO_G(s_ROWSest,GRPR) $ ( p_data(Rest,"EAAG",s_RowsEst,"nObs")
                                                                         $ (P_Result(Rest,"EAAG",S_RowsEst,ExAnte,"Support") EQ -1)), 1)
                                       $ (v_estV.UP(Rest,"UVAG",GRPR,exAnte) GT v_estV.LO(Rest,"UVAG",GRPR,exAnte)))

  = MIN(.99*v_estV.l(Rest,"UVAG",GRPR,exAnte),MAX(v_estV.l(Rest,"UVAG",GRPR,exAnte)-1,0))
    $ v_estV.l(Rest,"UVAG",GRPR,exAnte);

v_estV.UP(Rest,"UVAG",GRPR,exAnte) $ ( SUM(ROWS_TO_G(s_ROWSest,GRPR) $ ( p_data(Rest,"EAAG",s_RowsEst,"nObs")
                                                                         $ (P_Result(Rest,"EAAG",S_RowsEst,ExAnte,"Support") EQ -1)), 1)
                                       $ (v_estV.UP(Rest,"UVAG",GRPR,exAnte) GT v_estV.LO(Rest,"UVAG",GRPR,exAnte)))

  = MAX(1.01*v_estV.l(Rest,"UVAG",GRPR,exAnte),v_estV.l(Rest,"UVAG",GRPR,exAnte)+1)
    $ v_estV.l(Rest,"UVAG",GRPR,exAnte);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).

<a id="e24"></a>
## V_EstV_l_planned (l. 237-247)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `V_EstV_l_planned`: V_EstV.L at the planned solution: 0 where pulled to zero (and the lower bound 0), p_tinyR or p_tiny where pulled up to it. Returns the level, or None where the level stays.

```gams
v_estV.L(Rest,S_ColsEst,S_RowsEst,exAnte)  $ (  (P_Result(Rest,S_ColsEst,S_RowsEst,ExAnte,"Support") EQ -1 )
                                             $  (v_estV.LO(Rest,S_ColsEst,S_RowsEst,exAnte) EQ 0) )
    = 0;

v_estV.L(Rest,S_ColsEst,S_RowsEst,exAnte)  $ (  (P_Result(Rest,S_ColsEst,S_RowsEst,ExAnte,"Support") EQ 1 )
                                             $  (v_estV.UP(Rest,S_ColsEst,S_RowsEst,exAnte) EQ p_tiny) )
    = p_tiny;

v_estV.L(Rest,S_ColsEst,RowsTiny,exAnte)  $ (  (P_Result(Rest,S_ColsEst,RowsTiny,ExAnte,"Support") EQ 1 )
                                             $ (v_estV.UP(Rest,S_ColsEst,RowsTiny,exAnte) EQ p_tinyR) )
    = p_tinyR;
```

Departures from CAPRI: CAPRI sets the p_tiny level, then the p_tinyR level of RowsTiny over it; the port tests p_tinyR first (the same result); the domain condition in the caller (clean_tiny.clean).

<a id="e25"></a>
## P_Result (l. 253-257)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `P_Result_wVarErr_flagged`: P_Result(., "wVarErr") of a flagged position not fixed: trust level 10, a level's x (1 - 0.9).

```gams
P_Result(Rest,S_ColsEst,S_RowsEst,exAnte,"wVarErr")
           $ ( (P_Result(Rest,S_ColsEst,S_RowsEst,ExAnte,"Support"))
             $ (p_result(Rest,S_Colsest,S_RowsEst,ExAnte,"Support") NE p_result(Rest,S_Colsest,S_RowsEst,ExAnte,"Step3Tiny"))
             $ (v_estV.UP(Rest,S_ColsEst,S_RowsEst,exAnte) GT v_estV.LO(Rest,S_ColsEst,S_RowsEst,exAnte)))
= SQR(P_Result(Rest,S_ColsEst,S_RowsEst,ExAnte,"Support") * 0.05 / 3 * (10/10))*(1-.9 $ SAMEAS(S_RowsEst,"LEVL"));
```

Departures from CAPRI: the order of operations as P_Result_wVarErr_kept's; the domain condition in the caller (clean_tiny.clean).

<a id="e26"></a>
## P_Result (l. 260-263)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/clean_tiny.py`, `P_Result_wVarErr_NTRD`: P_Result(., "NTRD", ., "wVarErr") where exports or imports are pulled to zero: trust level 1, weak.

```gams
P_Result(Rest,"NTRD",S_RowsEst,exAnte,"wVarErr") $ ( (   (p_result(Rest,"EXPT",S_RowsEst,ExAnte,"Support")  EQ -1)
                                                     or  (p_result(Rest,"IMPT",S_RowsEst,ExAnte,"Support")  EQ -1) )
                                                   $ (v_estV.UP(MS,"NTRD",S_RowsEst,Exante) GT v_estV.LO(MS,"NTRD",S_RowsEst,Exante) ))
= SQR(1.0 * 0.05 / 3 * (10/1));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (clean_tiny.clean).
