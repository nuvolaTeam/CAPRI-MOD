"""Build CAPRI's manure-pool trade costs (manuremarket/define_manure_market_structure.gms).

One pool per country; every pair connected. Distance between pools = distance
between their centre NUTS-2 regions (rManPool_centre) from CAPRI's
nuts2_center_distance (metres / 1000). Trade cost per t fresh manure =
1 EUR loading + 0.18 EUR/t/km x distance (Van der Straeten et al. 2010), per t
pure nutrient = that / mean nutrient content 7.97% (cattle 4.95, pigs 6.91,
poultry 15.89, other 4.14) x 100. CAPRI inflates the haul cost from its base to
the simulation year; kept at 0.18 here (REGISTERED).

Writes capri_data/2017/environment/manure_pool_costs.csv (from, to, km, eur_per_t_n) and manure_pool_centres.csv
(pool, region), capri_mod/data/nested_tables.py (a JSON file until 31 October 2026).

    python tools/build/build_manure_pool_costs.py [--raw DIR]   # DIR: a local copy of the raw set's capri/ folder

The distances: CAPRI's dat/fert/nuts2_center_distance.gdx (nuts2_center_distance, metres; define_manure_market_
structure.gms l. 146) on the raw set; until 9 December 2026 from a CSV export of it (nuts2_center_distance.csv).
"""
from __future__ import annotations
import argparse, re
from pathlib import Path
import sys  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from paths import SOURCES  # noqa: E402  (CAPRI's material outside the repository)

_ROOT = Path(__file__).resolve().parents[2]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(_ROOT))
from capri_mod.data.nested_tables import write_manure_pools  # noqa: E402
GMS = SOURCES / "gams/manuremarket/define_manure_market_structure.gms"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path, help="a local copy of the raw set's capri/ folder (default: downloaded)")
    args = ap.parse_args()
    txt = GMS.read_text(errors="ignore").replace("\r", "")
    blk = txt[txt.index("set rManPool_centre(rall,rall)"):]
    blk = blk[blk.index("/") + 1: blk.index("/", blk.index("/") + 1)]
    centre = {m.group(1)[:2]: m.group(2) for m in re.finditer(r"([A-Z]{2}000000)\.([A-Z0-9]{8})", blk)}
    from raw_set import symbol
    t = symbol("dat/fert/nuts2_center_distance", "nuts2_center_distance", args.raw)
    t = t[t.value.notna()]
    dist = {(r0, r1): float(v) / 1000.0 for r0, r1, v in zip(t.d1, t.d2, t.value)}
    content = (4.95 + 6.91 + 15.89 + 4.14) / 4.0
    pools = sorted(centre)
    out = {}
    for a in pools:
        for b in pools:
            if a == b:
                continue
            km = dist.get((centre[a], centre[b])) or dist.get((centre[b], centre[a]))
            if km:
                out[f"{a}|{b}"] = {"km": km,
                                   "eur_per_t_n": (1.0 + 0.18 * km) / content * 100.0}
    # source: CAPRI define_manure_market_structure.gms (rManPool_centre, p_mPoolTradeCost) with nuts2_center_distance.gdx
    # (supplied by the project lead); units km and EUR per t N (capri_data/schema/17_environment.sql)
    dest = DATA_DIR / "2017" / "environment" / "manure_pool_costs.csv"
    write_manure_pools(dest, centre, out)
    print(f"wrote {dest}: {len(centre)} pools, {len(out)} connected pairs")


if __name__ == "__main__":
    main()
