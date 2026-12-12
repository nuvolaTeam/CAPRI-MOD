"""The inputs a run reads at its simulation year (CAPRI's %SIMY%, the setting projection.sim_year): what a projection
to that year needs in the baseline's folder <data_dir>/baselines/<baseline>/<BAS><SIM> (capri_mod.data.inputs.year_dir)
and in the reference trajectory's folder <data_dir>/scenarios/capri_ref_<SIMY>. Every name carries the year as "{SIMY}"
(capri_mod.data.inputs.sim_name), as the files carry it ("input_coefs_2030.csv"), the way CAPRI names its own files by
year (sim_ini_21730, res_2_1730...).

check_sim_year_inputs stops a projection whose year lacks any of them, naming the missing files (4 December 2026, the
year as a parameter, KB plans/year2040/YEAR_2040_PLAN_2026-12-03.md step Y1: before, several readers took a missing
file as "no data" and the run went on with the base year's or none). capri_mod/tests/test_sim_year.py keeps the list
complete: every "{SIMY}" name in the code and every file of the 2030 folder is in it, or is a key, column or folder
name, or the builders' own file (BUILDER_ONLY).
"""
from __future__ import annotations

from pathlib import Path
from typing import List, Optional

#: the baseline folder's inputs of the simulation year, <area>/<name> under year_dir(root, year)
SIM_YEAR_INPUTS = (
    # abatement (the options' and the N cascade's terms for the year's animals, K253)
    "abatement/ammonia/ammonia_tech_model_{SIMY}.csv", "abatement/ammonia/n_cascade_effects_{SIMY}.csv",
    "abatement/ammonia/n_cascade_factors_{SIMY}.csv", "abatement/ammonia/n_cascade_region_{SIMY}.csv",
    "abatement/ammonia/n_leaching_region_{SIMY}.csv",
    "abatement/mitigation/genetics_effects_{SIMY}.csv", "abatement/mitigation/genetics_effects_members_{SIMY}.csv",
    "abatement/mitigation/legsh_option_{SIMY}.csv", "abatement/mitigation/lownfeed_effects_{SIMY}.csv",
    "abatement/mitigation/lownfeed_effects_members_{SIMY}.csv", "abatement/mitigation/supplement_effects_{SIMY}.csv",
    "abatement/mitigation/supplement_effects_members_{SIMY}.csv", "abatement/mitigation/supplement_fat_{SIMY}.csv",
    "abatement/mitigation/tillage_options_{SIMY}.csv", "abatement/mitigation/winter_cover_option_{SIMY}.csv",
    # the options of DEP-8 (buffer strips, landscape features, rotational grazing, biochar; off in CAPRI's Green Deal
    # group) at the year's levels and animals (in the base folder without a year until 5 December 2026, K253)
    "abatement/mitigation/biochar_option_{SIMY}.csv", "abatement/mitigation/buffer_strip_options_{SIMY}.csv",
    "abatement/mitigation/landscape_buffer_maxshare_{SIMY}.csv", "abatement/mitigation/landscape_options_{SIMY}.csv",
    "abatement/mitigation/rotgraz_option_{SIMY}.csv",
    # environment
    "environment/capri_crop_fertned_parts_{SIMY}.csv", "environment/capri_crop_n_coefs_{SIMY}.csv",
    "environment/capri_gnb_components_{SIMY}.csv", "environment/carbon_animals_{SIMY}.csv",
    "environment/carbon_dm_energy_{SIMY}.csv", "environment/crop_co2_coef_{SIMY}.csv",
    "environment/crop_nut_need_mult_fact_{SIMY}.csv",
    "environment/crop_residue_use_{SIMY}.csv", "environment/crop_residues_{SIMY}.csv",
    "environment/enteric_feed_factors_{SIMY}.csv", "environment/fert_dist_crop_groups_{SIMY}.csv",
    "environment/fert_dist_priors_{SIMY}.csv", "environment/fert_dist_priors_npk_{SIMY}.csv",
    "environment/fertiliser_substitution_{SIMY}.csv", "environment/histosol_{SIMY}.csv",
    "environment/leaching_row_share_nman_{SIMY}.csv",
    "environment/livestock_manure_k_coef_{SIMY}.csv", "environment/livestock_manure_n_coef_{SIMY}.csv",
    "environment/livestock_manure_p_coef_{SIMY}.csv", "environment/livestock_n_export_coef_{SIMY}.csv",
    "environment/luc_{SIMY}.csv", "environment/luc_priors_{SIMY}.csv", "environment/lulucf_biomass_jrc_{SIMY}.csv",
    "environment/lulucf_cn_ratio_{SIMY}.csv", "environment/lulucf_crf_data_{SIMY}.csv",
    "environment/lulucf_land_climzone_jrc_{SIMY}.csv", "environment/lulucf_organic_soil_ef_{SIMY}.csv",
    "environment/lulucf_organic_soil_share_{SIMY}.csv", "environment/lulucf_soc_factor_jrc_{SIMY}.csv",
    "environment/lulucf_soil_carbon_orig_{SIMY}.csv", "environment/manure_gas_shares_ref_{SIMY}.csv",
    "environment/manure_housing_losses_{SIMY}.csv", "environment/manure_n_shares_{SIMY}.csv",
    "environment/manure_n2o_tech_{SIMY}.csv", "environment/manure_npk_applied_share_{SIMY}.csv", "environment/manure_pool_calibration_{SIMY}.csv",
    "environment/manure_pool_market_{SIMY}.csv", "environment/manure_trade_{SIMY}.csv",
    "environment/npk_crop_coefs_{SIMY}.csv", "environment/npk_region_{SIMY}.csv",
    "environment/p_balance_crop_coefs_{SIMY}.csv", "environment/wintercov_inishare_{SIMY}.csv",
    "environment/nh3_factors_capri_{SIMY}.csv", "environment/nh3_factors_capri_{SIMY}_regions.csv",
    "environment/n_deposition_regional_{SIMY}.csv",
    # feed
    "feed/feed_cereal_mix_{SIMY}.csv", "feed/fodder_value_{SIMY}.csv",
    "feed/milk_for_feeding_{SIMY}.csv", "feed/straw_balance_{SIMY}.csv",
    # market
    "market/bilateral_flows_{SIMY}.csv", "market/bilateral_regions_{SIMY}.csv", "market/bilateral_trq_{SIMY}.csv",
    "market/bilateral_trq_global_{SIMY}.csv", "market/biofuel_feedstock_{SIMY}.csv",
    "market/biofuel_market_{SIMY}.csv", "market/biofuel_use_share_{SIMY}.csv", "market/border_measures_{SIMY}.csv",
    "market/border_pairs_{SIMY}.csv", "market/border_levy_pairs_{SIMY}.csv", "market/crushing_parameters_{SIMY}.csv", "market/eu_ms_balance_{SIMY}.csv",
    "market/gl_demand_b_{SIMY}.csv", "market/gl_demand_goods_{SIMY}.csv", "market/gl_demand_regions_{SIMY}.csv",
    "market/gl_demand_b_{SIMY}_recipe.csv", "market/gl_demand_goods_{SIMY}_recipe.csv",
    "market/gl_demand_regions_{SIMY}_recipe.csv",
    "market/market_prod_grof_{SIMY}.csv", "market/raw_milk_prices_{SIMY}.csv", "market/rmssup_prod_trd_{SIMY}.csv",
    "market/supply_elas_eu_{SIMY}.csv", "market/supply_elas_region_{SIMY}.csv", "market/welfare_base_{SIMY}.csv",
    "market/luc_market_shares_{SIMY}.csv",
    "market/luc_market_classes_{SIMY}.csv",
    "market/luc_market_priors_{SIMY}.csv",
    "market/noneu_land_elas_{SIMY}.csv",
    "market/feed_demand_nonEU_{SIMY}_capri_regions.csv",
    "market/feed_demand_nonEU_{SIMY}_elasticities.csv",
    "market/feed_demand_nonEU_{SIMY}.csv",
    "market/feed_byproducts_{SIMY}.csv",
    "market/feed_bulks_grof_{SIMY}.csv",
    "market/feed_bulks_eu_share_{SIMY}.csv",
    "market/feed_bulks_noneu_{SIMY}.csv",
    "market/feed_bulks_eu_{SIMY}.csv",
    "market/noneu_land_mnl_{SIMY}.csv",
    "market/noneu_land_market_{SIMY}.csv",
    "market/noneu_market_prod_{SIMY}.csv",
    "market/noneu_market_supply_nq_{SIMY}.csv",
    "market/noneu_feed_totals_{SIMY}.csv",
    "market/noneu_feed_base_{SIMY}.csv",
    "market/noneu_feed_nq_{SIMY}.csv",
    "market/noneu_feed_conv_{SIMY}.csv",
    "market/noneu_feed_energy_{SIMY}.csv",
    "market/eu_market_supply_base_{SIMY}.csv",
    "market/eu_market_supply_nq_{SIMY}.csv",
    "market/processing_yields_{SIMY}.csv",
    "market/sugar_processing_{SIMY}.csv",
    "market/dairy_world_demand_elas_{SIMY}.csv",
    "market/dairy_world_hessian_{SIMY}.csv",
    "market/dairy_world_processing_{SIMY}.csv",
    "market/dairy_eu_demand_elas_{SIMY}.csv",
    "market/dairy_eu_balance_{SIMY}.csv",
    "market/dairy_hessian_{SIMY}.csv",
    "market/dairy_processing_{SIMY}.csv",
    "market/processing_nq_base_{SIMY}.csv",
    "market/processing_nq_hessian_{SIMY}.csv",
    "market/processing_seeds_{SIMY}.csv",
    "market/use_components_{SIMY}.csv",
    # policy
    "policy/cap_ceilings_{SIMY}.csv", "policy/cap14_entitlement_dual_{SIMY}.csv", "policy/premium_output_shares_{SIMY}.csv",
    "policy/premium_scheme_shares_{SIMY}.csv",
    # CAPRI's DATA of the premium chain at the year's TRD and Y: the trend levels (the entitlement limit), the year's
    # yields, young animals' inputs and historical yields (until 13 December 2026 the 2030 columns in the base files)
    "policy/mtr_year_data_{SIMY}.csv",
    # supply
    "supply/capri_supply_elas_market_{SIMY}.csv", "supply/crop_inputs_{SIMY}.csv", "supply/input_coefs_{SIMY}.csv", "supply/land_market_{SIMY}.csv",
    "supply/land_market_{SIMY}_regions.csv", "supply/land_market_{SIMY}_recipe.csv",
    "supply/land_market_{SIMY}_recipe_regions.csv", "supply/land_rents_{SIMY}.csv", "supply/livestock_input_cost_{SIMY}.csv",
    "supply/livestock_output_by_product_coef_{SIMY}.csv", "supply/ms_farm_balance_{SIMY}.csv",
    "supply/necr_{SIMY}.csv", "supply/onfarm_share_{SIMY}.csv", "supply/pesticide_margins_{SIMY}.csv",
    "supply/pesticide_par_{SIMY}.csv",
    "supply/plant_protection_capri_step_{SIMY}.csv", "supply/plant_protection_cost_{SIMY}.csv",
    "supply/pmp_capri_{SIMY}.csv",
    "supply/pmp_capri_{SIMY}_animals.csv", "supply/pmp_capri_{SIMY}_animals_members.csv",
    "supply/pmp_capri_{SIMY}_cattle_members.csv", "supply/pmp_capri_{SIMY}_mix.csv", "supply/pmp_recipe_{SIMY}.csv",
    "supply/pmp_recipe_{SIMY}_cattle_members.csv", "supply/pmp_recipe_{SIMY}_mix.csv",
    "supply/pmp_recipe_{SIMY}_animals.csv", "supply/pmp_recipe_{SIMY}_animals_members.csv",
    "supply/price_transmission_{SIMY}.csv", "supply/techn_mix_{SIMY}.csv", "supply/young_animals_{SIMY}.csv",
    "supply/young_animals_{SIMY}_coef.csv", "supply/young_animals_by_sex_{SIMY}.csv",
    "supply/young_animals_by_sex_{SIMY}_coef.csv",
    # trajectories
    "trajectories/capri_cap_premium_{SIMY}.csv", "trajectories/capri_livestock_premium_{SIMY}.csv",
    "trajectories/capri_livestock_premium_ratio_{SIMY}.csv", "trajectories/capri_price_ratios_{SIMY}.csv",
    "trajectories/capri_young_animal_prices_{SIMY}.csv",
    "trajectories/capri_feed_bulk_prices_{SIMY}.csv",
    "trajectories/capri_ref_fodder_{SIMY}.csv", "trajectories/capri_ref_ration_{SIMY}.csv",
    "trajectories/chain_fodder_{SIMY}.csv", "trajectories/chain_ration_{SIMY}.csv",
    "trajectories/chain_ration_members_{SIMY}.csv", "trajectories/feed_slope_members_{SIMY}.csv",
)
#: the reference trajectory's files (capri_ref_<SIMY>: the projection's growth to CAPRI's reference of the year, with
#: --trajectory capri_ref, and the reference's N surplus per ha)
TRAJECTORY_INPUTS = ("scenarios/capri_ref_{SIMY}/growth.csv", "scenarios/capri_ref_{SIMY}/regional.csv",
                     "scenarios/capri_ref_{SIMY}/settings.toml", "scenarios/capri_ref_{SIMY}/capri_baseline_surplus_{SIMY}.csv")
#: files of the year's folder that the builders read and the model does not (CAPRI's manure days, LEVL and MANN per
#: animal, written by tools/build/build_ammonia_herd_inputs.py, read by build_ammonia_cost_curves.py,
#: build_ammonia_tech_model.py, build_buffer_strip_options.py and others; the non-EU farm structure, the ammonia
#: technologies' entries and the anaerobic digestion option, read by build_ammonia_tech_model.py, K253)
BUILDER_ONLY = ("abatement/ammonia/capri_mann_days_{SIMY}.csv", "abatement/ammonia/farm_size_noneu_{SIMY}.csv",
                "abatement/ammonia/farm_size_noneu_{SIMY}_sf.csv", "abatement/ammonia/ammonia_technologies_{SIMY}.csv",
                "abatement/ammonia/ad_option_{SIMY}.csv",
                # CAPRI's 2030 milk yield trends (trends_1730), read by build_genetics_effects.py (K253)
                "abatement/mitigation/trends_milk_yield_{SIMY}.csv")


#: the inputs named with the year that a run of the base year's data set reads (KNOWN_ISSUES K252: measured on
#: CAPRIModel.run("BASELINE") for DK000000 and IR010000, every reader logged, KB plans/year2040/
#: Y1_YEAR_AS_PARAMETER_2026-12-04.md section 4); in a base-year run (capri_mod.data.inputs.base_year_run) each at the
#: base year in the base year's folder, CAPRI's ex-post counterparts (KB plans/year2040/
#: K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md)
BASE_RUN_INPUTS = (
    "market/eu_ms_balance_{SIMY}.csv", "market/market_prod_grof_{SIMY}.csv", "market/rmssup_prod_trd_{SIMY}.csv",
    "market/welfare_base_{SIMY}.csv",
    # the supply elasticities of the year's elasticity file (KNOWN_ISSUES K255; until 4 December 2026 every run read
    # the base year's, the 1717 copy)
    "market/supply_elas_eu_{SIMY}.csv", "market/supply_elas_region_{SIMY}.csv",
    "supply/capri_supply_elas_market_{SIMY}.csv",
    # the GL food demand of the year's elasticity file on the year's point (K253; the base year's: the ex-post point,
    # Data_CAL "BAS", its commitments re-fitted at the run's start as CAPRI's ex-post simulation does)
    "market/gl_demand_b_{SIMY}.csv", "market/gl_demand_goods_{SIMY}.csv", "market/gl_demand_regions_{SIMY}.csv",
    "market/luc_market_shares_{SIMY}.csv",
    "market/luc_market_classes_{SIMY}.csv",
    "market/luc_market_priors_{SIMY}.csv",
    "market/noneu_land_elas_{SIMY}.csv",
    "market/feed_demand_nonEU_{SIMY}_capri_regions.csv",
    "market/feed_demand_nonEU_{SIMY}_elasticities.csv",
    "market/feed_demand_nonEU_{SIMY}.csv",
    "market/feed_byproducts_{SIMY}.csv",
    "market/feed_bulks_grof_{SIMY}.csv",
    "market/feed_bulks_eu_share_{SIMY}.csv",
    "market/feed_bulks_noneu_{SIMY}.csv",
    "market/feed_bulks_eu_{SIMY}.csv",
    "market/noneu_land_mnl_{SIMY}.csv",
    "market/noneu_land_market_{SIMY}.csv",
    "market/noneu_market_prod_{SIMY}.csv",
    "market/noneu_market_supply_nq_{SIMY}.csv",
    "market/noneu_feed_totals_{SIMY}.csv",
    "market/noneu_feed_base_{SIMY}.csv",
    "market/noneu_feed_nq_{SIMY}.csv",
    "market/noneu_feed_conv_{SIMY}.csv",
    "market/noneu_feed_energy_{SIMY}.csv",
    "market/eu_market_supply_base_{SIMY}.csv",
    "market/eu_market_supply_nq_{SIMY}.csv",
    "market/processing_yields_{SIMY}.csv",
    "market/sugar_processing_{SIMY}.csv",
    "market/dairy_world_demand_elas_{SIMY}.csv",
    "market/dairy_world_hessian_{SIMY}.csv",
    "market/dairy_world_processing_{SIMY}.csv",
    "market/dairy_eu_demand_elas_{SIMY}.csv",
    "market/dairy_eu_balance_{SIMY}.csv",
    "market/dairy_hessian_{SIMY}.csv",
    "market/dairy_processing_{SIMY}.csv",
    "market/processing_nq_base_{SIMY}.csv",
    "market/processing_nq_hessian_{SIMY}.csv",
    "market/processing_seeds_{SIMY}.csv",
    "market/use_components_{SIMY}.csv",
    "environment/crop_nut_need_mult_fact_{SIMY}.csv", "environment/manure_pool_market_{SIMY}.csv",
    "environment/manure_pool_calibration_{SIMY}.csv", "environment/fertiliser_substitution_{SIMY}.csv",
    "environment/fert_dist_priors_{SIMY}.csv", "environment/fert_dist_crop_groups_{SIMY}.csv",
    "environment/npk_crop_coefs_{SIMY}.csv", "environment/npk_region_{SIMY}.csv",
    "environment/fert_dist_priors_npk_{SIMY}.csv", "environment/capri_crop_fertned_parts_{SIMY}.csv",
    "environment/manure_npk_applied_share_{SIMY}.csv", "environment/capri_gnb_components_{SIMY}.csv",
    "environment/capri_crop_n_coefs_{SIMY}.csv", "environment/manure_trade_{SIMY}.csv",
    "environment/manure_housing_losses_{SIMY}.csv", "environment/manure_gas_shares_ref_{SIMY}.csv",
    "environment/crop_residue_use_{SIMY}.csv", "environment/crop_residues_{SIMY}.csv",
    "environment/carbon_dm_energy_{SIMY}.csv", "environment/manure_n_shares_{SIMY}.csv",
    "environment/carbon_animals_{SIMY}.csv", "environment/wintercov_inishare_{SIMY}.csv", "environment/luc_{SIMY}.csv",
    # CAPRI's liming CO2 per ha and the urea share of the year (CAPREG's 2017 at the base year; K275)
    "environment/crop_co2_coef_{SIMY}.csv",
    # CAPRI's NH3 factors: the base year's from CAPREG's 2017 results (K253, 5 December 2026)
    "environment/nh3_factors_capri_{SIMY}.csv", "environment/nh3_factors_capri_{SIMY}_regions.csv",
    "environment/n_deposition_regional_{SIMY}.csv",
    "environment/luc_priors_{SIMY}.csv", "environment/lulucf_biomass_jrc_{SIMY}.csv",
    "environment/lulucf_cn_ratio_{SIMY}.csv", "environment/lulucf_crf_data_{SIMY}.csv",
    "environment/lulucf_land_climzone_jrc_{SIMY}.csv", "environment/lulucf_organic_soil_ef_{SIMY}.csv",
    "environment/lulucf_organic_soil_share_{SIMY}.csv", "environment/lulucf_soc_factor_jrc_{SIMY}.csv",
    "environment/lulucf_soil_carbon_orig_{SIMY}.csv", "environment/p_balance_crop_coefs_{SIMY}.csv",
    "policy/cap_ceilings_{SIMY}.csv", "policy/premium_scheme_shares_{SIMY}.csv",
    "policy/premium_output_shares_{SIMY}.csv",
    # the premium chain's DATA at TRD and Y in CAPRI's ex-post mode (the base year's, capmod/load_base_data_and_trends.gms
    # l. 653-657)
    "policy/mtr_year_data_{SIMY}.csv",
    # CAPRI's input costs per ha with the yield-dependent parts at the year's yield growth (1 at the base year, K253)
    "supply/plant_protection_cost_{SIMY}.csv",
    # CAPRI's on-farm share of the outputs at the year's "CUR" (the base year's PMP calibration: "BAS", supply/pmp.gms
    # l. 33; KNOWN_ISSUES K265)
    "supply/onfarm_share_{SIMY}.csv",
    # the ammonia options and the N cascade for CAPREG's 2017 animals, the leaching share of CAPREG's 2017 balance (K253)
    "abatement/ammonia/ammonia_tech_model_{SIMY}.csv", "abatement/ammonia/n_cascade_effects_{SIMY}.csv",
    "abatement/ammonia/n_cascade_factors_{SIMY}.csv", "abatement/ammonia/n_cascade_region_{SIMY}.csv",
    "abatement/ammonia/n_leaching_region_{SIMY}.csv", "environment/manure_n2o_tech_{SIMY}.csv",
    # the options' terms at the base point (K253): the tillage, legume share and winter cover options at CAPREG's 2017
    # data; the animal options with the 2030 calibration's terms without CAPRI's ini-run costsaving0 (DEP-30's rule);
    # the feed bulks' fat at CAPRI's base data; the histosols' fallowing with the 2030 runs' terms (choice (b))
    "abatement/mitigation/genetics_effects_{SIMY}.csv", "abatement/mitigation/genetics_effects_members_{SIMY}.csv",
    "abatement/mitigation/legsh_option_{SIMY}.csv", "abatement/mitigation/lownfeed_effects_{SIMY}.csv",
    "abatement/mitigation/lownfeed_effects_members_{SIMY}.csv", "abatement/mitigation/supplement_effects_{SIMY}.csv",
    "abatement/mitigation/supplement_effects_members_{SIMY}.csv", "abatement/mitigation/supplement_fat_{SIMY}.csv",
    "abatement/mitigation/tillage_options_{SIMY}.csv", "abatement/mitigation/winter_cover_option_{SIMY}.csv",
    "environment/histosol_{SIMY}.csv",
    # the options of DEP-8 at CAPREG's 2017 levels and animals, the 2030 ini run's costsaving0 (0: the options are in
    # no CAPRI calibration run's model)
    "abatement/mitigation/biochar_option_{SIMY}.csv", "abatement/mitigation/buffer_strip_options_{SIMY}.csv",
    "abatement/mitigation/landscape_buffer_maxshare_{SIMY}.csv", "abatement/mitigation/landscape_options_{SIMY}.csv",
    "abatement/mitigation/rotgraz_option_{SIMY}.csv",
)
#: columns of the year in files of the base folder that a base-year run reads (the catch-crop share)
BASE_RUN_COLUMNS = (("supply/cover_crops.csv", "catc_share_{SIMY}"), ("supply/cover_crops.csv", "catc_cost_eur_ha_{SIMY}"))


#: the year of CAPRI's run that the base folder's files of BASE_FOLDER_OF_THE_YEAR hold (the baseline the model's 2030
#: base is taken from, capri_ref 1730)
BASE_FOLDER_YEAR = 2030
#: the base folder's files that hold CAPRI's run of BASE_FOLDER_YEAR without the year in their name or columns
#: (KNOWN_ISSUES K253; KB plans/year2040/k253/K253_CLASSIFICATION.csv, classes Y and Y+M: the market's terms at CAPRI's
#: 2030 calibration point, the options' and the N cascade's terms at CAPRI's 2030 levels, prices and ini runs, the
#: environmental files of CAPRI's 2030 reference), <area>/<name> under the base year's folder. Every run reads them. A
#: projection to another year stops naming them with its missing inputs (their counterparts of that year come with the
#: year's other inputs, KB plans/year2040 step Y2: the file then moves to the year's folder, named with the year); a
#: base-year run takes them and says so in its log (their base-year counterparts, K253 step 3). None left since 5 December
#: 2026: the last five, the options of DEP-8 (biochar_option, buffer_strip_options, landscape_buffer_maxshare,
#: landscape_options, rotgraz_option), moved to the years' folders with their base-year counterparts; the check stays for
#: a file that would come back
BASE_FOLDER_OF_THE_YEAR: tuple = ()


def missing_base_run_inputs(root=None, base_year=None) -> List[str]:
    """The inputs of BASE_RUN_INPUTS and BASE_RUN_COLUMNS missing at the base year (file paths, "file: column")."""
    from capri_mod.data.inputs import REPO_DATA, default_base_year, sim_name, year_dir
    root = Path(root) if root else REPO_DATA
    by = int(base_year or default_base_year())
    yd = year_dir(root, by, by)
    miss = [str(yd / sim_name(f, by)) for f in BASE_RUN_INPUTS if not (yd / sim_name(f, by)).exists()]
    for f, col in BASE_RUN_COLUMNS:
        c = sim_name(col, by)
        p = yd / f
        if not p.exists() or c not in p.open().readline().strip().split(","):
            miss.append(f"{p}: column {c}")
    return miss


def check_base_run_inputs(root=None, base_year=None) -> None:
    """Stop a base-year run (capri_mod.data.inputs.base_year_run) whose base-year inputs are not all there, naming
    them (no input of another year is taken in their place)."""
    miss = missing_base_run_inputs(root, base_year)
    if miss:
        head = "\n  ".join(miss[:40])
        more = f"\n  ... and {len(miss) - 40} more" if len(miss) > 40 else ""
        raise FileNotFoundError(f"base-year run: {len(miss)} of the base year's own inputs are missing (KNOWN_ISSUES "
                                f"K252; their builders take --year <base year>):\n  {head}{more}")


def missing_sim_year_inputs(year: int, root=None, base_year=None, baseline=None, trajectory: bool = True) -> List[Path]:
    """The inputs of SIM_YEAR_INPUTS (and TRAJECTORY_INPUTS with trajectory) missing for `year`."""
    from capri_mod.data.inputs import REPO_DATA, sim_name, year_dir
    root = Path(root) if root else REPO_DATA
    yd = year_dir(root, int(year), base_year, baseline)
    miss = [yd / sim_name(f, year) for f in SIM_YEAR_INPUTS if not (yd / sim_name(f, year)).exists()]
    if trajectory:
        miss += [root / sim_name(f, year) for f in TRAJECTORY_INPUTS if not (root / sim_name(f, year)).exists()]
    return miss


def base_folder_of_another_year(year: int, root=None, base_year=None) -> List[Path]:
    """The base folder's files that hold CAPRI's run of BASE_FOLDER_YEAR (BASE_FOLDER_OF_THE_YEAR), where `year` is
    another year: a run of `year` would take another year's numbers from them (KNOWN_ISSUES K253); [] at
    BASE_FOLDER_YEAR."""
    from capri_mod.data.inputs import REPO_DATA, default_base_year, year_dir
    if int(year) == BASE_FOLDER_YEAR:
        return []
    root = Path(root) if root else REPO_DATA
    by = int(base_year or default_base_year())
    return [year_dir(root, by, by) / f for f in BASE_FOLDER_OF_THE_YEAR]


def check_sim_year_inputs(year: int, root=None, base_year=None, baseline=None, trajectory: bool = True) -> None:
    """Stop where the simulation year's inputs are not all there (missing_sim_year_inputs), naming them, and the base
    folder's files that hold another year's run (base_folder_of_another_year)."""
    miss = missing_sim_year_inputs(year, root, base_year, baseline, trajectory)
    other = base_folder_of_another_year(year, root, base_year)
    if miss or other:
        msg = f"simulation year {int(year)}:"
        if miss:
            head = "\n  ".join(str(p) for p in miss[:40])
            more = f"\n  ... and {len(miss) - 40} more" if len(miss) > 40 else ""
            msg += (f" {len(miss)} of its inputs are missing (the builders write them for that year: KB plans/year2040, "
                    f"step Y2):\n  {head}{more}")
        if other:
            head = "\n  ".join(str(p) for p in other[:40])
            more = f"\n  ... and {len(other) - 40} more" if len(other) > 40 else ""
            msg += (f"{chr(10) if miss else ' '}{len(other)} files of the base folder hold CAPRI's {BASE_FOLDER_YEAR} run "
                    f"(KNOWN_ISSUES K253; their counterparts of {int(year)} come with the year's other inputs):\n  "
                    f"{head}{more}")
        raise FileNotFoundError(msg)
