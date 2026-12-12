"""Each data file's provenance as SQL, from the pipeline's trace: capri_data/schema/01_provenance.sql.

For every CSV under capri_data (archive/ left out) one row of the table provenance:
  file      the file
  nature    capri: built from CAPRI's own code, data or results only
            capri-publication: from CAPRI's published results (JRC121368) only
            external: from sources other than CAPRI only (Eurostat, FAO)
            mixed: from CAPRI and other sources (origins lists them)
            source-extract: a source file kept in capri_data/sources (its origin in origins; its builder when one
            writes it: the conversion of a non-table original, tools/build/convert_sources.py)
            declared: a table kept by hand with a source per row, read as declared (no builder)
            no-builder: none of the above (to resolve)
  origins   the origins of the leaves its builders read, through every builder in between (CAPRI, JRC121368,
            Eurostat, FAO, EC, unsourced; a source file's own row may name where CAPRI took it from, as "USDA via
            CAPRI")
  builder   the builder that writes it (tools/build/<builder>.py; several invocations: the task names)
  sources   the files of CAPRI's material its builder chain reads, outside git ($EXPORTS: CAPRI's exports as delivered,
            $SOURCES: CAPRI's unpacked dumps and source tree, $REFERENCE: capri_sources/reference; tools/lib/paths.py,
            docs/EXTERNAL_SOURCES.md), runs of numbered files collapsed (res_17<CC>.txt)

The trace is tools/pipeline/builders.json (tools/check/make_pipeline.py). Files written by no traced builder are
looked up in DECLARED, SOURCE_ORIGIN, UNTRACED and NO_BUILDER_ORIGIN below; the rest are "no-builder".
The notes that need a person (checked statements on a file's content or quality) are kept apart, in
capri_data/schema/02_provenance_notes.sql, which this script does not touch.

    python tools/check/make_provenance.py           # writes capri_data/schema/01_provenance.sql
    python tools/check/make_provenance.py --check   # exit 1 if the file is not up to date (the test); writes nothing
"""
from __future__ import annotations

import sys
import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
PIPELINE = ROOT / "tools" / "pipeline" / "builders.json"
OUT = DATA_DIR / "schema" / "01_provenance.sql"

#: the origin of the files kept under capri_data/sources, by folder (each folder's README or builder states it)
SOURCE_ORIGIN = {
    "jrc121368": "JRC121368", "eurostat": "Eurostat", "nuts": "Eurostat", "fao_2021": "FAO", "unsourced": "unsourced",
}


def _source_folder(rel):
    """The publisher folder of a file under capri_data/sources: raw/<publisher>/... (since 6 November 2026,
    docs/dev/DATA_LAYOUT.md), else the folder under sources (intermediate/, fao_2021/)."""
    parts = rel.split("/")
    return parts[3] if parts[2] == "raw" and len(parts) > 4 else parts[2]
#: CAPRI's folders under sources (every other folder): CAPRI's code, data (dat), CAPREG, COCO, CAPMOD results
SOURCE_DEFAULT = "CAPRI"
#: tables kept by hand, with a source per row, read as declared (KNOWN_ISSUES K101)
DECLARED = {"capri_data/codes/capri_member_state_codes.csv", "capri_data/codes/model_parameters.csv",
            "capri_data/codes/model_units.csv", "capri_data/codes/model_trade_regions.csv",
            "capri_data/codes/model_market_regions.csv",
            "capri_data/codes/model_activity_classes.csv", "capri_data/codes/model_land_types.csv",
            "capri_data/codes/model_cattle_splits.csv", "capri_data/codes/model_price_follows.csv",
            "capri_data/codes/model_default_products.csv",
            "capri_data/codes/model_codes_renamed.csv",
            "capri_data/codes/model_activities.csv", "capri_data/codes/results_items.csv",
            "capri_data/validation/farm_to_fork_2030/jrc121368_eu27.csv",
            "capri_data/2017/policy/bps_convergence_regions.csv", "capri_data/2017/policy/bps_convergence_options.csv"}
#: the origin of the external files the builders read: every one is CAPRI's (its exports, dumps, dat files and
#: code), checked 29 October 2026 against the builders' docstrings
EXTERNAL_ORIGIN = "CAPRI"
#: files written by builders that the trace has not run yet (added after the last retrace), by file or folder prefix:
#: builder, origins (from the builder's docstring); a retrace moves them into builders.json
UNTRACED = {
    # CAPRI's literal tables of its manure output functions (feed/feed_decl.gms; CAPRI's p_LUUnits; KNOWN_ISSUES K179)
    "capri_data/2017/feed/req_or_man_params.csv": ("build_req_or_man_params", "CAPRI"),
    # CAPRI's 2030 N in products per model head (calc_nexport.gms at 2030, KNOWN_ISSUES K202)
    "capri_data/baselines/capri_greendeal_ref/1730/environment/livestock_n_export_coef_2030.csv": ("build_livestock_n_export_2030", "CAPRI"),
    # CAPRI's 2030 outputs per model head (register DEP-13 step 2)
    "capri_data/baselines/capri_greendeal_ref/1730/supply/livestock_output_by_product_coef_2030.csv": ("build_livestock_output_2030", "CAPRI"),
    # CAPRI's 2030 premiums per model activity by its members' main outputs and scheme (income I4)
    "capri_data/baselines/capri_greendeal_ref/1730/policy/premium_output_shares_2030.csv": ("build_cap_ceilings_2030", "CAPRI"),
    # CAPRI's directly yield-dependent crop inputs at 2030 item by item, the items of input_coefs_2030.csv's
    # iy_uvag_eur_ha (income I2)
    "capri_data/baselines/capri_greendeal_ref/1730/supply/crop_inputs_2030.csv": ("build_input_coefs_2030", "CAPRI"),
    # CAPRI's 2030 premium per model head, for the animals CAPRI's 2017 data pay none (KNOWN_ISSUES K210)
    "capri_data/baselines/capri_greendeal_ref/1730/trajectories/capri_livestock_premium_2030.csv":
        ("build_price_trajectory_2030", "CAPRI"),
    # sim_ini_21730's NUTNED_ need factors, kept by the nutrient balance builder (register DEP-10 item 1b)
    "capri_data/sources/raw/capri/results/sim_ini_21730/crop_nut_need_factors_2030.parquet": ("build_npk_balance_2030", "CAPRI"),
    # sim_ini_21730's unit values of the nutrients' outputs at the base year (KNOWN_ISSUES K212)
    "capri_data/sources/raw/capri/results/sim_ini_21730/fout_uvag_bas.parquet": ("build_npk_balance_2030", "CAPRI"),
    # CAPRI's on-farm share of the fodder crops' outputs, p_onFarmShare, and its kept extract (KNOWN_ISSUES K213)
    "capri_data/2017/supply/onfarm_share_2017.csv": ("build_onfarm_share", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/supply/onfarm_share_2030.csv": ("build_onfarm_share", "CAPRI"),
    "capri_data/sources/raw/capri/results/sim_ini_21730/onfarm_items.parquet": ("build_onfarm_share", "CAPRI"),
    # CAPRI's 2030 feed bulk prices as its supply models hold them (UvagE), its kept extract (K268)
    "capri_data/baselines/capri_greendeal_ref/1730/trajectories/capri_feed_bulk_prices_2030.csv": ("build_feed_bulk_prices_2030", "CAPRI"),
    "capri_data/sources/raw/capri/results/res_2_1730greendeal_refdefaulta/feed_bulk_prices.parquet": ("build_feed_bulk_prices_2030", "CAPRI"),
    # CAPRI's animal days at the base and the 2030 simulation start, the trajectories' herd factors (K271)
    "capri_data/sources/raw/capri/results/simini/sim_ini_21730/animal_days.parquet": ("build_animal_days", "CAPRI"),
    # CAPRI's CAPTRD series (results_1770 p_result, LEVL and YILD), the trend trajectory's kept extract (K270)
    "capri_data/sources/raw/capri/results/baseline/results_1770/captrd_series_levl_yild.parquet": ("build_captrd_trajectory", "CAPRI"),
    # CAPRI's 2030 young-animal prices for the supply models (PPRI) and the accounts (UVAG), its kept extract (K267)
    "capri_data/baselines/capri_greendeal_ref/1730/trajectories/capri_young_animal_prices_2030.csv": ("build_young_animal_prices_2030", "CAPRI"),
    "capri_data/sources/raw/capri/results/res_2_1730greendeal_refdefaulta/young_animal_prices.parquet": ("build_young_animal_prices_2030", "CAPRI"),
    "capri_data/2017/supply/ms_farm_balance_2017.csv": ("build_ms_farm_balance", "CAPRI"),
    "capri_data/2017/supply/ms_unit_values_2017.csv": ("build_ms_farm_balance", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/supply/ms_farm_balance_2030.csv": ("build_ms_farm_balance", "CAPRI"),
    "capri_data/sources/raw/capri/results/sim_ini_21730/ms_farm_balance_items.parquet": ("build_ms_farm_balance", "CAPRI"),
    # CAPRI's base year UVAP and UVAB of the mineral fertilisers and their kept extract (income I2b)
    "capri_data/2017/environment/fnut_unit_values_2017.csv": ("build_fnut_unit_values", "CAPRI"),
    "capri_data/sources/raw/capri/results/sim_ini_21730/fnut_uvap_uvab_bas.parquet": ("build_fnut_unit_values", "CAPRI"),
    # the pesticide module (register DEP-51): CAPREG's base year data and its kept extracts, and the 2030 calibration
    # with the sim_ini_21730 extracts it keeps
    "capri_data/codes/capri/pesTSAgg.csv": ("build_code_lists", "CAPRI"),
    # CAPRI's new energy crops at the simulation year and their kept extract (register DEP-9, KNOWN_ISSUES K138)
    "capri_data/baselines/capri_greendeal_ref/1730/supply/necr_2030.csv": ("build_necr_2030", "CAPRI"),
    "capri_data/sources/raw/capri/results/sim_ini_21730/necr_items.parquet": ("build_necr_2030", "CAPRI"),
    # CAPRI's simulation priors of the EU units' land-use change (supply/prep_sim_luc.gms; KNOWN_ISSUES K223), from the
    # raw set (sim_ini_21730's DATA, the EU default matrix dat/envind/transition_matrix_EU28)
    "capri_data/baselines/capri_greendeal_ref/1730/environment/luc_priors_2030.csv": ("build_luc_priors_2030", "CAPRI"),
    # CAPRI's 2030 PMP terms and levels of its cattle activities, from the raw set (DEP-9's G1, 1 December 2026)
    "capri_data/baselines/capri_greendeal_ref/1730/supply/pmp_capri_2030_cattle_members.csv": ("build_cattle_member_pmp_2030", "CAPRI"),
    # CAPREG's 2017 results for the base year's NH3 factors (KNOWN_ISSUES K253), from the raw set
    "capri_data/sources/raw/capri/results/capreg/nh3_rows_2017.parquet": ("build_nh3_factors", "CAPRI"),
    # CAPRI's land-use elasticities and its Green Deal step's land owners' surplus, from the raw set (register DEP-43)
    "capri_data/baselines/capri_greendeal_ref/1730/market/noneu_land_elas_2030.csv": ("build_noneu_land_welfare", "CAPRI"),
    "capri_data/2017/market/noneu_land_elas_2017.csv": ("build_noneu_land_welfare", "CAPRI"),
    "capri_data/2017/market/noneu_supply_order.csv": ("build_noneu_land_welfare", "CAPRI"),
    "capri_data/validation/greendeal_2030/noneu_landuse_welfare.csv": ("build_noneu_land_welfare", "CAPRI"),
    "capri_data/validation/greendeal_2030/noneu_profitagr.csv": ("build_noneu_land_welfare", "CAPRI"),
    "capri_data/validation/greendeal_2030/capri_ref_req_duals_2030.csv": ("build_feed_req_duals_2030", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/environment/leaching_row_share_nman_2030.csv": ("build_leaching_row_2030", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/environment/enteric_feed_factors_2030.csv": ("build_enteric_feed_factors_2030", "CAPRI"),
    # CAPRI's 2030 market supply elasticities (elas_2_1730defaulta's p_elasSupp on the raw set) and their kept extract
    # (KNOWN_ISSUES K255)
    "capri_data/baselines/capri_greendeal_ref/1730/market/supply_elas_eu_2030.csv": ("build_capri_supply_elas_market", "CAPRI"),
    "capri_data/sources/raw/capri/results/elas_2_1730defaulta/supply_elas_2030.parquet": ("build_capri_supply_elas_market", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/supply/capri_supply_elas_market_2030.csv": ("build_capri_supply_elas_market", "CAPRI"),
    # CAPRI's base-period land of the market regions, for the market's LULUCF coefficients (register DEP-44), and
    # CAPRI's 2030 reference of their LULUCF items (the check of the market's LULUCF block)
    "capri_data/2017/market/luc_market_land_bas.csv": ("build_luc_market", "CAPRI"),
    "capri_data/validation/lulucf_market_2030/capri_ref_lulucf_market.csv": ("build_lulucf_market_validation", "CAPRI"),
    # CAPMOD's LULUCF inputs from its scratch files (the LULUCF plan's L1; KNOWN_ISSUES K189)
    "capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_crf_data_2030.csv": ("build_lulucf_parameters", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_biomass_jrc_2030.csv": ("build_lulucf_parameters", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_soc_factor_jrc_2030.csv": ("build_lulucf_parameters", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_soil_carbon_orig_2030.csv": ("build_lulucf_parameters", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_cn_ratio_2030.csv": ("build_lulucf_parameters", "CAPRI"),
    "capri_data/2017/environment/lulucf_corf_coco2.csv": ("build_lulucf_corf", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_organic_soil_share_2030.csv": ("build_lulucf_parameters", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_organic_soil_ef_2030.csv": ("build_lulucf_parameters", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/environment/lulucf_land_climzone_jrc_2030.csv": ("build_lulucf_parameters", "CAPRI"),
    # the same records for a base-year run (build_lulucf_parameters.py --year 2017; KNOWN_ISSUES K252)
    "capri_data/2017/environment/lulucf_crf_data_2017.csv": ("build_lulucf_parameters", "CAPRI"),
    "capri_data/2017/environment/lulucf_biomass_jrc_2017.csv": ("build_lulucf_parameters", "CAPRI"),
    "capri_data/2017/environment/lulucf_soc_factor_jrc_2017.csv": ("build_lulucf_parameters", "CAPRI"),
    "capri_data/2017/environment/lulucf_soil_carbon_orig_2017.csv": ("build_lulucf_parameters", "CAPRI"),
    "capri_data/2017/environment/lulucf_cn_ratio_2017.csv": ("build_lulucf_parameters", "CAPRI"),
    "capri_data/2017/environment/lulucf_organic_soil_share_2017.csv": ("build_lulucf_parameters", "CAPRI"),
    "capri_data/2017/environment/lulucf_organic_soil_ef_2017.csv": ("build_lulucf_parameters", "CAPRI"),
    "capri_data/2017/environment/lulucf_land_climzone_jrc_2017.csv": ("build_lulucf_parameters", "CAPRI"),
    # CAPRI's carbon balance inputs (reports/calc_cbalance.gms; tools/build/build_carbon_balance.py) and their sets
    "capri_data/2017/environment/carbon_product_shares.csv": ("build_carbon_balance", "CAPRI"),
    "capri_data/2017/environment/carbon_product_contents.csv": ("build_carbon_balance", "CAPRI"),
    "capri_data/2017/environment/carbon_young_animals.csv": ("build_carbon_balance", "CAPRI"),
    "capri_data/2017/environment/carbon_century_slopes.csv": ("build_carbon_balance", "CAPRI"),
    "capri_data/2017/environment/carbon_century_options.csv": ("build_carbon_balance", "CAPRI"),
    "capri_data/2017/environment/carbon_balance_capreg_2017.csv": ("build_carbon_balance", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/environment/crop_residues_2030.csv": ("build_carbon_balance", "CAPRI"),
    # a base-year run's (--year 2017; KNOWN_ISSUES K252)
    "capri_data/2017/environment/crop_residues_2017.csv": ("build_carbon_balance", "CAPRI"),
    "capri_data/2017/environment/carbon_dm_energy_2017.csv": ("build_carbon_balance", "CAPRI"),
    "capri_data/2017/environment/manure_n_shares_2017.csv": ("build_carbon_balance", "CAPRI"),
    "capri_data/2017/environment/carbon_animals_2017.csv": ("build_carbon_balance", "CAPRI"),
    "capri_data/2017/environment/wintercov_inishare_2017.csv": ("build_carbon_balance", "CAPRI"),
    "capri_data/2017/environment/luc_priors_2017.csv": ("build_luc_priors_2030", "CAPRI"),
    "capri_data/sources/raw/capri/results/capreg/carbon_data_2017.parquet": ("build_carbon_balance", "CAPRI"),
    "capri_data/sources/intermediate/capri_res/capreg2017_pbalance.parquet": ("build_p_balance", "CAPRI"),
    "capri_data/sources/raw/capri/results/fert/npk_bas.parquet": ("build_npk_balance_2030", "CAPRI"),
    "capri_data/sources/raw/capri/results/capreg/prme_noneu_2017.parquet": ("build_cap_ceilings_2030", "CAPRI"),
    "capri_data/sources/raw/capri/results/fert/manure_pool_inputs_bas.parquet": ("build_manure_pool_market", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/environment/carbon_dm_energy_2030.csv": ("build_carbon_balance", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/environment/manure_n_shares_2030.csv": ("build_carbon_balance", "CAPRI"),
    "capri_data/sources/raw/capri/results/sim_ini_21730/carbon_balance_simini.parquet": ("build_carbon_balance", "CAPRI"),
    "capri_data/sources/raw/capri/results/capreg/carbon_balance_2017.parquet": ("build_carbon_balance", "CAPRI"),
    "capri_data/sources/raw/capri/dat/envind/ccEfa.parquet": ("build_carbon_balance", "CAPRI"),
    "capri_data/sources/raw/capri/dat/envind/klsrp_factors_nuts2_crop.parquet": ("build_soil_erosion_factors", "CAPRI"),
    "capri_data/2017/environment/soil_erosion_klsrp.csv": ("build_soil_erosion_factors", "CAPRI"),
    "capri_data/2017/environment/soil_erosion_cc_factors.csv": ("build_soil_erosion_factors", "CAPRI"),
    "capri_data/2017/environment/soil_erosion_cm_factors.csv": ("build_soil_erosion_factors", "CAPRI"),
    "capri_data/codes/capri/CPFA1.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/CPFA2.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/CPFAdigset.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/AmmAcids.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/FatAcids.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/MEATPR.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/OANIPR.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/IOYANI.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/cbil.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/MitiTechTill.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/OILS.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/permanentCrops.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/Map_prd.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/IYAniToProd.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/XXGRP.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/XXGRP_XX.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/OIL.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/xxOmYani.csv": ("build_code_lists", "CAPRI"),
    "capri_data/2017/environment/crop_residue_ipcc.csv": ("build_carbon_balance", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/environment/carbon_animals_2030.csv": ("build_carbon_balance", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/environment/wintercov_inishare_2030.csv": ("build_carbon_balance", "CAPRI"),
    "capri_data/2017/supply/pesticides_2017.csv": ("build_pesticides_2017", "CAPRI"),
    "capri_data/2017/supply/pesticide_prices_2017.csv": ("build_pesticides_2017", "CAPRI"),
    "capri_data/2017/supply/pesticide_max_damage_2017.csv": ("build_pesticides_2017", "CAPRI"),
    "capri_data/sources/raw/capri/results/capreg/pesticide_data.parquet": ("build_pesticides_2017", "CAPRI"),
    "capri_data/sources/raw/capri/results/capreg/pesticide_max_damage.parquet": ("build_pesticides_2017", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/supply/pesticide_margins_2030.csv":
        ("build_pesticide_calibration_2030", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/supply/pesticide_par_2030.csv":
        ("build_pesticide_calibration_2030", "CAPRI"),
    "capri_data/sources/raw/capri/results/sim_ini_21730/pesticide_cal_items.parquet":
        ("build_pesticide_calibration_2030", "CAPRI"),
    "capri_data/sources/raw/capri/results/sim_ini_21730/crop_nut_need_mult_fact_techn.parquet":
        ("build_pesticide_calibration_2030", "CAPRI"),
    "capri_data/sources/raw/capri/results/sim_ini_21730/oms.parquet": ("build_pesticide_calibration_2030", "CAPRI"),
    "capri_data/pipeline/captrd/sets/biofuel/": ("build_captrd_biofuel", "CAPRI"),     # before sets/ (first match)
    "capri_data/pipeline/captrd/sets/agriprod/": ("build_captrd_agriprod", "CAPRI"),   # before sets/ (first match)
    "capri_data/pipeline/captrd/sets/national/": ("build_captrd_national", "CAPRI"),   # before sets/ (first match)
    "capri_data/pipeline/captrd/sets/macro/": ("build_captrd_macro", "CAPRI"),   # before sets/ (first match)
    "capri_data/pipeline/captrd/sets/globiom/": ("build_captrd_globiom_sets", "CAPRI"),   # before sets/ (first match)
    "capri_data/pipeline/captrd/dat/globiom_scenarios.csv": ("build_captrd_globiom_sets", "CAPRI"),
    "capri_data/pipeline/captrd/dat/macro_p_aglinkmacroeu.csv": ("build_captrd_macro", "CAPRI"),
    "capri_data/pipeline/captrd/dat/macro_ssp_data.csv": ("build_captrd_macro", "CAPRI"),
    "capri_data/pipeline/captrd/dat/macro_worldpop.csv": ("build_captrd_macro", "CAPRI"),
    "capri_data/pipeline/captrd/dat/longrun_p_longruninfoall.csv": ("build_captrd_longrun", "CAPRI"),
    "capri_data/pipeline/captrd/dat/national_p_fromnecp.csv": ("build_captrd_national", "CAPRI"),
    "capri_data/pipeline/captrd/dat/agriprod_p_agriprod.csv": ("build_captrd_agriprod", "CAPRI"),
    "capri_data/pipeline/captrd/dat/agriprod_p_reqfcnlim.csv": ("build_captrd_agriprod", "CAPRI"),
    "capri_data/pipeline/captrd/dat/biofuel_p_potentialstocks.csv": ("build_captrd_biofuel", "CAPRI"),
    "capri_data/pipeline/captrd/dat/biofuel_proc_yields.csv": ("build_captrd_biofuel", "CAPRI"),
    "capri_data/pipeline/captrd/dat/biofuel_p_primeswithunits.csv": ("build_captrd_biofuel", "CAPRI"),
    "capri_data/pipeline/captrd/dat/biofuel_p_fossilfuel.csv": ("build_captrd_biofuel", "CAPRI"),
    "capri_data/pipeline/captrd/dat/biofuel_p_taxdata.csv": ("build_captrd_biofuel", "CAPRI"),
    # CAPRI's 2030 reference against its run without voluntary coupled support: extract_capri_vcs_pair.py reads the
    # reference GDX and the project lead's CSV export of the other run (not in the trace); a .csv.xz until 14 November
    # 2026, outside the provenance scan then
    "capri_data/validation/coupled_support_2030/capri_vcs_effect.csv": ("extract_capri_vcs_pair", "CAPRI"),
    "capri_data/pipeline/captrd/sets/": ("build_captrd_sets", "CAPRI"),
    "capri_data/pipeline/captrd/params/": ("build_captrd_estimation_params", "CAPRI"),
    "capri_data/pipeline/captrd/dat/dairy_ms_agri_to_ms.csv": ("build_captrd_dairy", "CAPRI"),
    "capri_data/pipeline/captrd/dat/dairy_p_cowmilkprod.csv": ("build_captrd_dairy", "CAPRI"),
    "capri_data/pipeline/captrd/dat/dairy_p_dairycowyield.csv": ("build_captrd_dairy", "CAPRI"),
    "capri_data/pipeline/captrd/dat/dairy_p_dcowmilkprod.csv": ("build_captrd_dairy", "CAPRI"),
    "capri_data/pipeline/captrd/dat/dairy_p_milkdeliveries.csv": ("build_captrd_dairy", "CAPRI"),
    "capri_data/pipeline/captrd/dat/dairy_p_nrcows.csv": ("build_captrd_dairy", "CAPRI"),
    "capri_data/pipeline/captrd/dat/p_recentmlkyld.csv": ("build_captrd_dairy", "CAPRI"),
    "capri_data/validation/eu_outlook_2020_2030.csv": ("build_eu_outlook_2030", "EC"),
    "capri_data/validation/n_cascade_capri_gd2030.csv": ("build_n_cascade_validation", "CAPRI"),
    # CAPRI's supply calibration's p_elasSupp and p_hessNqSupp, kept to check (the project lead, 8 December 2026)
    "capri_data/validation/supply_calibration/capri_p_elasSupp_2030.csv": ("extract_capri_supply_calibration", "CAPRI"),
    "capri_data/validation/supply_calibration/capri_p_hessNQSupp_2030.csv": ("extract_capri_supply_calibration", "CAPRI"),
    "capri_data/validation/supply_calibration/capri_p_elasSupp_2040.csv": ("extract_capri_supply_calibration", "CAPRI"),
    "capri_data/validation/supply_calibration/capri_p_hessNQSupp_2040.csv": ("extract_capri_supply_calibration", "CAPRI"),
    "capri_data/validation/supply_calibration/capri_p_elasSupp_2050.csv": ("extract_capri_supply_calibration", "CAPRI"),
    "capri_data/validation/supply_calibration/capri_p_hessNQSupp_2050.csv": ("extract_capri_supply_calibration", "CAPRI"),
    "capri_data/scenarios/greendeal_group/greendeal_geo_to_ms.csv": ("build_greendeal_targets", "CAPRI"),
    "capri_data/2017/policy/cap14_national_ceilings.csv": ("build_cap14_entitlements", "CAPRI"),
    "capri_data/2017/policy/cap14_ceiling_shares.csv": ("build_cap14_entitlements", "CAPRI"),
    "capri_data/2017/policy/cap14_pillar_transfers.csv": ("build_cap14_entitlements", "CAPRI"),
    "capri_data/2017/policy/cap14_coupled_ceilings.csv": ("build_cap14_entitlements", "CAPRI"),
    "capri_data/2017/policy/cap14_coupled_rates.csv": ("build_cap14_entitlements", "CAPRI"),
    "capri_data/2017/policy/cap14_settings.csv": ("build_cap14_entitlements", "CAPRI"),
    "capri_data/2017/policy/cap14_entitlement_levels.csv": ("build_cap14_entitlements", "CAPRI"),
    "capri_data/codes/capri/COLS.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/PSG_TO_A.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/DACT_TO_PACT.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/MAP_RR.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/MSAGG.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/NUTS1A.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/REGAGGP.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/REGEU1015.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/R_RAGG.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/SRNUTS1.csv": ("build_code_lists", "CAPRI"),
    "capri_data/2017/policy/premium_entitlement_weights.csv": ("build_premium_policy_inputs", "CAPRI"),
    "capri_data/codes/capri/NUTS0.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/SRNUTS2.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/SRNUTS2_EXT.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/PSDPAY_RD.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/PSDPAY_AE.csv": ("build_code_lists", "CAPRI"),
    "capri_data/2017/policy/premium_group_edits.csv": ("build_cap14_entitlements", "CAPRI"),
    "capri_data/2017/policy/cndp_decoupled_groups.csv": ("build_cap14_entitlements", "CAPRI"),
    "capri_data/codes/capri/PSDPAY_vcs.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/PSDPAY_cscs.csv": ("build_code_lists", "CAPRI"),
    "capri_data/2017/policy/nordic_aid_rates.csv": ("build_nordic_aid", "CAPRI"),
    "capri_data/2017/policy/nordic_aid_ceilings.csv": ("build_nordic_aid", "CAPRI"),
    "capri_data/2017/policy/nordic_aid_region_shares.csv": ("build_nordic_aid", "CAPRI"),
    "capri_data/2017/policy/nordic_aid_schemes.csv": ("build_nordic_aid", "CAPRI"),
    "capri_data/2017/policy/norway_premiums.csv": ("build_norway_premiums", "CAPRI"),
    "capri_data/2017/policy/mtr_declarations.csv": ("build_mtr_inputs", "CAPRI"),
    "capri_data/2017/policy/mtr_ceiling_tables.csv": ("build_mtr_inputs", "CAPRI"),
    "capri_data/2017/policy/mtr_coupling.csv": ("build_mtr_inputs", "CAPRI"),
    "capri_data/2017/policy/mtr_dd_targets.csv": ("build_mtr_inputs", "CAPRI"),
    "capri_data/2017/policy/mtr_dd_target_rules.csv": ("build_mtr_inputs", "CAPRI"),
    "capri_data/2017/policy/mtr_dd_nuts.csv": ("build_mtr_inputs", "CAPRI"),
    "capri_data/2017/policy/mtr_modulation.csv": ("build_mtr_inputs", "CAPRI"),
    "capri_data/2017/policy/mtr_modulation_classes.csv": ("build_mtr_inputs", "CAPRI"),
    "capri_data/2017/policy/mtr_sets.csv": ("build_mtr_inputs", "CAPRI"),
    "capri_data/2017/policy/mtr_base_data.csv": ("build_mtr_inputs", "CAPRI"),
    "capri_data/2017/policy/mtr_modif.csv": ("build_mtr_inputs", "CAPRI"),
    "capri_data/2017/policy/mtr_lu_units.csv": ("build_mtr_inputs", "CAPRI"),
    "capri_data/2017/policy/mtr_rules.csv": ("build_mtr_inputs", "CAPRI"),
    "capri_data/2017/policy/mtr_settings.csv": ("build_mtr_inputs", "CAPRI"),
    "capri_data/2017/policy/rd_budget.csv": ("build_rd_inputs", "CAPRI"),
    "capri_data/2017/policy/rd_programme_years.csv": ("build_rd_inputs", "CAPRI"),
    "capri_data/2017/policy/rd_scheme_measures.csv": ("build_rd_inputs", "CAPRI"),
    "capri_data/2017/policy/rd_shock_measures.csv": ("build_rd_inputs", "CAPRI"),
    "capri_data/2017/policy/rd_new_measure_keys.csv": ("build_rd_inputs", "CAPRI"),
    "capri_data/2017/policy/rd_land_partition.csv": ("build_rd_inputs", "CAPRI"),
    "capri_data/2017/policy/rd_fadn_ae.csv": ("build_rd_inputs", "CAPRI"),
    "capri_data/2017/policy/rd_sweden_expert.csv": ("build_rd_inputs", "CAPRI"),
    "capri_data/2017/policy/rd_sets.csv": ("build_rd_inputs", "CAPRI"),
    "capri_data/2017/policy/rd_settings.csv": ("build_rd_inputs", "CAPRI"),
    "capri_data/2017/policy/premium_settings.csv": ("build_premium_policy_inputs", "CAPRI"),
    "capri_data/codes/capri/ROWS.csv": ("build_code_lists", "CAPRI"),
    # the baseline feed calibration's code lists and CAPRI's literal priors (feed/fedtrm_prior_pw.gms l. 39-62)
    "capri_data/codes/capri/A.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/AACT.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/ACATTLE.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/BULF.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/CACT.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/CALF.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/CALR.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/DCOW.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/FEED.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/FODDI.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/FODDIS.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/FODDO.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/FOUT.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/FeedAggr.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/Feed_FeedAggr.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/HEIF.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/IO.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/MAACT_TO_REQM.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/MNRUMI.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/NRUMI.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/PACT_TO_IO.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/PACT_TO_O.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/REQC.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/REQMSE.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/REQMSN.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/REQSC.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/REQSE.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/REQSR.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/REQSR_M.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/REQ_FEED.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/RSEU.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/R_LEVL.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/SUBENE.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/S_TACT.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/fibreRichFeed.csv": ("build_code_lists", "CAPRI"),
    "capri_data/2017/feed/fedtrm_params.csv": ("build_fedtrm_params", "CAPRI"),
    # the year's data (capmod/load_base_data_and_trends.gms): its code lists
    "capri_data/codes/capri/OAGGR.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/MRKBAL.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/NONEND.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/FERT_DIST.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/FNUT_COLS.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/I.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/GRSACT.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/RUMI.csv": ("build_code_lists", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/trajectories/chain_ration_2030.csv": ("build_ration_trajectory_2030", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/trajectories/chain_ration_members_2030.csv": ("build_ration_trajectory_2030", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/trajectories/feed_slope_members_2030.csv": ("build_feed_slope_members_2030", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/trajectories/chain_fodder_2030.csv": ("build_ration_trajectory_2030", "CAPRI"),
    # the animals' input costs in CAPRI's objective form (register DEP-13 step 3)
    "capri_data/2017/supply/livestock_input_cost.csv": ("build_livestock_input_cost", "CAPRI"),
    "capri_data/baselines/capri_greendeal_ref/1730/supply/livestock_input_cost_2030.csv": ("build_livestock_input_cost", "CAPRI"),
    "capri_data/codes/capri/CLIMALL.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/CLIM.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/CLIMCELS.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/CLIMCOOL.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/CLIMTEMP.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/CLIMWARM.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/EUGR.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/ManSys.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/CATACT.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/MACT.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/MDACT.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/ManuType.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/POULTRY.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/ani_Liq.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/atGrazingExtra.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/EUGR_TO_MS.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/pact_to_atModel.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/atModel_to_PACT.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/manuType_to_atModel.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/ms_to_country.csv": ("build_code_lists", "CAPRI"),
    "capri_data/sources/intermediate/envind/capri_emiscalc0.parquet": ("build_gascoeff_tables", "CAPRI"),
    "capri_data/sources/intermediate/envind/capri_tier1_manure_ef.parquet": ("build_gascoeff_tables", "CAPRI"),
    "capri_data/sources/intermediate/envind/capri_share_clim_zone.parquet": ("build_gascoeff_tables", "CAPRI"),
    "capri_data/sources/intermediate/envind/capri_manure_mgt_share.parquet": ("build_gascoeff_tables", "CAPRI"),
    "capri_data/codes/capri/RMS.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/SECO_BIOF.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/XXBiof.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/CAK.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/SED.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/MLK.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/FATSPROT.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/STOCK_TO_FUEL.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/STOCK_TO_BY.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/SED_TO_CAK.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/PACT_TO_Y.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/PACT_TO_XX.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/OAGG.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/EAAGA.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/REGAGG.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/R_T_OAGG.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/RMS_TO_RM.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/RW_TO_RM.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/END.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/IOE.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/MARR.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/O_TO_YANI.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/CAP_TO_TRD.csv": ("build_code_lists", "CAPRI"),
    "capri_data/2017/supply/biofuel_resids_params.csv": ("build_resids_params", "CAPRI"),
    "capri_data/codes/capri/ColsRead.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/DACT.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/FIX_YAI.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/FIX_YAO.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/FNUT.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/FODDIO.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/GASAGG.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/GAS_EMIS.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/GHGSDEL_ROWS.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/ILAB.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/IOP.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/IYANI.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/MAPP.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/MS.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/MSALL.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/O.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/OIYANI.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/OSECO.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/OYANI.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/PACT_TO_I.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/RESIMP.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/RS.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/RSET.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/RU.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/RowsRead.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/SCEN.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/SplitActs.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/arbAct.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/losfItem.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/setfPact.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/noLUCagr.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/crfLst.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/GASrep_TO_GHGS.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/carbAgg_TO_GHGS.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/ghgsLulucf.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/ghgsLulucfext.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/luClass.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/luJRC.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/climzone.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/LUCpos.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/LUC.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/noLUC.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/mainluc.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/luClassMain.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/luClassAgr.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/ghgburn.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/crfCarbonBurn.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/soil_item.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/ghgBioHisBur.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/map_ghgburn_crfCarbonBurn.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/luc_to_luClass.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/luc_from_luClass.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/cropC_to_landAgg.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/map_luClass_luJrc.csv": ("build_code_lists", "CAPRI"),
    "capri_data/codes/capri/LUC_fromLU_toLU1.csv": ("build_code_lists", "CAPRI"),
}
#: the conversion of the sources that were not tables (tools/build/convert_sources.py, 30 October 2026),
#: by file or folder prefix: their origin. The converter reads the originals from the repository's history, so the trace
#: shows it no external source: its files stay source extracts, with their converter named and this origin (a builder
#: reading one takes the origin of its folder, SOURCE_ORIGIN, as for any source file).
CONVERTER = "convert_sources"
CONVERTED_ORIGIN = {
    "capri_data/sources/raw/capri/dat/water/": "CAPRI",
    "capri_data/sources/raw/capri/gams/": "CAPRI",
    "capri_data/sources/raw/capri/dat/biofuel/": "CAPRI",
    "capri_data/sources/raw/capri/dat/coco/": "CAPRI",
    "capri_data/sources/raw/capri/dat/policy/": "CAPRI",
    "capri_data/sources/raw/capri/dat/envind/fao_landuse_2000_P.parquet": "CAPRI",
    "capri_data/sources/raw/capri/dat/envind/ipcc_wetlands_p_emifacOrganicSoil_ori.parquet": "CAPRI",
    "capri_data/sources/raw/capri/dat/envind/orgsoil_share_p_orgsoilori.parquet": "CAPRI",
    "capri_data/sources/raw/capri/dat/scen/ghgtech/LitRevFertTech_p_litRevFertTechs_all.parquet": "CAPRI",
    "capri_data/sources/raw/capri/dat/scen/ghgtech/miti_data_jul15_p_ghgMiti.parquet": "CAPRI",
    "capri_data/sources/raw/capri/dat/policy/minfert_redu_by_crop_p_checkSmallMine.parquet": "CAPRI",
    "capri_data/sources/raw/capri/dat/policy/minfert_redu_by_crop_limCres.parquet": "CAPRI",
    "capri_data/sources/raw/capri/dat/arm/nutrient_cont_usda_p_nutrientCont.parquet": "USDA via CAPRI",
    "capri_data/sources/raw/nuts/": "Eurostat",
}
#: files without a builder whose origin was established by a check (02_provenance_notes.sql gives the evidence)
NO_BUILDER_ORIGIN = {
    "capri_data/2017/environment/climate_zones.csv": "CAPRI",
    # CAPRI's NUTS version correspondence (build_general_set_structure.gms) with the pairs added and removed by hand in
    # October 2026 (the table's comment, 26_shared.sql); a JSON file until 31 October 2026
    "capri_data/codes/nuts_version_correspondence.csv": "CAPRI",
    "capri_data/sources/raw/capri/dat/sugar/p_SQuotas.parquet": "CAPRI",
    "capri_data/sources/raw/capri/dat/sugar/p_PPSQRenounce.parquet": "CAPRI",
    "capri_data/sources/raw/capri/dat/sugar/p_PPSQCBuyBack.parquet": "CAPRI",
    # the model's base-year calibration value of manure (tools/run/base_year_manure_values.py, which runs the model:
    # not a builder; KNOWN_ISSUES K252), from the base-year inputs, all of CAPRI's origin
    "capri_data/2017/environment/manure_value_cal_2017.csv": "CAPRI",
}


def _untraced(rel):
    """UNTRACED's (builder, origin) of a file, by its path or a folder prefix."""
    return next((v for k, v in UNTRACED.items() if rel == k or (k.endswith("/") and rel.startswith(k))), None)


def _converted(rel):
    """CONVERTED_ORIGIN's origin of a file, by its path or a folder prefix."""
    return next((v for k, v in CONVERTED_ORIGIN.items() if rel == k or (k.endswith("/") and rel.startswith(k))), None)


def _collapse(paths):
    """res_17AT.txt, res_17BG.txt, ... -> res_17<CC>.txt (runs of files that differ in a country code)."""
    groups = defaultdict(list)
    for p in paths:
        k = re.sub(r"(?<=[_/])(?:[A-Z]{2}|TUR?)(?=[_.])|(?<=_17)[A-Z]{2}(?=[_.])|(?<=21730)[A-Z]{2}(?=default)", "<CC>", p)
        groups[k].append(p)
    return sorted(k if len(v) > 1 else v[0] for k, v in groups.items())


def provenance(root: Path = ROOT):
    tasks = json.loads((root / "tools" / "pipeline" / "builders.json").read_text())["tasks"]
    writer = {}
    for t in tasks:
        for o in t["outputs"]:
            writer[o] = t

    memo = {}

    def leaves(f, seen=()):
        """(origins, externals) of file f."""
        if f in memo:
            return memo[f]
        if f in seen:
            return set(), set()
        t = writer.get(f)
        if t is not None and t["builder"] == CONVERTER:
            # a source file, as if it had no writer: its folder's origin
            memo[f] = ({SOURCE_ORIGIN.get(_source_folder(f), SOURCE_DEFAULT)}, set())
            return memo[f]
        if t is None:
            if f.startswith("capri_data/sources/"):
                folder = _source_folder(f)
                res = ({SOURCE_ORIGIN.get(folder, SOURCE_DEFAULT)}, set())
            elif f in DECLARED:
                res = ({"declared"}, set())
            else:
                res = (set(), set())
            memo[f] = res
            return res
        origins, ext = set(), set(t["external"])
        if t["external"]:
            origins.add(EXTERNAL_ORIGIN)
        for i in t["inputs"]:
            if not i.startswith("capri_data/"):
                continue
            o, e = leaves(i, seen + (f,))
            origins |= o
            ext |= e
        memo[f] = (origins, ext)
        return memo[f]

    rows = []
    for p in sorted(list(root.joinpath("capri_data").rglob("*.csv"))
                    + list(root.joinpath("capri_data", "sources").rglob("*.parquet"))):   # sources: Parquet (8 Nov 2026)
        rel = str(p.relative_to(root))
        if "archive" in p.parts:
            continue
        t = writer.get(rel)
        if t is not None and t["builder"] == CONVERTER:
            rows.append((rel, "source-extract", _converted(rel) or SOURCE_DEFAULT, CONVERTER, None))
            continue
        if rel.startswith("capri_data/sources/") and t is None:
            folder = _source_folder(rel)
            hit = _untraced(rel)
            rows.append((rel, "source-extract", hit[1], hit[0] + " (not in the trace yet)", None) if hit else
                        (rel, "source-extract", SOURCE_ORIGIN.get(folder, SOURCE_DEFAULT), None, None))
            continue
        if rel in DECLARED:
            rows.append((rel, "declared", "per row", None, None))
            continue
        if t is None:
            hit = _untraced(rel)
            if hit:
                o = hit[1]
                rows.append((rel, "capri" if o == "CAPRI" else "external", o, hit[0] + " (not in the trace yet)",
                             None))
            elif rel in NO_BUILDER_ORIGIN:
                o = NO_BUILDER_ORIGIN[rel]
                rows.append((rel, "capri" if o == "CAPRI" else "external", o, None, None))
            else:
                rows.append((rel, "no-builder", "", None, None))
            continue
        origins, ext = leaves(rel)
        origins.discard("declared")
        o = sorted(origins)
        if o == ["CAPRI"]:
            nature = "capri"
        elif o == ["JRC121368"]:
            nature = "capri-publication"
        elif o and "CAPRI" not in o and "JRC121368" not in o:
            nature = "external"
        elif o:
            nature = "mixed"
        else:
            nature = "no-builder"
        builders = sorted({x["task"] for x in tasks if rel in x["outputs"]})
        rows.append((rel, nature, ", ".join(o), ", ".join(builders), "; ".join(_collapse(sorted(ext))) or None))
    return rows


def _q(v):
    return "NULL" if v is None else "'" + str(v).replace("'", "''") + "'"


def render(rows) -> str:
    lines = [
        "-- Provenance of every CSV under capri_data: generated by tools/check/make_provenance.py from the pipeline's trace",
        "-- (tools/pipeline/builders.json); do not edit by hand. Notes checked by a person: 02_provenance_notes.sql.",
        "",
        "CREATE TABLE provenance (",
        "    file VARCHAR PRIMARY KEY,",
        "    nature VARCHAR NOT NULL CHECK (nature IN ('capri', 'capri-publication', 'external', 'mixed', "
        "'source-extract', 'declared', 'no-builder')),",
        "    origins VARCHAR NOT NULL,",
        "    builder VARCHAR,",
        "    sources VARCHAR,",
        "    note VARCHAR",
        ");",
        "COMMENT ON TABLE provenance IS 'each data file: its nature, the origins of what its builders read, its builder, "
        "the files outside the repository its builder chain reads';",
        "INSERT INTO provenance (file, nature, origins, builder, sources) VALUES",
    ]
    vals = [f"  ({_q(f)}, {_q(n)}, {_q(o)}, {_q(b)}, {_q(s)})" for f, n, o, b, s in rows]
    lines.append(",\n".join(vals) + ";")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    rows = provenance()
    from collections import Counter
    print(Counter(r[1] for r in rows))
    nb = [r[0] for r in rows if r[1] == "no-builder"]
    if nb:
        print("no builder:", *nb, sep="\n  ")
    out = render(rows)
    if a.check:
        ok = OUT.exists() and OUT.read_text(encoding="utf-8") == out
        print("up to date" if ok else f"{OUT.relative_to(ROOT)} is not up to date: run tools/check/make_provenance.py")
        raise SystemExit(0 if ok else 1)
    OUT.write_text(out, encoding="utf-8")
    print(f"{len(rows)} files -> {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
