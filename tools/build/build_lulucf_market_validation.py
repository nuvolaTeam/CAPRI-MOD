"""CAPRI's 2030 reference for the market regions' LULUCF (check only): per market region without supply models, the
land of its classes and land types, its land transitions and its reported LULUCF items, for the test of the market's
LULUCF block (capri_mod/market/lulucf.py; capri_mod/tests/test_lulucf_market.py).

Source: CAPRI's reference run res_2_1730greendeal_refdefaulta (the run the model's 2030 baseline reproduces;
tools/lib/paths.py BASELINE_REF), its dataOut as published in the raw set nuvolaTeam/capri-mod-raw
(capri/results/capmod/res_2_1730greendeal_refdefaulta/dataOut.parquet: d1 the region, d2 empty for these items, d3
the class, land type or transition (or GROF), d4 the item (LEVL or the gas), d5 the year). CAPRI's report of these items
is sol_market's (its call of envind/calc_lulucf_carbon.gms for the market regions with the data cube), not the market
model's rows, so CO2BIO and the histosols' CO2 and CH4 come in the report's form (the climate shares of the classes;
the transitions into a class): the test states the differences.

Output: capri_data/validation/lulucf_market_2030/capri_ref_lulucf_market.csv (rms, cols, item, value): LEVL of the
classes FORE, ARTIF, CROP, WETLND, GRSLND, RESLND, the land types GRAS, ARAC, FRUN and the 36 transitions (1000 ha;
annual off the diagonal), GROF of CO2BIO, CO2SOI, N2OSOI, CO2BUR, CH4BUR, N2OBUR, CO2HIS, CH4HIS, GLUC (kt; GLUC kt
CO2-eq), year 2030.

    python tools/build/build_lulucf_market_validation.py [--raw RAW_DIR]
RAW_DIR: a local copy of the raw set's capri/ folder; without it the one file is downloaded (huggingface_hub, its own
token file; never printed).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))
from capri_mod.csvio import read_csv, to_csv  # noqa: E402

RAW_REPO = "nuvolaTeam/capri-mod-raw"
DATAOUT = "results/capmod/res_2_1730greendeal_refdefaulta/dataOut.parquet"
OUT = DATA_DIR / "validation" / "lulucf_market_2030" / "capri_ref_lulucf_market.csv"
PRIORS = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "market" / "luc_market_priors_2030.csv"   # K253
LAND = ("FORE", "ARTIF", "CROP", "WETLND", "GRSLND", "RESLND", "GRAS", "ARAC", "FRUN")
GASES = ("CO2BIO", "CO2SOI", "N2OSOI", "CO2BUR", "CH4BUR", "N2OBUR", "CO2HIS", "CH4HIS", "GLUC")


def dataout(raw: Path | None) -> Path:
    if raw is not None:
        return raw / DATAOUT
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(RAW_REPO, f"capri/{DATAOUT}", repo_type="dataset"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path)
    a = ap.parse_args()
    pr = read_csv(PRIORS, keep_default_na=False)
    rms, pos = sorted(set(pr.rms)), sorted(set(pr.lucpos))
    d = pd.read_parquet(dataout(a.raw), columns=["d1", "d2", "d3", "d4", "d5", "value"])
    for c in ("d1", "d2", "d3", "d4", "d5"):
        d[c] = d[c].astype(str)
    d = d[d.d1.isin(rms) & (d.d2 == "") & (d.d5 == "2030")]
    lev = d[(d.d4 == "LEVL") & d.d3.isin(set(LAND) | set(pos))]
    grof = d[(d.d3 == "GROF") & d.d4.isin(GASES)]
    out = pd.concat([lev.rename(columns={"d1": "rms", "d3": "cols", "d4": "item"})[["rms", "cols", "item", "value"]],
                     grof.rename(columns={"d1": "rms", "d3": "cols", "d4": "item"})[["rms", "cols", "item", "value"]]])
    out = out.sort_values(["rms", "item", "cols"]).reset_index(drop=True)
    if out.duplicated(["rms", "cols", "item"]).any():
        raise SystemExit("duplicate records in dataOut")
    missing = sorted(set(rms) - set(out.rms))
    if missing:
        raise SystemExit(f"market regions without records: {missing}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    to_csv(out, OUT, index=False)
    print(f"wrote {OUT.relative_to(ROOT)}: {len(out)} records, {len(rms)} regions")


if __name__ == "__main__":
    main()
