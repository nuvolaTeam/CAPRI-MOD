"""The market's data adapter: the only code of the market package that reads files (docs/dev/ARCHITECTURE_REFACTOR.md,
layer "data adapters").

Every input of the market blocks is named here with its location in the data directory:
    <data_dir>/<base_year>/market/<file>   the market's inputs of the base year
    <data_dir>/codes/<file>                 cross-vintage mappings (CAPRI's sets; capri_data/shared until 10 November 2026)
    <data_dir>/sources/<sub>/<file>         CAPRI exports used as inputs (to be moved to market/, see below)
The data directory and base year are the model's (CAPRIModel(data_dir, base_year)); before 24 October 2026 the blocks
read a fixed capri_data/2017 path next to the package, so another data directory or base year was ignored.

A required file that is missing raises FileNotFoundError naming the file and the builder that writes it. Optional
inputs are marked as such where they are read.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

import pandas as pd
from capri_mod.tableio import read_input

REPO_DATA = Path(__file__).resolve().parents[2] / "capri_data"

#: the builder of each input (tools/build), for the error message of a missing file
BUILDERS = {
    "bilateral_flows_{year}{sfx}.csv": "build_bilateral_market.py",
    "bilateral_regions_{year}{sfx}.csv": "build_bilateral_market.py",
    "armington_rho.csv": "build_bilateral_market.py",
    "biofuel_feedstock_{year}.csv": "build_biofuel_market.py",
    "biofuel_use_share_{year}.csv": "build_biofuel_market.py",
    "biofuel_market_{year}.csv": "build_biofuel_market.py",
    "dairy_processing_{SIMY}.csv": "build_dairy_processing.py",
    "dairy_hessian_{SIMY}.csv": "build_dairy_processing.py",
    "dairy_eu_balance_{SIMY}.csv": "build_dairy_processing.py",
    "dairy_eu_demand_elas_{SIMY}.csv": "build_dairy_processing.py",
    "dairy_world_processing_{SIMY}.csv": "build_dairy_world_blocks.py",
    "dairy_world_hessian_{SIMY}.csv": "build_dairy_world_blocks.py",
    "dairy_world_demand_elas_{SIMY}.csv": "build_dairy_world_blocks.py",
    "gl_demand_goods_{SIMY}.csv": "build_gl_demand.py",
    "gl_demand_b_{SIMY}.csv": "build_gl_demand.py",
    "gl_demand_regions_{SIMY}.csv": "build_gl_demand.py",
    "gl_demand_goods_{SIMY}_recipe.csv": "build_gl_demand.py --terms recipe",
    "gl_demand_b_{SIMY}_recipe.csv": "build_gl_demand.py --terms recipe",
    "gl_demand_regions_{SIMY}_recipe.csv": "build_gl_demand.py --terms recipe",
    "feed_bulks_eu_{SIMY}.csv": "build_feed_bulks.py",
    "feed_bulks_eu_share_{SIMY}.csv": "build_feed_bulks.py",
    "feed_bulks_grof_{SIMY}.csv": "build_feed_bulk_grof.py",
    "feed_byproducts_{SIMY}.csv": "build_feed_byproducts.py",
    "feed_demand_nonEU_{SIMY}.csv": "build_feed_demand_nonEU.py",
    "feed_demand_nonEU_{SIMY}_elasticities.csv": "build_feed_demand_nonEU.py",
    "feed_demand_nonEU_{SIMY}_capri_regions.csv": "build_feed_demand_nonEU.py",
    "world_market_baseline.csv": "build_world_market_baseline.py",
    "world_market_baseline_products.csv": "build_world_market_baseline.py",
    "dairy_world_baseline.csv": "build_dairy_world_markets.py",
    "processing_nq_hessian_{SIMY}.csv": "build_processing_nq.py",
    "processing_nq_base_{SIMY}.csv": "build_processing_nq.py",
    "welfare_base_{SIMY}.csv": "build_welfare_base.py",
    "eu_market_supply_nq_{SIMY}.csv": "build_eu_market_supply_nq.py",
    "noneu_market_supply_nq_{SIMY}.csv": "build_noneu_market_supply_nq.py",
    "noneu_land_market_{SIMY}.csv": "build_noneu_market_supply_nq.py",
    "noneu_land_mnl_{SIMY}.csv": "build_noneu_market_supply_nq.py",
    "noneu_land_elas_{SIMY}.csv": "build_noneu_land_welfare.py",
    "noneu_supply_order.csv": "build_noneu_land_welfare.py",
    "noneu_market_prod_{SIMY}.csv": "build_noneu_market_supply_nq.py",
    "rmssup_prod_trd_{SIMY}.csv": "build_rmssup_prod_trd_2030.py",
    "luc_market_priors_{SIMY}.csv": "build_luc_market.py",
    "luc_market_classes_{SIMY}.csv": "build_luc_market.py",
    "luc_market_shares_{SIMY}.csv": "build_luc_market.py",
    "luc_market_land_bas.csv": "build_luc_market.py",
    "crushing_parameters_{year}.csv": "build_crushing_parameters.py",
    "supply_elas_region_{SIMY}.csv": "build_supply_elas_nonEU.py",
    "supply_elas_eu_{SIMY}.csv": "build_capri_supply_elas_market.py",
    "eu_ms_balance_{SIMY}.csv": "build_eu_ms_balance.py",
    "eu_market_blocks.csv": "(CAPRI's aggregation/defaultA.agg)",
    "rms_to_rm.csv": "build_gl_demand.py",
}


class MarketInputs:
    """Paths and readers of the market's inputs for one data directory and base year."""

    def __init__(self, data_dir: Optional[Path] = None, base_year: Optional[str] = None):
        from capri_mod.data.inputs import default_base_year
        self.root = Path(data_dir) if data_dir else REPO_DATA
        self.base_year = str(base_year) if base_year is not None else default_base_year()

    # -- locations -----------------------------------------------------------------------------------------------
    def path(self, name: str, where: str = "market") -> Path:
        """where: "market" (the base year's market folder; a file whose name carries another year in that year's,
        capri_mod.data.inputs.year_of_file) or "codes". Not "sources/<sub>": the model reads no file under
        capri_data/sources (refused since 3 November 2026)."""
        from capri_mod.data.inputs import year_dir, year_of_file
        if where == "market":
            return year_dir(self.root, year_of_file(name, self.base_year) or self.base_year, self.base_year) / "market" / name
        if where == "codes":
            return self.root / "codes" / name
        if where.startswith("sources/") or where == "sources":
            raise ValueError(f"{where!r}: the model reads no file under capri_data/sources (the builders' extracts of CAPRI's material, capri_data/sources/README.md); a builder writes what the model needs as an input (3 November 2026)")
        raise ValueError(f"unknown input location {where!r}")

    def exists(self, name: str, where: str = "market") -> bool:
        return self.path(name, where).exists()

    def _require(self, p: Path, name: str) -> None:
        if not p.exists():
            b = next((v for k, v in BUILDERS.items() if k == name or (("{" in k) and name.startswith(k.split("{")[0]))),
                     None)
            raise FileNotFoundError(f"market input {p} is missing" + (f" (written by tools/build/{b})" if b else ""))

    def need(self, name: str, where: str = "market") -> Path:
        """The path of a required input; a missing file raises FileNotFoundError naming it and its builder."""
        p = self.path(name, where)
        self._require(p, name)
        return p

    # -- readers -------------------------------------------------------------------------------------------------
    def csv(self, name: str, where: str = "market", required: bool = True, **read_kw) -> Optional[pd.DataFrame]:
        """The table as pandas reads it with read_kw; None for a missing optional input."""
        p = self.path(name, where)
        if not p.exists():
            if required:
                self._require(p, name)
            return None
        return read_input(p, **read_kw)

    def json(self, name: str, where: str = "market", required: bool = True):
        p = self.path(name, where)
        if not p.exists():
            if required:
                self._require(p, name)
            return None
        with open(p) as fh:
            return json.load(fh)
