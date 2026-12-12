"""CAPRI's supply calibration's point elasticities and market supply Hessian per member state, kept in the repository for
the checks (the project lead, 8 December 2026: "put even them"; until then the check read them from the raw set).

CAPRI measures its supply models' response after their calibration (supply/calibrate_supply.gms l. 175-222: every
product's price of the objective raised by %priceShockPercent%, the regional models re-solved, the net put summed by
member state) and writes, per member state, the elasticities p_elasSupp (= p_netPutElas, pricescen/reporting.gms
l. 82-113; the young animals relative to the mean of supply and use) and the market supply Hessian p_hessNqSupp
(calibrate_supply.gms l. 437-479: the net put's change over DATA(MS, "UVAG", j, "Y") x the shock, x p_inflationFactor;
the feed bulks' columns from p_netPutElas, the "NEG" rows of negative own-price entries), unloaded to
results/arm/supply_elas_<NTSLVL>_<BAS><SIM><CC>... .gdx (l. 503-514).

Source: the raw set nuvolaTeam/capri-mod-raw, capri/results/arm/supply_elas_2_17<SIM><CC>defaulta/p_ElasSupp.parquet and
p_hessNQSupp.parquet (the star-3.0 distribution's 2030, 2040 and 2050 files, 35 member states). The rows with CAPRI's
dimension "CAL" (all of them in these files); a special value (none in these files) stops the extraction.

Output (CAPRI's results, kept only to check the model's: data kind validation):
  capri_data/validation/supply_calibration/capri_p_elasSupp_<year>.csv     ms, x, y, value
  capri_data/validation/supply_calibration/capri_p_hessNQSupp_<year>.csv   ms, x, y, value
x the quantity's product (CAPRI's XX, its young animals included), y the price's (p_hessNqSupp: also the feed bulks,
feed_trd, and the "NEG" column of negative own-price entries); ms CAPRI's code (AT000000, TUR).

    python tools/build/extract_capri_supply_calibration.py [--years 2030,2040,2050]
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
from capri_mod.csvio import read_csv  # noqa: E402

REPO = "nuvolaTeam/capri-mod-raw"
OUT = DATA_DIR / "validation" / "supply_calibration"
PARAMS = {"p_ElasSupp": "capri_p_elasSupp_{year}.csv", "p_hessNQSupp": "capri_p_hessNQSupp_{year}.csv"}


def _countries() -> list:
    """The two letters of CAPRI's member states in the file names (capri_data/codes/regional_units.csv capri_ms; TUR
    as TU)."""
    ms = set(read_csv(DATA_DIR / "codes" / "regional_units.csv", keep_default_na=False)["capri_ms"])
    return sorted({"TU" if m == "TUR" else m[:2] for m in ms if m})


def extract(year: int, countries) -> dict:
    """{parameter: frame (ms, x, y, value)} of the year's files, every member state with them (those without are
    said)."""
    from huggingface_hub import hf_hub_download, HfApi
    sim = str(year)[2:]
    have = {f for f in HfApi().list_repo_files(REPO, repo_type="dataset") if f"supply_elas_2_17{sim}" in f}
    out = {p: [] for p in PARAMS}
    with tempfile.TemporaryDirectory() as td:
        for cc in countries:
            for p in PARAMS:
                f = f"capri/results/arm/supply_elas_2_17{sim}{cc}defaulta/{p}.parquet"
                if f not in have:
                    print(f"{year} {cc}: no {p} in the raw set", flush=True)
                    continue
                d = pd.read_parquet(hf_hub_download(REPO, f, repo_type="dataset", local_dir=td))
                if d["special"].fillna("").ne("").any():
                    raise SystemExit(f"{f}: special values")
                if set(d.d4) != {"CAL"}:
                    raise SystemExit(f"{f}: a fourth dimension other than CAL: {sorted(set(d.d4))}")
                out[p].append(pd.DataFrame({"ms": d.d1.values, "x": d.d2.values, "y": d.d3.values,
                                            "value": d.value.astype(float).values}))
    return {p: pd.concat(v, ignore_index=True).sort_values(["ms", "x", "y"], ignore_index=True)
            for p, v in out.items() if v}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--years", default="2030,2040,2050")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    cc = _countries()
    for y in [int(x) for x in a.years.split(",")]:
        for p, t in extract(y, cc).items():
            f = OUT / PARAMS[p].format(year=y)
            if t.duplicated(["ms", "x", "y"]).any():
                raise SystemExit(f"{f}: duplicate rows")
            t.to_csv(f, index=False)
            print(f"{f.relative_to(ROOT)}: {len(t)} rows, {t.ms.nunique()} member states")


if __name__ == "__main__":
    main()
