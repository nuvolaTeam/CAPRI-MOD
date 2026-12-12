r"""CAPRI's straw balance of the regional supply models at 2030 (KNOWN_ISSUES K211): the crops' straw per ha and the
region's on-farm share of the straw, for the balance of the straw fed (FSTR) against the straw produced.

CAPRI's balance (supply/supply_model.gms SUPBAL_ l. 4551-4611 for OMS = STRA, FEDUSE_ l. 789-803 for FEED = FSTR):

    sum_animals FSTR per head x herd / 1000 + v_lossQuant(STRA) = v_feedQuantReg(FSTR)
    v_feedQuantReg(FSTR) + p_exoDemand(DEMD, STRA) = sum_crops level x DATA(crop, STRA, Y) x (1 + technFact) x 0.001
                                                     x (1 - p_onFarmShare(STRA))

with v_lossQuant(STRA) between 0 and infinity in a simulation (supply/prep_sim.gms l. 217-218), p_exoDemand's DEMD
set for MAIF only (capmod/create_sim_ini_gdx.gms l. 322), and p_onFarmShare(RS, STRA) = 0.9 x LOSF / GROF of the
region's straw at the simulation year (supply/pmp.gms l. 41-49; capri_mod/supply/equations/pmp.py p_onFarmShare): the
straw fed is at most the straw produced less 90% of the region's losses, a balance with a slack of 10% of the losses
at the data (its dual, PSHW(STRA), 0 in every region of CAPRI's 2030 reference, up to 38.6 EUR per t in its Green
Deal step).

Source: the raw set nuvolaTeam/capri-mod-raw, capri/results/simini/sim_ini_21730/DATA (CAPRI's 2030 simulation start):
DATA(region, crop, "STRA", "Y") (kg per ha) and DATA(region, "GROF" | "LOSF", "STRA", "Y") (1000 t); with --download
the rows are kept in capri_data/sources/raw/capri/results/sim_ini_21730/straw_items.parquet, so the builder reruns
without it.

Output: capri_data/baselines/capri_greendeal_ref/1730/feed/straw_balance_2030.csv
    region, crop (the model's code), stra_t_ha (t per ha), onfarm_share (p_onFarmShare(STRA)), grof_stra, losf_stra
    (1000 t, the region's)
The usable straw per ha of the balance is stra_t_ha x (1 - onfarm_share) (capri_mod/projection/prices.py).

    python tools/build/build_straw_balance_2030.py [--download]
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
from capri_mod.supply.equations.pmp import p_onFarmShare  # noqa: E402
from _sources_io import read_source, write_source  # noqa: E402  (capri_data/sources: Parquet)

REPO = "nuvolaTeam/capri-mod-raw"
RAW = "capri/results/simini/sim_ini_21730/DATA.parquet"
KEEP = DATA_DIR / "sources" / "raw" / "capri" / "results" / "sim_ini_21730" / "straw_items.parquet"
OUT = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "feed" / "straw_balance_2030.csv"


def _extract(units, mcact) -> pd.DataFrame:
    """sim_ini_21730's DATA rows of the straw at "Y": the crops' straw per ha and the regions' GROF and LOSF (region,
    col, value)."""
    from huggingface_hub import hf_hub_download
    with tempfile.TemporaryDirectory() as td:
        p = Path(hf_hub_download(REPO, RAW, repo_type="dataset", local_dir=td))
        t = pd.read_parquet(p, columns=["d1", "d2", "d3", "d4", "value", "special"])
    t = t[t.d1.isin(units) & (t.d3 == "STRA") & (t.d4 == "Y") & (t.d2.isin(mcact) | t.d2.isin(["GROF", "LOSF"]))]
    if t["special"].fillna("").ne("").any():
        raise SystemExit("sim_ini DATA: special values among the straw rows")
    return pd.DataFrame({"region": t.d1.values, "col": t.d2.values, "value": t.value.astype(float).values})


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true", help="read the raw set (else the kept extract)")
    a = ap.parse_args()
    from capri_mod.data.definitions import CAPRI_TO_MODEL_ACTIVITY
    units = list(read_csv(DATA_DIR / "codes" / "regional_units.csv", keep_default_na=False)["region"])
    mcact = set(read_csv(DATA_DIR / "codes" / "capri" / "MCACT.csv", keep_default_na=False)["code"])
    if a.download:
        write_source(_extract(set(units), mcact), KEEP, index=False)
        print(f"kept {KEEP.relative_to(ROOT)}")
    ex = read_source(KEEP)
    rows = []
    for r, g in ex.groupby("region"):
        v = dict(zip(g.col, g.value))
        grof, losf = float(v.get("GROF", 0.0)), float(v.get("LOSF", 0.0))
        s = p_onFarmShare("STRA", 0.0, 0.0, 0.0, 0.0, LOSF_STRA_RS=losf, GROF_STRA_RS=grof)
        for c, y in v.items():
            if c in ("GROF", "LOSF") or not y:
                continue
            rows.append({"region": r, "crop": CAPRI_TO_MODEL_ACTIVITY.get(c, c), "stra_t_ha": float(y) / 1000.0,
                         "onfarm_share": s, "grof_stra": grof, "losf_stra": losf})
    out = pd.DataFrame(rows).sort_values(["region", "crop"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    to_csv(out, OUT, index=False)
    print(f"wrote {OUT.relative_to(ROOT)}: {len(out)} rows, {out.region.nunique()} units; crops "
          f"{sorted(out.crop.unique())}; onfarm_share median {out.groupby('region').onfarm_share.first().median():.3f}")


if __name__ == "__main__":
    main()
