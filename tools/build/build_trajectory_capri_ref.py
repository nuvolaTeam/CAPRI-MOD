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

With --herd-days the model's animals (CAPRI's stall places, K180) take their herd's factor, sum LEVL x DAYS of their
CAPRI activities, with CAPRI's days at its simulation start (tools/build/build_animal_days.py; KNOWN_ISSUES K271, the
project lead's "ok proceed" of 8 December 2026), and their yield per head the yield x levels over the herd; not yet the
default: the 2030 tables that divide by the herd's growth (the ration factors per head, K244, the young animals, the
manure members, the options' member tables) are rebuilt with it on CAPRI's material outside the repository. Without it,
the levels' factors (the heifers' a herd-type row plus a level). The year is a parameter (--sim, 2030 by default; the
reference run res_2_17<yy>greendeal_refdefaulta, its kept extract and its simulation start's days).

    python tools/build/build_trajectory_capri_ref.py [--sim 2030] [--ref ZIP] [--dump-dir DIR] [--herd-days]
"""
from __future__ import annotations
import argparse, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from _grep import grep  # noqa: E402  (grep -E in Python: any system)
from paths import SOURCES, EXPORTS  # noqa: E402  (CAPRI's material outside the repository)
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)


def _read_csv(*a, **k):
    """pandas.read_csv with floats parsed to the last digit (KNOWN_ISSUES K82)."""
    import pandas as pd
    k.setdefault("float_precision", "round_trip")
    return pd.read_csv(*a, **k)

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
#: the simulation year (--sim): its reference run res_2_17<yy>greendeal_refdefaulta, its trajectory capri_ref_<sim>
#: (the year a parameter since 8 December 2026, INDEPENDENCE_ROADMAP: a builder touched keeps the year as a parameter)
SIM = 2030


def out_dir(sim: int) -> Path:
    return DATA_DIR / "scenarios" / f"capri_ref_{sim}"


def keep_path(sim: int) -> Path:
    return (DATA_DIR / "sources" / "raw" / "capri" / "results" / f"res_2_17{str(sim)[2:]}greendeal_refdefaulta"
            / f"capri_ref_levl_yild_{sim}_2017.parquet")


def ref_path(sim: int):
    """CAPRI's reference run of the year as its dataOut listing: the export for 2030 (tools/lib/paths.BASELINE_REF), the
    raw set's run listed alike for 2040 and 2050 (paths.reference_dataout)."""
    from paths import reference_dataout
    return reference_dataout(sim)
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from _model_regions import FALLBACK_UNITS, UNITS  # noqa: E402  (capri_data/codes/regional_units.csv)
#: the first two letters of the model's regional units (CAPRI's codes: BL, IR, EL, NO ...): the countries whose 2030
#: reference rows are kept. A set named EU27 until 30 October 2026, which held Norway (HARDCODED_TABLES.md)
SUPPLY_PREFIXES = frozenset(u[:2] for u in UNITS)


def extract(ref: Path, dump_dir: Path, sim: int = SIM) -> list:
    rows = []
    p30 = re.compile(r"^'([A-Z]{2}[0-9A-Z]{6})'\.''\.'([A-Z0-9]+)'\.'(LEVL|YILD)'\.'" + str(sim) + r"'\s+([-\d.Ee+]+)")
    txt = grep(r"^'[A-Z]{2}[0-9A-Z]{6}'\.''\.'[A-Z0-9]+'\.'(LEVL|YILD)'\.'" + str(sim) + "'", str(ref))
    for line in txt.splitlines():
        m = p30.match(line)
        if m and m.group(1)[:2] in SUPPLY_PREFIXES:
            rows.append((m.group(1), m.group(2), m.group(3), str(sim), float(m.group(4))))
    p17 = re.compile(r"^'([A-Z]{2}[0-9A-Z]{6})'\.'([A-Z0-9]+)'\.'(LEVL|YILD)'\.'Y'\s+([-\d.Ee+]+)")
    for f in sorted(dump_dir.glob("res_17*.txt")):
        for line in open(f, errors="ignore"):
            m = p17.match(line)
            if m and m.group(1)[:2] in SUPPLY_PREFIXES:
                rows.append((m.group(1), m.group(2), m.group(3), "2017", float(m.group(4))))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sim", "--year", dest="sim", type=int, default=SIM,
                    help="the simulation year (its reference run and trajectory)")
    ap.add_argument("--ref", type=Path, default=None, help="CAPRI's reference run as exported (default: the year's)")
    ap.add_argument("--dump-dir", type=Path, default=SOURCES / "capreg")
    ap.add_argument("--herd-days", action="store_true",
                    help="the model's animals by their herd, CAPRI's LEVL x DAYS (KNOWN_ISSUES K271): only together with "
                         "the rebuild of the 2030 tables that divide by the herd's growth (K271's list)")
    a = ap.parse_args()
    import pandas as pd
    sim, keep_f = a.sim, keep_path(a.sim)
    ref = a.ref or ref_path(sim)
    sys.path.insert(0, str(ROOT))
    if ref.exists() and a.dump_dir.exists():
        rows = extract(ref, a.dump_dir, sim)
        # the model's activities, CAPRI's names for them and their parts, the land aggregates
        from capri_mod.projection.captrd_import import trajectory_activities
        keep = trajectory_activities()
        rows = [r_ for r_ in rows if r_[1] in keep]
        keep_f.parent.mkdir(parents=True, exist_ok=True)
        write_source(pd.DataFrame(rows, columns=["capri_region", "activity", "item", "year", "value"]), keep_f, index=False)
        print(f"extracted {len(rows)} rows -> {keep_f.relative_to(ROOT)}")
    t = read_source(keep_f)
    v = {(r.capri_region, r.activity, r.item, str(r.year)): float(r.value) for r in t.itertuples()}
    # CAPRI's animal days at the base year and the year (its simulation start; build_animal_days.py): the model's
    # animals' herd factors (KNOWN_ISSUES K271)
    from build_animal_days import keep_path as days_path
    days = None
    if a.herd_days:
        dt = read_source(days_path(sim), keep_default_na=False)
        days = {(r_, a_, "2017" if y_ == "BAS" else str(y_)): float(x_)
                for r_, a_, y_, x_ in zip(dt.region, dt.activity, dt.year, dt.value)}
    # the factors (the model's composites, CAPRI's zeros, the land types, the animals' herds): capri_mod/projection/
    # captrd_import.py trajectory_factors, shared with CAPRI's trend results (tools/build/build_captrd_trajectory.py)
    from capri_mod.projection.captrd_import import trajectory_factors
    growth, regional = trajectory_factors(v, "2017", str(sim), FALLBACK_UNITS, days=days)
    yy = str(sim)[2:]
    out = {"name": f"capri_ref_{sim}", "source": f"CAPRI star 3.0 {sim} Green Deal baseline "
           f"(res_2_17{yy}greendeal_refdefaulta, LEVL and YILD) over CAPRI's 2017 results (res_17<MS>)"
           + (f"; the animals' days of CAPRI's simulation start (sim_ini_217{yy})" if days is not None else ""),
           "vintage": "from user CAPRI installation", "base_year": 2017, "target_years": [sim], "growth": growth,
           "regional": regional,
           "_provenance": {"extracted_from": str(keep_f.relative_to(ROOT))
                                             + (f"; {days_path(sim).relative_to(ROOT)}" if days is not None else ""),
                           "datatype_read": f"CAPMOD reference results {sim} against CAPRI 2017 results",
                           "aggregation": "per-activity median of per-region ratios (EU fallback)",
                           "factor_band": "none", "min_cells_per_activity": 3,
                           "regional_detail": f"per-region factors where the 2017 value is > 0; a {sim} level the "
                                              "reference does not list is 0 (GAMS stores no zero)"
                                              + ("; the model's animals by their herd, sum LEVL x DAYS of their CAPRI "
                                                 "activities" if days is not None else "")}}
    sys.path.insert(0, str(ROOT))
    from capri_mod.projection import scenario_io
    od = out_dir(sim)
    scenario_io.write(od, out)
    print(f"wrote {od.relative_to(ROOT)}: {sum(len(r) for r in regional['herds'].values())} level and "
          f"{sum(len(r) for r in regional['yields'].values())} yield factors")
    subprocess.run([sys.executable, str(ROOT / "tools" / "build" / "build_trajectory_model_keys.py"), str(od)], check=True)


if __name__ == "__main__":
    main()
