# supply/supply_model.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/supply/supply_model.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 139 quoted blocks, 93 of them equations; 75 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [557-578](#e1) | `REQSE_` | `capri_mod.supply.equations.prep_cal.REQSE_M` | ported |
| [561-570](#e2) | `REQSE_` | `capri_mod.supply.equations.supply_model.feeding.REQSE_supplements` | departure |
| [561-602](#e3) | `REQSE_` | `capri_mod.supply.equations.supply_model.feeding.REQSE_` | the module's |
| [580-600](#e4) | `REQSE_supplements` | `capri_mod.supply.equations.supply_model.feeding.REQSE_supplements` | departure |
| [606-633](#e5) | `SupplementPerc_` | `capri_mod.supply.equations.supply_model.feeding.SupplementPerc_` | departure |
| [606-633](#e6) | `SupplementPerc_` | `capri_mod.supply.equations.supply_model.feeding.SupplementPerc_member` | ported |
| [690-705](#e7) | `NutContFeed_` | `capri_mod.supply.equations.supply_model.feeding.NutContFeed_` | ported |
| [749-755](#e8) | `FeedAggrShare_` | `capri_mod.supply.equations.supply_model.feeding.FeedAggrShare_` | ported |
| [789-803](#e9) | `FEDUSE_` | `capri_mod.supply.equations.supply_model.feeding.FEDUSE_` | the module's |
| [789-803](#e10) | `FEDUSE_` | `capri_mod.supply.equations.supply_model.markets.SUPBAL_straw_rhs` | the module's |
| [805-811](#e11) | `FEDUSEA_` | `capri_mod.supply.equations.supply_model.feeding.FEDUSEA_` | ported |
| [813-819](#e12) | `FEDUSES_` | `capri_mod.supply.equations.supply_model.feeding.FEDUSES_` | ported |
| [821-827](#e13) | `FEDAGGR_` | `capri_mod.supply.equations.supply_model.feeding.FEDAGGR_` | ported |
| [870-882](#e14) | `fertDistExcr_` | `capri_mod.supply.equations.supply_model.nutrients.fertDistExcr_` | the module's |
| [927-947](#e15) | `ManureNPK_` | `capri_mod.supply.equations.supply_model.nutrients.ManureNPK_trade` | the module's |
| [954-970](#e16) | `manExportOrAppl_` | `capri_mod.supply.equations.supply_model.nutrients.manExportOrAppl_kept` | the module's |
| [1041-1080](#e17) | `fertDistCres_` | `capri_mod.supply.equations.supply_model.nutrients.fertDistCres_` | the module's |
| [1085-1091](#e18) | `fertDistMine_` | `capri_mod.supply.equations.supply_model.nutrients.fertDistMine_` | the module's |
| [1095-1212](#e19) | `NUTNED_` | `capri_mod.supply.equations.supply_model.nutrients.NUTNED_` | the module's |
| [1097-1122](#e20) | `SUM` | `capri_mod.supply.equations.supply_model.nutrients.NUTNED_needYieldFactor` | the module's |
| [1100-1124](#e21) | `NUTNED_LegSh_needShare` | `capri_mod.supply.equations.leg_share.NUTNED_LegSh_needShare` | ported |
| [1305-1317](#e22) | `e_EXCRET` | `capri_mod.supply.equations.supply_model.n_surplus.e_EXCRET` | ported |
| [1322-1343](#e23) | `e_GASRUNANI` | `capri_mod.supply.equations.supply_model.n_surplus.e_GASRUNANI` | departure |
| [1381-1389](#e24) | `e_ATMOSD` | `capri_mod.supply.equations.supply_model.n_surplus.e_ATMOSD` | ported |
| [1393-1414](#e25) | `e_CRESID` | `capri_mod.supply.equations.supply_model.n_surplus.e_CRESID` | departure |
| [1400-1413](#e26) | `SURTOT_pestTerms` | `capri_mod.supply.equations.supply_model.pesticides.SURTOT_pestTerms` | departure |
| [1417-1434](#e27) | `e_EXPPRD` | `capri_mod.supply.equations.supply_model.n_surplus.e_EXPPRD` | departure |
| [1424-1433](#e28) | `SURTOT_pestTerms` | `capri_mod.supply.equations.supply_model.pesticides.SURTOT_pestTerms` | departure |
| [1438-1461](#e29) | `e_BIOFIX` | `capri_mod.supply.equations.supply_model.n_surplus.e_BIOFIX` | departure |
| [1446-1460](#e30) | `SURTOT_pestTerms` | `capri_mod.supply.equations.supply_model.pesticides.SURTOT_pestTerms` | departure |
| [1463-1475](#e31) | `e_SURTOTHa` | `capri_mod.supply.equations.supply_model.n_surplus.SURTOT_idlHis` | ported |
| [1527-1531](#e32) | `e_normalizeFertDist` | `capri_mod.supply.equations.supply_model.inner_fert.(module)` | the module's |
| [1535-1553](#e33) | `e_fertDistPartial` | `capri_mod.supply.equations.supply_model.inner_fert.e_focFertDist_term` | the module's |
| [1571-1577](#e34) | `e_fertDistReguMax` | `capri_mod.supply.equations.supply_model.inner_fert.e_fertDistReguMax` | the module's |
| [1580-1598](#e35) | `e_fertDistPartialRegu` | `capri_mod.supply.equations.supply_model.inner_fert.e_fertDistPartialRegu_upper` | the module's |
| [1605-1641](#e36) | `e_focFertDist` | `capri_mod.supply.equations.supply_model.inner_fert.e_focFertDist_term` | the module's |
| [1789-1819](#e37) | `nminInputSh_` | `capri_mod.supply.equations.supply_model.n_surplus.nminInputSh_` | departure |
| [1821-1851](#e38) | `nmanInputSh_` | `capri_mod.supply.equations.supply_model.n_surplus.nmanInputSh_` | departure |
| [1885-1892](#e39) | `sumEntl_` | `capri_mod.supply.equations.supply_model.premiums.overShotEntl_` | departure |
| [1902-1904](#e40) | `permGrasGreening_` | `capri_mod.supply.equations.supply_model.land.permGrasGreening_land` | departure |
| [1902-1904](#e41) | `permGrasGreening_` | `capri_mod.supply.equations.supply_model.premiums.permGrasGreening_` | departure |
| [1937-1973](#e42) | `ecoSetAside_` | `capri_mod.supply.equations.supply_model.premiums.ecoSetAside_catc` | ported |
| [1979-1992](#e43) | `winterCover_` | `capri_mod.supply.equations.supply_model.premiums.winterCover_` | departure |
| [2005-2010](#e44) | `catcMiti_` | `capri_mod.supply.equations.supply_model.premiums.catcMiti_` | ported |
| [2284-2295](#e45) | `idleHisto_` | `capri_mod.supply.equations.supply_model.set_aside.idleHisto_` | departure |
| [2315-2321](#e46) | `e_setaLandscape` | `capri_mod.supply.equations.supply_model.set_aside.e_setaLandscape` | departure |
| [2324-2345](#e47) | `LscpFeatArea_` | `capri_mod.supply.equations.supply_model.mitigation.LscpFeatArea_` | departure |
| [2381-2385](#e48) | `LandBalNoSlak_` | `capri_mod.supply.equations.supply_model.land.LandBalNoSlak_` | ported |
| [2422-2425](#e49) | `e_artoBal` | `capri_mod.supply.equations.supply_model.land.e_artoBal` | departure |
| [2430-2432](#e50) | `e_landTypes_to_LUclass` | `capri_mod.supply.equations.supply_model.land.e_landTypes_to_LUclass` | departure |
| [2438-2441](#e51) | `e_luClassFinal` | `capri_mod.supply.equations.supply_model.land.e_luClassFinal` | ported |
| [2446-2450](#e52) | `e_luClassInitial` | `capri_mod.supply.equations.supply_model.land.e_luClassInitial` | departure |
| [2454-2460](#e53) | `e_FocLUC` | `capri_mod.supply.equations.supply_model.land.e_FocLUC` | departure |
| [2656-2662](#e54) | `LANDSHARE_` | `capri_mod.supply.equations.supply_model.lulucf.LANDSHARE_` | departure |
| [2670-2687](#e55) | `bioMassPerHa_` | `capri_mod.supply.equations.supply_model.lulucf.bioMassPerHa_` | ported |
| [2717-2721](#e56) | `GWPCO2BIO_` | `capri_mod.supply.equations.supply_model.lulucf.GWPCO2BIO_` | ported |
| [2724-2744](#e57) | `GWPCO2BIOlucpos_` | `capri_mod.supply.equations.supply_model.lulucf.GWPCO2BIOlucpos_` | ported |
| [2755-2761](#e58) | `socGrslnd_` | `capri_mod.supply.equations.supply_model.lulucf.socGrslnd_` | ported |
| [2764-2777](#e59) | `SOCFactor_` | `capri_mod.supply.equations.supply_model.lulucf.SOCFactor_` | ported |
| [2854-2859](#e60) | `GWPCO2SOI_` | `capri_mod.supply.equations.supply_model.lulucf.GWPCO2SOI_` | ported |
| [2861-2923](#e61) | `GWPCO2SOIlucpos_` | `capri_mod.supply.equations.supply_model.lulucf.GWPCO2SOIlucpos_` | ported |
| [2927-2929](#e62) | `GWPN2OSOI_` | `capri_mod.supply.equations.supply_model.lulucf.GWPN2OSOI_` | ported |
| [2934-2940](#e63) | `GWPCO2BUR_` | `capri_mod.supply.equations.supply_model.lulucf.GWPCO2BUR_` | ported |
| [2943-2949](#e64) | `GWPCH4BUR_` | `capri_mod.supply.equations.supply_model.lulucf.GWPCH4BUR_` | ported |
| [2952-2958](#e65) | `GWPN2OBUR_` | `capri_mod.supply.equations.supply_model.lulucf.GWPN2OBUR_` | ported |
| [2965-2976](#e66) | `GWPCO2HIS_` | `capri_mod.supply.equations.supply_model.lulucf.GWPCO2HIS_` | ported |
| [3004-3015](#e67) | `GWPCH4HIS_` | `capri_mod.supply.equations.supply_model.lulucf.GWPCH4HIS_` | ported |
| [3074-3076](#e68) | `GWPCH4ENT_` | `capri_mod.supply.equations.supply_model.methane.GWPCH4ENT_` | the module's |
| [3078-3092](#e69) | `GWPCH4ENTaact_` | `capri_mod.supply.equations.supply_model.methane.GWPCH4ENTaact_` | the module's |
| [3134-3136](#e70) | `GWPCH4MAN_` | `capri_mod.supply.equations.supply_model.methane.GWPCH4MAN_` | the module's |
| [3161-3169](#e71) | `GWPCH4RIC_` | `capri_mod.supply.equations.supply_model.methane.GWPCH4RIC_` | departure |
| [3192-3196](#e72) | `GRAZN_` | `capri_mod.supply.equations.supply_model.n_flow.GRAZN_` | the module's: none |
| [3200-3218](#e73) | `HOUSN_` | `capri_mod.supply.equations.supply_model.n_flow.HOUSN_` | the module's: none |
| [3222-3242](#e74) | `STORN_` | `capri_mod.supply.equations.supply_model.n_flow.STORN_` | the module's: none |
| [3246-3261](#e75) | `RUNHOUSN_` | `capri_mod.supply.equations.supply_model.n_flow.RUNHOUSN_` | the module's: none |
| [3266-3290](#e76) | `RUNSURFN_` | `capri_mod.supply.equations.supply_model.n_flow.RUNSURFN_` | the module's: none |
| [3289-3290](#e77) | `RUNSURFN_buffFactor` | `capri_mod.supply.equations.supply_model.n_flow.RUNSURFN_buffFactor` | ported |
| [3295-3327](#e78) | `APPLN_` | `capri_mod.supply.equations.supply_model.n_flow.APPLN_` | the module's: none |
| [3331-3333](#e79) | `RUNTOTN_` | `capri_mod.supply.equations.supply_model.n_flow.RUNTOTN_` | the module's: none |
| [3335-3350](#e80) | `RUNTOTNETF_` | `capri_mod.supply.equations.supply_model.n_flow.RUNTOTNETF_` | the module's: none |
| [3348-3350](#e81) | `RUNTOTNETF_buffFactor` | `capri_mod.supply.equations.supply_model.n_flow.RUNTOTNETF_buffFactor` | ported |
| [3354-3359](#e82) | `GASRUNTOTN_` | `capri_mod.supply.equations.supply_model.n_flow.GASRUNTOTN_` | the module's: none |
| [3361-3363](#e83) | `GASRUNTOTNETF_` | `capri_mod.supply.equations.supply_model.n_flow.GASRUNTOTNETF_` | the module's: none |
| [3368-3394](#e84) | `GASTOTNETF_` | `capri_mod.supply.equations.supply_model.n_flow.GASTOTNETF_` | the module's: none |
| [3399-3425](#e85) | `LEACHN_` | `capri_mod.supply.equations.supply_model.n_flow.LEACHN_` | the module's: none |
| [3427-3442](#e86) | `AMMOAGG_` | `capri_mod.supply.equations.supply_model.n_flow.AMMOAGG_` | the module's: none |
| [3459-3472](#e87) | `NH3MAN_` | `capri_mod.supply.equations.supply_model.air_water.NH3MAN_` | the module's |
| [3510-3514](#e88) | `NH3TOT_` | `capri_mod.supply.equations.supply_model.air_water.NH3TOT_` | the module's |
| [3526-3539](#e89) | `NOXMAN_` | `capri_mod.supply.equations.supply_model.air_water.NOXMAN_` | departure |
| [3577-3581](#e90) | `NOXTOT_` | `capri_mod.supply.equations.supply_model.air_water.NOXTOT_` | ported |
| [3592-3596](#e91) | `NO3LEA_` | `capri_mod.supply.equations.supply_model.air_water.NO3LEA_` | the module's |
| [3600-3609](#e92) | `NO3RUN_` | `capri_mod.supply.equations.supply_model.air_water.NO3RUN_` | the module's |
| [3646-3660](#e93) | `GWPN2OMAN_` | `capri_mod.supply.equations.supply_model.n2o.GWPN2OMAN_` | the module's |
| [3704-3713](#e94) | `GWPN2OSYN_` | `capri_mod.supply.equations.supply_model.n2o.GWPN2OSYN_` | the module's |
| [3718-3740](#e95) | `GWPN2OCRO_` | `capri_mod.supply.equations.supply_model.n2o.GWPN2OCRO_` | the module's |
| [3718-3741](#e96) | `GWPN2OCRO_` | `capri_mod.supply.equations.supply_model.objective.LINEAR_carbonTax_pestYield` | departure |
| [3743-3761](#e97) | `GWPN2OFIX_` | `capri_mod.supply.equations.supply_model.n2o.GWPN2OFIX_` | departure |
| [3776-3793](#e98) | `GWPN2OAMM_` | `capri_mod.supply.equations.supply_model.n2o.GWPN2OAMM_` | the module's |
| [3798-3815](#e99) | `GWPN2OHIS_` | `capri_mod.supply.equations.supply_model.n2o.GWPN2OHIS_` | the module's |
| [3819-3917](#e100) | `GWPN2OLEA_` | `capri_mod.supply.equations.supply_model.n2o.GWPN2OLEA_` | the module's |
| [3881-3907](#e101) | `LINEAR_carbonTax_pestYield` | `capri_mod.supply.equations.supply_model.objective.LINEAR_carbonTax_pestYield` | departure |
| [3920-3941](#e102) | `GWPN2O_` | `capri_mod.supply.equations.supply_model.n2o.GWPN2OFIX_` | departure |
| [3958-3963](#e103) | `GWPCO2LIM_` | `capri_mod.supply.equations.supply_model.gwp.GWPCO2LIM_` | the module's |
| [3967-3973](#e104) | `GWPCO2UREA_` | `capri_mod.supply.equations.supply_model.gwp.GWPCO2UREA_` | the module's |
| [3980-3985](#e105) | `GWPTOT_` | `capri_mod.supply.equations.supply_model.gwp.GWPTOT_` | the module's |
| [4000-4009](#e106) | `GWPLUC_` | `capri_mod.supply.equations.supply_model.lulucf.GWPLUC_` | ported |
| [4029-4082](#e107) | `GWPCO2SEQ_` | `capri_mod.supply.equations.supply_model.lulucf.GWPCO2SEQ_` | ported |
| [4116-4124](#e108) | `TotMit_` | `capri_mod.supply.equations.supply_model.mitigation.TotMit_` | ported |
| [4138-4145](#e109) | `Tot_MitFert_` | `capri_mod.supply.equations.supply_model.mitigation.Tot_MitFert_` | ported |
| [4226-4230](#e110) | `buffer_` | `capri_mod.supply.equations.supply_model.mitigation.buffer_` | ported |
| [4250-4259](#e111) | `LscpFeatWood_` | `capri_mod.supply.equations.supply_model.mitigation.LscpFeatWood_` | ported |
| [4254-4255](#e112) | `sum` | `capri_mod.supply.equations.supply_model.mitigation.LscpFeat_buffArea` | ported |
| [4261-4270](#e113) | `LscpFeatGrsy_` | `capri_mod.supply.equations.supply_model.mitigation.LscpFeatGrsy_` | ported |
| [4272-4280](#e114) | `LscpFeatAll_` | `capri_mod.supply.equations.supply_model.mitigation.LscpFeatAll_` | ported |
| [4354-4385](#e115) | `yldPestFac_` | `capri_mod.supply.equations.pesti_test.yldPestFac_` | departure |
| [4376-4385](#e116) | `damage_share` | `capri_mod.supply.equations.pesti_test.damage_share` | ported |
| [4389-4398](#e117) | `pestiUse_` | `capri_mod.supply.equations.supply_model.pesticides.pestiUse_` | ported |
| [4402-4408](#e118) | `pestiTot_` | `capri_mod.supply.equations.supply_model.pesticides.pestiTot_` | ported |
| [4478-4480](#e119) | `e_synNMax` | `capri_mod.supply.equations.supply_model.fert_limits.e_synNMax` | ported |
| [4551-4611](#e120) | `SUPBAL_` | `capri_mod.supply.equations.supply_model.markets.SUPBAL_fodder` | the module's |
| [4585-4595](#e121) | `SUM` | `capri_mod.supply.equations.supply_model.markets.SUPBAL_split_outputs` | departure |
| [4586-4594](#e122) | `v_actLevl` | `capri_mod.supply.equations.supply_model.pesticides.yldPestFac_term` | ported |
| [4635-4643](#e123) | `LINEAR_` | `capri_mod.supply.equations.supply_model.objective.LINEAR_netPutQuant` | the module's |
| [4635-4643](#e124) | `LINEAR_` | `capri_mod.supply.equations.supply_model.objective.LINEAR_netRevenue` | departure |
| [4686-4692](#e125) | `LINEAR_carbonTaxNITF` | `capri_mod.supply.equations.supply_model.objective.LINEAR_carbonTaxNITF` | the module's |
| [4712-4723](#e126) | `LINEAR_carbonTax_pestYield` | `capri_mod.supply.equations.supply_model.objective.LINEAR_carbonTax_pestYield` | departure |
| [4717-4724](#e127) | `LINEAR_carbonTax_ammOptions` | `capri_mod.supply.equations.supply_model.objective.LINEAR_carbonTax_ammOptions` | the module's |
| [4773-4806](#e128) | `OBJEQF_` | `capri_mod.supply.equations.supply_model.objective.OBJEQF_` | departure |
| [4830-4841](#e129) | `LandMarket_` | `capri_mod.supply.equations.supply_model.land.LandMarket_quad` | departure |
| [4876-4889](#e130) | `QUADRF_` | `capri_mod.supply.equations.supply_model.objective.QUADRF_` | departure |
| [4984-5116](#e131) | `GHG_Mit_Cost_` | `capri_mod.supply.equations.supply_model.mitigation.GHG_Mit_Cost_targFertMan` | departure |
| [5035-5044](#e132) | `v_actLevl` | `capri_mod.supply.equations.supply_model.mitigation.GHG_Mit_Cost_herd` | departure |
| [5053-5056](#e133) | `GHG_Mit_Cost_catc` | `capri_mod.supply.equations.supply_model.mitigation.GHG_Mit_Cost_catc` | ported |
| [5058-5059](#e134) | `GHG_Mit_Cost_legSh` | `capri_mod.supply.equations.supply_model.mitigation.GHG_Mit_Cost_legSh` | ported |
| [5063](#e135) | `GHG_Mit_Cost_ureaSubst` | `capri_mod.supply.equations.supply_model.mitigation.GHG_Mit_Cost_ureaSubst` | ported |
| [5077-5080](#e136) | `GHG_Mit_Cost_till` | `capri_mod.supply.equations.supply_model.mitigation.GHG_Mit_Cost_till` | ported |
| [5103-5112](#e137) | `GHG_Mit_Cost_supplementSlack` | `capri_mod.supply.equations.supply_model.mitigation.GHG_Mit_Cost_supplementSlack` | ported |
| [5284-5354](#e138) | `QUADRA_` | `capri_mod.supply.equations.supply_model.objective.QUADRA_` | departure |
| [5284-5354](#e139) | `sum` | `capri_mod.supply.equations.supply_model.objective.QUADRA_cattle_members` | ported |

<a id="e1"></a>
## REQSE_ (l. 557-578)

CAPRI-MOD: `capri_mod/supply/equations/prep_cal.py`, `REQSE_M`: REQSE_.M(regions, MAACT, A, REQMSE) at the calibration point, per unit of the nutrient: with all feed coefficients fixed but the free ones (p_ordFeed), the requirements' duals are those that price each free feed at its cost (the feed PMP terms are set after this step, from v_feedInpCoeff.M: pmp_terms/define_const_pmp_param.gms l. 126-138). price: {feed: EUR per kg} of the free feeds (a marketable feed's price, a fodder's the dual of its balance); content: {nutrient: {feed: content per kg}} of the requirements present (ENNE, CRPR). Returns {nutrient: dual}, by least squares where the system is not square (an activity with one free feed or one requirement), else exact.

```gams
*
*        --- constraint that requirement of animals must be covered by feeding
*            equality restrictions (energy, protein)
*
     REQSE_(RUNR,MAACT,A,REQMSE %addtimedim%) $ (  p_animReq(RUNR,MAACT,A,REQMSE %addtimedim%) $ p_technFact(RUNR,MAACT,"LEVL",A) ) ..
*
*                                      --- animal requirements per activity level and day
         (v_animReq(RUNR,MAACT,A,REQMSE %addtimedim%)  $ p_trimFeed + p_animReq(RUNR,MAACT,A,REQMSE %addtimedim%) $ (Not p_trimFeed))

$iftheni.lnf6 %ghgAbatement%==on
*                                          -- considering a possible modification by mitigation option lowNFeed
             * (1 + v_Miti(RUNR,MAACT,"lowNFeed","N2OEXCR")*p_ghgMiti(RUNR,MAACT,"lowNFeed","othImpact","CRPR") $ SAMEAS(REQMSE,"CRPR"))
*                                          -- consider a reduction of energy need by option genet_eff:
             * (1 + v_Miti(RUNR,MAACT,"genet_eff","rumFedEff")*p_ghgMiti(RUNR,MAACT,"genet_eff","othImpact",REQMSE) )
*                                          -- consider a modification by mitigation option mlkYld
             * (1 + v_Miti(RUNR,MAACT,"genet_yld","mlkYld")*p_ghgMiti(RUNR,MAACT,"genet_yld","othImpact",REQMSE) $ PACT_TO_Y(MAACT,"COMI"))
$endif.lnf6
             * p_animProdDays(RUNR,MAACT,A %addtimedim%)
*                                      --- are covered by feeding of feedingstuff
            -  SUM(FEED $ p_maxFeedShare(RUNR,MAACT,A,FEED %addtimedim%),
                     v_feedInpCoeff(RUNR,MAACT,A,FEED %addtimedim%)
                        * SUM(R_RAGG(RUNR,MSACT),%data%(MSACT,REQMSE,FEED,%timedim%)))
```

In CAPRI-MOD's notation: lam = solve(C, p) with C[f, q] the contents and p the prices of the free feeds (two feeds, energy and protein: exact). Departures from CAPRI: none in the rule; the dry-matter rows (REQSN_, CAPRI's inequalities) are left out as CAPRI's calibration has them non-binding at the trimmed requirements (the model's ration widens a binding one by 1e-6, capri_mod/feed/ration.py).

Departures from CAPRI: none in the rule; the dry-matter rows (REQSN_, CAPRI's inequalities) are left out as CAPRI's calibration has them non-binding at the trimmed requirements (the model's ration widens a binding one by 1e-6, capri_mod/feed/ration.py).

<a id="e2"></a>
## REQSE_ (l. 561-570)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/feeding.py`, `REQSE_supplements`: REQSE_(r, MAACT, A, REQMSE)'s feed supplement terms (l. 580-600) for one CAPRI cattle activity (a member of the model animal, supply.supplements_per_member, register DEP-53), on REQSE_'s row in its per-head form scaled by the activity's requirement R (sup, from REQSE_: the feeds' supply / R - 1): sup - sum_o d_o v_o = 0, with v_o the activity's share of linseed or nitrate (CAPRI's v_Miti per MAACT, 0 <= v_o <= MaxShare) and d_o the supplement's supply of the nutrient at the full share over the requirement, negative (supplement_effects_members.csv d_ener_rel, d_crpr_rel; tools/build/build_supplement_effects.py: nitrate's protein DRMA x 0.0154 x ShrOfDM x 100 / CRPR, linseed's DRMA x ShrOfDM / TotFAT x the oil's ENNE or CRPR over the requirement, per head and day, the days cancelling).

```gams
     REQSE_(RUNR,MAACT,A,REQMSE %addtimedim%) $ (  p_animReq(RUNR,MAACT,A,REQMSE %addtimedim%) $ p_technFact(RUNR,MAACT,"LEVL",A) ) ..
*
*                                      --- animal requirements per activity level and day
         (v_animReq(RUNR,MAACT,A,REQMSE %addtimedim%)  $ p_trimFeed + p_animReq(RUNR,MAACT,A,REQMSE %addtimedim%) $ (Not p_trimFeed))

$iftheni.lnf6 %ghgAbatement%==on
*                                          -- considering a possible modification by mitigation option lowNFeed
             * (1 + v_Miti(RUNR,MAACT,"lowNFeed","N2OEXCR")*p_ghgMiti(RUNR,MAACT,"lowNFeed","othImpact","CRPR") $ SAMEAS(REQMSE,"CRPR"))
*                                          -- consider a reduction of energy need by option genet_eff:
             * (1 + v_Miti(RUNR,MAACT,"genet_eff","rumFedEff")*p_ghgMiti(RUNR,MAACT,"genet_eff","othImpact",REQMSE) )
```

Departures from CAPRI: the supplement's supply relative to CAPRI's requirement per day (p_animReq of the simulation year) is applied to the model's requirement R of the activity (its ration's in the regional NLP): the same relative change, as the per-animal columns' requirement changes; the low-N feed's and genet_eff's factors added, not multiplied (CAPRI: (1 + v_l p_l)(1 + v_g p_g)): the cross term v_l v_g p_l p_g is left out, at both options' maximum shares at most 2.3e-6 of the activity's protein requirement (lownfeed_effects_members.csv against genetics_effects_members.csv at ghgTechFEff 0.1, 1 December 2026).

<a id="e3"></a>
## REQSE_ (l. 561-602)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/feeding.py`, `REQSE_`: REQSE_(r, a, T, REQMSE) (l. 561-602) as the NLP's row, scaled by the requirement R per head: the flexible feeds' supply (sum_f u_f x content_f / R, the caller's sum), plus the fixed feeds' (their base amounts' supply / R), minus 1, = 0.

```gams
REQSE_(RUNR,MAACT,A,REQMSE %addtimedim%) $ (  p_animReq(RUNR,MAACT,A,REQMSE %addtimedim%) $ p_technFact(RUNR,MAACT,"LEVL",A) ) ..
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/feeding.py](#m-capri-mod-supply-equations-supply-model-feeding-py)).

<a id="e4"></a>
## REQSE_supplements (l. 580-600)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/feeding.py`, `REQSE_supplements`: REQSE_(r, MAACT, A, REQMSE)'s feed supplement terms (l. 580-600) for one CAPRI cattle activity (a member of the model animal, supply.supplements_per_member, register DEP-53), on REQSE_'s row in its per-head form scaled by the activity's requirement R (sup, from REQSE_: the feeds' supply / R - 1): sup - sum_o d_o v_o = 0, with v_o the activity's share of linseed or nitrate (CAPRI's v_Miti per MAACT, 0 <= v_o <= MaxShare) and d_o the supplement's supply of the nutrient at the full share over the requirement, negative (supplement_effects_members.csv d_ener_rel, d_crpr_rel; tools/build/build_supplement_effects.py: nitrate's protein DRMA x 0.0154 x ShrOfDM x 100 / CRPR, linseed's DRMA x ShrOfDM / TotFAT x the oil's ENNE or CRPR over the requirement, per head and day, the days cancelling).

```gams
$iftheni.Lin1 %ghgAbatement%==on
*          Protein saving through feed additive nitrates
           - p_animReq(RUNR,MAACT,A,"DRMA") * p_animProdDays(RUNR,MAACT,A)
                     * v_miti(RUNR,MAACT,"Nitr_tot","CH4ENT")*p_emisFeed(RUNR,MAACT,"T","Nitr_tot","CRPR")
                     $ (SAMEAS(REQMSE,"CRPR") $ (CATACT(MAACT)
                         $ sum(R_RAGG(RUNR,MSACT), mitiTech_map(MSACT,MAACT,"Nitr_tot","CH4ENT"))))


*          Nutrients from Lineseed
           - ( p_animReq(RUNR,MAACT,A,"DRMA") * p_animProdDays(RUNR,MAACT,A)
*          ... times maximum % of DM from line seed fat (=5%)
             * sum(R_RAGG(RUNR,MSACT) $ (CATACT(MAACT) $ mitiTech_map(MSACT,MAACT,"Line_tot","CH4ENT")),
               p_emisFeed(RUNR,MAACT,"T","Line_tot","ShrOfDM")
*          ... times actual use (0<=v_miti<=1) of this maximum capacity (=> gives actual intake of fat from line seed)
             * v_miti(RUNR,MAACT,"Line_tot","CH4ENT")
*          ... divided by fat content of line seed (=> gives actual intake of fresh matter from line seed)
             / p_emisFeed(RUNR,MAACT,"T","Line_tot","TotFAT")
*          ... times REQMSE-content (=> gives actual intake of REQMSE from line seed that has to be deducted)
             * p_emisFeed(RUNR,MAACT,"T","Line_tot",REQMSE)) ) $ (  p_emisFeed(RUNR,MAACT,"T","Line_tot","TotFAT")
                                                                  $ p_emisFeed(RUNR,MAACT,"T","Line_tot",REQMSE) )
$endif.Lin1
```

Departures from CAPRI: the supplement's supply relative to CAPRI's requirement per day (p_animReq of the simulation year) is applied to the model's requirement R of the activity (its ration's in the regional NLP): the same relative change, as the per-animal columns' requirement changes; the low-N feed's and genet_eff's factors added, not multiplied (CAPRI: (1 + v_l p_l)(1 + v_g p_g)): the cross term v_l v_g p_l p_g is left out, at both options' maximum shares at most 2.3e-6 of the activity's protein requirement (lownfeed_effects_members.csv against genetics_effects_members.csv at ghgTechFEff 0.1, 1 December 2026).

<a id="e5"></a>
## SupplementPerc_ (l. 606-633)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/feeding.py`, `SupplementPerc_`: SupplementPerc_(r, a, Line_tot) (l. 608-633) as the NLP's row, in the total form: CAPRI's row (the ration's fat as a share of the dry-matter intake = v_supplementPerc + v_supplementSlack) times the herd over its base level, so that the share of linseed v = z / X enters as the heads adopting z, = 0.

```gams
*        --- for the mitigation technology of feeding additional lipids from Linseed (OFLA) the maximum
*            of total fat must be below 5% of DM intake
     SupplementPerc_(RUNR,MAACT,SupplTechTot)
                              $ (CATACT(MAACT)
                              $ (p_animReq(RUNR,MAACT,"T","DRMA")*p_animProdDays(RUNR,MAACT,"T"))
                              $ p_technFact(RUNR,MAACT,"LEVL","T")
                              $ (sameas(SupplTechTot,"line_tot"))
                              $ sum((R_RAGG(RUNR,MSACT)), mitiTech_map(MSACT,MAACT,SupplTechTot,"CH4ENT")))..

*     fat in the feed bulks
          [ SUM(FEED $ (sameas(SupplTechTot,"Line_tot") $ p_maxFeedShare(RUNR,MAACT,"T",FEED)),
                v_feedInpCoeff(RUNR,MAACT,"T",FEED)
                  * sum(R_RAGG(RUNR,MSACT),p_emisFeed(RUNR,MAACT,"T",FEED,"TotFAT")))

*     fat in the feed additive lineseed added
          + p_animReq(RUNR,MAACT,"T","DRMA") * p_animProdDays(RUNR,MAACT,"T")
*           ... from max capacity
          * sum(R_RAGG(RUNR,MSACT),p_emisFeed(RUNR,MAACT,"T",SupplTechTot,"ShrOfDM"))
*          ... times actual use of this capacity (=> gives actual intake of fat from line seed)
          * v_miti(RUNR,MAACT,SupplTechTot,"CH4ENT")]

*     as a share of DM intake
      / [p_animReq(RUNR,MAACT,"T","DRMA") * p_animProdDays(RUNR,MAACT,"T")]

             =E=

*                                                 Slack = excess beyond 5% (heavily penalised)
      v_supplementPerc(RUNR,MAACT,SupplTechTot) + v_supplementSlack(RUNR,MAACT,SupplTechTot);
```

Departures from CAPRI: D is the model's dry-matter intake per head of supplement_effects.csv (tools/build/ build_supplement_effects.py: breeding.gms's estimate DRMN + (|DRMX| - DRMN) / 4, the basis of the linseed column's dosage and cost), at the run's requirements; the model's animals each carry one row where CAPRI has one per activity (DCOW for DCOL and DCOH, ...), with the feed bulks' fat of its activities (they differ only by the grazing share, which its activities share).

<a id="e6"></a>
## SupplementPerc_ (l. 606-633)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/feeding.py`, `SupplementPerc_member`: SupplementPerc_(r, MAACT, Line_tot) (l. 606-633) for one CAPRI cattle activity (a member of the model animal, supply.supplements_per_member, register DEP-53), in CAPRI's own per-head form: the ration's fat (the feed bulks' fat per head plus linseed's, D ShrOfDM v) as a share of the dry-matter intake D, minus the percentage and its slack, = 0 (the per-animal row, SupplementPerc_, takes the total form because its share is a column of heads adopting).

```gams
*        --- for the mitigation technology of feeding additional lipids from Linseed (OFLA) the maximum
*            of total fat must be below 5% of DM intake
     SupplementPerc_(RUNR,MAACT,SupplTechTot)
                              $ (CATACT(MAACT)
                              $ (p_animReq(RUNR,MAACT,"T","DRMA")*p_animProdDays(RUNR,MAACT,"T"))
                              $ p_technFact(RUNR,MAACT,"LEVL","T")
                              $ (sameas(SupplTechTot,"line_tot"))
                              $ sum((R_RAGG(RUNR,MSACT)), mitiTech_map(MSACT,MAACT,SupplTechTot,"CH4ENT")))..

*     fat in the feed bulks
          [ SUM(FEED $ (sameas(SupplTechTot,"Line_tot") $ p_maxFeedShare(RUNR,MAACT,"T",FEED)),
                v_feedInpCoeff(RUNR,MAACT,"T",FEED)
                  * sum(R_RAGG(RUNR,MSACT),p_emisFeed(RUNR,MAACT,"T",FEED,"TotFAT")))

*     fat in the feed additive lineseed added
          + p_animReq(RUNR,MAACT,"T","DRMA") * p_animProdDays(RUNR,MAACT,"T")
*           ... from max capacity
          * sum(R_RAGG(RUNR,MSACT),p_emisFeed(RUNR,MAACT,"T",SupplTechTot,"ShrOfDM"))
*          ... times actual use of this capacity (=> gives actual intake of fat from line seed)
          * v_miti(RUNR,MAACT,SupplTechTot,"CH4ENT")]

*     as a share of DM intake
      / [p_animReq(RUNR,MAACT,"T","DRMA") * p_animProdDays(RUNR,MAACT,"T")]

             =E=

*                                                 Slack = excess beyond 5% (heavily penalised)
      v_supplementPerc(RUNR,MAACT,SupplTechTot) + v_supplementSlack(RUNR,MAACT,SupplTechTot);
```

Departures from CAPRI: none in the row (D x sh v / D = sh v).

<a id="e7"></a>
## NutContFeed_ (l. 690-705)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/feeding.py`, `NutContFeed_`: NutContFeed_(r, a, A, REQMSE, FeedAggr) (l. 693-705): the aggregate's content of the requirement per kg dry matter, v_NutContFeed = nut / (drma + 0.0001), with nut the SUM over the aggregate's feeds of v_feedInpCoeff x the member state's content of the requirement and drma the same with its dry matter (the caller's sums), as v_NutContFeed - nut / (drma + 0.0001) = 0.

```gams
*
*   --- nutrition content in total feed of animal category (energy and protein per kg dry matter: for calibration)
*
     NutContFeed_(RUNR,MAACT,A,REQMSE,FeedAggr %addtimedim%) $ (   p_NutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MIN" %addtimedim%)
                                                  or  p_NutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MAX" %addtimedim%)
                                                  or  p_nutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr,"MEAN" %addtimedim%)) ..
*
     v_NutContFeed(RUNR,MAACT,A,REQMSE,FeedAggr %addtimedim%) =E=
*           nutrition in feed diveded by dry matter of feed
            SUM((Feed_FeedAggr(FEED,FeedAggr)),
                     v_feedInpCoeff(RUNR,MAACT,A,FEED  %addtimedim%)
                         * SUM(R_RAGG(RUNR,MSACT),%data%(MSACT,REQMSE,FEED,%timedim%)))

            / (SUM((Feed_FeedAggr(FEED,FeedAggr)),
                     v_feedInpCoeff(RUNR,MAACT,A,FEED  %addtimedim%)
                         * SUM(R_RAGG(RUNR,MSACT),%data%(MSACT,"DRMA",FEED,%timedim%))) + 0.0001);
```

Departures from CAPRI: none.

<a id="e8"></a>
## FeedAggrShare_ (l. 749-755)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/feeding.py`, `FeedAggrShare_`: FeedAggrShare_(r, a, A, FeedAggr) (l. 751-755): the aggregate's share of the dry matter intake (both v_feedInpCoeff of the aggregates, in dry matter by FEDAGGR_), as v_feedInpCoeff(FeedAggr) / (v_feedInpCoeff( "FeedTotal") + 1E-12) - v_FeedAggrShare = 0.

```gams
*        --- calculate share of concentrate and roughage (for calibration)
*
     FeedAggrShare_(RUNR,MAACT,A,FeedAggr %addtimedim%) $ (  p_animReq(RUNR,MAACT,A,"DRMA" %addtimedim%)) ..
*
              v_feedInpCoeff(RUNR,MAACT,A,FeedAggr %addtimedim%) / (v_feedInpCoeff(RUNR,MAACT,A,"FeedTotal" %addtimedim%) + 1E-12)

                                 =E= v_FeedAggrShare(RUNR,MAACT,A,FeedAggr %addtimedim%) ;
```

Departures from CAPRI: none.

<a id="e9"></a>
## FEDUSE_ (l. 789-803)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/feeding.py`, `FEDUSE_`: FEDUSE_(r, FEED) (l. 789-803), each animal's and feed's term: v_feedInpCoeff x v_actLevl (kg per head x 1000 head = t); the non-tradable fodder's balances take each term / 1000 (CAPRI's v_feedQuantReg in 1000 t, substituted into SUPBAL_). CAPRI's straw and COMF losses (v_lossQuant) are not in the model's sum.

```gams
FEDUSE_(RUNR,FEED %addtimedim%) $ ( v_feedQuantReg.LO(RUNR,FEED %addtimedim%) ne v_feedQuantReg.UP(RUNR,FEED %addtimedim%) ) ..
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/feeding.py](#m-capri-mod-supply-equations-supply-model-feeding-py)).

<a id="e10"></a>
## FEDUSE_ (l. 789-803)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/markets.py`, `SUPBAL_straw_rhs`: The straw balance's right-hand side (SUPBAL_ for STRA with FEDUSE_'s straw losses, KNOWN_ISSUES K211): CAPRI's, 0 (fed straw - usable straw <= -p_exoDemand(DEMD, STRA), which CAPRI sets for MAIF only), with the losses v_lossQuant(STRA) as the slack between 0 and infinity; where the model's base rations feed more straw than the region's usable straw at the base levels, the base gap (row_base @ x0) instead, so the base point stays feasible (a guard, not in CAPRI: CAPRI's data hold FEDM <= GROF - 0.9 LOSF); + 1e-9 x the row's scale (a tolerance; not in CAPRI).

```gams
   FEDUSE_(RUNR,FEED %addtimedim%) $ ( v_feedQuantReg.LO(RUNR,FEED %addtimedim%) ne v_feedQuantReg.UP(RUNR,FEED %addtimedim%) ) ..
*
*    ---  add up feed use over animals and alternatives (endogenous input coefficient in kg times
*         herd size in 1000 animals), scaling to define feed use in 1000 t
*
     SUM( (MAACT,A) $ p_maxFeedShare(RUNR,MAACT,A,FEED %addtimedim%),
*
         v_feedInpCoeff(RUNR,MAACT,A,FEED %addtimedim%)*v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%) ) / 1000.
*
*     --- permit some variation of straw v_lossQuant
*
                      + v_lossQuant(RUNR,"STRA" %addtimedim%) $ SAMEAS(FEED,"FSTR")
                      + v_lossQuant(RUNR,"COMF" %addtimedim%) $ SAMEAS(FEED,"FCOM")
*
                  =E= v_feedQuantReg(RUNR,FEED %addtimedim%);
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/markets.py](#m-capri-mod-supply-equations-supply-model-markets-py)).

<a id="e11"></a>
## FEDUSEA_ (l. 805-811)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/feeding.py`, `FEDUSEA_`: FEDUSEA_(RUNAGG, a, A, FEED) (l. 807-811): the units' feed use of the animal (the caller's SUM over RUNR with a maximum share of v_feedInpCoeff x v_actLevl) equals the aggregate's, as use_units minus the aggregate's coefficient times its herd = 0.

```gams
* ---------- recover average coefficient (needed in calibration step) ------------------------
*                                                                                                 $ (v_feedInpCoeff.UP(RUNAGG,MAACT,A,FEED) NE 0)   $ capreg
    FEDUSEA_(RUNAGG,MAACT,A,FEED %addtimedim%) $ (p_maxFeedShare(RUNAGG,MAACT,A,FEED %addtimedim%)
                                     $ (SUM(RUNR, 1.) NE 1.)  $ ((not FODDI(FEED)) or (SAMEAS(FEED,"FSTR")) )) ..
*
      SUM( RUNR $ p_maxFeedShare(RUNR,MAACT,A,FEED %addtimedim%), v_feedInpCoeff(RUNR,MAACT,A,FEED %addtimedim%)*v_actLevl%over_time%(RUNR,MAACT,A %addtimedim%))
         =E= v_feedInpCoeff(RUNAGG,MAACT,A,FEED %addtimedim%)*v_actLevl%over_time%(RUNAGG,MAACT,A %addtimedim%);
```

Departures from CAPRI: none.

<a id="e12"></a>
## FEDUSES_ (l. 813-819)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/feeding.py`, `FEDUSES_`: FEDUSES_(r, FEED) (l. 815-819): the regional feed use fixed at the given quantity, as v_feedQuantReg - p_feedQuant = 0.

```gams
* ---------- fix sectoral feed use or use of non-tradeable feed (needed in calibration step) --
*
    FEDUSES_(RUNR,FEED %addtimedim%) $  (p_feedQuant(RUNR,FEED %addtimedim%) GT 1.E-6)..
*
      v_feedQuantReg(RUNR,FEED %addtimedim%)

    =E= p_feedQuant(RUNR,FEED %addtimedim%);
```

Departures from CAPRI: none.

<a id="e13"></a>
## FEDAGGR_ (l. 821-827)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/feeding.py`, `FEDAGGR_`: FEDAGGR_(r, a, A, FeedAggr) (l. 823-827): the aggregate's coefficient is its feeds' dry matter (the caller's SUM over the aggregate's feeds of v_feedInpCoeff x the member state's DRMA), as v_feedInpCoeff(FeedAggr) - drma = 0.

```gams
* ---------- aggregate to roughage, concentrate feed, etc (in DRMA, needed in calibration step) ------------------------
*
    FEDAGGR_(RUNR,MAACT,A,FeedAggr %addtimedim%) $ p_technFact(RUNR,MAACT,"LEVL",A) ..
*
      v_feedInpCoeff(RUNR,MAACT,A,FeedAggr %addtimedim%)
        =E= SUM(Feed_FeedAggr(Feed,FeedAggr), v_feedInpCoeff(RUNR,MAACT,A,FEED %addtimedim%)
                                            * SUM(R_RAGG(RUNR,MSACT),%data%(MSACT,"DRMA",FEED,%timedim%)));
```

Departures from CAPRI: none.

<a id="e14"></a>
## fertDistExcr_ (l. 870-882)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/nutrients.py`, `fertDistExcr_`: fertDistExcr_ (l. 870-882) as a scaled row, = 0: the manure flows over the groups equal ManureNPK_'s pool.

```gams
fertDistExcr_(RUNR,FNUT)  ..

    SUM(NGRP $ SUM((CACT_TO_NGRP(MCACT,NGRP),A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ %data%(RUNR,MCACT,"levl","Y")), 1),
        v_fertDist(RUNR,NGRP,FNUT,"Excr"))

      =E=
      v_ManureNPK(RUNR,FNUT) $ SUM( (MAACT) $ p_technFact(RUNR,MAACT,"LEVL","T"),1) * 1000;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/nutrients.py](#m-capri-mod-supply-equations-supply-model-nutrients-py)).

<a id="e15"></a>
## ManureNPK_ (l. 927-947)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/nutrients.py`, `ManureNPK_trade`: ManureNPK_'s manure trade term at the calibration point (v_manureImports - v_manureExports at CAPRI's base, a level of the region; K167): added to the pool.

```gams
ManureNPK_(RUNR,FNUT) $ SUM( MAACT $ p_technFact(RUNR,MAACT,"LEVL","T"),1) ..

         v_ManureNPK(RUNR,FNUT)

$iftheni.ManureTrade  %ManureTrade% == on
         + sum(runr1, v_ManureNPKintraTrade(RUNR,runr1) * p_NPKShareinManure(RUNR,FNUT))
$endif.ManureTrade

$iftheni.ManureTradeNew  %ManureTradeNew% == on
        + SUM( FOUT_T_N(FOUT,FNUT), v_manureExports(runr,fout) - v_manureImports(runr,fout))
$endif.ManureTradeNew

           =E= SUM( FOUT_T_N(FOUT,FNUT),v_manExportOrAppl(RUNR,FOUT));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/nutrients.py](#m-capri-mod-supply-equations-supply-model-nutrients-py)).

<a id="e16"></a>
## manExportOrAppl_ (l. 954-970)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/nutrients.py`, `manExportOrAppl_kept`: The manure N the ammonia options keep (manExportOrAppl_(r, FOUT), l. 954-970: the manure N applied or exported is MANN x (1 - v_emiLoss(GasRunTot)) per animal): wy x (the losses at the base shares - the losses at the current shares), t; wy the sub-activity's manure N (the activity's level x its excretion x the sub-activity's weight). The sum over the animals enters ManureNPK_'s pool (ManureNPK_ammKept).

```gams
manExportOrAppl_(RUNR,FOUT) $ SUM( MAACT $ p_technFact(RUNR,MAACT,"LEVL","T"),1) ..
        v_manExportOrAppl(RUNR,FOUT)
    =E=
        SUM( MAACT $ p_technFact(RUNR,MAACT,"LEVL","T"),
              v_actLevl(RUNR,MAACT,"T") * %data%(RUNR,MAACT,FOUT,"Y") * (p_technFact(RUNR,MAACT,FOUT,"T")+1.)
            * (1-v_emiLoss(RUNR,MAACT,"N","GasRunTot") $ SAMEAS(FOUT,"MANN"))
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/nutrients.py](#m-capri-mod-supply-equations-supply-model-nutrients-py)).

<a id="e17"></a>
## fertDistCres_ (l. 1041-1080)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/nutrients.py`, `fertDistCres_`: fertDistCres_ (l. 1041-1080) as a scaled row, = 0: the residue flows over the (non-permanent) groups equal the residue and deposition pool.

```gams
fertDistCres_(RUNR,FNUT)  ..
   SUM(NGRP $ Sum( (CACT_TO_NGRP(noPermCact,NGRP),a) $ [p_technFact(RUNR,noPermCact,"LEVL",A) and %data%(RUNR,noPermCact,"levl","Y")], 1),
        v_fertDist(RUNR,NGRP,FNUT,"Cres"))
     =E=
      SUM( (noPermCact,A) $  [p_technFact(RUNR,noPermCact,"LEVL",A) and %data%(RUNR,noPermCact,"levl","Y")],
         SUM( FOUT_T_N(FOUT,FNUT),
            v_actLevl(RUNR,noPermCact,A)
              * (%data%(RUNR,noPermCact,FOUT,"Y")
$iftheni.till0 %ghgAbatement%==on
              +  (%data%(RUNR,noPermCact,FOUT,"Y") - (p_nitrBalance(RUNR,"AtmDep") + p_nitrBalance(RUNR,"Mineralis")) $ sameas(fout,"mann"))
              *  (v_yldMit(RUNR,noPermCact) - 1)
$endif.till0
$iftheni.Pes4 %PEST_DISAGG%==ON
              +  (%data%(RUNR,noPermCact,FOUT,"Y") - (p_nitrBalance(RUNR,"AtmDep") + p_nitrBalance(RUNR,"Mineralis")) $ sameas(fout,"mann"))
              *  (v_yldPestFac(RUNR,noPermCact,A) - 1) $ v_yldPestFac.range(RUNR,noPermCact,A)
$endif.Pes4
               )
                 * (p_technFact(RUNR,noPermCact,FOUT,A)+1.)))
$iftheni.covC1 %ghgAbatement%==on
     + [(p_ghgMiti(RUNR,"CATC","WinterCov","othImpact","BioFix") * v_actLevl(RUNR,"CATC","T") * 1000) $ sameas(FNUT,"NITF")]
$endif.covC1
;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/nutrients.py](#m-capri-mod-supply-equations-supply-model-nutrients-py)).

<a id="e18"></a>
## fertDistMine_ (l. 1085-1091)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/nutrients.py`, `fertDistMine_`: fertDistMine_ (l. 1085-1091) as a scaled row, = 0: the mineral flows over the groups equal the purchases.

```gams
fertDistMine_(RUNR,FNUT) $ SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ [p_technFact(RUNR,MCACT,"LEVL",A) and %data%(RUNR,MCACT,"levl","Y")], 1) ..

    SUM(NGRP
         $ SUM((CACT_TO_NGRP(MCACT,NGRP),A) $ [p_technFact(RUNR,MCACT,"LEVL",A) and %data%(RUNR,MCACT,"levl","Y")], 1),
             v_fertDist(RUNR,NGRP,FNUT,"Mine"))

         =E= -v_netPutQuant(RUNR,FNUT)*1000;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/nutrients.py](#m-capri-mod-supply-equations-supply-model-nutrients-py)).

<a id="e19"></a>
## NUTNED_ (l. 1095-1212)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/nutrients.py`, `NUTNED_`: NUTNED_(r, g, n) (l. 1095-1212) as a scaled row, = 0: the group's need less the supply from its flows, (need - supply) / sc_g.

```gams
   NUTNED_(RUNR,NGRP,FNUT) $ SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ [p_technFact(RUNR,MCACT,"LEVL",A) and %data%(RUNR,MCACT,"levl","Y")], 1) ..

     SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ p_technFact(RUNR,MCACT,"LEVL",A), v_actLevl(RUNR,MCACT,A)
        * (%data%(RUNR,MCACT,FNUT,"Y")
$iftheni.till1 %ghgAbatement%==on
        * v_yldMit(RUNR,MCACT)
$endif.till1
$iftheni.Pes5 %PEST_DISAGG%==ON
        * (1 +(v_yldPestFac(RUNR,mCact,A)-1) $ v_yldPestFac.range(RUNR,mCact,A))
$endif.Pes5
           * (1-p_nitrFact(RUNR,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF")
$iftheni.fertn1 %ghgAbatement%==on
           * sum(R_RAGG(RUNR,MSACT),1. + (  p_ghgMiti(MSACT,MCACT,"LegSh","othImpact","BioFix")
                                          * v_Miti(RUNR,MCACT,"LegSh","BioFix")) $ SAMEAS(MCACT,"OFAR"))
$endif.fertn1
           )
            * v_cropNutNeedMultFact(RUNR,FNUT,A)
            + v_cropNutNeedAddFact(RUNR,FNUT))
           * (p_nitrFact(RUNR,"ALL","DEFR") $ SAMEAS(FNUT,"NITF") + 1 $ (NOT SAMEAS(FNUT,"NITF")))
                             * SQRT(
                                    [1.+p_technFact(RUNR,MCACT,"Yield",A)
                                        + 0.2 $ SAMEAS(MCACT,"GRAI") - 0.2 $ SAMEAS(MCACT,"GRAE")
                                    ] $ %data%(RUNR,MCACT,FNUT,"Y")
                                   )
                            *(p_technFact(RUNR,MCACT,FNUT,A)+1.)
       ) =E=
      + v_fertDist(RUNR,NGRP,FNUT,"Mine") * (1.-v_emiLoss(RUNR,"NETF","N","GasRunTot") $ SAMEAS(FNUT,"NITF") )
$iftheni.fertn2 %ghgAbatement%==on
                                          * (1. + ( sum((R_RAGG(RUNR,MSACT),AllTechFert),
                                                       ( v_Miti(RUNR,"cropMiti",AllTechFert,"N2OSYN")
                                                       * (p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NMIN")
                                                        + p_ghgMiti(MSACT,"cropMiti",AllTechFert,"othImpact","NMIN")
                                                        $ (not p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NMIN")))))
$ifi %calFert%==ON                                + v_fertDist(RUNR,"free",FNUT,"fert_red")
                                                  ) $ SAMEAS(FNUT,"NITF") )
$endif.fertn2
      + v_fertDist(RUNR,NGRP,FNUT,"Excr")

      * (  SUM( FOUT_T_N(FOUT,FNUT),v_nutAvailFactExcr(RUNR,FOUT))
$iftheni.dyn2 %endoManAvFact%==on
        +  ( v_ManureNPK(RUNR,FNUT) / sum(landTypesNoSlak, v_actLevl(RUNR,landTypesNoSlak,"T") * 0.001)
           - p_endoManAv(RUNR,"manPerHa",FNUT)) * p_endoManAv(RUNR,"slopeManAv",FNUT)
$endif.dyn2
        )

$iftheni.fertman %ghgAbatement%==on
                                          * (1. + ( sum((R_RAGG(RUNR,MSACT),AllTechFert),
                                                       ( v_Miti(RUNR,"cropMiti",AllTechFert,"N2OMAN")
                                                       * (p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NMAN")
                                                        + p_ghgMiti(MSACT,"cropMiti",AllTechFert,"othImpact","NMAN")
                                                        $ (not p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NMAN")))))
$ifi %calFert%==ON                                + v_fertDist(RUNR,"free",FNUT,"fert_red")
                                                  ) $ SAMEAS(FNUT,"NITF") )
$endif.fertman

      + (v_fertDist(RUNR,NGRP,FNUT,"Cres")
            * SUM( FOUT_T_N(FOUT,FNUT),v_nutAvailFactCRes(RUNR,FOUT))
               * (1.-v_emiLoss(RUNR,"NETF","N2O","GasTot") $ SAMEAS(FNUT,"NITF") )) $ (NOT PERM_NGRP(NGRP))
      + SUM( (CACT_TO_NGRP(MCACT,NGRP),FOUT_T_N(FOUT,FNUT),A)
               $ (p_technFact(RUNR,MCACT,"LEVL",A) and PERM_NGRP(NGRP)),
                    v_actLevl(RUNR,MCACT,A)
                     *( %data%(RUNR,MCACT,FOUT,"Y")
$iftheni.Pes33 %PEST_DISAGG%==ON
                      +( %data%(RUNR,mCact,FOUT,"Y")
                       -(p_nitrBalance(RUNR,"AtmDep") + p_nitrBalance(RUNR,"Mineralis")) $ sameas(fout,"mann"))
                      *(v_yldPestFac(RUNR,mCact,A) - 1) $ v_yldPestFac.range(RUNR,mCact,A)
$endif.Pes33
                      )
                     * (p_technFact(RUNR,MCACT,FOUT,A)+1.)
                     * (1.-v_emiLoss(RUNR,"NETF","N2O","GasTot") $ SAMEAS(FNUT,"NITF") )
                     * v_nutAvailFactCRes(RUNR,FOUT));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/nutrients.py](#m-capri-mod-supply-equations-supply-model-nutrients-py)).

<a id="e20"></a>
## SUM (l. 1097-1122)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/nutrients.py`, `NUTNED_needYieldFactor`: NUTNED_'s need per ha of a crop at the current yields relative to the base (l. 1095-1125): the additive need factor v_cropNutNeedAddFact is outside the yields' reach, so only the part that follows DATA(crop, FNUT) moves,

```gams
     SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ p_technFact(RUNR,MCACT,"LEVL",A), v_actLevl(RUNR,MCACT,A)
        * (%data%(RUNR,MCACT,FNUT,"Y")
$iftheni.till1 %ghgAbatement%==on
        * v_yldMit(RUNR,MCACT)
$endif.till1
$iftheni.Pes5 %PEST_DISAGG%==ON
        * (1 +(v_yldPestFac(RUNR,mCact,A)-1) $ v_yldPestFac.range(RUNR,mCact,A))
$endif.Pes5
           * (1-p_nitrFact(RUNR,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF")
$iftheni.fertn1 %ghgAbatement%==on
           * sum(R_RAGG(RUNR,MSACT),1. + (  p_ghgMiti(MSACT,MCACT,"LegSh","othImpact","BioFix")
                                          * v_Miti(RUNR,MCACT,"LegSh","BioFix")) $ SAMEAS(MCACT,"OFAR"))
$endif.fertn1
           )
            * v_cropNutNeedMultFact(RUNR,FNUT,A)
            + v_cropNutNeedAddFact(RUNR,FNUT))
           * (p_nitrFact(RUNR,"ALL","DEFR") $ SAMEAS(FNUT,"NITF") + 1 $ (NOT SAMEAS(FNUT,"NITF")))
                             * SQRT(
                                    [1.+p_technFact(RUNR,MCACT,"Yield",A)
                                        + 0.2 $ SAMEAS(MCACT,"GRAI") - 0.2 $ SAMEAS(MCACT,"GRAE")
                                    ] $ %data%(RUNR,MCACT,FNUT,"Y")
                                   )
                            *(p_technFact(RUNR,MCACT,FNUT,A)+1.)
       ) =E=
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/nutrients.py](#m-capri-mod-supply-equations-supply-model-nutrients-py)).

<a id="e21"></a>
## NUTNED_LegSh_needShare (l. 1100-1124)

CAPRI-MOD: `capri_mod/supply/equations/leg_share.py`, `NUTNED_LegSh_needShare`: The share of other arable fodder's N need in NUTNED_ that the legume share removes at v = 1: the LegSh term of NUTNED_'s need (supply/supply_model.gms l. 1095-1137) over OFAR's need at v = 0.

```gams
        * (%data%(RUNR,MCACT,FNUT,"Y")
           ...
           * (1-p_nitrFact(RUNR,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF")
$iftheni.fertn1 %ghgAbatement%==on
           * sum(R_RAGG(RUNR,MSACT),1. + (  p_ghgMiti(MSACT,MCACT,"LegSh","othImpact","BioFix")
                                          * v_Miti(RUNR,MCACT,"LegSh","BioFix")) $ SAMEAS(MCACT,"OFAR"))
$endif.fertn1
           )
            * v_cropNutNeedMultFact(RUNR,FNUT,A)
            + v_cropNutNeedAddFact(RUNR,FNUT))
           * (p_nitrFact(RUNR,"ALL","DEFR") $ SAMEAS(FNUT,"NITF") + 1 $ (NOT SAMEAS(FNUT,"NITF")))
           ...
```

Departures from CAPRI: none.

<a id="e22"></a>
## e_EXCRET (l. 1305-1317)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_surplus.py`, `e_EXCRET`: e_EXCRET(r, FNUT) (l. 1305-1317) in the accounts: an animal activity's nutrient excretion, v_actLevl x its excretion per head (t with v_actLevl in 1000 head, MANN in kg per head; environmental/ghg.py _n_excretion for N, fert/npk.py manure_per_head for P2O5).

```gams
e_EXCRET(Runr,FNUT)  ..
      (v_excret(runr,FNUT) *sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001 )
      =e=
  v_ManureNPK(RUNR,FNUT)
 + (v_manureNetExportHa(runr,fnut) *sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001)
```

Departures from CAPRI: none in the total. CAPRI writes v_excret as the manure applied (ManureNPK_) plus the net exports (e_MTRADEHa) plus the losses in housing and storage (e_GASRUNANI), each a part of the excretion, so the sum is the excretion; the model takes the excretion and derives the parts from it (compute_nitrogen_balance's n_manure_applied, the trade, n_manure_housing_loss).

<a id="e23"></a>
## e_GASRUNANI (l. 1322-1343)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_surplus.py`, `e_GASRUNANI`: e_GASRUNANI(r, FNUT) (l. 1322-1343) in the accounts: an animal activity's N lost in housing and storage, v_actLevl x its excretion per head x the share lost (CAPRI's v_emiLoss(MAACT, N, GasRunTot); t N).

```gams
 e_GASRUNANI(runr,FNUT)  ..
  v_gasrunani(runr,fnut) *sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001 =e= 0
+ SUM( FOUT_T_N(FOUT,FNUT),
```

Departures from CAPRI: g_a is the manure pool's starting point (environmental/ghg.py _manure_loss_shares): in the baseline CAPRI's 2030 reference, (GASANI + RUNANI) / MANN by animal (manure_housing_losses_2030.csv; ghgAbatement off there), in a scenario the loss cascade at CAPRI's initial shares (environment.manure_loss_base "capri"); the cascade's change from the initial shares to the solution enters the manure applied as the N the options keep (ev.n_kept_last; ManureNPK_ammKept in the regional NLP, n_flow.py), not this item, so the pool is the cascade's at the solution, as CAPRI's v_emiLoss(GasRunTot) in a scenario run. The options' factors on MANN: the genetics' and the splits' as manure-equivalent heads (environmental_module.py), lowNFeed's and genet_eff's among the genetics' (their columns tied to the members' effects, supply/supplement_members.py).

<a id="e24"></a>
## e_ATMOSD (l. 1381-1389)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_surplus.py`, `e_ATMOSD`: e_ATMOSD(r, FNUT) (l. 1381-1389) in t N: the land x the deposition per ha p_nitrBalance(AtmDep) (kg N/ha; v_actLevl in 1000 ha). The accounts take the region's crop land summed (compute_nitrogen_balance) and the idled histosols' levels (SURTOT_idlHis, environmental_module.py).

```gams
e_ATMOSD(runr,FNUT)  ..
      v_atmosd(runr,FNUT) * sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001 =e= 0
 + SUM( FOUT_T_N(FOUT,FNUT),
    SUM( (MCACT,A) $ p_technFact(RUNR,MCACT,"LEVL",A),
                v_actLevl(RUNR,MCACT,A)
                * p_nitrBalance(RUNR,"AtmDep")))
      * 0.001;
```

In CAPRI-MOD's notation: (x_c the crops' levels, d the deposition per ha)

Departures from CAPRI: none (the model sums the land before the product).

<a id="e25"></a>
## e_CRESID (l. 1393-1414)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_surplus.py`, `e_CRESID`: e_CRESID(r, FNUT) (l. 1393-1414) for one crop in the accounts: v_actLevl x its residues per ha (MANN less the deposition, which e_ATMOSD carries) x the yield factor (t with v_actLevl in 1000 ha, CRESID in kg per ha).

```gams
e_CRESID(runr,FNUT)  ..
      (v_Cresid(runr,FNUT) + v_atmosd(runr,fnut))
      * sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001
      =e= 0
      + SUM( (FOUT_T_N(FOUT,FNUT),MCACT,A) $ p_technFact(RUNR,MCACT,"LEVL",A),v_actLevl(RUNR,MCACT,A)
               *  (%data%(RUNR,MCACT,FOUT,"Y")
```

Departures from CAPRI: the residues per ha are CAPRI's 2030 reference coefficients (environmental/nitrogen.py _capri_crop_n: MANN - AtmDep, scaled to the region's CRESID; PCRD for P2O5), and the whole coefficient moves with the yield ratio, where CAPRI scales its part above deposition and mineralisation by v_yldMit (ghgAbatement) and v_yldPestFac (PEST_DISAGG).

<a id="e26"></a>
## SURTOT_pestTerms (l. 1400-1413)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/pesticides.py`, `SURTOT_pestTerms`: The yield factor's change of a crop's terms in the N surplus (e_SURTOTHa's v_Cresid, v_expprd, v_biofix: the places of e_CRESID, e_EXPPRD and e_BIOFIX), per unit of the crop, t N.

```gams
         + SUM( (FOUT_T_N(FOUT,FNUT),MCACT,A) $ p_technFact(RUNR,MCACT,"LEVL",A),v_actLevl(RUNR,MCACT,A)
                  *  (%data%(RUNR,MCACT,FOUT,"Y")
$iftheni.till13 %ghgAbatement%==on
                     +  (%data%(RUNR,mcact,FOUT,"Y")-(p_nitrBalance(RUNR,"AtmDep")+p_nitrBalance(RUNR,"Mineralis"))
                                                    $ sameas(fout,"mann"))
                     *  (v_yldMit(RUNR,MCACT) - 1)
$endif.till13
$iftheni.Pes8a %PEST_DISAGG%==ON
                  +  (%data%(RUNR,mCact,FOUT,"Y") - (p_nitrBalance(RUNR,"AtmDep") + p_nitrBalance(RUNR,"Mineralis")) $ sameas(fout,"mann"))
                  *  (v_yldPestFac(RUNR,mCact,A) - 1) $ v_yldPestFac.range(RUNR,mCact,A)
$endif.Pes8a
                     )
                  * (p_technFact(RUNR,MCACT,FOUT,A)+1.)
         )* 0.001
```

Departures from CAPRI: on OFAR the legume share's factor on the fixation (1 + othImpact x v_Miti(LegSh)) is not on this term (the change from the two together, second order, is left out).

<a id="e27"></a>
## e_EXPPRD (l. 1417-1434)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_surplus.py`, `e_EXPPRD`: e_EXPPRD(r, FNUT) (l. 1417-1434) for one crop in the accounts: v_actLevl x its nutrient removal per ha x the yield factor (t with v_actLevl in 1000 ha, DATA_FNUT in kg per ha).

```gams
e_EXPPRD(runr,FNUT)  ..
      v_expprd(runr,fnut) * sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001 =e= 0
```

Departures from CAPRI: moved by the yield ratio where CAPRI multiplies by v_yldMit and v_yldPestFac.

<a id="e28"></a>
## SURTOT_pestTerms (l. 1424-1433)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/pesticides.py`, `SURTOT_pestTerms`: The yield factor's change of a crop's terms in the N surplus (e_SURTOTHa's v_Cresid, v_expprd, v_biofix: the places of e_CRESID, e_EXPPRD and e_BIOFIX), per unit of the crop, t N.

```gams
       + SUM( (MCACT,A) $ p_technFact(RUNR,MCACT,"LEVL",A), v_actLevl(RUNR,MCACT,A)
                  * %data%(RUNR,MCACT,FNUT,"Y") * (p_technFact(RUNR,MCACT,FNUT,A)+1.)
$iftheni.till7 %ghgAbatement%==on
*        --- mitigation effect on yield considered
             * v_yldMit(RUNR,MCACT)
$endif.till7
$iftheni.Pes10 %PEST_DISAGG%==ON
                  * (1 +(v_yldPestFac(RUNR,mCact,A)-1) $ v_yldPestFac.range(RUNR,mCact,A))
$endif.Pes10
            ) * 0.001
```

Departures from CAPRI: on OFAR the legume share's factor on the fixation (1 + othImpact x v_Miti(LegSh)) is not on this term (the change from the two together, second order, is left out).

<a id="e29"></a>
## e_BIOFIX (l. 1438-1461)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_surplus.py`, `e_BIOFIX`: e_BIOFIX(r, FNUT) (l. 1438-1461) for one crop in the accounts: v_actLevl x its biological N fixation per ha x the yield factor (t N with v_actLevl in 1000 ha, BioFix in kg N per ha). The catch crops' term, p_ghgMiti(CATC, WinterCov, othImpact, BioFix) x v_actLevl(CATC), is nutrients.py fertDistCres_catcBioFix (the same product in fertDistCres_), which SURTOT_REST_ takes as catcBioFix.

```gams
e_BIOFIX(runr,fnut)  ..
      v_biofix(runr,fnut) * sum(landTypesNoSlak,v_actLevl(RUNR,landTypesNoSlak,"T"))*.001 =e= 0
    + (p_ghgMiti(RUNR,"CATC","WinterCov","othImpact","BioFix") * v_actLevl(RUNR,"catc","T")) $ SAMEAS(FNUT,"NITF")
    + SUM( (MCACT,A) $ p_technFact(RUNR,MCACT,"LEVL",A), v_actLevl(RUNR,MCACT,A)
               * %data%(RUNR,MCACT,FNUT,"Y")
               * (p_technFact(RUNR,MCACT,FNUT,A)+1.)
```

Departures from CAPRI: moved by the yield ratio where CAPRI multiplies by v_yldMit and v_yldPestFac; the LegSh option's factor on OFAR is not in the model.

<a id="e30"></a>
## SURTOT_pestTerms (l. 1446-1460)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/pesticides.py`, `SURTOT_pestTerms`: The yield factor's change of a crop's terms in the N surplus (e_SURTOTHa's v_Cresid, v_expprd, v_biofix: the places of e_CRESID, e_EXPPRD and e_BIOFIX), per unit of the crop, t N.

```gams
                  * (p_technFact(RUNR,MCACT,FNUT,A)+1.)
$iftheni.till8 %ghgAbatement%==on
*                  mitigation effect on yield considered
                 * v_yldMit(RUNR,MCACT)
$endif.till8
$iftheni.Pes10a %PEST_DISAGG%==ON
                  * (1 +(v_yldPestFac(RUNR,mCact,A)-1) $ v_yldPestFac.range(RUNR,mCact,A))
$endif.Pes10a
                 * (p_nitrFact(RUNR,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF")
$iftheni.fertn3 %ghgAbatement%==on
                 * sum(R_RAGG(RUNR,MSACT),1. + (  p_ghgMiti(MSACT,MCACT,"LegSh","othImpact","BioFix")
                                                * v_Miti(RUNR,MCACT,"LegSh","BioFix")) $ SAMEAS(MCACT,"OFAR"))
$endif.fertn3
                   )
            ) * 0.001
```

Departures from CAPRI: on OFAR the legume share's factor on the fixation (1 + othImpact x v_Miti(LegSh)) is not on this term (the change from the two together, second order, is left out).

<a id="e31"></a>
## e_SURTOTHa (l. 1463-1475)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_surplus.py`, `SURTOT_idlHis`: The idled histosols' part of the N surplus in t (e_SURTOTHa x UAAR): their e_ATMOSD term, v_actLevl x AtmDep; their e_CRESID term, v_actLevl x (MANN - AtmDep), is zero.

```gams
e_SURTOTHa(runr,fnut)  ..
   v_nutSurTot(RUNR,FNUT) =E= 0
        + v_minfert(runr,fnut)
        + v_excret(runr,fnut)
        - v_manureNetExportHa(runr,fnut)
        + v_biofix(runr,fnut)
        + v_atmosd(runr,fnut)
        + v_Cresid(runr,fnut)
        - v_expprd(runr,fnut)
;
```

Departures from CAPRI: none in the terms; the model writes the surplus in t, CAPRI per ha of the land types (the NLP's N-surplus row is per ha of current land, supply.land).

<a id="e32"></a>
## e_normalizeFertDist (l. 1527-1531)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/inner_fert.py`, `(module)`: CAPRI's inner fertiliser distribution model (supply/supply_model.gms l. 1490-1748): the first-order conditions of the statistical model that distributes each nutrient's pools (manure, mineral, crop residues) over the crop groups, with the gamma priors of the flows (supply/set_fert_priors.gms) and the beta densities of the regulations.

```gams
e_normalizeFertDist(runr,ngrp,fnut,distpos) $ [p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"Y") and p_useNormalizedFertDistInFoc] ..

    v_normalizedFertDist(runr,ngrp,fnut,distpos)
        =E=
    v_fertDist(runr,ngrp,fnut,distpos) / p_priFertDist(runr,"priMode",distpos,fnut,ngrp,"Y");
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/inner_fert.py](#m-capri-mod-supply-equations-supply-model-inner-fert-py)).

<a id="e33"></a>
## e_fertDistPartial (l. 1535-1553)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/inner_fert.py`, `e_focFertDist_term`: e_focFertDist written as one term, = 0, for a flow without slack or regulation: v_fertDistPartial (from e_fertDistPartial with the inverse written directly) - mode x the dual term (in the duals' scale T).

```gams
e_fertDistPartial(runr,fnut,ngrp,distpos) $ [p_priFertDist(runr,"priMode",distPos,fnut,ngrp,"Y") and p_useInnerFertDistModel] ..

    [(v_fertDistPartial(runr,fnut,ngrp,distpos) + p_priFertDist(runr,"beta",distpos,fnut,ngrp,"y"))
       * (v_fertDist(runr,ngrp,fnut,distPos)
        + v_fertDistPartialSlack(runr,fnut,ngrp,distpos) $ v_fertDistPartialSlack.range(runr,fnut,ngrp,distpos) )
    ] $ [not p_useNormalizedFertDistInFOC]

    +

    [(v_fertDistPartial(runr,fnut,ngrp,distpos) + p_priFertDist(runr,"normBeta",distpos,fnut,ngrp,"y"))
       * (v_normalizedFertDist(runr,ngrp,fnut,distPos)
        + v_fertDistPartialSlack(runr,fnut,ngrp,distpos) $ v_fertDistPartialSlack.range(runr,fnut,ngrp,distpos) )
    ]  $ p_useNormalizedFertDistInFOC

       =E=

    + p_priFertDist(runr,"normAlpha",distpos,fnut,ngrp,"y") $      p_useNormalizedFertDistInFOC
    + p_priFertDist(runr,"alpha",distpos,fnut,ngrp,"y")     $ [not p_useNormalizedFertDistInFOC]
    - 1 ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/inner_fert.py](#m-capri-mod-supply-equations-supply-model-inner-fert-py)).

<a id="e34"></a>
## e_fertDistReguMax (l. 1571-1577)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/inner_fert.py`, `e_fertDistReguMax`: e_fertDistReguMax as the support's bound (l. 1571-1577): x - margin x Y <= 0, scaled by 1 / mode.

```gams
e_fertDistReguMax(fertDistRegulation,runr,fnut,ngrp) $ p_priFertDistRegu(fertDistRegulation,runr,"priMaxPerHa",fnut,ngrp,"y") ..

    v_fertDistReguSlack(fertDistRegulation,runr,fnut,ngrp)
        =E=
    p_priFertDistRegu(fertDistRegulation,runr,"priMaxPerHa",fnut,ngrp,"y")
    -sum(distpos, v_fertDistPerHa(runr,ngrp,fnut,distPos)*p_fertDistReguWgt(fertDistRegulation,distPos))
     ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/inner_fert.py](#m-capri-mod-supply-equations-supply-model-inner-fert-py)).

<a id="e35"></a>
## e_fertDistPartialRegu (l. 1580-1598)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/inner_fert.py`, `e_fertDistPartialRegu_upper`: e_fertDistPartialRegu's second term, added to the first-order condition of a regulated flow: - mode x (beta2 - 1) / v_fertDistReguSlack, the slack being Y - x.

```gams
e_fertDistPartialRegu(fertDistRegulation,runr,fnut,ngrp,distPos)
  $ [     p_priFertDistRegu(fertDistRegulation,runr,"priModePerHa",fnut,ngrp,"y")
      and p_fertDistReguWgt(fertDistRegulation,distPos)] ..

   v_fertDistPartialRegu(fertDistRegulation,runr,fnut,ngrp,distPos)
 * SUM( (CACT_TO_NGRP(MCACT,NGRP),A) $ p_technFact(RUNR,MCACT,"LEVL",A), v_actLevl(RUNR,MCACT,A))
      =E=
          (p_priFertDistRegu(fertDistRegulation,runr,"beta1",fnut,ngrp,"y")-1)
          * (1 / sum(distPos1, v_fertDistPerHa(runr,ngrp,fnut,distPos1)*p_fertDistReguWgt(fertDistRegulation,distPos1)))
          * p_fertDistReguWgt(fertDistRegulation,distPos)
        + (p_priFertDistRegu(fertDistRegulation,runr,"beta2",fnut,ngrp,"y")-1)
          * (-1 / v_fertDistReguSlack(fertDistRegulation,runr,fnut,ngrp))
          * p_fertDistReguWgt(fertDistRegulation,distPos)
   ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/inner_fert.py](#m-capri-mod-supply-equations-supply-model-inner-fert-py)).

<a id="e36"></a>
## e_focFertDist (l. 1605-1641)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/inner_fert.py`, `e_focFertDist_term`: e_focFertDist written as one term, = 0, for a flow without slack or regulation: v_fertDistPartial (from e_fertDistPartial with the inverse written directly) - mode x the dual term (in the duals' scale T).

```gams
e_focFertDist(runr,fnut,ngrp,distpos) $ [p_priFertDist(runr,"priMode",distPos,fnut,ngrp,"Y") and p_useInnerFertDistModel] ..

      v_fertDistPartial(runr,fnut,ngrp,distpos)
    + sum(fertDistRegulation  $ [    p_priFertDistRegu(fertDistRegulation,runr,"priModePerHa",fnut,ngrp,"y")
                                                     and p_fertDistReguWgt(fertDistRegulation,distPos)],
        v_fertDistPartialRegu(fertDistRegulation,runr,fnut,ngrp,distPos))
    + v_slackFertDist(runr,fnut,ngrp,distpos) $ p_useSlackFertDist
    =E=
    (
        +[ (v_dualNutNed(runr,fnut,ngrp)
              *SUM( FOUT_T_N(FOUT,FNUT),v_nutAvailFactExcr(RUNR,FOUT))
              - v_dualNutSup(runr,fnut,distPos))]                  $ sameas(distPos,"excr")
        +[ (v_dualNutNed(runr,fnut,ngrp)
              *SUM( FOUT_T_N(FOUT,FNUT),v_nutAvailFactCRes(RUNR,FOUT))
              * (1.-p_emiLoss(RUNR,"NETF","N","GasRunTot") $ SAMEAS(FNUT,"NITF") )
              - v_dualNutSup(runr,fnut,distPos))]                   $ sameas(distPos,"cres")
        +[ (v_dualNutNed(runr,fnut,ngrp)
              * (1.-p_emiLoss(RUNR,"NETF","N","GasRunTot") $ SAMEAS(FNUT,"NITF") )
              - v_dualNutSup(runr,fnut,distPos))]                   $ sameas(distPos,"mine")
    )
    * (  p_priFertDist(runr,"priMode",distPos,fnut,ngrp,"Y")  $      p_useNormalizedFertDistInFOC
       + 1                                                    $ [not p_useNormalizedFertDistInFOC])
    ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/inner_fert.py](#m-capri-mod-supply-equations-supply-model-inner-fert-py)).

<a id="e37"></a>
## nminInputSh_ (l. 1789-1819)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_surplus.py`, `nminInputSh_`: nminInputSh_(r) (l. 1789-1819): v_nminInputSh, the mineral N kept over the N input (nminInputSh_den); 0 without input. LEACHN_ weighs the fertiliser options' effect on mineral N with it (n_flow.py LEACHN_B1).

```gams
nminInputSh_(RUNR) ..
```

In CAPRI-MOD's notation: (nminInputSh_den's)  nminSh = M (1 - g) / den.

Departures from CAPRI: nminInputSh_den's.

<a id="e38"></a>
## nmanInputSh_ (l. 1821-1851)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_surplus.py`, `nmanInputSh_`: nmanInputSh_(r) (l. 1821-1851): v_nmanInputSh, the manure applied over the N input (nminInputSh_den); 0 without input. LEACHN_ weighs the fertiliser options' effect on manure with it (n_flow.py LEACHN_B1).

```gams
nmanInputSh_(RUNR) ..
```

In CAPRI-MOD's notation: (nminInputSh_den's)  nmanSh = A / den.

Departures from CAPRI: nminInputSh_den's.

<a id="e39"></a>
## sumEntl_ (l. 1885-1892)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/premiums.py`, `overShotEntl_`: overShotEntl_(r, scheme, DDTarget) (l. 1891-1892) with sumEntl_ (l. 1885-1889) substituted, the endogenous entitlement limit as the QP's row over width + 1 columns (the last the overshoot o >= 0, 1000 ha): the crop columns (CAPRI's MCACT; cols) + the idled histosols (iHisCr, iHisGr are MCACT; hist_cols) - o <= the region's trend area (the builder's right-hand side, policy/def_endCut.gms). CAPRI has one overshoot per cut scheme with the same limit; the model's one column carries their sum (supply/policy.py _entitlement_columns). Returns the row.

```gams
sumEntl_(RUNR,PSDPAY_cutEndog,DDTarget) $ (p_entlLimit(RUNR,PSDPAY_cutEndog,DDTarget,"Limit")) ..
    v_sumEntl(RUNR,PSDPAY_cutEndog,DDTarget)
         =E= sum( (DDReg_MPACT(DDTarget,MPACT),A) $ p_technFact(RUNR,mpact,"LEVL",A),
                         v_actLevl(RUNR,mpact,A));
overShotEntl_(RUNR,PSDPAY_cutEndog,DDTarget)   $ p_entlLimit(RUNR,PSDPAY_cutEndog,DDTarget,"Limit") ..
   v_overShotEntl(RUNR,PSDPAY_cutEndog,DDTarget) =G= v_sumEntl(RUNR,PSDPAY_cutEndog,DDTarget) - p_entlLimit(RUNR,PSDPAY_cutEndog,DDTarget,"Limit");
```

Departures from CAPRI: in form: one overshoot column for CAPRI's cut schemes with the same limit, carrying their summed cost (each scheme's overshoot is max(0, the sum - the limit) at the optimum, so the problem is the same); sumEntl_ substituted.

<a id="e40"></a>
## permGrasGreening_ (l. 1902-1904)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/land.py`, `permGrasGreening_land`: The land market's grassland floor: GRAS >= (1 - allowance) x its base area (supply.grassland_allowance, CAPRI's Green Deal default 0), on the land type's column j_gras; returns (row, rhs) of -L_GRAS <= -(1 - allowance) L0 + 1e-9. CAPRI's counterpart is permGrasGreening_ (l. 1902-1904; premiums.py's block), on the grassland activities with p_DPGreeningLimits; the model writes that row too ("CAP greening"): two rows for one CAPRI equation, a porting difference (N10).

```gams
permGrasGreening_(RUNR) $ (p_DPGreeningLimits(runr,"permGras")) ..
    sum((GRSACT,A) $ [DDREG_MPACT("ddGreen",GRSACT) and p_technFact(runr,GRSACT,"LEVL",A)], v_actLevl(runr,GRSACT,A) ) =G= p_DPGreeningLimits(runr,"permGras");
```

Departures from CAPRI: the model's own row (a floor on the land market's GRAS), beside CAPRI's permGrasGreening_ on the grassland activities (premiums.py): two rows for one CAPRI equation, a porting difference (N10, KNOWN_ISSUES K189).

<a id="e41"></a>
## permGrasGreening_ (l. 1902-1904)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/premiums.py`, `permGrasGreening_`: permGrasGreening_(r) (l. 1902-1904): the permanent grassland (CAPRI's GRSACT: GRAE, GRAI, IHISGR, FALLGR; the model's grassland columns and its idled grassland histosol column) at least its base area GRAE + GRAI (policy/define_greening_limits.gms l. 139-140), as the NLP's CAP rule in the upper-bound form: coefficients -1, the right-hand side -base x (1 - 1e-9) (a tolerance; not in CAPRI), the row's scale the base. Returns the rule's {"row", "rhs", "scale"} (supply/policy.py; CapriRegionalNLP's "CAP greening" rows write it).

```gams
permGrasGreening_(RUNR) $ (p_DPGreeningLimits(runr,"permGras")) ..
    sum((GRSACT,A) $ [DDREG_MPACT("ddGreen",GRSACT) and p_technFact(runr,GRSACT,"LEVL",A)], v_actLevl(runr,GRSACT,A) ) =G= p_DPGreeningLimits(runr,"permGras");
```

Departures from CAPRI: the right-hand side x (1 - 1e-9), a tolerance not in CAPRI; otherwise none.

<a id="e42"></a>
## ecoSetAside_ (l. 1937-1973)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/premiums.py`, `ecoSetAside_catc`: The catch crops' term of ecoSetAside_(r) (l. 1937-1973): CATC is in setaEco, the eligible side, at CAPRI's greening weight p_DPgreeningWeight(CATC); in the NLP's scaled row (the eligible side subtracted), row - weight x m, weight = p_DPgreeningWeight(CATC) x U / the row's scale. ecoSetAside_ is a row of CAPRI star 3.0's model in the 2030 reference and the Green Deal step (K187, the module's docstring).

```gams
ecoSetAside_(runr) $  (
                             p_DPGreeningLimits(runr,"ecoSetAside")
                           $ %data%(runr,"ARAB","LEVL","Y")) ..
```

Departures from CAPRI: none: the catch crops' term of CAPRI's row at its weight.

<a id="e43"></a>
## winterCover_ (l. 1979-1992)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/premiums.py`, `winterCover_`: winterCover_(r) (l. 1979-1992) as the NLP's row: the regular crops' winter cover plus the catch crops at most the UAA (+ the fallow floor), (sum_c p_winterCoverShare(c) v_actLevl(c) + v_actLevl(CATC)) / U <= (UAAR + floor) / U. v_coverCrops: the crops' winter cover (the spec's row coefficients on y); v_actLevl_CATC: catcMiti_; inv_uaa: 1 / U.

```gams
winterCover_(runr) ..
  %data%(runr,"UAAR","LEVL","Y")  - SUM( (mcact,A) $ p_technFact(runr,mcact,"LEVL",A),
                   v_actLevl(runr,mcact,A) * p_winterCoverShare(runr,mcact))
  + (%data%(RUNR,"FALL","FLOOR","Y") $ (%data%(RUNR,"FALL","FLOOR","Y") gt eps))
                        =G= v_actLevl(runr,"CATC","T") ;
```

Departures from CAPRI: the limit is max(U + the fallow floor, the base cover + m0 U) where CAPRI's is DATA(UAAR) plus the fallow floor: the max() keeps the base point feasible where the data would break the inequality (the module's docstring); the row is divided by U. p_winterCoverShare as CAPRI's runs have it (supply.winter_cover_share "capri": the shares as given, define_greening_limits.gms's fill undone by envind/cover_crops.gms's re-read of the data, abatement.py _wcs_col; "filled" the model's earlier reading; register FIX-18, the row on the current UAA, withdrawn on 2 December 2026: with CAPRI's own shares its Green Deal solution holds the row in all 271 units).

<a id="e44"></a>
## catcMiti_ (l. 2005-2010)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/premiums.py`, `catcMiti_`: catcMiti_(r) (l. 2005-2010): the catch crop area, v_actLevl(CATC) = v_Miti(CATC, winterCov, co2seq) x the land (1000 ha); uaaEqu the current land with the option a choice, U with the share held (the module's docstring).

```gams
catcMiti_(runr) ..
```

Departures from CAPRI: none where the option is a choice (the current land, KNOWN_ISSUES K186); with the share held (the Green Deal group's FixMiti) CATC is CAPRI's free activity and the share its level over U, a fixed scaling (the module's docstring).

<a id="e45"></a>
## idleHisto_ (l. 2284-2295)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/set_aside.py`, `idleHisto_`: idleHisto_(r, idlHisAct, luClassAgr) (l. 2284-2295) as the bound of the idled histosol area: CAPRI defines the area from the option's share, v_actLevl(iHis) = v_Miti x share x the land (x v_landshare(GRAS) for grassland), with v_Miti <= MaxShare; the model's column is the area F itself (supply/abatement.py _histosol_columns), so the equation becomes F <= MaxShare x share x the land. With the land market (land_cols: the land types' columns, CROP = ARAC + FRUN, the productive grassland GRAS; K158) on the current land, F - MaxShare x share x L <= 1e-9 max(1, H); without it on the base area, F <= MaxShare x H (H = share x the base area). Returns (row over width columns, the last being F, rhs).

```gams
idleHisto_(runr,idlHisAct,luClassAgr) $ p_ghgMiti(RUNR,idlHisAct,"fallow","othImpact",luClassAgr) ..
      v_actLevl(RUNR,idlHisAct,"T")
           =E= v_Miti(RUNR,idlHisAct,"fallow","N2OHIS")
              *p_ghgMiti(RUNR,idlHisAct,"fallow","othImpact",luClassAgr)
              *v_actLevl(RUNR,luClassAgr,"T")
              *( v_landshare(RUNR,"GRAS") $ (    sameas(idlHisAct,"iHisGr"))
               + 1                        $ (not sameas(idlHisAct,"iHisGr")) )
              ;
```

Departures from CAPRI: in form: the model's column is the idled area itself, so CAPRI's equality with the share v_Miti in [0, MaxShare] becomes the area at most MaxShare x share x the land (the same feasible areas; the share is not used elsewhere), with a band of 1e-9; without the land market on the base area.

<a id="e46"></a>
## e_setaLandscape (l. 2315-2321)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/set_aside.py`, `e_setaLandscape`: e_setaLandscape(r) (l. 2315-2321): the set-aside activities (setaFallow: VSET and FALL; ISET, GSET and TSET have no area in CAPRI's 2017 and 2030 data) at least the floor DATA(FALL, FLOOR), as the QP's row in the upper-bound form -sum x <= -floor over its n columns. Returns (row, rhs).

```gams
e_setaLandscape(RUNR) $ ((%data%(RUNR,"FALL","FLOOR","Y") gt eps))..
    SUM((setaFallow,A) $ p_technFact(RUNR,setaFallow,"LEVL",A), v_actLevl(RUNR,setaFallow,A))
        =G= %data%(RUNR,"FALL","FLOOR","Y");
```

Departures from CAPRI: the row is written whenever a set-aside requirement is set, also with a zero floor, where CAPRI writes it only above eps (with a zero floor it reads -x <= 0, which the columns' bounds hold anyway); the row in the upper-bound form.

<a id="e47"></a>
## LscpFeatArea_ (l. 2324-2345)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/mitigation.py`, `LscpFeatArea_`: LscpFeatArea_(r): the set-aside floor plus the landscape features and buffer strips added above their initial shares within the set-aside activities, outside the baseline: SETA_FLOOR + dA x uaaEqu - setf_levl <= 0 (the row's form). dA: sum over the classes and targets of (v_Miti - IniShare) x cropyld / 2, plus the sum over the landscape features of (v_Miti - IniShare); setf_levl: the levels of setfPact (ISET, GSET, TSET, VSET, FALL: the model's VSET and FALL); SETA_FLOOR: DATA(r, SETA, FLOOR, Y), 1000 ha.

```gams
* --- area of landscape elements and buffer strips together may not exceed vset and oset
$iftheni.basset not %baseline%==ON
    LscpFeatArea_(RUNR)$[sum((A,setfPact) $ p_technFact(RUNR,setfPact,"LEVL",A),v_actLevl.up(runr,setfPact,A))]..

*    note that we use only the part above iniShare because we do not know whether the initially present landscape features are part of the UAAR
*    moreover, we should not disturb the activity levels in the reference scenario
   %data%(RUNR,"SETA","FLOOR","Y")
$iftheni.abaset %ghgAbatement%==on
    + [sum((mitiTechBuff,targNitr),(v_miti(RUNR,"cropMiti",mitiTechBuff,targNitr)
$ifi not %premCapMitTech% == on   - p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,targNitr,"iniShare"))
$ifi %premCapMitTech% == on       - p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,targNitr,"iniShareNoAECM"))
     * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","cropyld") / 2)
    + sum(mitiTechBiod,(v_miti(RUNR,"cropMiti",mitiTechBiod,"BioDiv")
$ifi not %premCapMitTech% == on   - p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"BioDiv","iniShare"))
$ifi %premCapMitTech% == on       - p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"BioDiv","iniShareNoAECM"))
    )]
    * v_actLevl(runr,"uaaEqu","t")
$endif.abaset
    =L= sum((A,setfPact) $ p_technFact(RUNR,setfPact,"LEVL",A),v_actLevl(runr,setfPact,A));
$endif.basset
;
*$offtext
```

Departures from CAPRI: DATA(r, SETA, FLOOR, Y) is set by CAPRI's CAP 2023-2027 GAECs (scen/Premiums/Greening/ cap_2023_2027_GAECs.gms l. 42, the agri-environment schemes' landscape-feature areas), which the model does not have: the caller's, 0 (register DEP-8).

<a id="e48"></a>
## LandBalNoSlak_ (l. 2381-2385)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/land.py`, `LandBalNoSlak_`: LandBalNoSlak_(r, landTypesNoSlak) (l. 2381-2385), its left-hand side: the activities on the land type (landTypes_to_pact), one per unit of their level; the row of the regional QP over its n columns (acts_idx: column of each activity; acts: the land type's activities).

```gams
LandBalNoSlak_(RUNR,landTypesNoSlak)  ..
    SUM( (landTypes_to_pact(landTypesNoSlak,MPACT),A)  $ p_technFact(RUNR,MPACT,"LEVL",A),
                   v_actLevl(RUNR,MPACT,A)) =E= v_actLevl(RUNR,landTypesNoSlak,"T")     ;
```

Departures from CAPRI: none in the left-hand side. With the land market the row holds at the base use, not at the land data (the model's land data carry idle land, CAPRI's do not), with tolerances of 1e-7 and 1e-9 (the module's docstring: LandBalNoSlak_landCol, LandBalNoSlak_baseUse).

<a id="e49"></a>
## e_artoBal (l. 2422-2425)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/land.py`, `e_artoBal`: e_artoBal(r) (l. 2422-2425, Trustee_land on): the land types add up to the region's total, as a pair of rows on the land columns n..n+k (width: the augmented problem's columns): sum L <= sum L0 + 1e-9 and -sum L <= -sum L0 + 1e-9 max(1, sum L0) (CAPRI's ARTO - INLW, the model's base land types). Returns ([up, lo], [rhs up, rhs lo]).

```gams
e_artoBal(RUNR)..
   %data%(runr,"arto","levl","y")-v_actLevl(RUNR,"inlw","T")
   =E=   sum(landTypesMrk $ %data%(runr,landTypesMrk,"levl","y"), v_actLevl(RUNR,landTypesMrk,"T")) ;
```

Departures from CAPRI: the equality as two rows with a band of 1e-9 (an equality's tolerance), the total the sum of the model's base land types, CAPRI's ARTO - INLW where the base land is CAPRI's.

<a id="e50"></a>
## e_landTypes_to_LUclass (l. 2430-2432)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/land.py`, `e_landTypes_to_LUclass`: e_landTypes_to_LUclass(r, LUclass) (l. 2430-2432) as the change of the land use classes from CAPRI's 2030 ones by the model's land types' change dl (1000 ha): CROP + ARAC + FRUN, GRSLND + GRAS + shG OLND, WETLND + shW OLND, RESLND + shR OLND, FORE + FORE, ARTIF + ARTIF (p_shFstInSec: OLND's shares, luc_2030.csv; ARTIF's own share 1). Updates final in place (environmental/ luc.py LUCModel.solve) and returns it.

```gams
e_landTypes_to_LUclass(runr,LUclass) ..
   v_actLevl(runr,LUclass,"T") =E= sum(LandTypesAll, p_shFstInSec(runr,LUclass,LandTypesAll)
                                                    *v_actLevl(runr,LandTypesAll,"T"));
```

Departures from CAPRI: in form: the classes as their change from CAPRI's 2030 classes by the land types' change, with CAPRI's p_shFstInSec (supply/prep_sim_luc.gms l. 50-63: 1 for ARAC and FRUN in CROP, GRAS in GRSLND, FORE, ARTIF and INLW, which is held; OLND's shares from luc_2030.csv); the same as CAPRI's sum where the 2030 classes are that sum at the 2030 land types.

<a id="e51"></a>
## e_luClassFinal (l. 2438-2441)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/land.py`, `e_luClassFinal`: e_luClassFinal(r, LUclass1) (l. 2438-2441), the row of the final class j: the transitions to j (keys[k][3:] == j) x p_lucAnnualFac_sup; its right-hand side the final area (e_landTypes_to_LUclass).

```gams
e_luClassFinal(runr,LUclass1) ..
   v_actLevl(runr,LUClass1,"T")
   =E=  (sum(luc_to_luClass(lucPos,LUclass1),v_actLevl(runr,LUCpos,"T")*p_lucAnnualFac_sup(lucPos)) ) ;
```

Departures from CAPRI: none.

<a id="e52"></a>
## e_luClassInitial (l. 2446-2450)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/land.py`, `e_luClassInitial`: e_luClassInitial(r, LUclass) (l. 2446-2450), the row of the initial class i over the free transitions idx: the transitions from i (keys[k][:3] == i) x p_lucAnnualFac_sup (fac: the step length for changes, 1 for remaining); its right-hand side the initial area (the model's row not divided by it; luc.py scales the rows by max(1, |b|)).

```gams
e_luClassInitial(runr,LUclass)  $ p_lucPrior("initialLandUse",runr,LUclass,"T")..
  sum(luc_from_luClass(lucPos,LUclass),v_actLevl(runr,LUCpos,"T")*p_lucAnnualFac_sup(lucPos))
  / (p_lucPrior("initialLandUse",runr,LUclass,"T"))
  =E=  1;
```

Departures from CAPRI: in form: the row is not divided by the initial area (the solver scales the rows, environmental/luc.py); the same equation.

<a id="e53"></a>
## e_FocLUC (l. 2454-2460)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/land.py`, `e_FocLUC`: e_FocLUC(r, LUCpos) (l. 2454-2460) with e_derivativeOfGammaLUC (l. 2466-2468), as the problem whose stationarity they are: the negative log posterior density, - sum (alpha - 1) log z - beta m z, z = T / m (CasADi), minimised under e_luClassInitial and e_luClassFinal (their duals CAPRI's v_dualOfLUCfromIniClass and v_dualOfLUCtoCurClass; environmental/luc.py). a1 = alpha - 1, beta_m = beta x m (p_lucPrior_gamma).

```gams
e_FocLUC(runr,LUCpos)..
v_derivativeOfLogDensity(runr,LUCpos)
+ v_derivativeOfLogDensSlak(runr,LUCpos)
+ SUM(LUC_TO_LUclass(LUCpos,LUclass1),v_dualOfLUCtoCurClass(runr,LUclass1))
+ SUM(LUC_FROM_LUclass(LUCpos,LUclass),v_dualOfLUCfromIniClass(runr,LUclass))
=E= 0;
```

Departures from CAPRI: in form: CAPRI's first-order conditions (with e_derivativeOfGammaLUC) as the problem whose stationarity they are, the negative log posterior density minimised under e_luClassInitial and e_luClassFinal; the same solution where the density is a gamma's. CAPRI's slack v_derivativeOfLogDensSlak, fixed at 0 (supply/prep_sim_luc.gms l. 429) and widened only by widen_bounds.gms (l. 128-134) after a failed solve, is not modelled.

<a id="e54"></a>
## LANDSHARE_ (l. 2656-2662)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/lulucf.py`, `LANDSHARE_`: v_landshare(r, FRUN | ARAC | GRAS): permanent and annual crops' shares of cropland, GRAS's of the grassland class (l. 2656-2662). v_actLevl {FRUN, ARAC, GRAS, CROP, GRSLND: 1000 ha}; data_y the same at "Y" (the row's condition, CAPRI's DATA(r, landType, "LEVL", "Y")), by default v_actLevl itself. Returns {land type: share} for the land types with a level.

```gams
LANDSHARE_(RUNR,landTypesNoSlak) $ DATA(RUNR,landTypesNoSlak,"LEVL","Y") ..

   v_landshare(RUNR,landTypesNoSlak) =E=
                    (v_actLevl(RUNR,"FRUN","T")/v_actLevl(RUNR,"CROP","T"))  $ sameas(landTypesNoSlak,"FRUN")
                  + (v_actLevl(RUNR,"ARAC","T")/v_actLevl(RUNR,"CROP","T"))  $ sameas(landTypesNoSlak,"ARAC")
                  + (v_actLevl(RUNR,"GRAS","T")/v_actLevl(RUNR,"grslnd","T"))$ sameas(landTypesNoSlak,"GRAS")
                 ;
```

Departures from CAPRI: where data_y is not given (the accounts after the solve), the row's condition on the land type's level at the solution, not at "Y".

<a id="e55"></a>
## bioMassPerHa_ (l. 2670-2687)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/lulucf.py`, `bioMassPerHa_`: v_BioHisBur(r, "CO2BIO", CROP | GRSLND): the biomass CO2 per ha of cropland and grassland, JRC's stocks of their classes weighted with the land use shares at the solution and the climate zones' shares of total cropland, of grassland and of shrubland, x 44/12 (l. 2670-2687). classes: those with a level (CAPRI: DATA(r, luClass, "LEVL", "Y")). Returns {(CO2BIO, class): t CO2 per ha}.

```gams
    bioMassPerHa_(RUNR,luclass) $ ( luClassAgr(luclass) $ DATA(RUNR,luClass,"LEVL","Y"))..

    v_BioHisBur(RUNR,"CO2BIO",luclass) =E=( sum(climzone,

                                     (   p_biomassJrc(RUNR,"cropland_per",climzone)  * v_landshare(RUNR,"FRUN")
                                      +  p_biomassJrc(RUNR,"cropland",climzone)      * v_landshare(RUNR,"ARAC"))
*                                     ... multiplied with climate share for total cropland (disaggregation not available)
                                      *  p_sharClimLuJRC(RUNR,climzone,"cropland_tot")) * 44/12 ) $sameas(luclass,"crop")

                                  +
                                        (sum(climzone,

                                         p_biomassJrc(RUNR,"grassland",climzone)     * v_landshare(RUNR,"GRAS")
                                      *  p_sharClimLuJRC(RUNR,climzone,"Grassland")
                                      +  p_biomassJrc(RUNR,"shrubland",climzone)     * (1- v_landshare(RUNR,"GRAS"))
                                      *  p_sharClimLuJRC(RUNR,climzone,"Shrubland")) * 44/12)$sameas(luclass,"grslnd")

                                       ;
```

Departures from CAPRI: none.

<a id="e56"></a>
## GWPCO2BIO_ (l. 2717-2721)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/lulucf.py`, `GWPCO2BIO_`: v_CO2EquEmis(r, "CO2BIO"): the transitions' areas x their biomass CO2 per ha (l. 2717-2721), kt CO2.

```gams
    GWPCO2BIO_(RUNR)  ..
*
        v_CO2EquEmis(RUNR,"CO2BIO") =E=
*
              SUM( lucpos, v_actLevl(RUNR,lucpos,"T")* v_CO2EquEmisLucpos(RUNR,"CO2BIO",lucpos) );
```

Departures from CAPRI: none.

<a id="e57"></a>
## GWPCO2BIOlucpos_ (l. 2724-2744)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/lulucf.py`, `GWPCO2BIOlucpos_`: v_CO2EquEmisLucpos(r, "CO2BIO", lucpos): the biomass CO2 per ha of a transition, the initial class's stock released less the final class's taken up (the forest's with the correction factors corf), forest management's on forest remaining forest; cropland and grassland remaining themselves have none (their carbon is CO2SEQ's; l. 2724-2744). Returns {lucpos: t CO2 per ha}.

```gams
    GWPCO2BIOlucpos_(RUNR,lucpos)  ..
*
        v_CO2EquEmisLucpos(RUNR,"CO2BIO",lucpos) =E=
*
*                                                            no agric carbon effects: covered by CO2SEQ from calc_cBalance
              SUM( luc_fromLU_toLU1(lucpos,luClass,luClass1)  $ (not noLucAgr(lucPos)),

                                               (

* ... CO2 release (positive value) in old land use class (BEFORE transition)
                      (  v_BioHisBur(RUNR,"CO2BIO",luclass)
                         * (1 + (v_BioHisBur(runr,"CO2BIOfrom","corf") -1) $ sameas(luclass,"fore") )

* ... CO2 sequestration (negative value there for -) in new land use class (AFTER transition)
                       - v_BioHisBur(RUNR,"CO2BIO",luclass1)
                         * (1 + (v_BioHisBur(runr,"CO2BIOto","corf") -1) $ sameas(luclass1,"fore") )    ) $ (not sameas(lucpos,"forfor"))

*     CO2 sequestration during forest management (remaining class, no LUC)
                   +  v_BioHisBur(RUNR,"CO2BIO","forfor")                                      $ (    sameas(lucpos,"forfor"))

                  ) );
```

Departures from CAPRI: none.

<a id="e58"></a>
## socGrslnd_ (l. 2755-2761)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/lulucf.py`, `socGrslnd_`: v_soilCarbon(r, climzone, "GRSLND"): grassland's soil organic carbon per ha, GRAS's and shrubland's weighted with GRAS's share at the solution (l. 2755-2761), where CAPRI's coefficient has one. p_soilCarbon {(climzone, cols, item): value} of the region. Returns {(climzone, "GRSLND"): t C per ha}.

```gams
socGrslnd_(RUNR,climzone) $ p_soilCarbon(runr,climzone,"grslnd","soc","y") ..

   v_soilCarbon(RUNR,climzone,"grslnd") =E=

                      p_soilCarbon(runr,climzone,"GRAS","soc","y")   * v_landshare(RUNR,"GRAS")
                    + p_soilCarbon(runr,climzone,"SHRU","soc","y")   * (1- v_landshare(RUNR,"GRAS"))
                      ;
```

Departures from CAPRI: none.

<a id="e59"></a>
## SOCFactor_ (l. 2764-2777)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/lulucf.py`, `SOCFactor_`: v_SOCfactor(r, CROP | GRSLND, climzone): the stock change factor of cropland and grassland, JRC's factors of their classes weighted with the land use shares at the solution, x 44/12 (l. 2764-2777), for the (class, climate zone) pairs whose variable has a range (free: set_miti_bounds.gms l. 765-767, CAPRI's factor and the climate share nonzero). Returns {(luClass, climzone): value}.

```gams
SOCFactor_(RUNR,luclass,climzone) $ v_SOCfactor.range(RUNR,luClass,climzone) ..

   v_SOCfactor(RUNR,luClass,climzone) =E=
                   (
                     (  p_SOCfactorJRC(RUNR,climzone,"cropland")     * v_landshare(RUNR,"ARAC")
                      + p_SOCfactorJRC(RUNR,climzone,"cropland_per") * v_landshare(RUNR,"FRUN")
                      ) * 44/12
                   )  $sameas(luClass,"CROP")
                +
                  (
                    (  p_SOCfactorJRC(RUNR,climzone,"grassland")     * v_landshare(RUNR,"GRAS")
                     + p_SOCfactorJRC(RUNR,climzone,"shrubland")     * (1- v_landshare(RUNR,"GRAS"))
                    )  * 44/12
                    ) $sameas(luClass,"grslnd");
```

Departures from CAPRI: none.

<a id="e60"></a>
## GWPCO2SOI_ (l. 2854-2859)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/lulucf.py`, `GWPCO2SOI_`: v_CO2EquEmis(r, "CO2SOI"): the transitions' areas x their soil carbon CO2 per ha (l. 2854-2859), kt CO2.

```gams
    GWPCO2SOI_(RUNR)  ..
*
       v_CO2EquEmis(RUNR,"CO2SOI") =E=
*
               SUM(lucpos, v_actLevl(RUNR,lucpos,"T")
                         * v_CO2EquEmisLucpos(RUNR,"CO2SOI",lucpos) );
```

Departures from CAPRI: none.

<a id="e61"></a>
## GWPCO2SOIlucpos_ (l. 2861-2923)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/lulucf.py`, `GWPCO2SOIlucpos_`: v_CO2EquEmisLucpos(r, "CO2SOI", lucpos): the soil organic carbon CO2 per ha of a transition. From a class with soil carbon data (forest, cropland, grassland): its stock x (its factor x (1 for the transitions among them, 1 to residual land, 0.1 to artificial land) less the final class's factor), over the initial class's climate shares; from residual or artificial land to one of the three: the final class's stock x its factor (x 1, x 0.1) taken up (l. 2861-2923). Returns {lucpos: t CO2 per ha} (CAPRI's stock change factors carry the 44/12).

```gams
    GWPCO2SOIlucpos_(RUNR,lucpos)  ..
*
       v_CO2EquEmisLucpos(RUNR,"CO2SOI",lucpos) =E=
*
*                                                             no agric carbon effects: covered by CO2SEQ from calc_cBalance
               SUM( luc_fromLU_toLU1(lucpos,luClass,luClass1) $ (not noLucAgr(lucPos)) ,

                     (

*     ... CASE 1: previous land use class is a main class (with SOC data)

                   sum (climzone  ,

*          -- soil carbon stock in the previous land use class
                    v_soilCarbon(RUNR,climzone,luClass)

                 *(
*             - factor in previous land use...
                    v_SOCfactor(RUNR,luclass,climzone)
*                   ... modified by special loss/gain factor:
*                            100% release when mainLuc (gains in new land use are considered below)
                        * (1 $ mainluc(lucpos)
*                            100% release when to resLnd (and no gains at all)
                        +  1 $ (sameas(lucpos,"FORRES") or sameas(lucpos,"CRPRES") or sameas(lucpos,"GRSRES"))
*                            10% release when to ARTIF (and no other gains at all)
                           + .1 $ (sameas(lucpos,"FORART") or sameas(lucpos,"CRPART") or sameas(lucpos,"GRSART")))


*              - minus factor after land use change (for gains to be considered, only for mainLUC)
                 -  v_SOCfactor(RUNR,luclass1,climzone) $ (luClassMain(luclass) )
                   )
*          -- weighted with climate shares
                  * p_soilCarbon(RUNR,climzone,luClass,"climsh","Y")

                          )  $ luClassMain(luclass)

*     ... CASE 2: land use change from resland and artif (no SOC data): sequestration under new land use class (with SOC data)

              +    sum(climzone  ,

*          -- soil carbon stock in the new land use class (gains, hence minus)

                   -v_soilCarbon(RUNR,climzone,luClass1)

*              - factor after land use change (hence minus, as these are gains)
                * (v_SOCfactor(RUNR,luclass1,climzone)

*                 ... modified by special loss/gain factor
*                            100% gain when from resLnd

                         *(  1 $ (sameas(lucpos,"RESFOR") or sameas(lucpos,"RESCRP") or sameas(lucpos,"RESGRS"))
*                            10% gain when from artif
                         +  .1 $ (sameas(lucpos,"ARTFOR") or sameas(lucpos,"ARTCRP") or sameas(lucpos,"ARTGRS"))
                           )
                     )

*          -- weighted with climate shares
                  * p_soilCarbon(RUNR,climzone,luClass1,"climsh","Y")

*                   Following set is smaller than "not luClassMain" as transitions from/to wetlnd and RESART/ARTRES have missing SOC data
                         )  $ (sameas(lucpos,"RESFOR") or sameas(lucpos,"RESCRP") or sameas(lucpos,"RESGRS")or
                              sameas(lucpos,"ARTFOR") or sameas(lucpos,"ARTCRP") or sameas(lucpos,"ARTGRS"))
                  )  );
```

Departures from CAPRI: none.

<a id="e62"></a>
## GWPN2OSOI_ (l. 2927-2929)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/lulucf.py`, `GWPN2OSOI_`: v_CO2EquEmis(r, "N2OSOI"): the N2O of the soil carbon lost, CO2SOI / the C:N ratio x 12/28 x 1% (IPCC 2006 vol. 4 eq. 11.8; l. 2927-2929), kt N2O; 0 without a C:N ratio (the row's condition).

```gams
 GWPN2OSOI_(RUNR) $ p_CN(RUNR) ..
*
       v_CO2EquEmis(RUNR,"N2OSOI") =E=  v_CO2EquEmis(RUNR,"CO2SOI") / p_CN(RUNR) * 12/28 * 0.01;
```

Departures from CAPRI: none.

<a id="e63"></a>
## GWPCO2BUR_ (l. 2934-2940)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/lulucf.py`, `GWPCO2BUR_`: v_CO2EquEmis(r, "CO2BUR"): the transitions' areas x their burning CO2 per ha (l. 2934-2940), kt CO2.

```gams
    GWPCO2BUR_(RUNR)  ..
*
       v_CO2EquEmis(RUNR,"CO2BUR") =E=
*
              SUM( lucpos  ,
                  v_actLevl(RUNR,lucpos,"T")* v_BioHisBur(RUNR,"CO2BUR",lucpos)
                  );
```

Departures from CAPRI: none.

<a id="e64"></a>
## GWPCH4BUR_ (l. 2943-2949)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/lulucf.py`, `GWPCH4BUR_`: v_CO2EquEmis(r, "CH4BUR"): the transitions' areas x their burning CH4 per ha (l. 2943-2949), kt CH4.

```gams
    GWPCH4BUR_(RUNR)  ..
*
       v_CO2EquEmis(RUNR,"CH4BUR") =E=
*
              SUM( lucpos  ,
                  v_actLevl(RUNR,lucpos,"T")* v_BioHisBur(RUNR,"CH4BUR",lucpos)
                  );
```

Departures from CAPRI: none.

<a id="e65"></a>
## GWPN2OBUR_ (l. 2952-2958)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/lulucf.py`, `GWPN2OBUR_`: v_CO2EquEmis(r, "N2OBUR"): the transitions' areas x their burning N2O per ha (l. 2952-2958), kt N2O.

```gams
    GWPN2OBUR_(RUNR)  ..
*
       v_CO2EquEmis(RUNR,"N2OBUR") =E=
*
              SUM( lucpos  ,
                  v_actLevl(RUNR,lucpos,"T")* v_BioHisBur(RUNR,"N2OBUR",lucpos)
                  );
```

Departures from CAPRI: none.

<a id="e66"></a>
## GWPCO2HIS_ (l. 2965-2976)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/lulucf.py`, `GWPCO2HIS_`: v_CO2EquEmis(r, "CO2HIS"): the drained organic soils' CO2, the transitions' areas into each final class x (grassland: GRAS's share) x the class's CO2HIS per ha, less the idled histosols' share (l. 2965-3000), kt CO2. idle {CROP | GRSLND: v_Miti(iHisCr | IHISGR, fallow, N2OHIS) x (1 - QEmitt), where the option has a MaxShare}.

```gams
     GWPCO2HIS_(RUNR)  ..
*
        v_CO2EquEmis(RUNR,"CO2HIS") =E=
*
              SUM( luc_to_luClass(lucpos,luClass1),
                    v_actLevl(RUNR,lucpos,"T")
*                  GRSLND other than GRAS is not used by definition:
                  *(1 + (v_landshare(RUNR,"GRAS")-1) $ sameas(luCLass1, "grslnd"))
                  * v_BioHisBur(RUNR,"CO2HIS",luclass1)
*                                           -- possible set aside of histosols
*                                              NOTE: for historical reasons the target emission
*                                                    is set to "N2OHIS" (not CO2HIS or CH4HIS)
...
$else.wet1
*                       Current specification without distinction may be run in in two variants (but without endogenous choice):
*                       (1) iHisCr = combinaiton of compulsory rewetting + idling (default specification)
*                       (2) iHisCr = no rewetting, only idling (specification upto r9954, now only sensitivity run))
*                       NOTE: The "QEmitt" entry may be set in a policy file >0 (e.g. = 0.5)
                  *(1 - v_Miti(RUNR,"iHisCr","fallow","N2OHIS")*(1-p_ghgMiti(RUNR,"iHisCr","fallow","N2OHIS","QEmitt"))
                        $ (p_ghgMiti(RUNR,"iHisCr","fallow","N2OHIS","MaxShare") $ sameas("CROP",luClass1))
                      - v_Miti(RUNR,"IHISGR","fallow","N2OHIS")*(1-p_ghgMiti(RUNR,"iHisGr","fallow","N2OHIS","QEmitt"))
                        $ (p_ghgMiti(RUNR,"IHISGR","fallow","N2OHIS","MaxShare") $ sameas("GRSLND",luClass1))
                      )
$endif.wet1
                  );
```

Departures from CAPRI: none.

<a id="e67"></a>
## GWPCH4HIS_ (l. 3004-3015)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/lulucf.py`, `GWPCH4HIS_`: v_CO2EquEmis(r, "CH4HIS"): the drained organic soils' CH4, as GWPCO2HIS_ with the class's CH4HIS per ha (l. 3004-3039), kt CH4.

```gams
      GWPCH4HIS_(RUNR)  ..
*
        v_CO2EquEmis(RUNR,"CH4HIS") =E=
*
              SUM( luc_to_luClass(lucpos,luClass1),
                    v_actLevl(RUNR,lucpos,"T")
*                  GRSLND other than GRAS is not used by definition:
                  *(1 + (v_landshare(RUNR,"GRAS")-1) $ sameas(luCLass1, "grslnd"))
                  * v_BioHisBur(RUNR,"CH4HIS",luclass1)
*                                           -- possible set aside of histosols
*                                              NOTE: for historical reasons the target emission
*                                                    is set to "N2OHIS" (not CH4HIS or CH4HIS)
...
$else.wet1
*                       Current specification without distinction may be run in in two variants (but without endogenous choice):
*                       (1) iHisCr = combinaiton of compulsory rewetting + idling (default specification)
*                       (2) iHisCr = no rewetting, only idling (specification upto r9954, now only sensitivity run))
*                       NOTE: The "QEmitt" entry may be set in a policy file >0 (e.g. = 0.5)
                  *(1 - v_Miti(RUNR,"iHisCr","fallow","N2OHIS")*(1-p_ghgMiti(RUNR,"iHisCr","fallow","N2OHIS","QEmitt"))
                        $ (p_ghgMiti(RUNR,"iHisCr","fallow","N2OHIS","MaxShare") $ sameas("CROP",luClass1))
                      - v_Miti(RUNR,"IHISGR","fallow","N2OHIS")*(1-p_ghgMiti(RUNR,"iHisGr","fallow","N2OHIS","QEmitt"))
                        $ (p_ghgMiti(RUNR,"IHISGR","fallow","N2OHIS","MaxShare") $ sameas("GRSLND",luClass1))
                      )
$endif.wet1
                  );
```

Departures from CAPRI: none.

<a id="e68"></a>
## GWPCH4ENT_ (l. 3074-3076)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/methane.py`, `GWPCH4ENT_`: GWPCH4ENT_(r) (l. 3074-3076) for one animal: heads x GWPCH4ENTaact_ (kg per head) / 1e6, kt CH4 (CAPRI: v_actLevl (1000 head) x v_CO2EquEmisAact x 0.001, in CO2-eq; the accounts multiply by GWP(CH4)).

```gams
GWPCH4ENT_(RUNR)..   v_CO2EquEmis(RUNR,"CH4ENT") =E=
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/methane.py](#m-capri-mod-supply-equations-supply-model-methane-py)).

<a id="e69"></a>
## GWPCH4ENTaact_ (l. 3078-3092)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/methane.py`, `GWPCH4ENTaact_`: GWPCH4ENTaact_(r, a, A) (l. 3078-3092) for a non-cattle animal (CAPRI's tier 1): the enteric CH4 per head EMISCALC(CH4ENT) (kg) x the options' factors: nitr, the nitrate's (1 - 10% per point of the ration's dry matter, NITRATE_CH4_REDUCTION), supp, the supplements' (environmental_module.py supp_ch4).

```gams
GWPCH4ENTaact_(RUNR,MAACT,A)  ..  v_CO2EquEmisAact(RUNR,MAACT,"CH4ENT",A) =E=
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/methane.py](#m-capri-mod-supply-equations-supply-model-methane-py)).

<a id="e70"></a>
## GWPCH4MAN_ (l. 3134-3136)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/methane.py`, `GWPCH4MAN_`: GWPCH4MAN_(r) (l. 3134-3136) with GWPCH4MANaact_ (l. 3138-3148) for one animal: heads x CAPRI's manure CH4 per head EMISCALC(CH4MAN) (kg) / 1e6, kt CH4; the anaerobic digestion's change: GWPCH4MAN_miti.

```gams
GWPCH4MAN_(RUNR)..   v_CO2EquEmis(RUNR,"CH4MAN") =E=
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/methane.py](#m-capri-mod-supply-equations-supply-model-methane-py)).

<a id="e71"></a>
## GWPCH4RIC_ (l. 3161-3169)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/methane.py`, `GWPCH4RIC_`: GWPCH4RIC_(r) (l. 3161-3169): rice's CH4, kt: PARI's level (1000 ha) x EMISCALC (kg CH4 per ha; CAPRI's IPCC default, envind/gases.gms l. 453) x 0.001 x the rice options' MC_GHG_Miti_Factor.

```gams
    GWPCH4RIC_(RUNR)  ..
*
        v_CO2EquEmis(RUNR,"CH4RIC") =E=
*
             SUM( (R_RAGG(RUNR,MSACT),A) $ ( p_technFact(RUNR,"PARI","LEVL",A) ),
                v_actLevl(RUNR,"PARI",A)
                * (EMISCALC(RUNR,"PARI",A,"CH4RIC","Y") * 0.001
*                 Influence of Mitigation Technologies
                * (MC_GHG_Miti_Factor("PARI","CH4RIC"))));
```

In CAPRI-MOD's notation: x_PARI x e x 0.001 x f. Departures from CAPRI: one technology (the model's PARI is CAPRI's, technology T); the rice option COMB2_RICE is not a column of the model, so f is its factor at NOC's share 1 (= 1; CAPRI's 2030 reference and Green Deal step both report PARI's CH4RIC at 200 kg per ha in every unit, so neither adopts it).

Departures from CAPRI: one technology (the model's PARI is CAPRI's, technology T); the rice option COMB2_RICE is not a column of the model, so f is its factor at NOC's share 1 (= 1; CAPRI's 2030 reference and Green Deal step both report PARI's CH4RIC at 200 kg per ha in every unit, so neither adopts it).

<a id="e72"></a>
## GRAZN_ (l. 3192-3196)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_flow.py`, `GRAZN_`: GRAZN_ (l. 3192-3196): the losses at grazing, L(g, Graz) = tsg x graz_g; N2 none.

```gams
GRAZN_(RUNR,MAACT,emmat_N)..
v_emiloss(RUNR,MAACT,emmat_N,"Graz") =E=   sum(R_RAGG(RUNR,MSACT), p_Nemidat(MSACT,MAACT,"N","TypeShare","Graz")
                                     * p_Nemidat(MSACT,MAACT,emmat_N,"LossHous","Graz"));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n_flow.py](#m-capri-mod-supply-equations-supply-model-n-flow-py)).

<a id="e73"></a>
## HOUSN_ (l. 3200-3218)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_flow.py`, `HOUSN_`: HOUSN_ (l. 3200-3218): the losses in housing, NH3 and NOX first, N2O after their removal; N2 none.

```gams
HOUSN_(RUNR,MAACT,emmat_N)..
v_emiloss(RUNR,MAACT,emmat_N,"Hous") =E=  sum(R_RAGG(RUNR,MSACT), (1. - p_Nemidat(MSACT,MAACT,"N","TypeShare","Graz")
                                      - (v_emiloss(RUNR,MAACT,"NH3","Hous") + v_emiloss(RUNR,MAACT,"NOX","Hous")) $ sameas(emmat_N,"N2O") )
                                     * p_Nemidat(MSACT,MAACT,emmat_N,"LossHous","av")
                                     * (1 - sum(mitihous $  map_gas_tag(emmat_N,mitihous),
                                          + p_ghgMiti(RUNR,MAACT,"LowEmHous","othImpact",mitihous) * v_Miti(RUNR,MAACT,"LowEmHous","NH3MAN")
                                          + p_ghgMiti(RUNR,MAACT,"AirPur","othImpact",mitihous) * v_Miti(RUNR,MAACT,"AirPur","NH3MAN")
                                          + p_ghgMiti(RUNR,MAACT,"AirPurCovLow","othImpact",mitihous) * v_Miti(RUNR,MAACT,"AirPurCovLow","NH3MAN")
                                          + p_ghgMiti(RUNR,MAACT,"AirPurCovLowC","othImpact",mitihous) * v_Miti(RUNR,MAACT,"AirPurCovLowC","NH3MAN")
                                          + p_ghgMiti(RUNR,MAACT,"AirPurCovHigh","othImpact",mitihous) * v_Miti(RUNR,MAACT,"AirPurCovHigh","NH3MAN")
                                          + p_ghgMiti(RUNR,MAACT,"ManAcid","othImpact",mitihous) * v_Miti(RUNR,MAACT,"ManAcid","NH3MAN")))
                                     * (1-(v_Miti(RUNR,MAACT,"Ad_AnCh","CH4MAN")
                                     * p_ghgMiti(RUNR,MAACT,"AD_AnCh","OthImpact","N2OHOU")) $ sameas(emmat_N,"N2O")));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n_flow.py](#m-capri-mod-supply-equations-supply-model-n-flow-py)).

<a id="e74"></a>
## STORN_ (l. 3222-3242)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_flow.py`, `STORN_`: STORN_ (l. 3222-3242): the losses in storage, N2 after NH3 and NOX; hous = the housing losses' sum.

```gams
STORN_(RUNR,MAACT,nmat)..
v_emiloss(RUNR,MAACT,nmat,"Stor") =E= sum(R_RAGG(RUNR,MSACT), (1. - p_Nemidat(MSACT,MAACT,"N","TypeShare","Graz")
                                     - SUM(emmat_N, v_emiLoss(RUNR,MAACT,emmat_N,"Hous"))
                                     - (v_emiloss(RUNR,MAACT,"NH3","Stor") + v_emiloss(RUNR,MAACT,"NOX","Stor")) $ sameas(nmat,"N2"))
                                      * p_Nemidat(MSACT,MAACT,nmat,"LossStor","av")
                                      * (1 - sum(mitistor $  map_gas_tag(nmat,mitistor),
                                          + p_ghgMiti(RUNR,MAACT,"CovStorLow","othImpact",mitistor) * v_Miti(RUNR,MAACT,"CovStorLow","NH3MAN")
                                          + p_ghgMiti(RUNR,MAACT,"CovStorLowCon","othImpact",mitistor) * v_Miti(RUNR,MAACT,"CovStorLowCon","NH3MAN")
                                          + p_ghgMiti(RUNR,MAACT,"CovStorHigh","othImpact",mitistor) * v_Miti(RUNR,MAACT,"CovStorHigh","NH3MAN")
                                          + p_ghgMiti(RUNR,MAACT,"AirPurCovLow","othImpact",mitistor) * v_Miti(RUNR,MAACT,"AirPurCovLow","NH3MAN")
                                          + p_ghgMiti(RUNR,MAACT,"AirPurCovLowC","othImpact",mitistor) * v_Miti(RUNR,MAACT,"AirPurCovLowC","NH3MAN")
                                          + p_ghgMiti(RUNR,MAACT,"AirPurCovHigh","othImpact",mitistor) * v_Miti(RUNR,MAACT,"AirPurCovHigh","NH3MAN")
                                          + p_ghgMiti(RUNR,MAACT,"LowEmHous","othImpact",mitistor) * v_Miti(RUNR,MAACT,"LowEmHous","NH3MAN")
                                          + p_ghgMiti(RUNR,MAACT,"ManAcid","othImpact",mitistor) * v_Miti(RUNR,MAACT,"ManAcid","NH3MAN")))
                                      * (1 - (v_Miti(RUNR,MAACT,"Ad_AnCh","CH4MAN")
                                       * (p_ghgMiti(RUNR,MAACT,"AD_AnCh","OthImpact","NH3STO") $ sameas(nmat,"NH3")
                                        + p_ghgMiti(RUNR,MAACT,"AD_AnCh","OthImpact","NOXSTO") $ sameas(nmat,"NOX")))));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n_flow.py](#m-capri-mod-supply-equations-supply-model-n-flow-py)).

<a id="e75"></a>
## RUNHOUSN_ (l. 3246-3261)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_flow.py`, `RUNHOUSN_`: RUNHOUSN_ (l. 3246-3261): the runoff from housing and storage.

```gams
RUNHOUSN_(RUNR,MAACT)..
v_emiloss(RUNR,MAACT,"N","RunHous") =E= sum(R_RAGG(RUNR,MSACT),(1. - p_Nemidat(MSACT,MAACT,"N","TypeShare","Graz")
                                     - SUM(emmat_N1, v_emiLoss(RUNR,MAACT,emmat_N1,"Hous"))
                                     - SUM(nmat, v_emiLoss(RUNR,MAACT,nmat,"Stor")))
                                      * p_Nemidat(RUNR,MAACT,"N","Runoff","av")
                                      * (1 - p_ghgMiti(RUNR,MAACT,"LowEmHous","othImpact","no3runh") * v_Miti(RUNR,MAACT,"LowEmHous","NH3MAN")
                                           - p_ghgMiti(RUNR,MAACT,"CovStorLow","othImpact","no3runh") * v_Miti(RUNR,MAACT,"CovStorLow","NH3MAN")
                                           - p_ghgMiti(RUNR,MAACT,"CovStorLowCon","othImpact","no3runh") * v_Miti(RUNR,MAACT,"CovStorLowCon","NH3MAN")
                                           - p_ghgMiti(RUNR,MAACT,"CovStorHigh","othImpact","no3runh") * v_Miti(RUNR,MAACT,"CovStorHigh","NH3MAN")
                                           - p_ghgMiti(RUNR,MAACT,"ManStorCon","othImpact","no3runh") * v_Miti(RUNR,MAACT,"ManStorCon","NH3MAN")
                                           - p_ghgMiti(RUNR,MAACT,"AirPurCovLowC","othImpact","no3runh") * v_Miti(RUNR,MAACT,"AirPurCovLowC","NH3MAN")
                                           - p_ghgMiti(RUNR,MAACT,"AirPurCovHigh","othImpact","no3runh") * v_Miti(RUNR,MAACT,"AirPurCovHigh","NH3MAN")));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n_flow.py](#m-capri-mod-supply-equations-supply-model-n-flow-py)).

<a id="e76"></a>
## RUNSURFN_ (l. 3266-3290)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_flow.py`, `RUNSURFN_`: RUNSURFN_ (l. 3266-3290): the runoff from grazing and application; the application options' own runoff effect enters the first crop factor.

```gams
RUNSURFN_(RUNR,MAACT)..
v_emiloss(RUNR,MAACT,"N","RunSurf") =E= sum(R_RAGG(RUNR,MSACT), ( p_Nemidat(MSACT,MAACT,"N","TypeShare","Graz")
                                     *(1.- SUM(emmat_N1, v_emiLoss(RUNR,MAACT,emmat_N1,"Graz")))
                                     +(1. - p_Nemidat(MSACT,MAACT,"N","TypeShare","Graz")
                                     - SUM(nmat, v_emiLoss(RUNR,MAACT,nmat,"Hous")
                                                     +v_emiLoss(RUNR,MAACT,nmat,"Stor") )
                                     - v_emiLoss(RUNR,MAACT,"N","RunHous")))
                                     * p_Nemidat(RUNR,MAACT,"N","Runoff","Surf")
                                     * (1 - p_ghgMiti(RUNR,"catc","WinterCov","othImpact","no3mrun") * v_Miti(RUNR,"CATC","WinterCov","CO2SEQ")
                                          - sum(mitiTechTill,p_ghgMiti(RUNR,"cropMiti",mitiTechTill,"othImpact","no3mrun") * v_Miti(RUNR,"cropMiti",mitiTechTill,"CO2SEQ"))
                                          - sum(AllTechFert,(v_Miti(RUNR,"CropMiti",AllTechFert,"N2OMAN") + v_Miti(RUNR,"CropMiti",AllTechFert,"N2OMAN2")
                                                            + p_ghgMiti(RUNR,"cropMiti",AllTechFert,"n2oman","iniShareAECM"))
                                             * (p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","no3mrun")
                                             + p_ghgMiti(MSACT,"cropMiti",AllTechFert,"othImpact","no3mrun") $ (not p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","no3mrun"))))
                                          - p_ghgMiti(RUNR,MAACT,"AmmAppHE","othImpact","no3mrun") * v_Miti(RUNR,MAACT,"AmmAppHE","NH3APP")
                                          - p_ghgMiti(RUNR,MAACT,"AmmAppLE","othImpact","no3mrun") * v_Miti(RUNR,MAACT,"AmmAppLE","NH3APP"))
                                     * (1 - sum(mitiTechBuff, p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","no3mrun") * v_Miti(RUNR,"cropMiti",mitiTechBuff,"no3man"))
                                          - sum(mitiTechBiod, p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"othImpact","no3run") * v_Miti(RUNR,"cropMiti",mitiTechBiod,"BioDiv"))));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n_flow.py](#m-capri-mod-supply-equations-supply-model-n-flow-py)).

<a id="e77"></a>
## RUNSURFN_buffFactor (l. 3289-3290)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_flow.py`, `RUNSURFN_buffFactor`: RUNSURFN_'s and APPLN_'s second crop factor (l. 3289-3290, 3313-3314): 1 - sum over the buffer strips' classes of othImpact no3mrun x v_Miti(cropMiti, class, NO3MAN) - sum over the landscape features of othImpact no3run x v_Miti(cropMiti, feature, BioDiv); losses' m_runsurf[1], and a factor of m_appl_run. no3mrun, v_Miti: sequences over the classes, no3run_biod, v_Miti_biod over the features (floats or CasADi expressions, empty where off).

```gams
* (1 - sum(mitiTechBuff, p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","no3mrun") * v_Miti(RUNR,"cropMiti",mitiTechBuff,"no3man"))
     - sum(mitiTechBiod, p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"othImpact","no3run") * v_Miti(RUNR,"cropMiti",mitiTechBiod,"BioDiv"))));
```

Departures from CAPRI: none.

<a id="e78"></a>
## APPLN_ (l. 3295-3327)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_flow.py`, `APPLN_`: APPLN_ (l. 3295-3327): the losses at application, N2O after NH3 and NOX inside the bracket; ro = 1 - run_surf x m_appl_run; N2 none.

```gams
APPLN_(RUNR,MAACT,emmat_N)..
v_emiloss(RUNR,MAACT,emmat_N,"Appl") =E= sum(R_RAGG(RUNR,MSACT), (1. - p_Nemidat(MSACT,MAACT,"N","TypeShare","Graz")
                                     - SUM(nmat, v_emiLoss(RUNR,MAACT,nmat,"Hous")
                                                     +v_emiLoss(RUNR,MAACT,nmat,"Stor") )
                                     - v_emiLoss(RUNR,MAACT,"N","RunHous")
                                     - (v_emiloss(RUNR,MAACT,"NH3","Appl") + v_emiloss(RUNR,MAACT,"NOX","Appl")) $ sameas(emmat_N,"N2O") )
                                     * (1. - p_Nemidat(RUNR,MAACT,"N","Runoff","Surf")
                                     * (1 - p_ghgMiti(RUNR,"catc","WinterCov","othImpact","no3mrun") * v_Miti(RUNR,"CATC","WinterCov","CO2SEQ")
                                          - p_ghgMiti(RUNR,"cropMiti","NoTill","othImpact","no3mrun") * v_Miti(RUNR,"cropMiti","NoTill","CO2SEQ")
                                          - sum(AllTechFert,(v_Miti(RUNR,"CropMiti",AllTechFert,"N2OMAN") + v_Miti(RUNR,"CropMiti",AllTechFert,"N2OMAN2")
                                                            + p_ghgMiti(RUNR,"cropMiti",AllTechFert,"n2oman","iniShareAECM"))
                                             * (p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","no3mrun")
                                             + p_ghgMiti(MSACT,"cropMiti",AllTechFert,"othImpact","no3mrun") $ (not p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","no3mrun")))))
                                     * (1 - sum(mitiTechBuff, p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","no3mrun") * v_Miti(RUNR,"cropMiti",mitiTechBuff,"no3man"))
                                          - sum(mitiTechBiod, p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"othImpact","no3run") * v_Miti(RUNR,"cropMiti",mitiTechBiod,"BioDiv"))))
                                     *  p_Nemidat(MSACT,MAACT,emmat_N,"LossAppl","av")
                                     * (1 - sum(mitiappl $  map_gas_tag(emmat_N,mitiappl),
                                          + p_ghgMiti(RUNR,MAACT,"AmmAppHE","othImpact",mitiappl) * v_Miti(RUNR,MAACT,"AmmAppHE","NH3APP")
                                          + p_ghgMiti(RUNR,MAACT,"AmmAppLE","othImpact",mitiappl) * v_Miti(RUNR,MAACT,"AmmAppLE","NH3APP"))
                                          - sum(AllTechFert,(v_Miti(RUNR,"CropMiti",AllTechFert,"N2OMAN") + v_Miti(RUNR,"CropMiti",AllTechFert,"N2OMAN2")
                                                            + p_ghgMiti(RUNR,"cropMiti",AllTechFert,"n2oman","iniShareAECM"))
                                            * ((p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","N2OAPP")
                                            + p_ghgMiti(MSACT,"cropMiti",AllTechFert,"othImpact","N2OAPP") $ (not p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","N2OAPP"))) $ (sameas(emmat_N,"n2o"))
                                            + (p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NH3APP")
                                            + p_ghgMiti(MSACT,"cropMiti",AllTechFert,"othImpact","NH3APP") $ (not p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NH3APP"))) $ (sameas(emmat_N,"nh3"))
                                            + (p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NOXAPP")
                                            + p_ghgMiti(MSACT,"cropMiti",AllTechFert,"othImpact","NOXAPP") $ (not p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NOXAPP"))) $ (sameas(emmat_N,"nox"))))
                                         - (p_ghgMiti(RUNR,MAACT,"AD_Anch","othImpact","N2OAPP")* v_Miti(RUNR,MAACT,"AD_Anch","CH4MAN")) $ (sameas(emmat_N,"n2o"))));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n_flow.py](#m-capri-mod-supply-equations-supply-model-n-flow-py)).

<a id="e79"></a>
## RUNTOTN_ (l. 3331-3333)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_flow.py`, `RUNTOTN_`: RUNTOTN_ (l. 3331-3333): the total runoff.

```gams
RUNTOTN_(RUNR,MAACT)..
v_emiloss(RUNR,MAACT,"N","Runtot") =E= v_emiLoss(RUNR,MAACT,"N","RunHous") + v_emiLoss(RUNR,MAACT,"N","RunSurf") ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n_flow.py](#m-capri-mod-supply-equations-supply-model-n-flow-py)).

<a id="e80"></a>
## RUNTOTNETF_ (l. 3335-3350)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_flow.py`, `RUNTOTNETF_`: RUNTOTNETF_ (l. 3335-3350): the runoff of mineral N, (1 - the gaseous losses) x run_surf x the crop factors.

```gams
RUNTOTNETF_(RUNR)..
v_emiloss(RUNR,"NETF","N","Runtot") =E= sum(R_RAGG(RUNR,MSACT),
                                        (1 - sum(emmat_N, v_emiloss(RUNR,"NETF",emmat_N,"Gastot")))
                                        * p_Nemidat(RUNR,"NETF","N","Runoff","Surf")
                                        * (1 - p_ghgMiti(RUNR,"catc","WinterCov","othImpact","no3srun")
                                             * v_Miti(RUNR,"CATC","WinterCov","CO2SEQ")
                                             - sum(mitiTechTill,p_ghgMiti(RUNR,"cropMiti",mitiTechTill,"othImpact","no3srun")
                                             * v_Miti(RUNR,"cropMiti",mitiTechTill,"CO2SEQ"))
                                             - sum(AllTechFert,(v_Miti(RUNR,"CropMiti",AllTechFert,"N2OSYN") + v_Miti(RUNR,"CropMiti",AllTechFert,"N2OSYN2")
                                                               + p_ghgMiti(RUNR,"cropMiti",AllTechFert,"n2osyn","iniShareAECM"))
                                             * (p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NO3SRUN")
                                             + p_ghgMiti(MSACT,"cropMiti",AllTechFert,"othImpact","NO3SRUN") $ (not p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NO3SRUN")))))
                                        * (1 - sum(mitiTechBuff, p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","no3srun")
                                             * v_Miti(RUNR,"cropMiti",mitiTechBuff,"no3syn"))
                                             - sum(mitiTechBiod, p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"othImpact","no3run") * v_Miti(RUNR,"cropMiti",mitiTechBiod,"BioDiv"))));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n_flow.py](#m-capri-mod-supply-equations-supply-model-n-flow-py)).

<a id="e81"></a>
## RUNTOTNETF_buffFactor (l. 3348-3350)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_flow.py`, `RUNTOTNETF_buffFactor`: RUNTOTNETF_'s second crop factor (l. 3348-3350): 1 - sum over the buffer strips' classes of othImpact no3srun x v_Miti(cropMiti, class, NO3SYN) - sum over the landscape features of othImpact no3run x v_Miti(cropMiti, feature, BioDiv); netf's m_run is the product of the two factors. no3srun, v_Miti: sequences over the classes (envind/bufferStrips.gms), no3run_biod, v_Miti_biod over the features (envind/landscape.gms); floats or CasADi expressions, empty where the option is off.

```gams
* (1 - sum(mitiTechBuff, p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","no3srun")
     * v_Miti(RUNR,"cropMiti",mitiTechBuff,"no3syn"))
     - sum(mitiTechBiod, p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"othImpact","no3run") * v_Miti(RUNR,"cropMiti",mitiTechBiod,"BioDiv"))));
```

Departures from CAPRI: none.

<a id="e82"></a>
## GASRUNTOTN_ (l. 3354-3359)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_flow.py`, `GASRUNTOTN_`: GASRUNTOTN_ (l. 3354-3359): every gaseous loss at every stage plus the runoff.

```gams
GASRUNTOTN_(RUNR,MAACT)..
v_emiloss(RUNR,MAACT,"N","GasRuntot") =E= SUM(nmat, v_emiLoss(RUNR,MAACT,nmat,"Graz")
                                                       + v_emiLoss(RUNR,MAACT,nmat,"Hous") + v_emiLoss(RUNR,MAACT,nmat,"Stor")
                                                       + v_emiLoss(RUNR,MAACT,nmat,"Appl"))
                                                       + v_emiLoss(RUNR,MAACT,"N","RunHous") + v_emiLoss(RUNR,MAACT,"N","RunSurf");
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n_flow.py](#m-capri-mod-supply-equations-supply-model-n-flow-py)).

<a id="e83"></a>
## GASRUNTOTNETF_ (l. 3361-3363)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_flow.py`, `GASRUNTOTNETF_`: GASRUNTOTNETF_ (l. 3361-3363): the gaseous losses plus the runoff of mineral N.

```gams
GASRUNTOTNETF_(RUNR)..
v_emiloss(RUNR,"NETF","N","GasRuntot") =E= SUM(emmat_n, v_emiLoss(RUNR,"NETF",emmat_n,"GasTot"))  + v_emiLoss(RUNR,"NETF","N","RunTot");
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n_flow.py](#m-capri-mod-supply-equations-supply-model-n-flow-py)).

<a id="e84"></a>
## GASTOTNETF_ (l. 3368-3394)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_flow.py`, `GASTOTNETF_`: GASTOTNETF_ (l. 3368-3394): the gaseous losses of mineral N, N2O after NH3 and NOX.

```gams
GASTOTNETF_(RUNR,emmat_N)..
v_emiloss(RUNR,"NETF",emmat_N,"Gastot") =E= (1 - (v_emiloss(RUNR,"NETF","NH3","Gastot") + v_emiloss(RUNR,"NETF","NOX","Gastot"))
                                                 $ (sameas(emmat_N,"n2o")))
                                            * sum(R_RAGG(RUNR,MSACT),p_Nemidat(MSACT,"NETF",emmat_N,"LossAppl","AV")
                                            * (1.
                                               - (v_Miti(RUNR,"CropMiti","UreaSubst","NH3SYN")
                                               * (p_ghgMiti(RUNR,"cropMiti","UreaSubst","othImpact","NH3SYN")
                                               + p_ghgMiti(MSACT,"cropMiti","UreaSubst","othImpact","NH3SYN")
                                               $ (not p_ghgMiti(RUNR,"cropMiti","UreaSubst","othImpact","NH3SYN")))) $ (sameas(emmat_N,"nh3"))
                                               - sum(AllTechFert,(v_Miti(RUNR,"CropMiti",AllTechFert,"N2OSYN")
                                                                + v_Miti(RUNR,"CropMiti",AllTechFert,"N2OSYN2")
                                                                + p_ghgMiti(RUNR,"cropMiti",AllTechFert,"n2osyn","iniShareAECM"))
                                               * (( p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NH3SYN")
                                                  + p_ghgMiti(MSACT,"cropMiti",AllTechFert,"othImpact","NH3SYN")
                                                  $ (not p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NH3SYN"))) $ (sameas(emmat_N,"nh3"))
                                                 +( p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NOXSYN")
                                                  + p_ghgMiti(MSACT,"cropMiti",AllTechFert,"othImpact","NOXSYN")
                                                  $ (not p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NOXSYN"))) $ (sameas(emmat_N,"nox"))
                                                 +( p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","N2OSYN")
                                                  + p_ghgMiti(MSACT,"cropMiti",AllTechFert,"othImpact","N2OSYN")
                                                  $ (not p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","N2OSYN"))) $ (sameas(emmat_N,"n2o"))))
                                              - sum(mitiTechTill,p_ghgMiti(RUNR,"cropMiti",mitiTechTill,"othImpact","n2osyn")
                                              *     v_Miti(RUNR,"cropMiti",mitiTechTill,"CO2SEQ")) $ (sameas(emmat_N,"n2o"))
                                             ));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n_flow.py](#m-capri-mod-supply-equations-supply-model-n-flow-py)).

<a id="e85"></a>
## LEACHN_ (l. 3399-3425)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_flow.py`, `LEACHN_`: v_nitrBalance(RUNR, "Leach") (LEACHN_, l. 3399-3425), the leaching share of the soil surplus, with B2 held at CAPRI's ini run: leach_ini x B1 / B1_ini (leach_ini where B1_ini is not positive); without CAPRI's ini share, leach_base x B1; None without either (n_leaching_region.csv).

```gams
LEACHN_(RUNR)..
v_nitrBalance(RUNR,"Leach") =E= sum(R_RAGG(RUNR,MSACT),p_Nemidat(RUNR,"NITF","N","Leach","Surf")
                                * (1 - p_ghgMiti(RUNR,"catc","WinterCov","othImpact","no3lea") * v_Miti(RUNR,"CATC","WinterCov","CO2SEQ")
                                     - v_nminInputSh(RUNR) * (sum(AllTechFert,(v_Miti(RUNR,"CropMiti",AllTechFert,"N2OSYN") + v_Miti(RUNR,"CropMiti",AllTechFert,"N2OSYN2")
                                                                              + p_ghgMiti(RUNR,"cropMiti",AllTechFert,"n2osyn","iniShareAECM"))
                                     * (p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NO3SLEA")
                                     + p_ghgMiti(MSACT,"cropMiti",AllTechFert,"othImpact","NO3SLEA") $ (not p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NO3SLEA")))))
                                     - v_nmanInputSh(RUNR) * (sum(AllTechFert,(v_Miti(RUNR,"CropMiti",AllTechFert,"N2OMAN") + v_Miti(RUNR,"CropMiti",AllTechFert,"N2OMAN2")
                                                                              + p_ghgMiti(RUNR,"cropMiti",AllTechFert,"n2oman","iniShareAECM"))
                                     * (p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NO3MLEA")
                                     + p_ghgMiti(MSACT,"cropMiti",AllTechFert,"othImpact","NO3MLEA") $ (not p_ghgMiti(RUNR,"cropMiti",AllTechFert,"othImpact","NO3MLEA"))))
                                     + v_ammoAppLeaAgg(RUNR)))
                                 * (1 - v_nminInputSh(RUNR)
                                      * sum(mitiTechTill,p_ghgMiti(RUNR,"cropMiti",mitiTechTill,"othImpact","no3slea") * v_Miti(RUNR,"cropMiti",mitiTechTill,"CO2SEQ"))
                                     - v_nmanInputSh(RUNR)
                                      * sum(mitiTechTill,p_ghgMiti(RUNR,"cropMiti",mitiTechTill,"othImpact","no3mlea") * v_Miti(RUNR,"cropMiti",mitiTechTill,"CO2SEQ"))
                                     - v_nminInputSh(RUNR)
                                      * sum((mitiTechBuff,targNitr),p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","no3slea") * v_Miti(RUNR,"cropMiti",mitiTechBuff,targNitr))
                                     - v_nmanInputSh(RUNR)
                                      * sum((mitiTechBuff,targNitr),p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","no3mlea") * v_Miti(RUNR,"cropMiti",mitiTechBuff,targNitr))
                                     - sum(mitiTechBiod,p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"othImpact","no3lea") * v_Miti(RUNR,"cropMiti",mitiTechBiod,"BioDiv"))
                                     - p_ghgMiti(RUNR,"uaarMiti","biochar","othImpact","no3lea") * v_Miti(RUNR,"uaarMiti","biochar","co2seq")
                                       ));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n_flow.py](#m-capri-mod-supply-equations-supply-model-n-flow-py)).

<a id="e86"></a>
## AMMOAGG_ (l. 3427-3442)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n_flow.py`, `AMMOAGG_`: v_ammoAppLeaAgg (AMMOAGG_, l. 3427-3442): the application options' effect on leaching (no3mlea x share), the average over the animals weighted by their manure N net of the cascade's losses, N_a (1 - GasRunTot_a). manure: [(N_a, RunSurf_a, GasRunTot_a, sum over AmmAppHE and AmmAppLE of no3mlea x share, ...)] (the accounts' _leach_animals, whose fifth element is RunHous_a); 0 without manure N.

```gams
AMMOAGG_(RUNR)..
SUM( MAACT $ p_technFact(RUNR,MAACT,"LEVL","T"),
              v_actLevl(RUNR,MAACT,"T") * %data%(RUNR,MAACT,"MANN","Y") * (p_technFact(RUNR,MAACT,"MANN","T")+1.)
            * (1 - v_emiLoss(RUNR,MAACT,"N","GasRunTot"))) * v_ammoAppLeaAgg(RUNR)
=E=
SUM( MAACT $ p_technFact(RUNR,MAACT,"LEVL","T"),
              v_actLevl(RUNR,MAACT,"T") * %data%(RUNR,MAACT,"MANN","Y") * (p_technFact(RUNR,MAACT,"MANN","T")+1.)
            * (1 - v_emiLoss(RUNR,MAACT,"N","GasRunTot"))
            * p_ghgMiti(RUNR,MAACT,"AmmAppHE","othImpact","no3mlea") * v_Miti(RUNR,MAACT,"AmmAppHE","NH3APP")
            + v_actLevl(RUNR,MAACT,"T") * %data%(RUNR,MAACT,"MANN","Y") * (p_technFact(RUNR,MAACT,"MANN","T")+1.)
            * (1 - v_emiLoss(RUNR,MAACT,"N","GasRunTot"))
            * p_ghgMiti(RUNR,MAACT,"AmmAppLE","othImpact","no3mlea") * v_Miti(RUNR,MAACT,"AmmAppLE","NH3APP"))
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n_flow.py](#m-capri-mod-supply-equations-supply-model-n-flow-py)).

<a id="e87"></a>
## NH3MAN_ (l. 3459-3472)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/air_water.py`, `NH3MAN_`: NH3MAN_(r) (l. 3459-3472) with NH3APP_ (l. 3475-3488) and NH3GRA_ (l. 3492-3505), for one animal: CAPRI's share of the excreted N lost as NH3-N over the stages x the N excreted per head (kg) x the level (1000 head) x 1000 / 1e6, kt NH3-N.

```gams
NH3MAN_(RUNR)  ..
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/air_water.py](#m-capri-mod-supply-equations-supply-model-air-water-py)).

<a id="e88"></a>
## NH3TOT_ (l. 3510-3514)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/air_water.py`, `NH3TOT_`: NH3TOT_(r) (l. 3510-3514) in kt NH3: (the manure's NH3-N + the mineral N's) x 17/14.

```gams
NH3TOT_(RUNR) ..
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/air_water.py](#m-capri-mod-supply-equations-supply-model-air-water-py)).

<a id="e89"></a>
## NOXMAN_ (l. 3526-3539)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/air_water.py`, `NOXMAN_`: NOXMAN_(r) (l. 3526-3539), NOXAPP_ (l. 3542-3555) or NOXGRA_ (l. 3559-3572) for one animal: the share of its excreted N lost as NOx-N at the stages (housing and storage; application; grazing) x the N excreted per head (kg) x the level (1000 head) x 1000 / 1e6, kt NOx-N.

```gams
    NOXMAN_(RUNR)  ..
*
        v_NH3NOXEmis(RUNR,"NOXMAN") =E=
*
           SUM( (MAACT,A) $ ( p_technFact(RUNR,MAACT,"LEVL",A) ),  v_actLevl(RUNR,MAACT,A)

*                    - consider a possible modification of MANN and hence EMISCALC by mitigation option lowNFeed:
                  * (  (1+v_Miti(RUNR,MAACT,"lowNFeed","N2OEXCR")*p_ghgMiti(RUNR,MAACT,"lowNFeed","othImpact","MANN"))
*                    - consider a possible modification by mitigation option rumFedEff
                     * (1+v_Miti(RUNR,MAACT,"genet_eff","rumFedEff")*p_ghgMiti(RUNR,MAACT,"genet_eff","othImpact","MANN"))
*                    - consider a possible modification by mitigation option mlkYld
                     * (1+v_Miti(RUNR,MAACT,"genet_yld","mlkYld")*p_ghgMiti(RUNR,MAACT,"genet_yld","othImpact","MANN")))
                        * %data%(RUNR,MAACT,"MANN","Y")* (p_technFact(RUNR,MAACT,"MANN","T")+1.)
                               * (v_emiloss(RUNR,MAACT,"NOX","Hous") + v_emiloss(RUNR,MAACT,"NOX","Stor"))) * 0.001;
```

In CAPRI-MOD's notation: s_a x N_a x x_a x 1000 / 1e6, s_a = L(NOX, Hous) + L(NOX, Stor), L(NOX, Appl) or L(NOX, Graz) of the loss cascade (n_flow.py losses, CAPRI's v_emiloss), N_a = MANN (1 + p_technFact MANN). Departures from CAPRI: without the lowNFeed, genet_eff and genet_yld factors on MANN (as NH3MAN_'s).

Departures from CAPRI: without the lowNFeed, genet_eff and genet_yld factors on MANN (as NH3MAN_'s).

<a id="e90"></a>
## NOXTOT_ (l. 3577-3581)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/air_water.py`, `NOXTOT_`: NOXTOT_(r) (l. 3577-3581) in kt NOx-N: NOXGRA_ + NOXMAN_ + NOXAPP_ (the manure's) + the mineral N's.

```gams
    NOXTOT_(RUNR) ..
*
        v_NH3NOXEmis(RUNR,"NOXTOT") =E= v_NH3NOXEmis(RUNR,"NOXGRA") + v_NH3NOXEmis(RUNR,"NOXMAN") + v_NH3NOXEmis(RUNR,"NOXAPP")
* ---   effect of nitrification inhibitors should be checked!!!!!!!!!!!!!!!!!!
                                      - v_netPutQuant(RUNR,"NITF") * v_emiLoss(RUNR,"NETF","NOX","GasTot");
```

Departures from CAPRI: none.

<a id="e91"></a>
## NO3LEA_ (l. 3592-3596)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/air_water.py`, `NO3LEA_`: NO3LEA_(r) (l. 3592-3596) by source, t N, as CAPRI's accounts allocate it (envind/gases.gms l. 696-745): the mineral N's, the manure's (net of the manure trade), the deposition's and residues', the fixation's, each x the leaching share L (LEACHN_, n_flow.py) and (1 - e), e = EXPPRD / IMPORT of CAPRI's 2030 reference.

```gams
NO3LEA_(RUNR)..
   v_NO3Emis(RUNR,"NO3LEA") =E=
       v_nutSurSoiKt(RUNR,"NITF") * v_nitrBalance(RUNR,"Leach");
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/air_water.py](#m-capri-mod-supply-equations-supply-model-air-water-py)).

<a id="e92"></a>
## NO3RUN_ (l. 3600-3609)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/air_water.py`, `NO3RUN_`: NO3RUN_(r) (l. 3600-3609) by source, t N: {"min_run": the mineral N x RunTot_NETF, "man_run": sum_a N_a x RunTot_a}; manure_terms [(N_a, RunTot_a)], RunTot_a = RunHous_a + RunSurf_a (the accounts' leaching, environmental/nitrogen.py: the region's v_NO3Emis(NO3RUN), indicator n_no3_run). The crops' part of CAPRI's report (the surface runoff; the housing runoff is the animals', gases.gms l. 751-752) is environmental/equations/gases.py EMISCALC_N2OLEA_run.

```gams
NO3RUN_(RUNR)..
   v_NO3Emis(RUNR,"NO3RUN") =E=
       SUM( (MAACT,A) $ ( p_technFact(RUNR,MAACT,"LEVL",A) ),  v_actLevl(RUNR,MAACT,A)
       * %data%(RUNR,MAACT,"MANN","Y")* (p_technFact(RUNR,MAACT,"MANN","T")+1.)
                           * (v_emiloss(RUNR,MAACT,"N","Runtot"))) * 0.001
      - v_netPutQuant(RUNR,"NITF") * v_emiLoss(RUNR,"NETF","N","RunTot");
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/air_water.py](#m-capri-mod-supply-equations-supply-model-air-water-py)).

<a id="e93"></a>
## GWPN2OMAN_ (l. 3646-3660)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n2o.py`, `GWPN2OMAN_`: GWPN2OMAN_(r) (l. 3646-3648) with GWPN2OMANaact_ (l. 3650-3660), GWPN2OAPP_ (l. 3670-3683), GWPN2OGRA_ (l. 3687-3700) and the housing runoff's part of GWPN2OLEA_, for one animal: its excreted N (kt) x the sum of CAPRI's N2O-N shares of the stages f = (f_man, f_app, f_gra, f_lea) (kt N2O-N).

```gams
GWPN2OMAN_(RUNR)..   v_CO2EquEmis(RUNR,"N2OMAN") =E=
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n2o.py](#m-capri-mod-supply-equations-supply-model-n2o-py)).

<a id="e94"></a>
## GWPN2OSYN_ (l. 3704-3713)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n2o.py`, `GWPN2OSYN_`: GWPN2OSYN_(r) (l. 3704-3713) with GWPN2OAMM_'s mineral term (l. 3776-3793) in CO2-eq: the mineral N (kt) x (the N2O share n + the volatilised share x EF4, v) x 44/28 x GWP(N2O) (environmental/nitrogen.py _mineral_n2o_n: the region's MITERRA loss fractions, CAPRI's v_emiLoss(NETF)).

```gams
GWPN2OSYN_(RUNR)  ..
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n2o.py](#m-capri-mod-supply-equations-supply-model-n2o-py)).

<a id="e95"></a>
## GWPN2OCRO_ (l. 3718-3740)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n2o.py`, `GWPN2OCRO_`: GWPN2OCRO_(r) (l. 3718-3740) in CO2-eq: the residues' N (kt; the accounts' n_crop_residues, or the catch crops' BioFix) x regio x EF1A x 44/28 x GWP(N2O), regio the member state's residues returned to the soil, 1 - N2OREGIO(CRBU) - N2OREGIO(CRFU) - N2OREGIO(CRFE) (N2OREGIO_factor), on the crops' residues only (1 for the catch crops' term).

```gams
GWPN2OCRO_(RUNR)  ..
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n2o.py](#m-capri-mod-supply-equations-supply-model-n2o-py)).

<a id="e96"></a>
## GWPN2OCRO_ (l. 3718-3741)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/objective.py`, `LINEAR_carbonTax_pestYield`: The emission tax on the change of the crops' residue and fixation N2O that the pesticide module's yield factor moves: LINEAR_'s tax on the taxed GGWP, of which GWPN2OCRO_ and GWPN2OLEA_ carry the yield factor on the residues and on the fixation.

```gams
    GWPN2OCRO_(RUNR)  ..
*
        v_CO2EquEmis(RUNR,"N2OCRO") =E=
*
          [SUM( (MCACT,A) $ (p_technFact(RUNR,MCACT,"LEVL",A)), v_actLevl(RUNR,MCACT,A)
*$ifi not %CropResi_IDEAG_NG% == on
        * (%data%(RUNR,MCACT,"MANN","Y")-p_nitrBalance(RUNR,"AtmDep") - p_nitrBalance(RUNR,"Mineralis"))
*      --- mitigation effect on yield considered
        * v_yldMit(RUNR,MCACT)
$iftheni.Pes13 %PEST_DISAGG%==ON
        * (1 +(v_yldPestFac(RUNR,mCact,A)-1) $ v_yldPestFac.range(RUNR,mCact,A))
$endif.Pes13
        * SUM(R_RAGG(RUNR,MSACT), 1 - N2OREGIO(MSACT,"CRBU") - N2OREGIO(MSACT,"CRFU") - N2OREGIO(MSACT,"CRFE")))
*$ifi %CropResi_IDEAG_NG% == on            * EMISCALC(RS,MCACT,A,"NRESIDN","Y"))
             * 0.001

*   --- nitrogen provided by winter cover crops have to be added

         + [p_ghgMiti(RUNR,"CATC","WinterCov","othImpact","BioFix") * v_actLevl(RUNR,"CATC","T")]
*            $ (  p_entlLimit(runr,"DPGREEN","DDGreen","Limit") $ p_DPGreeningLimits(runr,"ecoSetAside") )


             ] *  GHGEFS("EF1A") * 44/28;
```

Departures from CAPRI: the coefficient is held at the baseline, as the model's other emission coefficients (capri_mod/supply/ghg_tax.py); GWPN2OCRO_ and GWPN2OLEA_ write the yield factor without the technology factor, the accounts' residues carry it (the coefficient and dev follow the accounts). GWPN2OFIX_ (l. 3743-3761) is not taxed, as in CAPRI: GWPN2O_ leaves N2OFIX out of GN2O and GGWP (the accounts report it apart, ghg_fixation_n2o). With the applications exogenous (supply.pest_applications, CAPRI's runs) the yield factor is a constant of the solve and the term moves nothing.

<a id="e97"></a>
## GWPN2OFIX_ (l. 3743-3761)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n2o.py`, `GWPN2OFIX_`: GWPN2OFIX_(r) (l. 3743-3761) in CO2-eq: the crops' biological fixation (kt N; the accounts' n_fixation less the catch crops', CAPRI's N2OCRO carries those) x v_cropNutNeedMultFact(NITF) x EF1A x 44/28 x GWP(N2O).

```gams
* --- (5) N2OFIX - emissions from nitrogen generated by crops (biological fixation)
*
    GWPN2OFIX_(RUNR)  ..
*
        v_CO2EquEmis(RUNR,"N2OFIX") =E=
*
          SUM( (MCACT,A) $ (p_technFact(RUNR,MCACT,"LEVL",A)), v_actLevl(RUNR,MCACT,A)
*               Crop need (retention):         Scaling factor for overfertilisation [ignoring v_cropNutNeedAddFact]:
              * %data%(RUNR,MCACT,"NITF","Y") * v_cropNutNeedMultFact(RUNR,"NITF",A)
*      --- mitigation effect on yield considered
              * v_yldMit(RUNR,MCACT)
$iftheni.Pes14 %PEST_DISAGG%==ON
              * (1 +(v_yldPestFac(RUNR,mCact,A)-1) $ v_yldPestFac.range(RUNR,mCact,A))
$endif.Pes14
*               Variation due to high/low yield distinction
              * (1.+p_technFact(RUNR,MCACT,"NITF",A))
*               Share covered by biofixation:     Emission factor:
              * p_nitrFact(RUNR,MCACT,"Biofix")
           * sum(R_RAGG(RUNR,MSACT),1. + (p_ghgMiti(MSACT,MCACT,"LegSh","othImpact","BioFix") * v_Miti(RUNR,MCACT,"LegSh","BioFix")) $ SAMEAS(MCACT,"OFAR"))
```

In CAPRI-MOD's notation: F the crops' fixation on the base of CAPRI's report (envind/gases.gms l. 600-616, EMISCALC N2OFIX: the reported NITF x p_nitrFact(BioFix) x (1 + p_technFact), the N accounts' n_fixation_n2o_basis, with the in-solve yield factors as the accounts' fixation; the legume share's factor is commented out there); multFact CAPRI's v_cropNutNeedMultFact(r, NITF, "T") of the 2030 reference (crop_nut_need_mult_fact_2030.csv). Denmark's 2030 reference: 0.4678 kt N2O, CAPRI's report the same to the reported digits (27 November 2026).

Departures from CAPRI: the report's base, as the accounts reproduce CAPRI's reported emissions (the supply model's own equation takes DATA(crop, NITF), the need before fixation; neither enters a total or the tax).

<a id="e98"></a>
## GWPN2OAMM_ (l. 3776-3793)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n2o.py`, `GWPN2OAMM_`: GWPN2OAMM_(r) (l. 3776-3793), its manure term in CO2-eq: the manure NH3 (kt NH3) x 14/17 x EF4 x 44/28 x GWP(N2O). The mineral term: GWPN2OSYN_.

```gams
GWPN2OAMM_(RUNR)  ..
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n2o.py](#m-capri-mod-supply-equations-supply-model-n2o-py)).

<a id="e99"></a>
## GWPN2OHIS_ (l. 3798-3815)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n2o.py`, `GWPN2OHIS_`: GWPN2OHIS_(r) (l. 3798-3815) before the idled histosols, t N2O: the crop and grassland areas (1000 ha) x their N2O per ha from drained organic soils (EMISCALC(N2OHIS): the organic-soil share x the climate-weighted IPCC 2013 factor, tools/build/build_histosol.py); the idled area's: GWPN2OHIS_idle.

```gams
GWPN2OHIS_(RUNR)  ..
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n2o.py](#m-capri-mod-supply-equations-supply-model-n2o-py)).

<a id="e100"></a>
## GWPN2OLEA_ (l. 3819-3917)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n2o.py`, `GWPN2OLEA_`: GWPN2OLEA_(r) (l. 3819-3917), N2O-N: the leached and run-off N allocated to the crops (supply/n_leaching.py crop_n's sum, t N) x EF5.

```gams
GWPN2OLEA_(RUNR)  ..
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/n2o.py](#m-capri-mod-supply-equations-supply-model-n2o-py)).

<a id="e101"></a>
## LINEAR_carbonTax_pestYield (l. 3881-3907)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/objective.py`, `LINEAR_carbonTax_pestYield`: The emission tax on the change of the crops' residue and fixation N2O that the pesticide module's yield factor moves: LINEAR_'s tax on the taxed GGWP, of which GWPN2OCRO_ and GWPN2OLEA_ carry the yield factor on the residues and on the fixation.

```gams
*         --- f) Leaching from biological fixation

            + SUM ((MCACT,A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ %data%(RUNR,"IMPORT","NITF","Y")), v_actLevl(RUNR,MCACT,A)
                  * (%data%(RUNR,MCACT,"NITF","Y") * p_nitrFact(RUNR,MCACT,"BioFix")
*         --- mitigation effect on yield considered
                  * v_yldMit(RUNR,MCACT)
$iftheni.Pes15 %PEST_DISAGG%==ON
                  * (1 +(v_yldPestFac(RUNR,mCact,A)-1) $ v_yldPestFac.range(RUNR,mCact,A))
$endif.Pes15
                  * sum(R_RAGG(RUNR,MSACT),1. + (p_ghgMiti(MSACT,MCACT,"LegSh","othImpact","BioFix") * v_Miti(RUNR,MCACT,"LegSh","BioFix")) $ SAMEAS(MCACT,"OFAR")))
                  * (1 - %data%(RUNR,"EXPPRD","NITF","Y") / %data%(RUNR,"IMPORT","NITF","Y")) * v_nitrBalance(RUNR,"Leach"))

            * GHGEFS("EF5") * 44/28 * 0.001

*         --- g) Leaching from crop residues from main crops

            + SUM ((MCACT,A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ %data%(RUNR,"IMPORT","NITF","Y")), v_actLevl(RUNR,MCACT,A)
                  * (%data%(RUNR,MCACT,"MANN","Y") - p_nitrBalance(RUNR,"AtmDep") - p_nitrBalance(RUNR,"Mineralis"))
*         --- mitigation effect on yield considered
                  * v_yldMit(RUNR,MCACT)
$iftheni.Pes16 %PEST_DISAGG%==ON
                  * (1 +(v_yldPestFac(RUNR,mCact,A)-1) $ v_yldPestFac.range(RUNR,mCact,A))
$endif.Pes16
                  * (1 - v_emiLoss(RUNR,"NETF","N2O","GasTot")
                       - %data%(RUNR,"EXPPRD","NITF","Y") / %data%(RUNR,"IMPORT","NITF","Y")) * v_nitrBalance(RUNR,"Leach"))

            * GHGEFS("EF5") * 44/28 * 0.001
```

Departures from CAPRI: the coefficient is held at the baseline, as the model's other emission coefficients (capri_mod/supply/ghg_tax.py); GWPN2OCRO_ and GWPN2OLEA_ write the yield factor without the technology factor, the accounts' residues carry it (the coefficient and dev follow the accounts). GWPN2OFIX_ (l. 3743-3761) is not taxed, as in CAPRI: GWPN2O_ leaves N2OFIX out of GN2O and GGWP (the accounts report it apart, ghg_fixation_n2o). With the applications exogenous (supply.pest_applications, CAPRI's runs) the yield factor is a constant of the solve and the term moves nothing.

<a id="e102"></a>
## GWPN2O_ (l. 3920-3941)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/n2o.py`, `GWPN2OFIX_`: GWPN2OFIX_(r) (l. 3743-3761) in CO2-eq: the crops' biological fixation (kt N; the accounts' n_fixation less the catch crops', CAPRI's N2OCRO carries those) x v_cropNutNeedMultFact(NITF) x EF1A x 44/28 x GWP(N2O).

```gams
* --- TOTAL NITROUS OXIDE EMISSIONS  from agriculture

*        --- (1) N2OMAN and N2OAPP - emissions from manure management and application
*        --- (2) N2OGRA - emissions from manure excretion on grazings
*        --- (3) N2OSYN - emissions from synthetic fertilizer application
*        --- (4) N2OCRO - emissions from nitrogen in crop residues
*        --- (5) removed from GWPA: N2OFIX - emissions from nitrogen generated by crops (biological fixation)
*        --- (6) removed from GWPA: N2ODEP - emissions from atmosperic deposition
*        --- (7) N2OAMM - emissions from conversion of ammonia v_lossQuant (anorganic and organic)
*        --- (8) N2OHIS - emissions from histosols
*        --- (9) N2OLEA - emissions from leaching (provisional, too complicated to dismantle in mineral and organic parts)
*
    GWPN2O_(RUNR) ..
*
        v_CO2EquEmis(RUNR,"GN2O") =E=
                               v_CO2EquEmis(RUNR,"N2OMAN")
                             +  v_CO2EquEmis(RUNR,"N2OAPP")
                             +  v_CO2EquEmis(RUNR,"N2OGRA")
                             +  v_CO2EquEmis(RUNR,"N2OSYN")
                             +  v_CO2EquEmis(RUNR,"N2OCRO")
*                             +  v_CO2EquEmis(RUNR,"N2OFIX")
*                             +  v_CO2EquEmis(RUNR,"N2ODEP")
```

In CAPRI-MOD's notation: F the crops' fixation on the base of CAPRI's report (envind/gases.gms l. 600-616, EMISCALC N2OFIX: the reported NITF x p_nitrFact(BioFix) x (1 + p_technFact), the N accounts' n_fixation_n2o_basis, with the in-solve yield factors as the accounts' fixation; the legume share's factor is commented out there); multFact CAPRI's v_cropNutNeedMultFact(r, NITF, "T") of the 2030 reference (crop_nut_need_mult_fact_2030.csv). Denmark's 2030 reference: 0.4678 kt N2O, CAPRI's report the same to the reported digits (27 November 2026).

Departures from CAPRI: the report's base, as the accounts reproduce CAPRI's reported emissions (the supply model's own equation takes DATA(crop, NITF), the need before fixation; neither enters a total or the tax).

<a id="e103"></a>
## GWPCO2LIM_ (l. 3958-3963)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/gwp.py`, `GWPCO2LIM_`: GWPCO2LIM_(r) (l. 3958-3963): the crop activities' levels summed (1000 ha) x CAPRI's liming CO2 per ha (kg) / 1000, kt CO2.

```gams
GWPCO2LIM_(RUNR)..
     v_CO2EquEmis(RUNR,"CO2LIM")=E=
            SUM( (MCACT,A)  $ (p_technFact(RUNR,MCACT,"LEVL",A)),
                               v_actLevl(RUNR,MCACT,A) *   EMISCALC(RUNR,MCACT,A,"CO2LIM","Y")) *.001 ;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/gwp.py](#m-capri-mod-supply-equations-supply-model-gwp-py)).

<a id="e104"></a>
## GWPCO2UREA_ (l. 3967-3973)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/gwp.py`, `GWPCO2UREA_`: GWPCO2UREA_(r) (l. 3967-3973): the mineral N (kt) x the urea share x 44/28, kt CO2.

```gams
GWPCO2UREA_(RUNR)..
     v_CO2EquEmis(RUNR,"CO2UREA")=E=
            - v_netPutQuant(RUNR,"NITF")
            * (p_ghgMiti(RUNR,"cropMiti","UreaSubst","NH3SYN","IniShare") - v_Miti(RUNR,"cropMiti","UreaSubst","NH3SYN"))
            * 44/28;
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/gwp.py](#m-capri-mod-supply-equations-supply-model-gwp-py)).

<a id="e105"></a>
## GWPTOT_ (l. 3980-3985)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/gwp.py`, `GWPTOT_`: GWPTOT_(r) (l. 3980-3985), GGWP: the accounts' total over their items (CH4, N2O and CO2 in CO2-eq) less CO2UREA, which CAPRI's GCO2 leaves out (GWPCO2_: CO2LIM only).

```gams
GWPTOT_(RUNR)  ..
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/gwp.py](#m-capri-mod-supply-equations-supply-model-gwp-py)).

<a id="e106"></a>
## GWPLUC_ (l. 4000-4009)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/lulucf.py`, `GWPLUC_`: v_CO2EquEmis(r, "GLUC"): the LULUCF total, its gases at their global warming potentials plus CO2SEQ (l. 4000-4009), kt CO2-eq. v_CO2EquEmis {gas: kt}; GASrep_TO_GHGS_GLUC: GLUC's gases.

```gams
    GWPLUC_(RUNR) ..
*
        v_CO2EquEmis(RUNR,"GLUC") =E=

           sum(GASrep_TO_GHGS("GLUC",GHGS),v_CO2EquEmis(RUNR,GHGs)*p_globWarmPot(GHGs))

        +  v_CO2EquEmis(RUNR,"CO2SEQ")


           ;
```

Departures from CAPRI: none; CO2SEQ is GWPCO2SEQ_'s (the mitigation options' extra sequestration, l. 4029-4082), the caller's.

<a id="e107"></a>
## GWPCO2SEQ_ (l. 4029-4082)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/lulucf.py`, `GWPCO2SEQ_`: v_CO2EquEmis(r, "CO2SEQ"): the mitigation options' extra soil carbon sequestration against their initial shares (l. 4029-4082), kt CO2 (negative where carbon is stored), with %premCapMitTech% off (the IniShare branches). Each argument is one option's term, None where the option is off; the values may be numbers or CasADi expressions (the regional NLP's columns): winterCov (othImpact, CATC, uaaEqu, IniShare)               term (1): othImpact x (CATC - uaaEqu x IniShare) till      ([(share, IniShare, othImpact)], TILLSET area)    term (2) legSh     (othImpact, OFAR, share)                          term (3): - othImpact x OFAR x share biod      ([(share, IniShare, othImpact)], non-grass area)  term (4) buff      ([(share, IniShare, othImpact)], non-grass area)  term (5), halved rotGraz   (share, IniShare, othImpact, grassland area)      term (6) bioChar   (share, IniShare, othImpact, non-grass area)      term (7) The areas are the levels (1000 ha) of the crops the terms name: the tillage set's (DATA TILLSET), the crops other than GRAE and GRAI, the grassland activities (GRSACT). othImpact in t CO2 per ha (per unit share).

```gams
   GWPCO2SEQ_(RUNR)..

        v_CO2EquEmis(RUNR,"CO2SEQ") =E=

*          (1) Winter cover effects on sequestration from additional C input (in CO2)
          [p_ghgMiti(RUNR,"CATC","WinterCov","othImpact","CO2SEQ")
*             winter cover in scenario:
          * ( v_actLevl(RUNR,"CATC","T") - v_actLevl(RUNR,"uaaEqu","T") *
*             minus winter cover at initial share = UAAR in scenario * initial share
$ifi not %premCapMitTech% == on   p_ghgMiti(RUNR,"CATC","WinterCov","CO2SEQ","IniShare")
$ifi %premCapMitTech% == on       p_ghgMiti(RUNR,"CATC","WinterCov","CO2SEQ","IniShareNoAECM")
            )]
*         $ (  p_entlLimit(runr,"DPGREEN","DDGreen","Limit") $ p_DPGreeningLimits(runr,"ecoSetAside") )

*          (2) effect from tillage measures
        +  sum(mitiTechTill,(v_Miti(RUNR,"cropMiti",mitiTechTill,"co2seq")
$ifi not %premCapMitTech% == on  - p_ghgMiti(RUNR,"cropMiti",mitiTechTill,"CO2SEQ","IniShare")
$ifi     %premCapMitTech% == on  - p_ghgMiti(RUNR,"cropMiti",mitiTechTill,"CO2SEQ","IniShareNoAECM")
                             )* p_ghgMiti(RUNR,"cropMiti",mitiTechTill,"othImpact","CO2SEQ"))
         * sum((mcact,A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ %data%(RUNR,MCACT,"TILLSET","Y")),v_actLevl(RUNR,mcact,A))

*          (3) Effect from higher legume share in temporary grassland
        - [p_ghgMiti(RUNR,"OFAR","LegSh","othImpact","CO2SEQ")
          *  sum(A $ p_technFact(RUNR,"OFAR","LEVL",A),v_actLevl(RUNR,"OFAR",A))
          * v_Miti(RUNR,"OFAR","Legsh","BioFix")]

*          (4) Effect from landscape features (not on grassland)
         + sum(mitiTechBiod,(v_Miti(RUNR,"cropMiti",mitiTechBiod,"bioDiv")
$ifi not %premCapMitTech% == on   - p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"bioDiv","IniShare")
$ifi     %premCapMitTech% == on   - p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"bioDiv","IniShareNoAECM")
                             )* p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"othImpact","CO2SEQ"))
          * sum((mcact,A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ ((not sameas(mcact,"grae")) and (not sameas(mcact,"grai")))),
            v_actLevl(RUNR,mcact,A))

*          (5) Effect from buffer strips (not on grassland)
         + sum((mitiTechBuff,targNitr),(v_miti.l(RUNR,"cropMiti",mitiTechBuff,targNitr)
$ifi not %premCapMitTech% == on    - p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,targNitr,"IniShare")
$ifi     %premCapMitTech% == on    - p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,targNitr,"IniShareNoAECM")
                ) * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","CO2SEQ"))
* since buffer strips are defined independently for mineral fertilizers and manure we need to divide by two
          * sum((mcact,A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ ((not sameas(mcact,"grae")) and (not sameas(mcact,"grai")))),
            v_actLevl(RUNR,mcact,A)) / 2

*          (6) Effect from grazing management
         + [(v_miti.l(RUNR,"grasMiti","rotGraz","co2seq") - p_ghgMiti(RUNR,"grasMiti","rotGraz","co2seq","IniShare"))
            * p_ghgMiti(RUNR,"grasMiti","rotGraz","othImpact","CO2SEQ")
            * sum((grsact,A) $ p_technFact(RUNR,grsact,"LEVL",A) , v_actLevl(RUNR,grsact,A))]

*          (7) Effect from biochar
         + [(v_miti.l(RUNR,"uaarMiti","bioChar","co2seq") - p_ghgMiti(RUNR,"uaarMiti","bioChar","CO2SEQ","IniShare"))
            * p_ghgMiti(RUNR,"uaarMiti","bioChar","othImpact","CO2SEQ")
            * sum((mcact,A) $ (p_technFact(RUNR,MCACT,"LEVL",A) $ ((not sameas(mcact,"grae")) and (not sameas(mcact,"grai")))),
              v_actLevl(RUNR,mcact,A))]
;
```

Departures from CAPRI: none.

<a id="e108"></a>
## TotMit_ (l. 4116-4124)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/mitigation.py`, `TotMit_`: TotMit_(r, PACT, mitiTarget) (l. 4116-4124) with the option "no control" (NOC) eliminated: the options' shares of one group sum to at most 1 (CAPRI: with NOC's share, to exactly 1; NOC = 1 - the sum >= 0). v_Miti: the group's shares; the row <= 1.

```gams
TotMit_(RUNR,PACT,mitiTarget) $ sum((R_RAGG(RUNR,MSACT),mitiTech_map(MSACT,PACT,AllMitiTech,mitiTarget)),1)..
   sum((R_RAGG(RUNR,MSACT),mitiTech_map(MSACT,PACT,AllMitiTech,mitiTarget))
                                                 $ ((not sum(SupplTechTot,sameas(SupplTechTot,AllMitiTech)))
                                                 and (not sum(buffabov1,sameas(buffabov1,AllMitiTech)))),
    v_Miti(RUNR,PACT,AllMitiTech,mitiTarget))
=e= 1;
```

Departures from CAPRI: none in substance: the option no control (NOC) is eliminated, so the row is the options' sum <= 1 (NOC = 1 - the sum >= 0) where CAPRI's is the sum with NOC = 1; the same feasible shares.

<a id="e109"></a>
## Tot_MitFert_ (l. 4138-4145)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/mitigation.py`, `Tot_MitFert_`: Tot_MitFert_(r) (l. 4138-4145): the fertiliser options' N saving, sum_o v_Miti(o) x NMIN(o), the left-hand side less 1 (the row <= max(v_cropNutNeedMultFact + p_OverFertMarkUp, 1) - 1, the spec's "ecap"). The same sum is NUTNED_'s mineral N factor's term (1 + sum v_Miti NMIN; nutrients.py NUTNED_availFact). NMIN, v_Miti: per option, in the options' order.

```gams
Tot_MitFert_(RUNR) $ (sum((R_RAGG(RUNR,MSACT),gainsTechFert,mitiTech_map(MSACT,"cropMiti",gainsTechFert,"N2OSYN")),1))..
   Sum((gainsTechFert, R_RAGG(RUNR,MSACT)) $ mitiTech_map(MSACT,"cropMiti",gainsTechFert,"N2OSYN"),
      v_Miti(RUNR,"cropMiti", gainsTechFert,"N2OSYN")
   * ( p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"othImpact","NMIN")
     + p_ghgMiti(MSACT,"cropMiti",gainsTechFert,"othImpact","NMIN")
     $ (not p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"othImpact","NMIN")))) + 1
 =L= max(v_cropNutNeedMultFact.l(RUNR,"NITF","T") + p_OverFertMarkUp,1);
```

Departures from CAPRI: none: the function returns the left-hand side less 1, which the caller bounds by max(v_cropNutNeedMultFact + p_OverFertMarkUp, 1) - 1.

<a id="e110"></a>
## buffer_ (l. 4226-4230)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/mitigation.py`, `buffer_`: buffer_(r, mitiTechBuff, mitiTechBuff1, targNitr) for ord(mitiTechBuff) > ord(mitiTechBuff1): a wider class only on land with the narrower one, v_wide - v_narrow <= 0 (the row's form; every pair of classes, not only the neighbours).

```gams
* --- wider buffer strips only on land with narrower buffer strips

    buffer_(RUNR,mitiTechBuff,mitiTechBuff1,targNitr) $ (ord(mitiTechBuff) > ord(mitiTechBuff1))..

     v_miti(RUNR,"cropMiti",mitiTechBuff,targNitr) =L= v_miti(RUNR,"cropMiti",mitiTechBuff1,targNitr);
```

Departures from CAPRI: none.

<a id="e111"></a>
## LscpFeatWood_ (l. 4250-4259)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/mitigation.py`, `LscpFeatWood_`: LscpFeatWood_'s left-hand side: half the buffer strips' area (A_buff / 4, LscpFeat_buffArea) plus the woody landscape features' shares (hedge, othWood); the right-hand side is max(0.06, the same at the initial shares), the caller's. v_Miti_wood: a sequence (floats or CasADi expressions; empty without the features).

```gams
* --- share of woody landscape features should be below limit supposed to increase biodiversity (6% of uaar)

    LscpFeatWood_(RUNR)..

*   we assume 50% of buffer strips to be woody landscape features
    sum((mitiTechBuff,targNitr),v_miti(RUNR,"cropMiti",mitiTechBuff,targNitr) * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","cropyld")) / 4
    + sum(mitiTechWood,v_miti(RUNR,"cropMiti",mitiTechWood,"BioDiv"))
    =L= max(0.06,
    sum((mitiTechBuff,targNitr),p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,targNitr,"iniShare") * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","cropyld")) / 4
    + sum(mitiTechWood,p_ghgMiti(RUNR,"cropMiti",mitiTechWood,"BioDiv","iniShare")));
```

Departures from CAPRI: none.

<a id="e112"></a>
## sum (l. 4254-4255)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/mitigation.py`, `LscpFeat_buffArea`: The buffer strips' part of LscpFeatWood_, LscpFeatGrsy_ and LscpFeatAll_: sum over the classes and targets of v_Miti x othImpact cropyld (the strips' share of the UAA, twice: one strip serves both targets); the rows divide it by 4 (half the strips woody, half grassy) or 2. v_Miti, cropyld: sequences over (class, target).

```gams
*   we assume 50% of buffer strips to be woody landscape features
    sum((mitiTechBuff,targNitr),v_miti(RUNR,"cropMiti",mitiTechBuff,targNitr) * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","cropyld")) / 4
```

Departures from CAPRI: none.

<a id="e113"></a>
## LscpFeatGrsy_ (l. 4261-4270)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/mitigation.py`, `LscpFeatGrsy_`: LscpFeatGrsy_'s left-hand side: half the buffer strips' area (A_buff / 4) plus the grassy landscape features' shares (flowStrip, fieldMarg, othGras); the right-hand side max(0.06, the same at the initial shares).

```gams
* --- share of grassy landscape features should be below limit supposed to increase biodiversity ((due to loss of evidence we assume similar value as for woody features)

    LscpFeatGrsy_(RUNR)..

*   we assume 50% of buffer strips to be grassy landscape features
    sum((mitiTechBuff,targNitr),v_miti(RUNR,"cropMiti",mitiTechBuff,targNitr) * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","cropyld")) / 4
    + sum(mitiTechGrsy,v_miti(RUNR,"cropMiti",mitiTechGrsy,"BioDiv"))
    =L= max(0.06,
    sum((mitiTechBuff,targNitr),p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,targNitr,"iniShare") * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","cropyld")) / 4
    + sum(mitiTechGrsy,p_ghgMiti(RUNR,"cropMiti",mitiTechGrsy,"BioDiv","iniShare")));
```

Departures from CAPRI: none.

<a id="e114"></a>
## LscpFeatAll_ (l. 4272-4280)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/mitigation.py`, `LscpFeatAll_`: LscpFeatAll_'s left-hand side: the buffer strips' area (A_buff / 2) plus all landscape features' shares; the right-hand side max(0.1, the same at the initial shares).

```gams
* --- share of landscape features should be below 10% of UAAR

    LscpFeatAll_(RUNR)..

    sum((mitiTechBuff,targNitr),v_miti(RUNR,"cropMiti",mitiTechBuff,targNitr) * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","cropyld")) / 2
    + sum(mitiTechBiod,v_miti(RUNR,"cropMiti",mitiTechBiod,"BioDiv"))
    =L= max(0.1,
    sum((mitiTechBuff,targNitr),p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,targNitr,"iniShare") * p_ghgMiti(RUNR,"cropMiti",mitiTechBuff,"othImpact","cropyld")) / 2
    + sum(mitiTechBiod,p_ghgMiti(RUNR,"cropMiti",mitiTechBiod,"BioDiv","iniShare")));
```

Departures from CAPRI: none.

<a id="e115"></a>
## yldPestFac_ (l. 4354-4385)

CAPRI-MOD: `capri_mod/supply/equations/pesti_test.py`, `yldPestFac_`: v_yldPestFac(RUNR, MCACT, A): the yield factor from more or less plant protection.

```gams
    yldPestFac_(RUNR,MCACT,A) $ (v_yldPestFac.range(RUNR,MCACT,A) $ p_pestPar(RUNR,MCACT,"yild",A,"NoDamageFac"))..


             v_yldPestFac(RUNR,MCACT,A) =E=
*
*            markup to pest-free state either due to full eradication or absense of pest =
*            1 + sum of all damages in calibration point

               p_pestPar(RUNR,MCACT,"yild",A,"NoDamageFac")
                         - sum(PESTOAGG, ( p_pestPar(RUNR,MCACT,pestoAgg,A,"maxDamage")
                                         $ (not p_pestPar(RUNR,MCACT,pestoAgg,A,"maxDamageCons"))
*                           Max damage may be responsive to activity levels to pick up crop rotation effects.
                                       + ( p_pestPar(RUNR,MCACT,pestoAgg,A,"maxDamageCons")
*                           The first possible effect is a damage increasing from the own area due to pest spreading
                                       +   p_pestPar(RUNR,MCACT,pestoAgg,A,"maxDamageOwn")*v_actLevl(RUNR,MCACT,A)
*                           The second possible effect is damage decreasing from beneficial catch crop effects (for weeds)
                                         + p_pestPar(RUNR,MCACT,pestoAgg,A,"maxDamageCatc")*v_actLevl(RUNR,"CATC",A))
*                           Endogenous max damage would be signaled by a non-zero constant term:
                                         $      p_pestPar(RUNR,MCACT,pestoAgg,A,"maxDamageCons") )
*                           Max damage may be reduced with plant protection measures. Typically this is pesticide application
*                           (possibly as an aggregate of single AIs), but mechanical weeding may be also included
*                           Part 1: For 3 parameter power function:
                          *[(1 - p_pestPar(RUNR,MCACT,pestoAgg,A,"SlopLin")
                              * v_pestiPerHa(RUNR,MCACT,pestoAgg,A)
                              + p_pestPar(RUNR,MCACT,pestoAgg,A,"SlopExpo")
                              * v_pestiPerHa(RUNR,MCACT,pestoAgg,A)**p_pestPar(RUNR,MCACT,pestoAgg,A,"Expon"))
                           $ p_pestPar(RUNR,MCACT,pestoAgg,A,"Expon")
*                           Part 2: For simple linear function with fudging:
                           +((     (1-p_pestPar(RUNR,MCACT,pestoAgg,A,"SlopLin")*v_pestiPerHa(RUNR,MCACT,pestoAgg,A))
                              +SQRT(sqr(p_pestPar(RUNR,MCACT,pestoAgg,A,"SlopLin")*v_pestiPerHa(RUNR,MCACT,pestoAgg,A)-1)
                                   +p_pestFudge))/2)
                           $ (not p_pestPar(RUNR,MCACT,pestoAgg,A,"Expon"))
```

In CAPRI-MOD's notation: NoDamageFac - sum over the aggregates of maxDamage x damage_share(v_pestiPerHa). cells: per aggregate (maxDamage, v_pestiPerHa, SlopLin, SlopExpo, Expon). Returns the right side. Departures from CAPRI: the maximum damage responding to the areas (maxDamageCons, maxDamageOwn, maxDamageCatc) is not written: CAPRI's calibration of the five aggregates sets none of them.

Departures from CAPRI: the maximum damage responding to the areas (maxDamageCons, maxDamageOwn, maxDamageCatc) is not written: CAPRI's calibration of the five aggregates sets none of them.

<a id="e116"></a>
## damage_share (l. 4376-4385)

CAPRI-MOD: `capri_mod/supply/equations/pesti_test.py`, `damage_share`: The share of the maximum damage left at an application: the bracket of yldPestFac_.

```gams
                          *[(1 - p_pestPar(RUNR,MCACT,pestoAgg,A,"SlopLin")
                              * v_pestiPerHa(RUNR,MCACT,pestoAgg,A)
                              + p_pestPar(RUNR,MCACT,pestoAgg,A,"SlopExpo")
                              * v_pestiPerHa(RUNR,MCACT,pestoAgg,A)**p_pestPar(RUNR,MCACT,pestoAgg,A,"Expon"))
                           $ p_pestPar(RUNR,MCACT,pestoAgg,A,"Expon")
*                           Part 2: For simple linear function with fudging:
                           +((     (1-p_pestPar(RUNR,MCACT,pestoAgg,A,"SlopLin")*v_pestiPerHa(RUNR,MCACT,pestoAgg,A))
                              +SQRT(sqr(p_pestPar(RUNR,MCACT,pestoAgg,A,"SlopLin")*v_pestiPerHa(RUNR,MCACT,pestoAgg,A)-1)
                                   +p_pestFudge))/2)
                           $ (not p_pestPar(RUNR,MCACT,pestoAgg,A,"Expon"))
```

In CAPRI-MOD's notation: with a = v_pestiPerHa, the power form 1 - SlopLin a + SlopExpo a^Expon where Expon is non-zero, else the smooth linear form ((1 - SlopLin a) + sqrt((SlopLin a - 1)^2 + p_pestFudge)) / 2. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e117"></a>
## pestiUse_ (l. 4389-4398)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/pesticides.py`, `pestiUse_`: v_pestiQuantReg(r, i): the aggregate's use in the region, over the crops and technologies (kg per ha x 1000 ha = t).

```gams
   pestiUse_(RUNR,pesModDis) $ v_pestiQuantReg.range(RUNR,pesModDis)..
*
*    ---  add up pesticide use over crops and and technology alternatives
*         (endogenous input coefficient in kg times area in 1000 ha)
*                                                     kicks out BARL..."T" and other empty combinations:
     SUM( (MCACT,A) $ (Data(runr,mCACT,PESMODDIS,"y")  $ p_technFact(RUNR,MCACT,"LEVL",A)),
*
         v_pestiPerHa(RUNR,MCACT,pesModDis,A) * v_actLevl(RUNR,MCACT,A))

     =E=             v_pestiQuantReg(RUNR,pesModDis);
```

In CAPRI-MOD's notation: q_i = sum_cT a_cTi x_cT; cells: [(a_cTi, x_cT)] (numbers or CasADi expressions). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e118"></a>
## pestiTot_ (l. 4402-4408)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/pesticides.py`, `pestiTot_`: v_pestiQuantReg(r, "pesTotal"): the total over the aggregates.

```gams
   pestiTot_(RUNR) $ sum(pesModDis $ v_pestiQuantReg.range(RUNR,pesModDis),1)..
*
*    ---  add up different pesticide types to total pesticide use in terms of active ingredients
*
     v_pestiQuantReg(RUNR,"pesTotal")

     =E= sum(pesModDis, v_pestiQuantReg(RUNR,pesModDis));
```

In CAPRI-MOD's notation: q = sum_i q_i. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e119"></a>
## e_synNMax (l. 4478-4480)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/fert_limits.py`, `e_synNMax`: e_synNMax (l. 4478-4480): the N purchases at most the cap per ha times the land, (P - cap x L) / Pscale <= 0.

```gams
e_synNMax(RUNR) $ %data%(runr,"MINFER","MAXS","Y") ..

 v_minfert(runr,"NITF") =l= %data%(runr,"MINFER","MAXS","Y")  * 1000;
```

Departures from CAPRI: none in the equation; written on the purchases times the land instead of on v_minfert (the same inequality for L > 0), scaled by the purchases' scale.

<a id="e120"></a>
## SUPBAL_ (l. 4551-4611)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/markets.py`, `SUPBAL_fodder`: SUPBAL_(r, FODDO) (l. 4551-4611) as the regional QP's fodder balance row over width columns: the use per head on the animals' columns (use: {column: t per head}), minus the output on the producing columns (crops: {column: t per unit}: the usable fodder per ha of the fodder crops, or the milk for feeding per head of the cows and the milk sheep and goats, CAPRI's COMF and SGMF). The right-hand side: SUPBAL_fodder_rhs.

```gams
SUPBAL_(RUNR_OMS_IN_SUPBAL(RUNR,OMS) %addtimedim%)  ..
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/markets.py](#m-capri-mod-supply-equations-supply-model-markets-py)).

<a id="e121"></a>
## SUM (l. 4585-4595)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/markets.py`, `SUPBAL_split_outputs`: SUPBAL_'s total output of an animal's two CAPRI activities, the part of a split column, per output: z, the heads moved from the high to the low activity (1000 model heads; the members' herds x_low = s X + z and x_high = (1 - s) X - z, supply/livestock.py), changes output o by z x o's output per head of the model animal x CAPRI's (DATA(low, o) - DATA(high, o)) / DATA(animal, o) (dairy_intensity.csv's dcomi_rel and dbeef_rel for DCOL and DCOH; cattle_intensity.csv's dbeef_rel for the bulls', heifers' and calves' splits).

```gams
SUM( (MPACT,A) $ (PACT_TO_O(MPACT,OMS) $ p_technFact(RUNR,MPACT,"LEVL",A)),
    v_actLevl(RUNR,MPACT,A) * (%data%(RUNR,MPACT,OMS,"Y")
```

Departures from CAPRI: o_a is the model animal's output per head (livestock_output_by_product_coef, CAPRI's production over the model's heads) and rel_o CAPRI's per head of its activities; the sum is CAPRI's where o_a is the activities' average at the base shares.

<a id="e122"></a>
## v_actLevl (l. 4586-4594)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/pesticides.py`, `yldPestFac_term`: The factor CAPRI puts on a crop's yield-driven term in each of its 16 places: 1 + (v_yldPestFac - 1) where the yield factor has a range (is not fixed), 1 elsewhere. SUPBAL_'s output term shown; the other places write the same factor (supply_model.gms l. 1068, 1107, 1207, 1227, 1264, 1372, 1409, 1431, 1452, 1811, 1843, 3728, 3755, 3888, 3902).

```gams
            v_actLevl(RUNR,MPACT,A) * (%data%(RUNR,MPACT,OMS,"Y")
$iftheni.till6 %ghgAbatement%==on
*      --- mitigation effect on yield considered
             * v_yldMit(RUNR,MPACT)
$endif.till6
*      --- endogenous pesticide use considered
$iftheni.Pes1 %PEST_DISAGG%==ON
             * (1 +(v_yldPestFac(RUNR,mPact,A)-1) $ (v_yldPestFac.range(RUNR,mPact,A) $ cact(mpact)))
$endif.Pes1
```

In CAPRI-MOD's notation: 1 + (y_cT - 1) [y_cT with a range]. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e123"></a>
## LINEAR_ (l. 4635-4643)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/objective.py`, `LINEAR_netPutQuant`: The purchases valued at their unit value (LINEAR_, l. 4635-4643): uvag x P, kEUR (uvag per t / 1000).

```gams
LINEAR_(RUNR)..    v_linObjePart(RUNR)  =E=
    SUM(  RUNR_OMOBJE(RUNR,OM_OBJE),
          v_netPutQuant(RUNR,OM_OBJE) * ( SUM(R_RAGG(RUNR,MSACT), (%data%(MSACT,"UVAG",OM_OBJE,"Y") $ (not p_useUvagScen) + (p_uvagScen(MSACT,OM_OBJE) $ p_useUvagScen) ))
                                        + (p_fnutuvag(RUNR,OM_OBJE) $ (p_useInputPScen $ sum(FNUT$sameas(OM_OBJE,FNUT),1)))    ))
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/objective.py](#m-capri-mod-supply-equations-supply-model-objective-py)).

<a id="e124"></a>
## LINEAR_ (l. 4635-4643)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/objective.py`, `LINEAR_netRevenue`: LINEAR_(r) (l. 4635-4769), its terms per unit of an activity: the activity's output value (CAPRI's sales, v_netPutQuant x UVAG, through SUPBAL_ per unit of the activity), less its variable cost (p_linObjeCont, CAPRI's negative values), plus its premium (DATA(PRME) x (1 + p_technFact(PRME))): the model's net revenue per ha or head (supply_module._compute_net_revenues).

```gams
LINEAR_(RUNR)..    v_linObjePart(RUNR)  =E=
```

Departures from CAPRI: the output value per head is CAPRI's MREV or TOOU (supply_module._compute_net_revenues: TOOU with the market part moving with its prices), the cost per head CAPRI's regional TOIN over the model's heads, the premium per head CAPRI's LEVL x PRME over the model's heads (livestock_*_coef.csv); where feeding is not inside the model, the feed cost moves with the feed prices (CAPRI: QUADRF_ and the feeds' market balances).

<a id="e125"></a>
## LINEAR_carbonTaxNITF (l. 4686-4692)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/objective.py`, `LINEAR_carbonTaxNITF`: The emission tax on mineral N's soil N2O (LINEAR_, l. 4686-4692): fac x P, fac = ef_dv (the direct and the volatilised N's indirect N2O x GWP x tax per t) [+ w (ef_d_nitr + ef_v_nitr): the nitrification inhibitor's change on the share w of mineral N under it].

```gams
+   v_netPutQuant(RUNR,"NITF")
    * (v_emiLoss(RUNR,"NETF","N2O","GasTot") + v_emiLoss(RUNR,"NETF","NH3","GasTot") * GHGEFS("EF4") + v_emiLoss(RUNR,"NETF","NOx","GasTot")* GHGEFS("EF4") )
        *  44/28      * p_globWarmPot("GN2O") *p_carbonTax("NETF","GWPA","perton")
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/objective.py](#m-capri-mod-supply-equations-supply-model-objective-py)).

<a id="e126"></a>
## LINEAR_carbonTax_pestYield (l. 4712-4723)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/objective.py`, `LINEAR_carbonTax_pestYield`: The emission tax on the change of the crops' residue and fixation N2O that the pesticide module's yield factor moves: LINEAR_'s tax on the taxed GGWP, of which GWPN2OCRO_ and GWPN2OLEA_ carry the yield factor on the residues and on the fixation.

```gams
*      ---  carbon tax on selected GHG emission types
*           Note1: ghgs includes GWPA and GLUC => summation covers both the cases of specific carbon prices for some emission types
*                  but also a "general" price for the whole GWPA or even GWPT.
*           Note2: This means that p_carbonTax(RUNR,ghgs,"perton") needs to be assigned without double counting!
*           Note3: p_carbonTax(RUNR,"N2OSYN","perton") => farm level but p_carbonTax(RUNR,"NITF","perton") => fertiliser industry level
        - sum(ghgs,p_carbonTax(RUNR,ghgs,"perton") * (

$ifi not %mitiTecPol%==on   (v_CO2EquEmis(RUNR,ghgs) $ (not sameas(ghgs,"GWPA")) + v_CO2EquEmis(RUNR,"GGWP") $ sameas(ghgs,"GWPA"))
*      ---  carbon tax on selected GHG emission types assuming constant baseline activities: incentivises technology choice only,
*           without (direct) impact on activity levels:
$ifi     %mitiTecPol%==on   (v_FxActEmis(RUNR,ghgs)  $ (not sameas(ghgs,"GWPA")) + v_FxActEmis(RUNR,"GGWP")  $ sameas(ghgs,"GWPA"))
```

Departures from CAPRI: the coefficient is held at the baseline, as the model's other emission coefficients (capri_mod/supply/ghg_tax.py); GWPN2OCRO_ and GWPN2OLEA_ write the yield factor without the technology factor, the accounts' residues carry it (the coefficient and dev follow the accounts). GWPN2OFIX_ (l. 3743-3761) is not taxed, as in CAPRI: GWPN2O_ leaves N2OFIX out of GN2O and GGWP (the accounts report it apart, ghg_fixation_n2o). With the applications exogenous (supply.pest_applications, CAPRI's runs) the yield factor is a constant of the solve and the term moves nothing.

<a id="e127"></a>
## LINEAR_carbonTax_ammOptions (l. 4717-4724)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/objective.py`, `LINEAR_carbonTax_ammOptions`: The emission tax on the ammonia options' change of the manure N2O through the loss cascade (LINEAR_'s tax on the emission types, l. 4717-4724, the options' share of v_CO2EquEmis): per option ef x v_actLevl x d, ef the tax's value per unit of the sub-activity and share (the base's own coefficient is in the activity's), d = s - s0. Vectors over the options (the builder sums).

```gams
- sum(ghgs,p_carbonTax(RUNR,ghgs,"perton") * (
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/supply/equations/supply_model/objective.py](#m-capri-mod-supply-equations-supply-model-objective-py)).

<a id="e128"></a>
## OBJEQF_ (l. 4773-4806)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/objective.py`, `OBJEQF_`: OBJEQF_ (l. 4773-4806) for one region, as the regional NLP minimises it: the objective's other terms, summed as the builder adds them (CapriRegionalNLP.__init__ and its blocks: the feeds' QUADRF_, the linear coefficients QUADRA_lin with the land market's LandMarket_cnst, the mitigation options' GHG_Mit_Cost_, the fertilisation block's LINEAR_ terms), plus QUADRA_'s quadratic part (with LandMarket_quad), kept apart for its Hessian.

```gams
OBJEQF_..  v_obje =E= SUM(RUNR,
```

Departures from CAPRI: the sign (the model minimises - v_obje); v_labCap.scale is 1 in the step (labCap_ is not written: the module's docstring).

<a id="e129"></a>
## LandMarket_ (l. 4830-4841)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/land.py`, `LandMarket_quad`: LandMarket_'s quadratic term (l. 4830-4841, Trustee_land on), the land market's cost 0.5 L'QL over the model's land types (keep: their positions in the data's order): Q = 1000 x the symmetric part of p_pmpQuadLandTypes (CAPRI's terms per ha, the model's land in 1000 ha) + 1e-9 x I (a regularisation; not in CAPRI).

```gams
LandMarket_(RUNR) $ (p_landIsFixed eq 0)..
    v_pmpCostLandMarket(RUNR)
```

Departures from CAPRI: the terms in 1000 ha (1000 x CAPRI's per ha) and their symmetric part, the same quadratic form; plus 1e-9 x I, a regularisation not in CAPRI.

<a id="e130"></a>
## QUADRF_ (l. 4876-4889)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/objective.py`, `QUADRF_`: QUADRF_(r) (l. 4876-4878) with QUADRF1_(r, a) (l. 4882-4889) substituted, the feeds' PMP terms of the objective, per animal and flexible feed: F x (CNST + 0.5 SLOP x u), F = FEDUSE_'s herd x u (feeding.py), u the per-head feed (CAPRI's v_feedInpCoeff), half_SLOP = 0.5 SLOP. Vectors over the animals' feeds (the builder sums).

```gams
QUADRF_(RUNR) ..
```

Departures from CAPRI: the linear coefficient c_f adds to CNST (capri_regional_nlp.calibrate_feed_terms, with CapriRegionalNLP.calibrate's correction dcnst) the tradable feed's price (CAPRI: the feed's use in its product's market balance, valued in LINEAR_ through v_netPutQuant x UVAG) and the emission tax per kg of feed (the spec's feed_ghg); the model minimises the cost, CAPRI maximises v_obje.

<a id="e131"></a>
## GHG_Mit_Cost_ (l. 4984-5116)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/mitigation.py`, `GHG_Mit_Cost_targFertMan`: The manure options' part of GHG_Mit_Cost_(r) (l. 4984-5116, the targFertMan base l. 5070-5075), kEUR (the regional objective's unit).

```gams
    GHG_Mit_Cost_(RUNR).. v_GHG_Mit_Cost(RUNR)  =E=

     sum{(R_RAGG(RUNR,MSACT),mitiTech_map(MSACT,PACT,allMitiTech,mitiTarget)),

*         - first part is the observed accounting cost per activity level

          [ (   p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"costParLin")
              + p_ghgMiti(MSACT,PACT,allMitiTech,mitiTarget,"costParLin")
              $ (NOT p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"costParLin"))) * v_Miti(RUNR,PACT,allMitiTech,mitiTarget)

*         ... except for the option GENET_REP which is expressed relative to the young cow price, see envind\breeding.gms

          * (1                                                                              $ (NOT SAMEAS(allMitiTech,"Genet_rep"))
            +(%data%(MSACT,"UVAG","YCOW",%timedim%) $ (not p_useUvagScen) + (p_uvagScen(MSACT,"YCOW") $ p_useUvagScen) )
                                                                                            $      SAMEAS(allMitiTech,"Genet_rep") )

*         - second part is the observed component quadratic in mitigation shares  (mitigation option AD_anCh)

          + .5 * (  p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"costParSqr")
                 +  p_ghgMiti(MSACT,PACT,allMitiTech,mitiTarget,"costParSqr")
                 $ (NOT p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"costParSqr"))) * sqr(v_Miti(RUNR,PACT,allMitiTech,mitiTarget))

*         - third part is the observed accounting revenues per activity level (mitigation option AD_anCh)

          - (   p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"revenue")
             + p_ghgMiti(MSACT,PACT,allMitiTech,mitiTarget,"revenue")
             $ (NOT p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"revenue"))) * v_Miti(RUNR,PACT,allMitiTech,mitiTarget)

*         - fourth part is the unobserved component linear in mitigation shares

          + (   p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"pmpParLin")
              + p_ghgMiti(MSACT,PACT,allMitiTech,mitiTarget,"pmpParLin")
              $ (NOT p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"pmpParLin"))) * v_Miti(RUNR,PACT,allMitiTech,mitiTarget)

*         - sixth part is the unobserved component quadratic in mitigation shares

          + .5 * (  p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"pmpParSqr")
                 +  p_ghgMiti(MSACT,PACT,allMitiTech,mitiTarget,"pmpParSqr")
                 $ (NOT p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"pmpParSqr"))) * sqr(v_Miti(RUNR,PACT,allMitiTech,mitiTarget))

*         - seventh part is a deduction of subsidies linear in mitigation shares

          - (   p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"subsidy")
              + p_ghgMiti(MSACT,PACT,allMitiTech,mitiTarget,"subsidy")
              $ (NOT p_ghgMiti(RUNR,PACT,allMitiTech,mitiTarget,"subsidy"))) * v_Miti(RUNR,PACT,allMitiTech,mitiTarget)

            ]
    ...
            + (v_ManureNPK(RUNR,"NITF") * (1 + v_incEmiAppl(RUNR)) * (1 + sum(gainsTechFert,
                                            ((p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"othImpact","NMAN")+p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"othImpact","EmiCalMan"))
                                            + (p_ghgMiti(MSACT,"cropMiti",gainsTechFert,"othImpact","NMAN")+p_ghgMiti(MSACT,"cropMiti",gainsTechFert,"othImpact","EmiCalMan"))
                                            $ (not (p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"othImpact","NMAN")+p_ghgMiti(RUNR,"cropMiti",gainsTechFert,"othImpact","EmiCalMan"))))
                                            * v_Miti(RUNR,"cropmiti",gainsTechFert,"N2OMAN"))))
                                            $ (sameas(PACT,"cropMiti") and sum(gainsTechFert $ sameas(allMitiTech,gainsTechFert),1) and sum(targFertMan $ sameas(mitiTarget,targFertMan),1))
    ...
```

In CAPRI-MOD's notation: (per region r, summed over the options o with a targFertMan target)

Departures from CAPRI: the manure trade enters at the tail (CAPRI scales ManureNPK, net of the trade, by the region's own tail factor); equal where the traded manure has the region's own loss ratio. One option here; the options of the region together (the inhibitor on manure and fertiliser timing on manure, CAPRI's targFertMan options of the Green Deal group) in GHG_Mit_Cost_targFertMan_opts.

<a id="e132"></a>
## v_actLevl (l. 5035-5044)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/mitigation.py`, `GHG_Mit_Cost_herd`: GHG_Mit_Cost_ of the ammonia options, charged on the herd (l. 5035-5044: v_actLevl x p_animProdDays / 365, the animal stock), per option: stock_w x v_actLevl x (c1 d + c2_half d^2), with d = s - s0 the share's change from its base (initial) share. stock_w: the places per unit of the activity x the sub-activity's weight; c1, c2_half: the calibrated cost terms at the base share (supply.ammonia_techs). Vectors over the options (the builder sums).

```gams
* [   sum(A $ (p_technFact(RUNR,PACT,"LEVL",A) $ AACT(PACT)),
      v_actLevl(RUNR,PACT,A)
      * ( (p_animProdDays(RUNR,PACT,"T")/365)                  $ (not SupplTech(allMitiTech))
        + (p_animReq(RUNR,PACT,"T","DRMA" %addtimedim%) * p_animProdDays(RUNR,PACT,"T") / 1000
            * p_emisFeed(RUNR,PACT,"T",allMitiTech,"ShrOfDM")) $ ( (sameas(allMitiTech,"Line_Tot") or sameas(allMitiTech,"Nitr_Tot") or sameas(allMitiTech,"3NOP_Tot"))
                                                                 $ catact(PACT)
                                                                 $ mitiTech_map(MSACT,PACT,allMitiTech,"CH4ENT")))
         )
```

Departures from CAPRI: in form only: the cost is written around the base shares s0, c1 (s - s0) + 0.5 c2 (s - s0)^2, which is CAPRI's c1' s + 0.5 c2 s^2 with c1' = c1 - c2 s0 up to a constant.

<a id="e133"></a>
## GHG_Mit_Cost_catc (l. 5053-5056)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/mitigation.py`, `GHG_Mit_Cost_catc`: GHG_Mit_Cost_ of winter cover (the catch crops) and of the buffer strips (each class and target), charged on the UAA (l. 5053-5056): uaaEqu x (c1 m + c2_half m^2), kEUR; c1 = costParLin + pmpParLin (+ the calibration's linear term), c2_half = 0.5 pmpParSqr. uaaEqu is the current land with the option a choice, CAPRI's v_actLevl(uaaEqu) (K186, premiums.py).

```gams
+ v_actLevl(RUNR,"uaaEqu","T") $ (    sameas(PACT,"CATC")
                                  or (sameas(PACT,"uaarmiti") and sum(mitiTechNLim $ sameas(allMitiTech,mitiTechNLim),1))
                                  or (sameas(PACT,"cropMiti") and sum(mitiTechBuff $ sameas(allMitiTech,mitiTechBuff),1))
                                  or (sameas(PACT,"cropMiti") and sum(mitiTechBiod $ sameas(allMitiTech,mitiTechBiod),1)))
```

Departures from CAPRI: none.

<a id="e134"></a>
## GHG_Mit_Cost_legSh (l. 5058-5059)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/mitigation.py`, `GHG_Mit_Cost_legSh`: The legume share's part of GHG_Mit_Cost_(r) (l. 4984-5116, its base l. 5058-5059), kEUR: OFAR's level (1000 ha) x (c1 v + c2_half v^2), c1 = costParLin + pmpParLin (+ the calibration's linear term), c2_half = 0.5 pmpParSqr (envind/leg_share.gms; tools/build/build_legsh_option.py), v = v_Miti(OFAR, LegSh, BioFix).

```gams
*           ... or simply the activity level for increased legume share in temporary grasland or rice measures
            + sum(A $ p_technFact(RUNR,PACT,"LEVL",A),v_actLevl(RUNR,PACT,A))                   $ (sameas(PACT,"OFAR") or sameas(PACT,"PARI"))
```

Departures from CAPRI: none.

<a id="e135"></a>
## GHG_Mit_Cost_ureaSubst (l. 5063)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/mitigation.py`, `GHG_Mit_Cost_ureaSubst`: The urea substitution's part of GHG_Mit_Cost_(r) (l. 4984-5116, its base l. 5063), kEUR: the mineral N bought (t) / 1000 x (c1 v + 0.5 c2 v^2), c1 = costParLin + pmpParLin (+ the calibration's linear term), c2 = pmpParSqr (envind/ammo_tech.gms; tools/build/build_urea_subst_option.py), v = v_Miti(cropMiti, UreaSubst, NH3SYN).

```gams
- v_netPutQuant(RUNR,"NITF")                                                        $ (sameas(PACT,"cropMiti") and sameas(allMitiTech,"UreaSubst"))
```

Departures from CAPRI: none (the base is the purchases alone, without the fertiliser options' factor of their targFertSyn base, l. 5064-5069).

<a id="e136"></a>
## GHG_Mit_Cost_till (l. 5077-5080)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/mitigation.py`, `GHG_Mit_Cost_till`: The tillage options' part of GHG_Mit_Cost_(r) (l. 4984-5116, the tillage base l. 5077-5080), kEUR: the tillage area (1000 ha) x (c1 m + c2_half m^2), c1 = costParLin + pmpParLin (+ the calibration's linear term), c2_half = 0.5 pmpParSqr (envind/tillage.gms; tools/build/build_tillage_options.py), m = v_Miti(cropMiti, tech, CO2SEQ).

```gams
*           ... or in case of tillage measures and biochar by arable land use

             + (sum((A,MCACT) $ (%data%(runr,mcact,"tillset","y") and p_technFact(RUNR,mcact,"LEVL",A)),v_actLevl(RUNR,MCACT,A)))
              $ (sameas(PACT,"cropMiti") and sum(mitiTechTill $ sameas(allMitiTech,mitiTechTill),1))
```

Departures from CAPRI: none (the model's crops are CAPRI's crops of the set, definitions.TILLAGE_CROPS).

<a id="e137"></a>
## GHG_Mit_Cost_supplementSlack (l. 5103-5112)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/mitigation.py`, `GHG_Mit_Cost_supplementSlack`: The penalty on the ration fat limit's slack in GHG_Mit_Cost_(r) (l. 5103-5112), kEUR: 999999 x the linseed's share squared x the herd x the dry-matter intake per head (t) x the slack (SupplementPerc_, equations/supply_model/ feeding.py; only where linseed is used: 0 at v = 0).

```gams
*         - special penalty part to control total fat content of feed intake
*
   + sum{(R_RAGG(RUNR,MSACT),mitiTech_map(MSACT,AACT,"Line_Tot",mitiTarget),A) $ p_technFact(RUNR,AACT,"LEVL",A),
*                   soft constraint shall only be active if Line_Tot is used (e.g. not in reference scenario):
                    sqr(v_Miti(RUNR,AACT,"Line_Tot",mitiTarget))
                   * v_actLevl(RUNR,AACT,A)
                   * p_animReq(RUNR,AACT,"T","DRMA" %addtimedim%) * p_animProdDays(RUNR,AACT,"T") / 1000
                   * v_supplementSlack(RUNR,AACT,"Line_Tot")
                   * 999999}
```

Departures from CAPRI: none: CAPRI's v_Miti^2 v_actLevl is passed as z^2 / X (the heads adopting over the herd) per model animal, or s_m^2 h_m per CAPRI activity with the supplements per member (regional_nlp/supplement_members.py).

<a id="e138"></a>
## QUADRA_ (l. 5284-5354)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/objective.py`, `QUADRA_`: QUADRA_(r) (l. 5284-5354) with GRPLEVL_(r, GRP) (l. 4892-4895) substituted, the quadratic part of the PMP terms of the activity levels in the regional NLP: 0.5 y'Qy, Q the regional problem's matrix: the model's PMP matrix (supply_module: the crops' terms from CAPRI's 2030 calibration, the technologies' and the crop groups' collapsed to the model's activities, tools/build/build_pmp_capri_2030.py) and, with the land market, LandMarket_'s terms on the land columns (land.py LandMarket_quad). CasADi (the NLP gives its Hessian to IPOPT directly).

```gams
QUADRA_(RUNR) ..  v_sumOfPmpTermsLevls(RUNR) =E= (
```

In CAPRI-MOD's notation: QUADRA_ = f'x + 0.5 x'Qx (the linear part in QUADRA_lin).

Departures from CAPRI: the PMP terms are calibrated by the model (supply_module: Q from CAPRI's 2030 terms where CAPRI has them, else from the supply elasticities; f so that the base is optimal) and the crop groups' levels are substituted into Q.

<a id="e139"></a>
## sum (l. 5284-5354)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/objective.py`, `QUADRA_cattle_members`: QUADRA_(r)'s diagonal effects of CAPRI's cattle activities in the model's coordinates of one model animal: the Hessian block over the animal's herd X and its split columns z, T' diag(q) T with T = [s | E].

```gams
sum((qact,A,A1) $ (p_technFact(RUNR,qact,"LEVL",A) $ p_technFact(RUNR,qact,"LEVL",A1)),
   v_actLevl(RUNR,qact,A)*v_actLevl(RUNR,qact,A1)
   * (    p_pmpQuadTechn(RUNR,qact,A,A1)
```

In CAPRI-MOD's notation: CAPRI's cattle activities m of the model animal (DCOL, DCOH of DCOW; BULL, BULH of BULF; HEIL, HEIH, HEIR of HFRS; CAMF, CAMR, CAFF, CAFR of CALV) carry one technology T each and no other PMP term (CAPRI's 2030 p_pmpQuadPact holds crop groups only), so their part of QUADRA_ is 0.5 sum_m q_m x_m^2 on their levels. The model's members x_m = s_m X + sum_k E_mk z_k (supply/livestock.py; s_m the member's base share of the animal's heads, E_mk = +1 where split k moves heads into m, -1 out of it), so x = T y with y = (X, z) and 0.5 x' diag(q) x = 0.5 y' (T' diag(q) T) y:

Departures from CAPRI: none in the quadratic (an exact change of coordinates); the linear part is the model's calibration (QUADRA_lin).

## The modules' departures

The departures the modules' docstrings state for their blocks, for the entries above that state none of their own.

<a id="m-capri-mod-supply-equations-supply-model-air-water-py"></a>
### capri_mod/supply/equations/supply_model/air_water.py

Departures from CAPRI: with environment.manure_n_form "cascade" (the default) the manure NH3 of every stage is CAPRI's loss cascade at the solution (NH3MAN_ on v_emiLoss; environmental_module.py), the genetics columns' manure N (genet_eff, genet_yld: genetics_shift) and the splits' as manure-equivalent heads (the low-N feed's factor on MANN in the accounts to check, KNOWN_ISSUES K189); in the other form CAPRI's 2030 shares, the stages summed, the options' effects added afterwards (the N the ammonia options keep, the inhibitor on manure); the mineral NH3 share is CAPRI's 2030 ratio, rescaled by the fertiliser options' factor (fert_side_factors); NO3RUN_ as CAPRI's (RunTot: the housing runoff included; until 3 December 2026 the surface runoff only, the crops' part of the report, KNOWN_ISSUES K189); NO3LEA_ is computed by source, as CAPRI's accounts allocate it to the crops (envind/gases.gms l. 696-745), not as CAPRI's v_nutSurSoiKt x v_nitrBalance(Leach) (e = EXPPRD / IMPORT of CAPRI's 2030 reference).

<a id="m-capri-mod-supply-equations-supply-model-feeding-py"></a>
### capri_mod/supply/equations/supply_model/feeding.py

Departures from CAPRI: the feeds outside feed/ration.py's FEED_ELAS are held at their base amount per head (the fixed term; CAPRI's v_feedInpCoeff are variables for every feed with p_maxFeedShare). The requirement's changes by the options' columns (supply/livestock.py _genetics_columns; z the heads adopting, CAPRI's v_Miti x v_actLevl) and by the dairy and cattle split columns are linear terms d x z (the spec's req_extra), in REQSE_split's total form.

<a id="m-capri-mod-supply-equations-supply-model-gwp-py"></a>
### capri_mod/supply/equations/supply_model/gwp.py

Departures from CAPRI: one liming coefficient per ha for every crop (CAPRI: EMISCALC(CO2LIM) per activity, which is the region's UAAR value for every crop in CAPRI's Green Deal step, so the same; KNOWN_ISSUES K189); CO2UREA in CAPRI's report form, the urea share less the share switched by the urea substitution (gases.gms l. 833-835, environmental/equations/gases.py EMISCALC_CO2UREA; environmental_module.py), where the supply model's row takes IniShare - v_Miti with IniShare 0 (envind/ammo_tech.gms l. 2353); neither enters GGWP (CAPRI's GCO2 is CO2LIM only); GWPTOT_ has no NETTRD (CAPRI's permits bought as a security device, priced at 10 x the tax). (compute_ghg's own CO2UREA, which compute_indicators replaced, was removed on 3 December 2026.)

<a id="m-capri-mod-supply-equations-supply-model-inner-fert-py"></a>
### capri_mod/supply/equations/supply_model/inner_fert.py

Departures from CAPRI: - K159 (the project lead's decision of 15 November 2026; DEP-49): at a flow's lower bound 0.001 x mode the first-order condition has the bound's multiplier nu >= 0 as well, term + nu = 0 with nu (u - lb) = 0, written as the smoothed Fischer-Burmeister function of (u - lb, -term) (e_focFertDist_FB); by default only in the retry of a failed solve. - The regulations' slack v_fertDistReguSlack is the support's distance Y - x itself (no slack variable), and the support's bound is margin x Y (fertiliser.support_margin, CAPRI's 0.999 on the slack).

<a id="m-capri-mod-supply-equations-supply-model-markets-py"></a>
### capri_mod/supply/equations/supply_model/markets.py

Departures from CAPRI: (docs/FODDER_BALANCE.md)  u_c is CAPRI's base fodder use over the base fodder area (its on-farm share, p_onFarmShare, and the base yield embedded; CAPRI's production moves with v_yldMit); the base gap G is held as a constant (K36, K46: CAPRI's baseline holds its balances); the QP's right-hand side has a tolerance of 1e-9 x the row's scale.

<a id="m-capri-mod-supply-equations-supply-model-methane-py"></a>
### capri_mod/supply/equations/supply_model/methane.py

Departures from CAPRI: the cattle's enteric CH4 from the feed mix follows CAPRI's p_emisFeed (envind/gases.gms l. 367-375) on the feeds' dry matter (the regional NLP's rations, feed_dm); the covers' and low-emission housing's effects on manure CH4 (CovStorLow, CovStorHigh, AirPurCovLow, AirPurCovHigh, LowEmHous: othImpact CH4MAN) are not in the accounts; ghg_tax.py writes the enteric factor per t of dry matter in its own order of operations (GWPCH4ENTaact_feedCoef; the accounts: GWPCH4ENTaact_feed), the same value to rounding.

<a id="m-capri-mod-supply-equations-supply-model-n2o-py"></a>
### capri_mod/supply/equations/supply_model/n2o.py

Departures from CAPRI: with environment.manure_n_form "cascade" (the default since 30 November 2026) the manure stages are CAPRI's loss cascade at the solution's option shares (environmental/nox.py manure_cascade_shares), the genetics columns' manure N (genet_eff, genet_yld: genetics_shift) and the splits' as manure-equivalent heads (the low-N feed's factor on MANN in the accounts to check, KNOWN_ISSUES K189), and GWPN2OAMM_'s manure term in the GWP rows NH3 + NOx of each stage (CAPRI's); in the other form the stages are summed on one item (N2O_MAN) with CAPRI's 2017 shares and the options' effects applied afterwards, NH3 only in GWPN2OAMM_'s manure term. GWPN2OSYN_ and GWPN2OAMM_'s mineral term are one line, rescaled by the fertiliser options' factors (fert_side_factors); GWPN2OCRO_'s residues are the N balance's CRESID (CAPRI's MANN - AtmDep - Mineralis at its 2030 reference: the residue N2O of IR020000, FR630000, DK000000, DE210000 equal to its reported N2OCRO), with N2OREGIO's burned, fuel and feed shares taken out since 3 December 2026 (N2OREGIO_factor; KNOWN_ISSUES K189). (compute_ghg's own soil N2O, which compute_indicators replaced by GWPN2OSYN_ on the balance's mineral N, was removed on 3 December 2026.)

<a id="m-capri-mod-supply-equations-supply-model-n-flow-py"></a>
### capri_mod/supply/equations/supply_model/n_flow.py

Departures from CAPRI: none in the equations. CAPRI's own code is kept where it reads oddly (REGISTERED, docs/dev/N_CASCADE_SPEC.md section 4): * HOUSN_ sums only LowEmHous, AirPur, AirPurCovLow, AirPurCovLowC, AirPurCovHigh and ManAcid, so the storage covers' N2O effect, moved by ammo_tech.gms (l. 2236) from N2OSTO to N2OHOU, does not act; * STORN_ takes NH3 + NOX off before N2 only (N2O at storage is 0 by data); * APPLN_ takes NH3 + NOX off for N2O inside the bracket multiplied by (1 - runoff). The options' terms with a zero effect are left out of the sums (_terms; e x share = 0 exactly).

<a id="m-capri-mod-supply-equations-supply-model-nutrients-py"></a>
### capri_mod/supply/equations/supply_model/nutrients.py

Departures from CAPRI: the rows are scaled (by the groups' and pools' prior modes and the purchases' scale); the pools' $ conditions (a region without animals or crops) are the builder's (a pool without flows has no row).

<a id="m-capri-mod-supply-equations-supply-model-objective-py"></a>
### capri_mod/supply/equations/supply_model/objective.py

Departures from CAPRI: CAPRI's v_emiLoss(NETF, N2O, GasTot) moves with the fertiliser options (GASTOTNETF_); the model takes the accounts' factor on the share w of mineral N under the nitrification inhibitor, 1 - w + w (1 - lit)(1 + NMIN) (EnvironmentalModule.fert_side_factors), added to the base factor as w (d_nitr + v_nitr); the leaching term is priced on the purchases at CAPRI's Green Deal reference leaching share (REGISTERED: SupplyModel._ef_mineral_lea).
