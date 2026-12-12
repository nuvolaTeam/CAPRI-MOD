"""The entitlement row's multiplier at CAPRI's 2030 calibration point, per model region (KNOWN_ISSUES K259).

CAPRI's calibration model m_capMod holds the endogenous entitlement limit (supply/supply_model.gms l. 5447-5450 with
supply_model_e_list_linear.gms l. 80-81: sumEntl_, overShotEntl_; policy/def_endCut.gms, included by the CAP base
scenario files), solved in supply/calibrate_supply.gms l. 135; the activities' marginals of that solve are CAPRI's PMP
constants (supply/define_const_pmp_param.gms l. 61-62), so the row's multiplier at the calibration point is part of
them. At that point the eligible area equals the limit (the limit is the trend level, CAPRI's calibration level), a
kink where the multiplier can take any value between 0 and the cut; CAPRI's reference, which reproduces its calibration
point, reports the value its calibration took: D_sumEntl of the eligible activities (reports/margcr.gms).

Read from CAPRI's 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta, tools/lib/paths.BASELINE_REF), as the land
rents at the same point (tools/build/build_land_rents.py): the multiplier = -D_sumEntl (the same for every eligible
activity of a region; the largest taken), over CAPRI's inflation to 2030 (tools/lib/_money.deflator, KNOWN_ISSUES K108).
CAPRI's dataOut holds no zero, so a model region without a record has the multiplier 0 (the file lists the regions of
the model's entitlement data, the regional units with trend levels in the year's mtr_year_data_<year>.csv, with their
value, 0 included).

    python tools/build/build_entitlement_dual.py [--ref FILE]
Writes capri_data/baselines/capri_ref/1730/policy/cap14_entitlement_dual_2030.csv: region, dual_eur_ha (EUR
per ha, the model's 2017 money).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))
from _grep import grep  # noqa: E402  (grep -E in Python: any system)
from _money import deflator  # noqa: E402  (CAPRI's 2030 money in the model's)
from paths import SIMULATION_YEARS, data_year, reference_dataout  # noqa: E402  (the simulation years, folders, reference)

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)


def trend_regions(year) -> list:
    """CAPRI's regional units (RU) with trend levels in the year's data (DATA "LEVL" "TRD", mtr_year_data_<year>.csv:
    tools/build/build_mtr_inputs.py)."""
    rows = pd.read_csv(data_year(year) / "policy" / f"mtr_year_data_{year}.csv", usecols=["region", "item", "column"],
                       dtype=str, keep_default_na=False)
    ru = set(pd.read_csv(DATA_DIR / "codes" / "capri" / "RU.csv", dtype=str, keep_default_na=False).code)
    return sorted(set(rows.region[(rows.item == "LEVL") & (rows.column == "TRD")]) & ru)


def read_duals(ref: Path, year: int = 2030) -> dict:
    """{CAPRI region: the multiplier (CAPRI's money of the simulation year, EUR/ha)} from the dataOut listing's
    D_sumEntl records."""
    pat = r"^'[A-Z]{2}[0-9A-Z]{6}'\.''\.'[A-Z0-9_]+'\.'D_sumEntl'\.'" + str(year) + "'"
    rx = re.compile(r"^'([A-Z]{2}[0-9A-Z]{6})'\.''\.'([A-Z0-9_]+)'\.'D_sumEntl'\.'" + str(year) + r"'\s+([-\d.Ee+]+)")
    out = {}
    for line in grep(pat, str(ref)).splitlines():
        m = rx.match(line)
        if m:
            out[m.group(1)] = max(out.get(m.group(1), 0.0), -float(m.group(3)))
    return out


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--year", type=int, default=2030, choices=[int(y) for y in SIMULATION_YEARS])
    ap.add_argument("--ref", help="CAPRI's reference dataOut listing of the year (zip or text; default: "
                                  "paths.reference_dataout)")
    a = ap.parse_args(argv)
    duals = read_duals(Path(a.ref) if a.ref else reference_dataout(a.year), a.year)
    OUT = data_year(a.year) / "policy" / f"cap14_entitlement_dual_{a.year}.csv"
    regions = trend_regions(a.year)
    d = deflator(a.year)
    rows = [(r, duals.get(r, 0.0) / d) for r in regions]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows, columns=["region", "dual_eur_ha"]).to_csv(OUT, index=False)
    n = sum(1 for _r, v in rows if v > 0)
    print(f"wrote {OUT.relative_to(ROOT)}: {len(rows)} regions, {n} with a multiplier above 0")


if __name__ == "__main__":
    main()
