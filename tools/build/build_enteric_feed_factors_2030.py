r"""CAPRI's own 2030 gross energy of the feeds of its cattle activities, for the cattle's enteric CH4 in 2030 runs
(KNOWN_ISSUES K245; the base year keeps capri_data/2017/environment/enteric_feed_factors.csv,
tools/build/build_enteric_feed_factors.py).

CAPRI's enteric CH4 of a cattle activity is its feeding times p_emisFeed (envind/gases.gms l. 853-855, in the supply
model supply/supply_model.gms l. 3078-3092):

    p_emisFeed(r, act, "T", FEED, "CH4ENT") = Ym / 55.65 x p_emisFeed(r, act, "T", FEED, "GE") x 4.1868
                                              x p_DryMatterContent(r, FEED)                  (gases.gms l. 367-376)

with GE the feed group's p_digestPar(r, CATACT, FEED, "GE") (envind/digestibility.gms l. 217-218). This builder takes
CAPRI's own 2030 values: the raw set's results/permits/res_greendeal_refpol_endotech_all_ini_21730/p_emisFeed.parquet
(the 2030 calibration run of the Green Deal group; its p_emisFeed on CAPRI's 2030 reference rations gives the
reference's CH4ENT exactly, 2 December 2026). Ym is CAPRI's EMISCALC0 value, 0.065 for every cattle activity (the base
year's table; checked here against CH4ENT x 55.65 / (GE x 4.1868 x DM) with sim_ini_21730's member-state DRMA at Y,
within 1e-6 in all records).

Per model region (tools/lib/_model_regions.region_to_capri) and model animal (the cattle of tools/build/
build_ration_trajectory_2030.capri_activities: build_feed_ration.CAPRI_TO_MODEL with the bulls' and heifers'
elementary activities BULL, BULH and HEIL, HEIH, HEIR, which CAPRI's p_emisFeed has, in place of its aggregates BULF
and HEIF, which it has not; the first version of 2 December 2026 took CAPRI_TO_MODEL and so had no bulls and HEIR
alone for the heifers): one row per member (its CAPRI activity, GE as CAPRI's) and one with member "" for the
model animal, GE_f = sum_m L_m x_mf GE_mf / sum_m L_m x_mf over its activities' 2030 data (sim_ini_21730 DATA LEVL and
feed per head at Y; where no member feeds f, the level-weighted mean), so the animal's CH4ENT on CAPRI's data is the
sum of its activities'. A feed without p_emisFeed has no row: CAPRI counts no CH4 for it.

Output: capri_data/baselines/capri_greendeal_ref/1730/environment/enteric_feed_factors_2030.csv
    region, animal, member, feed, ge_mcal_per_kg_dm, ym

    python tools/build/build_enteric_feed_factors_2030.py [--raw RAW_DIR]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "build")]
from _model_regions import region_to_capri  # noqa: E402
from capri_mod.csvio import read_csv  # noqa: E402
from build_feed_ration import CAPRI_TO_MODEL  # noqa: E402
from build_ration_trajectory_2030 import capri_activities  # noqa: E402

OUT = ROOT / "capri_data" / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "enteric_feed_factors_2030.csv"
#: CAPRI's Ym per cattle activity, its EMISCALC0 table (envind/create_rawdat_gascoeff_gdx.gms) as the base year's
#: table carries it (tools/build/build_enteric_feed_factors.py)
YM_TABLE = ROOT / "capri_data" / "2017" / "environment" / "enteric_feed_factors.csv"
RAW_REPO = "nuvolaTeam/capri-mod-raw"
RAW_EMIS = "results/permits/res_greendeal_refpol_endotech_all_ini_21730/p_emisFeed.parquet"
RAW_DATA = "results/simini/sim_ini_21730/DATA.parquet"
#: CAPRI's cattle activities (CATACT, sim_ini_21730's set; envind/gases.gms takes p_emisFeed for them)
CATACT = ("DCOL", "DCOH", "BULL", "BULH", "HEIL", "HEIH", "SCOW", "HEIR", "CAMF", "CAFF", "CAMR", "CAFR")
#: CAPRI's methane per MJ: Ym / 55.65 (MJ per kg CH4) x GE x 4.1868 (MJ per Mcal), gases.gms l. 367-376
MJ_PER_KG_CH4, MJ_PER_MCAL, YM_TOL = 55.65, 4.1868, 1e-6


def raw_file(raw, rel: str) -> Path:
    if raw is not None:
        return Path(raw) / rel
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(RAW_REPO, f"capri/{rel}", repo_type="dataset"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path)
    a = ap.parse_args()
    e = pd.read_parquet(raw_file(a.raw, RAW_EMIS), columns=["d1", "d2", "d3", "d4", "d5", "value"])
    e = e[(e.d3 == "T") & e.d2.isin(CATACT) & e.d5.isin(["GE", "CH4ENT"])]
    p = e.pivot_table(index=["d1", "d2", "d4"], columns="d5", values="value", aggfunc="first").reset_index()
    feeds = sorted(set(p.d4))
    d = pd.read_parquet(raw_file(a.raw, RAW_DATA), columns=["d1", "d2", "d3", "d4", "value"])
    d = d[d.d4 == "Y"]
    dm = d[d.d2 == "DRMA"]
    DM = {(r, f): float(v) for r, f, v in zip(dm.d1, dm.d3, dm.value)}
    # CAPRI's Ym: its EMISCALC0 table's (the base year's table, capri_data/2017/environment/enteric_feed_factors.csv,
    # 0.065 for the cattle), checked against the value its own p_emisFeed and DM content imply in every record
    ymt = {float(v) for v in read_csv(YM_TABLE, keep_default_na=False).ym if v != ""}
    if len(ymt) != 1:
        raise ValueError(f"the base year's table has more than one Ym: {sorted(ymt)}")
    ym0 = ymt.pop()
    p["ms"] = [r[:2] + "000000" if r[:2] != "TU" else "TUR" for r in p.d1]
    dmv = [DM.get((r, f), DM.get((m, f))) for r, m, f in zip(p.d1, p.ms, p.d4)]
    yv = [float(ch4) * MJ_PER_KG_CH4 / (float(ge) * MJ_PER_MCAL * dm_)
          for (ch4, ge, dm_) in zip(p.CH4ENT, p.GE, dmv) if ge and dm_ and ch4 == ch4]
    if not yv or max(abs(v - ym0) for v in yv) > YM_TOL:
        raise ValueError(f"CAPRI's implied Ym is not the table's {ym0}: {min(yv)} ... {max(yv)}")
    GE = {(r, act, f): float(g) for r, act, f, g in zip(p.d1, p.d2, p.d4, p.GE) if g == g and g > 0}
    w = d[d.d2.isin(CATACT) & (d.d3.isin(feeds) | (d.d3 == "LEVL"))]
    W = {(r, act, it): float(v) for r, act, it, v in zip(w.d1, w.d2, w.d3, w.value)}
    acts_of = {}
    for c, an in capri_activities(CAPRI_TO_MODEL).items():
        if c in CATACT:
            acts_of.setdefault(an, []).append(c)
    rows = []
    for reg, c in sorted(region_to_capri().items()):
        for an, acts in sorted(acts_of.items()):
            have = [x for x in acts if any((c, x, f) in GE for f in feeds)]
            if not have:
                continue
            for x in have:
                for f in feeds:
                    if (c, x, f) in GE:
                        rows.append((reg, an, x, f, repr(GE[(c, x, f)]), repr(ym0)))
            for f in feeds:
                num = den = 0.0
                for x in have:
                    if (c, x, f) in GE:
                        wt = W.get((c, x, "LEVL"), 0.0) * W.get((c, x, f), 0.0)
                        num += wt * GE[(c, x, f)]
                        den += wt
                if den <= 0:
                    lv = [(W.get((c, x, "LEVL"), 0.0), GE[(c, x, f)]) for x in have if (c, x, f) in GE]
                    s = sum(l_ for l_, _ in lv)
                    if not lv or s <= 0:
                        continue
                    num, den = sum(l_ * g for l_, g in lv), s
                rows.append((reg, an, "", f, repr(num / den), repr(ym0)))
    out = pd.DataFrame(rows, columns=["region", "animal", "member", "feed", "ge_mcal_per_kg_dm", "ym"])
    out = out.sort_values(["region", "animal", "member", "feed"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT, index=False, lineterminator="\n")
    print(f"{OUT.relative_to(ROOT)}: {out.region.nunique()} regions, {len(out)} rows; Ym {ym0}; "
          f"animals {dict(out[out.member == ''].groupby('animal').region.nunique())}")


if __name__ == "__main__":
    main()
