"""CAPRI data files of capri_sources/dat_local, extracted to CSV (4 November 2026).

capri_sources/dat holds CAPRI's GDX files only, and not every one: these came from the project lead's
CAPRI installation (C:\\capri-star3.0\\dat\\...) and are kept in capri_sources/dat_local/ under the same paths
(docs/EXTERNAL_SOURCES.md). Every record as the file holds it; one CSV per symbol, named after CAPRI's symbol.

  dat/envind/lulucf_emissions_original_source.gms  PARAMETER p_PEATSH_def(rAll) "Share of peatland in arable land"
      (percent; Carre et al. 2009 via JRC; the Western Balkans take Croatia's, per the file's comment), read by
      envind/prep_lulucf_carbon.gms l. 258-259 as the organic-soil fallback of the Western Balkans and Turkey
      -> capri_data/sources/raw/capri/dat_local/envind/lulucf_emissions_original_source_p_PEATSH_def.parquet  (region, value)

dat/scen/ghgtech/holdingsLSU.gdx, also from the installation, is not extracted here: its p_holdLSU is already a model
input, capri_data/2017/abatement/ammonia/p_holdLSU.csv (build_ammonia_tech_inputs.py, from a dump), and the 9,597
records are identical (checked 4 November 2026).

(dat/policy/livestock_units.gms, p_LUUnits, also from the installation, was converted before by
convert_sources.py: capri_dat/policy/livestock_units_p_LUUnits.parquet, the same 18 records.)

    python tools/build/extract_capri_dat_local.py [RAW_DIR]     # RAW_DIR: a local copy of the raw set's capri/ folder
"""
from __future__ import annotations

import csv
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from _sources_io import write_source_text  # noqa: E402  (capri_data/sources: Parquet)

OUT = DATA_DIR / "sources" / "raw" / "capri" / "dat_local"


def main(raw=None) -> None:
    from raw_set import symbol
    # the file's data statements on the raw set (tools/build/publish_capri_data_files.py, read with tools/lib/
    # gams_data.py); until 9 December 2026 parsed here from capri_sources/dat_local (gams_text.parameter_records)
    t = symbol("dat/envind/lulucf_emissions_original_source", "p_PEATSH_def", raw)
    if (t["special"].fillna("").astype(str) != "").any():
        raise ValueError(f"p_PEATSH_def: special values {sorted(set(t['special']))}")
    peat = [(r, repr(float(v))) for r, v in zip(t.d1, t.value)]
    p1 = OUT / "envind" / "lulucf_emissions_original_source_p_PEATSH_def.parquet"
    p1.parent.mkdir(parents=True, exist_ok=True)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["region", "value"])
    w.writerows(peat)
    write_source_text(buf.getvalue(), p1)                # the table of that CSV text, as Parquet
    print(f"{p1.relative_to(ROOT)}: {len(peat)} records")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else None)   # argv[1]: a local copy of the raw set's capri/ folder
