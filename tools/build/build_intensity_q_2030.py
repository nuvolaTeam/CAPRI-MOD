"""CAPRI's 2030 PMP terms of the intensity variants, per model region, for the model's intensity splits (K61).

The model's intensity splits (dairy DCOL / DCOH, fattening bulls BULL / BULH, heifers HEIL / HEIH; tools/build/
build_dairy_intensity.py, build_cattle_intensity.py; grassland GRAE / GRAI and the set-aside split until 7 November 2026,
when they became the model's own activities with their own PMP terms) take their
curvature from CAPRI's own diagonal terms p_pmpQuadTechn of the two variants. Those builders read CAPRI's base-year
terms (capri_data/sources/intermediate/capreg/pmp_quad_techn.parquet: the first technology's diagonal per model region). This tool
writes the same file format from the terms at the 2030 calibration point, so the builders can add the 2030 curvature
beside the base year's:

  capri2030   CAPRI's exported 2030 terms (capri_data/sources/intermediate/baseline_pmp/pmp_quad_techn_2030.parquet, the project
              lead's export of pmppar_21730<CC>defaulta.gdx)
  recipe2030  capri-mod's own 2030 terms by CAPRI's recipe (recipe_2030_quad_techn.parquet, tools/build/build_pmp_recipe.py)

Term: the activity's curvature on its level, its technology block collapsed (c = 1 / (1' Qt^-1 1): Q(T, T) of a
single-technology activity, as the animals and grassland; the set-aside and fodder crops have two).
Model regions: CAPRI's regional units, each its own CAPRI region's terms.

Output: capri_data/sources/intermediate/baseline_pmp/intensity_q_<tag>.csv (model_region, activity, value); value in the model's
2017 money: the terms of a 2030 calibration over CAPRI's inflation to 2030 (tools/lib/_money.deflator; KNOWN_ISSUES
K108, 31 October 2026: before, CAPRI's 2030 money)

    python tools/build/build_intensity_q_2030.py
"""
from __future__ import annotations

import sys
import json
from pathlib import Path

import pandas as pd

import functools as _ft
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
import sys as _sys_sio  # noqa: E402
_sys_sio.path.insert(0, str(ROOT / "tools" / "lib"))
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)
SRC = DATA_DIR / "sources" / "intermediate" / "baseline_pmp"
ACTS = ("DCOL", "DCOH", "BULL", "BULH", "HEIL", "HEIH", "HEIR", "CAMF", "CAFF", "CAMR", "CAFR")
FILES = {"capri2030": SRC / "pmp_quad_techn_2030.parquet", "recipe2030": SRC / "recipe_2030_quad_techn.parquet"}
# (until 7 November 2026, also GRAE, GRAI, VSET, FALL, ROOF, OFAR, and the recipe's 2017 terms for the set-aside
# split's base-year weights, intensity_q_recipe2017.csv)


def crosswalk() -> dict:
    """CAPRI code -> model region: on CAPRI's units the identity (until 27 October 2026 shared/nuts_crosswalk.json,
    which left 21 model regions without a term)."""
    import sys as _sys
    _sys.path.insert(0, str(ROOT / "tools" / "lib"))
    from _model_regions import UNITS
    return {u: u for u in UNITS}


def build(path: Path, rev: dict, money: float = 1.0) -> pd.DataFrame:
    """money: CAPRI's money of the terms' calibration year per unit of the model's (2017) money."""
    import numpy as np
    t = read_source(path)
    t = t[t.activity.isin(ACTS)]
    # one term per CAPRI region and activity on its level: the technology block collapsed, c = 1 / (1' Qt^-1 1)
    # (Q(T, T) for one technology; for fallow, whose T2 carries no term, Q(T1, T1)); the animals and grassland
    # have one technology, the set-aside and fodder crops two
    rows = []
    for (r, a), blk in t.groupby(["region", "activity"]):
        techs = sorted(set(blk.tech1) | set(blk.tech2))
        Q = np.zeros((len(techs), len(techs)))
        for x in blk.itertuples():
            Q[techs.index(x.tech1), techs.index(x.tech2)] = x.value
        keep = [i for i in range(len(techs)) if Q[i, i] > 0]
        if not keep:
            continue
        Qk = Q[np.ix_(keep, keep)]
        try:
            v = float(np.ones(len(keep)) @ np.linalg.solve(Qk, np.ones(len(keep))))
        except np.linalg.LinAlgError:
            continue
        if v > 0:
            rows.append((r, a, 1.0 / v / money))
    t = pd.DataFrame(rows, columns=["region", "activity", "value"])
    t = t.assign(model_region=t.region.map(rev)).dropna(subset=["model_region"])
    t = t.drop_duplicates(["model_region", "activity"], keep="last")
    return t[["model_region", "activity", "value"]].sort_values(["model_region", "activity"])


def main() -> None:
    rev = crosswalk()
    for tag, path in FILES.items():
        if not path.exists():
            print(f"{tag}: {path.name} missing, skipped")
            continue
        import sys as _sys
        _sys.path.insert(0, str(ROOT / "tools" / "lib"))
        import _money
        d = build(path, rev, _money.deflator(int(tag[-4:])))
        out = SRC / f"intensity_q_{tag}.parquet"
        write_source(d, out, index=False)
        print(f"wrote {out.name}: {len(d)} rows, {d.model_region.nunique()} model regions, "
              f"activities {sorted(d.activity.unique())}")


if __name__ == "__main__":
    main()
