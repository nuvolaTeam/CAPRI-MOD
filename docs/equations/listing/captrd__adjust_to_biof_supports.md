# captrd/adjust_to_biof_supports.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/adjust_to_biof_supports.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 28 quoted blocks, 0 of them equations; 3 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [20](#e1) | `MSest` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.MSest` | ported |
| [21](#e2) | `MSest` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.MSest` | ported |
| [27-36](#e3) | `P_PrdAdj` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_PrdAdj_bioStock` | ported |
| [37](#e4) | `P_LowLim` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_LowLim_bioStock` | ported |
| [38-43](#e5) | `P_PrdAdj` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_PrdAdj_oils` | ported |
| [44](#e6) | `P_LowLim` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_LowLim_oils` | ported |
| [45](#e7) | `P_PrdAdj` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_PrdAdj_sugar` | ported |
| [46](#e8) | `P_PrdAdj` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_PrdAdj_sugar` | ported |
| [47](#e9) | `P_LowLim` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_LowLim_SUGB` | ported |
| [49](#e10) | `P_UppLim` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_UppLim_oseeds` | ported |
| [56](#e11) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_series` | ported |
| [61-66](#e12) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_GROF_MAPR_bioStock` | ported |
| [68-73](#e13) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_GROF_MAPR_bioStock` | ported |
| [78-81](#e14) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_Fst_exAnte` | ported |
| [86-91](#e15) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_DOMM_bioStock` | departure |
| [96-105](#e16) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_PRCM_Oseeds` | ported |
| [109-122](#e17) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_GROF_Oseeds` | ported |
| [127-131](#e18) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_DOMM_Oseeds` | departure |
| [136-144](#e19) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_MAPR_SECO` | ported |
| [149-156](#e20) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_LEVL_GRCU` | ported |
| [162-172](#e21) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_MAPR_SUGA` | ported |
| [175](#e22) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_BIOF_SUGA_Expert` | ported |
| [179-186](#e23) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_PRCM_SUGB` | ported |
| [191-197](#e24) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_GROF_SUGB` | ported |
| [202-207](#e25) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_ShiftSugbPos` | ported |
| [212-216](#e26) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_LOSM_SUGB` | ported |
| [221-225](#e27) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_DOMM_SUGB` | departure |
| [230-234](#e28) | `P_Result` | `capri_mod.pipeline.captrd.equations.adjust_to_biof_supports.P_Result_LEVL_SUGB` | ported |

<a id="e1"></a>
## MSest (l. 20)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `MSest`: MSest: the member state's Expert BIOF of a feedstock in the year above 2E-13.

```gams
MSest(MS)     = NO;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e2"></a>
## MSest (l. 21)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `MSest`: MSest: the member state's Expert BIOF of a feedstock in the year above 2E-13.

```gams
MSest(MS)  $ SUM((biostock) $  (P_Result(MS,"BIOF",bioStock,exAnte,"Expert") GT 2E-13),1) = YES;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e3"></a>
## P_PrdAdj (l. 27-36)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_PrdAdj_bioStock`: P_PrdAdj(MSest, bioStock): the share of a biofuel change met by production, 0.8 x production (GROF, else MAPR) against 0.2 x imports, at BASM of %lst_dgagri%.

```gams
P_PrdAdj(MSest,biostock)$  (  P_Result(MSest,"GROF",biostock,"%lst_dgagri%","BASM")
                           +  P_Result(MSest,"MAPR",biostock,"%lst_dgagri%","BASM")
                           +  P_Result(MSest,"IMPT",biostock,"%lst_dgagri%","BASM"))
                        =  0.8 * (  P_Result(MSest,"GROF",biostock,"%lst_dgagri%","BASM")
                                 +  P_Result(MSest,"MAPR",biostock,"%lst_dgagri%","BASM")
                                 $ (not P_Result(MSest,"GROF",biostock,"%lst_dgagri%","BASM")))
                        /( 0.8 * (  P_Result(MSest,"GROF",biostock,"%lst_dgagri%","BASM")
                                 +  P_Result(MSest,"MAPR",biostock,"%lst_dgagri%","BASM")
                                 $ (not P_Result(MSest,"GROF",biostock,"%lst_dgagri%","BASM")))
                         + 0.2 * P_Result(MSest,"IMPT",biostock,"%lst_dgagri%","BASM"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e4"></a>
## P_LowLim (l. 37)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_LowLim_bioStock`: P_LowLim(MSest, bioStock): the feedstocks' lower limit, a share of BASM.

```gams
P_LowLim(MSest,biostock)=0.9;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e5"></a>
## P_PrdAdj (l. 38-43)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_PrdAdj_oils`: P_PrdAdj(MSest, O) of the seeds of the oil feedstocks: 0.9 x GROF against 0.1 x IMPT, at BASM.

```gams
P_PrdAdj(MSest,O) $ ( SUM(PRCD(bioStockOilP,O),1.)
                    $ ( P_Result(MSest,"GROF",O,"%lst_dgagri%","BASM")
                      + P_Result(MSest,"IMPT",O,"%lst_dgagri%","BASM")))
                        =  0.9 * P_Result(MSest,"GROF",O,"%lst_dgagri%","BASM")
                        /( 0.9 * P_Result(MSest,"GROF",O,"%lst_dgagri%","BASM")
                         + 0.1 * P_Result(MSest,"IMPT",O,"%lst_dgagri%","BASM")) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e6"></a>
## P_LowLim (l. 44)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_LowLim_oils`: P_LowLim(MSest, O) of the seeds of the oil feedstocks.

```gams
P_LowLim(MSest,O) $ SUM(PRCD(bioStockOilP,O),1.) =0.8;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e7"></a>
## P_PrdAdj (l. 45)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_PrdAdj_sugar`: P_PrdAdj(MSest, "SUGB" / "SUGA"): sugar's changes met by production in full.

```gams
P_PrdAdj(MSest,"SUGB")=1.0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e8"></a>
## P_PrdAdj (l. 46)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_PrdAdj_sugar`: P_PrdAdj(MSest, "SUGB" / "SUGA"): sugar's changes met by production in full.

```gams
P_PrdAdj(MSest,"SUGA")=1.0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e9"></a>
## P_LowLim (l. 47)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_LowLim_SUGB`: P_LowLim(MSest, "SUGB").

```gams
P_LowLim(MSest,"SUGB")=0.5;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e10"></a>
## P_UppLim (l. 49)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_UppLim_oseeds`: P_UppLim(MSest, oseeds): the oilseeds' upper limit as an annual change factor.

```gams
P_UppLim(MSest,oseeds)=1.2;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e11"></a>
## P_Result (l. 56)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_series`: P_Result(MSest, S_colsEst, S_rowsEst, exAnte, "series"): the supports before the adjustment.

```gams
P_Result(MSest,S_colsEst,S_rowsEst,exAnte,"series") = P_Result(MSest,S_colsEst,S_rowsEst,exAnte,%1) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e12"></a>
## P_Result (l. 61-66)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_GROF_MAPR_bioStock`: P_Result(MSest, "GROF" / "MAPR", bioStock, exAnte): the support plus the expert's BIOF change times P_PrdAdj, at least BASM x P_LowLim x .98**n.

```gams
P_Result(MSest,"GROF",bioStock,exAnte,%1) $ P_Result(MSest,"GROF",bioStock,exAnte,%1)
   =  MAX(P_Result(MSest,"GROF",bioStock,exAnte,"BASM")*P_lowLim(MSest,bioStock)* .98**(OrdT(ExAnte)-OrdT("BAS")),
          P_Result(MSest,"GROF",bioStock,exAnte,%1)
        + (  P_Result(MSest,"BIOF",bioStock,exAnte,"Expert")
           - P_Result(MSest,"BIOF",bioStock,exAnte,%1)) * P_PrdAdj(MSest,bioStock)
          );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e13"></a>
## P_Result (l. 68-73)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_GROF_MAPR_bioStock`: P_Result(MSest, "GROF" / "MAPR", bioStock, exAnte): the support plus the expert's BIOF change times P_PrdAdj, at least BASM x P_LowLim x .98**n.

```gams
P_Result(MSest,"MAPR",bioStock,exAnte,%1) $ P_Result(MSest,"MAPR",bioStock,exAnte,%1)
   =  MAX(P_Result(MSest,"MAPR",bioStock,exAnte,"BASM")*P_lowLim(MSest,bioStock)* .98**(OrdT(ExAnte)-OrdT("BAS")),
          P_Result(MSest,"MAPR",bioStock,exAnte,%1)
        + (  P_Result(MSest,"BIOF",bioStock,exAnte,"Expert")
           - P_Result(MSest,"BIOF",bioStock,exAnte,%1)) * P_PrdAdj(MSest,bioStock)
          );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e14"></a>
## P_Result (l. 78-81)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_Fst_exAnte`: P_Result(MSest, "GROF" / "MAPR", bioStock, Fst_exAnte): at most 30% above BASM.

```gams
P_Result(MSest,COLS,bioStock,Fst_exAnte,%1) $ (  (SAMEAS(COLS,"GROF") or SAMEAS(COLS,"MAPR"))
                                                      $ P_Result(MSest,COLS,bioStock,Fst_exAnte,%1) )
   = Min(P_Result(MSest,COLS,bioStock,Fst_exAnte,%1) ,
         P_Result(MSest,COLS,bioStock,Fst_exAnte,"BASM")*1.3);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e15"></a>
## P_Result (l. 86-91)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_DOMM_bioStock`: P_Result(MSest, "DOMM", bioStock, exAnte): the BIOF change passed on in full, at least BASM x P_LowLim.

```gams
P_Result(MSest,"DOMM",bioStock,exAnte,%1) $ P_Result(MSest,"DOMM",bioStock,exAnte,%1)
   =  MAX(P_Result(MSest,"DOMM",bioStock,exAnte,"BASM")*P_lowLim(MSest,bioStock),
          P_Result(MSest,"DOMM",bioStock,exAnte,%1)
        + (  P_Result(MSest,"BIOF",bioStock,exAnte,"Expert")
           - P_Result(MSest,"BIOF",bioStock,exAnte,%1))
          );
```

Departures from CAPRI: the port adds the expert's BIOF to the value, then subtracts the support's (CAPRI subtracts first, the last digit may differ); the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e16"></a>
## P_Result (l. 96-105)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_PRCM_Oseeds`: P_Result(MSest, "PRCM", Oseeds, exAnte): the oils' MAPR change over their processing yields added, at least BASM x P_LowLim x .98**n.

```gams
P_Result(MSest,"PRCM",Oseeds,exAnte,%1) $ (  SUM(SED_TO_OIL(Oseeds,biostock) $ BIO_PRCD("BIOD",biostock),
                                                           P_Result(MSest,"MAPR",biostock,ExAnte,%1))
                                                  $ P_Result(MSest,"PRCM",Oseeds,exAnte,%1))

   =  MAX(P_Result(MSest,"PRCM",Oseeds,exAnte,"BASM")*P_lowLim(MSest,Oseeds)* .98**(OrdT(ExAnte)-OrdT("BAS")),
          P_Result(MSest,"PRCM",Oseeds,exAnte,%1)
        + SUM(SED_TO_OIL(Oseeds,biostock) $ BIO_PRCD("BIOD",biostock),
                                    (  P_Result(MSest,"MAPR",biostock,exAnte,%1)
                                     - P_Result(MSest,"MAPR",biostock,exAnte,"series"))
                                   /Proc_Yields(biostock))                                              ) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e17"></a>
## P_Result (l. 109-122)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_GROF_Oseeds`: P_Result(MSest, "GROF", Oseeds, exAnte): the PRCM change times P_PrdAdj added, at least BASM x P_LowLim x .98**n, at most BAST (else BASM) x P_UppLim to the power of the years since BAST (else BAS).

```gams
P_Result(MSest,"GROF",Oseeds,exAnte,%1) $ (  SUM(SED_TO_OIL(Oseeds,biostock),BIO_PRCD("BIOD",biostock))
                                                  $ P_Result(MSest,"PRCM",Oseeds,exAnte,%1)
                                                  $ P_Result(MSest,"GROF",Oseeds,exAnte,%1)
                                                  $ P_Result(MSest,"GROF",Oseeds,exAnte,"BASM"))

   =  MIN( (P_Result(MSest,"GROF",Oseeds,exAnte,"BAST")
          + P_Result(MSest,"GROF",Oseeds,exAnte,"BASM")
          $ (not P_Result(MSest,"GROF",Oseeds,exAnte,"BAST")))
          * P_uppLim(MSest,Oseeds)**(OrdT(Exante)-OrdT("BAST") $ (    P_Result(MSest,"GROF",Oseeds,exAnte,"BAST"))
                                                 -OrdT("BAS")  $ (not P_Result(MSest,"GROF",Oseeds,exAnte,"BAST"))),
          MAX(P_Result(MSest,"GROF",Oseeds,exAnte,"BASM")*P_lowLim(MSest,Oseeds)* .98**(OrdT(ExAnte)-OrdT("BAS")),
                 P_Result(MSest,"GROF",Oseeds,exAnte,%1)
            + (  P_Result(MSest,"PRCM",Oseeds,exAnte,%1)
               - P_Result(MSest,"PRCM",Oseeds,exAnte,"series")) * P_PrdAdj(MSest,Oseeds)                          ));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e18"></a>
## P_Result (l. 127-131)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_DOMM_Oseeds`: P_Result(MSest, "DOMM", Oseeds, exAnte): the PRCM change passed on in full, not below zero.

```gams
P_Result(MSest,"DOMM",Oseeds,exAnte,%1) $ (  SUM(SED_TO_OIL(Oseeds,biostock),BIO_PRCD("BIOD",biostock))
                                                  $ p_Result(MSest,"DOMM",Oseeds,exAnte,%1))
   = Max(0,     P_Result(MSest,"DOMM",Oseeds,exAnte,%1)
           + (  P_Result(MSest,"PRCM",Oseeds,exAnte,%1)
              - P_Result(MSest,"PRCM",Oseeds,exAnte,"series")));
```

Departures from CAPRI: the port adds PRCM to the value, then subtracts its "series" (CAPRI subtracts first, the last digit may differ); the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e19"></a>
## P_Result (l. 136-144)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_MAPR_SECO`: P_Result(MSest, "MAPR", SECO, exAnte): the cake's support plus its oilseeds' PRCM change x Proc_Yields(SECO), at least BASM x the sum of its oils' P_LowLim x .98**n.

```gams
P_Result(MSest,"MAPR",SECO,exAnte,%1)
   $  SUM((OIL_TO_CAK(biostock,SECO),SED_TO_OIL(Oseeds,biostock),BIO_PRCD("BIOD",biostock)),
                 P_Result(MSest,"PRCM",Oseeds,exAnte,%1))
   =  MAX(P_Result(MSest,"MAPR",SECO,exAnte,"BASM")*SUM(OIL_TO_CAK(biostock,SECO),P_lowLim(MSest,bioStock))
                                                   *.98**(OrdT(ExAnte)-OrdT("BAS")),
          P_Result(MSest,"MAPR",seco,exAnte,%1)
         +SUM((OIL_TO_CAK(biostock,SECO),SED_TO_OIL(Oseeds,biostock),BIO_PRCD("BIOD",biostock)),
                 P_Result(MSest,"PRCM",Oseeds,exAnte,%1)
               - P_Result(MSest,"PRCM",Oseeds,exAnte,"series")) * Proc_Yields(SECO)) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e20"></a>
## P_Result (l. 149-156)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_LEVL_GRCU`: P_Result(MSest, GRCU, "LEVL", exAnte): the level times its outputs' GROF over their "series" (the change from the area, not the yield).

```gams
P_Result(MSest,GRCU,"LEVL",exAnte,%1) $ ( (SUM(PACT_TO_Y(GRCU,CROPO),P_Result(MSest,"GROF",CROPO,exAnte,%1)
                                                                    -P_Result(MSest,"GROF",CROPO,exAnte,"BASM")
                                                                    *P_lowLim(MSest,CROPO)* .98**(OrdT(ExAnte)-OrdT("BAS"))) GT 1E-13)
                                        $ P_Result(MSest,GRCU,"LEVL",exAnte,%1)
                                        $ SUM(PACT_TO_Y(GRCU,CROPO),P_Result(MSest,"GROF",CROPO,exAnte,"series")))
  =   P_Result(MSest,GRCU,"LEVL",ExAnte,%1)
      * SUM(PACT_TO_Y(GRCU,CROPO), P_Result(MSest,"GROF",CROPO,exAnte,%1)
                                 / P_Result(MSest,"GROF",CROPO,exAnte,"series") );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e21"></a>
## P_Result (l. 162-172)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_MAPR_SUGA`: P_Result(MSest, "MAPR", "SUGA", exAnte) with a quota: at least the quota plus INDM plus the expert's BIOF (ethanol beets on top of the quota).

```gams
P_Result(MSest,"MAPR","SUGA",exAnte,%1) $ ( (p_result(MSest,"QUTS","SUGA",exAnte,"p_data") gt eps)
                                          $ P_Result(MSest,"MAPR","SUGA",ExAnte,%1)
                                          $ p_data(MSest,"MAPR","SUGA","nObs")
                                          $ (P_Result(MSest,"BIOF","SUGA",exAnte,"Expert") gt 1E-13)
                                          )

   =  MAX(  P_Result(MSest,"MAPR","SUGA",exAnte,%1),
            p_result(MSest,"QUTS","SUGA",exAnte,"p_data")
          + P_Result(MSest,"INDM","SUGA",exAnte,%1)
          + P_Result(MSest,"BIOF","SUGA",exAnte,"Expert")
          );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e22"></a>
## P_Result (l. 175)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_BIOF_SUGA_Expert`: P_Result(MSest, "BIOF", "SUGA", exAnte, "Expert") without MAPR.SUGA observations: removed.

```gams
P_Result(MSest,"BIOF","SUGA",exAnte,"Expert") $ (not p_data(MSest,"MAPR","SUGA","nObs")) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e23"></a>
## P_Result (l. 179-186)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_PRCM_SUGB`: P_Result(MSest, "PRCM", "SUGB", exAnte): the sugar's MAPR change over its yield PRCY (between .12 and .19) added, at least BASM x P_LowLim x .98**n.

```gams
P_Result(MSest,"PRCM","SUGB",exAnte,%1) $ (  P_Result(MSest,"PRCM","SUGB",exAnte,%1)
                                               $ P_Result(MSest,"MAPR","SUGA",ExAnte,%1))

   =  MAX(P_Result(MSest,"PRCM","SUGB",exAnte,"BASM")*P_lowLim(MSest,"SUGB")* .98**(OrdT(ExAnte)-OrdT("BAS")),
             P_Result(MSest,"PRCM","SUGB",exAnte,%1)
        + (  P_Result(MSest,"MAPR","SUGA",exAnte,%1)
           - P_Result(MSest,"MAPR","SUGA",exAnte,"series"))
        / MAX(.12,MIN(.19,p_result(MSest,"PRCY","SUGA",ExAnte,"support"))) );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e24"></a>
## P_Result (l. 191-197)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_GROF_SUGB`: P_Result(MSest, "GROF", "SUGB", exAnte): the PRCM change times P_PrdAdj added, at least BASM x P_LowLim x .98**n.

```gams
P_Result(MSest,"GROF","SUGB",exAnte,%1) $ (    P_Result(MSest,"GROF","SUGB",exAnte,%1)
                                               and P_Result(MSest,"PRCM","SUGB",exAnte,%1))

   =  MAX(P_Result(MSest,"GROF","SUGB",exAnte,"BASM")*P_lowLim(MSest,"SUGB")* .98**(OrdT(ExAnte)-OrdT("BAS")),
             P_Result(MSest,"GROF","SUGB",exAnte,%1)
        + (  P_Result(MSest,"PRCM","SUGB",exAnte,%1)
           - P_Result(MSest,"PRCM","SUGB",exAnte,"series")) * P_PrdAdj(MSest,"SUGB")                          );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e25"></a>
## P_Result (l. 202-207)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_ShiftSugbPos`: P_Result(MSest, ShiftSugbPos, "SUGB", exAnte): BASM scaled with GROF.

```gams
P_Result(MSest,ShiftSugbPos,"SUGB",exAnte,%1) $ (    P_Result(MSest,"GROF","SUGB",exAnte,%1)
                                                     $   P_Result(MSest,"GROF","SUGB",exAnte,"BASM"))

   =  p_result(MSest,ShiftSugbPos,"SUGB",ExAnte,"BASM")
   *  P_Result(MSest,"GROF","SUGB",exAnte,%1)
   /  p_result(MSest,"GROF","SUGB",ExAnte,"BASM") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e26"></a>
## P_Result (l. 212-216)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_LOSM_SUGB`: P_Result(MSest, "LOSM", "SUGB", exAnte): p_data's BAS scaled with GROF.

```gams
P_Result(MSest,"LOSM","SUGB",exAnte,%1) $ (    P_Result(MSest,"GROF","SUGB",exAnte,%1)
                                                     $   p_data(MSest,"GROF","SUGB","BAS"))
   =  p_data(MSest,"LOSM","SUGB","BAS")
   *  P_Result(MSest,"GROF","SUGB",exAnte,%1)
   /  p_data(MSest,"GROF","SUGB","BAS");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).

<a id="e27"></a>
## P_Result (l. 221-225)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_DOMM_SUGB`: P_Result(MSest, "DOMM", "SUGB", exAnte): the domestic positions' change passed on in full, at least 20% of the value.

```gams
P_Result(MSest,"DOMM","SUGB",exAnte,%1) $  P_Result(MSest,"DOMM","SUGB",exAnte,%1)
   = Max(0.2*P_Result(MSest,"DOMM","SUGB",exAnte,%1),
             P_Result(MSest,"DOMM","SUGB",exAnte,%1)
        + (  SUM(DomPos, P_Result(MSest,DomPos,"SUGB",exAnte,%1))
           - SUM(DomPos, P_Result(MSest,DomPos,"SUGB",exAnte,"Series"))));
```

Departures from CAPRI: the port adds the positions' sum to the value, then subtracts the "series"' (CAPRI subtracts first, the last digit may differ); the domain condition in the caller (final_supports.biof_adjust).

<a id="e28"></a>
## P_Result (l. 230-234)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/adjust_to_biof_supports.py`, `P_Result_LEVL_SUGB`: P_Result(MSest, "SUGB", "LEVL", exAnte): the level times GROF over its "series".

```gams
P_Result(MSest,"SUGB","LEVL",exAnte,%1) $ (    P_Result(MSest,"SUGB","LEVL",exAnte,%1)
                                                $  P_Result(MSest,"GROF","SUGB",exAnte,"series") )
  =   P_Result(MSest,"SUGB","LEVL",ExAnte,%1)
      * P_Result(MSest,"GROF","SUGB",exAnte,%1)
      / P_Result(MSest,"GROF","SUGB",exAnte,"series") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (final_supports.biof_adjust).
