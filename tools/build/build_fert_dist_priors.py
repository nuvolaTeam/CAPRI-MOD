"""CAPRI's priors for the inner fertiliser distribution model (supply/set_fert_priors.gms, simulation mode).

In a simulation CAPRI reads the priors from its fertiliser calibration with sourceStat = postMode (supply/
prep_sim.gms): for every region, crop group NGRP and source distPos (MINE mineral, EXCR manure, CRES crop
residues and deposition) the prior mode is the posterior mode PER HECTARE of the baseline times the group's area,
and the accuracy (mode / standard deviation) is the calibration's. The gamma density then has
  var = (mode / accuracy)^2,  beta = (mode + sqrt(mode^2 + 4 var)) / (2 var),  alpha = beta^2 var.

Source: CAPRI's 2030 Green Deal reference results (res_2_1730greendeal_refdefaulta, dataOut): per CAPRI region the
flows to each crop, fertDist_mine / fertDist_excr / fertDist_cres (1000 t N; summed to the groups - the dump's rows
named CERE, PERM, GRAS are reporting aggregates over a different crop set, not the NGRP groups), the crop areas
(LEVL) and the region's mineral losses and manure N not available (AGGT, kg/ha) - the baseline's posterior; kept
as capri_data/sources/raw/capri/results/res_2_1730greendeal_refdefaulta/fert_dist_dataout_2030.parquet. Per hectare these ARE CAPRI's posterior modes:
the priFertDist results at hand (DE, FR, NL, BL, DK, IT; priFertDist_<MS>1730defaulta) carry the same values
(postModePerHa, 2030) and accuracy 1 for every region, group and source; this builder checks both.

Crop groups (supply/define_ngrp_sets.gms, NMINREST off): WHEA (SWHE, DWHE), BARL, MAIZ, CERE (RYEM, OATS, OCER),
RAPN (RAPE, NONF), SUNF, SOYA, PULS, POTA, SUGB, MAIF, ROOF, OFAR, GRAS (GRAE, GRAI; permanent), VEGE (TOMA, OVEG,
FLOW, OCRO, OFRU), PERM (OLIV, TABO, TAGR, TWIN, CITR, APPL; permanent), OAFC (every other crop). Permanent groups
take no crop residues from the arable pool (fertDistCres_).

Outputs (capri_data/2017/environment/)
  fert_dist_priors_2030.csv       capri_region (CAPRI code), level (ru: CAPRI's region; nuts0: the country, for
                                  model regions without a CAPRI region), ngrp, perm, area_kha, mine_kg_ha, excr_kg_ha,
                                  cres_kg_ha, accuracy, mine_eff, excr_avail
  fert_dist_crop_groups_2030.csv  capri_region, model_crop, ngrp, share   (model crop -> CAPRI group, area shares;
                                  OFAR and ROOF their own since 7 November 2026)

At the base year (--year 2017; KNOWN_ISSUES K252, KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md): CAPRI's
ex-post mode reads its fertiliser calibration at "bas" (capmod/load_fert_baseline.gms l. 140-141: fertDistPriorYear
"bas"), so the priors are the posterior modes per ha at "BAS" of the same priFertDist results (p_priFertDist
postModePerHa, accuracy; the raw set's capri/results/fert/priFertDist_<CC>1730defaulta: the "BAS" records are the base
year's own, the same in the 2040 baseline's files) and the manure availability its p_priNutAvailFact("postMode", "EXCR",
"MANN", "BAS") (at 2030 this equals the dataOut's 1 + unavailable / delivered in all 250 regions, within 1.7e-6). The
areas and the crop groups' members are CAPREG's 2017 levels (DATA2 "LEVL" at "Y" of capri/results/capreg/res_17<CC>,
CAPMOD's "BAS"), summed over the group's crop activities (not CAPREG's SETA aggregate: CAPRI's CACT_TO_NGRP(MCACT,
NGRP), reports/fert_dist_results.gms l. 333-334); a country's row (level nuts0) sums its regions' flows (posterior mode
per ha x area) over their areas, as the dataOut's country rows. The mineral efficiency (1 - v_emiLoss(NETF, N,
GasRunTot)) is CAPREG's 2017 (1 - (GASMIN + RUNMIN) / MINFER, DATA2 at "Y"; the mineral fertilisers' mix moves it
between years, Romania's loss share 0.154 at 2017 against 0.143 at 2030; with it NUTNED_ closes at the base year's
posterior, tools/build/build_npk_balance_2030.py --year 2017), the 2030 extract's where CAPREG has none. (Until 4
December 2026, 14:40, the 2030 extract's everywhere, taken for year-independent, and SETA counted in the areas.) The
records used are kept as
capri_data/sources/raw/capri/results/fert/fert_dist_priors_bas.parquet; --download reads the raw set.
Outputs: capri_data/2017/environment/fert_dist_priors_2017.csv, fert_dist_crop_groups_2017.csv (the same columns).

    python tools/build/build_fert_dist_priors.py [--raw DIR]      # DIR: a local copy of the raw set's capri/ folder
    python tools/build/build_fert_dist_priors.py --year 2017 [--download]
"""
from __future__ import annotations
import argparse
from pathlib import Path

import pandas as pd

import functools as _ft
import sys  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
ENV = DATA_DIR / "2017" / "environment"
ENV30 = DATA_DIR / "baselines" / "capri_greendeal_ref" / "1730" / "environment"   # the 2030 outputs (DATA_LAYOUT step (b))
GROUP = {"SWHE": "WHEA", "DWHE": "WHEA", "BARL": "BARL", "MAIZ": "MAIZ", "RYEM": "CERE", "OATS": "CERE",
         "OCER": "CERE", "RAPE": "RAPN", "NONF": "RAPN", "SUNF": "SUNF", "SOYA": "SOYA", "PULS": "PULS",
         "POTA": "POTA", "SUGB": "SUGB", "MAIF": "MAIF", "ROOF": "ROOF", "OFAR": "OFAR", "GRAE": "GRAS",
         "GRAI": "GRAS", "TOMA": "VEGE", "OVEG": "VEGE", "FLOW": "VEGE", "OCRO": "VEGE", "OFRU": "VEGE",
         "OLIV": "PERM", "TABO": "PERM", "TAGR": "PERM", "TWIN": "PERM", "CITR": "PERM", "APPL": "PERM"}
PERM_NGRP = {"GRAS", "PERM"}
#: aggregates in the extract (not activities)
AGGREGATES = {"AGGT", "ARAB", "CERE", "FODD", "OAR1", "OILS", "PERM", "SETF", "UAAR", "GRAS"}
#: model crop -> CAPRI crops (environmental_module._CAPRI_CROP and the model's names)
MODEL = {"MAIZ": ("MAIZ",), "TWIN": ("TWIN",)}   # (GRAS = GRAE + GRAI until 7 November 2026)
#  (OFAR, ROOF, VSET and FALL the model's own since 7 November 2026; before OFOD = OFAR + ROOF, SETA = SETA + FALL + VSET)


def ngrp(c: str) -> str:
    return GROUP.get(c, "OAFC")


def check_dumps(raw, pri: pd.DataFrame, year: int = 2030):
    """Compare with CAPRI's priFertDist results (postModePerHa and accuracy, NITF, 2030) of every country on the raw
    set (results/fert/priFertDist_<CC>1730defaulta; until 9 December 2026 the six countries of the export
    priFertDist_1730defaulta.zip)."""
    from raw_set import country_sources
    import pyarrow.parquet as pq
    from raw_set import raw_file
    got = {}
    for src in country_sources(f"results/fert/priFertDist_<CC>17{str(year)[-2:]}defaulta"):
        t = pq.read_table(raw_file(f"{src}/p_priFertDist.parquet", raw), filters=[
            ("d2", "in", ["postModePerHa", "accuracy"]), ("d3", "in", ["MINE", "EXCR", "CRES"]), ("d4", "=", "NITF"),
            ("d6", "=", str(year))]).to_pandas()
        t = t[t.value.notna() & t.d5.str.fullmatch(r"[A-Z]+")]
        got.update({(r, st, d, g): float(v) for r, st, d, g, v in zip(t.d1, t.d2, t.d3, t.d5, t.value)})
    acc = [v for (r, s, d, g), v in got.items() if s == "accuracy"]
    print(f"priFertDist results: {len(got)} values; accuracy {year} min {min(acc):.3g} max {max(acc):.3g}")
    col = {"MINE": "mine_kg_ha", "EXCR": "excr_kg_ha", "CRES": "cres_kg_ha"}
    p = pri.set_index(["capri_region", "ngrp"])
    worst, n = 0.0, 0
    for (r, s, d, g), v in got.items():
        if s != "postModePerHa":
            continue
        if (r, g) not in p.index:
            continue
        x = float(p.at[(r, g), col[d]])
        worst = max(worst, abs(x - v) / max(1.0, abs(v)))
        n += 1
    print(f"postModePerHa against the extract: {n} values, worst relative difference {worst:.2e}")


def source_extract(year: int = 2030) -> Path:
    """The kept extract of the reference's fertiliser distribution records at a simulation year."""
    return (DATA_DIR / "sources" / "raw" / "capri" / "results" / f"res_2_17{str(year)[-2:]}greendeal_refdefaulta"
            / f"fert_dist_dataout_{year}.parquet")


SRC = source_extract(2030)
NGRPS = ("WHEA", "BARL", "MAIZ", "CERE", "RAPN", "SUNF", "SOYA", "PULS", "POTA", "SUGB", "MAIF", "ROOF", "OFAR",
         "GRAS", "OAFC", "VEGE", "PERM")
#: CAPRI crops (MCACT) whose LEVL make up the group areas; GRAS = GRAE + GRAI
CROPS = tuple(sorted(set(GROUP) | {"OIND", "NURS", "TEXT", "TOBA", "FALL", "NECR", "OOIL", "SETA", "VSET", "ISET",
                                   "PARI", "OFRU", "TOMA", "OVEG", "FLOW", "OCRO", "NONF", "ROOF", "OFAR", "MAIF"}))


def extract(raw=None, year: int = 2030) -> pd.DataFrame:
    """The 2030 reference's records used (tools/lib/raw_set.dataout; until 9 December 2026 grepped from the dump
    res_2_1730greendeal_refdefaulta.zip): the crops' fertDist flows of NITF and LEVL, AGGT's per-ha items of NITF."""
    from raw_set import dataout
    PERHA = ("nutNed_mine_loss_gasRunTot_perha", "fertDist_mine_perha", "nutNed_excr_unavailable_perha",
             "fertDist_excr_perha")
    t = dataout(f"results/capmod/res_2_17{str(year)[-2:]}greendeal_refdefaulta",
                filters=[("d5", "=", str(year)), ("d4", "in", ["NITF", "LEVL"])], raw=raw)
    d2, d3, d4 = t.d2, t.d3, t.d4
    keep = ((d2.isin(["fertDist_mine", "fertDist_excr", "fertDist_cres"]) & d3.isin(CROPS) & (d4 == "NITF"))
            | ((d2 == "") & d3.isin(CROPS) & (d4 == "LEVL"))
            | (d2.isin(PERHA) & (d3 == "AGGT") & (d4 == "NITF")))
    t = t[keep & t.d1.str.fullmatch(r"[A-Z0-9]+")]
    return pd.DataFrame({"region": t.d1.values, "item": t.d2.where(t.d2 != "", "LEVL").values, "product": t.d3.values,
                         "value": t.value.astype(float).values})


KEEP_BAS = DATA_DIR / "sources" / "raw" / "capri" / "results" / "fert" / "fert_dist_priors_bas.parquet"
REPO = "nuvolaTeam/capri-mod-raw"


#: CAPREG's mineral N items of the base year's balance: gaseous and runoff losses, purchases (kg N per ha of UAAR)
MINE_LOSS = ("GASMIN", "RUNMIN", "MINFER")


def extract_bas() -> pd.DataFrame:
    """The base year's records from the raw set: p_priFertDist (postModePerHa, accuracy; NITF; "BAS") and
    p_priNutAvailFact ("postMode", "EXCR", "MANN", "BAS") of every priFertDist_<CC>1730defaulta, and CAPREG's 2017
    crop levels (DATA2 LEVL at "Y" of res_17<CC>, the crops of CROPS) and mineral N items (GASMIN, RUNMIN, MINFER of
    NITF, kg N per ha of UAAR): region, item, key, value."""
    import tempfile
    from huggingface_hub import snapshot_download
    rows = []
    with tempfile.TemporaryDirectory() as td:
        d = Path(snapshot_download(REPO, repo_type="dataset", local_dir=td, allow_patterns=[
            "capri/results/fert/priFertDist_*1730defaulta/p_priFertDist.parquet",
            "capri/results/fert/priFertDist_*1730defaulta/p_priNutAvailFact.parquet",
            "capri/results/capreg/res_17*/DATA2.parquet"]))
        for f in sorted((d / "capri" / "results" / "fert").glob("priFertDist_*1730defaulta")):
            pf = pd.read_parquet(f / "p_priFertDist.parquet")
            pf = pf[pf.d2.isin(["postModePerHa", "accuracy"]) & (pf.d4 == "NITF") & (pf.d6 == "BAS")]
            rows += [dict(region=r, item=f"{i}:{src}", key=g, value=float(v))
                     for r, i, src, g, v in zip(pf.d1, pf.d2, pf.d3, pf.d5, pf.value)]
            na = pd.read_parquet(f / "p_priNutAvailFact.parquet")
            na = na[(na.d2 == "postMode") & (na.d3 == "EXCR") & (na.d4 == "MANN") & (na.d5 == "BAS")]
            rows += [dict(region=r, item="excr_avail", key="", value=float(v)) for r, v in zip(na.d1, na.value)]
        for f in sorted((d / "capri" / "results" / "capreg").glob("res_17*")):
            t = pd.read_parquet(f / "DATA2.parquet")
            t = t[(t.d4 == "Y") & (t.special.fillna("") == "")]
            ml = t[t.d2.isin(MINE_LOSS) & (t.d3 == "NITF")]
            t = t[(t.d3 == "LEVL") & t.d2.isin(CROPS)]
            rows += [dict(region=r, item="LEVL", key=c, value=float(v)) for r, c, v in zip(t.d1, t.d2, t.value)]
            rows += [dict(region=r, item=c, key="NITF", value=float(v)) for r, c, v in zip(ml.d1, ml.d2, ml.value)]
    return pd.DataFrame(rows).sort_values(["region", "item", "key"]).reset_index(drop=True)


def main_bas(download: bool) -> None:
    """The base year's priors and crop groups (CAPRI's ex-post: the calibration at "bas"); see the docstring."""
    if download:
        KEEP_BAS.parent.mkdir(parents=True, exist_ok=True)
        write_source(extract_bas(), KEEP_BAS, index=False)
        print(f"kept {KEEP_BAS.relative_to(ROOT)}")
    b = read_source(KEEP_BAS, dtype={"region": str, "item": str, "key": str}, keep_default_na=False)
    b["value"] = b["value"].astype(float)
    per_ha = {(r, i.split(":")[1], k): v for r, i, k, v in zip(b.region, b.item, b.key, b.value)
              if i.startswith("postModePerHa:")}
    acc = {(r, k): v for r, i, k, v in zip(b.region, b.item, b.key, b.value) if i == "accuracy:MINE"}
    avail = {r: v for r, i, v in zip(b.region, b.item, b.value) if i == "excr_avail"}
    levl = {}
    for r, i, c, v in zip(b.region, b.item, b.key, b.value):
        if i == "LEVL" and v > 0:
            levl.setdefault(r, {})[c] = v
    # the mineral efficiency 1 - v_emiLoss(NETF, N, GasRunTot): CAPREG's 2017 gaseous and runoff losses of mineral N
    # over its purchases ((GASMIN + RUNMIN) / MINFER; the mineral fertilisers' mix moves the share between years:
    # Romania 0.154 at 2017 against 0.143 at 2030; it closes NUTNED_ at the base year's posterior, KB K252C plan 4d),
    # else the 2030 extract's (a region without CAPREG's items)
    src = read_source(SRC)
    v30 = {(r.region, r.item, r.product): r.value for r in src.itertuples(index=False)}
    meff = {}
    for r in {x for x in src.region}:
        ml, mp = v30.get((r, "nutNed_mine_loss_gasRunTot_perha", "AGGT")), v30.get((r, "fertDist_mine_perha", "AGGT"))
        meff[r] = 1.0 + ml / mp if (ml is not None and mp) else float("nan")
    mloss = {(r, i): v for r, i, k, v in zip(b.region, b.item, b.key, b.value) if i in MINE_LOSS}
    for r in {r for r, _ in mloss}:
        if mloss.get((r, "MINFER"), 0.0) > 0:
            meff[r] = 1.0 - (mloss.get((r, "GASMIN"), 0.0) + mloss.get((r, "RUNMIN"), 0.0)) / mloss[(r, "MINFER")]
    # the regions as the 2030 path takes them (the dataOut's: NUTS 2 regions and countries; a country with regions
    # gets the level "nuts0" row below): the region set is not of the year
    all30 = sorted({r for r in src.region if len(r) == 8})
    nuts0 = sorted(r for r in all30 if r.endswith("000000") and any(x.startswith(r[:2]) and not x.endswith("000000")
                                                                   for x in src.region))
    ru = [r for r in all30 if r not in nuts0 and r in levl and r in per_ha_regions(per_ha)]
    missing = [r for r in all30 if r not in nuts0 and r not in ru]
    if missing:
        print(f"regions of the 2030 file without base-year records (left out): {missing}")
    rows, mrows, flows = [], [], {}
    for r in ru:
        garea = {}
        for c, x in levl[r].items():
            # CAPRI's group area sums the group's crop activities (CACT_TO_NGRP(MCACT, NGRP), reports/
            # fert_dist_results.gms l. 333-334); SETA is CAPREG's aggregate of the set-aside activities (VSET, ...), not
            # one of them (the 2030 path's area_kha counts it: VSET twice; its per ha values are the dump's)
            if c != "SETA":
                garea[ngrp(c)] = garea.get(ngrp(c), 0.0) + x
        for g in NGRPS:
            A = garea.get(g, 0.0)
            if A <= 0:
                continue
            mine, excr = per_ha.get((r, "MINE", g), 0.0), per_ha.get((r, "EXCR", g), 0.0)
            cres = 0.0 if g in PERM_NGRP else per_ha.get((r, "CRES", g), 0.0)
            if mine + excr + cres <= 0:
                continue
            flows[(r, g)] = (A, mine * A, excr * A, cres * A)
            rows.append(dict(capri_region=r, level="ru", ngrp=g, perm=int(g in PERM_NGRP), area_kha=A, mine_kg_ha=mine,
                             excr_kg_ha=excr, cres_kg_ha=cres, accuracy=acc.get((r, g), 1.0),
                             mine_eff=meff.get(r, float("nan")), excr_avail=avail.get(r, float("nan"))))
        rev = {c: mc for mc, cs in MODEL.items() for c in cs}
        for c, x in levl[r].items():
            mrows.append(dict(capri_region=r, model_crop=rev.get(c, c), ngrp=ngrp(c), area=x))
    # countries with regions: their rows sum the regions' flows over their areas (as the dataOut's country rows)
    for n0 in nuts0:
        regs = [r for r in ru if r[:2] == n0[:2] and not r.endswith("000000")]
        ex_w = sum(f[2] for (r, g), f in flows.items() if r in regs)
        av = sum(avail.get(r, 0.0) * f[2] for (r, g), f in flows.items() if r in regs) / ex_w if ex_w else float("nan")
        mi_w = sum(f[1] for (r, g), f in flows.items() if r in regs)
        me = (sum(meff.get(r, 0.0) * f[1] for (r, g), f in flows.items() if r in regs) / mi_w) if mi_w else float("nan")
        for g in NGRPS:
            fs = [flows[(r, g)] for r in regs if (r, g) in flows]
            A = sum(f[0] for f in fs)
            if A <= 0:
                continue
            rows.append(dict(capri_region=n0, level="nuts0", ngrp=g, perm=int(g in PERM_NGRP), area_kha=A,
                             mine_kg_ha=sum(f[1] for f in fs) / A, excr_kg_ha=sum(f[2] for f in fs) / A,
                             cres_kg_ha=sum(f[3] for f in fs) / A, accuracy=1.0, mine_eff=me, excr_avail=av))
        for r in regs:
            for c, x in levl[r].items():
                rev = {c_: mc for mc, cs in MODEL.items() for c_ in cs}
                mrows.append(dict(capri_region=n0, model_crop=rev.get(c, c), ngrp=ngrp(c), area=x))
    env = DATA_DIR / "2017" / "environment"
    pri = pd.DataFrame(rows).sort_values(["capri_region", "ngrp"])
    pri.to_csv(env / "fert_dist_priors_2017.csv", index=False)
    mg = pd.DataFrame(mrows).groupby(["capri_region", "model_crop", "ngrp"], as_index=False).area.sum()
    mg["share"] = mg.area / mg.groupby(["capri_region", "model_crop"]).area.transform("sum")
    mg.drop(columns="area").to_csv(env / "fert_dist_crop_groups_2017.csv", index=False)
    print(f"fert_dist_priors_2017.csv: {len(pri)} rows, {pri[pri.level == 'ru'].capri_region.nunique()} CAPRI regions, "
          f"{pri[pri.level == 'nuts0'].capri_region.nunique()} countries' rows; accuracy min {pri.accuracy.min():.3g} "
          f"max {pri.accuracy.max():.3g}; manure availability median {pri.excr_avail.median():.3f}")


def per_ha_regions(per_ha: dict) -> set:
    return {r for (r, _s, _g) in per_ha}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path, help="a local copy of the raw set's capri/ folder (default: downloaded)")
    ap.add_argument("--year", type=int, default=2030, choices=(2017, 2030, 2040, 2050),
                    help="a simulation year (CAPRI's reference) or 2017 (the base year)")
    ap.add_argument("--download", action="store_true", help="with --year 2017: read the raw set (else the kept extract)")
    a = ap.parse_args()
    if a.year == 2017:
        return main_bas(a.download)
    source_file = source_extract(a.year)
    src = extract(a.raw, a.year)
    source_file.parent.mkdir(parents=True, exist_ok=True)
    write_source(src, source_file, index=False)
    print(f"extracted {len(src)} rows -> {source_file.relative_to(ROOT)}")
    src = read_source(source_file)
    v = {(r.region, r.item, r.product): r.value for r in src.itertuples(index=False)}
    # CAPRI's regions (RU: NUTS2, or the country where it has one region) and, for the model regions without a
    # CAPRI region of their own (Berlin, Hamburg, Bremen, ...), the country (NUTS0 code; level "nuts0")
    regions = sorted({r for r in src.region if len(r) == 8})
    nuts0 = {r for r in regions if r.endswith("000000") and
             any(x.startswith(r[:2]) and not x.endswith("000000") for x in src.region)}
    rows, mrows = [], []
    for r in regions:
        area = {}
        for c in CROPS:
            x = v.get((r, "LEVL", c), 0.0)
            if x > 0:
                area[c] = x
        garea = {}
        for c, x in area.items():
            garea[ngrp(c)] = garea.get(ngrp(c), 0.0) + x
        ml, mp = v.get((r, "nutNed_mine_loss_gasRunTot_perha", "AGGT")), v.get((r, "fertDist_mine_perha", "AGGT"))
        eu, ep = v.get((r, "nutNed_excr_unavailable_perha", "AGGT")), v.get((r, "fertDist_excr_perha", "AGGT"))
        meff = 1.0 + ml / mp if (ml is not None and mp) else float("nan")
        eav = 1.0 + eu / ep if (eu is not None and ep) else float("nan")
        for g in NGRPS:
            A = garea.get(g, 0.0)
            if A <= 0:
                continue
            cs = [c for c in area if ngrp(c) == g]
            # group flow = sum over the group's crops (the dump's group-named rows CERE, PERM, GRAS are CAPRI's
            # reporting aggregates, not the NGRP groups)
            f = lambda s: sum(v.get((r, f"fertDist_{s}", c), 0.0) for c in cs) * 1000.0 / A   # 1000 t/1000 ha -> kg/ha
            mine, excr, cres = f("mine"), f("excr"), (0.0 if g in PERM_NGRP else f("cres"))
            if mine + excr + cres <= 0:
                continue
            rows.append(dict(capri_region=r, level="nuts0" if r in nuts0 else "ru", ngrp=g, perm=int(g in PERM_NGRP),
                             area_kha=A, mine_kg_ha=mine,
                             excr_kg_ha=excr, cres_kg_ha=cres, accuracy=1.0, mine_eff=meff, excr_avail=eav))
        # model crop -> group shares
        rev = {}
        for mc, cs in MODEL.items():
            for c in cs:
                rev[c] = mc
        for c, x in area.items():
            mrows.append(dict(capri_region=r, model_crop=rev.get(c, c), ngrp=ngrp(c), area=x))
    pri = pd.DataFrame(rows).sort_values(["capri_region", "ngrp"])
    environment = ENV30.parent.parent / f"17{str(a.year)[-2:]}" / "environment"
    pri.to_csv(environment / f"fert_dist_priors_{a.year}.csv", index=False)
    mg = pd.DataFrame(mrows).groupby(["capri_region", "model_crop", "ngrp"], as_index=False).area.sum()
    mg["share"] = mg.area / mg.groupby(["capri_region", "model_crop"]).area.transform("sum")
    mg.drop(columns="area").to_csv(environment / f"fert_dist_crop_groups_{a.year}.csv", index=False)
    print(f"fert_dist_priors_{a.year}.csv: {len(pri)} rows, {pri[pri.level == 'ru'].capri_region.nunique()} CAPRI regions in "
          f"{pri.capri_region.str[:2].nunique()} countries")
    print(f"mineral efficiency: median {pri.mine_eff.median():.3f}; manure availability median {pri.excr_avail.median():.3f}")
    check_dumps(a.raw, pri, a.year)


if __name__ == "__main__":
    main()
