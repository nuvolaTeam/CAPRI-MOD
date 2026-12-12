"""CAPRI's money of a simulation year in the model's money (KNOWN_ISSUES K108, 31 October 2026).

The model works in 2017 money: its 2030 prices and premiums are CAPRI's 2030 ones over CAPRI's general inflation
p_infl^(2030 - 2017) (tools/build/build_price_trajectory_2030.py; capri_data/baselines/capri_greendeal_ref/1730/trajectories/capri_price_ratios_2030.csv,
column deflator: the median over the inputs of UVAG 2030 / UVAG 2017 per member state, 1.019^13 = 1.2772 in every one).
CAPRI's own terms of its 2030 calibration and results (PMP terms, land rents, unit values, mitigation costs and cost
savings) are in its 2030 money; a builder that hands one of them to the model divides it by deflator(2030), the same
number the prices take, so that every term of a 2030 run is in one money.
"""
from __future__ import annotations

import sys
from functools import lru_cache
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
BASE_YEAR = 2017


@lru_cache(maxsize=None)
def deflator(year: int) -> float:
    """CAPRI's money of `year` per unit of the model's (2017) money: 1 for the base year, else the deflator of
    capri_price_ratios_<year>.csv (one value: CAPRI's p_infl is one index for every member state; an error if not)."""
    if int(year) == BASE_YEAR:
        return 1.0
    p = DATA_DIR / "baselines" / "capri_greendeal_ref" / f"17{str(int(year))[-2:]}" / "trajectories" / f"capri_price_ratios_{int(year)}.csv"
    t = pd.read_csv(p, float_precision="round_trip")
    d = t["deflator"].astype(float)
    if d.empty or (d.max() - d.min()) > 1e-12 * d.max():
        raise ValueError(f"{p.name}: the deflator is not one value ({d.min()} to {d.max()})")
    # the member states' values differ in the last digit (each a median of CAPRI's UVAG ratios, 1.019^13 up to
    # rounding): the first EU member state's in the file's order (AT), so the value does not depend on which countries
    # outside the EU the file lists (the UK, Turkey and the Western Balkans since 4 November 2026: Albania sorts first)
    import sys as _sys
    _sys.path.insert(0, str(ROOT / "tools" / "lib"))
    from _model_regions import EU_MS2
    eu = t[t["ms"].isin(EU_MS2)]
    if eu.empty:
        raise ValueError(f"{p.name}: no EU member state")
    return float(eu["deflator"].iloc[0])
