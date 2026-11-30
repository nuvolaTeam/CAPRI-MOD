# baseline/load_aglink2023dgAgri.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/baseline/load_aglink2023dgAgri.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 164 quoted blocks, 0 of them equations; 17 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [160](#e1) | `p_aglinkOri` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglinkOri` | ported |
| [162-163](#e2) | `p_aglinkOri` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglinkOri_rebooked` | departure |
| [208-210](#e3) | `p_AGLINKOri` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglinkOri` | ported |
| [231-234](#e4) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink` | ported |
| [238](#e5) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_WLD_XP` | ported |
| [239](#e6) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_WLD_XP` | ported |
| [246-247](#e7) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_sum` | ported |
| [250-254](#e8) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_FOA` | ported |
| [260-265](#e9) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_QC_WYP` | ported |
| [282-283](#e10) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_sum` | ported |
| [287](#e11) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_copy` | ported |
| [290](#e12) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_copy` | ported |
| [291](#e13) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_copy` | ported |
| [298-299](#e14) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_sum` | ported |
| [303-304](#e15) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_sum` | ported |
| [308](#e16) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_copy` | ported |
| [312](#e17) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_copy` | ported |
| [316-317](#e18) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_difference` | ported |
| [323](#e19) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_copy` | ported |
| [328-329](#e20) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_FU_MK` | ported |
| [332-337](#e21) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_copy` | ported |
| [339-340](#e22) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_difference` | ported |
| [343-344](#e23) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_sum` | ported |
| [349](#e24) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_removed` | ported |
| [353-354](#e25) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_difference` | ported |
| [356](#e26) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_removed` | ported |
| [359](#e27) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_copy` | ported |
| [364-365](#e28) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_OU_MOL` | ported |
| [373-374](#e29) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_sum` | ported |
| [379-381](#e30) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_FO_OL` | ported |
| [389-391](#e31) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_copy` | ported |
| [403-405](#e32) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_QC` | ported |
| [426-428](#e33) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_difference` | ported |
| [433-434](#e34) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_difference` | ported |
| [440-443](#e35) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_VST` | ported |
| [446-447](#e36) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_removed` | ported |
| [451-455](#e37) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_VST_parts` | ported |
| [459-463](#e38) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_NT_parts` | ported |
| [491-493](#e39) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_1000t` | ported |
| [495-497](#e40) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_1000t` | ported |
| [499-501](#e41) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_1000t` | ported |
| [508-509](#e42) | `p_BFyld` | `capri_mod.pipeline.captrd.equations.aglink2023.biofuel_yields.p_BFyld` | ported |
| [515-516](#e43) | `p_BFyld` | `capri_mod.pipeline.captrd.equations.aglink2023.biofuel_yields.p_BFyld` | ported |
| [518-519](#e44) | `p_BFyld` | `capri_mod.pipeline.captrd.equations.aglink2023.biofuel_yields.p_BFyld` | ported |
| [522-523](#e45) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_sum` | ported |
| [525-526](#e46) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.biofuel_yields.p_aglink_QP_CG` | ported |
| [528-530](#e47) | `p_BFyld` | `capri_mod.pipeline.captrd.equations.aglink2023.biofuel_yields.p_BFyld` | ported |
| [534-535](#e48) | `p_BFyld` | `capri_mod.pipeline.captrd.equations.aglink2023.biofuel_yields.p_BFyld_copy` | ported |
| [537-538](#e49) | `p_BFyld` | `capri_mod.pipeline.captrd.equations.aglink2023.biofuel_yields.p_BFyld` | ported |
| [540-541](#e50) | `p_BFyld` | `capri_mod.pipeline.captrd.equations.aglink2023.biofuel_yields.p_BFyld` | ported |
| [544](#e51) | `p_BFyld` | `capri_mod.pipeline.captrd.equations.aglink2023.biofuel_yields.p_BFyld_copy` | ported |
| [554-555](#e52) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.biofuel_yields.p_aglink_QP_feedstock` | ported |
| [557-558](#e53) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.biofuel_yields.p_aglink_QP_feedstock` | ported |
| [560-561](#e54) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.biofuel_yields.p_aglink_QP_feedstock` | ported |
| [563-564](#e55) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.biofuel_yields.p_aglink_QP_feedstock` | ported |
| [566-567](#e56) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.biofuel_yields.p_aglink_QP_feedstock` | ported |
| [626-629](#e57) | `P_Data` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.P_Data_BAST` | ported |
| [631-634](#e58) | `P_Data` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.P_Data_BAST` | ported |
| [637-642](#e59) | `p_nagrShare` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_share_E14` | departure |
| [648-653](#e60) | `p_nagrShare` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_share_E14` | departure |
| [655](#e61) | `p_nagrShare` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_share_NMS` | ported |
| [662](#e62) | `p_secgShare` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_secgShare_E14` | ported |
| [663](#e63) | `p_secgShare` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_secgShare_E14` | ported |
| [664](#e64) | `p_secgShare` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_share_NMS` | ported |
| [667-672](#e65) | `p_demShare` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_share_E14` | departure |
| [673-678](#e66) | `p_demShare` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_share_E14` | departure |
| [679](#e67) | `p_demShare` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_share_NMS` | ported |
| [688-689](#e68) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_sum` | ported |
| [691-692](#e69) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_aglink_parts_share` | ported |
| [696-697](#e70) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_aglink_QP_SEC` | ported |
| [699-700](#e71) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_aglink_parts_share` | ported |
| [719-720](#e72) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_sum` | ported |
| [725-733](#e73) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_aglink_QC_EUN` | ported |
| [736-737](#e74) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_aglink_parts_share` | ported |
| [742](#e75) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_difference` | ported |
| [747-748](#e76) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_aglink_OU_parts` | departure |
| [750](#e77) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_difference` | ported |
| [756-758](#e78) | `p_demShare` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_share_E14` | departure |
| [759-761](#e79) | `p_demShare` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_share_E14` | departure |
| [762](#e80) | `p_demShare` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_share_NMS` | ported |
| [765-766](#e81) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_aglink_parts_share` | ported |
| [792-794](#e82) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_aglink_XR` | ported |
| [798-802](#e83) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_aglink_per_toe` | ported |
| [804-805](#e84) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_aglink_per_toe` | ported |
| [810-812](#e85) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_aglink_per_toe` | ported |
| [815-816](#e86) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_difference` | ported |
| [819](#e87) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.shares.p_aglink_XP_OIL` | ported |
| [822](#e88) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglink_copy` | ported |
| [878-880](#e89) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [887-888](#e90) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [891](#e91) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglink_XR_parts` | ported |
| [892](#e92) | `p_aglink` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglink_XR_parts` | ported |
| [894-895](#e93) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [898-899](#e94) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [965](#e95) | `p_SSPAglink` | `capri_mod.pipeline.captrd.equations.aglink2023.macro.p_SSPAglink_INHA_2000` | departure |
| [982-985](#e96) | `p_SSPAglink` | `capri_mod.pipeline.captrd.equations.aglink2023.macro.p_SSPAglink_INHA_agYears` | departure |
| [994-997](#e97) | `p_SSPAglink` | `capri_mod.pipeline.captrd.equations.aglink2023.macro.p_SSPAglink_INHA_agYears` | departure |
| [1006-1009](#e98) | `p_SSPAglink` | `capri_mod.pipeline.captrd.equations.aglink2023.macro.p_SSPAglink_INHA_after_lst_dgagri` | departure |
| [1041-1045](#e99) | `p_SSPAglink` | `capri_mod.pipeline.captrd.equations.aglink2023.macro.p_SSPAglink_interpolated` | departure |
| [1051-1052](#e100) | `p_aglinkMacro` | `capri_mod.pipeline.captrd.equations.aglink2023.macro.p_aglinkMacro` | departure |
| [1064-1067](#e101) | `p_aglinkMacro` | `capri_mod.pipeline.captrd.equations.aglink2023.macro.p_aglinkMacro_BAS` | departure |
| [1075-1079](#e102) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1083-1085](#e103) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_YILD` | ported |
| [1090-1091](#e104) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1093-1094](#e105) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1102-1103](#e106) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_BIOF_SUGA` | ported |
| [1116-1117](#e107) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1123-1126](#e108) | `p_domShare` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_domShare` | ported |
| [1129-1130](#e109) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_colsGrof` | ported |
| [1132](#e110) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1149-1152](#e111) | `p_domShare` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_domShare` | ported |
| [1155-1160](#e112) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_colsInd` | ported |
| [1162](#e113) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1166-1167](#e114) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1169](#e115) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_removed` | ported |
| [1177-1180](#e116) | `p_domShare` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_domShare` | ported |
| [1183-1185](#e117) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_colsHcom` | departure |
| [1187](#e118) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1195-1198](#e119) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_DOMM_negative` | ported |
| [1200-1201](#e120) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_plus` | ported |
| [1218-1219](#e121) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_copy` | ported |
| [1220-1221](#e122) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_copy` | ported |
| [1225-1226](#e123) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1228-1229](#e124) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1231-1232](#e125) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_HCOM_COMI` | ported |
| [1234-1235](#e126) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1237-1238](#e127) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_plus` | ported |
| [1242](#e128) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_removed` | ported |
| [1244](#e129) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_copy` | ported |
| [1246](#e130) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_copy` | ported |
| [1248](#e131) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_copy` | ported |
| [1254-1255](#e132) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1257-1258](#e133) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1260-1261](#e134) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1263-1264](#e135) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1268-1269](#e136) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1271-1272](#e137) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1274-1275](#e138) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1277-1278](#e139) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1282-1288](#e140) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_Exog` | ported |
| [1290-1294](#e141) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_Exog` | ported |
| [1298-1300](#e142) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglinkTrd_sum` | ported |
| [1302-1304](#e143) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.cube.p_aglinkTrd_sum` | ported |
| [1309-1310](#e144) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_plus` | ported |
| [1312-1313](#e145) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_plus` | ported |
| [1318-1319](#e146) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1322-1324](#e147) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_S1COM` | ported |
| [1360-1365](#e148) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_pric_XR` | ported |
| [1368-1370](#e149) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1374](#e150) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_copy` | ported |
| [1375](#e151) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_removed` | ported |
| [1381-1382](#e152) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1384-1385](#e153) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1392-1393](#e154) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_UVAG_biofuels` | ported |
| [1395-1396](#e155) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1398-1399](#e156) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1401-1402](#e157) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_UVAP_fosfuels` | ported |
| [1410-1411](#e158) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_sum` | ported |
| [1413-1414](#e159) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_TARV` | ported |
| [1420-1424](#e160) | `p_aglinkTrd` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_aglinkTrd_DDGS` | departure |
| [1436-1437](#e161) | `p_result` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_result_DGAgri` | ported |
| [1441](#e162) | `p_result` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_result_DGAgri_EXPT_IMPT` | ported |
| [1442](#e163) | `p_result` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_result_DGAgri_EXPT_IMPT` | ported |
| [1446-1447](#e164) | `p_result` | `capri_mod.pipeline.captrd.equations.aglink2023.mapping.p_result_DGAgri_max0` | ported |

<a id="e1"></a>
## p_aglinkOri (l. 160)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglinkOri`: p_aglinkOri(c, m, p, simyy) of the cube's entries not booked as in 2022 (p_dbvar); Aglink 2019's fish (FH, p_fish) where it has a value.

```gams
p_aglinkOri(c,m,p,simyy) $ (not aglink2022_booking(p,m)) =  p_dbvar(c,p,m,simyy) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e2"></a>
## p_aglinkOri (l. 162-163)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglinkOri_rebooked`: p_aglinkOri(c, m11, p11, simyy) of the 2020 booking without a value: the 2022 booking's biofuel production by feedstock summed (map_for_rebooking).

```gams
p_aglinkOri(c,m11,p11,simyy) $ ((not p_aglinkOri(c,m11,p11,simyy)) $ aglink2020_booking(p11,m11))
= sum(map_for_rebooking(p,m,p11,m11) $ aglink2022_booking(p,m), p_dbvar(c,p,m,simyy)) ;
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them); the domain condition and the loops in the caller (aglink.py).

<a id="e3"></a>
## p_AGLINKOri (l. 208-210)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglinkOri`: p_aglinkOri(c, m, p, simyy) of the cube's entries not booked as in 2022 (p_dbvar); Aglink 2019's fish (FH, p_fish) where it has a value.

```gams
p_AGLINKOri(AGLINKRegions,AGLINKCOLS,"FH",AGLINKYears)
  $ p_fish(AGLINKRegions,AGLINKCOLS,"FH",AGLINKYears)
= p_fish(AGLINKRegions,AGLINKCOLS,"FH",AGLINKYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e4"></a>
## p_aglink (l. 231-234)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink`: p_aglink(agEurop, agCols, agRows, agYears) of the rows and years without irregular data (NA, UNDF): p_aglinkOri, not below zero for the demand positions (QCandPosA).

```gams
  p_aglink(agEurop,agCols,agRows,agYears) $ (not sum(iregularData(agEurop,agCols1,agRows,agYears),1))
      = p_aglinkOri(agEurop,agCols,agRows,agYears)        $ (NOT QCandPosA(agCols))
*pw     after finding negative OU and QC for ET in 2000+2001:
      + MAX(0,p_aglinkOri(agEurop,agCols,agRows,agYears)) $      QCandPosA(agCols);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e5"></a>
## p_aglink (l. 238)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_WLD_XP`: p_aglink('WLD', 'XP', agBioF / 'OIL', agYears): the world prices of the biofuels and of oil times the EU's exchange rate.

```gams
p_aglink('WLD','XP',agBioF,agYears) = p_aglinkOri('WLD','XP',agBioF,agYears)*p_aglinkOri('EUN','XR','ME',agYears);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e6"></a>
## p_aglink (l. 239)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_WLD_XP`: p_aglink('WLD', 'XP', agBioF / 'OIL', agYears): the world prices of the biofuels and of oil times the EU's exchange rate.

```gams
p_aglink('WLD','XP','OIL',agYears)  = p_aglinkOri('WLD','XP','OIL' ,agYears) *p_aglinkOri('EUN','XR','ME',agYears);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e7"></a>
## p_aglink (l. 246-247)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_sum`: p_aglink('EUN', agColsSummable, ., .) without a value: its parts' (agEUparts) for all rows, wheat and raw milk; p_aglink(agEUreg, ., 'CG', .) the coarse grains, (., ., 'WT', .) the wheats, ('FE', 'OM') the meals, ('BF', 'CG') the coarse grains' biofuel use, ('QP..NAGR', agBioF) the non-agricultural sources (bioORES), ('QP', agBioF) the biofuel sources without duplicates: the parts' or members' summed.

```gams
p_aglink('EUN',agColsSummable,agRows,agYears) $( not p_aglink('EUN',agColsSummable,agRows,agYears) )
 = sum(agEUparts,p_aglink(agEUparts,agColsSummable,agRows,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e8"></a>
## p_aglink (l. 250-254)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_FOA`: p_aglink(agRegs, 'FOA', agRows, agYears) where QC is not NA: food available, else its positions (FOAposA), else food use's positions (FOposA) plus distribution waste.

```gams
p_aglink(agRegs,'FOA',agRows,agYears) $ ( p_aglink(agRegs,'QC',agRows,agYears) ne NA)
   = p_aglink(agRegs,'FOA',agRows,agYears)
        +(sum(FOAposA,p_aglink(agRegs,FOAposA,agRows,agYears)) $(not p_aglink(agRegs,'FOA',agRows,agYears)))
        +((sum(FOposA,p_aglink(agRegs,FOposA,agRows,agYears))+p_aglink(agRegs,"WST..DIST",agRows,agYears))
                $((not p_aglink(agRegs,"FOA",agRows,agYears))$ (not p_aglink(agRegs,"FO",agRows,agYears))));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e9"></a>
## p_aglink (l. 260-265)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_QC_WYP`: p_aglink(agEUparts, 'QC', 'WYP', agYears) where neither QP is NA: the EU's whey powder demand by the part's production share, where both produce and the part has no demand.

```gams
p_aglink(agEUparts,'QC','WYP',agYears) $ ( (p_aglink(agEUparts,'QP','WYP',agYears) ne NA)
                                         $ (p_aglink('EUN','QP','WYP',agYears) ne NA))
  = p_aglink('EUN','QC','WYP',agYears)
    *( p_aglink(agEUparts,'QP','WYP',agYears)/p_aglink('EUN','QP','WYP',agYears) )
      $ ( ((p_aglink(agEUparts,'QP','WYP',agYears)*p_aglink('EUN','QP','WYP',agYears)) ne 0)
      and (p_aglink(agEUparts,'QC','WYP',agYears)eq 0) ) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e10"></a>
## p_aglink (l. 282-283)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_sum`: p_aglink('EUN', agColsSummable, ., .) without a value: its parts' (agEUparts) for all rows, wheat and raw milk; p_aglink(agEUreg, ., 'CG', .) the coarse grains, (., ., 'WT', .) the wheats, ('FE', 'OM') the meals, ('BF', 'CG') the coarse grains' biofuel use, ('QP..NAGR', agBioF) the non-agricultural sources (bioORES), ('QP', agBioF) the biofuel sources without duplicates: the parts' or members' summed.

```gams
p_aglink(agEUreg,agColsSummable,'CG',agYears)
  = sum(aglinkCG, p_aglink(agEUreg,agColsSummable,aglinkCG,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e11"></a>
## p_aglink (l. 287)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_copy`: p_aglink(agEurop, ., ., .) of the other European regions: the aggregates OCG, OOS and WT copied to their members; QC of sugar beet and raw milk: production; FE of raw milk: FU where its positions are zero; FO of the fossil fuels and of the EU regions' rows without a breakdown: QC; the EU's parts' fuel prices: the EU's.

```gams
p_aglink(agEurop,agCols,aglinkOCG,agYears) $ (not agEUreg(agEurop)) = p_aglink(agEurop,agCols,'OCG',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e12"></a>
## p_aglink (l. 290)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_copy`: p_aglink(agEurop, ., ., .) of the other European regions: the aggregates OCG, OOS and WT copied to their members; QC of sugar beet and raw milk: production; FE of raw milk: FU where its positions are zero; FO of the fossil fuels and of the EU regions' rows without a breakdown: QC; the EU's parts' fuel prices: the EU's.

```gams
p_aglink(agEurop,agCols,'RP',agYears) $ (not agEUreg(agEurop)) = p_aglink(agEurop,agCols,'OOS',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e13"></a>
## p_aglink (l. 291)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_copy`: p_aglink(agEurop, ., ., .) of the other European regions: the aggregates OCG, OOS and WT copied to their members; QC of sugar beet and raw milk: production; FE of raw milk: FU where its positions are zero; FO of the fossil fuels and of the EU regions' rows without a breakdown: QC; the EU's parts' fuel prices: the EU's.

```gams
p_aglink(agEurop,agCols,'SF',agYears) $ (not agEUreg(agEurop)) = p_aglink(agEurop,agCols,'OOS',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e14"></a>
## p_aglink (l. 298-299)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_sum`: p_aglink('EUN', agColsSummable, ., .) without a value: its parts' (agEUparts) for all rows, wheat and raw milk; p_aglink(agEUreg, ., 'CG', .) the coarse grains, (., ., 'WT', .) the wheats, ('FE', 'OM') the meals, ('BF', 'CG') the coarse grains' biofuel use, ('QP..NAGR', agBioF) the non-agricultural sources (bioORES), ('QP', agBioF) the biofuel sources without duplicates: the parts' or members' summed.

```gams
p_aglink('EUN',agColsSummable,aglinkWT,agYears) $ (not p_aglink('EUN',agColsSummable,aglinkWT,agYears))
 = sum(agEUparts,p_aglink(agEUparts,agColsSummable,aglinkWT,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e15"></a>
## p_aglink (l. 303-304)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_sum`: p_aglink('EUN', agColsSummable, ., .) without a value: its parts' (agEUparts) for all rows, wheat and raw milk; p_aglink(agEUreg, ., 'CG', .) the coarse grains, (., ., 'WT', .) the wheats, ('FE', 'OM') the meals, ('BF', 'CG') the coarse grains' biofuel use, ('QP..NAGR', agBioF) the non-agricultural sources (bioORES), ('QP', agBioF) the biofuel sources without duplicates: the parts' or members' summed.

```gams
p_aglink(agEurop,agColsSummable,'WT',agYears) $ (not p_aglink(agEurop,agColsSummable,'WT',agYears))
  = sum(aglinkWT, p_aglink(agEurop,agColsSummable,aglinkWT,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e16"></a>
## p_aglink (l. 308)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_copy`: p_aglink(agEurop, ., ., .) of the other European regions: the aggregates OCG, OOS and WT copied to their members; QC of sugar beet and raw milk: production; FE of raw milk: FU where its positions are zero; FO of the fossil fuels and of the EU regions' rows without a breakdown: QC; the EU's parts' fuel prices: the EU's.

```gams
p_aglink(agEurop,agCols,aglinkWT,agYears) $ (not agEUreg(agEurop)) = p_aglink(agEurop,agCols,'WT',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e17"></a>
## p_aglink (l. 312)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_copy`: p_aglink(agEurop, ., ., .) of the other European regions: the aggregates OCG, OOS and WT copied to their members; QC of sugar beet and raw milk: production; FE of raw milk: FU where its positions are zero; FO of the fossil fuels and of the EU regions' rows without a breakdown: QC; the EU's parts' fuel prices: the EU's.

```gams
p_aglink(agEurop,'QC','SBE',agYears) = p_aglink(agEurop,'QP','SBE',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e18"></a>
## p_aglink (l. 316-317)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_difference`: p_aglink(agEurop, ., ., .): OU of sugar beet = QC - BF; DEL of raw milk = QC - FU (where none); BF of the biofuels = QC - OU; NT = EX - IM (where trade), of the biofuels QP - QC; PP of the fossil fuels = CP - TAX.

```gams
p_aglink(agEurop,'OU','SBE',agYears) = p_aglink(agEurop,'QC','SBE',agYears)
                                     - p_aglink(agEurop,'BF','SBE',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e19"></a>
## p_aglink (l. 323)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_copy`: p_aglink(agEurop, ., ., .) of the other European regions: the aggregates OCG, OOS and WT copied to their members; QC of sugar beet and raw milk: production; FE of raw milk: FU where its positions are zero; FO of the fossil fuels and of the EU regions' rows without a breakdown: QC; the EU's parts' fuel prices: the EU's.

```gams
p_aglink(agEurop,'QC','MK',agYears) = p_aglink(agEurop,'QP','MK',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e20"></a>
## p_aglink (l. 328-329)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_FU_MK`: p_aglink(agEurop, 'FU', 'MK', agYears) without a value, not the EU: feed, other use and direct sales.

```gams
p_aglink(agEurop,'FU','MK',agYears) $ ((not  sameas(agEurop,'EUN')) $ (not p_aglink(agEurop,'FU','MK',agYears)))
   = p_aglink(agEurop,'FE','MK',agYears)+p_aglink(agEurop,'OU','MK',agYears)+p_aglink(agEurop,'QP..DS','MK',agYears);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e21"></a>
## p_aglink (l. 332-337)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_copy`: p_aglink(agEurop, ., ., .) of the other European regions: the aggregates OCG, OOS and WT copied to their members; QC of sugar beet and raw milk: production; FE of raw milk: FU where its positions are zero; FO of the fossil fuels and of the EU regions' rows without a breakdown: QC; the EU's parts' fuel prices: the EU's.

```gams
p_aglink(agEurop,'FE','MK',agYears) $ ( (not  sameas(agEurop,'EUN'))
                                      $ p_aglink(agEurop,'FU','MK',agYears)
                                      $ ((p_aglink(agEurop,'FE','MK',agYears)
                                         +p_aglink(agEurop,'OU','MK',agYears)
                                         +p_aglink(agEurop,'QP..DS','MK',agYears)) eq 0))
  = p_aglink(agEurop,'FU','MK',agYears);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e22"></a>
## p_aglink (l. 339-340)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_difference`: p_aglink(agEurop, ., ., .): OU of sugar beet = QC - BF; DEL of raw milk = QC - FU (where none); BF of the biofuels = QC - OU; NT = EX - IM (where trade), of the biofuels QP - QC; PP of the fossil fuels = CP - TAX.

```gams
p_aglink(agEurop,'DEL','MK',agYears) $ ((not  sameas(agEurop,'EUN')) $ (not p_aglink(agEurop,'DEL','MK',agYears)))
   = p_aglink(agEurop,'QC','MK',agYears)-p_aglink(agEurop,'FU','MK',agYears);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e23"></a>
## p_aglink (l. 343-344)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_sum`: p_aglink('EUN', agColsSummable, ., .) without a value: its parts' (agEUparts) for all rows, wheat and raw milk; p_aglink(agEUreg, ., 'CG', .) the coarse grains, (., ., 'WT', .) the wheats, ('FE', 'OM') the meals, ('BF', 'CG') the coarse grains' biofuel use, ('QP..NAGR', agBioF) the non-agricultural sources (bioORES), ('QP', agBioF) the biofuel sources without duplicates: the parts' or members' summed.

```gams
p_aglink('EUN',agColsSummable,'MK',agYears) $ (not  p_aglink('EUN',agColsSummable,'MK',agYears))
  = sum(agEUparts, p_aglink(agEUparts,agColsSummable,'MK',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e24"></a>
## p_aglink (l. 349)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_removed`: p_aglink(agEurop, 'FE', 'BV', .) and ('FU', agBiof, .); stock changes of at most 1E-3 in size: removed.

```gams
p_aglink(agEurop,'FE','BV',agYears) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e25"></a>
## p_aglink (l. 353-354)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_difference`: p_aglink(agEurop, ., ., .): OU of sugar beet = QC - BF; DEL of raw milk = QC - FU (where none); BF of the biofuels = QC - OU; NT = EX - IM (where trade), of the biofuels QP - QC; PP of the fossil fuels = CP - TAX.

```gams
p_aglink(agEurop,'BF',agBiof,agYears) = p_aglink(agEurop,'QC',agBiof,agYears)
  - p_aglink(agEurop,'OU',agBiof,agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e26"></a>
## p_aglink (l. 356)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_removed`: p_aglink(agEurop, 'FE', 'BV', .) and ('FU', agBiof, .); stock changes of at most 1E-3 in size: removed.

```gams
p_aglink(agEurop,'FU',agBiof,agYears) = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e27"></a>
## p_aglink (l. 359)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_copy`: p_aglink(agEurop, ., ., .) of the other European regions: the aggregates OCG, OOS and WT copied to their members; QC of sugar beet and raw milk: production; FE of raw milk: FU where its positions are zero; FO of the fossil fuels and of the EU regions' rows without a breakdown: QC; the EU's parts' fuel prices: the EU's.

```gams
p_aglink(agEurop,'FO',agFosF,agYears) = p_aglink(agEurop,'QC',agFosF,agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e28"></a>
## p_aglink (l. 364-365)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_OU_MOL`: p_aglink(agEurop, 'OU', 'MOL', agYears) without a value: molasses' demand less its positions, not below zero.

```gams
p_aglink(agEurop,'OU','MOL',agYears) $ (not p_aglink(agEurop,'OU','MOL',agYears))
  = max(0,p_aglink(agEurop,'QC','MOL',agYears)-sum(QCposA,p_aglink(agEurop,QCposA,'MOL',agYears)))  ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e29"></a>
## p_aglink (l. 373-374)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_sum`: p_aglink('EUN', agColsSummable, ., .) without a value: its parts' (agEUparts) for all rows, wheat and raw milk; p_aglink(agEUreg, ., 'CG', .) the coarse grains, (., ., 'WT', .) the wheats, ('FE', 'OM') the meals, ('BF', 'CG') the coarse grains' biofuel use, ('QP..NAGR', agBioF) the non-agricultural sources (bioORES), ('QP', agBioF) the biofuel sources without duplicates: the parts' or members' summed.

```gams
p_aglink(agEUparts,'FE','OM',agYears) $ (not p_aglink(agEUparts,'FE','OM',agYears))
         = sum(agRows $ agRowsAggregate_map('OM',agRows), p_aglink(agEUparts,'FE',agRows,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e30"></a>
## p_aglink (l. 379-381)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_FO_OL`: p_aglink(agEUparts, 'FO', 'OL', agYears): oils' food use, demand less biofuel and other use.

```gams
p_aglink(agEUparts,'FO','OL',agYears)
         = p_aglink(agEUparts,'QC','OL',agYears)
           - p_aglink(agEUparts,'BF','OL',agYears) - p_aglink(agEUparts,'OU','OL',agYears);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e31"></a>
## p_aglink (l. 389-391)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_copy`: p_aglink(agEurop, ., ., .) of the other European regions: the aggregates OCG, OOS and WT copied to their members; QC of sugar beet and raw milk: production; FE of raw milk: FU where its positions are zero; FO of the fossil fuels and of the EU regions' rows without a breakdown: QC; the EU's parts' fuel prices: the EU's.

```gams
p_aglink(agEUreg,'FO',agRows,agYears) $ (p_aglink(agEUreg,'QC',agRows,agYears)
    and (not sum(QCposA, p_aglink(agEUreg,QCposA,agRows,agYears))))
  = p_aglink(agEUreg,'QC',agRows,agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e32"></a>
## p_aglink (l. 403-405)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_QC`: p_aglink(agEurop, 'QC', agRows, agYears): demand as its positions (QCposA), raw milk's without FU.

```gams
p_aglink(agEurop,'QC',agRows,agYears) = sum(QCposA, p_aglink(agEurop,QCposA,agRows,agYears))
                                      - p_aglink(agEurop,'FU',agRows,agYears) $ sameas(agRows,'MK')
                                         ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e33"></a>
## p_aglink (l. 426-428)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_difference`: p_aglink(agEurop, ., ., .): OU of sugar beet = QC - BF; DEL of raw milk = QC - FU (where none); BF of the biofuels = QC - OU; NT = EX - IM (where trade), of the biofuels QP - QC; PP of the fossil fuels = CP - TAX.

```gams
p_aglink(agEurop,'NT',agRows,agYears) $((p_aglink(agEurop,'EX',agRows,agYears) +
    p_aglink(agEurop,'IM',agRows,agYears)) >0)
  = p_aglink(agEurop,'EX',agRows,agYears)-p_aglink(agEurop,'IM',agRows,agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e34"></a>
## p_aglink (l. 433-434)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_difference`: p_aglink(agEurop, ., ., .): OU of sugar beet = QC - BF; DEL of raw milk = QC - FU (where none); BF of the biofuels = QC - OU; NT = EX - IM (where trade), of the biofuels QP - QC; PP of the fossil fuels = CP - TAX.

```gams
p_aglink(agEurop,'NT',agBiof,agYears) $(p_aglink(agEurop,'QC',agBiof,agYears))
  = p_aglink(agEurop,'QP',agBiof,agYears)-p_aglink(agEurop,'QC',agBiof,agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e35"></a>
## p_aglink (l. 440-443)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_VST`: p_aglink(agEurop, 'VST', agRows, agYears) with production and demand: the stock change.

```gams
p_aglink(agEurop,'VST',agRows,agYears) $(p_aglink(agEurop,'QP',agRows,agYears)
    and p_aglink(agEurop,'QC',agRows,agYears))
  = p_aglink(agEurop,'QP',agRows,agYears) - p_aglink(agEurop,'QC',agRows,agYears)
    - p_aglink(agEurop,'NT',agRows,agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e36"></a>
## p_aglink (l. 446-447)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_removed`: p_aglink(agEurop, 'FE', 'BV', .) and ('FU', agBiof, .); stock changes of at most 1E-3 in size: removed.

```gams
p_aglink(agEurop,'VST',agRows,agYears) $(abs(p_aglink(agEurop,'VST',agRows,agYears)) LE 1.e-3)
  = 0 ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e37"></a>
## p_aglink (l. 451-455)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_VST_parts`: p_aglink(agEUparts, 'VST', agRows, agYears) where the EU has a stock change: the EU's by the part's share of production plus demand (0 where the EU's sum is not positive).

```gams
p_aglink(agEUparts,'VST',agRows,agYears)$(p_aglink('EUN','VST',agRows,agYears) )
  = (p_aglink('EUN','VST',agRows,agYears)*(p_aglink(agEUparts,'QP',agRows,agYears)
    + p_aglink(agEUparts,'QC',agRows,agYears)) / (p_aglink('EUN','QP',agRows,agYears)
    + p_aglink('EUN','QC',agRows,agYears)) )
      $((p_aglink('EUN','QP',agRows,agYears)+ p_aglink('EUN','QC',agRows,agYears)) > 0) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e38"></a>
## p_aglink (l. 459-463)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_NT_parts`: p_aglink(agEUparts, 'NT', agRows, agYears): production less demand and stock change, where production plus demand is positive.

```gams
p_aglink(agEUparts,'NT',agRows,agYears)
  = ( p_aglink(agEUparts,'QP',agRows,agYears)
    - p_aglink(agEUparts,'QC',agRows,agYears)
    - p_aglink(agEUparts,'VST',agRows,agYears) )
      $( (p_aglink(agEUparts,'QP',agRows,agYears)+p_aglink(agEUparts,'QC',agRows,agYears)) > 0 ) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e39"></a>
## p_aglink (l. 491-493)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_1000t`: p_aglink(agEurop, aglinkBioColsQ / QC / FO, agBioF / agFosF, agYears) with a value: the fuels' quantities times their density.

```gams
p_aglink(agEurop,aglinkBioColsQ,agBioF,agYears) $( p_aglink(agEurop,aglinkBioColsQ,agBioF,agYears) )
  = p_aglink(agEurop,aglinkBioColsQ,agBioF,agYears)
    * sum(aglinkRows_map(biofuels,agBioF),p_density(biofuels)) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e40"></a>
## p_aglink (l. 495-497)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_1000t`: p_aglink(agEurop, aglinkBioColsQ / QC / FO, agBioF / agFosF, agYears) with a value: the fuels' quantities times their density.

```gams
p_aglink(agEurop,'QC',agFosF,agYears) $( p_aglink(agEurop,'QC',agFosF,agYears) )
  = p_aglink(agEurop,'QC',agFosF,agYears)
    * sum(aglinkRows_map(fosfuels,agFosF),p_density(fosfuels)) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e41"></a>
## p_aglink (l. 499-501)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_1000t`: p_aglink(agEurop, aglinkBioColsQ / QC / FO, agBioF / agFosF, agYears) with a value: the fuels' quantities times their density.

```gams
p_aglink(agEurop,'FO',agFosF,agYears) $( p_aglink(agEurop,'FO',agFosF,agYears) )
  = p_aglink(agEurop,'FO',agFosF,agYears)
    * sum(aglinkRows_map(fosfuels,agFosF),p_density(fosfuels)) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e42"></a>
## p_BFyld (l. 508-509)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/biofuel_yields.py`, `p_BFyld`: p_BFyld(feedstock, fuel, agYears) where the EU's feedstock is used for biofuels: the EU's biofuel production from it over that use.

```gams
p_BFyld('WT','ET',agYears) $ p_aglink('EUN','BF','WT',agYears)
  = p_aglink('EUN','QP..WT','ET',agYears)/p_aglink('EUN','BF','WT',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e43"></a>
## p_BFyld (l. 515-516)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/biofuel_yields.py`, `p_BFyld`: p_BFyld(feedstock, fuel, agYears) where the EU's feedstock is used for biofuels: the EU's biofuel production from it over that use.

```gams
p_BFyld('MA','ET',agYears) $ p_aglink('EUN','BF','MA',agYears)
  = p_aglink('EUN','QP..MA','ET',agYears)/p_aglink('EUN','BF','MA',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e44"></a>
## p_BFyld (l. 518-519)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/biofuel_yields.py`, `p_BFyld`: p_BFyld(feedstock, fuel, agYears) where the EU's feedstock is used for biofuels: the EU's biofuel production from it over that use.

```gams
p_BFyld('OCG','ET',agYears) $ p_aglink('EUN','BF','OCG',agYears)
  = p_aglink('EUN','QP..OCG','ET',agYears)/p_aglink('EUN','BF','OCG',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e45"></a>
## p_aglink (l. 522-523)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_sum`: p_aglink('EUN', agColsSummable, ., .) without a value: its parts' (agEUparts) for all rows, wheat and raw milk; p_aglink(agEUreg, ., 'CG', .) the coarse grains, (., ., 'WT', .) the wheats, ('FE', 'OM') the meals, ('BF', 'CG') the coarse grains' biofuel use, ('QP..NAGR', agBioF) the non-agricultural sources (bioORES), ('QP', agBioF) the biofuel sources without duplicates: the parts' or members' summed.

```gams
p_aglink(agRegs,'BF','CG',agYears) $ (not p_aglink(agRegs,'BF','CG',agYears))
  = sum(AgRows $ agRowsAggregate_map('CG',agRows),  p_aglink(agRegs,'BF',AgRows,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e46"></a>
## p_aglink (l. 525-526)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/biofuel_yields.py`, `p_aglink_QP_CG`: p_aglink(agRegs, 'QP..CG', 'ET', agYears) without a value: from maize and the other coarse grains.

```gams
p_aglink(agRegs,'QP..CG','ET',agYears) $ (not p_aglink(agRegs,'QP..CG','ET',agYears))
  = p_aglink(agRegs,'QP..MA','ET',agYears) + p_aglink(agRegs,'QP..OCG','ET',agYears);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e47"></a>
## p_BFyld (l. 528-530)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/biofuel_yields.py`, `p_BFyld`: p_BFyld(feedstock, fuel, agYears) where the EU's feedstock is used for biofuels: the EU's biofuel production from it over that use.

```gams
p_BFyld('CG','ET',agYears) $ p_aglink('EUN','BF','CG',agYears)
  = p_aglink('EUN','QP..CG','ET',agYears)
    /p_aglink('EUN','BF','CG',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e48"></a>
## p_BFyld (l. 534-535)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/biofuel_yields.py`, `p_BFyld_copy`: p_BFyld('CG', 'ET', .) without a value: wheat's; p_BFyld('WTS', 'ET', .): wheat's.

```gams
p_BFyld('CG','ET',agYears) $ (not p_BFyld('CG','ET',agYears))
  = p_BFyld('WT','ET',agYears);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e49"></a>
## p_BFyld (l. 537-538)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/biofuel_yields.py`, `p_BFyld`: p_BFyld(feedstock, fuel, agYears) where the EU's feedstock is used for biofuels: the EU's biofuel production from it over that use.

```gams
p_BFyld('SBE','ET',agYears) $ p_aglink('EUN','BF','SBE',agYears)
  = p_aglink('EUN','QP..SBE','ET',agYears)/p_aglink('EUN','BF','SBE',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e50"></a>
## p_BFyld (l. 540-541)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/biofuel_yields.py`, `p_BFyld`: p_BFyld(feedstock, fuel, agYears) where the EU's feedstock is used for biofuels: the EU's biofuel production from it over that use.

```gams
p_BFyld('VL','BD',agYears) $ p_aglink('EUN','BF','VL',agYears)
  = p_aglink('EUN','QP..VL','BD',agYears)/p_aglink('EUN','BF','VL',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e51"></a>
## p_BFyld (l. 544)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/biofuel_yields.py`, `p_BFyld_copy`: p_BFyld('CG', 'ET', .) without a value: wheat's; p_BFyld('WTS', 'ET', .): wheat's.

```gams
p_BFyld('WTS','ET',agYears) = p_BFyld('WT','ET',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e52"></a>
## p_aglink (l. 554-555)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/biofuel_yields.py`, `p_aglink_QP_feedstock`: p_aglink(agEurop, 'QP..WT' / 'QP..WTS' / 'QP..CG' / 'QP..SBE' / 'QP..VL', ., agYears) (the EU's own but WTS kept): the feedstock's biofuel use times the EU's yield.

```gams
p_aglink(agEurop,'QP..WT','ET',agYears) $ (not  sameas(agEurop,'EUN'))
  = p_aglink(agEurop,'BF','WT',agYears)*p_BFyld('WT','ET',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e53"></a>
## p_aglink (l. 557-558)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/biofuel_yields.py`, `p_aglink_QP_feedstock`: p_aglink(agEurop, 'QP..WT' / 'QP..WTS' / 'QP..CG' / 'QP..SBE' / 'QP..VL', ., agYears) (the EU's own but WTS kept): the feedstock's biofuel use times the EU's yield.

```gams
p_aglink(agEurop,'QP..WTS','ET',agYears)
  = p_aglink(agEurop,'BF','WT',agYears)*p_BFyld('WTS','ET',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e54"></a>
## p_aglink (l. 560-561)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/biofuel_yields.py`, `p_aglink_QP_feedstock`: p_aglink(agEurop, 'QP..WT' / 'QP..WTS' / 'QP..CG' / 'QP..SBE' / 'QP..VL', ., agYears) (the EU's own but WTS kept): the feedstock's biofuel use times the EU's yield.

```gams
p_aglink(agEurop,'QP..CG','ET',agYears) $ (not  sameas(agEurop,'EUN'))
  = p_aglink(agEurop,'BF','CG',agYears)*p_BFyld('CG','ET',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e55"></a>
## p_aglink (l. 563-564)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/biofuel_yields.py`, `p_aglink_QP_feedstock`: p_aglink(agEurop, 'QP..WT' / 'QP..WTS' / 'QP..CG' / 'QP..SBE' / 'QP..VL', ., agYears) (the EU's own but WTS kept): the feedstock's biofuel use times the EU's yield.

```gams
p_aglink(agEurop,'QP..SBE','ET',agYears) $ (not  sameas(agEurop,'EUN'))
  = p_aglink(agEurop,'BF','SBE',agYears)*p_BFyld('SBE','ET',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e56"></a>
## p_aglink (l. 566-567)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/biofuel_yields.py`, `p_aglink_QP_feedstock`: p_aglink(agEurop, 'QP..WT' / 'QP..WTS' / 'QP..CG' / 'QP..SBE' / 'QP..VL', ., agYears) (the EU's own but WTS kept): the feedstock's biofuel use times the EU's yield.

```gams
p_aglink(agEurop,'QP..VL','BD',agYears) $ (not  sameas(agEurop,'EUN'))
  = p_aglink(agEurop,'BF','VL',agYears)*p_BFyld('VL','BD',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e57"></a>
## P_Data (l. 626-629)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `P_Data_BAST`: P_Data(MS, "NAGR" / "DOMM", seco_biof, "BAST"): the mean over BasYrsT of the values at least 1E-12 in size, all the years' values summed. Returns the mean, or None where no year counts.

```gams
P_Data(MS,"NAGR",seco_biof,"BAST")
    $( sum(BasYrsT $ (ABS(P_Data(MS,"NAGR",seco_biof,BasYrsT)) GE 1E-12), 1.) )
  = sum(BasYrsT, P_Data(MS,"NAGR",seco_biof,BasYrsT))
   /sum(BasYrsT $ (ABS(P_Data(MS,"NAGR",seco_biof,BasYrsT)) GE 1E-12), 1.);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e58"></a>
## P_Data (l. 631-634)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `P_Data_BAST`: P_Data(MS, "NAGR" / "DOMM", seco_biof, "BAST"): the mean over BasYrsT of the values at least 1E-12 in size, all the years' values summed. Returns the mean, or None where no year counts.

```gams
P_Data(MS,"DOMM",seco_biof,"BAST")
    $( sum(BasYrsT $ (ABS(P_Data(MS,"DOMM",seco_biof,BasYrsT)) GE 1E-12), 1.) )
  = sum(BasYrsT, P_Data(MS,"DOMM",seco_biof,BasYrsT))
   /sum(BasYrsT $ (ABS(P_Data(MS,"DOMM",seco_biof,BasYrsT)) GE 1E-12), 1.);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e59"></a>
## p_nagrShare (l. 637-642)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_share_E14`: p_nagrShare, p_demShare('E14', .): the old member states' share of the EU's non-agricultural biofuels, biofuel demand (BAST) and fossil fuel demand (BASM).

```gams
p_nagrShare('E14','ET')
   $ (sum(reu14, p_data(reu14,"NAGR","BIOE","BAST"))
   + sum(reu13, p_data(reu13,"NAGR","BIOE","BAST")))
  = sum(reu14, p_data(reu14,"NAGR","BIOE","BAST"))
  / (sum(reu14, p_data(reu14,"NAGR","BIOE","BAST"))
  + sum(reu13, p_data(reu13,"NAGR","BIOE","BAST")));
```

Departures from CAPRI: the sums over the member states are the caller's; the biofuels' shares are 0 where both sums are 0 (CAPRI's $), the fossil fuels' are not guarded (nor are CAPRI's); the domain condition and the loops in the caller (aglink.py).

<a id="e60"></a>
## p_nagrShare (l. 648-653)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_share_E14`: p_nagrShare, p_demShare('E14', .): the old member states' share of the EU's non-agricultural biofuels, biofuel demand (BAST) and fossil fuel demand (BASM).

```gams
p_nagrShare('E14','BD')
   $ (sum(reu14, p_data(reu14,"NAGR","BIOD","BAST"))
   + sum(reu13, p_data(reu13,"NAGR","BIOD","BAST")))
  = sum(reu14, p_data(reu14,"NAGR","BIOD","BAST"))
  / (sum(reu14, p_data(reu14,"NAGR","BIOD","BAST"))
  + sum(reu13, p_data(reu13,"NAGR","BIOD","BAST")));
```

Departures from CAPRI: the sums over the member states are the caller's; the biofuels' shares are 0 where both sums are 0 (CAPRI's $), the fossil fuels' are not guarded (nor are CAPRI's); the domain condition and the loops in the caller (aglink.py).

<a id="e61"></a>
## p_nagrShare (l. 655)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_share_NMS`: p_nagrShare, p_secgShare, p_demShare('NMS', .): one less the old member states'.

```gams
p_nagrShare('NMS',agBioF) = 1-p_nagrShare('E14',agBioF);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e62"></a>
## p_secgShare (l. 662)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_secgShare_E14`: p_secgShare('E14', BD / ET): the second generation's share of the EU's biofuels in the old member states (85% of biodiesel, 50% of ethanol).

```gams
p_secgShare('E14','BD') = 0.85;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e63"></a>
## p_secgShare (l. 663)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_secgShare_E14`: p_secgShare('E14', BD / ET): the second generation's share of the EU's biofuels in the old member states (85% of biodiesel, 50% of ethanol).

```gams
p_secgShare('E14','ET') = 0.50;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e64"></a>
## p_secgShare (l. 664)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_share_NMS`: p_nagrShare, p_secgShare, p_demShare('NMS', .): one less the old member states'.

```gams
p_secgShare('NMS',agBiof) = 1-p_secgShare('E14',agBiof);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e65"></a>
## p_demShare (l. 667-672)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_share_E14`: p_nagrShare, p_demShare('E14', .): the old member states' share of the EU's non-agricultural biofuels, biofuel demand (BAST) and fossil fuel demand (BASM).

```gams
p_demShare('E14','ET')
  $ (sum(reu14, p_data(reu14,'DOMM','BIOE','BAST'))
  +  sum(reu13, p_data(reu13,'DOMM','BIOE','BAST')))
  = sum(reu14, p_data(reu14,'DOMM','BIOE','BAST'))
  / (sum(reu14, p_data(reu14,'DOMM','BIOE','BAST'))
  +  sum(reu13, p_data(reu13,'DOMM','BIOE','BAST'))) ;
```

Departures from CAPRI: the sums over the member states are the caller's; the biofuels' shares are 0 where both sums are 0 (CAPRI's $), the fossil fuels' are not guarded (nor are CAPRI's); the domain condition and the loops in the caller (aglink.py).

<a id="e66"></a>
## p_demShare (l. 673-678)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_share_E14`: p_nagrShare, p_demShare('E14', .): the old member states' share of the EU's non-agricultural biofuels, biofuel demand (BAST) and fossil fuel demand (BASM).

```gams
p_demShare('E14','BD')
  $ (sum(reu14, p_data(reu14,'DOMM','BIOD','BAST'))
  + sum(reu13, p_data(reu13,'DOMM','BIOD','BAST')))
  = sum(reu14, p_data(reu14,'DOMM','BIOD','BAST'))
  / (sum(reu14, p_data(reu14,'DOMM','BIOD','BAST'))
  + sum(reu13, p_data(reu13,'DOMM','BIOD','BAST'))) ;
```

Departures from CAPRI: the sums over the member states are the caller's; the biofuels' shares are 0 where both sums are 0 (CAPRI's $), the fossil fuels' are not guarded (nor are CAPRI's); the domain condition and the loops in the caller (aglink.py).

<a id="e67"></a>
## p_demShare (l. 679)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_share_NMS`: p_nagrShare, p_secgShare, p_demShare('NMS', .): one less the old member states'.

```gams
p_demShare('NMS',agBioF) = 1-p_demShare('E14',agBioF);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e68"></a>
## p_aglink (l. 688-689)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_sum`: p_aglink('EUN', agColsSummable, ., .) without a value: its parts' (agEUparts) for all rows, wheat and raw milk; p_aglink(agEUreg, ., 'CG', .) the coarse grains, (., ., 'WT', .) the wheats, ('FE', 'OM') the meals, ('BF', 'CG') the coarse grains' biofuel use, ('QP..NAGR', agBioF) the non-agricultural sources (bioORES), ('QP', agBioF) the biofuel sources without duplicates: the parts' or members' summed.

```gams
p_aglink(agEurop,'QP..NAGR',agBiof,agYears) $  (not p_aglink(agEurop,'QP..NAGR',agBiof,agYears))
  = sum(aglinkCols_bioMap("bioORES",AGLINKCols), p_aglink(agEurop,AGLINKCols,agBiof,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e69"></a>
## p_aglink (l. 691-692)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_aglink_parts_share`: p_aglink(agEUparts, 'QP..NAGR' / 'QP..SEC' / 'QC', agBioF / agFosF, agYears): the EU's times the part's share.

```gams
p_aglink(agEUparts,'QP..NAGR',agBioF,agYears) $  p_aglink('EUN','QP..NAGR',agBiof,agYears)
  = p_aglink('EUN','QP..NAGR',agBiof,agYears) * p_nagrShare(agEUparts,agBiof) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e70"></a>
## p_aglink (l. 696-697)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_aglink_QP_SEC`: p_aglink(agEurop, 'QP..SEC', agBIof, agYears) without a value: from agricultural residues and energy crops.

```gams
p_aglink(agEurop,'QP..SEC',agBIof,agYears) $ (not p_aglink(agEurop,'QP..SEC',agBIof,agYears))
  = p_aglink(agEurop,'QP..ARES',agBIof,agYears)+p_aglink(agEurop,'QP..ECR',agBIof,agYears);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e71"></a>
## p_aglink (l. 699-700)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_aglink_parts_share`: p_aglink(agEUparts, 'QP..NAGR' / 'QP..SEC' / 'QC', agBioF / agFosF, agYears): the EU's times the part's share.

```gams
p_aglink(agEUparts,'QP..SEC',agBIof,agYears) $ p_aglink('EUN','QP..SEC',agBIof,agYears)
  = p_aglink('EUN','QP..SEC',agBIof,agYears)  *p_secgShare(agEUparts,agBIof) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e72"></a>
## p_aglink (l. 719-720)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_sum`: p_aglink('EUN', agColsSummable, ., .) without a value: its parts' (agEUparts) for all rows, wheat and raw milk; p_aglink(agEUreg, ., 'CG', .) the coarse grains, (., ., 'WT', .) the wheats, ('FE', 'OM') the meals, ('BF', 'CG') the coarse grains' biofuel use, ('QP..NAGR', agBioF) the non-agricultural sources (bioORES), ('QP', agBioF) the biofuel sources without duplicates: the parts' or members' summed.

```gams
p_aglink(agEurop,'QP',agBiof,agYears)
   = sum(bioSrcNoDupl, p_aglink(agEurop,bioSrcNoDupl,agBiof,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e73"></a>
## p_aglink (l. 725-733)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_aglink_QC_EUN`: p_aglink('EUN', 'QC', agBiof, aglinkYears) without a value: production times the demand over production of the years within 5 with both.

```gams
p_aglink('EUN','QC',agBiof,aglinkYears) $ ((not p_aglink('EUN','QC',agBiof,aglinkYears)) $ agYears(aglinkYears)
  $ sum(agYears $ ((abs(calyea(aglinkYears)-calyea(agYears)) le 5) $ p_aglink('EUN','QP',agBiof,agYears) $ p_aglink('EUN','QC',agBiof,agYears)),
        p_aglink('EUN','QP',agBiof,agYears)))
  = p_aglink('EUN','QP',agBiof,aglinkYears)
  * sum(agYears $ ((abs(calyea(aglinkYears)-calyea(agYears)) le 5) $ p_aglink('EUN','QP',agBiof,agYears) $ p_aglink('EUN','QC',agBiof,agYears)),
        p_aglink('EUN','QC',agBiof,agYears))
  / sum(agYears $ ((abs(calyea(aglinkYears)-calyea(agYears)) le 5) $ p_aglink('EUN','QP',agBiof,agYears) $ p_aglink('EUN','QC',agBiof,agYears)),
        p_aglink('EUN','QP',agBiof,agYears))
    ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e74"></a>
## p_aglink (l. 736-737)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_aglink_parts_share`: p_aglink(agEUparts, 'QP..NAGR' / 'QP..SEC' / 'QC', agBioF / agFosF, agYears): the EU's times the part's share.

```gams
p_aglink(agEUparts,'QC',agBiof,agYears)
  = p_aglink('EUN','QC',agBiof,agYears)*p_demShare(agEUparts,agBiof) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e75"></a>
## p_aglink (l. 742)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_difference`: p_aglink(agEurop, ., ., .): OU of sugar beet = QC - BF; DEL of raw milk = QC - FU (where none); BF of the biofuels = QC - OU; NT = EX - IM (where trade), of the biofuels QP - QC; PP of the fossil fuels = CP - TAX.

```gams
p_aglink(agEurop,'NT',agBioF,agYears) = p_aglink(agEurop,'QP',agBioF,agYears)-p_aglink(agEurop,'QC',agBioF,agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e76"></a>
## p_aglink (l. 747-748)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_aglink_OU_parts`: p_aglink(agEUparts, 'OU', agBioF, agYears): the EU's other use by the part's share of demand.

```gams
p_aglink(agEUparts,'OU',agBioF,agYears)
  = p_aglink('EUN','OU',agBioF,agYears)*p_aglink(agEUparts,'QC',agBioF,agYears)/p_aglink('EUN','QC',agBioF,agYears) ;
```

Departures from CAPRI: the caller gives 0 where the EU has no demand (CAPRI divides by it); the domain condition and the loops in the caller (aglink.py).

<a id="e77"></a>
## p_aglink (l. 750)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_difference`: p_aglink(agEurop, ., ., .): OU of sugar beet = QC - BF; DEL of raw milk = QC - FU (where none); BF of the biofuels = QC - OU; NT = EX - IM (where trade), of the biofuels QP - QC; PP of the fossil fuels = CP - TAX.

```gams
p_aglink(agEurop,'bf',agBioF,agYears) = p_aglink(agEurop,'QC',agBioF,agYears) -  p_aglink(agEurop,'OU',agBioF,agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e78"></a>
## p_demShare (l. 756-758)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_share_E14`: p_nagrShare, p_demShare('E14', .): the old member states' share of the EU's non-agricultural biofuels, biofuel demand (BAST) and fossil fuel demand (BASM).

```gams
p_demShare('E14','DIE')  = sum(reu14, p_data(reu14,'DOMM','DISL','BASM'))
  / (sum(reu14, p_data(reu14,'DOMM','DISL','BASM'))
  +  sum(reu13, p_data(reu13,'DOMM','DISL','BASM'))) ;
```

Departures from CAPRI: the sums over the member states are the caller's; the biofuels' shares are 0 where both sums are 0 (CAPRI's $), the fossil fuels' are not guarded (nor are CAPRI's); the domain condition and the loops in the caller (aglink.py).

<a id="e79"></a>
## p_demShare (l. 759-761)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_share_E14`: p_nagrShare, p_demShare('E14', .): the old member states' share of the EU's non-agricultural biofuels, biofuel demand (BAST) and fossil fuel demand (BASM).

```gams
p_demShare('E14','GAS')  = sum(reu14, p_data(reu14,'DOMM','GASL','BASM'))
  / (sum(reu14, p_data(reu14,'DOMM','GASL','BASM'))
  + sum(reu13, p_data(reu13,'DOMM','GASL','BASM'))) ;
```

Departures from CAPRI: the sums over the member states are the caller's; the biofuels' shares are 0 where both sums are 0 (CAPRI's $), the fossil fuels' are not guarded (nor are CAPRI's); the domain condition and the loops in the caller (aglink.py).

<a id="e80"></a>
## p_demShare (l. 762)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_share_NMS`: p_nagrShare, p_secgShare, p_demShare('NMS', .): one less the old member states'.

```gams
p_demShare('NMS',agFosF) = 1-p_demShare('E14',agFosF);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e81"></a>
## p_aglink (l. 765-766)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_aglink_parts_share`: p_aglink(agEUparts, 'QP..NAGR' / 'QP..SEC' / 'QC', agBioF / agFosF, agYears): the EU's times the part's share.

```gams
p_aglink(agEUparts,'QC',agFosF,agYears)
  = p_aglink('EUN','QC',agFosF,agYears)*p_demShare(agEUparts,agFosF) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e82"></a>
## p_aglink (l. 792-794)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_aglink_XR`: p_aglink(agEurop, agPri, agFuels, agYears) with an exchange rate: the fuel prices in EUR (the EU's rate over the region's).

```gams
p_aglink(agEurop,agPri,agFuels,agYears)  $ p_aglinkOri(agEurop,'XR','ME',agYears)
  = p_aglink(agEurop,agPri,agFuels,agYears)
  * p_aglinkOri('EUN','XR','ME',agYears)/ p_aglinkOri(agEurop,'XR','ME',agYears);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e83"></a>
## p_aglink (l. 798-802)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_aglink_per_toe`: p_aglink(agEurop, agPri, agBioF / agFosF, agYears), p_aglink('WLD', 'XP', agBioF, .): per toe (x 10 / density / p_oilEqu, both summed over the fuel's CAPRI rows by the caller).

```gams
  p_aglink(agEurop,agPri,agBioF,agYears)
*  - to 1000 liters
  = p_aglink(agEurop,agPri,agBioF,agYears) * 10
*  - to ton                                                    - to toe
    / sum(aglinkRows_map(biofuels,agBioF),p_density(biofuels))  / sum(aglinkRows_map(biofuels,agBioF),p_oilEqu(biofuels));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e84"></a>
## p_aglink (l. 804-805)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_aglink_per_toe`: p_aglink(agEurop, agPri, agBioF / agFosF, agYears), p_aglink('WLD', 'XP', agBioF, .): per toe (x 10 / density / p_oilEqu, both summed over the fuel's CAPRI rows by the caller).

```gams
p_aglink('WLD','XP',agBioF,agYears)  = p_aglink('WLD','XP',agBioF,agYears) * 10
  / sum(aglinkRows_map(biofuels,agBioF),p_density(biofuels))  / sum(aglinkRows_map(biofuels,agBioF),p_oilEqu(biofuels));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e85"></a>
## p_aglink (l. 810-812)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_aglink_per_toe`: p_aglink(agEurop, agPri, agBioF / agFosF, agYears), p_aglink('WLD', 'XP', agBioF, .): per toe (x 10 / density / p_oilEqu, both summed over the fuel's CAPRI rows by the caller).

```gams
  p_aglink(agEurop,agPri,agFosF,agYears) = p_aglink(agEurop,agPri,agFosF,agYears) * 10
*    - to ton                                                   - to toe
    / sum(aglinkRows_map(fosfuels,agFosF),p_density(fosfuels))  / sum(aglinkRows_map(fosfuels,agFosF),p_oilEqu(fosfuels));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e86"></a>
## p_aglink (l. 815-816)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_difference`: p_aglink(agEurop, ., ., .): OU of sugar beet = QC - BF; DEL of raw milk = QC - FU (where none); BF of the biofuels = QC - OU; NT = EX - IM (where trade), of the biofuels QP - QC; PP of the fossil fuels = CP - TAX.

```gams
p_aglink(agEurop,'PP',agFosF,agYears)
  = p_aglink(agEurop,'CP',agFosF,agYears) - p_aglink(agEurop,'TAX',agFosF,agYears);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e87"></a>
## p_aglink (l. 819)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/shares.py`, `p_aglink_XP_OIL`: p_aglink('WLD', 'XP', 'OIL', agYears): crude oil's world price per ton (x 10 / CRDO's density).

```gams
p_aglink('WLD','XP','OIL',agYears)  = p_aglink('WLD','XP','OIL',agYears) * 10 / p_density('CRDO') ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e88"></a>
## p_aglink (l. 822)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglink_copy`: p_aglink(agEurop, ., ., .) of the other European regions: the aggregates OCG, OOS and WT copied to their members; QC of sugar beet and raw milk: production; FE of raw milk: FU where its positions are zero; FO of the fossil fuels and of the EU regions' rows without a breakdown: QC; the EU's parts' fuel prices: the EU's.

```gams
p_aglink(agEuparts,agPri,agFuels,agYears)  = p_aglink("EUN",agPri,agFuels,agYears)  ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e89"></a>
## p_aglinkTrd (l. 878-880)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,colsMappedAglink,rowsMappedAglink,agYears) = sum((aglinkRegions_map(EuropReg,agEurop),
  aglinkCols_map(colsMappedAglink,aglinkColsMapped),aglinkRows_map(rowsMappedAglink,aglinkRowsMapped)),
  p_aglink(agEurop,aglinkColsMapped,aglinkRowsMapped,agYears)) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e90"></a>
## p_aglinkTrd (l. 887-888)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'INHA','LEVL',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'POP','ME',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e91"></a>
## p_aglink (l. 891)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglink_XR_parts`: p_aglink('E14' / 'NMS', 'XR', 'ME', agYears) without a value: the EU's exchange rate.

```gams
p_aglink('E14','XR','ME',agYears) $ (not p_aglink('E14','XR','ME',agYears)) = p_aglink('EUN','XR','ME',agYears);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e92"></a>
## p_aglink (l. 892)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglink_XR_parts`: p_aglink('E14' / 'NMS', 'XR', 'ME', agYears) without a value: the EU's exchange rate.

```gams
p_aglink('NMS','XR','ME',agYears) $ (not p_aglink('NMS','XR','ME',agYears)) = p_aglink('EUN','XR','ME',agYears);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e93"></a>
## p_aglinkTrd (l. 894-895)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'XR','LEVL',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'XR','ME',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e94"></a>
## p_aglinkTrd (l. 898-899)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'GDPI','LEVL',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'GDPI','ME',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e95"></a>
## p_SSPAglink (l. 965)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/macro.py`, `p_SSPAglink_INHA_2000`: p_SSPAglink(GlobiomCountry, "INHA", "SSP2", "2000"): IIASA's SSP2 population.

```gams
p_SSPAglink(GlobiomCountry,"INHA","SSP2","2000") = p_SSPMacroOri("IIASA","SSP2","POP",GlobiomCountry,"2000")     ;
```

Departures from CAPRI: the domain condition and the loops in the caller (macro.inha).

<a id="e96"></a>
## p_SSPAglink (l. 982-985)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/macro.py`, `p_SSPAglink_INHA_agYears`: p_SSPAglink(GlobiomCountry(TAW), "INHA", "SSP2", agYears) without a value: 2000's times the population's change from 2000 of the country's Aglink regions (POP ME) or EU countries (p_aglinkMacroEU).

```gams
p_SSPAglink(GlobiomCountryTAW,"INHA","SSP2",agYears) $ (not p_SSPAglink(GlobiomCountryTAW,"INHA","SSP2",agYears))
  = p_SSPAglink(GlobiomCountryTAW,"INHA","SSP2","2000")
  * sum((GlobiomCountry_FAOreg(GlobiomCountryTAW,FAOregions),FAOreg_AGMacroreg(FAOregions,AGLINKRegions)),
        p_AGLINKOri(AGLINKRegions,"POP","ME",AGYears)/p_AGLINKOri(AGLINKRegions,"POP","ME","2000"));
```

Departures from CAPRI: CAPRI divides by each 2000 value; the caller leaves out those without one; the loops in the caller (macro.inha).

<a id="e97"></a>
## p_SSPAglink (l. 994-997)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/macro.py`, `p_SSPAglink_INHA_agYears`: p_SSPAglink(GlobiomCountry(TAW), "INHA", "SSP2", agYears) without a value: 2000's times the population's change from 2000 of the country's Aglink regions (POP ME) or EU countries (p_aglinkMacroEU).

```gams
p_SSPAglink(GlobiomCountry,"INHA","SSP2",agYears) $ (not p_SSPAglink(GlobiomCountry,"INHA","SSP2",agYears))
  = p_SSPAglink(GlobiomCountry,"INHA","SSP2","2000")
  * sum((GlobiomCountry_FAOreg(GlobiomCountry,FAOregions),FAOreg_AGMacroreg(FAOregions,ctrcode)),
        p_aglinkMacroEU(ctrcode,"POP",AGYears)/p_aglinkMacroEU(ctrcode,"POP","2000"));
```

Departures from CAPRI: CAPRI divides by each 2000 value; the caller leaves out those without one; the loops in the caller (macro.inha).

<a id="e98"></a>
## p_SSPAglink (l. 1006-1009)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/macro.py`, `p_SSPAglink_INHA_after_lst_dgagri`: p_SSPAglink(GlobiomCountry, "INHA", "SSP2", years) after %lst_dgagri%: %lst_dgagri%'s times SSP2's change.

```gams
p_SSPAglink(GlobiomCountry,"INHA","SSP2",years) $ ( (calyea(years) gt calyea("%lst_dgagri%"))
                                                  $ p_SSPMacroOri("IIASA","SSP2","POP",GlobiomCountry,"%lst_dgagri%"))
   = p_SSPAglink(GlobiomCountry,"INHA","SSP2","%lst_dgagri%")
   * p_SSPMacroOri("IIASA","SSP2","POP",GlobiomCountry,years)/p_SSPMacroOri("IIASA","SSP2","POP",GlobiomCountry,"%lst_dgagri%")     ;
```

Departures from CAPRI: the domain condition and the loops in the caller (macro.inha).

<a id="e99"></a>
## p_SSPAglink (l. 1041-1045)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/macro.py`, `p_SSPAglink_interpolated`: p_SSPAglink(GlobiomCountryTaw, macro, "SSP2", simyyy) between two SSP years: linear.

```gams
p_SSPAglink(GlobiomCountryTaw,macro,"SSP2",simyyy)  $ SUM( (sspYr1) $ p_SSPAglink(GlobiomCountryTaw,macro,"SSP2",sspYr1),1)
=  p_SSPAglink(GlobiomCountryTaw,macro,"SSP2",sspYr)
+  (ORDT(simyyy)-ORDT(sspYr))
*  (p_SSPAglink(GlobiomCountryTaw,macro,"SSP2",sspYr+1) - p_SSPAglink(GlobiomCountryTaw,macro,"SSP2",sspYr))
/  (ORDT(sspYr+1)-ORDT(sspYr));
```

Departures from CAPRI: CAPRI's ORDT differences are taken as calendar years (the time set has every year); the loops in the caller (macro.inha).

<a id="e100"></a>
## p_aglinkMacro (l. 1051-1052)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/macro.py`, `p_aglinkMacro`: p_aglinkMacro(rmAll, macro, Years): the countries' population summed to CAPRI's regions (GlobiomCountry_FAOreg, FAOregions_map).

```gams
p_aglinkMacro(rmAll,macro,Years)=sum((GlobiomCountry_FAOreg(GlobiomCountryTaw,FAOregions),FAOregions_map(rmAll,FAOregions)),
p_SSPAglink(GlobiomCountryTaw,macro,"SSP2",years) );
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them); the loops in the caller (macro.inha).

<a id="e101"></a>
## p_aglinkMacro (l. 1064-1067)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/macro.py`, `p_aglinkMacro_BAS`: p_aglinkMacro(RMS, macro, "BAS"): the mean of the nonzero values within a year of %BaseYear%.

```gams
p_aglinkMacro(RMS,macro,"BAS") $ SUM(years $ ( (ABS(OrdT(years)-OrdT("20%BAS%")) LE 1)
    and p_aglinkMacro(RMS,macro,years)),1.)
  = SUM(years $ (ABS(OrdT(years)-OrdT("20%BAS%")) LE 1),p_aglinkMacro(RMS,macro,years))
    / SUM(years $ ((ABS(OrdT(years)-OrdT("20%BAS%")) LE 1) and p_aglinkMacro(RMS,macro,years)),1.);
```

Departures from CAPRI: the domain condition and the loops in the caller (macro.inha).

<a id="e102"></a>
## p_aglinkTrd (l. 1075-1079)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
  p_aglinkTrd(EuropReg,cols,'LEVL',agYears)
*     condition needed, otherwise macro info is deleted
    $ sum((aglinkRegions_map(EuropReg,agEurop),aglinkAct_map(cols,agRows)),1)
    = sum((aglinkRegions_map(EuropReg,agEurop),aglinkAct_map(cols,agRows)),
             p_aglink(agEurop,'AH',agRows,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e103"></a>
## p_aglinkTrd (l. 1083-1085)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_YILD`: p_aglinkTrd(EuropReg, cols, 'YILD', agYears): Aglink's yields (t/ha) in kg/ha, summed.

```gams
p_aglinkTrd(EuropReg,cols,'YILD',agYears) = sum((agEurop,agRows)
    $(aglinkRegions_map(EuropReg,agEurop) and aglinkAct_map(cols,agRows)),
  1000*p_aglink(agEurop,'YLD',agRows,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e104"></a>
## p_aglinkTrd (l. 1090-1091)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,dcows,'LEVL',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'CI','MK',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e105"></a>
## p_aglinkTrd (l. 1093-1094)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'SCOW','LEVL',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'CI','BV',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e106"></a>
## p_aglinkTrd (l. 1102-1103)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_BIOF_SUGA`: p_aglinkTrd(EuropReg, 'BIOF', 'SUGA', agYears): 16% of the sugar beet used for biofuels.

```gams
p_aglinkTrd(EuropReg,'BIOF','SUGA',agYears) = 0.16 *
  sum(aglinkRegions_map(EuropReg,agEurop),p_aglink(agEurop,'BF','SBE',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e107"></a>
## p_aglinkTrd (l. 1116-1117)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'GROF',rows,agYears) = sum((aglinkRegions_map(EuropReg,agEurop),
  aglinkRows_map(rows,agPrim)), p_aglink(agEurop,'QP',agPrim,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e108"></a>
## p_domShare (l. 1123-1126)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_domShare`: p_domShare(EuropReg, colsGrof / colsInd / colsHcom, rowsMappedAglink): the member states' BASM of the column over GROF's, or over the group's sum.

```gams
p_domShare(EuropReg,colsGrof,rowsMappedAglink)
  $ sum(aglinkRegions_map(MS,agEurop) $ aglinkRegions_map(EuropReg,agEurop), p_data(MS,'GROF',rowsMappedAglink,'BASM'))
  = sum(aglinkRegions_map(MS,agEurop) $ aglinkRegions_map(EuropReg,agEurop), p_data(MS,colsGROF,rowsMappedAglink,'BASM'))
  / sum(aglinkRegions_map(MS,agEurop) $ aglinkRegions_map(EuropReg,agEurop), p_data(MS,'GROF',rowsMappedAglink,'BASM'));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e109"></a>
## p_aglinkTrd (l. 1129-1130)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_colsGrof`: p_aglinkTrd(EuropReg, colsGrof, rows, agYears) with a share: the share of gross production.

```gams
p_aglinkTrd(EuropReg,colsGrof,rows,agYears) $(p_domShare(EuropReg,colsGrof,rows))
  = p_domShare(EuropReg,colsGrof,rows) * p_aglinkTrd(EuropReg,'GROF',rows,agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e110"></a>
## p_aglinkTrd (l. 1132)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd('EU27yr19',colsGrof,rows,agYears) = sum(EUparts,p_aglinkTrd(EUparts,colsGrof,rows,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e111"></a>
## p_domShare (l. 1149-1152)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_domShare`: p_domShare(EuropReg, colsGrof / colsInd / colsHcom, rowsMappedAglink): the member states' BASM of the column over GROF's, or over the group's sum.

```gams
p_domShare(EuropReg,colsInd,rowsMappedAglink)
  $ sum((colsInd1,aglinkRegions_map(MS,agEurop)) $ aglinkRegions_map(EuropReg,agEurop), p_data(MS,colsInd1,rowsMappedAglink,'BASM'))
  = sum(aglinkRegions_map(MS,agEurop) $ aglinkRegions_map(EuropReg,agEurop), p_data(MS,colsInd,rowsMappedAglink,'BASM'))
  / sum((colsInd1,aglinkRegions_map(MS,agEurop)) $ aglinkRegions_map(EuropReg,agEurop), p_data(MS,colsInd1,rowsMappedAglink,'BASM'));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e112"></a>
## p_aglinkTrd (l. 1155-1160)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_colsInd`: p_aglinkTrd(EuropReg, colsInd, rows, agYears): the share of Aglink's crush, delivery, sweetener and other use.

```gams
p_aglinkTrd(EuropReg,colsInd,rows,agYears)
  = sum( (aglinkRegions_map(EuropReg,agEurop),aglinkRows_map(rows,agRows)),
    p_domShare(EuropReg,colsInd,rows) * (p_aglink(agEurop,'CR',agRows,agYears)
                                       + p_aglink(agEurop,'DEL',agRows,agYears)
                                       + p_aglink(agEurop,'SWG',agRows,agYears)
                                       + p_aglink(agEurop,'OU',agRows,agYears)) );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e113"></a>
## p_aglinkTrd (l. 1162)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd('EU27yr19',colsInd,rows,agYears) = sum(EUparts,p_aglinkTrd(EUparts,colsInd,rows,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e114"></a>
## p_aglinkTrd (l. 1166-1167)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'INDM','BIOE',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
   p_aglink(agEurop,'OU','ET',agYears)) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e115"></a>
## p_aglinkTrd (l. 1169)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_removed`: p_aglinkTrd(EuropReg, 'LOSM', 'BIOE', .), (., 'MILK', .), (pric, 'RICE', .) once copied to PARI: removed.

```gams
p_aglinkTrd(EuropReg,'LOSM','BIOE',agYears) = 0 ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e116"></a>
## p_domShare (l. 1177-1180)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_domShare`: p_domShare(EuropReg, colsGrof / colsInd / colsHcom, rowsMappedAglink): the member states' BASM of the column over GROF's, or over the group's sum.

```gams
p_domShare(EuropReg,colsHcom,rowsMappedAglink)
  $ sum((colsHcom1,aglinkRegions_map(MS,agEurop)) $ aglinkRegions_map(EuropReg,agEurop), p_data(MS,colsHcom1,rowsMappedAglink,'BASM'))
  = sum(aglinkRegions_map(MS,agEurop) $ aglinkRegions_map(EuropReg,agEurop), p_data(MS,colsHcom,rowsMappedAglink,'BASM'))
  / sum((colsHcom1,aglinkRegions_map(MS,agEurop)) $ aglinkRegions_map(EuropReg,agEurop), p_data(MS,colsHcom1,rowsMappedAglink,'BASM'));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e117"></a>
## p_aglinkTrd (l. 1183-1185)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_colsHcom`: p_aglinkTrd(EuropReg, colsHcom, rows, agYears): the share of HCOM, summed over the region's Aglink regions and rows (n equal terms).

```gams
p_aglinkTrd(EuropReg,colsHcom,rows,agYears)
  = sum( (aglinkRegions_map(EuropReg,agEurop),aglinkRows_map(rows,agRows)),
    p_domShare(EuropReg,colsHcom,rows) *  p_aglinkTrd(EuropReg,'HCOM',rows,agYears));
```

Departures from CAPRI: the sum of n equal terms is written n x the term; the domain condition and the loops in the caller (aglink.py).

<a id="e118"></a>
## p_aglinkTrd (l. 1187)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd('EU27yr19',colsHcom,rows,agYears) = sum(EUparts,p_aglinkTrd(EUparts,colsHcom,rows,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e119"></a>
## p_aglinkTrd (l. 1195-1198)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_DOMM_negative`: p_aglinkTrd(EuropReg, HCOM / DOMM, rows, agYears) where DOMM + STCM is negative: raised to 1E-6 above.

```gams
p_aglinkTrd(EuropReg,cols,rows,agYears) $ ((sameas(cols,'HCOM') or sameas(cols,'DOMM'))
  $ ((p_aglinkTrd(EuropReg,'DOMM',rows,agYears)+ p_aglinkTrd(EuropReg,'STCM',rows,agYears)) lt 0))
  = p_aglinkTrd(EuropReg,cols,rows,agYears)
  - (p_aglinkTrd(EuropReg,'DOMM',rows,agYears)+ p_aglinkTrd(EuropReg,'STCM',rows,agYears))+1e-6;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e120"></a>
## p_aglinkTrd (l. 1200-1201)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_plus`: p_aglinkTrd(EuropReg, 'DOMM', rows, .) with the stock change; DOMM of COMI = PRCM + HCOM; WHEA (balance positions, LEVL) without a value: SWHE + DWHE.

```gams
p_aglinkTrd(EuropReg,'DOMM',rows,agYears) = p_aglinkTrd(EuropReg,'DOMM',rows,agYears)
  + p_aglinkTrd(EuropReg,'STCM',rows,agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e121"></a>
## p_aglinkTrd (l. 1218-1219)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_copy`: p_aglinkTrd(EuropReg, cols, ., agYears) outside the EU: the oilseeds' cakes and oils from OILM and OILO; MILK's MAPR = PRCM of COMI, DOMM = MAPR, PRCM = DOMM; PARI's prices: RICE's.

```gams
p_aglinkTrd(EuropReg,cols,rows,agYears) $ ( (not EUreg(EuropReg)) $ sum(SED_TO_CAK(oSeeds,ROWS),1))
  = p_aglinkTrd(EuropReg,cols,"OILM",agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e122"></a>
## p_aglinkTrd (l. 1220-1221)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_copy`: p_aglinkTrd(EuropReg, cols, ., agYears) outside the EU: the oilseeds' cakes and oils from OILM and OILO; MILK's MAPR = PRCM of COMI, DOMM = MAPR, PRCM = DOMM; PARI's prices: RICE's.

```gams
p_aglinkTrd(EuropReg,cols,rows,agYears) $ ( (not EUreg(EuropReg)) $ sum(SED_TO_OIL(oSeeds,ROWS),1))
  = p_aglinkTrd(EuropReg,cols,"OILO",agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e123"></a>
## p_aglinkTrd (l. 1225-1226)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'GROF','COMI',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'QP','MK',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e124"></a>
## p_aglinkTrd (l. 1228-1229)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'LOSF','COMI',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'FE','MK',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e125"></a>
## p_aglinkTrd (l. 1231-1232)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_HCOM_COMI`: p_aglinkTrd(EuropReg, 'HCOM', 'COMI', agYears): raw milk's other use and direct sales, summed.

```gams
p_aglinkTrd(EuropReg,'HCOM','COMI',agYears) =  sum(aglinkRegions_map(EuropReg,agEurop),
    p_aglink(agEurop,'OU','MK',agYears) + p_aglink(agEurop,'QP..DS','MK',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e126"></a>
## p_aglinkTrd (l. 1234-1235)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'PRCM','COMI',agYears) =  sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'DEL','MK',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e127"></a>
## p_aglinkTrd (l. 1237-1238)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_plus`: p_aglinkTrd(EuropReg, 'DOMM', rows, .) with the stock change; DOMM of COMI = PRCM + HCOM; WHEA (balance positions, LEVL) without a value: SWHE + DWHE.

```gams
p_aglinkTrd(EuropReg,'DOMM','COMI',agYears) = p_aglinkTrd(EuropReg,'PRCM','COMI',agYears)
  + p_aglinkTrd(EuropReg,'HCOM','COMI',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e128"></a>
## p_aglinkTrd (l. 1242)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_removed`: p_aglinkTrd(EuropReg, 'LOSM', 'BIOE', .), (., 'MILK', .), (pric, 'RICE', .) once copied to PARI: removed.

```gams
p_aglinkTrd(EuropReg,cols,'MILK',agYears) =  0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e129"></a>
## p_aglinkTrd (l. 1244)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_copy`: p_aglinkTrd(EuropReg, cols, ., agYears) outside the EU: the oilseeds' cakes and oils from OILM and OILO; MILK's MAPR = PRCM of COMI, DOMM = MAPR, PRCM = DOMM; PARI's prices: RICE's.

```gams
p_aglinkTrd(EuropReg,'MAPR','MILK',agYears) = p_aglinkTrd(EuropReg,'PRCM','COMI',agYears);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e130"></a>
## p_aglinkTrd (l. 1246)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_copy`: p_aglinkTrd(EuropReg, cols, ., agYears) outside the EU: the oilseeds' cakes and oils from OILM and OILO; MILK's MAPR = PRCM of COMI, DOMM = MAPR, PRCM = DOMM; PARI's prices: RICE's.

```gams
p_aglinkTrd(EuropReg,'DOMM','MILK',agYears) = p_aglinkTrd(EuropReg,'MAPR','MILK',agYears);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e131"></a>
## p_aglinkTrd (l. 1248)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_copy`: p_aglinkTrd(EuropReg, cols, ., agYears) outside the EU: the oilseeds' cakes and oils from OILM and OILO; MILK's MAPR = PRCM of COMI, DOMM = MAPR, PRCM = DOMM; PARI's prices: RICE's.

```gams
p_aglinkTrd(EuropReg,'PRCM','MILK',agYears) = p_aglinkTrd(EuropReg,'DOMM','MILK',agYears);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e132"></a>
## p_aglinkTrd (l. 1254-1255)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'NAGR','BIOE',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'QP..NAGR','ET',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e133"></a>
## p_aglinkTrd (l. 1257-1258)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'NAGR','BIOD',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'QP..NAGR','BD',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e134"></a>
## p_aglinkTrd (l. 1260-1261)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'SECG','BIOE',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'QP..SEC','ET',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e135"></a>
## p_aglinkTrd (l. 1263-1264)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'SECG','BIOD',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'QP..SEC','BD',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e136"></a>
## p_aglinkTrd (l. 1268-1269)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'bioeWhea','BIOE',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'QP..WT','ET',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e137"></a>
## p_aglinkTrd (l. 1271-1272)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'bioECgra','BIOE',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'QP..CG','ET',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e138"></a>
## p_aglinkTrd (l. 1274-1275)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'bioeSuga','BIOE',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'QP..SBE','ET',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e139"></a>
## p_aglinkTrd (l. 1277-1278)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'bioDOilP','BIOD',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'QP..VL','BD',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e140"></a>
## p_aglinkTrd (l. 1282-1288)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_Exog`: p_aglinkTrd(EuropReg, 'bioeExog' / 'biodExog', ., agYears): production less the feedstocks', the non-agricultural and the second generation biofuels, not below zero.

```gams
p_aglinkTrd(EuropReg,'bioeExog','BIOE',agYears)
= max(0, p_aglinkTrd(EuropReg,'QP','BIOE',agYears)
  - p_aglinkTrd(EuropReg,'bioeWhea','BIOE',agYears)
  - p_aglinkTrd(EuropReg,'bioECgra','BIOE',agYears)
  - p_aglinkTrd(EuropReg,'bioeSuga','BIOE',agYears)
  - p_aglinkTrd(EuropReg,'NAGR','BIOE',agYears)
  - p_aglinkTrd(EuropReg,'SECG','BIOE',agYears) );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e141"></a>
## p_aglinkTrd (l. 1290-1294)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_Exog`: p_aglinkTrd(EuropReg, 'bioeExog' / 'biodExog', ., agYears): production less the feedstocks', the non-agricultural and the second generation biofuels, not below zero.

```gams
p_aglinkTrd(EuropReg,'biodExog','BIOD',agYears)
= max(0,p_aglinkTrd(EuropReg,'QP','BIOD',agYears)
 - p_aglinkTrd(EuropReg,'bioDOilP','BIOD',agYears)
  - p_aglinkTrd(EuropReg,'NAGR','BIOD',agYears)
  - p_aglinkTrd(EuropReg,'SECG','BIOD',agYears) );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e142"></a>
## p_aglinkTrd (l. 1298-1300)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, balPos / GRPC, CERE / OILS, .) of the groups without a value: the members' summed.

```gams
p_aglinkTrd(EuropReg,balPos,GRPR,years) $ ( (sameas(GRPR,'CERE') or  sameas(GRPR,'OILS'))
                                          $ (not p_aglinkTrd(EuropReg,balPos,GRPR,years) ))
  = sum(ROWS_TO_G(rows,GRPR), p_aglinkTrd(EuropReg,balPos,rows,years));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e143"></a>
## p_aglinkTrd (l. 1302-1304)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/cube.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, balPos / GRPC, CERE / OILS, .) of the groups without a value: the members' summed.

```gams
p_aglinkTrd(EuropReg,GRPC,'LEVL',years) $ ( (sameas(GRPC,'CERE') or  sameas(GRPC,'OILS'))
                                          $ (not p_aglinkTrd(EuropReg,GRPC,'LEVL',years) ))
  = sum(CROPC_TO_G(cact,GRPC), p_aglinkTrd(EuropReg,cact,'LEVL',years));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e144"></a>
## p_aglinkTrd (l. 1309-1310)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_plus`: p_aglinkTrd(EuropReg, 'DOMM', rows, .) with the stock change; DOMM of COMI = PRCM + HCOM; WHEA (balance positions, LEVL) without a value: SWHE + DWHE.

```gams
p_aglinkTrd(EuropReg,balPos,'WHEA',years) $ (not p_aglinkTrd(EuropReg,balPos,'WHEA',years) )
=  p_aglinkTrd(EuropReg,balPos,'SWHE',years) + p_aglinkTrd(EuropReg,balPos,'DWHE',years) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e145"></a>
## p_aglinkTrd (l. 1312-1313)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_plus`: p_aglinkTrd(EuropReg, 'DOMM', rows, .) with the stock change; DOMM of COMI = PRCM + HCOM; WHEA (balance positions, LEVL) without a value: SWHE + DWHE.

```gams
p_aglinkTrd(EuropReg,'WHEA','LEVL',years) $ (not p_aglinkTrd(EuropReg,'WHEA','LEVL',years) )
= p_aglinkTrd(EuropReg,'SWHE','LEVL',years)  + p_aglinkTrd(EuropReg,'DWHE','LEVL',years) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e146"></a>
## p_aglinkTrd (l. 1318-1319)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'HCOS','HFCS',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  p_aglink(agEurop,'FO..SHR','HFCS',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e147"></a>
## p_aglinkTrd (l. 1322-1324)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_S1COM`: p_aglinkTrd(EuropReg, 'S1COM', 'HFCS', agYears): HFCS's self-sufficiency (QP / QC where QC), summed.

```gams
p_aglinkTrd(EuropReg,'S1COM','HFCS',agYears) = sum(aglinkRegions_map(EuropReg,agEurop),
  (p_aglink(agEurop,'QP','HFCS',agYears)/p_aglink(agEurop,'QC','HFCS',agYears))
  $ p_aglink(agEurop,'QC','HFCS',agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e148"></a>
## p_aglinkTrd (l. 1360-1365)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_pric_XR`: p_aglinkTrd(EuropReg, pric, rows, agYears) outside the EU, with an exchange rate: the producer prices in EUR, summed.

```gams
p_aglinkTrd(EuropReg,pric,rows,agYears) $ ((not EUreg(EuropReg))
                                        $  sum(aglinkRegions_map(EuropReg,agEurop), p_aglinkOri(agEurop,'XR','ME',agYears)))
= sum((aglinkRegions_map(EuropReg,agEurop), aglinkRows_map(rows,agRows)),
       p_aglink(agEurop,'PP',agRows,agYears)
                 * p_aglinkOri('EUN','XR','ME',agYears)/ p_aglinkOri(agEurop,'XR','ME',agYears)
                 );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e149"></a>
## p_aglinkTrd (l. 1368-1370)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,pric,rows,agYears) $ EUreg(EuropReg)
= sum((aglinkRegions_map(EuropReg,agEurop), aglinkRows_map(rows,agRows)),
       p_aglink(agEurop,'PP',agRows,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e150"></a>
## p_aglinkTrd (l. 1374)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_copy`: p_aglinkTrd(EuropReg, cols, ., agYears) outside the EU: the oilseeds' cakes and oils from OILM and OILO; MILK's MAPR = PRCM of COMI, DOMM = MAPR, PRCM = DOMM; PARI's prices: RICE's.

```gams
p_aglinkTrd(EuropReg,pric,'PARI',agYears) = p_aglinkTrd(EuropReg,pric,'RICE',agYears) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e151"></a>
## p_aglinkTrd (l. 1375)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_removed`: p_aglinkTrd(EuropReg, 'LOSM', 'BIOE', .), (., 'MILK', .), (pric, 'RICE', .) once copied to PARI: removed.

```gams
p_aglinkTrd(EuropReg,pric,'RICE',agYears) = 0.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e152"></a>
## p_aglinkTrd (l. 1381-1382)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'PROCMARG',biofuels,agYears) = sum((aglinkRegions_map(EuropReg,agEurop),aglinkRows_map(biofuels,agbiof)),
  p_aglink(agEurop,'MAR',agbiof,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e153"></a>
## p_aglinkTrd (l. 1384-1385)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'CTAX',fuels,agYears) = sum((aglinkRegions_map(EuropReg,agEurop),aglinkRows_map(fuels,agfuels)),
  p_aglink(agEurop,'TAX',agfuels,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e154"></a>
## p_aglinkTrd (l. 1392-1393)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_UVAG_biofuels`: p_aglinkTrd(EuropReg, 'UVAG', biofuels, agYears): 85% of Aglink's producer price.

```gams
p_aglinkTrd(EuropReg,'UVAG',biofuels,agYears) = sum((aglinkRegions_map(EuropReg,agEurop),aglinkRows_map(biofuels,agbiof)),
  p_aglink(agEurop,'PP',agbiof,agYears)) * 0.85;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e155"></a>
## p_aglinkTrd (l. 1395-1396)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'UVAD',fuels,agYears) = sum((aglinkRegions_map(EuropReg,agEurop),aglinkRows_map(fuels,agfuels)),
  p_aglink(agEurop,'CP',agfuels,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e156"></a>
## p_aglinkTrd (l. 1398-1399)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'UVAP',biofuels,agYears) = sum((aglinkRegions_map(EuropReg,agEurop),aglinkRows_map(biofuels,agbiof)),
  p_aglink(agEurop,'PP',agbiof,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e157"></a>
## p_aglinkTrd (l. 1401-1402)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_UVAP_fosfuels`: p_aglinkTrd(EuropReg, 'UVAP', fosfuels, agYears): the consumer price less the tax, summed.

```gams
p_aglinkTrd(EuropReg,'UVAP',fosfuels,agYears) = sum((aglinkRegions_map(EuropReg,agEurop),aglinkRows_map(fosfuels,agFosF)),
  p_aglink(agEurop,'CP',agFosF,agYears)-p_aglink(agEurop,'TAX',agFosF,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e158"></a>
## p_aglinkTrd (l. 1410-1411)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_sum`: p_aglinkTrd(EuropReg, ., ., agYears): Aglink's values summed over the region's Aglink regions and the mapped columns and rows (the direct links, population, exchange rates, GDP deflator, areas, cows, gross production, biofuels by source, HFCS, the EU's prices, margins, taxes, consumer and producer prices, tariffs); the EU27's over its parts.

```gams
p_aglinkTrd(EuropReg,'TARS',biofuels,agYears) = sum((aglinkRegions_map(EuropReg,agEurop),aglinkRows_map(biofuels,agBioF)),
  p_aglink(agEurop,'TSP',agBioF,agYears));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e159"></a>
## p_aglinkTrd (l. 1413-1414)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_TARV`: p_aglinkTrd(EuropReg, 'TARV', biofuels, agYears): the ad valorem tariff in percent.

```gams
p_aglinkTrd(EuropReg,'TARV',biofuels,agYears) = sum((aglinkRegions_map(EuropReg,agEurop),aglinkRows_map(biofuels,agBioF)),
  p_aglink(agEurop,'TAV',agBioF,agYears))*100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e160"></a>
## p_aglinkTrd (l. 1420-1424)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_aglinkTrd_DDGS`: p_aglinkTrd(EuropReg, pric, 'DDGS', agYears): the prices of distillers' grains and corn gluten feed weighted by their production, summed over the region's Aglink regions with production.

```gams
p_aglinkTrd(EuropReg,pric,'DDGS',agYears)= sum(aglinkRegions_map(EuropReg,agEurop)
    $(p_aglink(agEurop,'QP','DDG',agYears)+p_aglink(agEurop,'QP','CGF',agYears)),
  (p_aglink(agEurop,'PP','DDG',agYears)*p_aglink(agEurop,'QP','DDG',agYears)
  + p_aglink(agEurop,'PP','CGF',agYears)*p_aglink(agEurop,'QP','CGF',agYears))/
  (p_aglink(agEurop,'QP','DDG',agYears)+p_aglink(agEurop,'QP','CGF',agYears)));
```

Departures from CAPRI: the values are added one at a time in their order (as the port accumulated them); the domain condition and the loops in the caller (aglink.py).

<a id="e161"></a>
## p_result (l. 1436-1437)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_result_DGAgri`: p_result(EuropReg, cols, rows, years, 'DGAgri'): p_aglinkTrd where not NA.

```gams
p_result(EuropReg,cols,rows,years,'DGAgri')$(p_aglinkTrd(EuropReg,cols,rows,years) ne NA)
  = p_aglinkTrd(EuropReg,cols,rows,years);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e162"></a>
## p_result (l. 1441)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_result_DGAgri_EXPT_IMPT`: p_result(EUreg, 'EXPT' / 'IMPT', ., ., 'DGAgri'): the EU regions' exports and imports removed (they do not include the EU's internal trade).

```gams
p_result(EUreg,'EXPT',rows,years,'DGAgri') = 0 ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e163"></a>
## p_result (l. 1442)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_result_DGAgri_EXPT_IMPT`: p_result(EUreg, 'EXPT' / 'IMPT', ., ., 'DGAgri'): the EU regions' exports and imports removed (they do not include the EU's internal trade).

```gams
p_result(EUreg,'IMPT',rows,years,'DGAgri') = 0 ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).

<a id="e164"></a>
## p_result (l. 1446-1447)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/aglink2023/mapping.py`, `p_result_DGAgri_max0`: p_result(EuropReg, cols, rows, years, 'DGAGRI') but NTRD: not below zero.

```gams
p_result(EuropReg,cols,rows,years,'DGAGRI') $ (not sameas(cols,'NTRD'))
   = max(0, p_result(EuropReg,cols,rows,years,'DGAGRI'));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (aglink.py and macro.py).
