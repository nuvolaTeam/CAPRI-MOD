"""CAPRI's own 2030 reference as the projection's trajectory (the projection layer at CAPRI's reference): the scenario folder
capri_data/scenarios/capri_ref_2030 (settings.toml, growth.csv, regional.csv; capri_mod/projection/scenario_io.py;
capri_data/baselines/capri_greendeal_ref/1730/capri_ref_2030.json until 31 October 2026).

CAPRI compares its Green Deal scenarios with its 2030 Green Deal baseline (star 3.0: `res_2_1730greendeal_refdefaulta`,
CAPMOD's simulation of the reference policy refpol_endotech_all_sup from its calibration run
`res_2_1730greendeal_refpol_endotech_all_ini`); the model's 2030 baseline reproduces that run's levels and yields
(tools/lib/paths.BASELINE_REF; the project lead's decision of 9 November 2026: until then the calibration run's, whose
levels differ in places, Ireland's other fodder +38 kha in the baseline, Romania's fallow land 3.4 against 13.6 kha). The model projected its 2030 baseline with CAPRI's trend projection (CAPTRD `series`,
capri_data/scenarios/captrd_2030), which is the INPUT to that calibration, not its result: against the reference the projected data
had cereals 3-4% high, other fruit +21%, pulses +9% (tools/check/compare_baseline_capri.py), before the model solved anything.

This writes the same trajectory structure from the reference itself: per CAPRI region and activity the factor
    LEVL or YILD in the 2030 reference / LEVL or YILD in CAPRI's 2017 results (res_17<MS>.txt)
for the `herds` block (activity levels, crops included, as in captrd_2030) and the `yields` block; regions keyed
by the first four characters of CAPRI's code (national entries XX00), as CAPTRD's; EU growth per activity = median of
the regional factors (fallback); factors as they are, regional ones where the 2017 value is > 0; a 2030 level the
reference does not list is 0 (since 4 November 2026; until then the rules of captrd_2030: every factor in [0.2, 5],
regional level factors only where the 2017 level is >= 1.0; KNOWN_ISSUES K116). Model activity and region keys are
added by tools/build/build_trajectory_model_keys.py.

    python tools/build/build_trajectory_capri_ref.py [--ref CSV] [--dump-dir DIR]
"""
from __future__ import annotations
import argparse, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from _grep import grep  # noqa: E402  (grep -E in Python: any system)
from paths import SOURCES, BASELINE_REF  # noqa: E402  (CAPRI's material outside the repository)
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)


def _read_csv(*a, **k):
    """pandas.read_csv with floats parsed to the last digit (KNOWN_ISSUES K82)."""
    import pandas as pd
    k.setdefault("float_precision", "round_trip")
    return pd.read_csv(*a, **k)

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "capri_data" / "scenarios" / "capri_ref_2030"
REF = BASELINE_REF
KEEP = ROOT / "capri_data" / "sources" / "raw" / "capri" / "results" / "res_2_1730greendeal_refdefaulta" / "capri_ref_levl_yild_2030_2017.parquet"
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from _model_regions import FALLBACK_UNITS, UNITS  # noqa: E402  (capri_data/codes/regional_units.csv)
#: the first two letters of the model's regional units (CAPRI's codes: BL, IR, EL, NO ...): the countries whose 2030
#: reference rows are kept. A set named EU27 until 30 October 2026, which held Norway (HARDCODED_TABLES.md)
SUPPLY_PREFIXES = frozenset(u[:2] for u in UNITS)


def extract(ref: Path, dump_dir: Path) -> list:
    rows = []
    p30 = re.compile(r"^'([A-Z]{2}[0-9A-Z]{6})'\.''\.'([A-Z0-9]+)'\.'(LEVL|YILD)'\.'2030'\s+([-\d.Ee+]+)")
    txt = grep(r"^'[A-Z]{2}[0-9A-Z]{6}'\.''\.'[A-Z0-9]+'\.'(LEVL|YILD)'\.'2030'", str(ref))
    for line in txt.splitlines():
        m = p30.match(line)
        if m and m.group(1)[:2] in SUPPLY_PREFIXES:
            rows.append((m.group(1), m.group(2), m.group(3), "2030", float(m.group(4))))
    p17 = re.compile(r"^'([A-Z]{2}[0-9A-Z]{6})'\.'([A-Z0-9]+)'\.'(LEVL|YILD)'\.'Y'\s+([-\d.Ee+]+)")
    for f in sorted(dump_dir.glob("res_17*.txt")):
        for line in open(f, errors="ignore"):
            m = p17.match(line)
            if m and m.group(1)[:2] in SUPPLY_PREFIXES:
                rows.append((m.group(1), m.group(2), m.group(3), "2017", float(m.group(4))))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", type=Path, default=REF)
    ap.add_argument("--dump-dir", type=Path, default=SOURCES / "capreg")
    a = ap.parse_args()
    import pandas as pd
    if a.ref.exists() and a.dump_dir.exists():
        rows = extract(a.ref, a.dump_dir)
        sys.path.insert(0, str(ROOT))
        # the model's activities, CAPRI's names for them and their parts, the land aggregates
        from capri_mod.projection.captrd_import import trajectory_activities
        keep = trajectory_activities()
        rows = [r_ for r_ in rows if r_[1] in keep]
        KEEP.parent.mkdir(parents=True, exist_ok=True)
        write_source(pd.DataFrame(rows, columns=["capri_region", "activity", "item", "year", "value"]), KEEP, index=False)
        print(f"extracted {len(rows)} rows -> {KEEP.relative_to(ROOT)}")
    t = read_source(KEEP)
    v = {(r.capri_region, r.activity, r.item, str(r.year)): float(r.value) for r in t.itertuples()}
    # the factors (the model's composites, CAPRI's zeros, the land types): capri_mod/projection/captrd_import.py
    # trajectory_factors, shared with CAPRI's trend results (tools/build/build_captrd_trajectory.py) since 8 December 2026
    sys.path.insert(0, str(ROOT))
    from capri_mod.projection.captrd_import import trajectory_factors
    growth, regional = trajectory_factors(v, "2017", "2030", FALLBACK_UNITS)
    out = {"name": "capri_ref_2030", "source": "CAPRI star 3.0 2030 Green Deal baseline "
           "(res_2_1730greendeal_refdefaulta, LEVL and YILD) over CAPRI's 2017 results (res_17<MS>)",
           "vintage": "from user CAPRI installation", "base_year": 2017, "target_years": [2030], "growth": growth,
           "regional": regional,
           "_provenance": {"extracted_from": str(KEEP.relative_to(ROOT)),
                           "datatype_read": "CAPMOD reference results 2030 against CAPRI 2017 results",
                           "aggregation": "per-activity median of per-region ratios (EU fallback)",
                           "factor_band": "none", "min_cells_per_activity": 3,
                           "regional_detail": "per-region factors where the 2017 value is > 0; a 2030 level the "
                                              "reference does not list is 0 (GAMS stores no zero)"}}
    sys.path.insert(0, str(ROOT))
    from capri_mod.projection import scenario_io
    scenario_io.write(OUT, out)
    print(f"wrote {OUT.relative_to(ROOT)}: {sum(len(r) for r in regional['herds'].values())} level and "
          f"{sum(len(r) for r in regional['yields'].values())} yield factors")
    subprocess.run([sys.executable, str(ROOT / "tools" / "build" / "build_trajectory_model_keys.py"), str(OUT)], check=True)


if __name__ == "__main__":
    main()
