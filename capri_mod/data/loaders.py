"""
Data loaders for CAPRI-Python.

In production use, replace the `load_*` functions with readers
for your actual Eurostat / FADN / FAOSTAT / COMTRADE files.

Data sources to connect:
  - Eurostat NUTS-2 agricultural statistics (ef_ologaa, apro_cpsh1, etc.)
  - FADN (Farm Accountancy Data Network) — farm income, costs
  - FAOSTAT — global production, trade, prices
  - COMTRADE — bilateral trade flows
  - CAPRI own database (available from capri-model.org)
"""

import warnings
import numpy as np
import pandas as pd
from pathlib import Path
from typing import Dict, Optional

from capri_mod.data.definitions import (
    ALL_REGIONS, CROPS, ANIMALS, ALL_ACTIVITIES,
    MARKET_COMMODITIES, ALL_TRADE_REGIONS, NUTRIENTS,
    REGION_TO_COUNTRY, NUTS2_REGIONS, FEED_ITEMS,
)
from capri_mod.data import land_market_io as _land_market_io
from capri_mod.data import nested_tables as _nested_tables
from capri_mod.tableio import read_input
from capri_mod.data.inputs import year_dir as _year_dir, sim_year as _sim_year, sim_name as _sim_name





# ---------------------------------------------------------------------------
# INTERNAL HELPERS
# ---------------------------------------------------------------------------



# ---------------------------------------------------------------------------
# Data-file path resolver
# Supports the categorised layout (capri_data/<year>/<category>/file.csv) and,
# as a fallback, a flat layout (capri_data/file.csv). Cross-vintage files such
# as trade live in capri_data/codes/.
# ---------------------------------------------------------------------------
_FILE_CATEGORY = {
    "base_areas.csv": "supply", "yields.csv": "supply", "animal_numbers.csv": "supply",
    "cap_premium_activity.csv": "supply", "producer_prices_regional.csv": "supply",
    "livestock_output_coef.csv": "supply", "nutrients_regional.csv": "supply",
    "livestock_revenue_coef.csv": "supply", "livestock_product_value_coef.csv": "supply", "livestock_product_value_by_market_coef.csv": "supply", "livestock_output_by_product_coef.csv": "supply", "livestock_output_by_product_coef_{SIMY}.csv": "supply", "livestock_output_value_coef_{SIMY}.csv": "supply", "dairy_intensity.csv": "supply", "cattle_intensity.csv": "supply", "genetics_effects_{SIMY}.csv": "abatement/mitigation", "lownfeed_effects_{SIMY}.csv": "abatement/mitigation", "supplement_effects_{SIMY}.csv": "abatement/mitigation", "supplement_effects_members_{SIMY}.csv": "abatement/mitigation", "lownfeed_effects_members_{SIMY}.csv": "abatement/mitigation", "genetics_effects_members_{SIMY}.csv": "abatement/mitigation", "feed_byproducts.csv": "market", "sugar_processing_{SIMY}.csv": "market", "processing_yields_{SIMY}.csv": "market", "market_prod_grof_{SIMY}.csv": "market", "bilateral_flows_{BY}.csv": "market", "bilateral_flows_{SIMY}.csv": "market", "bilateral_regions_{BY}.csv": "market", "bilateral_regions_{SIMY}.csv": "market", "bilateral_trq_{BY}.csv": "market", "bilateral_trq_{SIMY}.csv": "market", "armington_rho.csv": "market", "world_market_baseline.csv": "market", "world_market_baseline_products.csv": "market", "histosol_{SIMY}.csv": "environment", "plant_protection_cost_{SIMY}.csv": "supply", "techn_mix_{SIMY}.csv": "supply", "pesticide_par_{SIMY}.csv": "supply", "pesticide_margins_{SIMY}.csv": "supply", "price_transmission_{SIMY}.csv": "supply", "onfarm_share_{SIMY}.csv": "supply", "plant_protection_capri_step_{SIMY}.csv": "supply", "input_coefs_{SIMY}.csv": "supply", "crop_inputs_{SIMY}.csv": "supply", "necr_{SIMY}.csv": "supply", "pmp_capri_{SIMY}_mix.csv": "supply", "cover_crops.csv": "supply", "winter_cover_share.csv": "supply", "livestock_cost_coef.csv": "supply", "livestock_input_cost.csv": "supply", "livestock_input_cost_{SIMY}.csv": "supply", "livestock_output_value_coef.csv": "supply", "livestock_premium_coef.csv": "supply", "capri_level_ratio.csv": "supply", "livestock_units.csv": "supply", "land_rents_{BY}.csv": "supply", "land_rents_{SIMY}.csv": "supply", "labour_coef.csv": "supply", "set_aside_split.csv": "supply",
    "livestock_feed_coef.csv": "feed",
    "eu_cake_feed_bas.csv": "market",
    "biofuel_feedstock_{BY}.csv": "market", "biofuel_use_share_{BY}.csv": "market", "biofuel_market_{BY}.csv": "market", "biofuel_feedstock_{SIMY}.csv": "market", "biofuel_use_share_{SIMY}.csv": "market", "biofuel_market_{SIMY}.csv": "market", "crushing_parameters_{BY}.csv": "market", "crushing_parameters_{SIMY}.csv": "market", "feed_bulks_eu.csv": "market", "feed_bulks_eu_share.csv": "market", "dairy_processing_{SIMY}.csv": "market",
    "dairy_hessian_{SIMY}.csv": "market", "dairy_eu_balance_{SIMY}.csv": "market", "dairy_eu_demand_elas_{SIMY}.csv": "market", "dairy_world_processing_{SIMY}.csv": "market", "dairy_world_hessian_{SIMY}.csv": "market", "dairy_world_demand_elas_{SIMY}.csv": "market", "dairy_world_baseline.csv": "market",
    "feed_demand_nonEU_{SIMY}.csv": "market", "feed_demand_nonEU_{SIMY}_elasticities.csv": "market",
    "feed_demand_nonEU_{SIMY}_capri_regions.csv": "market",
    "feed_ration_{BY}.csv": "feed",
    "fodder_balance_{BY}.csv": "feed", "fodder_balance_{BY}_use.csv": "feed",
    # read by supply_module.young_animal_table (capri_mod/data/nested_tables.py)
    "young_animals_{BY}.csv": "supply", "young_animals_{BY}_coef.csv": "supply",
    "young_animals_by_sex_{BY}.csv": "supply", "young_animals_by_sex_{BY}_coef.csv": "supply",
    "young_animals_{SIMY}.csv": "supply", "young_animals_{SIMY}_coef.csv": "supply",
    "young_animals_by_sex_{SIMY}.csv": "supply", "young_animals_by_sex_{SIMY}_coef.csv": "supply",
    "mineral_n_price.csv": "supply",       # located for validation; not loaded yet
    "manure_pool_costs.csv": "environment", "manure_pool_centres.csv": "environment",
    "land_market_{BY}.csv": "supply", "land_market_{SIMY}.csv": "supply",
    "land_market_{BY}_regions.csv": "supply", "land_market_{SIMY}_regions.csv": "supply",
    "nh3_factors_capri_{SIMY}.csv": "environment", "nh3_factors_capri_{SIMY}_regions.csv": "environment",
    "cap_ceilings_{SIMY}.csv": "policy", "premium_scheme_shares_{SIMY}.csv": "policy", "premium_output_shares_{SIMY}.csv": "policy",
    "n_deposition_regional_{SIMY}.csv": "environment",
    "manure_trade_{SIMY}.csv": "environment",
    "manure_housing_losses_{SIMY}.csv": "environment",
    "crop_residue_use_{SIMY}.csv": "environment",
    "manure_gas_shares_ref_{SIMY}.csv": "environment",
    "fertiliser_substitution_{SIMY}.csv": "environment",
    "livestock_manure_n_coef.csv": "environment", "livestock_manure_n_coef_{SIMY}.csv": "environment",
    "livestock_n_export_coef.csv": "environment",
    "livestock_n_export_coef_{SIMY}.csv": "environment",
    "livestock_ch4man_coef.csv": "environment", "livestock_ch4ent_coef.csv": "environment",
    "crop_co2_coef_{SIMY}.csv": "environment",
    # CAPRI's inner fertiliser distribution model and mineRedu (read by capri_mod.fert.inner_fert_dist)
    "fert_dist_priors_{SIMY}.csv": "environment", "fert_dist_crop_groups_{SIMY}.csv": "environment",
    # reference data: not loaded by the model, but registered so the
    # validator can resolve and shape-check it like any other input
    "capri_own_price_elasticities.csv": "supply",
    "organic_yield_gap.csv": "policy", "organic_yield_gap_regions.csv": "policy", "organic_yield_gap_groups.csv": "policy",
    "variable_costs.csv": "supply",
    "land_availability.csv": "supply", "supply_elasticities_regional.csv": "supply",
    "pmp_capri_{SIMY}.csv": "supply", "pmp_capri_{SIMY}_animals.csv": "supply",
    "pmp_recipe_{SIMY}.csv": "supply", "pmp_recipe_{SIMY}_animals.csv": "supply",
    "pmp_recipe_{BY}.csv": "supply", "pmp_recipe_{BY}_animals.csv": "supply",
    "pmp_capri_{SIMY}_animals_members.csv": "supply", "pmp_recipe_{SIMY}_animals_members.csv": "supply",
    "pmp_recipe_{BY}_animals_members.csv": "supply", "pmp_capri_{SIMY}_cattle_members.csv": "supply",
    "pmp_recipe_{SIMY}_cattle_members.csv": "supply", "pmp_recipe_{SIMY}_mix.csv": "supply",
    "land_market_{SIMY}_recipe.csv": "supply", "land_market_{SIMY}_recipe_regions.csv": "supply",
    "pmp_own_price_elasticities.csv": "supply",
    "producer_prices.csv": "market", "world_prices.csv": "market",
    "cap_payments.csv": "policy", "crop_premium.csv": "supply",
    "nutrient_coefs_regional.csv": "supply",
    "climate_zones.csv": "environment",
}
#: the files of capri_data/shared read under another name, {BY} the base year (K52f): none since 3 November 2026
#: (trade_flows.csv, shared/trade_flows_2017.csv, read by no code, removed when CAPRI's region lists became data)
_SHARED_FILES: dict = {}
#: the scenario data: the Green Deal group's data held once in its group folder, the 2030
#: reference's baseline surplus beside its trajectory (capri_data/scenarios/)
_SCENARIO_FILES = {"landscape_targets_ms.csv": "scenarios/greendeal_group",
                   "organic_targets_ms.csv": "scenarios/greendeal_group",
                   "organic_ngrp_class.csv": "scenarios/greendeal_group",
                   "greendeal_geo_to_ms.csv": "scenarios/greendeal_group",
                   "fert_partial_slack.csv": "scenarios/greendeal_group",
                   "mineral_redu_exemptions.csv": "scenarios/greendeal_group",
                   "mineral_redu_limcres.csv": "scenarios/greendeal_group",
                   "capri_baseline_surplus_{SIMY}.csv": "scenarios/capri_ref_{SIMY}"}

#: the base year of the load in progress (load_all_data sets it); None: the settings' run.base_year (K52f)
DEFAULT_BASE_YEAR = None


def _catalogue(table: dict, filename, base_year):
    """A catalogue's entry for a file name: the name's own, or the name's with the base year written {BY} or the run's
    simulation year {SIMY} (capri_mod.data.inputs.sim_year), "{SIMY}" in the entry replaced by that year."""
    from capri_mod.data.inputs import sim_year, sim_name
    sy = sim_year()
    for k in (filename, filename.replace(f"_{base_year}", "_{BY}"), filename.replace(f"_{sy}", "_{SIMY}")):
        if k in table:
            return sim_name(table[k], sy)
    return None


def _category(filename, base_year):
    """The file's folder: the map's entry for the name, or for the name with the base year written {BY} or the
    simulation year {SIMY}."""
    return _catalogue(_FILE_CATEGORY, filename, base_year)


def resolve_data_file(data_dir, filename, base_year=None):
    """Return the Path to a data file.

    Order tried: <data_dir>/codes/<file> for cross-vintage files, then
    <data_dir>/<base_year>/<category>/<file> (a file whose name carries another year, "_2030", in that year's folder,
    capri_mod.data.inputs.year_of_file), then a flat <data_dir>/<file>
    fallback. Returns the first existing path; otherwise the categorised path
    (so callers' .exists() checks behave sensibly).
    """
    if data_dir is None:
        return None
    data_dir = Path(data_dir)
    if base_year is None:
        from capri_mod.data.inputs import default_base_year
        base_year = DEFAULT_BASE_YEAR or default_base_year()
    base_year = str(base_year)

    _scen = _catalogue(_SCENARIO_FILES, filename, base_year)
    if _scen is not None:
        return data_dir / _scen / filename
    if filename in _SHARED_FILES:
        shared = data_dir / "codes" / _SHARED_FILES[filename].replace("{BY}", base_year)
        if shared.exists():
            return shared
        flat = data_dir / filename
        return flat if flat.exists() else shared

    cat = _category(filename, base_year)
    from capri_mod.data.inputs import year_dir, year_of_file
    yd = year_dir(data_dir, year_of_file(filename, base_year) or base_year, base_year)
    if cat:
        categorised = yd / cat / filename
        if categorised.exists():
            return categorised
    flat = data_dir / filename
    if flat.exists():
        return flat
    return (yd / cat / filename) if cat else flat


# ---------------------------------------------------------------------------
# SUPPLY MODULE DATA
# ---------------------------------------------------------------------------

def load_regional_base_areas(data_dir: Optional[Path] = None) -> pd.DataFrame:
    """
    Base crop areas by NUTS-2 region (1000 ha).

    Connect to: Eurostat apro_cpsh1 / ef_ologaa
    Returns: DataFrame [region × crop], values in 1000 ha
    """
    if data_dir and (resolve_data_file(data_dir, "base_areas.csv")).exists():
        return read_input(resolve_data_file(data_dir, "base_areas.csv"), index_col=0)
    raise FileNotFoundError(f"base_areas.csv not found under {data_dir}: the model runs on CAPRI's data only "
                            f"(the synthetic generator that stood here was removed with the rest of the synthetic data, October 2026)")


#: raw animal_numbers.csv uses CAPRI-style names; the model uses these (shared with
#: tools/build_*.py so the names cannot drift apart)
HERD_ALIASES = {
        # (suckler cows: CAPRI's SCOW is the model's own code since 27 November 2026; mapped to BCOW until then)
        "HEIF": "HFRS",   # heifers
        # sheep and goats: CAPRI's SHGM (milk) and SHGF (fattening), split from the census SHGO
        # (tools/build/build_shg_split.py)
        "POUL": "POUF",   # CAPRI's poultry herd -> poultry fattening (POUF; the model's BROI until 4 December 2026)
        # the herd table's PIGS = breeding sows (the model's SOWS, its PIGS until 4 December 2026) and PIGF =
        # fattening pigs (tools/build_pig_split.py); HENS the laying hens (the model's LAYS until then)
        "PIGS": "SOWS",
        # COWS is an aggregate kept aside.
}


def load_regional_animal_numbers(data_dir: Optional[Path] = None) -> pd.DataFrame:
    """The model's animals by region: CAPRI's activity levels (LEVL) of each animal's CAPRI activities, summed
    (animal_numbers.csv, tools/build/build_capri_base.py; codes/model_activities.csv), in CAPRI's units (1000 head of
    the activity; CAPRI's poultry unit for HENS and POUF); OANI CAPRI's index. Returns a DataFrame [region x animal]
    under the model's names (HERD_ALIASES)."""
    if data_dir and (resolve_data_file(data_dir, "animal_numbers.csv")).exists():
        df = read_input(resolve_data_file(data_dir, "animal_numbers.csv"), index_col=0)
        # CAPRI's herd data uses its own activity codes; the model's ANIMALS set
        # uses aggregate names. Without this map, HFRS/SHGP/PIGF/HENS/POUF (and BCOW, until
        # the model took CAPRI's SCOW) silently reindex to zero in the supply base -- the same silent-drop
        # family as the MAIZ/CORN and grassland bugs -- which left livestock
        # activity levels near-zero and made regional livestock scenarios produce
        # meaningless percentage swings.
        # module-level HERD_ALIASES (shared with the data builders)
        renamed = df.rename(columns=HERD_ALIASES)
        # if both a source and its alias target exist, prefer the aliased CAPRI
        # value only where the target column is absent or zero
        for src, tgt in HERD_ALIASES.items():
            if src in df.columns:
                if tgt not in renamed.columns:
                    renamed[tgt] = df[src]
                else:
                    renamed[tgt] = renamed[tgt].where(
                        renamed[tgt].fillna(0) > 0, df[src])
        return renamed
    raise FileNotFoundError(f"animal_numbers.csv not found under {data_dir}: the model runs on CAPRI's data only "
                            f"(the synthetic generator that stood here was removed with the rest of the synthetic data, October 2026)")



#: Grass dry-matter share: CAPRI's DRMA of GRAS (0.22 in every region; capri_data/2017/supply/grass_dm_content.csv,
#: tools/build/build_crop_economics_2017.py), read at load. CAPRI reports GRAS yield as FRESH MATTER; this model works in
#: dry-matter tonnes like every other crop. (It was 0.20; the grass price is built on the same basis, so revenue is
#: CAPRI's MREV either way.)
GRAS_DRY_MATTER_SHARE = None


#: The herd table holds CAPRI's activity levels in CAPRI's units (tools/build/build_capri_base.py, since 9 December
#: 2026), the poultry's as CAPRI's (its per-level coefficients are in the same unit). Until then the poultry's census
#: heads were taken as million and converted here to thousand (x 1000), the unit of the model's per-head tables.


def _grass_dm_share(data_dir=None):
    """CAPRI's dry-matter content of grass, from the data directory and base year of the load (K52f: a fixed
    capri_data/2017 path next to the package before)."""
    from capri_mod.data import inputs as _inputs
    f = (Path(data_dir) / (DEFAULT_BASE_YEAR or _inputs.default_base_year()) / "supply" / "grass_dm_content.csv"
         if data_dir else _inputs.current().path("grass_dm_content.csv", "supply"))
    return read_input(f, index_col=0)["drma"]


def _reconcile_grass_yield_units(yields: pd.DataFrame, data_dir=None) -> pd.DataFrame:
    """Put GRAS on the same dry-matter tonnage basis as every other crop.

    CAPRI reports grass yield as FRESH MATTER in kg/ha (~36,000) while every
    other crop is in t/ha. Converted here, ONCE, at load time.

    It is done here rather than in each consumer because the raw value has
    already caused the same defect FIVE times, in the nitrogen balance, the
    fertiliser module, the income module, the output (SUPBAL_'s production) and net revenues. Each
    was patched where it surfaced, which fixed the symptom and left the cause:
    every consumer of `yields` was converting independently, and any new
    consumer inherited the bug by default. The failures were severe — grass
    supplied 99.3% of total nitrogen uptake in one case and 99.9% of regional
    gross margin in another, in both cases silently.

    Converting at the source inverts that default: a new consumer now gets the
    right units without knowing this exists.
    """
    cols = [g for g in ("GRAE", "GRAI") if g in yields.columns]   # CAPRI's grassland activities (GRAS until 7 November 2026)
    if not cols:
        return yields
    out = yields.copy()
    # a fresh-matter figure is ~36,000 kg/ha; a dry-matter tonnage is single
    # digits, so the threshold distinguishes them without ambiguity and makes
    # the conversion idempotent if applied twice
    dm = None
    for g in cols:
        mask = out[g] > 100.0
        if mask.any():
            dm = _grass_dm_share(data_dir) if dm is None else dm
            share = dm.reindex(out.index[mask])
            if share.isna().any():
                # a region without its own dry matter share stops (until 8 December 2026 the regions' median stood in,
                # a stand-in no region used)
                raise ValueError(f"no grass dry matter share for {list(share[share.isna()].index)[:10]}")
            out.loc[mask, g] = out.loc[mask, g] / 1000.0 * share.values
    return out

def load_yields(data_dir: Optional[Path] = None) -> pd.DataFrame:
    """
    Crop yields (t/ha) and animal yields (CAPRI's YILD per model head / 1000: t of milk or meat per head) by region.
    """
    if data_dir and (resolve_data_file(data_dir, "yields.csv")).exists():
        raw = read_input(resolve_data_file(data_dir, "yields.csv"), index_col=0)
        # animal columns: CAPRI's YILD per model head / 1000 (tools/build/build_animal_yields.py)
        return _reconcile_grass_yield_units(raw, data_dir)
    raise FileNotFoundError(f"yields.csv not found under {data_dir}: the model runs on CAPRI's data only "
                            f"(the synthetic generator that stood here was removed with the rest of the synthetic data, October 2026)")


def load_regional_nutrients(data_dir=None):
    """
    CAPRI's fertiliser coefficients per region and model crop (DATA2 NITF / PHOF / POTF, kg/ha, level-weighted over
    the crop's CAPRI activities; tools/build/build_nutrient_coefs_regional.py), indexed by (region, activity) with
    N / P2O5 / K2O columns. Required: the national table that stood under it (nutrient_coefs.csv, no builder) was
    removed on 29 October 2026 (KNOWN_ISSUES K100).
    """
    p = resolve_data_file(data_dir, "nutrient_coefs_regional.csv") if data_dir else None
    if p is None or not p.exists():
        raise FileNotFoundError(f"nutrient_coefs_regional.csv not found under {data_dir}")
    return read_input(p).set_index(["region", "activity"])[["N", "P2O5", "K2O"]]


def load_cap_premium(data_dir=None):
    """CAPRI per-activity CAP premium (DATA2 PRME, EUR/ha or EUR/head; the crop columns the model-coded crop premiums of
    every region): 2017/supply/cap_premium_activity.csv (tools/build/build_model_premium_prices.py; until 31 October
    2026 joined here at run time from the CAPREG extract in capri_data/sources)."""
    from pathlib import Path
    if data_dir is None:
        return None
    p = resolve_data_file(data_dir, "cap_premium_activity.csv")
    if p is None or not Path(p).exists():
        # a missing input stops the run, naming it (until 31 October 2026 the run went on without the premiums)
        raise FileNotFoundError(f"input {p} is missing (tools/build/build_model_premium_prices.py writes it)")
    return read_input(p, index_col=0)


def load_regional_producer_prices(data_dir=None):
    """CAPRI regional producer prices (DATA2 item MPRI, EUR/t): 2017/supply/producer_prices_regional.csv
    (tools/build/build_model_premium_prices.py: CAPRI's columns, a missing regional
    price filled with the country's national price; until 31 October 2026 done here at run time from the CAPREG
    extracts in capri_data/sources).

    The national series that preceded CAPRI's regional prices was materially wrong for specialty crops (other
    vegetables at 30.8 EUR/t against CAPRI's 495.9, tobacco at 43.8 against 2574.7), which drove the long-standing
    validator warning about implausible losses on specialty crops."""
    import pandas as pd
    from pathlib import Path
    if data_dir is None:
        return pd.DataFrame()
    p = resolve_data_file(data_dir, "producer_prices_regional.csv")
    if p is None or not Path(p).exists():
        # a missing input stops the run, naming it (until 31 October 2026 the run went on with the EU-wide prices)
        raise FileNotFoundError(f"input {p} is missing (tools/build/build_model_premium_prices.py writes it)")
    return read_input(p, index_col=0)


def load_producer_prices(data_dir: Optional[Path] = None) -> pd.Series:
    """
    Producer prices (EUR/t) at baseline year.

    Connect to: Eurostat apri_ap_ina, FADN prices
    """
    if data_dir and (resolve_data_file(data_dir, "producer_prices.csv")).exists():
        return read_input(resolve_data_file(data_dir, "producer_prices.csv"),
                           index_col=0).squeeze()
    raise FileNotFoundError(f"producer_prices.csv not found under {data_dir}: the model runs on CAPRI's data only "
                            f"(the synthetic generator that stood here was removed with the rest of the synthetic data, October 2026)")


def load_variable_costs_regional(data_dir: Optional[Path] = None) -> Optional[pd.DataFrame]:
    """Full region x activity variable-cost matrix, or None if unavailable.

    The supply model uses this so that regional cost differences actually
    influence cropping decisions. `load_variable_costs` (below) returns the EU
    mean of the same file and is retained for callers that need a single
    representative cost vector (e.g. quick diagnostics, non-regional contexts).
    """
    if data_dir and (resolve_data_file(data_dir, "variable_costs.csv")).exists():
        df = read_input(resolve_data_file(data_dir, "variable_costs.csv"), index_col=0)
        if df.shape[0] > 50:          # region-level file
            # CAPRI's own regional input costs (TOIN), as they are. A cap at twice the EU median used to cut
            # permanent and horticultural crops' costs (other fruit in Austria 8,747 EUR/ha against CAPRI's
            # 27,000-37,000) while their revenue stayed CAPRI's, inflating their margins.
            return df
    return None


def load_variable_costs(data_dir: Optional[Path] = None) -> pd.Series:
    """
    Variable production costs (EUR/ha for crops, EUR/head for animals).

    Connect to: FADN SE costs, Eurostat ef_mpric
    """
    if data_dir and (resolve_data_file(data_dir, "variable_costs.csv")).exists():
        df = read_input(resolve_data_file(data_dir, "variable_costs.csv"), index_col=0)
        # If region-level (rows=NUTS-2), return EU mean per activity
        if df.shape[0] > 50:
            return df.mean()
        return df.squeeze()
    raise FileNotFoundError(f"variable_costs.csv not found under {data_dir}: the model runs on CAPRI's data only "
                            f"(the synthetic generator that stood here was removed with the rest of the synthetic data, October 2026)")


def load_land_availability(data_dir: Optional[Path] = None) -> pd.DataFrame:
    """
    Available agricultural land by type and region (1000 ha).

    Connect to: Eurostat ef_oluaa, LUCAS land use survey
    """
    if data_dir and (resolve_data_file(data_dir, "land_availability.csv")).exists():
        return read_input(resolve_data_file(data_dir, "land_availability.csv"), index_col=0)
    raise FileNotFoundError(f"land_availability.csv not found under {data_dir}: the model runs on CAPRI's data only "
                            f"(the synthetic generator that stood here was removed with the rest of the synthetic data, October 2026)")


def load_world_prices(data_dir: Optional[Path] = None) -> pd.Series:
    """
    World reference prices (EUR/t, CIF basis) for market module.

    Connect to: FAOSTAT prices, OECD-FAO Agricultural Outlook
    """
    if data_dir and (resolve_data_file(data_dir, "world_prices.csv")).exists():
        return read_input(resolve_data_file(data_dir, "world_prices.csv"),
                           index_col=0).squeeze()
    raise FileNotFoundError(f"world_prices.csv not found under {data_dir}: the model runs on CAPRI's data only "
                            f"(the synthetic generator that stood here was removed with the rest of the synthetic data, October 2026)")


# ---------------------------------------------------------------------------
# CAP POLICY DATA
# ---------------------------------------------------------------------------

def load_cap_payments(data_dir: Optional[Path] = None) -> pd.DataFrame:
    """
    CAP direct payment entitlements (EUR/ha) by region.

    Connect to: EU DG-AGRI IACS data, Eurostat agr_r_accts
    """
    if data_dir and (resolve_data_file(data_dir, "cap_payments.csv")).exists():
        return read_input(resolve_data_file(data_dir, "cap_payments.csv"), index_col=0)
    raise FileNotFoundError(f"cap_payments.csv not found under {data_dir}: the model runs on CAPRI's data only "
                            f"(the synthetic generator that stood here was removed with the rest of the synthetic data, October 2026)")


def _load_required_csv(data_dir, filename):
    """Load a region-indexed CSV the model needs; a missing file is an error (the model runs on CAPRI's data only)."""
    path = resolve_data_file(data_dir, filename) if data_dir else None
    if path is None or not path.exists():
        raise FileNotFoundError(f"{filename} not found under {data_dir}")
    return read_input(path, index_col=0)


def _load_optional_csv(data_dir, filename):
    """Load a region-indexed CSV if present, else None."""
    if not data_dir:
        return None
    path = resolve_data_file(data_dir, filename)
    if path is None or not path.exists():
        return None
    return read_input(path, index_col=0)

#: the columns of pesticide_par_2030.csv the supply model reads (CAPRI's p_pestPar items kept for the simulation,
#: itemsPestiKeep, supply/declare_sets_pesti.gms; uvag: DATA(r, "UVAG", pestoAgg, "Y"))
PESTICIDE_CELL_COLUMNS = ("appl_per_ha", "max_damage", "slop_lin", "slop_expo", "expon", "endogenous", "uvag")


def _pesticide_tables(t, m=None):
    """{region: {"cells": DataFrame (activity, item, technology) x PESTICIDE_CELL_COLUMNS, "no_damage_fac": {(activity,
    technology): NoDamageFac}, "no_damage_yld": {(activity, technology): NoDamageYld, EUR per ha in CAPRI's money}}} of
    pesticide_par_2030.csv and pesticide_margins_2030.csv (region-indexed); None without the first. The files hold
    CAPRI's activity codes (tools/build/build_pesticide_calibration_2030.py); the tables take the model's
    (definitions.CAPRI_TO_MODEL_ACTIVITY; CAPRI's own codes since 4 December 2026), as the regional model's activities."""
    if t is None:
        return None
    from capri_mod.data.definitions import CAPRI_TO_MODEL_ACTIVITY as _c2m
    t = t.reset_index()
    t["activity"] = t["activity"].map(lambda a: _c2m.get(a, a))
    if m is not None:
        m = m.reset_index()
        m["activity"] = m["activity"].map(lambda a: _c2m.get(a, a))
    ndy = {}
    if m is not None:
        for r, g in m.reset_index().groupby("region"):
            ndy[r] = {(a, tch): float(v) for a, tch, v in zip(g.activity, g.technology, g.no_damage_yld) if v > 0}
    out = {}
    for r, g in t.reset_index().groupby("region"):
        yl = g[g["item"] == "YILD"]
        cells = g[g["item"] != "YILD"].set_index(["activity", "item", "technology"])
        cells = cells[list(PESTICIDE_CELL_COLUMNS)].apply(pd.to_numeric, errors="coerce").fillna(0.0)
        ndf = {(a, tch): float(v) for a, tch, v in zip(yl.activity, yl.technology,
                                                       pd.to_numeric(yl.no_damage_fac, errors="coerce").fillna(0.0))}
        out[r] = {"cells": cells, "no_damage_fac": ndf, "no_damage_yld": ndy.get(r, {})}
    return out


def _input_cost_table(t):
    """{region: DataFrame animal x item} of a long table (region, animal, item, eur_head); None without the table."""
    if t is None:
        return None
    t = t.reset_index()
    return {r: g.pivot_table(index="animal", columns="item", values="eur_head", aggfunc="sum")
            for r, g in t.groupby("region")}


def _load_pmp_terms(d: Path, stem: str):
    """{region: {(act_i, act_j): g}} of a set of PMP terms in the model's form: the crops' matrix (<stem>.csv) and the
    animals' herd terms (<stem>_animals.csv, (animal, animal) entries). stem: pmp_capri_2030 (CAPRI's exported 2030
    terms) or pmp_recipe_<year> (capri-mod's own, CAPRI's recipe: tools/build/build_pmp_recipe.py). None without the crops'
    file."""
    f = d / f"{stem}.csv"
    if not f.exists():
        return None
    out = {r: {(a, b): float(v) for a, b, v in zip(g.act_i, g.act_j, g.g)} for r, g in read_input(f).groupby("region")}
    fa = d / f"{stem}_animals.csv"
    # the animals' herd terms grouped for the cattle member splits (HEIL/HEIH/HEIR, the calves per sex) when those are
    # on (RegionalSupplyModel.use_cattle_member_splits, on by default since 17 November 2026, K65;
    # tools/build/build_animal_pmp_capri_2030.py --splits)
    try:
        from capri_mod.supply.supply_module import RegionalSupplyModel as _RSM
        if getattr(_RSM, "use_cattle_member_splits", False) and (d / f"{stem}_animals_members.csv").exists():
            fa = d / f"{stem}_animals_members.csv"
    except ImportError:
        pass
    if fa.exists():
        for r, a, v in read_input(fa)[["region", "animal", "g"]].itertuples(index=False):
            out.setdefault(r, {})[(a, a)] = float(v)
    return out


def _load_cattle_member_pmp(f: Path):
    """{region: {model animal: {CAPRI activity: (q, level)}}} of pmp_capri_2030_cattle_members.csv, or None without
    the file."""
    if not f.exists():
        return None
    out: Dict[str, dict] = {}
    for r, a, m, q, lv in read_input(f)[["region", "animal", "member", "q", "level"]].itertuples(index=False):
        out.setdefault(str(r), {}).setdefault(str(a), {})[str(m)] = (float(q), float(lv))
    return out


def _only_run_units(data: dict) -> dict:
    """data without the regional units outside the run (definitions.in_run): rows of a table indexed by region (the
    index's first level) or with a region column, keys of a dict keyed by region, one level of nesting deep
    ({year: {region: ...}})."""
    from capri_mod.data.definitions import in_run
    from capri_mod.data import definitions as _D
    out_units = {r for r in _D.ALL_REGIONS if not in_run(r)}
    if not out_units:
        return data

    def strip(v, depth=0):
        if isinstance(v, (pd.DataFrame, pd.Series)):
            idx = v.index.get_level_values(0) if isinstance(v.index, pd.MultiIndex) else v.index
            drop = idx.isin(out_units)
            if isinstance(v, pd.DataFrame) and "region" in v.columns:      # a table with its region in a column
                drop = drop | v["region"].isin(out_units).to_numpy()
            return v.loc[~drop] if drop.any() else v
        if isinstance(v, dict):
            if any(k in out_units for k in v):
                return {k: x for k, x in v.items() if k not in out_units}
            if depth < 1:
                return {k: strip(x, depth + 1) for k, x in v.items()}
        return v
    return {k: strip(v) for k, v in data.items()}


def load_all_data(data_dir: Optional[Path] = None, validate: bool = False,
                  base_year: Optional[str] = None) -> dict:
    """Load all baseline datasets, returning a nested dict.

    base_year selects the capri_data/<base_year>/ folder in the categorised
    layout. If validate=True, run the data checks first (the declarations under
    capri_data/schema with their rules: capri_mod/data/validate_data.py, which needs
    DuckDB) and print their violations.

    By design this **fails loudly** when no real data directory is given, rather
    than silently generating synthetic data. A policy tool must run on real,
    validated inputs or not at all: a silent synthetic fallback produces
    plausible-looking but fabricated results, which is the most dangerous failure
    mode for a model whose output informs policy. The synthetic generators were
    removed with the synthetic data (October 2026): a missing file raises.
    """
    if data_dir is None:
        raise ValueError(
            "load_all_data requires a real data directory (e.g. "
            "data_dir='capri_data'). Refusing to run on synthetic data: a policy "
            "model must use validated inputs, not fabricated ones."
        )
    # Point the resolver at the requested base year for this load.
    global DEFAULT_BASE_YEAR
    if base_year is None:
        from capri_mod.data.inputs import default_base_year
        base_year = default_base_year()
    by = str(base_year)                     # the base year's folder and file names (KNOWN_ISSUES K52f)
    _sy = _sim_year()                       # the simulation year's (CAPRI's %SIMY%, projection.sim_year)
    _prev_year = DEFAULT_BASE_YEAR
    DEFAULT_BASE_YEAR = by
    print("Loading CAPRI baseline data...")
    if validate and data_dir is not None:
        # the data checks (until 31 October 2026 a separate validator against capri_data/MANIFEST.json, merged into
        # the declarations' checks): every violation printed; a missing DuckDB is said, not hidden
        from capri_mod.data import validate_data as _vd
        try:
            _found = _vd.validate(Path(data_dir).resolve().parent, verbose=False)
        except ImportError as _e:
            print(f"  [data check] not run: {_e} (DuckDB is in the dev extra)")
        else:
            print(f"  [data check] {len(_found)} violations")
            for _w, _k, _m in _found:
                print(f"    {_w} [{_k}] {_m}")
    data = {
        "areas":           load_regional_base_areas(data_dir),
        # CAPRI's labour per activity unit (LABT, LABF, LABP; hours per ha or model head; 2017 and _2030) and its two
        # set-aside activities VSET / FALL (shares, premiums, labour, the split's weight from CAPRI's PMP terms):
        # accounts after the solve (tools/build/build_labour_setaside.py)
        "labour_coef": _load_optional_csv(data_dir, "labour_coef.csv"),
        "set_aside_split": _load_optional_csv(data_dir, "set_aside_split.csv"),
        "animal_numbers":  load_regional_animal_numbers(data_dir),
        "yields":          load_yields(data_dir),
        "producer_prices": load_producer_prices(data_dir),
        "producer_prices_regional": load_regional_producer_prices(data_dir),
        "cap_premium": load_cap_premium(data_dir),
        # Mineral nitrogen applied per hectare, by region and crop, from
        # CAPRI's NMIN. Regional rates matter: German grassland gets 44 kg N/ha
        # of mineral nitrogen where the EU average is far lower, and a single
        # EU-wide table made high-fertiliser regions look unfertilised.
        # NOTE: distinct from "nutrients_regional" below, which holds CAPRI's
        # NITF (nutrient_coefs_regional.csv). NITF equals NRET, a nitrogen REQUIREMENT, not an application
        # rate; NMIN is the mineral nitrogen actually applied.
        # Market revenue per head (CAPRI MREV), by region and animal activity.
        "livestock_output_value_coef": _load_optional_csv(data_dir, "livestock_output_value_coef.csv"),
        "livestock_product_value_coef": _load_optional_csv(data_dir, "livestock_product_value_coef.csv"),
        # CAPRI's histosols: organic-soil shares, emission factors, fallowing (tools/build/build_histosol.py)
        "histosol": (lambda df: df.drop(columns=[c for c in ("capri_region",) if c in df.columns])
                     if df is not None else None)(_load_optional_csv(data_dir, _sim_name("histosol_{SIMY}.csv"))),   # the run's year (K253)
        # CAPRI's cattle activities inside the model's animals (tools/build/build_cattle_intensity.py): the low/high-intensity
        # fattening bulls and heifers (the port of CAPRI's bull and heifer splits, key = the animal), the replacement heifers ("HFRS:rep") and the
        # fattening / raising calves per sex ("CALV:male", "CALV:female"; 22 October 2026): {region: {key: Series}}
        "cattle_intensity": (lambda df: None if df is None else {
            r: {(row["animal"] if str(row.get("split", "int")) in ("int", "nan") else f"{row['animal']}:{row['split']}"):
                row.drop([c for c in row.index if c in ("animal", "capri_region", "split", "member_low", "member_high")
                          or str(c).startswith("q_source")]).astype(float)
                for _, row in grp.iterrows()}
            for r, grp in df.groupby(level=0)})(_load_optional_csv(data_dir, "cattle_intensity.csv")),
        # CAPRI's cattle genomics (envind/breeding.gms; tools/build/build_genetics_effects.py):
        # {region: {(animal, option): Series}}
        # CAPRI's sugar processing per member state (tools/build/build_sugar_processing.py): {ms: row}
        "sugar_processing": _load_optional_csv(data_dir, _sim_name("sugar_processing_{SIMY}.csv")),   # the run's year (K253)
        # per unit of the technology parameter (tech_param: ghgTechMYld / ghgTechFEff, scenario settings in
        # CAPRI); "genetics_effects" is filled at the run's settings (capri_mod/policy/endotech.py)
        "genetics_effects_unit": (lambda df: None if df is None else {
            r: {(row["animal"], row["option"]): pd.concat([
                    row.drop(["animal", "option", "tech_param"], errors="ignore").astype(float),
                    pd.Series({"tech_param": row["tech_param"]}, dtype=object) if "tech_param" in row.index
                    else pd.Series(dtype=object)])
                for _, row in grp.iterrows()}
            for r, grp in df.groupby(level=0)})(
            # CAPRI's breeding options and low-nitrogen feeding (envind/low_n_feed.gms; the port of CAPRI's feed options,
            # tools/build/build_lownfeed_effects.py) share one table: per-head effects on requirements and manure N
            # and the feed supplements linseed and nitrate (envind/line_nitr.gms; tools/build/build_supplement_effects.py)
            (lambda *ts: (lambda xs: pd.concat(xs) if xs else None)([t for t in ts if t is not None]))(
                _load_optional_csv(data_dir, _sim_name("genetics_effects_{SIMY}.csv")),     # the run's year (K253)
                _load_optional_csv(data_dir, _sim_name("lownfeed_effects_{SIMY}.csv")),
                _load_optional_csv(data_dir, _sim_name("supplement_effects_{SIMY}.csv")))),
        # the feed supplements, the low-N feed and genet_eff per CAPRI activity of the model animal (register DEP-53;
        # tools/build/build_supplement_effects.py, build_lownfeed_effects.py, build_genetics_effects.py): {region:
        # {(animal, option): {member: Series per unit of tech_param}}}; the low-N feed's and genet_eff's rows without
        # the supplements' columns (ch4ent_rel, shr_of_dm, dm_intake, param_switch: NaN, read as 0)
        "supplement_members_unit": (lambda df: None if df is None else {
            r: {k: {row["member"]: pd.concat([
                        row.drop(["animal", "option", "member", "tech_param"], errors="ignore").astype(float),
                        pd.Series({"tech_param": row["tech_param"]}, dtype=object)])
                    for _, row in g2.iterrows()}
                for k, g2 in grp.groupby(["animal", "option"])}
            for r, grp in df.groupby(level=0)})(
            (lambda *ts: (lambda xs: pd.concat(xs) if xs else None)([t for t in ts if t is not None]))(
                _load_optional_csv(data_dir, _sim_name("supplement_effects_members_{SIMY}.csv")),   # the run's year (K253)
                _load_optional_csv(data_dir, _sim_name("lownfeed_effects_members_{SIMY}.csv")),
                _load_optional_csv(data_dir, _sim_name("genetics_effects_members_{SIMY}.csv")))),
        # CAPRI's two dairy activities, DCOL and DCOH (tools/build/build_dairy_intensity.py)
        "dairy_intensity": (lambda df: df.drop(columns=[c for c in df.columns if c == "capri_region" or c.startswith("q_source")])
                            if df is not None else None)(_load_optional_csv(data_dir, "dairy_intensity.csv")),
        # CAPRI's winter cover (catch) crops and winter cover shares (tools/build/build_cover_crops.py)
        "cover_crops": (lambda df: df.drop(columns=[c for c in ("capri_region", "cost_source") if c in df.columns])
                        if df is not None else None)(_load_optional_csv(data_dir, "cover_crops.csv")),
        "winter_cover_share": (lambda df: {r: g.set_index("crop")[["share", "share0"]]
                                           for r, g in df.reset_index().groupby("region")} if df is not None else None)(
            _load_optional_csv(data_dir, "winter_cover_share.csv")),
        # CAPRI's plant-protection, other-input, fertiliser and fuel costs per ha by region and crop, and the
        # animals' other inputs as a share of their input cost (tools/build/build_plant_protection_cost.py): what
        # the pesticide and organic instruments shock; the run's year (K253: the yield-dependent parts carry CAPRI's yield
        # growth since 2017, 1 at the base year)
        "plant_protection_cost": (lambda df: {r: g.set_index("activity")[[c for c in (
                                                  "plap_eur_ha", "inpo_eur_ha", "fert_eur_ha", "eful_eur_ha",
                                                  "eful_inpo_eur_ha", "yd_rest_eur_ha", "yd_plap_eur_ha",
                                                  "yd_inpo_eur_ha", "yield_growth", "inpo_toin_share")
                                                  if c in g.columns]]
                                              for r, g in df.reset_index().groupby("region")} if df is not None else None)(
            _load_optional_csv(data_dir, _sim_name("plant_protection_cost_{SIMY}.csv"))),
        # CAPRI's crop technologies T1/T2 (docs/dev/CROP_TECHNOLOGY_MIX_COLUMNS.md): per region and crop with both, the
        # T1 - T2 differences (tools/build/build_techn_mix_2030.py) and CAPRI's 2030 technology block in the mix
        # columns' variables (build_pmp_capri_2030.py): {region: DataFrame by activity}
        "techn_mix": (lambda tm, pm: {r: g.set_index("activity").drop(columns=["capri_region"])
                                      for r, g in tm.reset_index().merge(
                                          pm.reset_index().drop(columns=["capri_region", "x"]),
                                          on=["region", "activity"], how="inner", validate="one_to_one").groupby("region")}
                      if tm is not None and pm is not None else None)(
            _load_optional_csv(data_dir, _sim_name("techn_mix_{SIMY}.csv")),
            _load_optional_csv(data_dir, _sim_name("pmp_capri_{SIMY}_mix.csv"))),
        # the same with the recipe's technology block (pmp_recipe_<SIMY>_mix.csv, build_pmp_capri_2030.py --techn
        # recipe_<SIMY>_quad_techn.parquet; supply.pmp_source "recipe", the PMP switch, 9 December 2026)
        "techn_mix_recipe": (lambda tm, pm: {r: g.set_index("activity").drop(columns=["capri_region"])
                                             for r, g in tm.reset_index().merge(
                                                 pm.reset_index().drop(columns=["capri_region", "x"]),
                                                 on=["region", "activity"], how="inner", validate="one_to_one").groupby("region")}
                             if tm is not None and pm is not None else None)(
            _load_optional_csv(data_dir, _sim_name("techn_mix_{SIMY}.csv")),
            _load_optional_csv(data_dir, _sim_name("pmp_recipe_{SIMY}_mix.csv"))),
        # CAPRI's pesticide module (supply/cal_pesti.gms, its agg5 stage; tools/build/build_pesticide_calibration_2030.py):
        # per region the calibrated cells (crop, aggregate, technology: application per ha, maximum damage, the damage
        # function's terms, endogenous, the aggregate's unit value) and NoDamageFac per crop and technology (item YILD)
        "pesticides": _pesticide_tables(_load_optional_csv(data_dir, _sim_name("pesticide_par_{SIMY}.csv")),
                                        _load_optional_csv(data_dir, _sim_name("pesticide_margins_{SIMY}.csv"))),
        # CAPRI's transmission of the market prices to the outputs' unit values (arm/set_prices.gms: the absolute change;
        # tools/build/build_price_transmission_2030.py, K169): {member state: {(activity, commodity): factor}}
        "price_transmission": (lambda t: {ms: {(r.activity, r.commodity): float(r.factor) for r in g.itertuples()}
                                          for ms, g in t.reset_index().groupby("ms")} if t is not None else None)(
            _load_optional_csv(data_dir, _sim_name("price_transmission_{SIMY}.csv"))),
        # CAPRI's on-farm share of each output per member state at the run's year, p_onFarmShare (supply/pmp.gms l. 41-49;
        # tools/build/build_onfarm_share.py; KNOWN_ISSUES K265): {member state: {CAPRI output: share}}; required, as the
        # supply's net put takes it on every output (SUPBAL_)
        "onfarm_share": (lambda t: {ms: dict(zip(g["product"].astype(str), g.onfarm_share.astype(float)))
                                    for ms, g in t.reset_index().groupby("ms")})(
            _load_required_csv(data_dir, _sim_name("onfarm_share_{SIMY}.csv"))) if data_dir else None,
        # CAPRI's two valuations of each crop's plant protection at its 2030 reference, its PLAP coefficient at the member
        # state's UVAP(PLAP) (p_linObjeCont) and the pesticide module's Plantp_cost, and the T1 - T2 cost of the
        # module's aggregates at its calibration (K260; tools/build/build_plant_protection_capri_step_2030.py; the
        # comparison switches supply.greendeal_plap_crop_level_capri_step and supply.greendeal_plap_mix_capri_step,
        # DEP-51): {region: DataFrame by activity}
        "plant_protection_capri_step": (lambda t: {r: g.set_index("activity")[
            [c_ for c_ in ("plap_uvap_eur_ha", "plantp_cost_eur_ha", "plantp_cost_t1_t2_eur_ha") if c_ in g.columns]]
                                                   for r, g in t.reset_index().groupby("region")} if t is not None else None)(
            _load_optional_csv(data_dir, _sim_name("plant_protection_capri_step_{SIMY}.csv"))),
        # CAPRI's simulation-year input coefficients of 2030 that its Green Deal input changes and yield updates act on
        # (capmod/define_inputs.gms: DATA(BAS) x (1 - f + f G), before TF_I; the crops' at the member state's
        # UVAP(2030), the animals' INPO yield factor; tools/build/build_input_coefs_2030.py, register DEP-21):
        # {region: DataFrame by activity}
        "input_coefs_y": (lambda t: {r: g.set_index("activity").drop(columns=["levl_capri"])
                                        for r, g in t.reset_index().groupby("region")} if t is not None else None)(
            _load_optional_csv(data_dir, _sim_name("input_coefs_{SIMY}.csv"))),
        # the crops' yield-dependent inputs of 2030 item by item (input_coefs_2030.csv's iy_uvag_eur_ha by item, CAPRI's
        # 2030 money, before TF_I; the EAA's inputs, income I2): {region: DataFrame activity x item, EUR per ha}
        "crop_inputs_y": (lambda t: {r: g.pivot(index="activity", columns="item", values="eur_ha")
                                        for r, g in t.reset_index().groupby("region")} if t is not None else None)(
            _load_optional_csv(data_dir, _sim_name("crop_inputs_{SIMY}.csv"))),
        # CAPRI's new energy crops at the simulation year, per regional unit: level (1000 ha) and yield (OCRO / 1000)
        # (tools/build/build_necr_2030.py; projection_module.DATA_NECR_Y): DataFrame by region
        "necr_y": _load_optional_csv(data_dir, _sim_name("necr_{SIMY}.csv")),
        # the same by product, columns 'ACT.MARKET' (EUR per head): what each market price moves
        "livestock_product_value_by_market_coef": _load_optional_csv(
            data_dir, "livestock_product_value_by_market_coef.csv"),
        # livestock output by CAPRI final product, 'ACT.PRODUCT' (kt per 1000 head; CAPRI capreg DATA2's products per
        # head, tools/build/build_livestock_output_coef.py and build_livestock_products.py): SUPBAL_'s output per
        # product (SupplyResult.production); an animal without them has its output NaN, not level x YILD
        "livestock_output_by_product_coef": _load_optional_csv(data_dir, "livestock_output_by_product_coef.csv"),
        # CAPRI's 2030 final-product output per model head, the same layout: CAPRI's 2030 production over the model's
        # 2030 base heads (tools/build/build_livestock_output_2030.py, register DEP-13 step 2), for the 2030 market year
        "livestock_output_by_product_coef_y": _load_optional_csv(
            data_dir, _sim_name("livestock_output_by_product_coef_{SIMY}.csv")),
        # CAPRI's output value TOOU per unit of level of the simulation year, the activities' level-weighted mean, in
        # CAPRI's money of the year (tools/build/build_livestock_output_value_2030.py; KNOWN_ISSUES K273)
        "livestock_output_value_coef_y": _load_optional_csv(
            data_dir, _sim_name("livestock_output_value_coef_{SIMY}.csv")),
        "livestock_premium_coef": _load_optional_csv(data_dir, "livestock_premium_coef.csv"),
        # model herd units per unit of CAPRI's LEVL (tools/build/build_capri_level_ratio.py): CAPRI's activity bounds in model units
        "capri_level_ratio": _load_optional_csv(data_dir, "capri_level_ratio.csv"),
        # CAPRI's livestock units per model head (LEVW / LEVL / capri_level_ratio; tools/build/build_livestock_units.py):
        # weights of the reported adoption shares (reporting only)
        "livestock_units": _load_optional_csv(data_dir, "livestock_units.csv"),
        "livestock_cost_coef": _load_optional_csv(data_dir, "livestock_cost_coef.csv"),
        # the animals' input costs per model head in CAPRI's objective form (tools/build/build_livestock_input_cost.py,
        # register DEP-13 step 3): {region: DataFrame animal x item, EUR per head}. 2017: each input of IobjCont at the
        # member state's UVAP (-p_linObjeCont), YOUNG and FEED at the region's UVAG (TOIN's parts); 2030: the inputs at
        # CAPRI's 2030 start, before TF_I, in CAPRI's 2030 money
        "livestock_input_cost": _input_cost_table(_load_optional_csv(data_dir, "livestock_input_cost.csv")),
        "livestock_input_cost_y": _input_cost_table(_load_optional_csv(data_dir, _sim_name("livestock_input_cost_{SIMY}.csv"))),
        "livestock_revenue_coef": _load_optional_csv(
            data_dir, "livestock_revenue_coef.csv"),
        # CAPRI land market (docs/LAND_USE_FLEXIBILITY.md)
        "land_market": _land_market_io.read(Path(data_dir) / by / "supply" / f"land_market_{by}"),
        # CAPRI's land market at its 2030 baseline calibration (tools/build/build_land_market.py --year 2030: 2030 land-type levels
        # and p_pmpQuadLandTypes of pmppar_21730); used with SupplyModule.pmp_source "capri" at the simulation year's market year
        "land_market_y": _land_market_io.read(_year_dir(data_dir, _sy, by) / "supply" / _sim_name("land_market_{SIMY}")),
        # the same with capri-mod's own land-type terms (tools/build/build_land_market.py --year 2030 --terms recipe: the
        # port of CAPRI's land supply estimation solved to its optimum); used with supply.land_terms "recipe"
        "land_market_y_recipe": _land_market_io.read(_year_dir(data_dir, _sy, by) / "supply"
                                                     / _sim_name("land_market_{SIMY}_recipe")),
        # CAPRI's land rents at its calibration points, 2030 and 2017 (tools/build/build_land_rents.py --year;
        # docs/dev/LAND_RENT_CALIBRATION_PLAN.md): {year: {region: {land type: EUR/ha}}}
        "land_rents": {y: (lambda p: {r: {t: float(v) for t, v in (("ARAC", row["rent_arac"]), ("FRUN", row["rent_frun"]),
                                                                   ("GRAS", row["rent_gras"])) if v == v}
                                      for r, row in read_input(p, index_col=0).iterrows()} if p.exists() else None)(
            _year_dir(data_dir, y, by) / "supply" / f"land_rents_{y}.csv") for y in (int(by), _sy)},
        # CAPRI's PMP matrix of the crops at its 2030 baseline calibration, per model region (tools/build/build_pmp_capri_2030.py,
        # KNOWN_ISSUES K61): {region: {(act_i, act_j): g}}, g in EUR/ha per 100% change of the levels
        # and of the animals' herds (tools/build/build_animal_pmp_capri_2030.py, pmp_capri_2030_animals.csv: diagonal only)
        "pmp_capri_y": _load_pmp_terms(_year_dir(data_dir, _sy, by) / "supply", _sim_name("pmp_capri_{SIMY}")),
        # CAPRI's 2030 PMP terms of its cattle activities and their 2030 levels (tools/build/
        # build_cattle_member_pmp_2030.py), for the cattle members' QUADRA_ in CAPRI's form (livestock.py,
        # supply.cattle_member_pmp): {region: {model animal: {CAPRI activity: (q, level)}}}
        "pmp_capri_cattle_members_y": _load_cattle_member_pmp(
            _year_dir(data_dir, _sy, by) / "supply" / _sim_name("pmp_capri_{SIMY}_cattle_members.csv")),
        # capri-mod's own terms with CAPRI's recipe (tools/build/build_pmp_recipe.py; SupplyModule.pmp_source "recipe")
        "pmp_recipe": {y: _load_pmp_terms(_year_dir(data_dir, y, by) / "supply", f"pmp_recipe_{y}") for y in (int(by), _sy)},
        # the recipe's terms of the cattle activities at the simulation year, CAPRI's form as pmp_capri_cattle_members_y
        # (build_cattle_member_pmp_2030.py --techn recipe_<SIMY>_quad_techn.parquet; the PMP switch, 9 December 2026)
        "pmp_recipe_cattle_members_y": _load_cattle_member_pmp(
            _year_dir(data_dir, _sy, by) / "supply" / _sim_name("pmp_recipe_{SIMY}_cattle_members.csv")),
        # Regional fodder balances (docs/FODDER_BALANCE.md)
        "fodder_balance": _nested_tables.read_fodder_balances(Path(data_dir) / by / "feed" / f"fodder_balance_{by}.csv"),
        # Feed per head (t): CAPRI 2017 regional FCER/FPRO/FENE totals / herds; required: the animals without a
        # ration in the supply models cost their feed with it (the national fallback table was removed, K99)
        "livestock_feed_coef": _load_required_csv(
            data_dir, "livestock_feed_coef.csv"),
        # CAPRI's FADN-based organic yield gaps by macro-region and product
        # group (JRC Seville, SUPREMA project), used by the organic instrument.
        "organic_yield_gap": _load_optional_csv(
            data_dir, "organic_yield_gap.csv"),
        # CAPRI's maps to the yield gaps' macro-regions and product groups (inputs/load_organic_yieldgap.gms)
        "organic_yield_gap_regions": (lambda df: None if df is None else df["peseta_region"].astype(str).to_dict())(
            _load_optional_csv(data_dir, "organic_yield_gap_regions.csv")),
        "organic_yield_gap_groups": (lambda df: None if df is None else df["group"].astype(str).to_dict())(
            _load_optional_csv(data_dir, "organic_yield_gap_groups.csv")),
        # CAPRI's low- and high-intensity dairy yields (DCOL / DCOH), the
        # bounds of the livestock intensity margin.
        # CAPRI's Green Deal targets by member state, from
        # gams/pol_input/greendeal/{landscape,organic}_targets.gdx: the extra
        # landscape land in points of UAA, and the organic conversion in points
        # of arable, grassland and permanent-crop area.
        # CAPRI's own baseline N surplus per ha (2030 reference) - the input to
        # its tiered nitrogen target (pol_input/greendeal/surptot.gms)
        "capri_baseline_surplus": _load_optional_csv(data_dir, _sim_name("capri_baseline_surplus_{SIMY}.csv")),
        # atmospheric N deposition per region, CAPRI's (EMEP-based) of the run's year (K253)
        "n_deposition_regional": _load_optional_csv(data_dir, _sim_name("n_deposition_regional_{SIMY}.csv")),
        # manure N trade between regions, CAPRI 2030 reference (MTRADE/EXCRET)
        "manure_trade": _load_optional_csv(data_dir, _sim_name("manure_trade_{SIMY}.csv")),
        # manure N lost in housing and storage per kg excreted, by region and animal, CAPRI 2030 reference
        # ((GASANI + RUNANI) / MANN; fertDistExcr_ distributes what is left; tools/build/build_manure_losses.py)
        "manure_housing_losses": _load_optional_csv(data_dir, _sim_name("manure_housing_losses_{SIMY}.csv")),
        # CAPRI's shares of the crop residues burned, used for fuel and fed, per member state (N2OREGIO; the residues'
        # N2O x (1 - CRBU - CRFU - CRFE); tools/build/build_crop_residue_use_2030.py)
        "crop_residue_use": _load_optional_csv(data_dir, _sim_name("crop_residue_use_{SIMY}.csv")),
        # CAPRI's 2030 reference's manure N losses by gas and stage per kg excreted, by region and animal (the
        # baseline's manure gases, environment.manure_loss_base "capri"; tools/build/build_manure_gas_shares_ref_2030.py)
        "manure_gas_shares_ref": _load_optional_csv(data_dir, _sim_name("manure_gas_shares_ref_{SIMY}.csv")),
        # manure availability and mineral efficiency per region (CAPRI allocation)
        "fertiliser_substitution": _load_optional_csv(data_dir, _sim_name("fertiliser_substitution_{SIMY}.csv")),
        # manure N per head: CAPRI 2017 regional totals / this model's herds
        "livestock_manure_n_coef": _load_optional_csv(data_dir, "livestock_manure_n_coef.csv"),
        # CAPRI's N exported in animal products per model head (CRPR_EXPT, tools/build/build_livestock_n_export_coef.py)
        "livestock_n_export_coef": _load_optional_csv(data_dir, "livestock_n_export_coef.csv"),
        # CAPRI's 2030 N in products per model head: calc_nexport.gms on its 2030 items, as its simulation recomputes it
        # (tools/build/build_livestock_n_export_2030.py, KNOWN_ISSUES K202), for the 2030 market year
        "livestock_n_export_coef_y": _load_optional_csv(data_dir, _sim_name("livestock_n_export_coef_{SIMY}.csv")),
        # CAPRI's manure and enteric CH4 per head, CO2 from liming and urea (tools/build/build_ghg_coefs_2017.py)
        "livestock_ch4man_coef": _load_optional_csv(data_dir, "livestock_ch4man_coef.csv"),
        "livestock_ch4ent_coef": _load_optional_csv(data_dir, "livestock_ch4ent_coef.csv"),
        "crop_co2_coef": _load_optional_csv(data_dir, _sim_name("crop_co2_coef_{SIMY}.csv")),   # the run's year (K275)
        "landscape_targets_ms": _load_optional_csv(
            data_dir, "landscape_targets_ms.csv"),
        "organic_targets_ms": _load_optional_csv(
            data_dir, "organic_targets_ms.csv"),
        # CAPRI's maps from the targets' Eurostat codes to its member states (geo_to_ms_landscape, geo_to_ms;
        # tools/build/build_greendeal_targets.py)
        "greendeal_geo_to_ms": _load_optional_csv(
            data_dir, "greendeal_geo_to_ms.csv"),
        # the class of CAPRI's organic targets each fertiliser crop group takes (load_organic_targets.gms
        # crops_to_ngrp; tools/build/build_greendeal_targets.py)
        "organic_ngrp_class": _load_optional_csv(
            data_dir, "organic_ngrp_class.csv"),
        # CAPRI's Green Deal group: the regions (and listed region x group pairs) with the slack on the fertiliser
        # priors' partial derivative (set_fert_priors.gms; tools/build/build_fert_partial_slack.py)
        "fert_partial_slack": (lambda df: None if df is None else {
            r: sorted({"" if g != g else str(g) for g in grp.ngrp}) for r, grp in df.groupby(level=0)})(
            _load_optional_csv(data_dir, "fert_partial_slack.csv")),
        # MITERRA housing days (HD) and share of the grazing time spent in the stable (Et, %) of dairy cows per member
        # state (CAPRI p_rcEmissions(RU,"DAICOW_L",...), abatement/ammonia/RCEmissions.csv): the activity term of the
        # dairy cow's energy requirement (envind/breeding.gms l. 188-191)
        "dairy_grazing_days": (lambda p: (lambda t: t[t.animal_mitt == "DAICOW_L"].pivot(
            index="region", columns="item", values="value"))(read_input(p)) if p is not None and p.exists() else None)(
            Path(data_dir) / by / "abatement" / "ammonia" / "RCEmissions.csv" if data_dir else None),
        # CAPRI's 2030 CAP budgets per premium scheme (CEILVAL, Mio EUR, CAPRI regions) and the split of each model
        # activity's premium over the schemes (PRME by scheme / DPTOTAL); tools/build/build_cap_ceilings_2030.py
        "cap_ceilings_y": _load_optional_csv(data_dir, _sim_name("cap_ceilings_{SIMY}.csv")),
        "premium_scheme_shares_y": (lambda p: read_input(p) if p is not None and p.exists() else None)(
            resolve_data_file(data_dir, _sim_name("premium_scheme_shares_{SIMY}.csv"))),
        # the same by the main outputs of each activity's CAPRI members (PACT_TO_Y), for the premium outlays per product
        # (capri_mod/income/feoga.py, income I4)
        "premium_output_shares_y": (lambda p: read_input(p) if p is not None and p.exists() else None)(
            resolve_data_file(data_dir, _sim_name("premium_output_shares_{SIMY}.csv"))),
        "mineral_n_regional": _load_optional_csv(
            data_dir, "nutrients_regional.csv"),
        "nutrients_regional": load_regional_nutrients(data_dir),
        "variable_costs":  load_variable_costs(data_dir),
        "variable_costs_regional": load_variable_costs_regional(data_dir),
        "land":            load_land_availability(data_dir),
        "world_prices":    load_world_prices(data_dir),
        "cap_payments":    load_cap_payments(data_dir),
    }
    # the run's supply-model countries only (CAPRI's per-country switches, the setting run.supply_countries_outside_eu):
    # the units of the countries outside the EU that are not selected are not loaded, as CAPRI does not load a country
    # switched off. regional_units.csv lists all 250 of CAPRI's units since 4 November 2026; without this the model's
    # tables would carry the UK's, Turkey's and the Western Balkans' units in every run (docs/dev/SUPPLY_NONEU_DESIGN.md)
    data = _only_run_units(data)
    # cattle genomics at CAPRI star 3.0's default technology settings; CapriModel.run re-scales it to the
    # run's settings (scenario configuration, shared by reference and policy run)
    from capri_mod.policy.endotech import STAR3_DEFAULTS, scale_genetics, scale_supplement_members
    data["genetics_effects"] = scale_genetics(data.get("genetics_effects_unit"), STAR3_DEFAULTS)
    data["supplement_members"] = scale_supplement_members(data.get("supplement_members_unit"), STAR3_DEFAULTS)
    print(f"  Loaded data for {len(data['areas'])} regions, "
          f"{len(data['areas'].columns)} crop activities.")
    DEFAULT_BASE_YEAR = _prev_year   # restore module default
    return data


def load_regional_supply_elasticities(data_dir: Optional[Path] = None) -> pd.DataFrame:
    """
    Region-specific own-price supply elasticities from CAPRI PELA matrix.
    Source: estnlp/results.gdx PELA (522,985 econometric estimates).
    Returns DataFrame [region × activity]; NaN where not estimated.
    """
    if data_dir is None:
        data_dir = Path(__file__).parent.parent.parent / 'capri_data'
    f = resolve_data_file(data_dir, "supply_elasticities_regional.csv")
    if f.exists():
        return read_input(f, index_col=0)
    return pd.DataFrame()


