# CAPRI's material outside git

Status: 31 October 2026. The model runs from the repository alone: its data are in `capri_data/`. The builders that
derive those data from CAPRI's own exports (tools/build, run by `doit`, `dodo.py`) also read CAPRI's material that is
not in git, because of its size (one export is 388 MB) and because it is CAPRI's. This page lists that material: where
it goes, what each file is, which CAPRI archive or export it comes from, and which builder reads it.

## Where it goes

All paths are relative to the repository. None names a folder of a particular machine, and
`capri_mod/tests/test_portable_paths.py` checks that no file does.

- **`capri_sources/`** at the repository root (not committed; `.gitignore`). Another folder can be used instead, named
  by the environment variable `CAPRI_SOURCES`. It can also be a symbolic link to CAPRI's folders.
- **`capri_sources/reference/`**: CAPRI's files converted for the parity tests and for two builders (section "The
  reference folder" below; another folder with `CAPRI_REFERENCE`). Until 4 November 2026 it was `capri_reference/` at
  the repository root, with its README in git.

The model's own data, `capri_data/`, are defined once too, in `capri_mod/paths.py` (`DATA_DIR`; another folder can
be named by the environment variable `CAPRI_DATA_DIR`): the package, its tests, the tools (`tools/lib/paths.py`'s
`DATA`), the web app and `dodo.py` take the data folder from there, as CAPRI takes its data and results folders from
its settings; `capri_mod/tests/test_paths.py` checks that no file joins the path to `capri_data` by hand.

The locations of CAPRI's material are defined once, in `tools/lib/paths.py` (`SOURCES`, `EXPORTS`, `REFERENCE`). The pipeline's
declaration (`tools/pipeline/builders.json`) writes them as `$SOURCES`, `$EXPORTS` and `$REFERENCE`.

If a file is missing:
- **doit** reports the task and skips it.
- **A builder run by hand** stops with the missing path and says which folder it belongs to and what that folder holds.

## Layout of `capri_sources/`

Each folder is listed with what it holds, where it comes from, and the builders that read it.

**`exports/`**: CAPRI's exports as delivered, one file each, not unpacked (list below).

**`datam_mirror_2040/`**: the project lead's extracts of CAPRI's 2040 results from the JRC DataM dashboard MRL_TO_LOQ_2
(import production standards, pesticides), four `.xlsx` files as uploaded on 5 November 2026 (the dashboard's four
copies of the area table are identical in levels: one kept).
- Read by: build_datam_mirror_2040_reference (to the reference folder only; not a model input).

**`capreg/`**: CAPREG's 2017 results, `res_17<MS>.txt`.
- From: the gdxdump listings of `output/results/capreg/res_17<MS>.gdx`, in `res_17zip.zip` (27 member states) plus single
  files. `tools/gams/dump_capreg_explicit.gms` makes them. Since 25 November 2026 written again from the GDX files
  (`results/capreg/` below) by tools/build/restore_capreg_listings.py, at the listings' 15 digits (the earlier copies
  had been lost): with --check every value equals capreg_base's (the 27 countries it took from the listings exactly,
  the 8 from the GDX at 15 digits), and build_ration_trajectory_2030 rebuilds its committed files byte for byte.
- Read by: about 40 builders, e.g. build_capri_base, build_crop_economics_2017, build_land_rents and build_world_prices.

**`capri_export/`**: CAPREG's DATA2 per country, `DATA2_<CC>.txt`, and the PMP terms `quadTechn_<CC>.txt` and
`quadPact_<CC>.txt`.
- From: `capri_export_zip.zip`; tools/gams/dump_capreg_explicit.gms makes the files.
- Read by: extract_all_from_data2, extract_remaining_nine, ingest_pmp_terms.

**`pmp2030/`**: CAPRI's 2030 PMP terms `pmppar_21730<CC>defaulta.txt` and the estnlp estimates
`estnlp_results_{PELA,VB,VD}.txt`.
- From: `tools/gams/export_pmp_2030.gms`, run in a CAPRI installation.
- Read by: build_pmp_2030, build_pmp_recipe.

**`feed_export/`**: CAPRI's feed PMP terms, `pmppar_17<CC>_feedpmp.csv`.
- From: `feed_export.zip`.
- Read by: build_feed_ration.

**`land_export/`**: CAPRI's land-market terms, `pmppar_17<CC>_p_pmpQuadLandTypes.csv` and the others of the zip.
- From: `land_export.zip`.
- Read by: build_land_market.

**`estnlp/`**: CAPRI's estnlp estimates, `estnlp_PELA.txt` and the others.
- From: `estnlp-gtap-trade.zip`.
- Read by: ingest_pela_gtap, build_pmp_own_price_elasticities.

**`supelas/`**: CAPRI's supply elasticities, `supply_elas_2_1720<CC>defaulta.txt`.
- From: `supply_elas_2_1720REMAINI_NGdefaulta.zip`, unpacked.
- Read by: the builders read the zip itself, from `exports/`. (The check tools/check/pmp_supply_elas_check.py read
  these files until 6 December 2026; its successor tools/check/supply_point_elas_check.py reads CAPRI's 2030 files of
  the raw set nuvolaTeam/capri-mod-raw, capri/results/arm/supply_elas_2_1730<CC>defaulta.)

**`fert/`**: `multfact_1730.txt`, the gdxdump of `p_CropNutNeedMultFact` from `priFertDist_*1730*.gdx`.
- From: the command in tools/build/build_overfert_factors.py's docstring.
- Read by: build_overfert_factors.

**`costsavings/`**: `costsavings_{ini,max}_21730_jul15.csv`.
- From: `costsavings_ini_21730_jul15.zip`.
- Read by: extract_capri_costsavings.

**`gams/`**: CAPRI's GAMS source tree, CAPRI star 3.0 (the code of the project lead's runs; `supply/supply_model.gms`
5,557 lines, `arm/market_model.gms` 4,607).
- From: `gams.zip` of 17 June 2026 (the project lead's archive `gams__3_.zip` is the same code with the solver edits).
- Read by: build_ad_option, build_ammonia_cost_tables, build_bilateral_market, build_capri_crop_n_coefs (fertpar.gms,
  def_gascoeff.gms, sets.gms: the tables and sets of the crops' nutrient data, K191), build_cover_crops,
  build_digestibility_table, build_enteric_feed_factors, build_eu_market_blocks, build_feed_bulks, build_histosol,
  build_manure_pool_costs, build_organic_yield_gap, build_unit_catalogue, build_yield_price_elasticity,
  build_active_technologies, build_greendeal_targets; the CAPTRD builders build_captrd_globiom_sets,
  build_captrd_aglink_sets, build_captrd_agriprod, build_captrd_national and build_captrd_biofuel, and
  build_rd_inputs. Until 20 November 2026 the five CAPTRD builders read the course copy's gams folder
  (`course_capri_git/gams`, which is CAPRI's July 2026 release, not star 3.0; deleted that day); rerun on star 3.0
  their outputs are the same, apart from the text of one statement listed in `_unparsed.csv` of the Aglink sets
  (a path written with backslashes in star 3.0).
- The equation refactor's checks (tools/refactor/check_gams_quotes.py, check_gams_citations.py and
  capri_mod/tests/test_refactor_checks.py) read it and skip when it is not star 3.0.

**`gui/`**: files of CAPRI's GUI folder (the project lead's copy): `capri_gui_definition.xml` (the GUI's controls, their
titles, GAMS names and options) and `batchfiles/greendeal_scen2.txt` (the batch of CAPRI's Green Deal production runs,
author P. Witzke; its section "f2f" phases the Green Deal group's targets in by simulation year).
- From: `GUI.zip`, the project lead's copy of CAPRI's GUI folder (uploaded 7 November 2026); the two files unpacked
  as they are (the batch with its Windows line ends).
- Read by: build_greendeal_batch_targets (with `gams/pol_input/greendeal/greendeal_scenarios.gms`).

**`dat/`**: CAPRI's `dat` folder as parquet, the project's mirror of it.
- From: the project lead. The public mirror of CAPRI's dat folder on Hugging Face (dataset jrc-ai/capri, an older dat
  vintage) is not a source of the model (the project lead, 29 November 2026). Three files copied from it on 10 November
  2026 (worldPop, p_nutrientCont, p_fossilFuel) were read by no code and were removed on 29 November 2026; the
  builders read the installation's versions (`dat_parquet/arm/allpop`, `dat_parquet/biofuel/fossilFuel`, and the
  nutrient contents' Excel export below). jrc-ai's p_nutrientCont differs from the installation's (1,206 records
  against 1,320, 16 values).
- Read by: build_captrd_dat (`dat/baseline/ageline/ageline.parquet`).

**`results/global/`**: CAPRI's global results that CAPTRD reads (captrd/longrun_supports.gms):
`longrun_info_fac_defaulta.gdx` (p_longRunInfoAll) and `GLOBIOM_GL_longrun_defaulta.gdx` (p_globiomInfo).
- From: the project lead's installation (9-10 November 2026). Re-sent on 11 November 2026, identical (SHA-256);
  `GLOBIOM_EU_longrun_defaulta.gdx` received the same day (p_globiomInfo, scenario GLOBIOM_EU_EUCLIMIT6_S2_50CV
  only), in this folder.
- The files hold the scenarios GLOBIOM_EU_EUCLIMIT6_S2_50CV and SSP2+ref_REF+scenRCPref, not the reference run's
  selection globiom_eu_bright_s0_2023+REFERENCE+REFERENCE (CAPTRD's results_1770 hold no Longrun records: the run had
  no GLOBIOM long-run information).
- Read by: tools/build/build_captrd_longrun.py (through dat_parquet/global/longrun_info_fac_defaulta).

**`gams_extra/`**: `fortrd.gms`, CAPTRD's settings include as delivered (empty: the GUI sets CAPTRD's settings; the
reference run's are its META, docs/dev/CAPTRD_MOD.md).

**`dat_parquet/`**: GDX files of `dat_local/` converted to Parquet by tools/build/convert_capri_gdx.py (every record,
NA and UNDF named in the column `special`), one folder per file and one file per symbol:
`baseline/aglink2023dgAgri_oriEUdata/` (all 29 symbols) and `baseline/AGLINK2019dgagri_oridata/p_aglinkOri.parquet`;
added on 11 November 2026: `baseline/data_SSPV3_update/` (SSP_DATA), `arm/allpop/` (worldPop),
`global/longrun_info_fac_defaulta/` (of results/global) and `global/globiom_eu_bright_s0_2023+REFERENCE+REFERENCE/`
(the 36 symbols of the GLOBIOM file below); added on 25 November 2026: `miterra/mirror_non_changeable_parameters_norway/`
(8 symbols) and `miterra/mirror_miterra_inputs_norway/` (20 symbols), of dat_local/miterra.
- Read by: capri_mod/pipeline/captrd/aglink.py (CAPTRD's Aglink stage; c, m, p, m_eq, p_dbvar and the 2019 fish data)
  and tools/build/build_captrd_aglink_sets.py (c, m, p, m_eq).

**`dat_local/`**: files of CAPRI's `dat` folder the mirror above does not hold, under their paths in `dat`:
`envind/lulucf_emissions_original_source.gms` (p_PEATSH_def), `policy/livestock_units.gms` (p_LUUnits) and
`scen/ghgtech/holdingsLSU.gdx` (p_holdLSU).
- From: the project lead's CAPRI installation (4 November 2026).
- Read by: extract_capri_dat_local (p_PEATSH_def); convert_sources_to_csv (p_LUUnits). holdingsLSU.gdx confirms
  capri_data/2017/abatement/ammonia/p_holdLSU.csv (identical records), built from a dump before.
- Added on 25 November 2026: `miterra/mirror_non_changeable_parameters_norway.gdx` (SHA-256 bd47a801...) and
  `miterra/mirror_miterra_inputs_norway.gdx` (c1d4a7d6...), CAPRI's Norwegian MITERRA data as the project lead's
  installation holds them (the version of the 2030 Green Deal reference run), converted to `dat_parquet/miterra/` by
  tools/build/convert_capri_gdx.py; read by tools/build/extract_capri_dat.py in place of the dat mirror's copies, whose
  p_NO_ControlStrategies differed in four records (the hens' and other poultry's low-emission housing shares of 2000
  swapped, none for 2020); the other twelve symbols read are identical.
- Goes to the Hugging Face set with the rest of capri_sources (MODEL_CONTENT_PLAN §12b).
- Added on 10 November 2026 (the project lead's installation; CAPTRD's inputs for Steps 2-3, docs/dev/CAPTRD_MOD.md
  section 12.1), under their paths in `dat`:
  - `baseline/`: `aglink2023dgAgri_oriEUdata.gdx` (c, m, m_eq, p, p_dbvar), `AGLINK2019dgagri_oridata.gdx`
    (p_aglinkOri; delivered as aglink2019dgAgri_oriData.gdx, renamed to the name load_aglink2023dgAgri.gms l. 205
    reads), `aglink2023macro.xlsx` (CAPTRD makes ctrCode.gdx and aglink2023macro.gdx from it with gdxxrw, l. 913-927),
    `data_SSPV3_update.gdx` (SSP_data), `recent_mlk_yld.gdx` (p_recentMlkYld), `dairy_targets_agri.gms`,
    `necp_expert.gms`; not read by CAPTRD: `aglink2019OECD_oriData.gdx`,
    `Comtrade_UKR_2023_Export_Cereals-Oilseeds-Oils-Meals_Jan-Sep.xlsx` (arm/data_prep.gms);
  - `arm/`: `allpop.gdx` (worldPop), `allpop.gms`, `nutrient_cont_usda.gdx` (p_nutrientCont);
  - `coco/Agri_Prod.gdx` (p_AgriProd); `capreg/regional_mlk_prod.gms`;
  - `biofuel/`: `primes_ref_060722.gdx` (p_PrimesWithUnits; the run's %primesBiofuelFile%), `fossilFuel.gdx`
    (p_fossilFuel; equal to the mirror's record for record), `biofuel_data.gms`,
    `POTENCIA_processing/POTENCIA_transport_energy_outlook.gdx`;
  - `global/reg_mappings.xlsx` (GlobiomCountry, GlobiomCountry_FAOreg, FAOreg_AGLINKregions, l. 931-951).
- Added on 11 November 2026: `global/globiom_eu_bright_s0_2023+REFERENCE+REFERENCE.gdx`, GLOBIOM-EU's Brightspace
  2023 baseline (A. Deppermann to P. Witzke, 23 October 2023, per global/convert_globiom.gms l. 282-287), the raw input
  of the long-run selection of the reference run; read by CAPRI's global/convert_globiom.gms (capri_mod/pipeline/captrd/
  globiom.py, through dat_parquet).
- Added on 11 November 2026: `global/GLOBIOM-EU_EUCLIMIT6_S2_50CV.gdx` (GLOBIOM-EU's EUCLIMIT6 file, equal to the
  course mirror's dat/global copy), the input of CAPRI's conversion in GLOBIOM_EU_longrun_defaulta.gdx;
  `capreg_tseries/Capreg_tseries/<CC>_17.gdx` (35, upload Capreg_tseries.zip).
- Added on 20 November 2026 (the project lead's star 3.0 installation), the inputs of build_rd_inputs (its `--dat`):
  `policy/rdNewMeasuresRegDist.gdx` (p_rdNewMeasuresRegDist, policy/extend_rd_baseline.gms l. 110),
  `policy/rd_spend_2007_2013_se.gdx` (p_seLbuData, policy/rd_logic.gms l. 354), `baseline/clueLandPartition.gdx`
  (p_clueLandPart, policy/rd_static.gms l. 130) and `baseline/ae_lfa_fes.gdx` (p_fes, l. 131). Until then
  build_rd_inputs read them from the course copy's dat folder (deleted that day); the four files are byte-identical to
  that copy's, and the builder's outputs are unchanged. Published the same day as Parquet in the raw set below
  (`capri/dat/policy/<file>/`, `capri/dat/baseline/<file>/`). build_captrd_biofuel reads `biofuel/biofuel_data.gms` (above;
  the name star 3.0 includes, biofuel/biofuel_trends.gms l. 1344), until then the course copy's `Biofuel_data.gms`,
  which differs only in path separators and the encoding of two comments; the builder's outputs are unchanged.
- Added on 24 November 2026 (the project lead's file): `feed/porkreq.gms`, CAPRI's pig-fattening requirements by
  weight class (TABLE p_pigsReqHighWgt and p_pigsReqLowWgt; included by feed/feed_decl.gms l. 191), read by
  build_req_or_man_params (its `--dat`) for the fattened pigs' manure (capri_mod/feed/equations/req_or_man_fnc.py,
  KNOWN_ISSUES K179). Published the same day as Parquet in the raw set below (`capri/dat/feed/porkreq/`). The
  project lead's fedcof.gms of the same day is the file the builders already read (capri_sources/exports/fedcof.gms,
  build_mitigation_inputs's p_nutCont): the same table, one comment's encoding apart.

**`results_local/capreg/`**: CAPREG's time series `res_time_series_17<CC>.gdx` (35; DATA1, RALL, DB_COLS, DB_ROWS,
META; upload res_time_series_17ES.zip), read by create_longrun_info.gms l. 66-70 (through dat_parquet/capreg).

**`reference/globiom/`**: CAPRI's conversion of the EUCLIMIT6 file, `GLOBIOM_EU_longrun_defaulta.gdx` (p_globiomInfo,
SelecScen) and its Parquet, compared with in test_captrd_globiom.py.

Parquet added on 11 November 2026 (tools/build/convert_capri_gdx.py): `dat_parquet/global/GLOBIOM-EU_EUCLIMIT6_S2_50CV/`,
`dat_parquet/capreg/res_time_series_17<CC>/`, `dat_parquet/capreg_tseries/<CC>_17/`; and from the fao_agg listing
(tools/build/build_fao_agg_reference.py --parquet) `dat_parquet/global/fao_agg_17_defaulta/` (p_dataMarket,
p_biofuelData, p_aglinkGrowthFactor).

**`results/permits/`**, **`results/arm/`**: CAPRI's GHG and technology result files, received 10 November 2026, as
capmod.gms l. 1641-1645 writes them (results\permits\res_<scenario>_21730.gdx: v_Miti, p_ghgMiti, EMISCALC,
v_actLevl, p_animReq, ...): the Green Deal step's (the project lead's run of 10 November 2026) and the
endogenous-technology reference's ini and max runs' (the files carry no META: their date and origin are not
recorded); and the market model's debug dump at the Green Deal step's preparatory solve (arm/prep_market.gms
l. 1211, chk_market_data_greendeal_greendeal_scenarios.gdx; META: 10 November 2026, GAMS 53.3).
- Read by: not yet (technology uptake and market-calibration checks).

**`results/baseline/`**, **`results/arm/`** (CAPRI's 2030 baseline, received 29 November 2026; also kept as delivered
in `received/2026-11-29_2030/`): `baseline/data_uvag1730defaulta.gdx` (p_uvagStore), `baseline/data_market_1730defaulta.gdx`
(Data_CAL, p_tradeFlows, the market's calibration parameters and its pv_/v_ variables, among them pv_feedConv, v_tarSpec,
v_tarAdval), `arm/elas_2_1730defaulta.gdx` (the market's elasticities, p_hessNQSupp, p_hessNQFeed, ...),
`baseline/trends_1730.gdx` (DATA2) and `baseline/p_feedBlkElas_2_1730<CC>defaulta.gdx` of the 35 countries (delivered
in one zip). META: CAPRI's baseline chain of 4-5 November 2025 (the market's baseline calibration 5 November 2025,
06:17; the supply models' 09:41; the trend projection 00:30), the chain the 2050 files of 26-27 November 2026 come from
(capri_sources/received/; docs/dev/INDEPENDENCE_PLAN.md). Checked record by
record on 29 November 2026 against what the model held: the text exports `exports/data_market_1730defaulta.csv`,
`elas_2_1730defaulta.csv` and `trends_1730.csv` hold the same values to 5e-15 relative (the exports leave out the
variables, 470 denormal p_Lus entries below 5e-322, and write the acronym gammaDensity as text); the unit values'
extract `capri_data/sources/raw/capri/capri_baseline/capri_uvag_store_1730.parquet` is p_uvagStore rounded (4.9e-6
relative) without TUR FENI; sim_ini_21730's p_feedBlkElas equals the 35 files' within 1e-13 (sim_ini also holds KO
and MO FENE.FENE, which the files do not).
- Read by: not yet; the builders read the exports and extracts above (the independence plan's 2030 check reads these).
  Published to the raw set on 29 November 2026 (below).

**The published set** (Hugging Face, gated: nuvolaTeam/capri-mod-raw; docs/dev/MODEL_CONTENT_PLAN.md §12b): the
files above under `originals/<path under capri_sources>` byte for byte, and their symbols as Parquet under
`capri/results/<file stem>/` (tools/build/convert_capri_gdx.py). Every file with its SHA-256 and size in
tools/pipeline/capri_raw_manifest.json, which also names the dataset commit the files are at ("revision") and the history
of the uploads; uploads are no longer tagged, each file is pinned by its SHA-256 (the project lead, 12 November 2026; tags
v2026.11.10 to v2026.11.11.2 were used until then, of which v2026.11.11.2 remains). First upload 10 November 2026: the six GDX files received that day
(exports/ and results/ above).
Added on 24 November 2026: `capri/results/capreg/reqrel_17<CC>/` of all 35 countries (CAPREG's 2017 requirement
corrections p_animReqCorrFac1, which capmod/load_feed.gms l. 56-60 loads as p_animReqCorrFac; 27 added to the 8 non-EU
ones already there, the project lead's reqrel_17XX.zip of that day) and `capri/results/baseline/
fedtrm_21730<CC>defaulta/` of 34 countries (AL not among them; the baseline feed calibration's p_animReqCorrFac,
calyeaCal and v_lossQuant, load_feed.gms l. 71-76; the project lead's files delivered 21 November 2026). Read by
tools/check/check_sim_ini_requirements_2030.py (the fedtrm files as CAPRI's results, for the check only).
Added on 25 November 2026: `capri/results/capreg/res_17<CC>/` of the 27 countries not yet there (CAPREG's 2017
results, all symbols: DATA2, META), the project lead's res_17.zip of that day (35 countries; the 8 already there
identical by SHA-256), each checked record by record against the GDX. The GDX files are kept in
`capri_sources/results/capreg/`.
Added on 29 November 2026 (tools/build/publish_raw_batch.py; 178 files): `capri/results/baseline/data_uvag1730defaulta/`,
`trends_1730/`, `data_market_1730defaulta/`, `p_feedBlkElas_2_1730<CC>defaulta/` (35) and `capri/results/arm/
elas_2_1730defaulta/`, the project lead's GDX of that day (results/baseline/ and results/arm/ above). The project lead's
`dat\envind\transition_matrix_EU28.gdx` of the same day has the SHA-256 of the copy on the set since 11 November 2026
(`capri/dat/envind/transition_matrix_EU28/`, p_luc_matrix, the EU default land-use transition probabilities that
supply/prep_sim_luc.gms l. 265 loads); read from the set by tools/build/build_luc_priors_2030.py, with
`capri/results/simini/sim_ini_21730/DATA.parquet`. The GDX is also kept in `capri_sources/dat_local/envind/`.
Added on 29 November 2026, the 2050 set (tools/build/publish_raw_batch.py; 254 GDX, 1,881 files; the project lead's files of 26-27 November in `capri_sources/received/2026-11-26_2050/` and FODDMARKUP_21750AL of 29 November): `capri/results/baseline/` fedtrm_21750<CC>, FODDMARKUP_21750<CC>, p_feedBlkElas_2_1750<CC>, pmppar_21750<CC> (35 each), data_market_1750defaulta, data_uvag1750defaulta, trends_1750; `capri/results/arm/` supply_elas_2_1750<CC> (35), elas_2_1750defaulta; `capri/results/capmod/` res_2_1750cap_after_2014_cal<CC> (35), res_2_1750greendeal_refdefaulta, res_2_1750greendeal_refpol_endotech_all_inidefaulta and _maxdefaulta; `capri/results/fert/` priFertDist_<CC>1750defaulta (35); `capri/results/envind/` costsavings_ini_21750_jul15 and costsavings_max_21750_jul15. For another simulation year (the independence plan); no builder reads them yet.

Added on 29 November 2026, the 2040 set (tools/build/publish_raw_batch.py; 254 GDX, 252 published with 1,876 files: data_market_1740defaulta and res_2_1740greendeal_refpol_endotech_all_maxdefaulta are byte for byte the copies on the raw set since 11 November 2026 and were skipped; the project lead's files of 29 November in `capri_sources/received/2026-11-29_2040/`): `capri/results/baseline/` fedtrm_21740<CC>, FODDMARKUP_21740<CC>, p_feedBlkElas_2_1740<CC>, pmppar_21740<CC> (35 each), data_uvag1740defaulta, trends_1740; `capri/results/arm/` supply_elas_2_1740<CC> (35), elas_2_1740defaulta; `capri/results/capmod/` res_2_1740cap_after_2014_cal<CC> (35), res_2_1740greendeal_refdefaulta, res_2_1740greendeal_refpol_endotech_all_inidefaulta; `capri/results/fert/` priFertDist_<CC>1740defaulta (35); `capri/results/envind/` costsavings_ini_21740_jul15 and costsavings_max_21740_jul15. The same files as the 2050 set's, for 2040 (the independence plan); no builder reads them yet.

**`gdxlib/`**: GAMS's GDX library, `libgdxcclib64.so`. This is software, not data.
- From: built from the open-source GDX library (MIT; README section 3). No GAMS installation or licence is needed.
- Read by: build_greendeal_targets and build_capreg_tseries_reference. Another folder can be given with `--gdxlib` or
  the environment variable `CAPRI_GDXLIB`.

The archives named above are the files the project lead delivered (the "uploads"). Placing an archive's contents in
the folder named, unpacked, is all the set-up needed.

## The exports (`capri_sources/exports/`)

CAPRI's 2030 reference results:
- **`res_2_1730greendeal_refpol_endotech_all_inidefaulta.csv`**: dataOut of the 2030 reference with the endogenous
  technologies, initial run.
  - Read by: build_animal_pmp_capri_2030, build_cap_ceilings_2030, build_labour_setaside, build_land_market,
    build_land_rents, build_manure_trade_base, build_pmp_capri_2030, build_pmp_recipe, build_ration_trajectory_2030,
    build_trajectory_capri_ref and others.
- **`res_2_1730greendeal_refdefaulta.zip`**: dataOut of the 2030 reference.
  - Read by: build_capri_crop_n_coefs, build_capri_gnb_components, build_fert_dist_priors, build_luc_2030,
    build_manure_losses, build_nh3_factors, build_npk_balance_2030, build_p_balance, build_plant_protection_cost.
- **`res_0_1717cap_after_2014_cal_from_data_caldefaulta.csv`**: the 2017 calibration run.
  - Read by: recalibrate_trade_2017, build_tariffs_2017.
- **`res_2_1730greendeal_refpol_endotech_all_maxdefaulta.gdx`** and **`res_2_1740greendeal_refpol_endotech_all_maxdefaulta.gdx`**
  (received 9 November 2026; kept as the project lead asked): CAPRI's result files of the endogenous-technology
  reference's "max" run for 2030 and 2040, as CAPMOD writes them (capmod/set_and_store_dataout.gms l. 477): dataOut
  (5,223,048 and 5,199,448 records), RALL, META (12,264 records each) and p_INFES. Their META: step "Run scenario without
  market model", scenario greendeal\refpol_endotech_all_max, base year 2017, run on 5 November 2025 with GAMS 45.7
  (2030 at 14:13:41, 2040 at 14:13:44), 15 iterations, every GUI setting as run. In the 2030 file every supply solve is
  feasible, two non-optimal in step 1 (NL120000, UKN00000). Not CAPRI's November 2026 runs with IPOPT forced; the
  2030 file is the GDX of the run whose dataOut the zip res_2_1730greendeal_refpol_endotech_all_maxdefaulta.zip
  holds as CSV (not compared value by value). Read by no builder yet.
- **`res_2_1730greendeal_refdefaulta.gdx`** and
  **`res_2_1730greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00defaultA.gdx`** (received 10 November 2026):
  CAPRI's Green Deal 2030 reference and its 2030 Green Deal step (pol_input/greendeal/greendeal_scenarios.gms: landscape
  elements 8%, organic 18%, pesticides -20%, mineral fertiliser 13crp, N surplus -30%). The reference is CAPRI's shipped
  run (META: 5 November 2025, GAMS 45.7), the GDX of the zip above (the two agree in all 891,502 records of the member
  states and EU27yr19 in 2030, to the dump's 15 digits); the step is the project lead's run from it (META: 10 November
  2026, GAMS 53.3). Its META lists "Sensitivity experiments with features in supply model: true [default]", but its
  dataOut holds no experiment's records (set_and_store_dataout.gms l. 258-269 would store them under the experiments'
  names in the second dimension): the experiments did not run or did not write results.
  - Read by: extract_capri_gd_pair (capri_data/validation/greendeal_2030/capri_gd_effect.csv) and
    extract_capri_gd_market (capri_data/validation/greendeal_2030/capri_gd_market_2030.csv).

The zip above, **`gd_full.zip`** (gd_full.txt) and **`markmarket_greendeal_1730et_base_1717.txt`** are one file: the
same dataOut dump of the 2030 reference (387,918,153 bytes, CRC 5c5903b6; checked 10 November 2026), under three names.

CAPRI's market exports:
- **`market_base_1717.txt`**, **`markmarket_greendeal_1730et_base_1717.txt`**: the market model's data for 2017 and 2030.
  - Read by: build_bilateral_market, build_biofuel_market, build_crushing_parameters, build_dairy_processing,
    build_feed_bulks, build_processing_nq, build_sugar_processing and others.
- **`data_market_1730defaulta.csv`**, **`elas_2_1730defaulta.csv`**: market data and elasticities of CAPRI's 2030
  calibration (the terms both the base year and 2030 take, tools/lib/_calibration.py).
  - Read by: build_gl_demand, build_feed_demand_nonEU, build_eu_ms_balance, build_welfare_base and others.
- **`elas_2_1717defaulta.csv`**: the "1717" copy of the installation's last calibration (2050's on the project lead's).
  - Read by: none since 4 December 2026 (the base year's terms from the 2030 calibration, the project lead's choice
    (b); KNOWN_ISSUES K253, K255); kept as the record of the former base-year inputs.
- **`fao_agg_17_datamarket.txt`**: CAPRI's FAO aggregation.
  - Read by: build_world_prices, build_world_market_baseline, build_dairy_world_markets, build_eu_cake_feed.
- **`_symbols_base1717.txt`**: symbol listing of the 2017 market run.
  - Read by: ingest_capmod_market.

Supply elasticities:
- **`p_elasSupp.txt`**: the gdxdump of the "1717" copy's p_elasSupp (the installation's last calibration, 2050's).
  - Read by: none since 4 December 2026 (build_capri_supply_elas_market reads the raw set's elas_2_1730defaulta for
    both years, tools/lib/_calibration.py; KNOWN_ISSUES K255); kept as the record of the former 2017 table.
- **`supply_elas_2_1720{DE,ES,FR,IT,PL}defaulta.txt`** and **`supply_elas_2_1720REMAINI_NGdefaulta.zip`**.
  - Read by: build_capri_own_price_elasticities, build_young_animal_elasticities.

Mitigation and ammonia inputs:
- **`LitRevAmmoTech.csv`**, **`LitRev_input_manStor.csv`**, **`LitRev_inputs.csv`**,
  **`LitRev_non_changeable_parameters.csv`**, **`holdingsLSU.csv`**, **`nvzShare_LU.csv`**.
  - Read by: build_ammonia_tech_inputs.
- **`scen.zip`**, **`gd_full.zip`**.
  - Read by: build_ammonia_herd_inputs.
- **`animReq_SK.zip`** (CAPREG's 2017 requirement correction factors).
  - Read by: none since 21 November 2026 (build_lownfeed_effects takes the 2030 requirements from sim_ini_21730, K194).
- **`priFertDist_1730defaulta.zip`**.
  - Read by: build_fert_dist_priors.
- **`trends_1730.csv`**, **`fedcof.gms`** (with tillageCover.csv, ccEfa.csv, wintercovershare.gms).
  - Read by: build_mitigation_inputs.
- **`yield_effects_ppp.xlsx`**.
  - Read by: build_organic_yield_gap.
- **`nuts2_center_distance.csv`**.
  - Read by: build_manure_pool_costs.

The complete and exact list, per builder invocation, is the `external` field of `tools/pipeline/builders.json`.

## The reference folder (`capri_sources/reference/`)

These are CAPRI files from the project lead's installation, converted to CSV. They are read-only and are read only by
the tests and the parity runs, never by the model (docs/dev/CAPTRD_MOD.md section 6). Two folders are sources of
the data pipeline: `sets/simini_21730`, read by `tools/build/build_code_lists.py` (the code lists of
`capri_data/codes` and, since 3 November 2026, CAPRI's RMS and RMS_TO_RM in `capri_data/shared`), and
`captrd_results/1770`, read by `tools/build/build_captrd_trajectory.py` (the CAPTRD 2030 scenario) until 8 December
2026 (since, the builder reads p_result from the raw set, capri/results/baseline/results_1770/p_result.parquet, and
keeps its series of LEVL and YILD in capri_data/sources/raw/capri/results/baseline/results_1770/
captrd_series_levl_yild.parquet; KNOWN_ISSUES K270). They are large, so they are left out of the zip packages. Each folder is rebuilt from the uploaded originals by the tool
named below.

| Folder | Original | Content | Tool |
|---|---|---|---|
| `capreg_tseries/17/<CC>.csv.gz` | `Capreg_tseries/<CC>_17.gdx` (35 files) | CAPREG's time series `DATA(region, col, row, t)`, 1984–2018 plus BAS, BASM, CUR, MEAN, TRD, Y: the input CAPTRD reads as DATA1 (captrd.gms l. 486-505) | `tools/build_capreg_tseries_reference.py --src Capreg_tseries.zip` |
| `capreg_base/17/<CC>.csv.gz` | CAPREG's base-year results `res_17<CC>.gdx`: as text dumps `res_17<CC>.txt` (upload res_17zip.zip and single files), 8 as GDX files (UK, TU, AL, MK, CS, MO, BA, KO; uploaded 29 October 2026), Spain from the CAPRI GUI's CSV export `DATA2_res_17ES.csv` (upload capri_export_zip.zip; the export equals the dump in all 10,991 records of Denmark, 10 November 2026). <CC> is CAPTRD's file code, the first two characters of the country (TU for TUR) | CAPREG's base-year data `DATA2(region, col, row, "Y")`, the input CAPTRD reads as BASM (captrd.gms l. 528-580); 15 significant digits from the dumps, 17 from the GDX files | `tools/build/build_capreg_base_reference.py --src DIR_OR_ZIP [--src DIR]` |
| `coco2/17/coco2_output.csv.gz` | text listing `coco2.csv` of COCO's `coco2_output.gdx` (upload coco2.zip) | COCO's `DATA2(region, item, col, row, t)`, items INI, COCO1, COCO2, 1984–2019: what CAPTRD loads as dataMS (load_coco1_data.gms l. 24); 15 significant digits | `tools/build/build_coco2_reference.py --src coco2.zip` |
| `fao_agg/17/<symbol>.csv.gz` | text listing `FAO_agg_17_defaulta.csv` of the global database `fao_agg_17_defaulta.gdx` (upload FAO_agg_17_defaulta.zip) | `p_biofuelData`, `p_aglinkGrowthFactor` (load_coco1_data.gms l. 360); columns d0…dn, value, eps | `tools/build/build_fao_agg_reference.py --src FAO_agg_17_defaulta.zip` |
| `captrd_results/1770/<respos>.csv.gz` | `results_1770.gdx` (base 2017, simulation years 2018–2070) | CAPTRD's `p_result(region, col, row, t, respos)`, one file per result position (Step1, support, support1, wVarErr, step2, step3, series, P_Data, data statistics, …); `respos_counts.csv` lists all positions and `settings.csv` the run settings | `tools/build_captrd_results_reference.py --src results_1770.gdx --tag 1770` |
| `sets/simini_21730/<SET>.csv` | `sim_ini_21730.gdx` (CAPMOD restart file of the endotech Green Deal 2030 run) | the 1,972 CAPRI sets of that run (global sets.gms and loaded modules, with the run's switches applied), one file per set with `_index.csv`; sets defined only in CAPTRD (sets_captrd.gms) are not among them | `tools/build_capri_sets_reference.py --src sim_ini_21730.gdx --tag simini_21730` |
| `simini/simini_21730/<symbol>.csv.gz` | `sim_ini_21730.gdx` (the same restart file as `sets/simini_21730`) | CAPRI's calibrated 2030 market state for the move onto CAPRI's market regions and the ports' checks, and the per-technology terms of CAPRI's crop technologies (p_pmpCnst, p_technFact, since 7 November 2026), and the inputs of the crops' nutrient data that fert/fertned.gms rebuilds in the simulation year (DATA at "Y": yields, straw, the outputs' nutrient contents, the fodder losses, the fodder legume share; build_capri_crop_n_coefs, 20 November 2026, K191), the animals' 2030 requirements and places (p_animReq, DATA LEVL and DAYS at Y: build_lownfeed_effects, K194; build_supplement_effects, DEP-53) and the feed bulks' GROF at TRD (build_feed_bulk_grof, K197; 23 November 2026): the symbols listed with their use in `tools/build/simini_reference_symbols.csv` (DATA, the trade flows and prices, TRQs, levies, entry prices, Armington and CES parameters, the GL demand and NQ Hessians, the market variables' levels and bounds), with `_index.csv`; parameters `d0…dn, value, eps`, variables `d0…dn, level, eps, lower, upper, marginal`; +INF/-INF as inf/-inf, NA as nan. `--check sim_ini_21730_1.gdx` found the 37 symbols identical in the second upload (2 November 2026), and all 51 on 7 November 2026 | `tools/build/build_simini_reference.py --src sim_ini_21730.gdx --tag simini_21730` |
| `datam_mirror_2040/<table>.csv` | the project lead's extracts of the JRC DataM dashboard MRL_TO_LOQ_2 (`capri_sources/datam_mirror_2040/*.xlsx`, uploaded 5 November 2026; data valid as of February 2026 per the dashboard) | CAPRI's 2040 results of the JRC study on aligning import production standards (pesticide active substances not approved in the EU), four scenarios (Baseline, switchX-scaleEFSA_5, switchX-scaleEFSA+min20, noadapt-noscale): utilised area per member state, EU production change per product (scenario not stated in the extract), producer prices per trade region and product, bilateral trade per reporter, product and partner (variable and unit not stated). Not read by the model or the pipeline: a future 2040 check for CAPTRD-MOD (MODEL_CONTENT_PLAN §14 item 19); the shock inputs and CAPRI's scenario code are not in the extracts | `tools/build/build_datam_mirror_2040_reference.py` |

Columns of the data files: `region, col, row, t, value, eps`.
- A record CAPRI stored as Eps (an explicit zero) has value 0 and eps = 1.
- A record CAPRI did not store is absent.

## Software outside Python

**GAMS** is needed only for the export scripts in `tools/gams/`, run in a CAPRI installation to produce the exports
above. The `dump_*.gms` scripts take CAPRI's folder on the command line, as in
`gams dump_capreg_explicit.gms --CAPRI=C:\path\to\capri-star3.0`, and stop with a message when it is not given.
`export_pmp_2030.gms` sets it in its first lines. These scripts have not been rerun since the change of 31 October
2026, because there is no CAPRI installation here.

**The GDX library** (`gdxlib/` above) is needed by the two builders that read .gdx files. It is open source and needs
no GAMS.

**pdftotext** (poppler-utils, available for Linux, macOS and Windows) is needed only by
`tools/build/build_eu_outlook_2030.py`, which parses the layout text of DG AGRI's outlook PDF into a validation file
(not part of the pipeline). It stops with a message when pdftotext is missing. A Python PDF library lays the text out
differently, and the PDF is not at hand to check a replacement against it, so the program stays.

**grep and unzip are no longer used.** The builders read CAPRI's listings and zip archives with Python's standard
library (`tools/lib/_grep.py`, since 31 October 2026); the text is the same as the tools gave.

**strace** (Linux) is needed only by `tools/check/reproduce_builders.py --trace`, which records the files each builder
opens to regenerate the pipeline's declaration (`tools/check/make_pipeline.py`). Without `--trace` the comparison runs
anywhere, and the tool stops with a message when strace is missing.

**The model's parallel regional solves** use `fork`. Where it does not exist (Windows), the model solves the regions in
one process, which is slower but gives the same results. The runs and tests are made on Linux; Windows and macOS have
not been tested.

## CAPRI's online documentation (read, not part of the inputs)

These pages explain CAPRI; no model input is built from them.
- CAPRI's documentation: https://bw-pages.thuenen.de/capri/capri/ (pointed to by the project lead, 1 November 2026).
- The CAPRI course of 2026 (Thünen Institute): https://bw-pages.thuenen.de/capri/course/ (pointed to by the project
  lead, 1 November 2026). Slides, exercises and GAMS files per session, under `course/pdf/DayN/`. For capri-mod:
  - the supply module and its calibration (days 5 and 6; `Day6/6_1_PMP_t.pdf`, `Day6/Ex. 1/PMP_test.gms`);
  - the market module (days 8 to 10). `Day8/intro to market session/8_2_Market_Model_Intro_2026.pdf` sets out the
    four regional levels RMSSUP, RMS, RM and RMTP (e.g. IR000000 in A_EU_WEST, policy block EU), the two Armington
    stages, the behavioural blocks (ProdNQ_, ProcO_, DairyNQ_, the GL demand, FeedNQ_, ProcNQ_) and the link to the
    supply models (price expectations, market supply functions calibrated each step). It does not cover TRQ
    functions, levies, entry prices, biofuels or the solver;
  - `Day8/intro to market session/results files/DatabaseofCAPRI.gdx`, a GDX of CAPRI's database for the exercises
    (not downloaded, not checked).
- CAPRI's wiki: https://www.capri-model.org/dokuwiki_help/doku.php

## Until 31 October 2026

Until 31 October 2026 the builders' defaults named two folders of the machine they were developed on (its uploads
folder and its work folder), and `dodo.py` read them from `CAPRI_UPLOADS` and `CAPRI_WORK`. The
GAMS scripts named the project lead's CAPRI folder. Two other things changed at the same time:
- The folders were renamed, e.g. `allgms/gams` became `gams` and `feedexp/feed_export` became `feed_export`.
- `build_nh3_factors` reads the 2030 reference zip itself. Before, it read `nh3_rows.txt`, rows grepped from it
  beforehand; reading the zip gives the same 80,303 rows, byte for byte, and the same output.
