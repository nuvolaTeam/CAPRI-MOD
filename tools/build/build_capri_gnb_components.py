"""CAPRI's regional gross nitrogen balance components, 2030 reference (kg N per ha).

Source: CAPRI 2030 Green Deal reference results, res_2_1730greendeal_refdefaulta (dataOut, rows
'perHa'.<item>.'NITF'.'2030'), supplied by the project lead (uploads, zipped csv dump). Items:
MINFER (mineral fertiliser), EXCRET (excretion), BIOFIX, ATMOSD, CRESID (crop residues, input),
EXPPRD (removal with products incl. residues), MTRADE (manure net export), IMPORT, GASTOT, SURTOT,
nutNed_cres_unavailable_perha and nutNed_cres_loss_gasRunTot_perha (residue and deposition N not
available to crops, NUTNED_); fertDist_excr_perha, nutNed_excr_unavailable_perha, fertDist_mine_perha and
nutNed_mine_loss_gasRunTot_perha (manure and mineral N delivered to crops and the parts not available,
NUTNED_: manure availability, mineral efficiency and manure applied per ha for CAPRI's endogenous
availability factor, fert/endoManAvail.gms)
(= MINFER + EXCRET + BIOFIX + ATMOSD + CRESID - EXPPRD - MTRADE; supply_model.gms e_SURTOTHa).

Output: capri_data/baselines/capri_greendeal_ref/1730/environment/capri_gnb_components_2030.csv (capri_region, item, kg_n_per_ha)
Usage: python tools/build/build_capri_gnb_components.py <zip of res_2_1730greendeal_refdefaulta>

At the base year (--year 2017; KNOWN_ISSUES K252, KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md), the same
items for a base-year run (CAPRI's ex-post mode), per ha of CAPREG's 2017 UAAR:
- the balance items MINFER, EXCRET, BIOFIX, ATMOSD, CRESID, EXPPRD, IMPORT, GASTOT, SURTOT: CAPREG's 2017 balance
  (DATA2(r, item, "NITF", "Y") of res_17<CC>, kg N per ha of UAAR: EXCRET x UAAR equals CAPREG's sum of LEVL x MANN);
  MTRADE: p_priorMTrade(r, "postMode", "MANN", "BAS") (CAPREG reports none) over the UAAR;
- the fertiliser report's items (reports/fert_dist_results.gms l. 60-140, 370-390: per ha = the region's total over the
  UAAR): fertDist_excr, fertDist_mine = the sums over the groups of p_priFertDist(r, "postMode", EXCR | MINE, NITF,
  g, "BAS") (CAPRI's ex-post fertDistPriorYear "bas"); nutNed_excr_unavailable = -(1 - p_priNutAvailFact(r, "postMode",
  "EXCR", "MANN", "BAS")) fertDist_excr; nutNed_mine_loss_gasRunTot = -(1 - v_emiLoss(NETF, N, GasRunTot)) part, the
  reference's loss share of mineral N (ScenYear 2020 factors at every simulation year after 2010,
  capmod/create_sim_ini_gdx.gms l. 176-178); the residues' terms on the arable pool p_priFertDist CRES at "BAS" (groups
  other than PERM_NGRP) plus the permanent crops' own residues, CAPREG's LEVL x MANN of GRAE, GRAI and the permanent
  crops: nutNed_cres_loss_gasRunTot = -s x the residues, s = v_emiLoss(NETF, N2O, GasTot) the reference's (loss over
  residues), nutNed_cres_unavailable = -(1 - s)(1 - p_priNutAvailFact(r, "postMode", "CRES", "MANN", "BAS")) x the
  residues. Checked at 2030 on the reference: the per-ha flows from the priors within 0.4% (median 1.3e-6), the
  residues' availability = p_priNutAvailFact within 3.8e-8.
The records are kept as capri_data/sources/raw/capri/results/capreg/gnb_components_bas.parquet; --download reads the raw
set (CAPREG's res_17<CC>, priFertDist_<CC>1730defaulta, the reference's dataOut for s and the mineral loss share).
Output: capri_data/2017/environment/capri_gnb_components_2017.csv.

    python tools/build/build_capri_gnb_components.py --year 2017 [--download]
"""
import csv
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT / "tools" / "lib"))
from paths import data_year  # noqa: E402  (the year folders of capri_data)
OUT = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment" / "capri_gnb_components_2030.csv"
ITEMS = {"MINFER", "EXCRET", "BIOFIX", "ATMOSD", "CRESID", "EXPPRD", "MTRADE", "IMPORT", "GASTOT", "SURTOT"}
def balance_patterns(year: int = 2030):
    """The balance items per ha at the simulation year, and the residue (and deposition) N not available to crops,
    NUTNED_ (kg/ha of UAA)."""
    per_ha = re.compile(r"'([^']+)'\.'perHa'\.'([^']+)'\.'NITF'\.'" + str(year) + r"'\s+([-0-9.eE+]+)")
    unavailable = re.compile(r"'([^']+)'\.'(nutNed_cres_unavailable_perha|nutNed_cres_loss_gasRunTot_perha|fertDist_excr_perha|"
                             r"nutNed_excr_unavailable_perha|fertDist_mine_perha|nutNed_mine_loss_gasRunTot_perha)'\.'AGGT'\.'NITF'\.'"
                             + str(year) + r"'\s+([-0-9.eE+]+)")
    return per_ha, unavailable


def _listing_lines(src):
    """The reference listing's lines: the one member of the delivered zip, or a plain listing (2040, 2050)."""
    if zipfile.is_zipfile(src):
        with zipfile.ZipFile(src) as z:
            with z.open(z.namelist()[0]) as fh:
                for raw in fh:
                    yield raw.decode("latin-1")
    else:
        with open(src, "rb") as fh:
            for raw in fh:
                yield raw.decode("latin-1")


def main(src, year: int = 2030):
    PAT, PAT2 = balance_patterns(year)
    OUT = data_year(year) / "environment" / f"capri_gnb_components_{year}.csv"
    rows = []
    for line in _listing_lines(src):
        if "nutNed_" in line or "fertDist_" in line:
            m = PAT2.match(line)
            if m:
                rows.append([m.group(1), m.group(2), float(m.group(3))])
            continue
        if "'perHa'" not in line:
            continue
        m = PAT.match(line)
        if m and m.group(2) in ITEMS:
            rows.append([m.group(1), m.group(2), float(m.group(3))])
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["capri_region", "item", "kg_n_per_ha"]); w.writerows(rows)
    print(len(rows), "rows ->", OUT.name)


KEEP_BAS = DATA_DIR / "sources" / "raw" / "capri" / "results" / "capreg" / "gnb_components_bas.parquet"
#: CAPRI's permanent crop groups (PERM_NGRP: GRAS, PERM) and their crops (supply/define_ngrp_sets.gms)
PERM_NGRP = {"GRAS", "PERM"}
PERM_CROPS = ("GRAE", "GRAI", "OLIV", "TABO", "TAGR", "TWIN", "CITR", "APPL")
GNB_ITEMS = ("MINFER", "EXCRET", "BIOFIX", "ATMOSD", "CRESID", "EXPPRD", "IMPORT", "GASTOT", "SURTOT")


def extract_bas():
    """region, item, value: CAPREG's 2017 balance items, UAAR, permanent crops' residues (kt); the priors' flows at BAS
    (t), availabilities at BAS, MTRADE at BAS; the reference's residue N2O share and mineral loss share."""
    import tempfile
    import pandas as pd
    from huggingface_hub import snapshot_download
    rows = []
    add = lambda r, i, v: rows.append((r, i, float(v)))
    with tempfile.TemporaryDirectory() as td:
        d = Path(snapshot_download("nuvolaTeam/capri-mod-raw", repo_type="dataset", local_dir=td, allow_patterns=[
            "capri/results/capreg/res_17*/DATA2.parquet",
            "capri/results/fert/priFertDist_*1730defaulta/p_priFertDist.parquet",
            "capri/results/fert/priFertDist_*1730defaulta/p_priNutAvailFact.parquet",
            "capri/results/fert/priFertDist_*1730defaulta/p_priorMTrade.parquet",
            "capri/results/capmod/res_2_1730greendeal_refdefaulta/dataOut.parquet"]))
        for f in sorted((d / "capri" / "results" / "capreg").glob("res_17*")):
            t = pd.read_parquet(f / "DATA2.parquet")
            t = t[(t.d4 == "Y") & (t.special.fillna("") == "")]
            for r, i, v in t[t.d2.isin(GNB_ITEMS) & (t.d3 == "NITF")][["d1", "d2", "value"]].itertuples(index=False):
                add(r, i, v)
            for r, v in t[(t.d2 == "UAAR") & (t.d3 == "LEVL")][["d1", "value"]].itertuples(index=False):
                add(r, "UAAR", v)
            pc = t[t.d2.isin(PERM_CROPS) & t.d3.isin(["LEVL", "MANN"])].pivot_table(
                index=["d1", "d2"], columns="d3", values="value", aggfunc="first").fillna(0.0)
            if len(pc):
                for r, v in ((pc["LEVL"] * pc["MANN"]).groupby(level=0).sum() / 1000.0).items():
                    add(r, "perm_cres_kt", v)
        for f in sorted((d / "capri" / "results" / "fert").glob("priFertDist_*1730defaulta")):
            p = pd.read_parquet(f / "p_priFertDist.parquet")
            p = p[(p.d2 == "postMode") & (p.d4 == "NITF") & (p.d6 == "BAS") & ~((p.d3 == "CRES") & p.d5.isin(PERM_NGRP))]
            for (r, src), v in p.groupby(["d1", "d3"]).value.sum().items():
                add(r, f"postMode_{src}_t", v)
            a = pd.read_parquet(f / "p_priNutAvailFact.parquet")
            a = a[(a.d2 == "postMode") & (a.d4 == "MANN") & (a.d5 == "BAS")]
            for r, src, v in a[["d1", "d3", "value"]].itertuples(index=False):
                add(r, f"avail_{src}", v)
            m = pd.read_parquet(f / "p_priorMTrade.parquet")
            m = m[(m.d2 == "postMode") & (m.d3 == "MANN") & (m.d4 == "BAS")]
            for r, v in m[["d1", "value"]].itertuples(index=False):
                add(r, "MTRADE_kt", v)
        import pyarrow.parquet as pq
        o = pq.read_table(d / "capri" / "results" / "capmod" / "res_2_1730greendeal_refdefaulta" / "dataOut.parquet",
                          columns=["d1", "d2", "d3", "d4", "d5", "value"],
                          filters=[("d3", "=", "AGGT"), ("d4", "=", "NITF"), ("d5", "=", "2030"),
                                   ("d2", "in", ["fertDist_cres", "perm_cres", "nutNed_cres_loss_gasRunTot",
                                                 "fertDist_mine", "nutNed_mine_loss_gasRunTot"])]).to_pandas()
        o = o.pivot_table(index="d1", columns="d2", values="value", aggfunc="first")
        res = o["fertDist_cres"].fillna(0) + o["perm_cres"].fillna(0)
        for r, v in (-o["nutNed_cres_loss_gasRunTot"] / res).dropna().items():
            add(r, "s_cres_n2o", v)
        for r, v in (-o["nutNed_mine_loss_gasRunTot"] / o["fertDist_mine"]).dropna().items():
            add(r, "mine_loss_share", v)
    return pd.DataFrame(rows, columns=["region", "item", "value"]).sort_values(["region", "item"]).reset_index(drop=True)


def main_bas(download: bool) -> None:
    import pandas as pd
    sys.path.insert(0, str(ROOT / "tools" / "lib"))
    from _sources_io import read_source, write_source
    if download:
        KEEP_BAS.parent.mkdir(parents=True, exist_ok=True)
        write_source(extract_bas(), KEEP_BAS, index=False)
        print(f"kept {KEEP_BAS.relative_to(ROOT)}")
    b = read_source(KEEP_BAS)
    v = {(r, i): float(x) for r, i, x in zip(b.region, b.item, b.value)}
    # the regions of the 2030 file (CAPRI's report regions)
    with open(OUT) as fh:
        regions = sorted({row["capri_region"] for row in csv.DictReader(fh)})
    rows, skipped = [], []
    for r in regions:
        u = v.get((r, "UAAR"), 0.0)
        if u <= 0:
            skipped.append(r)
            continue
        per = lambda kt: kt * 1000.0 / u                      # 1000 t over 1000 ha -> kg per ha
        for it in GNB_ITEMS:
            if (r, it) in v:
                rows.append([r, it, v[(r, it)]])
        if (r, "MTRADE_kt") in v:
            rows.append([r, "MTRADE", per(v[(r, "MTRADE_kt")])])
        ex, mi = per(v.get((r, "postMode_EXCR_t"), 0.0) / 1000.0), per(v.get((r, "postMode_MINE_t"), 0.0) / 1000.0)
        cres = v.get((r, "postMode_CRES_t"), 0.0) / 1000.0 + v.get((r, "perm_cres_kt"), 0.0)
        s_, ml = v.get((r, "s_cres_n2o")), v.get((r, "mine_loss_share"))
        if (r, "postMode_EXCR_t") in v:
            rows.append([r, "fertDist_excr_perha", ex])
            if (r, "avail_EXCR") in v:
                rows.append([r, "nutNed_excr_unavailable_perha", -(1.0 - v[(r, "avail_EXCR")]) * ex])
        if (r, "postMode_MINE_t") in v:
            rows.append([r, "fertDist_mine_perha", mi])
            if ml is not None:
                rows.append([r, "nutNed_mine_loss_gasRunTot_perha", -ml * mi])
        if s_ is not None and cres > 0:
            rows.append([r, "nutNed_cres_loss_gasRunTot_perha", -s_ * per(cres)])
            if (r, "avail_CRES") in v:
                rows.append([r, "nutNed_cres_unavailable_perha", -(1.0 - s_) * (1.0 - v[(r, "avail_CRES")]) * per(cres)])
    out = DATA_DIR / "2017" / "environment" / "capri_gnb_components_2017.csv"
    with open(out, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["capri_region", "item", "kg_n_per_ha"]); w.writerows(rows)
    print(len(rows), "rows ->", out.name, f"({len(regions) - len(skipped)} regions; without a 2017 UAAR: {skipped})")


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("src", nargs="?", help="CAPRI's reference listing of the year (the zip of res_2_1730greendeal_refdefaulta"
                                           " for 2030; default: paths.reference_dataout)")
    ap.add_argument("--year", type=int, default=2030, choices=(2017, 2030, 2040, 2050))
    ap.add_argument("--download", action="store_true")
    a = ap.parse_args()
    if a.year == 2017:
        main_bas(a.download)
    else:
        from paths import reference_dataout
        main(a.src or reference_dataout(a.year), a.year)
