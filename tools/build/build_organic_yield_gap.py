"""CAPRI's organic-to-conventional yield gaps per PESETA macro-region and product group (KNOWN_ISSUES K101), and the
maps of CAPRI's member states and activities to them.

    capri_data/2017/policy/organic_yield_gap.csv          peseta_region, cereals, fruits, grass, maize, milk,
                                                           nonfruit_perm, oilseeds, vegetables, wheat (percent difference)
    capri_data/2017/policy/organic_yield_gap_regions.csv  ms, peseta_region: CAPRI's ms2peseta, every member state of
                                                           its supply models (EU, NO, UK, TUR, the Western Balkans)
    capri_data/2017/policy/organic_yield_gap_groups.csv   activity, group: CAPRI's pact2yieldGap for the model's crops
                                                           (codes/model_activities.csv, CAPRI's supply-model codes: MAIZ
                                                           from MAIZ, TWIN from TWIN); the
                                                           animals' rows (DCOL, DCOH: milk) are left out, as CAPRI
                                                           leaves animal products out of organicCrops (its comment)

From CAPRI's dat/pesticides/p_organic_yld_gap.gdx, p_organicYieldGap, the file CAPRI reads (pol_input/greendeal/
organic_area.gms l. 163, inputs/pest_cor.gms l. 228; its gdxxrw call from yield_effects_ppp.xlsx, sheet yld_gap, "yield
gaps organic to conventional: FADN estimates by JRC used in SUPREMA project", is commented out there), on the raw set:
the macro-regions and product groups in the file's order, empty where the file has no record. Until 9 December 2026
read from the workbook (the same 41 values to the last digit, checked 9 December 2026); until 29 October 2026 the file
had no builder and held the values rounded to 3 decimals. The two maps from CAPRI's inputs/load_organic_yieldgap.gms (sets
ms2peseta and pact2yieldGap); until 30 October 2026 they were literals of capri_mod/supply/supply_module.py
(PESETA_REGION by NUTS-0 country, without the UK, Turkey and the Western Balkans; YIELD_GAP_GROUP).

    python tools/build/build_organic_yield_gap.py [--raw DIR] [--gms FILE]   # DIR: a local copy of the raw set's capri/
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
import sys  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from paths import SOURCES  # noqa: E402  (CAPRI's material outside the repository)

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
GDX_SRC = "dat/pesticides/p_organic_yld_gap"     # the raw set's folder of CAPRI's file
GMS = SOURCES / "gams/inputs/load_organic_yieldgap.gms"
OUT = DATA_DIR / "2017" / "policy" / "organic_yield_gap.csv"
OUT_REG = OUT.with_name("organic_yield_gap_regions.csv")
OUT_GRP = OUT.with_name("organic_yield_gap_groups.csv")


def maps(gms: Path) -> tuple[list, list]:
    import sys
    sys.path.insert(0, str(ROOT / "tools" / "lib"))
    import _model_codes as MC
    from gams_text import read_text, set_pairs
    text = read_text(gms)
    reg = set_pairs(text, "ms2peseta")
    grp_of = dict(set_pairs(text, "pact2yieldGap"))
    groups = []
    for act, codes in MC.CROP_MAP_CAPMOD.items():
        g = {grp_of[c] for c in codes if c in grp_of}
        if len(g) > 1:
            raise SystemExit(f"{act}: its CAPRI activities {codes} are in two yield-gap groups {g}")
        if g and any(c not in grp_of for c in codes):
            raise SystemExit(f"{act}: only part of its CAPRI activities {codes} have a yield-gap group")
        if g:
            groups.append((act, g.pop()))
    return reg, groups


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raw", type=Path, help="a local copy of the raw set's capri/ folder (default: downloaded)")
    ap.add_argument("--gms", type=Path, default=GMS)
    a = ap.parse_args()
    from raw_set import symbol
    t = symbol(GDX_SRC, "p_organicYieldGap", a.raw)
    groups = list(dict.fromkeys(t.d2))
    df = t.pivot(index="d1", columns="d2", values="value").reindex(index=list(dict.fromkeys(t.d1)), columns=groups)
    df.columns.name = None
    df.index.name = "peseta_region"
    df.to_csv(OUT)
    print(f"{OUT.name}: {len(df)} macro-regions x {len(groups)} product groups from {GDX_SRC}")
    reg, grp = maps(a.gms)
    pd.DataFrame(reg, columns=["ms", "peseta_region"]).to_csv(OUT_REG, index=False)
    pd.DataFrame(grp, columns=["activity", "group"]).to_csv(OUT_GRP, index=False)
    print(f"{OUT_REG.name}: {len(reg)} member states; {OUT_GRP.name}: {len(grp)} crops (from {a.gms.name})")


if __name__ == "__main__":
    main()
