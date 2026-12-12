"""Check capri-mod's own sim_ini DATA of a simulation year (tools/build/build_sim_ini_data.py) against CAPRI's sim_ini of
the year on the raw set (results/simini/sim_ini_2<BAS><SIM>/DATA; 2030: sim_ini_21730), position by position ("BAS",
"TRD", "Y", "CAL", "CUR"), on the regions capri-mod's file covers.

DATA reported per position: the cells each file holds (nonzero), the cells both hold and how many of them are within the
tolerance (relative, default 1%), the cells only one holds, the (column, row) pairs most of the missing cells fall in,
and the cells furthest off; per member state the share within the tolerance. --out writes every cell that differs
(region, column, row, position, ours, capri, relative gap; an absent cell as empty). The other symbols capri-mod's
folder holds (the feed chain's start, build_sim_ini_data.py --chain) are compared the same way, one line each, on the
member states' regions and the animals capri-mod's file covers.

    python tools/check/check_sim_ini_data.py [--year 2030] [--tol 0.01] [--out FILE.csv] [--show 8]
"""
from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "build")]
from build_sim_ini_data import sim_ini_folder  # noqa: E402  (capri-mod's own sim_ini of a year)
from paths import capri_year_code  # noqa: E402  (CAPRI's %BAS%%SIMY%)

POSITIONS = ("BAS", "TRD", "Y", "CAL", "CUR")


def cells_of(table: pd.DataFrame) -> dict:
    """{(d1, ..., dn): value} of the nonzero cells of a table in the raw set's layout."""
    special = table["special"].fillna("") if "special" in table else pd.Series("", index=table.index)
    keys = [c for c in table.columns if c.startswith("d") and c[1:].isdigit()]
    value_column = "value" if "value" in table else "level"
    out = {}
    for row, sp in zip(table[keys + [value_column]].itertuples(index=False, name=None), special):
        # the raw set marks a special value per field ("value:EPS", "upper:+INF"): only the value's own counts
        value = 0.0 if any(m.split(":")[0] == value_column for m in str(sp).split(";") if m) else float(row[-1])
        if value != 0:
            out[tuple(row[:-1])] = value
    return out


def compare_symbol(name: str, folder: Path, capri_source: str, tol: float) -> None:
    """One line: the symbol's cells in capri-mod's file and in CAPRI's sim_ini, on the regions and the activities
    capri-mod's file covers."""
    import pyarrow.parquet as pq
    from raw_set import raw_file
    ours_table = pd.read_parquet(folder / f"{name}.parquet")
    ours = cells_of(ours_table)
    regions, activities = sorted(ours_table.d1.unique()), set(ours_table.d2.unique())
    capri = {k: v for k, v in cells_of(pq.read_table(raw_file(f"{capri_source}/{name}.parquet"),
                                                     filters=[("d1", "in", regions)]).to_pandas()).items()
             if k[1] in activities}
    both = set(ours) & set(capri)
    good = sum(1 for k in both if abs(ours[k] - capri[k]) <= tol * abs(capri[k]))
    worst = max(((abs(ours[k] / capri[k] - 1), k) for k in both), default=(0.0, None))
    print(f"{name}: ours {len(ours)}, CAPRI {len(capri)}, both {len(both)}, within {good} "
          f"({good / max(len(both), 1):.2%}), only ours {len(set(ours) - set(capri))}, only CAPRI "
          f"{len(set(capri) - set(ours))}; worst {worst[0]:.2e} {worst[1]}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--year", type=int, default=2030, choices=(2030, 2040, 2050))
    ap.add_argument("--tol", type=float, default=0.01)
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--show", type=int, default=8)
    a = ap.parse_args()
    import pyarrow.parquet as pq
    from raw_set import raw_file
    ours_table = pd.read_parquet(sim_ini_folder(a.year) / "DATA.parquet")
    regions = sorted(ours_table.d1.unique())
    capri_path = raw_file(f"results/simini/sim_ini_2{capri_year_code(a.year)}/DATA.parquet")
    capri_table = pq.read_table(capri_path, filters=[("d1", "in", regions)]).to_pandas()
    ours, capri = cells_of(ours_table), cells_of(capri_table)
    within = lambda k: abs(ours[k] - capri[k]) <= a.tol * abs(capri[k])          # noqa: E731
    diffs = []
    print(f"capri-mod's own sim_ini DATA of {a.year} against CAPRI's {capri_path.parent.name}, {len(regions)} regions, "
          f"tolerance {a.tol:.0%}")
    for position in POSITIONS:
        ko = {k for k in ours if k[3] == position}
        kc = {k for k in capri if k[3] == position}
        both = ko & kc
        good = sum(1 for k in both if within(k))
        print(f"{position}: ours {len(ko)}, CAPRI {len(kc)}, both {len(both)}, within {good} "
              f"({good / max(len(both), 1):.2%}), only ours {len(ko - kc)}, only CAPRI {len(kc - ko)}")
        for label, keys in (("only CAPRI", kc - ko), ("only ours", ko - kc)):
            top = Counter((k[1], k[2]) for k in keys).most_common(a.show)
            if top:
                print(f"   {label}, by (column, row): {top}")
        off = sorted(((abs(ours[k] / capri[k] - 1), k) for k in both if not within(k)), reverse=True)
        for gap, k in off[:a.show]:
            print(f"   off {gap:.2e}: {k} ours {ours[k]:.6g} CAPRI {capri[k]:.6g}")
        diffs += [(*k, ours.get(k), capri.get(k), abs(ours[k] / capri[k] - 1) if k in both else None)
                  for k in (ko ^ kc) | {k for k in both if not within(k)}]
    by_ms = Counter()
    for k in ours:
        if k in capri and k[3] in ("BAS", "TRD", "Y"):
            by_ms[(k[0][:2], within(k))] += 1
    shares = {ms: by_ms[(ms, True)] / (by_ms[(ms, True)] + by_ms[(ms, False)]) for ms in sorted({m for m, _ in by_ms})}
    print("per country, BAS + TRD + Y cells both hold within the tolerance: "
          + ", ".join(f"{ms} {share:.2%}" for ms, share in shares.items()))
    for path in sorted(sim_ini_folder(a.year).glob("*.parquet")):
        if path.stem != "DATA":
            compare_symbol(path.stem, sim_ini_folder(a.year), f"results/simini/sim_ini_2{capri_year_code(a.year)}",
                           a.tol)
    if a.out:
        pd.DataFrame(diffs, columns=["region", "column", "row", "position", "ours", "capri", "relative_gap"]).to_csv(
            a.out, index=False)
        print(f"wrote {a.out}: {len(diffs)} cells that differ")


if __name__ == "__main__":
    main()
