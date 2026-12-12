"""The feed-PMP slopes of CAPRI's cattle activities in its 2030 baseline calibration, per model region and member:
capri_data/baselines/capri_greendeal_ref/1730/trajectories/feed_slope_members_2030.csv (region, member, feed, slop).

CAPRI's p_pmpFeedInpCoeff(R, MAACT, "T", FEED, "SLOP") of pmppar_21730 (tools/build/build_pmp_2030.py's extract
capri_data/sources/intermediate/baseline_pmp/pmp_feed_inp_coeff_2030.parquet), as build_feed_ration.py converts it
for the model animal's capri_slope_2030: the cost slope -SLOP, over CAPRI's inflation to 2030 (the model's 2017 money,
tools/lib/_money), for the CAPRI region build_feed_ration.py takes for the model region (the lowest CAPRI code of the
region's group, _model_regions.capri_groups). The model reads them with supply.cattle_member_terms: each member's
slope on the model animal's scale (capri_mod/feed/ration.py member_slopes), so that the members' terms at the base sum
to the animal's.

Usage: python3 tools/build/build_feed_slope_members_2030.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path[:0] = [str(ROOT)] + [str(ROOT / "tools" / _d) for _d in ("lib", "build")]
import _money  # noqa: E402
import _model_regions as _mr  # noqa: E402
from _sources_io import source_records  # noqa: E402
from capri_mod.csvio import read_csv  # noqa: E402

SRC = DATA_DIR / "sources" / "intermediate" / "baseline_pmp" / "pmp_feed_inp_coeff_2030.parquet"
OUT = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "trajectories" / "feed_slope_members_2030.csv"
#: CAPRI's activities of the model animals with more than one (build_feed_ration.py PMP_ACTS_2030)
MEMBERS = {"DCOL": "DCOW", "DCOH": "DCOW", "BULL": "BULF", "BULH": "BULF", "HEIR": "HFRS", "HEIL": "HFRS",
           "HEIH": "HFRS", "CAMF": "CALV", "CAFF": "CALV", "CAMR": "CALV", "CAFR": "CALV"}


def member_slopes(records, reg8: dict, deflator: float) -> list:
    """(region, member, feed, slop) rows: -SLOP / deflator of the CAPRI region reg8[region], tech T."""
    by = {}
    for row in records:
        if row["coef"] == "SLOP" and row["tech"] == "T" and row["activity"] in MEMBERS:
            by[(row["region"], row["activity"], row["feed"])] = -float(row["value"]) / deflator
    out = []
    for reg, r8 in sorted(reg8.items()):
        for (r_, m, f), v in sorted(by.items()):
            if r_ == r8:
                out.append((reg, m, f, v))
    return out


def main():
    herds = read_csv(DATA_DIR / "2017" / "supply" / "animal_numbers.csv", index_col=0)
    _c2g, groups = _mr.capri_groups(list(herds.index))
    reg8 = {reg: min(codes) for codes, regs in groups.values() for reg in regs}
    rows = member_slopes(source_records(SRC), reg8, _money.deflator(2030))
    t = pd.DataFrame(rows, columns=["region", "member", "feed", "slop"])
    t.to_csv(OUT, index=False)
    print(f"wrote {OUT.relative_to(ROOT)}: {len(t)} rows, {t[['region', 'member']].drop_duplicates().shape[0]} "
          f"region x member; slop > 0 in {float((t.slop > 0).mean()):.3f}")


if __name__ == "__main__":
    main()
