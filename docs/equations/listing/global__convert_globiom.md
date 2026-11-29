# global/convert_globiom.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/global/convert_globiom.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 63 quoted blocks, 0 of them equations; 18 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [1364](#e1) | `p_MACRO` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_MACRO` | ported |
| [1365](#e2) | `p_MACRO` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_MACRO` | ported |
| [1377](#e3) | `p_MACRO` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_MACRO_POP_1000` | ported |
| [1378-1379](#e4) | `p_MACRO` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_MACRO_GDP_RelChng` | ported |
| [1380-1381](#e5) | `p_MACRO` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_MACRO` | ported |
| [1385-1387](#e6) | `p_globiomTrade` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_globiomTrade` | departure |
| [1390-1392](#e7) | `p_PRICE` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_PRICE` | departure |
| [1394-1400](#e8) | `p_PROCESS` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_PROCESS` | departure |
| [1402-1404](#e9) | `p_DEMAND` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_DEMAND` | departure |
| [1406-1408](#e10) | `p_SUPPLY` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_SUPPLY` | departure |
| [1410-1412](#e11) | `p_FEED` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_FEED` | departure |
| [1451-1458](#e12) | `p_LIVESTOCK` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_LIVESTOCK` | departure |
| [1460-1462](#e13) | `p_CROP_AREA` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_CROP_AREA` | departure |
| [1464-1466](#e14) | `p_LAND` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_LAND` | departure |
| [1469-1471](#e15) | `p_CROP_AREA` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_CROP_AREA_ligherba` | departure |
| [1474-1475](#e16) | `p_LIVESTOCK` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_LIVESTOCK_ragg` | departure |
| [1476-1477](#e17) | `p_CROP_AREA` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_CROP_AREA_ragg` | departure |
| [1478-1479](#e18) | `p_LAND` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_LAND_ragg` | departure |
| [1586](#e19) | `p_GLOBIOM` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOM` | ported |
| [1588-1589](#e20) | `p_GLOBIOM` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOM` | ported |
| [1590](#e21) | `p_GLOBIOM` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOM` | ported |
| [1591](#e22) | `p_GLOBIOM` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOM` | ported |
| [1592](#e23) | `p_GLOBIOM` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOM` | ported |
| [1593](#e24) | `p_GLOBIOM` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOM` | ported |
| [1594](#e25) | `p_GLOBIOM` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOM` | ported |
| [1595](#e26) | `p_GLOBIOM` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOM_trade` | departure |
| [1596](#e27) | `p_GLOBIOM` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOM_trade` | departure |
| [1597](#e28) | `p_GLOBIOM` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOM` | ported |
| [1598](#e29) | `p_GLOBIOM` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOM` | ported |
| [1599-1600](#e30) | `p_GLOBIOM` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOM_ALMILK` | ported |
| [1601](#e31) | `p_GLOBIOM` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOM` | ported |
| [1602](#e32) | `p_GLOBIOM` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOM_BIOM_PROCPR` | ported |
| [1603-1604](#e33) | `p_GLOBIOM` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOM_DG` | ported |
| [1605-1606](#e34) | `p_GLOBIOM` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOM_DG` | ported |
| [1743-1746](#e35) | `p_GLOBIOMmappedCols` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOMmappedCols` | departure |
| [1748-1755](#e36) | `p_GLOBIOMmappedCols` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOMmappedCols_UVAP` | ported |
| [1757-1759](#e37) | `p_GLOBIOMmapped` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOMmapped_rows` | departure |
| [1872-1873](#e38) | `p_GLOBIOMmapped` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOMmapped_B2000` | ported |
| [1874](#e39) | `p_GLOBIOMmapped` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOMmapped_removed` | ported |
| [1884-1887](#e40) | `p_GLOBIOMmapped` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOMmapped_SUGA` | ported |
| [1889](#e41) | `p_GLOBIOMmapped` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOMmapped_removed` | ported |
| [1894-1897](#e42) | `p_GLOBIOMmapped` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOMmapped_DOMM` | ported |
| [1900-1903](#e43) | `p_GLOBIOMmapped` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOMmapped_DOMM_PROD` | ported |
| [1911](#e44) | `p_GLOBIOMmapped` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOMmapped_DOMM_PROD` | ported |
| [1913-1914](#e45) | `p_globiomInfo` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOMmapped_B2000` | ported |
| [1919-1927](#e46) | `p_GLOBIOMmapped` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_GLOBIOMmapped_World_UVAP` | ported |
| [1938-1944](#e47) | `p_globiomInfo` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_globiomInfo_factorB2000` | ported |
| [1948-1956](#e48) | `p_globiomInfo` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_globiomInfo_factorB2000_one` | ported |
| [1969-1973](#e49) | `p_globiomInfo` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_globiomInfo_factorB2000_RM` | ported |
| [1976](#e50) | `p_globiomInfo` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_globiomInfo_factorB2000_removed` | ported |
| [1989-1990](#e51) | `p_globiomInfo` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_globiomInfo_share_DemPosDis` | ported |
| [1993](#e52) | `p_globiomInfo` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_globiomInfo_factorB2000_removed` | ported |
| [2000-2003](#e53) | `p_globiomInfo` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_globiomInfo_share_TradePos` | ported |
| [2006](#e54) | `p_globiomInfo` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_globiomInfo_factorB2000_removed` | ported |
| [2053-2055](#e55) | `p_baseDat` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_baseDat_mean` | ported |
| [2058-2061](#e56) | `p_baseDat` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_baseDat_YILD` | ported |
| [2064-2067](#e57) | `p_baseDat` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_baseDat_UVAP` | ported |
| [2075-2080](#e58) | `p_dataMarket` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_dataMarket_1999` | ported |
| [2096-2098](#e59) | `p_baseDat` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_baseDat_dataMarket` | departure |
| [2102](#e60) | `p_baseDat` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_baseDat_mean` | ported |
| [2125-2126](#e61) | `p_globiomInfo` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_globiomInfo_share_landuse` | ported |
| [2131-2140](#e62) | `p_globiomInfo` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_globiomInfo_factorB2000_BAS` | ported |
| [2144-2145](#e63) | `p_globiomInfo` | `capri_mod.pipeline.captrd.equations.convert_globiom.p_globiomInfo_GDP_real` | ported |

<a id="e1"></a>
## p_MACRO (l. 1364)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_MACRO`: p_MACRO(GLOBIOMregion, POP / GDP, macroScen, LongYr): MacroScen_DATA's population and GDP; where there is no population, its relative change (POP_RelChng).

```gams
p_MACRO(GLOBIOMregion,'POP',macroScen,LongYr) = MacroScen_DATA(macroScen,GLOBIOMregion,'POP',LongYr);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e2"></a>
## p_MACRO (l. 1365)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_MACRO`: p_MACRO(GLOBIOMregion, POP / GDP, macroScen, LongYr): MacroScen_DATA's population and GDP; where there is no population, its relative change (POP_RelChng).

```gams
p_MACRO(GLOBIOMregion,'GDP',macroScen,LongYr) = MacroScen_DATA(macroScen,GLOBIOMregion,'GDP',LongYr);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e3"></a>
## p_MACRO (l. 1377)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_MACRO_POP_1000`: p_MACRO(GLOBIOMragg, 'POP', macroScen, LongYr): GLOBIOM's regions' population in 1000.

```gams
p_MACRO(GLOBIOMragg,'POP',macroScen,LongYr) = 1000* p_MACRO(GLOBIOMragg,'POP',macroScen,LongYr);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e4"></a>
## p_MACRO (l. 1378-1379)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_MACRO_GDP_RelChng`: p_MACRO(GLOBIOMragg, 'GDP', macroScen, LongYr) without GDP: the relative changes of GDP per head times population's.

```gams
p_MACRO(GLOBIOMragg,'GDP',macroScen,LongYr) $ (NOT p_MACRO(GLOBIOMragg,'GDP',macroScen,LongYr))
= MacroScen_DATA(macroScen,GLOBIOMragg,'GDPpCAP_RelChng',LongYr)*MacroScen_DATA(macroScen,GLOBIOMragg,'POP_RelChng',LongYr) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e5"></a>
## p_MACRO (l. 1380-1381)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_MACRO`: p_MACRO(GLOBIOMregion, POP / GDP, macroScen, LongYr): MacroScen_DATA's population and GDP; where there is no population, its relative change (POP_RelChng).

```gams
p_MACRO(GLOBIOMragg,'POP',macroScen,LongYr) $ (NOT p_MACRO(GLOBIOMragg,'POP',macroScen,LongYr))
= MacroScen_DATA(macroScen,GLOBIOMragg,'POP_RelChng',LongYr);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e6"></a>
## p_globiomTrade (l. 1385-1387)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_globiomTrade`: p_globiomTrade(GLOBIOMragg, GLOBIOMragg1, ALLITEM, SelecScen, ScenYear): the scenario's trade records (TRADE_COMPARE) summed.

```gams
p_globiomTrade(GLOBIOMragg,GLOBIOMragg1,ALLITEM,SelecScen,ScenYear)
= SUM(SelecScen_map(selecScen,macroScen,bioEnScen,IEAscen) ,
   TRADE_COMPARE(ALLITEM,GLOBIOMragg1,GLOBIOMragg,"Level",macroScen,BioenScen,IEAscen,ScenYear));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e7"></a>
## p_PRICE (l. 1390-1392)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_PRICE`: p_PRICE(GLOBIOMragg, ALLITEM, SelecScen, ScenYear): the scenario's price records (PRICE_COMPARE2) summed.

```gams
p_PRICE(GLOBIOMragg,ALLITEM,SelecScen,ScenYear)
= SUM(SelecScen_map(selecScen,macroScen,bioEnScen,IEAscen) ,
      PRICE_COMPARE2(ALLITEM,GLOBIOMragg,macroScen,BioenScen,IEAscen,ScenYear));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e8"></a>
## p_PROCESS (l. 1394-1400)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_PROCESS`: p_PROCESS(GLOBIOMragg, ALLITEM, SelecScen, ScenYear): the scenario's processing records (PROCESS_COMPARE2) summed over the processes, without the vegetable oils going to FAME.

```gams
p_PROCESS(GLOBIOMragg,ALLITEM,SelecScen,ScenYear)
= sum((ALLPROCESS,SelecScen_map(selecScen,macroScen,bioEnScen,IEAscen))
*        Exclude processing of veg oils: avoids adding of oils as input to FAME and output of crush
$iftheni.gf23 %detailedProducts%==yes
       $ (not (toFAME(ALLPROCESS) $ vegoil(allItem)))
$endif.gf23
      ,PROCESS_COMPARE2(GLOBIOMragg,ALLPROCESS,ALLITEM,macroScen,BioenScen,IEAscen,ScenYear));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e9"></a>
## p_DEMAND (l. 1402-1404)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_DEMAND`: p_DEMAND(GLOBIOMragg, ALLITEM, SelecScen, ScenYear): the scenario's demand records (DemQuantity_Compare) summed.

```gams
p_DEMAND(GLOBIOMragg,ALLITEM,SelecScen,ScenYear)
= SUM(SelecScen_map(selecScen,macroScen,bioEnScen,IEAscen) ,
     DemQuantity_Compare(ALLITEM,GLOBIOMragg,"Level",macroScen,BioenScen,IEAscen,ScenYear));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e10"></a>
## p_SUPPLY (l. 1406-1408)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_SUPPLY`: p_SUPPLY(GLOBIOMragg, ALLITEM, SelecScen, ScenYear): the scenario's supply records (SupQuantity_Compare) summed.

```gams
p_SUPPLY(GLOBIOMragg,ALLITEM,SelecScen,ScenYear)
= SUM(SelecScen_map(selecScen,macroScen,bioEnScen,IEAscen) ,
     SupQuantity_Compare(ALLITEM,GLOBIOMragg,"Level",macroScen,BioenScen,IEAscen,ScenYear));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e11"></a>
## p_FEED (l. 1410-1412)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_FEED`: p_FEED(GLOBIOMragg, ALLITEM, SelecScen, ScenYear): the scenario's feed records (FeedQuantity_Compare) summed.

```gams
p_FEED(GLOBIOMragg,ALLITEM,SelecScen,ScenYear)
= SUM(SelecScen_map(selecScen,macroScen,bioEnScen,IEAscen) ,
     FeedQuantity_Compare(ALLITEM,GLOBIOMragg,"Level",macroScen,BioenScen,IEAscen,ScenYear));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e12"></a>
## p_LIVESTOCK (l. 1451-1458)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_LIVESTOCK`: p_LIVESTOCK(GLOBIOMcountry, ANIMAL, SelecScen, ScenYear): the herd of AnyColRow and aez_any, else the cells' of the other AEZ classes summed.

```gams
p_LIVESTOCK(GLOBIOMcountry,ANIMAL,SelecScen,ScenYear)
= sum((rLIVE_SYSTEM,SelecScen_map(selecScen,macroScen,bioEnScen,IEAscen)),
      LIVE_COMPARE(GLOBIOMcountry,"AnyColRow","Alti_Any","Slp_Any","Soil_Any","aez_any",rLIVE_SYSTEM,ANIMAL,macroScen,BioenScen,IEAscen,ScenYear))
+ sum((allcolrow,aez_not_any,rLIVE_SYSTEM,SelecScen_map(selecScen,macroScen,bioEnScen,IEAscen)),
      LIVE_COMPARE(GLOBIOMcountry,allcolrow,"Alti_Any","Slp_Any","Soil_Any",aez_not_any,rLIVE_SYSTEM,ANIMAL,macroScen,BioenScen,IEAscen,ScenYear))
*  avoid double counting if some LIVE_COMPARE versions have (eg) BOVD totals on aez_any plus the diaggregate info on aez_not_any:
 $ (Not sum((rLIVE_SYSTEM,SelecScen_map(selecScen,macroScen,bioEnScen,IEAscen)),
      LIVE_COMPARE(GLOBIOMcountry,"AnyColRow","Alti_Any","Slp_Any","Soil_Any","aez_any",rLIVE_SYSTEM,ANIMAL,macroScen,BioenScen,IEAscen,ScenYear)));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e13"></a>
## p_CROP_AREA (l. 1460-1462)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_CROP_AREA`: p_CROP_AREA(GLOBIOMcountry, CRP, SelecScen, ScenYear): GLOBIOM's countries' crop area records (ACR_COMPARE) summed over the cells, the AEZ classes and the crop technologies.

```gams
p_CROP_AREA(GLOBIOMcountry,%CRP%,SelecScen,ScenYear)
= sum((allcolrow,AEZCLASS,CROPTECH,SelecScen_map(selecScen,macroScen,bioEnScen,IEAscen)),
      ACR_COMPARE(GLOBIOMcountry,allcolrow,"Alti_Any","Slp_Any","Soil_Any",AEZCLASS,%CRP%,CROPTECH,macroScen,BioenScen,IEAscen,ScenYear));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e14"></a>
## p_LAND (l. 1464-1466)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_LAND`: p_LAND(GLOBIOMcountry, allLC_TYPE, SelecScen, ScenYear): GLOBIOM's countries' land records summed over the cells and the AEZ classes.

```gams
p_LAND(GLOBIOMcountry,allLC_TYPE,SelecScen,ScenYear)
= sum((allcolrow,AEZCLASS,SelecScen_map(selecScen,macroScen,bioEnScen,IEAscen)) ,
      %land_name%(GLOBIOMcountry,allcolrow,"Alti_Any","Slp_Any","Soil_Any",AEZCLASS,allLC_Type,macroScen,BioenScen,IEAscen,ScenYear));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e15"></a>
## p_CROP_AREA (l. 1469-1471)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_CROP_AREA_ligherba`: p_CROP_AREA(GLOBIOMregion, "ligherba", SelecScen, ScenYear): the perennial area (PERENNIAL_COMPARE) summed over the cells and AEZ classes.

```gams
p_CROP_AREA(GLOBIOMregion,"ligherba",SelecScen,ScenYear)
= sum((allcolrow,AEZCLASS,SelecScen_map(selecScen,macroScen,bioEnScen,IEAscen)) ,
      PERENNIAL_COMPARE(GLOBIOMregion,allcolrow,"Alti_Any","Slp_Any","Soil_Any",AEZCLASS,macroScen,BioenScen,IEAscen,ScenYear));
```

Departures from CAPRI: CAPRI assigns the perennial sum; the port adds it to the crop area's LIGHERBA records (none in GLOBIOM-EU's files: the conversion test's results equal CAPRI's); the domain condition and the loops in the caller (globiom.py).

<a id="e16"></a>
## p_LIVESTOCK (l. 1474-1475)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_LIVESTOCK_ragg`: p_LIVESTOCK(GLOBIOMragg, ANIMAL, SelecScen, ScenYear): GLOBIOM's countries' herds summed to its regions (REGION58_COUNTRY_MAP).

```gams
p_LIVESTOCK(GLOBIOMragg,ANIMAL,SelecScen,ScenYear)
= sum(REGION%Nragg%_COUNTRY_MAP(GLOBIOMragg,GLOBIOMCOUNTRY),p_LIVESTOCK(GLOBIOMcountry,ANIMAL,SelecScen,ScenYear));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e17"></a>
## p_CROP_AREA (l. 1476-1477)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_CROP_AREA_ragg`: p_CROP_AREA(GLOBIOMragg, CRP, SelecScen, ScenYear): GLOBIOM's countries' crop areas summed to its regions (REGION58_COUNTRY_MAP).

```gams
p_CROP_AREA(GLOBIOMragg,%CRP%,SelecScen,ScenYear)
= sum(REGION%Nragg%_COUNTRY_MAP(GLOBIOMragg,GLOBIOMCOUNTRY),p_CROP_AREA(GLOBIOMcountry,%CRP%,SelecScen,ScenYear));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e18"></a>
## p_LAND (l. 1478-1479)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_LAND_ragg`: p_LAND(GLOBIOMragg, allLC_TYPE, SelecScen, ScenYear): GLOBIOM's countries' land summed to its regions (REGION58_COUNTRY_MAP).

```gams
p_LAND(GLOBIOMragg,allLC_TYPE,SelecScen,ScenYear)
= sum(REGION%Nragg%_COUNTRY_MAP(GLOBIOMragg,GLOBIOMCOUNTRY),p_LAND(GLOBIOMcountry,allLC_TYPE,SelecScen,ScenYear));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e19"></a>
## p_GLOBIOM (l. 1586)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOM`: p_GLOBIOM(GLOBIOMragg, ., ., SelecScen, ScenYear): land use, macro data, herds and crop areas (LEVEL), prices, supply (ProdQ), demand (DN), processing (BIOM), feed (FTN) of GLOBIOM's columns and rows; the processing products' processing as their production (PRODQ).

```gams
p_GLOBIOM(GLOBIOMragg,GLOBIOMcols,"LEVEL",SelecScen,ScenYear)  = SUM(SAMEAS(GLobiomCols,allLC_Type),p_LAND(GLOBIOMragg,allLC_TYPE,SelecScen,ScenYear)) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e20"></a>
## p_GLOBIOM (l. 1588-1589)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOM`: p_GLOBIOM(GLOBIOMragg, ., ., SelecScen, ScenYear): land use, macro data, herds and crop areas (LEVEL), prices, supply (ProdQ), demand (DN), processing (BIOM), feed (FTN) of GLOBIOM's columns and rows; the processing products' processing as their production (PRODQ).

```gams
p_GLOBIOM(GLOBIOMregion,GLOBIOMmacro,"LEVEL",SelecScen,LongYr)
          = SUM(SelecScen_map(selecScen,macroScen,bioEnScen,IEAscen) ,p_MACRO(GLOBIOMregion,GLOBIOMmacro,macroScen,LongYr));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e21"></a>
## p_GLOBIOM (l. 1590)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOM`: p_GLOBIOM(GLOBIOMragg, ., ., SelecScen, ScenYear): land use, macro data, herds and crop areas (LEVEL), prices, supply (ProdQ), demand (DN), processing (BIOM), feed (FTN) of GLOBIOM's columns and rows; the processing products' processing as their production (PRODQ).

```gams
p_GLOBIOM(GLOBIOMragg,ANIMAL,"LEVEL",SelecScen,ScenYear) $ GLobiomCols(ANIMAL) = p_LIVESTOCK(GLOBIOMragg,ANIMAL,SelecScen,ScenYear) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e22"></a>
## p_GLOBIOM (l. 1591)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOM`: p_GLOBIOM(GLOBIOMragg, ., ., SelecScen, ScenYear): land use, macro data, herds and crop areas (LEVEL), prices, supply (ProdQ), demand (DN), processing (BIOM), feed (FTN) of GLOBIOM's columns and rows; the processing products' processing as their production (PRODQ).

```gams
p_GLOBIOM(GLOBIOMragg,%CRP%,"LEVEL",SelecScen,ScenYear) $ GLobiomCols(%CRP%) = p_CROP_AREA(GLOBIOMragg,%CRP%,SelecScen,ScenYear)  ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e23"></a>
## p_GLOBIOM (l. 1592)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOM`: p_GLOBIOM(GLOBIOMragg, ., ., SelecScen, ScenYear): land use, macro data, herds and crop areas (LEVEL), prices, supply (ProdQ), demand (DN), processing (BIOM), feed (FTN) of GLOBIOM's columns and rows; the processing products' processing as their production (PRODQ).

```gams
p_GLOBIOM(GLOBIOMragg,"Price",GLOBIOMrows,SelecScen,ScenYear) = p_PRICE(GLOBIOMragg,GLOBIOMrows,SelecScen,ScenYear) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e24"></a>
## p_GLOBIOM (l. 1593)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOM`: p_GLOBIOM(GLOBIOMragg, ., ., SelecScen, ScenYear): land use, macro data, herds and crop areas (LEVEL), prices, supply (ProdQ), demand (DN), processing (BIOM), feed (FTN) of GLOBIOM's columns and rows; the processing products' processing as their production (PRODQ).

```gams
p_GLOBIOM(GLOBIOMragg,"ProdQ",GLOBIOMrows,SelecScen,ScenYear) = p_supply(GLOBIOMragg,GLOBIOMrows,SelecScen,ScenYear);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e25"></a>
## p_GLOBIOM (l. 1594)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOM`: p_GLOBIOM(GLOBIOMragg, ., ., SelecScen, ScenYear): land use, macro data, herds and crop areas (LEVEL), prices, supply (ProdQ), demand (DN), processing (BIOM), feed (FTN) of GLOBIOM's columns and rows; the processing products' processing as their production (PRODQ).

```gams
p_GLOBIOM(GLOBIOMragg,"DN",GLOBIOMrows,SelecScen,ScenYear) = p_demand(GLOBIOMragg,GLOBIOMrows,SelecScen,ScenYear);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e26"></a>
## p_GLOBIOM (l. 1595)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOM_trade`: p_GLOBIOM(GLOBIOMragg, EXPTA / IMPTA, GLOBIOMrows, SelecScen, ScenYear): the region's trade flows summed over the partners.

```gams
p_GLOBIOM(GLOBIOMragg,"EXPTA",GLOBIOMrows,SelecScen,ScenYear) = sum(GLOBIOMragg1,p_globiomTrade(GLOBIOMragg1,GLOBIOMragg,GLOBIOMrows,SelecScen,ScenYear));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e27"></a>
## p_GLOBIOM (l. 1596)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOM_trade`: p_GLOBIOM(GLOBIOMragg, EXPTA / IMPTA, GLOBIOMrows, SelecScen, ScenYear): the region's trade flows summed over the partners.

```gams
p_GLOBIOM(GLOBIOMragg,"IMPTA",GLOBIOMrows,SelecScen,ScenYear) = sum(GLOBIOMragg1,p_globiomTrade(GLOBIOMragg,GLOBIOMragg1,GLOBIOMrows,SelecScen,ScenYear));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e28"></a>
## p_GLOBIOM (l. 1597)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOM`: p_GLOBIOM(GLOBIOMragg, ., ., SelecScen, ScenYear): land use, macro data, herds and crop areas (LEVEL), prices, supply (ProdQ), demand (DN), processing (BIOM), feed (FTN) of GLOBIOM's columns and rows; the processing products' processing as their production (PRODQ).

```gams
p_GLOBIOM(GLOBIOMragg,"BIOM",GLOBIOMrows,SelecScen,ScenYear) = p_process(GLOBIOMragg,GLOBIOMrows,SelecScen,ScenYear);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e29"></a>
## p_GLOBIOM (l. 1598)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOM`: p_GLOBIOM(GLOBIOMragg, ., ., SelecScen, ScenYear): land use, macro data, herds and crop areas (LEVEL), prices, supply (ProdQ), demand (DN), processing (BIOM), feed (FTN) of GLOBIOM's columns and rows; the processing products' processing as their production (PRODQ).

```gams
p_GLOBIOM(GLOBIOMragg,"FTN",GLOBIOMrows,SelecScen,ScenYear) = p_feed(GLOBIOMragg,GLOBIOMrows,SelecScen,ScenYear);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e30"></a>
## p_GLOBIOM (l. 1599-1600)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOM_ALMILK`: p_GLOBIOM(GLOBIOMragg, "PRODQ", "ALMILK", SelecScen, ScenYear): cow and sheep and goat milk.

```gams
p_GLOBIOM(GLOBIOMragg,"PRODQ","ALMILK",SelecScen,ScenYear) = p_GLOBIOM(GLOBIOMragg,"PRODQ","BVMILK",SelecScen,ScenYear) +
                                                   p_GLOBIOM(GLOBIOMragg,"PRODQ","SGMILK",SelecScen,ScenYear);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e31"></a>
## p_GLOBIOM (l. 1601)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOM`: p_GLOBIOM(GLOBIOMragg, ., ., SelecScen, ScenYear): land use, macro data, herds and crop areas (LEVEL), prices, supply (ProdQ), demand (DN), processing (BIOM), feed (FTN) of GLOBIOM's columns and rows; the processing products' processing as their production (PRODQ).

```gams
p_GLOBIOM(GLOBIOMragg,"PRODQ",PROCPR,SelecScen,ScenYear) $ GLobiomrows(PROCPR) = p_GLOBIOM(GLOBIOMragg,"BIOM",PROCPR,SelecScen,ScenYear);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e32"></a>
## p_GLOBIOM (l. 1602)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOM_BIOM_PROCPR`: p_GLOBIOM(GLOBIOMragg, "BIOM", PROCPR, SelecScen, ScenYear): removed (the processing products' production).

```gams
p_GLOBIOM(GLOBIOMragg,"BIOM",PROCPR,SelecScen,ScenYear) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e33"></a>
## p_GLOBIOM (l. 1603-1604)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOM_DG`: p_GLOBIOM(GLOBIOMragg, "PRODQ", Corn_Dg / Whea_Dg, SelecScen, ScenYear): the processing of maize or wheat times the distillers' grains' yield of the ethanol process (processData).

```gams
p_GLOBIOM(GLOBIOMragg,"PRODQ","Corn_Dg",SelecScen,ScenYear) = p_GLOBIOM(GLOBIOMragg,"BIOM","Corn",SelecScen,ScenYear) *
                                                       processData(GLOBIOMragg,"CorntoEthol","Corn_DG");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e34"></a>
## p_GLOBIOM (l. 1605-1606)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOM_DG`: p_GLOBIOM(GLOBIOMragg, "PRODQ", Corn_Dg / Whea_Dg, SelecScen, ScenYear): the processing of maize or wheat times the distillers' grains' yield of the ethanol process (processData).

```gams
p_GLOBIOM(GLOBIOMragg,"PRODQ","Whea_Dg",SelecScen,ScenYear) = p_GLOBIOM(GLOBIOMragg,"BIOM","Whea",SelecScen,ScenYear) *
                                                       processData(GLOBIOMragg,"WheatoEthol","Whea_DG");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e35"></a>
## p_GLOBIOMmappedCols (l. 1743-1746)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOMmappedCols`: p_GLOBIOMmappedCols(RMall, COLSMappedToGlobiom, GLOBIOMROWSmapped, SelecScen, longYrSel) but UVAP: GLOBIOM's regions' values summed over the region's GLOBIOM regions and the columns mapped.

```gams
p_GLOBIOMmappedCols(RMall,COLSMappedToGlobiom,GLOBIOMROWSmapped,SelecScen,longYrSel)
      $ (not sameas(colsMappedToGlobiom,"UVAP"))
      = SUM((rmAll_to_GLOBIOM(RMALL,GLOBIOMragg),COLS_TO_GLOBIOM(COLSMappedToGlobiom,GLOBIOMCOLSMapped)),
             p_GLOBIOM(GLOBIOMragg,GLOBIOMcolsMapped,GLOBIOMrowsMapped,SelecScen,longYrSel));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e36"></a>
## p_GLOBIOMmappedCols (l. 1748-1755)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOMmappedCols_UVAP`: p_GLOBIOMmappedCols(RMall, "UVAP", GLOBIOMROWSmapped, SelecScen, longYrSel) with production: the prices of the region's GLOBIOM regions weighted by their production.

```gams
p_GLOBIOMmappedCols(RMall,"UVAP",GLOBIOMROWSmapped,SelecScen,longYrSel)
      $ SUM((rmAll_to_GLOBIOM(RMALL,GLOBIOMragg)),
             p_GLOBIOM(GLOBIOMragg,"PRODQ",GLOBIOMrowsMapped,SelecScen,longYrSel))
      = SUM((rmAll_to_GLOBIOM(RMALL,GLOBIOMragg)),
             p_GLOBIOM(GLOBIOMragg,"PRICE",GLOBIOMrowsMapped,SelecScen,longYrSel)
            *p_GLOBIOM(GLOBIOMragg,"PRODQ",GLOBIOMrowsMapped,SelecScen,longYrSel))
      / SUM((rmAll_to_GLOBIOM(RMALL,GLOBIOMragg)),
             p_GLOBIOM(GLOBIOMragg,"PRODQ",GLOBIOMrowsMapped,SelecScen,longYrSel));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e37"></a>
## p_GLOBIOMmapped (l. 1757-1759)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOMmapped_rows`: p_GLOBIOMmapped(RMall, COLSMappedToGlobiom, ROWSMappedToGlobiom, SelecScen, longYrSel): the mapped columns' values summed over the GLOBIOM rows mapped to CAPRI's row.

```gams
p_GLOBIOMmapped(RMall,COLSMappedToGlobiom,ROWSMappedToGlobiom,SelecScen,longYrSel)
      = SUM(rows_TO_GLOBIOM(RowsMappedToGlobiom,GLOBIOMrowsMapped),
             p_GLOBIOMmappedCOLS(RMall,COLSMappedToGlobiom,GLOBIOMrowsMapped,SelecScen,longYrSel));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e38"></a>
## p_GLOBIOMmapped (l. 1872-1873)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOMmapped_B2000`: p_GLOBIOMmapped(RMall, ., ., SelecScen, 'B2000'): 2000's values (2000 then removed, l. 1874); p_globiomInfo(RMall, ., ., 'data', SelecScen, longYrSel): the mapped values.

```gams
p_GLOBIOMmapped(RMall,COLSMappedToGlobiom,ROWSMappedToGlobiom,SelecScen,'B2000')
   = p_GLOBIOMmapped(RMall,COLSMappedToGlobiom,ROWSMappedToGlobiom,SelecScen,'2000') ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e39"></a>
## p_GLOBIOMmapped (l. 1874)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOMmapped_removed`: p_GLOBIOMmapped(., '2000') once copied to B2000; p_GLOBIOMmapped(RMALL, MrkPos, "SUGB", ., .) but PROD once in SUGA: removed.

```gams
p_GLOBIOMmapped(RMall,COLSMappedToGlobiom,ROWSMappedToGlobiom,SelecScen,'2000') = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e40"></a>
## p_GLOBIOMmapped (l. 1884-1887)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOMmapped_SUGA`: p_GLOBIOMmapped(RMALL, MrkPos, "SUGA", SelecScen, longYrSel): sugar from cane (9.4%) and beet (15%).

```gams
     p_GLOBIOMmapped(RMALL,MrkPos,"SUGA",SelecScen,longYrSel)
*         Remember mapping of cane to SUGA above:
        = p_GLOBIOMmapped(RMALL,MrkPos,"SUGA",SelecScen,longYrSel) * p_prcy("SUGC")
        + p_GLOBIOMmapped(RMALL,MrkPos,"SUGB",SelecScen,longYrSel) * p_prcy("SUGB");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e41"></a>
## p_GLOBIOMmapped (l. 1889)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOMmapped_removed`: p_GLOBIOMmapped(., '2000') once copied to B2000; p_GLOBIOMmapped(RMALL, MrkPos, "SUGB", ., .) but PROD once in SUGA: removed.

```gams
p_GLOBIOMmapped(RMALL,MrkPos,"SUGB",SelecScen,longYrSel) $ (NOT SAMEAS(MrkPos,"PROD")) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e42"></a>
## p_GLOBIOMmapped (l. 1894-1897)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOMmapped_DOMM`: p_GLOBIOMmapped(RMALL, "DOMM", ROWSMappedToGlobiom, SelecScen, longYrSel): human consumption, biofuel use and feed.

```gams
p_GLOBIOMmapped(RMALL,"DOMM",ROWSMappedToGlobiom,SelecScen,longYrSel)
    = p_GLOBIOMmapped(RMALL,"HCOM",ROWSMappedToGlobiom,SelecScen,longYrSel)
    + p_GLOBIOMmapped(RMALL,"BIOF",ROWSMappedToGlobiom,SelecScen,longYrSel)
    + p_GLOBIOMmapped(RMALL,"FEDM",ROWSMappedToGlobiom,SelecScen,longYrSel);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e43"></a>
## p_GLOBIOMmapped (l. 1900-1903)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOMmapped_DOMM_PROD`: p_GLOBIOMmapped(RMALL, "DOMM", COMI / SGMI / SUGB, ., .): production; p_GLOBIOMmapped(RMALL, "PROD", youngHeif, ., .): the heifers' herd (HEIR.LEVL).

```gams
p_GLOBIOMmapped(RMALL,"DOMM",ROWSMappedToGlobiom,SelecScen,longYrSel) $ (   SAMEAS(RowsMappedToGlobiom,"COMI")
                                                                             or SAMEAS(RowsMappedToGlobiom,"SGMI")
                                                                             or SAMEAS(RowsMappedToGlobiom,"SUGB"))
    = p_GLOBIOMmapped(RMALL,"PROD",ROWSMappedToGlobiom,SelecScen,longYrSel);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e44"></a>
## p_GLOBIOMmapped (l. 1911)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOMmapped_DOMM_PROD`: p_GLOBIOMmapped(RMALL, "DOMM", COMI / SGMI / SUGB, ., .): production; p_GLOBIOMmapped(RMALL, "PROD", youngHeif, ., .): the heifers' herd (HEIR.LEVL).

```gams
p_GLOBIOMmapped(RMALL,"PROD",youngHeif,SelecScen,longYrSel)    = p_GLOBIOMmapped(RMALL,"HEIR","LEVL",SelecScen,longYrSel);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e45"></a>
## p_globiomInfo (l. 1913-1914)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOMmapped_B2000`: p_GLOBIOMmapped(RMall, ., ., SelecScen, 'B2000'): 2000's values (2000 then removed, l. 1874); p_globiomInfo(RMall, ., ., 'data', SelecScen, longYrSel): the mapped values.

```gams
p_globiomInfo(RMall,COLSMappedToGlobiom,ROWSMappedToGlobiom,'data',SelecScen,longYrSel)
   = p_GLOBIOMmapped(RMall,COLSMappedToGlobiom,ROWSMappedToGlobiom,SelecScen,longYrSel) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e46"></a>
## p_GLOBIOMmapped (l. 1919-1927)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_GLOBIOMmapped_World_UVAP`: p_GLOBIOMmapped("World", "UVAP", ROWSMappedToGlobiom, SelecScen, longYrSel): the market regions' prices weighted by production plus demand, where there are any.

```gams
p_GLOBIOMmapped("World","UVAP",ROWSMappedToGlobiom,SelecScen,longYrSel)
    $ SUM(RW_TO_RM("World",RM), (p_GLOBIOMmapped(RM,"PROD",ROWSMappedToGlobiom,SelecScen,longYrSel)
                                +p_GLOBIOMmapped(RM,"DOMM",ROWSMappedToGlobiom,SelecScen,longYrSel)))
    = SUM(RW_TO_RM("World",RM),  p_GLOBIOMmapped(RM,"UVAP",ROWSMappedToGlobiom,SelecScen,longYrSel)
                               *(p_GLOBIOMmapped(RM,"PROD",ROWSMappedToGlobiom,SelecScen,longYrSel)
                                +p_GLOBIOMmapped(RM,"DOMM",ROWSMappedToGlobiom,SelecScen,longYrSel)))
    / SUM(RW_TO_RM("World",RM), (p_GLOBIOMmapped(RM,"PROD",ROWSMappedToGlobiom,SelecScen,longYrSel)
                                +p_GLOBIOMmapped(RM,"DOMM",ROWSMappedToGlobiom,SelecScen,longYrSel)))
    ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e47"></a>
## p_globiomInfo (l. 1938-1944)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_globiomInfo_factorB2000`: p_globiomInfo(RMall, ., ., 'factorB2000', SelecScen, longYrSelWo00) where B2000 is positive (BIOF not): the year's value over B2000's, 1E-6 where the year has none.

```gams
p_globiomInfo(RMall,COLSMappedToGlobiom,ROWSMappedToGlobiom,'factorB2000',SelecScen,longYrSelWo00)
               $ ( (p_GLOBIOMmapped(RMall,COLSMappedToGlobiom,ROWSMappedToGlobiom,SelecScen,'B2000') gt eps)
                 $ (Not SAMEAS(COLSMappedToGlobiom,'BIOF')))
    = (  p_GLOBIOMmapped(RMall,COLSMappedToGlobiom,ROWSMappedToGlobiom,SelecScen,longYrSelWo00)
      /  p_GLOBIOMmapped(RMall,COLSMappedToGlobiom,ROWSMappedToGlobiom,SelecScen,'B2000')  )
                      $        p_GLOBIOMmapped(RMall,COLSMappedToGlobiom,ROWSMappedToGlobiom,SelecScen,longYrSelWo00)
      + 1e-6          $ (NOT   p_GLOBIOMmapped(RMall,COLSMappedToGlobiom,ROWSMappedToGlobiom,SelecScen,longYrSelWo00)) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e48"></a>
## p_globiomInfo (l. 1948-1956)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_globiomInfo_factorB2000_one`: p_globiomInfo(RMall, ., ., 'factorB2000', SelecScen, longYrSelWo00) of the market and world regions where neither B2000 nor the year has a positive value, of a position with projections: 1.

```gams
     p_globiomInfo(RMall,COLSMappedToGlobiom,ROWSMappedToGlobiom,'factorB2000',SelecScen,longYrSelWo00)
                    $ ( (p_GLOBIOMmapped(RMall,COLSMappedToGlobiom,ROWSMappedToGlobiom,SelecScen,'B2000') le eps)
                      $ (p_GLOBIOMmapped(RMall,COLSMappedToGlobiom,ROWSMappedToGlobiom,SelecScen,longYrSelWo00) le eps)
                      $ (Not p_globiomInfo(RMall,COLSMappedToGlobiom,ROWSMappedToGlobiom,'factorB2000',SelecScen,longYrSelWo00))
                      $ nonEmptyColsRows(COLSMappedToGlobiom,ROWSMappedToGlobiom)
                      $ (Not SAMEAS(COLSMappedToGlobiom,'BIOF'))
*                       no assignment of 1 to irrelevant regions like "EU", "RW", "Allimporters" etc
                      $ (RM(RMall) or RMS(RMall) or RW(RMall)))
         = 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e49"></a>
## p_globiomInfo (l. 1969-1973)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_globiomInfo_factorB2000_RM`: p_globiomInfo(RM, macro, "LEVL", 'factorB2000', SelecScen, longYrSelWo00) without a value: the mean of its parts' factors (those with one).

```gams
p_globiomInfo(RM,macro,"LEVL",'factorB2000',SelecScen,longYrSelWo00) $ (    (NOT p_globiomInfo(RM,macro,"LEVL",'factorB2000',SelecScen,longYrSelWo00))
                                                         and SUM(RMS_TO_RM(RMS,RM) $ p_globiomInfo(RMS,macro,"LEVL",'factorB2000',SelecScen,longYrSelWo00),1))

     = SUM(RMS_TO_RM(RMS,RM), p_globiomInfo(RMS,macro,"LEVL",'factorB2000',SelecScen,longYrSelWo00))
     / SUM(RMS_TO_RM(RMS,RM) $ p_globiomInfo(RMS,macro,"LEVL",'factorB2000',SelecScen,longYrSelWo00),1);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e50"></a>
## p_globiomInfo (l. 1976)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_globiomInfo_factorB2000_removed`: p_globiomInfo's factorB2000 of NECR and of the demand and trade positions (shares instead): removed.

```gams
p_globiomInfo(RMALL,'NECR',rows,'factorB2000',SelecScen,longYrSel) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e51"></a>
## p_globiomInfo (l. 1989-1990)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_globiomInfo_share_DemPosDis`: p_globiomInfo(RMALL, DemPosDis, rows, 'share', SelecScen, longYrSel) with demand: the demand component's share of DOMM.

```gams
p_globiomInfo(RMALL,DemPosDis,rows,'share',SelecScen,longYrSel) $ p_GLOBIOMmapped(RMALL,"DOMM",ROWS,SelecScen,longYrSel)
       =p_GLOBIOMmapped(RMALL,DemPosDis,ROWS,SelecScen,longYrSel)/p_GLOBIOMmapped(RMALL,"DOMM",ROWS,SelecScen,longYrSel);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e52"></a>
## p_globiomInfo (l. 1993)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_globiomInfo_factorB2000_removed`: p_globiomInfo's factorB2000 of NECR and of the demand and trade positions (shares instead): removed.

```gams
p_globiomInfo(RMALL,DemPosDis,rows,'factorB2000',SelecScen,longYrSel) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e53"></a>
## p_globiomInfo (l. 2000-2003)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_globiomInfo_share_TradePos`: p_globiomInfo(RMALL, TradePos, rows, 'share', SelecScen, longYrSel): imports or exports over demand plus production, where there are any.

```gams
p_globiomInfo(RMALL,TradePos,rows,'share',SelecScen,longYrSel)
       $ (p_GLOBIOMmapped(RMALL,"DOMM",ROWS,SelecScen,longYrSel)+p_GLOBIOMmapped(RMALL,"PROD",ROWS,SelecScen,longYrSel))
       =  p_GLOBIOMmapped(RMALL,TradePos,ROWS,SelecScen,longYrSel)
       / (p_GLOBIOMmapped(RMALL,"DOMM",ROWS,SelecScen,longYrSel)+p_GLOBIOMmapped(RMALL,"PROD",ROWS,SelecScen,longYrSel));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e54"></a>
## p_globiomInfo (l. 2006)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_globiomInfo_factorB2000_removed`: p_globiomInfo's factorB2000 of NECR and of the demand and trade positions (shares instead): removed.

```gams
p_globiomInfo(RMALL,TradePos,rows,'factorB2000',SelecScen,longYrSel) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e55"></a>
## p_baseDat (l. 2053-2055)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_baseDat_mean`: p_baseDat(., ., ., Bas00AndBAS): the mean of the three years of B2000 (1999-2001) or of the base year, of CAPREG's time series (NUTS0) and p_worldPop (INHA.LEVL).

```gams
        p_baseDat(NUTS0,projCols,projRows,Bas00AndBAS) $ projColsRows(projCols,projRows)
*          NOTE: The completions in create_longrun_info.gms have ensured that P_CAPREGDATA is filled completely on BasCur
        = SUM(BasCUR, P_capregData(NUTS0,projCols,projRows,BasCUR))/3;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e56"></a>
## p_baseDat (l. 2058-2061)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_baseDat_YILD`: p_baseDat(NUTS0, projCols, "YILD", Bas00AndBAS) with a level: the yields weighted by the levels.

```gams
p_baseDat(NUTS0,projCols,"YILD",Bas00AndBAS)
$ (SUM(BasCUR,P_capregData(NUTS0,projCols,"LEVL",BasCUR)) )
= SUM(BasCUR,P_capregData(NUTS0,projCols,"YILD",BasCUR) * P_capregData(NUTS0,projCols,"LEVL",BasCUR))
/ SUM(BasCUR,                                      P_capregData(NUTS0,projCols,"LEVL",BasCUR)) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e57"></a>
## p_baseDat (l. 2064-2067)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_baseDat_UVAP`: p_baseDat(NUTS0, "UVAP", projRows, Bas00AndBAS): the prices weighted by gross production (1 where there is none).

```gams
p_baseDat(NUTS0,"UVAP",projRows,Bas00AndBAS)
= SUM(BasCUR, (P_capregData(NUTS0,"UVAP",projRows,BasCUR) )
            * (P_capregData(NUTS0,"GROF",projRows,BasCUR) + 1 $ (NOT P_capregData(NUTS0,"GROF",projRows,BasCUR))))
/ SUM(BasCUR, (P_capregData(NUTS0,"GROF",projRows,BasCUR) + 1 $ (NOT P_capregData(NUTS0,"GROF",projRows,BasCUR))));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e58"></a>
## p_dataMarket (l. 2075-2080)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_dataMarket_1999`: p_dataMarket(RMAll, projCols, projRows, "1999") without a value, for B2000: 2000's.

```gams
p_dataMarket(RMAll,projCols,projRows,"1999") $ (   (NOT p_dataMarket(RMAll,projCols,projRows,"1999"))
                                                 $ p_dataMarket(RMAll,projCols,projRows,"2000")
                                                 $ ((NOT SUM(SAMEAS(RMALL,NUTS0),1)) or sameas(projCols,"GDP"))
                                                 $ projColsRows(projCols,projRows)
                                                 $ SAMEAS(Bas00AndBAS,"B2000") )
= p_dataMarket(RMAll,projCols,projRows,"2000");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e59"></a>
## p_baseDat (l. 2096-2098)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_baseDat_dataMarket`: p_baseDat(RMall, projCols, projRows, Bas00AndBAS) of the regions but the member states (GDP of all): the mean of p_dataMarket's three years.

```gams
p_baseDat(RMall,projCols,projRows,Bas00AndBAS) $ (   ((NOT SUM(SAMEAS(RMALL,NUTS0),1)) or sameas(projCols,"GDP"))
                                                  $  projColsRows(projCols,projRows))
= SUM(BasCUR, p_dataMarket(RMAll,projCols,projRows,BasCUR))/3;
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them; Python's sum() is compensated); the domain condition and the loops in the caller (globiom.py).

<a id="e60"></a>
## p_baseDat (l. 2102)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_baseDat_mean`: p_baseDat(., ., ., Bas00AndBAS): the mean of the three years of B2000 (1999-2001) or of the base year, of CAPREG's time series (NUTS0) and p_worldPop (INHA.LEVL).

```gams
p_baseDat(RMall,"INHA","LEVL",Bas00AndBAS) = SUM(BasCUR, p_worldPop(BasCur,RMALL) )/3;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e61"></a>
## p_globiomInfo (l. 2125-2126)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_globiomInfo_share_landuse`: p_globiomInfo(rmAll, Cols, "LEVL", 'share', SelecScen, "B2000") of the land uses of the member states: GLOBIOM's B2000 over CAPRI's (at least 0.001).

```gams
p_globiomInfo(rmAll,Cols,"LEVL",'share',SelecScen,"B2000") $ (landuseARTO(cols) $ MSall(rmAll))
      = p_globiomInfo(rmAll,Cols,"LEVL",'data',SelecScen,"B2000") / MAX(.001, p_baseDat(rmAll,Cols,"LEVL","B2000")) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e62"></a>
## p_globiomInfo (l. 2131-2140)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_globiomInfo_factorB2000_BAS`: p_globiomInfo(RMALL, projCols, projRows, 'factorB2000', SelecScen, "20%BAS%") of a projected position: one plus the change from B2000 to the base year where both are positive, at least 0.1.

```gams
    p_globiomInfo(RMALL,projCols,projRows,'factorB2000',SelecScen,"20%BAS%")
       $ SUM(longYrSelWo00, p_globiomInfo(RMall,projcols,projrows,'factorB2000',SelecScen,longYrSelWo00))
*        small change factors relative to 2000 may give huge change factors relative to BAS =>
       = MAX(.1,(  1.
*                If we are lacking one nonzero Basedat, assume a change factor of 1 from B2000 to BAS
*                (better than loosing the information altogether)
                 + (p_baseDat(RMall,projCols,projRows,"20%BAS%")/p_baseDat(RMall,projCols,projRows,"B2000")-1)
                    $ (    (p_baseDat(RMall,projCols,projRows,"20%BAS%") GT 0)
                       and (p_baseDat(RMall,projCols,projRows,"B2000") GT 0))
                    ));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).

<a id="e63"></a>
## p_globiomInfo (l. 2144-2145)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/convert_globiom.py`, `p_globiomInfo_GDP_real`: p_globiomInfo(RMALL, "GDP", "LEVL", 'factorB2000', SelecScen, "20%BAS%"): in real terms (1.9% inflation a year).

```gams
p_globiomInfo(RMALL,"GDP","LEVL",'factorB2000',SelecScen,"20%BAS%")
   = p_globiomInfo(RMALL,"GDP","LEVL",'factorB2000',SelecScen,"20%BAS%")/1.019**(calyea("20%BAS%")-calyea("2000"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (globiom (collect, mapped, factors, base_factors)).
