"""The result of a market solve (MarketModule.solve)."""

from dataclasses import dataclass
from typing import Optional

import pandas as pd


@dataclass
class MarketEquilibrium:
    """Results of a market module solve."""
    world_prices: pd.Series          # EUR/t, CIF
    domestic_prices: pd.DataFrame    # [region × commodity], EUR/t
    production: pd.DataFrame         # [region × commodity], 1000 t
    consumption: pd.DataFrame        # [region × commodity], 1000 t
    trade_flows: pd.DataFrame        # MultiIndex (exp, imp) × commodity
    net_exports: pd.DataFrame        # [region × commodity]
    welfare: pd.DataFrame            # [region × CAPRI's welfare components, EUR million] (market/welfare.py)
    excess_demand: pd.Series         # residual per commodity (should ≈ 0)
    converged: bool = True
    iterations: int = 0
    #: each region's base domestic price moved by the world price index (no regional departure):
    #: domestic_prices against it is the region's premium over the world market
    wedge_prices: Optional[pd.DataFrame] = None
    #: EU biofuel block at the equilibrium (MarketModule.biofuel_feedstock_use): feedstock use by
    #: commodity and by feedstock, biofuel output (kt)
    biofuel: Optional[dict] = None
    #: EU dairy block at the equilibrium (MarketModule.dairy_block): price ratios of the products,
    #: raw milk, fat and protein; production of the nine products and raw milk delivered (kt)
    dairy: Optional[dict] = None
    #: CAPRI's land-use change outside the EU at the equilibrium (MarketModule.noneu_luc, luc_market): per non-EU
    #: region with the land block, the final land per UNFCCC class and the 36 transitions (1000 ha)
    luc: Optional[dict] = None
    #: CAPRI's farms' profit per netput of the market regions without supply models (p_welfareRes(RMS, "ProfitAgr",
    #: XX1), reports/welfare.gms l. 289-339; market/welfare.py _welfare_agr_xx1): rows (region, CAPRI's product code),
    #: column ProfitAgr, EUR million (levels); the run adds them to its welfare_products table
    welfare_products: Optional[pd.DataFrame] = None
