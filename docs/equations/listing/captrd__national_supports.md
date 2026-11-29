# captrd/national_supports.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/national_supports.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 198 quoted blocks, 0 of them equations; 13 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [31-34](#e1) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_PercentChange_dairy` | ported |
| [37-39](#e2) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_MILK_from_MAPR` | ported |
| [40-43](#e3) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_MILK_from_MAPR` | ported |
| [150](#e4) | `p_natExpert` | `capri_mod.pipeline.captrd.equations.national_support.general.p_natExpert_NECP` | ported |
| [168-169](#e5) | `p_NatExpert` | `capri_mod.pipeline.captrd.equations.national_support.general.p_NatExpert_AVGDAT` | ported |
| [171-175](#e6) | `p_NatExpert` | `capri_mod.pipeline.captrd.equations.national_support.general.p_NatExpert_AVGDAT` | ported |
| [179-193](#e7) | `p_NatExpert` | `capri_mod.pipeline.captrd.equations.national_support.general.p_NatExpert_from_pdata` | ported |
| [197-198](#e8) | `p_NatExpert` | `capri_mod.pipeline.captrd.equations.national_support.general.p_NatExpert_BAS` | ported |
| [209-215](#e9) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Trustlevl_nat` | ported |
| [216](#e10) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Trustlevl_CACT_HERD` | ported |
| [218-228](#e11) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_PercentChange_nat` | ported |
| [232-235](#e12) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Trustlevl_CACT_yield` | ported |
| [237-239](#e13) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_CACT` | ported |
| [244-247](#e14) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Percentchange_lambs` | ported |
| [249-253](#e15) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_TRustlevl_nat_less` | ported |
| [259-264](#e16) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_TRustlevl_nat_less` | ported |
| [276-282](#e17) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_PercentChange_blend` | ported |
| [287-290](#e18) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_Support` | ported |
| [292-296](#e19) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_AT_PIGF_PORK` | ported |
| [298-301](#e20) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [303-306](#e21) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [316-318](#e22) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound` | ported |
| [319-321](#e23) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound` | ported |
| [323-325](#e24) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [330-333](#e25) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_Support` | ported |
| [335-338](#e26) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [365-371](#e27) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_PercentChange_blend` | ported |
| [374-376](#e28) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_BL4_herds` | ported |
| [379-381](#e29) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_BL4_GROF_COMI` | ported |
| [384-386](#e30) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [388-393](#e31) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound_percent` | departure |
| [395-400](#e32) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound_percent` | departure |
| [405-408](#e33) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expertLo_BL4` | ported |
| [410-413](#e34) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expertUp_BL4` | ported |
| [421-423](#e35) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_DE_INDM_MAIF` | ported |
| [425-426](#e36) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [431-439](#e37) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_NT2_INDM_MAIF` | ported |
| [440-441](#e38) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [445-448](#e39) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natDCOW` | ported |
| [450-453](#e40) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [455-459](#e41) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natCOMI` | ported |
| [461-464](#e42) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [467-468](#e43) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [506-509](#e44) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natDCOW` | ported |
| [511-514](#e45) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [516-520](#e46) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natCOMI` | ported |
| [522-525](#e47) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [531-534](#e48) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_EL_COMI` | ported |
| [539-545](#e49) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_PercentChange_blend` | ported |
| [549-552](#e50) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_EL_floor` | ported |
| [556-560](#e51) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_EL_PIGF_HERD` | ported |
| [563-566](#e52) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_EL_TRustlevl` | ported |
| [569-573](#e53) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_EL_floor` | ported |
| [575-579](#e54) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_EL_TRustlevl` | ported |
| [584-587](#e55) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_Support` | ported |
| [589-591](#e56) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [598-601](#e57) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natDCOW` | ported |
| [603-606](#e58) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [608-612](#e59) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natCOMI` | ported |
| [614-617](#e60) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [625-626](#e61) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [633-635](#e62) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_base` | ported |
| [637](#e63) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [640-642](#e64) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [651-653](#e65) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_copy` | ported |
| [654-657](#e66) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [663-664](#e67) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_IT_PIGF` | ported |
| [666](#e68) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [668-671](#e69) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_base` | ported |
| [673](#e70) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [677-679](#e71) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_IT_SCOW` | ported |
| [681](#e72) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [685-687](#e73) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound_percent` | departure |
| [688-690](#e74) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound_percent` | departure |
| [693-697](#e75) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound_percent` | departure |
| [699-703](#e76) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound_percent` | departure |
| [707-710](#e77) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_IT_2025` | ported |
| [712-715](#e78) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound_percent` | departure |
| [716-719](#e79) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound_percent` | departure |
| [721-723](#e80) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [730-732](#e81) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_Support` | ported |
| [733-735](#e82) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [743-746](#e83) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natDCOW` | ported |
| [748-751](#e84) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [753-757](#e85) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natCOMI` | ported |
| [759-762](#e86) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [767-771](#e87) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_PercentChange_support` | ported |
| [773-775](#e88) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [779-781](#e89) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound` | ported |
| [782-784](#e90) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound` | ported |
| [794-796](#e91) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [800-801](#e92) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_PT_PIGF_PORK` | ported |
| [802-803](#e93) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [808-811](#e94) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_PT_SOWS_YPIG` | ported |
| [813-814](#e95) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [816-817](#e96) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_copy` | ported |
| [818-819](#e97) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_copy` | ported |
| [823-832](#e98) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_PT_GROF_cows` | ported |
| [834-835](#e99) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_copy` | ported |
| [836-837](#e100) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_copy` | ported |
| [838-839](#e101) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_copy` | ported |
| [842-844](#e102) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [854-858](#e103) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_base` | ported |
| [860-862](#e104) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [870-876](#e105) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_PercentChange_blend` | ported |
| [883-884](#e106) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [892-900](#e107) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_CY_PercentChange` | ported |
| [905-908](#e108) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_CY_absolute_removed` | ported |
| [910-912](#e109) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [915-917](#e110) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound_percent` | departure |
| [918-920](#e111) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound_percent` | departure |
| [923-928](#e112) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_PercentChange_blend` | ported |
| [934-937](#e113) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_Support` | ported |
| [939-942](#e114) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [952-966](#e115) | `P_Result` | `capri_mod.pipeline.captrd.equations.national_support.by_country.P_Result_support_CS` | ported |
| [971-979](#e116) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_CS_Absolute` | ported |
| [981-984](#e117) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [992-995](#e118) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_BA_POUF` | ported |
| [997-998](#e119) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1006-1008](#e120) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_Support` | ported |
| [1010-1011](#e121) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1021-1024](#e122) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_EE_COMI` | ported |
| [1028-1030](#e123) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound` | ported |
| [1031-1033](#e124) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound` | ported |
| [1035-1037](#e125) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1039-1041](#e126) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound` | ported |
| [1042-1044](#e127) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound` | ported |
| [1050-1053](#e128) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natDCOW` | ported |
| [1055-1058](#e129) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1060-1064](#e130) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natCOMI` | ported |
| [1066-1069](#e131) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1074-1078](#e132) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_Absolute_SHGM` | ported |
| [1080-1083](#e133) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1093-1094](#e134) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1101-1104](#e135) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natDCOW` | ported |
| [1106-1109](#e136) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1111-1115](#e137) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natCOMI` | ported |
| [1117-1120](#e138) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1128-1131](#e139) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natDCOW` | ported |
| [1133-1136](#e140) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1138-1142](#e141) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natCOMI` | ported |
| [1144-1147](#e142) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1152-1156](#e143) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_Absolute_SHGM` | ported |
| [1158-1161](#e144) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1169-1172](#e145) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natDCOW` | ported |
| [1174-1177](#e146) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1179-1183](#e147) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natCOMI` | ported |
| [1185-1188](#e148) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1196-1202](#e149) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_PercentChange_blend` | ported |
| [1207-1210](#e150) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_PercentChange_support` | ported |
| [1212-1214](#e151) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1221-1222](#e152) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1231-1234](#e153) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natDCOW` | ported |
| [1236-1239](#e154) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1241-1245](#e155) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_natCOMI` | ported |
| [1247-1250](#e156) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1255-1256](#e157) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1260-1261](#e158) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_RO_MAIF` | ported |
| [1263](#e159) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1271-1276](#e160) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_Support` | ported |
| [1278-1281](#e161) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1285-1288](#e162) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound` | ported |
| [1289-1292](#e163) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound` | ported |
| [1298-1304](#e164) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_PercentChange_blend` | ported |
| [1307-1309](#e165) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_base` | ported |
| [1311](#e166) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1316-1320](#e167) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_base` | ported |
| [1322-1324](#e168) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1334-1340](#e169) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_PercentChange_blend` | ported |
| [1343-1344](#e170) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound_percent` | departure |
| [1345-1346](#e171) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound_percent` | departure |
| [1350-1352](#e172) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound` | ported |
| [1353-1355](#e173) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound` | ported |
| [1357-1359](#e174) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1363-1366](#e175) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.dairy.p_ExpertSupprt_PercentChange_copy` | ported |
| [1368-1371](#e176) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1382-1388](#e177) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_PercentChange_blend` | ported |
| [1393-1398](#e178) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_Support` | ported |
| [1400-1402](#e179) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1406-1409](#e180) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound` | ported |
| [1410-1413](#e181) | `p_result` | `capri_mod.pipeline.captrd.equations.national_support.result_bounds.p_result_expert_bound` | ported |
| [1421-1427](#e182) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_NO_COMI` | departure |
| [1429-1432](#e183) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1436-1437](#e184) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_Support` | ported |
| [1439-1440](#e185) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1444-1448](#e186) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_NO_mrkKeyPos` | ported |
| [1450-1453](#e187) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1457-1462](#e188) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_Support` | ported |
| [1464-1466](#e189) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1473-1479](#e190) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.by_country.p_ExpertSupprt_TUR` | ported |
| [1488-1489](#e191) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_Support` | ported |
| [1491-1492](#e192) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1496-1501](#e193) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_Absolute_Support` | ported |
| [1503-1505](#e194) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.trust_level_rule.p_ExpertSupprt_trustlevl_rule` | ported |
| [1538-1542](#e195) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_dairy_PercentChange_removed` | ported |
| [1545-1550](#e196) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_dairy_Absolute` | ported |
| [1553-1557](#e197) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_dairy_PercentChange_removed` | ported |
| [1560-1563](#e198) | `p_ExpertSupprt` | `capri_mod.pipeline.captrd.equations.national_support.general.p_ExpertSupprt_dairy_absolute_removed` | ported |

<a id="e1"></a>
## p_ExpertSupprt (l. 31-34)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_PercentChange_dairy`: p_ExpertSupprt(runr, expertdairy_map, EXANTET, "PercentChange"): the dairy absolutes' change from BASM in percent.

```gams
p_ExpertSupprt(runr,cols,rows,EXANTET,"PercentChange") $ (  P_Result(runr,cols,rows,ExanteT,"BASM")
                                                         $ p_ExpertSupprt(runr,cols,rows,EXANTET,"absolute")
                                                         $ expertdairy_map(cols,rows) )
    = (p_ExpertSupprt(runr,cols,rows,EXANTET,"absolute")/P_Result(runr,cols,rows,ExanteT,"BASM"))*100.-100.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e2"></a>
## p_ExpertSupprt (l. 37-39)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_MILK_from_MAPR`: p_ExpertSupprt(runr, "PRCM" / "DOMM", "MILK", EXANTET, "PercentChange" / "Trustlevl"): MAPR.MILK's.

```gams
p_ExpertSupprt(runr,cols,"MILK",EXANTET,"PercentChange") $ ( p_ExpertSupprt(runr,"MAPR","MILK",EXANTET,"PercentChange")
                                                           $ (sameas(cols,"PRCM") or sameas(cols,"DOMM")))
    = p_ExpertSupprt(runr,"MAPR","MILK",EXANTET,"PercentChange");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e3"></a>
## p_ExpertSupprt (l. 40-43)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_MILK_from_MAPR`: p_ExpertSupprt(runr, "PRCM" / "DOMM", "MILK", EXANTET, "PercentChange" / "Trustlevl"): MAPR.MILK's.

```gams
p_ExpertSupprt(runr,cols,"MILK",exanteT,"Trustlevl") $ ( p_ExpertSupprt(runr,cols,"MILK",EXANTET,"PercentChange")
                                                       $ (sameas(cols,"PRCM") or sameas(cols,"DOMM"))
                                                       $ p_ExpertSupprt(runr,"MAPR","MILK",EXANTET,"PercentChange"))
   = p_ExpertSupprt(runr,"MAPR","MILK",exanteT,"Trustlevl");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e4"></a>
## p_natExpert (l. 150)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_natExpert_NECP`: p_natExpert(nuts0, xpCols, "LEV1", simyy) of the columns mapped to COLS: NECP's herds (p_fromNECP).

```gams
p_natExpert(nuts0,xpCols,"LEV1",simyy) $ sum(Expert_to_cols(xpCOLS,COLS),1) = p_fromNECP(NUTS0,xpCols,simyy);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e5"></a>
## p_NatExpert (l. 168-169)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_NatExpert_AVGDAT`: p_NatExpert(MS, ., ., years / basYrsM) without one: time_avg.gms's interpolation p_AVGDAT (the needed years but BASYRSM; BASYRSM where observations lie before and after BAS and beyond the last ex-post year).

```gams
p_NatExpert(MS,xpCOLS,xpROWS,years) $ (  (NOT p_NatExpert(MS,xpCOLS,xpROWS,years) ) $ (not basYrsM(years)) $ neededYears(years))
  = p_AVGDAT(MS,xpCOLS,xpROWS,years);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e6"></a>
## p_NatExpert (l. 171-175)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_NatExpert_AVGDAT`: p_NatExpert(MS, ., ., years / basYrsM) without one: time_avg.gms's interpolation p_AVGDAT (the needed years but BASYRSM; BASYRSM where observations lie before and after BAS and beyond the last ex-post year).

```gams
p_NatExpert(MS,xpCOLS,xpROWS,basYrsM) $ ( sum(expostT $ (p_NatExpert(MS,xpCOLS,xpROWS,expostT) $ (ordT(expostT) LE ordT("BAS"))),1)
                                        $ sum(expostT $ (p_NatExpert(MS,xpCOLS,xpROWS,expostT) $ (ordT(expostT) GT ordT("BAS"))),1)
                                        $ sum(years $ (p_NatExpert(MS,xpCOLS,xpROWS,years) $ (ordT(years) GT ordT("lst_expost"))),1)
                                        $ (not p_NatExpert(MS,xpCOLS,xpROWS,basYrsM)))
  = p_AVGDAT(MS,xpCOLS,xpROWS,basYrsM);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e7"></a>
## p_NatExpert (l. 179-193)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_NatExpert_from_pdata`: p_NatExpert(MS, ., ., basYrsM) without observations on both sides of BAS: p_data mapped to the series times the national source's sum over p_data's over the ex-post years where both have values.

```gams
p_NatExpert(MS,xpCOLS,xpROWS,basYrsM) $ ( (not ( sum(expostT $ (p_NatExpert(MS,xpCOLS,xpROWS,expostT) $ (ordT(expostT) LE ordT("BAS"))),1))
                                               $ sum(expostT $ (p_NatExpert(MS,xpCOLS,xpROWS,expostT) $ (ordT(expostT) GT ordT("BAS"))),1))
                                        $ sum(expostT $ ( p_NatExpert(MS,xpCOLS,xpROWS,expostT)
                                                        $ SUM((Expert_to_cols(xpCOLS,COLS),Expert_to_rows(xpRows,rows)),
                                                          P_Result(MS,Cols,Rows,expostT,"p_data"))), 1)
                                        $ sum(years $ (p_NatExpert(MS,xpCOLS,xpROWS,years) $ (ordT(years) GT ordT("lst_expost"))),1)
                                        $ (not p_NatExpert(MS,xpCOLS,xpROWS,basYrsM)))
 = SUM((Expert_to_cols(xpCOLS,COLS),Expert_to_rows(xpRows,rows)),                P_Result(MS,Cols,Rows,basYrsM,"p_data"))
 * sum(expostT $ ( p_NatExpert(MS,xpCOLS,xpROWS,expostT)
                 $ SUM((Expert_to_cols(xpCOLS,COLS),Expert_to_rows(xpRows,rows)),
                   P_Result(MS,Cols,Rows,expostT,"p_data"))),                    p_NatExpert(MS,xpCOLS,xpROWS,expostT))
 / sum(expostT $ ( p_NatExpert(MS,xpCOLS,xpROWS,expostT)
                 $ SUM((Expert_to_cols(xpCOLS,COLS),Expert_to_rows(xpRows,rows)),
                   P_Result(MS,Cols,Rows,expostT,"p_data"))), SUM((Expert_to_cols(xpCOLS,COLS),Expert_to_rows(xpRows,rows)),
                                                                                 P_Result(MS,Cols,Rows,expostT,"p_data")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e8"></a>
## p_NatExpert (l. 197-198)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_NatExpert_BAS`: p_NatExpert(MSest, ., ., "20%BAS%") where every BASYRSM has a value: their mean.

```gams
p_NatExpert(MSest,xpCOLS,xpROWS,"20%BAS%") $ (SUM(BASYRSM $ p_NatExpert(MSest,xpCOLS,xpROWS,BASYRSM),1.) EQ CARD(BASYRSM))
    = SUM(BASYRSM, p_NatExpert(MSest,xpCOLS,xpROWS,BASYRSM))/CARD(BASYRSM);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e9"></a>
## p_ExpertSupprt (l. 209-215)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Trustlevl_nat`: p_ExpertSupprt(MSest, cols, rows, exanteT, "Trustlevl") of the positions with a national source and no expert support yet: p_trustNat.

```gams
p_ExpertSupprt(MSest,cols,rows,exanteT,"Trustlevl")
                           $ (  sum((Expert_to_cols(xpCOLS,COLS),Expert_to_rows(xpROWS,ROWS)),
                                                                      p_natExpert(MSest,xpCOLS,xpROWS,exanteT)
                                                                    * p_natExpert(MSest,xpCOLS,xpROWS,"20%BAS%"))
                              $ (NOT(   p_ExpertSupprt(MSest,cols,rows,exanteT,"Absolute")
                                     OR p_ExpertSupprt(MSest,cols,rows,exanteT,"PercentChange"))))
    = p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e10"></a>
## p_ExpertSupprt (l. 216)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Trustlevl_CACT_HERD`: p_ExpertSupprt(MSest, CACT, "HERD", exanteT, "Trustlevl"): removed (crops have no herds).

```gams
p_ExpertSupprt(MSest,CACT,"HERD",exanteT,"Trustlevl") =0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e11"></a>
## p_ExpertSupprt (l. 218-228)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_PercentChange_nat`: p_ExpertSupprt(MSest, cols, rows, exanteT, "PercentChange") with p_trustNat: the national sources' change from their base mean in percent (a tiny growth where unchanged, so the change is not zero).

```gams
  p_ExpertSupprt(MSest,cols,rows,exanteT,"PercentChange")
                             $ (p_ExpertSupprt(MSest,cols,rows,exanteT,"Trustlevl") EQ p_trustNat)
      = sum((Expert_to_cols(xpCOLS,COLS),Expert_to_rows(xpROWS,ROWS))
                 $ ( p_natExpert(MSest,xpCOLS,xpROWS,"20%BAS%") $ p_natExpert(MSest,xpCOLS,xpROWS,exanteT)),
            p_natExpert(MSest,xpCOLS,xpROWS,exanteT)
*            ensure a tiny but nonzero growth if otherwise percentChange would be empty (case of sheep in FI000000)
            +1.e-6 * p_natExpert(MSest,xpCOLS,xpROWS,"20%BAS%")
                   $ (p_natExpert(MSest,xpCOLS,xpROWS,"20%BAS%") eq p_natExpert(MSest,xpCOLS,xpROWS,exanteT)))
      / sum((Expert_to_cols(xpCOLS,COLS),Expert_to_rows(xpROWS,ROWS))
                 $ ( p_natExpert(MSest,xpCOLS,xpROWS,"20%BAS%") $ p_natExpert(MSest,xpCOLS,xpROWS,exanteT)),
            p_natExpert(MSest,xpCOLS,xpROWS,"20%BAS%"))*100.-100.;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e12"></a>
## p_ExpertSupprt (l. 232-235)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Trustlevl_CACT_yield`: p_ExpertSupprt(MS, CACT, rows, exanteT, "Trustlevl") of the yields whose GROF has p_trustNat.

```gams
p_ExpertSupprt(MS,CACT,rows,exanteT,"Trustlevl")
                          $ (  (p_ExpertSupprt(MS,"GROF",rows,exanteT,"Trustlevl") EQ p_trustNat)
                             $ PACT_TO_Y(CACT,rows))
    = 3.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e13"></a>
## p_ExpertSupprt (l. 237-239)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_CACT`: p_ExpertSupprt(MS, CACT, rows, exanteT, "Absolute") of those yields: the support.

```gams
p_ExpertSupprt(MS,CACT,rows,exanteT,"Absolute")
                          $ (p_ExpertSupprt(MS,CACT,rows,exanteT,"Trustlevl") EQ 3.01)
    = P_Result(MS,CACT,rows,ExanteT,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e14"></a>
## p_ExpertSupprt (l. 244-247)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Percentchange_lambs`: p_ExpertSupprt(MS, "GROF", "YLAM" / "ILAM", ExanteT, "Percentchange") where SHGM.LEVL has p_trustNat: its change.

```gams
p_ExpertSupprt(MS,"GROF",rows,ExanteT,"Percentchange")
                           $ (  (p_ExpertSupprt(MS,"SHGM","LEVL",exanteT,"Trustlevl") EQ p_trustNat)
                             $ (SAMEAS(rows,"YLAM") or SAMEAS(rows,"ILAM")))
     = p_ExpertSupprt(MS,"SHGM","LEVL",ExanteT,"Percentchange");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e15"></a>
## p_ExpertSupprt (l. 249-253)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_TRustlevl_nat_less`: p_ExpertSupprt(MS, ., ., ExanteT, "TRustlevl"): p_trustNat - 1 for the young lambs, and for the herds and levels without disaggregate national data.

```gams
p_ExpertSupprt(MS,"GROF",rows,ExanteT,"TRustlevl")
                          $ (   (SAMEAS(rows,"YLAM") or SAMEAS(rows,"ILAM"))
                             $ (p_ExpertSupprt(MS,"SHGM","LEVL",exanteT,"Trustlevl") EQ p_trustNat)
                             $ p_ExpertSupprt(MS,"GROF",rows,ExanteT,"Percentchange")   )
     = p_trustNat-1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e16"></a>
## p_ExpertSupprt (l. 259-264)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_TRustlevl_nat_less`: p_ExpertSupprt(MS, ., ., ExanteT, "TRustlevl"): p_trustNat - 1 for the young lambs, and for the herds and levels without disaggregate national data.

```gams
p_ExpertSupprt(MS,cols,rows,exanteT,"Trustlevl")
                           $  (  p_ExpertSupprt(MS,cols,rows,exanteT,"PercentChange")
                               $ (p_ExpertSupprt(MS,cols,rows,exanteT,"Trustlevl") EQ p_trustNat)
                               $ (not sum(Expert_to_cols(xpDisAgg,COLS),p_NatExpert(MS,xpDisAgg,"LEV1",exanteT)))
                               $ (SAMEAS(rows,"LEVL") or SAMEAS(rows,"HERD"))  )
    = p_trustNat-1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e17"></a>
## p_ExpertSupprt (l. 276-282)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_PercentChange_blend`: p_ExpertSupprt(country, ., ., exante, "PercentChange") after %lst_daitar% of the dairy positions: the year's change weighted a, %lst_daitar%'s weighted b (AT .5/.5; BL400000's herds .8/.8, the rest 1/0; EL .7/.3; UK .8/.2; CY's yields .7/.3; MT .2/.8; SI .6/.4; SK .6/.4, its cows' yields .9/.1; CZ .3/.7).

```gams
p_ExpertSupprt("AT000000",Cols,rows,exanteT,"PercentChange")
                           $ ( p_ExpertSupprt("AT000000",Cols,rows,exanteT,"PercentChange")
                             $ p_ExpertSupprt("AT000000",Cols,rows,"%lst_daitar%","PercentChange")
                             $ (ORDT(ExanteT) GT ORDT("%lst_daitar%"))
                             $ expertdairy_map(cols,rows) )
    =    p_ExpertSupprt("AT000000",Cols,rows,exanteT,"PercentChange") *.5
       + p_ExpertSupprt("AT000000",Cols,rows,"%lst_daitar%","PercentChange") *.5;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e18"></a>
## p_ExpertSupprt (l. 287-290)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_Support`: p_ExpertSupprt(country, ., ., ., "Absolute"): the support (AT's fattening pigs, BL's and CY's pork, EL's sheep milk yield, IT's set-aside, KO's hens, the small ruminants of SI, CZ, NO and TUR, NO's cow yields, TUR's poultry).

```gams
p_ExpertSupprt("AT000000","PIGF",rows,exAnteT,"Absolute")
                           $ ( P_Result("AT000000","PIGF",rows,ExAnteT,"Support") $ (herdLevl(rows) or sameas(rows,"DAYS"))
                             $ (calyea(exanteT) gt calyea("2020")))
    = P_Result("AT000000","PIGF",rows,ExAnteT,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e19"></a>
## p_ExpertSupprt (l. 292-296)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_AT_PIGF_PORK`: p_ExpertSupprt("AT000000", "PIGF", "PORK", exAnteT, "Absolute"): 10% the support, 90% BAST.

```gams
p_ExpertSupprt("AT000000","PIGF",rows,exAnteT,"Absolute")
                           $ ( P_Result("AT000000","PIGF",rows,ExAnteT,"Support") $ (sameas(rows,"PORK"))
                             $ (calyea(exanteT) gt calyea("2020")))
    = .1*P_Result("AT000000","PIGF",rows,ExAnteT,"Support")
    + .9*P_Result("AT000000","PIGF",rows,ExAnteT,"BAST");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e20"></a>
## p_ExpertSupprt (l. 298-301)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("AT000000","PIGF",rows,exAnteT,"trustlevl")
                           $   (   p_ExpertSupprt("AT000000","PIGF",rows,exAnteT,"Absolute") $ herdLevl(rows)
                               $ (not p_ExpertSupprt("AT000000","PIGF",rows,exAnteT,"trustlevl")))
    = 9.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e21"></a>
## p_ExpertSupprt (l. 303-306)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("AT000000","PIGF",rows,exAnteT,"trustlevl")
                           $   (   p_ExpertSupprt("AT000000","PIGF",rows,exAnteT,"Absolute") $  (sameas(rows,"PORK")  or sameas(rows,"DAYS"))
                               $ (not p_ExpertSupprt("AT000000","PIGF",rows,exAnteT,"trustlevl")))
    = 9.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e22"></a>
## p_result (l. 316-318)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01) times the Absolute.

```gams
p_result("BL000000",DCOW,"COMI",exanteT,"expertLo") $ ( p_ExpertSupprt("BL000000",DCOW,"COMI",exanteT,"Absolute")
                                                        $ (ORDT(ExAnteT) eq ORDT("2020")))
   = .99 * p_ExpertSupprt("BL000000",DCOW,"COMI",exanteT,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e23"></a>
## p_result (l. 319-321)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01) times the Absolute.

```gams
p_result("BL000000",DCOW,"COMI",exanteT,"expertUp") $ ( p_ExpertSupprt("BL000000",DCOW,"COMI",exanteT,"Absolute")
                                                        $ (ORDT(ExAnteT) eq ORDT("2020")))
   = 1.01* p_ExpertSupprt("BL000000",DCOW,"COMI",exanteT,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e24"></a>
## p_ExpertSupprt (l. 323-325)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("BL000000",DCOW,"COMI",exanteT,"trustlevl") $ ( p_ExpertSupprt("BL000000",DCOW,"COMI",exanteT,"Absolute")
                                                        $ (ORDT(ExAnteT) eq ORDT("2020")))
   = 10.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e25"></a>
## p_ExpertSupprt (l. 330-333)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_Support`: p_ExpertSupprt(country, ., ., ., "Absolute"): the support (AT's fattening pigs, BL's and CY's pork, EL's sheep milk yield, IT's set-aside, KO's hens, the small ruminants of SI, CZ, NO and TUR, NO's cow yields, TUR's poultry).

```gams
p_ExpertSupprt("BL000000","GROF","PORK",exAnteT,"Absolute")
                           $ ( P_Result("BL000000","GROF","PORK",ExAnteT,"Support")
                             $ (calyea(exanteT) gt calyea("2020")))
    = P_Result("BL000000","GROF","PORK",ExAnteT,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e26"></a>
## p_ExpertSupprt (l. 335-338)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("BL000000","GROF","PORK",exAnteT,"trustlevl")
                           $   (   p_ExpertSupprt("BL000000","GROF","PORK",exAnteT,"Absolute")
                               $ (not p_ExpertSupprt("BL000000","GROF","PORK",exAnteT,"trustlevl")))
    = 8.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e27"></a>
## p_ExpertSupprt (l. 365-371)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_PercentChange_blend`: p_ExpertSupprt(country, ., ., exante, "PercentChange") after %lst_daitar% of the dairy positions: the year's change weighted a, %lst_daitar%'s weighted b (AT .5/.5; BL400000's herds .8/.8, the rest 1/0; EL .7/.3; UK .8/.2; CY's yields .7/.3; MT .2/.8; SI .6/.4; SK .6/.4, its cows' yields .9/.1; CZ .3/.7).

```gams
p_ExpertSupprt("BL400000",Cols,rows,exanteT,"PercentChange")
                           $ ( p_ExpertSupprt("BL400000",Cols,rows,exanteT,"PercentChange")
                             $ p_ExpertSupprt("BL400000",Cols,rows,"%lst_daitar%","PercentChange")
                             $ (ORDT(ExanteT) GT ORDT("%lst_daitar%"))
                             $ expertdairy_map(cols,rows) )
    =    p_ExpertSupprt("BL400000",Cols,rows,exanteT,"PercentChange")         *(1 - .2 $ herdLevl(rows))
       + p_ExpertSupprt("BL400000",Cols,rows,"%lst_daitar%","PercentChange") *(0 + .8 $ herdLevl(rows));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e28"></a>
## p_ExpertSupprt (l. 374-376)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_BL4_herds`: p_ExpertSupprt("BL400000", dcow, herdlevl, exanteT, "PercentChange") after 2020: constant.

```gams
p_ExpertSupprt("BL400000",dcow,herdlevl,exanteT,"PercentChange")
                             $ (ORDT(ExanteT) GT ORDT("2020"))
    =  .01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e29"></a>
## p_ExpertSupprt (l. 379-381)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_BL4_GROF_COMI`: p_ExpertSupprt("BL400000", "GROF", "COMI", EXANTET, "PercentChange") after %lst_daitar%: the cows' yield's and herd's changes added.

```gams
p_ExpertSupprt("BL400000","GROF","COMI",EXANTET,"PercentChange") $ (OrdT(exAnteT) gt OrdT("%lst_daitar%"))
    = p_ExpertSupprt("BL400000","DCOH","COMI",exanteT,"PercentChange")
    + p_ExpertSupprt("BL400000","DCOH","LEVL",exanteT,"PercentChange");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e30"></a>
## p_ExpertSupprt (l. 384-386)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("BL400000",cols,rows,exante,"trustlevl")
                           $   p_ExpertSupprt("BL400000",cols,rows,exante,"PercentChange")
    = 10.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e31"></a>
## p_result (l. 388-393)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound_percent`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01, .95 / 1.05, .9 / 1.1) times the PercentChange's level.

```gams
p_result("BL400000",cols,rows,exanteT,"expertLo") $ (  p_ExpertSupprt("BL400000",cols,rows,exanteT,"PercentChange")
                                                        $ P_Result("BL400000",cols,rows,ExAnteT,"BASM")
                                                        $ (P_T_ActAgg(cols,"DCOW") )
                                                        $ expertdairy_map(Cols,Rows))
   = .99* (1+p_ExpertSupprt("BL400000",cols,rows,exanteT,"PercentChange")/100)
   * P_Result("BL400000",cols,rows,ExAnteT,"BASM");
```

Departures from CAPRI: the port multiplies the factor by (1 + PercentChange / 100) x BASM, CAPRI the factor by (1 + PercentChange / 100) first (the last digit may differ); the domain condition and the loops in the caller (national_supports.supports).

<a id="e32"></a>
## p_result (l. 395-400)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound_percent`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01, .95 / 1.05, .9 / 1.1) times the PercentChange's level.

```gams
p_result("BL400000",cols,rows,exanteT,"expertUp") $ (  p_ExpertSupprt("BL400000",cols,rows,exanteT,"PercentChange")
                                                        $ P_Result("BL400000",cols,rows,ExAnteT,"BASM")
                                                        $ (P_T_ActAgg(cols,"DCOW") )
                                                        $ expertdairy_map(Cols,Rows))
   = 1.01* (1+p_ExpertSupprt("BL400000",cols,rows,exanteT,"PercentChange")/100)
   * P_Result("BL400000",cols,rows,ExAnteT,"BASM");
```

Departures from CAPRI: the port multiplies the factor by (1 + PercentChange / 100) x BASM, CAPRI the factor by (1 + PercentChange / 100) first (the last digit may differ); the domain condition and the loops in the caller (national_supports.supports).

<a id="e33"></a>
## p_result (l. 405-408)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expertLo_BL4`: p_result("BL400000", mAact, "LEVL", exanteT, "expertLo") without one: 95% of the support, at least a tenth of BASM.

```gams
p_result("BL400000",mAact,"LEVL",exanteT,"expertLo") $ (  P_Result("BL400000",mAact,"LEVL",ExAnteT,"Support")
                                                        $ (not p_result("BL400000",mAact,"LEVL",exanteT,"expertLo"))
                                                        $ P_Result("BL400000",mAact,"LEVL",ExAnteT,"BASM"))
   = .95 * max(P_Result("BL400000",mAact,"LEVL",ExAnteT,"Support"),0.1*P_Result("BL400000",mAact,"LEVL",ExAnteT,"BASM"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e34"></a>
## p_result (l. 410-413)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expertUp_BL4`: p_result("BL400000", mAact, "LEVL", exanteT, "expertUp") without one: 105% of the support, at least the lower bound.

```gams
p_result("BL400000",mAact,"LEVL",exanteT,"expertUp") $ (  P_Result("BL400000",mAact,"LEVL",ExAnteT,"Support")
                                                        $ (not p_result("BL400000",mAact,"LEVL",exanteT,"expertUp"))
                                                        $ P_Result("BL400000",mAact,"LEVL",ExAnteT,"BASM"))
   = 1.05 * max(P_Result("BL400000",mAact,"LEVL",ExAnteT,"Support"),p_result("BL400000",mAact,"LEVL",exanteT,"expertLo"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e35"></a>
## p_ExpertSupprt (l. 421-423)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_DE_INDM_MAIF`: p_ExpertSupprt("DE000000", "INDM", "MAIF", exanteT, "Absolute") after the last ex-post year: its p_data.

```gams
p_ExpertSupprt("DE000000","INDM","MAIF",exanteT,"Absolute") $ ( sum(lst_exPostT,P_Result("DE000000","INDM","MAIF",Lst_ExpostT,"p_data"))
                                                             $ (ORDT(ExanteT) GT OrdT("lst_exPostT")))
    = sum(lst_exPostT,P_Result("DE000000","INDM","MAIF",Lst_ExpostT,"p_data"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e36"></a>
## p_ExpertSupprt (l. 425-426)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("DE000000","INDM","MAIF",exanteT,"trustLevl") $ p_ExpertSupprt("DE000000","INDM","MAIF",exanteT,"Absolute")
    = 10.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e37"></a>
## p_ExpertSupprt (l. 431-439)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_NT2_INDM_MAIF`: p_ExpertSupprt(NT2est, "INDM", "MAIF", exanteT, "Absolute") of Germany's NUTS 2 regions: Germany's (p_data, else Absolute) by the regions' shares of the last ex-post year.

```gams
p_ExpertSupprt(NT2est,"INDM","MAIF",exanteT,"Absolute")
          $ ( (ORDT(ExanteT) GT OrdT("Lst_Expost"))
            $ map_rr("DE000000",NT2est)
            $ sum((lst_exPost,NT2) $ map_rr("DE000000",NT2),P_Result(NT2,"INDM","MAIF",Lst_Expost,"p_data")))
    = ( P_Result("DE000000","INDM","MAIF",exanteT,"p_data")
      + p_ExpertSupprt("DE000000","INDM","MAIF",exanteT,"Absolute") $ (NOT P_Result("DE000000","INDM","MAIF",exanteT,"p_data")))
    * sum(lst_exPost,P_Result(NT2est,"INDM","MAIF",Lst_Expost,"p_data"))
    / sum((lst_exPost,NT2) $ map_rr("DE000000",NT2),P_Result(NT2,"INDM","MAIF",Lst_Expost,"p_data"))
    ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e38"></a>
## p_ExpertSupprt (l. 440-441)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt(NT2est,"INDM","MAIF",exanteT,"trustLevl") $ p_ExpertSupprt(NT2est,"INDM","MAIF",exanteT,"Absolute")
    = 5.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e39"></a>
## p_ExpertSupprt (l. 445-448)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natDCOW`: p_ExpertSupprt(country, DCOW, herdLevl, exante, "PercentChange") after 2020: the national source's dairy cows (RO: all cattle) from its base mean.

```gams
p_ExpertSupprt("DE000000",DCOW,herdLevl,exanteT,"PercentChange")
                           $ ( p_natExpert("DE000000","DCOW","LEV1","20%BAS%")
                             $ (ORDT(ExanteT) GT ORDT("2020")))
    =  p_natExpert("DE000000","DCOW","LEV1",exanteT) / p_natExpert("DE000000","DCOW","LEV1","20%BAS%")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e40"></a>
## p_ExpertSupprt (l. 450-453)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("DE000000",DCOW,herdLevl,exanteT,"trustlevl")
                           $ ( p_ExpertSupprt("DE000000",DCOW,herdLevl,exanteT,"PercentChange")
                             $ (ORDT(ExanteT) GT ORDT("2020")))
    =    p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e41"></a>
## p_ExpertSupprt (l. 455-459)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natCOMI`: p_ExpertSupprt(country, cols, "COMI", exante, "PercentChange") of the milk positions but the cows' after 2020: the new herd times the absolute dairy yield, from BASM.

```gams
p_ExpertSupprt("DE000000",cols,"COMI",exanteT,"PercentChange")
                             $ ( (ORDT(ExanteT) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
    = (100+p_ExpertSupprt("DE000000","DCOH","LEVL",exanteT,"PercentChange"))/100
    * p_ExpertSupprt("DE000000","DCOH","COMI",exanteT,"Absolute")/P_Result("DE000000","DCOH","COMI",ExanteT,"BASM")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e42"></a>
## p_ExpertSupprt (l. 461-464)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("DE000000",cols,"COMI",exanteT,"trustlevl")
                             $ ((ORDT(ExanteT) GT ORDT("2020"))
                             $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
     = p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e43"></a>
## p_ExpertSupprt (l. 467-468)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("DE000000","SHGM",herdLevl,exanteT,"Trustlevl") $  p_ExpertSupprt("DE000000","SHGM",herdLevl,exanteT,"Percentchange")
  = p_trustNat +2;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e44"></a>
## p_ExpertSupprt (l. 506-509)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natDCOW`: p_ExpertSupprt(country, DCOW, herdLevl, exante, "PercentChange") after 2020: the national source's dairy cows (RO: all cattle) from its base mean.

```gams
p_ExpertSupprt("DK000000",DCOW,herdLevl,exante,"PercentChange")
                           $ ( p_natExpert("DK000000","DCOW","LEV1","20%BAS%")
                             $ (ORDT(ExAnte) GT ORDT("2020")))
    =  p_natExpert("DK000000","DCOW","LEV1",exante) / p_natExpert("DK000000","DCOW","LEV1","20%BAS%")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e45"></a>
## p_ExpertSupprt (l. 511-514)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("DK000000",DCOW,herdLevl,exante,"trustlevl")
                           $ ( p_ExpertSupprt("DK000000",DCOW,herdLevl,exante,"PercentChange")
                             $ (ORDT(ExAnte) GT ORDT("2020")))
    =    p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e46"></a>
## p_ExpertSupprt (l. 516-520)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natCOMI`: p_ExpertSupprt(country, cols, "COMI", exante, "PercentChange") of the milk positions but the cows' after 2020: the new herd times the absolute dairy yield, from BASM.

```gams
p_ExpertSupprt("DK000000",cols,"COMI",exante,"PercentChange")
                             $ ((ORDT(ExAnte) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
    = (100+p_ExpertSupprt("DK000000","DCOH","LEVL",exante,"PercentChange"))/100
    * p_ExpertSupprt("DK000000","DCOH","COMI",exante,"Absolute")/P_Result("DK000000","DCOH","COMI",Exante,"BASM")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e47"></a>
## p_ExpertSupprt (l. 522-525)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("DK000000",cols,"COMI",exante,"trustlevl")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
     = p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e48"></a>
## p_ExpertSupprt (l. 531-534)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_EL_COMI`: p_ExpertSupprt("EL000000", DCOW, "COMI", 2020, "Absolute"): 10% lower.

```gams
p_ExpertSupprt("EL000000",DCOW,"COMI",exante,"Absolute")
                           $ ( p_ExpertSupprt("EL000000",DCOW,"COMI",exante,"Absolute")
                             $ (ORDT(ExAnte) EQ ORDT("2020")))
    =    p_ExpertSupprt("EL000000",DCOW,"COMI",exante,"Absolute") *.9;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e49"></a>
## p_ExpertSupprt (l. 539-545)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_PercentChange_blend`: p_ExpertSupprt(country, ., ., exante, "PercentChange") after %lst_daitar% of the dairy positions: the year's change weighted a, %lst_daitar%'s weighted b (AT .5/.5; BL400000's herds .8/.8, the rest 1/0; EL .7/.3; UK .8/.2; CY's yields .7/.3; MT .2/.8; SI .6/.4; SK .6/.4, its cows' yields .9/.1; CZ .3/.7).

```gams
p_ExpertSupprt("EL000000",Cols,rows,exante,"PercentChange")
                           $ ( p_ExpertSupprt("EL000000",Cols,rows,exante,"PercentChange")
                             $ p_ExpertSupprt("EL000000",Cols,rows,"%lst_daitar%","PercentChange")
                             $ (ORDT(ExAnte) GT ORDT("%lst_daitar%"))
                             $ expertdairy_map(cols,rows) )
    =    p_ExpertSupprt("EL000000",Cols,rows,exante,"PercentChange") *.7
       + p_ExpertSupprt("EL000000",Cols,rows,"%lst_daitar%","PercentChange") *.3;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e50"></a>
## p_ExpertSupprt (l. 549-552)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_EL_floor`: p_ExpertSupprt("EL000000", "PIGF" .LEVL / "GROF" .YPIG .IPIG, ExAnte, "Absolute"): the support, at least 20% of BAST.

```gams
p_ExpertSupprt("EL000000","PIGF","LEVL",ExAnte,"Absolute")
                           $ (   (ORDT(ExAnte) GT OrdT("2030")))
    =  max(P_Result("EL000000","PIGF","LEVL",ExAnte,"Support"),
           0.2*P_Result("EL000000","PIGF","LEVL",ExAnte,"BAST"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e51"></a>
## p_ExpertSupprt (l. 556-560)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_EL_PIGF_HERD`: p_ExpertSupprt("EL000000", "PIGF", "HERD", ExAnte, "Absolute"): the level times the days over 365.

```gams
p_ExpertSupprt("EL000000","PIGF","HERD",ExAnte,"Absolute")
                           $ ( p_ExpertSupprt("EL000000","PIGF","LEVL",ExAnte,"Absolute")
                             $ P_Result("EL000000","PIGF","DAYS",ExAnte,"Support") )
    =  p_ExpertSupprt("EL000000","PIGF","LEVL",ExAnte,"Absolute")
    *  P_Result("EL000000","PIGF","DAYS",ExAnte,"Support")/365;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e52"></a>
## p_ExpertSupprt (l. 563-566)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_EL_TRustlevl`: p_ExpertSupprt("EL000000", "PIGF" / "GROF", ., ExAnte, "TRustlevl") after 2030: from 1 down to .1 by the last ex-ante year.

```gams
p_ExpertSupprt("EL000000","PIGF",herdLevl,ExAnte,"TRustlevl")
                           $  (    p_ExpertSupprt("EL000000","PIGF",herdLevl,ExAnte,"Absolute")
                           $    (ORDT(ExAnte) GT OrdT("2030")))
    = 1. + (ORDT(ExAnte) - ORDT("2030"))* (.1-1)/(OrdT('lst_exAnte')- ORDT("2030")) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e53"></a>
## p_ExpertSupprt (l. 569-573)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_EL_floor`: p_ExpertSupprt("EL000000", "PIGF" .LEVL / "GROF" .YPIG .IPIG, ExAnte, "Absolute"): the support, at least 20% of BAST.

```gams
p_ExpertSupprt("EL000000","GROF",rows,ExAnte,"Absolute")
                           $ ( p_ExpertSupprt("EL000000","PIGF","LEVL",ExAnte,"Absolute")
                           $ (SAMEAS(rows,"YPIG") or SAMEAS(rows,"IPIG")))
     = max(P_Result("EL000000","GROF",rows,ExAnte,"Support") ,
           .2*P_Result("EL000000","GROF",rows,ExAnte,"BAST") );
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e54"></a>
## p_ExpertSupprt (l. 575-579)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_EL_TRustlevl`: p_ExpertSupprt("EL000000", "PIGF" / "GROF", ., ExAnte, "TRustlevl") after 2030: from 1 down to .1 by the last ex-ante year.

```gams
p_ExpertSupprt("EL000000","GROF",rows,ExAnte,"TRustlevl")
                           $ (  (SAMEAS(rows,"YPIG") or SAMEAS(rows,"IPIG"))
                           $   p_ExpertSupprt("EL000000","GROF",rows,ExAnte,"Absolute")
                           $    (ORDT(ExAnte) GT OrdT("2030")))
     = 1 + (ORDT(ExAnte) - ORDT("2030"))* (.1-1)/(OrdT('lst_exAnte')- ORDT("2030"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e55"></a>
## p_ExpertSupprt (l. 584-587)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_Support`: p_ExpertSupprt(country, ., ., ., "Absolute"): the support (AT's fattening pigs, BL's and CY's pork, EL's sheep milk yield, IT's set-aside, KO's hens, the small ruminants of SI, CZ, NO and TUR, NO's cow yields, TUR's poultry).

```gams
p_ExpertSupprt("EL000000","SHGM","SGMI",exanteT,"Absolute")
                           $ ( P_Result("EL000000","SHGM","SGMI",ExanteT,"Support")
                             $ (ORDT(ExAnteT) GT OrdT("2020")))
    = P_Result("EL000000","SHGM","SGMI",ExanteT,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e56"></a>
## p_ExpertSupprt (l. 589-591)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("EL000000","SHGM","SGMI",exanteT,"trustlevl")
                           $   p_ExpertSupprt("EL000000","SHGM","SGMI",exanteT,"Absolute")
    = 9.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e57"></a>
## p_ExpertSupprt (l. 598-601)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natDCOW`: p_ExpertSupprt(country, DCOW, herdLevl, exante, "PercentChange") after 2020: the national source's dairy cows (RO: all cattle) from its base mean.

```gams
p_ExpertSupprt("ES000000",DCOW,herdLevl,exante,"PercentChange")
                           $ ( p_natExpert("ES000000","DCOW","LEV1","20%BAS%")
                             $ (ORDT(ExAnte) GT ORDT("2020")))
    =  p_natExpert("ES000000","DCOW","LEV1",exante) / p_natExpert("ES000000","DCOW","LEV1","20%BAS%")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e58"></a>
## p_ExpertSupprt (l. 603-606)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("ES000000",DCOW,herdLevl,exante,"trustlevl")
                           $ ( p_ExpertSupprt("ES000000",DCOW,herdLevl,exante,"PercentChange")
                             $ (ORDT(ExAnte) GT ORDT("2020")))
    =    p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e59"></a>
## p_ExpertSupprt (l. 608-612)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natCOMI`: p_ExpertSupprt(country, cols, "COMI", exante, "PercentChange") of the milk positions but the cows' after 2020: the new herd times the absolute dairy yield, from BASM.

```gams
p_ExpertSupprt("ES000000",cols,"COMI",exante,"PercentChange")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
    = (100+p_ExpertSupprt("ES000000","DCOH","LEVL",exante,"PercentChange"))/100
    * p_ExpertSupprt("ES000000","DCOH","COMI",exante,"Absolute")/P_Result("ES000000","DCOH","COMI",Exante,"BASM")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e60"></a>
## p_ExpertSupprt (l. 614-617)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("ES000000",cols,"COMI",exante,"trustlevl")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
     = p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e61"></a>
## p_ExpertSupprt (l. 625-626)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("FI000000","PIGF",herdLevl,exanteT,"Trustlevl") $  p_ExpertSupprt("FI000000","PIGF",herdLevl,exanteT,"Percentchange")
  = p_trustNat +2;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e62"></a>
## p_ExpertSupprt (l. 633-635)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_base`: p_ExpertSupprt(country, ., ., exanteT, "Absolute"): BAST (IR's pork, IT's pork balance, SI's suckler cows) or BASM (SE's and SI's pork production).

```gams
p_ExpertSupprt("IR000000","GROF","PORK",EXANTET,"absolute") $ ( P_DATA("IR000000","GROF","PORK","BAST")
                                                                $ (Ordt(ExAnteT) gt Ordt("2020")))
    = P_DATA("IR000000","GROF","PORK","BAST");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e63"></a>
## p_ExpertSupprt (l. 637)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("IR000000","GROF","PORK",exanteT,"Trustlevl") $  p_ExpertSupprt("IR000000","GROF","PORK",exanteT,"absolute") = 3.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e64"></a>
## p_ExpertSupprt (l. 640-642)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("IR000000",cols,herdLevl,exanteT,"Trustlevl")
  $  (p_ExpertSupprt("IR000000",cols,herdLevl,exanteT,"Percentchange") $ P_T_ActAgg(COLS,"POUL"))
  = p_trustNat +2;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e65"></a>
## p_ExpertSupprt (l. 651-653)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_copy`: p_ExpertSupprt(country, ., ., ., "PercentChange") taken over: IT's pork from the fattening pigs, PT's young pigs and young cattle from the sows and the growing cattle, SK's sheep and goat milk from SHGM.

```gams
p_ExpertSupprt("IT000000","GROF",rows,ExAnte,"Percentchange")
                           $ (SAMEAS(rows,"PORK") or SAMEAS(rows,"YPIG") or SAMEAS(rows,"IPIG"))
    = p_ExpertSupprt("IT000000","PIGF","LEVL",ExAnte,"Percentchange");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e66"></a>
## p_ExpertSupprt (l. 654-657)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("IT000000","GROF",rows,ExAnte,"TRustlevl")
                           $ (  (SAMEAS(rows,"PORK") or SAMEAS(rows,"YPIG") or SAMEAS(rows,"IPIG"))
                              $ p_ExpertSupprt("IT000000","GROF","PORK",ExAnte,"Percentchange")   )
    = 2;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e67"></a>
## p_ExpertSupprt (l. 663-664)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_IT_PIGF`: p_ExpertSupprt("IT000000", "PIGF", herdLevl, EXANTET, "Absolute") after 2020: BAST growing 0.25% a year over n = ORDT(exanteT) - ORDT("BAST").

```gams
p_ExpertSupprt("IT000000","PIGF",herdLevl,EXANTET,"absolute") $ (P_DATA("IT000000","PIGF",herdLevl,"BAST") $ (Ordt(ExAnteT) gt Ordt("2020")))
    = P_DATA("IT000000","PIGF",herdLevl,"BAST")*1.0025**(ORDT(exanteT)-ORDT("BAST"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e68"></a>
## p_ExpertSupprt (l. 666)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("IT000000","PIGF",herdLevl,exanteT,"Trustlevl") $  p_ExpertSupprt("IT000000","PIGF",herdLevl,exanteT,"absolute") = 9.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e69"></a>
## p_ExpertSupprt (l. 668-671)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_base`: p_ExpertSupprt(country, ., ., exanteT, "Absolute"): BAST (IR's pork, IT's pork balance, SI's suckler cows) or BASM (SE's and SI's pork production).

```gams
  p_ExpertSupprt("IT000000",mrkKeyPos,"PORK",EXANTET,"absolute") $ ( P_DATA("IT000000",mrkKeyPos,"PORK","BAST")
                                                                   $ (Ordt(ExAnteT) gt Ordt("2020")))
*        No increase to limit growth of slaughter weights
       = P_DATA("IT000000",mrkKeyPos,"PORK","BAST");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e70"></a>
## p_ExpertSupprt (l. 673)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("IT000000",mrkKeyPos,"PORK",exanteT,"Trustlevl") $  p_ExpertSupprt("IT000000",mrkKeyPos,"PORK",exanteT,"absolute") = 9.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e71"></a>
## p_ExpertSupprt (l. 677-679)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_IT_SCOW`: p_ExpertSupprt("IT000000", "SCOW", herdLevl, EXANTET, "Absolute") after 2020: BASM falling 1.5% a year over n = ORDT(exanteT) - ORDT("BAS").

```gams
p_ExpertSupprt("IT000000","SCOW",herdLevl,EXANTET,"absolute")
    $ (P_DATA("IT000000","SCOW",herdLevl,"BASM") $ (Ordt(ExAnteT) gt Ordt("2020")))
    = P_DATA("IT000000","SCOW",herdLevl,"BASM")*(1-.015)**(ORDT(exanteT)-ORDT("BAS"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e72"></a>
## p_ExpertSupprt (l. 681)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("IT000000","SCOW",herdLevl,exanteT,"Trustlevl") $  p_ExpertSupprt("IT000000","SCOW",herdLevl,exanteT,"absolute") = 9.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e73"></a>
## p_result (l. 685-687)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound_percent`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01, .95 / 1.05, .9 / 1.1) times the PercentChange's level.

```gams
p_result("IT000000",DCOW,herdLEVL,exanteT,"expertLo") $ p_ExpertSupprt("IT000000",DCOW,herdLEVL,exanteT,"PercentChange")
   = .95 * (1+p_ExpertSupprt("IT000000",DCOW,herdLEVL,exanteT,"PercentChange")/100)
   * P_Result("IT000000",DCOW,herdLEVL,ExAnteT,"BASM");
```

Departures from CAPRI: the port multiplies the factor by (1 + PercentChange / 100) x BASM, CAPRI the factor by (1 + PercentChange / 100) first (the last digit may differ); the domain condition and the loops in the caller (national_supports.supports).

<a id="e74"></a>
## p_result (l. 688-690)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound_percent`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01, .95 / 1.05, .9 / 1.1) times the PercentChange's level.

```gams
p_result("IT000000",DCOW,herdLEVL,exanteT,"expertUp") $ p_ExpertSupprt("IT000000",DCOW,herdLEVL,exanteT,"PercentChange")
   = 1.05 * (1+p_ExpertSupprt("IT000000",DCOW,herdLEVL,exanteT,"PercentChange")/100)
   * P_Result("IT000000",DCOW,herdLEVL,ExAnteT,"BASM");
```

Departures from CAPRI: the port multiplies the factor by (1 + PercentChange / 100) x BASM, CAPRI the factor by (1 + PercentChange / 100) first (the last digit may differ); the domain condition and the loops in the caller (national_supports.supports).

<a id="e75"></a>
## p_result (l. 693-697)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound_percent`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01, .95 / 1.05, .9 / 1.1) times the PercentChange's level.

```gams
p_result("IT000000",mrkKeyPos,"COMI",exanteT,"expertLo") $ (  p_ExpertSupprt("IT000000",mrkKeyPos,"COMI",exanteT,"PercentChange")
                                                        $ P_Result("IT000000",mrkKeyPos,"COMI",ExAnteT,"BASM")
                                                        $ expertdairy_map(MrkKeyPos,"COMI"))
   = .9* (1+p_ExpertSupprt("IT000000",mrkKeyPos,"COMI",exanteT,"PercentChange")/100)
   * P_Result("IT000000",mrkKeyPos,"COMI",ExAnteT,"BASM");
```

Departures from CAPRI: the port multiplies the factor by (1 + PercentChange / 100) x BASM, CAPRI the factor by (1 + PercentChange / 100) first (the last digit may differ); the domain condition and the loops in the caller (national_supports.supports).

<a id="e76"></a>
## p_result (l. 699-703)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound_percent`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01, .95 / 1.05, .9 / 1.1) times the PercentChange's level.

```gams
p_result("IT000000",mrkKeyPos,"COMI",exanteT,"expertUp") $ (  p_ExpertSupprt("IT000000",mrkKeyPos,"COMI",exanteT,"PercentChange")
                                                        $ P_Result("IT000000",mrkKeyPos,"COMI",ExAnteT,"BASM")
                                                        $ expertdairy_map(MrkKeyPos,"COMI"))
   = 1.1* (1+p_ExpertSupprt("IT000000",mrkKeyPos,"COMI",exanteT,"PercentChange")/100)
   * P_Result("IT000000",mrkKeyPos,"COMI",ExAnteT,"BASM");
```

Departures from CAPRI: the port multiplies the factor by (1 + PercentChange / 100) x BASM, CAPRI the factor by (1 + PercentChange / 100) first (the last digit may differ); the domain condition and the loops in the caller (national_supports.supports).

<a id="e77"></a>
## p_ExpertSupprt (l. 707-710)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_IT_2025`: p_ExpertSupprt("IT000000", DCOW, rows, 2025, "percentChange"): the mean of 2020's and 2030's, 1% lower.

```gams
p_ExpertSupprt("IT000000",DCOW,rows,exanteT,"percentChange")
   $ (   p_ExpertSupprt("IT000000",DCOW,rows,"2020","percentChange") $ p_ExpertSupprt("IT000000",DCOW,rows,"2030","percentChange")
     $   (Ordt(ExAnteT) eq Ordt("2025")) $ (herdLevl(rows) or sameas(rows,"comi")))
   =  (p_ExpertSupprt("IT000000",DCOW,rows,"2020","percentChange")+p_ExpertSupprt("IT000000",DCOW,rows,"2030","percentChange"))/2*.99;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e78"></a>
## p_result (l. 712-715)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound_percent`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01, .95 / 1.05, .9 / 1.1) times the PercentChange's level.

```gams
p_result("IT000000",DCOW,rows,exanteT,"expertLo") $ ( p_ExpertSupprt("IT000000",DCOW,rows,exanteT,"PercentChange")
                                                        $ (ORDT(ExAnteT) eq ORDT("2025")) $ (herdLevl(rows) or sameas(rows,"comi")))
   = .99 * (1+p_ExpertSupprt("IT000000",DCOW,rows,exanteT,"PercentChange")/100)
   * P_Result("IT000000",DCOW,rows,ExAnteT,"BASM");
```

Departures from CAPRI: the port multiplies the factor by (1 + PercentChange / 100) x BASM, CAPRI the factor by (1 + PercentChange / 100) first (the last digit may differ); the domain condition and the loops in the caller (national_supports.supports).

<a id="e79"></a>
## p_result (l. 716-719)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound_percent`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01, .95 / 1.05, .9 / 1.1) times the PercentChange's level.

```gams
p_result("IT000000",DCOW,rows,exanteT,"expertUp") $ ( p_ExpertSupprt("IT000000",DCOW,rows,exanteT,"PercentChange")
                                                        $ (ORDT(ExAnteT) eq ORDT("2025")) $ (herdLevl(rows) or sameas(rows,"comi")))
   = 1.01 * (1+p_ExpertSupprt("IT000000",DCOW,rows,exanteT,"PercentChange")/100)
   * P_Result("IT000000",DCOW,rows,ExAnteT,"BASM");
```

Departures from CAPRI: the port multiplies the factor by (1 + PercentChange / 100) x BASM, CAPRI the factor by (1 + PercentChange / 100) first (the last digit may differ); the domain condition and the loops in the caller (national_supports.supports).

<a id="e80"></a>
## p_ExpertSupprt (l. 721-723)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("IT000000",DCOW,rows,exanteT,"trustlevl") $ ( p_ExpertSupprt("IT000000",DCOW,rows,exanteT,"Absolute")
                                                        $ (ORDT(ExAnteT) eq ORDT("2025")) $ (herdLevl(rows) or sameas(rows,"comi")))
   = 10.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e81"></a>
## p_ExpertSupprt (l. 730-732)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_Support`: p_ExpertSupprt(country, ., ., ., "Absolute"): the support (AT's fattening pigs, BL's and CY's pork, EL's sheep milk yield, IT's set-aside, KO's hens, the small ruminants of SI, CZ, NO and TUR, NO's cow yields, TUR's poultry).

```gams
p_ExpertSupprt("IT000000","VSET","LEVL",ExAnte,"Absolute")
                           $ (   (ORDT(ExAnte) GT OrdT("2010")))
    =  P_Result("IT000000","VSET","LEVL",ExAnte,"Support")  ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e82"></a>
## p_ExpertSupprt (l. 733-735)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("IT000000","VSET","LEVL",ExAnte,"TRustlevl")
                           $  (    p_ExpertSupprt("IT000000","VSET","LEVL",ExAnte,"Absolute"))
    = 2.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e83"></a>
## p_ExpertSupprt (l. 743-746)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natDCOW`: p_ExpertSupprt(country, DCOW, herdLevl, exante, "PercentChange") after 2020: the national source's dairy cows (RO: all cattle) from its base mean.

```gams
p_ExpertSupprt("NL000000",DCOW,herdLevl,exante,"PercentChange")
                           $ ( p_natExpert("NL000000","DCOW","LEV1","20%BAS%")
                             $ (ORDT(ExAnte) GT ORDT("2020")))
    =  p_natExpert("NL000000","DCOW","LEV1",exante) / p_natExpert("NL000000","DCOW","LEV1","20%BAS%")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e84"></a>
## p_ExpertSupprt (l. 748-751)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("NL000000",DCOW,herdLevl,exante,"trustlevl")
                           $ ( p_ExpertSupprt("NL000000",DCOW,herdLevl,exante,"PercentChange")
                             $ (ORDT(ExAnte) GT ORDT("2020")))
    =    p_trustNat+2;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e85"></a>
## p_ExpertSupprt (l. 753-757)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natCOMI`: p_ExpertSupprt(country, cols, "COMI", exante, "PercentChange") of the milk positions but the cows' after 2020: the new herd times the absolute dairy yield, from BASM.

```gams
p_ExpertSupprt("NL000000",cols,"COMI",exante,"PercentChange")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
    = (100+p_ExpertSupprt("NL000000","DCOH","LEVL",exante,"PercentChange"))/100
    * p_ExpertSupprt("NL000000","DCOH","COMI",exante,"Absolute")/P_Result("NL000000","DCOH","COMI",Exante,"BASM")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e86"></a>
## p_ExpertSupprt (l. 759-762)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("NL000000",cols,"COMI",exante,"trustlevl")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
     = p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e87"></a>
## p_ExpertSupprt (l. 767-771)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_PercentChange_support`: p_ExpertSupprt(country, ., ., ., "PercentChange"): the support's change from BASM (NL's fattening days, MT's sheep and goat meat).

```gams
p_ExpertSupprt("NL000000","PIGF","DAYS",exante,"PercentChange")
                           $ ( P_Result("NL000000","PIGF","DAYS",ExAnte,"Support")
                             $ P_Result("NL000000","PIGF","DAYS",ExAnte,"BASM")
                             $ (ORDT(ExAnte) GT ORDT("2010")))
    = P_Result("NL000000","PIGF","DAYS",ExAnte,"Support")/P_Result("NL000000","PIGF","DAYS",ExAnte,"BASM")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e88"></a>
## p_ExpertSupprt (l. 773-775)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("NL000000","PIGF","DAYS",exante,"trustlevl")
                           $   p_ExpertSupprt("NL000000","PIGF","DAYS",exante,"PercentChange")
    = 8.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e89"></a>
## p_result (l. 779-781)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01) times the Absolute.

```gams
p_result("NL000000",DCOW,herdLEVL,exanteT,"expertLo") $ ( p_ExpertSupprt("NL000000",DCOW,herdLEVL,exanteT,"Absolute")
                                                        $ (ORDT(ExAnteT) eq ORDT("2020")))
   = .99 * p_ExpertSupprt("NL000000",DCOW,herdLEVL,exanteT,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e90"></a>
## p_result (l. 782-784)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01) times the Absolute.

```gams
p_result("NL000000",DCOW,herdLEVL,exanteT,"expertUp") $ ( p_ExpertSupprt("NL000000",DCOW,herdLEVL,exanteT,"Absolute")
                                                        $ (ORDT(ExAnteT) eq ORDT("2020")))
   = 1.01* p_ExpertSupprt("NL000000",DCOW,herdLEVL,exanteT,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e91"></a>
## p_ExpertSupprt (l. 794-796)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("PT000000",CowsAct,"LEVL",exante,"Trustlevl")
                           $      p_ExpertSupprt("PT000000",CowsAct,"LEVL",exante,"PercentChange")
    = 6;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e92"></a>
## p_ExpertSupprt (l. 800-801)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_PT_PIGF_PORK`: p_ExpertSupprt("PT000000", "PIGF", "PORK", ExAnte, "Percentchange"): falling 0.2% a year over n = Ordt(ExAnte) - Ordt("BAS").

```gams
p_ExpertSupprt("PT000000","PIGF","PORK",ExAnte,"Percentchange")
     = ((1.- 0.002)**(Ordt(ExAnte)-Ordt("BAS")))*100.-100.  ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e93"></a>
## p_ExpertSupprt (l. 802-803)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("PT000000","PIGF","PORK",ExAnte,"Trustlevl")
     = 10;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e94"></a>
## p_ExpertSupprt (l. 808-811)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_PT_SOWS_YPIG`: p_ExpertSupprt("PT000000", "SOWS", "YPIG", ExAnte, "Percentchange"): the support's change, at most 20% by the last ex-ante year.

```gams
p_ExpertSupprt("PT000000","SOWS","YPIG",ExAnte,"Percentchange")
     = MIN(P_Result("PT000000","SOWS","YPIG",exante,"Support")/P_Result("PT000000","SOWS","YPIG",exante,"BASM"),
           1.+0.2*(MAX(OrdT("BAS")+1,OrdT(ExAnte))-OrdT("BAS"))/(OrdT("lst_exAnte")-OrdT("BAS")))
     * 100.-100.  ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e95"></a>
## p_ExpertSupprt (l. 813-814)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("PT000000","SOWS","YPIG",ExAnte,"Trustlevl")
     = 2;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e96"></a>
## p_ExpertSupprt (l. 816-817)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_copy`: p_ExpertSupprt(country, ., ., ., "PercentChange") taken over: IT's pork from the fattening pigs, PT's young pigs and young cattle from the sows and the growing cattle, SK's sheep and goat milk from SHGM.

```gams
p_ExpertSupprt("PT000000","GROF","YPIG",ExAnte,"Percentchange")
     = p_ExpertSupprt("PT000000","SOWS","YPIG",ExAnte,"Percentchange");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e97"></a>
## p_ExpertSupprt (l. 818-819)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_copy`: p_ExpertSupprt(country, ., ., ., "PercentChange") taken over: IT's pork from the fattening pigs, PT's young pigs and young cattle from the sows and the growing cattle, SK's sheep and goat milk from SHGM.

```gams
p_ExpertSupprt("PT000000","GROF","IPIG",ExAnte,"Percentchange")
     = p_ExpertSupprt("PT000000","SOWS","YPIG",ExAnte,"Percentchange");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e98"></a>
## p_ExpertSupprt (l. 823-832)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_PT_GROF_cows`: p_ExpertSupprt("PT000000", "GROF", ICOW / YCAM / YCAF, exante, "PercentChange"): the cows' level changes weighted by their BASM levels.

```gams
p_ExpertSupprt("PT000000","GROF",rows,exante,"PercentChange")
                          $ (   (   SAMEAS(ROWS,"ICOW")
                                 or SAMEAS(ROWS,"YCAM")
                                 or SAMEAS(ROWS,"YCAF"))
                              $ SUM(CowsAct, P_Result("PT000000",CowsAct,"LEVL",exante,"BASM")
                                             *P_Result("PT000000",CowsAct,ROWS,exante,"BASM"))  )

    = SUM(CowsAct, p_ExpertSupprt("PT000000",CowsAct,"LEVL",exante,"PercentChange")
               *   P_Result("PT000000",CowsAct,"LEVL",exante,"BASM"))
    / SUM(CowsAct, P_Result("PT000000",CowsAct,"LEVL",exante,"BASM"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e99"></a>
## p_ExpertSupprt (l. 834-835)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_copy`: p_ExpertSupprt(country, ., ., ., "PercentChange") taken over: IT's pork from the fattening pigs, PT's young pigs and young cattle from the sows and the growing cattle, SK's sheep and goat milk from SHGM.

```gams
p_ExpertSupprt("PT000000","GROF","YCOW",exante,"PercentChange")
    = p_ExpertSupprt("PT000000","GROF","ICOW",exante,"PercentChange");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e100"></a>
## p_ExpertSupprt (l. 836-837)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_copy`: p_ExpertSupprt(country, ., ., ., "PercentChange") taken over: IT's pork from the fattening pigs, PT's young pigs and young cattle from the sows and the growing cattle, SK's sheep and goat milk from SHGM.

```gams
p_ExpertSupprt("PT000000","GROF","ICAM",exante,"PercentChange")
    = p_ExpertSupprt("PT000000","GROF","YCAM",exante,"PercentChange");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e101"></a>
## p_ExpertSupprt (l. 838-839)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_copy`: p_ExpertSupprt(country, ., ., ., "PercentChange") taken over: IT's pork from the fattening pigs, PT's young pigs and young cattle from the sows and the growing cattle, SK's sheep and goat milk from SHGM.

```gams
p_ExpertSupprt("PT000000","GROF","ICAF",exante,"PercentChange")
    = p_ExpertSupprt("PT000000","GROF","YCAF",exante,"PercentChange");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e102"></a>
## p_ExpertSupprt (l. 842-844)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("PT000000","GROF",OIYANI,ExAnte,"TRustlevl")
                           $ p_ExpertSupprt("PT000000","GROF",OIYANI,ExAnte,"Percentchange")
    = 3;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e103"></a>
## p_ExpertSupprt (l. 854-858)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_base`: p_ExpertSupprt(country, ., ., exanteT, "Absolute"): BAST (IR's pork, IT's pork balance, SI's suckler cows) or BASM (SE's and SI's pork production).

```gams
p_ExpertSupprt("SE000000","GROF","PORK",exanteT,"Absolute")
                           $ ( P_Result("SE000000","GROF","PORK",ExanteT,"BASM")
                             $ (ORDT(ExAnteT) GT ORDT("2020"))
                             $ (not p_ExpertSupprt("SE000000","GROF","PORK",ExanteT,"absolute")))
    = P_Result("SE000000","GROF","PORK",ExanteT,"BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e104"></a>
## p_ExpertSupprt (l. 860-862)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("SE000000","GROF","PORK",exanteT,"trustlevl")
                           $   (  p_ExpertSupprt("SE000000","GROF","PORK",exanteT,"Absolute"))
    = 8.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e105"></a>
## p_ExpertSupprt (l. 870-876)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_PercentChange_blend`: p_ExpertSupprt(country, ., ., exante, "PercentChange") after %lst_daitar% of the dairy positions: the year's change weighted a, %lst_daitar%'s weighted b (AT .5/.5; BL400000's herds .8/.8, the rest 1/0; EL .7/.3; UK .8/.2; CY's yields .7/.3; MT .2/.8; SI .6/.4; SK .6/.4, its cows' yields .9/.1; CZ .3/.7).

```gams
p_ExpertSupprt("UK000000",Cols,rows,exante,"PercentChange")
                           $ ( p_ExpertSupprt("UK000000",Cols,rows,exante,"PercentChange")
                             $ p_ExpertSupprt("UK000000",Cols,rows,"%lst_daitar%","PercentChange")
                             $ (ORDT(ExAnte) GT ORDT("%lst_daitar%"))
                             $ expertdairy_map(cols,rows) )
    =    p_ExpertSupprt("UK000000",Cols,rows,exante,"PercentChange") *.8
       + p_ExpertSupprt("UK000000",Cols,rows,"%lst_daitar%","PercentChange") *.2;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e106"></a>
## p_ExpertSupprt (l. 883-884)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("BG000000","PIGF",herdLevl,exanteT,"Trustlevl") $  p_ExpertSupprt("BG000000","PIGF",herdLevl,exanteT,"Percentchange")
  = p_trustNat +1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e107"></a>
## p_ExpertSupprt (l. 892-900)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_CY_PercentChange`: p_ExpertSupprt("CY000000", dcow, herdLevl, exAnteT, "PercentChange") after 2020: the absolute's change plus 90% of 2020's.

```gams
  p_ExpertSupprt("CY000000",dcow,herdLevl,exAnteT,"PercentChange")
                             $ ( P_Result("CY000000",dcow,herdLevl,ExAnteT,"Support")
                               $ P_Result("CY000000",dcow,herdLevl,ExAnteT,"BASM")
                               $ (ORDT(exanteT) gt ORDT("2020")))
*       Absolute supports derived from dairy targets and neglecting recent surge, are converted into percent format:
      = p_ExpertSupprt("CY000000",dcow,herdLevl,ExAnteT,"absolute")/P_Result("CY000000",dcow,herdLevl,ExAnteT,"BASM")*100-100
*       Correct the series of projections upward according to the recent increase in dcow population (40% in 2012->19).
*       THe 2020 value is based on Agriprod data and we assume that 90% of this increase is permanent:
      + (p_ExpertSupprt("CY000000",dcow,herdLevl,"2020","absolute")/P_Result("CY000000",dcow,herdLevl,ExAnteT,"BASM")*100-100)*.9 ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e108"></a>
## p_ExpertSupprt (l. 905-908)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_CY_absolute_removed`: p_ExpertSupprt("CY000000", dcow, herdLevl, exAnteT, "absolute") with that PercentChange: removed.

```gams
p_ExpertSupprt("CY000000",dcow,herdLevl,exAnteT,"absolute")
                          $ (p_ExpertSupprt("CY000000",dcow,herdLevl,exAnteT,"PercentChange")
                             $ (ORDT(exanteT) gt ORDT("2020")))
    = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e109"></a>
## p_ExpertSupprt (l. 910-912)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("CY000000",dcow,herdLevl,exAnteT,"trustlevl")
                           $   p_ExpertSupprt("CY000000",dcow,herdLevl,exAnteT,"PercentChange")
    = 8.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e110"></a>
## p_result (l. 915-917)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound_percent`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01, .95 / 1.05, .9 / 1.1) times the PercentChange's level.

```gams
p_result("CY000000",DCOW,herdLEVL,exanteT,"expertLo") $ p_ExpertSupprt("CY000000",DCOW,herdLEVL,exanteT,"PercentChange")
   = .95 * (1+p_ExpertSupprt("CY000000",DCOW,herdLEVL,exanteT,"PercentChange")/100)
   * P_Result("CY000000",DCOW,herdLEVL,ExAnteT,"BASM");
```

Departures from CAPRI: the port multiplies the factor by (1 + PercentChange / 100) x BASM, CAPRI the factor by (1 + PercentChange / 100) first (the last digit may differ); the domain condition and the loops in the caller (national_supports.supports).

<a id="e111"></a>
## p_result (l. 918-920)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound_percent`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01, .95 / 1.05, .9 / 1.1) times the PercentChange's level.

```gams
p_result("CY000000",DCOW,herdLEVL,exanteT,"expertUp") $ p_ExpertSupprt("CY000000",DCOW,herdLEVL,exanteT,"PercentChange")
   = 1.05 * (1+p_ExpertSupprt("CY000000",DCOW,herdLEVL,exanteT,"PercentChange")/100)
   * P_Result("CY000000",DCOW,herdLEVL,ExAnteT,"BASM");
```

Departures from CAPRI: the port multiplies the factor by (1 + PercentChange / 100) x BASM, CAPRI the factor by (1 + PercentChange / 100) first (the last digit may differ); the domain condition and the loops in the caller (national_supports.supports).

<a id="e112"></a>
## p_ExpertSupprt (l. 923-928)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_PercentChange_blend`: p_ExpertSupprt(country, ., ., exante, "PercentChange") after %lst_daitar% of the dairy positions: the year's change weighted a, %lst_daitar%'s weighted b (AT .5/.5; BL400000's herds .8/.8, the rest 1/0; EL .7/.3; UK .8/.2; CY's yields .7/.3; MT .2/.8; SI .6/.4; SK .6/.4, its cows' yields .9/.1; CZ .3/.7).

```gams
p_ExpertSupprt("CY000000",dcow,"comi",exante,"PercentChange")
                           $ ( p_ExpertSupprt("CY000000",dcow,"comi",exante,"PercentChange")
                             $ p_ExpertSupprt("CY000000",dcow,"comi","%lst_daitar%","PercentChange")
                             $ (ORDT(ExAnte) GT ORDT("%lst_daitar%")))
    =    p_ExpertSupprt("CY000000",dcow,"comi",exante,"PercentChange") *.7
       + p_ExpertSupprt("CY000000",dcow,"comi","%lst_daitar%","PercentChange") *.3;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e113"></a>
## p_ExpertSupprt (l. 934-937)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_Support`: p_ExpertSupprt(country, ., ., ., "Absolute"): the support (AT's fattening pigs, BL's and CY's pork, EL's sheep milk yield, IT's set-aside, KO's hens, the small ruminants of SI, CZ, NO and TUR, NO's cow yields, TUR's poultry).

```gams
p_ExpertSupprt("CY000000","GROF","PORK",exAnteT,"Absolute")
                           $ ( P_Result("CY000000","GROF","PORK",ExAnteT,"Support")
                             $ (calyea(exanteT) gt calyea("2020")))
    = P_Result("CY000000","GROF","PORK",ExAnteT,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e114"></a>
## p_ExpertSupprt (l. 939-942)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("CY000000","GROF","PORK",exAnteT,"trustlevl")
                           $   (   p_ExpertSupprt("CY000000","GROF","PORK",exAnteT,"Absolute")
                               $ (not p_ExpertSupprt("CY000000","GROF","PORK",exAnteT,"trustlevl")))
    = 8.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e115"></a>
## P_Result (l. 952-966)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `P_Result_support_CS`: P_Result("CS000000", DCOW, HerdLevl, ExAnteT, "support"): at least 90% a year of BAS (and of BAST, the smaller), and at least a linear decline to 20% of them by Lst_exAnte (expert_support.gms l. 794-807's formula).

```gams
P_Result("CS000000",DCOW,HerdLevl,ExAnteT,"support")
      = max( P_Result("CS000000",DCOW,HerdLevl,ExAnteT,"support"),
            (P_DATA("CS000000",DCOW,herdLevl,"BAS") *.9**(OrdT(ExanteT)-OrdT("BAS")))
             $ (not P_DATA("CS000000",DCOW,herdLevl,"BAST")),
            min( P_DATA("CS000000",DCOW,herdLevl,"BAST")*.9**(OrdT(ExanteT)-OrdT("BAST")),
                 P_DATA("CS000000",DCOW,herdLevl,"BAS")*.9**(OrdT(ExanteT)-OrdT("BAS")))
             $ (    P_DATA("CS000000",DCOW,herdLevl,"BAST")),
           (P_DATA("CS000000",DCOW,herdLevl,"BAS") *(1-.8*(OrdT(ExanteT)-OrdT("BAS"))
                                                  /(OrdT("Lst_exAnte")-OrdT("BAS"))))
             $ (not P_DATA("CS000000",DCOW,herdLevl,"BAST")) ,
            min( P_DATA("CS000000",DCOW,herdLevl,"BAST") *(1- .8*(OrdT(ExanteT)-OrdT("BAST"))
                                                         /(OrdT("Lst_exAnte")-OrdT("BAST"))),
                 P_DATA("CS000000",DCOW,herdLevl,"BAS")  *(1-.8*(OrdT(ExanteT)-OrdT("BAS"))
                                                        /(OrdT("Lst_exAnte")-OrdT("BAS"))))
             $      P_DATA("CS000000",DCOW,herdLevl,"BAST"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e116"></a>
## p_ExpertSupprt (l. 971-979)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_CS_Absolute`: p_ExpertSupprt("CS000000", expertdairy_map, exanteT, "Absolute") after 2040: the support moved back towards BASM, by up to 30% at the last ex-ante year.

```gams
p_ExpertSupprt("CS000000",cols,rows,exanteT,"Absolute")
                           $ ( P_Result("CS000000",cols,rows,ExanteT,"Support")
                             $ P_Result("CS000000",cols,rows,ExanteT,"BASM")
                             $ (OrdT(ExAnteT) gt OrdT("2040"))
                             $ expertdairy_map(cols,rows) )
    = P_Result("CS000000",cols,rows,ExanteT,"Support")
    - (P_Result("CS000000",cols,rows,ExanteT,"Support")-P_Result("CS000000",cols,rows,ExanteT,"BASM"))
    * .3*((MAX(OrdT("2030")+1,OrdT(ExAnteT))-OrdT("2030"))
         /(OrdT("lst_exAnte")-OrdT("2030")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e117"></a>
## p_ExpertSupprt (l. 981-984)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("CS000000",cols,rows,exante,"trustlevl")
                           $ (  p_ExpertSupprt("CS000000",cols,rows,exante,"absolute")
                             $  expertdairy_map(cols,rows) )
    = 9.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e118"></a>
## p_ExpertSupprt (l. 992-995)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_BA_POUF`: p_ExpertSupprt("BA000000", "pouf", HerdLevl, exanteT, "Absolute"): the support falling 1% a year over n = OrdT(ExanteT) - OrdT("BAST"), from 2020.

```gams
  p_ExpertSupprt("BA000000","pouf",HerdLevl,exanteT,"Absolute")
                 =  P_Result("BA000000","pouf",HerdLevl,ExAnteT,"support")
*mok lower pouf level/herd for years from 2020 onward
              * (0.99**(OrdT(ExanteT)-OrdT("BAST")))  $ (ORDT(ExAnteT) GE ORDT("2020"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e119"></a>
## p_ExpertSupprt (l. 997-998)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("BA000000","pouf",HerdLevl,exanteT,"trustLevl") $ p_ExpertSupprt("BA000000","pouf",HerdLevl,exanteT,"Absolute")
   = 8.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e120"></a>
## p_ExpertSupprt (l. 1006-1008)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_Support`: p_ExpertSupprt(country, ., ., ., "Absolute"): the support (AT's fattening pigs, BL's and CY's pork, EL's sheep milk yield, IT's set-aside, KO's hens, the small ruminants of SI, CZ, NO and TUR, NO's cow yields, TUR's poultry).

```gams
p_ExpertSupprt("KO000000","hens",herdLevl,exanteT,"Absolute")
         $( P_Result("KO000000","hens",herdLevl,ExanteT,"Support") $(ORDT(ExAnteT) GE ORDT("2020")) $(ORDT(ExAnteT) LE ORDT("2030")))
   = P_Result("KO000000","hens",herdLevl,ExanteT,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e121"></a>
## p_ExpertSupprt (l. 1010-1011)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("KO000000","hens",herdLevl,exanteT,"Trustlevl")
         $  p_ExpertSupprt("KO000000","hens",herdLevl,exanteT,"Absolute") = 8.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e122"></a>
## p_ExpertSupprt (l. 1021-1024)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_EE_COMI`: p_ExpertSupprt("EE000000", DCOW, "COMI", 2020, "Absolute"): 5% higher.

```gams
p_ExpertSupprt("EE000000",DCOW,"COMI",exante,"Absolute")
                           $ ( p_ExpertSupprt("EE000000",DCOW,"COMI",exante,"Absolute")
                             $ (ORDT(ExAnte) EQ ORDT("2020")))
    =    p_ExpertSupprt("EE000000",DCOW,"COMI",exante,"Absolute") *1.05;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e123"></a>
## p_result (l. 1028-1030)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01) times the Absolute.

```gams
p_result("EE000000",DCOW,"COMI",exanteT,"expertLo") $ ( p_ExpertSupprt("EE000000",DCOW,"COMI",exanteT,"Absolute")
                                                        $ (ORDT(ExAnteT) eq ORDT("2020")))
   = .99 * p_ExpertSupprt("EE000000",DCOW,"COMI",exanteT,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e124"></a>
## p_result (l. 1031-1033)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01) times the Absolute.

```gams
p_result("EE000000",DCOW,"COMI",exanteT,"expertUp") $ ( p_ExpertSupprt("EE000000",DCOW,"COMI",exanteT,"Absolute")
                                                        $ (ORDT(ExAnteT) eq ORDT("2020")))
   = 1.01* p_ExpertSupprt("EE000000",DCOW,"COMI",exanteT,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e125"></a>
## p_ExpertSupprt (l. 1035-1037)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("EE000000",DCOW,"COMI",exanteT,"trustlevl") $ ( p_ExpertSupprt("EE000000",DCOW,"COMI",exanteT,"Absolute")
                                                        $ (ORDT(ExAnteT) eq ORDT("2020")))
   = 10.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e126"></a>
## p_result (l. 1039-1041)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01) times the Absolute.

```gams
p_result("EE000000",DCOW,herdLEVL,exanteT,"expertLo") $ ( p_ExpertSupprt("EE000000",DCOW,herdLEVL,exanteT,"Absolute")
                                                        $ (ORDT(ExAnteT) eq ORDT("2020")))
   = .99 * p_ExpertSupprt("EE000000",DCOW,herdLEVL,exanteT,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e127"></a>
## p_result (l. 1042-1044)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01) times the Absolute.

```gams
p_result("EE000000",DCOW,herdLEVL,exanteT,"expertUp") $ ( p_ExpertSupprt("EE000000",DCOW,herdLEVL,exanteT,"Absolute")
                                                        $ (ORDT(ExAnteT) eq ORDT("2020")))
   = 1.01* p_ExpertSupprt("EE000000",DCOW,herdLEVL,exanteT,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e128"></a>
## p_ExpertSupprt (l. 1050-1053)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natDCOW`: p_ExpertSupprt(country, DCOW, herdLevl, exante, "PercentChange") after 2020: the national source's dairy cows (RO: all cattle) from its base mean.

```gams
p_ExpertSupprt("EE000000",DCOW,herdLevl,exante,"PercentChange")
                           $ ( p_natExpert("EE000000","DCOW","LEV1","20%BAS%")
                             $ (ORDT(ExAnte) GT ORDT("2020")))
    =  p_natExpert("EE000000","DCOW","LEV1",exante) / p_natExpert("EE000000","DCOW","LEV1","20%BAS%")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e129"></a>
## p_ExpertSupprt (l. 1055-1058)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("EE000000",DCOW,herdLevl,exante,"trustlevl")
                           $ ( p_ExpertSupprt("EE000000",DCOW,herdLevl,exante,"PercentChange")
                             $ (ORDT(ExAnte) GT ORDT("2020")))
    =    p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e130"></a>
## p_ExpertSupprt (l. 1060-1064)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natCOMI`: p_ExpertSupprt(country, cols, "COMI", exante, "PercentChange") of the milk positions but the cows' after 2020: the new herd times the absolute dairy yield, from BASM.

```gams
p_ExpertSupprt("EE000000",cols,"COMI",exante,"PercentChange")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
    = (100+p_ExpertSupprt("EE000000","DCOH","LEVL",exante,"PercentChange"))/100
    * p_ExpertSupprt("EE000000","DCOH","COMI",exante,"Absolute")/P_Result("EE000000","DCOH","COMI",Exante,"BASM")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e131"></a>
## p_ExpertSupprt (l. 1066-1069)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("EE000000",cols,"COMI",exante,"trustlevl")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
     = p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e132"></a>
## p_ExpertSupprt (l. 1074-1078)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_Absolute_SHGM`: p_ExpertSupprt(country, mrkKeyPos, SGMT / SGMI, exante, "Absolute"): BASM moved with SHGM's level (EE, LV).

```gams
p_ExpertSupprt("EE000000",mrkKeyPos,rows,exante,"Absolute")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ (sameas(rows,"SGMT") or sameas(rows,"SGMI")))
    = P_Result("EE000000",mrkKeyPos,rows,Exante,"BASM")
    *(1+p_ExpertSupprt("EE000000","SHGM","LEVL",exante,"PercentChange")/100);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e133"></a>
## p_ExpertSupprt (l. 1080-1083)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("EE000000",mrkKeyPos,rows,exante,"trustlevl")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ (sameas(rows,"SGMT") or sameas(rows,"SGMI")))
     = p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e134"></a>
## p_ExpertSupprt (l. 1093-1094)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("HR000000","PIGF",herdLevl,exanteT,"Trustlevl") $  p_ExpertSupprt("HR000000","PIGF",herdLevl,exanteT,"Percentchange")
  = p_trustNat +1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e135"></a>
## p_ExpertSupprt (l. 1101-1104)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natDCOW`: p_ExpertSupprt(country, DCOW, herdLevl, exante, "PercentChange") after 2020: the national source's dairy cows (RO: all cattle) from its base mean.

```gams
p_ExpertSupprt("HR000000",DCOW,herdLevl,exante,"PercentChange")
                           $ ( p_natExpert("HR000000","DCOW","LEV1","20%BAS%")
                             $ (ORDT(ExAnte) GT ORDT("2020")))
    =  p_natExpert("HR000000","DCOW","LEV1",exante) / p_natExpert("HR000000","DCOW","LEV1","20%BAS%")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e136"></a>
## p_ExpertSupprt (l. 1106-1109)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("HR000000",DCOW,herdLevl,exante,"trustlevl")
                           $ ( p_ExpertSupprt("HR000000",DCOW,herdLevl,exante,"PercentChange")
                             $ (ORDT(ExAnte) GT ORDT("2020")))
    =    p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e137"></a>
## p_ExpertSupprt (l. 1111-1115)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natCOMI`: p_ExpertSupprt(country, cols, "COMI", exante, "PercentChange") of the milk positions but the cows' after 2020: the new herd times the absolute dairy yield, from BASM.

```gams
p_ExpertSupprt("HR000000",cols,"COMI",exante,"PercentChange")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
    = (100+p_ExpertSupprt("HR000000","DCOH","LEVL",exante,"PercentChange"))/100
    * p_ExpertSupprt("HR000000","DCOH","COMI",exante,"Absolute")/P_Result("HR000000","DCOH","COMI",Exante,"BASM")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e138"></a>
## p_ExpertSupprt (l. 1117-1120)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("HR000000",cols,"COMI",exante,"trustlevl")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
     = p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e139"></a>
## p_ExpertSupprt (l. 1128-1131)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natDCOW`: p_ExpertSupprt(country, DCOW, herdLevl, exante, "PercentChange") after 2020: the national source's dairy cows (RO: all cattle) from its base mean.

```gams
p_ExpertSupprt("LV000000",DCOW,herdLevl,exante,"PercentChange")
                           $ ( p_natExpert("LV000000","DCOW","LEV1","20%BAS%")
                             $ (ORDT(ExAnte) GT ORDT("2020")))
    =  p_natExpert("LV000000","DCOW","LEV1",exante) / p_natExpert("LV000000","DCOW","LEV1","20%BAS%")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e140"></a>
## p_ExpertSupprt (l. 1133-1136)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("LV000000",DCOW,herdLevl,exante,"trustlevl")
                           $ ( p_ExpertSupprt("LV000000",DCOW,herdLevl,exante,"PercentChange")
                             $ (ORDT(ExAnte) GT ORDT("2020")))
    =    p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e141"></a>
## p_ExpertSupprt (l. 1138-1142)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natCOMI`: p_ExpertSupprt(country, cols, "COMI", exante, "PercentChange") of the milk positions but the cows' after 2020: the new herd times the absolute dairy yield, from BASM.

```gams
p_ExpertSupprt("LV000000",cols,"COMI",exante,"PercentChange")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
    = (100+p_ExpertSupprt("LV000000","DCOH","LEVL",exante,"PercentChange"))/100
    * p_ExpertSupprt("LV000000","DCOH","COMI",exante,"Absolute")/P_Result("LV000000","DCOH","COMI",Exante,"BASM")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e142"></a>
## p_ExpertSupprt (l. 1144-1147)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("LV000000",cols,"COMI",exante,"trustlevl")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
     = p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e143"></a>
## p_ExpertSupprt (l. 1152-1156)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_Absolute_SHGM`: p_ExpertSupprt(country, mrkKeyPos, SGMT / SGMI, exante, "Absolute"): BASM moved with SHGM's level (EE, LV).

```gams
p_ExpertSupprt("LV000000",mrkKeyPos,rows,exante,"Absolute")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ (sameas(rows,"SGMT") or sameas(rows,"SGMI")))
    = P_Result("LV000000",mrkKeyPos,rows,Exante,"BASM")
    *(1+p_ExpertSupprt("LV000000","SHGM","LEVL",exante,"PercentChange")/100);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e144"></a>
## p_ExpertSupprt (l. 1158-1161)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("LV000000",mrkKeyPos,rows,exante,"trustlevl")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ (sameas(rows,"SGMT") or sameas(rows,"SGMI")))
     = p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e145"></a>
## p_ExpertSupprt (l. 1169-1172)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natDCOW`: p_ExpertSupprt(country, DCOW, herdLevl, exante, "PercentChange") after 2020: the national source's dairy cows (RO: all cattle) from its base mean.

```gams
p_ExpertSupprt("LT000000",DCOW,herdLevl,exante,"PercentChange")
                           $ ( p_natExpert("LT000000","DCOW","LEV1","20%BAS%")
                             $ (ORDT(ExAnte) GT ORDT("2020")))
    =  p_natExpert("LT000000","DCOW","LEV1",exante) / p_natExpert("LT000000","DCOW","LEV1","20%BAS%")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e146"></a>
## p_ExpertSupprt (l. 1174-1177)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("LT000000",DCOW,herdLevl,exante,"trustlevl")
                           $ ( p_ExpertSupprt("LT000000",DCOW,herdLevl,exante,"PercentChange")
                             $ (ORDT(ExAnte) GT ORDT("2020")))
    =    p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e147"></a>
## p_ExpertSupprt (l. 1179-1183)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natCOMI`: p_ExpertSupprt(country, cols, "COMI", exante, "PercentChange") of the milk positions but the cows' after 2020: the new herd times the absolute dairy yield, from BASM.

```gams
p_ExpertSupprt("LT000000",cols,"COMI",exante,"PercentChange")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
    = (100+p_ExpertSupprt("LT000000","DCOH","LEVL",exante,"PercentChange"))/100
    * p_ExpertSupprt("LT000000","DCOH","COMI",exante,"Absolute")/P_Result("LT000000","DCOH","COMI",Exante,"BASM")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e148"></a>
## p_ExpertSupprt (l. 1185-1188)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("LT000000",cols,"COMI",exante,"trustlevl")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
     = p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e149"></a>
## p_ExpertSupprt (l. 1196-1202)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_PercentChange_blend`: p_ExpertSupprt(country, ., ., exante, "PercentChange") after %lst_daitar% of the dairy positions: the year's change weighted a, %lst_daitar%'s weighted b (AT .5/.5; BL400000's herds .8/.8, the rest 1/0; EL .7/.3; UK .8/.2; CY's yields .7/.3; MT .2/.8; SI .6/.4; SK .6/.4, its cows' yields .9/.1; CZ .3/.7).

```gams
p_ExpertSupprt("MT000000",Cols,rows,exante,"PercentChange")
                           $ ( p_ExpertSupprt("MT000000",Cols,rows,exante,"PercentChange")
                             $ p_ExpertSupprt("MT000000",Cols,rows,"%lst_daitar%","PercentChange")
                             $ (ORDT(ExAnte) GT ORDT("%lst_daitar%"))
                             $ expertdairy_map(cols,rows) )
    =    p_ExpertSupprt("MT000000",Cols,rows,exante,"PercentChange") *.2
       + p_ExpertSupprt("MT000000",Cols,rows,"%lst_daitar%","PercentChange") *.8;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e150"></a>
## p_ExpertSupprt (l. 1207-1210)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_PercentChange_support`: p_ExpertSupprt(country, ., ., ., "PercentChange"): the support's change from BASM (NL's fattening days, MT's sheep and goat meat).

```gams
p_ExpertSupprt("MT000000","GROF","SGMT",exAnteT,"PercentChange")
                           $ ( P_Result("MT000000","GROF","SGMT",ExAnteT,"Support")
                             $ P_Result("MT000000","GROF","SGMT",ExAnteT,"BASM"))
    = P_Result("MT000000","GROF","SGMT",ExAnteT,"Support")/P_Result("MT000000","GROF","SGMT",ExAnteT,"BASM")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e151"></a>
## p_ExpertSupprt (l. 1212-1214)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("MT000000","GROF","SGMT",exAnteT,"trustlevl")
                           $   p_ExpertSupprt("MT000000","GROF","SGMT",exAnteT,"PercentChange")
    = 7.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e152"></a>
## p_ExpertSupprt (l. 1221-1222)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("PL000000","PIGF",herdLevl,exanteT,"Trustlevl") $  p_ExpertSupprt("PL000000","PIGF",herdLevl,exanteT,"Percentchange")
  = p_trustNat +1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e153"></a>
## p_ExpertSupprt (l. 1231-1234)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natDCOW`: p_ExpertSupprt(country, DCOW, herdLevl, exante, "PercentChange") after 2020: the national source's dairy cows (RO: all cattle) from its base mean.

```gams
p_ExpertSupprt("RO000000",DCOW,herdLevl,exante,"PercentChange")
                           $ ( p_natExpert("RO000000","CATT","LEV1","20%BAS%")
                             $ (ORDT(ExAnte) GT ORDT("2020")))
    =  p_natExpert("RO000000","CATT","LEV1",exante) / p_natExpert("RO000000","CATT","LEV1","20%BAS%")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e154"></a>
## p_ExpertSupprt (l. 1236-1239)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("RO000000",DCOW,herdLevl,exante,"trustlevl")
                           $ ( p_ExpertSupprt("RO000000",DCOW,herdLevl,exante,"PercentChange")
                             $ (ORDT(ExAnte) GT ORDT("2020")))
    =    p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e155"></a>
## p_ExpertSupprt (l. 1241-1245)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_natCOMI`: p_ExpertSupprt(country, cols, "COMI", exante, "PercentChange") of the milk positions but the cows' after 2020: the new herd times the absolute dairy yield, from BASM.

```gams
p_ExpertSupprt("RO000000",cols,"COMI",exante,"PercentChange")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
    = (100+p_ExpertSupprt("RO000000","DCOH","LEVL",exante,"PercentChange"))/100
    * p_ExpertSupprt("RO000000","DCOH","COMI",exante,"Absolute")/P_Result("RO000000","DCOH","COMI",Exante,"BASM")*100-100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e156"></a>
## p_ExpertSupprt (l. 1247-1250)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("RO000000",cols,"COMI",exante,"trustlevl")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")) )
     = p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e157"></a>
## p_ExpertSupprt (l. 1255-1256)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("RO000000","PIGF",herdLevl,exanteT,"Trustlevl") $  p_ExpertSupprt("RO000000","PIGF",herdLevl,exanteT,"Percentchange")
  = p_trustNat +2;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e158"></a>
## p_ExpertSupprt (l. 1260-1261)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_RO_MAIF`: p_ExpertSupprt("RO000000", "MAIF", "LEVL", EXANTET, "PercentChange"): BAST's change from BASM.

```gams
p_ExpertSupprt("RO000000","MAIF","LEVL",EXANTET,"PercentChange") $ P_DATA("RO000000","MAIF","LEVL","BASM")
                                  = (P_DATA("RO000000","MAIF","LEVL","BAST")/P_DATA("RO000000","MAIF","LEVL","BASM")-1.)*100;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e159"></a>
## p_ExpertSupprt (l. 1263)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("RO000000","MAIF","LEVL",exanteT,"Trustlevl") $  p_ExpertSupprt("RO000000","MAIF","LEVL",exanteT,"PercentChange") = .5;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e160"></a>
## p_ExpertSupprt (l. 1271-1276)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_Support`: p_ExpertSupprt(country, ., ., ., "Absolute"): the support (AT's fattening pigs, BL's and CY's pork, EL's sheep milk yield, IT's set-aside, KO's hens, the small ruminants of SI, CZ, NO and TUR, NO's cow yields, TUR's poultry).

```gams
p_ExpertSupprt("SI000000",cols,herdLevl,exanteT,"Absolute")
                           $ ( P_Result("SI000000",cols,herdLevl,ExanteT,"Support")
                             $ (not p_ExpertSupprt("SI000000",cols,herdLevl,ExanteT,"absolute"))
                             $  (P_T_ActAgg(COLS,"SHGT") or sameas(cols,"POUF") or sameas(cols,"hens"))
                             $ P_Result("SI000000",cols,herdLevl,ExanteT,"BASM"))
    = P_Result("SI000000",cols,herdLevl,ExanteT,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e161"></a>
## p_ExpertSupprt (l. 1278-1281)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("SI000000",cols,herdLevl,exanteT,"trustlevl")
                           $   (  p_ExpertSupprt("SI000000",cols,herdLevl,exanteT,"Absolute")
                               $  (P_T_ActAgg(COLS,"SHGT") or sameas(cols,"POUF") or sameas(cols,"hens")))
    = 9.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e162"></a>
## p_result (l. 1285-1288)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01) times the Absolute.

```gams
p_result("SI000000",cols,herdlevl,exanteT,"expertLo") $ ( p_ExpertSupprt("SI000000",cols,herdlevl,exanteT,"Absolute")
                                                        $  (P_T_ActAgg(COLS,"SHGT") )
                                                        $ (ORDT(ExAnteT) ge ORDT("2050")))
   = .99 * p_ExpertSupprt("SI000000",cols,herdlevl,exanteT,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e163"></a>
## p_result (l. 1289-1292)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01) times the Absolute.

```gams
p_result("SI000000",cols,herdlevl,exanteT,"expertUp") $ ( p_ExpertSupprt("SI000000",cols,herdlevl,exanteT,"Absolute")
                                                        $  (P_T_ActAgg(COLS,"SHGT") )
                                                        $ (ORDT(ExAnteT) ge ORDT("2050")))
   = 1.01* p_ExpertSupprt("SI000000",cols,herdlevl,exanteT,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e164"></a>
## p_ExpertSupprt (l. 1298-1304)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_PercentChange_blend`: p_ExpertSupprt(country, ., ., exante, "PercentChange") after %lst_daitar% of the dairy positions: the year's change weighted a, %lst_daitar%'s weighted b (AT .5/.5; BL400000's herds .8/.8, the rest 1/0; EL .7/.3; UK .8/.2; CY's yields .7/.3; MT .2/.8; SI .6/.4; SK .6/.4, its cows' yields .9/.1; CZ .3/.7).

```gams
p_ExpertSupprt("SI000000",Cols,rows,exante,"PercentChange")
                           $ ( p_ExpertSupprt("SI000000",Cols,rows,exante,"PercentChange")
                             $ p_ExpertSupprt("SI000000",Cols,rows,"%lst_daitar%","PercentChange")
                             $ (ORDT(ExAnte) GT ORDT("%lst_daitar%"))
                             $ expertdairy_map(cols,rows) )
    =    p_ExpertSupprt("SI000000",Cols,rows,exante,"PercentChange") *.6
       + p_ExpertSupprt("SI000000",Cols,rows,"%lst_daitar%","PercentChange") *.4;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e165"></a>
## p_ExpertSupprt (l. 1307-1309)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_base`: p_ExpertSupprt(country, ., ., exanteT, "Absolute"): BAST (IR's pork, IT's pork balance, SI's suckler cows) or BASM (SE's and SI's pork production).

```gams
p_ExpertSupprt("SI000000","SCOW",herdLevl,EXANTET,"absolute")
    $ (P_DATA("SI000000","SCOW",herdLevl,"BAST") $ (Ordt(ExAnteT) gt Ordt("2020")))
    = P_DATA("SI000000","SCOW",herdLevl,"BAST");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e166"></a>
## p_ExpertSupprt (l. 1311)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("SI000000","SCOW",herdLevl,exanteT,"Trustlevl") $  p_ExpertSupprt("SI000000","SCOW",herdLevl,exanteT,"absolute") = 9.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e167"></a>
## p_ExpertSupprt (l. 1316-1320)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_base`: p_ExpertSupprt(country, ., ., exanteT, "Absolute"): BAST (IR's pork, IT's pork balance, SI's suckler cows) or BASM (SE's and SI's pork production).

```gams
p_ExpertSupprt("SI000000","GROF","PORK",exanteT,"Absolute")
                           $ ( P_Result("SI000000","GROF","PORK",ExanteT,"BASM")
                             $ (ORDT(ExAnteT) GT ORDT("2020"))
                             $ (not p_ExpertSupprt("SI000000","GROF","PORK",ExanteT,"absolute")))
    = P_Result("SI000000","GROF","PORK",ExanteT,"BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e168"></a>
## p_ExpertSupprt (l. 1322-1324)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("SI000000","GROF","PORK",exanteT,"trustlevl")
                           $   (  p_ExpertSupprt("SI000000","GROF","PORK",exanteT,"Absolute"))
    = 8.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e169"></a>
## p_ExpertSupprt (l. 1334-1340)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_PercentChange_blend`: p_ExpertSupprt(country, ., ., exante, "PercentChange") after %lst_daitar% of the dairy positions: the year's change weighted a, %lst_daitar%'s weighted b (AT .5/.5; BL400000's herds .8/.8, the rest 1/0; EL .7/.3; UK .8/.2; CY's yields .7/.3; MT .2/.8; SI .6/.4; SK .6/.4, its cows' yields .9/.1; CZ .3/.7).

```gams
p_ExpertSupprt("SK000000",Cols,rows,exante,"PercentChange")
                           $ ( p_ExpertSupprt("SK000000",Cols,rows,exante,"PercentChange")
                             $ p_ExpertSupprt("SK000000",Cols,rows,"%lst_daitar%","PercentChange")
                             $ (ORDT(ExAnte) GT ORDT("%lst_daitar%"))
                             $ expertdairy_map(cols,rows) )
    =    p_ExpertSupprt("SK000000",Cols,rows,exante,"PercentChange") *(.6+.3 $ (P_t_ActAgg(cols,"DCOW") $ sameas(rows,"comi")))
       + p_ExpertSupprt("SK000000",Cols,rows,"%lst_daitar%","PercentChange") *(.4-.3 $ (P_t_ActAgg(cols,"DCOW") $ sameas(rows,"comi")));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e170"></a>
## p_result (l. 1343-1344)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound_percent`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01, .95 / 1.05, .9 / 1.1) times the PercentChange's level.

```gams
p_result("SK000000",DCOW,herdLEVL,exanteT,"expertLo") $ p_ExpertSupprt("SK000000",DCOW,herdLEVL,exanteT,"PercentChange")
   = .95 * (1+p_ExpertSupprt("SK000000",DCOW,herdLEVL,exanteT,"PercentChange")/100)* p_data("SK000000",DCOW,herdLEVL,"BASM");
```

Departures from CAPRI: the port multiplies the factor by (1 + PercentChange / 100) x BASM, CAPRI the factor by (1 + PercentChange / 100) first (the last digit may differ); the domain condition and the loops in the caller (national_supports.supports).

<a id="e171"></a>
## p_result (l. 1345-1346)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound_percent`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01, .95 / 1.05, .9 / 1.1) times the PercentChange's level.

```gams
p_result("SK000000",DCOW,herdLEVL,exanteT,"expertUp") $ p_ExpertSupprt("SK000000",DCOW,herdLEVL,exanteT,"PercentChange")
   = 1.05* (1+p_ExpertSupprt("SK000000",DCOW,herdLEVL,exAnteT,"PercentChange")/100)* p_data("SK000000",DCOW,herdLEVL,"BASM");
```

Departures from CAPRI: the port multiplies the factor by (1 + PercentChange / 100) x BASM, CAPRI the factor by (1 + PercentChange / 100) first (the last digit may differ); the domain condition and the loops in the caller (national_supports.supports).

<a id="e172"></a>
## p_result (l. 1350-1352)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01) times the Absolute.

```gams
p_result("SK000000",DCOW,"COMI",exanteT,"expertLo") $ ( p_ExpertSupprt("SK000000",DCOW,"COMI",exanteT,"Absolute")
                                                        $ (ORDT(ExAnteT) eq ORDT("2020")))
   = .99 * p_ExpertSupprt("SK000000",DCOW,"COMI",exanteT,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e173"></a>
## p_result (l. 1353-1355)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01) times the Absolute.

```gams
p_result("SK000000",DCOW,"COMI",exanteT,"expertUp") $ ( p_ExpertSupprt("SK000000",DCOW,"COMI",exanteT,"Absolute")
                                                        $ (ORDT(ExAnteT) eq ORDT("2020")))
   = 1.01* p_ExpertSupprt("SK000000",DCOW,"COMI",exanteT,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e174"></a>
## p_ExpertSupprt (l. 1357-1359)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("SK000000",DCOW,"COMI",exanteT,"trustlevl") $ ( p_ExpertSupprt("SK000000",DCOW,"COMI",exanteT,"Absolute")
                                                        $ (ORDT(ExAnteT) eq ORDT("2020")))
   = 10.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e175"></a>
## p_ExpertSupprt (l. 1363-1366)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/dairy.py`, `p_ExpertSupprt_PercentChange_copy`: p_ExpertSupprt(country, ., ., ., "PercentChange") taken over: IT's pork from the fattening pigs, PT's young pigs and young cattle from the sows and the growing cattle, SK's sheep and goat milk from SHGM.

```gams
p_ExpertSupprt("SK000000",mrkKeyPos,rows,exante,"PercentChange")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ (sameas(rows,"SGMT") or sameas(rows,"SGMI")))
    = p_ExpertSupprt("SK000000","SHGM","LEVL",exante,"PercentChange");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e176"></a>
## p_ExpertSupprt (l. 1368-1371)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("SK000000",mrkKeyPos,rows,exante,"trustlevl")
                             $ ( (ORDT(ExAnte) GT ORDT("2020"))
                               $ (sameas(rows,"SGMT") or sameas(rows,"SGMI")))
     = p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e177"></a>
## p_ExpertSupprt (l. 1382-1388)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_PercentChange_blend`: p_ExpertSupprt(country, ., ., exante, "PercentChange") after %lst_daitar% of the dairy positions: the year's change weighted a, %lst_daitar%'s weighted b (AT .5/.5; BL400000's herds .8/.8, the rest 1/0; EL .7/.3; UK .8/.2; CY's yields .7/.3; MT .2/.8; SI .6/.4; SK .6/.4, its cows' yields .9/.1; CZ .3/.7).

```gams
p_ExpertSupprt("CZ000000",Cols,rows,exante,"PercentChange")
                           $ ( p_ExpertSupprt("CZ000000",Cols,rows,exante,"PercentChange")
                             $ p_ExpertSupprt("CZ000000",Cols,rows,"%lst_daitar%","PercentChange")
                             $ (ORDT(ExAnte) GT ORDT("%lst_daitar%"))
                             $ expertdairy_map(cols,rows) )
    =    p_ExpertSupprt("CZ000000",Cols,rows,exante,"PercentChange") *.3
       + p_ExpertSupprt("CZ000000",Cols,rows,"%lst_daitar%","PercentChange") *.7;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e178"></a>
## p_ExpertSupprt (l. 1393-1398)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_Support`: p_ExpertSupprt(country, ., ., ., "Absolute"): the support (AT's fattening pigs, BL's and CY's pork, EL's sheep milk yield, IT's set-aside, KO's hens, the small ruminants of SI, CZ, NO and TUR, NO's cow yields, TUR's poultry).

```gams
p_ExpertSupprt("CZ000000",cols,herdLevl,exanteT,"Absolute")
                           $ ( P_Result("CZ000000",cols,herdLevl,ExanteT,"Support")
                             $ (not p_ExpertSupprt("CZ000000",cols,herdLevl,ExanteT,"absolute"))
                             $  (P_T_ActAgg(COLS,"SHGT") )
                             $ P_Result("CZ000000",cols,herdLevl,ExanteT,"BASM"))
    = P_Result("CZ000000",cols,herdLevl,ExanteT,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e179"></a>
## p_ExpertSupprt (l. 1400-1402)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("CZ000000",cols,herdLevl,exanteT,"trustlevl")
                           $   (p_ExpertSupprt("CZ000000",cols,herdLevl,exanteT,"Absolute") $ P_T_ActAgg(COLS,"SHGT"))
    = 10.01;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e180"></a>
## p_result (l. 1406-1409)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01) times the Absolute.

```gams
p_result("CZ000000",cols,herdlevl,exanteT,"expertLo") $ ( p_ExpertSupprt("CZ000000",cols,herdlevl,exanteT,"Absolute")
                                                        $  (P_T_ActAgg(COLS,"SHGT") )
                                                        $ (ORDT(ExAnteT) eq ORDT("2030")))
   = .99 * p_ExpertSupprt("CZ000000",cols,herdlevl,exanteT,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e181"></a>
## p_result (l. 1410-1413)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/result_bounds.py`, `p_result_expert_bound`: p_result(country, ., ., exanteT, "expertLo" / "expertUp"): the factor (.99 / 1.01) times the Absolute.

```gams
p_result("CZ000000",cols,herdlevl,exanteT,"expertUp") $ ( p_ExpertSupprt("CZ000000",cols,herdlevl,exanteT,"Absolute")
                                                        $  (P_T_ActAgg(COLS,"SHGT") )
                                                        $ (ORDT(ExAnteT) eq ORDT("2030")))
   = 1.01* p_ExpertSupprt("CZ000000",cols,herdlevl,exanteT,"Absolute");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e182"></a>
## p_ExpertSupprt (l. 1421-1427)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_NO_COMI`: p_ExpertSupprt("NO000000", cols, "COMI", ExAnteT, "Absolute") of the milk positions but the cows' after 2020: DGAgri1, after %lst_dgagri% plus its last value times its change from BASM extrapolated.

```gams
p_ExpertSupprt("NO000000",cols,"COMI",ExAnteT,"Absolute") $ ((ORDT(ExAnteT) gt OrdT("2020")) $ expertdairy_map(cols,"COMI") $ (not P_T_ActAgg(cols,"DCOW")))
    = P_Result("NO000000",cols,"COMI",ExAnteT,"DGAgri1")
    + P_Result("NO000000",cols,"COMI","%lst_dgagri%","DGAgri1")
   *[(P_Result("NO000000",cols,"COMI","%lst_dgagri%","DGAgri1")
     /P_Result("NO000000",cols,"COMI","%lst_dgagri%","BASM"))**((OrdT(exAnteT)-OrdT("%lst_dgagri%"))
                                                               /(OrdT("%lst_dgagri%")-OrdT("BAS")))]
    $ (OrdT(exAnteT) gt OrdT("%lst_dgagri%"));
```

Departures from CAPRI: the port adds the term only where %lst_dgagri%'s DGAgri1 is nonzero (it is zero otherwise); the domain condition and the loops in the caller (national_supports.supports).

<a id="e183"></a>
## p_ExpertSupprt (l. 1429-1432)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("NO000000",cols,"COMI",ExAnteT,"TRustlevl")
    $ ( p_ExpertSupprt("NO000000",cols,"COMI",ExAnteT,"Absolute")
      $ (ORDT(ExAnteT) gt OrdT("2020")) $ expertdairy_map(cols,"COMI"))
    = p_trustNat+1;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e184"></a>
## p_ExpertSupprt (l. 1436-1437)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_Support`: p_ExpertSupprt(country, ., ., ., "Absolute"): the support (AT's fattening pigs, BL's and CY's pork, EL's sheep milk yield, IT's set-aside, KO's hens, the small ruminants of SI, CZ, NO and TUR, NO's cow yields, TUR's poultry).

```gams
p_ExpertSupprt("NO000000",dcow,"COMI",ExAnteT,"Absolute") $ (ORDT(ExAnteT) ge OrdT("2020"))
    = P_Result("NO000000",dcow,"COMI",ExAnteT,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e185"></a>
## p_ExpertSupprt (l. 1439-1440)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("NO000000",dcow,"COMI",ExAnteT,"TRustlevl")
    = p_trustNat-2;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e186"></a>
## p_ExpertSupprt (l. 1444-1448)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_NO_mrkKeyPos`: p_ExpertSupprt("NO000000", mrkKeyPos, PORK / EGGS / POUM, ExAnteT, "Absolute"): DGAgri1, after %lst_dgagri% plus its last value.

```gams
p_ExpertSupprt("NO000000",mrkKeyPos,rows,ExAnteT,"Absolute")
    $ ( (ORDT(ExAnteT) gt OrdT("2020"))
      $ (sameas(rows,"PORK") or sameas(rows,"EGGS") or sameas(rows,"POUM") ))
    = P_Result("NO000000",mrkKeyPos,rows,ExAnteT,"DGAgri1")
    + P_Result("NO000000",mrkKeyPos,rows,"%lst_dgagri%","DGAgri1") $ (OrdT(exAnteT) gt OrdT("%lst_dgagri%"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e187"></a>
## p_ExpertSupprt (l. 1450-1453)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("NO000000",mrkKeyPos,rows,ExAnteT,"TRustlevl")
    $ ( p_ExpertSupprt("NO000000",mrkKeyPos,rows,ExAnteT,"Absolute") $ (ORDT(ExAnteT) gt OrdT("2020"))
      $ (sameas(rows,"PORK") or sameas(rows,"EGGS") or sameas(rows,"POUM") ))
    = p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e188"></a>
## p_ExpertSupprt (l. 1457-1462)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_Support`: p_ExpertSupprt(country, ., ., ., "Absolute"): the support (AT's fattening pigs, BL's and CY's pork, EL's sheep milk yield, IT's set-aside, KO's hens, the small ruminants of SI, CZ, NO and TUR, NO's cow yields, TUR's poultry).

```gams
p_ExpertSupprt("NO000000",cols,herdLevl,exanteT,"Absolute")
                           $ ( P_Result("NO000000",cols,herdLevl,ExanteT,"Support")
                             $ (not p_ExpertSupprt("NO000000",cols,herdLevl,ExanteT,"absolute"))
                             $  (P_T_ActAgg(COLS,"SHGT") )
                             $ P_Result("NO000000",cols,herdLevl,ExanteT,"BASM"))
    = P_Result("NO000000",cols,herdLevl,ExanteT,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e189"></a>
## p_ExpertSupprt (l. 1464-1466)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("NO000000",cols,herdLevl,exanteT,"trustlevl")
                           $   (p_ExpertSupprt("NO000000",cols,herdLevl,exanteT,"Absolute") $ P_T_ActAgg(COLS,"SHGT"))
    = p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e190"></a>
## p_ExpertSupprt (l. 1473-1479)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/by_country.py`, `p_ExpertSupprt_TUR`: p_ExpertSupprt("TUR", mrkKeyPos, POUM / SGMT, ExAnteT, "Absolute") after 2020: DGAgri1, after %lst_dgagri% plus its last value extrapolated linearly from BASM.

```gams
p_ExpertSupprt("TUR",mrkKeyPos,rows,ExAnteT,"Absolute") $ ((ORDT(ExAnteT) gt OrdT("2020")) $ (sameas(rows,"POUM") or sameas(rows,"SGMT") ) )
    = P_Result("TUR",mrkKeyPos,rows,ExAnteT,"DGAgri1")
    +[P_Result("TUR",mrkKeyPos,rows,"%lst_dgagri%","DGAgri1")
     +(OrdT(exAnteT)-OrdT("%lst_dgagri%"))
     *(P_Result("TUR",mrkKeyPos,rows,"%lst_dgagri%","DGAgri1")-P_Result("TUR",mrkKeyPos,rows,"%lst_dgagri%","BASM"))
      /(OrdT("%lst_dgagri%")-OrdT("BAS"))]
    $ (OrdT(exAnteT) gt OrdT("%lst_dgagri%"));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e191"></a>
## p_ExpertSupprt (l. 1488-1489)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_Support`: p_ExpertSupprt(country, ., ., ., "Absolute"): the support (AT's fattening pigs, BL's and CY's pork, EL's sheep milk yield, IT's set-aside, KO's hens, the small ruminants of SI, CZ, NO and TUR, NO's cow yields, TUR's poultry).

```gams
p_ExpertSupprt("TUR",cols,"POUM",ExAnteT,"Absolute") $ ((ORDT(ExAnteT) gt OrdT("2020")) $ P_T_ActAgg(COLS,"POUL"))
    = P_Result("TUR",cols,"POUM",ExAnteT,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e192"></a>
## p_ExpertSupprt (l. 1491-1492)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("TUR",cols,"POUM",ExAnteT,"TRustlevl") $ ((ORDT(ExAnteT) gt OrdT("2020")) $ P_T_ActAgg(COLS,"POUL"))
    = p_trustNat+3;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e193"></a>
## p_ExpertSupprt (l. 1496-1501)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_Absolute_Support`: p_ExpertSupprt(country, ., ., ., "Absolute"): the support (AT's fattening pigs, BL's and CY's pork, EL's sheep milk yield, IT's set-aside, KO's hens, the small ruminants of SI, CZ, NO and TUR, NO's cow yields, TUR's poultry).

```gams
p_ExpertSupprt("TUR",cols,herdLevl,exanteT,"Absolute")
                           $ ( P_Result("TUR",cols,herdLevl,ExanteT,"Support")
                             $ (not p_ExpertSupprt("TUR",cols,herdLevl,ExanteT,"absolute"))
                             $  (P_T_ActAgg(COLS,"SHGT") )
                             $ P_Result("TUR",cols,herdLevl,ExanteT,"BASM"))
    = P_Result("TUR",cols,herdLevl,ExanteT,"Support");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e194"></a>
## p_ExpertSupprt (l. 1503-1505)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/trust_level_rule.py`, `p_ExpertSupprt_trustlevl_rule`: p_ExpertSupprt(country, ., ., ., "trustlevl") of the countries' rules: the rule's trust level, a constant or p_trustNat plus a few.

```gams
p_ExpertSupprt("TUR",cols,herdLevl,exanteT,"trustlevl")
                           $   (p_ExpertSupprt("TUR",cols,herdLevl,exanteT,"Absolute") $ P_T_ActAgg(COLS,"SHGT"))
    = p_trustNat;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e195"></a>
## p_ExpertSupprt (l. 1538-1542)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_dairy_PercentChange_removed`: p_ExpertSupprt(NUTS0_and_2, expertdairy_map, exanteT, "PercentChange") with an Absolute (up to 2020; after 2020 in absDairyRunr): removed.

```gams
p_ExpertSupprt(NUTS0_and_2,S_ColsEst,S_RowsEst,exanteT,"PercentChange")
        $ ( p_ExpertSupprt(NUTS0_and_2,S_ColsEst,S_RowsEst,exanteT,"Absolute")
          $ expertdairy_map(S_ColsEst,S_RowsEst)
          $ (calyea(exanteT) le calyea("2020")))
    = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e196"></a>
## p_ExpertSupprt (l. 1545-1550)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_dairy_Absolute`: p_ExpertSupprt(NUTS0_and_2, expertdairy_map, exanteT, "Absolute") after 2020 in absDairyRunr: from the PercentChange.

```gams
p_ExpertSupprt(NUTS0_and_2,S_ColsEst,S_RowsEst,exanteT,"Absolute")
        $ ( p_ExpertSupprt(NUTS0_and_2,S_ColsEst,S_RowsEst,exanteT,"PercentChange")
          $ expertdairy_map(S_ColsEst,S_RowsEst) $ absDairyRunr(NUTS0_and_2)
          $ (calyea(exanteT) gt calyea("2020")))
    = (100 + p_ExpertSupprt(NUTS0_and_2,S_ColsEst,S_RowsEst,exanteT,"PercentChange"))/100
    * P_Result(NUTS0_and_2,S_ColsEst,S_RowsEst,ExanteT,"BASM");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e197"></a>
## p_ExpertSupprt (l. 1553-1557)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_dairy_PercentChange_removed`: p_ExpertSupprt(NUTS0_and_2, expertdairy_map, exanteT, "PercentChange") with an Absolute (up to 2020; after 2020 in absDairyRunr): removed.

```gams
p_ExpertSupprt(NUTS0_and_2,S_ColsEst,S_RowsEst,exanteT,"PercentChange")
        $ ( p_ExpertSupprt(NUTS0_and_2,S_ColsEst,S_RowsEst,exanteT,"Absolute")
          $ expertdairy_map(S_ColsEst,S_RowsEst) $ absDairyRunr(NUTS0_and_2)
          $ (calyea(exanteT) gt calyea("2020")))
    = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).

<a id="e198"></a>
## p_ExpertSupprt (l. 1560-1563)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/national_support/general.py`, `p_ExpertSupprt_dairy_absolute_removed`: p_ExpertSupprt(runr, expertdairy_map, EXANTET, "absolute") with a PercentChange: removed.

```gams
p_ExpertSupprt(runr,cols,rows,EXANTET,"absolute")
        $ ( p_ExpertSupprt(runr,cols,rows,EXANTET,"PercentChange")
          $ expertdairy_map(cols,rows) )
    = 0;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops in the caller (national_supports.supports).
