# reports/calc_cbalance.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/reports/calc_cbalance.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 28 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [29-52](#e1) | `p_shareCPFA` | `capri_mod.environmental.equations.calc_cbalance.p_shareCPFA` | ported |
| [55-66](#e2) | `p_carbonContProd` | `capri_mod.environmental.equations.calc_cbalance.p_carbonContProd` | ported |
| [68-71](#e3) | `p_carbonContFeed` | `capri_mod.environmental.equations.calc_cbalance.p_carbonContFeed` | ported |
| [74-75](#e4) | `p_carbonContProd` | `capri_mod.environmental.equations.calc_cbalance.p_carbonContProd_IOYANI` | ported |
| [84-121](#e5) | `p_respFeedIntake` | `capri_mod.environmental.equations.calc_cbalance.p_respFeedIntake` | ported |
| [123-130](#e6) | `p_DryMatterContent` | `capri_mod.environmental.equations.calc_cbalance.p_dryMatterContent` | ported |
| [228-234](#e7) | `p_carbSeqBas` | `capri_mod.environmental.equations.calc_cbalance.p_carbSeqBas` | ported |
| [268-287](#e8) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_MAACT_CARB` | ported |
| [289-290](#e9) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_EXCRET_CARB` | ported |
| [292-301](#e10) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_MTRADE_CARB` | ported |
| [324-328](#e11) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_CH4MAN_CARB` | ported |
| [333-335](#e12) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_CO2MAN_CARB` | ported |
| [337-346](#e13) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_RUNANI_CARB` | ported |
| [349-357](#e14) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_INPGRA_CARB` | ported |
| [359-360](#e15) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_LOSF_STRA` | ported |
| [362-375](#e16) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_INPAPP_CARB` | ported |
| [414-424](#e17) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_CRESID_CARB` | ported |
| [665](#e18) | `p_ghgMiti` | `capri_mod.environmental.equations.calc_cbalance.p_ghgMiti_othImpact_CO2SEQ` | ported |
| [696-705](#e19) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_MCACT_CO2SEQ` | ported |
| [706-715](#e20) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_MCACT_CO2SEQ_WinterCov` | ported |
| [720-727](#e21) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_MCACT_CO2SEQ_Till` | ported |
| [730-738](#e22) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_MCACT_CO2SEQ_Biod` | ported |
| [740-749](#e23) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_MCACT_CO2SEQ_Buff` | ported |
| [751-756](#e24) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_GRSACT_CO2SEQ_Graz` | ported |
| [758-764](#e25) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_MCACT_CO2SEQ_BioChar` | ported |
| [766-768](#e26) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_OFAR_CO2SEQ_LegSh` | ported |
| [770-771](#e27) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_GROF_CO2SEQ` | ported |
| [773-776](#e28) | `DATA` | `capri_mod.environmental.equations.calc_cbalance.DATA_CO2SOI_remaining` | ported |

<a id="e1"></a>
## p_shareCPFA (l. 29-52)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `p_shareCPFA`: p_shareCPFA(ROWS, *): the products' composition, the shares of NDF, crude protein, the non-structural carbohydrates, ash and ether extract (CPFA1, from the digestibility table) and of crude protein, carbohydrates, fat and ash (CPFA2, def_cbalance.gms's table), each set summing to 1, with the default products' where a product has none; water in percent.

```gams
* defines shares of carbon hydrates fat and proteins in other products
* overtake from temporary parameter
p_shareCPFA(ROWS,CPFA2) = p_shareCPFA1(ROWS,CPFA2);
p_shareCPFA(ROWS,"water") = p_shareCPFA1(ROWS,"water");
* takes numbers for crude protein, NDF, fat and ash fom p_digestPar
p_shareCPFA(ROWS,CPFAdigset) = p_digestPar("EU","DCOL",ROWS,CPFAdigset);
p_shareCPFA("GRAS",CPFAdigset) = p_digestPar("EU","DCOL","GRPS",CPFAdigset);
*  nsc is the structural (non digestible) part of carbon hydrates
p_shareCPFA(ROWS,"NSC") $ sum(CPFAdigset,p_digestPar("EU","DCOL",ROWS,CPFAdigset))
               = max(0,100 - p_digestPar("EU","DCOL",ROWS,"NDF") - p_digestPar("EU","DCOL",ROWS,"CP") - p_digestPar("EU","DCOL",ROWS,"EE") - p_digestPar("EU","DCOL",ROWS,"ASH"));
* makes sure that the sum is 100%
p_shareCPFA(ROWS,CPFA1) $ sum(CPFA1_1,p_shareCPFA(ROWS,CPFA1_1))
               = p_shareCPFA(ROWS,CPFA1) / sum(CPFA1_1,p_shareCPFA(ROWS,CPFA1_1));
* map default products
p_shareCPFA(ROWS,CPFA1) $ (not sum(CPFA1_1,p_shareCPFA(ROWS,CPFA1_1)))
               = sum(Map_prd(ROWS1,ROWS),p_shareCPFA(ROWS1,CPFA1));

* makes sure that the sum is 100%
p_shareCPFA(ROWS,CPFA2) $ sum(CPFA2_1,p_shareCPFA(ROWS,CPFA2_1))
               = p_shareCPFA(ROWS,CPFA2) / sum(CPFA2_1,p_shareCPFA(ROWS,CPFA2_1));

* map default products
p_shareCPFA(ROWS,CPFA2) $ (not sum(CPFA2_1,p_shareCPFA(ROWS,CPFA2_1)))
               = sum(Map_prd(ROWS1,ROWS),p_shareCPFA(ROWS1,CPFA2));
```

In CAPRI-MOD's notation: digestpar is p_digestPar("EU", "DCOL", row, item) (percent of dry matter; GRAS takes GRPS's), p_shareCPFA1 {(row, item)} percent. Each statement runs over all rows from the values the previous statement left (GAMS's parallel assignment); Map_prd {(default, row)}. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e2"></a>
## p_carbonContProd (l. 55-66)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `p_carbonContProd`: p_carbonContProd(ROWS): the products' carbon per unit of dry matter, from the fibre and non-structural carbohydrates (0.44), the crude protein's amino acids and the ether extract's fatty acids; where that is 0, from CPFA2's carbohydrates (0.44), fat (0.76) and crude protein (0.5).

```gams
* calculate carbon content of products
p_carbonContProd(ROWS) =    (p_shareCPFA(ROWS,"NDF") + p_shareCPFA(ROWS,"NSC")) * 0.44
                          +  p_shareCPFA(ROWS,"CP") * sum(AmmAcids,p_shareAmmAcids(ROWS,AmmAcids) * p_carbonContAA(AmmAcids) / 100)
                          +  p_shareCPFA(ROWS,"EE") * p_sharFAEE(ROWS) / 100 * sum(FatAcids,p_shareFattyAcids(ROWS,FatAcids) * p_carbonContFA(FatAcids) / 100)
* remains open what happens with the part of EE which is not fattly acids???
;

p_carbonContProd(ROWS) $ (not p_carbonContProd(ROWS)) =
                             p_shareCPFA(ROWS,"carbh") * 0.44
                          +  p_shareCPFA(ROWS,"fat")  * 0.76
                          +  p_shareCPFA(ROWS,"crpr") * 0.5
;
```

In CAPRI-MOD's notation: shares of p_shareCPFA (fractions), the acids' shares in crude protein and fat (fractions after def_cbalance.gms l. 265-270, 308-309), their carbon contents and p_sharFAEE in percent. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e3"></a>
## p_carbonContFeed (l. 68-71)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `p_carbonContFeed`: p_carbonContFeed(%2, FEED): a feed bulk's carbon per unit of dry matter, its products' weighted by the member state's feed use (FEDM) at the year %1.

```gams
p_carbonContFeed(%2,FEED) $ sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)),DATA(NUTS0,"FEDM",ROWS,%1))
                      =   sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)),DATA(NUTS0,"FEDM",ROWS,%1) * p_carbonContProd(ROWS))
                          / sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)),DATA(NUTS0,"FEDM",ROWS,%1))
;
```

In CAPRI-MOD's notation: c_f = sum_{o in f} FEDM_o c_o / sum_{o in f} FEDM_o, FEDM_MS {product: 1000 t} of the region's member state (map_rr). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e4"></a>
## p_carbonContProd (l. 74-75)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `p_carbonContProd_IOYANI`: p_carbonContProd(IOYANI): a young animal's carbon (kg per head), its weight x its meat's carbon content x the meat's water share.

```gams
* calculates carbon content of young animals
p_carbonContProd(IOYANI) = sum(IYAniToProd(IOYANI,ROWS1), p_youngAnimWeight(IOYANI) * p_carbonContProd(ROWS1)* p_shareCPFA(ROWS1,"water") / 100);
```

In CAPRI-MOD's notation: c_y = sum_{m: IYAniToProd(y, m)} w_y c_m water_m / 100. The content is per unit of dry matter (p_carbonContProd) and CAPRI weights it with the water share, not the dry matter share (100 - water), as written (also for the meat retained, l. 256, 317); young animals without a meat (YCAM, ICAM) carry none. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e5"></a>
## p_respFeedIntake (l. 84-121)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `p_respFeedIntake`: p_respFeedIntake(%2, FEED): the CO2 respired per MJ of net energy of a feed bulk (kg CO2 per MJ), its products' heat per CO2 by their fibre and carbohydrates, crude protein and fat, weighted by the member state's feed use; from CPFA2's shares where CPFA1's are missing; else 0.09089655.

```gams
* respiration of CO2 per MJ net energy intake
p_respFeedIntake(%2,FEED) $ sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)) $ (DATA(NUTS0,"FEDM",ROWS,%1)
                              and (p_shareCPFA(ROWS,"NDF") + p_shareCPFA(ROWS,"NSC") + p_shareCPFA(ROWS,"CP") + p_shareCPFA(ROWS,"EE"))),DATA(NUTS0,"FEDM",ROWS,%1))
                           =  sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)) $ (DATA(NUTS0,"FEDM",ROWS,%1)
                              and (p_shareCPFA(ROWS,"NDF") + p_shareCPFA(ROWS,"NSC") + p_shareCPFA(ROWS,"CP") + p_shareCPFA(ROWS,"EE"))),
                             DATA(NUTS0,"FEDM",ROWS,%1)
* carbohydrates
                             * [(p_shareCPFA(ROWS,"NDF") + p_shareCPFA(ROWS,"NSC")) * 0.09414286
* crude protein
                             +  p_shareCPFA(ROWS,"CP")                              * 0.08237500
* fat
                             +  p_shareCPFA(ROWS,"EE")                              * 0.07060714]
* corrected for the missing ash
                             / (p_shareCPFA(ROWS,"NDF") + p_shareCPFA(ROWS,"NSC") + p_shareCPFA(ROWS,"CP") + p_shareCPFA(ROWS,"EE")))
                             / sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)) $ (DATA(NUTS0,"FEDM",ROWS,%1)
                              and (p_shareCPFA(ROWS,"NDF") + p_shareCPFA(ROWS,"NSC") + p_shareCPFA(ROWS,"CP") + p_shareCPFA(ROWS,"EE"))),DATA(NUTS0,"FEDM",ROWS,%1))
;

p_respFeedIntake(%2,FEED) $ ((not p_respFeedIntake(%2,FEED)) and sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)) $ (DATA(NUTS0,"FEDM",ROWS,%1)
                              and (p_shareCPFA(ROWS,"carbh") + p_shareCPFA(ROWS,"fat") + p_shareCPFA(ROWS,"crpr"))),DATA(NUTS0,"FEDM",ROWS,%1)))
                           =  sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)) $ (DATA(NUTS0,"FEDM",ROWS,%1)
                              and (p_shareCPFA(ROWS,"carbh") + p_shareCPFA(ROWS,"fat") + p_shareCPFA(ROWS,"crpr"))),
                             DATA(NUTS0,"FEDM",ROWS,%1)
* carbohydrates
                             * [p_shareCPFA(ROWS,"carbh") * 0.09414286
* crude protein
                             +  p_shareCPFA(ROWS,"crpr")  * 0.08237500
* fat
                             +  p_shareCPFA(ROWS,"fat")   * 0.07060714]
* corrected for the missing ash
                             / (p_shareCPFA(ROWS,"carbh") + p_shareCPFA(ROWS,"fat") + p_shareCPFA(ROWS,"crpr")))
                             / sum((FEED_TO_O(FEED,ROWS),map_rr(NUTS0,%2)) $ (DATA(NUTS0,"FEDM",ROWS,%1)
                              and (p_shareCPFA(ROWS,"carbh") + p_shareCPFA(ROWS,"fat") + p_shareCPFA(ROWS,"crpr"))),DATA(NUTS0,"FEDM",ROWS,%1))
;

* as default value we use a 21.75 kj per liter CO2 which leads to 0.09089655 kg CO2 per MJ (calculation equivalent like above)

p_respFeedIntake(%2,FEED) $ ((not p_respFeedIntake(%2,FEED))) = 0.09089655;
```

In CAPRI-MOD's notation: r_f = sum_o FEDM_o [(NDF + NSC) 0.0941 + CP 0.0824 + EE 0.0706] / (NDF + NSC + CP + EE) / sum_o FEDM_o over the bulk's products o with feed use and those shares, then the same with CPFA2's (CARBH, CRPR, FAT) where 0. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e6"></a>
## p_DryMatterContent (l. 123-130)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `p_dryMatterContent`: p_dryMatterContent(%2, ROWS) (and p_energyContent, the same rule for ENNE): the region's value at "Y", else its member state's.

```gams
* Assign DM content from DATA
$if not defined p_DryMatterContent p_DryMatterContent(%2,ROWS) = DATA(%2,"DRMA",ROWS,"Y");
p_DryMatterContent(%2,ROWS)  $ (NOT p_DryMatterContent(%2,ROWS)) = sum(MAP_RR(NUTS0,%2),DATA(NUTS0,"DRMA",ROWS,"Y"));

* Assign energy content from DATA

p_energyContent(%2,ROWS)  = DATA(%2,"ENNE",ROWS,"Y");
p_energyContent(%2,ROWS)  $ (NOT p_energyContent(%2,ROWS)) = sum(MAP_RR(NUTS0,%2),DATA(NUTS0,"ENNE",ROWS,"Y"));
```

Departures from CAPRI: none (p_DryMatterContent is not defined at compile time in the reports' call, so l. 124 assigns).

<a id="e7"></a>
## p_carbSeqBas (l. 228-234)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `p_carbSeqBas`: p_carbSeqBas(%2, CBIL, "CARB"): CAPREG's base-year carbon balance (DATA2 of res_%BAS%<CC>.gdx at "Y", 1000 t C), scaled to the simulation's UAA (the sequestration counts the land that stays agricultural).

```gams
p_carbSeqBas(%2,CBIL,"CARB") = DATACS(%2,CBIL,"CARB","Y");
p_carbSeqBas(%2,MCACT,"LEVL") = DATACS(%2,MCACT,"LEVL","Y");
p_carbSeqBas(%2,"UAAR","LEVL") = DATACS(%2,"UAAR","LEVL","Y");

* since the uaar changes and we want only consider emissions for not changing land uses we have to normalize the carbon balance to the uaar

p_carbSeqBas(%2,CBIL,"CARB") $ p_carbSeqBas(%2,"UAAR","LEVL") = p_carbSeqBas(%2,CBIL,"CARB") * DATA(%2,"UAAR","LEVL",%1) / p_carbSeqBas(%2,"UAAR","LEVL");
```

In CAPRI-MOD's notation: B_i = DATACS_i x UAAR / UAAR_base where UAAR_base. Departures from CAPRI: none (the crops' base levels, l. 229, are loaded and not used by approach B).

Departures from CAPRI: none (the crops' base levels, l. 229, are loaded and not used by approach B).

<a id="e8"></a>
## DATA (l. 268-287)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_MAACT_CARB`: DATA(%2, MAACT, "CARB", %1): an animal's carbon excreted per head (kg C), the feed's carbon and the young animals bought, less the CO2 respired; CAPRI leaves the products' retention and the enteric methane out (commented out, as below).

```gams
*       ---- C excretion by animals
*
   DATA(%2,MAACT,"CARB",%1) =
*       ---- feed intake
                                     sum(FEED, DATA(%2,MAACT,FEED,%1) * p_dryMatterContent(%2,FEED) * p_carbonContFeed(%2,FEED))
*       ---- animal input
                                  +  sum(IYANI,DATA(%2,MAACT,IYANI,%1) / 1000 * p_carbonContProd(IYANI))

*       ---- minus retention in animal products
*                                  -  sum(MEATPR $ p_carcLive(MAACT,MEATPR), DATA(%2,MAACT,MEATPR,%1) * p_shareCPFA(MEATPR,"water") / 100 * p_carbonContProd(MEATPR) / p_carcLive(MAACT,MEATPR))
*                                  -  sum(OYANI,DATA(%2,MAACT,OYANI,%1) / 1000 * p_carbonContProd(OYANI))
*                                  -  sum(OANIPR, DATA(%2,MAACT,OANIPR,%1) / 1000 * p_carbonContProd(OANIPR)
*                                     * [p_dryMatterContent(%2,OANIPR) $ p_dryMatterContent(%2,OANIPR) + (p_shareCPFA(OANIPR,"water") / 100) $ (not p_dryMatterContent(%2,OANIPR))])
*       ---- minus emisssions from enteric fermentation
*                                  -  DATA(%2,MAACT,"CH4ENT",%1) * 12/16
*       ---- minus animal respiration
                                  -  sum(FEED $ DATA(%2,MAACT,FEED,%1),
                                     DATA(%2,MAACT,FEED,%1) * p_energyContent(%2,FEED) * p_respFeedIntake(%2,FEED)) * 12/44
;
```

In CAPRI-MOD's notation: CARB_a = sum_f q_af dm_f c_f + sum_y n_ay / 1000 c_y - sum_f q_af e_f r_f 12/44, q the feed per head (kg), n the young animals per head (per 1000 head), e the energy (MJ per kg), r the respiration (kg CO2 per MJ). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e9"></a>
## DATA (l. 289-290)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_EXCRET_CARB`: DATA(%2, "EXCRET", "CARB", %1): the carbon excreted (1000 t C).

```gams
   DATA(%2,"EXCRET","CARB",%1)  =  sum(MAACT,DATA(%2,MAACT,"LEVL",%1) * DATA(%2,MAACT,"CARB",%1)) * 0.001;
;
```

Departures from CAPRI: none.

<a id="e10"></a>
## DATA (l. 292-301)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_MTRADE_CARB`: DATA(%2, "MTRADE", "CARB", %1) (%ManureTradeReporting% on, as with CAPRI's manure trade): the carbon of the manure traded, the excreted carbon x the share of the manure N traded (net exports, 1000 t N) in the manure N.

```gams
$iftheni  %ManureTradeReporting% == on

                DATA(%2,"MTRADE","CARB",%1) $ SUM( (MAACT) $ DATA(%2,MAACT,"LEVL",%1),  DATA(%2,MAACT,"LEVL",%1) * DATA(%2,MAACT,"MANN",%1))
* old check with Franz          =  sum(rall $ v_ManureNPKintraTrade.L(%2,rall), v_ManureNPKintraTrade.L(%2,rall) * p_NPKShareinManure(%2,"NITF"))
*                               make it general that it works for both the old and the new manure trade
                                =  DATA(%2,"MTRADE","NITF",%1)
                                /  (SUM( (MAACT) $ DATA(%2,MAACT,"LEVL",%1),  DATA(%2,MAACT,"LEVL",%1) * DATA(%2,MAACT,"MANN",%1)) *0.001)
*                               we take the share of traded nitrogen from manure to total produced nitrogen from manure and apply it to total carbon excreted
                                * DATA(%2,"EXCRET","CARB",%1);
$  endif
```

In CAPRI-MOD's notation: MTRADE_C = MTRADE_N / (sum_a L_a MANN_a 0.001) x EXCRET where the manure N is positive. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e11"></a>
## DATA (l. 324-328)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_CH4MAN_CARB`: DATA(%2, "CH4MAN", "CARB", %1): the carbon of manure management's methane (1000 t C), CH4MAN per head (kg CH4; DATA's, else EMISCALC's: the caller's).

```gams
*       ---- CH4, CO2 and other C emissions from manure management
*
   DATA(%2,"CH4MAN","CARB",%1)    = SUM( MAACT $ DATA(%2,MAACT,"LEVL",%1),DATA(%2,MAACT,"LEVL",%1)
                                             * (DATA(%2,MAACT,"CH4MAN",%1) + EMISCALC(%2,MAACT,"T","CH4MAN",%1) $ (not DATA(%2,MAACT,"CH4MAN",%1))))
                                             * 12/16 * 0.001;
```

Departures from CAPRI: none.

<a id="e12"></a>
## DATA (l. 333-335)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_CO2MAN_CARB`: DATA(%2, "CO2MAN", "CARB", %1): manure management's CO2 carbon, FarmAc's 37:63 to its methane carbon.

```gams
*   taken from the FarmAc model, see email from Nick Hutchings 2/5/2016
*   the formula is basically C_CO2MAN = C_CH4MAN * (1-0.63)/0.63 (0.63 is the proportion of the gaseous C that is emitted as CH4)
   DATA(%2,"CO2MAN","CARB",%1)    = DATA(%2,"CH4MAN","CARB",%1) * (1 - 0.63) / 0.63;
```

Departures from CAPRI: none.

<a id="e13"></a>
## DATA (l. 337-346)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_RUNANI_CARB`: DATA(%2, "RUNANI", "CARB", %1): the carbon run off from housing (1000 t C), N's runoff factors on the carbon excreted in the house.

```gams
*  runoff from housing, we assume the same runoff factors as for nitrogen
   DATA(%2,"RUNANI","CARB",%1)    =
*        ----  carbon excretion
                                     sum((map_rr(nuts0,%2),MAACT), DATA(%2,MAACT,"LEVL",%1) * DATA(%2,MAACT,"CARB",%1)
*        ----  from animals not on pastures
                                    * (1 - p_Nemidat(nuts0,MAACT,"N","TypeShare","Graz"))
*        ----  times the shares of manure management systems and te respective runoff factors
                                    * SUM(ManuType, p_Nemidat(nuts0,MAACT,"N","TypeShare",ManuType)
                                            * p_Nemidat(%2,MAACT,"N","Runoff",ManuType))) * 0.001
;
```

In CAPRI-MOD's notation: sum_a L_a CARB_a (1 - g_a) sum_m s_am rho_am x 0.001, g the grazing share and s the manure types' shares of the member state, rho the region's runoff factors (p_Nemidat(%2, ...), no member-state fallback). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e14"></a>
## DATA (l. 349-357)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_INPGRA_CARB`: DATA(%2, "INPGRA", "CARB", %1): the carbon dropped by grazing animals (1000 t C).

```gams
*       ---- C from mineral fertilizer and manure application and deposition of grazing animals
*

   DATA(%2,"INPGRA","CARB",%1) =
*        ----  carbon excretion
                                     sum((map_rr(nuts0,%2),MAACT), DATA(%2,MAACT,"LEVL",%1) * DATA(%2,MAACT,"CARB",%1)
*        ----  from animals not on pastures
                                    * p_Nemidat(nuts0,MAACT,"N","TypeShare","Graz")) * 0.001
;
```

Departures from CAPRI: none.

<a id="e15"></a>
## DATA (l. 359-360)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_LOSF_STRA`: DATA(%2, "LOSF", "STRA", %1): the straw not fed, production less feed use where both are positive.

```gams
DATA(%2,"LOSF","STRA",%1) $ (DATA(%2,"GROF","STRA",%1) and DATA(%2,"FEDM","STRA",%1) and (DATA(%2,"LOSF","STRA",%1) <> DATA(%2,"GROF","STRA",%1)-DATA(%2,"FEDM","STRA",%1)))
                           = DATA(%2,"GROF","STRA",%1)-DATA(%2,"FEDM","STRA",%1);
```

Departures from CAPRI: none.

<a id="e16"></a>
## DATA (l. 362-375)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_INPAPP_CARB`: DATA(%2, "INPAPP", "CARB", %1): the carbon applied with manure (1000 t C): excreted, with the straw not fed as bedding, less the grazing animals', the manure traded and manure management's losses.

```gams
   DATA(%2,"INPAPP","CARB",%1) =
*        ----  total carbon excretion
                                     DATA(%2,"EXCRET","CARB",%1)
*        ----  straw bedding (assuming all straw not fed will be used for bedding)
                                   + max(0,DATA(%2,"LOSF","STRA",%1)) * p_dryMatterContent(%2,"STRA") * p_carbonContProd("STRA")
*        ----  minus excretion on pastures
                                   - DATA(%2,"INPGRA","CARB",%1)
*        ---- minus manure exported plus manure imported
$ifi  %ManureTradeReporting% == on          - DATA(%2,"MTRADE","CARB",%1)
*        ----  minus carbon emissions from manure management
                                   - DATA(%2,"CH4MAN","CARB",%1)
                                   - DATA(%2,"CO2MAN","CARB",%1)
                                   - DATA(%2,"RUNANI","CARB",%1)
;
```

Departures from CAPRI: none (MTRADE as %ManureTradeReporting% on: the caller passes 0 without the manure trade).

<a id="e17"></a>
## DATA (l. 414-424)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_CRESID_CARB`: DATA(%2, "CRESID", "CARB", %1): the carbon of the crop residues (1000 t C): 40% of the residues' dry matter at "Y" (EMISCALC, capri_mod/environmental/equations/cropresidues.py), the catch crops' input (century model) and, with %ghgTechTill% = 1, the tillage options'.

```gams
*       ---- C in crop residues
*
*  we assume a carbon content of 40% for crop residues
   DATA(%2,"CRESID","CARB",%1) = sum(MCACT,DATA(%2,MCACT,"LEVL",%1) * (EMISCALC(%2,MCACT,"T","CRag","Y") * 0.4
                                                                         + EMISCALC(%2,MCACT,"T","CRbg","Y") * 0.4)) * 0.001
*  plus input from winter cover crops (values coming from century model)
                               +  DATA(%2,"CATC","LEVL",%1) * p_cInput(%2,"winterCov")
*  plus input from tillage measures (values coming from century model)
$ifi %ghgTechTill% == 1        + sum(mcact $ data(%2,mcact,"tillset","y"),data(%2,mcact,"levl",%1))
$ifi %ghgTechTill% == 1        * sum(mitiTechTill,v_miti.l(%2,"cropMiti",mitiTechTill,"co2seq") * p_cInput(%2,mitiTechTill))
;
```

In CAPRI-MOD's notation: sum_c L_c (CRag_c + CRbg_c) 0.4 x 0.001 + CATC cIn_wc + A_till sum_t share_t cIn_t, till {option: (share, cInput)} (None: %ghgTechTill% off). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e18"></a>
## p_ghgMiti (l. 665)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `p_ghgMiti_othImpact_CO2SEQ`: p_ghgMiti(%2, "catc", "WinterCov" | "cropMiti", mitiTechTill, "othImpact", "CO2SEQ") (%carbstep% = 1, approach B): an option's sequestration per ha (t CO2 per ha and year, negative), the century model's soil carbon change over the years from the base, at most 20.

```gams
p_ghgMiti(%2,"catc","WinterCov","othImpact","CO2SEQ") = (-1) * p_dSoc(%2,"winterCov") * Min(1,20/(CALYEA("20%SIM%")-CALYEA("BAS"))) * 44/12;
...
p_ghgMiti(%2,"cropMiti",mitiTechTill,"othImpact","CO2SEQ") = (-1) * p_dSoc(%2,mitiTechTill) * Min(1,20/(CALYEA("20%SIM%")-CALYEA("BAS"))) * 44/12;
```

Departures from CAPRI: none.

<a id="e19"></a>
## DATA (l. 696-705)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_MCACT_CO2SEQ`: DATA(%2, MCACT, "CO2SEQ", %1), approach B (%carbstep% = 2): the soil carbon sequestered per ha of every crop (kg CO2 per ha, negative: sequestered), the century model's slopes on the change of the residues' and the manure's carbon input from CAPREG's base, spread over the UAA. The same for every crop with a level (the caller's).

```gams
* first make sure that old values are canceled
   DATA(%2,MCACT,"CO2SEQ",%1) = 0;
* second consider effect of manure and crop residues (linearly distributed to the area)
   DATA(%2,MCACT,"CO2SEQ",%1) $ (DATA(%2,"UAAR","LEVL",%1) and DATA(%2,MCACT,"LEVL",%1)) =
*            Crop residues
                                   [(sum(MCACT1,(EMISCALC(%2,MCACT1,"T","CRag","Y") + EMISCALC(%2,MCACT1,"T","CRbg","Y"))  * 0.4
                                   * DATA(%2,MCACT1,"LEVL",%1)) - p_carbSeqBas(%2,"CRESID","CARB") * 1000)  * p_cSeqSlope(%2,"cResSlope") / Max(20,CALYEA("20%SIM%")-CALYEA("BAS"))
*            Manure input from grazing animals and manure application
                                   + (DATA(%2,"INPGRA","CARB",%1) + DATA(%2,"INPAPP","CARB",%1) - p_carbSeqBas(%2,"INPGRA","CARB") - p_carbSeqBas(%2,"INPAPP","CARB"))
                                   * 1000 * p_cSeqSlope(%2,"cManSlope") / Max(20,CALYEA("20%SIM%")-CALYEA("BAS"))] / DATA(%2,"UAAR","LEVL",%1) * 44/12 * (-1);
```

In CAPRI-MOD's notation: [(R - B_CRESID 1000) s_res / T + (INPGRA + INPAPP - B_INPGRA - B_INPAPP) 1000 s_man / T] / UAAR x 44/12 x (-1), R = sum_c (CRag_c + CRbg_c) 0.4 L_c (t C; the residues only, not the catch crops' input of CRESID), T = max(20, CALYEA(sim) - CALYEA(BAS)), B CAPREG's base (p_carbSeqBas). 0 without UAAR. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e20"></a>
## DATA (l. 706-715)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_MCACT_CO2SEQ_WinterCov`: The winter cover's term of DATA(%2, MCACT, "CO2SEQ", %1) (%ghgTechWinterCov% = 1, %premCapMitTech% off): per ha of the crops other than grassland (GRAE, GRAI), the option's sequestration on the catch crops above the initial share (kg CO2 per ha).

```gams
* the effect from winter cover is allocated to crop products (not to grassland) and to catc
$iftheni %ghgTechWinterCov% == 1
   DATA(%2,MCACT,"CO2SEQ",%1) $ ((not sameas(MCACT,"GRAE")) and (not sameas(MCACT,"GRAI"))
                                  and sum(MCACT1 $ ((not sameas(MCACT1,"GRAE")) and (not sameas(MCACT1,"GRAI"))),DATA(%2,MCACT1,"LEVL",%1)) and DATA(%2,MCACT,"LEVL",%1)) =
                                     DATA(%2,MCACT,"CO2SEQ",%1)
                                   + p_ghgMiti(%2,"catc","WinterCov","othImpact","CO2SEQ")
                                   * (DATA(%2,"CATC","LEVL",%1)
$ifi not %premCapMitTech% == on    - p_ghgMiti(%2,"CATC","WinterCov","CO2SEQ","IniShare") * DATA(%2,"UAAR","LEVL",%1))
$ifi %premCapMitTech% == on        - p_ghgMiti(%2,"CATC","WinterCov","CO2SEQ","IniShareNoAECM") * DATA(%2,"UAAR","LEVL",%1))
                                    / sum(MCACT1 $ ((not sameas(MCACT1,"GRAE")) and (not sameas(MCACT1,"GRAI"))),DATA(%2,MCACT1,"LEVL",%1)) * 1000;
```

In CAPRI-MOD's notation: o_wc (CATC - s0 UAAR) / sum_{c not grass} L_c x 1000, where that area. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e21"></a>
## DATA (l. 720-727)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_MCACT_CO2SEQ_Till`: The tillage options' term of DATA(%2, MCACT, "CO2SEQ", %1) (%ghgTechTill% = 1, %premCapMitTech% off), for the crops of the tillage set (DATA(%2, MCACT, "tillset", "Y")): their sequestration per ha on the shares above the initial (kg CO2 per ha).

```gams
* the effect from tillage measures is allocated to crop products (not to grassland)
$iftheni %ghgTechTill% == 1
   DATA(%2,MCACT,"CO2SEQ",%1) $ DATA(%2,MCACT,"tillset","Y")  =
                                     DATA(%2,MCACT,"CO2SEQ",%1)
                                   + sum(mitiTechTill,p_ghgMiti(%2,"cropMiti",mitiTechTill,"othImpact","CO2SEQ")
                                   * (v_miti.l(%2,"cropMiti",mitiTechTill,"co2seq")
$ifi not %premCapMitTech% == on    - p_ghgMiti(%2,"cropMiti",mitiTechTill,"CO2SEQ","IniShare"))) * 1000;
$ifi %premCapMitTech% == on        - p_ghgMiti(%2,"cropMiti",mitiTechTill,"CO2SEQ","IniShareNoAECM"))) * 1000;
```

In CAPRI-MOD's notation: sum_t o_t (share_t - s0_t) x 1000, till {option: (othImpact, share, IniShare)}. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e22"></a>
## DATA (l. 730-738)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_MCACT_CO2SEQ_Biod`: The landscape features' term of DATA(%2, MCACT, "CO2SEQ", %1) (%ghgTechBiod% = 1, %premCapMitTech% off), for the crops other than grassland (GRAE, GRAI): their sequestration per ha on the shares above the initial (kg CO2 per ha).

```gams
* the effect of landscape elements is allocated to crop products (not to grassland)
$iftheni %ghgTechBiod% == 1
   DATA(%2,MCACT,"CO2SEQ",%1) $ ((not sameas(mcact,"grae")) and (not sameas(mcact,"grai")))
                                   =  DATA(%2,MCACT,"CO2SEQ",%1)
                                   + sum(mitiTechBiod,p_ghgMiti(%2,"cropMiti",mitiTechBiod,"othImpact","CO2SEQ")
                                   * (v_miti.l(%2,"cropMiti",mitiTechBiod,"bioDiv")
$ifi not %premCapMitTech% == on    - p_ghgMiti(%2,"cropMiti",mitiTechBiod,"bioDiv","IniShare"))) * 1000;
$ifi %premCapMitTech% == on        - p_ghgMiti(%2,"cropMiti",mitiTechBiod,"bioDiv","IniShareNoAECM"))) * 1000;
$endif;
```

In CAPRI-MOD's notation: sum_f o_f (share_f - s0_f) x 1000, biod {feature: (othImpact, share, IniShare)}. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e23"></a>
## DATA (l. 740-749)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_MCACT_CO2SEQ_Buff`: The buffer strips' term of DATA(%2, MCACT, "CO2SEQ", %1) (%ghgTechBuff% = 1, %premCapMitTech% off), for the crops other than grassland: their sequestration per ha on the shares above the initial, halved (one strip serves both targets; kg CO2 per ha).

```gams
* the effect of buffer strips is allocated to crop products (not to grassland)
$iftheni %ghgTechBuff% == 1
   DATA(%2,MCACT,"CO2SEQ",%1) $ ((not sameas(mcact,"grae")) and (not sameas(mcact,"grai")))
                                   =  DATA(%2,MCACT,"CO2SEQ",%1)
                                   + sum((mitiTechBuff,targNitr),p_ghgMiti(%2,"cropMiti",mitiTechBuff,"othImpact","CO2SEQ")
* since buffer strips are defined independently for mineral fertilizers and manure we need to divide by two
                                   * (v_miti.l(%2,"cropMiti",mitiTechBuff,targNitr)
$ifi not %premCapMitTech% == on    - p_ghgMiti(%2,"cropMiti",mitiTechBuff,targNitr,"IniShare"))) * 1000 / 2;
$ifi %premCapMitTech% == on        - p_ghgMiti(%2,"cropMiti",mitiTechBuff,targNitr,"IniShareNoAECM"))) * 1000 / 2;
$endif;
```

In CAPRI-MOD's notation: sum_(k, target) o_k (share - s0) x 1000 / 2, buff {(class, target): (othImpact, share, IniShare)}. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e24"></a>
## DATA (l. 751-756)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_GRSACT_CO2SEQ_Graz`: Rotational grazing's term of DATA(%2, GRSACT, "CO2SEQ", %1) (%ghgTechGraz% = 1): per ha of the grassland activities, the sequestration on the share above the initial (kg CO2 per ha).

```gams
* effect of grazing management
$iftheni %ghgTechGraz% == 1
   DATA(%2,GRSACT,"CO2SEQ",%1)     = DATA(%2,GRSACT,"CO2SEQ",%1)
                                   + p_ghgMiti(%2,"grasMiti","rotGraz","othImpact","CO2SEQ")
                                   * (v_miti.l(%2,"grasMiti","rotGraz","co2seq") - p_ghgMiti(%2,"grasMiti","rotGraz","co2seq","IniShare")) * 1000;
$endif;
```

Departures from CAPRI: none.

<a id="e25"></a>
## DATA (l. 758-764)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_MCACT_CO2SEQ_BioChar`: Biochar's term of DATA(%2, MCACT, "CO2SEQ", %1) (%ghgTechBioChar% = 1), for the crops other than grassland: the sequestration per ha on the share above the initial (kg CO2 per ha).

```gams
* the effect of biochar is allocated to crop products (not to grassland)
$iftheni %ghgTechBioChar% == 1
   DATA(%2,MCACT,"CO2SEQ",%1) $ ((not sameas(mcact,"grae")) and (not sameas(mcact,"grai")))
                                   =  DATA(%2,MCACT,"CO2SEQ",%1)
                                   + p_ghgMiti(%2,"uaarMiti","bioChar","othImpact","CO2SEQ")
                                   * (v_miti.l(%2,"uaarMiti","bioChar","co2seq") - p_ghgMiti(%2,"uaarMiti","bioChar","CO2SEQ","IniShare")) * 1000;
$endif;
```

Departures from CAPRI: none.

<a id="e26"></a>
## DATA (l. 766-768)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_OFAR_CO2SEQ_LegSh`: The legume share's term of DATA(%2, "OFAR", "CO2SEQ", %1) (%ghgTechLegSh% not 0): the option's sequestration on other arable fodder (kg CO2 per ha, subtracted).

```gams
* the effect from legumes share goes to ofar
$iftheni not %ghgTechLegSh%==0
   DATA(%2,"OFAR","CO2SEQ",%1) $ DATA(%2,"OFAR","LEVL",%1) = DATA(%2,"OFAR","CO2SEQ",%1) - p_ghgMiti(%2,"OFAR","LegSh","othImpact","CO2SEQ") *  v_Miti.l(%2,"OFAR","Legsh","BioFix") * 1000;
```

In CAPRI-MOD's notation: - o_leg x v_Miti(OFAR, LegSh, BioFix) x 1000 (the term to add). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e27"></a>
## DATA (l. 770-771)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_GROF_CO2SEQ`: DATA(%2, "GROF", "CO2SEQ", %1): the region's sequestration (1000 t CO2).

```gams
* calculate the grof position since agg_gases.gms is called before
   DATA(%2,"GROF","CO2SEQ",%1) = sum(MCACT, DATA(%2,MCACT,"CO2SEQ",%1) * DATA(%2,MCACT,"LEVL",%1)) * 0.001;
```

Departures from CAPRI: none.

<a id="e28"></a>
## DATA (l. 773-776)

CAPRI-MOD: `capri_mod/environmental/equations/calc_cbalance.py`, `DATA_CO2SOI_remaining`: DATA(%2, "GRSGRS" | "CRPCRP", "CO2SOI", %1): the land use accounts' soil carbon of grassland remaining grassland (GRSACT less IHISGR) and of cropland remaining cropland (MCACT less GRAE, GRAI): the crops' CO2SEQ x level over the transition's level (kg CO2 per ha of the transition).

```gams
* fill respective positions for lulucf (grassland remaining grassland and cropland remaining cropland)
   DATA(%2,"GRSGRS","CO2SOI",%1) $ DATA(%2,"GRSGRS","LEVL",%1) = sum(GRSACT $ (not sameas(GRSACT,"IHISGR")), DATA(%2,GRSACT,"CO2SEQ",%1) * DATA(%2,GRSACT,"LEVL",%1)) / DATA(%2,"GRSGRS","LEVL",%1);
   DATA(%2,"CRPCRP","CO2SOI",%1) $ DATA(%2,"CRPCRP","LEVL",%1) = sum(MCACT $ ((not sameas(MCACT,"GRAE")) and (not sameas(MCACT,"GRAI"))),
                                  DATA(%2,MCACT,"CO2SEQ",%1) * DATA(%2,MCACT,"LEVL",%1)) / DATA(%2,"CRPCRP","LEVL",%1);
```

In CAPRI-MOD's notation: sum_{c in acts} CO2SEQ_c L_c / L_luc where L_luc. Departures from CAPRI: none.

Departures from CAPRI: none.
