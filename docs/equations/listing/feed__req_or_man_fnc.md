# feed/req_or_man_fnc.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/feed/req_or_man_fnc.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 139 quoted blocks, 0 of them equations; 3 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [100-110](#e1) | `DATA` | `capri_mod.feed.equations.manure_output.state.DATA_AGGR_YCOW` | ported |
| [112-114](#e2) | `p_stockingRate` | `capri_mod.feed.equations.manure_output.state.p_stockingRate` | ported |
| [125-136](#e3) | `p_dataCopy_man` | `capri_mod.feed.equations.manure_output.state.p_dataCopy_man` | departure |
| [125-136](#e4) | `p_dataCopy_req` | `capri_mod.feed.equations.requirements.state.p_dataCopy_req` | departure |
| [144-148](#e5) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.dairy_cows.p_dataCopy_curRows_DCOW` | ported |
| [150-152](#e6) | `p_milkFatCont` | `capri_mod.feed.equations.manure_output.dairy_cows.p_milkFatCont` | ported |
| [152](#e7) | `p_milkFatCont` | `capri_mod.feed.equations.requirements.dairy_cows.p_milkFatCont` | ported |
| [156](#e8) | `p_meanLiveWgt` | `capri_mod.feed.equations.manure_output.dairy_cows.p_meanLiveWgt_DCOW` | ported |
| [156](#e9) | `p_meanLiveWgt` | `capri_mod.feed.equations.requirements.dairy_cows.p_meanLiveWgt_DCOW` | ported |
| [160](#e10) | `p_animProdDays_DCOW` | `capri_mod.feed.equations.requirements.dairy_cows.p_animProdDays_DCOW` | ported |
| [164-169](#e11) | `p_milkPerDay` | `capri_mod.feed.equations.requirements.dairy_cows.p_milkPerDay_DCOW` | ported |
| [164-173](#e12) | `p_milkPerDay` | `capri_mod.feed.equations.manure_output.dairy_cows.p_milkPerDay_DCOW` | ported |
| [175-185](#e13) | `p_crprReq` | `capri_mod.feed.equations.manure_output.dairy_cows.p_crprReq_DCOW` | ported |
| [179-185](#e14) | `p_crprReq` | `capri_mod.feed.equations.requirements.dairy_cows.p_crprReq_DCOW` | ported |
| [192-193](#e15) | `p_fatCorMilk` | `capri_mod.feed.equations.requirements.dairy_cows.p_fatCorMilk_DCOW` | ported |
| [197-222](#e16) | `p_animReq` | `capri_mod.feed.equations.requirements.dairy_cows.p_animReq_DCOW_energy` | ported |
| [226-231](#e17) | `p_animReq` | `capri_mod.feed.equations.requirements.dairy_cows.p_animReq_DCOW_dry_matter` | ported |
| [242-245](#e18) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.suckler_cows.p_dataCopy_curRows_SCOW` | ported |
| [249](#e19) | `p_meanLiveWgt` | `capri_mod.feed.equations.manure_output.suckler_cows.p_meanLiveWgt_SCOW` | ported |
| [249-250](#e20) | `p_meanLiveWgt` | `capri_mod.feed.equations.requirements.suckler_cows.p_meanLiveWgt_SCOW` | ported |
| [254-256](#e21) | `p_milkPerDay` | `capri_mod.feed.equations.requirements.suckler_cows.p_milkPerDay_SCOW` | ported |
| [254-259](#e22) | `p_milkPerDay` | `capri_mod.feed.equations.manure_output.suckler_cows.p_milkPerDay_SCOW` | ported |
| [261-271](#e23) | `p_crprReq` | `capri_mod.feed.equations.manure_output.suckler_cows.p_crprReq_SCOW` | ported |
| [265-271](#e24) | `p_crprReq` | `capri_mod.feed.equations.requirements.suckler_cows.p_crprReq_SCOW` | ported |
| [277-318](#e25) | `p_fatCorMilk` | `capri_mod.feed.equations.requirements.suckler_cows.p_animReq_SCOW` | ported |
| [325-332](#e26) | `p_femWgt` | `capri_mod.feed.equations.manure_output.suckler_cows.p_femWgt` | ported |
| [326-332](#e27) | `p_femWgt` | `capri_mod.feed.equations.requirements.suckler_cows.p_femWgt` | ported |
| [343-347](#e28) | `p_dailyWgtIncrease` | `capri_mod.feed.equations.manure_output.calves.p_dailyWgtIncrease_CALF` | ported |
| [343-347](#e29) | `p_dailyWgtIncrease` | `capri_mod.feed.equations.requirements.calves.p_dailyWgtIncrease_CALF` | ported |
| [353-361](#e30) | `p_animProdDays` | `capri_mod.feed.equations.manure_output.calves.p_animProdDays_CALF` | ported |
| [353-361](#e31) | `p_animProdDays` | `capri_mod.feed.equations.requirements.calves.p_animProdDays_CALF` | ported |
| [367-374](#e32) | `p_meanLiveWgt` | `capri_mod.feed.equations.manure_output.calves.p_meanLiveWgt_CALF_light` | ported |
| [367-384](#e33) | `p_meanLiveWgt` | `capri_mod.feed.equations.requirements.calves.CALF_light` | ported |
| [377-384](#e34) | `p_fatngDays` | `capri_mod.feed.equations.manure_output.calves.p_fatngDays_CALF_light` | ported |
| [386-390](#e35) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.calves.p_dataCopy_curRows_CALF_light` | ported |
| [392-396](#e36) | `p_crprReq` | `capri_mod.feed.equations.manure_output.calves.p_crprReq_CALF_light` | ported |
| [394-396](#e37) | `p_crprReq` | `capri_mod.feed.equations.requirements.calves.p_crprReq_CALF_light` | ported |
| [403-424](#e38) | `p_animReq` | `capri_mod.feed.equations.requirements.calves.p_animReq_CALF_light` | ported |
| [432-438](#e39) | `p_meanLiveWgt` | `capri_mod.feed.equations.manure_output.calves.p_meanLiveWgt_CALF_heavy_b1` | ported |
| [432-448](#e40) | `p_meanLiveWgt` | `capri_mod.feed.equations.requirements.calves.CALF_heavy_b1` | ported |
| [440-448](#e41) | `p_fatngDays` | `capri_mod.feed.equations.manure_output.calves.p_fatngDays_CALF_heavy_b1` | ported |
| [450-454](#e42) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.calves.p_dataCopy_curRows_CALF_heavy_b1` | ported |
| [456-460](#e43) | `p_crprReq` | `capri_mod.feed.equations.manure_output.calves.p_crprReq_CALF_heavy_b1` | ported |
| [458-460](#e44) | `p_crprReq` | `capri_mod.feed.equations.requirements.calves.p_crprReq_CALF_heavy_b1` | ported |
| [467-488](#e45) | `p_animReq` | `capri_mod.feed.equations.requirements.calves.p_animReq_CALF_heavy_b1` | ported |
| [493-503](#e46) | `p_meanLiveWgt` | `capri_mod.feed.equations.manure_output.calves.p_meanLiveWgt_CALF_heavy_b2` | ported |
| [493-518](#e47) | `p_meanLiveWgt` | `capri_mod.feed.equations.requirements.calves.CALF_heavy_b2` | ported |
| [507-518](#e48) | `p_fatngDays` | `capri_mod.feed.equations.manure_output.calves.p_fatngDays_CALF_heavy_b2` | ported |
| [521-526](#e49) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.calves.p_dataCopy_curRows_CALF_heavy_b2` | ported |
| [528-532](#e50) | `p_crprReq` | `capri_mod.feed.equations.manure_output.calves.p_crprReq_CALF_heavy_b2` | ported |
| [530-532](#e51) | `p_crprReq` | `capri_mod.feed.equations.requirements.calves.p_crprReq_CALF_heavy_b2` | ported |
| [539-564](#e52) | `p_animReq` | `capri_mod.feed.equations.requirements.calves.p_animReq_CALF_heavy_b2` | ported |
| [576-583](#e53) | `p_fatngDays` | `capri_mod.feed.equations.manure_output.calves.CALR_weaning` | ported |
| [585-589](#e54) | `p_crprReq` | `capri_mod.feed.equations.manure_output.calves.p_crprReq_CALR_weaning` | ported |
| [588-596](#e55) | `p_crprReq` | `capri_mod.feed.equations.requirements.calves.CALR_weaning` | ported |
| [601-603](#e56) | `p_meanLiveWgt` | `capri_mod.feed.equations.manure_output.calves.CALR_80_150` | ported |
| [601-645](#e57) | `p_meanLiveWgt` | `capri_mod.feed.equations.requirements.calves.CALR_80_150` | ported |
| [605-610](#e58) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.calves.p_dataCopy_curRows_CALR_80_150` | ported |
| [612-617](#e59) | `p_crprReq` | `capri_mod.feed.equations.manure_output.calves.p_crprReq_CALR_80_150` | ported |
| [654-657](#e60) | `p_fatngDays` | `capri_mod.feed.equations.manure_output.calves.p_fatngDays_CALR_last` | ported |
| [654-668](#e61) | `p_fatngDays` | `capri_mod.feed.equations.requirements.calves.CALR_last` | ported |
| [659-662](#e62) | `p_dailyWgtIncrease` | `capri_mod.feed.equations.manure_output.calves.p_dailyWgtIncrease_CALR_last` | ported |
| [664-668](#e63) | `p_meanLiveWgt` | `capri_mod.feed.equations.manure_output.calves.p_meanLiveWgt_CALR_last` | ported |
| [670-675](#e64) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.calves.p_dataCopy_curRows_CALR_last` | ported |
| [677-682](#e65) | `p_crprReq` | `capri_mod.feed.equations.manure_output.calves.p_crprReq_CALR_last` | ported |
| [679-719](#e66) | `p_crprReq` | `capri_mod.feed.equations.requirements.calves.CALR_last_requirements` | ported |
| [732-745](#e67) | `p_dailyWgtIncrease` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_dailyWgtIncrease_BULF` | ported |
| [732-761](#e68) | `p_dailyWgtIncrease` | `capri_mod.feed.equations.requirements.bulls_heifers.BULF_growth` | ported |
| [749-758](#e69) | `p_fatngDays` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_fatngDays_BULF` | ported |
| [760-761](#e70) | `p_meanLiveWgt` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_meanLiveWgt_BULF` | ported |
| [763-767](#e71) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_dataCopy_curRows_BULF` | ported |
| [772-781](#e72) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_dataCopy_DRMN_BULF` | ported |
| [772-826](#e73) | `p_dataCopy` | `capri_mod.feed.equations.requirements.bulls_heifers.BULF_requirements` | ported |
| [783-792](#e74) | `p_crprReq` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_crprReq_BULF` | ported |
| [835-839](#e75) | `p_dailyWgtIncrease` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_dailyWgtIncrease_HEIF` | ported |
| [835-855](#e76) | `p_dailyWgtIncrease` | `capri_mod.feed.equations.requirements.bulls_heifers.HEIF_growth` | ported |
| [843-852](#e77) | `p_fatngDays` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_fatngDays_HEIF` | ported |
| [854-855](#e78) | `p_meanLiveWgt` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_meanLiveWgt_HEIF` | ported |
| [858-862](#e79) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_dataCopy_curRows_HEIF` | ported |
| [866-867](#e80) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_dataCopy_DRMN_HEIF` | ported |
| [866-904](#e81) | `p_dataCopy` | `capri_mod.feed.equations.requirements.bulls_heifers.HEIF_requirements` | ported |
| [869-870](#e82) | `p_crprReq` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_crprReq_HEIF` | ported |
| [915-918](#e83) | `p_meanLiveWgt` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_meanLiveWgt_HEIR` | ported |
| [915-927](#e84) | `p_meanLiveWgt` | `capri_mod.feed.equations.requirements.bulls_heifers.HEIR_growth` | ported |
| [920-924](#e85) | `p_fatngDays` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_fatngDays_HEIR` | ported |
| [926-927](#e86) | `p_dailyWgtIncrease` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_dailyWgtIncrease_HEIR` | ported |
| [929-933](#e87) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_dataCopy_curRows_HEIR` | ported |
| [935-939](#e88) | `p_crprReq` | `capri_mod.feed.equations.manure_output.bulls_heifers.p_crprReq_HEIR` | ported |
| [937-975](#e89) | `p_crprReq` | `capri_mod.feed.equations.requirements.bulls_heifers.HEIR_requirements` | ported |
| [986-996](#e90) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.pigs.p_dataCopy_curRows_SOWS` | ported |
| [998-1001](#e91) | `p_crprReq` | `capri_mod.feed.equations.manure_output.pigs.p_crprReq_SOWS` | ported |
| [1000-1021](#e92) | `p_crprReq` | `capri_mod.feed.equations.requirements.pigs.SOWS_requirements` | ported |
| [1038-1058](#e93) | `p_finalLiveWgt` | `capri_mod.feed.equations.manure_output.pigs.p_finalLiveWgt_PIGF` | ported |
| [1038-1127](#e94) | `p_finalLiveWgt` | `capri_mod.feed.equations.requirements.pigs.PIGF_requirements` | ported |
| [1061-1067](#e95) | `p_fatngDays` | `capri_mod.feed.equations.manure_output.pigs.p_fatngDays_PIGF` | ported |
| [1069-1074](#e96) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.pigs.p_dataCopy_curRows_PIGF` | ported |
| [1076-1092](#e97) | `p_crprReq` | `capri_mod.feed.equations.manure_output.pigs.p_crprReq_PIGF` | ported |
| [1137](#e98) | `p_meanLiveWgt` | `capri_mod.feed.equations.manure_output.poultry.p_meanLiveWgt_HENS` | ported |
| [1137-1175](#e99) | `p_meanLiveWgt` | `capri_mod.feed.equations.requirements.poultry.HENS_requirements` | ported |
| [1139-1143](#e100) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.poultry.p_dataCopy_curRows_HENS` | ported |
| [1145-1148](#e101) | `p_crprReq` | `capri_mod.feed.equations.manure_output.poultry.p_crprReq_HENS` | ported |
| [1186-1194](#e102) | `p_meanLiveWgt` | `capri_mod.feed.equations.manure_output.poultry.p_meanLiveWgt_POUF` | ported |
| [1186-1239](#e103) | `p_meanLiveWgt` | `capri_mod.feed.equations.requirements.poultry.POUF_requirements` | ported |
| [1196-1200](#e104) | `p_animProdDays` | `capri_mod.feed.equations.manure_output.poultry.p_animProdDays_POUF` | ported |
| [1202-1206](#e105) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.poultry.p_dataCopy_curRows_POUF` | ported |
| [1208-1217](#e106) | `p_crprReq` | `capri_mod.feed.equations.manure_output.poultry.p_crprReq_POUF` | ported |
| [1250-1255](#e107) | `p_sharGoatHerd` | `capri_mod.feed.equations.manure_output.sheep_goats.p_sharGoatHerd` | ported |
| [1250-1272](#e108) | `p_sharGoatHerd` | `capri_mod.feed.equations.requirements.sheep_goats.SHGM_growth` | ported |
| [1259-1264](#e109) | `p_meanLiveWgt` | `capri_mod.feed.equations.manure_output.sheep_goats.p_meanLiveWgt_SHGM` | ported |
| [1268-1272](#e110) | `p_milkPerDay` | `capri_mod.feed.equations.manure_output.sheep_goats.p_milkPerDay_SHGM` | ported |
| [1274-1278](#e111) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.sheep_goats.p_dataCopy_curRows_SHGM` | ported |
| [1283-1289](#e112) | `p_crprReq` | `capri_mod.feed.equations.manure_output.sheep_goats.p_crprReq_EWES` | ported |
| [1283-1304](#e113) | `p_crprReq` | `capri_mod.feed.equations.requirements.sheep_goats.SHGM_crude_protein` | ported |
| [1292-1299](#e114) | `p_crprReq` | `capri_mod.feed.equations.manure_output.sheep_goats.p_crprReq_GOAT` | ported |
| [1301-1304](#e115) | `p_crprReq` | `capri_mod.feed.equations.manure_output.sheep_goats.p_crprReq_SHGM` | ported |
| [1310-1396](#e116) | `p_animProdDays` | `capri_mod.feed.equations.requirements.sheep_goats.SHGM_requirements` | ported |
| [1407-1410](#e117) | `p_dailyWgtIncrease` | `capri_mod.feed.equations.manure_output.sheep_goats.p_dailyWgtIncrease_SHGF` | ported |
| [1407-1465](#e118) | `p_dailyWgtIncrease` | `capri_mod.feed.equations.requirements.sheep_goats.SHGF_requirements` | ported |
| [1414-1416](#e119) | `p_fatngDays` | `capri_mod.feed.equations.manure_output.sheep_goats.p_fatngDays_SHGF` | ported |
| [1420-1422](#e120) | `p_meanLiveWgt` | `capri_mod.feed.equations.manure_output.sheep_goats.p_meanLiveWgt_SHGF` | ported |
| [1425-1429](#e121) | `p_dataCopy` | `capri_mod.feed.equations.manure_output.sheep_goats.p_dataCopy_curRows_SHGF` | ported |
| [1433-1435](#e122) | `p_crprReq` | `capri_mod.feed.equations.manure_output.sheep_goats.p_crprReq_SHGF` | ported |
| [1472](#e123) | `DATA` | `capri_mod.feed.equations.requirements.sheep_goats.DATA_OANI_FOUT` | ported |
| [1482](#e124) | `p_animReq` | `capri_mod.feed.equations.requirements.requirement_rows.p_animReq_CRPR` | ported |
| [1486](#e125) | `p_animReq` | `capri_mod.feed.equations.requirements.requirement_rows.p_animReq_erase` | ported |
| [1491-1501](#e126) | `p_animReq` | `capri_mod.feed.equations.requirements.requirement_rows.p_animReq_signs` | ported |
| [1506-1507](#e127) | `p_animReq` | `capri_mod.feed.equations.requirements.requirement_rows.p_animReq_ENNE` | ported |
| [1520-1529](#e128) | `p_animReq` | `capri_mod.feed.equations.requirements.requirement_rows.p_animReq_per_day` | ported |
| [1534-1543](#e129) | `p_animReq` | `capri_mod.feed.equations.requirements.requirement_rows.p_animReq_DRMA` | ported |
| [1548-1552](#e130) | `p_animReqSubEne` | `capri_mod.feed.equations.requirements.requirement_rows.p_animReqSubEne` | ported |
| [1561-1604](#e131) | `p_minFeedShare` | `capri_mod.feed.equations.requirements.feed_shares.feed_shares_defaults` | ported |
| [1608-1621](#e132) | `p_maxFeedShare` | `capri_mod.feed.equations.requirements.feed_shares.p_maxFeedShare_FOTH` | ported |
| [1623-1633](#e133) | `p_totEnneFromFibreRichFeed` | `capri_mod.feed.equations.requirements.feed_shares.p_totEnneFromFibreRichFeed` | ported |
| [1636-1661](#e134) | `p_minFeedShare` | `capri_mod.feed.equations.requirements.feed_shares.p_minFeedShare_fibre` | ported |
| [1666-1714](#e135) | `p_maxFeedShare` | `capri_mod.feed.equations.requirements.feed_shares.feed_shares_special` | ported |
| [1718-1800](#e136) | `p_NutContFeed` | `capri_mod.feed.equations.requirements.feed_shares.p_NutContFeed_and_aggregate_shares` | ported |
| [1824-1825](#e137) | `p_MANN_A` | `capri_mod.feed.equations.manure_output.manure_rows.p_MANN_A` | ported |
| [1827-1828](#e138) | `DATA` | `capri_mod.feed.equations.manure_output.manure_rows.DATA_MANN` | ported |
| [1836-1837](#e139) | `DATA` | `capri_mod.feed.equations.manure_output.manure_rows.DATA_curRows` | departure |

<a id="e1"></a>
## DATA (l. 100-110)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/state.py`, `DATA_AGGR_YCOW`: The regional stocking rate: the ruminants' livestock units per ha of fodder area (grassland, other arable fodder and fodder maize less its share used as energy maize), DATA(RS, "AGGR", "YCOW").

```gams
  DATA(RS,"AGGR","YCOW",%yr%) $
    (SUM(GRSACT, DATA(RS,GRSACT,"LEVL",%yr%))
                +DATA(RS,"OFAR","LEVL",%yr%)+DATA(RS,"MAIF","LEVL",%yr%))
   =
      SUM(RUMI, DATA(RS,RUMI,"LEVL",%yr%)*p_LUUnits(RUMI))
    /(SUM(GRSACT, DATA(RS,GRSACT,"LEVL",%yr%))
                   +DATA(RS,"OFAR","LEVL",%yr%)+DATA(RS,"MAIF","LEVL",%yr%)
*                                                  correct for energy maize that should not count as fodder area
                                               *(1-(  DATA(RS,"INDM","MAIF",%yr%)
                                                    /(DATA(RS,"INDM","MAIF",%yr%)+DATA(RS,"FEDM","MAIF",%yr%)))
                                                   $ (DATA(RS,"INDM","MAIF",%yr%)+DATA(RS,"FEDM","MAIF",%yr%))));
```

Departures from CAPRI: none.

<a id="e2"></a>
## p_stockingRate (l. 112-114)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/state.py`, `p_stockingRate`: The stocking density index of each region: its member state's stocking rate, its own where it has one; a member state's own, 1.5 where it has none.

```gams
p_stockingRate(RS,%yr%) = SUM( R_RAGG(RS,MS),DATA(MS,"AGGR","YCOW",%yr%));
p_stockingRate(RS,%yr%) $ DATA(RS,"AGGR","YCOW",%yr%) = DATA(RS,"AGGR","YCOW",%yr%);
p_stockingRate(MS,%yr%) = DATA(MS,"AGGR","YCOW",%yr%) + 1.5 $ (NOT DATA(MS,"AGGR","YCOW",%yr%) );
```

Departures from CAPRI: none.

<a id="e3"></a>
## p_dataCopy_man (l. 125-136)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/state.py`, `p_dataCopy_man`: The copy of the data the functions work on ('man' mode: every row of the animal activities, and the sheep's and goats' herds).

```gams
  option kill=p_dataCopy;
$iftheni.data %req% ==on
$          ifi %FARM_M%==on   $include "util\kill_model1.gms"
            p_dataCopy(RS,AACT,"LEVL",%yr%) = DATA(RS,AACT,"LEVL",%yr%);
            p_dataCopy(RS,AACT,"DAYS",%yr%) = DATA(RS,AACT,"DAYS",%yr%);
            p_dataCopy(RS,AACT,"DAILY",%yr%)= DATA(RS,AACT,"DAILY",%yr%);
            p_dataCopy(RS,AACT,O,%yr%)      = DATA(RS,AACT,O,%yr%);
$else.data
            p_dataCopy(RS,AACT,ROWS,%yr%)= DATA(RS,AACT,ROWS,%yr%);
$endif.data
  p_dataCopy(RS,"SHEP","HERD",%yr%) = DATA(RS,"SHEP","HERD",%yr%);
  p_dataCopy(RS,"GOAT","HERD",%yr%) = DATA(RS,"GOAT","HERD",%yr%);
```

Departures from CAPRI: the copy holds every column of DATA (the functions read the animal activities' rows and the sheep's and goats' herds only, so the result is the same).

<a id="e4"></a>
## p_dataCopy_req (l. 125-136)

CAPRI-MOD: `capri_mod/feed/equations/requirements/state.py`, `p_dataCopy_req`: The copy of the data the functions work on ('req' mode: the animal activities' levels, days, daily gains and outputs, and the sheep's and goats' herds).

```gams
  option kill=p_dataCopy;
$iftheni.data %req% ==on
$          ifi %FARM_M%==on   $include "util\kill_model1.gms"
            p_dataCopy(RS,AACT,"LEVL",%yr%) = DATA(RS,AACT,"LEVL",%yr%);
            p_dataCopy(RS,AACT,"DAYS",%yr%) = DATA(RS,AACT,"DAYS",%yr%);
            p_dataCopy(RS,AACT,"DAILY",%yr%)= DATA(RS,AACT,"DAILY",%yr%);
            p_dataCopy(RS,AACT,O,%yr%)      = DATA(RS,AACT,O,%yr%);
$else.data
            p_dataCopy(RS,AACT,ROWS,%yr%)= DATA(RS,AACT,ROWS,%yr%);
$endif.data
  p_dataCopy(RS,"SHEP","HERD",%yr%) = DATA(RS,"SHEP","HERD",%yr%);
  p_dataCopy(RS,"GOAT","HERD",%yr%) = DATA(RS,"GOAT","HERD",%yr%);
```

Departures from CAPRI: the copy holds every column of DATA (the functions read only the rows CAPRI copies).

<a id="e5"></a>
## p_dataCopy (l. 144-148)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/dairy_cows.py`, `p_dataCopy_curRows_DCOW`: The dairy cows' P2O5 and K2O at the tail: an amount per kg of milk (cow milk sold and fed) plus 18 m3 of manure a year of a 600 kg cow.

```gams
$iftheni.req2 not %req% ==on
            p_dataCopy(RS,DCOW,curRows,%yr%) $ p_dataCopy(RS,DCOW,"LEVL",%yr%)
              = (p_dataCopy(RS,DCOW,"COMI",%yr%) + p_dataCopy(RS,DCOW,"COMF",%yr%))  * p_addExcrPerkgMilk(curRows)
               + p_NutContManureKgM3("CATTLE",curRows) * 365. * 600.;
$endif.req2
```

Departures from CAPRI: none.

<a id="e6"></a>
## p_milkFatCont (l. 150-152)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/dairy_cows.py`, `p_milkFatCont`: The milk fat content, 4% in every region.

```gams
* --- default if regional milk content is not known: 4 %
*
  p_milkFatCont(RS,"FATS") = 4.0;
```

Departures from CAPRI: none.

<a id="e7"></a>
## p_milkFatCont (l. 152)

CAPRI-MOD: `capri_mod/feed/equations/requirements/dairy_cows.py`, `p_milkFatCont`: The milk fat content, 4% in every region.

```gams
p_milkFatCont(RS,"FATS") = 4.0;
```

Departures from CAPRI: none.

<a id="e8"></a>
## p_meanLiveWgt (l. 156)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/dairy_cows.py`, `p_meanLiveWgt_DCOW`: The dairy cows' mean live weight, 600 kg.

```gams
p_meanLiveWgt(RS,DCOW,%yr_A%) $ %p_condition%(RS,DCOW,"LEVL",%yr_A%) = 600.0 ;
```

Departures from CAPRI: none.

<a id="e9"></a>
## p_meanLiveWgt (l. 156)

CAPRI-MOD: `capri_mod/feed/equations/requirements/dairy_cows.py`, `p_meanLiveWgt_DCOW`: The dairy cows' mean live weight, 600 kg.

```gams
p_meanLiveWgt(RS,DCOW,%yr_A%) $ %p_condition%(RS,DCOW,"LEVL",%yr_A%) = 600.0 ;
```

Departures from CAPRI: none.

<a id="e10"></a>
## p_animProdDays_DCOW (l. 160)

CAPRI-MOD: `capri_mod/feed/equations/requirements/dairy_cows.py`, `p_animProdDays_DCOW`: The dairy cows' production days, 365.

```gams
$ifi %req% ==on  p_animProdDays(RS,DCOW,A %addtimedim%) $ p_technFact(RS,DCOW,"LEVL",A)      = 365;
```

Departures from CAPRI: none.

<a id="e11"></a>
## p_milkPerDay (l. 164-169)

CAPRI-MOD: `capri_mod/feed/equations/requirements/dairy_cows.py`, `p_milkPerDay_DCOW`: The dairy cows' milk per lactation day: the technology's milk sold and fed over 305 days.

```gams
  p_milkPerDay(RS,DCOW,%yr_A% %addtimedim%) $ %p_condition%(RS,DCOW,"LEVL",%yr_A%)


$iftheni.perday %req% ==on
              =  p_dataCopy(RS,DCOW,"COMI",%yr%)*(p_technFact(RS,DCOW,"COMI",A)+1.) / 305.
               + p_dataCopy(RS,DCOW,"COMF",%yr%)*(p_technFact(RS,DCOW,"COMF",A)+1.) / 305.;
```

Departures from CAPRI: none.

<a id="e12"></a>
## p_milkPerDay (l. 164-173)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/dairy_cows.py`, `p_milkPerDay_DCOW`: The dairy cows' milk per lactation day ('man' mode: the data's milk sold and fed over 305 days).

```gams
  p_milkPerDay(RS,DCOW,%yr_A% %addtimedim%) $ %p_condition%(RS,DCOW,"LEVL",%yr_A%)


$iftheni.perday %req% ==on
              =  p_dataCopy(RS,DCOW,"COMI",%yr%)*(p_technFact(RS,DCOW,"COMI",A)+1.) / 305.
               + p_dataCopy(RS,DCOW,"COMF",%yr%)*(p_technFact(RS,DCOW,"COMF",A)+1.) / 305.;
$else.perday
             =  p_dataCopy(RS,DCOW,"COMI",%yr%) / 305.
              + p_dataCopy(RS,DCOW,"COMF",%yr%) / 305.;
$endif.perday
```

Departures from CAPRI: none.

<a id="e13"></a>
## p_crprReq (l. 175-185)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/dairy_cows.py`, `p_crprReq_DCOW`: The dairy cows' crude-protein requirement per head and year: lactation (305 days), maintenance (365 days) and the dry period (42 days).

```gams
* --- calculation of CRPR as documented in old working paper from CAPRI 1996-1999 project
*     NOTE: In order to share the code for calulation of N-excretions (MANN) and crude protein (CRPR) we first assign to p_crprReq
*           and then copy in PART II to p_animReq (if needed)
*
  p_crprReq(RS,DCOW,A,%yr%) $ p_technFact(RS,DCOW,"LEVL",A)
*     -- for lactation period
    =  ( 14. * p_milkFatCont(RS,"FATS") + 28.00 ) / 1000. * p_milkPerDay(RS,DCOW,%yr_A% %addtimedim%) * 305.
*     -- for maintenance
     + ( 117. + 0.6 * p_meanLiveWgt(RS,DCOW,%yr_A%)  ) /1000.  * 365.
*     -- for dry period
     + 1.300 * 42.;
```

Departures from CAPRI: none.

<a id="e14"></a>
## p_crprReq (l. 179-185)

CAPRI-MOD: `capri_mod/feed/equations/requirements/dairy_cows.py`, `p_crprReq_DCOW`: The dairy cows' crude-protein requirement per head and year: lactation, maintenance and the dry period.

```gams
  p_crprReq(RS,DCOW,A,%yr%) $ p_technFact(RS,DCOW,"LEVL",A)
*     -- for lactation period
    =  ( 14. * p_milkFatCont(RS,"FATS") + 28.00 ) / 1000. * p_milkPerDay(RS,DCOW,%yr_A% %addtimedim%) * 305.
*     -- for maintenance
     + ( 117. + 0.6 * p_meanLiveWgt(RS,DCOW,%yr_A%)  ) /1000.  * 365.
*     -- for dry period
     + 1.300 * 42.;
```

Departures from CAPRI: none.

<a id="e15"></a>
## p_fatCorMilk (l. 192-193)

CAPRI-MOD: `capri_mod/feed/equations/requirements/dairy_cows.py`, `p_fatCorMilk_DCOW`: The dairy cows' fat-corrected milk per day.

```gams
p_fatCorMilk(RS,DCOW,%yr_A% %addtimedim%) $ p_technFact(RS,DCOW,"LEVL",A)
  = p_milkPerDay(RS,DCOW,%yr_A% %addtimedim%) * ( 0.4 + 0.15 * p_milkFatCont(RS,"FATS") );
```

Departures from CAPRI: none.

<a id="e16"></a>
## p_animReq (l. 197-222)

CAPRI-MOD: `capri_mod/feed/equations/requirements/dairy_cows.py`, `p_animReq_DCOW_energy`: The dairy cows' minimum dry matter of the lactation and their net energy for lactation, maintenance, activity (MITERRA's housing days and share) and pregnancy (IPCC 2006), and the total.

```gams
            p_animReq(RS,DCOW,A,"DRMN" %addtimedim%) $ p_technFact(RS,DCOW,"LEVL",A)
              = (0.0185 * p_meanLiveWgt(RS,DCOW,%yr_A%) + 0.305 * p_fatCorMilk(RS,DCOW,%yr_A% %addtimedim%)) * 305.;
*
*               -- net energy for lactation (from IPCC: NEl)
*
            p_animReq(RS,DCOW,A,"NEL" %addtimedim%)  $ p_technFact(RS,DCOW,"LEVL",A)
              = ( 0.4  * p_milkFatCont(RS,"FATS")  + 1.47 ) * p_milkPerDay(RS,DCOW,%yr_A% %addtimedim%) * 305.;

*               -- net energy for maintenance (from IPCC: NEm=Cfi*(Weight)**0.75, IPCC 2006)

            p_animReq(RS,DCOW,A,"NEM" %addtimedim%)  $ p_technFact(RS,DCOW,"LEVL",A)
              =  ( p_meanLiveWgt(RS,DCOW,%yr_A%)**0.75 * 0.386) * 365.;

*               -- net energy for activity (from IPCC: NEa,
*                  Ca: Stall/Pasture, shares from N2O Manure Management Miterra, IPCC 2006)

            p_animReq(RS,DCOW,A,"NEA" %addtimedim%)  $ p_technFact(RS,DCOW,"LEVL",A)
              =  ( p_meanLiveWgt(RS,DCOW,%yr_A%)**0.75 * 0.386)* 0.17
               * (365-p_rcEmissions(RS,"DAICOW_L","HD"))*(1-p_rcEmissions(RS,"DAICOW_L","Et")/100);

*               -- net energy for pregnancy (from IPCC: NEp, IPCC 2006)

            p_animReq(RS,DCOW,A,"NEP" %addtimedim%)  $ p_technFact(RS,DCOW,"LEVL",A)
              =  ( p_meanLiveWgt(RS,DCOW,%yr_A%)**0.75 * 0.386)* 0.10 * 365.;

            p_animReq(RS,DCOW,A,"ENNE" %addtimedim%) $ p_technFact(RS,DCOW,"LEVL",A) = SUM(SUBENE, p_animReq(RS,DCOW,A,SUBENE %addtimedim%));
```

Departures from CAPRI: none.

<a id="e17"></a>
## p_animReq (l. 226-231)

CAPRI-MOD: `capri_mod/feed/equations/requirements/dairy_cows.py`, `p_animReq_DCOW_dry_matter`: The dairy cows' minimum dry matter with the dry period, the digestible fibre and the intake capacity.

```gams
p_animReq(RS,DCOW,A,"DRMN" %addtimedim%) $ p_technFact(RS,DCOW,"LEVL",A)
  = p_animReq(RS,DCOW,A,"DRMN" %addtimedim%) + ( 0.0185 * p_meanLiveWgt(RS,DCOW,%yr_A%) ) * 60. ;
p_animReq(RS,DCOW,A,"FIDI" %addtimedim%) $ p_technFact(RS,DCOW,"LEVL",A)
  = p_animReq(RS,DCOW,A,"DRMN" %addtimedim%) * (p_fatCorMilk(RS,DCOW,%yr_A% %addtimedim%)/100 - 0.29 + 43.92/ 100);
p_animReq(RS,DCOW,A,"FICO" %addtimedim%) $ p_technFact(RS,DCOW,"LEVL",A)
  = p_meanLiveWgt(RS,DCOW,%yr_A%)**0.75 * 0.14 * 365. * 0.7 ;
```

Departures from CAPRI: none.

<a id="e18"></a>
## p_dataCopy (l. 242-245)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/suckler_cows.py`, `p_dataCopy_curRows_SCOW`: The suckler cows' P2O5 and K2O at the tail: an amount per kg of milk fed plus the manure of a 550 kg cow.

```gams
$iftheni.req4 not %req% ==on
            p_dataCopy(RS,"SCOW",curRows,%yr%) $ p_dataCopy(RS,"SCOW","LEVL",%yr%) =     p_dataCopy(RS,"SCOW","COMF",%yr%) * p_addExcrPerkgMilk(curRows)
                                                                       + p_NutContManureKgM3("CATTLE",curRows) * 365. * 550.;
$endif.req4
```

Departures from CAPRI: none.

<a id="e19"></a>
## p_meanLiveWgt (l. 249)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/suckler_cows.py`, `p_meanLiveWgt_SCOW`: The suckler cows' mean live weight, 550 kg.

```gams
p_meanLiveWgt(RS,"SCOW",%yr_A%)  $ %p_condition%(RS,"SCOW","LEVL",%yr_A%) = 550.0 ;
```

Departures from CAPRI: none.

<a id="e20"></a>
## p_meanLiveWgt (l. 249-250)

CAPRI-MOD: `capri_mod/feed/equations/requirements/suckler_cows.py`, `p_meanLiveWgt_SCOW`: The suckler cows' mean live weight, 550 kg, and production days, 365.

```gams
  p_meanLiveWgt(RS,"SCOW",%yr_A%)  $ %p_condition%(RS,"SCOW","LEVL",%yr_A%) = 550.0 ;
$ifi %req% ==on  p_animProdDays(RS,"SCOW",A %addtimedim%)      $ p_technFact(RS,"SCOW","LEVL",A) = 365. ;
```

Departures from CAPRI: none.

<a id="e21"></a>
## p_milkPerDay (l. 254-256)

CAPRI-MOD: `capri_mod/feed/equations/requirements/suckler_cows.py`, `p_milkPerDay_SCOW`: The suckler cows' milk per lactation day: the technology's milk fed over 125 days.

```gams
  p_milkPerDay(RS,"SCOW",%yr_A% %addtimedim%) $ %p_condition%(RS,"SCOW","LEVL",%yr_A%)
$iftheni.perday1 %req% ==on
              = p_dataCopy(RS,"SCOW","COMF",%yr%)*(p_technFact(RS,"SCOW","COMF",A)+1.) / 125. ;
```

Departures from CAPRI: none.

<a id="e22"></a>
## p_milkPerDay (l. 254-259)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/suckler_cows.py`, `p_milkPerDay_SCOW`: The suckler cows' milk per lactation day ('man' mode: the data's milk fed over 125 days).

```gams
  p_milkPerDay(RS,"SCOW",%yr_A% %addtimedim%) $ %p_condition%(RS,"SCOW","LEVL",%yr_A%)
$iftheni.perday1 %req% ==on
              = p_dataCopy(RS,"SCOW","COMF",%yr%)*(p_technFact(RS,"SCOW","COMF",A)+1.) / 125. ;
$else.perday1
              = p_dataCopy(RS,"SCOW","COMF",%yr%) / 125;
$endif.perday1
```

Departures from CAPRI: none.

<a id="e23"></a>
## p_crprReq (l. 261-271)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/suckler_cows.py`, `p_crprReq_SCOW`: The suckler cows' crude-protein requirement per head and year: lactation (125 days), maintenance (365 days) and the last mating period (42 days).

```gams
* --- calculation of CRPR as documented in old working paper from CAPRI 1996-1999 project
*     NOTE: In order to share the code for calculation of N-excretions (MANN) and crude protein (CRPR) we first assign to p_crprReq
*           and then copy in PART II to p_animReq (if needed)
*
  p_crprReq(RS,"SCOW",A,%yr%) $ p_technFact(RS,"SCOW","LEVL",A)
*      --- for lactation period
    =( 14. * p_milkFatCont(RS,"FATS") + 28.00 ) / 1000. * p_milkPerDay(RS,"SCOW",%yr_A% %addtimedim%) * 125.
*      --- for maintenance (copied from HEIR)
     + (0.00127 * p_meanLiveWgt(RS,"SCOW",%yr_A%) + 0.1273 ) * 365.
*      --- for last mating period
     + 1.300 * 42.;
```

Departures from CAPRI: none.

<a id="e24"></a>
## p_crprReq (l. 265-271)

CAPRI-MOD: `capri_mod/feed/equations/requirements/suckler_cows.py`, `p_crprReq_SCOW`: The suckler cows' crude-protein requirement per head and year.

```gams
  p_crprReq(RS,"SCOW",A,%yr%) $ p_technFact(RS,"SCOW","LEVL",A)
*      --- for lactation period
    =( 14. * p_milkFatCont(RS,"FATS") + 28.00 ) / 1000. * p_milkPerDay(RS,"SCOW",%yr_A% %addtimedim%) * 125.
*      --- for maintenance (copied from HEIR)
     + (0.00127 * p_meanLiveWgt(RS,"SCOW",%yr_A%) + 0.1273 ) * 365.
*      --- for last mating period
     + 1.300 * 42.;
```

Departures from CAPRI: none.

<a id="e25"></a>
## p_fatCorMilk (l. 277-318)

CAPRI-MOD: `capri_mod/feed/equations/requirements/suckler_cows.py`, `p_animReq_SCOW`: The suckler cows' fat-corrected milk, minimum dry matter, net energy for lactation, maintenance, activity and pregnancy (per calf born), the total, and their dry matter, digestible fibre and intake capacity.

```gams
            p_fatCorMilk(RS,"SCOW",A %addtimedim%) $ p_technFact(RS,"SCOW","LEVL",A)
              = p_milkPerDay(RS,"SCOW",%yr_A% %addtimedim%) * ( 0.4 + 0.15 * p_milkFatCont(RS,"FATS") ) ;
*
*               -- min. dry matter for lactation per. (CAPRI working paper 97-12)
*
            p_animReq(RS,"SCOW",A,"DRMN" %addtimedim%) $ p_technFact(RS,"SCOW","LEVL",A)
              = (0.0185 * p_meanLiveWgt(RS,"SCOW",%yr_A%) + 0.305 * p_fatCorMilk(RS,"SCOW",%yr_A% %addtimedim%)) * 125.;
*
*               -- Net Energy calculation from IPCC
*
            p_animReq(RS,"SCOW",A,"NEL" %addtimedim%) $ p_technFact(RS,"SCOW","LEVL",A)
              =  ( 0.4  * p_milkFatCont(RS,"FATS")  + 1.47 ) * p_milkPerDay(RS,"SCOW",%yr_A% %addtimedim%) * 125.;
*
*               -- net energy for maintenance (from IPCC: NEm=Cfi*(Weight)**0.75, IPCC 2006)
*
            p_animReq(RS,"SCOW",A,"NEM" %addtimedim%) $ p_technFact(RS,"SCOW","LEVL",A)
              =  ( p_meanLiveWgt(RS,"SCOW",%yr_A%)**0.75 * 0.386) * 365.;
*
*               -- net energy for activity (from IPCC: NEa, Ca: Stall/Pasture,
*                  shares from N2O Manure Management Miterra, IPCC 2006)
*
            p_animReq(RS,"SCOW",A,"NEA" %addtimedim%)  $ p_technFact(RS,"SCOW","LEVL",A)
              =  ( p_meanLiveWgt(RS,"SCOW",%yr_A%)**0.75 * 0.386)* 0.17
               * (365-p_rcEmissions(RS,"OCOW_L","HD"));
*
*               -- net energy for pregnancy (from IPCC: NEp, IPCC 2006)
*
            p_animReq(RS,"SCOW",A,"NEP" %addtimedim%) $ p_technFact(RS,"SCOW","LEVL",A)
              =  ( p_meanLiveWgt(RS,"SCOW",%yr_A%)**0.75 * 0.386)* 0.10 * 365.
               * (  p_dataCopy(RS,"SCOW","YCAM",%yr%)*(p_technFact(RS,"SCOW","YCAM",A)+1)
                  + p_dataCopy(RS,"SCOW","YCAF",%yr%)*(p_technFact(RS,"SCOW","YCAF",A)+1))/1000;

            p_animReq(RS,"SCOW",A,"ENNE" %addtimedim%) $ p_technFact(RS,"SCOW","LEVL",A)  = SUM(SUBENE, p_animReq(RS,"SCOW",A,SUBENE %addtimedim%));
*
*               -- dry matter stuff is from CAPRI working paper 97-12

            p_animReq(RS,"SCOW",A,"DRMN" %addtimedim%) $ p_technFact(RS,"SCOW","LEVL",A)
              = p_animReq(RS,"SCOW",A,"DRMN" %addtimedim%) + ( 0.0185 * p_meanLiveWgt(RS,"SCOW",%yr_A%) ) * 240. ;
            p_animReq(RS,"SCOW",A,"FIDI" %addtimedim%) $ p_technFact(RS,"SCOW","LEVL",A)
              = p_animReq(RS,"SCOW",A,"DRMN" %addtimedim%) * (p_fatCorMilk(RS,"SCOW",%yr_A% %addtimedim%)/100 - 0.29 + 43.92/100);
            p_animReq(RS,"SCOW",A,"FICO" %addtimedim%) $ p_technFact(RS,"SCOW","LEVL",A)
              = p_meanLiveWgt(RS,"SCOW",%yr_A%)**0.75 * 0.14 * 365. * 0.7;
```

Departures from CAPRI: none.

<a id="e26"></a>
## p_femWgt (l. 325-332)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/suckler_cows.py`, `p_femWgt`: The mean live weight of an adult female, the dairy and suckler cows' weighted by their herds (550 kg where the region has none).

```gams
*     -- weighted average of dary cows and suckler cows
  p_femWgt(RS,%yr_A%) = 550;
  p_femWgt(RS,%yr_A%) $ (     sum(DCOW,p_dataCopy(RS,DCOW,"LEVL",%yr%)  *p_meanLiveWgt(RS,DCOW,%yr_A%))
                          or          (p_dataCopy(RS,"SCOW","LEVL",%yr%)*p_meanLiveWgt(RS,"SCOW",%yr_A%)))
    =
          (sum(DCOW,  p_dataCopy(RS,DCOW,"LEVL",%yr%)  *p_meanLiveWgt(RS,DCOW,%yr_A%))
                    + p_dataCopy(RS,"SCOW","LEVL",%yr%)*p_meanLiveWgt(RS,"SCOW",%yr_A%))
     /    (sum(DCOW,  p_dataCopy(RS,DCOW,"LEVL",%yr%)) + p_dataCopy(RS,"SCOW","LEVL",%yr%));
```

Departures from CAPRI: none.

<a id="e27"></a>
## p_femWgt (l. 326-332)

CAPRI-MOD: `capri_mod/feed/equations/requirements/suckler_cows.py`, `p_femWgt`: The mean live weight of an adult female per technology, the dairy and suckler cows' weighted by their herds (550 kg where the region has none).

```gams
p_femWgt(RS,%yr_A%) = 550;
p_femWgt(RS,%yr_A%) $ (     sum(DCOW,p_dataCopy(RS,DCOW,"LEVL",%yr%)  *p_meanLiveWgt(RS,DCOW,%yr_A%))
                        or          (p_dataCopy(RS,"SCOW","LEVL",%yr%)*p_meanLiveWgt(RS,"SCOW",%yr_A%)))
  =
        (sum(DCOW,  p_dataCopy(RS,DCOW,"LEVL",%yr%)  *p_meanLiveWgt(RS,DCOW,%yr_A%))
                  + p_dataCopy(RS,"SCOW","LEVL",%yr%)*p_meanLiveWgt(RS,"SCOW",%yr_A%))
   /    (sum(DCOW,  p_dataCopy(RS,DCOW,"LEVL",%yr%)) + p_dataCopy(RS,"SCOW","LEVL",%yr%));
```

Departures from CAPRI: none.

<a id="e28"></a>
## p_dailyWgtIncrease (l. 343-347)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_dailyWgtIncrease_CALF`: The fattened calves' daily weight gain (kg): their member state's, scaled by the region's stocking rate over the member state's, within CAPRI's limits.

```gams
p_dailyWgtIncrease(RS,CALF,%yr_A%) $ %p_condition%(RS,CALF,"LEVL",%yr_A%)
  = MIN(p_reqfcnlim(CALF,"DAILY","up"),
        MAX(p_reqfcnlim(CALF,"DAILY","lo"),
        SUM(R_RAGG(RS,MS),p_dataCopy(MS,CALF,"DAILY",%yr%)/p_stockingRate(MS,%yr%))*p_stockingRate(RS,%yr%)))
   / 1000;
```

Departures from CAPRI: none.

<a id="e29"></a>
## p_dailyWgtIncrease (l. 343-347)

CAPRI-MOD: `capri_mod/feed/equations/requirements/calves.py`, `p_dailyWgtIncrease_CALF`: The fattened calves' daily gain (kg): the member state's scaled by the stocking rates, within CAPRI's limits.

```gams
p_dailyWgtIncrease(RS,CALF,%yr_A%) $ %p_condition%(RS,CALF,"LEVL",%yr_A%)
  = MIN(p_reqfcnlim(CALF,"DAILY","up"),
        MAX(p_reqfcnlim(CALF,"DAILY","lo"),
        SUM(R_RAGG(RS,MS),p_dataCopy(MS,CALF,"DAILY",%yr%)/p_stockingRate(MS,%yr%))*p_stockingRate(RS,%yr%)))
   / 1000;
```

Departures from CAPRI: none.

<a id="e30"></a>
## p_animProdDays (l. 353-361)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_animProdDays_CALF`: The fattened calves' process length: the gain from the 50 kg start to the final live weight (the carcass over its share) at the daily gain, within CAPRI's limits.

```gams
  p_animProdDays(RS,CALF,%yr_A% %addtimedim%)  $ %p_condition%(RS,CALF,"LEVL",%yr_A%)
    = MIN(p_reqfcnlim(CALF,"DAYS","up"),
          MAX(p_reqfcnlim(CALF,"DAYS","lo"),
          ( p_dataCopy(RS,CALF,"BEEF",%yr%) / p_carcassShare(CALF)
$iftheni.req6 %req% ==on
                    *(p_technFact(RS,CALF,"BEEF",A)+1.)
$endif.req6
          - p_startWgt(CALF))
          / p_dailyWgtIncrease(RS,CALF,%yr_A%) ) );
```

Departures from CAPRI: none.

<a id="e31"></a>
## p_animProdDays (l. 353-361)

CAPRI-MOD: `capri_mod/feed/equations/requirements/calves.py`, `p_animProdDays_CALF`: The fattened calves' process length, the gain from 50 kg to the final weight at the daily gain, within CAPRI's limits.

```gams
  p_animProdDays(RS,CALF,%yr_A% %addtimedim%)  $ %p_condition%(RS,CALF,"LEVL",%yr_A%)
    = MIN(p_reqfcnlim(CALF,"DAYS","up"),
          MAX(p_reqfcnlim(CALF,"DAYS","lo"),
          ( p_dataCopy(RS,CALF,"BEEF",%yr%) / p_carcassShare(CALF)
$iftheni.req6 %req% ==on
                    *(p_technFact(RS,CALF,"BEEF",A)+1.)
$endif.req6
          - p_startWgt(CALF))
          / p_dailyWgtIncrease(RS,CALF,%yr_A%) ) );
```

Departures from CAPRI: none.

<a id="e32"></a>
## p_meanLiveWgt (l. 367-374)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_meanLiveWgt_CALF_light`: (a) Light calves (final live weight up to 150 kg): the mean live weight, the start weight plus half the gain.

```gams
  p_meanLiveWgt(RS,CALF,%yr_A%) $ ((  p_dataCopy(RS,CALF,"BEEF",%yr%)
$iftheni.req7 %req% ==on
                                     *(p_technFact(RS,CALF,"BEEF",A)+1.)
$endif.req7
                                     / p_carcassShare(CALF))  LE 150. )
*                          increase up to mid point of fattening period:
    = (p_startWgt(CALF) + (p_animProdDays(RS,CALF,%yr_A% %addtimedim%) * p_dailyWgtIncrease(RS,CALF,%yr_A%)) / 2.)
    $ %p_condition%(RS,CALF,"LEVL",%yr_A%);
```

Departures from CAPRI: none.

<a id="e33"></a>
## p_meanLiveWgt (l. 367-384)

CAPRI-MOD: `capri_mod/feed/equations/requirements/calves.py`, `CALF_light`: (a) Light calves (final live weight up to 150 kg): the mean live weight and the fattening days (one phase).

```gams
  p_meanLiveWgt(RS,CALF,%yr_A%) $ ((  p_dataCopy(RS,CALF,"BEEF",%yr%)
$iftheni.req7 %req% ==on
                                     *(p_technFact(RS,CALF,"BEEF",A)+1.)
$endif.req7
                                     / p_carcassShare(CALF))  LE 150. )
*                          increase up to mid point of fattening period:
    = (p_startWgt(CALF) + (p_animProdDays(RS,CALF,%yr_A% %addtimedim%) * p_dailyWgtIncrease(RS,CALF,%yr_A%)) / 2.)
    $ %p_condition%(RS,CALF,"LEVL",%yr_A%);
*
*         Fattening days for calculation of requirements equals total process length (only one phase considered)
  p_fatngDays(RS,CALF,%yr_A%) = 0;
  p_fatngDays(RS,CALF,%yr_A%) $ ( (  ( p_dataCopy(RS,CALF,"BEEF",%yr%)
$iftheni.req8 %req% ==on
                                     *(p_technFact(RS,CALF,"BEEF",A)+1.)
$endif.req8
                                     / p_carcassShare(CALF))  LE 150. )
                                $ %p_condition%(RS,CALF,"LEVL",%yr_A%))
    = p_animProdDays(RS,CALF,%yr_A% %addtimedim%);
```

Departures from CAPRI: none.

<a id="e34"></a>
## p_fatngDays (l. 377-384)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_fatngDays_CALF_light`: (a) Light calves: the fattening days, the whole process (one phase).

```gams
  p_fatngDays(RS,CALF,%yr_A%) = 0;
  p_fatngDays(RS,CALF,%yr_A%) $ ( (  ( p_dataCopy(RS,CALF,"BEEF",%yr%)
$iftheni.req8 %req% ==on
                                     *(p_technFact(RS,CALF,"BEEF",A)+1.)
$endif.req8
                                     / p_carcassShare(CALF))  LE 150. )
                                $ %p_condition%(RS,CALF,"LEVL",%yr_A%))
    = p_animProdDays(RS,CALF,%yr_A% %addtimedim%);
```

Departures from CAPRI: none.

<a id="e35"></a>
## p_dataCopy (l. 386-390)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_dataCopy_curRows_CALF_light`: (a) Light calves: P2O5 and K2O at the tail, the cattle manure per kg of live weight and day.

```gams
* --- Excretions of potassium and phosphorus...
$iftheni.req9 not %req% ==on
  p_dataCopy(RS,CALF,curRows,%yr%) $ p_dataCopy(RS,CALF,"LEVL",%yr%)
    = p_NutContManureKgM3("CATTLE",curRows) * p_fatngDays(RS,CALF,%yr_A%)  * p_meanLiveWgt(RS,CALF,%yr_A%) ;
$endif.req9
```

Departures from CAPRI: none.

<a id="e36"></a>
## p_crprReq (l. 392-396)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_crprReq_CALF_light`: (a) Light calves: the crude-protein requirement of the fattening.

```gams
* --- ... and nitrogen (copied below to CRPR if needed)
*
  p_crprReq(RS,CALF,A,%yr%) $ (p_fatngDays(RS,CALF,%yr_A%) and p_technFact(RS,CALF,"LEVL",A))
    = ( - 0.00039 * p_meanLiveWgt(RS,CALF,%yr_A%)
        + 0.000628 * p_dailyWgtIncrease(RS,CALF,%yr_A%) * 1000. -0.0193 ) * p_fatngDays(RS,CALF,%yr_A%) ;
```

Departures from CAPRI: none.

<a id="e37"></a>
## p_crprReq (l. 394-396)

CAPRI-MOD: `capri_mod/feed/equations/requirements/calves.py`, `p_crprReq_CALF_light`: (a) Light calves: the crude-protein requirement.

```gams
p_crprReq(RS,CALF,A,%yr%) $ (p_fatngDays(RS,CALF,%yr_A%) and p_technFact(RS,CALF,"LEVL",A))
  = ( - 0.00039 * p_meanLiveWgt(RS,CALF,%yr_A%)
      + 0.000628 * p_dailyWgtIncrease(RS,CALF,%yr_A%) * 1000. -0.0193 ) * p_fatngDays(RS,CALF,%yr_A%) ;
```

Departures from CAPRI: none.

<a id="e38"></a>
## p_animReq (l. 403-424)

CAPRI-MOD: `capri_mod/feed/equations/requirements/calves.py`, `p_animReq_CALF_light`: (a) Light calves: the net energy for growth, maintenance and activity, the total, and the minimum dry matter.

```gams
  p_animReq(RS,CALF,A,"NEG" %addtimedim%)  $ p_fatngDays(RS,CALF,%yr_A%)
    = 22.02 * (p_meanLiveWgt(RS,CALF,%yr_A%) / (p_coeffEnergyForGrowth(CALF) * p_femWgt(RS,A)))**0.75
            * (p_dailyWgtIncrease(RS,CALF,%yr_A%)**(1.097)) * p_fatngDays(RS,CALF,%yr_A%);

*     -- net energy for maintenance (from IPCC: NEm=Cfi*(Weight)**0.75, IPCC 2006)

  p_animReq(RS,CALF,A,"NEM" %addtimedim%)  $ p_fatngDays(RS,CALF,%yr_A%)
    = ( p_meanLiveWgt(RS,CALF,%yr_A%)**0.75 * 0.322) * p_fatngDays(RS,CALF,%yr_A%);
*
*     -- net energy for activity (from IPCC: NEa, Ca: Stall/Pasture,
*        shares from N2O Manure Management Miterra, IPCC 2006)
*
  p_animReq(RS,CALF,A,"NEA" %addtimedim%)  $ p_fatngDays(RS,CALF,%yr_A%)
    =  ( p_meanLiveWgt(RS,CALF,%yr_A%)**0.75 * 0.322)* 0.17
     * (365-p_rcEmissions(RS,"OCOW_L","HD"))/365. * p_fatngDays(RS,CALF,%yr_A%);
*
  p_animReq(RS,CALF,A,"ENNE" %addtimedim%) $ p_fatngDays(RS,CALF,%yr_A%) = SUM(SUBENE, p_animReq(RS,CALF,A,SUBENE %addtimedim%));
*
*     -- dry matter stuff is from CAPRI working paper 97-12

  p_animReq(RS,CALF,A,"DRMN" %addtimedim%) $ p_fatngDays(RS,CALF,%yr_A%)
    = ( 0.0271 * p_meanLiveWgt(RS,CALF,%yr_A%) - 0.433 ) * p_fatngDays(RS,CALF,%yr_A%) * 0.9 ;
```

Departures from CAPRI: none.

<a id="e39"></a>
## p_meanLiveWgt (l. 432-438)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_meanLiveWgt_CALF_heavy_b1`: (b1) Heavy calves (final live weight above 150 kg), first phase from 50 to 150 kg: mean live weight 100 kg.

```gams
  p_meanLiveWgt(RS,CALF,%yr_A%)  $ ((  p_dataCopy(RS,CALF,"BEEF",%yr%)
$iftheni.req11 %req% ==on
                                     *(p_technFact(RS,CALF,"BEEF",A)+1.)
$endif.req11
                                     / p_carcassShare(CALF))  GT 150. )
*     Note: 100 = (50+150)/2 = mean weight
    = 100.  $ %p_condition%(RS,CALF,"LEVL",%yr_A%);
```

Departures from CAPRI: none.

<a id="e40"></a>
## p_meanLiveWgt (l. 432-448)

CAPRI-MOD: `capri_mod/feed/equations/requirements/calves.py`, `CALF_heavy_b1`: (b1) Heavy calves (final live weight above 150 kg), the first phase from 50 to 150 kg: mean live weight 100 kg and the days of the 100 kg gain.

```gams
  p_meanLiveWgt(RS,CALF,%yr_A%)  $ ((  p_dataCopy(RS,CALF,"BEEF",%yr%)
$iftheni.req11 %req% ==on
                                     *(p_technFact(RS,CALF,"BEEF",A)+1.)
$endif.req11
                                     / p_carcassShare(CALF))  GT 150. )
*     Note: 100 = (50+150)/2 = mean weight
    = 100.  $ %p_condition%(RS,CALF,"LEVL",%yr_A%);
*
  p_fatngDays(RS,CALF,%yr_A%) = 0;
  p_fatngDays(RS,CALF,%yr_A%) $ ( (  ( p_dataCopy(RS,CALF,"BEEF",%yr%)
$iftheni.req12 %req% ==on
                                     *(p_technFact(RS,CALF,"BEEF",A)+1.)
$endif.req12
                                     / p_carcassShare(CALF))  GT 150. )
                                $ %p_condition%(RS,CALF,"LEVL",%yr_A%))
*     Note: 100 = 150-50 = increase in phase (b1):
    = 100. / p_dailyWgtIncrease(RS,CALF,%yr_A%);
```

Departures from CAPRI: none.

<a id="e41"></a>
## p_fatngDays (l. 440-448)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_fatngDays_CALF_heavy_b1`: (b1) Heavy calves, first phase: the days of the 100 kg gain.

```gams
  p_fatngDays(RS,CALF,%yr_A%) = 0;
  p_fatngDays(RS,CALF,%yr_A%) $ ( (  ( p_dataCopy(RS,CALF,"BEEF",%yr%)
$iftheni.req12 %req% ==on
                                     *(p_technFact(RS,CALF,"BEEF",A)+1.)
$endif.req12
                                     / p_carcassShare(CALF))  GT 150. )
                                $ %p_condition%(RS,CALF,"LEVL",%yr_A%))
*     Note: 100 = 150-50 = increase in phase (b1):
    = 100. / p_dailyWgtIncrease(RS,CALF,%yr_A%);
```

Departures from CAPRI: none.

<a id="e42"></a>
## p_dataCopy (l. 450-454)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_dataCopy_curRows_CALF_heavy_b1`: (b1) Heavy calves, first phase: P2O5 and K2O at the tail.

```gams
* --- Excretions of potassium and phosphorus...
$iftheni.req13 not %req% ==on
  p_dataCopy(RS,CALF,curRows,%yr%) $ ( p_dataCopy(RS,CALF,"LEVL",%yr%)  $ p_fatngDays(RS,CALF,%yr_A%)  )
    = p_NutContManureKgM3("CATTLE",curRows) * p_fatngDays(RS,CALF,%yr_A%)  * p_meanLiveWgt(RS,CALF,%yr_A%) ;
$endif.req13
```

Departures from CAPRI: none.

<a id="e43"></a>
## p_crprReq (l. 456-460)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_crprReq_CALF_heavy_b1`: (b1) Heavy calves, first phase: the crude-protein requirement.

```gams
* --- ... and nitrogen (copied below to CRPR if needed)
*
  p_crprReq(RS,CALF,A,%yr%) $ (p_fatngDays(RS,CALF,%yr_A%) and p_technFact(RS,CALF,"LEVL",A))
    = ( - 0.00039 * p_meanLiveWgt(RS,CALF,%yr_A%)
        + 0.000628 * p_dailyWgtIncrease(RS,CALF,%yr_A%) * 1000. -0.0193 ) * p_fatngDays(RS,CALF,%yr_A%) ;
```

Departures from CAPRI: none.

<a id="e44"></a>
## p_crprReq (l. 458-460)

CAPRI-MOD: `capri_mod/feed/equations/requirements/calves.py`, `p_crprReq_CALF_heavy_b1`: (b1) Heavy calves, first phase: the crude-protein requirement.

```gams
p_crprReq(RS,CALF,A,%yr%) $ (p_fatngDays(RS,CALF,%yr_A%) and p_technFact(RS,CALF,"LEVL",A))
  = ( - 0.00039 * p_meanLiveWgt(RS,CALF,%yr_A%)
      + 0.000628 * p_dailyWgtIncrease(RS,CALF,%yr_A%) * 1000. -0.0193 ) * p_fatngDays(RS,CALF,%yr_A%) ;
```

Departures from CAPRI: none.

<a id="e45"></a>
## p_animReq (l. 467-488)

CAPRI-MOD: `capri_mod/feed/equations/requirements/calves.py`, `p_animReq_CALF_heavy_b1`: (b1) Heavy calves, first phase: the net energy for growth, maintenance and activity, the total, and the minimum dry matter.

```gams
  p_animReq(RS,CALF,A,"NEG" %addtimedim%) $ p_fatngDays(RS,CALF,%yr_A%)
    =  22.02 * (p_meanLiveWgt(RS,CALF,%yr_A%) / (p_coeffEnergyForGrowth(CALF) * p_femWgt(RS,%yr_A%)))**0.75
             * (p_dailyWgtIncrease(RS,CALF,%yr_A%)**(1.097)) * p_fatngDays(RS,CALF,%yr_A%);

*     -- net energy for maintenance (from IPCC: NEm=Cfi*(Weight)**0.75, IPCC 2006)
*
  p_animReq(RS,CALF,A,"NEM" %addtimedim%) $ p_fatngDays(RS,CALF,%yr_A%)
    = ( p_meanLiveWgt(RS,CALF,%yr_A%)**0.75 * 0.322) * p_fatngDays(RS,CALF,%yr_A%);
*
*     -- net energy for activity (from IPCC: NEa, Ca: Stall/Pasture,
*        shares from N2O Manure Management Miterra, IPCC 2006)
*
  p_animReq(RS,CALF,A,"NEA" %addtimedim%) $ p_fatngDays(RS,CALF,%yr_A%)
    =  ( p_meanLiveWgt(RS,CALF,%yr_A%)**0.75 * 0.322)* 0.17
     * (365-p_rcEmissions(RS,"OCOW_L","HD"))/365. * p_fatngDays(RS,CALF,%yr_A%);
*
  p_animReq(RS,CALF,A,"ENNE" %addtimedim%) $ p_fatngDays(RS,CALF,%yr_A%) = SUM(SUBENE, p_animReq(RS,CALF,A,SUBENE %addtimedim%));

*     -- dry matter stuff is from CAPRI working paper 97-12

  p_animReq(RS,CALF,A,"DRMN" %addtimedim%) $ p_fatngDays(RS,CALF,%yr_A%)
    = ( 0.0271 * p_meanLiveWgt(RS,CALF,%yr_A%) - 0.433 ) * p_fatngDays(RS,CALF,%yr_A%) * 0.9 ;
```

Departures from CAPRI: none.

<a id="e46"></a>
## p_meanLiveWgt (l. 493-503)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_meanLiveWgt_CALF_heavy_b2`: (b2) Heavy calves, second phase from 150 kg to the final weight: 150 kg plus half the phase's gain.

```gams
  p_meanLiveWgt(RS,CALF,%yr_A%) $ ((  p_dataCopy(RS,CALF,"BEEF",%yr%)
$iftheni %req% ==on
                                    *(p_technFact(RS,CALF,"BEEF",A)+1.)
$endif
                                    / p_carcassShare(CALF))  GT 150. )
*       wgt at end of phase b1:
    =(   150.
*         increase in b1+b2:
     +(p_animProdDays(RS,CALF,%yr_A% %addtimedim%) * p_dailyWgtIncrease(RS,CALF,%yr_A%)
*         increase in b1:
       - 100 ) / 2.)  $ %p_condition%(RS,CALF,"LEVL",%yr_A%);
```

Departures from CAPRI: none.

<a id="e47"></a>
## p_meanLiveWgt (l. 493-518)

CAPRI-MOD: `capri_mod/feed/equations/requirements/calves.py`, `CALF_heavy_b2`: (b2) Heavy calves, the second phase from 150 kg to the final weight: the mean live weight and the phase's days.

```gams
  p_meanLiveWgt(RS,CALF,%yr_A%) $ ((  p_dataCopy(RS,CALF,"BEEF",%yr%)
$iftheni %req% ==on
                                    *(p_technFact(RS,CALF,"BEEF",A)+1.)
$endif
                                    / p_carcassShare(CALF))  GT 150. )
*       wgt at end of phase b1:
    =(   150.
*         increase in b1+b2:
     +(p_animProdDays(RS,CALF,%yr_A% %addtimedim%) * p_dailyWgtIncrease(RS,CALF,%yr_A%)
*         increase in b1:
       - 100 ) / 2.)  $ %p_condition%(RS,CALF,"LEVL",%yr_A%);
*
* --- length of second phase
*
  p_fatngDays(RS,CALF,%yr_A%) = 0;
  p_fatngDays(RS,CALF,%yr_A%) $ ( (  ( p_dataCopy(RS,CALF,"BEEF",%yr%)
$iftheni %req% ==on
                                     *(p_technFact(RS,CALF,"BEEF",A)+1.)
$endif
                                     / p_carcassShare(CALF))  GT 150. )
                                $ %p_condition%(RS,CALF,"LEVL",%yr_A%))
*     increase in b1+b2:
    =(p_animProdDays(RS,CALF,%yr_A% %addtimedim%) * p_dailyWgtIncrease(RS,CALF,%yr_A%)
*     increase in b1:
      - 100)
    / p_dailyWgtIncrease(RS,CALF,%yr_A%);
```

Departures from CAPRI: none.

<a id="e48"></a>
## p_fatngDays (l. 507-518)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_fatngDays_CALF_heavy_b2`: (b2) Heavy calves, second phase: its length.

```gams
  p_fatngDays(RS,CALF,%yr_A%) = 0;
  p_fatngDays(RS,CALF,%yr_A%) $ ( (  ( p_dataCopy(RS,CALF,"BEEF",%yr%)
$iftheni %req% ==on
                                     *(p_technFact(RS,CALF,"BEEF",A)+1.)
$endif
                                     / p_carcassShare(CALF))  GT 150. )
                                $ %p_condition%(RS,CALF,"LEVL",%yr_A%))
*     increase in b1+b2:
    =(p_animProdDays(RS,CALF,%yr_A% %addtimedim%) * p_dailyWgtIncrease(RS,CALF,%yr_A%)
*     increase in b1:
      - 100)
    / p_dailyWgtIncrease(RS,CALF,%yr_A%);
```

Departures from CAPRI: none.

<a id="e49"></a>
## p_dataCopy (l. 521-526)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_dataCopy_curRows_CALF_heavy_b2`: (b2) Heavy calves, second phase: P2O5 and K2O at the tail, added to the first phase's.

```gams
* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
  p_dataCopy(RS,CALF,curRows,%yr%) $ ( p_dataCopy(RS,CALF,"LEVL",%yr%) $ p_fatngDays(RS,CALF,%yr_A%)  )
    =  p_dataCopy(RS,CALF,curRows,%yr%)
     + p_NutContManureKgM3("CATTLE",curRows) * p_fatngDays(RS,CALF,%yr_A%)  * p_meanLiveWgt(RS,CALF,%yr_A%);
$endif
```

Departures from CAPRI: none.

<a id="e50"></a>
## p_crprReq (l. 528-532)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_crprReq_CALF_heavy_b2`: (b2) Heavy calves, second phase: the crude-protein requirement, added to the first phase's.

```gams
* --- ... and nitrogen (copied below to CRPR if needed)
*
  p_crprReq(RS,CALF,A,%yr%) $ (p_fatngDays(RS,CALF,%yr_A%) and p_technFact(RS,CALF,"LEVL",A))
    = p_crprReq(RS,CALF,A,%yr%)
     + ( 0.00109 * p_meanLiveWgt(RS,CALF,%yr_A%) + 0.00022 * p_dailyWgtIncrease(RS,CALF,%yr_A%) * 1000. + 0.2027 ) * p_fatngDays(RS,CALF,%yr_A%);
```

Departures from CAPRI: none.

<a id="e51"></a>
## p_crprReq (l. 530-532)

CAPRI-MOD: `capri_mod/feed/equations/requirements/calves.py`, `p_crprReq_CALF_heavy_b2`: (b2) Heavy calves, second phase: the crude-protein requirement, added to the first phase's.

```gams
p_crprReq(RS,CALF,A,%yr%) $ (p_fatngDays(RS,CALF,%yr_A%) and p_technFact(RS,CALF,"LEVL",A))
  = p_crprReq(RS,CALF,A,%yr%)
   + ( 0.00109 * p_meanLiveWgt(RS,CALF,%yr_A%) + 0.00022 * p_dailyWgtIncrease(RS,CALF,%yr_A%) * 1000. + 0.2027 ) * p_fatngDays(RS,CALF,%yr_A%);
```

Departures from CAPRI: none.

<a id="e52"></a>
## p_animReq (l. 539-564)

CAPRI-MOD: `capri_mod/feed/equations/requirements/calves.py`, `p_animReq_CALF_heavy_b2`: (b2) Heavy calves, second phase: the net energy for growth, maintenance and activity and the minimum dry matter, added to the first phase's; the total; and, for every calf, the maximum dry matter and the intake capacity.

```gams
  p_animReq(RS,CALF,A,"NEG" %addtimedim%)  $ p_fatngDays(RS,CALF,%yr_A%)
    =  p_animReq(RS,CALF,A,"NEG" %addtimedim%)
     + 22.02 * (p_meanLiveWgt(RS,CALF,%yr_A%) / (p_coeffEnergyForGrowth(CALF) * p_femWgt(RS,%yr_A%)))**0.75
             * (p_dailyWgtIncrease(RS,CALF,%yr_A%)**(1.097)) * p_fatngDays(RS,CALF,%yr_A%);

*     -- net energy for maintenance (from IPCC: NEm=Cfi*(Weight)**0.75, IPCC 2006)

  p_animReq(RS,CALF,A,"NEM" %addtimedim%)  $ p_fatngDays(RS,CALF,%yr_A%)
    = p_animReq(RS,CALF,A,"NEM" %addtimedim%) + ( p_meanLiveWgt(RS,CALF,%yr_A%)**0.75 * 0.322) * p_fatngDays(RS,CALF,%yr_A%);
*
*     -- net energy for activity (from IPCC: NEa, Ca: Stall/Pasture, shares from N2O Manure Management Miterra, IPCC 2006)
*
  p_animReq(RS,CALF,A,"NEA" %addtimedim%)  $ p_fatngDays(RS,CALF,%yr_A%)
    =  p_animReq(RS,CALF,A,"NEA" %addtimedim%)
     + ( p_meanLiveWgt(RS,CALF,%yr_A%)**0.75 * 0.322)* 0.17
     * (365-p_rcEmissions(RS,"OCOW_L","HD"))/365.* p_fatngDays(RS,CALF,%yr_A%);
*
  p_animReq(RS,CALF,A,"ENNE" %addtimedim%) $ p_fatngDays(RS,CALF,%yr_A%) = SUM(SUBENE, p_animReq(RS,CALF,A,SUBENE %addtimedim%));
*
*     -- dry matter stuff is from CAPRI working paper 97-12

  p_animReq(RS,CALF,A,"DRMN" %addtimedim%) $ p_fatngDays(RS,CALF,%yr_A%)
    = p_animReq(RS,CALF,A,"DRMN" %addtimedim%)
     + ( 2.433 + 0.0116 * p_meanLiveWgt(RS,CALF,%yr_A%) + 0.0002 * p_dailyWgtIncrease(RS,CALF,%yr_A%))*p_fatngDays(RS,CALF,%yr_A%)*0.9;
  p_animReq(RS,CALF,A,"DRMX" %addtimedim%)  = p_animReq(RS,CALF,A,"DRMN" %addtimedim%) * 1.5;
  p_animReq(RS,CALF,A,"FICT" %addtimedim%)  = p_animReq(RS,CALF,A,"DRMX" %addtimedim%) ;
```

Departures from CAPRI: none.

<a id="e53"></a>
## p_fatngDays (l. 576-583)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `CALR_weaning`: Raised calves, the first 49 days (weaning, 50 to 80 kg): fattening days, mean live weight and P2O5 and K2O at the tail.

```gams
$iftheni not %req% ==on
  p_fatngDays(RS,CALR,%yr_A%) $ p_dataCopy(RS,CALR,"LEVL",%yr%)
    = 49;
  p_meanLiveWgt(RS,CALR,%yr_A%) $ p_dataCopy(RS,CALR,"LEVL",%yr%)
    = (50+80)/2;
  p_dataCopy(RS,CALR,curRows,%yr%)  $ p_dataCopy(RS,CALR,"LEVL",%yr%)
    = p_NutContManureKgM3("CATTLE",curRows) * p_fatngDays(RS,CALR,%yr_A%) * p_meanLiveWgt(RS,CALR,%yr_A%);
$endif
```

Departures from CAPRI: none.

<a id="e54"></a>
## p_crprReq (l. 585-589)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_crprReq_CALR_weaning`: Raised calves, weaning: the crude protein of the milk powder, in increasing quantity over the seven weeks.

```gams
* --- milking powder in increasing quantity
*
*     (remember that nitrogen excretions are copied below to CRPR if needed)
  p_crprReq(RS,CALR,A,%yr%)  $ (p_dataCopy(RS,CALR,"LEVL",%yr%) * p_technFact(RS,CALR,"LEVL",A) )
    = 0.35  * 0.1 * (2.+2.+5.+6.+7.+8.+8.)/7 * 49;
```

Departures from CAPRI: none.

<a id="e55"></a>
## p_crprReq (l. 588-596)

CAPRI-MOD: `capri_mod/feed/equations/requirements/calves.py`, `CALR_weaning`: Raised calves, the first 49 days (weaning): the crude protein, the net energy for lactation and the minimum dry matter of the milk powder.

```gams
  p_crprReq(RS,CALR,A,%yr%)  $ (p_dataCopy(RS,CALR,"LEVL",%yr%) * p_technFact(RS,CALR,"LEVL",A) )
    = 0.35  * 0.1 * (2.+2.+5.+6.+7.+8.+8.)/7 * 49;

* --- next group of statements only needed for energy, dry matter etc, but not excretions
$iftheni %req% ==on
  p_animReq(RS,CALR,A,"NEL" %addtimedim%)  $ p_technFact(RS,CALR,"LEVL",A)
    = 11.79 * 0.1 * (2.+2.+5.+6.+7.+8.+8.)/7 * 49;
  p_animReq(RS,CALR,A,"DRMN" %addtimedim%) $ p_technFact(RS,CALR,"LEVL",A)
    = 0.93  * 0.1 * (2.+2.+5.+6.+7.+8.+8.)/7 * 49;
```

Departures from CAPRI: none.

<a id="e56"></a>
## p_meanLiveWgt (l. 601-603)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `CALR_80_150`: Raised calves, the next 125 days (80 to 150 kg): mean live weight, daily gain and fattening days.

```gams
p_meanLiveWgt(RS,CALR,%yr_A%)      $ %p_condition%(RS,CALR,"LEVL",%yr_A%) = ( 80. + 150.) / 2. ;
p_dailyWgtIncrease(RS,CALR,%yr_A%) $ %p_condition%(RS,CALR,"LEVL",%yr_A%) = (150.-80.)/125.;
p_fatngDays(RS,CALR,%yr_A%)        $ %p_condition%(RS,CALR,"LEVL",%yr_A%) = ( 150. - 80. ) / p_dailyWgtIncrease(RS,CALR,%yr_A%) ;
```

Departures from CAPRI: none.

<a id="e57"></a>
## p_meanLiveWgt (l. 601-645)

CAPRI-MOD: `capri_mod/feed/equations/requirements/calves.py`, `CALR_80_150`: Raised calves, the next 125 days (80 to 150 kg): mean live weight, daily gain and days; the crude protein; the net energy for growth, maintenance and activity, the total, and the minimum dry matter added to the weaning's.

```gams
  p_meanLiveWgt(RS,CALR,%yr_A%)      $ %p_condition%(RS,CALR,"LEVL",%yr_A%) = ( 80. + 150.) / 2. ;
  p_dailyWgtIncrease(RS,CALR,%yr_A%) $ %p_condition%(RS,CALR,"LEVL",%yr_A%) = (150.-80.)/125.;
  p_fatngDays(RS,CALR,%yr_A%)        $ %p_condition%(RS,CALR,"LEVL",%yr_A%) = ( 150. - 80. ) / p_dailyWgtIncrease(RS,CALR,%yr_A%) ;
*
* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
  p_dataCopy(RS,CALR,curRows,%yr%)  $ p_dataCopy(RS,CALR,"LEVL",%yr%)
    =  p_dataCopy(RS,CALR,curRows,%yr%)
     + p_NutContManureKgM3("CATTLE",curRows) * p_fatngDays(RS,CALR,%yr_A%) * p_meanLiveWgt(RS,CALR,%yr_A%);
$endif

* --- ... and nitrogen (copied below to CRPR if needed)
*
   p_crprReq(RS,CALR,A,%yr%) $ (p_dataCopy(RS,CALR,"LEVL",%yr%) * p_technFact(RS,CALR,"LEVL",A) )
      =  p_crprReq(RS,CALR,A,%yr%)
       + ( - 0.00039 * p_meanLiveWgt(RS,CALR,%yr_A%)
           + 0.000628 * p_dailyWgtIncrease(RS,CALR,%yr_A%) * 1000. - 0.0193 ) * p_fatngDays(RS,CALR,%yr_A%);
*
* --- next group of statements only needed for energy, dry matter etc, but not excretions
$iftheni %req% ==on

*               -- Calculation of Net energy for growth according to IPCC 2006 (Eq. 10.6)

            p_animReq(RS,CALR,A,"NEG" %addtimedim%)  $ p_technFact(RS,CALR,"LEVL",A)
              = 22.02 * (p_meanLiveWgt(RS,CALR,%yr_A%) / (p_coeffEnergyForGrowth(CALR) * p_femWgt(RS,%yr_A%)))**0.75
                      * (p_dailyWgtIncrease(RS,CALR,%yr_A%)**(1.097)) * p_fatngDays(RS,CALR,%yr_A%);

*               -- net energy for maintenance (from IPCC: NEm=Cfi*(Weight)**0.75, IPCC 2006)
            p_animReq(RS,CALR,A,"NEM" %addtimedim%)  $ p_technFact(RS,CALR,"LEVL",A)
              = ( p_meanLiveWgt(RS,CALR,%yr_A%)**0.75 * 0.322) * p_fatngDays(RS,CALR,%yr_A%);

*               -- net energy for activity (from IPCC: NEa, Ca: Stall/Pasture,
*                                       shares from N2O Manure Management Miterra, IPCC 2006)
*
            p_animReq(RS,CALR,A,"NEA" %addtimedim%)  $ p_technFact(RS,CALR,"LEVL",A)
              =  ( p_meanLiveWgt(RS,CALR,%yr_A%)**0.75 * 0.322)* 0.17
               * (365-p_rcEmissions(RS,"OCOW_L","HD"))/365. * p_fatngDays(RS,CALR,%yr_A%);
*
            p_animReq(RS,CALR,A,"ENNE" %addtimedim%) $ p_technFact(RS,CALR,"LEVL",A) = SUM(SUBENE, p_animReq(RS,CALR,A,SUBENE %addtimedim%));
*
*               -- dry matter stuff is from CAPRI working paper 97-12

            p_animReq(RS,CALR,A,"DRMN" %addtimedim%) $ p_technFact(RS,CALR,"LEVL",A)
              =  p_animReq(RS,CALR,A,"DRMN" %addtimedim%)
               + ( 0.0271 * p_meanLiveWgt(RS,CALR,%yr_A%) - 0.433 ) * p_fatngDays(RS,CALR,%yr_A%) * 0.9;
```

Departures from CAPRI: none.

<a id="e58"></a>
## p_dataCopy (l. 605-610)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_dataCopy_curRows_CALR_80_150`: Raised calves, 80 to 150 kg: P2O5 and K2O at the tail, added to the weaning's.

```gams
* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
  p_dataCopy(RS,CALR,curRows,%yr%)  $ p_dataCopy(RS,CALR,"LEVL",%yr%)
    =  p_dataCopy(RS,CALR,curRows,%yr%)
     + p_NutContManureKgM3("CATTLE",curRows) * p_fatngDays(RS,CALR,%yr_A%) * p_meanLiveWgt(RS,CALR,%yr_A%);
$endif
```

Departures from CAPRI: none.

<a id="e59"></a>
## p_crprReq (l. 612-617)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_crprReq_CALR_80_150`: Raised calves, 80 to 150 kg: the crude-protein requirement, added to the weaning's.

```gams
* --- ... and nitrogen (copied below to CRPR if needed)
*
   p_crprReq(RS,CALR,A,%yr%) $ (p_dataCopy(RS,CALR,"LEVL",%yr%) * p_technFact(RS,CALR,"LEVL",A) )
      =  p_crprReq(RS,CALR,A,%yr%)
       + ( - 0.00039 * p_meanLiveWgt(RS,CALR,%yr_A%)
           + 0.000628 * p_dailyWgtIncrease(RS,CALR,%yr_A%) * 1000. - 0.0193 ) * p_fatngDays(RS,CALR,%yr_A%);
```

Departures from CAPRI: none.

<a id="e60"></a>
## p_fatngDays (l. 654-657)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_fatngDays_CALR_last`: Raised calves, the last phase (150 kg to the bulls' or heifers' start weight): its days, the member state's raising days less the first two phases', scaled by the region's stocking rate over the member state's, within CAPRI's limits.

```gams
p_fatngDays(RS,CALR,%yr_A%) $ %p_condition%(RS,CALR,"LEVL",%yr_A%)
  = MAX(p_reqfcnlim(CALR,"DAYS","lo")-49-125,
        MIN(p_reqfcnlim(CALR,"DAYS","up")-49-125,
        SUM(R_RAGG(RS,MS),(p_dataCopy(MS,CALR,"DAYS",%yr%)-49-125)/p_stockingRate(MS,%yr%))*p_stockingRate(RS,%yr%)));
```

Departures from CAPRI: none.

<a id="e61"></a>
## p_fatngDays (l. 654-668)

CAPRI-MOD: `capri_mod/feed/equations/requirements/calves.py`, `CALR_last`: Raised calves, the last phase (150 kg to the bulls' or heifers' start weight): its days from the member state's raising days scaled by the stocking rates, within CAPRI's limits; the daily gain and the mean live weight.

```gams
  p_fatngDays(RS,CALR,%yr_A%) $ %p_condition%(RS,CALR,"LEVL",%yr_A%)
    = MAX(p_reqfcnlim(CALR,"DAYS","lo")-49-125,
          MIN(p_reqfcnlim(CALR,"DAYS","up")-49-125,
          SUM(R_RAGG(RS,MS),(p_dataCopy(MS,CALR,"DAYS",%yr%)-49-125)/p_stockingRate(MS,%yr%))*p_stockingRate(RS,%yr%)));

  p_dailyWgtIncrease(RS,"CAMR",%yr_A%) $ (%p_condition%(RS,"CAMR","LEVL",%yr_A%) $ p_fatngDays(RS,"CAMR",%yr_A%))
    = (p_startWgt("BULF") - 150) / p_fatngDays(RS,"CAMR",%yr_A%) ;
  p_dailyWgtIncrease(RS,"CAFR",%yr_A%) $ (%p_condition%(RS,"CAFR","LEVL",%yr_A%) $ p_fatngDays(RS,"CAFR",%yr_A%))
    = (p_startWgt("HEIF") - 150) / p_fatngDays(RS,"CAFR",%yr_A%) ;

* --- average live weight

  p_meanLiveWgt(RS,CALR,%yr_A%) $ %p_condition%(RS,CALR,"LEVL",%yr_A%)
*             increase up to mid point of raising period:
    = 150. + (p_dailyWgtIncrease(RS,CALR,%yr_A%) * p_fatngDays(RS,CALR,%yr_A%)) / 2. ;
```

Departures from CAPRI: none.

<a id="e62"></a>
## p_dailyWgtIncrease (l. 659-662)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_dailyWgtIncrease_CALR_last`: Raised calves, the last phase: the daily gain from 150 kg to the start weight of the bulls (male calves) or the heifers (female calves).

```gams
p_dailyWgtIncrease(RS,"CAMR",%yr_A%) $ (%p_condition%(RS,"CAMR","LEVL",%yr_A%) $ p_fatngDays(RS,"CAMR",%yr_A%))
  = (p_startWgt("BULF") - 150) / p_fatngDays(RS,"CAMR",%yr_A%) ;
p_dailyWgtIncrease(RS,"CAFR",%yr_A%) $ (%p_condition%(RS,"CAFR","LEVL",%yr_A%) $ p_fatngDays(RS,"CAFR",%yr_A%))
  = (p_startWgt("HEIF") - 150) / p_fatngDays(RS,"CAFR",%yr_A%) ;
```

Departures from CAPRI: none.

<a id="e63"></a>
## p_meanLiveWgt (l. 664-668)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_meanLiveWgt_CALR_last`: Raised calves, the last phase: the mean live weight, 150 kg plus half the phase's gain.

```gams
* --- average live weight

  p_meanLiveWgt(RS,CALR,%yr_A%) $ %p_condition%(RS,CALR,"LEVL",%yr_A%)
*             increase up to mid point of raising period:
    = 150. + (p_dailyWgtIncrease(RS,CALR,%yr_A%) * p_fatngDays(RS,CALR,%yr_A%)) / 2. ;
```

Departures from CAPRI: none.

<a id="e64"></a>
## p_dataCopy (l. 670-675)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_dataCopy_curRows_CALR_last`: Raised calves, the last phase: P2O5 and K2O at the tail, added to the first two phases'.

```gams
* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
            p_dataCopy(RS,CALR,curRows,%yr%)  $ p_dataCopy(RS,CALR,"LEVL",%yr%)
              =  p_dataCopy(RS,CALR,curRows,%yr%)
               + p_NutContManureKgM3("CATTLE",curRows) * p_fatngDays(RS,CALR,%yr_A%) * p_meanLiveWgt(RS,CALR,%yr_A%);
$endif
```

Departures from CAPRI: none.

<a id="e65"></a>
## p_crprReq (l. 677-682)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/calves.py`, `p_crprReq_CALR_last`: Raised calves, the last phase: the crude-protein requirement, added to the first two phases'.

```gams
* --- ... and nitrogen (copied below to CRPR if needed)
*
  p_crprReq(RS,CALR,A,%yr%) $ (p_dataCopy(RS,CALR,"LEVL",%yr%)*p_technFact(RS,CALR,"LEVL",A) )
    =  p_crprReq(RS,CALR,A,%yr%)
     + (  0.00109 * p_meanLiveWgt(RS,CALR,%yr_A%)
        + 0.00022 * p_dailyWgtIncrease(RS,CALR,%yr_A%) * 1000. + 0.2027 )  * p_fatngDays(RS,CALR,%yr_A%)  ;
```

Departures from CAPRI: none.

<a id="e66"></a>
## p_crprReq (l. 679-719)

CAPRI-MOD: `capri_mod/feed/equations/requirements/calves.py`, `CALR_last_requirements`: Raised calves, the last phase: the crude protein, the production days (the three phases), the net energy for growth, maintenance and activity and the minimum dry matter added to the first two phases'; the total; the maximum dry matter and the intake capacity.

```gams
  p_crprReq(RS,CALR,A,%yr%) $ (p_dataCopy(RS,CALR,"LEVL",%yr%)*p_technFact(RS,CALR,"LEVL",A) )
    =  p_crprReq(RS,CALR,A,%yr%)
     + (  0.00109 * p_meanLiveWgt(RS,CALR,%yr_A%)
        + 0.00022 * p_dailyWgtIncrease(RS,CALR,%yr_A%) * 1000. + 0.2027 )  * p_fatngDays(RS,CALR,%yr_A%)  ;
*
* --- next group of statements only needed for energy, dry matter etc, but not excretions
$iftheni %req% ==on

*     -- total production days for conversion of requirements into daily values:

  p_animProdDays(RS,CALR,%yr_A% %addtimedim%) $ p_technFact(RS,CALR,"LEVL",A) = 49. + 125 + p_fatngDays(RS,CALR,%yr_A%) ;

*     -- Calculation of Net energy for growth according to IPCC 2006 (Eq. 10.6)

  p_animReq(RS,CALR,A,"NEG" %addtimedim%)  $ p_technFact(RS,CALR,"LEVL",A)
    =  p_animReq(RS,CALR,A,"NEG" %addtimedim%)
     + 22.02 * (p_meanLiveWgt(RS,CALR,%yr_A%) / (p_coeffEnergyForGrowth(CALR) * p_femWgt(RS,%yr_A%)))**0.75
             * (p_dailyWgtIncrease(RS,CALR,%yr_A%)**(1.097)) * p_fatngDays(RS,CALR,%yr_A%);

*     -- net energy for maintenance (from IPCC: NEm=Cfi*(Weight)**0.75, IPCC 2006)

  p_animReq(RS,CALR,A,"NEM" %addtimedim%)  $ p_technFact(RS,CALR,"LEVL",A)
   = p_animReq(RS,CALR,A,"NEM" %addtimedim%) + ( p_meanLiveWgt(RS,CALR,%yr_A%)**0.75 * 0.322) * p_fatngDays(RS,CALR,%yr_A%);

*     -- net energy for activity (from IPCC: NEa, Ca: Stall/Pasture,
*        shares from N2O Manure Management Miterra, IPCC 2006)
*
  p_animReq(RS,CALR,A,"NEA" %addtimedim%)  $ p_technFact(RS,CALR,"LEVL",A)
    = p_animReq(RS,CALR,A,"NEA" %addtimedim%) + (p_meanLiveWgt(RS,CALR,%yr_A%)**0.75 * 0.322) * 0.17
                                 * (365-p_rcEmissions(RS,"OCOW_L","HD"))/365. * p_fatngDays(RS,CALR,%yr_A%);
*
  p_animReq(RS,CALR,A,"ENNE" %addtimedim%) $ p_technFact(RS,CALR,"LEVL",A) = SUM(SUBENE, p_animReq(RS,CALR,A,SUBENE %addtimedim%));
*
*     -- dry matter stuff is from CAPRI working paper 97-12

  p_animReq(RS,CALR,A,"DRMN" %addtimedim%) $ p_technFact(RS,CALR,"LEVL",A)
    = p_animReq(RS,CALR,A,"DRMN" %addtimedim%)
     + (   2.433 + 0.0116 * p_meanLiveWgt(RS,CALR,%yr_A%)
         + 0.0002 * p_dailyWgtIncrease(RS,CALR,%yr_A%) ) * p_fatngDays(RS,CALR,%yr_A%) * 0.9;
  p_animReq(RS,CALR,A,"DRMX" %addtimedim%) $ p_technFact(RS,CALR,"LEVL",A)= p_animReq(RS,CALR,A,"DRMN" %addtimedim%) * 1.5;
  p_animReq(RS,CALR,A,"FICT" %addtimedim%) $ p_technFact(RS,CALR,"LEVL",A)= p_animReq(RS,CALR,A,"DRMX" %addtimedim%);
```

Departures from CAPRI: none.

<a id="e67"></a>
## p_dailyWgtIncrease (l. 732-745)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_dailyWgtIncrease_BULF`: Fattened bulls: the daily gain (kg), the member state's scaled by the region's stocking rate over the member state's, within CAPRI's limits; at most 0.4 kg plus 1.6 g per kg of final live weight.

```gams
  p_dailyWgtIncrease(RS,BULF,%yr_A%) $ %p_condition%(RS,BULF,"LEVL",%yr_A%)
    = MIN(p_reqfcnlim(BULF,"DAILY","up"),
          MAX(p_reqfcnlim(BULF,"DAILY","lo"),
              SUM(R_RAGG(RS,MS),p_dataCopy(MS,BULF,"DAILY",%yr%)/p_stockingRate(MS,%yr%))*p_stockingRate(RS,%yr%)))
     / 1000;

* --- prevent high daily increase for beef with low final weights

  p_dailyWgtIncrease(RS,BULF,%yr_A%) $ ( %p_condition%(RS,BULF,"LEVL",%yr_A%) $ p_dataCopy(RS,BULF,"BEEF",%yr%)
                                       $ p_dailyWgtIncrease(RS,BULF,%yr_A%) )
    = MIN(p_dailyWgtIncrease(RS,BULF,%yr_A%),
*pw       Permits 0.4+500*.0016= 1.2 kg per day at 500 kg, ie more than the old specification (=>1 kg)
*         However the absolute upper limit has also been increased (1.4kg=>1.5kg) to reflect efficiency gains in the last decade
          0.4 + ( p_dataCopy(RS,BULF,"BEEF",%yr%) / p_carcassShare(BULF) ) * 0.0016) ;
```

Departures from CAPRI: none.

<a id="e68"></a>
## p_dailyWgtIncrease (l. 732-761)

CAPRI-MOD: `capri_mod/feed/equations/requirements/bulls_heifers.py`, `BULF_growth`: Fattened bulls: the daily gain (the member state's scaled by the stocking rates, within CAPRI's limits, at most 0.4 kg plus 1.6 g per kg of final weight), the fattening days from the 335 kg start and the mean live weight.

```gams
  p_dailyWgtIncrease(RS,BULF,%yr_A%) $ %p_condition%(RS,BULF,"LEVL",%yr_A%)
    = MIN(p_reqfcnlim(BULF,"DAILY","up"),
          MAX(p_reqfcnlim(BULF,"DAILY","lo"),
              SUM(R_RAGG(RS,MS),p_dataCopy(MS,BULF,"DAILY",%yr%)/p_stockingRate(MS,%yr%))*p_stockingRate(RS,%yr%)))
     / 1000;

* --- prevent high daily increase for beef with low final weights

  p_dailyWgtIncrease(RS,BULF,%yr_A%) $ ( %p_condition%(RS,BULF,"LEVL",%yr_A%) $ p_dataCopy(RS,BULF,"BEEF",%yr%)
                                       $ p_dailyWgtIncrease(RS,BULF,%yr_A%) )
    = MIN(p_dailyWgtIncrease(RS,BULF,%yr_A%),
*pw       Permits 0.4+500*.0016= 1.2 kg per day at 500 kg, ie more than the old specification (=>1 kg)
*         However the absolute upper limit has also been increased (1.4kg=>1.5kg) to reflect efficiency gains in the last decade
          0.4 + ( p_dataCopy(RS,BULF,"BEEF",%yr%) / p_carcassShare(BULF) ) * 0.0016) ;
*
* --- fattening period (depending on final weight and final weight of male calves raised) and mean wgt
*
  p_fatngDays(RS,BULF,%yr_A%) $  %p_condition%(RS,BULF,"LEVL",%yr_A%)
*       an upper final age of 3.5 years is assumed in very extensive settings
    =  MIN(p_reqfcnlim(BULF,"DAYS","up"),
           MAX(p_reqfcnlim(BULF,"DAYS","lo"),
              ( p_dataCopy(RS,BULF,"BEEF",%yr%)
$iftheni %req% ==on
              *(p_technFact(RS,BULF,"BEEF",A)+1.)
$endif
              / p_carcassShare(BULF) - p_startWgt(BULF))
              / p_dailyWgtIncrease(RS,BULF,%yr_A%) ) )  ;
*
  p_meanLiveWgt(RS,BULF,%yr_A%)  $ %p_condition%(RS,BULF,"LEVL",%yr_A%)
    = p_startWgt(BULF) + (p_fatngDays(RS,BULF,%yr_A%) * p_dailyWgtIncrease(RS,BULF,%yr_A%)) / 2.;
```

Departures from CAPRI: none.

<a id="e69"></a>
## p_fatngDays (l. 749-758)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_fatngDays_BULF`: Fattened bulls: the fattening days, the gain from the 335 kg start to the final live weight at the daily gain, within CAPRI's limits.

```gams
  p_fatngDays(RS,BULF,%yr_A%) $  %p_condition%(RS,BULF,"LEVL",%yr_A%)
*       an upper final age of 3.5 years is assumed in very extensive settings
    =  MIN(p_reqfcnlim(BULF,"DAYS","up"),
           MAX(p_reqfcnlim(BULF,"DAYS","lo"),
              ( p_dataCopy(RS,BULF,"BEEF",%yr%)
$iftheni %req% ==on
              *(p_technFact(RS,BULF,"BEEF",A)+1.)
$endif
              / p_carcassShare(BULF) - p_startWgt(BULF))
              / p_dailyWgtIncrease(RS,BULF,%yr_A%) ) )  ;
```

Departures from CAPRI: none.

<a id="e70"></a>
## p_meanLiveWgt (l. 760-761)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_meanLiveWgt_BULF`: Fattened bulls: the mean live weight, the start weight plus half the gain.

```gams
p_meanLiveWgt(RS,BULF,%yr_A%)  $ %p_condition%(RS,BULF,"LEVL",%yr_A%)
  = p_startWgt(BULF) + (p_fatngDays(RS,BULF,%yr_A%) * p_dailyWgtIncrease(RS,BULF,%yr_A%)) / 2.;
```

Departures from CAPRI: none.

<a id="e71"></a>
## p_dataCopy (l. 763-767)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_dataCopy_curRows_BULF`: Fattened bulls: P2O5 and K2O at the tail.

```gams
* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
  p_dataCopy(RS,BULF,curRows,%yr%) $ p_dataCopy(RS,BULF,"LEVL",%yr%)
    = p_NutContManureKgM3("CATTLE",curRows) * p_fatngDays(RS,BULF,%yr_A%) * p_meanLiveWgt(RS,BULF,%yr_A%);
*
```

Departures from CAPRI: none.

<a id="e72"></a>
## p_dataCopy (l. 772-781)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_dataCopy_DRMN_BULF`: Fattened bulls: the minimum dry matter of the fattening, by the daily gain's class (CAPRI working paper 97-12).

```gams
  p_dataCopy(RS,BULF,"DRMN",%yr_A%)  $ %p_condition%(RS,BULF,"LEVL",%yr_A%)
*
    =   ( ( ( 0.029 -  0.00001914 * p_meanLiveWgt(RS,BULF,%yr_A%) ) * p_meanLiveWgt(RS,BULF,%yr_A%))  * p_fatngDays(RS,BULF,%yr_A%) )
        $ ( p_dailyWgtIncrease(RS,BULF,%yr_A%) LE 1.1)

        + (( ( 0.028 -  0.00001678 * p_meanLiveWgt(RS,BULF,%yr_A%) ) * p_meanLiveWgt(RS,BULF,%yr_A%) ) * p_fatngDays(RS,BULF,%yr_A%))
        $ ( p_dailyWgtIncrease(RS,BULF,%yr_A%) GT 1.1 AND p_dailyWgtIncrease(RS,BULF,%yr_A%) LT 1.3)

        + (( ( 0.0288 - 0.0000231  * p_meanLiveWgt(RS,BULF,%yr_A%) ) * p_meanLiveWgt(RS,BULF,%yr_A%) ) * p_fatngDays(RS,BULF,%yr_A%) )
        $ ( p_dailyWgtIncrease(RS,BULF,%yr_A%) GE 1.3);
```

Departures from CAPRI: none.

<a id="e73"></a>
## p_dataCopy (l. 772-826)

CAPRI-MOD: `capri_mod/feed/equations/requirements/bulls_heifers.py`, `BULF_requirements`: Fattened bulls: the minimum dry matter of the fattening by the daily gain's class, the crude protein, the net energy for growth, maintenance and activity, the total, the dry matter and intake capacity, and the production days (the fattening days).

```gams
  p_dataCopy(RS,BULF,"DRMN",%yr_A%)  $ %p_condition%(RS,BULF,"LEVL",%yr_A%)
*
    =   ( ( ( 0.029 -  0.00001914 * p_meanLiveWgt(RS,BULF,%yr_A%) ) * p_meanLiveWgt(RS,BULF,%yr_A%))  * p_fatngDays(RS,BULF,%yr_A%) )
        $ ( p_dailyWgtIncrease(RS,BULF,%yr_A%) LE 1.1)

        + (( ( 0.028 -  0.00001678 * p_meanLiveWgt(RS,BULF,%yr_A%) ) * p_meanLiveWgt(RS,BULF,%yr_A%) ) * p_fatngDays(RS,BULF,%yr_A%))
        $ ( p_dailyWgtIncrease(RS,BULF,%yr_A%) GT 1.1 AND p_dailyWgtIncrease(RS,BULF,%yr_A%) LT 1.3)

        + (( ( 0.0288 - 0.0000231  * p_meanLiveWgt(RS,BULF,%yr_A%) ) * p_meanLiveWgt(RS,BULF,%yr_A%) ) * p_fatngDays(RS,BULF,%yr_A%) )
        $ ( p_dailyWgtIncrease(RS,BULF,%yr_A%) GE 1.3);
*
  p_crprReq(RS,BULF,A,%yr%) $  (p_dataCopy(RS,BULF,"LEVL",%yr%)*p_technFact(RS,BULF,"LEVL",A))
*
    =  ((( 0.1602 - 0.0001228  * p_meanLiveWgt(RS,BULF,%yr_A%) ) * p_dataCopy(RS,BULF,"DRMN",%yr_A%)))
       $ ( p_dailyWgtIncrease(RS,BULF,%yr_A%) LE 1.1)

       + ((( 0.1657 - 0.0001214  * p_meanLiveWgt(RS,BULF,%yr_A%) ) * p_dataCopy(RS,BULF,"DRMN",%yr_A%)))
       $ ( p_dailyWgtIncrease(RS,BULF,%yr_A%) GT 1.1 AND p_dailyWgtIncrease(RS,BULF,%yr_A%) LT 1.3)

       + ((( 0.1493 - 0.00004405 * p_meanLiveWgt(RS,BULF,%yr_A%) ) * p_dataCopy(RS,BULF,"DRMN",%yr_A%)))
       $ ( p_dailyWgtIncrease(RS,BULF,%yr_A%) GE 1.3);
*
*
* --- next group of statements only needed for energy, dry matter etc, but not excretions
$iftheni %req% ==on

*     -- Calculation of Net energy for growth according to IPCC 2006 (Eq. 10.6)

  p_animReq(RS,BULF,A,"NEG" %addtimedim%)  $ p_technFact(RS,BULF,"LEVL",A)
    =  22.02 * (p_meanLiveWgt(RS,BULF,%yr_A%) / (p_coeffEnergyForGrowth(BULF) * p_femWgt(RS,%yr_A%)))**0.75
             * (p_dailyWgtIncrease(RS,BULF,%yr_A%)**(1.097)) * p_fatngDays(RS,BULF,%yr_A%);

*     -- net energy for maintenance (from IPCC: NEm=Cfi*(Weight)**0.75, IPCC 2006)

  p_animReq(RS,BULF,A,"NEM" %addtimedim%) $ p_technFact(RS,BULF,"LEVL",A)
   = ( p_meanLiveWgt(RS,BULF,%yr_A%)**0.75 * 0.370) * p_fatngDays(RS,BULF,%yr_A%);

*     -- net energy for activity (from IPCC: NEa, Ca: Stall/Pasture, shares from N2O Manure Management Miterra, IPCC 2006)

  p_animReq(RS,BULF,A,"NEA" %addtimedim%)  $ p_technFact(RS,BULF,"LEVL",A)
    =  ( p_meanLiveWgt(RS,BULF,%yr_A%)**0.75 * 0.370)* 0.17
         * (365-p_rcEmissions(RS,"OCOW_L","HD"))/365 * p_fatngDays(RS,BULF,%yr_A%);
*
  p_animReq(RS,BULF,A,"ENNE" %addtimedim%) $ p_technFact(RS,BULF,"LEVL",A)     = SUM(SUBENE, p_animReq(RS,BULF,A,SUBENE %addtimedim%));
*
*     -- take mean dry matter intake from above and derive min and max

  p_animReq(RS,BULF,A,"DRMN" %addtimedim%) = p_dataCopy(RS,BULF,"DRMN",%yr_A%);
  p_animReq(RS,BULF,A,"DRMN" %addtimedim%) $ p_technFact(RS,BULF,"LEVL",A) = p_animReq(RS,BULF,A,"DRMN" %addtimedim%) * 0.8;
  p_animReq(RS,BULF,A,"DRMX" %addtimedim%) $ p_technFact(RS,BULF,"LEVL",A) = p_animReq(RS,BULF,A,"DRMN" %addtimedim%) * 1.5;
  p_animReq(RS,BULF,A,"FICT" %addtimedim%) $ p_technFact(RS,BULF,"LEVL",A) = p_animReq(RS,BULF,A,"DRMX" %addtimedim%) ;
*
*     -- total production days for conversion of requirements into daily values:

  p_animProdDays(RS,BULF,%yr_A% %addtimedim%) = p_fatngDays(RS,BULF,%yr_A%)      ;
```

Departures from CAPRI: none.

<a id="e74"></a>
## p_crprReq (l. 783-792)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_crprReq_BULF`: Fattened bulls: the crude-protein requirement, a share of the minimum dry matter by the daily gain's class.

```gams
  p_crprReq(RS,BULF,A,%yr%) $  (p_dataCopy(RS,BULF,"LEVL",%yr%)*p_technFact(RS,BULF,"LEVL",A))
*
    =  ((( 0.1602 - 0.0001228  * p_meanLiveWgt(RS,BULF,%yr_A%) ) * p_dataCopy(RS,BULF,"DRMN",%yr_A%)))
       $ ( p_dailyWgtIncrease(RS,BULF,%yr_A%) LE 1.1)

       + ((( 0.1657 - 0.0001214  * p_meanLiveWgt(RS,BULF,%yr_A%) ) * p_dataCopy(RS,BULF,"DRMN",%yr_A%)))
       $ ( p_dailyWgtIncrease(RS,BULF,%yr_A%) GT 1.1 AND p_dailyWgtIncrease(RS,BULF,%yr_A%) LT 1.3)

       + ((( 0.1493 - 0.00004405 * p_meanLiveWgt(RS,BULF,%yr_A%) ) * p_dataCopy(RS,BULF,"DRMN",%yr_A%)))
       $ ( p_dailyWgtIncrease(RS,BULF,%yr_A%) GE 1.3);
```

Departures from CAPRI: none.

<a id="e75"></a>
## p_dailyWgtIncrease (l. 835-839)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_dailyWgtIncrease_HEIF`: Fattened heifers: the daily gain (kg), as the bulls' (without the final-weight cap).

```gams
p_dailyWgtIncrease(RS,HEIF,%yr_A%)  $ %p_condition%(RS,HEIF,"LEVL",%yr_A%)
  = MIN(p_reqfcnlim(HEIF,"DAILY","up"),
        MAX(p_reqfcnlim(HEIF,"DAILY","lo"),
        SUM(R_RAGG(RS,MS),p_dataCopy(MS,HEIF,"DAILY",%yr%)/p_stockingRate(MS,%yr%))*p_stockingRate(RS,%yr%)))
   / 1000;
```

Departures from CAPRI: none.

<a id="e76"></a>
## p_dailyWgtIncrease (l. 835-855)

CAPRI-MOD: `capri_mod/feed/equations/requirements/bulls_heifers.py`, `HEIF_growth`: Fattened heifers: the daily gain, the fattening days from the 300 kg start and the mean live weight.

```gams
  p_dailyWgtIncrease(RS,HEIF,%yr_A%)  $ %p_condition%(RS,HEIF,"LEVL",%yr_A%)
    = MIN(p_reqfcnlim(HEIF,"DAILY","up"),
          MAX(p_reqfcnlim(HEIF,"DAILY","lo"),
          SUM(R_RAGG(RS,MS),p_dataCopy(MS,HEIF,"DAILY",%yr%)/p_stockingRate(MS,%yr%))*p_stockingRate(RS,%yr%)))
     / 1000;

* --- fattening period and mean wgt
*
  p_fatngDays(RS,HEIF,%yr_A%) $ %p_condition%(RS,HEIF,"LEVL",%yr_A%)
*       an upper final age of 3 years is implied (otherwise: reclassification to cows)
    =  MIN(p_reqfcnlim(HEIF,"DAYS","up"),
           MAX(p_reqfcnlim(HEIF,"DAYS","lo"),
              ( p_dataCopy(RS,HEIF,"BEEF",%yr%)
$iftheni %req% ==on
              *(p_technFact(RS,HEIF,"BEEF",A)+1.)
$endif
              / p_carcassShare(HEIF) - p_startWgt(HEIF))
              / p_dailyWgtIncrease(RS,HEIF,%yr_A%) ) )  ;
*
  p_meanLiveWgt(RS,HEIF,%yr_A%) $ %p_condition%(RS,HEIF,"LEVL",%yr_A%)
    = ( p_startWgt(HEIF) + (p_fatngDays(RS,HEIF,%yr_A%) * p_dailyWgtIncrease(RS,HEIF,%yr_A%)) / 2. ) ;
```

Departures from CAPRI: none.

<a id="e77"></a>
## p_fatngDays (l. 843-852)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_fatngDays_HEIF`: Fattened heifers: the fattening days from the 300 kg start, within CAPRI's limits.

```gams
  p_fatngDays(RS,HEIF,%yr_A%) $ %p_condition%(RS,HEIF,"LEVL",%yr_A%)
*       an upper final age of 3 years is implied (otherwise: reclassification to cows)
    =  MIN(p_reqfcnlim(HEIF,"DAYS","up"),
           MAX(p_reqfcnlim(HEIF,"DAYS","lo"),
              ( p_dataCopy(RS,HEIF,"BEEF",%yr%)
$iftheni %req% ==on
              *(p_technFact(RS,HEIF,"BEEF",A)+1.)
$endif
              / p_carcassShare(HEIF) - p_startWgt(HEIF))
              / p_dailyWgtIncrease(RS,HEIF,%yr_A%) ) )  ;
```

Departures from CAPRI: none.

<a id="e78"></a>
## p_meanLiveWgt (l. 854-855)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_meanLiveWgt_HEIF`: Fattened heifers: the mean live weight.

```gams
p_meanLiveWgt(RS,HEIF,%yr_A%) $ %p_condition%(RS,HEIF,"LEVL",%yr_A%)
  = ( p_startWgt(HEIF) + (p_fatngDays(RS,HEIF,%yr_A%) * p_dailyWgtIncrease(RS,HEIF,%yr_A%)) / 2. ) ;
```

Departures from CAPRI: none.

<a id="e79"></a>
## p_dataCopy (l. 858-862)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_dataCopy_curRows_HEIF`: Fattened heifers: P2O5 and K2O at the tail.

```gams
* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
  p_dataCopy(RS,HEIF,curRows,%yr%) $ p_dataCopy(RS,HEIF,"LEVL",%yr%)
    = p_NutContManureKgM3("CATTLE",curRows) * p_fatngDays(RS,HEIF,%yr_A%) * p_meanLiveWgt(RS,HEIF,%yr_A%);
$endif
```

Departures from CAPRI: none.

<a id="e80"></a>
## p_dataCopy (l. 866-867)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_dataCopy_DRMN_HEIF`: Fattened heifers: the minimum dry matter of the fattening.

```gams
p_dataCopy(RS,HEIF,"DRMN",%yr_A%) $ %p_condition%(RS,HEIF,"LEVL",%yr_A%)
  = ( ( 0.029 - 0.00001914 * p_meanLiveWgt(RS,HEIF,%yr_A%) ) * p_meanLiveWgt(RS,HEIF,%yr_A%)) * p_fatngDays(RS,HEIF,%yr_A%);
```

Departures from CAPRI: none.

<a id="e81"></a>
## p_dataCopy (l. 866-904)

CAPRI-MOD: `capri_mod/feed/equations/requirements/bulls_heifers.py`, `HEIF_requirements`: Fattened heifers: the minimum dry matter of the fattening, the crude protein, the net energy for growth, maintenance and activity, the total, the dry matter and intake capacity, and the production days.

```gams
  p_dataCopy(RS,HEIF,"DRMN",%yr_A%) $ %p_condition%(RS,HEIF,"LEVL",%yr_A%)
    = ( ( 0.029 - 0.00001914 * p_meanLiveWgt(RS,HEIF,%yr_A%) ) * p_meanLiveWgt(RS,HEIF,%yr_A%)) * p_fatngDays(RS,HEIF,%yr_A%);
*
  p_crprReq(RS,HEIF,A,%yr%) $ (p_dataCopy(RS,HEIF,"LEVL",%yr%)*p_technFact(RS,HEIF,"LEVL",A))
    = ( 0.1602 - 0.0001228  * p_meanLiveWgt(RS,HEIF,%yr_A%) ) * p_dataCopy(RS,HEIF,"DRMN",%yr_A%);
*
* --- next group of statements only needed for energy, dry matter etc, but not excretions
$iftheni %req% ==on

*      -- Calculation of Net energy for growth according to IPCC 2006 (Eq. 10.6)

  p_animReq(RS,HEIF,A,"NEG" %addtimedim%)  $ p_technFact(RS,HEIF,"LEVL",A)
    =  22.02 * (p_meanLiveWgt(RS,HEIF,%yr_A%) / (p_coeffEnergyForGrowth(HEIF) * p_femWgt(RS,%yr_A%)))**0.75
             * (p_dailyWgtIncrease(RS,HEIF,%yr_A%)**(1.097)) * p_fatngDays(RS,HEIF,%yr_A%);

*      -- net energy for maintenance (from IPCC: NEm=Cfi*(Weight)**0.75, IPCC 2006)

  p_animReq(RS,HEIF,A,"NEM" %addtimedim%)  $ p_technFact(RS,HEIF,"LEVL",A) = ( p_meanLiveWgt(RS,HEIF,%yr_A%)**0.75 * 0.322) * p_fatngDays(RS,HEIF,%yr_A%);

*      -- net energy for activity (from IPCC: NEa, Ca: Stall/Pasture,
*         shares from N2O Manure Management Miterra, IPCC 2006)
*
  p_animReq(RS,HEIF,A,"NEA" %addtimedim%)  $ p_technFact(RS,HEIF,"LEVL",A)
    =  ( p_meanLiveWgt(RS,HEIF,%yr_A%)**0.75 * 0.322)* 0.17
     * (365-p_rcEmissions(RS,"OCOW_L","HD"))/365 * p_fatngDays(RS,HEIF,%yr_A%);


  p_animReq(RS,HEIF,A,"ENNE" %addtimedim%) $ p_technFact(RS,HEIF,"LEVL",A) = SUM(SUBENE, p_animReq(RS,HEIF,A,SUBENE %addtimedim%));

* --- take mean dry matter intake from above and derive min and max

  p_animReq(RS,HEIF,A,"DRMN" %addtimedim%) = p_dataCopy(RS,HEIF,"DRMN",%yr_A%);
  p_animReq(RS,HEIF,A,"DRMN" %addtimedim%) $ p_technFact(RS,HEIF,"LEVL",A) = p_animReq(RS,HEIF,A,"DRMN" %addtimedim%) * 0.9;
  p_animReq(RS,HEIF,A,"DRMX" %addtimedim%) $ p_technFact(RS,HEIF,"LEVL",A) = p_animReq(RS,HEIF,A,"DRMN" %addtimedim%) * 1.5;
  p_animReq(RS,HEIF,A,"FICT" %addtimedim%) $ p_technFact(RS,HEIF,"LEVL",A) = p_animReq(RS,HEIF,A,"DRMX" %addtimedim%);
*
* ---- total production days for conversion of requirements into daily values:

  p_animProdDays(RS,HEIF,%yr_A% %addtimedim%) = p_fatngDays(RS,HEIF,%yr_A%)      ;
```

Departures from CAPRI: none.

<a id="e82"></a>
## p_crprReq (l. 869-870)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_crprReq_HEIF`: Fattened heifers: the crude-protein requirement.

```gams
p_crprReq(RS,HEIF,A,%yr%) $ (p_dataCopy(RS,HEIF,"LEVL",%yr%)*p_technFact(RS,HEIF,"LEVL",A))
  = ( 0.1602 - 0.0001228  * p_meanLiveWgt(RS,HEIF,%yr_A%) ) * p_dataCopy(RS,HEIF,"DRMN",%yr_A%);
```

Departures from CAPRI: none.

<a id="e83"></a>
## p_meanLiveWgt (l. 915-918)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_meanLiveWgt_HEIR`: Raised heifers: the mean live weight, halfway from the 300 kg start to the adult female's weight.

```gams
p_meanLiveWgt(RS,"HEIR",%yr_A%) $ %p_condition%(RS,"HEIR","LEVL",%yr_A%)
  = (( p_startWgt("HEIR") + p_femWgt(RS,%yr_A%) ) / 2 );
p_meanLiveWgt(RS,"HEIR",%yr_A%) $ (%p_condition%(RS,"HEIR","LEVL",%yr_A%) $ (NOT p_meanLiveWgt(RS,"HEIR",%yr_A%)))
  = (p_startWgt("HEIR") + 575.)/2;
```

Departures from CAPRI: none.

<a id="e84"></a>
## p_meanLiveWgt (l. 915-927)

CAPRI-MOD: `capri_mod/feed/equations/requirements/bulls_heifers.py`, `HEIR_growth`: Raised heifers: the mean live weight (halfway from 300 kg to the adult female's), the raising days (the member state's, within CAPRI's limits) and the daily gain.

```gams
  p_meanLiveWgt(RS,"HEIR",%yr_A%) $ %p_condition%(RS,"HEIR","LEVL",%yr_A%)
    = (( p_startWgt("HEIR") + p_femWgt(RS,%yr_A%) ) / 2 );
  p_meanLiveWgt(RS,"HEIR",%yr_A%) $ (%p_condition%(RS,"HEIR","LEVL",%yr_A%) $ (NOT p_meanLiveWgt(RS,"HEIR",%yr_A%)))
    = (p_startWgt("HEIR") + 575.)/2;
*
  p_fatngDays(RS,"HEIR",%yr_A%)  $ %p_condition%(RS,"HEIR","LEVL",%yr_A%)
*       Max days are 2 years (heifers reclassified as cows), min days are 10 months or a calving age of 12+10=22 months
    =  MIN(p_reqfcnlim("HEIR","DAYS","up"),
           MAX(p_reqfcnlim("HEIR","DAYS","lo"),
               SUM(R_RAGG(RS,MS),p_dataCopy(MS,"HEIR","DAYS",%yr%)))) ;
*
  p_dailyWgtIncrease(RS,"HEIR",%yr_A%) $ p_fatngDays(RS,"HEIR",%yr_A%)
    = ( p_meanLiveWgt(RS,"HEIR",%yr_A%)  - p_startWgt("HEIR") ) / p_fatngDays(RS,"HEIR",%yr_A%);
```

Departures from CAPRI: none.

<a id="e85"></a>
## p_fatngDays (l. 920-924)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_fatngDays_HEIR`: Raised heifers: the raising days, the member state's, within CAPRI's limits.

```gams
  p_fatngDays(RS,"HEIR",%yr_A%)  $ %p_condition%(RS,"HEIR","LEVL",%yr_A%)
*       Max days are 2 years (heifers reclassified as cows), min days are 10 months or a calving age of 12+10=22 months
    =  MIN(p_reqfcnlim("HEIR","DAYS","up"),
           MAX(p_reqfcnlim("HEIR","DAYS","lo"),
               SUM(R_RAGG(RS,MS),p_dataCopy(MS,"HEIR","DAYS",%yr%)))) ;
```

Departures from CAPRI: none.

<a id="e86"></a>
## p_dailyWgtIncrease (l. 926-927)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_dailyWgtIncrease_HEIR`: Raised heifers: the daily gain (kg), from the start to the mean weight over the raising days.

```gams
p_dailyWgtIncrease(RS,"HEIR",%yr_A%) $ p_fatngDays(RS,"HEIR",%yr_A%)
  = ( p_meanLiveWgt(RS,"HEIR",%yr_A%)  - p_startWgt("HEIR") ) / p_fatngDays(RS,"HEIR",%yr_A%);
```

Departures from CAPRI: none.

<a id="e87"></a>
## p_dataCopy (l. 929-933)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_dataCopy_curRows_HEIR`: Raised heifers: P2O5 and K2O at the tail.

```gams
* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
  p_dataCopy(RS,"HEIR",curRows,%yr%) $ p_dataCopy(RS,"HEIR","LEVL",%yr%)
    = p_NutContManureKgM3("CATTLE",curRows) * p_fatngDays(RS,"HEIR",%yr_A%) * p_meanLiveWgt(RS,"HEIR",%yr_A%);
$endif
```

Departures from CAPRI: none.

<a id="e88"></a>
## p_crprReq (l. 935-939)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/bulls_heifers.py`, `p_crprReq_HEIR`: Raised heifers: the crude-protein requirement.

```gams
* --- ... and nitrogen (copied below to CRPR if needed)
*
  p_crprReq(RS,"HEIR",A,%yr%) $ (p_dataCopy(RS,"HEIR","LEVL",%yr%)*p_technFact(RS,"HEIR","LEVL",A))
    = ( 0.00127 * p_meanLiveWgt(RS,"HEIR",%yr_A%) + 0.00024 * p_dailyWgtIncrease(RS,"HEIR",%yr_A%) * 1000. + 0.1273 )
     * p_fatngDays(RS,"HEIR",%yr_A%);
```

Departures from CAPRI: none.

<a id="e89"></a>
## p_crprReq (l. 937-975)

CAPRI-MOD: `capri_mod/feed/equations/requirements/bulls_heifers.py`, `HEIR_requirements`: Raised heifers: the crude protein, the net energy for growth (over the year), maintenance and activity, the total, the dry matter and intake capacity, and the production days.

```gams
  p_crprReq(RS,"HEIR",A,%yr%) $ (p_dataCopy(RS,"HEIR","LEVL",%yr%)*p_technFact(RS,"HEIR","LEVL",A))
    = ( 0.00127 * p_meanLiveWgt(RS,"HEIR",%yr_A%) + 0.00024 * p_dailyWgtIncrease(RS,"HEIR",%yr_A%) * 1000. + 0.1273 )
     * p_fatngDays(RS,"HEIR",%yr_A%);
*
*
* --- next group of statements only needed for energy, dry matter etc, but not excretions
$iftheni %req% ==on

*     -- Calculation of Net energy for growth according to IPCC 2006 (Eq. 10.6)

  p_animReq(RS,"HEIR",A,"NEG" %addtimedim%)  $ p_technFact(RS,"HEIR","LEVL",A)
    =  22.02 * (p_meanLiveWgt(RS,"HEIR",%yr_A%) / (p_coeffEnergyForGrowth("HEIR") * p_femWgt(RS,%yr_A%)))**0.75
             * (p_dailyWgtIncrease(RS,"HEIR",%yr_A%)**(1.097)) * 365.;

*     -- net energy for maintenance (from IPCC: NEm=Cfi*(Weight)**0.75, IPCC 2006)

  p_animReq(RS,"HEIR",A,"NEM" %addtimedim%) $ p_technFact(RS,"HEIR","LEVL",A)
    = ( p_meanLiveWgt(RS,"HEIR",%yr_A%)**0.75 * 0.322) * p_fatngDays(RS,"HEIR",%yr_A%);

*     -- net energy for activity (from IPCC: NEa, Ca: Stall/Pasture,
*        shares from N2O Manure Management Miterra, IPCC 2006)

  p_animReq(RS,"HEIR",A,"NEA" %addtimedim%)  $ p_technFact(RS,"HEIR","LEVL",A)
    =  ( p_meanLiveWgt(RS,"HEIR",%yr_A%)**0.75 * 0.322)* 0.17
     * (365-p_rcEmissions(RS,"OCOW_L","HD"));
*
  p_animReq(RS,"HEIR",A,"ENNE" %addtimedim%) $ p_technFact(RS,"HEIR","LEVL",A) = SUM(SUBENE, p_animReq(RS,"HEIR",A,SUBENE %addtimedim%));
*
*     -- dry matter stuff is from CAPRI working paper 97-12

  p_animReq(RS,"HEIR",A,"DRMN" %addtimedim%) $ p_technFact(RS,"HEIR","LEVL",A)
    = (1.7770 + 0.0167 * p_meanLiveWgt(RS,"HEIR",%yr_A%) ) * p_fatngDays(RS,"HEIR",%yr_A%);
  P_animReq(RS,"HEIR",A,"DRMN" %addtimedim%) $ p_technFact(RS,"HEIR","LEVL",A) = p_animReq(RS,"HEIR",A,"DRMN" %addtimedim%) * 0.9;
  p_animReq(RS,"HEIR",A,"DRMX" %addtimedim%) $ p_technFact(RS,"HEIR","LEVL",A) = p_animReq(RS,"HEIR",A,"DRMN" %addtimedim%) * 1.5;
  p_animReq(RS,"HEIR",A,"FICT" %addtimedim%) $ p_technFact(RS,"HEIR","LEVL",A) = p_animReq(RS,"HEIR",A,"DRMX" %addtimedim%);
*
* ---- total production days for conversion of requirements into daily values:

  p_animProdDays(RS,"HEIR",%yr_A% %addtimedim%) = p_fatngDays(RS,"HEIR",%yr_A%)      ;
```

Departures from CAPRI: none.

<a id="e90"></a>
## p_dataCopy (l. 986-996)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/pigs.py`, `p_dataCopy_curRows_SOWS`: Sows: P2O5 and K2O at the tail, the sow's (200 kg a year) and its piglets' (10 kg over 42 days) manure.

```gams
* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
  p_dataCopy(RS,"SOWS",curRows,%yr%) $ p_dataCopy(RS,"SOWS","LEVL",%yr%)
    = p_NutContManureKgM3("SOWS",curRows) * ( 365. * 200.
*      10 kg liveweight of piglet...
     + 10.*0.001*p_dataCopy(RS,"SOWS","YPIG",%yr%)
*      ... over 42 days
*pw    NOTE: might be improved using p_dataCopy(RS,"PIGF","YDAYS",%yr%), but this varies from 44 to 125 days.
*      => revision postponed until there is time for thorough testing
     * 42);
$endif
```

Departures from CAPRI: none.

<a id="e91"></a>
## p_crprReq (l. 998-1001)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/pigs.py`, `p_crprReq_SOWS`: Sows: the crude-protein requirement, the sow's and 5.7 kg per piglet.

```gams
* --- ... and nitrogen (copied below to CRPR if needed)
*
  p_crprReq(RS,"SOWS",A,%yr%) $ (p_dataCopy(RS,"SOWS","LEVL",%yr%)*p_technFact(RS,"SOWS","LEVL",A))
    = 101.71 + 46.5 + 0.001*p_dataCopy(RS,"SOWS","YPIG",%yr%) *(p_technFact(RS,"SOWS","YPIG",A)+1.)* 5.7;
```

Departures from CAPRI: none.

<a id="e92"></a>
## p_crprReq (l. 1000-1021)

CAPRI-MOD: `capri_mod/feed/equations/requirements/pigs.py`, `SOWS_requirements`: Sows: the crude protein, the production days (365), the metabolisable energy for pigs, the dry matter, lysine and the minimum and maximum dry matter, per sow and its piglets.

```gams
  p_crprReq(RS,"SOWS",A,%yr%) $ (p_dataCopy(RS,"SOWS","LEVL",%yr%)*p_technFact(RS,"SOWS","LEVL",A))
    = 101.71 + 46.5 + 0.001*p_dataCopy(RS,"SOWS","YPIG",%yr%) *(p_technFact(RS,"SOWS","YPIG",A)+1.)* 5.7;
*
*
* --- next group of statements only needed for energy, dry matter etc, but not excretions
$iftheni %req% ==on

  p_animProdDays(RS,"SOWS",%yr_A% %addtimedim%) $ p_technFact(RS,"SOWS","LEVL",A)= 365. ;
*
  p_animReq(RS,"SOWS",A,"ENNE" %addtimedim%) $ p_technFact(RS,"SOWS","LEVL",A) = 0;
  p_animReq(RS,"SOWS",A,"ENMP" %addtimedim%) $ p_technFact(RS,"SOWS","LEVL",A)
    = 8219.75  +  3703.2 + 0.001*p_dataCopy(RS,"SOWS","YPIG",%yr%)*(p_technFact(RS,"SOWS","YPIG",A)+1.) * 404.75;
*
  p_animReq(RS,"SOWS",A,"DRMA" %addtimedim%) $ p_technFact(RS,"SOWS","LEVL",A)
    = 610.35 + 261 + 0.001*p_dataCopy(RS,"SOWS","YPIG",%yr%) *(p_technFact(RS,"SOWS","YPIG",A)+1.) * 26.1;
*
  p_animReq(RS,"SOWS",A,"LISI" %addtimedim%) $ p_technFact(RS,"SOWS","LEVL",A)
    = 0.610 + 0.372 + 0.001*p_dataCopy(RS,"SOWS","YPIG",%yr%) * (p_technFact(RS,"SOWS","YPIG",A)+1.)* 0.074;
*
  p_animReq(RS,"SOWS",A,"DRMN" %addtimedim%) $ p_technFact(RS,"SOWS","LEVL",A) = p_animReq(RS,"SOWS",A,"ENMP" %addtimedim%) / 14.82 ;
*
  p_animReq(RS,"SOWS",A,"DRMX" %addtimedim%) $ p_technFact(RS,"SOWS","LEVL",A) = p_animReq(RS,"SOWS",A,"ENMP" %addtimedim%) / 13.47 ;
```

Departures from CAPRI: none.

<a id="e93"></a>
## p_finalLiveWgt (l. 1038-1058)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/pigs.py`, `p_finalLiveWgt_PIGF`: Fattened pigs: the final live weight, the carcass over its share, at least just above the lightest weight class of CAPRI's requirement tables (CAPRI's fix for tiny herds).

```gams
  p_finalLiveWgt(RS,"PIGF",%yr_A%)  $ %p_condition%(RS,"PIGF","LEVL",%yr_A%)
    = (p_dataCopy(RS,"PIGF","PORK",%yr%)
$iftheni %req% ==on
     *(p_technFact(RS,"PIGF","PORK",A)+1.)
$endif
     / p_carcassShare("PIGF")) ;
*
* --- the version before 2013-3-10 may be reactivated as follows:
*$setlocal SwitchLiveWgt 115
*     after problems detected in DK (MK/PW 2013-3-10) modify setting to use high final weight function regardless of statistical weight
$setlocal SwitchLiveWgt 0

*     -- fix for special case where slaughter weights of PIGF may be below the smallest weight considered in req fnc
*        (encountered in TUR with tiny LEVL): smin(porkFinWgtHi, p_pigsReqHighWgt(porkFinWgtHi,"XALW")) > p_finalLiveWgt(RS,"PIGF",%yr_A%)
*        This gives p_fatngDays = -inf and zero requirements. To counteract this, we simply raise p_finalLiveWgt, if needed
*        contrary to the data, to barely exceed the minimum p_pigsReqHighWgt(porkFinWgtHi,"XALW") (about 20.5 kg)

  p_finalLiveWgt(RS,"PIGF",%yr_A%)
    = max(p_finalLiveWgt(RS,"PIGF",%yr_A%),
          SMIN(porkFinWgtLo $ (p_pigsReqLowWgt(porkFinWgtLo,"XALW") > p_startWgt("PIGF")), p_pigsReqLowWgt(porkFinWgtLo,"XALW"))+.1,
          SMIN(porkFinWgtHi $ (p_pigsReqHighWgt(porkFinWgtHi,"XALW") > p_startWgt("PIGF")), p_pigsReqHighWgt(porkFinWgtHi,"XALW"))+.1);
```

Departures from CAPRI: none.

<a id="e94"></a>
## p_finalLiveWgt (l. 1038-1127)

CAPRI-MOD: `capri_mod/feed/equations/requirements/pigs.py`, `PIGF_requirements`: Fattened pigs: the final live weight (the carcass over its share, at least just above the lightest weight class of CAPRI's tables), the fattening days, the crude protein (the classes' sum, plus 15%), the other requirements summed over the weight classes up to the final weight, and the production days (the member state's).

```gams
  p_finalLiveWgt(RS,"PIGF",%yr_A%)  $ %p_condition%(RS,"PIGF","LEVL",%yr_A%)
    = (p_dataCopy(RS,"PIGF","PORK",%yr%)
$iftheni %req% ==on
     *(p_technFact(RS,"PIGF","PORK",A)+1.)
$endif
     / p_carcassShare("PIGF")) ;
*
* --- the version before 2013-3-10 may be reactivated as follows:
*$setlocal SwitchLiveWgt 115
*     after problems detected in DK (MK/PW 2013-3-10) modify setting to use high final weight function regardless of statistical weight
$setlocal SwitchLiveWgt 0

*     -- fix for special case where slaughter weights of PIGF may be below the smallest weight considered in req fnc
*        (encountered in TUR with tiny LEVL): smin(porkFinWgtHi, p_pigsReqHighWgt(porkFinWgtHi,"XALW")) > p_finalLiveWgt(RS,"PIGF",%yr_A%)
*        This gives p_fatngDays = -inf and zero requirements. To counteract this, we simply raise p_finalLiveWgt, if needed
*        contrary to the data, to barely exceed the minimum p_pigsReqHighWgt(porkFinWgtHi,"XALW") (about 20.5 kg)

  p_finalLiveWgt(RS,"PIGF",%yr_A%)
    = max(p_finalLiveWgt(RS,"PIGF",%yr_A%),
          SMIN(porkFinWgtLo $ (p_pigsReqLowWgt(porkFinWgtLo,"XALW") > p_startWgt("PIGF")), p_pigsReqLowWgt(porkFinWgtLo,"XALW"))+.1,
          SMIN(porkFinWgtHi $ (p_pigsReqHighWgt(porkFinWgtHi,"XALW") > p_startWgt("PIGF")), p_pigsReqHighWgt(porkFinWgtHi,"XALW"))+.1);


  p_fatngDays(RS,"PIGF",%yr_A%) $ ((p_finalLiveWgt(RS,"PIGF",%yr_A%) LT %SwitchLiveWgt%) $ p_finalLiveWgt(RS,"PIGF",%yr_A%) )
    = SMAX(porkFinWgtLo $ (     (p_pigsReqLowWgt(porkFinWgtLo,"XALW") < p_finalLiveWgt(RS,"PIGF",%yr_A%))
                              $ (p_pigsReqLowWgt(porkFinWgtLo,"XALW") > p_startWgt("PIGF"))   ), p_pigsReqLowWgt(porkFinWgtLo,"XDUF"));
*
  p_fatngDays(RS,"PIGF",%yr_A%) $ ((p_finalLiveWgt(RS,"PIGF",%yr_A%) GE  %SwitchLiveWgt%) $ p_finalLiveWgt(RS,"PIGF",%yr_A%) )
    = SMAX(porkFinWgtHi $ (     (p_pigsReqHighWgt(porkFinWgtHi,"XALW") < p_finalLiveWgt(RS,"PIGF",%yr_A%))
                              $ (p_pigsReqHighWgt(porkFinWgtHi,"XALW") > p_startWgt("PIGF"))  ), p_pigsReqHighWgt(porkFinWgtHi,"XDUF"));
*
* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
  p_dataCopy(RS,"PIGF",curRows,%yr%) $ p_dataCopy(RS,"PIGF","LEVL",%yr%)
    = p_NutContManureKgM3("PIGF",curRows) * p_fatngDays(RS,"PIGF",%yr_A%)
                    * (p_finalLiveWgt(RS,"PIGF",%yr_A%)-p_startWgt("PIGF")) * 0.5;
$endif

* --- ... and nitrogen (copied below to CRPR if needed)
*
  p_crprReq(RS,"PIGF",A,%yr%) $ ( (p_dataCopy(RS,"PIGF","LEVL",%yr%)*p_technFact(RS,"PIGF","LEVL",A))
                                $ (p_finalLiveWgt(RS,"PIGF",%yr_A%) LT %SwitchLiveWgt%)
                                $  p_finalLiveWgt(RS,"PIGF",%yr_A%) )
    = SUM(porkFinWgtLo $ ( (p_pigsReqLowWgt(porkFinWgtLo,"XALW")<p_finalLiveWgt(RS,"PIGF",%yr_A%))
                         $ (p_pigsReqLowWgt(porkFinWgtLo,"XALW")>p_startWgt("PIGF")) ),      p_pigsReqLowWgt(porkFinWgtLo,"CRPR"));
*
  p_crprReq(RS,"PIGF",A,%yr%) $ ( (p_dataCopy(RS,"PIGF","LEVL",%yr%)*p_technFact(RS,"PIGF","LEVL",A))
                                $ (p_finalLiveWgt(RS,"PIGF",%yr_A%) GE %SwitchLiveWgt%)
                                $  p_finalLiveWgt(RS,"PIGF",%yr_A%) )
     = SUM(porkFinWgtHi $ ( (p_pigsReqHighWgt(porkFinWgtHi,"XALW")<p_finalLiveWgt(RS,"PIGF",%yr_A%))
                          $ (p_pigsReqHighWgt(porkFinWgtHi,"XALW")>p_startWgt("PIGF")) ),    p_pigsReqHighWgt(porkFinWgtHi,"CRPR"));
*
* --- unmotivated correction of Italian table from before 2007. Unclear if this is still needed, beneficial or harmful.

  p_crprReq(RS,"PIGF",A,%yr%) $ p_crprReq(RS,"PIGF",A,%yr%) = p_crprReq(RS,"PIGF",A,%yr%) * 1.15;
*
* --- next group of statements only needed for energy, dry matter etc, but not excretions
$iftheni.req1 %req% ==on

  p_animReq(RS,"PIGF",A,"ENNE" %addtimedim%) $ p_technFact(RS,"PIGF","LEVL",A) = 0;

*     -- requirements for pig with final weight < threshold

  p_animReq(RS,"PIGF",A,REQSC %addtimedim%) $ (  p_technFact(RS,"PIGF","LEVL",A)
                                 $ (p_finalLiveWgt(RS,"PIGF",%yr_A%) LT %SwitchLiveWgt%)
                                 $ p_finalLiveWgt(RS,"PIGF",%yr_A%)
                                 $ (not sameas("CRPR",REQSC)))
    = SUM(porkFinWgtLo $ ( (p_pigsReqLowWgt(porkFinWgtLo,"XALW")<p_finalLiveWgt(RS,"PIGF",%yr_A%))
                         $ (p_pigsReqLowWgt(porkFinWgtLo,"XALW")>p_startWgt("PIGF")) ),  p_pigsReqLowWgt(porkFinWgtLo,REQSC));

*     -- requirements for pig with final weight > threshold

  p_animReq(RS,"PIGF",A,REQSC %addtimedim%) $ (  p_technFact(RS,"PIGF","LEVL",A)
                                 $ (p_finalLiveWgt(RS,"PIGF",%yr_A%) GE %SwitchLiveWgt%)
                                 $ p_finalLiveWgt(RS,"PIGF",%yr_A%)
                                 $ (not sameas("CRPR",REQSC)))
    = SUM(porkFinWgtHi $ ( (p_pigsReqHighWgt(porkFinWgtHi,"XALW")<p_finalLiveWgt(RS,"PIGF",%yr_A%))
                         $ (p_pigsReqHighWgt(porkFinWgtHi,"XALW")>p_startWgt("PIGF")) ), p_pigsReqHighWgt(porkFinWgtHi,REQSC));
*
*     -- total production days for conversion of requirements into daily values:
*        pw091111 NOTE: These are taken from COCO, rather than from the tables,
*        because the fattening days from the tables are in conflict with statistical information.
*        Thus we accept some inconsistency between the fattening days implicit in the requirement calculation (Italian tables)
*        and the production days used to convert between total and daily values. The latter are based on statistics,
*        because they will also serve to convert between LEVL and HERD.
*
*pw  p_animProdDays(RS,"PIGF",%yr_A%) $ p_technFact(RS,"PIGF","LEVL",A) = MAX(p_fatngDays(RS,"PIGF",A),10);
  p_animProdDays(RS,"PIGF",%yr_A% %addtimedim%) $ p_technFact(RS,"PIGF","LEVL",A)
    = MAX(SUM(R_RAGG(RS,MS),p_dataCopy(MS,"PIGF","DAYS",%yr%)),
          p_reqfcnlim("PIGF","DAYS","lo"));
```

Departures from CAPRI: none.

<a id="e95"></a>
## p_fatngDays (l. 1061-1067)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/pigs.py`, `p_fatngDays_PIGF`: Fattened pigs: the fattening days, those of the heaviest weight class below the final live weight.

```gams
  p_fatngDays(RS,"PIGF",%yr_A%) $ ((p_finalLiveWgt(RS,"PIGF",%yr_A%) LT %SwitchLiveWgt%) $ p_finalLiveWgt(RS,"PIGF",%yr_A%) )
    = SMAX(porkFinWgtLo $ (     (p_pigsReqLowWgt(porkFinWgtLo,"XALW") < p_finalLiveWgt(RS,"PIGF",%yr_A%))
                              $ (p_pigsReqLowWgt(porkFinWgtLo,"XALW") > p_startWgt("PIGF"))   ), p_pigsReqLowWgt(porkFinWgtLo,"XDUF"));
*
  p_fatngDays(RS,"PIGF",%yr_A%) $ ((p_finalLiveWgt(RS,"PIGF",%yr_A%) GE  %SwitchLiveWgt%) $ p_finalLiveWgt(RS,"PIGF",%yr_A%) )
    = SMAX(porkFinWgtHi $ (     (p_pigsReqHighWgt(porkFinWgtHi,"XALW") < p_finalLiveWgt(RS,"PIGF",%yr_A%))
                              $ (p_pigsReqHighWgt(porkFinWgtHi,"XALW") > p_startWgt("PIGF"))  ), p_pigsReqHighWgt(porkFinWgtHi,"XDUF"));
```

Departures from CAPRI: none.

<a id="e96"></a>
## p_dataCopy (l. 1069-1074)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/pigs.py`, `p_dataCopy_curRows_PIGF`: Fattened pigs: P2O5 and K2O at the tail.

```gams
* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
  p_dataCopy(RS,"PIGF",curRows,%yr%) $ p_dataCopy(RS,"PIGF","LEVL",%yr%)
    = p_NutContManureKgM3("PIGF",curRows) * p_fatngDays(RS,"PIGF",%yr_A%)
                    * (p_finalLiveWgt(RS,"PIGF",%yr_A%)-p_startWgt("PIGF")) * 0.5;
$endif
```

Departures from CAPRI: none.

<a id="e97"></a>
## p_crprReq (l. 1076-1092)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/pigs.py`, `p_crprReq_PIGF`: Fattened pigs: the crude-protein requirement, the sum over the weight classes up to the final live weight, plus 15%.

```gams
* --- ... and nitrogen (copied below to CRPR if needed)
*
  p_crprReq(RS,"PIGF",A,%yr%) $ ( (p_dataCopy(RS,"PIGF","LEVL",%yr%)*p_technFact(RS,"PIGF","LEVL",A))
                                $ (p_finalLiveWgt(RS,"PIGF",%yr_A%) LT %SwitchLiveWgt%)
                                $  p_finalLiveWgt(RS,"PIGF",%yr_A%) )
    = SUM(porkFinWgtLo $ ( (p_pigsReqLowWgt(porkFinWgtLo,"XALW")<p_finalLiveWgt(RS,"PIGF",%yr_A%))
                         $ (p_pigsReqLowWgt(porkFinWgtLo,"XALW")>p_startWgt("PIGF")) ),      p_pigsReqLowWgt(porkFinWgtLo,"CRPR"));
*
  p_crprReq(RS,"PIGF",A,%yr%) $ ( (p_dataCopy(RS,"PIGF","LEVL",%yr%)*p_technFact(RS,"PIGF","LEVL",A))
                                $ (p_finalLiveWgt(RS,"PIGF",%yr_A%) GE %SwitchLiveWgt%)
                                $  p_finalLiveWgt(RS,"PIGF",%yr_A%) )
     = SUM(porkFinWgtHi $ ( (p_pigsReqHighWgt(porkFinWgtHi,"XALW")<p_finalLiveWgt(RS,"PIGF",%yr_A%))
                          $ (p_pigsReqHighWgt(porkFinWgtHi,"XALW")>p_startWgt("PIGF")) ),    p_pigsReqHighWgt(porkFinWgtHi,"CRPR"));
*
* --- unmotivated correction of Italian table from before 2007. Unclear if this is still needed, beneficial or harmful.

  p_crprReq(RS,"PIGF",A,%yr%) $ p_crprReq(RS,"PIGF",A,%yr%) = p_crprReq(RS,"PIGF",A,%yr%) * 1.15;
```

Departures from CAPRI: none.

<a id="e98"></a>
## p_meanLiveWgt (l. 1137)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/poultry.py`, `p_meanLiveWgt_HENS`: Laying hens: the mean live weight, 1.9 kg.

```gams
p_meanLiveWgt(RS,"HENS",%yr_A%) $ %p_condition%(RS,"HENS","LEVL",%yr_A%)  = 1.9;
```

Departures from CAPRI: none.

<a id="e99"></a>
## p_meanLiveWgt (l. 1137-1175)

CAPRI-MOD: `capri_mod/feed/equations/requirements/poultry.py`, `HENS_requirements`: Laying hens (per 1000 hens): the mean live weight 1.9 kg, the crude protein, the production days, the egg yield per day, the metabolisable energy for chicken, the dry matter, lysine and the minimum and maximum dry matter.

```gams
  p_meanLiveWgt(RS,"HENS",%yr_A%) $ %p_condition%(RS,"HENS","LEVL",%yr_A%)  = 1.9;

* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
  p_dataCopy(RS,"HENS",curRows,%yr%) $ p_dataCopy(RS,"HENS","LEVL",%yr%)
    = p_NutContManureKgM3("POULTRY",curRows) * p_meanLiveWgt(RS,"HENS",%yr_A%) * 365. * 1000.;
$endif

* --- ... and nitrogen
*         NOTE: This should equal:  p_animReq(RS,"HENS",A,"ENMC") / 11.1 * 0.14 ;
  p_crprReq(RS,"HENS",A,%yr%) $ (p_dataCopy(RS,"HENS","LEVL",%yr%)*p_technFact(RS,"HENS","LEVL",A))
    = ( 0.46 * p_meanLiveWgt(RS,"HENS",%yr_A%)**0.75 + 0.57 * (p_dataCopy(RS,"HENS","EGGS",%yr%)/57.)/365.)*365.*1000./11.1*0.14;
*
* --- next group of statements only needed for energy, dry matter etc, but not excretions
$iftheni %req% ==on

  p_animProdDays(RS,"HENS",%yr_A% %addtimedim%) $ p_technFact(RS,"HENS","LEVL",A) = 365;

*     -- average eggs weight (57 gr.)

  p_eggYield(RS,A) $ p_technFact(RS,"HENS","LEVL",A) = (p_dataCopy(RS,"HENS","EGGS",%yr%)*(p_technFact(RS,"HENS","EGGS",A)+1.) / 57.) / 365. ;
*
*     -- Requirement from Kirchgessner 7th ed, p. 453

  p_animReq(RS,"HENS",A,"ENNE" %addtimedim%) $ p_technFact(RS,"HENS","LEVL",A) = 0;
  p_animReq(RS,"HENS",A,"ENMC" %addtimedim%) $ p_technFact(RS,"HENS","LEVL",A)
     = (  0.46 * p_meanLiveWgt(RS,"HENS",%yr_A%)**0.75
*         - 1 MJ / 100 g eqq => 0.57 MJ / 57 g egg as assumed above
        + 0.57 * p_eggYield(RS,%yr_A%)  ) * 365. * 1000. ;
*
  p_animReq(RS,"HENS",A,"DRMA" %addtimedim%) $ p_technFact(RS,"HENS","LEVL",A) = p_animReq(RS,"HENS",A,"ENMC" %addtimedim%) / 12. ;
*
*     -- mg of lysine
  p_animReq(RS,"HENS",A,"LISI" %addtimedim%) $ p_technFact(RS,"HENS","LEVL",A) =
                    0.0095 * p_dataCopy(RS,"HENS","EGGS",%yr%)*(p_technFact(RS,"HENS","EGGS",A)+1.) + 60. * 1.9 ;
*
  p_animReq(RS,"HENS",A,"DRMN" %addtimedim%) $ p_technFact(RS,"HENS","LEVL",A) = p_animReq(RS,"HENS",A,"ENMC" %addtimedim%) / 15.0 ;
*
  p_animReq(RS,"HENS",A,"DRMX" %addtimedim%) $ p_technFact(RS,"HENS","LEVL",A) = p_animReq(RS,"HENS",A,"ENMC" %addtimedim%) /  8.0 ;
```

Departures from CAPRI: none.

<a id="e100"></a>
## p_dataCopy (l. 1139-1143)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/poultry.py`, `p_dataCopy_curRows_HENS`: Laying hens: P2O5 and K2O at the tail, per 1000 hens (CAPRI's unit of the activity).

```gams
* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
  p_dataCopy(RS,"HENS",curRows,%yr%) $ p_dataCopy(RS,"HENS","LEVL",%yr%)
    = p_NutContManureKgM3("POULTRY",curRows) * p_meanLiveWgt(RS,"HENS",%yr_A%) * 365. * 1000.;
$endif
```

Departures from CAPRI: none.

<a id="e101"></a>
## p_crprReq (l. 1145-1148)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/poultry.py`, `p_crprReq_HENS`: Laying hens: the crude-protein requirement, maintenance and the eggs (57 g each).

```gams
* --- ... and nitrogen
*         NOTE: This should equal:  p_animReq(RS,"HENS",A,"ENMC") / 11.1 * 0.14 ;
  p_crprReq(RS,"HENS",A,%yr%) $ (p_dataCopy(RS,"HENS","LEVL",%yr%)*p_technFact(RS,"HENS","LEVL",A))
    = ( 0.46 * p_meanLiveWgt(RS,"HENS",%yr_A%)**0.75 + 0.57 * (p_dataCopy(RS,"HENS","EGGS",%yr%)/57.)/365.)*365.*1000./11.1*0.14;
```

Departures from CAPRI: none.

<a id="e102"></a>
## p_meanLiveWgt (l. 1186-1194)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/poultry.py`, `p_meanLiveWgt_POUF`: Poultry fattening: the mean live weight, half the final weight (the meat over its share), at least 250 g.

```gams
  p_meanLiveWgt(RS,"POUF",%yr_A%) $ %p_condition%(RS,"POUF","LEVL",%yr_A%)
    = MAX(  p_dataCopy(RS,"POUF","POUM",%yr%)*0.001
$iftheni %req% ==on
          *(p_technFact(RS,"POUF","POUM",A)+1.)
$endif
*           average wgt = final wgt * 0.5, as iniital wgt is near zero
          / p_carcassShare("POUF") * 0.5,
*        ... but at least 250g
         0.25) ;
```

Departures from CAPRI: none.

<a id="e103"></a>
## p_meanLiveWgt (l. 1186-1239)

CAPRI-MOD: `capri_mod/feed/equations/requirements/poultry.py`, `POUF_requirements`: Poultry fattening (per 1000 places): the mean live weight (half the final weight, at least 250 g), the production days (the member state's, within CAPRI's limits), the crude protein, the dry matter, the metabolisable energy for chicken, lysine and the minimum and maximum dry matter.

```gams
  p_meanLiveWgt(RS,"POUF",%yr_A%) $ %p_condition%(RS,"POUF","LEVL",%yr_A%)
    = MAX(  p_dataCopy(RS,"POUF","POUM",%yr%)*0.001
$iftheni %req% ==on
          *(p_technFact(RS,"POUF","POUM",A)+1.)
$endif
*           average wgt = final wgt * 0.5, as iniital wgt is near zero
          / p_carcassShare("POUF") * 0.5,
*        ... but at least 250g
         0.25) ;
*
*        Max days are about 150 days (turkeys including some empty days), min days are about 30 days (broilers)
  p_animProdDays(RS,"POUF",%yr_A% %addtimedim%)  $ %p_condition%(RS,"POUF","LEVL",%yr_A%)
        = MIN(p_reqfcnlim("POUF","DAYS","up"),
              MAX(p_reqfcnlim("POUF","DAYS","lo"),
                  SUM(R_RAGG(RS,MS),p_dataCopy(MS,"POUF","DAYS",%yr%)))) ;
*
* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
  p_dataCopy(RS,"POUF",curRows,%yr%) $ p_dataCopy(RS,"POUF","LEVL",%yr%)
    = p_NutContManureKgM3("POULTRY",curRows) * p_animProdDays(RS,"POUF",%yr_A% %addtimedim%) * p_meanLiveWgt(RS,"POUF",%yr_A%) * 1000.;
$endif

* --- ... and nitrogen
*         NOTE: This should equal:  p_animReq(RS,"POUF",A,"DRMA") * (0.23 - 0.04 * MAX(0,p_meanLiveWgt(RS,"POUF",%yr_A%)-0.50) ) / 0.87;
  p_crprReq(RS,"POUF",A,%yr%) $ (p_dataCopy(RS,"POUF","LEVL",%yr%)*p_technFact(RS,"POUF","LEVL",A))
*         dry matter need according to paper 97-12
*         (matches rule of thumb that intake is about twice the final weight)
    =  (1.6463 * ((p_meanLiveWgt(RS,"POUF",%yr_A%)*2.0)**1.3023) * 0.87 * 1000)
*          ... which are finally linked to CRPR:
*              starting with a CRPR content of 23 % for 500 gr weighting chicks, dropping to 19% for 1.9 kg final weight
*             (replaces the assumption of 19% from paper 97-12)
     * (0.23 - 0.04 * MAX(0,p_meanLiveWgt(RS,"POUF",%yr_A%)-0.50) ) / 0.87;
*
*
* --- next group of statements only needed for energy, dry matter etc, but not excretions
$iftheni %req% ==on
*
*     -- dry matter need according to paper 97-12
*        (matches rule of thumb that intake is about twice the final weight)
*
  p_animReq(RS,"POUF",A,"DRMA" %addtimedim%) $ p_technFact(RS,"POUF","LEVL",A)
    = 1.6463 * ((p_meanLiveWgt(RS,"POUF",%yr_A%)*2.0)**1.3023) * 0.87 * 1000;
*
*      -- assume that the energy need is covered with a mix of 80% wheat and 20% soy cake
*         (replaces the assumption of 19% from paper 97-12)
  p_animReq(RS,"POUF",A,"ENNE" %addtimedim%) $ p_technFact(RS,"POUF","LEVL",A) = 0;
*
  p_animReq(RS,"POUF",A,"ENMC" %addtimedim%) $ p_technFact(RS,"POUF","LEVL",A)  = p_animReq(RS,"POUF",A,"DRMA" %addtimedim%)/0.89 * 12.392;
*
  p_animReq(RS,"POUF",A,"LISI" %addtimedim%) $ p_technFact(RS,"POUF","LEVL",A)  = p_crprReq(RS,"POUF",A,%yr%) * 0.011 ;
*
  p_animReq(RS,"POUF",A,"DRMN" %addtimedim%) $ p_technFact(RS,"POUF","LEVL",A)  = p_animReq(RS,"POUF",A,"DRMA" %addtimedim%) * 0.8;
*
  p_animReq(RS,"POUF",A,"DRMX" %addtimedim%) $ p_technFact(RS,"POUF","LEVL",A)  = p_animReq(RS,"POUF",A,"DRMA" %addtimedim%) * 1.2 ;
```

Departures from CAPRI: none.

<a id="e104"></a>
## p_animProdDays (l. 1196-1200)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/poultry.py`, `p_animProdDays_POUF`: Poultry fattening: the process days, the member state's, within CAPRI's limits.

```gams
*        Max days are about 150 days (turkeys including some empty days), min days are about 30 days (broilers)
  p_animProdDays(RS,"POUF",%yr_A% %addtimedim%)  $ %p_condition%(RS,"POUF","LEVL",%yr_A%)
        = MIN(p_reqfcnlim("POUF","DAYS","up"),
              MAX(p_reqfcnlim("POUF","DAYS","lo"),
                  SUM(R_RAGG(RS,MS),p_dataCopy(MS,"POUF","DAYS",%yr%)))) ;
```

Departures from CAPRI: none.

<a id="e105"></a>
## p_dataCopy (l. 1202-1206)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/poultry.py`, `p_dataCopy_curRows_POUF`: Poultry fattening: P2O5 and K2O at the tail, per 1000 places.

```gams
* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
  p_dataCopy(RS,"POUF",curRows,%yr%) $ p_dataCopy(RS,"POUF","LEVL",%yr%)
    = p_NutContManureKgM3("POULTRY",curRows) * p_animProdDays(RS,"POUF",%yr_A% %addtimedim%) * p_meanLiveWgt(RS,"POUF",%yr_A%) * 1000.;
$endif
```

Departures from CAPRI: none.

<a id="e106"></a>
## p_crprReq (l. 1208-1217)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/poultry.py`, `p_crprReq_POUF`: Poultry fattening: the crude-protein requirement, the dry matter intake of the fattening times a crude-protein content from 23% (500 g chicks) down to 19% (1.9 kg).

```gams
* --- ... and nitrogen
*         NOTE: This should equal:  p_animReq(RS,"POUF",A,"DRMA") * (0.23 - 0.04 * MAX(0,p_meanLiveWgt(RS,"POUF",%yr_A%)-0.50) ) / 0.87;
  p_crprReq(RS,"POUF",A,%yr%) $ (p_dataCopy(RS,"POUF","LEVL",%yr%)*p_technFact(RS,"POUF","LEVL",A))
*         dry matter need according to paper 97-12
*         (matches rule of thumb that intake is about twice the final weight)
    =  (1.6463 * ((p_meanLiveWgt(RS,"POUF",%yr_A%)*2.0)**1.3023) * 0.87 * 1000)
*          ... which are finally linked to CRPR:
*              starting with a CRPR content of 23 % for 500 gr weighting chicks, dropping to 19% for 1.9 kg final weight
*             (replaces the assumption of 19% from paper 97-12)
     * (0.23 - 0.04 * MAX(0,p_meanLiveWgt(RS,"POUF",%yr_A%)-0.50) ) / 0.87;
```

Departures from CAPRI: none.

<a id="e107"></a>
## p_sharGoatHerd (l. 1250-1255)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/sheep_goats.py`, `p_sharGoatHerd`: Sheep and goats for milk: the goats' share of the member state's sheep and goat herds (10% where unknown).

```gams
p_sharGoatHerd(RS,%yr%) $ p_dataCopy(RS,"SHGM","LEVL",%yr%)
  = SUM(R_RAGG(RS,MS), p_dataCopy(MS,"GOAT","HERD",%yr%)
                     /(p_dataCopy(MS,"GOAT","HERD",%yr%)+p_dataCopy(MS,"SHEP","HERD",%yr%)))
       $      SUM(R_RAGG(RS,MS), p_dataCopy(MS,"GOAT","HERD",%yr%)+p_dataCopy(MS,"SHEP","HERD",%yr%))
   +0.1
       $ (NOT SUM(R_RAGG(RS,MS), p_dataCopy(MS,"GOAT","HERD",%yr%)+p_dataCopy(MS,"SHEP","HERD",%yr%)));
```

Departures from CAPRI: none.

<a id="e108"></a>
## p_sharGoatHerd (l. 1250-1272)

CAPRI-MOD: `capri_mod/feed/equations/requirements/sheep_goats.py`, `SHGM_growth`: Sheep and goats for milk: the goats' share of the member state's herds, the ewes', goats' and the activity's mean live weights, and the milk per milking day.

```gams
  p_sharGoatHerd(RS,%yr%) $ p_dataCopy(RS,"SHGM","LEVL",%yr%)
    = SUM(R_RAGG(RS,MS), p_dataCopy(MS,"GOAT","HERD",%yr%)
                       /(p_dataCopy(MS,"GOAT","HERD",%yr%)+p_dataCopy(MS,"SHEP","HERD",%yr%)))
         $      SUM(R_RAGG(RS,MS), p_dataCopy(MS,"GOAT","HERD",%yr%)+p_dataCopy(MS,"SHEP","HERD",%yr%))
     +0.1
         $ (NOT SUM(R_RAGG(RS,MS), p_dataCopy(MS,"GOAT","HERD",%yr%)+p_dataCopy(MS,"SHEP","HERD",%yr%)));
*
* --- average live weights and milk yields
*
  p_meanLiveWgt(RS,"EWES",%yr_A%)  $ %p_condition%(RS,"SHGM","LEVL",%yr_A%) = 55. ;
  p_meanLiveWgt(RS,"GOAT",%yr_A%)  $ %p_condition%(RS,"SHGM","LEVL",%yr_A%) = 60. ;
*
  p_meanLiveWgt(RS,"SHGM",%yr_A%)  $ %p_condition%(RS,"SHGM","LEVL",%yr_A%)
    = p_meanLiveWgt(RS,"EWES",%yr_A%) * (1-p_sharGoatHerd(RS,%yr%))
     +p_meanLiveWgt(RS,"GOAT",%yr_A%) * p_sharGoatHerd(RS,%yr%) ;
*
*  --- ewes milk production period is ususally 140 - 220 days. Assumed average: 170 days

   p_milkPerDay(RS,"SHGM",%yr_A% %addtimedim%)  $ %p_condition%(RS,"SHGM","LEVL",%yr_A%) =
$ifi %req% ==on (p_technFact(RS,"SHGM","SGMI",A)+1.) *
                 p_dataCopy(RS,"SHGM","SGMI",%yr%) / 170. +
$ifi %req% ==on (p_technFact(RS,"SHGM","SGMF",A)+1.) *
                 p_dataCopy(RS,"SHGM","SGMF",%yr%) / 170.;
```

Departures from CAPRI: none.

<a id="e109"></a>
## p_meanLiveWgt (l. 1259-1264)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/sheep_goats.py`, `p_meanLiveWgt_SHGM`: Sheep and goats for milk: the ewes' (55 kg) and goats' (60 kg) mean live weights, and the activity's, weighted by the goats' share.

```gams
  p_meanLiveWgt(RS,"EWES",%yr_A%)  $ %p_condition%(RS,"SHGM","LEVL",%yr_A%) = 55. ;
  p_meanLiveWgt(RS,"GOAT",%yr_A%)  $ %p_condition%(RS,"SHGM","LEVL",%yr_A%) = 60. ;
*
  p_meanLiveWgt(RS,"SHGM",%yr_A%)  $ %p_condition%(RS,"SHGM","LEVL",%yr_A%)
    = p_meanLiveWgt(RS,"EWES",%yr_A%) * (1-p_sharGoatHerd(RS,%yr%))
     +p_meanLiveWgt(RS,"GOAT",%yr_A%) * p_sharGoatHerd(RS,%yr%) ;
```

Departures from CAPRI: none.

<a id="e110"></a>
## p_milkPerDay (l. 1268-1272)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/sheep_goats.py`, `p_milkPerDay_SHGM`: Sheep and goats for milk: the milk per milking day (170 days), sold and fed.

```gams
   p_milkPerDay(RS,"SHGM",%yr_A% %addtimedim%)  $ %p_condition%(RS,"SHGM","LEVL",%yr_A%) =
$ifi %req% ==on (p_technFact(RS,"SHGM","SGMI",A)+1.) *
                 p_dataCopy(RS,"SHGM","SGMI",%yr%) / 170. +
$ifi %req% ==on (p_technFact(RS,"SHGM","SGMF",A)+1.) *
                 p_dataCopy(RS,"SHGM","SGMF",%yr%) / 170.;
```

Departures from CAPRI: none.

<a id="e111"></a>
## p_dataCopy (l. 1274-1278)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/sheep_goats.py`, `p_dataCopy_curRows_SHGM`: Sheep and goats for milk: P2O5 and K2O at the tail, the cattle manure per kg of live weight and day.

```gams
* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
  p_dataCopy(RS,"SHGM",curRows,%yr%) $ p_dataCopy(RS,"SHGM","LEVL",%yr%)
    = p_NutContManureKgM3("CATTLE",curRows) * 365. * p_meanLiveWgt(RS,"SHGM",%yr_A%);
$endif
```

Departures from CAPRI: none.

<a id="e112"></a>
## p_crprReq (l. 1283-1289)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/sheep_goats.py`, `p_crprReq_EWES`: Sheep and goats for milk: the ewes' crude-protein requirement, maintenance (135 days), milking (170 days) and the last mating period (60 days, g).

```gams
  p_crprReq(RS,"EWES",A,%yr%) $ (p_dataCopy(RS,"SHGM","LEVL",%yr%)*p_technFact(RS,"SHGM","LEVL",A))
*     -- for maintenance
    =   ( 0.026 + 0.0014 * p_meanLiveWgt(RS,"EWES",%yr_A%)) * 135.
*     -- for milk production
      + ( 0.0634 + 0.0012 * p_meanLiveWgt(RS,"EWES",%yr_A%) + 0.0895 * p_milkPerDay(RS,"SHGM",%yr_A% %addtimedim%)) * 170.
*     -- for last mating period
      + ( ( 2.22 * p_meanLiveWgt(RS,"EWES",%yr_A%) - 19.88) * 1.35 ) * 60. / 1000. ;
```

Departures from CAPRI: none.

<a id="e113"></a>
## p_crprReq (l. 1283-1304)

CAPRI-MOD: `capri_mod/feed/equations/requirements/sheep_goats.py`, `SHGM_crude_protein`: Sheep and goats for milk: the ewes' and goats' crude-protein requirements (maintenance, milking, the last mating period) and the activity's, by the goats' share.

```gams
  p_crprReq(RS,"EWES",A,%yr%) $ (p_dataCopy(RS,"SHGM","LEVL",%yr%)*p_technFact(RS,"SHGM","LEVL",A))
*     -- for maintenance
    =   ( 0.026 + 0.0014 * p_meanLiveWgt(RS,"EWES",%yr_A%)) * 135.
*     -- for milk production
      + ( 0.0634 + 0.0012 * p_meanLiveWgt(RS,"EWES",%yr_A%) + 0.0895 * p_milkPerDay(RS,"SHGM",%yr_A% %addtimedim%)) * 170.
*     -- for last mating period
      + ( ( 2.22 * p_meanLiveWgt(RS,"EWES",%yr_A%) - 19.88) * 1.35 ) * 60. / 1000. ;
*

  p_crprReq(RS,"GOAT",A,%yr%) $ (p_dataCopy(RS,"SHGM","LEVL",%yr%)*p_technFact(RS,"SHGM","LEVL",A))
*     -- for maintenance
*        NOTE: the maintenance component of phases (1) + (2) is aggregated for GOAT: 135+170=305 days
    = ( ( 12.66 + 0.8 * p_meanLiveWgt(RS,"GOAT",%yr_A%)) * 305.
*     -- for milk production
      + ( 61. * p_milkPerDay(RS,"SHGM",%yr_A% %addtimedim%)) * 170.
*     -- for last mating period
      + ( 1.425 * p_meanLiveWgt(RS,"GOAT",%yr_A%) + 14.666) * 60. ) / 1000. ;
*
  p_crprReq(RS,"SHGM",A,%yr%) $ p_dataCopy(RS,"SHGM","LEVL",%yr%)
    =   (  p_crprReq(RS,"GOAT",A,%yr%) * p_sharGoatHerd(RS,%yr%)
         + p_crprReq(RS,"EWES",A,%yr%) * (1-p_sharGoatHerd(RS,%yr%)))
                                ;
```

Departures from CAPRI: none.

<a id="e114"></a>
## p_crprReq (l. 1292-1299)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/sheep_goats.py`, `p_crprReq_GOAT`: Sheep and goats for milk: the goats' crude-protein requirement (g, over 1000).

```gams
  p_crprReq(RS,"GOAT",A,%yr%) $ (p_dataCopy(RS,"SHGM","LEVL",%yr%)*p_technFact(RS,"SHGM","LEVL",A))
*     -- for maintenance
*        NOTE: the maintenance component of phases (1) + (2) is aggregated for GOAT: 135+170=305 days
    = ( ( 12.66 + 0.8 * p_meanLiveWgt(RS,"GOAT",%yr_A%)) * 305.
*     -- for milk production
      + ( 61. * p_milkPerDay(RS,"SHGM",%yr_A% %addtimedim%)) * 170.
*     -- for last mating period
      + ( 1.425 * p_meanLiveWgt(RS,"GOAT",%yr_A%) + 14.666) * 60. ) / 1000. ;
```

Departures from CAPRI: none.

<a id="e115"></a>
## p_crprReq (l. 1301-1304)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/sheep_goats.py`, `p_crprReq_SHGM`: Sheep and goats for milk: the activity's crude-protein requirement, the goats' and ewes' by the goats' share.

```gams
p_crprReq(RS,"SHGM",A,%yr%) $ p_dataCopy(RS,"SHGM","LEVL",%yr%)
  =   (  p_crprReq(RS,"GOAT",A,%yr%) * p_sharGoatHerd(RS,%yr%)
       + p_crprReq(RS,"EWES",A,%yr%) * (1-p_sharGoatHerd(RS,%yr%)))
                              ;
```

Departures from CAPRI: none (over CAPRI's technologies with an ewe's or goat's requirement).

<a id="e116"></a>
## p_animProdDays (l. 1310-1396)

CAPRI-MOD: `capri_mod/feed/equations/requirements/sheep_goats.py`, `SHGM_requirements`: Sheep and goats for milk: the production days (365); the ewes' and goats' net energy for maintenance, activity (MITERRA's housing days) and lactation, their totals and minimum dry matter; the activity's by the goats' share; its maximum dry matter and intake capacity; the ewes' and goats' entries erased.

```gams
            p_animProdDays(RS,"SHGM",%yr_A% %addtimedim%) $ p_technFact(RS,"SHGM","LEVL",A) = 365;
*
*
*           --- requirements for ewes

*               -- net energy for maintenance (from IPCC: NEm=Cfi*(Weight)**0.75, IPCC 2006)
*                  NOTE (pw121011) This was mistakenly deleted in the old trunk at some point and also neglected in the new trunk!
            p_animReq(RS,"EWES",A,"NEM" %addtimedim%)  $ p_technFact(RS,"SHGM","LEVL",A)
              =  ( p_meanLiveWgt(RS,"EWES",%yr_A%)**0.75 * 0.217) * p_animProdDays(RS,"SHGM",%yr_A% %addtimedim%);

*               -- net energy for activity (from IPCC: NEa, Ca: Stall/Pasture,
*                  shares from N2O Manure Management Miterra, IPCC 2006)
            p_animReq(RS,"EWES",A,"NEA" %addtimedim%)  $ p_technFact(RS,"SHGM","LEVL",A)
              =  p_meanLiveWgt(RS,"EWES",%yr_A%) * p_animProdDays(RS,"SHGM",%yr_A% %addtimedim%)
               *   ( (365-p_rcEmissions(RS,"SHEGOA","HD"))* 0.0107
                    + p_rcEmissions(RS,"SHEGOA","HD") * 0.009)/365;

*               -- net energy for lactation (from IPCC: NEl, EVmilk=4.6 MJ/kg) multiplied with milk production days (=170)

            p_animReq(RS,"EWES",A,"NEL" %addtimedim%) $ p_technFact(RS,"SHGM","LEVL",A) =  ( 4.6 * p_milkPerDay(RS,"SHGM",%yr_A% %addtimedim%)) * 170.;
*
            p_animReq(RS,"EWES",A,"ENNE" %addtimedim%) $ p_technFact(RS,"SHGM","LEVL",A) = SUM(SUBENE, p_animReq(RS,"EWES",A,SUBENE %addtimedim%));
*
*               -- DRMN is added up from 3 phases: (1) only maintenance = 135 days (2) milking = 170 days (3) final mating = 60 days

            p_animReq(RS,"EWES",A,"DRMN" %addtimedim%) $ p_technFact(RS,"SHGM","LEVL",A)
*                  - for maintenance
              = ( ( ( 0.36 + 0.023 * p_meanLiveWgt(RS,"EWES",%yr_A%)) * 135.
*                  - for milk production
                + ( 1.112 + 0.0187 * p_meanLiveWgt(RS,"EWES",%yr_A%) + 0.279 * p_milkPerDay(RS,"SHGM",%yr_A% %addtimedim%)) * 170.
*                  - for last mating period
                + ( 0.0268 * p_meanLiveWgt(RS,"EWES",%yr_A%) - 0.24) * 60. ) );
*
*
*           --- requirements for goats
*
*               -- net energy for maintenance (from IPCC: NEm=Cfi*(Weight)**0.75, IPCC 2006)

            p_animReq(RS,"GOAT",A,"NEM" %addtimedim%) $ p_technFact(RS,"SHGM","LEVL",A)
              = ( p_meanLiveWgt(RS,"GOAT",%yr_A%)**0.75 * 0.217) * p_animProdDays(RS,"SHGM",%yr_A% %addtimedim%);

*               -- net energy for activity (from IPCC: NEa, Ca: Stall/Pasture, shares from N2O Manure Management Miterra, IPCC 2006)

            p_animReq(RS,"GOAT",A,"NEA" %addtimedim%)  $ p_technFact(RS,"SHGM","LEVL",A)
               =  p_meanLiveWgt(RS,"GOAT",%yr_A%) * p_animProdDays(RS,"SHGM",%yr_A% %addtimedim%)
                * (  (365-p_rcEmissions(RS,"SHEGOA","HD"))* 0.0107
                   + p_rcEmissions(RS,"SHEGOA","HD") * 0.009)/365;

*               -- net energy for lactation (from IPCC: NEl, EVmilk=4.6 MJ/kg) multiplied with milk production days (=170)

            p_animReq(RS,"GOAT",A,"NEL" %addtimedim%) $ p_technFact(RS,"SHGM","LEVL",A) =  ( 4.6 * p_milkPerDay(RS,"SHGM",%yr_A% %addtimedim%)) * 170.;
*
            p_animReq(RS,"GOAT",A,"ENNE" %addtimedim%) $ p_technFact(RS,"SHGM","LEVL",A) = SUM(SUBENE,p_animReq(RS,"GOAT",A,SUBENE %addtimedim%));
*
*               -- DRMN is added up from 3 phases: (1) only maintenance = 135 days (2) milking = 170 days (3) final mating = 60 days
*                  NOTE: the maintenance component of phases (1) + (2) is aggregated: 135+170=305 days
*
            p_animReq(RS,"GOAT",A,"DRMN" %addtimedim%) $ p_technFact(RS,"SHGM","LEVL",A)
*                  - for maintenance
               = ( ( ( 0.55 + 0.013 * p_meanLiveWgt(RS,"GOAT",%yr_A%)) * 305.
*                  - for milk production
                  +  0.3 * p_milkPerDay(RS,"SHGM",%yr_A% %addtimedim%) * 170.
*                  - for last mating period
                  + ( 0.0122 * p_meanLiveWgt(RS,"GOAT",%yr_A%) + 0.5316) * 60. ) );
*
*
*           --- aggregation to SHGM
*
            p_animReq(RS,"SHGM",A,REQSC %addtimedim%)   $ p_technFact(RS,"SHGM","LEVL",A)
              = ( p_animReq(RS,"GOAT",A,REQSC %addtimedim%) * p_sharGoatHerd(RS,%yr%)
               +  p_animReq(RS,"EWES",A,REQSC %addtimedim%) * (1-p_sharGoatHerd(RS,%yr%)));
*
            p_animReq(RS,"SHGM",A,SUBENE %addtimedim%)  $ p_technFact(RS,"SHGM","LEVL",A)
              = ( p_animReq(RS,"GOAT",A,SUBENE %addtimedim%) * p_sharGoatHerd(RS,%yr%)
               +  p_animReq(RS,"EWES",A,SUBENE %addtimedim%) * (1-p_sharGoatHerd(RS,%yr%)));


            p_animReq(RS,"SHGM",A,"ENNE" %addtimedim%) $ p_technFact(RS,"SHGM","LEVL",A) = 0;
            p_animReq(RS,"SHGM",A,"ENNE" %addtimedim%) $ p_technFact(RS,"SHGM","LEVL",A) = SUM(SUBENE, p_animReq(RS,"SHGM",A,SUBENE %addtimedim%));
*
            p_animReq(RS,"SHGM",A,"DRMX" %addtimedim%) $ p_technFact(RS,"SHGM","LEVL",A) = p_animReq(RS,"SHGM",A,"DRMN" %addtimedim%) * 1.5;
            p_animReq(RS,"SHGM",A,"FISM" %addtimedim%) $ p_technFact(RS,"SHGM","LEVL",A) = ( 120. * p_meanLiveWgt(RS,"SHGM",%yr_A%) ** 0.75 ) / 1000. * 365.;
*
            p_animReq(RS,"GOAT",A,REQSC %addtimedim%)  = 0;
            p_animReq(RS,"GOAT",A,SUBENE %addtimedim%) = 0;
            p_animReq(RS,"EWES",A,REQSC %addtimedim%)  = 0;
            p_animReq(RS,"EWES",A,SUBENE %addtimedim%) = 0;
```

Departures from CAPRI: none.

<a id="e117"></a>
## p_dailyWgtIncrease (l. 1407-1410)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/sheep_goats.py`, `p_dailyWgtIncrease_SHGF`: Sheep and goats fattening: the daily gain (g), the member state's, within CAPRI's limits.

```gams
p_dailyWgtIncrease(RS,"SHGF",%yr_A%)  $ %p_condition%(RS,"SHGF","LEVL",%yr_A%)
  = MIN(p_reqfcnlim("SHGF","DAILY","up"),
        MAX(p_reqfcnlim("SHGF","DAILY","lo"),
            SUM(R_RAGG(RS,MS),p_dataCopy(MS,"SHGF","DAILY",%yr%)))) ;
```

Departures from CAPRI: none.

<a id="e118"></a>
## p_dailyWgtIncrease (l. 1407-1465)

CAPRI-MOD: `capri_mod/feed/equations/requirements/sheep_goats.py`, `SHGF_requirements`: Sheep and goats fattening: the daily gain (g, the member state's within CAPRI's limits), the fattening days, the mean live weight, the crude protein, the energy (from metabolisable energy for ruminants), the minimum and maximum dry matter, the intake capacity and the production days.

```gams
  p_dailyWgtIncrease(RS,"SHGF",%yr_A%)  $ %p_condition%(RS,"SHGF","LEVL",%yr_A%)
    = MIN(p_reqfcnlim("SHGF","DAILY","up"),
          MAX(p_reqfcnlim("SHGF","DAILY","lo"),
              SUM(R_RAGG(RS,MS),p_dataCopy(MS,"SHGF","DAILY",%yr%)))) ;

* --- fattening period

  p_fatngDays(RS,"SHGF",%yr_A%)  $ %p_condition%(RS,"SHGF","LEVL",%yr_A%)
    = MIN(365. , MAX(10. ,( p_dataCopy(RS,"SHGF","SGMT",%yr%)/ p_carcassShare("SHGF") )
                         /(p_dailyWgtIncrease(RS,"SHGF",%yr_A%)/1000.))) ;

* --- average live weight

  p_meanLiveWgt(RS,"SHGF",%yr_A%)  $ %p_condition%(RS,"SHGF","LEVL",%yr_A%)
*    Bounds as in coco1_anim:
    = MAX(8.,MIN(25.,p_dataCopy(RS,"SHGF","SGMT",%yr%)))/p_carcassShare("SHGF")/2.;
*
*
* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
  p_dataCopy(RS,"SHGF",curRows,%yr%) $ p_dataCopy(RS,"SHGF","LEVL",%yr%)
    = p_NutContManureKgM3("CATTLE",curRows) * p_fatngDays(RS,"SHGF",%yr_A%) * p_meanLiveWgt(RS,"SHGF",%yr_A%);
$endif

* --- ... and nitrogen (copied below to CRPR if needed)
*
  p_crprReq(RS,"SHGF",A,%yr%) $ (p_dataCopy(RS,"SHGF","LEVL",%yr%)*p_technFact(RS,"SHGF","LEVL",A))
    = ( ( 21.778 + 0.33 * p_meanLiveWgt(RS,"SHGF",%yr_A%) + 0.258 * p_dailyWgtIncrease(RS,"SHGF",%yr_A%))
       * 1.35 * p_fatngDays(RS,"SHGF",%yr_A%)) / 1000.;
*
*
* --- next group of statements only needed for energy, dry matter etc, but not excretions
$iftheni.req15 %req% ==on
*
*            From http://www.gumpenstein.at/viehwirt/sachver.pdf, 040106 where it is clearly indicated that this is ME
*            (gives higher requirement than the version commented out below), converted from ME into net energy lactation
*
            p_animReq(RS,"SHGF",A,"ENNE" %addtimedim%) $ p_technFact(RS,"SHGF","LEVL",A) = 0;
            p_animReq(RS,"SHGF",A,"ENNE" %addtimedim%)  $ p_technFact(RS,"SHGF","LEVL",A)
                 = (0.1596 * p_meanLiveWgt(RS,"SHGF",%yr_A%) + 0.0303 * p_dailyWgtIncrease(RS,"SHGF",%yr_A%) - 0.56)
*                -- Assume 20% is from sucked SGMI:
                  * (1.- 0.2) * p_fatngDays(RS,"SHGF",%yr_A%) * p_convFactEnergyUnitsToEnne("ENMR");

            p_animReq(RS,"SHGF",A,"DRMN" %addtimedim%) $ p_technFact(RS,"SHGF","LEVL",A)
              = (0.038286 * p_meanLiveWgt(RS,"SHGF",%yr_A%) + 0.06381) * p_fatngDays(RS,"SHGF",%yr_A%) ;
*
            p_animReq(RS,"SHGF",A,"DRMX" %addtimedim%) $ p_technFact(RS,"SHGF","LEVL",A)
              = p_animReq(RS,"SHGF",A,"DRMN" %addtimedim%) * 1.5;
*
            p_animReq(RS,"SHGF",A,"FISF" %addtimedim%) $ p_technFact(RS,"SHGF","LEVL",A)
              = ( 75. * p_meanLiveWgt(RS,"SHGF",%yr_A%)** 0.75 ) / 1000. * p_fatngDays(RS,"SHGF",%yr_A%);
*
*
*               -- total production days for conversion of requirements into daily values (usually includes some empty days due to seasonality):
*                  NOTE: Imposing additional wide constraints here is just a consistency check. Usually the bounds are set tighter in coco1_anim.
            p_animProdDays(RS,"SHGF",%yr_A% %addtimedim%) $ p_technFact(RS,"SHGF","LEVL",A)
              = MIN(p_reqfcnlim("SHGF","DAYS","up"),
                    MAX(p_reqfcnlim("SHGF","DAYS","lo"),
                        SUM(R_RAGG(RS,MS),p_dataCopy(MS,"SHGF","DAYS",%yr%)))) ;
```

Departures from CAPRI: none.

<a id="e119"></a>
## p_fatngDays (l. 1414-1416)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/sheep_goats.py`, `p_fatngDays_SHGF`: Sheep and goats fattening: the fattening days, the final live weight (the carcass over its share) at the daily gain, between 10 and 365.

```gams
p_fatngDays(RS,"SHGF",%yr_A%)  $ %p_condition%(RS,"SHGF","LEVL",%yr_A%)
  = MIN(365. , MAX(10. ,( p_dataCopy(RS,"SHGF","SGMT",%yr%)/ p_carcassShare("SHGF") )
                       /(p_dailyWgtIncrease(RS,"SHGF",%yr_A%)/1000.))) ;
```

Departures from CAPRI: none.

<a id="e120"></a>
## p_meanLiveWgt (l. 1420-1422)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/sheep_goats.py`, `p_meanLiveWgt_SHGF`: Sheep and goats fattening: the mean live weight, half the final weight (carcass between 8 and 25 kg).

```gams
  p_meanLiveWgt(RS,"SHGF",%yr_A%)  $ %p_condition%(RS,"SHGF","LEVL",%yr_A%)
*    Bounds as in coco1_anim:
    = MAX(8.,MIN(25.,p_dataCopy(RS,"SHGF","SGMT",%yr%)))/p_carcassShare("SHGF")/2.;
```

Departures from CAPRI: none.

<a id="e121"></a>
## p_dataCopy (l. 1425-1429)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/sheep_goats.py`, `p_dataCopy_curRows_SHGF`: Sheep and goats fattening: P2O5 and K2O at the tail.

```gams
* --- Excretions of potassium and phosphorus...
$iftheni not %req% ==on
  p_dataCopy(RS,"SHGF",curRows,%yr%) $ p_dataCopy(RS,"SHGF","LEVL",%yr%)
    = p_NutContManureKgM3("CATTLE",curRows) * p_fatngDays(RS,"SHGF",%yr_A%) * p_meanLiveWgt(RS,"SHGF",%yr_A%);
$endif
```

Departures from CAPRI: none.

<a id="e122"></a>
## p_crprReq (l. 1433-1435)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/sheep_goats.py`, `p_crprReq_SHGF`: Sheep and goats fattening: the crude-protein requirement (g, over 1000).

```gams
p_crprReq(RS,"SHGF",A,%yr%) $ (p_dataCopy(RS,"SHGF","LEVL",%yr%)*p_technFact(RS,"SHGF","LEVL",A))
  = ( ( 21.778 + 0.33 * p_meanLiveWgt(RS,"SHGF",%yr_A%) + 0.258 * p_dailyWgtIncrease(RS,"SHGF",%yr_A%))
     * 1.35 * p_fatngDays(RS,"SHGF",%yr_A%)) / 1000.;
```

Departures from CAPRI: none.

<a id="e123"></a>
## DATA (l. 1472)

CAPRI-MOD: `capri_mod/feed/equations/requirements/sheep_goats.py`, `DATA_OANI_FOUT`: Other animals: no manure output.

```gams
DATA(RS,"OANI",FOUT,%yr%) = 0;
```

Departures from CAPRI: none.

<a id="e124"></a>
## p_animReq (l. 1482)

CAPRI-MOD: `capri_mod/feed/equations/requirements/requirement_rows.py`, `p_animReq_CRPR`: The crude-protein requirement copied from p_crprReq, where the technology has a herd.

```gams
p_animReq(RS,AACT,A,"CRPR" %addtimedim%) $ (DATA(RS,AACT,"LEVL",%yr%)*p_technFact(RS,AACT,"LEVL",A)) = p_crprReq(RS,AACT,A,%yr%);
```

Departures from CAPRI: none.

<a id="e125"></a>
## p_animReq (l. 1486)

CAPRI-MOD: `capri_mod/feed/equations/requirements/requirement_rows.py`, `p_animReq_erase`: The requirements erased where the technology has no herd.

```gams
p_animReq(RS,AACT,A,REQSR %addtimedim%) $ ( (DATA(RS,AACT,"LEVL",%yr%)*p_technFact(RS,AACT,"LEVL",A)) EQ 0.) = 0.0;
```

Departures from CAPRI: none.

<a id="e126"></a>
## p_animReq (l. 1491-1501)

CAPRI-MOD: `capri_mod/feed/equations/requirements/requirement_rows.py`, `p_animReq_signs`: The maximum requirements with their sign turned (minimum constraints in the supply model), the long fibre from the digestible fibre, and the maximum dry matter at least 1.2 times the minimum.

```gams
            p_animReq(RS,AACT,A,"DRMX" %addtimedim%) = - p_animReq(RS,AACT,A,"DRMX" %addtimedim%);
            p_animReq(RS,AACT,A,"FICT" %addtimedim%) = - p_animReq(RS,AACT,A,"FICT" %addtimedim%);
            p_animReq(RS,AACT,A,"FICO" %addtimedim%) = - p_animReq(RS,AACT,A,"FICO" %addtimedim%);
            p_animReq(RS,AACT,A,"FISM" %addtimedim%) = - p_animReq(RS,AACT,A,"FISM" %addtimedim%);
            p_animReq(RS,AACT,A,"FISF" %addtimedim%) = - p_animReq(RS,AACT,A,"FISF" %addtimedim%);

*           --- long fiber needs derived from FIDI (see paper 97/12, p. 17)
            p_animReq(RS,AACT,A,"FILG" %addtimedim%)  = p_animReq(RS,AACT,A,"FIDI" %addtimedim%)/3.;
*
            p_animReq(RS,AACT,A,"DRMX" %addtimedim%) $ p_animReq(RS,AACT,A,"DRMN" %addtimedim%)
              = -MAX(ABS(p_animReq(RS,AACT,A,"DRMX" %addtimedim%)),ABS(p_animReq(RS,AACT,A,"DRMN" %addtimedim%))* 1.2);
```

Departures from CAPRI: none.

<a id="e127"></a>
## p_animReq (l. 1506-1507)

CAPRI-MOD: `capri_mod/feed/equations/requirements/requirement_rows.py`, `p_animReq_ENNE`: Every energy requirement rebased to net energy for lactation (ENNE), where the technology has a herd.

```gams
p_animReq(RS,AACT,A,"ENNE" %addtimedim%) $ (DATA(RS,AACT,"LEVL",%yr%)*p_technFact(RS,AACT,"LEVL",A))
  =  SUM(REQSE, p_animReq(RS,AACT,A,REQSE %addtimedim%) * p_convFactEnergyUnitsToEnne(REQSE) );
```

Departures from CAPRI: none.

<a id="e128"></a>
## p_animReq (l. 1520-1529)

CAPRI-MOD: `capri_mod/feed/equations/requirements/requirement_rows.py`, `p_animReq_per_day`: The requirements per day instead of per head; the feeds' entries set to 1; the requirements erased where the technology has no share.

```gams
            p_animReq(RS,AACT,A,REQSR %addtimedim%)  $ p_animProdDays(RS,AACT,%yr_A% %addtimedim%) = p_animReq(RS,AACT,A,REQSR %addtimedim%)/p_animProdDays(RS,AACT,%yr_A% %addtimedim%);
            p_animReq(RS,AACT,A,SUBENE %addtimedim%) $ p_animProdDays(RS,AACT,%yr_A% %addtimedim%) = p_animReq(RS,AACT,A,SUBENE %addtimedim%)/p_animProdDays(RS,AACT,%yr_A% %addtimedim%);

            p_animReq(RS,AACT,A,"Test" %addtimedim%) $ p_animProdDays(RS,AACT,%yr_A% %addtimedim%) = p_animReq(RS,AACT,A,"Test" %addtimedim%) / p_animProdDays(RS,AACT,%yr_A% %addtimedim%);
*
            p_animReq(RS,AACT,A,FEED %addtimedim%)   $ p_animProdDays(RS,AACT,%yr_A% %addtimedim%) = 1.0;
*
            p_animReq(RS,AACT,A,REQSR %addtimedim%)  $ (NOT p_technFact(RS,AACT,"LEVL",A)) = 0;

            p_animReq(RS,AACT,A,"Test" %addtimedim%) $ p_animProdDays(RS,AACT,%yr_A% %addtimedim%) = 0;
```

Departures from CAPRI: none.

<a id="e129"></a>
## p_animReq (l. 1534-1543)

CAPRI-MOD: `capri_mod/feed/equations/requirements/requirement_rows.py`, `p_animReq_DRMA`: The average dry matter intake per day: between the minimum and the maximum, else from either.

```gams
            p_animReq(RS,AACT,A,"DRMA" %addtimedim%) $ (DATA(RS,AACT,"LEVL",%yr%)*p_technFact(RS,AACT,"LEVL",A)) = 0.0;
*
            p_animReq(RS,AACT,A,"DRMA" %addtimedim%) $ (p_animReq(RS,AACT,A,"DRMN" %addtimedim%) $ p_animReq(RS,AACT,A,"DRMX" %addtimedim%))
              = p_animReq(RS,AACT,A,"DRMN" %addtimedim%) + (-p_animReq(RS,AACT,A,"DRMX" %addtimedim%) - p_animReq(RS,AACT,A,"DRMN"  %addtimedim%)) / 4.;
*
            p_animReq(RS,AACT,A,"DRMA" %addtimedim%) $  ( (NOT p_animReq(RS,AACT,A,"DRMA" %addtimedim%)) $ p_animReq(RS,AACT,A,"DRMN"  %addtimedim%))
              = p_animReq(RS,AACT,A,"DRMN" %addtimedim%) * 1.1;
*
            p_animReq(RS,AACT,A,"DRMA" %addtimedim%) $  ( (NOT p_animReq(RS,AACT,A,"DRMA" %addtimedim%)) $ p_animReq(RS,AACT,A,"DRMX"  %addtimedim%))
              = -p_animReq(RS,AACT,A,"DRMX" %addtimedim%) * 0.74;
```

Departures from CAPRI: none.

<a id="e130"></a>
## p_animReqSubEne (l. 1548-1552)

CAPRI-MOD: `capri_mod/feed/equations/requirements/requirement_rows.py`, `p_animReqSubEne`: The energy components stored apart and erased from the requirements; the production days erased where the technology has no share.

```gams
            p_animReqSubEne(RS,AACT,A,SUBENE %addtimedim%) = p_animReq(RS,AACT,A,SUBENE  %addtimedim%);
            p_animReq(RS,AACT,A,SUBENE %addtimedim%)       = 0;

*
            p_animProdDays(RS,AACT,%yr_A% %addtimedim%) $ (NOT p_technFact(RS,AACT,"LEVL",A)) = 0;
```

Departures from CAPRI: none.

<a id="e131"></a>
## p_minFeedShare (l. 1561-1604)

CAPRI-MOD: `capri_mod/feed/equations/requirements/feed_shares.py`, `feed_shares_defaults`: The feed shares' defaults (0 to 1); no fodder for the non-ruminants but some fodder maize for pigs; the protein-rich and energy-rich feed limits; the cereals' and protein-rich feeds' minimum shares of the cattle; the other feeds' minimum shares.

```gams
            p_minFeedShare(RS,AACT,A,FEED %addtimedim%) $ p_technFact(RS,AACT,"LEVL",A) = 0.0;
            p_maxFeedShare(RS,AACT,A,FEED %addtimedim%) $ p_technFact(RS,AACT,"LEVL",A) = 1.0;
*
*           --- don t distribute fodder to non-ruminants
*
            p_maxFeedShare(RS,NRUMI,A,FODDI %addtimedim%)    $ p_technFact(RS,NRUMI,"LEVL",A)  = 0.0;
$iftheni.feedpw1 %feedVersion%==_pw
            p_maxFeedShare(RS,"SOWS",A,"FMAI" %addtimedim%)  $ p_technFact(RS,"SOWS","LEVL",A) = 0.1;
            p_maxFeedShare(RS,"PIGF",A,"FMAI" %addtimedim%)  $ p_technFact(RS,"PIGF","LEVL",A) = 0.1;
$endif.feedpw1
*
            p_maxFeedShare(RS,RUMI,A,"FPRO" %addtimedim%)    $ p_technFact(RS,RUMI,"LEVL",A)   = 0.3;
            p_maxFeedShare(RS,NRUMI,A,"FPRO" %addtimedim%)   $ p_technFact(RS,NRUMI,"LEVL",A)  = 0.2;
            p_maxFeedShare(RS,"SOWS",A,"FPRO" %addtimedim%)  $ p_technFact(RS,"SOWS","LEVL",A) = 0.3;
$ifi %feedVersion%==_pw p_maxFeedShare(RS,"SOWS",A,"FPRO" %addtimedim%)  $ p_technFact(RS,"SOWS","LEVL",A) = 0.2;
*
            p_minFeedShare(RS,NRUMI,A,"FCER" %addtimedim%)   $ p_technFact(RS,NRUMI,"LEVL",A)  = 0.6;
*
            p_minFeedShare(RS,NRUMI,A,"FENE" %addtimedim%)   $ p_technFact(RS,NRUMI,"LEVL",A)  = 0.05;
            p_maxFeedShare(RS,NRUMI,A,"FENE" %addtimedim%)   $ p_technFact(RS,NRUMI,"LEVL",A)  = 0.15;
            p_maxFeedShare(RS,RUMI,A,"FENE" %addtimedim%)    $ p_technFact(RS,RUMI,"LEVL",A)   = 0.1;
*
            p_minFeedShare(RS,DCOW,A,"FCER" %addtimedim%)    $ p_technFact(RS,DCOW,"LEVL",A)   = 0.20;
            p_minFeedShare(RS,BULF,A,"FCER" %addtimedim%)    $ p_technFact(RS,BULF,"LEVL",A)   = 0.20;
            p_minFeedShare(RS,CALR,A,"FCER" %addtimedim%)    $ p_technFact(RS,CALR,"LEVL",A)   = 0.20;
            p_minFeedShare(RS,CALF,A,"FCER" %addtimedim%)    $ p_technFact(RS,CALF,"LEVL",A)   = 0.20;
*
            p_minFeedShare(RS,HEIF,A,"FCER" %addtimedim%)    $ p_technFact(RS,HEIF,"LEVL",A)   = 0.05;
            p_minFeedShare(RS,"HEIR",A,"FCER" %addtimedim%)  $ p_technFact(RS,"HEIR","LEVL",A) = 0.05;
            p_minFeedShare(RS,"SCOW",A,"FCER" %addtimedim%)  $ p_technFact(RS,"SCOW","LEVL",A) = 0.05;
            p_minFeedShare(RS,"OANI",A,"FCER" %addtimedim%)  $ p_technFact(RS,"OANI","LEVL",A) = 0.50;
*
            p_minFeedShare(RS,DCOW,A,"FPRO" %addtimedim%)    $ p_technFact(RS,DCOW,"LEVL",A)   = 0.10;
            p_minFeedShare(RS,BULF,A,"FPRO" %addtimedim%)    $ p_technFact(RS,BULF,"LEVL",A)   = 0.10;
            p_minFeedShare(RS,CALR,A,"FPRO" %addtimedim%)    $ p_technFact(RS,CALR,"LEVL",A)   = 0.10;
            p_minFeedShare(RS,CALF,A,"FPRO" %addtimedim%)    $ p_technFact(RS,CALF,"LEVL",A)   = 0.10;
*
            p_minFeedShare(RS,HEIF,A,"FPRO" %addtimedim%)    $ p_technFact(RS,HEIF,"LEVL",A)   = 0.05;
            p_minFeedShare(RS,HEIF,A,"FPRO" %addtimedim%)    $ p_technFact(RS,HEIF,"LEVL",A)   = 0.05;
*
            p_minFeedShare(RS,AACT,A,"FOTH" %addtimedim%)    $ p_technFact(RS,AACT,"LEVL",A)   = 0.005;
            p_minFeedShare(RS,"SHGM",A,"FOTH" %addtimedim%)  $ p_technFact(RS,"SHGM","LEVL",A) = 0.001;
            p_minFeedShare(RS,"SHGF",A,"FOTH" %addtimedim%)  $ p_technFact(RS,"SHGF","LEVL",A) = 0.001;
            p_minFeedShare(RS,"SCOW",A,"FOTH" %addtimedim%)  $ p_technFact(RS,"SCOW","LEVL",A) = 0.001;
```

Departures from CAPRI: none.

<a id="e132"></a>
## p_maxFeedShare (l. 1608-1621)

CAPRI-MOD: `capri_mod/feed/equations/requirements/feed_shares.py`, `p_maxFeedShare_FOTH`: The other feed's maximum share: five times its share of the member state's dry matter, the same for every animal; twice that for the ruminants.

```gams
            p_maxFeedShare(MS,"DCOW","T","FOTH" %addtimedim%)  $ SUM( FEED $ (NOT SAMEAS(FEED,"FSTR")),
                                              p_feedQuant(MS,FEED %addtimedim%)*DATA(MS,"DRMA",FEED,%yr%))
              = 5.0 * p_feedQuant(MS,"FOTH" %addtimedim%)*DATA(MS,"DRMA","FOTH",%yr%)/
                       SUM( FEED $ ((NOT SAMEAS(FEED,"FSTR"))),
                                             p_feedQuant(MS,FEED %addtimedim%)*DATA(MS,"DRMA",FEED,%yr%));

            p_maxFeedShare(MS,AACT,A,"FOTH" %addtimedim%) $ p_technFact(MS,AACT,"LEVL",A)
              = p_maxFeedShare(MS,"DCOW","T","FOTH" %addtimedim%);

*
            p_maxFeedShare(RS,AACT,A,"FOTH" %addtimedim%)
              = SUM( R_RAGG(RS,MS), p_maxFeedShare(MS,AACT,A,"FOTH" %addtimedim%)) $ p_technFact(RS,AACT,"LEVL",A);
*
            p_maxFeedShare(RS,RUMI,A,"FOTH" %addtimedim%) = p_maxFeedShare(RS,RUMI,A,"FOTH" %addtimedim%)*2;
```

Departures from CAPRI: none.

<a id="e133"></a>
## p_totEnneFromFibreRichFeed (l. 1623-1633)

CAPRI-MOD: `capri_mod/feed/equations/requirements/feed_shares.py`, `p_totEnneFromFibreRichFeed`: The energy of the region's fibre-rich fodder (grass, fodder maize, other fodder): the base year's quantities (from the crops' production where the data have none) at the year's energy contents (the member state's where the region has none).

```gams
option kill=p_dataCopy;
p_dataCopy(RS,"GROF",fibreRichFeed,"BAS") = DATA(RS,"GROF",fibreRichFeed,"BAS");

p_dataCopy(RS,"GROF",fibreRichFeed,"BAS") $ (NOT p_dataCopy(RS,"GROF",fibreRichFeed,"BAS"))
   = SUM(PACT_TO_O(MCACT,O) $ (FEED_TO_O(fibreRichFeed,O) $ DATA(RS,MCACT,"LEVL",%yr%)), DATA(RS,MCACT,"LEVL",%yr%)*DATA(RS,MCACT,O,%yr%)) * 0.001;

p_dataCopy(RS,"ENNE",fibreRichFeed,%yr%)   = DATA(RS,"ENNE",fibreRichFeed,%yr%);
p_dataCopy(RS,"ENNE",fibreRichFeed,%yr%) $ ( (NOT p_dataCopy(RS,"ENNE",fibreRichFeed,%yr%)) $ p_dataCopy(RS,"GROF",fibreRichFeed,"BAS"))
   = SUM(R_RAGG(RS,MS),DATA(MS,"ENNE",fibreRichFeed,%yr%));

p_totEnneFromFibreRichFeed(RS) = SUM(fibreRichFeed, p_dataCopy(RS,"GROF",fibreRichFeed,"BAS")*p_dataCopy(RS,"ENNE",fibreRichFeed,%yr%));
```

Departures from CAPRI: none.

<a id="e134"></a>
## p_minFeedShare (l. 1636-1661)

CAPRI-MOD: `capri_mod/feed/equations/requirements/feed_shares.py`, `p_minFeedShare_fibre`: The ruminants' minimum shares of the fibre-rich fodder: a share of the ration in proportion to each fodder's energy in the region; straw's limits where the region produces straw.

```gams
            p_minFeedShare(RS,DCOW,A,fibreRichFeed %addtimedim%)   $ (p_totEnneFromFibreRichFeed(RS) $ p_technFact(RS,DCOW,"LEVL",A))
             = 0.6  * p_dataCopy(RS,"GROF",fibreRichFeed,"BAS")*p_dataCopy(RS,"ENNE",fibreRichFeed,%yr%)/p_totEnneFromFibreRichFeed(RS);

            p_minFeedShare(RS,"SCOW",A,fibreRichFeed %addtimedim%) $ (p_totEnneFromFibreRichFeed(RS) $ p_technFact(RS,"SCOW","LEVL",A))
             = 0.9  * p_dataCopy(RS,"GROF",fibreRichFeed,"BAS")*p_dataCopy(RS,"ENNE",fibreRichFeed,%yr%)/p_totEnneFromFibreRichFeed(RS);

            p_minFeedShare(RS,BULF,A,fibreRichFeed %addtimedim%)   $ (p_totEnneFromFibreRichFeed(RS) $ p_technFact(RS,BULF,"LEVL",A))
             = 0.5  * p_dataCopy(RS,"GROF",fibreRichFeed,"BAS")*p_dataCopy(RS,"ENNE",fibreRichFeed,%yr%)/p_totEnneFromFibreRichFeed(RS);

            p_minFeedShare(RS,HEIF,A,fibreRichFeed %addtimedim%)   $ (p_totEnneFromFibreRichFeed(RS) $ p_technFact(RS,HEIF,"LEVL",A))
             = 0.6  * p_dataCopy(RS,"GROF",fibreRichFeed,"BAS")*p_dataCopy(RS,"ENNE",fibreRichFeed,%yr%)/p_totEnneFromFibreRichFeed(RS);

            p_minFeedShare(RS,CALR,A,fibreRichFeed %addtimedim%)   $ (p_totEnneFromFibreRichFeed(RS) $ p_technFact(RS,CALR,"LEVL",A))
             = 0.4  * p_dataCopy(RS,"GROF",fibreRichFeed,"BAS")*p_dataCopy(RS,"ENNE",fibreRichFeed,%yr%)/p_totEnneFromFibreRichFeed(RS);

            p_minFeedShare(RS,CALF,A,fibreRichFeed %addtimedim%)   $ (p_totEnneFromFibreRichFeed(RS) $ p_technFact(RS,CALF,"LEVL",A))
             = 0.2  * p_dataCopy(RS,"GROF",fibreRichFeed,"BAS")*p_dataCopy(RS,"ENNE",fibreRichFeed,%yr%)/p_totEnneFromFibreRichFeed(RS);

*
            p_minFeedShare(RS,"SHGM",A,fibreRichFeed %addtimedim%) $ (p_totEnneFromFibreRichFeed(RS) $ p_technFact(RS,"SHGM","LEVL",A))
            = 0.8  * p_dataCopy(RS,"GROF",fibreRichFeed,"BAS")*p_dataCopy(RS,"ENNE",fibreRichFeed,%yr%)/p_totEnneFromFibreRichFeed(RS);
            p_minFeedShare(RS,"SHGF",A,fibreRichFeed %addtimedim%) $ (p_totEnneFromFibreRichFeed(RS) $ p_technFact(RS,"SHGF","LEVL",A))
            = 0.5  * p_dataCopy(RS,"GROF",fibreRichFeed,"BAS")*p_dataCopy(RS,"ENNE",fibreRichFeed,%yr%)/p_totEnneFromFibreRichFeed(RS);
*
            p_minFeedShare(RS,RUMI,A,"FSTR" %addtimedim%) $ (DATA(RS,"GROF","STRA","BAS") $ p_technFact(RS,RUMI,"LEVL",A)) = 0.01;
            p_maxFeedShare(RS,RUMI,A,"FSTR" %addtimedim%) $ (DATA(RS,"GROF","STRA","BAS") $ p_technFact(RS,RUMI,"LEVL",A)) = 0.05;
```

Departures from CAPRI: none.

<a id="e135"></a>
## p_maxFeedShare (l. 1666-1714)

CAPRI-MOD: `capri_mod/feed/equations/requirements/feed_shares.py`, `feed_shares_special`: The sheep's and goats' limit on the feeds other than fibre-rich fodder; the calves' milk; the cow milk for feeding (calves only, feed version _pw); the sheep and goat milk for feeding; the fodder of an animal without the technology; the cereals' and protein-rich feeds' minimum default; no minimum without a maximum.

```gams
            p_maxFeedShare(RS,"SHGM",A,FEED %addtimedim%) $ ( p_technFact(RS,"SHGM","LEVL",A) $ (NOT fibreRichFeed(FEED)) ) = 0.20;
            p_maxFeedShare(RS,"SHGF",A,FEED %addtimedim%) $ ( p_technFact(RS,"SHGF","LEVL",A) $ (NOT fibreRichFeed(FEED)) ) = 0.20;
*
*           --- calves are assumed to be fed partially by milk based feeding stuff
*
            p_minFeedShare(RS,CALF,A,"FMIL" %addtimedim%) $ p_technFact(RS,CALF,"LEVL",A) = 0.05;
            p_minFeedShare(RS,CALR,A,"FMIL" %addtimedim%) $ p_technFact(RS,CALR,"LEVL",A) = 0.05;
*
*     ... and other animals are excluded
$ifi "%feedversion%"=="_pw" p_maxFeedShare(RS,MAACT,A,"FMIL" %addtimedim%) $ (not (CALR(mAACT) or CALF(mAACT))) = 0;

            p_minFeedShare(RS,CALF,A,"FCOM" %addtimedim%) $ p_technFact(RS,CALF,"LEVL",A) = 0.10;
            p_minFeedShare(RS,CALR,A,"FCOM" %addtimedim%) $ p_technFact(RS,CALR,"LEVL",A) = 0.10;
*
            p_maxFeedShare(RS,AACT,A,"FCOM" %addtimedim%)    = 0.00;
            p_maxFeedShare(RS,ACATTLE,A,"FCOM" %addtimedim%) $ p_technFact(RS,ACATTLE,"LEVL",A) = 0.01;
*     as p_maxFeedShare would only signal "FEED is permitted" according to the new version it appears better to discard FCOM here:
$ifi "%feedversion%"=="_pw" p_maxFeedShare(RS,ACATTLE,A,"FCOM" %addtimedim%)  = 0;

            p_maxFeedShare(RS,AACT,A,"FSGM" %addtimedim%) $ (NOT (SAMEAS("SHGM",AACT) or SAMEAS("SHGF",AACT)))  = 0;
*
*           -- not milk from cows to cows
*
            p_maxFeedShare(RS,DCOW,A,"FCOM" %addtimedim%)   $ p_technFact(RS,DCOW,"LEVL",A)   = 0.0;
            p_maxFeedShare(RS,"SCOW",A,"FCOM" %addtimedim%) $ p_technFact(RS,"SCOW","LEVL",A) = 0.0;
$ifi "%feedversion%"=="_pw"   p_maxFeedShare(RS,AACT,A,"FCOM" %addtimedim%) $ p_technFact(RS,AACT,"LEVL",A) = 0.0;
*
*           --- fattening calves can take up to 30 % suckler milk
*
            p_maxFeedShare(RS,CALF,A,"FCOM" %addtimedim%) $ p_technFact(RS,CALF,"LEVL",A) = 0.3;
*
*           --- raising calves can take up as much feed milk as they want
*
            p_maxFeedShare(RS,CALR,A,"FCOM" %addtimedim%) $ p_technFact(RS,CALR,"LEVL",A) = 1.0;
*
*           --- don t feed non-tradeable if not produced (only for the "empty" version, for _pw something similar is done in fedtrm_prior_pw.gms
*
$ifi not %feedVersion%==_pw p_maxFeedShare(RS,AACT,A,FODDI %addtimedim%) $ ((DATA(RS,"GROF",FODDI,%yr%) LE 1.E-10) $ p_technFact(RS,AACT,"LEVL",A) $ (not sameas(FODDI,"FSTR"))) = 0.0;
$ifi not %feedVersion%==_pw p_maxFeedShare(RS,AACT,A,FODDI %addtimedim%) $ ((DATA(RS,"GROF",FODDI,%yr%) LE 1.E-10) $ p_technFact(RS,AACT,"LEVL",A) ) = 0.0;
*
            p_maxFeedShare(RS,AACT,A,FODDI %addtimedim%) $ ( NOT p_technFact(RS,AACT,"LEVL",A) ) = 0.0;
*

*            p_maxFeedShare(RS,AACT,A,FEED %addtimedim%)  $ ( NOT SUM(R_RAGG(RS,MS), p_feedQuant(MS,FEED  %addtimedim%))) = 0.0;
*
            p_minFeedShare(RS,AACT,A,"FCER" %addtimedim%) $ ( NOT p_minFeedShare(RS,AACT,A,"FCER" %addtimedim%)) = 0.02;
            p_minFeedShare(RS,AACT,A,"FPRO" %addtimedim%) $ ( NOT p_minFeedShare(RS,AACT,A,"FCER" %addtimedim%)) = 0.01;

            p_minFeedShare(RS,AACT,A,FEED %addtimedim%)   $ ( NOT p_maxFeedShare(RS,AACT,A,FEED %addtimedim%)) = 0;
```

Departures from CAPRI: none.

<a id="e136"></a>
## p_NutContFeed (l. 1718-1800)

CAPRI-MOD: `capri_mod/feed/equations/requirements/feed_shares.py`, `p_NutContFeed_and_aggregate_shares`: The nutrient densities of the feed aggregates (CAPRI's typical MIN, MEAN and MAX) and the shares of the roughage, concentrates and other feed in the ration.

```gams
  p_NutContFeed(RS,AACT,A,REQMSE,"FeedCons","MAX" %addtimedim%) = 100;
  p_NutContFeed(RS,AACT,A,REQMSE,"FeedTotal","MAX" %addtimedim%) = 100;

  p_maxFeedShare(RS,"DCOL",A,"FeedRough" %addtimedim%) = 0.85;
  p_maxFeedShare(RS,"DCOH",A,"FeedRough" %addtimedim%) = 0.7;
  p_maxFeedShare(RS,"BULL",A,"FeedRough" %addtimedim%) = 0.8;
  p_maxFeedShare(RS,"BULH",A,"FeedRough" %addtimedim%) = 0.8;
  p_maxFeedShare(RS,"HEIL",A,"FeedRough" %addtimedim%) = 0.9;
  p_maxFeedShare(RS,"HEIH",A,"FeedRough" %addtimedim%) = 0.9;
  p_maxFeedShare(RS,"HEIR",A,"FeedRough" %addtimedim%) = 0.9;
  p_maxFeedShare(RS,"SCOW",A,"FeedRough" %addtimedim%) = 0.95;




  p_minFeedShare(RS,"DCOL",A,"FeedRough" %addtimedim%) = 0.75;
  p_minFeedShare(RS,"DCOH",A,"FeedRough" %addtimedim%) = 0.6;
  p_minFeedShare(RS,"BULL",A,"FeedRough" %addtimedim%) = 0.65;
  p_minFeedShare(RS,"BULH",A,"FeedRough" %addtimedim%) = 0.65;
  p_minFeedShare(RS,"HEIL",A,"FeedRough" %addtimedim%) = 0.65;
  p_minFeedShare(RS,"HEIH",A,"FeedRough" %addtimedim%) = 0.7;
  p_minFeedShare(RS,"HEIR",A,"FeedRough" %addtimedim%) = 0.7;
  p_minFeedShare(RS,"SCOW",A,"FeedRough" %addtimedim%) = 0.7;

  p_maxFeedShare(RS,"DCOL",A,"FeedCons" %addtimedim%) = 0.4;
  p_maxFeedShare(RS,"DCOH",A,"FeedCons" %addtimedim%) = 0.45;
  p_maxFeedShare(RS,"BULL",A,"FeedCons" %addtimedim%) = 0.4;
  p_maxFeedShare(RS,"BULH",A,"FeedCons" %addtimedim%) = 0.4;
  p_maxFeedShare(RS,"HEIL",A,"FeedCons" %addtimedim%) = 0.3;
  p_maxFeedShare(RS,"HEIH",A,"FeedCons" %addtimedim%) = 0.3;
  p_maxFeedShare(RS,"HEIR",A,"FeedCons" %addtimedim%) = 0.3;
  p_maxFeedShare(RS,"SCOW",A,"FeedCons" %addtimedim%) = 0.3;
  p_maxFeedShare(RS,"CAFF",A,"FeedCons" %addtimedim%) = 0.3;
  p_maxFeedShare(RS,"CAMF",A,"FeedCons" %addtimedim%) = 0.3;
  p_maxFeedShare(RS,"CAFR",A,"FeedCons" %addtimedim%) = 0.3;
  p_maxFeedShare(RS,"CAMR",A,"FeedCons" %addtimedim%) = 0.3;
  p_maxFeedShare(RS,"SHGM",A,"FeedCons" %addtimedim%) = 0.3;
  p_maxFeedShare(RS,"SHGF",A,"FeedCons" %addtimedim%) = 0.3;

  p_minFeedShare(RS,"DCOL",A,"FeedCons" %addtimedim%) = 0.1;
  p_minFeedShare(RS,"DCOH",A,"FeedCons" %addtimedim%) = 0.1;
  p_minFeedShare(RS,"BULL",A,"FeedCons" %addtimedim%) = 0.1;
  p_minFeedShare(RS,"BULH",A,"FeedCons" %addtimedim%) = 0.1;
  p_minFeedShare(RS,"HEIL",A,"FeedCons" %addtimedim%) = 0.1;
  p_minFeedShare(RS,"HEIH",A,"FeedCons" %addtimedim%) = 0.1;
  p_minFeedShare(RS,"HEIR",A,"FeedCons" %addtimedim%) = 0.05;
  p_minFeedShare(RS,"SCOW",A,"FeedCons" %addtimedim%) = 0.05;
  p_minFeedShare(RS,"CAFF",A,"FeedCons" %addtimedim%) = 0.15;
  p_minFeedShare(RS,"CAMF",A,"FeedCons" %addtimedim%) = 0.15;
  p_minFeedShare(RS,"CAFR",A,"FeedCons" %addtimedim%) = 0.1;
  p_minFeedShare(RS,"CAMR",A,"FeedCons" %addtimedim%) = 0.1;
  p_minFeedShare(RS,"SHGM",A,"FeedCons" %addtimedim%) = 0.05;
  p_minFeedShare(RS,"SHGF",A,"FeedCons" %addtimedim%) = 0.05;
  p_minFeedShare(RS,"SOWS",A,"FeedCons" %addtimedim%) = 0.90;
  p_minFeedShare(RS,"PIGF",A,"FeedCons" %addtimedim%) = 0.95;
  p_minFeedShare(RS,"POUF",A,"FeedCons" %addtimedim%) = 0.99;
  p_minFeedShare(RS,"HENS",A,"FeedCons" %addtimedim%) = 0.99;

  p_maxFeedShare(RS,"DCOL",A,"FeedOth" %addtimedim%) = 0.1;
  p_maxFeedShare(RS,"DCOH",A,"FeedOth" %addtimedim%) = 0.1;
  p_maxFeedShare(RS,"BULL",A,"FeedOth" %addtimedim%) = 0.1;
  p_maxFeedShare(RS,"BULH",A,"FeedOth" %addtimedim%) = 0.1;
  p_maxFeedShare(RS,"HEIL",A,"FeedOth" %addtimedim%) = 0.1;
  p_maxFeedShare(RS,"HEIH",A,"FeedOth" %addtimedim%) = 0.1;
  p_maxFeedShare(RS,"HEIR",A,"FeedOth" %addtimedim%) = 0.1;
  p_maxFeedShare(RS,"SCOW",A,"FeedOth" %addtimedim%) = 0.1;
  p_maxFeedShare(RS,"CAFF",A,"FeedOth" %addtimedim%) = 0.05;
  p_maxFeedShare(RS,"CAMF",A,"FeedOth" %addtimedim%) = 0.05;
  p_maxFeedShare(RS,"CAFR",A,"FeedOth" %addtimedim%) = 0.05;
  p_maxFeedShare(RS,"CAMR",A,"FeedOth" %addtimedim%) = 0.05;
  p_maxFeedShare(RS,"SHGM",A,"FeedOth" %addtimedim%) = 0.05;
  p_maxFeedShare(RS,"SHGF",A,"FeedOth" %addtimedim%) = 0.05;
  p_maxFeedShare(RS,"SOWS",A,"FeedOth" %addtimedim%) = 0.01;
  p_maxFeedShare(RS,"PIGF",A,"FeedOth" %addtimedim%) = 0.01;
  p_maxFeedShare(RS,"POUF",A,"FeedOth" %addtimedim%) = 1E-6;
  p_maxFeedShare(RS,"HENS",A,"FeedOth" %addtimedim%) = 1E-6;

  p_NutContFeed(RS,AACT,A,REQMSE,"FeedCons","MAX" %addtimedim%) = 0;
  p_NutContFeed(RS,AACT,A,REQMSE,"FeedTotal","MAX" %addtimedim%) =0;

p_NutContFeed(RS,AACT,A,REQMSE,FeedAggr,"MIN" %addtimedim%) = p_NutContFeedRef(AACT,A,REQMSE,FeedAggr,"MIN");
p_NutContFeed(RS,AACT,A,REQMSE,FeedAggr,"MEAN" %addtimedim%) = p_NutContFeedRef(AACT,A,REQMSE,FeedAggr,"MEAN");
p_NutContFeed(RS,AACT,A,REQMSE,FeedAggr,"MAX" %addtimedim%) = p_NutContFeedRef(AACT,A,REQMSE,FeedAggr,"MAX");
```

Departures from CAPRI: none.

<a id="e137"></a>
## p_MANN_A (l. 1824-1825)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/manure_rows.py`, `p_MANN_A`: The N at the tail per head and technology: the crude-protein requirement times CAPRI's correction factor, over 6 kg of crude protein per kg N, less the N in the animal's products (DATA CRPR_EXPT, fert/calc_nexport.gms at the year, which PART III runs first: the caller's DATA), at least 0.

```gams
p_MANN_A(RS,AACT,A,%yr%) $ (DATA(RS,AACT,"LEVL",%yr%)*p_technFact(RS,AACT,"LEVL",A) $ p_crprReq(RS,AACT,A,%yr%))
  = MAX(0,p_crprReq(RS,AACT,A,%yr%) * p_animExcrProtCorrFact(RS,AACT,A,%yr%) / 6.0 - DATA(RS,AACT,"CRPR_EXPT",%yr%));
```

Departures from CAPRI: none.

<a id="e138"></a>
## DATA (l. 1827-1828)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/manure_rows.py`, `DATA_MANN`: The N at the tail per head: over CAPRI's technologies, by their shares.

```gams
DATA(RS,AACT,"MANN",%yr%) $ SUM(A,p_crprReq(RS,AACT,A,%yr%))
  = SUM(A, p_MANN_A(RS,AACT,A,%yr%)*p_technFact(RS,AACT,"LEVL",A));
```

Departures from CAPRI: none.

<a id="e139"></a>
## DATA (l. 1836-1837)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/manure_rows.py`, `DATA_curRows`: P2O5 and K2O at the tail: copied to DATA from the functions' copy (CAPRI's exogenous method).

```gams
DATA(RS,AACT,curRows,%yr%)
  = p_dataCopy(RS,AACT,curRows,%yr%);
```

Departures from CAPRI: only the animal activities' rows are copied (the copy's other rows are DATA's own).
