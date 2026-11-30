# biofuel/biofuel_trends.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/biofuel/biofuel_trends.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 128 quoted blocks, 0 of them equations; 8 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [339-341](#e1) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults` | ported |
| [344-346](#e2) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_NTRD` | ported |
| [357-358](#e3) | `p_primesWithUnits` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesWithUnits_OILS_kton` | ported |
| [361-364](#e4) | `p_primesWithUnits` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesWithUnits_VOIL_ktoe` | ported |
| [367-368](#e5) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_BIOF_oil` | ported |
| [373-374](#e6) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_SECG_BIOD` | ported |
| [377-384](#e7) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_SECG_BIOE` | ported |
| [390-391](#e8) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_expostT_first_gen` | ported |
| [392-393](#e9) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_expostT_first_gen` | ported |
| [394](#e10) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_SECG_BIOE_expostT` | ported |
| [396-397](#e11) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_bioeShare_SECG` | ported |
| [400-406](#e12) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_bioeShare_stocks` | departure |
| [415-418](#e13) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_fossil` | ported |
| [420-423](#e14) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_fossil` | ported |
| [425-426](#e15) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_CTAX` | ported |
| [430-433](#e16) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_CTAX_2015` | ported |
| [439-441](#e17) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_BL` | ported |
| [443-449](#e18) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_BL_price` | ported |
| [459-460](#e19) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_scaleCols` | ported |
| [482-492](#e20) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_gap` | ported |
| [501-505](#e21) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_Fillyears` | ported |
| [512-513](#e22) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_bioeShare_SECG_max` | ported |
| [515-516](#e23) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_share` | ported |
| [523](#e24) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_P_DATA` | ported |
| [524](#e25) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_P_DATA` | ported |
| [530-531](#e26) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_from_share` | ported |
| [534-535](#e27) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_MAPR_BIOE` | ported |
| [538-539](#e28) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_share` | ported |
| [541-542](#e29) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_share` | ported |
| [544-550](#e30) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_bioeShare_stocks_MS` | ported |
| [563-569](#e31) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_WOIL_Fillyears` | ported |
| [574-575](#e32) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_BIOF_VOIL` | ported |
| [585-589](#e33) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_NAGR_BIOD` | ported |
| [591-592](#e34) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_share` | ported |
| [596](#e35) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_P_DATA` | ported |
| [597](#e36) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_P_DATA` | ported |
| [604-605](#e37) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_copy` | ported |
| [607-608](#e38) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_DOMM_SECO_BIOF` | ported |
| [612-613](#e39) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_copy` | ported |
| [641-642](#e40) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_from_share` | ported |
| [654-658](#e41) | `p_primesResults` | `capri_mod.pipeline.captrd.equations.biofuel_trend.primes_results.p_primesResults_CERE_BIOE` | ported |
| [667-669](#e42) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_expostT` | ported |
| [677-679](#e43) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_PRIMES_change` | ported |
| [682-683](#e44) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_expertSupprt_INDM` | ported |
| [686-688](#e45) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_BIOF_SECO_BIOF` | ported |
| [693-695](#e46) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_PRIMES_change` | ported |
| [810-813](#e47) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_expertSupprt_NTRD` | ported |
| [815-816](#e48) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_expertSupprt_NTRD_BASprimes` | ported |
| [820-825](#e49) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_trade_up` | ported |
| [827-830](#e50) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_trade_base` | ported |
| [832-837](#e51) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_trade_down` | ported |
| [839-842](#e52) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_trade_base` | ported |
| [844](#e53) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_NTRD_BASprimes_removed` | ported |
| [855-858](#e54) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_SECG` | ported |
| [860-862](#e55) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_SECG` | ported |
| [867-873](#e56) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_NECR_LEVL` | departure |
| [877-879](#e57) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_NECR_LEVL_EPS` | ported |
| [883-889](#e58) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_NECR_LEVL_NT2Est` | ported |
| [892-893](#e59) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_NECR_LEVL_TrustLevl` | ported |
| [898-899](#e60) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_NECR_OCRO` | ported |
| [901](#e61) | `P_DATA` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_DATA_nObs` | ported |
| [902](#e62) | `P_DATA` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_DATA_nObs` | ported |
| [945-950](#e63) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_expertSupprt_NAGR` | ported |
| [952-957](#e64) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_expertSupprt_NAGR` | ported |
| [986-992](#e65) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_expertSupprt_PRCB` | ported |
| [995-996](#e66) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_expertSupprt_PRCBY` | ported |
| [1001-1008](#e67) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_expertSupprt_PRCB_after_lst_dgagri` | departure |
| [1010-1011](#e68) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_expertSupprt_PRCBY_after_lst_dgagri` | ported |
| [1073](#e69) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_BIOF_TWIN` | ported |
| [1109-1112](#e70) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.p_expertSupprt_BIOF_SUGA` | departure |
| [1154-1168](#e71) | `p_agrFuel` | `capri_mod.pipeline.captrd.equations.biofuel_trend.stock_shares.p_agrFuel` | ported |
| [1172-1180](#e72) | `p_stockShare` | `capri_mod.pipeline.captrd.equations.biofuel_trend.stock_shares.p_stockShare_expostT` | ported |
| [1184-1186](#e73) | `p_stockShare` | `capri_mod.pipeline.captrd.equations.biofuel_trend.stock_shares.p_stockShare_exanteT` | ported |
| [1189-1192](#e74) | `p_stockShare` | `capri_mod.pipeline.captrd.equations.biofuel_trend.stock_shares.p_stockShare_potential` | ported |
| [1196-1197](#e75) | `p_stockShare` | `capri_mod.pipeline.captrd.equations.biofuel_trend.stock_shares.p_stockShare_runBio` | ported |
| [1200-1205](#e76) | `p_stockShare` | `capri_mod.pipeline.captrd.equations.biofuel_trend.stock_shares.p_stockShare_normalised` | ported |
| [1210-1218](#e77) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.stock_shares.p_expertSupprt_BIOF_runStock` | ported |
| [1224-1227](#e78) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.ddgs.p_expertSupprt_MAPR_DDGS` | ported |
| [1232-1236](#e79) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.ddgs.p_expertSupprt_FEDM_DDGS` | ported |
| [1238](#e80) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.ddgs.p_expertSupprt_DOMM_DDGS` | ported |
| [1240-1241](#e81) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.ddgs.p_expertSupprt_NTRD_DDGS` | ported |
| [1245-1246](#e82) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.ddgs.p_expertSupprt_IMPT_DDGS` | ported |
| [1247-1248](#e83) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.ddgs.p_expertSupprt_EXPT_DDGS` | ported |
| [1253-1254](#e84) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.small_and_fossil.p_expertSupprt_BIOF_small` | departure |
| [1256-1257](#e85) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.small_and_fossil.p_expertSupprt_BIOF_small` | departure |
| [1259-1264](#e86) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.small_and_fossil.p_expertSupprt_BIOF_tiny` | ported |
| [1271-1272](#e87) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.small_and_fossil.P_expertSupprt_BIOF_CERE` | ported |
| [1274-1278](#e88) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.small_and_fossil.P_expertSupprt_PRCB_tiny` | ported |
| [1280-1283](#e89) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.small_and_fossil.P_expertSupprt_PRCB_tiny` | ported |
| [1288-1293](#e90) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.small_and_fossil.P_expertSupprt_MAPR_BIOE` | ported |
| [1314-1316](#e91) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.small_and_fossil.P_expertSupprt_constBioPos` | departure |
| [1325](#e92) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.small_and_fossil.P_expertSupprt_fossil` | ported |
| [1326](#e93) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.small_and_fossil.P_expertSupprt_fossil` | ported |
| [1336-1337](#e94) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.small_and_fossil.p_expertSupprt_INHA_fossil` | ported |
| [1347-1348](#e95) | `p_taxData` | `capri_mod.pipeline.captrd.equations.biofuel_trend.taxes_prices.p_taxData_CTAX_2005` | ported |
| [1351-1353](#e96) | `p_taxData` | `capri_mod.pipeline.captrd.equations.biofuel_trend.taxes_prices.p_taxData_CTAX_per_t` | ported |
| [1356-1360](#e97) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.taxes_prices.P_expertSupprt_CTAX_SECO_BIOF` | ported |
| [1364-1367](#e98) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.taxes_prices.P_expertSupprt_CTAX_fossil_expostT` | ported |
| [1370-1374](#e99) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.taxes_prices.P_expertSupprt_CTAX_fossil_exanteT` | ported |
| [1380-1381](#e100) | `P_result` | `capri_mod.pipeline.captrd.equations.biofuel_trend.taxes_prices.P_result_UVAG_basy` | ported |
| [1383-1388](#e101) | `P_result` | `capri_mod.pipeline.captrd.equations.biofuel_trend.taxes_prices.P_result_UVAG_expostT` | ported |
| [1390-1391](#e102) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.taxes_prices.P_expertSupprt_UVAG_expostT` | ported |
| [1395-1407](#e103) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.taxes_prices.P_expertSupprt_UVAG_EXANTE` | departure |
| [1410-1411](#e104) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.taxes_prices.P_expertSupprt_UVAD` | ported |
| [1415-1416](#e105) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.taxes_prices.P_expertSupprt_per_ton` | ported |
| [1421-1423](#e106) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.taxes_prices.p_expertSupprt_EXPD` | ported |
| [1428](#e107) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.trust_levels.P_expertSupprt_TrustLevl_7` | ported |
| [1430](#e108) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.trust_levels.P_expertSupprt_TrustLevl_1` | ported |
| [1432](#e109) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.trust_levels.P_expertSupprt_TrustLevl_1` | ported |
| [1434](#e110) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.trust_levels.P_expertSupprt_TrustLevl_7` | ported |
| [1436](#e111) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.trust_levels.P_expertSupprt_TrustLevl_7` | ported |
| [1438](#e112) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.trust_levels.P_expertSupprt_TrustLevl_7` | ported |
| [1440](#e113) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.trust_levels.P_expertSupprt_TrustLevl_7` | ported |
| [1442](#e114) | `P_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.trust_levels.P_expertSupprt_TrustLevl_7` | ported |
| [1444-1446](#e115) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.trust_levels.P_expertSupprt_TrustLevl_1` | ported |
| [1448](#e116) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.trust_levels.p_expertSupprt_TrustLevl_DDGS` | ported |
| [1449](#e117) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.trust_levels.p_expertSupprt_TrustLevl_DDGS` | ported |
| [1450](#e118) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.trust_levels.p_expertSupprt_TrustLevl_DDGS` | ported |
| [1451](#e119) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.trust_levels.p_expertSupprt_TrustLevl_DDGS` | ported |
| [1452](#e120) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.trust_levels.p_expertSupprt_TrustLevl_DDGS` | ported |
| [1456-1459](#e121) | `p_expertSupprt` | `capri_mod.pipeline.captrd.equations.biofuel_trend.trust_levels.p_expertSupprt_NTRD_DDGS_TrustLevl` | ported |
| [1464-1465](#e122) | `P_DATA` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_DATA_nObs` | ported |
| [1467-1468](#e123) | `P_DATA` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_DATA_nObs` | ported |
| [1470-1471](#e124) | `P_DATA` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_DATA_nObs` | ported |
| [1473-1474](#e125) | `P_DATA` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_DATA_nObs` | ported |
| [1476-1477](#e126) | `P_DATA` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_DATA_nObs` | ported |
| [1479-1480](#e127) | `P_DATA` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_DATA_nObs` | ported |
| [1482-1483](#e128) | `P_DATA` | `capri_mod.pipeline.captrd.equations.biofuel_trend.sector_supports.P_DATA_nObs` | ported |

<a id="e1"></a>
## p_primesResults (l. 339-341)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults`: p_primesResults(primesMS, pCols, pRows, pYears): PRIMES's results summed over the units and the auxiliary columns and rows mapped to the position.

```gams
p_primesResults(primesMS,pCols,pRows,pYears) $ CARD(p_primeswithunits)
  = SUM((allUnit,aux_to_pRows(auxRows,pRows),aux_to_pCols(auxCols,pCols)),
        p_primesWithUnits(primesMS,auxCols,auxRows,allUnit,pYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e2"></a>
## p_primesResults (l. 344-346)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_NTRD`: p_primesResults(primesMS, "NTRD", pRows, pYears): minus the imports, summed over the units and auxiliary rows.

```gams
p_primesResults(primesMS,"NTRD",pRows,pYears) $ CARD(p_primeswithunits)
  = - SUM((allUnit,aux_to_pRows(auxRows,pRows)),
        p_primesWithUnits(primesMS,"IMPT",auxRows,allUnit,pYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e3"></a>
## p_primesWithUnits (l. 357-358)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesWithUnits_OILS_kton`: p_primesWithUnits(primesMS, "BIOF", "OILS", "kton", pYears): the biodiesel from oils in 1000 t of rape seed (41.9 GJ per toe, 26.5 GJ/t).

```gams
p_primesWithUnits(primesMS,"BIOF","OILS","kton",pYears)
  = p_primesWithUnits(primesMS,"BIOF","OILS","ktoe",pYears)*41.9/26.5;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e4"></a>
## p_primesWithUnits (l. 361-364)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesWithUnits_VOIL_ktoe`: p_primesWithUnits(primesMS, "BIOF", "VOIL", "ktoe", pYears): the rape oil from the seed (its processing yield, 37.2 GJ/t) plus the imported vegetable oil, not below zero.

```gams
  p_primesWithUnits(primesMS,"BIOF","VOIL","ktoe",pYears)
    = MAX(0, p_primesWithUnits(primesMS,"BIOF","OILS","kton",pYears) * Proc_Yields("RAPO") *37.2/41.9
*            NOTE: possibly negative imports = export require max(,) operator above
           + p_primesWithUnits(primesMS,"IMPT","VOIL","ktoe",pYears)) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e5"></a>
## p_primesResults (l. 367-368)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_BIOF_oil`: p_primesResults(primesMS, "BIOF", VOIL / WOIL, pYears): vegetable and waste oil in 1000 t (37.2 GJ/t).

```gams
p_primesResults(primesMS,"BIOF",pRows,pYears) $ (CARD(p_primeswithunits) $ (sameas(pRows,"VOIL") or sameas(pRows,"WOIL") ))
  = p_primesWithUnits(primesMS,"BIOF",pRows,"ktoe",pYears) *41.9/37.2;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e6"></a>
## p_primesResults (l. 373-374)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_SECG_BIOD`: p_primesResults(primesMS, "SECG", "BIOD", pYears): second generation biodiesel, production less the transesterification of non-fungible stocks, not below zero.

```gams
p_primesResults(primesMS,"SECG","BIOD",pYears) $ CARD(p_primeswithunits)
  = MAX(0,p_primesResults(primesMS,"MAPR","BIOD",pYears) - p_primesWithUnits(primesMS,"Transest","Nonfungi","ktoe",pYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e7"></a>
## p_primesResults (l. 377-384)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_SECG_BIOE`: p_primesResults(primesMS, "SECG", "BIOE", pYears): second generation ethanol, production less the fermentation of ethanol, times one less the first generation stocks' share of all fermentation stocks (where any), not below zero.

```gams
  p_primesResults(primesMS,"SECG","BIOE",pYears) $ CARD(p_primeswithunits)
    = MAX(0,(p_primesResults(primesMS,"MAPR","BIOE",pYears)
*            In the format as of 2012 "Fermenta","Bioethan" gives 1st gen production, whereas it is empty in the pre 2012 format
           - p_primesWithUnits(primesMS,"Fermenta","Bioethan","ktoe",pYears))
*            In the format pre 2012 we have capacities for allFermentaStocks, which are empty as of 2012
           * (1 - ( SUM(fstGFermentaStocks ,p_primesWithUnits(primesMS,"Fermenta",fstGFermentaStocks,"ktoe",pYears))
                  / SUM(allFermentaStocks  ,p_primesWithUnits(primesMS,"Fermenta",allFermentaStocks,"ktoe",pYears)))
                  $ SUM(allFermentaStocks  ,p_primesWithUnits(primesMS,"Fermenta",allFermentaStocks,"ktoe",pYears)) ) );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e8"></a>
## p_primesResults (l. 390-391)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_expostT_first_gen`: p_primesResults(primesMS, "MAPR" / "DOMM", "BIOE", expostT): ethanol production and demand of the ex-post years net of the second generation.

```gams
p_primesResults(primesMS,"MAPR","BIOE",expostT)
  = p_primesResults(primesMS,"MAPR","BIOE",expostT) - p_primesResults(primesMS,"SECG","BIOE",expostT) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e9"></a>
## p_primesResults (l. 392-393)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_expostT_first_gen`: p_primesResults(primesMS, "MAPR" / "DOMM", "BIOE", expostT): ethanol production and demand of the ex-post years net of the second generation.

```gams
p_primesResults(primesMS,"DOMM","BIOE",expostT)
  = p_primesResults(primesMS,"DOMM","BIOE",expostT) - p_primesResults(primesMS,"SECG","BIOE",expostT) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e10"></a>
## p_primesResults (l. 394)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_SECG_BIOE_expostT`: p_primesResults(primesMS, "SECG", "BIOE", expostT): no second generation ethanol in the ex-post years.

```gams
p_primesResults(primesMS,"SECG","BIOE",expostT) = 0 ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e11"></a>
## p_primesResults (l. 396-397)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_bioeShare_SECG`: p_primesResults(primesMS, "bioeShare", "SECG", pYears): the second generation's share of ethanol production, where there is production.

```gams
p_primesResults(primesMS,"bioeShare","SECG",pYears) $ (p_primesResults(primesMS,"MAPR","BIOE",pYears) $ CARD(p_primeswithunits))
  = p_primesResults(primesMS,"SECG","BIOE",pYears) / p_primesResults(primesMS,"MAPR","BIOE",pYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e12"></a>
## p_primesResults (l. 400-406)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_bioeShare_stocks`: p_primesResults(primesMS, "bioeShare", SUGA / CERE, pYears): the feedstock's share of the cereal and sugar ethanol, times the first generation's share (one less the second generation's, at least 0.05).

```gams
  p_primesResults(primesMS,"bioeShare",pRows,pyears) $ ( (SAMEAS(pRows,"SUGA") or SAMEAS(pRows,"CERE"))
                                                 $ (  p_primesWithUnits(primesMS,"BIOF","CERE","ktoe",pYears)
                                                    + p_primesWithUnits(primesMS,"BIOF","SUGA","ktoe",pYears)))
    = p_primesWithUnits(primesMS,"BIOF",pRows,"ktoe",pYears)
    /(p_primesWithUnits(primesMS,"BIOF","CERE","ktoe",pYears) + p_primesWithUnits(primesMS,"BIOF","SUGA","ktoe",pYears))
*   for fesibility reasons, we maintain at least 5% first generation biofuels.
    *MAX(0.05,1.-p_primesResults(primesMS,"bioeShare","SECG",pyears));
```

Departures from CAPRI: CAPRI divides by the sum of the feedstocks' p_primesWithUnits; the port by the same sum, computed by the caller in the same order; the domain condition and the loops in the caller (biofuel_trends.trends).

<a id="e13"></a>
## p_primesResults (l. 415-418)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_fossil`: p_primesResults(primesMS, "HCOM" / "UVAP", fossilFuels, pYears): PRIMES's demand (ktoe) or price (EUR per toe) of the fossil fuel, plus fossilFuel.gdx's where PRIMES has none in %BASprimes%.

```gams
p_primesResults(primesMS,"HCOM",fossilFuels,pYears)
   =   SUM(sameas(pRows,fossilfuels),p_primesWithUnits(primesMS,"HCOM",pRows,"ktoe",pYears))
   +   p_fossilFuel(primesMS,"DOMM",fossilFuels,pYears)
       $ (Not SUM(sameas(pRows,fossilfuels),p_primesWithUnits(primesMS,"HCOM",pRows,"ktoe","%BASprimes%")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e14"></a>
## p_primesResults (l. 420-423)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_fossil`: p_primesResults(primesMS, "HCOM" / "UVAP", fossilFuels, pYears): PRIMES's demand (ktoe) or price (EUR per toe) of the fossil fuel, plus fossilFuel.gdx's where PRIMES has none in %BASprimes%.

```gams
p_primesResults(primesMS,"UVAP",fossilFuels,pYears)
   =   SUM(sameas(pRows,fossilfuels),p_primesWithUnits(primesMS,"UVAP",pRows,"europertoe",pYears))
   +   p_fossilFuel(primesMS,"UVAP",fossilFuels,pYears)
       $ (Not SUM(sameas(pRows,fossilfuels),p_primesWithUnits(primesMS,"UVAP",pRows,"europertoe","%BASprimes%")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e15"></a>
## p_primesResults (l. 425-426)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_CTAX`: p_primesResults(primesMS, "CTAX", fossilFuels, pYears): PRIMES's excise tax (EUR per toe).

```gams
p_primesResults(primesMS,"CTAX",fossilFuels,pYears)
   =   SUM(sameas(pRows,fossilfuels),p_primesWithUnits(primesMS,"CTAX",pRows,"europertoe",pYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e16"></a>
## p_primesResults (l. 430-433)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_CTAX_2015`: p_primesResults(primesMS, "CTAX", fossilFuels, "2015") above 1.5 x the mean of 2010 and 2020: that mean.

```gams
p_primesResults(primesMS,"CTAX",fossilFuels,"2015")
   $ (  p_primesResults(primesMS,"CTAX",fossilFuels,"2015") gt
       (1.5*(p_primesResults(primesMS,"CTAX",fossilFuels,"2010")+p_primesResults(primesMS,"CTAX",fossilFuels,"2020"))/2))
   = (p_primesResults(primesMS,"CTAX",fossilFuels,"2010")+p_primesResults(primesMS,"CTAX",fossilFuels,"2020"))/2 ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e17"></a>
## p_primesResults (l. 439-441)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_BL`: p_primesResults("BL000000", pCols, pRows, pYears): Belgium plus Luxembourg (Belgium's alone for the shares, bioeShare).

```gams
p_primesResults("BL000000",pCols,pRows,pYears)
    = p_primesResults("BE000000",pCols,pRows,pYears)
    + p_primesResults("LU000000",pCols,pRows,pYears) $ (NOT SAMEAS(pCols,"bioeShare"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e18"></a>
## p_primesResults (l. 443-449)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_BL_price`: p_primesResults("BL000000", UVAP / CTAX, fossilFuels, pYears): Belgium's and Luxembourg's prices and taxes weighted by their demand, where there is demand.

```gams
p_primesResults("BL000000",pCols,fossilFuels,pYears)
    $ (  (  p_primesResults("BE000000","HCOM",fossilFuels,pYears)
          + p_primesResults("LU000000","HCOM",fossilFuels,pYears))
       $ (sameas(pCols,"UVAP") or sameas(pCols,"CTAX") ))
    = (p_primesResults("BE000000",pCols,fossilFuels,pYears) * p_primesResults("BE000000","HCOM",fossilFuels,pYears)
     + p_primesResults("LU000000",pCols,fossilFuels,pYears) * p_primesResults("LU000000","HCOM",fossilFuels,pYears))
    / (p_primesResults("BE000000","HCOM",fossilFuels,pYears) + p_primesResults("LU000000","HCOM",fossilFuels,pYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e19"></a>
## p_primesResults (l. 459-460)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_scaleCols`: p_primesResults(MS, scaleCols, Fuels, pYears): the fuel quantities from ktoe to 1000 t (p_oilEqu).

```gams
p_primesResults(MS,scaleCols,Fuels,pYears)
  = p_primesResults(MS,scaleCols,Fuels,pYears) / p_oilEqu(Fuels);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e20"></a>
## p_primesResults (l. 482-492)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_gap`: p_primesResults(MSall, pCols, pRows, pyears) without a value, with values before and after it: the mean of the series' values weighted by 1 / (distance in years squared + 0.01).

```gams
  p_primesResults(MSall,pCols,pRows,pyears) $ (     (NOT p_primesResults(MSall,pCols,pRows,pyears))
                                             and Sum(pYears1 $ (    p_primesResults(MSall,pCols,pRows,pYears1)
                                                               and (CALYEA(pYears1) GT CALYEA(pYears))),1)
                                             and Sum(pYears1 $ (    p_primesResults(MSall,pCols,pRows,pYears1)
                                                               and (CALYEA(pYears1) LT CALYEA(pYears))),1))

    =  SUM( (pyears1) $ p_primesResults(MSall,pCols,pRows,pyears1),
*                                      with wgt decreasing with distance from T=pyears...
                      p_primesResults(MSall,pCols,pRows,pyears1)/(SQR(ABS(CALYEA(pyears1)-CALYEA(pyears)))+.01))
     / SUM( (pyears1) $ p_primesResults(MSall,pCols,pRows,pyears1),
                                    1.0/(SQR(ABS(CALYEA(pyears1)-CALYEA(pyears)))+.01));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e21"></a>
## p_primesResults (l. 501-505)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_Fillyears`: p_primesResults(MSall, pCols, pRows, Fillyears) of a series with values: linear interpolation between PRIMES's year and the next (the years up to the last with biodiesel production).

```gams
p_primesResults(MSall,pCols,pRows,Fillyears) $ SUM( (pyears1) $ p_primesResults(MSall,pCols,pRows,pyears1),1)
=  p_primesResults(MSall,pCols,pRows,pYears)
+  (CALYEA(Fillyears)-CALYEA(pYears))
*  (p_primesResults(MSall,pCols,pRows,pYears+1) - p_primesResults(MSall,pCols,pRows,pYears))
/  (CALYEA(pyears+1)-CALYEA(pYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e22"></a>
## p_primesResults (l. 512-513)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_bioeShare_SECG_max`: p_primesResults(MS, "bioeShare", "SECG", yearsCur): the second generation's share at most 95%.

```gams
p_primesResults(MS,"bioeShare","SECG",yearsCur)
  = MIN(0.95,p_primesResults(MS,"bioeShare","SECG",yearsCur));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e23"></a>
## p_primesResults (l. 515-516)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_share`: p_primesResults(MS, "biodShare" / "bioeShare", "SECG" / "NAGR", yearsCur): the second generation's or the non-agricultural fuels' share of production, at most 95%, where there is production.

```gams
p_primesResults(MS,"biodShare","SECG",yearsCur) $ p_primesResults(MS,"MAPR","BIOD",yearsCur)
  = MIN(0.95,p_primesResults(MS,"SECG","BIOD",yearsCur)/p_primesResults(MS,"MAPR","BIOD",yearsCur));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e24"></a>
## p_primesResults (l. 523)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_P_DATA`: p_primesResults(MSALL, "NAGR", "BIOE" / "INDM", SECO_BIOF, expostT / exanteT): p_data's non-agricultural ethanol and industrial use (the last ex-post year's for the ex-ante years).

```gams
p_primesResults(MSALL,"NAGR","BIOE",expostT) =  P_Result(MSALL,"NAGR","BIOE",expostT,"P_DATA");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e25"></a>
## p_primesResults (l. 524)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_P_DATA`: p_primesResults(MSALL, "NAGR", "BIOE" / "INDM", SECO_BIOF, expostT / exanteT): p_data's non-agricultural ethanol and industrial use (the last ex-post year's for the ex-ante years).

```gams
p_primesResults(MSALL,"NAGR","BIOE",exanteT) =  sum(Lst_ExpostT,P_Result(MSALL,"NAGR","BIOE",Lst_ExpostT,"P_DATA"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e26"></a>
## p_primesResults (l. 530-531)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_from_share`: p_primesResults(MS, "SECG" / "SUGA", "BIOE", yearsCur): ethanol production times the second generation's or sugar's share.

```gams
p_primesResults(MS,"SECG","BIOE",yearsCur)
  = p_primesResults(MS,"MAPR","BIOE",yearsCur)*p_primesResults(MS,"bioeShare","SECG",yearsCur) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e27"></a>
## p_primesResults (l. 534-535)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_MAPR_BIOE`: p_primesResults(MS, "MAPR", "BIOE", yearsCur): ethanol production with the non-agricultural ethanol.

```gams
p_primesResults(MS,"MAPR","BIOE",yearsCur)
  = p_primesResults(MS,"MAPR","BIOE",yearsCur) + p_primesResults(MS,"NAGR","BIOE",yearsCur) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e28"></a>
## p_primesResults (l. 538-539)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_share`: p_primesResults(MS, "biodShare" / "bioeShare", "SECG" / "NAGR", yearsCur): the second generation's or the non-agricultural fuels' share of production, at most 95%, where there is production.

```gams
p_primesResults(MS,"bioeShare","SECG",yearsCur) $ p_primesResults(MS,"MAPR","BIOE",yearsCur)
  = MIN(0.95,p_primesResults(MS,"SECG","BIOE",yearsCur)/p_primesResults(MS,"MAPR","BIOE",yearsCur));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e29"></a>
## p_primesResults (l. 541-542)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_share`: p_primesResults(MS, "biodShare" / "bioeShare", "SECG" / "NAGR", yearsCur): the second generation's or the non-agricultural fuels' share of production, at most 95%, where there is production.

```gams
p_primesResults(MS,"bioeShare","NAGR",yearsCur) $ p_primesResults(MS,"MAPR","BIOE",yearsCur)
  = MIN(0.95,p_primesResults(MS,"NAGR","BIOE",yearsCur)/p_primesResults(MS,"MAPR","BIOE",yearsCur));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e30"></a>
## p_primesResults (l. 544-550)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_bioeShare_stocks_MS`: p_primesResults(MS, "bioeShare", SUGA / CERE, yearsCur): the feedstock's share of the cereal and sugar shares, times the first generation's share (one less the second generation's and the non-agricultural's, at least 0.05).

```gams
  p_primesResults(MS,"bioeShare",pRows,yearsCur) $ ( (SAMEAS(pRows,"SUGA") or SAMEAS(pRows,"CERE"))
                                                 $ (  p_primesResults(MS,"bioeShare","CERE",yearsCur)
                                                    + p_primesResults(MS,"bioeShare","SUGA",yearsCur)))
    = p_primesResults(MS,"bioeShare",pRows,yearsCur)
    / (p_primesResults(MS,"bioeShare","CERE",yearsCur) + p_primesResults(MS,"bioeShare","SUGA",yearsCur))
*     for feasibility reasons, we maintain at least 5% first generation biofuels.
    * MAX(0.05,1.-p_primesResults(MS,"bioeShare","SECG",yearsCur)-p_primesResults(MS,"bioeShare","NAGR",yearsCur));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e31"></a>
## p_primesResults (l. 563-569)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_WOIL_Fillyears`: p_primesResults(MSALL, "BIOF", "WOIL", Fillyears) of 2006-2014 with a 2015 value: at most the line between 2005 and 2015.

```gams
p_primesResults(MSALL,"BIOF","WOIL",Fillyears) $ p_primesResults(MSALL,"BIOF","WOIL","2015")

  = min(p_primesResults(MSALL,"BIOF","WOIL",Fillyears),
        p_primesResults(MSALL,"BIOF","WOIL","2005")
     +  (CALYEA(Fillyears)-CALYEA("2005"))
     *  (p_primesResults(MSALL,"BIOF","WOIL","2015") - p_primesResults(MSALL,"BIOF","WOIL","2005"))
     /  (CALYEA("2015")-CALYEA("2005")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e32"></a>
## p_primesResults (l. 574-575)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_BIOF_VOIL`: p_primesResults(MSALL, "BIOF", "VOIL", yearsCur): pure vegetable oils at least 5% of waste oil.

```gams
p_primesResults(MSALL,"BIOF","VOIL",yearsCur)
  = MAX(p_primesResults(MSALL,"BIOF","VOIL",yearsCur),p_primesResults(MSALL,"BIOF","WOIL",yearsCur)*0.05);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e33"></a>
## p_primesResults (l. 585-589)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_NAGR_BIOD`: p_primesResults(MSALL, "NAGR", "BIOD", yearsCur): the first generation biodiesel times waste oil's share of the oils, not below zero, where there are oils.

```gams
p_primesResults(MSALL,"NAGR","BIOD",yearsCur)
  $(p_primesResults(MSALL,"BIOF","WOIL",yearsCur)+p_primesResults(MSALL,"BIOF","VOIL",yearsCur))
  =  MAX(0,(p_primesResults(MSALL,"MAPR","BIOD",yearsCur) *(1- p_primesResults(MSALL,"biodShare","SECG",yearsCur)))
           *p_primesResults(MSALL,"BIOF","WOIL",yearsCur)
         / (p_primesResults(MSALL,"BIOF","WOIL",yearsCur)+p_primesResults(MSALL,"BIOF","VOIL",yearsCur)));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e34"></a>
## p_primesResults (l. 591-592)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_share`: p_primesResults(MS, "biodShare" / "bioeShare", "SECG" / "NAGR", yearsCur): the second generation's or the non-agricultural fuels' share of production, at most 95%, where there is production.

```gams
p_primesResults(MS,"biodShare","NAGR",yearsCur) $ p_primesResults(MS,"MAPR","BIOD",yearsCur)
  = MIN(0.95,p_primesResults(MS,"NAGR","BIOD",yearsCur)/p_primesResults(MS,"MAPR","BIOD",yearsCur));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e35"></a>
## p_primesResults (l. 596)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_P_DATA`: p_primesResults(MSALL, "NAGR", "BIOE" / "INDM", SECO_BIOF, expostT / exanteT): p_data's non-agricultural ethanol and industrial use (the last ex-post year's for the ex-ante years).

```gams
p_primesResults(MSALL,"INDM",SECO_BIOF,expostT) =  P_Result(MSALL,"INDM",SECO_BIOF,expostT,"P_DATA");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e36"></a>
## p_primesResults (l. 597)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_P_DATA`: p_primesResults(MSALL, "NAGR", "BIOE" / "INDM", SECO_BIOF, expostT / exanteT): p_data's non-agricultural ethanol and industrial use (the last ex-post year's for the ex-ante years).

```gams
p_primesResults(MSALL,"INDM",SECO_BIOF,exanteT)   =  sum(Lst_ExpostT,P_Result(MSALL,"INDM",SECO_BIOF,Lst_ExpostT,"P_DATA"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e37"></a>
## p_primesResults (l. 604-605)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_copy`: p_primesResults(MSALL, "BIOF", SECO_BIOF / "DOMM", fosfuels, YearsCur): PRIMES's demand of the biofuel as its biofuel use; of the fossil fuel, its household consumption as demand.

```gams
p_primesResults(MSALL,"BIOF",SECO_BIOF,YearsCur)
  = p_primesResults(MSALL,"DOMM",SECO_BIOF,YearsCur) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e38"></a>
## p_primesResults (l. 607-608)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_DOMM_SECO_BIOF`: p_primesResults(MSALL, "DOMM", SECO_BIOF, YearsCur): industrial use plus biofuel use.

```gams
p_primesResults(MSALL,"DOMM",SECO_BIOF,YearsCur)
  = p_primesResults(MSALL,"INDM",SECO_BIOF,YearsCur)+p_primesResults(MSALL,"BIOF",SECO_BIOF,YearsCur) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e39"></a>
## p_primesResults (l. 612-613)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_copy`: p_primesResults(MSALL, "BIOF", SECO_BIOF / "DOMM", fosfuels, YearsCur): PRIMES's demand of the biofuel as its biofuel use; of the fossil fuel, its household consumption as demand.

```gams
p_primesResults(MSALL,"DOMM",fosfuels,YearsCur)
  = p_primesResults(MSALL,"HCOM",fosfuels,YearsCur) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e40"></a>
## p_primesResults (l. 641-642)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_from_share`: p_primesResults(MS, "SECG" / "SUGA", "BIOE", yearsCur): ethanol production times the second generation's or sugar's share.

```gams
p_primesResults(MS,"SUGA","BIOE",yearsCur)
  = p_primesResults(MS,"MAPR","BIOE",yearsCur)* p_primesResults(MS,"bioeShare","SUGA",yearsCur);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e41"></a>
## p_primesResults (l. 654-658)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/primes_results.py`, `p_primesResults_CERE_BIOE`: p_primesResults(MS, "CERE", "BIOE", yearsCur): ethanol from cereals, production less sugar's, the second generation's and the non-agricultural's, not below zero.

```gams
p_primesResults(MS,"CERE","BIOE",yearsCur)
  = max(0,p_primesResults(MS,"MAPR","BIOE",yearsCur)
         -p_primesResults(MS,"SUGA","BIOE",yearsCur)
         -p_primesResults(MS,"SECG","BIOE",yearsCur)
         -p_primesResults(MS,"NAGR","BIOE",yearsCur));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e42"></a>
## p_expertSupprt (l. 667-669)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_expostT`: p_expertSupprt(MSIncl, S_colsEst, S_RowsEst, expostT, "Absolute"): p_data of the biofuel rows and columns.

```gams
p_expertSupprt(MSIncl,S_colsEst,S_RowsEst,expostT,"Absolute") $ ( P_Result(MSIncl,S_colsEst,S_RowsEst,expostT,"P_DATA")
                                                                $ (BiorowsCoco(s_rowsEst) or BioColsCoco(s_ColsEst)))
  = P_Result(MSIncl,S_colsEst,S_RowsEst,expostT,"P_DATA");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e43"></a>
## p_expertSupprt (l. 677-679)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_PRIMES_change`: p_expertSupprt(MSINCL, DOMM / MAPR, SECO_BIOF, exAnteT, "Absolute"): PRIMES's value moved by the difference of p_data and PRIMES in %BASprimes%, at least 1E-14.

```gams
p_expertSupprt(MSINCL,"DOMM",SECO_BIOF,exAnteT,"Absolute")
  = MAX(1e-14,p_primesResults(MSINCL,"DOMM",SECO_BIOF,exAnteT)
  + (P_Result(MSINCL,"DOMM",Seco_Biof,"%BASprimes%","P_DATA")-p_primesResults(MSINCL,"DOMM",SECO_BIOF,"%BASprimes%"))) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e44"></a>
## P_expertSupprt (l. 682-683)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_expertSupprt_INDM`: P_expertSupprt(MSINCL, "INDM", SECO_BIOF, exAnteT, "Absolute"): PRIMES's industrial use, at most demand, at least 1E-14.

```gams
P_expertSupprt(MSINCL,"INDM",SECO_BIOF,exAnteT,"Absolute")
  = MAX(1e-14,MIN(p_primesResults(MSINCL,"INDM",SECO_BIOF,exAnteT),p_expertSupprt(MSINCL,"DOMM",SECO_BIOF,exAnteT,"Absolute")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e45"></a>
## p_expertSupprt (l. 686-688)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_BIOF_SECO_BIOF`: p_expertSupprt(MSINCL, "BIOF", SECO_BIOF, exAnteT, "Absolute"): demand less industrial use, at least 1E-14.

```gams
p_expertSupprt(MSINCL,"BIOF",SECO_BIOF,exAnteT,"Absolute")
  = MAX(1e-14,p_expertSupprt(MSINCL,"DOMM",SECO_BIOF,exAnteT,"Absolute")
            - p_expertSupprt(MSINCL,"INDM",SECO_BIOF,exAnteT,"Absolute"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e46"></a>
## P_expertSupprt (l. 693-695)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_PRIMES_change`: p_expertSupprt(MSINCL, DOMM / MAPR, SECO_BIOF, exAnteT, "Absolute"): PRIMES's value moved by the difference of p_data and PRIMES in %BASprimes%, at least 1E-14.

```gams
P_expertSupprt(MSINCL,"MAPR",SECO_BIOF,exAnteT,"Absolute")
  = MAX(1e-14,p_primesResults(MSINCL,"MAPR",SECO_BIOF,exAnteT)
  + (P_Result(MSINCL,"MAPR",Seco_Biof,"%BASprimes%","P_DATA")-p_primesResults(MSINCL,"MAPR",SECO_BIOF,"%BASprimes%")) ) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e47"></a>
## P_expertSupprt (l. 810-813)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_expertSupprt_NTRD`: P_expertSupprt(MSINCL, "NTRD", SECO_BIOF, exAnteT, "Absolute"): production less biofuel and industrial use.

```gams
P_expertSupprt(MSINCL,"NTRD",SECO_BIOF,exAnteT,"Absolute")
  = P_expertSupprt(MSINCL,"MAPR",SECO_BIOF,exAnteT,"Absolute")
  - P_expertSupprt(MSINCL,"BIOF",SECO_BIOF,exAnteT,"Absolute")
  - P_expertSupprt(MSINCL,"INDM",SECO_BIOF,exAnteT,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e48"></a>
## P_expertSupprt (l. 815-816)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_expertSupprt_NTRD_BASprimes`: P_expertSupprt(MSINCL, "NTRD", SECO_BIOF, "%BASprimes%", "Absolute"): p_data's exports less imports.

```gams
P_expertSupprt(MSINCL,"NTRD",SECO_BIOF,"%BASprimes%","Absolute")
  = P_Result(MSINCL,"EXPT",Seco_Biof,"%BASprimes%","P_DATA") - P_Result(MSINCL,"IMPT",Seco_Biof,"%BASprimes%","P_DATA") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e49"></a>
## p_expertSupprt (l. 820-825)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_trade_up`: p_expertSupprt(MSINCL, "EXPT", SECO_BIOF, EXANTET, "Absolute") where net trade is at least %BASprimes%'s: p_data's exports plus the change of net trade.

```gams
p_expertSupprt(MSINCL,"EXPT",SECO_BIOF,EXANTET,"Absolute")
   $ (   p_expertSupprt(MSINCL,"NTRD",SECO_BIOF,exAnteT,"Absolute")
      Ge p_expertSupprt(MSINCL,"NTRD",SECO_BIOF,"%BASprimes%","Absolute"))
  = P_Result(MSINCL,"EXPT",Seco_Biof,"%BASprimes%","P_DATA")
  + (  p_expertSupprt(MSINCL,"NTRD",SECO_BIOF,exAnteT,"Absolute")
     - p_expertSupprt(MSINCL,"NTRD",SECO_BIOF,"%BASprimes%","Absolute"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e50"></a>
## p_expertSupprt (l. 827-830)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_trade_base`: p_expertSupprt(MSINCL, IMPT / EXPT, SECO_BIOF, EXANTET, "Absolute") on the other side: p_data's %BASprimes% imports or exports.

```gams
p_expertSupprt(MSINCL,"IMPT",SECO_BIOF,EXANTET,"Absolute")
   $ (   p_expertSupprt(MSINCL,"NTRD",SECO_BIOF,exAnteT,"Absolute")
      Ge p_expertSupprt(MSINCL,"NTRD",SECO_BIOF,"%BASprimes%","Absolute"))
  = P_Result(MSINCL,"IMPT",Seco_Biof,"%BASprimes%","P_DATA");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e51"></a>
## p_expertSupprt (l. 832-837)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_trade_down`: p_expertSupprt(MSINCL, "IMPT", SECO_BIOF, EXANTET, "Absolute") where net trade is below %BASprimes%'s: p_data's imports less the change of net trade.

```gams
p_expertSupprt(MSINCL,"IMPT",SECO_BIOF,EXANTET,"Absolute")
   $ (   p_expertSupprt(MSINCL,"NTRD",SECO_BIOF,exAnteT,"Absolute")
      LT p_expertSupprt(MSINCL,"NTRD",SECO_BIOF,"%BASprimes%","Absolute"))
  = P_Result(MSINCL,"IMPT",Seco_Biof,"%BASprimes%","P_DATA")
  - (  p_expertSupprt(MSINCL,"NTRD",SECO_BIOF,exAnteT,"Absolute")
     - p_expertSupprt(MSINCL,"NTRD",SECO_BIOF,"%BASprimes%","Absolute"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e52"></a>
## p_expertSupprt (l. 839-842)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_trade_base`: p_expertSupprt(MSINCL, IMPT / EXPT, SECO_BIOF, EXANTET, "Absolute") on the other side: p_data's %BASprimes% imports or exports.

```gams
p_expertSupprt(MSINCL,"EXPT",SECO_BIOF,EXANTET,"Absolute")
  $ (   p_expertSupprt(MSINCL,"NTRD",SECO_BIOF,exAnteT,"Absolute")
     LT p_expertSupprt(MSINCL,"NTRD",SECO_BIOF,"%BASprimes%","Absolute"))
  = P_Result(MSINCL,"EXPT",Seco_Biof,"%BASprimes%","P_DATA") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e53"></a>
## p_expertSupprt (l. 844)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_NTRD_BASprimes_removed`: p_expertSupprt(MSINCL, "NTRD", SECO_BIOF, "%BASprimes%", "Absolute"): removed once used.

```gams
p_expertSupprt(MSINCL,"NTRD",SECO_BIOF,"%BASprimes%","Absolute") = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e54"></a>
## p_expertSupprt (l. 855-858)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_SECG`: p_expertSupprt(MSINCL, "SECG", BIOD / BIOE, exAnteT, "Absolute"): production times PRIMES's second generation share, at least 1E-14.

```gams
  p_expertSupprt(MSINCL,"SECG","BIOD",exAnteT,"Absolute")
*     Note: minimum value triggers fixation to zero in biofuel_bounds.gms
    = MAX(1.E-14,  p_expertSupprt(MSINCL,"MAPR","BIOD",exAnteT,"Absolute")
                 * p_primesResults(MSINCL,"biodShare","SECG",exAnteT)      );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e55"></a>
## p_expertSupprt (l. 860-862)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_SECG`: p_expertSupprt(MSINCL, "SECG", BIOD / BIOE, exAnteT, "Absolute"): production times PRIMES's second generation share, at least 1E-14.

```gams
p_expertSupprt(MSINCL,"SECG","BIOE",exAnteT,"Absolute")
  = MAX(1.E-14,  p_expertSupprt(MSINCL,"MAPR","BIOE",exAnteT,"Absolute")
               * p_primesResults(MSINCL,"bioeShare","SECG",exAnteT)      );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e56"></a>
## p_expertSupprt (l. 867-873)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_NECR_LEVL`: p_expertSupprt(MSINCL, "NECR", "LEVL", exAnteT, "Absolute") where PRIMES has lignocellulosic crops: Step 1's set-aside (not below zero) plus PRIMES's area.

```gams
  p_expertSupprt(MSINCL,"NECR","LEVL",exAnteT,"Absolute") $  p_primesResults(MSINCL,"LIGN","LEVL",exAnteT)
    = MAX(0,P_Result(MSINCL,"TSET","LEVL",exAnteT,"step1"))
    + p_primesResults(MSINCL,"LIGN","LEVL",exAnteT) * (1
* --  For Ecampa2 baseline it appears useful to introduce a cut factor (declining from ~0.9 in 2020 to ~0.5 in 2050)
$ifi %aglinkTightLink%==on                              -0.99**max(0,(calyea(exanteT)-calyea("2015"))*2)
$ifi %stronglycutNECR%==on                              -0.999**max(0,(calyea(exanteT)-calyea("2015"))*2)
                                                      );
```

Departures from CAPRI: the factor (1) is not written (%aglinkTightLink% and %stronglycutNECR% off: their cut factors are not in the reference run); the domain condition and the loops in the caller (biofuel_trends.trends).

<a id="e57"></a>
## p_expertSupprt (l. 877-879)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_NECR_LEVL_EPS`: p_expertSupprt(MSINCL, "NECR", "LEVL", exAnteT, "Absolute") without a value where another ex-ante year has one: EPS (the caller stores it as such).

```gams
p_expertSupprt(MSINCL,"NECR","LEVL",exAnteT,"Absolute")
  $ (    (NOT p_expertSupprt(MSINCL,"NECR","LEVL",exAnteT,"Absolute"))
     and SUM(exAnte1, p_expertSupprt(MSINCL,"NECR","LEVL",exante1,"Absolute"))) = EPS;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e58"></a>
## p_expertSupprt (l. 883-889)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_NECR_LEVL_NT2Est`: p_expertSupprt(NT2Est, "NECR", "LEVL", exante, "Absolute") of a NUTS 2 region not a member state: its member state's new energy crops per ha of UAAR times its own UAAR (BASM).

```gams
p_expertSupprt(NT2Est,"NECR","LEVL",exante,"Absolute")
 $ ( (NOT SUM(SAMEAS(NT2Est,MS),1)) and (SUM(MS $ MAP_RR(MS,NT2Est),
                p_result(MS,"UAAR","LEVL",exante,"BASM"))))
 = SUM(MAP_RR(MS,NT2Est),
         p_expertSupprt(MS,"NECR","LEVL",exante,"Absolute")
        /p_result(MS,"UAAR","LEVL",exante,"BASM"))
   * p_result(NT2Est,"UAAR","LEVL",exante,"BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e59"></a>
## p_expertSupprt (l. 892-893)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_NECR_LEVL_TrustLevl`: p_expertSupprt(rEst, "NECR", "LEVL", exante, "TrustLevl") where there is a level: 10.

```gams
p_expertSupprt(rEst,"NECR","LEVL",exante,"TrustLevl")
  $  p_expertSupprt(rEst,"NECR","LEVL",exante,"Absolute") = 10;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e60"></a>
## p_expertSupprt (l. 898-899)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_NECR_OCRO`: p_expertSupprt(rEst, "NECR", "OCRO", exante, "Absolute") where there is a level: the revenue, 250 EUR/ha.

```gams
p_expertSupprt(rEst,"NECR","OCRO",exante,"Absolute")
  $    p_expertSupprt(rEst,"NECR","LEVL",exante,"Absolute") = 250;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e61"></a>
## P_DATA (l. 901)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_DATA_nObs`: P_DATA(., "nObs") = 1 of the new series: where there is an ex-ante support (the new energy crops' level for their LEVL and OCRO; the feedstock use for PRCB and PRCBY) and no nObs yet. Returns whether nObs is set.

```gams
P_DATA(rEst,"NECR","LEVL","nObs") $ (SUM(exAnte,p_expertSupprt(rEst,"NECR","LEVL",exAnte,"Absolute"))) = 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e62"></a>
## P_DATA (l. 902)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_DATA_nObs`: P_DATA(., "nObs") = 1 of the new series: where there is an ex-ante support (the new energy crops' level for their LEVL and OCRO; the feedstock use for PRCB and PRCBY) and no nObs yet. Returns whether nObs is set.

```gams
P_DATA(rEst,"NECR","OCRO","nObs") $ (SUM(exAnte,p_expertSupprt(rEst,"NECR","LEVL",exAnte,"Absolute"))) = 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e63"></a>
## P_expertSupprt (l. 945-950)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_expertSupprt_NAGR`: P_expertSupprt(MSINCL, "NAGR", BIOE / BIOD, exAnteT, "Absolute") where PRIMES has non-agricultural fuels: p_data's %BASprimes% moved by PRIMES's change, at most production times PRIMES's share, at least 1E-14.

```gams
P_expertSupprt(MSINCL,"NAGR","BIOE",exAnteT,"Absolute") $ p_primesResults(MSINCL,"NAGR","BIOE",exAnteT)
  =  MAX(1e-14,MIN(   P_Result(MSINCL,"NAGR","BIOE","%BASprimes%","P_DATA")
                   +  p_primesResults(MSINCL,"NAGR","BIOE",exAnteT)
                   -  p_primesResults(MSINCL,"NAGR","BIOE","%BASprimes%"),
                      p_expertSupprt(MSINCL,"MAPR","BIOE",exAnteT,"Absolute")
                    * p_primesResults(MSINCL,"bioeShare","NAGR",exAnteT)));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e64"></a>
## P_expertSupprt (l. 952-957)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_expertSupprt_NAGR`: P_expertSupprt(MSINCL, "NAGR", BIOE / BIOD, exAnteT, "Absolute") where PRIMES has non-agricultural fuels: p_data's %BASprimes% moved by PRIMES's change, at most production times PRIMES's share, at least 1E-14.

```gams
P_expertSupprt(MSINCL,"NAGR","BIOD",exAnteT,"Absolute") $ p_primesResults(MSINCL,"NAGR","BIOD",exAnteT)
  =  MAX(1e-14,MIN(   P_Result(MSINCL,"NAGR","BIOD","%BASprimes%","P_DATA")
                   +  p_primesResults(MSINCL,"NAGR","BIOD",exAnteT)
                   -  p_primesResults(MSINCL,"NAGR","BIOD","%BASprimes%"),
                      p_expertSupprt(MSINCL,"MAPR","BIOD",exAnteT,"Absolute")
                    * p_primesResults(MSINCL,"biodShare","NAGR",exAnteT)));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e65"></a>
## P_expertSupprt (l. 986-992)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_expertSupprt_PRCB`: P_expertSupprt(MSINCL, "PRCB", bioStock, exante, "Absolute") without a value: the extraction rates summed over the fuels, moved by Aglink's yield changes (p_BFyld against %BASprimes%) of the feedstock's group (wheat, coarse grains, sugar beet, vegetable oils).

```gams
P_expertSupprt(MSINCL,"PRCB",bioStock,exante,"Absolute") $ (NOT P_expertSupprt(MSINCL,"PRCB",bioStock,exante,"Absolute"))
  =  sum(seco_bioF,p_extrRates(seco_bioF,bioStock))
    * (1 + (p_BFyld('WT','ET',exante)/p_BFyld('WT','ET',"%BASprimes%")-1) $ SAMEAS(bioStock,"SWHE")
         + (p_BFyld('CG','ET',exante)/p_BFyld('CG','ET',"%BASprimes%")-1) $ (SAMEAS(bioStock,"BARL") or SAMEAS(bioStock,"RYEM") or SAMEAS(bioStock,"OATS")
                                                                     or SAMEAS(bioStock,"OCER") or SAMEAS(bioStock,"MAIZ"))
         + (p_BFyld('SBE','ET',exante)/p_BFyld('SBE','ET',"%BASprimes%")-1) $ SAMEAS(bioStock,"SUGA")
         + (p_BFyld('VL','BD',exante)/p_BFyld('VL','BD',"%BASprimes%")-1) $ bioStockOilP(bioStock));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e66"></a>
## P_expertSupprt (l. 995-996)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_expertSupprt_PRCBY`: P_expertSupprt(MSINCL, "PRCBY", bioStock, exAnte, "Absolute") without a value: the by-products' yields (p_byProduct) summed.

```gams
P_expertSupprt(MSINCL,"PRCBY",bioStock,exAnte,"Absolute") $ (NOT P_expertSupprt(MSINCL,"PRCBY",bioStock,exAnte,"Absolute"))
  =  sum(Bio_By,p_byProduct(bio_By,bioStock));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e67"></a>
## P_expertSupprt (l. 1001-1008)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_expertSupprt_PRCB_after_lst_dgagri`: P_expertSupprt(MSINCL, "PRCB", bioStock, exAnteT, "Absolute") after %lst_dgagri%: its last value extrapolated by the change since 2020 (else the first ex-ante year), where it has one.

```gams
P_expertSupprt(MSINCL,"PRCB",bioStock,exAnteT,"Absolute") $ (  ( CALYEA(exAnteT) GT SUM(Lst_DgAgri, CALYEA(Lst_DgAgri)) )
                                                           and SUM(Lst_DgAgri, P_expertSupprt(MSINCL,"PRCB",bioStock,Lst_DgAgri,"Absolute")))
  = SUM(Lst_DgAgri, P_expertSupprt(MSINCL,"PRCB",bioStock,Lst_DgAgri,"Absolute"))
  * (1 + (SUM(Lst_DgAgri, P_expertSupprt(MSINCL,"PRCB",bioStock,Lst_DgAgri,"Absolute"))
         /( P_expertSupprt(MSINCL,"PRCB",bioStock,"2020","Absolute")                     $ (    exanteT("2020"))
          + sum(fst_exante,P_expertSupprt(MSINCL,"PRCB",bioStock,fst_exante,"Absolute")) $ (not exanteT("2020")))- 1)
       * (ordt(EXANTET) - ordT("%lst_dgagri%"))
       / ( ordT("%lst_dgagri%") - ordT("2020") $ exanteT("2020") - ordT("Fst_exAnte")  $ (not exanteT("2020"))));
```

Departures from CAPRI: CAPRI's ordT differences are taken as the calendar years' (the time set has every year); the domain condition and the loops in the caller (biofuel_trends.trends).

<a id="e68"></a>
## P_expertSupprt (l. 1010-1011)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_expertSupprt_PRCBY_after_lst_dgagri`: P_expertSupprt(MSINCL, "PRCBY", bioStock, exAnteT, "Absolute") after %lst_dgagri%: its last value.

```gams
P_expertSupprt(MSINCL,"PRCBY",bioStock,exAnteT,"Absolute") $ (CALYEA(exAnteT) GT SUM(Lst_DgAgri, CALYEA(Lst_DgAgri)) )
  = SUM(Lst_DgAgri, P_expertSupprt(MSINCL,"PRCBY",bioStock,Lst_DgAgri,"Absolute"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e69"></a>
## p_expertSupprt (l. 1073)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_BIOF_TWIN`: p_expertSupprt(MSIncl, "BIOF", "TWIN", exAnteT, "Absolute"): p_data's ethanol from wine of %BASprimes%.

```gams
p_expertSupprt(MSIncl,"BIOF","TWIN",exAnteT,"Absolute") = P_Result(MSIncl,"BIOF","TWIN","%BASprimes%","P_DATA");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e70"></a>
## p_expertSupprt (l. 1109-1112)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `p_expertSupprt_BIOF_SUGA`: p_expertSupprt(MSIncl, "BIOF", "SUGA", exanteT, "Absolute") with a processing coefficient (no supports from KWS): %BASprimes%'s sugar use plus PRIMES's change of sugar ethanol over the coefficient, not below zero.

```gams
p_expertSupprt(MSIncl,"BIOF","SUGA",exanteT,"Absolute") $  p_expertSupprt(MSIncl,"PRCB","SUGA",exAnteT,"Absolute")
    = Max(0,   p_expertSupprt(MSIncl,"BIOF","SUGA","%BASprimes%","Absolute")
            + (p_primesResults(MSIncl,"SUGA","BIOE",exanteT) - p_primesResults(MSIncl,"SUGA","BIOE","%BASprimes%"))
             / p_expertSupprt(MSIncl,"PRCB","SUGA",exAnteT,"Absolute"))  ;
```

Departures from CAPRI: KWS's branch (l. 1077-1103, where an ex-ante sugar use is already there) is not ported: not reached in the reference run (the caller raises); the domain condition and the loops in the caller (biofuel_trends.trends).

<a id="e71"></a>
## p_agrFuel (l. 1154-1168)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/stock_shares.py`, `p_agrFuel`: p_agrFuel(MSIncl, runBio, exanteT) with production: the fuel from agricultural feedstocks, production less second generation and non-agricultural fuels (and for ethanol the sugar and wine ethanol already fixed), at least 1E-14.

```gams
    p_agrFuel(MSIncl,runBio,exanteT) $ p_expertSupprt(MSIncl,"MAPR",runBio,exanteT,"Absolute")
*                    Total production
      = MAX(1e-14,   p_expertSupprt(MSIncl,"MAPR",runBio,exanteT,"Absolute")
*                  - second generation fuels
                   - p_expertSupprt(MSIncl,"SECG",runBio,exanteT,"Absolute")
*                  - biofuels not based on agricultural sources
                   - p_expertSupprt(MSIncl,"NAGR",runBio,exanteT,"Absolute")
                   -(
*                    - sugar based bioethanol already fixed
                       p_expertSupprt(MSIncl,"BIOF","SUGA",exanteT,"Absolute")
                     * p_expertSupprt(MSIncl,"PRCB","SUGA",exanteT,"Absolute")
*                    - fixed base period ethanol from wine
                     + p_expertSupprt(MSIncl,"BIOF","TWIN",exanteT,"Absolute")
                     * p_expertSupprt(MSIncl,"PRCB","TWIN",exanteT,"Absolute")) $ SAMEAS(RUNBIO,"BIOE") )
                                     ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e72"></a>
## p_stockShare (l. 1172-1180)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/stock_shares.py`, `p_stockShare_expostT`: p_stockShare(MSIncl, runStock, expostT): the stock's share of the fuel from its stocks (PRCB x BIOF of p_data), where both are nonzero.

```gams
p_stockShare(MSIncl,runStock,expostT)
  $ (    SUM(STOCK_TO_FUEL(runStock1,runBio), P_Result(MSIncl,"PRCB",runStock1,expostT,"P_DATA")
                                             *P_Result(MSIncl,"BIOF",runStock1,expostT,"P_DATA"))
     and SUM(STOCK_TO_FUEL(runStock,runBio),  P_Result(MSIncl,"PRCB",runStock,expostT,"P_DATA")
                                             *P_Result(MSIncl,"BIOF",runStock,expostT,"P_DATA")))
  = SUM(STOCK_TO_FUEL(runStock,runBio), P_Result(MSIncl,"PRCB",runStock,expostT,"P_DATA")
                                        *P_Result(MSIncl,"BIOF",runStock,expostT,"P_DATA"))
  / SUM(STOCK_TO_FUEL(runStock1,runBio), P_Result(MSIncl,"PRCB",runStock1,expostT,"P_DATA")
                                        *P_Result(MSIncl,"BIOF",runStock1,expostT,"P_DATA"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e73"></a>
## p_stockShare (l. 1184-1186)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/stock_shares.py`, `p_stockShare_exanteT`: p_stockShare(MSIncl, runStock, exanteT) of a stock with a processing coefficient in %BASprimes%: that year's share.

```gams
p_stockShare(MSIncl,runStock,exanteT)
  $ SUM(STOCK_TO_FUEL(runStock,runBio), P_Result(MSIncl,"PRCB",runStock,"%BASprimes%","P_DATA"))
      = p_stockShare(MSIncl,runStock,"%BASprimes%");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e74"></a>
## p_stockShare (l. 1189-1192)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/stock_shares.py`, `p_stockShare_potential`: p_stockShare(MSIncl, runStock, exanteT) of a stock whose DOMM has nObs: at least p_potentialStocks.

```gams
p_stockShare(MSIncl,runStock,exanteT)
  $  (SUM(STOCK_TO_FUEL(runStock,runBio),P_DATA(MSIncl,"DOMM",runStock,"nObs")))
  = SUM(STOCK_TO_FUEL(runStock,runBio) , MAX(p_stockShare(MSIncl,runStock,exanteT),
                                             p_potentialStocks(MSIncl,runStock))  );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e75"></a>
## p_stockShare (l. 1196-1197)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/stock_shares.py`, `p_stockShare_runBio`: p_stockShare(MSIncl, runBio, exanteT): the fuel's stocks' shares summed.

```gams
p_stockShare(MSIncl,runBio,exanteT)
 = SUM(STOCK_TO_FUEL(runStock1,runBio),p_stockShare(MSIncl,runStock1,exanteT)) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e76"></a>
## p_stockShare (l. 1200-1205)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/stock_shares.py`, `p_stockShare_normalised`: p_stockShare(MSIncl, runStock, exanteT): the stock's share over the fuel's sum, where both are nonzero.

```gams
p_stockShare(MSIncl,runStock,exanteT)
  $ (    SUM(STOCK_TO_FUEL(runStock,runBio),p_stockShare(MSIncl,runBio,exanteT))
     and SUM(STOCK_TO_FUEL(runStock,runBio),p_stockShare(MSIncl,runStock,exanteT)))

  = SUM(STOCK_TO_FUEL(runStock,runBio),p_stockShare(MSIncl,runStock,exanteT))
  / SUM(STOCK_TO_FUEL(runStock,runBio),p_stockShare(MSIncl,runBio,exanteT))  ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e77"></a>
## p_expertSupprt (l. 1210-1218)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/stock_shares.py`, `p_expertSupprt_BIOF_runStock`: p_expertSupprt(MSIncl, "BIOF", runStock, exanteT, "Absolute") with a processing coefficient: the fuel from agricultural feedstocks times the stock's share over the coefficient.

```gams
    p_expertSupprt(MSIncl,"BIOF",runStock,exanteT,"Absolute")
       $ SUM(STOCK_TO_FUEL(runStock,runBio), p_expertSupprt(MSIncl,"PRCB",runStock,exanteT,"Absolute"))

*       - Baseline MAPR - NAGR - SECG of respective biofuel
        = (SUM(STOCK_TO_FUEL(runStock,runBio),p_agrFuel(MSIncl,runBio,exanteT))
*       - multiplied with shares
        * p_stockShare(MSIncl,runStock,exanteT))
*       - divided by processing coefficient
        / p_expertSupprt(MSIncl,"PRCB",runStock,exanteT,"Absolute")  ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e78"></a>
## p_expertSupprt (l. 1224-1227)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/ddgs.py`, `p_expertSupprt_MAPR_DDGS`: p_expertSupprt(MSIncl, "MAPR", "DDGS", exanteT, "Absolute"): the by-product yields times the feedstock use, summed over the stocks giving DDGS.

```gams
p_expertSupprt(MSIncl,"MAPR","DDGS",exanteT,"Absolute")
   $ SUM(STOCK_TO_BY(OSECO,"DDGS"), p_expertSupprt(MSIncl,"PRCBY",OSECO,exanteT,"Absolute"))
   = SUM(STOCK_TO_BY(OSECO,"DDGS"), p_expertSupprt(MSIncl,"PRCBY",OSECO,exanteT,"Absolute")
   * p_expertSupprt(MSIncl,"BIOF",OSECO,exanteT,"Absolute") );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e79"></a>
## p_expertSupprt (l. 1232-1236)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/ddgs.py`, `p_expertSupprt_FEDM_DDGS`: p_expertSupprt(MSIncl, "FEDM", "DDGS", exanteT, "Absolute"): DDGS production times one less its share of DDGS and the feed protein (GROF.FPRO of BASM).

```gams
p_expertSupprt(MSIncl,"FEDM","DDGS",exanteT,"Absolute")
     $ (p_expertSupprt(MSIncl,"MAPR","DDGS",exanteT,"Absolute")+P_Result(MSIncl,"GROF","FPRO",exanteT,"BASM"))
     = p_expertSupprt(MSIncl,"MAPR","DDGS",exanteT,"Absolute")
     * (1. - p_expertSupprt(MSIncl,"MAPR","DDGS",exanteT,"Absolute")
           /(p_expertSupprt(MSIncl,"MAPR","DDGS",exanteT,"Absolute")+P_Result(MSIncl,"GROF","FPRO",exanteT,"BASM")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e80"></a>
## p_expertSupprt (l. 1238)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/ddgs.py`, `p_expertSupprt_DOMM_DDGS`: p_expertSupprt(MSIncl, "DOMM", "DDGS", exanteT, "Absolute"): its feed use.

```gams
p_expertSupprt(MSIncl,"DOMM","DDGS",exanteT,"Absolute") = p_expertSupprt(MSIncl,"FEDM","DDGS",exanteT,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e81"></a>
## p_expertSupprt (l. 1240-1241)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/ddgs.py`, `p_expertSupprt_NTRD_DDGS`: p_expertSupprt(MSIncl, "NTRD", "DDGS", exanteT, "Absolute") with production: production less demand.

```gams
p_expertSupprt(MSIncl,"NTRD","DDGS",exanteT,"Absolute") $ p_expertSupprt(MSIncl,"MAPR","DDGS",exanteT,"Absolute")
    = p_expertSupprt(MSIncl,"MAPR","DDGS",exanteT,"Absolute") - p_expertSupprt(MSIncl,"DOMM","DDGS",exanteT,"Absolute") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e82"></a>
## p_expertSupprt (l. 1245-1246)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/ddgs.py`, `p_expertSupprt_IMPT_DDGS`: p_expertSupprt(MSIncl, "IMPT", "DDGS", exanteT, "Absolute") with feed use: 5% of production, at least 1E-12.

```gams
p_expertSupprt(MSIncl,"IMPT","DDGS",exanteT,"Absolute") $ p_expertSupprt(MSIncl,"FEDM","DDGS",exanteT,"Absolute")
    = MAX(1.E-12,0.05*p_expertSupprt(MSIncl,"MAPR","DDGS",exanteT,"Absolute"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e83"></a>
## p_expertSupprt (l. 1247-1248)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/ddgs.py`, `p_expertSupprt_EXPT_DDGS`: p_expertSupprt(MSIncl, "EXPT", "DDGS", exanteT, "Absolute"): imports plus net trade.

```gams
p_expertSupprt(MSIncl,"EXPT","DDGS",exanteT,"Absolute")
                          = p_expertSupprt(MSIncl,"IMPT","DDGS",exanteT,"Absolute")+p_expertSupprt(MSIncl,"NTRD","DDGS",exanteT,"Absolute") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e84"></a>
## p_expertSupprt (l. 1253-1254)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/small_and_fossil.py`, `p_expertSupprt_BIOF_small`: p_expertSupprt(MSIncl, "BIOF", bioStock, exanteT, "Absolute") below 0.01: removed (CAPRI's statement twice).

```gams
p_expertSupprt(MSIncl,"BIOF",bioStock,exanteT,"Absolute")
  $ ABS(p_expertSupprt(MSIncl,"BIOF",bioStock,exanteT,"Absolute") lt 0.01) = 0;
```

Departures from CAPRI: CAPRI's condition ABS(x lt 0.01) is the comparison's truth (x below 0.01, negative values included); the port tests x < 0.01 once, the second statement finding nothing left; the domain condition and the loops in the caller (biofuel_trends.trends).

<a id="e85"></a>
## p_expertSupprt (l. 1256-1257)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/small_and_fossil.py`, `p_expertSupprt_BIOF_small`: p_expertSupprt(MSIncl, "BIOF", bioStock, exanteT, "Absolute") below 0.01: removed (CAPRI's statement twice).

```gams
p_expertSupprt(MSIncl,"BIOF",bioStock,exanteT,"Absolute")
$ ABS(p_expertSupprt(MSIncl,"BIOF",bioStock,exanteT,"Absolute") lt 0.01)   = 0;
```

Departures from CAPRI: CAPRI's condition ABS(x lt 0.01) is the comparison's truth (x below 0.01, negative values included); the port tests x < 0.01 once, the second statement finding nothing left; the domain condition and the loops in the caller (biofuel_trends.trends).

<a id="e86"></a>
## p_expertSupprt (l. 1259-1264)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/small_and_fossil.py`, `p_expertSupprt_BIOF_tiny`: p_expertSupprt(MSIncl, "BIOF", bioStock, exanteT, "Absolute") of a member state without a value where its fuels are produced and the stock had demand or biofuel use in %BASprimes%: 1E-14.

```gams
p_expertSupprt(MSIncl,"BIOF",bioStock,exanteT,"Absolute")
   $ ((NOT p_expertSupprt(MSIncl,"BIOF",bioStock,exanteT,"Absolute"))
      and sum(STOCK_TO_FUEL(bioStock,seco_biof), p_expertSupprt(MSIncl,"MAPR",seco_biof,exanteT,"Absolute"))
      and( P_Result(MSIncl,"domm",bioStock,"%BASprimes%","P_DATA")or P_Result(MSIncl,"BIOF",bioStock,"%BASprimes%","P_DATA"))
      and SUM(SAMEAS(MS,MSIncl),1)
      )= 1e-14;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e87"></a>
## P_expertSupprt (l. 1271-1272)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/small_and_fossil.py`, `P_expertSupprt_BIOF_CERE`: P_expertSupprt(MSIncl, "BIOF", "CERE", exAnte, "Absolute"): the cereals' feedstock use summed.

```gams
P_expertSupprt(MSIncl,"BIOF","CERE",exAnte,"Absolute")
  = SUM(CERE,  P_expertSupprt(MSIncl,"BIOF",CERE,exAnte,"Absolute"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e88"></a>
## P_expertSupprt (l. 1274-1278)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/small_and_fossil.py`, `P_expertSupprt_PRCB_tiny`: P_expertSupprt(MSIncl, PRCB / PRCBY, bioStock, exAnte, "Absolute") of a member state's stock without feedstock use: 1E-14 where its fuels are produced, else removed.

```gams
P_expertSupprt(MSIncl,"PRCB",bioStock,exAnte,"Absolute")
      $ ( (NOT P_expertSupprt(MSIncl,"BIOF",bioStock,exAnte,"Absolute"))
           and P_expertSupprt(MSIncl,"PRCB",bioStock,exAnte,"Absolute")
          and SUM(SAMEAS(MS,MSIncl),1)) = 1e-14
              $ sum(STOCK_TO_FUEL(bioStock,seco_biof), p_expertSupprt(MSIncl,"MAPR",seco_biof,exAnte,"Absolute"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e89"></a>
## P_expertSupprt (l. 1280-1283)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/small_and_fossil.py`, `P_expertSupprt_PRCB_tiny`: P_expertSupprt(MSIncl, PRCB / PRCBY, bioStock, exAnte, "Absolute") of a member state's stock without feedstock use: 1E-14 where its fuels are produced, else removed.

```gams
P_expertSupprt(MSIncl,"PRCBY",bioStock,exAnte,"Absolute")
 $  ((NOT P_expertSupprt(MSIncl,"BIOF",bioStock,exAnte,"Absolute"))
      and SUM(SAMEAS(MS,MSIncl),1)) = 1e-14
          $ sum(STOCK_TO_FUEL(bioStock,seco_biof), p_expertSupprt(MSIncl,"MAPR",seco_biof,exAnte,"Absolute"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e90"></a>
## P_expertSupprt (l. 1288-1293)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/small_and_fossil.py`, `P_expertSupprt_MAPR_BIOE`: P_expertSupprt(MSIncl, "mapr", "bioe", exAnte, "Absolute"): ethanol production from its feedstocks (BIOF x PRCB), second generation and non-agricultural ethanol.

```gams
  P_expertSupprt(MSIncl,"mapr","bioe",exAnte,"Absolute")
    =  SUM(STOCK_TO_FUEL(bioStock,"bioe"),
       ( P_expertSupprt(MSIncl,"BIOF",biostock,exAnte,"Absolute")* P_expertSupprt(MSIncl,"prcb",biostock,exAnte,"Absolute")))
*
       +  P_expertSupprt(MSIncl,"SECG","BIOE",exAnte,"Absolute")
       +  P_expertSupprt(MSIncl,"NAGR","BIOE",exAnte,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e91"></a>
## P_expertSupprt (l. 1314-1316)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/small_and_fossil.py`, `P_expertSupprt_constBioPos`: P_expertSupprt(MSIncl, cols, rows, EXANTE, "Absolute") of the EU28 member states' biofuel positions (map_constBioPos) after 2020, with %constBionergy%: their 2020 value.

```gams
P_expertSupprt(MSIncl,cols,rows,EXANTE,"Absolute") $ ( (ordt(exante) gt ordt("2020")) $ map_constBioPos(cols,rows)
                                                     $ MS_TO_RMSAGG(MSincl,"EU028000") )
  =  P_expertSupprt(MSIncl,cols,rows,"2020","Absolute") ;
```

Departures from CAPRI: EPS of 2020 is carried as EPS by the caller; the positions are the caller's (biofuel_trends.trends: hold).

<a id="e92"></a>
## P_expertSupprt (l. 1325)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/small_and_fossil.py`, `P_expertSupprt_fossil`: P_expertSupprt(MSIncl, DOMM / HCOM, fossilFuels, EXANTE, "Absolute"): PRIMES's household consumption.

```gams
P_expertSupprt(MSIncl,"DOMM",fossilFuels,EXANTE,"Absolute") =  p_primesResults(MSIncl,"HCOM",fossilFuels,exAnte);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e93"></a>
## P_expertSupprt (l. 1326)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/small_and_fossil.py`, `P_expertSupprt_fossil`: P_expertSupprt(MSIncl, DOMM / HCOM, fossilFuels, EXANTE, "Absolute"): PRIMES's household consumption.

```gams
P_expertSupprt(MSIncl,"HCOM",fossilFuels,EXANTE,"Absolute") =  p_primesResults(MSIncl,"HCOM",fossilFuels,exAnte);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e94"></a>
## p_expertSupprt (l. 1336-1337)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/small_and_fossil.py`, `p_expertSupprt_INHA_fossil`: p_expertSupprt(MSINCL, "INHA", fossilfuels, exAnteT, "Absolute") where p_data has the population: the consumption per head (kg).

```gams
p_expertSupprt(MSINCL,"INHA",fossilfuels,exAnteT,"Absolute") $ P_Result(MSINCL,"INHA","LEVL",ExAnteT,"P_Data")
  = p_expertSupprt(MSINCL,"HCOM",fossilfuels,exAnteT,"Absolute") / P_Result(MSINCL,"INHA","LEVL",ExAnteT,"P_Data") *1000;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e95"></a>
## p_taxData (l. 1347-1348)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/taxes_prices.py`, `p_taxData_CTAX_2005`: p_taxData(MSIncl, Seco_bioF, "CTAX", expostT) after 2005: 2005's (no change for excise taxes on biofuels after 2005).

```gams
p_taxData(MSIncl,Seco_bioF,"CTAX",expostT) $ (OrdT(expostT) gt OrdT("2005"))
  = p_taxData(MSIncl,Seco_bioF,"CTAX","2005");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e96"></a>
## p_taxData (l. 1351-1353)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/taxes_prices.py`, `p_taxData_CTAX_per_t`: p_taxData(MSIncl, Seco_bioF, "CTAX", expostT): per toe, over p_oilEqu and p_density.

```gams
p_taxData(MSIncl,Seco_bioF,"CTAX",expostT)
  = p_taxData(MSIncl,Seco_bioF,"CTAX",expostT)
  / p_oilEqu(Seco_biof)/p_density(Seco_biof) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e97"></a>
## P_expertSupprt (l. 1356-1360)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/taxes_prices.py`, `P_expertSupprt_CTAX_SECO_BIOF`: P_expertSupprt(MSIncl, "CTAX", SECO_BIOF, EXANTE, "Absolute") of a fuel with demand: the excise tax (%BASprimes%'s for the years not ex-post) plus 1E-14.

```gams
  P_expertSupprt(MSIncl,"CTAX",SECO_BIOF,EXANTE,"Absolute") $ SUM(yearscur,p_expertSupprt(MSINCL,"DOMM",SECO_BIOF,yearscur,"Absolute"))
     = ( p_taxData(MSIncl,Seco_bioF,"CTAX",exante)
     + p_taxData(MSIncl,Seco_bioF,"CTAX","%BASprimes%") $ (Not expostT(exante)))
*  ensure that tax reductions are implemented (otherwise this is not fixed to zero):
     + 1e-14;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e98"></a>
## P_expertSupprt (l. 1364-1367)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/taxes_prices.py`, `P_expertSupprt_CTAX_fossil_expostT`: P_expertSupprt(MSIncl, "CTAX", fossilFuels, expostT, "Absolute") of a fuel with demand and no tax yet: PRIMES's.

```gams
P_expertSupprt(MSIncl,"CTAX",fossilFuels,expostT,"Absolute")
       $  (  SUM(yearscur,p_expertSupprt(MSINCL,"DOMM",fossilFuels,yearscur,"Absolute"))
           $ (Not SUM(yearscur,P_expertSupprt(MSIncl,"CTAX",fossilFuels,yearscur,"Absolute"))))
  = p_primesResults(MSIncl,"CTAX",fossilFuels,expostT);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e99"></a>
## P_expertSupprt (l. 1370-1374)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/taxes_prices.py`, `P_expertSupprt_CTAX_fossil_exanteT`: P_expertSupprt(MSIncl, "CTAX", FossilFuels, exanteT, "Absolute") of a fuel with demand: %BASprimes%'s plus PRIMES's change (where PRIMES's %BASprimes% tax exceeds 1E-12), plus 1E-14.

```gams
P_expertSupprt(MSIncl,"CTAX",FossilFuels,exanteT,"Absolute") $ SUM(yearscur,p_expertSupprt(MSINCL,"DOMM",fossilFuels,yearscur,"Absolute"))
  =     P_expertSupprt(MSIncl,"CTAX",FossilFuels,"%BASprimes%","Absolute")
      +(p_primesResults(MSIncl,"CTAX",fossilFuels,exAnteT)
       -p_primesResults(MSIncl,"CTAX",fossilFuels,"%BASprimes%")) $ (p_primesResults(MSIncl,"CTAX",fossilFuels,"%BASprimes%") gt 1.e-12)
  + 1e-14 ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e100"></a>
## P_result (l. 1380-1381)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/taxes_prices.py`, `P_result_UVAG_basy`: P_result(MSIncl, "UVAG", fuels, basy, "p_data") without a value: Aglink's EU producer prices of the fuel.

```gams
P_result(MSIncl,"UVAG",fuels,basy,"p_data") $ (NOT P_result(MSIncl,"UVAG",fuels,basy,"p_data"))
   = SUM(fuelMap(fuels,agFuels),p_Aglink("%AgEUTot%","PP",agFuels,basy));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e101"></a>
## P_result (l. 1383-1388)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/taxes_prices.py`, `P_result_UVAG_expostT`: P_result(MSIncl, "UVAG", fuels, expostT, "p_data") without a value after the base year: the base year's moved by Aglink's EU producer prices.

```gams
P_result(MSIncl,"UVAG",fuels,expostT,"p_data") $ ( (NOT P_result(MSIncl,"UVAG",fuels,expostT,"p_data"))
                                                 $ SUM((basy,fuelMap(fuels,agFuels)),p_Aglink("%AgEUTot%","PP",agFuels,basy))
                                                 $ (ORDT(expostT) GT ORDT("BAS")))
   = SUM(basy,P_result(MSIncl,"UVAG",fuels,basy,"p_data"))
   * SUM(fuelMap(fuels,agFuels),p_Aglink("%AgEUTot%","PP",agFuels,expostT))
   / SUM((basy,fuelMap(fuels,agFuels)),p_Aglink("%AgEUTot%","PP",agFuels,basy));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e102"></a>
## P_expertSupprt (l. 1390-1391)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/taxes_prices.py`, `P_expertSupprt_UVAG_expostT`: P_expertSupprt(MSIncl, "UVAG", fuels, expostT, "Absolute") without a value: p_data's.

```gams
P_expertSupprt(MSIncl,"UVAG",fuels,expostT,"Absolute") $ (NOT P_expertSupprt(MSIncl,"UVAG",fuels,expostT,"Absolute"))
   = P_result(MSIncl,"UVAG",fuels,expostT,"p_data") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e103"></a>
## P_expertSupprt (l. 1395-1407)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/taxes_prices.py`, `P_expertSupprt_UVAG_EXANTE`: P_expertSupprt(MSIncl, "UVAG", fuels, EXANTE, "Absolute") of the years not ex-post: %BASprimes%'s moved by PRIMES's fossil fuel prices (the member state's, else the EU28's).

```gams
 P_expertSupprt(MSIncl,"UVAG",fuels,EXANTE,"Absolute")
        $ ( (Not expostT(exante))
           $ (  SUM(fuelMatch(fuels,fossilFuels),p_primesResults(MSIncl,"UVAP",fossilFuels,"%BASprimes%"))
             or SUM(fuelMatch(fuels,fossilFuels),p_primesResults("EU028000","UVAP",fossilFuels,"%BASprimes%")))
           )
= P_expertSupprt(MSIncl,"UVAG",fuels,"%BASprimes%","Absolute")
  * (SUM(fuelMatch(fuels,fossilFuels), p_primesResults(MSIncl,"UVAP",fossilFuels,exAnte)
                                      /p_primesResults(MSIncl,"UVAP",fossilFuels,"%BASprimes%"))
    $ (    SUM(fuelMatch(fuels,fossilFuels),p_primesResults(MSIncl,"UVAP",fossilFuels,"%BASprimes%") ))
    +SUM(fuelMatch(fuels,fossilFuels), p_primesResults("EU028000","UVAP",fossilFuels,exAnte)
                                      /p_primesResults("EU028000","UVAP",fossilFuels,"%BASprimes%"))
    $ (not SUM(fuelMatch(fuels,fossilFuels),p_primesResults(MSIncl,"UVAP",fossilFuels,"%BASprimes%") ))
    ) ;
```

Departures from CAPRI: the caller leaves out the fossil fuels without a %BASprimes% price (CAPRI divides by it); the domain condition and the loops in the caller (biofuel_trends.trends).

<a id="e104"></a>
## P_expertSupprt (l. 1410-1411)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/taxes_prices.py`, `P_expertSupprt_UVAD`: P_expertSupprt(MSIncl, "UVAD", fuels, EXANTE, "Absolute") of a fuel with demand: the producer price plus the excise tax.

```gams
P_expertSupprt(MSIncl,"UVAD",fuels,EXANTE,"Absolute") $ SUM(yearscur,p_expertSupprt(MSINCL,"DOMM",Fuels,yearscur,"Absolute"))
    =  P_expertSupprt(MSIncl,"UVAG",fuels,EXANTE,"Absolute") + P_expertSupprt(MSIncl,"CTAX",fuels,EXANTE,"Absolute") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e105"></a>
## P_expertSupprt (l. 1415-1416)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/taxes_prices.py`, `P_expertSupprt_per_ton`: P_expertSupprt(MSIncl, UVAG / UVAD / CTAX, fuels, yearscur, "Absolute"): per ton (times p_oilEqu).

```gams
P_expertSupprt(MSIncl,cols,fuels,yearscur,"Absolute") $ (SAMEAS(cols,"UVAG") or SAMEAS(cols,"UVAD") or SAMEAS(cols,"CTAX"))
    =  P_expertSupprt(MSIncl,cols,fuels,yearscur,"Absolute") * p_oilEqu(fuels);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e106"></a>
## p_expertSupprt (l. 1421-1423)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/taxes_prices.py`, `p_expertSupprt_EXPD`: p_expertSupprt(MSIncl, "EXPD", fuels, exAnte, "Absolute") with a consumer price and consumption per head: the expenditure.

```gams
p_expertSupprt(MSIncl,"EXPD",fuels,exAnte,"Absolute") $ (    P_EXPErtSupprt(MSIncl,"UVAD",fuels,EXANTE,"Absolute")
                                                      and p_expertSupprt(MSIncl,"INHA",fuels,exAnte,"Absolute"))
              = P_EXPErtSupprt(MSIncl,"UVAD",fuels,EXANTE,"Absolute")*p_expertSupprt(MSIncl,"INHA",fuels,exAnte,"Absolute")/1000.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e107"></a>
## P_expertSupprt (l. 1428)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/trust_levels.py`, `P_expertSupprt_TrustLevl_7`: P_expertSupprt(MSIncl, ., SECO_BIOF / FossilFuels / bioStock / CERE, exAnte, "TrustLevl") of the biofuel positions, the fuels, the feedstocks and their coefficients with a value (PRCB and PRCBY where the feedstock is used): 7.

```gams
P_expertSupprt(MSIncl,COLS,SECO_BIOF,exAnte,"TrustLevl")   $ P_expertSupprt(MSIncl,COLS,SECO_BIOF,exAnte,"Absolute") = 7;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e108"></a>
## P_expertSupprt (l. 1430)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/trust_levels.py`, `P_expertSupprt_TrustLevl_1`: P_expertSupprt(MSIncl, IMPT / EXPT, SECO_BIOF, exAnte, "TrustLevl") and the fuels' EXPD with a value: 1.

```gams
P_expertSupprt(MSIncl,"IMPT",SECO_BIOF,exAnte,"TrustLevl") $ P_expertSupprt(MSIncl,"IMPT",SECO_BIOF,exAnte,"Absolute") = 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e109"></a>
## P_expertSupprt (l. 1432)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/trust_levels.py`, `P_expertSupprt_TrustLevl_1`: P_expertSupprt(MSIncl, IMPT / EXPT, SECO_BIOF, exAnte, "TrustLevl") and the fuels' EXPD with a value: 1.

```gams
P_expertSupprt(MSIncl,"EXPT",SECO_BIOF,exAnte,"TrustLevl") $ P_expertSupprt(MSIncl,"EXPT",SECO_BIOF,exAnte,"Absolute") = 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e110"></a>
## P_expertSupprt (l. 1434)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/trust_levels.py`, `P_expertSupprt_TrustLevl_7`: P_expertSupprt(MSIncl, ., SECO_BIOF / FossilFuels / bioStock / CERE, exAnte, "TrustLevl") of the biofuel positions, the fuels, the feedstocks and their coefficients with a value (PRCB and PRCBY where the feedstock is used): 7.

```gams
P_expertSupprt(MSIncl,COLS,FossilFuels,exAnte,"TrustLevl") $ P_expertSupprt(MSIncl,COLS,FossilFuels,exAnte,"Absolute") = 7;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e111"></a>
## P_expertSupprt (l. 1436)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/trust_levels.py`, `P_expertSupprt_TrustLevl_7`: P_expertSupprt(MSIncl, ., SECO_BIOF / FossilFuels / bioStock / CERE, exAnte, "TrustLevl") of the biofuel positions, the fuels, the feedstocks and their coefficients with a value (PRCB and PRCBY where the feedstock is used): 7.

```gams
P_expertSupprt(MSIncl,"BIOF",bioStock,exAnte,"TrustLevl")  $ P_expertSupprt(MSIncl,"BIOF",bioStock,exAnte,"Absolute") = 7;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e112"></a>
## P_expertSupprt (l. 1438)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/trust_levels.py`, `P_expertSupprt_TrustLevl_7`: P_expertSupprt(MSIncl, ., SECO_BIOF / FossilFuels / bioStock / CERE, exAnte, "TrustLevl") of the biofuel positions, the fuels, the feedstocks and their coefficients with a value (PRCB and PRCBY where the feedstock is used): 7.

```gams
P_expertSupprt(MSIncl,"BIOF","CERE",exAnte,"TrustLevl")    $ P_expertSupprt(MSIncl,"BIOF","CERE",exAnte,"Absolute") = 7;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e113"></a>
## P_expertSupprt (l. 1440)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/trust_levels.py`, `P_expertSupprt_TrustLevl_7`: P_expertSupprt(MSIncl, ., SECO_BIOF / FossilFuels / bioStock / CERE, exAnte, "TrustLevl") of the biofuel positions, the fuels, the feedstocks and their coefficients with a value (PRCB and PRCBY where the feedstock is used): 7.

```gams
P_expertSupprt(MSIncl,"PRCB",bioStock,exAnte,"TrustLevl")  $ P_expertSupprt(MSIncl,"BIOF",bioStock,exAnte,"Absolute") = 7;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e114"></a>
## P_expertSupprt (l. 1442)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/trust_levels.py`, `P_expertSupprt_TrustLevl_7`: P_expertSupprt(MSIncl, ., SECO_BIOF / FossilFuels / bioStock / CERE, exAnte, "TrustLevl") of the biofuel positions, the fuels, the feedstocks and their coefficients with a value (PRCB and PRCBY where the feedstock is used): 7.

```gams
P_expertSupprt(MSIncl,"PRCBY",bioStock,exAnte,"TrustLevl") $ P_expertSupprt(MSIncl,"BIOF",bioStock,exAnte,"Absolute") = 7;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e115"></a>
## p_expertSupprt (l. 1444-1446)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/trust_levels.py`, `P_expertSupprt_TrustLevl_1`: P_expertSupprt(MSIncl, IMPT / EXPT, SECO_BIOF, exAnte, "TrustLevl") and the fuels' EXPD with a value: 1.

```gams
p_expertSupprt(MSIncl,"EXPD",fuels,exAnte,"TrustLevl")     $ (    p_expertSupprt(MSIncl,"UVAD",fuels,exAnte,"Absolute")
                                                            and p_expertSupprt(MSIncl,"INHA",fuels,exAnte,"Absolute")
                                                            and p_expertSupprt(MSIncl,"EXPD",fuels,exAnte,"Absolute")) = 1.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e116"></a>
## p_expertSupprt (l. 1448)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/trust_levels.py`, `p_expertSupprt_TrustLevl_DDGS`: p_expertSupprt(MSIncl, FEDM / DOMM / MAPR / EXPT / IMPT, "DDGS", exAnte, "TrustLevl") with a value: 3.

```gams
p_expertSupprt(MSIncl,"FEDM","DDGS",exAnte,"TrustLevl") $ p_expertSupprt(MSIncl,"FEDM","DDGS",exAnte,"Absolute") = 3;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e117"></a>
## p_expertSupprt (l. 1449)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/trust_levels.py`, `p_expertSupprt_TrustLevl_DDGS`: p_expertSupprt(MSIncl, FEDM / DOMM / MAPR / EXPT / IMPT, "DDGS", exAnte, "TrustLevl") with a value: 3.

```gams
p_expertSupprt(MSIncl,"DOMM","DDGS",exAnte,"TrustLevl") $ p_expertSupprt(MSIncl,"DOMM","DDGS",exAnte,"Absolute") = 3;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e118"></a>
## p_expertSupprt (l. 1450)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/trust_levels.py`, `p_expertSupprt_TrustLevl_DDGS`: p_expertSupprt(MSIncl, FEDM / DOMM / MAPR / EXPT / IMPT, "DDGS", exAnte, "TrustLevl") with a value: 3.

```gams
p_expertSupprt(MSIncl,"MAPR","DDGS",exAnte,"TrustLevl") $ p_expertSupprt(MSIncl,"MAPR","DDGS",exAnte,"Absolute") = 3;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e119"></a>
## p_expertSupprt (l. 1451)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/trust_levels.py`, `p_expertSupprt_TrustLevl_DDGS`: p_expertSupprt(MSIncl, FEDM / DOMM / MAPR / EXPT / IMPT, "DDGS", exAnte, "TrustLevl") with a value: 3.

```gams
p_expertSupprt(MSIncl,"EXPT","DDGS",exAnte,"TrustLevl") $ p_expertSupprt(MSIncl,"EXPT","DDGS",exAnte,"Absolute") = 3;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e120"></a>
## p_expertSupprt (l. 1452)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/trust_levels.py`, `p_expertSupprt_TrustLevl_DDGS`: p_expertSupprt(MSIncl, FEDM / DOMM / MAPR / EXPT / IMPT, "DDGS", exAnte, "TrustLevl") with a value: 3.

```gams
p_expertSupprt(MSIncl,"IMPT","DDGS",exAnte,"TrustLevl") $ p_expertSupprt(MSIncl,"IMPT","DDGS",exAnte,"Absolute") = 3;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e121"></a>
## p_expertSupprt (l. 1456-1459)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/trust_levels.py`, `p_expertSupprt_NTRD_DDGS_TrustLevl`: p_expertSupprt(MSIncl, "NTRD", "DDGS", exAnte, "TrustLevl") with net trade and exports: the exports' trust times net trade over exports.

```gams
p_expertSupprt(MSIncl,"NTRD","DDGS",exAnte,"TrustLevl") $ (    p_expertSupprt(MSIncl,"NTRD","DDGS",exAnte,"Absolute")
                                                         and p_expertSupprt(MSIncl,"EXPT","DDGS",exAnte,"Absolute"))
       = 1* p_expertSupprt(MSIncl,"EXPT","DDGS",exAnte,"TrustLevl")
       * P_expertSupprt(MSIncl,"NTRD","DDGS",ExAnte,"Absolute")/P_expertSupprt(MSIncl,"EXPT","DDGS",ExAnte,"Absolute") ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e122"></a>
## P_DATA (l. 1464-1465)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_DATA_nObs`: P_DATA(., "nObs") = 1 of the new series: where there is an ex-ante support (the new energy crops' level for their LEVL and OCRO; the feedstock use for PRCB and PRCBY) and no nObs yet. Returns whether nObs is set.

```gams
P_DATA(MSIncl,COLS,SECO_BIOF,"nObs") $ (    SUM(exAnte,p_expertSupprt(MSIncl,COLS,SECO_BIOF,exAnte,"Absolute"))
                                      and (NOT P_DATA(MSIncl,COLS,SECO_BIOF,"nObs")))= 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e123"></a>
## P_DATA (l. 1467-1468)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_DATA_nObs`: P_DATA(., "nObs") = 1 of the new series: where there is an ex-ante support (the new energy crops' level for their LEVL and OCRO; the feedstock use for PRCB and PRCBY) and no nObs yet. Returns whether nObs is set.

```gams
P_DATA(MSIncl,COLS,"DDGS","nObs") $ (    SUM(exAnte,p_expertSupprt(MSIncl,COLS,"DDGS",exAnte,"Absolute"))
                                      and (NOT P_DATA(MSIncl,COLS,"DDGS","nObs")))= 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e124"></a>
## P_DATA (l. 1470-1471)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_DATA_nObs`: P_DATA(., "nObs") = 1 of the new series: where there is an ex-ante support (the new energy crops' level for their LEVL and OCRO; the feedstock use for PRCB and PRCBY) and no nObs yet. Returns whether nObs is set.

```gams
P_DATA(MSIncl,COLS,Fuel_rows,"nObs") $ (    SUM(exAnte,p_expertSupprt(MSIncl,COLS,Fuel_rows,exAnte,"Absolute"))
                                      and (NOT P_DATA(MSIncl,COLS,fuel_rows,"nObs")))= 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e125"></a>
## P_DATA (l. 1473-1474)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_DATA_nObs`: P_DATA(., "nObs") = 1 of the new series: where there is an ex-ante support (the new energy crops' level for their LEVL and OCRO; the feedstock use for PRCB and PRCBY) and no nObs yet. Returns whether nObs is set.

```gams
P_DATA(MSIncl,"BIOF",bioStock,"nObs") $ (    SUM(exAnte,p_expertSupprt(MSIncl,"BIOF",bioStock,exAnte,"Absolute"))
                                      and (NOT  P_DATA(MSIncl,"BIOF",bioStock,"nObs")))= 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e126"></a>
## P_DATA (l. 1476-1477)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_DATA_nObs`: P_DATA(., "nObs") = 1 of the new series: where there is an ex-ante support (the new energy crops' level for their LEVL and OCRO; the feedstock use for PRCB and PRCBY) and no nObs yet. Returns whether nObs is set.

```gams
P_DATA(MSIncl,"BIOF","CERE","nObs")   $ (    SUM(exAnte,p_expertSupprt(MSIncl,"BIOF","CERE",exAnte,"Absolute"))
                                      and (NOT  P_DATA(MSIncl,"BIOF","CERE","nObs")))= 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e127"></a>
## P_DATA (l. 1479-1480)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_DATA_nObs`: P_DATA(., "nObs") = 1 of the new series: where there is an ex-ante support (the new energy crops' level for their LEVL and OCRO; the feedstock use for PRCB and PRCBY) and no nObs yet. Returns whether nObs is set.

```gams
P_DATA(MSIncl,"PRCB",bioStock,"nObs") $ (    SUM(exAnte,p_expertSupprt(MSIncl,"BIOF",bioStock,exAnte,"Absolute"))
                                      and (NOT  P_DATA(MSIncl,"PRCB",bioStock,"nObs")))= 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).

<a id="e128"></a>
## P_DATA (l. 1482-1483)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/biofuel_trend/sector_supports.py`, `P_DATA_nObs`: P_DATA(., "nObs") = 1 of the new series: where there is an ex-ante support (the new energy crops' level for their LEVL and OCRO; the feedstock use for PRCB and PRCBY) and no nObs yet. Returns whether nObs is set.

```gams
P_DATA(MSIncl,"PRCBY",bioStock,"nObs") $ (   SUM(exAnte,p_expertSupprt(MSIncl,"BIOF",bioStock,exAnte,"Absolute"))
                                         and (NOT  P_DATA(MSIncl,"PRCBY",bioStock,"nObs")))= 1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (biofuel_trends.trends).
