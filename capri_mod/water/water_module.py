"""Irrigation water-demand indicator.

Method
------
For each region r and crop c the net irrigation water requirement is

    demand(r,c) = CNIR(r,c) [mm] x irrigated_area(r,c) [ha] x 10 [m3 per mm-ha]
    irrigated_area(r,c) = irrigated_share(r,c) x crop_area(r,c)

CNIR is CROPWAT's crop net irrigation requirement (the blue water a crop needs beyond effective rainfall) from CAPRI's
water database (p_cropwatReq; CAPRI's CWRB = 10 x CNIR m3/ha). The irrigated shares are CAPRI's water database's at
its base year (water_database.gms sections #4-#7, ported in capri_mod/water/equations/water_database.py): the
crop-specific irrigated areas of each NUTS2 region from the highest-posterior-density fit (m_hpdIrrArea) to the
Eurostat FSS crop-specific irrigated shares and the regions' and member states' irrigated areas (p_irriShare IRR2 x
UAA), the years without a survey filled by CAPRI's trend estimates; Turkey and the Western Balkans by CAPRI's FAOSTAT
rule (the irrigated share of the UAA on every irrigable crop, at least 1%); the base year the average of 2016-2018.
They are built by tools/build/build_irrigation_2017.py into capri_data/2017/environment/irrigation_2017.csv (with the
region's irrigated share of the UAA at the base year and whether the unit has its own survey data). crop_area is the
supply module's solved level, or the base area.

Scope
-----
- Net requirement at the field, not abstraction: CAPRI's irrigation-method efficiencies (drip, sprinkler, surface)
  are not applied.
- Crop-specific irrigated shares: CAPRI's (until 3 December 2026 one share for the irrigable crops of a region other
  than rice, register DEP-6, closed); m_hpdIrrArea's split on the crops without a term in its objective is not unique
  (the port's choice: the equations module's docstring).
- Comparative-static: the shares are fixed, the indicator moves with the crop areas; the irrigated/rainfed split of
  CAPRI's water module (supply with water, 'Use water module in supply models', off in CAPRI's reference runs) is not
  modelled.
- The FAOSTAT regions (Turkey, Albania, Bosnia, Serbia, Montenegro): CAPRI puts FAOSTAT's irrigated share of the UAA
  on each irrigable crop, which leaves their irrigated area at that share times the crops' area (Turkey 2.80 Mha
  against FAOSTAT's 5.31); the setting water.fao_irrigated_area "uaa_total" (register FIX-20, not the default) keeps
  FAOSTAT's total.
- Ireland has no irrigation data in CAPRI's sources: CAPRI's fit gives its crops the support share 0.1%. Norway has no
  CROPWAT requirements, so CAPRI's fit leaves it without irrigation; textile crops have none either (no contribution,
  reported in the result's notes).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Optional

import numpy as np
import pandas as pd


MM_HA_TO_M3 = 10.0   # 1 mm depth over 1 ha = 10 m3


@dataclass
class WaterResult:
    """Regional irrigation water requirement and its drivers."""

    by_region: pd.DataFrame          # region x {irr2_share, irrigated_area_1000ha, water_demand_Mm3, ...}
    total_demand_Mm3: float          # total over the covered regions (million m3)
    by_crop_Mm3: pd.Series           # demand by crop
    n_regions_covered: int
    notes: Dict = field(default_factory=dict)


class WaterDemandModule:
    """Irrigation water requirement by region and crop.

    data: the model data dict (base areas, data["areas"], 1000 ha).
    irrigation_path: the irrigation table; default the run's environment/irrigation_<base year>.csv
    (capri_mod/data/inputs.py).
    """

    def __init__(self, data: dict, irrigation_path: Optional[Path] = None):
        self.data = data
        from capri_mod.data.inputs import current
        inp = current()
        self.table = inp.read(Path(irrigation_path)) if irrigation_path else inp.csv(f"irrigation_{inp.base_year}.csv", "environment")

    def _areas(self, supply_results: Optional[Dict]) -> pd.DataFrame:
        base = self.data["areas"]
        if not supply_results:
            return base
        rows = {r: res.activities for r, res in supply_results.items()
                if getattr(res, "activities", None) is not None}
        return pd.DataFrame(rows).T.reindex(columns=base.columns).fillna(0.0)

    def compute(self, supply_results: Optional[Dict] = None) -> WaterResult:
        """supply_results: {region: SupplyResult}; without them, the base areas. Regions not in the irrigation table
        are left out (and listed in the notes); crops without a CNIR count as no requirement and are listed in the
        notes."""
        from capri_mod.settings import current as _settings
        areas = self._areas(supply_results)
        t = self.table[self.table.region.isin(areas.index) & self.table.activity.isin(areas.columns)].copy()
        # the FAOSTAT regions' shares: CAPRI's ("capri") or keeping FAOSTAT's irrigated area of the UAA ("uaa_total",
        # register FIX-20; the table's *_uaa_total columns)
        fao_form = str(_settings().get("water.fao_irrigated_area"))
        if fao_form == "uaa_total":
            t["irrigated_share"], t["irr2_share"] = t.irrigated_share_uaa_total, t.irr2_share_uaa_total
        t["area_1000ha"] = [float(areas.at[r, a]) for r, a in zip(t.region, t.activity)]
        t["irrigated_1000ha"] = t.irrigated_share * t.area_1000ha
        t["demand_Mm3"] = t.cnir_mm * MM_HA_TO_M3 * t.irrigated_1000ha * 1000.0 / 1e6
        g = t.groupby("region")
        df = pd.DataFrame({
            "irr2_share": g.irr2_share.first(),
            "irr2_year": g.irr2_year.first(),
            "irr2_level": g.irr2_level.first(),
            "irrigated_area_1000ha": g.irrigated_1000ha.sum(),
            "water_demand_Mm3": g.demand_Mm3.sum(min_count=1),
        })
        df["water_demand_m3_per_ha"] = (df.water_demand_Mm3 * 1e6
                                        / (df.irrigated_area_1000ha * 1000.0).replace(0, np.nan))
        missing = t[t.cnir_mm.isna() & (t.irrigated_1000ha > 0)]
        total = float(df.water_demand_Mm3.sum())
        return WaterResult(
            by_region=df,
            total_demand_Mm3=total,
            by_crop_Mm3=t.groupby("activity").demand_Mm3.sum().sort_values(ascending=False),
            n_regions_covered=int(df.water_demand_Mm3.notna().sum()),
            notes={
                "method": "demand = CNIR(mm) x 10 m3/mm-ha x irrigated area; irrigated area = irrigated share x "
                          "crop area (CAPRI's water database: crop-specific shares at its base year)",
                "regions_without_irrigation_data": sorted(set(areas.index) - set(self.table.region)),
                "irrigated_1000ha_without_cnir": {k: float(v) for k, v in
                                                  missing.groupby("activity").irrigated_1000ha.sum().items()},
                "scope": "net irrigation requirement at the field (no irrigation-method efficiency); "
                         "comparative-static (read the change against the base)",
                "fao_irrigated_area": fao_form,
            },
        )
