"""Baseline trajectory — the projection's external, versioned driver.

Design principle (README §7, the projection layer): the trajectory is *not* a forecast CAPRI-mod
makes. It is an adopted external assumption set, versioned and swappable, whose
provenance is recorded like any other data source. A projection is defended not
by claiming the trajectory is right, but by showing which conclusions hold across
a range of plausible trajectories.

Schema
------
A trajectory is a scenario folder, capri_data/scenarios/<name>/ (capri_mod/projection/scenario_io.py: settings.toml
with the fields below but the growth, growth.csv and regional.csv with the factors; until 31 October 2026 a JSON file
in capri_data/trajectories). Read, it is the document::

    {
      "name":        "eu_outlook_2024",
      "source":      "European Commission, EU Agricultural Outlook 2024-2035",
      "vintage":     "2024-12",
      "base_year":   2017,
      "target_years": [2020, 2025, 2030],
      "growth": {
         "yields":        {"SWHE": {"2030": 1.12}, "_default": {"2030": 1.08}},
         "world_prices":  {"_default": {"2030": 1.10}},
         "herds":         {"DCOW": {"2030": 0.92}, "_default": {"2030": 1.00}},
         "land":          {"_default": {"2030": 0.99}}
      }
    }

Growth entries are **cumulative multiplicative factors relative to the base
year** (1.12 = +12% by 2030), not annual rates — this keeps them directly
comparable to how the Outlook publishes its projections and avoids compounding
ambiguity. A ``_default`` entry supplies the factor for any key not named
explicitly; a missing block or missing year means "no change" (factor 1.0),
so a trajectory can be as sparse as the evidence supports. A ``demand`` block is accepted only with factors of 1:
the market's demand of a target year is CAPRI's market data of that year (docs/KNOWN_ISSUES.md K52m).

The NULL trajectory (all factors 1.0) must reproduce the comparative-static
result exactly — that identity is the projection layer's primary correctness
test, and it needs no forecast data at all.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional



def _traj_band():
    """The setting projection.trajectory_factor_bounds."""
    from capri_mod.settings import current as _settings
    lo, hi = _settings().get("projection.trajectory_factor_bounds")
    return float(lo), float(hi)

class TrajectoryError(ValueError):
    """Raised when a trajectory is malformed or internally inconsistent."""


# Blocks a trajectory may drive. Anything else is rejected loudly rather than
# silently ignored, so a typo in a trajectory file cannot pass unnoticed.
KNOWN_BLOCKS = {"yields", "demand", "world_prices", "herds", "land"}


@dataclass
class BaselineTrajectory:
    """An external baseline trajectory: growth factors by block, key and year."""

    name: str
    source: str
    vintage: str
    base_year: int
    target_years: List[int]
    growth: Dict[str, Dict[str, Dict[str, float]]] = field(default_factory=dict)
    #: Optional per-region detail: regional[block][region][key][year] = factor.
    #: Falls back to ``growth`` wherever a region has no entry, so a trajectory
    #: can carry regional detail for the activities where the source supports it
    #: and activity-level medians elsewhere.
    regional: Dict[str, Dict[str, Dict[str, Dict[str, float]]]] = field(
        default_factory=dict)

    # ---------------------------------------------------------------- loading
    @classmethod
    def from_file(cls, path: Path) -> "BaselineTrajectory":
        """A trajectory from its scenario folder (or the folder's settings.toml)."""
        from capri_mod.projection import scenario_io
        p = Path(path)
        if p.is_file() and p.name != scenario_io.SETTINGS:
            raise TrajectoryError(f"{p}: a trajectory is a scenario folder (capri_data/scenarios/<name>/, "
                                  "capri_mod/projection/scenario_io.py), not a file")
        return cls.from_dict(scenario_io.read(p))

    @classmethod
    def from_dict(cls, data: dict) -> "BaselineTrajectory":
        missing = [k for k in ("name", "source", "vintage", "base_year",
                               "target_years") if k not in data]
        if missing:
            raise TrajectoryError(
                f"trajectory is missing required provenance fields: {missing}. "
                "A trajectory must always carry its source and vintage — an "
                "unattributed forecast is not usable as a projection driver.")
        growth = data.get("growth", {}) or {}
        unknown = set(growth) - KNOWN_BLOCKS
        if unknown:
            raise TrajectoryError(
                f"unknown trajectory blocks {sorted(unknown)}; "
                f"expected any of {sorted(KNOWN_BLOCKS)}")
        traj = cls(
            name=data["name"], source=data["source"], vintage=data["vintage"],
            base_year=int(data["base_year"]),
            target_years=[int(y) for y in data["target_years"]],
            growth=growth,
            regional=data.get("regional", {}) or {},
        )
        traj.validate()
        return traj

    @classmethod
    def null(cls, base_year: Optional[int] = None,
             target_years: Optional[List[int]] = None) -> "BaselineTrajectory":
        """A no-change trajectory. Projecting with it must reproduce the base.

        This is the identity used to test the projection machinery itself,
        independent of any forecast assumption.
        """
        if base_year is None:                       # the run's base year (K52f)
            from capri_mod.data.inputs import default_base_year
            base_year = int(default_base_year())
        return cls(
            name="null", source="none (identity trajectory for testing)",
            vintage="n/a", base_year=base_year,
            target_years=target_years or [base_year],
            growth={},
        )

    # ------------------------------------------------------------- validation
    def validate(self) -> None:
        for year in self.target_years:
            if year < self.base_year:
                raise TrajectoryError(
                    f"target year {year} precedes base year {self.base_year}")
        for block, keys in self.growth.items():
            for key, by_year in keys.items():
                for year, factor in by_year.items():
                    f = float(factor)
                    if f <= 0:
                        raise TrajectoryError(
                            f"non-positive growth factor {f} for "
                            f"{block}/{key}/{year}; factors are cumulative "
                            "multipliers relative to the base year")
                    _lo, _hi = _traj_band()
                    if f > _hi or f < _lo:
                        raise TrajectoryError(
                            f"implausible growth factor {f} for "
                            f"{block}/{key}/{year} (>10x or <0.1x). If this is "
                            "intended, split the horizon into steps.")
                    if block == "demand" and abs(f - 1.0) > 1e-12:
                        # KNOWN_ISSUES K52m: the market's demand of a target year comes from CAPRI's market data of
                        # that year (their balanced projection); a demand factor alone has no consistent closure in
                        # the calibrated bilateral market (flows and supply fixed), so it is refused, not ignored
                        raise TrajectoryError(
                            f"demand/{key}/{year}: demand factors are not applied (the market's demand of a target "
                            "year is CAPRI's market data of that year); see docs/KNOWN_ISSUES.md K52m")

    # ---------------------------------------------------------------- lookup
    def factor(self, block: str, key: str, year: int,
               region: Optional[str] = None, strict: bool = False) -> Optional[float]:
        """Cumulative growth factor for a block/key/year; 1.0 if unspecified.

        If ``region`` is given and the trajectory carries per-region detail for
        that block, the region's own factor is used. Regional detail is the
        better quantity where the source supports it — collapsing CAPRI's
        region x activity trends to a per-activity median gives Andalusia and
        Denmark the same wheat-yield growth.

        strict (the projection's form since 8 December 2026, KNOWN_ISSUES K269; the project lead's "ok"): with per-region
        detail for the block, a region without its own factor gets None, not the per-activity median (a stand-in: CAPRI
        projects each region on its own trend, never on others' growth); the caller stops where the model has a level of
        the cell at the year (ProjectionModule.project_data; KNOWN_ISSUES K270 for the trend trajectory). Without strict
        the median stays the fallback (the activity-level trajectories, which carry no regional detail, are not affected
        either way).
        """
        if block not in self.growth:
            return 1.0
        entries = self.growth[block]

        # per-region detail, when present, wins over the activity-level value
        if region is not None:
            regional = self.regional.get(block, {}).get(region)
            if regional:
                by_year_r = regional.get(key)
                if by_year_r:
                    val_r = by_year_r.get(str(year), by_year_r.get(int(year)))
                    if val_r is not None:
                        return float(val_r)
            if strict and self.regional.get(block):
                return None

        by_year = entries.get(key) or entries.get("_default")
        if not by_year:
            return 1.0
        val = by_year.get(str(year), by_year.get(int(year)))
        return 1.0 if val is None else float(val)

    def is_null(self) -> bool:
        """True if every factor in the trajectory is 1.0 (no drift)."""
        for keys in self.growth.values():
            for by_year in keys.values():
                for factor in by_year.values():
                    if float(factor) != 1.0:
                        return False
        return True

    def provenance(self) -> Dict:
        return {
            "name": self.name, "source": self.source, "vintage": self.vintage,
            "base_year": self.base_year, "target_years": list(self.target_years),
            "blocks_driven": sorted(self.growth.keys()),
            "is_null": self.is_null(),
        }
