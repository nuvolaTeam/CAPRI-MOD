# reports/sol_simy.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/reports/sol_simy.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 55 quoted blocks, 0 of them equations; 5 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [181-190](#e1) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_ProfitLandUse` | departure |
| [254-257](#e2) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_FEED_SIMY` | ported |
| [305-309](#e3) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_NETF_FNUT` | ported |
| [315](#e4) | `DATA` | `capri_mod.coupling.equations.sol_simy_ms.DATA_NETF_FNUT_MSAGG` | ported |
| [685-687](#e5) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_GROF_IO` | ported |
| [753](#e6) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_UVAG_FODDO` | ported |
| [789-791](#e7) | `DATA` | `capri_mod.coupling.equations.sol_simy_ms.DATA_INTF_IYANI` | ported |
| [793-795](#e8) | `DATA` | `capri_mod.coupling.equations.sol_simy_ms.DATA_INTF_OYANI` | ported |
| [797-799](#e9) | `DATA` | `capri_mod.coupling.equations.sol_simy_ms.DATA_NETF_OYANI` | ported |
| [864-866](#e10) | `DATA` | `capri_mod.coupling.equations.sol_simy_ms.DATA_INTF_FNUT` | ported |
| [872-874](#e11) | `DATA` | `capri_mod.coupling.equations.sol_simy_ms.DATA_LOSF_FOUT` | ported |
| [1049-1072](#e12) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_cost` | ported |
| [1094-1126](#e13) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_cost_GainsTechFert` | ported |
| [1129-1132](#e14) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_cost_UreaSubst` | ported |
| [1134-1135](#e15) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_cost_till` | ported |
| [1146-1153](#e16) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_cost_catc` | ported |
| [1155-1164](#e17) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_cost_idlHis` | ported |
| [1169-1183](#e18) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_revenue` | ported |
| [1185-1208](#e19) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_revenue_GainsTechFert` | ported |
| [1210-1235](#e20) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_pmpcost` | ported |
| [1258-1287](#e21) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_pmpcost_GainsTechFert` | ported |
| [1291-1294](#e22) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_pmpcost_UreaSubst` | ported |
| [1296-1297](#e23) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_pmpcost_till` | ported |
| [1308-1313](#e24) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_pmpcost_idlHis` | ported |
| [1315-1319](#e25) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_pmpcost_catc` | ported |
| [1327-1341](#e26) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_subsidy` | ported |
| [1358-1381](#e27) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_subsidy_GainsTechFert` | ported |
| [1385-1387](#e28) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_subsidy_UreaSubst` | ported |
| [1389-1390](#e29) | `p_ghgMiti` | `capri_mod.coupling.equations.sol_simy.p_ghgMiti_emisAll_subsidy_till` | ported |
| [1429](#e30) | `data` | `capri_mod.coupling.equations.sol_simy.DATA_mitiSubs` | ported |
| [1433-1434](#e31) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_PRME_mitiSubs` | ported |
| [1449-1453](#e32) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_UVAG_mitiRepRowsQ` | ported |
| [1455-1461](#e33) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_mitiI` | ported |
| [1463-1465](#e34) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_mitiO` | ported |
| [1889-1892](#e35) | `DATA` | `capri_mod.coupling.equations.sol_simy_ms.DATA_SEDF_O_SIMY` | ported |
| [1897-1898](#e36) | `DATA` | `capri_mod.coupling.equations.sol_simy_ms.DATA_LOSF_O_SIMY` | ported |
| [1964-1970](#e37) | `CalNetf` | `capri_mod.coupling.equations.sol_simy_ms.DATA_NETF_MS` | ported |
| [2317-2322](#e38) | `DATA` | `capri_mod.coupling.equations.sol_simy_ms.DATA_BALPOS_REGAGG` | ported |
| [2365-2368](#e39) | `DATA` | `capri_mod.coupling.equations.sol_simy_ms.DATA_UVAG_REGAGG` | ported |
| [2389-2390](#e40) | `DATA` | `capri_mod.coupling.equations.sol_simy_ms.DATA_UVAP_MS` | ported |
| [2394-2398](#e41) | `p_dataCopy` | `capri_mod.coupling.equations.sol_simy_ms.DATA_UVAP_REGAGG` | ported |
| [2400-2403](#e42) | `p_dataCopy` | `capri_mod.coupling.equations.sol_simy_ms.DATA_UVAB_REGAGG` | ported |
| [2547](#e43) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_EAAP_IO` | ported |
| [2548](#e44) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_EAAB_IO` | ported |
| [2549](#e45) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_EAAG_IO` | departure |
| [2552-2554](#e46) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_EAAP_PRMDE` | ported |
| [2557](#e47) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_GEAAC_TOOU` | not stated |
| [2558](#e48) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_GEAAC_TOIN` | not stated |
| [2560](#e49) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_EAAP_GVAP` | not stated |
| [2561](#e50) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_EAAB_GVAB` | not stated |
| [2562](#e51) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_EAAP_MGVA` | not stated |
| [2564-2566](#e52) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_EAAG_MGVA` | not stated |
| [2578-2579](#e53) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_EAAG_OBJE` | departure |
| [2586-2587](#e54) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_AGGT_MGVA` | departure |
| [2590-2595](#e55) | `DATA` | `capri_mod.coupling.equations.sol_simy.DATA_EAAG_agProdSurplus` | departure |

<a id="e1"></a>
## DATA (l. 181-190)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_ProfitLandUse`: DATA(RU, "ProfitLandUse", "LAND", SIMY): the land rents, each land type's area x its rent at the solution, the dual of its land row less that of its lower bound (sequences over the land types in the same order; EUR/ha x 1000 ha = EUR 1000).

```gams
   DATA(RU,"ProfitLandUse","LAND","%SIMY%")      = DATA(RU,"UAAR","levl","%SIMY%")*DATA(RU,"UAAR","d_area","Y")*0.001;
*                                                   hypothetical rent if ASYM were completely used for non-ag:
*                                                   Note: valuing ASYM with the agric rent x fac should give total ProfitLandUse>0
   DATA(RU,"ProfitLandUse","INPE","%SIMY%")      = (DATA(RU,"asym","levl","y")*DATA(RU,"UAAR","d_area","Y")  *20
*                                                   opportunity cost as part of ASYM was not used for non-ag but for UAAR:
                                                   - v_landSupCost.l(RU)) * 0.001
*                                                   The previous calculation may still miss the transformation cost
*                                                   between agricultural land types, see branch f2f, r9566:
*                                                  - v_pmpCostLandMarket.l(ru)) * 0.001
                                                 ;
```

In CAPRI-MOD's notation: RENT = sum_t (d_t - d_t^lo) A_t over ARAC, GRAS, FRUN. Departures from CAPRI: per land type with its own dual (CAPRI's UAAR x one d_area); the non-agricultural part (INPE, l. 184-190) not computed; the caller's units (EUR 1000, CAPRI's million EUR x 0.001).

Departures from CAPRI: per land type with its own dual (CAPRI's UAAR x one d_area); the non-agricultural part (INPE, l. 184-190) not computed; the caller's units (EUR 1000, CAPRI's million EUR x 0.001).

<a id="e2"></a>
## DATA (l. 254-257)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_FEED_SIMY`: DATA(RU, MAACT, FEED, SIMY) of an activity with a level: the feed per head of the solution, the technologies' feed input coefficients weighted by their levels over the activity's level (kg per head). The report's digestibility and gases (l. 1627 on) take their rations from here.

```gams
*
   DATA(RU,MAACT,FEED,"%SIMY%") $ DATA(RU,MAACT,"LEVL","%SIMY%")
            = SUM(A $ p_maxFeedShare(RU,MAACT,A,FEED), v_feedInpCoeff.L(RU,MAACT,A,FEED)*v_actLevl.L(RU,MAACT,A))
                      / DATA(RU,MAACT,"LEVL","%SIMY%");
```

Departures from CAPRI: none.

<a id="e3"></a>
## DATA (l. 305-309)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_NETF_FNUT`: DATA(RU, "NETF", FNUT, SIMY): a region's net trade of a mineral fertiliser at the solution, its purchases (kt of N, P2O5, K2O).

```gams
*
*  ---- purchases of mineral fertilisers for current scenario
*       (netf for other scenarios and base year from data base in fortran.gms)
*
   DATA(RU,"NETF",FNUT,"%SIMY%")       = -v_netPutQuant.L(RU,FNUT);
```

In CAPRI-MOD's notation: NETF_n = - v_netPutQuant_n, v_netPutQuant negative for a purchase (CAPRI's sign); the model's regional NLP holds the purchases as a non-negative column P (supply/capri_regional_nlp.py, fertDistMine_), so the caller passes v_netPutQuant = - P / 1000 (t to kt). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e4"></a>
## DATA (l. 315)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy_ms.py`, `DATA_NETF_FNUT_MSAGG`: DATA(MSAGG, "NETF", FNUT, SIMY): a member state's mineral fertiliser purchases, the sum over its regions' (kt).

```gams
DATA(MSAGG,"NETF",FNUT,"%SIMY%")       = SUM(MAP_RR(MSAGG,NUTS2), DATA(NUTS2,"NETF",FNUT,"%SIMY%"));
```

Departures from CAPRI: none.

<a id="e5"></a>
## DATA (l. 685-687)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_GROF_IO`: DATA(RUNR, "GROF", IO, SIMY): a regional unit's gross production or use of an item, the activities' coefficients x their levels (sequences over the activities with the item, in the same order; 1000 t for a coefficient in kg per ha or head x a level in 1000 ha or heads, EUR million for a value in EUR per ha or head).

```gams
DATA(RUNR,"GROF",IO,"%SIMY%") $ SUM(PACT_TO_IO(MPACT,IO),1)
        = SUM( PACT_TO_IO(MPACT,IO) $ p_dataCopy(RUNR,MPACT,IO,"%SIMY%"),
                p_dataCopy(RUNR,MPACT,IO,"%SIMY%") * p_DataCopy(RUNR,MPACT,"LEVL","%SIMY%")) * 0.001;
```

In CAPRI-MOD's notation: GROF_i = 0.001 sum_a coef_a,i L_a. Departures from CAPRI: none in the statement; the caller passes the model's coefficients at the solution (income I2, capri_mod/income/eaa.py).

Departures from CAPRI: none in the statement; the caller passes the model's coefficients at the solution (income I2, capri_mod/income/eaa.py).

<a id="e6"></a>
## DATA (l. 753)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_UVAG_FODDO`: DATA(RU, "UVAG", FODDO, SIMY): a fodder's unit value as a crop's output at the solution (EUR per t produced): the dual of its balance per t fed less the share the farm loses or does not feed, plus the baseline run's markup.

```gams
DATA(RU,"UVAG",FODDO,"%SIMY%") = DATA(RU,"PSHW",FODDO,"%SIMY%") * (1-p_onFarmShare(RU,FODDO)) + FODDMARKUP(RU,FODDO);

DATA(RU,"UVAG",FODDI,"%SIMY%") $ SUM(FEED_TO_O(FODDI,FODDO), (1-p_onFarmShare(RU,FODDO)))
  = SUM(FEED_TO_O(FODDI,FODDO), DATA(RU,"UVAG",FODDO,"%SIMY%") * 1/(1-p_onFarmShare(RU,FODDO)));
```

In CAPRI-MOD's notation: UVAG(FODDO) = PSHW x (1 - p_onFarmShare) + FODDMARKUP, and the fed fodder's UVAG(FODDI) = UVAG(FODDO) / (1 - p_onFarmShare); p_onFarmShare = (SEDF + SEDM + LOSF) / GROF of the member state at the year (supply/pmp.gms l. 41-49, capri_mod/supply/equations/pmp.py). A fodder crop's output per ha is then YILD x UVAG(FODDO) = YILD x (1 - p_onFarmShare) x PSHW + YILD x FODDMARKUP: where the member state feeds all the fodder it does not lose or sow, YILD x (1 - p_onFarmShare) is the fed fodder per ha of the model's fodder balance (SUPBAL_, u_t_per_ha; Denmark's other fodder at 2030: 34.93 t produced per ha, CAPRI's 1 - LOSF / GROF = 0.3761, 13.14 t not lost); where part goes to other uses (Germany's fodder maize to biogas) the fed fodder is less.

Departures from CAPRI: none in the statement. FODDMARKUP is 0 in the model's runs, as in CAPRI's simulations that the model reproduces: CAPRI's 2030 reference and Green Deal step value Denmark's fodders at PSHW x (1 - LOSF / GROF) exactly (other fodder 18.69 = 49.69 x 0.3761 EUR/t in the reference, 19.93 = 52.99 x 0.3761 in the Green Deal step; dataOut, a check only), while its baseline run stored markups of 31.0 (FODDMARKUP_21730DKdefaulta.gdx). The simulation loads FODDMARKUP_<BAS><SIM><reg_agg>... without the country code (capmod/create_sim_ini_gdx.gms l. 519) and the baseline writes one file per country (l. 748 above), so the simulations ran without them (KNOWN_ISSUES K213).

<a id="e7"></a>
## DATA (l. 789-791)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy_ms.py`, `DATA_INTF_IYANI`: DATA(MS, "INTF", IYANI, SIMY): the young animals bought (the inputs IYANI) are internal use of the farms.

```gams
*      --- internal use of the young animal side always covered by "internal use"
*
   DATA(MS,"INTF",IYANI,"%SIMY%") = DATA(MS,"GROF",IYANI,"%SIMY%");
```

Departures from CAPRI: none.

<a id="e8"></a>
## DATA (l. 793-795)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy_ms.py`, `DATA_INTF_OYANI`: DATA(MS, "INTF", OYANI, SIMY): the young animals' internal use on the output side, the internal use of the inputs they map to (O_TO_YANI; a sequence).

```gams
*      --- .. which is identical to internal use on the output side
*
   DATA(MS,"INTF",OYANI,"%SIMY%") = SUM( O_TO_YANI(OYANI,IYANI), DATA(MS,"INTF",IYANI,"%SIMY%"));
```

Departures from CAPRI: none.

<a id="e9"></a>
## DATA (l. 797-799)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy_ms.py`, `DATA_NETF_OYANI`: DATA(MS, "NETF", OYANI, SIMY): the young animals' net trade, their production less their internal use.

```gams
*      --- the differences to own production is "net trade"
*
   DATA(MS,"NETF",OYANI,"%SIMY%") = DATA(MS,"GROF",OYANI,"%SIMY%") - DATA(MS,"INTF",OYANI,"%SIMY%");
```

Departures from CAPRI: none.

<a id="e10"></a>
## DATA (l. 864-866)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy_ms.py`, `DATA_INTF_FNUT`: DATA(RS, "INTF", FNUT, SIMY): a region's or member state's internal use of the fertiliser nutrients, its need (GROF) less its purchases (NETF).

```gams
*  ---- internal use of organic fertiliser per region
*
   DATA(RS,"INTF",FNUT,"%SIMY%") = DATA(RS,"GROF",FNUT,"%SIMY%") - DATA(RS,"NETF",FNUT,"%SIMY%");
```

In CAPRI-MOD's notation: INTF = GROF - NETF (kt). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e11"></a>
## DATA (l. 872-874)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy_ms.py`, `DATA_LOSF_FOUT`: DATA(RS, "LOSF", FOUT, SIMY): the losses of the manure outputs (MANN, MANP, MANK), their production less their internal use (the manure applied, v_fertDist's EXCR at l. 870).

```gams
*       ---- v_lossQuant of organic fertiliser per region
*
   DATA(RS,"LOSF",FOUT,"%SIMY%") = DATA(RS,"GROF",FOUT,"%SIMY%") - DATA(RS,"INTF",FOUT,"%SIMY%");
```

In CAPRI-MOD's notation: LOSF = GROF - INTF, so the manure's NETF = GROF - LOSF - INTF (DATA_NETF_MS) is 0 at any INTF. Departures from CAPRI: none (the split between INTF and LOSF does not enter the accounts).

Departures from CAPRI: none (the split between INTF and LOSF does not enter the accounts).

<a id="e12"></a>
## p_ghgMiti (l. 1049-1072)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_cost`: p_ghgMiti(RU, PACT, allMitiTech, "emisAll", "cost") of an option other than NOC: its accounting cost per unit of the activity at the solution, summed over the option's targets (EUR per ha or per head), which the report books as the input mitiI (l. 1459-1461) and the income's TOIN counts.

```gams
*  for animal activities and rice the costs follow from the cost function used in the supply model using the optimal implementation shares
*  NOTE: We use PACT, not MPACT to assign cropMiti and grasMiti in two steps, here the total ,and subsequently disaggreegated to crops
   p_ghgMiti(RU,PACT,allMitiTech,"emisAll","cost") $ ((not sameas(allMitiTech,"NOC")))
            = sum((R_RAGG(RU,MS),mitiTech_map(MS,PACT,allMitiTech,mitiTarget)),
                   [ (  p_ghgMiti(RU,PACT,allMitiTech,mitiTarget,"costParLin")
                      + p_ghgMiti(MS,PACT,allMitiTech,mitiTarget,"costParLin")
                     $ (NOT p_ghgMiti(RU,PACT,allMitiTech,mitiTarget,"costParLin"))) * v_miti.l(RU,PACT,allMitiTech,mitiTarget)
*                   special factor for option GENET_REP which is expressed relative to the young cow price, see envind\breeding.gms
                   * (  1                      $ (NOT SAMEAS(allMitiTech,"Genet_rep"))
                     +  p_uvagScen(MS,"YCOW")  $      SAMEAS(allMitiTech,"Genet_rep") )
                   + (  p_ghgMiti(RU,PACT,allMitiTech,mitiTarget,"costParSqr")
                     +  p_ghgMiti(MS,PACT,allMitiTech,mitiTarget,"costParSqr")
                     $ (NOT p_ghgMiti(RU,PACT,allMitiTech,mitiTarget,"costParSqr")))*.5*v_miti.l(RU,PACT,allMitiTech,mitiTarget)**2]
*                   scaling factors where costs are not yet expressed per activity level
                 * [ (  (DATA(RU,PACT,"DAYS","%SIMY%")/365)               $ (not SupplTech(allMitiTech))
*                 Dry Matter consumption times Fat share of Dry matter = Fat consumption
                      + (  p_animReq(RU,PACT,"T","DRMA") * p_animProdDays(RU,PACT,"T") / 1000
                         * p_emisFeed(RU,PACT,"T",allMitiTech,"ShrOfDM")) $ (  SupplTechTot(allMitiTech)
                                                                              $ mitiTech_map(MS,PACT,allMitiTech,"CH4ENT"))
                      )  $      AACT(PACT)

                    + 1  $ (not AACT(PACT)) ]
                     );
   option kill = p_uvagScen;
```

Departures from CAPRI: none.

<a id="e13"></a>
## p_ghgMiti (l. 1094-1126)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_cost_GainsTechFert`: p_ghgMiti(RU, MCACT, GainsTechFert, "emisAll", "cost") of a crop with a level: the fertiliser option's cost per ha, its cost per t of mineral N times the crop's mineral N, and per t of manure N times its manure N, each on the application before the options (EUR/ha).

```gams
*
*  for crop activities the mitigation costs related to mineral fertiliser will be distributed according to the estimated distribution
   p_ghgMiti(RU,MCACT,GainsTechFert,"emisAll","cost") $ DATA(RU,MCACT,"LEVL","%SIMY%")
*             cost per ton of mineral feriliser use
            = sum((R_RAGG(RU,MS),mitiTech_map(MS,"cropMiti",GainsTechFert,targFertSyn)),
                   [ (  p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertSyn,"costParLin")
                     +  p_ghgMiti(MS,"cropMiti",GainsTechFert,targFertSyn,"costParLin")
                     $ (NOT p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertSyn,"costParLin"))) * v_miti.l(RU,"cropMiti",GainsTechFert,targFertSyn)
                   + (  p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertSyn,"costParSqr")
                     +  p_ghgMiti(MS,"cropMiti",GainsTechFert,targFertSyn,"costParSqr")
                     $ (NOT p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertSyn,"costParSqr")))*.5*v_miti.l(RU,"cropMiti",GainsTechFert,targFertSyn)**2])
*             mineral fertiliser is given in kg/ha=>
            * DATA(RU,MCACT,"NMIN","%SIMY%")/1000
*             costs are calculated on the basis of ex-ante (without mitigation technologies) mineral fertilizer application
            * (1 + sum((gainsTechFert1,R_RAGG(RU,MS)), (p_ghgMiti(RU,"cropMiti",gainsTechFert1,"othImpact","NMIN")
            + p_ghgMiti(MS,"cropMiti",gainsTechFert1,"othImpact","NMIN") $ (not p_ghgMiti(RU,"cropMiti",gainsTechFert1,"othImpact","NMIN")))
            * v_Miti.l(RU,"cropmiti",gainsTechFert1,"N2OSYN")))
*             cost per ton of manure use
            + sum((R_RAGG(RU,MS),mitiTech_map(MS,"cropMiti",GainsTechFert,targFertMan)),
                   [ (  p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertMan,"costParLin")
                     +  p_ghgMiti(MS,"cropMiti",GainsTechFert,targFertMan,"costParLin")
                     $ (NOT p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertMan,"costParLin"))) * v_miti.l(RU,"cropMiti",GainsTechFert,targFertMan)
                   + (  p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertMan,"costParSqr")
                     +  p_ghgMiti(MS,"cropMiti",GainsTechFert,targFertMan,"costParSqr")
                     $ (NOT p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertMan,"costParSqr")))*.5*v_miti.l(RU,"cropMiti",GainsTechFert,targFertMan)**2])
*             manure is given in kg/head=>
            * DATA(RU,MCACT,"NMAN","%SIMY%")/1000
*             costs are calculated on the basis of ex-ante (without mitigation technologies) manure application
            * (1 + sum((gainsTechFert1,R_RAGG(RU,MS)), (p_ghgMiti(RU,"cropMiti",gainsTechFert1,"othImpact","NMAN")
            + p_ghgMiti(MS,"cropMiti",gainsTechFert1,"othImpact","NMAN") $ (not p_ghgMiti(RU,"cropMiti",gainsTechFert1,"othImpact","NMAN")))
            * v_Miti.l(RU,"cropmiti",gainsTechFert1,"N2OMAN")));
```

Departures from CAPRI: none.

<a id="e14"></a>
## p_ghgMiti (l. 1129-1132)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_cost_UreaSubst`: p_ghgMiti(RU, MCACT, "UreaSubst", "emisAll", "cost") of a crop with a level: the urea substitution's cost, the region's parameters at the share of cropMiti (EUR per unit of the crop).

```gams
p_ghgMiti(RU,MCACT,"UreaSubst","emisAll","cost") $ DATA(RU,MCACT,"LEVL","%SIMY%")
         = sum(mitiTech_map(RU,MCACT,"UreaSubst",mitiTarget),
            p_ghgMiti(RU,"cropMiti","UreaSubst",mitiTarget,"costParLin") * v_miti.l(RU,"cropMiti","UreaSubst",mitiTarget)
          + p_ghgMiti(RU,"cropMiti","UreaSubst",mitiTarget,"costParSqr") *.5 * v_miti.l(RU,"cropMiti","UreaSubst",mitiTarget)**2);
```

Departures from CAPRI: none.

<a id="e15"></a>
## p_ghgMiti (l. 1134-1135)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_cost_till`: p_ghgMiti(RU, MCACT, mitiTechTill, "emisAll", "cost") of a crop with a level and a tillage set: cropMiti's cost of the tillage option (p_ghgMiti_emisAll_cost with PACT cropMiti), else none (0).

```gams
p_ghgMiti(RU,MCACT,mitiTechTill,"emisAll","cost") $ (DATA(RU,MCACT,"LEVL","%SIMY%") and DATA(RU,MCACT,"Tillset","Y"))
         = p_ghgMiti(RU,"cropMiti",mitiTechTill,"emisAll","cost");
```

Departures from CAPRI: none.

<a id="e16"></a>
## p_ghgMiti (l. 1146-1153)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_cost_catc`: p_ghgMiti(RU, "catc", "WinterCov", "emisAll", "cost"): the winter cover's cost per ha of CATC, its cost per ha of UAAR over the share v_miti (CATC's level is v_miti x UAAR's), 0 below a share of 1e-8.

```gams
*  for winter cover crops the cost would have to be multiplied with the uaar (not the levl of catc).
*  The following holds: levl(catc) = v_miti * levl(uaar)
*  In order to treat the measure like the others (total cost = cost per levl * levl) we have to divide the cost per UAAR by v_miti.
*  totalCost(catc) = costPerLevl(UAAR)*levl(UAAR) = costPerlevl(UAAR)/v_miti(catc)*v_miti(catc)*levl(UAAR)
*                                                 =      costPerlevl(catc)        *    levl(catc)
   p_ghgMiti(RU,"catc","WinterCov","emisAll","cost")
             = (p_ghgMiti(RU,"catc","WinterCov","emisAll","cost") / v_miti.l(RU,"catc","WinterCov","co2seq"))
             $ (v_miti.l(RU,"catc","WinterCov","co2seq") gt 1.e-8);
```

Departures from CAPRI: none.

<a id="e17"></a>
## p_ghgMiti (l. 1155-1164)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_cost_idlHis`: p_ghgMiti(RU, idlHisAct, "Fallow", "emisAll", "cost"): the histosols' fallowing cost per ha of the idled histosol activity, its cost per ha of organic soil over the share v_miti, 0 below a share of 1e-8.

```gams
*
*  Same for histosol protection: the cost would have to be multiplied with the organic soil area (not the levl of IHISCR/IHISGR).
*  The following holds: levl(idlHisAct) = v_miti(idlHisAct) * orgSoilArea(idlHisAct)
*  In order to treat the measure like the others (total cost = cost per levl*levl) we have to divide the cost per orgSoilArea by v_miti:
*  totalCost(idlHisAct) = costPerLevl(orgSOilArea)                                    *orgSoilArea(idlHisAct)
*                       = costPerLevl(orgSOilArea)/v_miti(idlHisAct)*v_miti(idlHisAct)*orgSoilArea(idlHisAct)
*                       = costPerLevl(idlHisAct)                    *levl(idlHisAct)
   p_ghgMiti(RU,idlHisAct,"Fallow","emisAll","cost")
             = (p_ghgMiti(RU,idlHisAct,"Fallow","emisAll","cost") / v_miti.l(RU,idlHisAct,"Fallow","n2ohis"))
             $ (v_miti.l(RU,idlHisAct,"Fallow","n2ohis") gt 1.e-8);
```

Departures from CAPRI: none.

<a id="e18"></a>
## p_ghgMiti (l. 1169-1183)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_revenue`: p_ghgMiti(RU, PACT, allMitiTech, "emisAll", "revenue") of an option other than NOC: its revenue per unit of the activity at the solution, which the report books as the output mitiO (l. 1464-1465) and the income's TOOU counts.

```gams
   p_ghgMiti(RU,PACT,allMitiTech,"emisAll","revenue") $ ((not sameas(allMitiTech,"NOC")))
            = sum((R_RAGG(RU,MS),mitiTech_map(MS,PACT,allMitiTech,mitiTarget)),
                   [ (  p_ghgMiti(RU,PACT,allMitiTech,mitiTarget,"revenue")
                     +  p_ghgMiti(MS,PACT,allMitiTech,mitiTarget,"revenue")
                     $ (NOT p_ghgMiti(RU,PACT,allMitiTech,mitiTarget,"revenue"))) * v_miti.l(RU,PACT,allMitiTech,mitiTarget)]
*                   scaling factors where costs are not yet expressed per activity level
                 * [  (  (DATA(RU,PACT,"DAYS","%SIMY%")/365)               $ (not SupplTech(allMitiTech))
*                 Dry Matter consumption times Fat share of Dry matter = Fat consumption
                      + (  p_animReq(RU,PACT,"T","DRMA") * p_animProdDays(RU,PACT,"T") / 1000
                         * p_emisFeed(RU,PACT,"T",allMitiTech,"ShrOfDM")) $ (  SupplTechTot(allMitiTech)
                                                                              $ mitiTech_map(MS,PACT,allMitiTech,"CH4ENT"))
                      )  $      AACT(PACT)

                    + 1  $ (not AACT(PACT))]
                     );
```

Departures from CAPRI: none.

<a id="e19"></a>
## p_ghgMiti (l. 1185-1208)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_revenue_GainsTechFert`: p_ghgMiti(RU, MCACT, GainsTechFert, "emisAll", "revenue") of a crop with a level (EUR/ha).

```gams
*  for crop activities the revenues are distributed justs as the observed components
   p_ghgMiti(RU,MCACT,GainsTechFert,"emisAll","revenue") $ DATA(RU,MCACT,"LEVL","%SIMY%")
*             revenue per ton of mineral feriliser use
            = sum((R_RAGG(RU,MS),mitiTech_map(MS,"cropMiti",GainsTechFert,targFertSyn)),
                   [ (  p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertSyn,"revenue")
                     +  p_ghgMiti(MS,"cropMiti",GainsTechFert,targFertSyn,"revenue")
                     $ (NOT p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertSyn,"revenue"))) * v_miti.l(RU,"cropMiti",GainsTechFert,targFertSyn)])
*             mineral fertiliser is given in kg/ha=>
            * DATA(RU,MCACT,"NMIN","%SIMY%")/1000
*             revenue is calculated on the basis of ex-ante (without mitigation technologies) mineral fertilizer application
            * (1 + sum((gainsTechFert1,R_RAGG(RU,MS)), (p_ghgMiti(RU,"cropMiti",gainsTechFert1,"othImpact","NMIN")
            + p_ghgMiti(MS,"cropMiti",gainsTechFert1,"othImpact","NMIN") $ (not p_ghgMiti(RU,"cropMiti",gainsTechFert1,"othImpact","NMIN")))
            * v_Miti.l(RU,"cropmiti",gainsTechFert1,"N2OSYN")))
*             revenue per ton of manure use
            + sum((R_RAGG(RU,MS),mitiTech_map(MS,"cropMiti",GainsTechFert,targFertMan)),
                   [ (  p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertMan,"revenue")
                     +  p_ghgMiti(MS,"cropMiti",GainsTechFert,targFertMan,"revenue")
                     $ (NOT p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertMan,"revenue"))) * v_miti.l(RU,"cropMiti",GainsTechFert,targFertMan)])
*             manure is given in kg/head=>
            * DATA(RU,MCACT,"NMAN","%SIMY%")/1000
*             revenue is calculated on the basis of ex-ante (without mitigation technologies) mineral fertilizer application
            * (1 + sum((gainsTechFert1,R_RAGG(RU,MS)), (p_ghgMiti(RU,"cropMiti",gainsTechFert1,"othImpact","NMAN")
            + p_ghgMiti(MS,"cropMiti",gainsTechFert1,"othImpact","NMAN") $ (not p_ghgMiti(RU,"cropMiti",gainsTechFert1,"othImpact","NMAN")))
            * v_Miti.l(RU,"cropmiti",gainsTechFert1,"N2OMAN")));
```

Departures from CAPRI: none.

<a id="e20"></a>
## p_ghgMiti (l. 1210-1235)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_pmpcost`: p_ghgMiti(RU, PACT, allMitiTech, "emisAll", "pmpcost") of an option other than NOC: its unobserved (PMP) cost per unit of the activity at the solution, which the report keeps apart (mitiPmp, l. 1431), out of MGVA.

```gams
*
*      --- unobserved mitigation cost (or pmp cost) per activity.
*
*  for animal activities and rice the costs follow from unobserved components in the supply model cost function
   p_ghgMiti(RU,PACT,allMitiTech,"emisAll","pmpcost") $ ((not sameas(allMitiTech,"NOC")))
            =    sum((R_RAGG(RU,MS),mitiTech_map(MS,PACT,allMitiTech,mitiTarget)),
                      [.5
*                        potentially we have regionalised parameters in case that option "lowNFeed" is active:
                      * ( p_ghgMiti(RU,PACT,allMitiTech,mitiTarget,"pmpParSqr")
                        +  p_ghgMiti(MS,PACT,allMitiTech,mitiTarget,"pmpParSqr")
                        $ (NOT p_ghgMiti(RU,PACT,allMitiTech,mitiTarget,"pmpParSqr")))
                      * sqr(v_miti.l(RU,PACT,allMitiTech,mitiTarget))
                      + ( p_ghgMiti(RU,PACT,allMitiTech,mitiTarget,"pmpParLin")
                        + p_ghgMiti(MS,PACT,allMitiTech,mitiTarget,"pmpParLin")
                        $ (NOT p_ghgMiti(RU,PACT,allMitiTech,mitiTarget,"pmpParLin")))
                      * v_miti.l(RU,PACT,allMitiTech,mitiTarget)]
*                   scaling factors where costs are not yet expressed per activity level
                 * [ (  (DATA(RU,PACT,"DAYS","%SIMY%")/365)               $ (not SupplTech(allMitiTech))
*                 Dry Matter consumption times Fat share of Dry matter = Fat consumption
                      + (  p_animReq(RU,PACT,"T","DRMA") * p_animProdDays(RU,PACT,"T") / 1000
                         * p_emisFeed(RU,PACT,"T",allMitiTech,"ShrOfDM")) $ (  SupplTechTot(allMitiTech)
                                                                              $ mitiTech_map(MS,PACT,allMitiTech,"CH4ENT"))
                      )  $      AACT(PACT)

                    + 1  $ (not AACT(PACT)) ]
                    );
```

Departures from CAPRI: none.

<a id="e21"></a>
## p_ghgMiti (l. 1258-1287)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_pmpcost_GainsTechFert`: p_ghgMiti(RU, MCACT, GainsTechFert, "emisAll", "pmpcost") of a crop with a level (EUR/ha): the form of p_ghgMiti_emisAll_cost_GainsTechFert on the PMP parameters.

```gams
*  for crop activities the mitigation costs related to mineral fertiliser will be distributed according to the estimated distribution
   p_ghgMiti(RU,MCACT,GainsTechFert,"emisAll","pmpcost") $ DATA(RU,MCACT,"LEVL","%SIMY%")
*             cost per ton of mineral feriliser use
            = sum((R_RAGG(RU,MS),mitiTech_map(MS,"cropMiti",GainsTechFert,targFertSyn)),
                   [ (  p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertSyn,"pmpParLin")
                     +  p_ghgMiti(MS,"cropMiti",GainsTechFert,targFertSyn,"pmpParLin")
                     $ (NOT p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertSyn,"pmpParLin"))) * v_miti.l(RU,"cropMiti",GainsTechFert,targFertSyn)
                   + (  p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertSyn,"pmpParSqr")
                     +  p_ghgMiti(MS,"cropMiti",GainsTechFert,targFertSyn,"pmpParSqr")
                     $ (NOT p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertSyn,"pmpParSqr")))*.5*v_miti.l(RU,"cropMiti",GainsTechFert,targFertSyn)**2])
*             mineral fertiliser is given in kg/ha=>
            * DATA(RU,MCACT,"NMIN","%SIMY%")/1000
*             costs are calculated on the basis of ex-ante (without mitigation technologies) mineral fertilizer application
            * (1 + sum((gainsTechFert1,R_RAGG(RU,MS)), (p_ghgMiti(RU,"cropMiti",gainsTechFert1,"othImpact","NMIN")
            + p_ghgMiti(MS,"cropMiti",gainsTechFert1,"othImpact","NMIN") $ (not p_ghgMiti(RU,"cropMiti",gainsTechFert1,"othImpact","NMIN")))
            * v_Miti.l(RU,"cropmiti",gainsTechFert1,"N2OSYN")))
*             cost per ton of manure use
            + sum((R_RAGG(RU,MS),mitiTech_map(MS,"cropMiti",GainsTechFert,targFertMan)),
                   [ (  p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertMan,"pmpParLin")
                     +  p_ghgMiti(MS,"cropMiti",GainsTechFert,targFertMan,"pmpParLin")
                     $ (NOT p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertMan,"pmpParLin"))) * v_miti.l(RU,"cropMiti",GainsTechFert,targFertMan)
                   + (  p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertMan,"pmpParSqr")
                     +  p_ghgMiti(MS,"cropMiti",GainsTechFert,targFertMan,"pmpParSqr")
                     $ (NOT p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertMan,"pmpParSqr")))*.5*v_miti.l(RU,"cropMiti",GainsTechFert,targFertMan)**2])
*             mineral fertiliser is given in kg/head=>
            * DATA(RU,MCACT,"NMAN","%SIMY%")/1000
*             costs are calculated on the basis of ex-ante (without mitigation technologies) mineral fertilizer application
            * (1 + sum((gainsTechFert1,R_RAGG(RU,MS)), (p_ghgMiti(RU,"cropMiti",gainsTechFert1,"othImpact","NMAN")
            + p_ghgMiti(MS,"cropMiti",gainsTechFert1,"othImpact","NMAN") $ (not p_ghgMiti(RU,"cropMiti",gainsTechFert1,"othImpact","NMAN")))
            * v_Miti.l(RU,"cropmiti",gainsTechFert1,"N2OMAN")));
```

Departures from CAPRI: none.

<a id="e22"></a>
## p_ghgMiti (l. 1291-1294)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_pmpcost_UreaSubst`: p_ghgMiti(RU, MCACT, "UreaSubst", "emisAll", "pmpcost") of a crop with a level.

```gams
p_ghgMiti(RU,MCACT,"UreaSubst","emisAll","pmpcost") $ DATA(RU,MCACT,"LEVL","%SIMY%")
         = sum(mitiTech_map(RU,MCACT,"UreaSubst",mitiTarget),
            p_ghgMiti(RU,"cropMiti","UreaSubst",mitiTarget,"pmpParLin") * v_miti.l(RU,"cropMiti","UreaSubst",mitiTarget)
          + p_ghgMiti(RU,"cropMiti","UreaSubst",mitiTarget,"pmpParSqr") *.5 * v_miti.l(RU,"cropMiti","UreaSubst",mitiTarget)**2);
```

Departures from CAPRI: none.

<a id="e23"></a>
## p_ghgMiti (l. 1296-1297)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_pmpcost_till`: p_ghgMiti(RU, MCACT, mitiTechTill, "emisAll", "pmpcost") of a crop with a level and a tillage set: cropMiti's.

```gams
p_ghgMiti(RU,MCACT,mitiTechTill,"emisAll","pmpcost") $ (DATA(RU,MCACT,"LEVL","%SIMY%") and DATA(RU,MCACT,"Tillset","Y"))
         = p_ghgMiti(RU,"cropMiti",mitiTechTill,"emisAll","pmpcost");
```

Departures from CAPRI: none.

<a id="e24"></a>
## p_ghgMiti (l. 1308-1313)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_pmpcost_idlHis`: p_ghgMiti(RU, idlHisAct, "fallow", "emisAll", "pmpCost"): per ha of the idled histosol activity, 0 below a share of 1e-8.

```gams
*  For histosol protection via ISET the above standard assignment needs modification, as pmp_cost is multiplied
*  with "share(histosol)*CROP/GRAS" in supply_model, not with ISET.LEVL = v_miti(fallow)*share(histosol)*CROP/GRAS
*  => We need to divide the earlier assignment by v_miti(fallow) to get the cost per ha of ISET/IHISGR:
   p_ghgMiti(RU,idlHisAct,"fallow","emisAll","pmpCost")
            = (p_ghgMiti(RU,idlHisAct,"fallow","emisAll","pmpCost") / v_miti.l(RU,idlHisAct,"fallow","N2OHIS"))
            $ (v_miti.l(RU,idlHisAct,"fallow","N2OHIS") gt 1.e-8);
```

Departures from CAPRI: none.

<a id="e25"></a>
## p_ghgMiti (l. 1315-1319)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_pmpcost_catc`: p_ghgMiti(RU, "catc", "WinterCov", "emisAll", "pmpCost"): per ha of CATC where the share is not 0; unchanged where it is 0 (the statement's "$ v_miti" condition, unlike the cost's threshold of 1e-8).

```gams
*  for winter cover crops the cost would have to be multiplied with the uaar (not the levl of catc).
*  The following holds: levl(catc) = v_miti * levl(uaar)
*  In order to treat the measure like the others (multiplication with the levl of catc we have to divide the cost by v_miti.
   p_ghgMiti(RU,"catc","WinterCov","emisAll","pmpCost") $ v_miti.l(RU,"catc","WinterCov","co2seq")
             = p_ghgMiti(RU,"catc","WinterCov","emisAll","pmpCost") / v_miti.l(RU,"catc","WinterCov","co2seq");
```

Departures from CAPRI: none.

<a id="e26"></a>
## p_ghgMiti (l. 1327-1341)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_subsidy`: p_ghgMiti(RU, PACT, allMitiTech, "emisAll", "subsidy") of an option other than NOC: its subsidy per unit of the activity at the solution, which the report adds to the premiums (mitiSubs, l. 1429-1434).

```gams
   p_ghgMiti(RU,PACT,allMitiTech,"emisAll","subsidy") $ ((not sameas(allMitiTech,"NOC")))
            = sum((R_RAGG(RU,MS),mitiTech_map(MS,PACT,allMitiTech,mitiTarget)),
                   [ (  p_ghgMiti(RU,PACT,allMitiTech,mitiTarget,"subsidy")
                     +  p_ghgMiti(MS,PACT,allMitiTech,mitiTarget,"subsidy")
                     $ (NOT p_ghgMiti(RU,PACT,allMitiTech,mitiTarget,"subsidy"))) * v_miti.l(RU,PACT,allMitiTech,mitiTarget)]
*                   scaling factors where costs are not yet expressed per activity level
                 * [ (  (DATA(RU,PACT,"DAYS","%SIMY%")/365)               $ (not SupplTech(allMitiTech))
*                 Dry Matter consumption times Fat share of Dry matter = Fat consumption
                      + (  p_animReq(RU,PACT,"T","DRMA") * p_animProdDays(RU,PACT,"T") / 1000
                         * p_emisFeed(RU,PACT,"T",allMitiTech,"ShrOfDM")) $ (  SupplTechTot(allMitiTech)
                                                                              $ mitiTech_map(MS,PACT,allMitiTech,"CH4ENT"))
                      )  $      AACT(PACT)

                    + 1  $ (not AACT(PACT)) ]
                     );
```

Departures from CAPRI: none.

<a id="e27"></a>
## p_ghgMiti (l. 1358-1381)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_subsidy_GainsTechFert`: p_ghgMiti(RU, MCACT, GainsTechFert, "emisAll", "subsidy") of a crop with a level (EUR/ha).

```gams
*  for crop activities the subsidies related to mineral fertiliser will be distributed according to the estimated distribution
   p_ghgMiti(RU,MCACT,GainsTechFert,"emisAll","subsidy") $ DATA(RU,MCACT,"LEVL","%SIMY%")
*             cost per ton of mineral feriliser use
            = sum((R_RAGG(RU,MS),mitiTech_map(MS,"cropMiti",GainsTechFert,targFertSyn)),
                   [ (  p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertSyn,"subsidy")
                     +  p_ghgMiti(MS,"cropMiti",GainsTechFert,targFertSyn,"subsidy")
                     $ (NOT p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertSyn,"subsidy"))) * v_miti.l(RU,"cropMiti",GainsTechFert,targFertSyn)])
*             mineral fertiliser is given in kg/ha=>
            * DATA(RU,MCACT,"NMIN","%SIMY%")/1000
*             costs are calculated on the basis of ex-ante (without mitigation technologies) mineral fertilizer application
            * (1 + sum((gainsTechFert1,R_RAGG(RU,MS)), (p_ghgMiti(RU,"cropMiti",gainsTechFert1,"othImpact","NMIN")
            + p_ghgMiti(MS,"cropMiti",gainsTechFert1,"othImpact","NMIN") $ (not p_ghgMiti(RU,"cropMiti",gainsTechFert1,"othImpact","NMIN")))
            * v_Miti.l(RU,"cropmiti",gainsTechFert1,"N2OSYN")))
*             subsidy per ton of manure use
            + sum((R_RAGG(RU,MS),mitiTech_map(MS,"cropMiti",GainsTechFert,targFertMan)),
                   [ (  p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertMan,"subsidy")
                     +  p_ghgMiti(MS,"cropMiti",GainsTechFert,targFertMan,"subsidy")
                     $ (NOT p_ghgMiti(RU,"cropMiti",GainsTechFert,targFertMan,"subsidy"))) * v_miti.l(RU,"cropMiti",GainsTechFert,targFertMan)])
*             manure is given in kg/head=>
            * DATA(RU,MCACT,"NMAN","%SIMY%")/1000
*             subsidies are calculated on the basis of ex-ante (without mitigation technologies) mineral fertilizer application
            * (1 + sum((gainsTechFert1,R_RAGG(RU,MS)), (p_ghgMiti(RU,"cropMiti",gainsTechFert1,"othImpact","NMAN")
            + p_ghgMiti(MS,"cropMiti",gainsTechFert1,"othImpact","NMAN") $ (not p_ghgMiti(RU,"cropMiti",gainsTechFert1,"othImpact","NMAN")))
            * v_Miti.l(RU,"cropmiti",gainsTechFert1,"N2OMAN")));
```

Departures from CAPRI: none.

<a id="e28"></a>
## p_ghgMiti (l. 1385-1387)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_subsidy_UreaSubst`: p_ghgMiti(RU, MCACT, "UreaSubst", "emisAll", "subsidy") of a crop with a level: the region's subsidy at the share of cropMiti.

```gams
p_ghgMiti(RU,MCACT,"UreaSubst","emisAll","subsidy") $ DATA(RU,MCACT,"LEVL","%SIMY%")
         = sum(mitiTech_map(RU,MCACT,"UreaSubst",mitiTarget),
            p_ghgMiti(RU,"cropMiti","UreaSubst",mitiTarget,"subsidy") * v_miti.l(RU,"cropMiti","UreaSubst",mitiTarget));
```

Departures from CAPRI: none.

<a id="e29"></a>
## p_ghgMiti (l. 1389-1390)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `p_ghgMiti_emisAll_subsidy_till`: p_ghgMiti(RU, MCACT, mitiTechTill, "emisAll", "subsidy") of a crop with a level and a tillage set: cropMiti's.

```gams
p_ghgMiti(RU,MCACT,mitiTechTill,"emisAll","subsidy") $ (DATA(RU,MCACT,"LEVL","%SIMY%") and DATA(RU,MCACT,"Tillset","Y"))
         = p_ghgMiti(RU,"cropMiti",mitiTechTill,"emisAll","subsidy");
```

Departures from CAPRI: none.

<a id="e30"></a>
## data (l. 1429)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_mitiSubs`: DATA(RU, PACT, "mitiSubs", SIMY): the options' subsidies of the activity, summed over the options (EUR per unit of the activity).

```gams
data(RU,PACT,"mitiSubs","%SIMY%")   = sum(allMitiTech,p_ghgMiti(RU,PACT,allMitiTech,"emisAll","subsidy")) ;
```

Departures from CAPRI: none.

<a id="e31"></a>
## DATA (l. 1433-1434)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_PRME_mitiSubs`: DATA(RU, PACT, "PRME", SIMY) with the options' subsidies added: the premiums the income's MGVA counts.

```gams
DATA(RU,PACT,"PRMEold","%SIMY%")    = DATA(RU,PACT,"PRME","%SIMY%")  ;
DATA(RU,PACT,"PRME","%SIMY%")       = DATA(RU,PACT,"PRME","%SIMY%") + DATA(RU,PACT,"mitiSubs","%SIMY%") ;
```

Departures from CAPRI: none.

<a id="e32"></a>
## DATA (l. 1449-1453)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_UVAG_mitiRepRowsQ`: DATA(MS, "UVAG", mitiRepRowsQ, SIMY): the price of the mitigation effort and of its secondary output, 1000 x the inflation since the base year, so that mitiI and mitiO are quantities in constant prices whose value at this price is the options' cost and revenue.

```gams
*
*      --- from mitigation cost to mitigation quantity (a service measured in constant prices)
*
*          First define the price of mitigation efforts to be used for deflation
   DATA(MS,"UVAG",mitiRepRowsQ,"%SIMY%") = 1000* p_infl**(CALYEA("Y")-CALYEA("BAS"));
```

Departures from CAPRI: none.

<a id="e33"></a>
## DATA (l. 1455-1461)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_mitiI`: DATA(RU, PACT, "mitiI", SIMY): the options' cost of the activity as an input in constant prices; none for CATC, whose costs are in its inputs already (define_greening_limits.gms).

```gams
*          Deflate cost to obtain effort (=mitiI) in constant prices
*          Note: We skip CATC in this assignment because these costs are assigned to DATA in disaggregate form already
*                in capmod\define_greening_limits.gms (so SEED, REPM...). Hence they enter the EAA and income accounting
*                already and must not be counted twice. So we skip CATC:
   DATA(RU,PACT,"mitiI","%SIMY%") $ (not sameas(PACT,"CATC"))
                                  = sum(allMitiTech,p_ghgMiti(RU,PACT,allMitiTech,"emisAll","cost"))
                                        / sum(R_RAGG(RU,MS),DATA(MS,"UVAG","mitiI","%SIMY%"))*1000 ;
```

Departures from CAPRI: none.

<a id="e34"></a>
## DATA (l. 1463-1465)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_mitiO`: DATA(RU, PACT, "mitiO", SIMY): the options' revenue of the activity as a secondary output in constant prices.

```gams
*          ... and deflate revenue to obtain secondary output (=mitiO) in constant prices
   DATA(RU,PACT,"mitiO","%SIMY%") = sum(allMitiTech,p_ghgMiti(RU,PACT,allMitiTech,"emisAll","revenue"))
                                        / sum(R_RAGG(RU,MS),DATA(MS,"UVAG","mitiO","%SIMY%"))*1000;
```

Departures from CAPRI: none.

<a id="e35"></a>
## DATA (l. 1889-1892)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy_ms.py`, `DATA_SEDF_O_SIMY`: DATA(MS, "SEDF", O, SIMY): a final product's seed use on farm, in fixed proportion to its production at "CUR".

```gams
*----- seed use and v_lossQuant on farm in fixed proportion to production
*
   DATA(MS,"SEDF",O,"%SIMY%") $ (DATA(MS,"GROF",O,"CUR")  $ DATA(MS,"SEDF",O,"CUR") $ END(O))
     = DATA(MS,"GROF",O,"%SIMY%") * DATA(MS,"SEDF",O,"CUR")/DATA(MS,"GROF",O,"CUR");
```

In CAPRI-MOD's notation: SEDF = GROF x SEDF_CUR / GROF_CUR where GROF_CUR and SEDF_CUR are not 0 and O is in END (0 otherwise). "CUR" is CAPRI's data of the simulation year (sim_ini_21730's "Y" for 2030; "BAS" at the base year). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e36"></a>
## DATA (l. 1897-1898)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy_ms.py`, `DATA_LOSF_O_SIMY`: DATA(MS, "LOSF", O, SIMY): a final product's losses on farm, in fixed proportion to its production at "CUR".

```gams
DATA(MS,"LOSF",O,"%SIMY%") $ (DATA(MS,"GROF",O,"CUR")  $ DATA(MS,"LOSF",O,"CUR") $ END(O))
  = DATA(MS,"GROF",O,"%SIMY%") * DATA(MS,"LOSF",O,"CUR")/DATA(MS,"GROF",O,"CUR");
```

In CAPRI-MOD's notation: LOSF = GROF x LOSF_CUR / GROF_CUR as DATA_SEDF_O_SIMY. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e37"></a>
## CalNetf (l. 1964-1970)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy_ms.py`, `DATA_NETF_MS`: DATA(MS, "NETF", IO, SIMY): a member state's net production or use of an item for the accounts, its gross production or use less its seed, losses and internal use on farm (CalNetf: the farm balance's positions but GROF and NETF).

```gams
*----- Sales activities for member state
*
   CalNetf(FRMBAL) = YES;
   CalNetf("GROF") = NO;
   CalNetf("NETF") = NO;

   DATA(MS,"NETF",IO,"%SIMY%") = DATA(MS,"GROF",IO,"%SIMY%") - SUM(CalNetf, DATA(MS,CalNetf,IO,"%SIMY%"));
```

In CAPRI-MOD's notation: NETF = GROF - SEDF - LOSF - INTF. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e38"></a>
## DATA (l. 2317-2322)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy_ms.py`, `DATA_BALPOS_REGAGG`: DATA(REGAGG, BALPOS, ROWS, SIMY): a regional aggregate's balance position (GROF, NETF), the sum over its member states' (MAP_RR).

```gams
$batinclude 'util\title.gms' "' Post model reporting: Member States aggregates of balance positions and other info'"
*
*----- Eu aggregation
*
   DATA(REGAGG,BALPOS,ROWS,"%SIMY%")   $ (not DATA(REGAGG,BALPOS,ROWS,"%SIMY%")  )
     = SUM(MAP_RR(REGAGG,MS) $ DATA(MS,BALPOS,ROWS,"%SIMY%"),   DATA(MS,BALPOS,ROWS,"%SIMY%"));
```

Departures from CAPRI: none (the model computes an aggregate only where all its member states have their accounts: capri_mod/income/eaa_aggregates.py).

<a id="e39"></a>
## DATA (l. 2365-2368)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy_ms.py`, `DATA_UVAG_REGAGG`: DATA(REGAGG, "UVAG", ROWS, SIMY): a regional aggregate's unit value, its member states' weighted by their gross production (where GROF is above eps; the MAPR term for the processed products not used); None otherwise.

```gams
DATA(REGAGG,"UVAG",ROWS,SIMY_BAS) $ ( (DATA(REGAGG,"GROF",ROWS,SIMY_BAS) + DATA(REGAGG,"MAPR",ROWS,SIMY_BAS) $ (NOT DATA(REGAGG,"GROF",ROWS,SIMY_BAS))) GT EPS)
   = SUM(MAP_RR(REGAGG,MS) $ p_dataCopy(MS,"UVAG",ROWS,SIMY_BAS),
           (p_dataCopy(MS,"GROF",ROWS,SIMY_BAS) + p_dataCopy(MS,"MAPR",ROWS,SIMY_BAS) $ (NOT p_dataCopy(MS,"GROF",ROWS,SIMY_BAS)))
                  * p_dataCopy(MS,"UVAG",ROWS,SIMY_BAS))/(DATA(REGAGG,"GROF",ROWS,SIMY_BAS) + DATA(REGAGG,"MAPR",ROWS,SIMY_BAS) $ (NOT DATA(REGAGG,"GROF",ROWS,SIMY_BAS)));
```

Departures from CAPRI: none.

<a id="e40"></a>
## DATA (l. 2389-2390)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy_ms.py`, `DATA_UVAP_MS`: DATA(MS, "UVAP", ROWS, SIMY): a member state's unit value at producer prices, its unit value in the gross account times its net over its gross production or use, where both are not 0 (GROF above eps) and it has a UVAG.

```gams
DATA(MS,"UVAP",ROWS,"%SIMY%") $ (Data(MS,"NETF",ROWS,"%SIMY%") $ (Data(MS,"GROF",ROWS,"%SIMY%") GT eps) $ Data(MS,"UVAG",ROWS,"%SIMY%"))
  =  Data(MS,"UVAG",ROWS,"%SIMY%") * Data(MS,"NETF",ROWS,"%SIMY%")/Data(MS,"GROF",ROWS,"%SIMY%");
```

In CAPRI-MOD's notation: UVAP = UVAG x NETF / GROF, so EAAP = NETF x UVAP / 1000 = EAAG x (NETF / GROF)^2 (in CAPRI's 2030 reference Denmark's 73 of 77 items: N fertiliser 600.68 x (226.10 / 442.38)^2 = 156.91; the others are the bioethanol, biodiesel, DDGS and the dairies' MILK, which no farm activity produces). Departures from CAPRI: none (where the condition fails, UVAP keeps its value: the caller's).

Departures from CAPRI: none (where the condition fails, UVAP keeps its value: the caller's).

<a id="e41"></a>
## p_dataCopy (l. 2394-2398)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy_ms.py`, `DATA_UVAP_REGAGG`: DATA(REGAGG, "UVAP", ROWS, SIMY): a regional aggregate's unit value at producer prices, its member states' weighted by their net production (where NETF is above eps; a member state without UVAP left out); None otherwise.

```gams
p_dataCopy(MS,"UVAP",ROWS,"%SIMY%") = data(MS,"UVAP",ROWS,"%SIMY%");

DATA(REGAGG,"UVAP",ROWS,"%SIMY%") $ (DATA(REGAGG,"NETF",ROWS,"%SIMY%") GT eps)
   = SUM(MAP_RR(REGAGG,MS) $ p_DataCopy(MS,"UVAP",ROWS,"%SIMY%"),
              p_dataCopy(MS,"NETF",ROWS,"%SIMY%") * p_DataCopy(MS,"UVAP",ROWS,"%SIMY%"))/DATA(REGAGG,"NETF",ROWS,"%SIMY%");
```

Departures from CAPRI: none.

<a id="e42"></a>
## p_dataCopy (l. 2400-2403)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy_ms.py`, `DATA_UVAB_REGAGG`: DATA(REGAGG, "UVAB", ROWS, SIMY): a regional aggregate's unit value at basic prices, as DATA_UVAP_REGAGG.

```gams
p_dataCopy(MS,"UVAB",ROWS,"%SIMY%") = data(MS,"UVAB",ROWS,"%SIMY%");
DATA(REGAGG,"UVAB",ROWS,"%SIMY%") $ (DATA(REGAGG,"NETF",ROWS,"%SIMY%") GT eps)
   = SUM(MAP_RR(REGAGG,MS) $ p_dataCopy(MS,"UVAB",ROWS,"%SIMY%"),
              p_dataCopy(MS,"NETF",ROWS,"%SIMY%") * p_dataCopy(MS,"UVAB",ROWS,"%SIMY%"))/DATA(REGAGG,"NETF",ROWS,"%SIMY%");
```

Departures from CAPRI: none.

<a id="e43"></a>
## DATA (l. 2547)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_EAAP_IO`: DATA(RSS, "EAAP", IO, SIMY): the account at producer prices of an item with a net trade, its net trade x its unit value at producer prices (EUR million for kt x EUR per t).

```gams
DATA(RSS,"EAAP",IO,"%SIMY%") $ DATA(RSS,"NETF",IO,"%SIMY%")  = DATA(RSS,"NETF",IO,"%SIMY%")*DATA(RSS,"UVAP",IO,"%SIMY%")/1000.;
```

In CAPRI-MOD's notation: EAAP_i = NETF_i x UVAP_i / 1000 where NETF_i is not 0. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e44"></a>
## DATA (l. 2548)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_EAAB_IO`: DATA(RSS, "EAAB", IO, SIMY): the account at basic prices of an item with a net trade, its net trade x its unit value at basic prices (EUR million for kt x EUR per t).

```gams
DATA(RSS,"EAAB",IO,"%SIMY%") $ DATA(RSS,"NETF",IO,"%SIMY%")  = DATA(RSS,"NETF",IO,"%SIMY%")*DATA(RSS,"UVAB",IO,"%SIMY%")/1000.;
```

In CAPRI-MOD's notation: EAAB_i = NETF_i x UVAB_i / 1000 where NETF_i is not 0. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e45"></a>
## DATA (l. 2549)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_EAAG_IO`: DATA(RSS, "EAAG", IO, SIMY): the gross account's value of an item, its gross production or use x its unit value (EUR million for kt x EUR per t).

```gams
DATA(RSS,"EAAG",IO,"%SIMY%") $ DATA(RSS,"GROF",IO,"%SIMY%")  = DATA(RSS,"GROF",IO,"%SIMY%")*DATA(RSS,"UVAG",IO,"%SIMY%")/1000.;
```

In CAPRI-MOD's notation: EAAG_i = GROF_i x UVAG_i / 1000. Departures from CAPRI: where the model holds an item's value per unit of activity and not its quantity and unit value apart (the crops' main products and inputs, the animals' outputs and inputs: capri_mod/income/eaa.py), GROF is that value (DATA_GROF_IO of the values per unit, EUR million) and the caller passes UVAG = 1000, the value's own unit value, so that EAAG is the value.

Departures from CAPRI: where the model holds an item's value per unit of activity and not its quantity and unit value apart (the crops' main products and inputs, the animals' outputs and inputs: capri_mod/income/eaa.py), GROF is that value (DATA_GROF_IO of the values per unit, EUR million) and the caller passes UVAG = 1000, the value's own unit value, so that EAAG is the value.

<a id="e46"></a>
## DATA (l. 2552-2554)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_EAAP_PRMDE`: DATA(RSS, "EAAP", PRMDE, SIMY): the premiums in the account at producer prices, PRMD (declared) or PRME (paid), the sum over the activities of the premium per unit x the level (sequences in the same order; EUR per ha or head x 1000 ha or heads; EUR million).

```gams
* --- same for CAP premiums
*
  DATA(RSS,"EAAP",PRMDE,"%SIMY%") = SUM(MPACT $ DATA(RSS,MPACT,PRMDE,"%SIMY%"), DATA(RSS,MPACT,PRMDE,"%SIMY%")*DATA(RSS,MPACT,"LEVL","%SIMY%")) * 0.001;
```

In CAPRI-MOD's notation: EAAP_PRMDE = sum_a PRMDE_a L_a / 1000. Departures from CAPRI: none in the statement; the caller passes the model's activities (the technology mix's premium difference on the area moved as a further pair, as I1's PRME, capri_mod/income/income_module.py).

Departures from CAPRI: none in the statement; the caller passes the model's activities (the technology mix's premium difference on the area moved as a further pair, as I1's PRME, capri_mod/income/income_module.py).

<a id="e47"></a>
## DATA (l. 2557)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_GEAAC_TOOU`: DATA(RSS, GEAAC, "TOOU", SIMY): an account's total output, the sum over its outputs.

```gams
DATA(RSS,GEAAC,"TOOU","%SIMY%") = SUM(O, DATA(RSS,GEAAC,O,"%SIMY%"));
```

Departures from CAPRI: not stated in the docstring.

<a id="e48"></a>
## DATA (l. 2558)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_GEAAC_TOIN`: DATA(RSS, GEAAC, "TOIN", SIMY): an account's total input, the sum over its inputs.

```gams
DATA(RSS,GEAAC,"TOIN","%SIMY%") = SUM(I, DATA(RSS,GEAAC,I,"%SIMY%"));
```

Departures from CAPRI: not stated in the docstring.

<a id="e49"></a>
## DATA (l. 2560)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_EAAP_GVAP`: DATA(RSS, "EAAP", "GVAP", SIMY): the account at producer prices' gross value added, its total output less its total input.

```gams
DATA(RSS,"EAAP","GVAP","%SIMY%") = DATA(RSS,"EAAP","TOOU","%SIMY%") - DATA(RSS,"EAAP","TOIN","%SIMY%");
```

Departures from CAPRI: not stated in the docstring.

<a id="e50"></a>
## DATA (l. 2561)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_EAAB_GVAB`: DATA(RSS, "EAAB", "GVAB", SIMY): the account at basic prices' gross value added, its total output less its total input.

```gams
DATA(RSS,"EAAB","GVAB","%SIMY%") = DATA(RSS,"EAAB","TOOU","%SIMY%") - DATA(RSS,"EAAB","TOIN","%SIMY%");
```

Departures from CAPRI: not stated in the docstring.

<a id="e51"></a>
## DATA (l. 2562)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_EAAP_MGVA`: DATA(RSS, "EAAP", "MGVA", SIMY): the account at producer prices' modified gross value added, its gross value added plus the premiums paid.

```gams
DATA(RSS,"EAAP","MGVA","%SIMY%") = DATA(RSS,"EAAP","GVAP","%SIMY%") + DATA(RSS,"EAAP","PRME","%SIMY%");
```

Departures from CAPRI: not stated in the docstring.

<a id="e52"></a>
## DATA (l. 2564-2566)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_EAAG_MGVA`: DATA(RSS, "EAAG", "MGVA", SIMY): the gross account's modified gross value added, its total output less its total input plus the premiums.

```gams
DATA(RSS,"EAAG","MGVA","%SIMY%") = DATA(RSS,"EAAG","TOOU","%SIMY%")
                              - DATA(RSS,"EAAG","TOIN","%SIMY%")
                              + DATA(RSS,"EAAG","PRME","%SIMY%");
```

Departures from CAPRI: not stated in the docstring.

<a id="e53"></a>
## DATA (l. 2578-2579)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_EAAG_OBJE`: DATA(RU, "EAAG", "OBJE", SIMY): the regional supply model's objective at the solution, reported beside the producer surplus for its validation (EUR 1000).

```gams
* --- For validation of producer surplus, report also supply model objective function value
  DATA(RU,"EAAG","OBJE","%SIMY%") = p_infes(RU,"OBJE","Y")/1000;
```

In CAPRI-MOD's notation: OBJE = v_obje of the region (CAPRI's p_infes(RU, "OBJE", "Y"), stored from the solve). Departures from CAPRI: the units (EUR 1000); the model minimises the cost, so the caller passes minus the NLP's objective (capri_mod/supply/capri_regional_nlp.py objective_parts).

Departures from CAPRI: the units (EUR 1000); the model minimises the cost, so the caller passes minus the NLP's objective (capri_mod/supply/capri_regional_nlp.py objective_parts).

<a id="e54"></a>
## DATA (l. 2586-2587)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_AGGT_MGVA`: DATA(RSS, "AGGT", "MGVA", SIMY): the region's activity-based income, sum over the activities of their MGVA x level (sequences in the same order; EUR per ha or head x 1000 ha or heads = EUR 1000).

```gams
DATA(RSS,"AGGT","MGVA","%SIMY%") = SUM(MPACT, DATA(RSS,MPACT,"MGVA","%SIMY%")*DATA(RSS,MPACT,"LEVL","%SIMY%"))/1000;
DATA(RSS,"EAAG","MGVAbyAct","%SIMY%") = DATA(RSS,"AGGT","MGVA","%SIMY%");
```

In CAPRI-MOD's notation: AGGT = sum_a MGVA_a L_a - mitiI_RU + mitiO_RU. Departures from CAPRI: the units (EUR 1000; CAPRI's / 1000 to million EUR); the mitigation options' cost and revenue (EUR 1000) added at the region, where CAPRI has them in the activities' MGVA (sol_simy.gms l. 1471-1473; calc_inc_indic.py DATA_MGVA); the technology mix's net revenue on the area moved to T1, which the model keeps apart from the activities' margins (supply/techn_mix.py), enters as further pairs (the margin's difference per ha, the area moved).

Departures from CAPRI: the units (EUR 1000; CAPRI's / 1000 to million EUR); the mitigation options' cost and revenue (EUR 1000) added at the region, where CAPRI has them in the activities' MGVA (sol_simy.gms l. 1471-1473; calc_inc_indic.py DATA_MGVA); the technology mix's net revenue on the area moved to T1, which the model keeps apart from the activities' margins (supply/techn_mix.py), enters as further pairs (the margin's difference per ha, the area moved).

<a id="e55"></a>
## DATA (l. 2590-2595)

CAPRI-MOD: `capri_mod/coupling/equations/sol_simy.py`, `DATA_EAAG_agProdSurplus`: DATA(RSS, "EAAG", "agProdSurplus", SIMY): the agricultural producer surplus, the income plus the PMP terms of the supply model at the solution (EUR 1000).

```gams
DATA(RSS,"EAAG","agProdSurplus","%SIMY%")
  = DATA(RSS,"EAAG","MGVA","%SIMY%")
  + DATA(RSS,"EAAG","PMPLevl","%SIMY%")
  + DATA(RSS,"EAAG","PMPFeed","%SIMY%")
  + DATA(RSS,"EAAG","PMPLandTrans","%SIMY%")
  ;
```

In CAPRI-MOD's notation: agProdSurplus = MGVA + PMPLevl + PMPFeed + PMPLandTrans (report_supply_model.py). Departures from CAPRI: the units (EUR 1000); MGVA is the region's activity-based income (DATA_AGGT_MGVA, register DEP-54), where CAPRI takes the product-based EAAG MGVA, which it compares with the activity-based (l. 2600-2615).

Departures from CAPRI: the units (EUR 1000); MGVA is the region's activity-based income (DATA_AGGT_MGVA, register DEP-54), where CAPRI takes the product-based EAAG MGVA, which it compares with the activity-based (l. 2600-2615).
