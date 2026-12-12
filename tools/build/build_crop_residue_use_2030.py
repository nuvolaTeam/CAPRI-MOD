r"""CAPRI's shares of the crop residues burned, used for fuel and fed (N2OREGIO; KNOWN_ISSUES K189): the factor
(1 - CRBU - CRFU - CRFE) of the member state on the residues' N2O (GWPN2OCRO_, supply/supply_model.gms l. 3718-3740;
the report's EMISCALC N2OCRO, envind/gases.gms l. 544-549).

CAPRI's table (envind/gascoeff.gms l. 321-343): CRBU 0.10 for Greece, Spain, Italy and Portugal, 0.0074 for Austria, 0
for the other EU-15 member states and Norway, and 0.1 for every other member state and region (l. 343); CRFU and CRFE
0 everywhere. GAMS stores no zero, so a member state absent from the table has 0.

Source: the raw set nuvolaTeam/capri-mod-raw, capri/results/simini/sim_ini_21730/N2OREGIO (CAPRI's 2030 simulation
start); with --download the rows are kept in capri_data/sources/raw/capri/results/sim_ini_21730/n2oregio.parquet, so the
builder reruns without it.

Output: capri_data/baselines/capri_greendeal_ref/1730/environment/crop_residue_use_2030.csv
    ms (CAPRI's member state or region code), crbu, crfu, crfe (shares of the residues); one row per code of N2OREGIO
    and per member state of the model's units (capri_data/codes/regional_units.csv capri_ms), 0 where N2OREGIO holds
    none (GAMS's zero)

At the base year (--year 2017; KNOWN_ISSUES K252): the same shares in capri_data/2017/environment/crop_residue_use_2017.csv;
CAPRI's table has no year (envind/gascoeff.gms l. 321-343), so a base-year run (CAPRI's ex-post mode) has the same.

    python tools/build/build_crop_residue_use_2030.py [--download] [--year 2030 | 2017]
"""
from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from capri_mod.csvio import read_csv, to_csv  # noqa: E402
from _sources_io import read_source, write_source  # noqa: E402  (capri_data/sources: Parquet)

REPO = "nuvolaTeam/capri-mod-raw"
RAW = "capri/results/simini/sim_ini_21730/N2OREGIO.parquet"
KEEP = DATA_DIR / "sources" / "raw" / "capri" / "results" / "sim_ini_21730" / "n2oregio.parquet"
OUT = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "crop_residue_use_2030.csv"
ITEMS = ("CRBU", "CRFU", "CRFE")


def _extract() -> pd.DataFrame:
    """sim_ini_21730's N2OREGIO (code, item, value)."""
    from huggingface_hub import hf_hub_download
    with tempfile.TemporaryDirectory() as td:
        p = Path(hf_hub_download(REPO, RAW, repo_type="dataset", local_dir=td))
        t = pd.read_parquet(p, columns=["d1", "d2", "value", "special"])
    if t["special"].fillna("").ne("").any():
        raise SystemExit("N2OREGIO: special values")
    bad = set(t.d2) - set(ITEMS)
    if bad:
        raise SystemExit(f"N2OREGIO: items other than {ITEMS}: {sorted(bad)}")
    return pd.DataFrame({"ms": t.d1.values, "item": t.d2.values, "value": t.value.astype(float).values})


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true", help="read the raw set (else the kept extract)")
    ap.add_argument("--year", type=int, default=2030, help="2030, or 2017 for a base-year run (the same shares)")
    a = ap.parse_args()
    if a.year not in (2030, 2017):
        raise SystemExit(f"--year {a.year}: 2030 or 2017")
    out_path = OUT if a.year == 2030 else DATA_DIR / "2017" / "environment" / "crop_residue_use_2017.csv"
    if a.download:
        write_source(_extract(), KEEP, index=False)
        print(f"kept {KEEP.relative_to(ROOT)}")
    ex = read_source(KEEP)
    ms = sorted(set(read_csv(DATA_DIR / "codes" / "regional_units.csv", keep_default_na=False)["capri_ms"]))
    out = ex.pivot_table(index="ms", columns="item", values="value", aggfunc="sum").reindex(columns=list(ITEMS))
    out = out.reindex(sorted(set(out.index) | set(ms)))
    out = out.fillna(0.0)                                   # GAMS stores no zero: an item or a code absent is 0
    out.index.name = "ms"
    out.columns = [c.lower() for c in out.columns]
    out = out.reset_index().sort_values("ms")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    to_csv(out, out_path, index=False)
    print(f"wrote {out_path.relative_to(ROOT)}: {len(out)} codes; crbu > 0 in {int((out.crbu > 0).sum())}")


if __name__ == "__main__":
    main()
