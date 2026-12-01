# captrd/fix_est.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/fix_est.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 59 quoted blocks, 0 of them equations; 9 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [25-63](#e1) | `V_EstV_IO` | `capri_mod.pipeline.captrd.equations.estimation_bounds.inputs_outputs.V_EstV_IO` | departure |
| [70-74](#e2) | `V_EstV_OYANI_expert` | `capri_mod.pipeline.captrd.equations.estimation_bounds.inputs_outputs.V_EstV_OYANI_expert` | ported |
| [79-86](#e3) | `V_EstV_IYANI_cows` | `capri_mod.pipeline.captrd.equations.estimation_bounds.inputs_outputs.V_EstV_IYANI_cows` | ported |
| [90-96](#e4) | `V_EstV_SLGW` | `capri_mod.pipeline.captrd.equations.estimation_bounds.inputs_outputs.V_EstV_SLGW` | ported |
| [101-111](#e5) | `V_EstV_FEED` | `capri_mod.pipeline.captrd.equations.estimation_bounds.inputs_outputs.V_EstV_FEED` | ported |
| [116-142](#e6) | `V_EstV_FODDI` | `capri_mod.pipeline.captrd.equations.estimation_bounds.inputs_outputs.V_EstV_FODDI` | ported |
| [144-150](#e7) | `V_EstV_ReqsT` | `capri_mod.pipeline.captrd.equations.estimation_bounds.inputs_outputs.V_EstV_ReqsT` | ported |
| [153-155](#e8) | `V_EstV_lo_ReqsTE` | `capri_mod.pipeline.captrd.equations.estimation_bounds.inputs_outputs.V_EstV_lo_ReqsTE` | ported |
| [157-163](#e9) | `V_EstV_lo_CRPR` | `capri_mod.pipeline.captrd.equations.estimation_bounds.inputs_outputs.V_EstV_lo_CRPR` | departure |
| [165-167](#e10) | `V_EstV_up_ReqsTE` | `capri_mod.pipeline.captrd.equations.estimation_bounds.inputs_outputs.V_EstV_up_ReqsTE` | ported |
| [171-191](#e11) | `V_EstV_NoYieldDrop` | `capri_mod.pipeline.captrd.equations.estimation_bounds.inputs_outputs.V_EstV_NoYieldDrop` | ported |
| [206-225](#e12) | `p_data` | `capri_mod.pipeline.captrd.equations.estimation_bounds.yields_prices.p_data_GROF_maxFacPerY` | departure |
| [229-234](#e13) | `V_EstV_up_GROF_maxFac` | `capri_mod.pipeline.captrd.equations.estimation_bounds.yields_prices.V_EstV_up_GROF_maxFac` | ported |
| [238-256](#e14) | `V_EstV_UVAG` | `capri_mod.pipeline.captrd.equations.estimation_bounds.yields_prices.V_EstV_UVAG` | ported |
| [269-279](#e15) | `V_EstV_INHA` | `capri_mod.pipeline.captrd.equations.estimation_bounds.consumption.V_EstV_INHA` | departure |
| [284-292](#e16) | `V_EstV_foodSh` | `capri_mod.pipeline.captrd.equations.estimation_bounds.consumption.V_EstV_foodSh` | ported |
| [300-318](#e17) | `V_EstV_INHA_MEAS_CERE` | `capri_mod.pipeline.captrd.equations.estimation_bounds.consumption.V_EstV_INHA_MEAS_CERE` | ported |
| [322-323](#e18) | `V_EstV_INHA_seco_bioF` | `capri_mod.pipeline.captrd.equations.estimation_bounds.consumption.V_EstV_INHA_seco_bioF` | ported |
| [328-339](#e19) | `V_EstV_HCOM` | `capri_mod.pipeline.captrd.equations.estimation_bounds.consumption.V_EstV_HCOM` | ported |
| [344-381](#e20) | `V_EstV_LEVL_crops` | `capri_mod.pipeline.captrd.equations.estimation_bounds.activity_levels.V_EstV_LEVL_crops` | ported |
| [390-401](#e21) | `V_EstV_lo_GRSACT` | `capri_mod.pipeline.captrd.equations.estimation_bounds.activity_levels.V_EstV_lo_GRSACT` | ported |
| [408-409](#e22) | `V_EstV_lo_MAACT` | `capri_mod.pipeline.captrd.equations.estimation_bounds.activity_levels.V_EstV_lo_MAACT` | ported |
| [413-463](#e23) | `p_data` | `capri_mod.pipeline.captrd.equations.estimation_bounds.activity_levels.p_data_LEVL_facs` | ported |
| [467-482](#e24) | `V_EstV_up_MAACT_LEVL` | `capri_mod.pipeline.captrd.equations.estimation_bounds.activity_levels.V_EstV_up_MAACT_LEVL` | ported |
| [484-507](#e25) | `V_EstV_lo_MAACT_LEVL` | `capri_mod.pipeline.captrd.equations.estimation_bounds.activity_levels.V_EstV_lo_MAACT_LEVL` | ported |
| [512-521](#e26) | `V_EstV_up_TWIN` | `capri_mod.pipeline.captrd.equations.estimation_bounds.activity_levels.V_EstV_up_TWIN` | departure |
| [525-528](#e27) | `V_EstV_up_OOIL` | `capri_mod.pipeline.captrd.equations.estimation_bounds.activity_levels.V_EstV_up_OOIL` | ported |
| [534-538](#e28) | `V_EstV_fx_young_animals` | `capri_mod.pipeline.captrd.equations.estimation_bounds.activity_levels.V_EstV_fx_young_animals` | departure |
| [541](#e29) | `V_EstV_fx_FixYield` | `capri_mod.pipeline.captrd.equations.estimation_bounds.activity_levels.V_EstV_fx_FixYield` | ported |
| [542](#e30) | `V_EstV_fx_DAYS` | `capri_mod.pipeline.captrd.equations.estimation_bounds.activity_levels.V_EstV_fx_DAYS` | ported |
| [547-548](#e31) | `V_EstV_STRA` | `capri_mod.pipeline.captrd.equations.estimation_bounds.activity_levels.V_EstV_STRA` | ported |
| [553-559](#e32) | `V_EstV_up_max_yields` | `capri_mod.pipeline.captrd.equations.estimation_bounds.physical_limits.V_EstV_up_max_yields` | ported |
| [565-567](#e33) | `V_EstV_up_CERE` | `capri_mod.pipeline.captrd.equations.estimation_bounds.physical_limits.V_EstV_up_CERE` | ported |
| [569-584](#e34) | `V_EstV_up_physical` | `capri_mod.pipeline.captrd.equations.estimation_bounds.physical_limits.V_EstV_up_physical` | ported |
| [586-602](#e35) | `V_EstV_up_GRAS` | `capri_mod.pipeline.captrd.equations.estimation_bounds.physical_limits.V_EstV_up_GRAS` | departure |
| [604-646](#e36) | `V_EstV_up_physical` | `capri_mod.pipeline.captrd.equations.estimation_bounds.physical_limits.V_EstV_up_physical` | ported |
| [648-652](#e37) | `V_EstV_lo_max_yields` | `capri_mod.pipeline.captrd.equations.estimation_bounds.physical_limits.V_EstV_lo_max_yields` | ported |
| [655-664](#e38) | `V_EstV_MEAT` | `capri_mod.pipeline.captrd.equations.estimation_bounds.physical_limits.V_EstV_MEAT` | departure |
| [666-672](#e39) | `V_EstV_DAYS` | `capri_mod.pipeline.captrd.equations.estimation_bounds.physical_limits.V_EstV_DAYS` | ported |
| [675-678](#e40) | `V_EstV_reqfcnlim` | `capri_mod.pipeline.captrd.equations.estimation_bounds.physical_limits.V_EstV_reqfcnlim` | ported |
| [679](#e41) | `V_EstV_fx_DAYS` | `capri_mod.pipeline.captrd.equations.estimation_bounds.activity_levels.V_EstV_fx_DAYS` | ported |
| [681-687](#e42) | `V_EstV_MLKSECO` | `capri_mod.pipeline.captrd.equations.estimation_bounds.dairy_processing.V_EstV_MLKSECO` | ported |
| [689-691](#e43) | `V_EstV_fx_MLKCNT` | `capri_mod.pipeline.captrd.equations.estimation_bounds.dairy_processing.V_EstV_fx_MLKCNT` | ported |
| [693-700](#e44) | `V_EstV_PRCY` | `capri_mod.pipeline.captrd.equations.estimation_bounds.dairy_processing.V_EstV_PRCY` | ported |
| [702](#e45) | `V_EstV_fx_PRCY_MILK` | `capri_mod.pipeline.captrd.equations.estimation_bounds.dairy_processing.V_EstV_fx_PRCY_MILK` | ported |
| [704-705](#e46) | `V_EstV_PRCY_MLKSECO` | `capri_mod.pipeline.captrd.equations.estimation_bounds.dairy_processing.V_EstV_PRCY_MLKSECO` | ported |
| [707-711](#e47) | `V_EstV_up_STCM` | `capri_mod.pipeline.captrd.equations.estimation_bounds.dairy_processing.V_EstV_up_STCM` | ported |
| [713-723](#e48) | `V_EstV_lo_MrkBalee` | `capri_mod.pipeline.captrd.equations.estimation_bounds.dairy_processing.V_EstV_lo_MrkBalee` | ported |
| [725](#e49) | `V_EstV_lo_STCM` | `capri_mod.pipeline.captrd.equations.estimation_bounds.dairy_processing.V_EstV_lo_STCM` | ported |
| [727-728](#e50) | `V_EstV_NTRD` | `capri_mod.pipeline.captrd.equations.estimation_bounds.markets_land.V_EstV_NTRD` | ported |
| [730-734](#e51) | `V_EstV_INTP` | `capri_mod.pipeline.captrd.equations.estimation_bounds.markets_land.V_EstV_INTP` | ported |
| [740-756](#e52) | `V_EstV_GROF_labour` | `capri_mod.pipeline.captrd.equations.estimation_bounds.markets_land.V_EstV_GROF_labour` | ported |
| [764-780](#e53) | `V_EstV_expert_corridor` | `capri_mod.pipeline.captrd.equations.estimation_bounds.markets_land.V_EstV_expert_corridor` | ported |
| [785-795](#e54) | `V_EstV_UAAR` | `capri_mod.pipeline.captrd.equations.estimation_bounds.markets_land.V_EstV_UAAR` | ported |
| [805-811](#e55) | `V_EstV_ARTIF` | `capri_mod.pipeline.captrd.equations.estimation_bounds.markets_land.V_EstV_ARTIF` | departure |
| [814-816](#e56) | `V_EstV_fx_land` | `capri_mod.pipeline.captrd.equations.estimation_bounds.markets_land.V_EstV_fx_land` | ported |
| [822](#e57) | `V_EstV_fx_RSET` | `capri_mod.pipeline.captrd.equations.estimation_bounds.markets_land.V_EstV_fx_RSET` | ported |
| [827-834](#e58) | `V_EstV_fx_tiny_support` | `capri_mod.pipeline.captrd.equations.estimation_bounds.markets_land.V_EstV_fx_tiny_support` | ported |
| [849-851](#e59) | `V_EstV_lo_SUGB` | `capri_mod.pipeline.captrd.equations.estimation_bounds.markets_land.V_EstV_lo_SUGB` | ported |

<a id="e1"></a>
## V_EstV_IO (l. 25-63)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/inputs_outputs.py`, `V_EstV_IO`: V_EstV.LO and .UP of an activity's input or output coefficient in the ex-ante years without data: at most 2.5% a year from the base, and at most 30% (10% for YCAM, YCAF and, below, SGMI) up to the last ex-ante year; the second upper limit lifted (+10) for the crops (P_T_ActAgg(., "UAAR")), YCHI and SGMI, the second lower one for YCHI (-1).

```gams
   v_estV.LO(Rest,MPACT,S_RowsEst,ExanteT) $ (    p_data(Rest,MPACT,S_RowsEst,"nObs")
                                             $ (NOT P_Result(Rest,MPACT,S_RowsEst,ExAnte,"coco"))
                                             $ ((p_globiomTightLink(Rest,MPACT,"YILD","%SelecScen%",exanteT)
                                              - p_globiomTightLink(Rest,MPACT,"YILD","%SelecScen%","20%BAS%"))
                                              > -0.025 * (OrdT(exanteT) - OrdT("BAS")))
                                             $ S_ColsEst(MPACT) $ PACT_TO_IO(MPACT,S_RowsEst))
      = (p_data(Rest,MPACT,S_RowsEst,"BAST") + p_data(Rest,MPACT,S_RowsEst,"BASM") $ (not p_data(Rest,MPACT,S_RowsEst,"BAST")))
      * max(0.975**(OrdT(ExanteT)-OrdT("BAST") $ p_data(Rest,MPACT,S_RowsEst,"BAST")
                                - OrdT("BAS") $ (not p_data(Rest,MPACT,S_RowsEst,"BAST"))),
            (1-(.3 - .2 $ (sameas(S_RowsEst,"ycam") or sameas(S_RowsEst,"ycaf") or sameas(S_RowsEst,"sgmi")))
                    *(OrdT(ExanteT)-OrdT("BAST") $ p_data(Rest,MPACT,S_RowsEst,"BAST")
                               - OrdT("BAS") $ (not p_data(Rest,MPACT,S_RowsEst,"BAST")))
                 /(OrdT("Lst_exAnte")-OrdT("BAST") $ p_data(Rest,MPACT,S_RowsEst,"BAST")
                               - OrdT("BAS") $ (not p_data(Rest,MPACT,S_RowsEst,"BAST"))))
*                                              deactivate the second upper bound for young chicken for POUF or HENS
*                                              (produced flexibly by specialised breeders):
                                                -1 $ sameas(s_rowsEst,"YCHI"));
*
   v_estV.UP(Rest,MPACT,S_RowsEst,ExanteT) $ (     p_data(Rest,MPACT,S_RowsEst,"nObs")
                                             $ (NOT P_Result(Rest,MPACT,S_RowsEst,ExAnte,"coco"))
                                             $ ((p_globiomTightLink(Rest,MPACT,"YILD","%SelecScen%",exanteT)
                                              - p_globiomTightLink(Rest,MPACT,"YILD","%SelecScen%","20%BAS%"))
                                              < 0.025 * (OrdT(exanteT) - OrdT("BAS")))
                                             $ S_ColsEst(MPACT) $ PACT_TO_IO(MPACT,S_RowsEst))
      = (p_data(Rest,MPACT,S_RowsEst,"BAST") + p_data(Rest,MPACT,S_RowsEst,"BASM") $ (not p_data(Rest,MPACT,S_RowsEst,"BAST")))
      * min(1.025**(OrdT(ExanteT)-OrdT("BAST") $ p_data(Rest,MPACT,S_RowsEst,"BAST")
                                - OrdT("BAS") $ (not p_data(Rest,MPACT,S_RowsEst,"BAST"))),
            (1+(.3 - .2 $ (sameas(S_RowsEst,"ycam") or sameas(S_RowsEst,"ycaf")))
                *(OrdT(ExanteT)-OrdT("BAST") $ p_data(Rest,MPACT,S_RowsEst,"BAST")
                               - OrdT("BAS") $ (not p_data(Rest,MPACT,S_RowsEst,"BAST")))
                 /(OrdT("Lst_exAnte")-OrdT("BAST") $ p_data(Rest,MPACT,S_RowsEst,"BAST")
                               - OrdT("BAS") $ (not p_data(Rest,MPACT,S_RowsEst,"BAST"))))
*           deactivate the second upper bound for crop yields (treated below)
            +10 $ (  P_T_ActAgg(mPact,"UAAR")
*           and young chicken for POUF or HENS (produced flexibly by specialised breeders):
                  or sameas(s_rowsEst,"YCHI")
*           and sheep milk (no special treatment below like for cow milk):
                  or sameas(s_rowsEst,"SGMI")
            ));
```

Departures from CAPRI: the GLOBIOM yield condition holds (p_globiomTightLink is empty in the reference run: 0 - 0 > -0.025 x the years); the domain condition in the caller (estimate_bounds.bounds).

<a id="e2"></a>
## V_EstV_OYANI_expert (l. 70-74)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/inputs_outputs.py`, `V_EstV_OYANI_expert`: V_EstV.LO and .UP of a young-animal output with an expert level up to 2020: the bounds widened to 50% and 150%.

```gams
v_estV.LO(Rest,MPACT,OYANI,ExanteT) $ (P_Result(Rest,MPACT,"LEVL",ExanteT,"Expert") and (CalYea(ExAnteT) le CalYea("2020")))
  = v_estV.LO(Rest,MPACT,OYANI,ExanteT) *0.5;

v_estV.UP(Rest,MPACT,OYANI,ExanteT) $ (P_Result(Rest,MPACT,"LEVL",ExanteT,"Expert") and (CalYea(ExAnteT) le CalYea("2020")))
  = v_estV.UP(Rest,MPACT,OYANI,ExanteT) *1.5;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e3"></a>
## V_EstV_IYANI_cows (l. 79-86)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/inputs_outputs.py`, `V_EstV_IYANI_cows`: V_EstV.LO and .UP of the cows' young-animal inputs: widened to 90% and 110% (to reduce STCM of YCOW).

```gams
v_estV.LO(Rest,CowsAct,IYANI,ExanteT) $ (  P_Result(Rest,CowsAct,"LEVL",ExanteT,"BASM")
                                        $ (P_Result(Rest,"GROF","ICOW",ExanteT,"BASM")
                                          +P_Result(Rest,"GROF","YCOW",ExanteT,"BASM")))
  = .9*v_estV.LO(Rest,CowsAct,IYANI,ExanteT);
v_estV.UP(Rest,CowsAct,IYANI,ExanteT) $ (  P_Result(Rest,CowsAct,"LEVL",ExanteT,"BASM")
                                        $ (P_Result(Rest,"GROF","ICOW",ExanteT,"BASM")
                                          +P_Result(Rest,"GROF","YCOW",ExanteT,"BASM")))
  = 1.1*v_estV.UP(Rest,CowsAct,IYANI,ExanteT);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e4"></a>
## V_EstV_SLGW (l. 90-96)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/inputs_outputs.py`, `V_EstV_SLGW`: V_EstV.LO and .UP of a breeding activity's slaughter weight: 0.5% a year around the base.

```gams
   v_estV.LO(Rest,breedAct,"SLGW",Exante) $ (    p_data(Rest,breedAct,"SLGW","nObs")
                                             $ (NOT P_Result(Rest,breedAct,"SLGW",ExAnte,"coco")))
      = p_data(Rest,breedAct,"SLGW","BASM")*0.995**(OrdT(Exante)-OrdT("BAS"));
*
   v_estV.UP(Rest,breedAct,"SLGW",Exante) $ (    p_data(Rest,breedAct,"SLGW","nObs")
                                             $ (NOT P_Result(Rest,breedAct,"SLGW",ExAnte,"coco")))
      = p_data(Rest,breedAct,"SLGW","BASM")*1.005**(OrdT(Exante)-OrdT("BAS"));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e5"></a>
## V_EstV_FEED (l. 101-111)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/inputs_outputs.py`, `V_EstV_FEED`: V_EstV.LO and .UP of a marketable feed coefficient: 10% a year around the base, widened by 1% of half the dry matter range.

```gams
   v_estV.LO(Rest,MAACT,Feed,Exante) $ (    p_data(Rest,MAACT,Feed,"nObs")
                                        $ S_ColsEst(MAACT) $ PACT_TO_IO(MAACT,Feed))
      = MAX(0.0,  p_data(Rest,MAACT,Feed,"BASM")
                -(p_data(Rest,MAACT,"DRMN","BASM")-p_data(Rest,MAACT,"DRMX","BASM"))/2*0.01)
      * 0.90**(OrdT(Exante)-OrdT("BAS"));
*
   v_estV.UP(Rest,MAACT,Feed,Exante) $ (    p_data(Rest,MAACT,Feed,"nObs")
                                        $ S_ColsEst(MAACT) $ PACT_TO_IO(MAACT,Feed))
      =    (    p_data(Rest,MAACT,Feed,"BASM")
              +(p_data(Rest,MAACT,"DRMN","BASM")-p_data(Rest,MAACT,"DRMX","BASM"))/2*0.01)
      * 1.10**(OrdT(Exante)-OrdT("BAS"));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e6"></a>
## V_EstV_FODDI (l. 116-142)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/inputs_outputs.py`, `V_EstV_FODDI`: V_EstV.LO and .UP of a non-marketable feed coefficient: 5% a year around the base, the dry matter range as for the feeds, and a safeguard against a large change of the fodder's output in COCO (twice and half the ratio of COCO to BASM, 1 where either is zero, summed over the fodder's outputs).

```gams
   v_estV.LO(Rest,MAACT,FoddI,Exante) $ (  p_data(Rest,MAACT,FoddI,"nObs")
                                         $ S_ColsEst(MAACT) $ PACT_TO_IO(MAACT,FoddI))
      = MAX(0.0, p_data(Rest,MAACT,FoddI,"BASM")
               -(p_data(Rest,MAACT,"DRMN","BASM")-p_data(Rest,MAACT,"DRMX","BASM"))/2*0.01)
      * MIN( 0.95**(OrdT(Exante)-OrdT("BAS")),
*            Safeguard against dramatic decline of related fodder output feed use in COCO
*            that may require a declease in feed coefficients to adjust
             2* SUM(FEED_TO_O(FODDI,FODDO),( P_Result(Rest,"GROF",FoddO,ExAnte,"Coco")
                                           / P_Result(Rest,"GROF",FoddO,ExAnte,"BASM"))
                                          $ (      P_Result(Rest,"GROF",FoddO,ExAnte,"Coco")
                                                 $ P_Result(Rest,"GROF",FoddO,ExAnte,"BASM"))
           + 1                            $ (NOT ( P_Result(Rest,"GROF",FoddO,ExAnte,"Coco")
                                                 $ P_Result(Rest,"GROF",FoddO,ExAnte,"BASM")))));
*
   v_estV.UP(Rest,MAACT,FoddI,Exante) $ (  p_data(Rest,MAACT,FoddI,"nObs")
                                         $ S_ColsEst(MAACT) $ PACT_TO_IO(MAACT,FoddI))
      =    (     p_data(Rest,MAACT,FoddI,"BASM")
               +(p_data(Rest,MAACT,"DRMN","BASM")-p_data(Rest,MAACT,"DRMX","BASM"))/2*0.01)
      * MAX( 1.05**(OrdT(Exante)-OrdT("BAS")),
*            Safeguard against dramatic increase of related fodder output feed use in COCO
*            that may require an increase in feed coefficients to adjust
             .5*SUM(FEED_TO_O(FODDI,FODDO),( P_Result(Rest,"GROF",FoddO,ExAnte,"Coco")
                                           / P_Result(Rest,"GROF",FoddO,ExAnte,"BASM"))
                                          $ (      P_Result(Rest,"GROF",FoddO,ExAnte,"Coco")
                                                 $ P_Result(Rest,"GROF",FoddO,ExAnte,"BASM"))
           + 1                            $ (NOT ( P_Result(Rest,"GROF",FoddO,ExAnte,"Coco")
                                                 $ P_Result(Rest,"GROF",FoddO,ExAnte,"BASM")))));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e7"></a>
## V_EstV_ReqsT (l. 144-150)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/inputs_outputs.py`, `V_EstV_ReqsT`: V_EstV.LO and .UP of a requirement (relative): 50% and 150% of its support. Returns (lo, up).

```gams
   v_estV.LO(Rest,MAACT,ReqsT,ExAnte)  $ ( (p_data(Rest,MAACT,ReqsT,"Const")  + p_data(Rest,MAACT,ReqsT,"Slope"))
                                           $ p_data(Rest,MAACT,"LEVL","nObs"))
         = P_Result(Rest,MAACT,ReqsT,ExAnte,"Support") * 0.5;
*
   v_estV.UP(Rest,MAACT,ReqsT,ExAnte)  $ ((p_data(Rest,MAACT,ReqsT,"Const")  + p_data(Rest,MAACT,ReqsT,"Slope"))
                                           $ p_data(Rest,MAACT,"LEVL","nObs"))
         = P_Result(Rest,MAACT,ReqsT,ExAnte,"Support") * 1.5;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e8"></a>
## V_EstV_lo_ReqsTE (l. 153-155)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/inputs_outputs.py`, `V_EstV_lo_ReqsTE`: V_EstV.LO of an energy requirement (ReqsTE, relative): 98% of its support.

```gams
v_estV.LO(Rest,MAACT,ReqsTE,ExAnte)  $ ((p_data(Rest,MAACT,ReqsTE,"Const")  + p_data(Rest,MAACT,ReqsTE,"Slope"))
                                        $ p_data(Rest,MAACT,"LEVL","nObs"))
      = P_Result(Rest,MAACT,ReqsTE,ExAnte,"Support") * 0.98;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e9"></a>
## V_EstV_lo_CRPR (l. 157-163)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/inputs_outputs.py`, `V_EstV_lo_CRPR`: V_EstV.LO of the crude protein requirement: at least 1.5 x the N excretion over the requirement function (Const + Slope x the main outputs' supports), times the feeding efficiency.

```gams
v_estV.LO(Rest,MAACT,"CRPR",ExAnte)  $ ((p_data(Rest,MAACT,"CRPR","Const")  + p_data(Rest,MAACT,"CRPR","Slope"))
                                         $ p_data(Rest,MAACT,"LEVL","nObs"))
      = MAX(v_estV.LO(Rest,MAACT,"CRPR",ExAnte),
             p_data(Rest,MAACT,"N_EXPT","BASM")*1.5/
            (p_data(Rest,MAACT,"CRPR","Const")  + p_data(Rest,MAACT,"CRPR","Slope")
                       * SUM(PACT_TO_Y(MAACT,O) $ p_data(Rest,MAACT,O,"nObs"), P_Result(Rest,MAACT,O,ExAnte,"Support")))
          * (0.998**(OrdT(exAnte)-OrdT("2000"))));
```

Departures from CAPRI: the bound is left as it is where the requirement function is zero (CAPRI would divide by zero); the domain condition in the caller (estimate_bounds.bounds).

<a id="e10"></a>
## V_EstV_up_ReqsTE (l. 165-167)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/inputs_outputs.py`, `V_EstV_up_ReqsTE`: V_EstV.UP of an energy requirement: its lower bound / 0.98 x 1.02.

```gams
v_estV.UP(Rest,MAACT,ReqsTE,ExAnte)  $ ((p_data(Rest,MAACT,ReqsTE,"Const")  + p_data(Rest,MAACT,ReqsTE,"Slope"))
                                         $ p_data(Rest,MAACT,"LEVL","nObs"))
      = v_estV.LO(Rest,MAACT,ReqsTE,ExAnte)/0.98*1.02;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e11"></a>
## V_EstV_NoYieldDrop (l. 171-191)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/inputs_outputs.py`, `V_EstV_NoYieldDrop`: V_EstV.LO and .UP of a crop yield that may not fall: at least the base growing by 0.25% a year (0.05% for grass), and the previous year's estimate (the base where that year has data); the upper bound at least 1.01 x the lower.

```gams
   v_estV.LO(Rest,NoYieldDrop,S_RowsEst,Exante) $ (    p_data(Rest,NoYieldDrop,S_RowsEst,"nObs")
                                                   $ (NOT P_Result(Rest,NoYieldDrop,S_RowsEst,ExAnte,"coco"))
                                                   $ (NOT p_globiomTightLink(Rest,NoYieldDrop,"YILD","%SelecScen%",exAnte))
                                                   $ S_ColsEst(NoYieldDrop) $ PACT_TO_Y(NoYieldDrop,S_RowsEst))
      = p_data(Rest,NoYieldDrop,S_RowsEst,"BASM")
*                For gras, basically stagnating yields are possible according to statistics in several MS
      * (1.0025 - 0.002 $ DACT_TO_PACT("GRAS",NoYieldDrop) )**(OrdT(Exante)-OrdT("BAS"));

   v_estV.LO(Rest,NoYieldDrop,S_RowsEst,exAnte) $ (    p_data(Rest,NoYieldDrop,S_RowsEst,"nObs")
                                                   $ (NOT P_Result(Rest,NoYieldDrop,S_RowsEst,ExAnte,"coco"))
                                                   $ (NOT p_globiomTightLink(Rest,NoYieldDrop,"YILD","%SelecScen%",exAnte))
                                                   $ S_ColsEst(NoYieldDrop) $ PACT_TO_Y(NoYieldDrop,S_RowsEst))
      = MAX(v_estV.LO(Rest,NoYieldDrop,S_RowsEst,Exante),
           SUM( Before(exAnte,Years),   EstP(Rest,NoYieldDrop,S_RowsEst,Years)      $ (NOT SUM(SAMEAS(Years,exAnteD),1))
                                      + p_data(Rest,NoYieldDrop,S_RowsEst,"BASM")   $      SUM(SAMEAS(Years,exAnteD),1) ));
*
   v_estV.UP(Rest,NoYieldDrop,S_RowsEst,Exante) $ (    p_data(Rest,NoYieldDrop,S_RowsEst,"nObs")
                                                   $ (NOT P_Result(Rest,NoYieldDrop,S_RowsEst,ExAnte,"coco"))
                                                   $ (NOT p_globiomTightLink(Rest,NoYieldDrop,"YILD","%SelecScen%",exAnte))
                                                   $ S_ColsEst(NoYieldDrop) $ PACT_TO_Y(NoYieldDrop,S_RowsEst))
      = MAX(v_estV.LO(Rest,NoYieldDrop,S_RowsEst,exAnte)*1.01,v_estV.UP(Rest,NoYieldDrop,S_RowsEst,Exante));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e12"></a>
## p_data (l. 206-225)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/yields_prices.py`, `p_data_GROF_maxFacPerY`: p_data(Rest, "GROF", PORK / POUF, "maxFacPerY"): the largest yearly growth of pork and poultry production in the EU (1% and 1.5% in the west, 1.5% and 2% in the east; the Netherlands' and Denmark's pork their own).

```gams
   p_data(Rest,"GROF",s_rowsEst,"maxFacPerY") $ ( p_data(Rest,"GROF",s_rowsEst,"nObs")
                                                $ sameas("PORK",s_rowsEst)
                                                $ SUM((CurEUWestAgg,MS_TO_RMSAGG(MSEst,CurEUWestAgg)) $ SAMEAS(Rest,MSEst),1))      = 1.01;
   p_data(Rest,"GROF",s_rowsEst,"maxFacPerY") $ ((SAMEAS(Rest,"NL000000") ) $ sameas("PORK",s_rowsEst))                             = 1.0025;
   p_data(Rest,"GROF",s_rowsEst,"maxFacPerY") $ ((SAMEAS(Rest,"DK000000") ) $ sameas("PORK",s_rowsEst))                             = 1.005;

*         - poultry production in EU15: 1.5% per year
*           (a bit more than for pork becasue dem$ growth is stronger $ manure might be incinerated)
   p_data(Rest,"GROF",s_rowsEst,"maxFacPerY") $ ( p_data(Rest,"GROF",s_rowsEst,"nObs")
                                                $ sameas("POUF",s_rowsEst)
                                                $ SUM((CurEUWestAgg,MS_TO_RMSAGG(MSEst,CurEUWestAgg)) $ SAMEAS(Rest,MSEst),1))      = 1.015;

*         - In EU12 we permit 0.5% more growth compared to EU15
   p_data(Rest,"GROF",s_rowsEst,"maxFacPerY") $ ( p_data(Rest,"GROF",s_rowsEst,"nObs")
                                                $ sameas("PORK",s_rowsEst)
                                                $ SUM((CurEUEastAgg,MS_TO_RMSAGG(MSEst,CurEUEastAgg)) $ SAMEAS(Rest,MSEst),1))      = 1.015;

   p_data(Rest,"GROF",s_rowsEst,"maxFacPerY") $ ( p_data(Rest,"GROF",s_rowsEst,"nObs")
                                                $ sameas("POUF",s_rowsEst)
                                                $ SUM((CurEUEastAgg,MS_TO_RMSAGG(MSEst,CurEUEastAgg)) $ SAMEAS(Rest,MSEst),1))      = 1.02;
```

Departures from CAPRI: the Netherlands' and Denmark's factors are set whatever GROF's data (as coded); none other.

<a id="e13"></a>
## V_EstV_up_GROF_maxFac (l. 229-234)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/yields_prices.py`, `V_EstV_up_GROF_maxFac`: V_EstV.UP of pork's or poultry's production: at most the base growing by maxFacPerY a year.

```gams
V_EstV.UP(Rest,"GROF",s_rowsEst,exAnteT) $ p_data(Rest,"GROF",s_rowsEst,"maxFacPerY")
   = min( V_EstV.UP(Rest,"GROF",s_rowsEst,exAnteT),
         (P_DATA(Rest,"GROF",s_rowsEst,"BAST")
         +P_DATA(Rest,"GROF",s_rowsEst,"BASM") $ (NOT P_DATA(Rest,"GROF",s_rowsEst,"BAST")))
         *p_data(Rest,"GROF",s_rowsEst,"maxFacPerY")**(OrdT(ExanteT)-OrdT("BAST") $ (    P_DATA(Rest,"GROF",s_rowsEst,"BAST"))
                                                                    -OrdT("BAS")  $ (NOT P_DATA(Rest,"GROF",s_rowsEst,"BAST"))));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e14"></a>
## V_EstV_UVAG (l. 238-256)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/yields_prices.py`, `V_EstV_UVAG`: V_EstV.LO and .UP of a producer price: 2% a year around the larger and the smaller of BASM and BAS (5% for OCRO, OANI and MILK).

```gams
   v_estV.UP(Rest,"UVAG",S_RowsEst,Exante) $ (p_data(Rest,"UVAG",S_RowsEst,"nObs") $ (NOT GRPR(S_RowsEst)) $ (not sameas(s_rowsEst,"milk"))
                                               $ (NOT P_Result(Rest,"UVAG",S_RowsEst,ExAnte,"coco")) $ NUTS0(Rest))
        = MAX(p_data(Rest,"UVAG",S_RowsEst,"BASM"),p_data(Rest,"UVAG",S_RowsEst,"BAS")) * 1.02**(OrdT(Exante)-OrdT("BAS")) ;

   v_estV.LO(Rest,"UVAG",S_RowsEst,Exante) $ (p_data(Rest,"UVAG",S_RowsEst,"nObs") $ (NOT GRPR(S_RowsEst)) $ (not sameas(s_rowsEst,"milk"))
                                               $ (NOT P_Result(Rest,"UVAG",S_RowsEst,ExAnte,"coco")) $ NUTS0(Rest))
        = MIN(p_data(Rest,"UVAG",S_RowsEst,"BASM"),p_data(Rest,"UVAG",S_RowsEst,"BAS")) * 0.98**(OrdT(Exante)-OrdT("BAS")) ;
*
*  --- more drastic changes (+/- 5 % per annum) allowed for prices of the residual categories "other crops/animals" and "MILK" (indirectly constrained)
*
   v_estV.UP(Rest,"UVAG",s_rowsEst,Exante) $ (p_data(Rest,"UVAG",s_rowsEst,"nObs")
                                               $ (sameas(s_rowsEst,"OCRO") or sameas(s_rowsEst,"OANI") or sameas(s_rowsEst,"milk"))
                                               $ (NOT P_Result(Rest,"UVAG",s_rowsEst,ExAnte,"coco")) $ NUTS0(Rest))
        = MAX(p_data(Rest,"UVAG",s_rowsEst,"BASM"),p_data(Rest,"UVAG",s_rowsEst,"BAS")) * 1.05**(OrdT(Exante)-OrdT("BAS")) ;

   v_estV.LO(Rest,"UVAG",s_rowsEst,Exante) $ (p_data(Rest,"UVAG",s_rowsEst,"nObs")
                                               $ (sameas(s_rowsEst,"OCRO") or sameas(s_rowsEst,"OANI") or sameas(s_rowsEst,"milk"))
                                               $ (NOT P_Result(Rest,"UVAG",s_rowsEst,ExAnte,"coco")) $ NUTS0(Rest))
        = MIN(p_data(Rest,"UVAG",s_rowsEst,"BASM"),p_data(Rest,"UVAG",s_rowsEst,"BAS")) * 0.95**(OrdT(Exante)-OrdT("BAS")) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e15"></a>
## V_EstV_INHA (l. 269-279)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/consumption.py`, `V_EstV_INHA`: V_EstV.LO and .UP of a food intake: 2% a year around BAST, else BASM.

```gams
   v_estV.LO(Rest,"INHA",S_RowsEst,ExanteT) $ (p_data(Rest,"INHA",S_RowsEst,"nObs") $ (NOT GRPR(S_RowsEst))
                                               $(NOT p_globiomTightLink(Rest,"INHA",S_RowsEst,"%SelecScen%",ExanteT))
                                               $ (NOT P_Result(Rest,"INHA",S_RowsEst,ExanteT,"coco")) $ NUTS0(Rest))
        = p_data(Rest,"INHA",S_RowsEst,"BAST") * 0.98**(OrdT(ExanteT)-OrdT("BAST")) $ (    p_data(Rest,"INHA",S_RowsEst,"BAST") )
        + p_data(Rest,"INHA",S_RowsEst,"BASM") * 0.98**(OrdT(ExanteT)-OrdT("BAS"))  $ (not p_data(Rest,"INHA",S_RowsEst,"BAST") );
*
   v_estV.UP(Rest,"INHA",S_RowsEst,ExanteT) $ (p_data(Rest,"INHA",S_RowsEst,"nObs") $ (NOT GRPR(S_RowsEst))
                                               $(NOT p_globiomTightLink(Rest,"INHA",S_RowsEst,"%SelecScen%",ExanteT))
                                               $ (NOT P_Result(Rest,"INHA",S_RowsEst,ExanteT,"coco")) $ NUTS0(Rest))
        = p_data(Rest,"INHA",S_RowsEst,"BAST") * 1.02**(OrdT(ExanteT)-OrdT("BAST")) $ (    p_data(Rest,"INHA",S_RowsEst,"BAST") )
        + p_data(Rest,"INHA",S_RowsEst,"BASM") * 1.02**(OrdT(ExanteT)-OrdT("BAS"))  $ (not p_data(Rest,"INHA",S_RowsEst,"BAST") );
```

Departures from CAPRI: FIX-11 by default (above; as_coded True reproduces GAMS's reading); p_globiomTightLink is empty (l. 261-264 sets nothing); the domain condition in the caller (estimate_bounds.bounds).

<a id="e16"></a>
## V_EstV_foodSh (l. 284-292)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/consumption.py`, `V_EstV_foodSh`: V_EstV.LO and .UP of a food share: 0.2% a year around BAST, else BASM.

```gams
   v_estV.LO(Rest,"foodSh",S_RowsEst,ExanteT) $ (p_data(Rest,"foodSh",S_RowsEst,"nObs")
                                               $ (NOT P_Result(Rest,"foodSh",S_RowsEst,ExanteT,"coco")) $ NUTS0(Rest))
        = (p_data(Rest,"foodSh",S_RowsEst,"BAST") * 0.998**(OrdT(ExanteT)-OrdT("BAST"))) $ (    p_data(Rest,"foodSh",S_RowsEst,"BAST") )
        + (p_data(Rest,"foodSh",S_RowsEst,"BASM") * 0.998**(OrdT(ExanteT)-OrdT("BAS")) ) $ (not p_data(Rest,"foodSh",S_RowsEst,"BAST") );
*
   v_estV.UP(Rest,"foodSh",S_RowsEst,ExanteT) $ (p_data(Rest,"foodSh",S_RowsEst,"nObs")
                                               $ (NOT P_Result(Rest,"foodSh",S_RowsEst,ExanteT,"coco")) $ NUTS0(Rest))
        = (p_data(Rest,"foodSh",S_RowsEst,"BAST") * 1.002**(OrdT(ExanteT)-OrdT("BAST"))) $ (    p_data(Rest,"foodSh",S_RowsEst,"BAST") )
        + (p_data(Rest,"foodSh",S_RowsEst,"BASM") * 1.002**(OrdT(ExanteT)-OrdT("BAS")) ) $ (not p_data(Rest,"foodSh",S_RowsEst,"BAST") );
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e17"></a>
## V_EstV_INHA_MEAS_CERE (l. 300-318)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/consumption.py`, `V_EstV_INHA_MEAS_CERE`: V_EstV.LO and .UP of the food intake of meats (1% a year) and cereals (0.6% a year).

```gams
   v_estV.UP(Rest,"INHA","MEAS",Exante) $ (p_data(Rest,"INHA","MEAS","nObs")
                                               $(NOT p_globiomTightLink(Rest,"INHA","MEAS","%SelecScen%",Exante))
                                               $ (NOT P_Result(Rest,"HCOM","MEAS",ExAnte,"coco")) $ NUTS0(Rest))
        = p_data(Rest,"INHA","MEAS","BASM") * 1.01**(OrdT(Exante)-OrdT("BAS"));

   v_estV.LO(Rest,"INHA","MEAS",Exante) $ (p_data(Rest,"INHA","MEAS","nObs")
                                               $(NOT p_globiomTightLink(Rest,"INHA","MEAS","%SelecScen%",Exante))
                                               $ (NOT P_Result(Rest,"HCOM","MEAS",ExAnte,"coco")) $ NUTS0(Rest))
        = p_data(Rest,"INHA","MEAS","BASM") * 0.99**(OrdT(Exante)-OrdT("BAS"));
*
   v_estV.UP(Rest,"INHA","CERE",Exante) $ (p_data(Rest,"INHA","CERE","nObs")
                                               $(NOT p_globiomTightLink(Rest,"INHA","CERE","%SelecScen%",Exante))
                                               $ (NOT P_Result(Rest,"HCOM","CERE",ExAnte,"coco")) $ NUTS0(Rest))
        = p_data(Rest,"INHA","CERE","BASM") * 1.006**(OrdT(Exante)-OrdT("BAS"));

   v_estV.LO(Rest,"INHA","CERE",Exante) $ (p_data(Rest,"INHA","CERE","nObs")
                                               $(NOT p_globiomTightLink(Rest,"INHA","CERE","%SelecScen%",Exante))
                                               $ (NOT P_Result(Rest,"HCOM","CERE",ExAnte,"coco")) $ NUTS0(Rest))
        = p_data(Rest,"INHA","CERE","BASM") * 0.994**(OrdT(Exante)-OrdT("BAS"));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e18"></a>
## V_EstV_INHA_seco_bioF (l. 322-323)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/consumption.py`, `V_EstV_INHA_seco_bioF`: V_EstV.LO and .UP of the food intake of the biofuels' secondary products: free above zero. Returns (lo, up).

```gams
v_estV.UP(Rest,"INHA",seco_bioF,Exante) $ (p_data(Rest,"INHA",seco_bioF,"nObs") $ NUTS0(Rest)) = +inf;
v_estV.LO(Rest,"INHA",seco_bioF,Exante) $ (p_data(Rest,"INHA",seco_bioF,"nObs") $ NUTS0(Rest) ) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e19"></a>
## V_EstV_HCOM (l. 328-339)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/consumption.py`, `V_EstV_HCOM`: V_EstV.UP and .LO of human consumption from the food intake's bounds and the population, and DOMM's upper bound at least HCOM's (and 1e9).

```gams
   v_estV.UP(Rest,"HCOM",S_RowsEst,Exante) $ (p_data(Rest,"INHA",S_RowsEst,"nObs") $ NUTS0(Rest)
                                               $(NOT p_globiomTightLink(Rest,"INHA",S_RowsEst,"%SelecScen%",Exante)))

      = v_estV.UP(Rest,"INHA",S_RowsEst,Exante) * p_result(Rest,"INHA","LEVL",ExAnte,"p_data")  * 0.001 * 1000.;
*
*      prevent that HCOM is indirectly bounded upwards (perhaps to zero)
   v_estV.UP(Rest,"DOMM",S_RowsEst,Exante) $ (p_data(Rest,"INHA",S_RowsEst,"nObs") $ NUTS0(Rest))
      = MAX(v_estV.UP(Rest,"HCOM",S_RowsEst,Exante),1.E+9);

   v_estV.LO(Rest,"HCOM",S_RowsEst,Exante) $ (p_data(Rest,"INHA",S_RowsEst,"nObs") $ NUTS0(Rest)
                                               $(NOT p_globiomTightLink(Rest,"INHA",S_RowsEst,"%SelecScen%",Exante)))
      = v_estV.LO(Rest,"INHA",S_RowsEst,Exante) * p_result(Rest,"INHA","LEVL",ExAnte,"p_data") * 0.001 / 1000.;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e20"></a>
## V_EstV_LEVL_crops (l. 344-381)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/activity_levels.py`, `V_EstV_LEVL_crops`: V_EstV.LO and .UP of a crop's or crop group's area: the base plus and minus a deviation that grows with the years (at least 20% of the span) and falls with the crop's share of the land.

```gams
v_estV.UP(Rest,S_ColsEst,"LEVL",ExAnte) $ (    ((p_data(Rest,"UAAR","LEVL","BASM")
                                                -p_data(Rest,"GRAS","LEVL","BASM")
                                                   $ (NOT (   SAMEAS(S_ColsEst,"GRAE")
                                                           or SAMEAS(S_ColsEst,"GRAI")))) GT 0)
                                           $ (SUM(SAMEAS(CACT,S_ColsEst),1) or GRPC(S_ColsEst))
                                           $ (NOT P_Result(Rest,S_ColsEst,"LEVL",ExAnte,"coco"))
                                           $ p_data(Rest,S_ColsEst,"Levl","nObs"))
    = MAX(p_data(Rest,S_ColsEst,"LEVL","BASM")+0.1,
            p_data(Rest,S_ColsEst,"LEVL","BASM")
          +(  p_data(Rest,S_ColsEst,"LEVL","BASM")
            /(p_data(Rest,"UAAR","LEVL","BASM")
            -p_data(Rest,"GRAS","LEVL","BASM") $ (NOT (   SAMEAS(S_ColsEst,"GRAE")
                                                       or SAMEAS(S_ColsEst,"GRAI")))))**0.25/4
          *(p_data(Rest,"UAAR","LEVL","BASM")
           -p_data(Rest,"GRAS","LEVL","BASM") $ (NOT (    SAMEAS(S_ColsEst,"GRAE")
                                                      or SAMEAS(S_ColsEst,"GRAI"))))
          * MAX(0.2, (MAX(OrdT("BAS")+1,OrdT(ExAnte)) - OrdT("BAS"))
                    /(OrdT("lst_exAnte")-OrdT("BAS"))));

v_estV.lo(Rest,S_ColsEst,"LEVL",ExAnte) $ (    ((p_data(Rest,"UAAR","LEVL","BASM")
                                                -p_data(Rest,"GRAS","LEVL","BASM")
                                                   $ (NOT (   SAMEAS(S_ColsEst,"GRAE")
                                                           or SAMEAS(S_ColsEst,"GRAI")))) GT 0)
                                           $ (SUM(SAMEAS(CACT,S_ColsEst),1) or GRPC(S_ColsEst))
                                           $ (NOT P_Result(Rest,S_ColsEst,"LEVL",ExAnte,"coco"))
                                           $ p_data(Rest,S_ColsEst,"Levl","nObs")
                                           )
    = MAX(1.E-5,
            p_data(Rest,S_ColsEst,"LEVL","BASM")
          -(  p_data(Rest,S_ColsEst,"LEVL","BASM")
            /(p_data(Rest,"UAAR","LEVL","BASM")
            -p_data(Rest,"GRAS","LEVL","BASM") $ (NOT (   SAMEAS(S_ColsEst,"GRAE")
                                                       or SAMEAS(S_ColsEst,"GRAI")))))**0.25/4
          *(p_data(Rest,"UAAR","LEVL","BASM")
           -p_data(Rest,"GRAS","LEVL","BASM") $ (NOT (    SAMEAS(S_ColsEst,"GRAE")
                                                      or SAMEAS(S_ColsEst,"GRAI"))))
          * MAX(0.2, (MAX(OrdT("BAS")+1,OrdT(ExAnte)) - OrdT("BAS"))
                    /(OrdT("lst_exAnte")-OrdT("BAS"))));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e21"></a>
## V_EstV_lo_GRSACT (l. 390-401)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/activity_levels.py`, `V_EstV_lo_GRSACT`: V_EstV.LO of permanent grassland in the EU: at least 98% of BAST, else of BASM.

```gams
   v_estV.LO(Rest,GRSACT,"LEVL",ExAnte) $ ( MAP_RR("EU028000",Rest)
                                          $ (NOT P_Result(Rest,GRSACT,"LEVL",ExAnte,"coco"))
                                          $ p_data(Rest,GRSACT,"Levl","nObs")

*                                   set it for years before 2015 too (before the policy applies),
*                                   to avoid bumps in projected trends...
*                                          $ (ExAnte.val lt 2015)
                                          )

      = MAX(v_estV.LO(Rest,GRSACT,"LEVL",ExAnte),
            p_data(Rest,GRSACT,"LEVL","BAST")*0.98
           +p_data(Rest,GRSACT,"LEVL","BASM")*0.98 $ (not p_data(Rest,GRSACT,"LEVL","BAST")) );
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e22"></a>
## V_EstV_lo_MAACT (l. 408-409)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/activity_levels.py`, `V_EstV_lo_MAACT`: V_EstV.LO of an animal activity's herd: 20% of its base.

```gams
v_estV.LO(Rest,MAACT,"LEVL",ExAnte) $ p_data(Rest,MAACT,"LEVL","BASM")
   = p_data(Rest,MAACT,"LEVL","BASM")*0.2;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e23"></a>
## p_data (l. 413-463)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/activity_levels.py`, `p_data_LEVL_facs`: p_data(Rest, MAACT, "LEVL", "minFacPerY" / "maxFacPerY" / "minFacTot" / "maxFacTot"): the herds' yearly and total change, 0.9-1.05 a year and 0.2-4 in all; the pigs' and poultry's own in the EU (the Netherlands' and Denmark's pigs their own).

```gams
   p_data(Rest,MAACT,"LEVL","minFacPerY") $ ((NOT P_Result(Rest,MAACT,"LEVL",ExAnte,"coco")) $ p_data(Rest,MAACT,"LEVL","nObs"))= .9;
   p_data(Rest,MAACT,"LEVL","maxFacPerY") $ ((NOT P_Result(Rest,MAACT,"LEVL",ExAnte,"coco")) $ p_data(Rest,MAACT,"LEVL","nObs"))= 1.05;

*         - more restrictive bounds for PIGF in EU15 (tailored to UK, but very strong decline is also nonsence elewhere):

   p_data(Rest,"PIGF","LEVL","minFacPerY") $ ( p_data(Rest,"PIGF","LEVL","nObs")
                                             $ SUM((CurEUWestAgg,MS_TO_RMSAGG(MSEst,CurEUWestAgg)) $ SAMEAS(Rest,MSEst),1))      = .98;

*pw       - only moderate increase of pork $ poultry production in EU15 allowed due to
*           cross-compliance (Water $ nitrate directive)
*
   p_data(Rest,"PIGF","LEVL","maxFacPerY") $ ( p_data(Rest,"PIGF","LEVL","nObs")
                                             $ SUM((CurEUWestAgg,MS_TO_RMSAGG(MSEst,CurEUWestAgg)) $ SAMEAS(Rest,MSEst),1))      = 1.01;
   p_data(Rest,"PIGF","LEVL","maxFacPerY") $ (SAMEAS(Rest,"NL000000") )                                                          = 1.0025;
   p_data(Rest,"PIGF","LEVL","maxFacPerY") $ (SAMEAS(Rest,"DK000000") )                                                          = 1.005;

*         - poultry production in EU15: 1.5% per year
*           (a bit more than for pork becasue dem$ growth is stronger $ manure might be incinerated)
   p_data(Rest,"POUF","LEVL","maxFacPerY") $ ( p_data(Rest,"POUF","LEVL","nObs")
                                             $ SUM((CurEUWestAgg,MS_TO_RMSAGG(MSEst,CurEUWestAgg)) $ SAMEAS(Rest,MSEst),1))      = 1.015;

*         - In EU12 we permit 0.5% more growth compared to EU15
   p_data(Rest,"PIGF","LEVL","maxFacPerY") $ ( p_data(Rest,"PIGF","LEVL","nObs")
                                             $ SUM((CurEUEastAgg,MS_TO_RMSAGG(MSEst,CurEUEastAgg)) $ SAMEAS(Rest,MSEst),1))       = 1.015;

   p_data(Rest,"POUF","LEVL","maxFacPerY") $ ( p_data(Rest,"POUF","LEVL","nObs")
                                             $ SUM((CurEUEastAgg,MS_TO_RMSAGG(MSEst,CurEUEastAgg)) $ SAMEAS(Rest,MSEst),1))       = 1.02;

*
*      -- constrain total relative changes relative to BASM or BAST
*
   p_data(Rest,MAACT,"LEVL","minFacTot") $ ((NOT P_Result(Rest,MAACT,"LEVL",ExAnte,"coco")) $ p_data(Rest,MAACT,"LEVL","nObs"))= .2;
   p_data(Rest,MAACT,"LEVL","maxFacTot") $ ((NOT P_Result(Rest,MAACT,"LEVL",ExAnte,"coco")) $ p_data(Rest,MAACT,"LEVL","nObs"))= 4.;

*pw       - only moderate increase of pork $ poultry production in EU15 allowed due to
*           cross-compliance (Water $ nitrate directive)
*
   p_data(Rest,"PIGF","LEVL","maxFacTot") $ ( p_data(Rest,"PIGF","LEVL","nObs")
                                             $ SUM((CurEUWestAgg,MS_TO_RMSAGG(MSEst,CurEUWestAgg)) $ SAMEAS(Rest,MSEst),1))      = 1.4;

*         - poultry production in EU15:
*           (a bit more than for pork becasue dem$ growth is stronger $ manure might be incinerated)
   p_data(Rest,"POUF","LEVL","maxFacTot") $ ( p_data(Rest,"POUF","LEVL","nObs")
                                             $ SUM((CurEUWestAgg,MS_TO_RMSAGG(MSEst,CurEUWestAgg)) $ SAMEAS(Rest,MSEst),1))      = 1.7;

*         - In EU12 we permit more growth compared to EU15
   p_data(Rest,"PIGF","LEVL","maxFacTot") $ ( p_data(Rest,"PIGF","LEVL","nObs")
                                             $ SUM((CurEUEastAgg,MS_TO_RMSAGG(MSEst,CurEUEastAgg)) $ SAMEAS(Rest,MSEst),1))       = 1.7;

   p_data(Rest,"POUF","LEVL","maxFacTot") $ ( p_data(Rest,"POUF","LEVL","nObs")
                                             $ SUM((CurEUEastAgg,MS_TO_RMSAGG(MSEst,CurEUEastAgg)) $ SAMEAS(Rest,MSEst),1))       = 2.3;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e24"></a>
## V_EstV_up_MAACT_LEVL (l. 467-482)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/activity_levels.py`, `V_EstV_up_MAACT_LEVL`: V_EstV.UP of a herd in the ex-ante years without data: at most the larger of BAST and BAS growing by maxFacPerY a year, and of their linear growth to maxFacTot at the last ex-ante year.

```gams
V_EstV.UP(Rest,mAACT,"LEVL",exAnteT) $ p_data(Rest,MAACT,"LEVL","maxFacPerY")
   = min( V_EstV.UP(Rest,mAACT,"LEVL",exAnteT),
          max( P_DATA(Rest,mAACT,"LEVL","BAST")
              *p_data(Rest,MAACT,"LEVL","maxFacPerY")**(OrdT(ExanteT)-OrdT("BAST")),
               P_DATA(Rest,mAACT,"LEVL","BAS")
              *p_data(Rest,MAACT,"LEVL","maxFacPerY")**(OrdT(ExanteT)-OrdT("BAS"))
              ),
          max( P_DATA(Rest,mAACT,"LEVL","BAST")
              *(1+(p_data(Rest,MAACT,"LEVL","maxFacTot")-1)
                 *(OrdT(ExanteT)-OrdT("BAST"))
                 /(OrdT("Lst_exAnte")-OrdT("BAST"))),
               P_DATA(Rest,mAACT,"LEVL","BAS")
              *(1+(p_data(Rest,MAACT,"LEVL","maxFacTot")-1)
                 *(OrdT(ExanteT)-OrdT("BAS"))
                 /(OrdT("Lst_exAnte")-OrdT("BAS")))
             ));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e25"></a>
## V_EstV_lo_MAACT_LEVL (l. 484-507)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/activity_levels.py`, `V_EstV_lo_MAACT_LEVL`: V_EstV.LO of a herd in the ex-ante years without data: at least the smaller of BAST and BAS falling by minFacPerY a year and of their linear change to minFacTot, and BAS's own where BAST is zero.

```gams
V_EstV.lo(Rest,mAACT,"LEVL",exAnteT) $ p_data(Rest,MAACT,"LEVL","minFacPerY")
   = max( V_EstV.lo(Rest,mAACT,"LEVL",exAnteT),
          (P_DATA(Rest,mAACT,"LEVL","BAS")
          *p_data(Rest,MAACT,"LEVL","minFacPerY")**(OrdT(ExanteT)-OrdT("BAS")))
          $ (not P_DATA(Rest,mAACT,"LEVL","BAST")),
          min( P_DATA(Rest,mAACT,"LEVL","BAST")
              *p_data(Rest,MAACT,"LEVL","minFacPerY")**(OrdT(ExanteT)-OrdT("BAST")),
               P_DATA(Rest,mAACT,"LEVL","BAS")
              *p_data(Rest,MAACT,"LEVL","minFacPerY")**(OrdT(ExanteT)-OrdT("BAS"))
              ),
          (P_DATA(Rest,mAACT,"LEVL","BAS")
          *(1+(p_data(Rest,MAACT,"LEVL","minFacTot")-1)
             *(OrdT(ExanteT)-OrdT("BAS"))
             /(OrdT("Lst_exAnte")-OrdT("BAS"))))
          $ (not P_DATA(Rest,mAACT,"LEVL","BAST")),
          min( P_DATA(Rest,mAACT,"LEVL","BAST")
              *(1+(p_data(Rest,MAACT,"LEVL","minFacTot")-1)
                 *(OrdT(ExanteT)-OrdT("BAST"))
                 /(OrdT("Lst_exAnte")-OrdT("BAST"))),
               P_DATA(Rest,mAACT,"LEVL","BAS")
              *(1+(p_data(Rest,MAACT,"LEVL","minFacTot")-1)
                 *(OrdT(ExanteT)-OrdT("BAS"))
                 /(OrdT("Lst_exAnte")-OrdT("BAS")))
             ));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e26"></a>
## V_EstV_up_TWIN (l. 512-521)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/activity_levels.py`, `V_EstV_up_TWIN`: V_EstV.UP of wine's area under the CMO's planting rights: the base plus the member state's rights (1000 ha).

```gams
   v_estV.UP("DE000000","TWIN","LEVL",RESY) $ rest("DE000000") =  p_data("DE000000","TWIN","LEVL","BASM") + 1.534;
   v_estV.UP("EL000000","TWIN","LEVL",RESY) $ rest("EL000000") =  p_data("EL000000","TWIN","LEVL","BASM") + 1.098;
   v_estV.UP("ES000000","TWIN","LEVL",RESY) $ rest("ES000000") =  p_data("ES000000","TWIN","LEVL","BASM") + 17.355;
   v_estV.UP("FR000000","TWIN","LEVL",RESY) $ rest("FR000000") =  p_data("FR000000","TWIN","LEVL","BASM") + 13.565;
   v_estV.UP("IT000000","TWIN","LEVL",RESY) $ rest("IT000000") =  p_data("IT000000","TWIN","LEVL","BASM") + 12.933;
   v_estV.UP("BL000000","TWIN","LEVL",RESY) $ rest("BL000000") =  p_data("BL000000","TWIN","LEVL","BASM") +  0.018;
* ag: never fix a region below MS
   v_estV.UP(Rest,"TWIN","LEVL",RESY) $ (SAMEAS(Rest,"BL400000"))  =  p_data(Rest,"TWIN","LEVL","BASM") +  0.018;
   v_estV.UP("AT000000","TWIN","LEVL",RESY) $ REST("AT000000")  =  p_data("AT000000","TWIN","LEVL","BASM") +  0.737;
   v_estV.UP("PT000000","TWIN","LEVL",RESY) $ REST("PT000000")  =  p_data("PT000000","TWIN","LEVL","BASM") +  3.760;
```

Departures from CAPRI: BL400000's line (l. 519, a region of Belgium as its own Rest) is not ported: the port bounds member states and the regions of the NUTS 2 estimation by their own codes, so BL400000 would take it as a region (none of the reference's regions is BL400000); the years RESY, the simulation years, are the caller's.

<a id="e27"></a>
## V_EstV_up_OOIL (l. 525-528)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/activity_levels.py`, `V_EstV_up_OOIL`: V_EstV.UP of other oils' area: 1% a year above the base.

```gams
v_estV.UP(REST,"OOIL","LEVL",exAnte)
                                        $ ( (NOT P_Result(Rest,"OOIL","LEVL",ExAnte,"coco"))
                                            $ p_data(Rest,"OOIL","LEVL","nObs"))
     = p_data(REST,"OOIL","LEVL","BASM") * (1.01**(OrdT(exAnte)-OrdT("BAS")));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e28"></a>
## V_EstV_fx_young_animals (l. 534-538)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/activity_levels.py`, `V_EstV_fx_young_animals`: V_EstV.FX of the fixed young-animal coefficients (FIX_YAI's inputs, FIX_YAO's outputs): 1000 a head.

```gams
v_estV.FX(Rest,FIX_YAI,IYANI,Exante) $ (p_data(Rest,FIX_YAI,"LEVL","nObs") $ PACT_TO_I(FIX_YAI,IYANI)) = 1000;
p_data(Rest,FIX_YAI,IYANI,"nObs")    $ (p_data(Rest,FIX_YAI,"LEVL","nObs") $ PACT_TO_I(FIX_YAI,IYANI)) = 1;

v_estV.FX(Rest,FIX_YAO,OYANI,Exante) $ (p_data(Rest,FIX_YAO,"LEVL","nObs") $ PACT_TO_O(FIX_YAO,OYANI)) = 1000;
p_data(Rest,FIX_YAO,OYANI,"nObs")    $ (p_data(Rest,FIX_YAO,"LEVL","nObs") $ PACT_TO_O(FIX_YAO,OYANI)) = 1;
```

Departures from CAPRI: the nObs flags CAPRI sets alongside (l. 535, 538) are not set here: the bounds do not change the data.

<a id="e29"></a>
## V_EstV_fx_FixYield (l. 541)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/activity_levels.py`, `V_EstV_fx_FixYield`: V_EstV.FX of a fixed yield (FixYield): its BAS.

```gams
v_estV.FX(Rest,FixYield,O,Exante)    $ p_data(Rest,FixYield,O,"nObs")    = p_data(Rest,FixYield,O,"BAS");
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e30"></a>
## V_EstV_fx_DAYS (l. 542)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/activity_levels.py`, `V_EstV_fx_DAYS`: V_EstV.FX of the days of the activities with 365 days (AACTwith365days), set twice by CAPRI.

```gams
v_estV.FX(Rest,AACTwith365days,"DAYS",Exante)    $ p_data(Rest,AACTwith365days,"DAYS","nObs")    = 365;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e31"></a>
## V_EstV_STRA (l. 547-548)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/activity_levels.py`, `V_EstV_STRA`: V_EstV.LO and .UP of the cereals' straw yields: free from 0 to 30 t. Returns (lo, up).

```gams
v_estV.UP(REST,CERE,"STRA",exAnte) $ p_data(Rest,CERE,"STRA","nObs") = 30000;
v_estV.LO(REST,CERE,"STRA",exAnte) $ p_data(Rest,CERE,"STRA","nObs") = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e32"></a>
## V_EstV_up_max_yields (l. 553-559)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/physical_limits.py`, `V_EstV_up_max_yields`: V_EstV.UP of a yield of the crops with maximum yields in the years with data: at most 1.5 x the larger of BAST and BSY.

```gams
v_estV.UP(REST,CropsWithMaximumYields,ROWS,exAnteD) $ (   p_data(Rest,CropsWithMaximumYields,ROWS,"nObs")
                                                       $ (   p_data(Rest,CropsWithMaximumYields,ROWS,"BAST")
                                                          or p_data(Rest,CropsWithMaximumYields,ROWS,"BSY") )
                                                       $ (NOT p_globiomTightLink(Rest,CropsWithMaximumYields,"YILD","%SelecScen%",exAnteD))
                                                       $ PACT_TO_Y(CropsWithMaximumYields,ROWS))
   = MIN(v_estV.UP(REST,CropsWithMaximumYields,ROWS,exAnteD),
         1.5*MAX(p_data(Rest,CropsWithMaximumYields,ROWS,"BAST"),p_data(Rest,CropsWithMaximumYields,ROWS,"BSY")));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e33"></a>
## V_EstV_up_CERE (l. 565-567)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/physical_limits.py`, `V_EstV_up_CERE`: V_EstV.UP of a cereal's yield: at most 15 t.

```gams
v_estV.UP(REST,CERE,S_RowsEst,exAnte) $ ((Pact_to_Y(CERE,S_RowsEst) $ p_data(Rest,CERE,S_RowsEst,"nObs"))
                                      $ (NOT p_globiomTightLink(Rest,CERE,"YILD","%SelecScen%",exAnte)))
    = MIN(15000,v_estV.UP(REST,CERE,S_RowsEst,exAnte));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e34"></a>
## V_EstV_up_physical (l. 569-584)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/physical_limits.py`, `V_EstV_up_physical`: V_EstV.UP of a crop's yield at its physical limit (kg per ha), at least its base.

```gams
v_estV.UP(REST,"MAIF","MAIF",exAnte) $ (p_data(Rest,"MAIF","MAIF","nObs")
                                      $ (NOT p_globiomTightLink(Rest,"MAIF","YILD","%SelecScen%",exAnte)))
    = MAX( p_data(REST,"MAIF","MAIF","BASM"),MIN(90000,v_estV.UP(REST,"MAIF","MAIF",exAnte)));

v_estV.UP(REST,"POTA","POTA",exAnte) $ (p_data(Rest,"POTA","POTA","nObs")
                                      $ (NOT p_globiomTightLink(Rest,"POTA","YILD","%SelecScen%",exAnte)))
   = MAX( p_data(REST,"POTA","POTA","BASM"),MIN(55000,v_estV.UP(REST,"POTA","POTA",exAnte)));

v_estV.UP(REST,"SUGB","SUGB",exAnte) $ (p_data(Rest,"SUGB","SUGB","nObs")
                                      $ (NOT p_globiomTightLink(Rest,"SUGB","YILD","%SelecScen%",exAnte)))
   = MAX( p_data(REST,"SUGB","SUGB","BASM"),MIN(90000,v_estV.UP(REST,"SUGB","SUGB",exAnte)));


v_estV.UP(REST,"ROOF","ROOF",exAnte) $ (p_data(Rest,"ROOF","ROOF","nObs")
                                      $ (NOT p_globiomTightLink(Rest,"ROOF","YILD","%SelecScen%",exAnte)))
   = MAX( p_data(REST,"ROOF","ROOF","BASM"),MIN(110000,v_estV.UP(REST,"ROOF","ROOF",exAnte)));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e35"></a>
## V_EstV_up_GRAS (l. 586-602)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/physical_limits.py`, `V_EstV_up_GRAS`: V_EstV.UP of grass's yield on GRAI and GRAE: 80 and 40 t (160 and 80 t in the Netherlands), at least the base, from GRAS's own upper bound.

```gams
v_estV.UP(REST,"GRAI","GRAS",exAnte) $ (p_data(Rest,"GRAI","GRAS","nObs")
                                      $ (NOT p_globiomTightLink(Rest,"GRAI","YILD","%SelecScen%",exAnte)))
   = MAX( p_data(REST,"GRAI","GRAS","BASM"),MIN(80000,v_estV.UP(REST,"GRAS","GRAS",exAnte)));

v_estV.UP(REST,"GRAE","GRAS",exAnte) $ (p_data(Rest,"GRAE","GRAS","nObs")
                                      $ (NOT p_globiomTightLink(Rest,"GRAE","YILD","%SelecScen%",exAnte)))
   = MAX( p_data(REST,"GRAS","GRAS","BASM"),MIN(40000,v_estV.UP(REST,"GRAS","GRAS",exAnte)));

v_estV.UP(REST,"GRAI","GRAS",exAnte) $ (p_data(Rest,"GRAI","GRAS","nObs")
                                       $ MAP_RR("NL000000",Rest)
                                      $ (NOT p_globiomTightLink(Rest,"GRAI","YILD","%SelecScen%",exAnte)))
   = MAX( p_data(REST,"GRAI","GRAS","BASM"),MIN(160000,v_estV.UP(REST,"GRAS","GRAS",exAnte)));

v_estV.UP(REST,"GRAE","GRAS",exAnte) $ (p_data(Rest,"GRAE","GRAS","nObs")
                                         $ MAP_RR("NL000000",Rest)
                                      $ (NOT p_globiomTightLink(Rest,"GRAE","YILD","%SelecScen%",exAnte)))
   = MAX( p_data(REST,"GRAE","GRAS","BASM"),MIN(80000,v_estV.UP(REST,"GRAS","GRAS",exAnte)));
```

Departures from CAPRI: the Netherlands' lines apply to the member state itself (the port's ms == NL000000); the domain condition in the caller (estimate_bounds.bounds).

<a id="e36"></a>
## V_EstV_up_physical (l. 604-646)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/physical_limits.py`, `V_EstV_up_physical`: V_EstV.UP of a crop's yield at its physical limit (kg per ha), at least its base.

```gams
   v_estV.UP(REST,"OFAR","OFAR",exAnte) $ (p_data(Rest,"OFAR","OFAR","nObs")
                                         $ (NOT p_globiomTightLink(Rest,"OFAR","YILD","%SelecScen%",exAnte)))
      = MAX( p_data(REST,"OFAR","OFAR","BASM"),MIN(90000,v_estV.UP(REST,"OFAR","OFAR",exAnte)));

   v_estV.UP(REST,"TOBA","TOBA",exAnte) $ (p_data(Rest,"TOBA","TOBA","nObs")
                                         $ (NOT p_globiomTightLink(Rest,"TOBA","YILD","%SelecScen%",exAnte)))
      = MAX( p_data(REST,"TOBA","TOBA","BASM"),MIN(4500,v_estV.UP(REST,"TOBA","TOBA",exAnte)));

   v_estV.UP(REST,"CITR","CITR",exAnte) $ (p_data(Rest,"CITR","CITR","nObs")
                                         $ (NOT p_globiomTightLink(Rest,"CITR","YILD","%SelecScen%",exAnte)))
      = MAX( p_data(REST,"CITR","CITR","BASM"),MIN(30000,v_estV.UP(REST,"CITR","CITR",exAnte)));

   v_estV.UP(REST,"TAGR","TAGR",exAnte) $ (p_data(Rest,"TAGR","TAGR","nObs")
                                         $ (NOT p_globiomTightLink(Rest,"TAGR","YILD","%SelecScen%",exAnte)))
      = MAX( p_data(REST,"TAGR","TAGR","BASM"),MIN(30000,v_estV.UP(REST,"TAGR","TAGR",exAnte)));

   v_estV.UP(REST,"APPL","APPL",exAnte) $ (p_data(Rest,"APPL","APPL","nObs")
                                         $ (NOT p_globiomTightLink(Rest,"APPL","YILD","%SelecScen%",exAnte)))
      = MAX( p_data(REST,"APPL","APPL","BASM"),MIN(100000,v_estV.UP(REST,"APPL","APPL",exAnte)));

   v_estV.UP(REST,"TWIN","TWIN",exAnte) $ (p_data(Rest,"TWIN","TWIN","nObs")
                                         $ (NOT p_globiomTightLink(Rest,"TWIN","YILD","%SelecScen%",exAnte)))
      = MAX( p_data(REST,"TWIN","TWIN","BASM"),MIN(20000,v_estV.UP(REST,"TWIN","TWIN",exAnte)));

   v_estV.UP(REST,"OLIV","OLIV",exAnte) $ (p_data(Rest,"OLIV","OLIV","nObs")
                                         $ (NOT p_globiomTightLink(Rest,"OLIV","YILD","%SelecScen%",exAnte)))
      = MAX( p_data(REST,"OLIV","OLIV","BASM"),MIN(4500,v_estV.UP(REST,"OLIV","OLIV",exAnte)));

   v_estV.UP(REST,"OVEG","OVEG",exAnte) $ (p_data(Rest,"OVEG","OVEG","nObs")
                                         $ (NOT p_globiomTightLink(Rest,"OVEG","YILD","%SelecScen%",exAnte)))
      = MAX( p_data(REST,"OVEG","OVEG","BASM"),MIN(60000,v_estV.UP(REST,"OVEG","OVEG",exAnte)));

   v_estV.UP(REST,"OFRU","OFRU",exAnte) $ (p_data(Rest,"OFRU","OFRU","nObs")
                                         $ (NOT p_globiomTightLink(Rest,"OFRU","YILD","%SelecScen%",exAnte)))
      = MAX( p_data(REST,"OFRU","OFRU","BASM"),MIN(110000,v_estV.UP(REST,"OFRU","OFRU",exAnte)));

   v_estV.UP(REST,"TEXT","TEXT",exAnte) $ (p_data(Rest,"TEXT","TEXT","nObs")
                                         $ (NOT p_globiomTightLink(Rest,"TEXT","YILD","%SelecScen%",exAnte)))
      = MAX( p_data(REST,"TEXT","TEXT","BASM"),MIN(11000,v_estV.UP(REST,"TEXT","TEXT",exAnte)));
*
   v_estV.UP(REST,"TABO","TABO",exAnte) $ (p_data(Rest,"TABO","TABO","nObs")
                                         $ (NOT p_globiomTightLink(Rest,"TABO","YILD","%SelecScen%",exAnte)))
      = MAX( p_data(REST,"TABO","TABO","BASM"),MIN(11000,v_estV.UP(REST,"TABO","TABO",exAnte)));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e37"></a>
## V_EstV_lo_max_yields (l. 648-652)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/physical_limits.py`, `V_EstV_lo_max_yields`: V_EstV.LO of a yield of the crops with maximum yields: at most 90% of its upper bound.

```gams
v_estV.LO(REST,CropsWithMaximumYields,ROWS,exAnte) $ (    p_data(Rest,CropsWithMaximumYields,ROWS,"nObs")
                                                       $ (NOT p_globiomTightLink(Rest,CropsWithMaximumYields,"YILD","%SelecScen%",exAnte))
                                                       $ PACT_TO_Y(CropsWithMaximumYields,ROWS))
   = MIN(v_estV.LO(REST,CropsWithMaximumYields,ROWS,exAnte),
         v_estV.UP(REST,CropsWithMaximumYields,ROWS,exAnte)*0.9);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e38"></a>
## V_EstV_MEAT (l. 655-664)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/physical_limits.py`, `V_EstV_MEAT`: V_EstV.LO and .UP of an animal's meat yield: the base plus and minus up to 20% at the last ex-ante year.

```gams
   v_estV.lo(REST,MAACT,MEAT,exAnte)  $ (p_data(Rest,MAACT,MEAT,"nObs") $ (NOT P_Result(Rest,MAACT,MEAT,ExAnte,"coco")))
       = p_data(REST,MAACT,MEAT,"BASM")*( 1.
$ifi not "%FixExogenFactGlobiom%"=="ON" - 0.20  * (MAX(OrdT("BAS")+1,OrdT(ExAnte)) - OrdT("BAS"))/(OrdT("lst_exAnte")-OrdT("BAS")));
*fw      relax bounds on slaughter weights in favour of tight link to GLOBIOM
$ifi     "%FixExogenFactGlobiom%"=="ON" - 0.40  * (MAX(OrdT("BAS")+1,OrdT(ExAnte)) - OrdT("BAS"))/(OrdT("lst_exAnte")-OrdT("BAS")));
*
   v_estV.up(REST,MAACT,MEAT,exAnte)  $ (p_data(Rest,MAACT,MEAT,"nObs") $ (NOT P_Result(Rest,MAACT,MEAT,ExAnte,"coco")))
       = p_data(REST,MAACT,MEAT,"BASM")*( 1.
$ifi not "%FixExogenFactGlobiom%"=="ON" + 0.20  * (MAX(OrdT("BAS")+1,OrdT(ExAnte)) - OrdT("BAS"))/(OrdT("lst_exAnte")-OrdT("BAS")));
$ifi     "%FixExogenFactGlobiom%"=="ON" + 0.40  * (MAX(OrdT("BAS")+1,OrdT(ExAnte)) - OrdT("BAS"))/(OrdT("lst_exAnte")-OrdT("BAS")));
```

Departures from CAPRI: %FixExogenFactGlobiom% is off (the 20%, not the 40%); the domain condition in the caller (estimate_bounds.bounds).

<a id="e39"></a>
## V_EstV_DAYS (l. 666-672)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/physical_limits.py`, `V_EstV_DAYS`: V_EstV.LO and .UP of an animal's days: the base plus and minus up to 30% at the last ex-ante year.

```gams
   v_estV.lO(REST,MAACT,"DAYS",exAnte)  $ (p_data(Rest,MAACT,"DAYS","nObs") $ (NOT P_Result(Rest,MAACT,"DAYS",ExAnte,"coco")))
       = p_data(REST,MAACT,"DAYS","BASM")
       * (1. - 0.30  * (MAX(OrdT("BAS")+1,OrdT(ExAnte)) - OrdT("BAS"))/(OrdT("lst_exAnte")-OrdT("BAS")));
*
   v_estV.up(REST,MAACT,"DAYS",exAnte)  $ (p_data(Rest,MAACT,"DAYS","nObs") $ (NOT P_Result(Rest,MAACT,"DAYS",ExAnte,"coco")))
       = p_data(REST,MAACT,"DAYS","BASM")
       * (1. + 0.30  * (MAX(OrdT("BAS")+1,OrdT(ExAnte)) - OrdT("BAS"))/(OrdT("lst_exAnte")-OrdT("BAS")));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e40"></a>
## V_EstV_reqfcnlim (l. 675-678)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/physical_limits.py`, `V_EstV_reqfcnlim`: V_EstV.LO or .UP of a requirement within the requirement functions' limits (p_reqfcnlim).

```gams
v_estV.LO(Rest,MAACT,s_RowsEst,exAnte) $ (p_reqfcnlim(MAACT,s_RowsEst,"lo") $ p_data(Rest,MAACT,"LEVL","nObs"))
               = MAX(v_estV.LO(Rest,MAACT,s_RowsEst,exAnte),p_reqfcnlim(MAACT,s_RowsEst,"lo"));
v_estV.UP(Rest,MAACT,s_RowsEst,exAnte) $ (p_reqfcnlim(MAACT,s_RowsEst,"up")  $ p_data(Rest,MAACT,"LEVL","nObs"))
               = MIN(v_estV.UP(Rest,MAACT,s_RowsEst,exAnte),p_reqfcnlim(MAACT,s_RowsEst,"up"));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e41"></a>
## V_EstV_fx_DAYS (l. 679)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/activity_levels.py`, `V_EstV_fx_DAYS`: V_EstV.FX of the days of the activities with 365 days (AACTwith365days), set twice by CAPRI.

```gams
v_estV.FX(Rest,MAACT,"DAYS",exAnte) $ AACTwith365days(MAACT) = 365;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e42"></a>
## V_EstV_MLKSECO (l. 681-687)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/dairy_processing.py`, `V_EstV_MLKSECO`: V_EstV.LO and .UP of a milk content of a dairy product: the base plus and minus up to 20% at the last ex-ante year.

```gams
   v_estV.lO(REST,MLKCNT,MLKSECO,exAnte) $ (p_data(Rest,MLKCNT,MLKSECO,"nObs") $ NUTS0(Rest))
       = p_data(REST,MLKCNT,MLKSECO,"BASM")
       * (1. - 0.20 * (MAX(OrdT("BAS")+1,OrdT(ExAnte)) - OrdT("BAS"))/(OrdT("lst_exAnte")-OrdT("BAS")));
*
   v_estV.UP(REST,MLKCNT,MLKSECO,exAnte) $ (p_data(Rest,MLKCNT,MLKSECO,"nObs") $ NUTS0(Rest))
       = p_data(REST,MLKCNT,MLKSECO,"BASM")
       * (1. + 0.20 * (MAX(OrdT("BAS")+1,OrdT(ExAnte)) - OrdT("BAS"))/(OrdT("lst_exAnte")-OrdT("BAS")));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e43"></a>
## V_EstV_fx_MLKCNT (l. 689-691)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/dairy_processing.py`, `V_EstV_fx_MLKCNT`: V_EstV.FX of the milk contents of MILK, BUTT and SMIP: their base.

```gams
v_estV.fx(REST,MLKCNT,"MILK",exAnte)  $ p_data(Rest,MLKCNT,"MILK","nObs")  = p_data(REST,MLKCNT,"MILK","BASM");
v_estV.fx(REST,MLKCNT,"BUTT",exAnte)  $ p_data(Rest,MLKCNT,"BUTT","nObs")  = p_data(REST,MLKCNT,"BUTT","BASM");
v_estV.fx(REST,MLKCNT,"SMIP",exAnte)  $ p_data(Rest,MLKCNT,"SMIP","nObs")  = p_data(REST,MLKCNT,"SMIP","BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e44"></a>
## V_EstV_PRCY (l. 693-700)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/dairy_processing.py`, `V_EstV_PRCY`: V_EstV.LO and .UP of a processing yield: 1% around the base; for the oilseeds' cakes and oils within 10% of their technical yields (Proc_Yields), which the bounds include.

```gams
   v_estV.LO(REST,"PRCY",SECO,exAnte)    $ p_data(Rest,"PRCY",SECO,"nObs")   = p_data(Rest,"PRCY",SECO,"BASM")*0.99;
   v_estV.UP(REST,"PRCY",SECO,exAnte)    $ p_data(Rest,"PRCY",SECO,"nObs")   = p_data(Rest,"PRCY",SECO,"BASM")*1.01;

*        Try to squeeze prcy into range arround BAS and tech coefficeints in line with bounds in data_cal
   v_estV.LO(REST,"PRCY",SECO,exAnte)    $ (p_data(Rest,"PRCY",SECO,"nObs") $ Proc_yields(SECO))
       = min(max(Proc_Yields(SECO) * 0.90,p_data(Rest,"PRCY",SECO,"BASM")*0.99),Proc_Yields(SECO)) ;
   v_estV.UP(REST,"PRCY",SECO,exAnte)    $ (p_data(Rest,"PRCY",SECO,"nObs") $ Proc_yields(SECO))
       = max(min(Proc_Yields(SECO) * 1.1,p_data(Rest,"PRCY",SECO,"BASM")*1.01),Proc_Yields(SECO)) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e45"></a>
## V_EstV_fx_PRCY_MILK (l. 702)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/dairy_processing.py`, `V_EstV_fx_PRCY_MILK`: V_EstV.FX of raw milk's processing yield: its base.

```gams
v_estV.FX(REST,"PRCY","MILK",exAnte)  $ p_data(Rest,"PRCY","MILK","nObs")     = p_data(Rest,"PRCY","MILK","BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e46"></a>
## V_EstV_PRCY_MLKSECO (l. 704-705)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/dairy_processing.py`, `V_EstV_PRCY_MLKSECO`: V_EstV.LO and .UP of a dairy product's processing yield: 50% and 150% of its base. Returns (lo, up).

```gams
v_estV.LO(REST,"PRCY",MLKSECO,exAnte) $ p_data(Rest,"PRCY",MLKSECO,"nObs")   = p_data(Rest,"PRCY",MLKSECO,"BASM")*0.50;
v_estV.UP(REST,"PRCY",MLKSECO,exAnte) $ p_data(Rest,"PRCY",MLKSECO,"nObs")   = p_data(Rest,"PRCY",MLKSECO,"BASM")*1.50;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e47"></a>
## V_EstV_up_STCM (l. 707-711)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/dairy_processing.py`, `V_EstV_up_STCM`: V_EstV.UP of a young animal's stock change: 20% of the herds producing it (YCOW's with the dairy and suckler cows' herds added to each).

```gams
v_estV.UP(REST,"STCM",OYANI,exAnte) $ NUTS0(Rest)
                                        = 0.2*ABS(SUM(PACT_TO_O(MPACT,OYANI),
                                                        p_data(Rest,MPACT,"LEVL","BASM")
                                                     +  p_data(Rest,"DCOW","LEVL","BASM") $ SAMEAS(OYANI,"YCOW")
                                                     +  p_data(Rest,"SCOW","LEVL","BASM") $ SAMEAS(OYANI,"YCOW")));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e48"></a>
## V_EstV_lo_MrkBalee (l. 713-723)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/dairy_processing.py`, `V_EstV_lo_MrkBalee`: V_EstV.LO of a market balance position, not fixed and not negative: at least 1e-8 (the losses and the seed and feed uses SEDM, SEDF, LOSM, LOSF from 1e-8 only).

```gams
v_estV.lO(REST,MrkBalee,S_RowsEst,exAnte) $ (
                                              (v_estV.lO(REST,MrkBalee,S_RowsEst,exAnte) GE 0)
                                            $ (v_estV.lO(REST,MrkBalee,S_RowsEst,exAnte) NE v_estV.up(REST,MrkBalee,S_RowsEst,exAnte))
                                            $ p_data(Rest,MrkBalee,S_RowsEst,"nObs")
                                            $ NUTS0(Rest))
   = MAX(v_estV.lO(REST,MrkBalee,S_RowsEst,exAnte)
               $ (NOT (   SAMEAS(MrkBalee,"SEDM")
                       or SAMEAS(MrkBalee,"SEDF")
                       or SAMEAS(MrkBalee,"LOSM")
                       or SAMEAS(MrkBalee,"LOSF"))),
         1.E-8  );
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e49"></a>
## V_EstV_lo_STCM (l. 725)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/dairy_processing.py`, `V_EstV_lo_STCM`: V_EstV.LO of a young animal's stock change: minus its upper bound.

```gams
v_estV.lO(REST,"STCM",OYANI,exAnte) $ NUTS0(Rest)  = -v_estV.UP(REST,"STCM",OYANI,exAnte);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e50"></a>
## V_EstV_NTRD (l. 727-728)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/markets_land.py`, `V_EstV_NTRD`: V_EstV.LO and .UP of net trade: free. Returns (lo, up).

```gams
v_estV.UP(REST,"NTRD",S_RowsEst,exAnte) $ NUTS0(Rest) = +inf;
v_estV.lO(REST,"NTRD",S_RowsEst,exAnte) $ NUTS0(REST)  = -inf;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e51"></a>
## V_EstV_INTP (l. 730-734)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/markets_land.py`, `V_EstV_INTP`: V_EstV.LO and .UP of intervention stocks: within twice the support's size. Returns (lo, up).

```gams
v_estV.lo(Rall,"INTP",S_RowsEst,Exante) $ p_data(Rall,"INTP",S_RowsEst,"nObs")
    = -ABS(P_Result(Rall,"INTP",S_RowsEst,Exante,"Support")) * 2;

v_estV.UP(Rall,"INTP",S_RowsEst,Exante) $ p_data(Rall,"INTP",S_RowsEst,"nObs")
    = +ABS(P_Result(Rall,"INTP",S_RowsEst,Exante,"Support")) * 2;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e52"></a>
## V_EstV_GROF_labour (l. 740-756)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/markets_land.py`, `V_EstV_GROF_labour`: V_EstV.LO and .UP of labour (LABO, LABN, LABH): the base times LABO's exogenous minimum and maximum shares, widened by 5 points for LABO and LABN.

```gams
v_estV.LO(Rest,"GROF","LABO",exante) $ p_data(Rest,"GROF","LABO","BASM")
    = MAX(0,p_data(Rest,"GROF","LABO","BASM") * (p_result(REST,"MINS","LABO",EXANTE,"p_data") - 0.05));

v_estV.LO(Rest,"GROF","LABN",exante) $ p_data(Rest,"GROF","LABN","BASM")
    = Max(0,p_data(Rest,"GROF","LABN","BASM") * (p_result(REST,"MINS","LABO",EXANTE,"p_data") - 0.05));

v_estV.LO(Rest,"GROF","LABH",exante) $ p_data(Rest,"GROF","LABH","BASM")
    = MAX(0,p_data(Rest,"GROF","LABH","BASM") * (p_result(REST,"MINS","LABO",EXANTE,"p_data")));

v_estV.UP(Rest,"GROF","LABO",exante) $ p_data(Rest,"GROF","LABO","BASM")
    = p_data(Rest,"GROF","LABO","BASM") * (p_result(REST,"MAXS","LABO",EXANTE,"p_data") + 0.05);

v_estV.UP(Rest,"GROF","LABN",exante) $ p_data(Rest,"GROF","LABN","BASM")
    = p_data(Rest,"GROF","LABN","BASM") * (p_result(REST,"MAXS","LABO",EXANTE,"p_data") + 0.05);

v_estV.UP(Rest,"GROF","LABH",exante) $ p_data(Rest,"GROF","LABH","BASM")
    = p_data(Rest,"GROF","LABH","BASM") * (p_result(REST,"MAXS","LABO",EXANTE,"p_data"));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e53"></a>
## V_EstV_expert_corridor (l. 764-780)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/markets_land.py`, `V_EstV_expert_corridor`: V_EstV.LO and .UP of a position whose support is the expert's: within at least 10% of it.

```gams
v_estV.LO(Rest,S_ColsEst,S_RowsEst,exAnte) $   (
                                                   (  P_Result(Rest,S_ColsEst,S_RowsEst,exAnte,"Expert")
                                                   EQ P_Result(Rest,S_ColsEst,S_RowsEst,exAnte,"Support"))
                                               $ (  v_estV.LO(Rest,S_ColsEst,S_RowsEst,exAnte)
                                                   NE v_estV.UP(Rest,S_ColsEst,S_RowsEst,exAnte))
                                               $  P_Result(Rest,S_ColsEst,S_RowsEst,exAnte,"Expert")
                                               $ p_data(Rest,S_ColsEst,S_RowsEst,"nObs"))
= MIN(v_estV.LO(Rest,S_ColsEst,S_RowsEst,exAnte), 0.9*P_Result(Rest,S_ColsEst,S_RowsEst,exAnte,"Expert"));

v_estV.UP(Rest,S_ColsEst,S_RowsEst,exAnte)   $ (
                                                   (  P_Result(Rest,S_ColsEst,S_RowsEst,exAnte,"Expert")
                                                   EQ P_Result(Rest,S_ColsEst,S_RowsEst,exAnte,"Support"))
                                               $ (  v_estV.LO(Rest,S_ColsEst,S_RowsEst,exAnte)
                                                   NE v_estV.UP(Rest,S_ColsEst,S_RowsEst,exAnte))
                                               $  P_Result(Rest,S_ColsEst,S_RowsEst,exAnte,"Expert")
                                               $ p_data(Rest,S_ColsEst,S_RowsEst,"nObs"))
= MAX(v_estV.UP(Rest,S_ColsEst,S_RowsEst,exAnte), 1.1*P_Result(Rest,S_ColsEst,S_RowsEst,exAnte,"Expert"));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e54"></a>
## V_EstV_UAAR (l. 785-795)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/markets_land.py`, `V_EstV_UAAR`: V_EstV.LO and .UP of the utilised agricultural area: at most the base, falling by at most 0.2% a year.

```gams
   v_estV.UP(REST,"UAAR","LEVL",exAnte)
                                           $ (NOT P_Result(Rest,"UAAR","LEVL",ExAnte,"coco"))
   = p_data(REST,"UAAR","LEVL","BASM");

*       ... and cannot change by more than -0.2% per annum
*      (Even though this is less than observed in some MS15 (ES, IT, AT, PT, SE, FI))
*
   v_estV.lO(REST,"UAAR","LEVL",exAnte)
                                           $ (NOT P_Result(Rest,"UAAR","LEVL",ExAnte,"coco"))
   = p_data(REST,"UAAR","LEVL","BASM")
                                        * (0.998**(OrdT(exAnte)-OrdT("BAS")));
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e55"></a>
## V_EstV_ARTIF (l. 805-811)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/markets_land.py`, `V_EstV_ARTIF`: V_EstV.LO and .UP of artificial land: at least its base, at most growing by 2% a year (and the upper bound before).

```gams
   v_estV.LO(MSEst,"ARTIF","LEVL",exAnte) $ Rest(MSest)
               = sum(REST $ (MAP_RR(MSEst,Rest) $ p_data(Rest,"ARTIF","LEVL","nObs")),
                             P_DATA(REST,"ARTIF","LEVL","BASM"));
*       -- let's impose a suitable upper bound (max. 2% increase per year, or the previous bound)
   v_estV.UP(MSEst,"ARTIF","LEVL",exAnte) $ Rest(MSest)
              = max( v_estV.LO(MSEst,"ARTIF","LEVL",exAnte) * 1.02**(OrdT(ExAnte)) - OrdT("BAS"),
                     v_estV.UP(MSEst,"ARTIF","LEVL",exAnte));
```

Departures from CAPRI: l. 810's parenthesis (above, setting captrd.artif_upper_bound_as_coded); the sum over the member state's regions is the member state's own BASM (the member state's estimation only).

<a id="e56"></a>
## V_EstV_fx_land (l. 814-816)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/markets_land.py`, `V_EstV_fx_land`: V_EstV.FX of the fixed land uses ARTO, INLW and KITC: their base.

```gams
v_estV.FX(Rest,"ARTO","LEVL",exAnte) = P_DATA(Rest,"ARTO","LEVL","BASM");
v_estV.FX(Rest,"INLW","LEVL",exAnte) = P_DATA(Rest,"INLW","LEVL","BASM");
v_estV.FX(Rest,"KITC","LEVL",exAnte) = P_DATA(Rest,"KITC","LEVL","BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e57"></a>
## V_EstV_fx_RSET (l. 822)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/markets_land.py`, `V_EstV_fx_RSET`: V_EstV.FX of the set-aside activities' levels where the western EU has no set-aside rate: zero.

```gams
v_estV.fx(REST,RSET,"LEVL",exAnte) $ (not sum((grcu,CurEUWestAgg),p_data(CurEUWestAgg,GRCU,"SETR",ExAnte))) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e58"></a>
## V_EstV_fx_tiny_support (l. 827-834)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/markets_land.py`, `V_EstV_fx_tiny_support`: V_EstV.FX of a position with a near-zero support and COCO value in the years with data: zero.

```gams
    v_estV.FX(REST,s_colsEst,s_rowsEst,exAnte) $ (    P_Result(Rest,s_colsEst,s_rowsEst,Exante,"SUPPORT")
*                                           do not interfere with comi_Bounds (as COMI is only completed in coco2)
                                        $ (not (SAMEAS(s_rowsEst,"COMI") or SAMEAS(s_rowsEst,"SUGA")))
                                        $ (ABS(P_Result(Rest,s_colsEst,s_rowsEst,Exante,"SUPPORT")) lt 1e-12)
                                        $ ExAnteD(ExAnte)
                                        $ (ABS(P_Result(Rest,s_colsEst,s_rowsEst,Exante,"coco")) lt 1e-12)
                                        $ P_Result(Rest,s_colsEst,s_rowsEst,Exante,"p_data")
                                        )  = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).

<a id="e59"></a>
## V_EstV_lo_SUGB (l. 849-851)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/estimation_bounds/markets_land.py`, `V_EstV_lo_SUGB`: V_EstV.LO of sugar beet's level, EAAG and TOOU where it has no production: zero.

```gams
v_estV.LO(Rest,"SUGB","LEVL",Exante) $ (v_estV.LO(Rest,"GROF","SUGB",Exante) eq  0) = 0;
v_estV.LO(Rest,"EAAG","SUGB",Exante) $ (v_estV.LO(Rest,"GROF","SUGB",Exante) eq  0) = 0;
v_estV.LO(Rest,"SUGB","TOOU",Exante) $ (v_estV.up(Rest,"GROF","SUGB",Exante) eq  0) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition, the loops over the sets and the bounds it reads in the caller (estimate_bounds.bounds).
