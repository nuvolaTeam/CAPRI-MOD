# captrd/comi_bounds.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/comi_bounds.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 9 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [23-27](#e1) | `V_EstV_fx_quotas` | `capri_mod.pipeline.captrd.equations.comi_bounds.V_EstV_fx_quotas` | ported |
| [32-47](#e2) | `V_EstV_up_LOSF_COMI` | `capri_mod.pipeline.captrd.equations.comi_bounds.V_EstV_up_LOSF_COMI` | ported |
| [50-59](#e3) | `V_EstV_lo_LOSF_COMI` | `capri_mod.pipeline.captrd.equations.comi_bounds.V_EstV_lo_LOSF_COMI` | ported |
| [64-98](#e4) | `V_EstV_PRCM_COMI` | `capri_mod.pipeline.captrd.equations.comi_bounds.V_EstV_PRCM_COMI` | ported |
| [103-119](#e5) | `V_EstV_HCOM_COMI` | `capri_mod.pipeline.captrd.equations.comi_bounds.V_EstV_HCOM_COMI` | ported |
| [126-134](#e6) | `P_DATA` | `capri_mod.pipeline.captrd.equations.comi_bounds.P_DATA_DCOW_COMI` | ported |
| [139-186](#e7) | `V_EstV_COMI` | `capri_mod.pipeline.captrd.equations.comi_bounds.V_EstV_COMI` | departure |
| [252-268](#e8) | `V_EstV_COMI_corridor` | `capri_mod.pipeline.captrd.equations.comi_bounds.V_EstV_COMI_corridor` | ported |
| [273-287](#e9) | `V_EstV_COMI_prev` | `capri_mod.pipeline.captrd.equations.comi_bounds.V_EstV_COMI_prev` | ported |

<a id="e1"></a>
## V_EstV_fx_quotas (l. 23-27)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/comi_bounds.py`, `V_EstV_fx_quotas`: V_EstV.FX of the dairies' milk (PRCM) and human consumption (HCOM) of milk at their quotas (QUTA, QUTB).

```gams
V_EstV.Fx(Rest,"PRCM","COMI",exante) $ (p_result(Rest,"QUTA","COMI",exante,"p_data") $ NUTS0(Rest))
   = p_result(Rest,"QUTA","COMI",exante,"p_data");

V_EstV.Fx(Rest,"HCOM","COMI",exante) $ (p_result(Rest,"QUTB","COMI",exante,"p_data") $ NUTS0(Rest))
  = p_result(Rest,"QUTB","COMI",exante,"p_data");
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e2"></a>
## V_EstV_up_LOSF_COMI (l. 32-47)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/comi_bounds.py`, `V_EstV_up_LOSF_COMI`: V_EstV.UP of milk's losses: at least 2e-8, falling by 2% a year from BAST, else BASM.

```gams
    V_EstV.UP(Rest,"LOSF","COMI",exAnte) $ (  P_DATA(Rest,"LOSF","COMI","nObs")
*                                             avoid interference with specific expert bounds
                                            $ (NOT p_result(Rest,"LOSF","COMI",exante,"expertup") )
*                                             avoid interference with coco supports ex post
                                            $ (NOT p_result(Rest,"LOSF","COMI",exante,"p_data") ))
       = MAX(2.E-8,
             (P_DATA(Rest,"LOSF","COMI","BAST")
             +P_DATA(Rest,"LOSF","COMI","BASM") $ (NOT P_DATA(Rest,"LOSF","COMI","BAST")))*(1-0.02)
*pw080513       Max(.) included to tackle rare case of zero LOSF.COMI expost
*               => assignment is not deactivated by $ (NOT p_result(Rest,"LOSF","COMI",exante,"p_data") )
*               => OrdT(Exante)<OrdT("BAST") => mess for V_EstV.UP and V_EstV.LO
*               NOTE: Symmetric safeguards for PRCM.COMI (etc) are omitted below as the probability
*                     of encountering zero PRCM.COMI (etc) expost is very small
              **MAX(0,(OrdT(Exante)-OrdT("BAST") $ (    P_DATA(Rest,"LOSF","COMI","BAST"))
                                   -OrdT("BAS")  $ (NOT P_DATA(Rest,"LOSF","COMI","BAST")) ))
       )  ;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e3"></a>
## V_EstV_lo_LOSF_COMI (l. 50-59)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/comi_bounds.py`, `V_EstV_lo_LOSF_COMI`: V_EstV.LO of milk's losses: falling by 4% a year from BAST, else BASM.

```gams
    V_EstV.LO(Rest,"LOSF","COMI",exAnte) $ (  P_DATA(Rest,"LOSF","COMI","nObs")
*                                             avoid interference with specific expert bounds
                                            $ (NOT p_result(Rest,"LOSF","COMI",exante,"expertlo") )
*                                             avoid interference with coco supports ex post
                                            $ (NOT p_result(Rest,"LOSF","COMI",exante,"p_data") ))
       =      (P_DATA(Rest,"LOSF","COMI","BAST")
              +P_DATA(Rest,"LOSF","COMI","BASM") $ (NOT P_DATA(Rest,"LOSF","COMI","BAST")))*(1-0.04)
*               Max(.) included to tackle rare case of zero LOSF.COMI expost
              **MAX(0,(OrdT(Exante)-OrdT("BAST") $ (    P_DATA(Rest,"LOSF","COMI","BAST"))
                             -OrdT("BAS")  $ (NOT P_DATA(Rest,"LOSF","COMI","BAST")) ));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e4"></a>
## V_EstV_PRCM_COMI (l. 64-98)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/comi_bounds.py`, `V_EstV_PRCM_COMI`: V_EstV.LO and .UP of the dairies' milk in the Western Balkans, Bulgaria and Romania without a quota: the base plus 30% and 60% of the losses' and feed's decline (2% a year), the upper bound at least the base growing by 4% a year.

```gams
    V_EstV.LO(Rest,"PRCM","COMI",exante) $ (  (NOT p_result(Rest,"QUTA","COMI",exante,"p_data"))
*                                             avoid interference with coco supports ex post
                                            $ (NOT p_result(Rest,"PRCM","COMI",exante,"p_data"))
                                            $ (R_NUTS0_WBA7(Rest) or R_NUTS0_BUR(Rest))
                                            $ P_DATA(Rest,"PRCM","COMI","nObs"))
        = P_DATA(Rest,"PRCM","COMI","BAST")
         +P_DATA(Rest,"PRCM","COMI","BASM") $ (NOT P_DATA(Rest,"PRCM","COMI","BAST"))
         + MAX(2.E-8,
                (P_DATA(Rest,"LOSF","COMI","BAST")+P_DATA(Rest,"FEDM","COMI","BAST"))
               +(P_DATA(Rest,"LOSF","COMI","BASM")+P_DATA(Rest,"FEDM","COMI","BASM"))
                 $ (NOT  (P_DATA(Rest,"LOSF","COMI","BAST")+P_DATA(Rest,"FEDM","COMI","BAST"))))
         * (1.-(1.-0.02)**(ORDT(exante)
                          -ORDT("BAST")  $      (P_DATA(Rest,"LOSF","COMI","BAST")+P_DATA(Rest,"FEDM","COMI","BAST"))
                          -ORDT("BAS") $ (NOT (P_DATA(Rest,"LOSF","COMI","BAST")+P_DATA(Rest,"FEDM","COMI","BAST")))))*0.3;

    V_EstV.UP(Rest,"PRCM","COMI",exante) $ (  (NOT p_result(Rest,"QUTA","COMI",exante,"p_data"))
*                                             avoid interference with coco supports ex post
                                            $ (NOT p_result(Rest,"PRCM","COMI",exante,"p_data"))
                                            $ (R_NUTS0_WBA7(Rest) or R_NUTS0_BUR(Rest))
                                            $ P_DATA(Rest,"PRCM","COMI","nObs"))
        = MAX((P_DATA(Rest,"PRCM","COMI","BAST")
              +P_DATA(Rest,"PRCM","COMI","BASM") $ (NOT P_DATA(Rest,"PRCM","COMI","BAST")))
              + MAX(2.E-8,
                    (P_DATA(Rest,"LOSF","COMI","BAST")+P_DATA(Rest,"FEDM","COMI","BAST"))
                   +(P_DATA(Rest,"LOSF","COMI","BASM")+P_DATA(Rest,"FEDM","COMI","BASM"))
                    $ (NOT  (P_DATA(Rest,"LOSF","COMI","BAST")+P_DATA(Rest,"FEDM","COMI","BAST"))))
              * (1.-(1.-0.02)**(ORDT(exante)
                               -ORDT("BAST")  $      (P_DATA(Rest,"LOSF","COMI","BAST")+P_DATA(Rest,"FEDM","COMI","BAST"))
                               -ORDT("BAS") $ (NOT (P_DATA(Rest,"LOSF","COMI","BAST")+P_DATA(Rest,"FEDM","COMI","BAST")))))*0.6,

              ( P_DATA(Rest,"PRCM","COMI","BAST")
               +P_DATA(Rest,"PRCM","COMI","BASM") $ (NOT P_DATA(Rest,"PRCM","COMI","BAST")))
              * (1.+0.04)**(ORDT(exante)
                           -ORDT("BAST")  $       P_DATA(Rest,"PRCM","COMI","BAST")
                           -ORDT("BAS") $ (NOT  P_DATA(Rest,"PRCM","COMI","BAST"))));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e5"></a>
## V_EstV_HCOM_COMI (l. 103-119)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/comi_bounds.py`, `V_EstV_HCOM_COMI`: V_EstV.LO and .UP of milk's human consumption in the Western Balkans without a quota: 1% a year around BAST, else BASM (at least 2e-8). Returns (lo, up).

```gams
V_EstV.LO(Rest,"HCOM","COMI",exante) $ (      (NOT p_result(Rest,"QUTB","COMI",exante,"p_data"))
                                          $   (NOT p_result(Rest,"HCOM","COMI",exante,"p_data"))
                                          $ R_NUTS0_WBA7(Rest) $ P_DATA(Rest,"HCOM","COMI","BASM"))
   = MAX(2.E-8,
         (P_DATA(Rest,"HCOM","COMI","BAST")
         +P_DATA(Rest,"HCOM","COMI","BASM") $ (NOT P_DATA(Rest,"HCOM","COMI","BAST"))))*(1-0.01)
          **(OrdT(Exante)-OrdT("BAST") $ (    P_DATA(Rest,"HCOM","COMI","BAST"))
                         -OrdT("BAS")  $ (NOT P_DATA(Rest,"HCOM","COMI","BAST")) );

V_EstV.UP(Rest,"HCOM","COMI",exante) $ (      (NOT p_result(Rest,"QUTB","COMI",exante,"p_data"))
                                          $   (NOT p_result(Rest,"HCOM","COMI",exante,"p_data"))
                                          $ R_NUTS0_WBA7(Rest) $ P_DATA(Rest,"HCOM","COMI","BASM"))
   = MAX(2.E-8,
         (P_DATA(Rest,"HCOM","COMI","BAST")
         +P_DATA(Rest,"HCOM","COMI","BASM") $ (NOT P_DATA(Rest,"HCOM","COMI","BAST"))))*(1+0.01)
          **(OrdT(Exante)-OrdT("BAST") $ (    P_DATA(Rest,"HCOM","COMI","BAST"))
                         -OrdT("BAS")  $ (NOT P_DATA(Rest,"HCOM","COMI","BAST")) );
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e6"></a>
## P_DATA (l. 126-134)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/comi_bounds.py`, `P_DATA_DCOW_COMI`: P_DATA(MS, "DCOW", "COMI", stat): the dairy cows' milk yield, the mean of the low- and high-yield cows' weighted by their herds (stat BASM or BAST).

```gams
P_DATA(MS,"DCOW","COMI","BASM") $ (P_DATA(MS,"DCOL","LEVL","BASM") + P_DATA(MS,"DCOH","LEVL","BASM"))
  =   (P_DATA(MS,"DCOL","COMI","BASM") * P_DATA(MS,"DCOL","LEVL","BASM")
       + P_DATA(MS,"DCOH","COMI","BASM")* P_DATA(MS,"DCOH","LEVL","BASM"))
      / (P_DATA(MS,"DCOL","LEVL","BASM") + P_DATA(MS,"DCOH","LEVL","BASM"));

P_DATA(MS,"DCOW","COMI","BAST") $ (P_DATA(MS,"DCOL","LEVL","BAST") + P_DATA(MS,"DCOH","LEVL","BAST"))
  =   (P_DATA(MS,"DCOL","COMI","BAST") * P_DATA(MS,"DCOL","LEVL","BAST")
       + P_DATA(MS,"DCOH","COMI","BAST")* P_DATA(MS,"DCOH","LEVL","BAST"))
      / (P_DATA(MS,"DCOL","LEVL","BAST") + P_DATA(MS,"DCOH","LEVL","BAST"));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e7"></a>
## V_EstV_COMI (l. 139-186)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/comi_bounds.py`, `V_EstV_COMI`: V_EstV.UP and .LO of a milk yield: the region's base (corrected for the member state's step from BASM to BAST) growing by 1.25% (0.25%) a year plus 0.75% of the member state's gap to the reference yield and 0.75% (less 0.25%) for a late last ex-ante year; an expert's bound instead where there is one.

```gams
    V_EstV.UP(Rest,S_ColsEst,"COMI",exAnte) $ ( P_DATA(Rest,S_ColsEst,"COMI","nObs")
*                                             No bounds setting if COCO data are present
*                                             1) Should be ok even if deviating strongly from BASM.
*                                             2) Otherwise nowcasting close to coco data will be inhibited.
                                              $ (NOT P_Result(MS,S_ColsEst,"COMI",Exante,"p_data"))
                                              $ P_DATA(MS,S_ColsEst,"COMI","BASM")
                                              $ PACT_TO_Y(S_ColsEst,"COMI"))
      = [  P_DATA(Rest,S_ColsEst,"COMI","BASM")
*          Correct for a possible jump in the MS data from BASM to BAST:
         * ( P_DATA(MS,S_ColsEst,"COMI","BAST")
           + P_DATA(MS,S_ColsEst,"COMI","BASM") $ (NOT P_DATA(MS,S_ColsEst,"COMI","BAST")))
         /   P_DATA(MS,S_ColsEst,"COMI","BASM")
         * (1 + (0.0125 + 0.0075 * (  p_refMlkYld
                                   -(P_DATA(MS,"DCOW","COMI","BAST")
                                    +P_DATA(MS,"DCOW","COMI","BASM") $ (NOT P_DATA(MS,"DCOW","COMI","BAST")))) / p_refMlkYld
*               add 0.75% for short run projection horizons where wider bounds are less dangerous
                +0.0075*(max(0,OrdT("2050")-OrdT("Lst_exAnte"))/ (OrdT("2050")-OrdT("%lst_dgagri%")) )))
           **(OrdT(Exante)-OrdT("BAST") $ (    P_DATA(MS,"DCOW","COMI","BAST"))
                           -OrdT("BAS")  $ (NOT P_DATA(MS,"DCOW","COMI","BAST")) ) ]
*      Avoid interference with expert bounds here (but release_comi_yields.gms may operate):
       $ (NOT P_Result(Rest,S_ColsEst,"COMI",Exante,"expertup"))
     + P_Result(Rest,S_ColsEst,"COMI",Exante,"expertup")
       $ (    P_Result(Rest,S_ColsEst,"COMI",Exante,"expertup"))
                           ;


    V_EstV.lo(Rest,S_ColsEst,"COMI",exAnte) $ (P_DATA(Rest,S_ColsEst,"COMI","nObs")
*pw unclear purpose of using FULL_MAP_RR for .lo but not for .up: $ (NOT SUM(FULL_MAP_RR(MS,Rest), P_Result(MS,S_ColsEst,"COMI",Exante,"p_data")))
                                              $ (NOT P_Result(MS,S_ColsEst,"COMI",Exante,"p_data"))
                                              $ P_DATA(MS,S_ColsEst,"COMI","BASM")
                                              $ PACT_TO_Y(S_ColsEst,"COMI"))
      =  [  P_DATA(Rest,S_ColsEst,"COMI","BASM")
*          Correct for a possible jump in the MS data from BASM to BAST:
         * ( P_DATA(MS,S_ColsEst,"COMI","BAST")
           + P_DATA(MS,S_ColsEst,"COMI","BASM") $ (NOT P_DATA(MS,S_ColsEst,"COMI","BAST")))
         /   P_DATA(MS,S_ColsEst,"COMI","BASM")
         * (1 + (0.0025 + 0.0075 * (  p_refMlkYld
                                  -(P_DATA(MS,"DCOW","COMI","BAST")
                                   +P_DATA(MS,"DCOW","COMI","BASM") $ (NOT P_DATA(MS,"DCOW","COMI","BAST")))) / p_refMlkYld
*               deduct 0.25% for short run projection horizons where wider bounds are less dangerous
                -0.0025*(max(0,OrdT("2050")-OrdT("Lst_exAnte"))/ (OrdT("2050")-OrdT("%lst_dgagri%")) )))
            **(OrdT(Exante)-OrdT("BAST") $ (    P_DATA(MS,"DCOW","COMI","BAST"))
                           -OrdT("BAS")  $ (NOT P_DATA(MS,"DCOW","COMI","BAST")) ) ]
*      Avoid interference with expert bounds here (but release_comi_yields.gms may operate):
       $ (NOT P_Result(Rest,S_ColsEst,"COMI",Exante,"expertlo"))
     + P_Result(Rest,S_ColsEst,"COMI",Exante,"expertlo")
       $ (    P_Result(Rest,S_ColsEst,"COMI",Exante,"expertlo"))
                           ;
```

Departures from CAPRI: the member state's own bounds of l. 193-229 (SUM(MAP_RR(MS, Rest), 1) GT 1) apply only with NUTS 2 regions in Rest: not at the member state's level, and the regions' estimation has its own; %FixExogenFactGlobiom% is off (l. 232-247); the domain condition in the caller (estimate_bounds._comi).

<a id="e8"></a>
## V_EstV_COMI_corridor (l. 252-268)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/comi_bounds.py`, `V_EstV_COMI_corridor`: V_EstV.LO and .UP of a milk yield whose member-state support is the expert's: within at least 5% (the member state) or 10% (a region) of the support.

```gams
v_estV.LO(Rest,S_ColsEst,"COMI",exAnte) $   (
                                                   SUM(MAP_RR(MS,Rest) $ (  P_Result(MS,S_ColsEst,"COMI",exAnte,"Expert")
                                                                         EQ P_Result(MS,S_ColsEst,"COMI",exAnte,"Support")),1)
                                               $ (  v_estV.LO(Rest,S_ColsEst,"COMI",exAnte)
                                                   NE v_estV.UP(Rest,S_ColsEst,"COMI",exAnte))
                                               $  P_Result(Rest,S_ColsEst,"COMI",exAnte,"Support")
                                               $ p_data(Rest,S_ColsEst,"COMI","nObs") $ PACT_TO_Y(S_ColsEst,"COMI"))
= MIN(v_estV.LO(Rest,S_ColsEst,"COMI",exAnte), (0.9 +.05 $ sameas(Rest,MS))*P_Result(Rest,S_ColsEst,"COMI",exAnte,"Support"));

v_estV.UP(Rest,S_ColsEst,"COMI",exAnte)   $ (
                                                   SUM(MAP_RR(MS,Rest) $ (  P_Result(MS,S_ColsEst,"COMI",exAnte,"Expert")
                                                                         EQ P_Result(MS,S_ColsEst,"COMI",exAnte,"Support")),1)
                                               $ (  v_estV.LO(Rest,S_ColsEst,"COMI",exAnte)
                                                   NE v_estV.UP(Rest,S_ColsEst,"COMI",exAnte))
                                               $  P_Result(Rest,S_ColsEst,"COMI",exAnte,"Support")
                                               $ p_data(Rest,S_ColsEst,"COMI","nObs")  $ PACT_TO_Y(S_ColsEst,"COMI"))
= MAX(v_estV.UP(Rest,S_ColsEst,"COMI",exAnte), (1.1 -.05 $ sameas(Rest,MS))*P_Result(Rest,S_ColsEst,"COMI",exAnte,"Support"));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e9"></a>
## V_EstV_COMI_prev (l. 273-287)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/comi_bounds.py`, `V_EstV_COMI_prev`: V_EstV.LO and .UP of a milk yield from the third ex-ante year: at least the previous ex-ante year's Step3 (the member state's growing by 0.25% a year), the upper bound at least 1.1 x the lower where not fixed.

```gams
V_EstV.lo(Rest,S_ColsEst,"COMI",exAnte) $ (P_DATA(Rest,S_ColsEst,"COMI","nObs")
                                          $ (ORDT(ExAnte) GT (ORDT("fst_exante")+2))
                                          $ (V_EstV.lo(Rest,S_ColsEst,"COMI",exAnte) gt 0)
                                          $ PACT_TO_Y(S_ColsEst,"COMI"))
          = max(sum(Before(exAnte,Years) $ (ordt(years) gt OrdT("Lst_exPostT")),P_Result(Rest,S_ColsEst,"COMI",years, "Step3")
                                                                                *(1+.0025 $ sameas(Rest,MS))**(ordt(exante)-ordt(years))),
                V_EstV.lo(Rest,S_ColsEst,"COMI",exAnte) )
      ;
V_EstV.up(Rest,S_ColsEst,"COMI",exAnte) $ (P_DATA(Rest,S_ColsEst,"COMI","nObs")
                                          $ (ORDT(ExAnte) GT (ORDT("fst_exante")+2))
                                          $ (V_EstV.lo(Rest,S_ColsEst,"COMI",exAnte) gt 0)
                                          $ V_EstV.range(Rest,S_ColsEst,"COMI",exAnte)
                                          $ PACT_TO_Y(S_ColsEst,"COMI"))
          = max(V_EstV.up(Rest,S_ColsEst,"COMI",exAnte),V_EstV.lo(Rest,S_ColsEst,"COMI",exAnte)*1.1)
      ;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).
