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

The milk feeds FMIL (KNOWN_ISSUES K247): CAPRI's bulk GE is its products' GE weighted by the member state's feed use
times dry matter (digestibility.gms l. 197-218); under %MLK_DISAGG% YES (sets.gms) FMIL's products include WMIO, WHEP
and CASE, the parts of whole milk powder, which have no composition in def_digestibility.gms's table and no default
product (DEF_PRD, l. 43-55), so their GE is 0: FMIL's GE 0.0007 (UK) to 4.31 (PL) Mcal per kg DM where whey powder
dominates the feed use. The builder recomputes FMIL's GE with CAPRI's statements (tools/lib/_capri_digest.py row_comp,
bulk_values; equations/digestibility.py p_digestPar_GE) on sim_ini_21730's data at Y, checks that it gives CAPRI's
p_emisFeed value in every region (CAPRI_FMIL_TOL), and writes beside it ge_similar_products_mcal_per_kg_dm: the same
with the three products given a default product (capri_data/codes/model_default_products.csv: WMIO WMIP's
composition, WHEP the whey row's, CASE skimmed milk powder's); the other feeds' GE in both columns CAPRI's.
environment.milk_products_ge chooses the column ("capri" the default).

Output: capri_data/baselines/capri_greendeal_ref/1730/environment/enteric_feed_factors_2030.csv
    region, animal, member, feed, ge_mcal_per_kg_dm, ym, ge_similar_products_mcal_per_kg_dm

    python tools/build/build_enteric_feed_factors_2030.py [--raw RAW_DIR]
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
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "build")]
from _model_regions import region_to_capri  # noqa: E402
from capri_mod.csvio import read_csv  # noqa: E402
from build_feed_ration import CAPRI_TO_MODEL  # noqa: E402
from build_ration_trajectory_2030 import capri_activities  # noqa: E402

OUT = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "enteric_feed_factors_2030.csv"
#: CAPRI's Ym per cattle activity, its EMISCALC0 table (envind/create_rawdat_gascoeff_gdx.gms) as the base year's
#: table carries it (tools/build/build_enteric_feed_factors.py)
YM_TABLE = DATA_DIR / "2017" / "environment" / "enteric_feed_factors.csv"
RAW_REPO = "nuvolaTeam/capri-mod-raw"
RAW_EMIS = "results/permits/res_greendeal_refpol_endotech_all_ini_21730/p_emisFeed.parquet"
RAW_DATA = "results/simini/sim_ini_21730/DATA.parquet"
#: CAPRI's cattle activities (CATACT, sim_ini_21730's set; envind/gases.gms takes p_emisFeed for them)
CATACT = ("DCOL", "DCOH", "BULL", "BULH", "HEIL", "HEIH", "SCOW", "HEIR", "CAMF", "CAFF", "CAMR", "CAFR")
#: CAPRI's methane per MJ: Ym / 55.65 (MJ per kg CH4) x GE x 4.1868 (MJ per Mcal), gases.gms l. 367-376
MJ_PER_KG_CH4, MJ_PER_MCAL, YM_TOL = 55.65, 4.1868, 1e-6
#: the recomputed FMIL GE against CAPRI's p_emisFeed, relative (K247; 2 December 2026: within 1e-12)
CAPRI_FMIL_TOL = 1e-9
DEFAULTS = DATA_DIR / "codes" / "model_default_products.csv"


def fmil_ge(T: dict, D: dict, c: str, ms: str, rows: list) -> float:
    """FMIL's gross energy in region c, CAPRI's statements (digestibility.gms l. 41-100 for the products, l. 134-136
    their GE, l. 197-218 the bulk): the products' composition T (CAPRI's table with DEF_PRD, tools/lib/_capri_digest
    .table, or with the model's defaults too), CAPRI's data D at Y."""
    import _capri_digest as cd
    from capri_mod.supply.equations.digestibility import p_digestPar_GE
    P = cd.row_comp({r: T.get(r, {}) for r in set(rows) | {"GRPS", "LGPS", "GRSI", "LGSI", "GRHA", "LGHA"}},
                    D, ms, c, 0.0, 0.05)
    for r in rows:
        p_ = P.get(r, {})
        p_["GE"] = p_digestPar_GE(p_.get("CP", 0.0), p_.get("FAT", 0.0), p_.get("ASH", 0.0), p_.get("CAT", 0.0))
    return cd.bulk_values(P, D, ms, c, rows, ("GE",))["GE"]


def with_defaults(T: dict) -> dict:
    """CAPRI's table with the model's default products filled as DEF_PRD fills (digestibility.gms l. 37-38): a
    product's missing items from its default's."""
    out = {k: dict(v) for k, v in T.items()}
    for r in read_csv(DEFAULTS, keep_default_na=False).itertuples(index=False):
        for item, v in T.get(r.default, {}).items():
            if not out.setdefault(r.feed, {}).get(item):
                out[r.feed][item] = v
    return out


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
    from capri_mod.data.definitions import capri_ms
    p["ms"] = [capri_ms(r) for r in p.d1]
    dmv = [DM.get((r, f), DM.get((m, f))) for r, m, f in zip(p.d1, p.ms, p.d4)]
    yv = [float(ch4) * MJ_PER_KG_CH4 / (float(ge) * MJ_PER_MCAL * dm_)
          for (ch4, ge, dm_) in zip(p.CH4ENT, p.GE, dmv) if ge and dm_ and ch4 == ch4]
    if not yv or max(abs(v - ym0) for v in yv) > YM_TOL:
        raise ValueError(f"CAPRI's implied Ym is not the table's {ym0}: {min(yv)} ... {max(yv)}")
    GE = {(r, act, f): float(g) for r, act, f, g in zip(p.d1, p.d2, p.d4, p.GE) if g == g and g > 0}
    # FMIL recomputed with CAPRI's statements (checked against CAPRI's own value) and with the model's defaults (K247)
    import _capri_digest as cd
    from capri_mod.data.definitions import capri_pairs
    fmil_rows = sorted(r for f, r in capri_pairs("FEED_TO_O") if f == "FMIL")
    dd = d[d.d2.isin(["DRMA", "FIDI", "CRPR", "FEDM", "INTF"])]
    DD = {(r, c_, w_): float(v) for r, c_, w_, v in zip(dd.d1, dd.d2, dd.d3, dd.value)}
    T0 = cd.table()
    T1 = with_defaults(T0)
    GE_SIM = {}
    for c in sorted({r for (r, _a, f) in GE if f == "FMIL"}):
        ms = capri_ms(c)
        capri = {GE[(c, x, "FMIL")] for x in CATACT if (c, x, "FMIL") in GE}
        own = fmil_ge(T0, DD, c, ms, fmil_rows)
        if any(abs(own - v) > CAPRI_FMIL_TOL * max(1.0, abs(v)) for v in capri):
            raise ValueError(f"FMIL's GE in {c}: the recomputation {own} is not CAPRI's {sorted(capri)}")
        GE_SIM[c] = fmil_ge(T1, DD, c, ms, fmil_rows)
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
            def sim(x, f):                                # the GE with the model's default products (K247)
                return GE_SIM.get(c, GE[(c, x, f)]) if f == "FMIL" else GE[(c, x, f)]
            for x in have:
                for f in feeds:
                    if (c, x, f) in GE:
                        rows.append((reg, an, x, f, repr(GE[(c, x, f)]), repr(ym0), repr(sim(x, f))))
            for f in feeds:
                num = num_s = den = 0.0
                for x in have:
                    if (c, x, f) in GE:
                        wt = W.get((c, x, "LEVL"), 0.0) * W.get((c, x, f), 0.0)
                        num += wt * GE[(c, x, f)]
                        num_s += wt * sim(x, f)
                        den += wt
                if den <= 0:
                    lv = [(W.get((c, x, "LEVL"), 0.0), GE[(c, x, f)], sim(x, f)) for x in have if (c, x, f) in GE]
                    s_ = sum(l_ for l_, _, _ in lv)
                    if not lv or s_ <= 0:
                        continue
                    num, num_s, den = sum(l_ * g for l_, g, _ in lv), sum(l_ * g for l_, _, g in lv), s_
                rows.append((reg, an, "", f, repr(num / den), repr(ym0), repr(num_s / den)))
    out = pd.DataFrame(rows, columns=["region", "animal", "member", "feed", "ge_mcal_per_kg_dm", "ym",
                                      "ge_similar_products_mcal_per_kg_dm"])
    out = out.sort_values(["region", "animal", "member", "feed"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT, index=False, lineterminator="\n")
    fm = out[(out.feed == "FMIL") & (out.member == "")]
    print(f"FMIL GE (K247): CAPRI's {fm.ge_mcal_per_kg_dm.astype(float).min():.4f}-"
          f"{fm.ge_mcal_per_kg_dm.astype(float).max():.4f}, with the model's default products "
          f"{fm.ge_similar_products_mcal_per_kg_dm.astype(float).min():.4f}-"
          f"{fm.ge_similar_products_mcal_per_kg_dm.astype(float).max():.4f} Mcal per kg DM; recomputation = CAPRI's in "
          f"{len(GE_SIM)} regions")
    print(f"{OUT.relative_to(ROOT)}: {out.region.nunique()} regions, {len(out)} rows; Ym {ym0}; "
          f"animals {dict(out[out.member == ''].groupby('animal').region.nunique())}")


if __name__ == "__main__":
    main()
