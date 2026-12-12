"""CAPRI's calibrated supply elasticities of young animals per member state.

Source: results/arm/supply_elas_2_1720<MS>defaulta.gdx (p_ElasSupp(MS, item, item, "CAL")) of the EU's member states
(tools/lib/_model_regions.EU_MS2), on the raw set (tools/lib/raw_set.py; until 9 December 2026 their gdxdumps,
supply_elas_2_1720{DE,ES,FR,IT,PL}defaulta.txt and the zip of the remaining countries). The base-year file elas_2_1717 carries the dummy value 1 for young animals (CAPRI
deletes it in supply/calibrate_supply.gms), so the calibrated 2020 values are used (REGISTERED).

Output: capri_data/2017/supply/capri_supply_elas_young_1720.csv (region, item, value) for YCAM,
YCAF, YBUL, YHEI, YCOW, YPIG.
Usage: python tools/build/build_young_animal_elasticities.py [--raw DIR]   # DIR: a local copy of the raw set's capri/
"""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
OUT = DATA_DIR / "2017" / "supply" / "capri_supply_elas_young_1720.csv"
ITEMS = {"YCAM", "YCAF", "YBUL", "YHEI", "YCOW", "YPIG"}


def main(raw=None):
    sys.path.insert(0, str(ROOT / "tools" / "lib"))
    from raw_set import country_sources, symbol
    from _model_regions import EU_MS2
    rows = {}
    for f in country_sources("results/arm/supply_elas_2_1720<CC>defaulta"):
        if f[-10:-8] not in EU_MS2:
            continue
        t = symbol(f, "p_ElasSupp", raw)
        t = t[(t.d4 == "CAL") & (t.d2 == t.d3) & t.d2.isin(ITEMS) & t.d1.str.endswith("000000") & t.value.notna()]
        for r, i, v in zip(t.d1, t.d2, t.value):
            rows[(r, i)] = float(v)
    with open(OUT, "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["region", "item", "value"])
        for (r, i), v in sorted(rows.items()):
            w.writerow([r, i, v])
    print(len(rows), "values,", len({r for r, _ in rows}), "member states ->", OUT.name)


if __name__ == "__main__":
    main(Path(sys.argv[2]) if sys.argv[1:2] == ["--raw"] else None)
