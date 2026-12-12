"""CAPRI's regional N balance of its Green Deal 2030 run with endogenous technologies ('ini'), from the run's results.

Data written
  capri_data/sources/intermediate/capri_res/gd2030_endotech_ini_nbalance.parquet  region, item, value: CAPRI's regional N balance
      items of the run (dataOut '' . item . NITF . 2030, 1000 t N): MINFER GASMIN RUNMIN NH3MIN EXPPRD IMPORT ATMOSD
      CRESID BIOFIX EXCRET GASANI RUNANI MTRADE SURSOI LEACHI; UAAR LEVL (1000 ha) and UAAR N2OLEA (kg N2O per ha)

Read by tools/build/build_regional_units.py (CAPRI's units of the run) and tools/build/build_n_leaching.py (the leaching
share). Until 29 October 2026 build_n_leaching.py wrote this file too, which made the unit list depend on the ammonia
chain that depends on the unit list (a cycle; docs/dev/DATA_PIPELINE_DOIT.md); one extractor per source file.

    python tools/build/extract_gd2030_nbalance.py [res_2_1730greendeal_refpol_endotech_all_inidefaulta.csv] [--year 2030]

The year (--year): 2030 (the default) as above; 2040 and 2050 the same run of the year (res_2_1740greendeal_refpol_
endotech_all_inidefaulta, the raw set's, listed as the 2030 export is) at the year, to gd2040_endotech_ini_nbalance.
parquet (likewise 2050) beside the 2030 file.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from raw_set import ExportListing  # noqa: E402  (CAPRI's exports as listings of the raw set's files)
from _sources_io import write_source  # noqa: E402  (capri_data/sources: Parquet)

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
def out_path(year: int = 2030) -> Path:
    """The extract of a simulation year's run (gd<year>_endotech_ini_nbalance.parquet)."""
    return DATA_DIR / "sources" / "intermediate" / "capri_res" / f"gd{int(year)}_endotech_ini_nbalance.parquet"


OUT = out_path(2030)
ITEMS = ("MINFER", "GASMIN", "RUNMIN", "NH3MIN", "EXPPRD", "IMPORT", "ATMOSD", "CRESID", "BIOFIX", "EXCRET", "GASANI",
         "RUNANI", "MTRADE", "SURSOI", "LEACHI")


def dump_of(year: int = 2030) -> str:
    """CAPRI's Green Deal reference run with endogenous technologies ('ini') of a simulation year, its listing."""
    return str(ExportListing(f"res_2_17{str(int(year))[-2:]}greendeal_refpol_endotech_all_inidefaulta.csv"))


def extract(dump, year: int = 2030):
    """The run's regional N balance items at the year -> out_path(year)."""
    pat = re.compile(r"'([A-Z]{2}[0-9A-Z]{6})'\.''\.'([^']+)'\.'([^']+)'\.'" + str(int(year)) + r"'\s+([-0-9.eE+]+)")
    rows = []
    with open(dump) as fh:
        for line in fh:
            m = pat.match(line)
            if not m:
                continue
            reg, col, row, v = m.groups()
            if (row == "NITF" and col in ITEMS) or (col == "UAAR" and row in ("LEVL", "N2OLEA")):
                item = col if row == "NITF" else f"UAAR_{row}"
                rows.append([reg, item, float(v)])
    write_source(pd.DataFrame(rows, columns=["region", "item", "value"]), out_path(year), index=False)
    return rows


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("dump", nargs="?", default=None, help="the run's listing (default: the year's, dump_of)")
    ap.add_argument("--year", type=int, default=2030, choices=(2030, 2040, 2050))
    a = ap.parse_args()
    print(len(extract(a.dump or dump_of(a.year), a.year)), "records ->", out_path(a.year))
