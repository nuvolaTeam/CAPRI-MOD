"""How close does capri-mod's port of CAPRI's PMP recipe (tools/build/build_pmp_recipe.py --year 2030) come to CAPRI's own
2030 terms (the project lead's export, tools/build/build_pmp_2030.py)?

Compared per CAPRI region: each activity's curvature on its level (technologies collapsed, c = 1 / (1' Qt^-1 1)) and
each crop group's terms. Reported: the ratio recipe / CAPRI by activity (median and 10th / 90th percentile over the
regions, share of regions within 1%, the tolerance agreed with the project lead on 8 December 2026 for pairs where the
model and CAPRI use the same terms, and within 5%) and for the group terms.

With --year 2017 the recipe's 2017 terms are compared with CAPRI's base-year (CAPREG) terms of the model's regions
(capri_data/sources/intermediate/capreg/pmp_quad_techn.parquet: the first technology's diagonal term, Q(T1, T1) or Q(T, T); the group
terms pmp_quad_pact.parquet).

    python tools/check/pmp_recipe_check.py [--year 2030|2040|2050|2017] [--out FILE]   (each year against CAPRI's terms of that year)
"""
from __future__ import annotations
import sys
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

import functools as _ft
import sys as _sys_sio  # noqa: E402
_sys_sio.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))
from _sources_io import read_source  # noqa: E402  (capri_data/sources: Parquet)

def _read_csv(path, *a, **k):
    """read_csv with floats parsed exactly (K82); a table of capri_data/sources (.parquet) through read_source."""
    if str(path).endswith(".parquet"):
        return read_source(path, *a, **k)
    k.setdefault("float_precision", "round_trip")
    return pd.read_csv(path, *a, **k)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
#: the tolerance (8 December 2026, the project lead's "ok": 1% where the model and CAPRI use the same terms, each pair
#: outside it explained; tools/check/supply_point_elas_check.py's TOL)
TOL = 0.01
SRC = DATA_DIR / "sources" / "intermediate" / "baseline_pmp"


def collapsed(t: pd.DataFrame) -> pd.Series:
    out = {}
    for (r, a), blk in t.groupby(["region", "activity"]):
        techs = sorted(set(blk.tech1) | set(blk.tech2))
        Q = np.zeros((len(techs), len(techs)))
        for x in blk.itertuples():
            Q[techs.index(x.tech1), techs.index(x.tech2)] = x.value
        one = np.ones(len(techs))
        try:
            v = float(one @ np.linalg.solve(Q, one))
        except np.linalg.LinAlgError:
            continue
        if v > 0:
            out[(r, a)] = 1.0 / v
    return pd.Series(out)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=2030)
    ap.add_argument("--out", type=Path, default=None)
    a = ap.parse_args()
    if a.year == 2017:
        check_2017(a)
        return
    ex = collapsed(_read_csv(SRC / f"pmp_quad_techn_{a.year}.parquet"))
    rc = collapsed(_read_csv(SRC / f"recipe_{a.year}_quad_techn.parquet"))
    j = pd.concat({"capri": ex, "recipe": rc}, axis=1).dropna()
    j["ratio"] = j.recipe / j.capri
    j.index.names = ["region", "activity"]
    g = j.groupby(level="activity")["ratio"]
    tab = pd.DataFrame({"regions": g.size(), "median": g.median(), "p10": g.quantile(0.1), "p90": g.quantile(0.9),
                        "within 1%": g.apply(lambda s: float(((s - 1).abs() < TOL).mean())),
                        "within 5%": g.apply(lambda s: float(((s - 1).abs() < 0.05).mean()))})
    print(f"activity curvature, recipe / CAPRI's {a.year} term")
    print(tab.round(3).to_string())
    print(f"all activities: {len(j)} region x activity pairs, within 1%: {((j.ratio - 1).abs() < TOL).mean():.1%}, "
          f"within 5%: {((j.ratio - 1).abs() < 0.05).mean():.1%}, "
          f"within 20%: {((j.ratio - 1).abs() < 0.2).mean():.1%}")
    pe = _read_csv(SRC / f"pmp_quad_pact_{a.year}.parquet").set_index(["region", "group1", "group2"])["value"]
    pr = _read_csv(SRC / f"recipe_{a.year}_quad_pact.parquet").set_index(["region", "group1", "group2"])["value"]
    k = pd.concat({"capri": pe, "recipe": pr}, axis=1).dropna()
    d = k[k.index.get_level_values(1) == k.index.get_level_values(2)]
    rr = d.recipe / d.capri
    print(f"group diagonal terms: {len(d)}, ratio median {rr.median():.3f}, within 1%: {((rr - 1).abs() < TOL).mean():.1%}, "
          f"within 5%: {((rr - 1).abs() < 0.05).mean():.1%}; "
          f"all group terms: max abs difference / diagonal scale "
          f"{((k.recipe - k.capri).abs() / d.capri.abs().median()).max():.3f}")
    if a.out:
        j.to_csv(a.out)


def check_2017(a) -> None:
    cap = _read_csv(DATA_DIR / "sources" / "intermediate" / "capreg" / "pmp_quad_techn.parquet")
    rec = _read_csv(SRC / "recipe_2017_quad_techn.parquet")
    rec = rec[(rec.tech1 == rec.tech2) & rec.tech1.isin(["T1", "T"])].drop_duplicates(["region", "activity"]).copy()
    rec["model_region"] = rec.region            # the model's regions are CAPRI's units since 27 October 2026
    j = cap.merge(rec, on=["model_region", "activity"], suffixes=("_capri", "_recipe"))
    j["ratio"] = j.value_recipe / j.value_capri
    g = j.groupby("activity")["ratio"]
    tab = pd.DataFrame({"regions": g.size(), "median": g.median(), "p10": g.quantile(0.1), "p90": g.quantile(0.9),
                        "within 1%": g.apply(lambda s: float(((s - 1).abs() < TOL).mean())),
                        "within 5%": g.apply(lambda s: float(((s - 1).abs() < 0.05).mean()))})
    print("2017: first technology's term, recipe / CAPRI's CAPREG term (model regions named as CAPRI's)")
    print(tab.round(3).to_string())
    print(f"all: {len(j)} pairs, within 1%: {((j.ratio - 1).abs() < TOL).mean():.1%}, "
          f"within 5%: {((j.ratio - 1).abs() < 0.05).mean():.1%}, "
          f"within 20%: {((j.ratio - 1).abs() < 0.2).mean():.1%}")
    cp = _read_csv(DATA_DIR / "sources" / "intermediate" / "capreg" / "pmp_quad_pact.parquet")
    rp = _read_csv(SRC / "recipe_2017_quad_pact.parquet")
    rp["model_region"] = rp.region
    k = cp.merge(rp, on=["model_region", "group1", "group2"])
    rr = k.value_y / k.value_x
    print(f"group terms: {len(k)}, within 1%: {((rr - 1).abs() < TOL).mean():.1%}, within 5%: {((rr - 1).abs() < 0.05).mean():.1%}")
    if a.out:
        j.to_csv(a.out, index=False)


if __name__ == "__main__":
    main()
