r"""CAPRI's "Y" data of GWPN2OLEA_'s manure terms in the regional supply model (supply/supply_model.gms l. 3819-3866):
the crops' manure share p_share_NMAN(RU, MCACT, "Y"). The row's other "Y" item, DATA(RU, "MTRADE", "NITF", "Y") in
term (d), is not in sim_ini_21730's DATA (no record), and CAPRI sets DATA(.., "MTRADE", ..) only in its reports
(reports/calc_nbalance.gms l. 175, calc_nbalance_for_gases.gms l. 96-103, from the solution's trade, with SIMY in a
simulation) and in capdis: so at "Y" it is 0 and the term drops out of CAPRI's simulation row, as read.

CAPRI's GAMS (envind/gases.gms l. 48-52, run with %1 = "Y" before the simulation, capmod.gms l. 1139):

          p_share_NMAN(RU,MCACT,%1) $ (DATA(RU,MCACT,"LEVL",%1) and DATA(RU,MCACT,"NMAN",%1)) =

        * ---  Share of the N from manure which is applied to the crop MCACT divided by the LEVL of MCACT

                                         DATA(RU,MCACT,"NMAN",%1)
                                        /sum(MCACT1,DATA(RU,MCACT1,"NMAN",%1) * DATA(RU,MCACT1,"LEVL",%1));

In this project's notation: per regional unit r and crop c of CAPRI's MCACT (capri_data/codes/capri/MCACT.csv) with
both LEVL and NMAN at "Y", share_c = NMAN_c / sum_c' NMAN_c' LEVL_c' (NMAN kg N per ha, LEVL 1000 ha: share per 1000
ha, so sum_c LEVL_c share_c = 1 at "Y"); the crop codes as the model's (CAPRI_TO_MODEL_ACTIVITY: CAPRI's MAIZ and TWIN
the model's codes too since 4 December 2026, CORN and WINE before). Departures from CAPRI: none (the data as CAPRI's
simulation reads them).

Input, from the raw set nuvolaTeam/capri-mod-raw (a local copy of its capri/ folder with --raw, else downloaded;
huggingface_hub, its own token file, never printed): results/simini/sim_ini_21730/DATA.parquet (CAPRI's 2030
simulation start, its DATA at "Y").

Output: capri_data/baselines/capri_greendeal_ref/1730/environment/leaching_row_share_nman_2030.csv (capri_region,
crop, share_nman: per 1000 ha).

    python tools/build/build_leaching_row_2030.py [--raw RAW_DIR]
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))

from capri_mod.csvio import read_csv  # noqa: E402

ENV = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment"
OUT_SHARE = ENV / "leaching_row_share_nman_2030.csv"
RAW_REPO = "nuvolaTeam/capri-mod-raw"
RAW_DATA = "results/simini/sim_ini_21730/DATA.parquet"


def raw_file(raw, rel):
    """A file of the raw set's capri/ folder: the local copy's, else downloaded."""
    if raw is not None:
        return Path(raw) / rel
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(RAW_REPO, f"capri/{rel}", repo_type="dataset"))


def p_share_NMAN(nman, levl):
    """gases.gms l. 48-52: {crop: NMAN_c / sum_c' NMAN_c' LEVL_c'} over the crops with both LEVL and NMAN (non-zero),
    for one region; {} where the sum is not positive."""
    keep = {c: (float(nman[c]), float(levl[c])) for c in nman if c in levl and float(nman[c]) and float(levl[c])}
    den = sum(n * l_ for n, l_ in keep.values())
    return {c: n / den for c, (n, _) in keep.items()} if den > 0 else {}


def main():
    import argparse
    from capri_mod.data.definitions import CAPRI_TO_MODEL_ACTIVITY
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path)
    a = ap.parse_args()
    mcact = set(read_csv(DATA_DIR / "codes" / "capri" / "MCACT.csv", keep_default_na=False)["code"])
    units = set(read_csv(DATA_DIR / "codes" / "regional_units.csv", keep_default_na=False)["region"])
    t = pd.read_parquet(raw_file(a.raw, RAW_DATA), columns=["d1", "d2", "d3", "d4", "value", "special"])
    t = t[t.d1.isin(units) & (t.d4 == "Y")]
    crops = t[t.d2.isin(mcact) & t.d3.isin(["NMAN", "LEVL"])]
    if crops["special"].fillna("").ne("").any():
        raise ValueError("sim_ini DATA: special values among the crops' NMAN and LEVL at Y")
    rows = []
    for r, g in crops.groupby("d1"):
        nm = dict(zip(g[g.d3 == "NMAN"].d2, g[g.d3 == "NMAN"].value))
        lv = dict(zip(g[g.d3 == "LEVL"].d2, g[g.d3 == "LEVL"].value))
        for c, s in sorted(p_share_NMAN(nm, lv).items()):
            rows.append((r, CAPRI_TO_MODEL_ACTIVITY.get(c, c), repr(float(s))))
    sh = pd.DataFrame(rows, columns=["capri_region", "crop", "share_nman"])
    ENV.mkdir(parents=True, exist_ok=True)
    sh.to_csv(OUT_SHARE, index=False, lineterminator="\n")
    print(f"{OUT_SHARE.relative_to(ROOT)}: {sh.capri_region.nunique()} units, {len(sh)} rows")


if __name__ == "__main__":
    main()
