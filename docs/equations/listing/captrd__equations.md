# captrd/equations.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/equations.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 47 quoted blocks, 22 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [107-112](#e1) | `AREAB_` | `capri_mod.pipeline.captrd.equations.equations.AREAB_` | ported |
| [116-121](#e2) | `LANDUSEB_` | `capri_mod.pipeline.captrd.equations.equations.LANDUSEB_` | ported |
| [125-133](#e3) | `STRA_` | `capri_mod.pipeline.captrd.equations.equations.STRA_` | ported |
| [141-147](#e4) | `OSET_` | `capri_mod.pipeline.captrd.equations.equations.OSET_` | ported |
| [151-167](#e5) | `GROF_` | `capri_mod.pipeline.captrd.equations.equations.GROF_` | ported |
| [172-176](#e6) | `LABO_` | `capri_mod.pipeline.captrd.equations.equations.LABO_` | ported |
| [182-195](#e7) | `MSGROF_` | `capri_mod.pipeline.captrd.equations.nuts2.MSGROF_` | ported |
| [199-210](#e8) | `MSLEVL_` | `capri_mod.pipeline.captrd.equations.nuts2.MSLEVL_` | ported |
| [218-224](#e9) | `MSLANDUSE_` | `capri_mod.pipeline.captrd.equations.nuts2.MSLANDUSE_` | ported |
| [230-240](#e10) | `MSFEEDI_` | `capri_mod.pipeline.captrd.equations.nuts2.MSFEEDI_` | ported |
| [286-307](#e11) | `MAPR_` | `capri_mod.pipeline.captrd.equations.equations.MAPR_` | ported |
| [311-321](#e12) | `SugaQuot_` | `capri_mod.pipeline.captrd.equations.equations.SugaQuot_` | ported |
| [326-331](#e13) | `SugaMinBiof_` | `capri_mod.pipeline.captrd.equations.equations.SugaMinBiof_` | ported |
| [337-341](#e14) | `MaizMinIndm_` | `capri_mod.pipeline.captrd.equations.equations.MaizMinIndm_` | ported |
| [346-367](#e15) | `MaprByFeed_` | `capri_mod.pipeline.captrd.equations.equations.MaprByFeed_` | ported |
| [373-381](#e16) | `MLKCNT_` | `capri_mod.pipeline.captrd.equations.equations.MLKCNT_` | ported |
| [385-390](#e17) | `EAAG_` | `capri_mod.pipeline.captrd.equations.equations.EAAG_` | ported |
| [394-402](#e18) | `REVE_` | `capri_mod.pipeline.captrd.equations.equations.REVE_` | ported |
| [406-411](#e19) | `UVAD_` | `capri_mod.pipeline.captrd.equations.equations.UVAD_` | ported |
| [415-420](#e20) | `UVADfuel_` | `capri_mod.pipeline.captrd.equations.equations.UVADfuel_` | ported |
| [425-432](#e21) | `EXPE_` | `capri_mod.pipeline.captrd.equations.equations.EXPE_` | ported |
| [437-441](#e22) | `EXPETOT_` | `capri_mod.pipeline.captrd.equations.equations.EXPETOT_` | ported |
| [445-450](#e23) | `FEED_` | `capri_mod.pipeline.captrd.equations.equations.FEED_` | ported |
| [454-458](#e24) | `DDGS_` | `capri_mod.pipeline.captrd.equations.equations.DDGS_` | ported |
| [463-470](#e25) | `BIOF_` | `capri_mod.pipeline.captrd.equations.equations.BIOF_` | ported |
| [474-485](#e26) | `MSlosfFoddo_` | `capri_mod.pipeline.captrd.equations.nuts2.MSlosfFoddo_` | ported |
| [490-495](#e27) | `MSindmMaif_` | `capri_mod.pipeline.captrd.equations.nuts2.MSindmMaif_` | ported |
| [500-508](#e28) | `EFED_` | `capri_mod.pipeline.captrd.equations.nuts2.EFED_` | departure |
| [514-535](#e29) | `REQS_` | `capri_mod.pipeline.captrd.equations.equations.REQS_` | ported |
| [540-544](#e30) | `LU_` | `capri_mod.pipeline.captrd.equations.equations.LU_` | ported |
| [548-555](#e31) | `OYANI_` | `capri_mod.pipeline.captrd.equations.equations.OYANI_` | ported |
| [561-565](#e32) | `SlgwFem_` | `capri_mod.pipeline.captrd.equations.equations.SlgwFem_` | ported |
| [572-582](#e33) | `FinalWgt_` | `capri_mod.pipeline.captrd.equations.equations.FinalWgt_` | ported |
| [587-593](#e34) | `Dailyup_` | `capri_mod.pipeline.captrd.equations.equations.Dailyup_` | ported |
| [599-604](#e35) | `HERD_` | `capri_mod.pipeline.captrd.equations.equations.HERD_` | ported |
| [609-613](#e36) | `SplitFix_` | `capri_mod.pipeline.captrd.equations.equations.SplitFix_` | ported |
| [618-630](#e37) | `SEED_` | `capri_mod.pipeline.captrd.equations.equations.SEED_` | ported |
| [637-670](#e38) | `PosUp_` | `capri_mod.pipeline.captrd.equations.equations.PosUp_` | ported |
| [672-710](#e39) | `PosLo_` | `capri_mod.pipeline.captrd.equations.equations.PosLo_` | ported |
| [715-737](#e40) | `MBAL_` | `capri_mod.pipeline.captrd.equations.equations.MBAL_` | ported |
| [741-746](#e41) | `NUTBAL_` | `capri_mod.pipeline.captrd.equations.equations.NUTBAL_` | ported |
| [751-756](#e42) | `HCOM_` | `capri_mod.pipeline.captrd.equations.equations.HCOM_` | ported |
| [760-766](#e43) | `DOMM_` | `capri_mod.pipeline.captrd.equations.equations.DOMM_` | ported |
| [770-777](#e44) | `NTRD_` | `capri_mod.pipeline.captrd.equations.equations.NTRD_` | ported |
| [781-786](#e45) | `MBALGRP_` | `capri_mod.pipeline.captrd.equations.equations.MBALGRP_` | ported |
| [790-795](#e46) | `GRPLVL_` | `capri_mod.pipeline.captrd.equations.equations.GRPLVL_` | ported |
| [801-875](#e47) | `SSQS_` | `capri_mod.pipeline.captrd.equations.equations.SSQS_` | departure |

<a id="e1"></a>
## AREAB_ (l. 107-112)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `AREAB_`: The arable area: the crop activities' levels with data sum to UAAR.

```gams
   AREAB_(Rest,exAnteY) $ (  ((NOT SAMEAS(rest,"EU000000")) OR (CARD(Rest) EQ 1))
                           $ SUM(S_ColsEst(MCACT),1) ) ..
*
      SUM(MCACT $ p_data(Rest,MCACT,"LEVL","nObs"), V_EstV(Rest,MCACT,"LEVL",exAnteY))
*
      =E= V_EstV(Rest,"UAAR","LEVL",exAnteY);
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e2"></a>
## LANDUSEB_ (l. 116-121)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `LANDUSEB_`: The land use: the land types' levels with data sum to ARTO.

```gams
   LANDUSEB_(Rest,exAnteY) $ (  ((NOT SAMEAS(rest,"EU000000")) OR (CARD(Rest) EQ 1))
                              $ SUM(S_ColsEst(LandUseARTO),1) ) ..
*
      SUM(LandUseARTO $ p_data(Rest,LandUseARTO,"LEVL","nObs"), V_EstV(Rest,LandUseARTO,"LEVL",exAnteY))
*
      =E= V_EstV(Rest,"ARTO","LEVL",exAnteY);
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e3"></a>
## STRA_ (l. 125-133)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `STRA_`: The straw yield: a crop's straw follows its main outputs at the base year's ratio.

```gams
   STRA_(Rest,MCACT,exAnteY) $ (  SUM(PACT_TO_Y(MCACT,O), p_data(Rest,MCACT,O,"BAS"))
                                $ P_DATA(Rest,MCACT,"LEVL","nObs") $ (KeepStrawRelation eq 1)
                                $ P_DATA(Rest,MCACT,"STRA","nObs") $ (KeepStrawRelation eq 1)
                                $ PACT_TO_O(MCACT,"STRA") $ S_ColsEst(MCACT)
                                 ) ..
*
      V_EstV(Rest,MCACT,"STRA",exAnteY) =E=
        SUM(PACT_TO_Y(MCACT,O) $ p_data(Rest,MCACT,O,"BAS"),
           V_EstV(Rest,MCACT,O,exAnteY) * p_data(Rest,MCACT,"STRA","BAS")/p_data(Rest,MCACT,O,"BAS"));
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e4"></a>
## OSET_ (l. 141-147)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `OSET_`: Obligatory set-aside: the arable crops' levels at the set-aside rate give the set-aside areas.

```gams
   OSET_(rEst,exAnteY) $ SUM(MCACT $ (   S_ColsEst(MCACT)
                                       $ p_data(rEst,MCACT,"LEVL","nobs")
                                       $ p_data(rEst,MCact,"SETR",exAnteY)), 1) ..
*
      SUM( arbAct $ p_data(rEst,arbAct,"LEVL","nObs"), V_EstV(rEst,arbAct,"LEVL",exAnteY)
          * 0.01 * p_data(rEst,arbAct,"SETR",exAnteY)/(1.-0.01 * p_data(rEst,arbAct,"SETR",exAnteY)) )
      =E=  SUM(RSET,V_EstV(rEst,RSET,"LEVL",exAnteY));
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e5"></a>
## GROF_ (l. 151-167)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `GROF_`: Gross production: the yields per ha or head times the levels, in 1000 t.

```gams
   GROF_(Rest,S_RowsEst,exAnteY) $ (  p_data(Rest,"GROF",S_RowsEst,"nObs")
                                    $ (NOT GRPR(S_RowsEst))
                                    $ (NOT ROWS_LAB(S_RowsEst))
                                    $  SUM(PACT_TO_IO(MPACT,S_RowsEst),1)
*
*           --- take out equation if MSGROF_ or NT2GROF_ is operating, but there is only
*  WB??         one sub-region with production <=> linear dependencies with MSGROF or NT2GROF equations
*
                                    $ (   (CARD(Rest) eq 1)
                                       or (SUM(Rest1 $ p_data(Rest1,"GROF",S_RowsEst,"nObs"),1 ) ge 1) )
                                   ) ..
*
      SUM(MPACT $ (PACT_TO_IO(MPACT,S_RowsEst) AND p_data(Rest,MPACT,S_RowsEst,"nObs")
         and p_data(Rest,MPACT,"LEVL","nObs")),
         V_EstV(Rest,MPACT,S_RowsEst,exAnteY) * V_EstV(Rest,MPACT,"LEVL",exAnteY)) * 0.001
*
      =E= V_EstV(Rest,"GROF",S_RowsEst,exAnteY);
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e6"></a>
## LABO_ (l. 172-176)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `LABO_`: Labour: the hired and the family labour sum to the total.

```gams
   LABO_(Rest,exAnteY) $ (p_data(Rest,"GROF","LABO","nObs")) ..
*
      V_EstV(Rest,"GROF","LABH",exAnteY) + V_EstV(Rest,"GROF","LABN",exAnteY)
*
      =E= V_EstV(Rest,"GROF","LABO",exAnteY);
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e7"></a>
## MSGROF_ (l. 182-195)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/nuts2.py`, `MSGROF_`: A product's regional gross production adds up to the member state's.

```gams
   MSGROF_(MSEst,S_RowsEst,exAnteY) $ ( SUM( (Rest,MPact) $ (    MAP_RR(MSEst,Rest)
                                                             $ PACT_TO_IO(MPACT,S_RowsEst)
                                                             $ p_data(Rest,MPACT,"LEVL","nObs")
                                                             $ (   V_EstV.LO(Rest,MPACT,S_RowsEst,exAnteY)
                                                                ne V_EstV.UP(Rest,MPACT,S_RowsEst,exAnteY))),1)
                                       $ p_data(MSEst,"GROF",S_RowsEst,"nObs")
                                       $ (NOT SAMEAS(S_RowsEst,"STRA"))
                                       $ (NOT SUM(SAMEAS(FEED,S_RowsEst),1))
                                       $ (NOT GRPR(S_RowsEst))
                                       ) ..
*
      SUM(Rest $ (MAP_RR(MSEst,Rest) and p_data(Rest,"GROF",S_RowsEst,"nObs")),V_EstV(Rest,"GROF",S_RowsEst,exAnteY))
*
      =E= V_EstV(MSEst,"GROF",S_RowsEst,exAnteY);
```

Departures from CAPRI: none; the domain condition (a producing activity's coefficient not fixed in a region, no straw, feed or group) in the caller (estimate_nuts2.residuals).

<a id="e8"></a>
## MSLEVL_ (l. 199-210)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/nuts2.py`, `MSLEVL_`: An activity's regional levels add up to the member state's.

```gams
   MSLEVL_(MSEst,MPACT,exAnteY) $ (  p_data(MSEst,MPACT,"LEVL","nObs") $ (NOT RSET(MPACT))
                                   $ S_ColsEst(MPACT) $ SUM(MAP_RR(MSEst,Rest),1)
*pw                                If we require splitActsHI=splitActsLo through splitfix_ for the NUTS2 problem,
*                                  we have to remove (eg) splitActsLo from MSLEVL_ to avoid infeasibilites due to inaccuracies.
*                                  Aggregation to MS level should still hold for splitActsLo and we test this is est_nuts2_grid.gms.
*                                  The net effect of activating splitfix_ for NUTS2 should be less solution time (and nonsense)
                                   $ (NOT SplitActsLo(MPACT))
                                   ) ..
*
      SUM(Rest $ (MAP_RR(MSEst,Rest) and p_data(Rest,MPACT,"LEVL","nObs")), V_EstV(Rest,MPACT,"Levl",exAnteY))
*
      =E= V_EstV(MSEst,MPACT,"LEVL",exAnteY);
```

Departures from CAPRI: none; the domain condition (not RSET, not SplitActsLo) in the caller (estimate_nuts2.residuals).

<a id="e9"></a>
## MSLANDUSE_ (l. 218-224)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/nuts2.py`, `MSLANDUSE_`: Forest (FORE) or artificial land (ARTIF): the regional levels add up to the member state's.

```gams
   MSLANDUSE_(MSEst,S_ColsEst,exAnteY) $ (    SUM(MAP_RR(MSEst,Rest),1)
                                         $ (SAMEAS(S_ColsEst,"FORE") or SAMEAS(S_ColsEst,"ARTIF") )
                                         $ p_data(MSEst,S_ColsEst,"LEVL","nObs")) ..
*
      SUM(Rest $ (MAP_RR(MSEst,Rest) $ p_data(Rest,S_ColsEst,"LEVL","nObs")), V_EstV(Rest,S_ColsEst,"Levl",exAnteY))
*
      =E= V_EstV(MSEst,S_ColsEst,"LEVL",exAnteY);
```

Departures from CAPRI: none; the domain condition (FORE and ARTIF, the member state's data) in the caller (estimate_nuts2.residuals).

<a id="e10"></a>
## MSFEEDI_ (l. 230-240)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/nuts2.py`, `MSFEEDI_`: A marketable feed's use by an animal activity: the regions' add up to the member state's, each side plus 10 kg a head (the scaling of very small uses).

```gams
   MSFEEDI_(MSEst,MPACT,Feed,exAnteY) $ ( p_data(MSEst,MPACT,Feed,"nObs") and (not FODDI(Feed))
      and (not EX_FEED(MSEst,MPACT,Feed,exAnteY)) and SUM(Rest $ (MAP_RR(MSEst,Rest)
      and p_data(Rest,MPACT,"LEVL","nObs") and p_data(Rest,MPACT,Feed,"nObs")),1)) ..
*
      SUM(Rest $ (MAP_RR(MSEst,Rest) and p_data(Rest,MPACT,"LEVL","nObs") and p_data(Rest,MPACT,Feed,"nObs")),
         V_EstV(Rest,MPACT,"Levl",exAnteY)*V_EstV(Rest,MPACT,Feed,exAnteY)/1000)
*
      + SUM(Rest $ (MAP_RR(MSEst,Rest) and p_data(Rest,MPACT,"LEVL","nObs")),
              V_EstV(Rest,MPACT,"Levl",exAnteY)*10/1000)
*
      =E= V_EstV(MSEst,MPACT,"LEVL",exAnteY)*(V_EstV(MSEst,MPACT,Feed,exAnteY)+10)/1000;
```

Departures from CAPRI: none; the domain condition (not FODDI, not EX_FEED) in the caller (estimate_nuts2.residuals).

<a id="e11"></a>
## MAPR_ (l. 286-307)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `MAPR_`: Secondary products: processing quantities times the processing yields (molasses less the ethanol beets' vinasse).

```gams
   MAPR_(Rest,SECOD   ,exAnteY) $ p_data(Rest,"MAPR",SECOD   ,"nObs")..
*
      V_EstV(Rest,"MAPR",SECOD,exAnteY)

      =E=
*
      SUM(PRCD(SECOD,S_RowsEst) $ (p_data(Rest,"PRCM",S_RowsEst,"nObs") $ p_data(Rest,"PRCY",SECOD,"nObs")),
         V_EstV(Rest,"PRCM",S_RowsEst,exAnteY) * V_EstV(Rest,"PRCY",SECOD,exAnteY))

*      --  for those sugar beet qunatities that end up in Ethanol no molasses s produced but a by product vinasse.
*          Vinasse is similar to molasses but contains only 10% of the energy of molasses
*          => When expressed in molasse  equivalent, ethanol beets produce 90% less by-product than sugar beets
*          => we correct molasses production downward by 90% of the MOLA quantiy that would have been produced if
*             the ethanol beets had been ordinary sugar beets.
*          ethanol beet quantity...
      - (  V_EstV(rest,"BIOF","SUGA",exAntey)
          /V_EstV(Rest,"PRCY","SUGA",exAnteY)
*          ... times processing coefficient that was implicitly included above...
         * V_EstV(Rest,"PRCY","MOLA",exAnteY)
*          ... requiring a 90% downscaling, as ethanol beets only give energy poor vinasses rather than energy rich molasses
         * 0.9) $ (SAMEAS(SECOD,"MOLA") $ (V_EstV.lo(Rest,"PRCY","SUGA",exAnteY) gt eps))
      ;
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e12"></a>
## SugaQuot_ (l. 311-321)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `SugaQuot_`: The sugar quota: the sugar produced at most the quota plus its industrial, biofuel and loss uses.

```gams
   SugaQuot_(Rest,exAnteY) $ (  p_result(Rest,"QUTS","SUGA",exAnteY,"p_data")
                              $ (NOT p_result(Rest,"MAPR","SUGA",exAnteY,"coco") ) )..

      V_EstV(Rest,"MAPR","SUGA",exAnteY)

      =L=   p_result(Rest,"QUTS","SUGA",exAnteY,"p_data")
*           Industrial sugar of various forms is out of quota according to Reg 318/2006, Article 12
          + V_EstV(Rest,"INDM","SUGA",exAnteY)  $ p_data(Rest,"INDM","SUGA","nObs")
          + V_EstV(Rest,"BIOF","SUGA",exAnteY)  $ p_data(Rest,"BIOF","SUGA","nObs")
*           Losses are assumed to be out of quota as well
          + V_EstV(Rest,"LOSM","SUGA",exAnteY)  $ p_data(Rest,"LOSM","SUGA","nObs");
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e13"></a>
## SugaMinBiof_ (l. 326-331)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `SugaMinBiof_`: The sugar produced at least the sugar to biofuels.

```gams
SugaMinBiof_(Rest,exAnteY) $ (  p_data(Rest,"BIOF","SUGA","nObs")
                           $ (NOT p_result(Rest,"MAPR","SUGA",exAnteY,"coco") ) )..

   V_EstV(Rest,"MAPR","SUGA",exAnteY)

   =G= V_EstV(Rest,"BIOF","SUGA",exAnteY) ;
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e14"></a>
## MaizMinIndm_ (l. 337-341)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `MaizMinIndm_`: Maize's industrial use at least its processing input.

```gams
MaizMinIndm_(Rest,exAnteY) $ p_data(Rest,"PRCI","MAIZ","nObs")..

V_EstV(Rest,"INDM","MAIZ",exAnteY)

=G= V_EstV(Rest,"PRCI","MAIZ",exAnteY) ;
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e15"></a>
## MaprByFeed_ (l. 346-367)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `MaprByFeed_`: By-products of the residual imports: in proportion to their primary products' processing and uses, at the base year's ratio.

```gams
   MaprByFeed_(Rest,RESIMP,exAnteY) $ p_data(Rest,"MAPR",RESIMP,"nObs") ..

      V_EstV(Rest,"MAPR",RESIMP,exAnteY)

      =E=
*
*        --- output in the base year
*
      p_data(Rest,"MAPR",RESIMP,"BAS") *
*
*        --- multiplied with changes in producing processing
*
      SUM(RESIMP_T_O(RESIMP,ROWS),
           V_EstV(Rest,"HCOM",ROWS,exAnteY) $ p_data(Rest,"HCOM",ROWS,"nObs")
         + V_EstV(Rest,"PRCM",ROWS,exAnteY) $ p_data(Rest,"PRCM",ROWS,"nObs")
         + V_EstV(Rest,"INDM",ROWS,exAnteY) $ p_data(Rest,"INDM",ROWS,"nObs")
         + V_EstV(Rest,"BIOF",ROWS,exAnteY) $ (p_data(Rest,"BIOF",ROWS,"nObs") and SAMEAS(ROWS,"SUGA")))
       /   SUM(RESIMP_T_O(RESIMP,ROWS),
           p_data(Rest,"HCOM",ROWS,"BAS")
         + p_data(Rest,"PRCM",ROWS,"BAS")
         + p_data(Rest,"INDM",ROWS,"BAS")
         + p_data(Rest,"BIOF",ROWS,"BAS") $ SAMEAS(ROWS,"SUGA"));
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e16"></a>
## MLKCNT_ (l. 373-381)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `MLKCNT_`: The milk contents: the processed milk's content equals the dairy products' content.

```gams
   MLKCNT_(Rest,MLKCNT,exAnteY) $ p_data(Rest,MLKCNT,"MILK","nObs") ..
*
      V_EstV(Rest,"PRCM","MILK",exAnteY)  * V_EstV(Rest,MLKCNT,"MILK",exAnteY)

      =E=

      SUM(MLKSECO $ (p_data(Rest,"MAPR",MLKSECO,"nObs") and p_data(Rest,MLKCNT,MLKSECO,"nObs")),
         (V_EstV(Rest,"MAPR",MLKSECO,exAnteY)-V_EstV(Rest,"PRCM",MLKSECO,exAnteY) $ p_data(Rest,"PRCM",MLKSECO,"nObs"))
         * V_EstV(Rest,MLKCNT,MLKSECO,exAnteY));
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e17"></a>
## EAAG_ (l. 385-390)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `EAAG_`: The revenue per product: the unit value times the production, in million EUR.

```gams
   EAAG_(Rest,S_RowsEst,exAnteY) $ ( p_data(Rest,"EAAG",S_RowsEst,"nObs")
                                   $ p_data(Rest,"UVAG",S_RowsEst,"nObs")
                                   $ p_data(Rest,"GROF",S_RowsEst,"nObs"))..
*
      V_EstV(Rest,"EAAG",S_RowsEst,exAnteY)
      =E= V_EstV(Rest,"UVAG",S_RowsEst,exAnteY) * V_EstV(Rest,"GROF",S_RowsEst,exAnteY) * 0.001;
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e18"></a>
## REVE_ (l. 394-402)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `REVE_`: The revenue per activity: its outputs times their unit values.

```gams
   REVE_(Rest,MPACT,exAnteY) $ ( (V_ESTV.UP(Rest,MPACT,"LEVL",exAnteY) GT 0)
                               $ (V_ESTV.UP(Rest,MPACT,"LEVL",exAnteY) LT inf)
                               $ p_data(Rest,MPACT,"TOOU","nObs")) ..
*
      V_EstV(Rest,MPACT,"TOOU",exAnteY)
      =E= SUM(S_RowsEst $ (  PACT_TO_O(MPACT,S_RowsEst)
                           $ p_data(Rest,MPACT,S_RowsEst,"nObs")
                           $ p_data(Rest,"UVAG",S_RowsEst,"nObs")),
         V_EstV(Rest,MPACT,S_RowsEst,exAnteY) * V_EstV(Rest,"UVAG",S_RowsEst,exAnteY)) * 0.001;
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e19"></a>
## UVAD_ (l. 406-411)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `UVAD_`: The consumer price: the producer price plus the consumer subsidy equivalent.

```gams
   UVAD_(Rest,S_RowsEst,exAnteY)  $ (  p_data(Rest,"CSSP",S_RowsEst,"nObs")
                                     $ p_data(Rest,"UVAD",S_RowsEst,"nObs")
                                     $ p_data(Rest,"UVAG",S_RowsEst,"nObs")) ..
*
      V_EstV(Rest,"UVAD",S_RowsEst,exAnteY)
      =E= V_EstV(Rest,"UVAG",S_RowsEst,exAnteY) + V_EstV(Rest,"CSSP",S_RowsEst,exAnteY);
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e20"></a>
## UVADfuel_ (l. 415-420)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `UVADfuel_`: The consumer price of fuels: the producer price plus the consumer tax.

```gams
   UVADfuel_(Rest,S_RowsEst,exAnteY)  $ (  p_data(Rest,"CTAX",S_RowsEst,"nObs")
                                     $ p_data(Rest,"UVAD",S_RowsEst,"nObs")
                                     $ p_data(Rest,"UVAG",S_RowsEst,"nObs")) ..
*
      V_EstV(Rest,"UVAD",S_RowsEst,exAnteY)
      =E= V_EstV(Rest,"UVAG",S_RowsEst,exAnteY) + V_EstV(Rest,"CTAX",S_RowsEst,exAnteY);
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e21"></a>
## EXPE_ (l. 425-432)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `EXPE_`: The consumer expenditure per product: the consumer price times the consumption per head.

```gams
   EXPE_(Rest,S_RowsEst,exAnteY)  $ (  p_data(Rest,"EXPE",S_RowsEst,"nObs")
                                     $ p_data(Rest,"UVAD",S_RowsEst,"nObs")
                                     $ p_data(Rest,"HCOM",S_RowsEst,"nObs")
                                     $ (NOT SAMEAS(S_RowsEst,"LEVL")) ) ..
*
      V_EstV(Rest,"EXPE",S_RowsEst,exAnteY)
      =E= V_EstV(Rest,"UVAD",S_RowsEst,exAnteY)
        * V_EstV(Rest,"HCOM",S_RowsEst,exAnteY)/p_result(Rest,"Inha","Levl",exAnteY,"p_data") ;
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e22"></a>
## EXPETOT_ (l. 437-441)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `EXPETOT_`: The total consumer expenditure: the sum over the products.

```gams
EXPETOT_(Rest,exAnteY)  $  p_data(Rest,"EXPE","LEVL","nObs") ..

   V_EstV(Rest,"EXPE","LEVL",exAnteY)
   =E= SUM( S_RowsEst $ ( (NOT (SAMEAS(S_RowsEst,"LEVL") or GRPR(S_RowsEst)))
                         $ p_data(Rest,"Expe",S_RowsEst,"nObs")), V_EstV(Rest,"EXPE",S_RowsEst,exAnteY));
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e23"></a>
## FEED_ (l. 445-450)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `FEED_`: A feed aggregate's production: its products' feed use.

```gams
   FEED_(Rest,Feed,exAnteY) $ (  SUM( FEED_TO_O(FEED,S_RowsEst), p_data(rest,"FEDM",S_RowsEst,"nobs"))
                               $ p_data(Rest,"GROF",Feed,"nObs")) ..
*

      V_EstV(Rest,"GROF",Feed,exAnteY) =E= SUM( FEED_TO_O(FEED,S_RowsEst) $ p_data(Rest,"FEDM",S_RowsEst,"nObs"),
      V_EstV(Rest,"FEDM",S_RowsEst,exAnteY));
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e24"></a>
## DDGS_ (l. 454-458)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `DDGS_`: DDGS from the ethanol feedstocks: their biofuel use times the by-product yield.

```gams
   DDGS_(Rest,exAnteY) $ SUM(STOCK_TO_BY(OSECO,"DDGS") $ (p_data(Rest,"BIOF",OSECO,"nObs")*V_EstV.l(Rest,"PRCBY",OSECO,exAnteY)),1) ..
*
     V_EstV(Rest,"MAPR","DDGS",exAnteY) =E= SUM(STOCK_TO_BY(OSECO,"DDGS") $ (p_data(Rest,"BIOF",OSECO,"nObs")
        *V_EstV.l(Rest,"PRCBY",OSECO,exAnteY)),
        V_EstV(Rest,"BIOF",OSECO,exAnteY)*V_EstV(Rest,"PRCBY",OSECO,exAnteY));
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e25"></a>
## BIOF_ (l. 463-470)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `BIOF_`: Biofuel production: from the agricultural feedstocks, plus the non-agricultural and second-generation supply.

```gams
   BIOF_(Rest,SECO_BIOF,exAnteY) $ SUM(STOCK_TO_FUEL(bioStock,SECO_BIOF)
                                       $ (p_data(Rest,"BIOF",bioStock,"nObs")*V_EstV.l(Rest,"PRCB",bioStock,exAnteY)),1) ..
*
      V_EstV(Rest,"MAPR",SECO_BIOF,exAnteY) - V_EstV(Rest,"NAGR",SECO_BIOF,exAnteY)
      - V_EstV(Rest,"SECG",SECO_BIOF,exAnteY)
      =E=  SUM(STOCK_TO_FUEL(bioStock,SECO_BIOF)
         $ (p_data(Rest,"BIOF",bioStock,"nObs")*p_data(Rest,"PRCB",bioStock,"nObs")),
         (V_EstV(Rest,"BIOF",bioStock,exAnteY)*V_EstV(Rest,"PRCB",bioStock,exAnteY)));
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e26"></a>
## MSlosfFoddo_ (l. 474-485)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/nuts2.py`, `MSlosfFoddo_`: A region's fodder losses at the member state's loss rate.

```gams
   MSlosfFoddo_(rEst,FODDO,exAnteY) $ (p_data(rEst,"GROF",FODDO,"nObs") $ (not SAMEAS(FODDO,"STRA")))..
*
      V_EstV(rEst,"LOSF",FODDO,exAnteY)
*
      =E=

     V_EstV(rEst,"GROF",FODDO,exAnteY)
*
*        -- same loss rate as at MS level when working at regional level
*
        * SUM(MSEst $ ESTP(MSEst,"GROF",FODDO,exAnteY),
                            ESTP(MSEST,"LOSF",FODDO,exAnteY)/ESTP(MSEst,"GROF",FODDO,exAnteY)) ;
```

Departures from CAPRI: none; the domain condition (GROF data, not STRA) in the caller (estimate_nuts2.residuals).

<a id="e27"></a>
## MSindmMaif_ (l. 490-495)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/nuts2.py`, `MSindmMaif_`: Green maize's industrial (biogas) use: the regions' adds up to the member state's.

```gams
   MSindmMaif_(MSEst,exAnteY) $ ( SUM(MAP_RR(MSEst,Rest) $ p_data(rEst,"INDM","MAIF","nObs"),1)
                                $ p_data(MSEst,"INDM","MAIF","nObs") ) ..
*
      SUM(MAP_RR(MSEst,Rest) $ p_data(rEst,"INDM","MAIF","nObs"),V_EstV(Rest,"INDM","MAIF",exAnteY))
*
      =E= V_EstV(MSEst,"INDM","MAIF",exAnteY);
```

Departures from CAPRI: none; the domain condition in the caller (estimate_nuts2.residuals).

<a id="e28"></a>
## EFED_ (l. 500-508)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/nuts2.py`, `EFED_`: A region's fodder is fed: its production net of losses and biogas use equals the use of its feeds.

```gams
EFED_(rest,FODDO,exAnteY) $ (  SUM(FEED_TO_O(FEED,FODDO) , p_data(Rest,"GROF",FEED,"nObs")) $(not sum(sameas(Foddo,ex_endofodderUse),1))
                             $ p_data(Rest,"GROF",FODDO,"nObs"))..

  V_EstV(Rest,"GROF",FODDO,exAnteY) - V_EstV(Rest,"LOSF",FODDO,exAnteY) $ p_data(Rest,"LOSF",FODDO,"nObs")

                                    - V_EstV(Rest,"INDM",FODDO,exAnteY) $ p_data(Rest,"INDM",FODDO,"nObs")

     =E= SUM(FEED_TO_O(FEED,FODDO) $ p_data(Rest,"GROF",FEED,"nObs"),
        V_EstV(Rest,"GROF",FEED,exAnteY));
```

Departures from CAPRI: ex_endofodderUse, empty outside the farm types, is not ported; the domain condition in the caller (estimate_nuts2.residuals).

<a id="e29"></a>
## REQS_ (l. 514-535)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `REQS_`: An animal's requirement: the requirement function of its main output, times the feeding efficiency, met by the feeds' contents.

```gams
   REQS_(Rest,MAACT,ReqsT,exAnteY) $ (  (p_data(Rest,MAACT,ReqsT,"Const")  + p_data(Rest,MAACT,ReqsT,"Slope"))
                                      $ S_ColsEst(MAACT)
                                      $ (V_EstV.UP(Rest,MAACT,ReqsT,exAnteY) ne 0)
                                      $ p_data(Rest,MAACT,"LEVL","nObs")) ..
*
*         --- requirement as linear function of main output coefficient, assumming 0.2% t.p. in feeding efficiency
*
      (p_data(Rest,MAACT,ReqsT,"Const")  + p_data(Rest,MAACT,ReqsT,"Slope")
         * SUM(PACT_TO_Y(MAACT,O) $ p_data(Rest,MAACT,O,"nObs"), V_EstV(Rest,MAACT,O,exAnteY)))
         *[ (1/p_globiomTightLink(Rest,MAACT,"FEED","%SelecScen%",exAnteY))
                    $ (    p_globiomTightLink(Rest,MAACT,"FEED","%SelecScen%",exAnteY))
          + (0.998**(OrdT(exAnteY)-OrdT("2000")))
                    $ (NOT p_globiomTightLink(Rest,MAACT,"FEED","%SelecScen%",exAnteY))]

*
         * V_EstV(Rest,MAACT,ReqST,exAnteY)

*
*         ---- deliveries from feed intake
*
      =E= SUM(Feed $ p_data(Rest,MAACT,Feed,"nObs"),
         V_EstV(Rest,MAACT,Feed,exAnteY) * SUM(MAP_RR(MSEst,Rest),p_data(MSEst,ReqsT,Feed,"BASM")));
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e30"></a>
## LU_ (l. 540-544)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `LU_`: The livestock density: the animals' livestock units per ha of UAAR.

```gams
   LU_(Rest,exAnteY) $ SUM(MAACT, p_data(Rest,MAACT,"LEVL","nObs")) ..
*
      V_EstV(Rest,"LU","LEVL",exAnteY) =E=
      SUM(MAACT $ p_data(Rest,MAACT,"LEVL","nObs"), V_EstV(Rest,MAACT,"LEVL",exAnteY)
      * p_LUUnits(MAACT))/V_EstV(Rest,"UAAR","LEVL",exAnteY);
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e31"></a>
## OYANI_ (l. 548-555)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `OYANI_`: Young animals: their production is their use as inputs plus the stock change (not for the calves).

```gams
   OYANI_(Rest,OYANI,exAnteY) $ (  p_data(Rest,"GROF",OYANI,"nObs")
                                 $ ( (NOT SAMEAS(rest,"EU000000")) OR (CARD(Rest) EQ 1) )) ..
*
      V_EstV(Rest,"GROF",OYANI,exAnteY)
      - V_EstV(Rest,"STCM",OYANI,exAnteY) $ ( (NOT SAMEAS(OYANI,"YCAM")) and (NOT SAMEAS(OYANI,"YCAF")) )
*
      =E=  SUM( IYANI $ (O_TO_YANI(OYANI,IYANI) $ p_data(Rest,"GROF",IYANI,"nObs")),
         V_EstV(Rest,"GROF",IYANI,exAnteY));
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e32"></a>
## SlgwFem_ (l. 561-565)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `SlgwFem_`: The slaughter weight of the breeding activities' females: the meat over the young animals bought.

```gams
SlgwFem_(Rest,breedAct,exAnteY)  $ p_data(Rest,breedAct,"SLGW","nObs")..

  V_EstV(Rest,breedAct,"SLGW",exAnteY) *  SUM(PACT_TO_I(breedAct,IYANI),V_EstV(Rest,breedAct,IYANI,exAnteY))

     =E=  SUM(PACT_TO_O(breedAct,MEAT),V_ESTV(Rest,breedAct,MEAT,exAnteY)) *1000;
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e33"></a>
## FinalWgt_ (l. 572-582)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `FinalWgt_`: The final weight: the carcass weight over its share equals the start weight plus the daily gain over the days fed.

```gams
   FinalWgt_(Rest,S_ColsEst,exAnteY) $ ( (V_ESTV.LO(Rest,S_ColsEst,"DAYS",exAnteY) NE V_ESTV.UP(Rest,S_ColsEst,"DAYS",exAnteY))
                                       $ SUM(PACT_TO_Y(S_ColsEst,MEAT),p_data(Rest,"GROF",MEAT,"nObs"))
                                       $ p_carcassShare(S_ColsEst))..
*
        SUM(PACT_TO_Y(S_ColsEst,MEAT),V_ESTV(Rest,S_ColsEst,MEAT,exAnteY)) / p_carcassShare(S_ColsEst)

            =E=   p_startWgt(S_ColsEst)
                + V_ESTV(Rest,S_ColsEst,"DAILY",exAnteY)
                * ( 1. $ P_T_ActAgg(S_ColsEst,"POUL") + 0.001 $ (NOT P_T_ActAgg(S_ColsEst,"POUL")))
                * ( V_ESTV(Rest,S_ColsEst,"DAYS",exAnteY) -  p_data(Rest,S_ColsEst,"EDAYS","BASM"))
                ;
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e34"></a>
## Dailyup_ (l. 587-593)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `Dailyup_`: Bulls' daily gain at most 0.4 kg plus 0.0016 per kg of live weight.

```gams
   Dailyup_(Rest,BULF,exAnteY) $  p_data(Rest,"GROF","BEEF","nObs") ..
*
            V_ESTV(Rest,BULF,"DAILY",exAnteY)/1000
*
            =L= .4 + V_ESTV(Rest,BULF,"BEEF",exAnteY) / p_carcassShare(BULF) * .0016

                ;
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e35"></a>
## HERD_ (l. 599-604)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `HERD_`: The herd: the activity level times the days per year.

```gams
   HERD_(Rest,MAACT,exAnteY) $ ( (V_ESTV.LO(Rest,MAACT,"HERD",exAnteY) NE V_ESTV.UP(Rest,MAACT,"HERD",exAnteY))
                               $ p_data(Rest,MAACT,"HERD","nObs")
                               $ p_data(Rest,MAACT,"LEVL","nObs"))..
*
        V_EstV(Rest,MAACT,"HERD",exAnteY) =E=
                             V_EstV(Rest,MAACT,"LEVL",exAnteY) * V_EstV(Rest,MAACT,"DAYS",exAnteY) /365;
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e36"></a>
## SplitFix_ (l. 609-613)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `SplitFix_`: The split activities: the low variant's level equals its high variants'.

```gams
   SplitFix_(Rest,s_ColsEst,exAnteY) $ ( (V_ESTV.LO(Rest,S_ColsEst,"LEVL",exAnteY) NE V_ESTV.UP(Rest,S_ColsEst,"LEVL",exAnteY))
                                       $ p_data(Rest,s_ColsEst,"LEVL","nObs")
                                       $ SplitActsLo(s_COLSEst))..
*
        V_EstV(Rest,s_ColsEst,"LEVL",exAnteY) =E= SUM(LO_TO_HI(s_COLSEst,SplitActs),V_EstV(Rest,SplitActs,"LEVL",exAnteY));
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e37"></a>
## SEED_ (l. 618-630)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `SEED_`: Seed and on-farm losses keep 5% of production.

```gams
   SEED_(Rest,S_RowsEst,exAnteY) $ (  p_data(Rest,"GROF",S_RowsEst,"nObs")
                                    $ (    p_data(Rest,"SEDM",S_RowsEst,"nObs") or p_data(Rest,"SEDF",S_RowsEst,"nObs")
                                        or p_data(Rest,"LOSF",S_RowsEst,"nObs"))
                                    $ (NOT GRPR(S_RowsEst))
                                    $ ( (NOT SAMEAS(rest,"EU000000")) OR (CARD(Rest) EQ 1) )) ..
*
      V_EstV(Rest,"GROF",S_RowsEst,exAnteY)*0.95 $ p_data(Rest,"GROF",S_RowsEst,"nObs")

      =G=
*
      +V_EstV(Rest,"SEDM",S_RowsEst,exAnteY)  $ p_data(Rest,"SEDM",S_RowsEst,"nObs")
      +V_EstV(Rest,"SEDF",S_RowsEst,exAnteY)  $ p_data(Rest,"SEDF",S_RowsEst,"nObs")
      +V_EstV(Rest,"LOSF",S_RowsEst,exAnteY)  $ (p_data(Rest,"LOSF",S_RowsEst,"nObs") );
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e38"></a>
## PosUp_ (l. 637-670)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `PosUp_`: The seed and loss rates at least 80% of the base year's, less 0.1 (=G=).

```gams
   PosUp_(Rest,S_ColsEst,S_RowsEst,exAnteY) $ (    (   (    p_data(Rest,"GROF",S_RowsEst,"BAS")
                                                        $   (   SAMEAS(S_ColsEst,"SEDM")
                                                             or SAMEAS(S_ColsEst,"SEDF")
                                                             or (    SAMEAS(S_ColsEst,"LOSF")
*pw                                                                  remove lower limit for subsistence cons (may decline quickly):
                                                                  $ (NOT SAMEAS(S_RowsEst,"COMI"))
                                                                  $ (NOT SAMEAS(S_RowsEst,"SGMI"))
*pw                                                                  ... or LOSF.BEEF where we have booked the meat, to be destroyed, of mad cows:
                                                                  $ (NOT SAMEAS(S_RowsEst,"BEEF"))
                                                                )) )
                                                    or (    ( p_data(Rest,"MAPR",S_RowsEst,"BAS")
                                                             +p_data(Rest,"GROF",S_RowsEst,"BAS")
                                                             +p_data(Rest,"IMPT",S_RowsEst,"BAS"))
                                                        $   SAMEAS(S_ColsEst,"LOSM")
                                                        $   (not exanteD(exanteY))                )  )
                                               $   p_data(Rest,S_ColsEst,S_RowsEst,"nObs")
                                               $   (NOT GRPR(S_RowsEst))
                                              ) ..
*
      V_EstV(Rest,S_ColsEst,S_RowsEst,exAnteY)

      =G=
         (  V_EstV(Rest,"GROF",S_RowsEst,exAnteY) $ (    SAMEAS(S_ColsEst,"SEDM") or SAMEAS(S_ColsEst,"SEDF")
                                                      or SAMEAS(S_ColsEst,"LOSF"))
         + (   V_EstV(Rest,"GROF",S_RowsEst,exAnteY) $ p_data(Rest,"GROF",S_RowsEst,"nObs")
         + V_EstV(Rest,"MAPR",S_RowsEst,exAnteY) $ ((NOT p_data(Rest,"GROF",S_RowsEst,"nObs")) $ p_data(Rest,"MAPR",S_RowsEst,"nObs"))
         + V_EstV(Rest,"IMPT",S_RowsEst,exAnteY) $ p_data(Rest,"IMPT",S_RowsEst,"nObs")) $ SAMEAS(S_ColsEst,"LOSM"))

       * p_data(Rest,S_ColsEst,S_RowsEst,"BAS")/
         (  p_data(Rest,"GROF",S_RowsEst,"BAS") $ (SAMEAS(S_ColsEst,"SEDM") or SAMEAS(S_ColsEst,"SEDF") or SAMEAS(S_ColsEst,"LOSF"))

         + ( p_data(Rest,"GROF",S_RowsEst,"BAS") $ p_data(Rest,"GROF",S_RowsEst,"nObs")
             +p_data(Rest,"MAPR",S_RowsEst,"BAS") $ ((NOT p_data(Rest,"GROF",S_RowsEst,"nObs")) $ p_data(Rest,"MAPR",S_RowsEst,"nObs"))
             +p_data(Rest,"IMPT",S_RowsEst,"BAS") $ p_data(Rest,"IMPT",S_RowsEst,"nObs")) $  SAMEAS(S_ColsEst,"LOSM"))  * 0.8 - 0.1;
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e39"></a>
## PosLo_ (l. 672-710)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `PosLo_`: The seed and loss rates at most 120% of the base year's, plus 0.1 (=L=).

```gams
   PosLo_(Rest,S_ColsEst,S_RowsEst,exAnteY) $ (

                             (  (     p_data(Rest,"GROF",S_RowsEst,"BAS")
                                 $   (    SAMEAS(S_ColsEst,"SEDM")
                                       or SAMEAS(S_ColsEst,"SEDF")
                                       or (    SAMEAS(S_ColsEst,"LOSF")
*pw                                           remove upper limit for subsistence cons (may decline quickly):
                                           $ (NOT SAMEAS(S_RowsEst,"COMI"))
                                           $ (NOT SAMEAS(S_RowsEst,"SGMI"))
                                           $ (NOT SAMEAS(S_RowsEst,"BEEF"))
                                           )) )

                             or ( ( p_data(Rest,"MAPR",S_RowsEst,"BAS") $ (NOT p_data(Rest,"GROF",S_RowsEst,"BAS"))
                                  + p_data(Rest,"GROF",S_RowsEst,"BAS")
                                  + p_data(Rest,"IMPT",S_RowsEst,"BAS"))
                                $ SAMEAS(S_ColsEst,"LOSM")
                                $ (not exanteD(exanteY)))
                             )
                          $  p_data(Rest,S_ColsEst,S_RowsEst,"nObs")
                          $  (NOT GRPR(S_RowsEst))
                                     ) ..
*

        V_EstV(Rest,S_ColsEst,S_RowsEst,exAnteY)

              =L=

          (  V_EstV(Rest,"GROF",S_RowsEst,exAnteY) $ (SAMEAS(S_ColsEst,"SEDM") or SAMEAS(S_ColsEst,"SEDF") or SAMEAS(S_ColsEst,"LOSF"))

          + (  V_EstV(Rest,"GROF",S_RowsEst,exAnteY) $ p_data(Rest,"GROF",S_RowsEst,"nObs")
             + V_EstV(Rest,"MAPR",S_RowsEst,exAnteY) $ ((NOT p_data(Rest,"GROF",S_RowsEst,"nObs")) and p_data(Rest,"MAPR",S_RowsEst,"nObs"))
             + V_EstV(Rest,"IMPT",S_RowsEst,exAnteY) $ p_data(Rest,"IMPT",S_RowsEst,"nObs")) $ SAMEAS(S_ColsEst,"LOSM"))

       * p_data(Rest,S_ColsEst,S_RowsEst,"BAS")/
          (  p_data(Rest,"GROF",S_RowsEst,"BAS") $ (SAMEAS(S_ColsEst,"SEDM") or SAMEAS(S_ColsEst,"SEDF") or SAMEAS(S_ColsEst,"LOSF"))

          + ( p_data(Rest,"GROF",S_RowsEst,"BAS") $ p_data(Rest,"GROF",S_RowsEst,"nObs")
             +p_data(Rest,"MAPR",S_RowsEst,"BAS") $ ((NOT p_data(Rest,"GROF",S_RowsEst,"nObs")) and p_data(Rest,"MAPR",S_RowsEst,"nObs"))
             +p_data(Rest,"IMPT",S_RowsEst,"BAS") $  p_data(Rest,"IMPT",S_RowsEst,"nObs")) $ SAMEAS(S_ColsEst,"LOSM"))  * 1.2 + 0.1;
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e40"></a>
## MBAL_ (l. 715-737)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `MBAL_`: The market balance: production (GROF, else MAPR) plus imports equal the uses.

```gams
   MBAL_(Rest,S_RowsEst,exAnteY) $ (  SUM(MrkBalE $ ((NOT SAMEAS(MrkBale,"GROF")) $ (NOT SAMEAS(MrkBale,"MAPR"))),
                                                     p_data(Rest,MrkBalE,S_RowsEst,"nObs"))
                                    $ (NOT GRPR(S_RowsEst)) $ (NOT ReqST(S_RowsEst))
                                    $ ( (NOT SAMEAS(rest,"EU000000")) OR (CARD(Rest) EQ 1) )
                                    ) ..
*
        V_EstV(Rest,"GROF",S_RowsEst,exAnteY) $ p_data(Rest,"GROF",S_RowsEst,"nObs")
       +V_EstV(Rest,"MAPR",S_RowsEst,exAnteY) $ ((NOT p_data(Rest,"GROF",S_RowsEst,"nObs")) and p_data(Rest,"MAPR",S_RowsEst,"nObs"))
       +V_EstV(Rest,"IMPT",S_RowsEst,exAnteY) $ p_data(Rest,"IMPT",S_RowsEst,"nObs")

              =E=
*
        V_EstV(Rest,"FEDM",S_RowsEst,exAnteY)  $ p_data(Rest,"FEDM",S_RowsEst,"nObs")
       +V_EstV(Rest,"SEDM",S_RowsEst,exAnteY)  $ p_data(Rest,"SEDM",S_RowsEst,"nObs")
       +V_EstV(Rest,"SEDF",S_RowsEst,exAnteY)  $ p_data(Rest,"SEDF",S_RowsEst,"nObs")
       +V_EstV(Rest,"INDM",S_RowsEst,exAnteY)  $ p_data(Rest,"INDM",S_RowsEst,"nObs")
       +V_EstV(Rest,"PRCM",S_RowsEst,exAnteY)  $ p_data(Rest,"PRCM",S_RowsEst,"nObs")
       +V_EstV(Rest,"BIOF",S_RowsEst,exAnteY)  $ p_data(Rest,"BIOF",S_RowsEst,"nObs")
       +V_EstV(Rest,"HCOM",S_RowsEst,exAnteY)  $ p_data(Rest,"HCOM",S_RowsEst,"nObs")
       +V_EstV(Rest,"LOSM",S_RowsEst,exAnteY)  $ p_data(Rest,"LOSM",S_RowsEst,"nObs")
       +V_EstV(Rest,"LOSF",S_RowsEst,exAnteY)  $ p_data(Rest,"LOSF",S_RowsEst,"nObs")
       +V_EstV(Rest,"EXPT",S_RowsEst,exAnteY)  $ p_data(Rest,"EXPT",S_RowsEst,"nObs")
       +V_EstV(Rest,"INTP",S_RowsEst,exAnteY)  $ p_data(Rest,"INTP",S_RowsEst,"nObs");
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e41"></a>
## NUTBAL_ (l. 741-746)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `NUTBAL_`: The intake per head of a nutrient: the consumption per head times the contents.

```gams
   NUTBAL_(Rest,NCNC,exAnteY) $ p_data(Rest,NCNC,"INCE","nObs")  ..
*

       V_EstV(Rest,NCNC,"INCE",exAnteY) *365             =E=

        sum (S_RowsEst  $ p_data(Rest,"INHA",S_RowsEst,"nObs"), V_EstV(Rest,"INHA",S_RowsEst,exAnteY) * p_NCNC_CONT(S_RowsEst,NCNC) )  ;
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e42"></a>
## HCOM_ (l. 751-756)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `HCOM_`: Human consumption: the consumption (with the losses of the milk products) at its food share equals the consumption per head times the population.

```gams
   HCOM_(Rest,S_RowsEst,exAnteY) $ (p_data(Rest,"HCOM",S_RowsEst,"nObs") $ p_data(Rest,"Inha",S_RowsEst,"nObs") $ (NOT SAMEAS(S_RowsEst,"LEVL"))) ..

*         V_EstV(Rest,"HCOM",S_RowsEst,exAnteY) * p_data(Rest,"foodSh",S_RowsEst,"BAS")
         (V_EstV(Rest,"HCOM",S_RowsEst,exAnteY) + V_EstV(Rest,"LOSF",S_RowsEst,exAnteY) $ mlkO(s_rowsEst))
         * V_EstV(Rest,"foodSh",S_RowsEst,exAnteY)
            =E= V_EstV(Rest,"Inha",S_RowsEst,exAnteY) * p_result(Rest,"Inha","Levl",exAnteY,"p_data") * 0.001;
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e43"></a>
## DOMM_ (l. 760-766)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `DOMM_`: The domestic use: the sum of its positions.

```gams
DOMM_(Rest,S_RowsEst,exAnteY) $ ( (   p_result(Rest,"DOMM",S_RowsEst,exAnteY,"Support")
                                   or p_data(Rest,"DOMM",S_RowsEst,"nObs")
                                   or SUM(DOMPOS $ (   p_result(Rest,DOMPOS,S_RowsEst,exAnteY,"Support")
                                                    or p_data(Rest,DomPos,S_RowsEst,"nObs") ),1))
                                $ (NOT FUEL_ROWS(S_RowsEst))) ..

      V_EstV(Rest,"DOMM",S_RowsEst,exAnteY) =E= SUM(DOMPOS $ p_data(Rest,DomPos,S_RowsEst,"nObs"), V_EstV(Rest,DOMPOS,S_RowsEst,exAnteY));
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e44"></a>
## NTRD_ (l. 770-777)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `NTRD_`: Net trade: exports less imports.

```gams
NTRD_(Rest,S_RowsEst,exAnteY) $ (  p_result(Rest,"NTRD",S_RowsEst,exAnteY,"Support")
                                 $ (    p_data(Rest,"EXPT",S_RowsEst,"nObs")
                                    or  p_data(Rest,"IMPT",S_RowsEst,"nObs")
                                    )) ..


      V_EstV(Rest,"NTRD",S_RowsEst,exAnteY) =E=  V_EstV(Rest,"EXPT",S_RowsEst,exAnteY)  $ p_data(Rest,"EXPT",S_RowsEst,"nObs")
                                                -V_EstV(Rest,"IMPT",S_RowsEst,exAnteY)  $ p_data(Rest,"IMPT",S_RowsEst,"nObs");
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e45"></a>
## MBALGRP_ (l. 781-786)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `MBALGRP_`: A group's market balance position: the sum of its products'.

```gams
   MBALGRP_(Rest,MrkBaleE,GRPR,exAnteY) $ (  (SUM(Rows $ (ROWS_TO_G(ROWS,GRPR) and p_data(Rest,MrkBaleE,Rows,"nObs")), 1) GT 1)
                                           $ p_data(Rest,MrkBaleE,GRPR,"nObs")
                                           $ ( (NOT SAMEAS(rest,"EU000000")) OR (CARD(Rest) EQ 1) )) ..
*
        V_EstV(Rest,MrkBaleE,GRPR,exAnteY) =E= SUM(Rows $ (ROWS_TO_G(ROWS,GRPR) and p_data(Rest,MrkBaleE,Rows,"nObs")),
                                                                                            V_EstV(rest,MrkBaleE,Rows,exAnteY));
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e46"></a>
## GRPLVL_ (l. 790-795)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `GRPLVL_`: A crop group's level: the sum of its crops'.

```gams
   GRPLVL_(Rest,GRPC,exAnteY) $ (  (SUM(CROPC_TO_G(MCACT,GRPC) $ p_data(Rest,MCACT,"LEVL","nObs"), 1) GT 1)
                                 $ p_data(Rest,GRPC,"LEVL","nObs")
                                 $ ( (NOT SAMEAS(rest,"EU000000")) OR (CARD(Rest) EQ 1) )) ..
*
        V_EstV(Rest,GRPC,"LEVL",exAnteY) =E=
         SUM(CROPC_TO_G(MCACT,GRPC) $ p_data(Rest,MCACT,"LEVL","nObs"), V_EstV(rest,MCACT,"LEVL",exAnteY));
```

Departures from CAPRI: none; the domain condition and the sums' sets in the caller (estimate_ms.residuals).

<a id="e47"></a>
## SSQS_ (l. 801-875)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/equations.py`, `SSQS_`: The estimation's objective: the weighted squared deviations of the estimates from their supports, over their standard errors, times 1000, plus STCM of the young animals pulled to zero; over the same sum at 10% of the supports, plus 1.

```gams
   SCALAR p_weightStdErr /0.005 /;

   SSQS_ ..
*
      SSQ
*
      =E= 10 $ TestFeasible
*
      + (SUM( (rest,S_ColsEst,S_RowsEst,exAnteY)
                      $ ( (V_EstV.lo(rest,S_ColsEst,S_RowsEst,exAnteY) ne V_EstV.up(rest,S_ColsEst,S_RowsEst,exAnteY))
                         $ p_result(rest,S_ColsEst,S_RowsEst,exAnteY,"wVarErr")
                         $ p_result(rest,S_ColsEst,S_RowsEst,exAnteY,"Support")),
*
         SQR( (V_EstV(rest,S_ColsEst,S_RowsEst,exAnteY) - p_result(rest,S_ColsEst,S_RowsEst,exAnteY,"Support"))

         / ( MAX( SQRT( p_result(Rest,S_ColsEst,S_RowsEst,exAnteY,"wVarErr")),
           p_weightStdErr * p_result(rest,S_ColsEst,S_RowsEst,exAnteY,"Support")) + 1.E-5))

         * (
*
*  --- weight for gross production: share of regional activity levels on total activity level
*
      MAX(0.001,(              SUM(PACT_TO_IO(MPACT,S_RowsEst), p_data(rest,MPACT,"LEVL","BASM"))+1.E-5)
                   /SUM(rest1, SUM(PACT_TO_IO(MPACT,S_RowsEst), p_data(Rest1,MPACT,"LEVL","BASM"))+1.E-5))
       $ (  (NOT SUM(SAMEAS(S_ColsEst,MPACT),1)) $ (CARD(Rest) GT 1))
*
*  --- weight of deviations for activity, I/O-coefficients and other activity specific coefficients increases
*  --- with weight of activity on aggregate
*
      + MAX(0.001,(p_data(rest,S_ColsEst,"LEVL","BASM")+1.E-5)/SUM(rest1,(p_data(Rest1,S_ColsEst,"LEVL","BASM")+1.E-5)))
              $ ( SUM(SAMEAS(S_ColsEst,MPACT),1)  $ (CARD(Rest) GT 1))

      + 1 $ (CARD(Rest) EQ 1)

      )) * 1000
*
*  --- pull stcm of oyani to zero
*
      + SUM( (rest,oyani,exAnteY) $ (p_data(Rest,"STCM",OYANI,"nObs") $ exanteT(exAnteY)
                                    $ p_result(Rest,"GROF",OYANI,exAnteY,"support")),
                         SQR( V_EstV(Rest,"STCM",OYANI,exAnteY)
                            / MAX( .05* p_result(Rest,"GROF",OYANI,exAnteY,"support"),1.E-5))) *1000

      ) $ (Not TestFeasible)
*
*           --------- scaling of objective
*

      / (SUM( (rest,S_ColsEst,S_RowsEst,exAnteY)
                     $ (  (V_EstV.lo(rest,S_ColsEst,S_RowsEst,exAnteY) ne V_EstV.up(rest,S_ColsEst,S_RowsEst,exAnteY))
                        $ p_result(rest,S_ColsEst,S_RowsEst,exAnteY,"wVarErr")
                        $ p_result(rest,S_ColsEst,S_RowsEst,exAnteY,"Support")),

         SQR( (0.10*p_result(rest,S_ColsEst,S_RowsEst,exAnteY,"Support"))

                 / ( MAX( SQRT( p_result(Rest,S_ColsEst,S_RowsEst,exAnteY,"wVarErr")),
                             p_weightStdErr * p_result(rest,S_ColsEst,S_RowsEst,exAnteY,"Support")) + 1.E-5))
*
         * (
*
*  --- weight for gross production: share of regional activity levels on total activity level
         MAX(0.001,(           SUM(PACT_TO_IO(MPACT,S_RowsEst), p_data(rest,MPACT,"LEVL","BASM"))+1.E-5)
            /SUM(rest1, SUM(PACT_TO_IO(MPACT,S_RowsEst), p_data(Rest1,MPACT,"LEVL","BASM"))+1.E-5))
*
            $ ( (NOT SUM(SAMEAS(S_ColsEst,MPACT),1)) $ (CARD(Rest) GT 1))
*
*  --- weight of deviations for I/O-coefficients and other activity specific coefficients increases
*  --- with crop share/stocking density, to avoid larger corrections for more important activities
*
         + MAX(0.001,(p_data(rest,S_ColsEst,"LEVL","BASM")+1.E-5)/SUM(rest1,(p_data(Rest1,S_ColsEst,"LEVL","BASM")+1.E-5)))
                 $ ( SUM(SAMEAS(S_ColsEst,MPACT),1)  $ (CARD(Rest) GT 1))

         + 1 $ (CARD(Rest) EQ 1)

         )) +1);
```

Departures from CAPRI: the TestFeasible branch (10 $ TestFeasible, the sums $ (NOT TestFeasible)) is not ported (CAPTRD-MOD has no TestFeasible mode). The domain conditions (lo ne up, wVarErr and Support nonzero; nObs, exanteT and GROF's support for the pull), the sums over the regions and the weights g (PACT_TO_IO's activities or the column's own LEVL BASM share, at least 0.001) in the callers (estimate_ms.objective, estimate_nuts2.objective). The terms may be a generator: each is added as it comes, so V's symbols are taken in the callers' order.
