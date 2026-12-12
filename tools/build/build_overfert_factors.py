"""CAPRI's over-fertilisation factor per region (v_cropNutNeedMultFact, NITF, "T").

Source: CAPRI's fertiliser-distribution results, results\\fert\\priFertDist_<MS>1730defaulta.gdx of every country,
symbol p_CropNutNeedMultFact(ru, FNUT, A, year), read from the raw set (tools/lib/raw_set.py); until 9 December 2026
from a gdxdump of the same symbol of the files (multfact_1730.txt, 15 significant digits).

In simulation CAPRI fixes v_cropNutNeedMultFact at p_cropNutNeedMultFact(ru, FNUT, A,
fertDistPriorYear = simulation year) (capmod/load_fert_baseline.gms, supply/prep_sim.gms).
It bounds the fertiliser-efficiency technologies (envind/ghgMiti.gms with restMitFert on,
p_OverFertMarkUp = 0.1; supply/supply_model.gms Tot_MitFert_):
    1 + sum_t share_t x NMIN_t <= max(x + 0.1, 1)
and lowers each option's maximum share where crop need lies above precision farming's level.

Output: capri_data/baselines/capri_greendeal_ref/1730/environment/crop_nut_need_mult_fact_2030.csv
        (region = the model's region, CAPRI's regional unit; capri_region, x); model regions without a regional CAPRI
        entry take their country's value (the model's registered national fallback).
At the base year (--year BAS, KNOWN_ISSUES K252): the records at "BAS" (the dump holds every year of CAPRI's
fertiliser results, 1984-2018, 2030 and BAS; CAPRI's ex-post mode reads "bas", capmod/load_fert_baseline.gms
l. 140-141), written to capri_data/2017/environment/crop_nut_need_mult_fact_2017.csv.

Usage:  python tools/build/build_overfert_factors.py [--year 2030 | BAS] [--raw DIR]   # DIR: a local copy of capri/
"""
import sys
import argparse
import csv
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
OUT = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "crop_nut_need_mult_fact_2030.csv"
#: the output per record year: the simulation year 2030; "BAS", the base year's for a base-year run (CAPRI's ex-post
#: mode takes fertDistPriorYear "bas", capmod/load_fert_baseline.gms l. 140-141; KNOWN_ISSUES K252)
OUTS = {"2030": OUT, "BAS": DATA_DIR / "2017" / "environment" / "crop_nut_need_mult_fact_2017.csv"}
OUTS.update({year: DATA_DIR / "baselines" / "capri_greendeal_ref" / f"17{year[-2:]}" / "environment"
             / f"crop_nut_need_mult_fact_{year}.csv" for year in ("2040", "2050")})
#: the fertiliser distribution results each record year is read from: a simulation year's own calibration
#: (priFertDist_<CC>17<YY>defaulta), the base year's from the 2030 one, which holds it ("BAS")
SOURCE_CODE = {"2030": "1730", "BAS": "1730", "2040": "1740", "2050": "1750"}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", default="2030")
    ap.add_argument("--raw", type=Path, help="a local copy of the raw set's capri/ folder (default: downloaded)")
    a = ap.parse_args()
    if a.year not in OUTS:
        raise SystemExit(f"--year {a.year}: 2030, 2040, 2050 or BAS (the base year's, for a base-year run)")
    out = OUTS[a.year]
    import sys
    sys.path.insert(0, str(ROOT / "tools" / "lib"))
    from raw_set import country_sources, symbol
    x = {}
    for src in country_sources(f"results/fert/priFertDist_<CC>{SOURCE_CODE[a.year]}defaulta"):
        t = symbol(src, "p_CropNutNeedMultFact", a.raw)
        t = t[(t.d2.str.upper() == "NITF") & (t.d3.str.upper() == "T") & (t.d4 == a.year) & t.value.notna()]
        x.update({r: float(v) for r, v in zip(t.d1, t.value)})
    if not x:
        raise SystemExit("no p_CropNutNeedMultFact(ru,'NITF','T','%s') records found" % a.year)
    spec = importlib.util.spec_from_file_location("_mr", ROOT / "tools" / "lib" / "_model_regions.py")
    mr = importlib.util.module_from_spec(spec); spec.loader.exec_module(mr)
    # the model's regions are CAPRI's regional units: each takes its own entry (until 27 October 2026 every NUTS code
    # the correspondence listed for a CAPRI code, model region or not; split parts took the national value)
    rows, have = [], set()
    for reg in mr.model_regions():
        if reg in x:
            rows.append([reg, reg, x[reg]]); have.add(reg)
    for reg in mr.model_regions():
        if reg in have:
            continue
        nc = mr.national_code(reg)
        if nc in x:                               # national entry (single-region country or fallback)
            rows.append([reg, nc, x[nc]]); have.add(reg)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["region", "capri_region", "x"]); w.writerows(sorted(rows))
    vals = [r[2] for r in rows]
    print(f"{len(x)} CAPRI codes read; {len(rows)} model regions written to {out.name}; "
          f"x median {sorted(vals)[len(vals) // 2]:.3f}, min {min(vals):.3f}, max {max(vals):.3f}; "
          f"x + 0.1 <= 1 (no technology saving allowed) in {sum(1 for v in vals if v + 0.1 <= 1)} regions")


if __name__ == "__main__":
    main()
