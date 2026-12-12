"""CAPRI's crop nutrient balance for N, P and K (supply/supply_model.gms NUTNED_, fertDistMine_, fertDistExcr_,
fertDistCres_, ManureNPK_), from CAPRI's 2030 reference results, for the regional supply model in CAPRI's form
(capri_mod/supply/capri_regional_nlp.py, docs/dev/NLP_PORT_DESIGN.md).

Source: res_2_1730greendeal_refdefaulta (dataOut, 2030), the same dump the nitrogen data come from
(tools/build/build_fert_dist_priors.py, tools/build/build_capri_gnb_components.py). CAPRI reports, per region, crop and nutrient
(NITF, PHOF, POTF), the terms of NUTNED_ in 1000 t:
  nutNed_lhs                    the need of the crop's group spread over its crops by area (so equal per ha within a
                                group); the group's total is sum LEVL x the crop's own NITF/PHOF/POTF (net of fixation;
                                within 0.1% in the median group, checked below)
  fertDist_mine / _excr / _cres the flows from mineral fertiliser, manure and the arable residue pool
  perm_cres                     the permanent crops' own residues and deposition (GRAE, GRAI, the PERM group)
  nutNed_mine_loss_gasRunTot    mineral N lost (N only)
  nutNed_excr_unavailable       manure nutrient not available to the crop
  nutNed_cres_unavailable, nutNed_cres_loss_gasRunTot   residue N not available / lost (N only)
  nutNed_retention, nutNed_biofix   the crop's DATA(crop, FNUT) x levl (reported negative) and its fixation, spread over
                                the group's crops by area as nutNed_lhs (the additive need factor's share, add_share)
with need = mineral - loss + manure - unavailable + residues (pooled or own) - unavailable - loss, exact per crop
(nutNed_rest ~ 1e-15). This builder checks that identity, and the pools: sum of manure flows = EXCRET - GASANI -
RUNANI - MTRADE (ManureNPK_, manExportOrAppl_), sum of mineral flows = NETF (fertDistMine_).

Outputs (capri_data/baselines/capri_ref/1730/environment/; the two livestock_manure_*_coef.csv, 2017 values, in capri_data/2017/environment/):
  npk_crop_coefs_2030.csv   capri_region, model_crop, nutrient (N, P, K), need_kg_ha (the crop's own NITF/PHOF/POTF),
                            pool_kg_ha (contribution to the
                            arable residue pool, fertDistCres_: levl x DATA(crop, MANN/MANP/MANK), scaled to CAPRI's pool;
                            non-permanent crops; until 16 November 2026 from NCRD/PCRD/KCRD, KNOWN_ISSUES K163), own_kg_ha (permanent crops' own
                            residues: CAPRI's DATA(R, crop, MANN/MANP/MANK, "Y") of each crop, the term NUTNED_ adds for
                            PERM_NGRP, supply_model.gms; until 16 November 2026 the dump's perm_cres per crop, which is
                            the group's total spread by area: GRAE and GRAI had the same value, KNOWN_ISSUES K162),
                            mine_kg_ha (CAPRI's mineral flow), add_share (the additive need factor's part of
                            need_kg_ha, v_cropNutNeedAddFact x DEFR x SQRT(...) x (1 + techn) per ha over the crop's
                            need, at most 1: add_share_parts, from the report's nutNed_retention and nutNed_biofix and
                            sim_ini_21730's two need factors; the part of NUTNED_'s need the yields do not move, register
                            DEP-10 item 1b), levl_kha; CAPRI crops pooled into
                            the model's crops by area (MAIZ and TWIN CAPRI's codes, the model's CORN and WINE until 4
                            December 2026; GRAE and GRAI the model's own
                            since 7 November 2026). Until 20 November 2026 also main_share and straw_share, the parts
                            of the need that follow the main output's yield and the straw yield, from the reported need
                            (net of fixation, KNOWN_ISSUES K191) and envind/gascoeff.gms's straw content: the need's
                            yield factor now reruns fertned.gms on CAPRI's simulation data (capri_crop_fertned_parts_
                            2030.csv, tools/build/build_capri_crop_n_coefs.py; capri_mod/fert/npk.py need_yield_factor;
                            KNOWN_ISSUES K189)
  npk_region_2030.csv       capri_region, nutrient, mine_eff (1 + loss / mineral), excr_avail (1 + unavailable /
                            manure), cres_avail (1 + (unavailable + loss) / (pooled + own residues)), uvag_eur_t (CAPRI's
                            2030 unit value of NITF/PHOF/POTF over its inflation to 2030: the model's 2017 money,
                            KNOWN_ISSUES K108), mine_kt, excr_kt, pool_kt, own_kt, need_kt, land_kha, pool_scale,
                            fout_uvag_eur_t (CAPRI's unit value of the nutrient's output MANN/MANP/MANK at 2030, the
                            member state's base year value x p_inflationFactor, capmod/inflation_and_trend_
                            interpolation.gms, in the model's 2017 money: the crops' residues' value, KNOWN_ISSUES K212)
  fert_dist_priors_npk_2030.csv  as fert_dist_priors_2030.csv with a nutrient column (N, P, K): CAPRI's posterior
                            mode per ha of each crop group and source, accuracy 1 (tools/build/build_fert_dist_priors.py)
  manure_npk_applied_share_2030.csv  capri_region, nutrient (N, P, K), excret_kt, mtrade_kt, applied_share: CAPRI's
                            manure applied in the region per unit excreted, 1 - MTRADE / EXCRET (applied_share())
  livestock_manure_p_coef.csv, livestock_manure_k_coef.csv   manure P2O5 and K2O per model head (kg), CAPRI's 2017
                            regional total (MANP, MANK) / the model's herd, as livestock_manure_n_coef.csv
                            (tools/build/build_livestock_output_coef.py), from the CAPREG dumps (--capreg-dir)

    python tools/build/build_npk_balance_2030.py [--raw DIR] [--capreg-dir DIR]   # DIR: a local copy of the raw set's capri/

At the base year (--year 2017; KNOWN_ISSUES K252, KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md) the four
tables come from CAPRI's report at the base year as its ex-post mode would write it (report_bas): the supply model's
fertiliser calibration at "bas" (capmod/load_fert_baseline.gms l. 140-141), whose solution is the posterior of CAPRI's
base year estimation (p_priFertDist postMode at "BAS" of priFertDist_<CC>1730defaulta; fert/ferttrm_bas.gms; the
"BAS" records are the same in the 2040 baseline's files); the posterior's availability factors and the need factors
at "BAS" of the same files; CAPREG's 2017 data (res_17<CC> DATA2 at "Y": LEVL, MANN/MANP/MANK, the balance items;
fert_out<CC>'s DEFR); the retention DATA(crop, FNUT, "Y") of fert/fertned.gms on CAPREG's data (capri_crop_fertned_
parts_2017.csv) and the BioFix rates (capri_crop_n_coefs_2017.csv); the technology term of intens/techf.gms
(NUTNED_technTerm); the loss shares of the 2030 report (ScenYear 2020 for every simulation year after 2010,
capmod/create_sim_ini_gdx.gms l. 176-178; loss_shares). At the posterior NUTNED_'s two sides agree per group (the
check printed): the posterior is the ex-post solution. The crops' need is the report's managed need
(DATA_FNUT_managed); the unit values are CAPREG's 2017 UVAG (the model's money is 2017's). The records used are kept
as capri_data/sources/raw/capri/results/fert/npk_bas.parquet; --download reads the raw set. Outputs in
capri_data/2017/environment/: npk_crop_coefs_2017.csv, npk_region_2017.csv, fert_dist_priors_npk_2017.csv,
manure_npk_applied_share_2017.csv (the same columns).

    python tools/build/build_npk_balance_2030.py --year 2017 [--download]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

import functools as _ft
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from paths import SOURCES  # noqa: E402  (CAPRI's material outside the repository)
from raw_set import reference_listing, sim_ini_source  # noqa: E402  (a year's sim_ini: CAPRI's 2030 on the raw set, else ours)
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
ENV = DATA_DIR / "baselines" / "capri_ref" / "1730" / "environment"
#: the simulation years of CAPRI's Green Deal references on the raw set
SIMULATION_YEARS = (2030, 2040, 2050)


def environment_dir(year: int) -> Path:
    """The year's environment folder (baselines/capri_ref/17<YY>/environment)."""
    from paths import baseline_data
    return baseline_data(year) / "environment"


def src_path(year: int) -> Path:
    """The kept extract of the year's reference dataOut records (npk_dataout_<year>.parquet)."""
    from paths import capri_year_code
    return (DATA_DIR / "sources" / "raw" / "capri" / "results" / f"res_2_{capri_year_code(year)}greendeal_refdefaulta"
            / f"npk_dataout_{year}.parquet")


ENV_BASE = DATA_DIR / "2017" / "environment"   # the files without a year in their name (DATA_LAYOUT (b))
SRC = DATA_DIR / "sources" / "raw" / "capri" / "results" / "res_2_1730greendeal_refdefaulta" / "npk_dataout_2030.parquet"
sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]
from build_fert_dist_priors import GROUP, PERM_NGRP, NGRPS, ngrp  # noqa: E402

NUTS = {"NITF": "N", "PHOF": "P", "POTF": "K"}
#: the permanent crops' own residue (and, for N, deposition) output per ha in NUTNED_ (FOUT_T_N: MANN.NITF, MANP.PHOF,
#: MANK.POTF; global/fromimpact/sets.gms l. 2529-2530)
MANX = {"NITF": "MANN", "PHOF": "MANP", "POTF": "MANK"}
#: CAPRI's crop activities (sets.gms MCACT: MECACT + MFCACT), the elementary rows of the dump; the dump's other crop
#: rows (CERE, OILS, ARAB, PERM, GRAS, SETA, VEGE, WHEA, RAPN, OAFC, ...) are aggregates
ELEM = ("SWHE", "DWHE", "RYEM", "BARL", "OATS", "MAIZ", "OCER", "PARI", "RAPE", "SUNF", "SOYA", "OOIL", "OIND", "NURS",
        "FLOW", "OCRO", "NECR", "MAIF", "ROOF", "OFAR", "GRAE", "GRAI", "PULS", "POTA", "SUGB", "TEXT", "TOBA", "TOMA",
        "OVEG", "APPL", "OFRU", "CITR", "TAGR", "TABO", "TWIN", "OLIV", "FALL", "ISET", "GSET", "TSET", "VSET", "NONF")
#: model crop <- CAPRI crops
MODEL = {"MAIZ": ("MAIZ",), "TWIN": ("TWIN",)}   # (GRAS = GRAE + GRAI until 7 November 2026)
#  (VSET and FALL the model's own since 7 November 2026; before SETA = FALL + VSET + ISET + GSET + TSET; ISET, GSET
#  and TSET have no area in CAPRI's 2017 and 2030 data)
FLOWS = ("fertDist_mine", "fertDist_excr", "fertDist_cres", "perm_cres", "nutNed_mine_loss_gasRunTot",
         "nutNed_cres_loss_gasRunTot", "nutNed_excr_unavailable", "nutNed_cres_unavailable", "nutNed_lhs",
         "nutNed_retention", "nutNed_biofix")
#: CAPRI's need factors of NUTNED_, fixed in simulation (supply/prep_sim.gms l. 30-31): sim_ini_21730's
#: v_cropNutNeedMultFact(r, FNUT, "T") (the same for T1 and T2) and v_cropNutNeedAddFact(r, FNUT); the kept extract
#: below where the reference export is not at hand
NEED_FACTORS = DATA_DIR / "sources" / "raw" / "capri" / "results" / "sim_ini_21730" / "crop_nut_need_factors_2030.parquet"
#: CAPRI's base year unit values of the nutrients' outputs (MANN, MANP, MANK) per member state, sim_ini_21730's DATA
#: (fout_uvag); the kept extract where the reference export is not at hand
FOUT_UVAG = DATA_DIR / "sources" / "raw" / "capri" / "results" / "sim_ini_21730" / "fout_uvag_bas.parquet"
BAL = ("EXCRET", "MTRADE", "GASANI", "RUNANI", "NETF", "UVAG")
GMS = DATA_DIR / "sources" / "raw" / "capri" / "gams"


def _gms_csv(name):
    """A statement of CAPRI's GAMS code converted to CSV (capri_data/sources/raw/capri/gams,
    tools/build/convert_sources.py)."""
    return read_source(GMS / name, dtype=str, keep_default_na=False)


def extract(raw=None, year: int = 2030) -> pd.DataFrame:
    """The records of the year's reference dataOut used here (CAPRI's Green Deal reference of the year on the raw set,
    res_2_17<YY>greendeal_refdefaulta, tools/lib/raw_set.dataout; until 9 December 2026 grepped from the dump
    res_2_1730greendeal_refdefaulta.zip): the flows FLOWS of the crops and AGGT per nutrient, the crops' LEVL,
    nutrients, crop residues and manure, the balance items BAL per nutrient, and UAAR's LEVL, at the year."""
    from raw_set import dataout
    from paths import capri_year_code
    nu = ["NITF", "PHOF", "POTF"]
    cols = sorted(set(nu) | {"LEVL", "NCRD", "PCRD", "KCRD", "STRA", "MANN", "MANP", "MANK"})
    t = dataout(source=f"results/capmod/res_2_{capri_year_code(year)}greendeal_refdefaulta",
                filters=[("d5", "=", str(year)), ("d4", "in", cols)], raw=raw)
    d2, d3, d4 = t.d2, t.d3, t.d4
    keep = ((d2.isin(FLOWS) & d3.isin(ELEM + ("AGGT",)) & d4.isin(nu))
            | ((d2 == "") & d3.isin(ELEM) & d4.isin(cols))
            | ((d2 == "") & d3.isin(BAL) & d4.isin(nu))
            | ((d2 == "") & (d3 == "UAAR") & (d4 == "LEVL")))
    # the listing's records: region codes of capitals and digits, rows of letters, columns of capitals
    keep &= (t.d1.str.fullmatch(r"[A-Z0-9]+") & d3.str.fullmatch(r"[A-Za-z]+") & d4.str.fullmatch(r"[A-Z]+"))
    t = t[keep]
    return pd.DataFrame({"region": t.d1.values, "item": t.d2.values, "row": t.d3.values, "col": t.d4.values,
                         "value": t.value.astype(float).values})


def need_factors(keep: bool = False, year: int = 2030) -> dict:
    """{(region, FNUT): (mult, add)}: CAPRI's NUTNED_ need factors of the year's sim_ini (levels of
    v_cropNutNeedMultFact at "T" and v_cropNutNeedAddFact; sim_ini_21730 on the raw set for 2030, capri-mod's own for
    2040 and 2050, which loads them from CAPRI's baseline fertiliser calibration of the year as CAPRI does:
    tools/build/build_sim_ini_data.py load_fert_baseline), read with tools/lib/raw_set.reference_listing (the layout of
    tools/build/build_simini_reference.py's export, read from capri_sources/reference until 9 December 2026); with
    keep (this builder's 2030 invocation only, the pipeline's one writer of the file) kept as NEED_FACTORS."""
    source = sim_ini_source(year)
    m = pd.read_csv(reference_listing("v_cropNutNeedMultFact", source=source), keep_default_na=False,
                    float_precision="round_trip")
    m = m[m.d2 == "T"][["d0", "d1", "level"]].rename(columns={"d0": "region", "d1": "fnut", "level": "mult"})
    a_ = pd.read_csv(reference_listing("v_cropNutNeedAddFact", source=source), keep_default_na=False,
                     float_precision="round_trip")
    a_ = a_[["d0", "d1", "level"]].rename(columns={"d0": "region", "d1": "fnut", "level": "add"})
    t = m.merge(a_, on=["region", "fnut"], how="outer").sort_values(["region", "fnut"])
    if keep:
        NEED_FACTORS.parent.mkdir(parents=True, exist_ok=True)
        write_source(t, NEED_FACTORS, index=False)
        t = read_source(NEED_FACTORS)
    return {(r, f): (float(m_), float(a_)) for r, f, m_, a_ in zip(t.region, t.fnut, t["mult"], t["add"])}


def fout_uvag(keep: bool = False, year: int = 2030) -> dict:
    """{(member state, FOUT): EUR per t}: CAPRI's base year unit values of the nutrients' outputs MANN, MANP, MANK,
    the year's sim_ini's DATA(MS, "UVAG", FOUT, "BAS") (the raw set's sim_ini_21730 for 2030, capri-mod's own for 2040
    and 2050; tools/lib/raw_set.reference_listing); with keep (this builder's 2030 invocation only) kept as FOUT_UVAG."""
    t = pd.read_csv(reference_listing("DATA", source=sim_ini_source(year)), keep_default_na=False,
                    float_precision="round_trip",
                    dtype={"d0": str, "d1": str, "d2": str, "d3": str})
    t = t[(t.d1 == "UVAG") & t.d2.isin(tuple(MANX.values())) & (t.d3 == "BAS")]
    t = t[["d0", "d2", "value"]].rename(columns={"d0": "ms", "d2": "fout", "value": "uvag_bas"})
    t = t.sort_values(["ms", "fout"], ignore_index=True)
    if keep:
        FOUT_UVAG.parent.mkdir(parents=True, exist_ok=True)
        write_source(t, FOUT_UVAG, index=False)
        t = read_source(FOUT_UVAG)
    return {(m_, f_): float(v_) for m_, f_, v_ in zip(t.ms, t.fout, t.uvag_bas)}


def NUTNED_sqrtTerm(crop: str) -> float:
    """NUTNED_'s square-root term of a crop at the mean technology (supply/supply_model.gms l. 1116-1120), the part this
    builder can give: the grassland split's +-0.2 (p_technFact(Yield, A) of the mean technology is in the factor K
    left, add_share_parts):

                                     * SQRT(
                                            [1.+p_technFact(RUNR,MCACT,"Yield",A)
                                                + 0.2 $ SAMEAS(MCACT,"GRAI") - 0.2 $ SAMEAS(MCACT,"GRAE")
                                            ] $ %data%(RUNR,MCACT,FNUT,"Y")
                                           )"""
    return float(np.sqrt(1.0 + 0.2 * (crop == "GRAI") - 0.2 * (crop == "GRAE")))


def add_share_parts(lhs: float, retention: float, biofix: float, need_over_sqrt: float, need: float,
                    area_need_kha: float, mult: float, add: float):
    """CAPRI's NUTNED_ need of a crop group (supply/supply_model.gms l. 1095-1125),

        sum_c levl_c x (DATA(c, FNUT) x (1 - BioFix) x v_cropNutNeedMultFact + v_cropNutNeedAddFact) x DEFR
                     x SQRT(1 + p_technFact(Yield, A) + 0.2 $ GRAI - 0.2 $ GRAE) x (1 + p_technFact(FNUT, A)),

    the sum over the group's crops with DATA(c, FNUT) (the SQRT term's $ %data%(RUNR,MCACT,FNUT,"Y") takes the additive
    factor of a crop without one: fallow and set-aside, fert/fertned.gms l. 98-99, 233, K185), split into its additive
    part, which the yields do not move, and the rest, which follows DATA(c, FNUT) (fert/fertned.gms rerun at the yields).
    From CAPRI's report of the 2030 reference (kt), summed over the group's crops: lhs = nutNed_lhs, the retention
    DATA(c, FNUT) x levl (reported negative) and the fixation (positive), so net = - retention - biofix = sum DATA x
    (1 - BioFix) x levl; area_need_kha the area of the group's crops with DATA(c, FNUT). With the grassland split's
    term g_c = NUTNED_sqrtTerm(c) apart, K = DEFR x SQRT(1 + p_technFact(Yield, A)) x (1 + p_technFact(FNUT, A)), the
    group's at CAPRI's solution (the report spreads these items over the group's crops by area, fallow included):

        K = lhs x [sum_c levl_c need_c / g_c] / [sum_c levl_c need_c] / (net x mult + add x area_need / 1000)

    with need_c the crop's own need per ha (CAPRI's reported DATA(c, FNUT) row: the crop's own lhs, whose sum is the
    group's lhs in the grassland group; the bracket is 1 in the groups without GRAE or GRAI). The additive part per ha
    of crop c is add x K x g_c. Returns (K, add x K, kg/ha), or None where the group has no need."""
    den = (-retention - biofix) * mult + add * area_need_kha / 1000.0
    if not (lhs > 0 and den > 0 and need > 0):
        return None
    K = lhs * need_over_sqrt / need / den
    return K, add * K


def applied_share(src: pd.DataFrame) -> pd.DataFrame:
    """CAPRI's 2030 manure N, P2O5 and K2O applied in the region per unit excreted, 1 - MTRADE / EXCRET (ManureNPK_,
    manExportOrAppl_: the region's net manure exports, MTRADE, leave its balance), for every region with EXCRET > 0:
    capri_region, nutrient (N, P, K), excret_kt, mtrade_kt (0 where CAPRI reports none), applied_share (at least 0).
    The model's fertilisation block (capri_mod/supply/fertilisation.py) and P balance (capri_mod/environmental/
    phosphorus.py) read it; until 3 November 2026 each computed it from the extract under capri_data/sources."""
    s = src[(src.item == "") & (src.row.isin(["EXCRET", "MTRADE"]))]
    v = {(t.region, t.row, t.col): float(t.value) for t in s.itertuples(index=False)}
    rows = []
    for (r, row, col), x in v.items():
        if row == "EXCRET" and x > 0:
            m = v.get((r, "MTRADE", col), 0.0)
            rows.append({"capri_region": r, "nutrient": {"PHOF": "P", "POTF": "K", "NITF": "N"}[col],
                         "excret_kt": x, "mtrade_kt": m, "applied_share": max(0.0, 1.0 - m / x)})
    return pd.DataFrame(rows).sort_values(["capri_region", "nutrient"])


# ---------------------------------------------------------------------------------------------------------------------
# The base year (--year 2017; KNOWN_ISSUES K252, KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md)
# ---------------------------------------------------------------------------------------------------------------------
REPO = "nuvolaTeam/capri-mod-raw"
KEEP_BAS = DATA_DIR / "sources" / "raw" / "capri" / "results" / "fert" / "npk_bas.parquet"
TECHF = DATA_DIR / "sources" / "intermediate" / "technology" / "techn_fact_2030.parquet"
#: CAPREG's mineral N items of the base year's balance: gaseous and runoff losses, purchases (kg N per ha of UAAR)
MINE_LOSS = ("GASMIN", "RUNMIN", "MINFER")


def extract_bas() -> pd.DataFrame:
    """The base year's records from the raw set (region, item, row, col, value): of every priFertDist_<CC>1730defaulta
    (capri/results/fert) p_priFertDist's posterior mode at "BAS" (item "postMode:MINE|EXCR|CRES", row the crop group,
    col FNUT; t), p_priNutAvailFact's at "BAS" (item "avail:EXCR|CRES", col FOUT), p_CropNutNeedMultFact at "T" and
    p_CropNutNeedAddFact at "BAS" (items "mult", "add", col FNUT); of CAPREG's res_17<CC> DATA2 at "Y" (CAPMOD's "BAS")
    the crops' LEVL, MANN, MANP, MANK, the regional EXCRET, MTRADE, GASANI, RUNANI (kg per ha of UAAR), NETF (1000 t)
    and UVAG (EUR per t) of NITF, PHOF and POTF, the mineral N's losses GASMIN, RUNMIN and MINFER (kg N per ha of UAAR),
    UAAR's LEVL (item "DATA2"); of CAPREG's fert_out<CC> the region's DEFR (item "DEFR")."""
    import tempfile
    from huggingface_hub import snapshot_download
    rows = []
    fnut = tuple(NUTS)
    with tempfile.TemporaryDirectory() as td:
        d = Path(snapshot_download(REPO, repo_type="dataset", local_dir=td, allow_patterns=[
            *(f"capri/results/fert/priFertDist_*1730defaulta/{s_}.parquet" for s_ in (
                "p_priFertDist", "p_priNutAvailFact", "p_CropNutNeedMultFact", "p_CropNutNeedAddFact")),
            "capri/results/capreg/res_17*/DATA2.parquet", "capri/results/capreg/fert_out*/fert_out.parquet"]))
        for f in sorted((d / "capri" / "results" / "fert").glob("priFertDist_*1730defaulta")):
            t = pd.read_parquet(f / "p_priFertDist.parquet")
            t = t[(t.d2 == "postMode") & (t.d6 == "BAS")]
            rows += [(r, f"postMode:{s_}", g, n, float(x)) for r, s_, n, g, x in zip(t.d1, t.d3, t.d4, t.d5, t.value)]
            t = pd.read_parquet(f / "p_priNutAvailFact.parquet")
            t = t[(t.d2 == "postMode") & (t.d5 == "BAS")]
            rows += [(r, f"avail:{s_}", "", fo, float(x)) for r, s_, fo, x in zip(t.d1, t.d3, t.d4, t.value)]
            t = pd.read_parquet(f / "p_CropNutNeedMultFact.parquet")
            t = t[(t.d3 == "T") & (t.d4 == "BAS")]
            rows += [(r, "mult", "", n, float(x)) for r, n, x in zip(t.d1, t.d2, t.value)]
            t = pd.read_parquet(f / "p_CropNutNeedAddFact.parquet")
            t = t[t.d3 == "BAS"]
            rows += [(r, "add", "", n, float(x)) for r, n, x in zip(t.d1, t.d2, t.value)]
        for f in sorted((d / "capri" / "results" / "capreg").glob("res_17*")):
            t = pd.read_parquet(f / "DATA2.parquet")
            t = t[(t.d4 == "Y") & (t.special.fillna("") == "")]
            keep = ((t.d2.isin(ELEM) & t.d3.isin(("LEVL",) + tuple(MANX.values()))) | (t.d2.isin(BAL) & t.d3.isin(fnut))
                    | (t.d2.isin(MINE_LOSS) & (t.d3 == "NITF")) | ((t.d2 == "UAAR") & (t.d3 == "LEVL")))
            t = t[keep]
            rows += [(r, "DATA2", a_, b_, float(x)) for r, a_, b_, x in zip(t.d1, t.d2, t.d3, t.value)]
        for f in sorted((d / "capri" / "results" / "capreg").glob("fert_out*")):
            t = pd.read_parquet(f / "fert_out.parquet")
            t = t[t.d2 == "DEFR"]
            rows += [(r, "DEFR", "", "", float(x)) for r, x in zip(t.d1, t.value)]
    return (pd.DataFrame(rows, columns=["region", "item", "row", "col", "value"])
            .sort_values(["region", "item", "row", "col"]).reset_index(drop=True))


def NUTNED_technTerm(levl_a: dict, yield_a: dict, crop: str) -> float:
    """The technology term of a crop's need in NUTNED_ and in calc_managed_need (supply/supply_model.gms l. 1127-1137,
    fert/calc_managed_need.gms l. 43-48): the variants' shares p_technFact(LEVL, A) times SQRT(1 + p_technFact(Yield, A)
    + 0.2 $ GRAI - 0.2 $ GRAE) x (1 + p_technFact(FNUT, A)), p_technFact(FNUT, A) the variant's yield factor
    (fert/fertned.gms l. 206-207, p_technFact_FNUT; P2O5 and K2O keep it, l. 314-318):

          * SQRT(   (1.+p_technFact(RUNR,MCACT,"yield",A))
                  + 0.2 $ SAMEAS(MCACT,"GRAI")
                  - 0.2 $ SAMEAS(MCACT,"GRAE"))

          * p_technFact(RUNR,MCACT,"LEVL",A)
          * (1.+p_technFact(RUNR,MCACT,FNUT,A))

    levl_a {A: share}, yield_a {A: factor} (CAPRI's intens/techf.gms: T1 and T2 at 0.5 with +-0.2 for the crops with
    two variants, T alone for the others; sim_ini_21730's p_technFact, the same in every region). A crop without
    variants takes T at share 1."""
    from capri_mod.supply.equations.fertned import p_technFact_FNUT
    if not levl_a:
        levl_a = {"T": 1.0}
    g = 0.2 * (crop == "GRAI") - 0.2 * (crop == "GRAE")
    return sum(sh * np.sqrt(1.0 + yield_a.get(a_, 0.0) + g) * p_technFact_FNUT(yield_a.get(a_, 0.0))
               for a_, sh in levl_a.items())


def DATA_FNUT_managed(retention: float, biofix: float, mult: float, add: float, DEFR: float, techn: float) -> float:
    """A crop's managed (valued) need per ha, CAPRI's report of DATA(RUNR, MCACT, FNUT) (fert/calc_managed_need.gms
    l. 27-50, the report's DATA(crop, FNUT) row; in NUTNED_ the crops without DATA(crop, FNUT, "Y") drop out by the
    SQRT term's $ condition):

       DATA(RUNR,MCACT,FNUT,%1) $ DATA(RUNR,MCACT,"LEVL",%1)
            =
         SUM(A $  p_technFact(RUNR,MCACT,"LEVL",A),
          (DATA(RUNR,MCACT,FNUT,"Y")
              * (1-p_nitrFact(RUNR,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF"))
                   * v_cropNutNeedMultFact.L(RUNR,FNUT,A)
              + v_cropNutNeedAddFact.L(RUNR,FNUT))

              * (   p_nitrFact(RUNR,"ALL","DEFR") $ SAMEAS(FNUT,"NITF")
                  + 1 $ (NOT SAMEAS(FNUT,"NITF")))
              * <NUTNED_technTerm> );

    retention DATA(crop, FNUT, "Y") (kg/ha; fertned.gms at the year's yields), biofix the BioFix rate (N only, else
    0), mult and add v_cropNutNeedMultFact (the same for every variant in CAPRI's files) and AddFact, DEFR (N only,
    else 1), techn NUTNED_technTerm."""
    return (retention * (1.0 - biofix) * mult + add) * DEFR * techn


def loss_shares(src: pd.DataFrame) -> tuple:
    """{region: share}: CAPRI's mineral N loss share v_emiLoss(NETF, N, GasRunTot) and residue N2O share
    v_emiLoss(NETF, N2O, GasTot) of the 2030 report (reports/fert_dist_results.gms l. 68-88: the loss items over their
    flows). The residue share is the base year's too (NUTNED_ closes with it at the base year's posterior where the
    mineral share is right); the mineral share is not (the mineral fertilisers' mix moves it: Romania 0.154 at 2017
    against 0.143 at 2030), so report_bas takes CAPREG's 2017 (GASMIN + RUNMIN) / MINFER where CAPREG has it."""
    t = src[src.row.isin(ELEM) & (src.col == "NITF")]
    L, Lc = {}, {}
    for r, g in t.groupby("region"):
        it = dict(g.groupby("item").value.sum())
        mine, cres = it.get("fertDist_mine", 0.0), it.get("fertDist_cres", 0.0) + it.get("perm_cres", 0.0)
        if mine:
            L[r] = -it.get("nutNed_mine_loss_gasRunTot", 0.0) / mine
        if cres:
            Lc[r] = -it.get("nutNed_cres_loss_gasRunTot", 0.0) / cres
    return L, Lc


def report_bas(b: pd.DataFrame, regions, nuts0, L: dict, Lc: dict, defr30: dict) -> tuple:
    """CAPRI's fertiliser report at the base year (reports/fert_dist_results.gms l. 50-128, 194-210, 265-270, 382-410)
    in the dump's layout (tables()), for CAPRI's ex-post mode: the supply model's fertiliser distribution calibrated at
    "bas" (capmod/load_fert_baseline.gms l. 140-141), whose solution is the posterior mode of CAPRI's base year
    estimation (p_priFertDist "postMode", "BAS"; fert/ferttrm_bas.gms): the flows v_fertDist per group, the posterior's
    availability factors v_nutAvailFactExcr and v_nutAvailFactCRes, the need factors at "BAS", CAPREG's 2017 data
    (LEVL, MANN/MANP/MANK, the balance items, the mineral N losses), DEFR (CAPREG's fert_out), the retention
    DATA(crop, FNUT, "Y") of fert/fertned.gms on CAPREG's 2017 data (capri_crop_fertned_parts_2017.csv), the BioFix
    rates of 2017 (capri_crop_n_coefs_2017.csv), the technology term (NUTNED_technTerm) and the residues' N2O share
    (loss_shares). Each group
    item is spread over the group's crops by area (l. 382-410); the countries with regions (nuts0) sum their regions'
    items (l. 335-338) and take their own need factors. DEFR is CAPREG's (fert_out<CC>); where CAPREG's file has none
    (Norway's and Turkey's regions under their current codes) the soil factor CAPRI's 2030 reference implies
    (defr30: build_pesticide_calibration_2030.defr(); a soil property, the same at both years: checked against CAPREG's
    where both exist). Returns (v, nf, worst): worst is the largest relative gap between NUTNED_'s two sides at the
    posterior per group (the posterior is the ex-post solution where it is ~0)."""
    from capri_mod.supply.equations.fertned import DATA_FNUT_yield
    pm, av, fac, defr, dat = {}, {}, {}, {}, {}
    for r, i, row, col, x in zip(b.region, b["item"], b.row, b.col, b.value):
        if i.startswith("postMode:"):
            pm[(r, i.split(":")[1], row, col)] = x
        elif i.startswith("avail:"):
            av[(r, i.split(":")[1], col)] = x
        elif i in ("mult", "add"):
            fac[(r, i, col)] = x
        elif i == "DEFR":
            defr[r] = x
        else:
            dat[(r, row, col)] = x
    tf = read_source(TECHF)
    tf = tf[tf.row.isin(["LEVL", "Yield"])]
    techn = {}
    for r, c, row, a_, x in zip(tf.region, tf.activity, tf.row, tf.tech, tf.value):
        techn.setdefault((r, c), ({}, {}))[0 if row == "LEVL" else 1][a_] = float(x)
    fp_ = _read_csv(ENV_BASE / "capri_crop_fertned_parts_2017.csv")
    ret = {(t.capri_region, t.crop, t.nutrient): (DATA_FNUT_yield(t.o_hp, t.stra, [t.need_main], t.need_stra, t.maxf,
                                                                  bool(t.double_maxf)) if t.o_hp > 0 else 0.0)
           for t in fp_.itertuples(index=False)}
    bfc = _read_csv(ENV_BASE / "capri_crop_n_coefs_2017.csv", usecols=["capri_region", "crop", "biofix_rate"])
    bfr = {(r_, c_): float(x) for r_, c_, x in zip(bfc.capri_region, bfc.crop, bfc.biofix_rate) if x == x}
    v, nf, worst, done = {}, {}, 0.0, []
    for r in regions:
        if r in nuts0:
            continue
        lev = {c: dat.get((r, c, "LEVL"), 0.0) for c in ELEM}
        lev = {c: x for c, x in lev.items() if x > 0}
        if r not in defr and r in defr30:
            defr[r] = defr30[r]
        if not lev or r not in defr or not any(k[0] == r for k in pm):
            continue
        done.append(r)
        U = dat.get((r, "UAAR", "LEVL"), 0.0)
        v[(r, "", "UAAR", "LEVL")] = U
        for c, x in lev.items():
            v[(r, "", c, "LEVL")] = x
            for fo in MANX.values():
                if (r, c, fo) in dat:
                    v[(r, "", c, fo)] = dat[(r, c, fo)]
        for col in NUTS:
            # CAPREG's balance items per ha of UAAR, to 1000 t (NETF is a total; UVAG EUR per t)
            for it in ("EXCRET", "MTRADE", "GASANI", "RUNANI"):
                if (r, it, col) in dat:
                    v[(r, "", it, col)] = dat[(r, it, col)] * U / 1000.0
            for it in ("NETF", "UVAG"):
                if (r, it, col) in dat:
                    v[(r, "", it, col)] = dat[(r, it, col)]
            m, a = fac.get((r, "mult", col), 1.0), fac.get((r, "add", col), 0.0)
            nf[(r, col)] = (m, a)
            Df = defr[r] if col == "NITF" else 1.0
            # the mineral N loss share: CAPREG's 2017 losses over its purchases (GasRunTot: gaseous and runoff), the
            # residues' N2O share of the 2030 report (loss_shares)
            mf_ = dat.get((r, "MINFER", "NITF"), 0.0)
            l_ = ((dat.get((r, "GASMIN", "NITF"), 0.0) + dat.get((r, "RUNMIN", "NITF"), 0.0)) / mf_ if mf_ > 0
                  else L.get(r, 0.0))
            l_, lc_ = (l_, Lc.get(r, 0.0)) if col == "NITF" else (0.0, 0.0)
            avE, avC = av.get((r, "EXCR", MANX[col]), 1.0), av.get((r, "CRES", MANX[col]), 1.0)
            need = {}
            for c in lev:
                la, ya = techn.get((r, c), ({}, {}))
                bf = bfr.get((r, c), 0.0) if col == "NITF" else 0.0
                need[c] = DATA_FNUT_managed(ret.get((r, c, col), 0.0), bf, m, a, Df, NUTNED_technTerm(la, ya, c))
                v[(r, "", c, col)] = need[c]
            for g in {ngrp(c) for c in lev}:
                cs = [c for c in lev if ngrp(c) == g]
                A = sum(lev[c] for c in cs)
                mi, ex, cr = (pm.get((r, s_, g, col), 0.0) / 1000.0 for s_ in ("MINE", "EXCR", "CRES"))
                perm = g in PERM_NGRP
                own = sum(lev[c] * dat.get((r, c, MANX[col]), 0.0) for c in cs) / 1000.0 if perm else 0.0
                crp = 0.0 if perm else cr
                rt = sum(lev[c] * ret.get((r, c, col), 0.0) * sum(sh * (1.0 + techn.get((r, c), ({}, {}))[1].get(a_, 0.0))
                                                                    for a_, sh in (techn.get((r, c), ({}, {}))[0] or {"T": 1.0}).items())
                         for c in cs) / 1000.0
                bfx = sum(lev[c] * ret.get((r, c, col), 0.0) * bfr.get((r, c), 0.0) for c in cs) / 1000.0 \
                    if col == "NITF" else 0.0
                # NUTNED_'s left-hand side: the crops with DATA(crop, FNUT, "Y") (the SQRT term's $ condition)
                lhs = sum(lev[c] * need[c] for c in cs if ret.get((r, c, col), 0.0) > 0) / 1000.0
                g_it = {"fertDist_mine": mi, "fertDist_excr": ex, "fertDist_cres": cr, "perm_cres": own,
                        "nutNed_mine_loss_gasRunTot": -mi * l_, "nutNed_cres_loss_gasRunTot": -(crp + own) * lc_,
                        "nutNed_excr_unavailable": -ex * (1.0 - avE),
                        "nutNed_cres_unavailable": -(crp + own) * (1.0 - lc_) * (1.0 - avC),
                        "nutNed_retention": -rt, "nutNed_biofix": bfx, "nutNed_lhs": lhs}
                rhs = mi * (1.0 - l_) + ex * avE + (crp + own) * (1.0 - lc_) * avC
                if max(lhs, rhs) > 0.01:
                    worst = max(worst, abs(lhs - rhs) / max(lhs, rhs))
                for c in cs:
                    for it, x in g_it.items():
                        v[(r, it, c, col)] = x * lev[c] / A
    # the countries with regions: their regions' sums (the report's MSagg rows), their own need factors
    for n0 in sorted(nuts0):
        regs = [r for r in done if r[:2] == n0[:2] and r != n0]
        if not regs:
            continue
        acc = {}
        for (r, it, row, col), x in v.items():
            if r in regs:
                acc.setdefault((it, row, col), []).append((r, x))
        lev = {row: sum(x for _, x in xs) for (it, row, col), xs in acc.items() if it == "" and col == "LEVL"}
        for (it, row, col), xs in acc.items():
            if it == "" and row in ELEM and col != "LEVL":
                # per ha rows: the regions' level-weighted mean
                w = sum(v[(r, "", row, "LEVL")] for r, _ in xs)
                v[(n0, it, row, col)] = sum(v[(r, "", row, "LEVL")] * x for r, x in xs) / w if w else 0.0
            elif it == "" and row == "UVAG":
                if (n0, "UVAG", col) in dat:
                    v[(n0, it, row, col)] = dat[(n0, "UVAG", col)]
            else:
                v[(n0, it, row, col)] = sum(x for _, x in xs)
        for row, x in lev.items():
            v[(n0, "", row, "LEVL")] = x
        for col in NUTS:
            nf[(n0, col)] = (fac.get((n0, "mult", col), 1.0), fac.get((n0, "add", col), 0.0))
    return v, nf, worst


def tables(v: dict, regions, nuts0, nf: dict, with_data: set, fuv: dict, infl: float, money: float):
    """The three tables (npk_crop_coefs, npk_region, fert_dist_priors_npk) from CAPRI's fertiliser report v
    ({(region, item, row, col): value}, the dump's layout: the report's items per crop and nutrient in 1000 t, the
    crops' LEVL and DATA rows, the regional balance items in 1000 t) for the regions (nuts0: the countries with
    regions), with CAPRI's need factors nf ({(region, FNUT): (mult, add)}), the crops with DATA(c, FNUT) with_data,
    the nutrients' output unit values fuv, CAPRI's inflation factor infl to the year and the model's deflator money."""
    from capri_mod.coupling.equations.inflation_and_trend_interpolation import DATA_UVAG_IO_SIMY
    from capri_mod.data.definitions import capri_ms
    rev = {c: mc for mc, cs in MODEL.items() for c in cs}
    k_rng = []
    crow, rrow, prow = [], [], []
    worst_need = worst_man = worst_min = worst_grp = worst_own = 0.0
    grp_err = []
    for r in regions:
        lev = {c: v.get((r, "", c, "LEVL"), 0.0) for c in ELEM}
        lev = {c: x for c, x in lev.items() if x > 0}
        if not lev:
            continue
        land = v.get((r, "", "UAAR", "LEVL"), sum(lev.values()))
        for col, nut in NUTS.items():
            f = lambda item, c: v.get((r, item, c, col), 0.0)
            tot = {it: sum(f(it, c) for c in lev) for it in FLOWS}
            # NUTNED_ per crop: need = mine + loss + excr + unav + cres + own + cres losses (losses negative)
            for c in lev:
                rhs = (f("fertDist_mine", c) + f("nutNed_mine_loss_gasRunTot", c) + f("fertDist_excr", c)
                       + f("nutNed_excr_unavailable", c) + f("fertDist_cres", c) + f("perm_cres", c)
                       + f("nutNed_cres_unavailable", c) + f("nutNed_cres_loss_gasRunTot", c))
                lhs = f("nutNed_lhs", c)
                worst_need = max(worst_need, abs(rhs - lhs) / max(1.0, abs(lhs)))
            # NUTNED_ per group: CAPRI's group need against the crops' own need summed (the multiplier and the soil and
            # yield factors aside, which the model's need multiplier takes per region)
            gl, gs = {}, {}
            for c in lev:
                g_ = ngrp(c)
                gl[g_] = gl.get(g_, 0.0) + f("nutNed_lhs", c)
                gs[g_] = gs.get(g_, 0.0) + lev[c] * v.get((r, "", c, col), 0.0) / 1000.0
            tl, ts = sum(gl.values()), sum(gs.values())
            if tl > 0 and ts > 0:
                for g_ in gl:
                    if gl[g_] > 0.01 * tl:
                        e_ = abs(gs[g_] / ts - gl[g_] / tl) / (gl[g_] / tl)
                        worst_grp = max(worst_grp, e_); grp_err.append(e_)
            # pools: ManureNPK_ (manure applied = excreted - losses - net exports) and fertDistMine_
            man = v.get((r, "", "EXCRET", col), 0.0) - v.get((r, "", "MTRADE", col), 0.0) \
                - (v.get((r, "", "GASANI", col), 0.0) + v.get((r, "", "RUNANI", col), 0.0) if col == "NITF" else 0.0)
            if (r, "", "EXCRET", col) in v:
                worst_man = max(worst_man, abs(man - tot["fertDist_excr"]) / max(1.0, abs(man)))
            if (r, "", "NETF", col) in v:
                worst_min = max(worst_min, abs(v[(r, "", "NETF", col)] - tot["fertDist_mine"]) / max(1.0, tot["fertDist_mine"]))
            # the crops' own residues (levl x MANx) add up to CAPRI's reported total per permanent group (the split
            # between the group's crops is all that K162 changes)
            for g_ in PERM_NGRP:
                o_rep = sum(f("perm_cres", c) for c in lev if ngrp(c) == g_)
                o_dat = sum(lev[c] * v.get((r, "", c, MANX[col]), 0.0) / 1000.0 for c in lev if ngrp(c) == g_)
                if o_rep > 1e-6:
                    worst_own = max(worst_own, abs(o_dat - o_rep) / o_rep)
            mine, excr = tot["fertDist_mine"], tot["fertDist_excr"]
            cres, own = tot["fertDist_cres"], tot["perm_cres"]
            meff = 1.0 + tot["nutNed_mine_loss_gasRunTot"] / mine if mine > 0 else 1.0
            eav = 1.0 + tot["nutNed_excr_unavailable"] / excr if excr > 0 else float("nan")
            cav = 1.0 + (tot["nutNed_cres_unavailable"] + tot["nutNed_cres_loss_gasRunTot"]) / (cres + own) \
                if (cres + own) > 0 else float("nan")
            # the arable residue pool (fertDistCres_ rhs, supply_model.gms): per non-permanent crop, levl x DATA(crop,
            # MANN/MANP/MANK) (FOUT_T_N's output for the nutrient), scaled so the crops add up to the pool CAPRI
            # distributes. (Until 16 November 2026 the crops' NCRD/PCRD/KCRD, "from crop residues and atmospheric
            # deposition": another spread over the crops; KNOWN_ISSUES K163)
            pool_raw = {c: lev[c] * v.get((r, "", c, MANX[col]), 0.0) / 1000.0 for c in lev if ngrp(c) not in PERM_NGRP}
            sraw = sum(pool_raw.values())
            kpool = cres / sraw if sraw > 0 else 0.0
            rrow.append(dict(capri_region=r, level="nuts0" if r in nuts0 else "ru", nutrient=nut, mine_eff=meff,
                             excr_avail=eav, cres_avail=cav, uvag_eur_t=v.get((r, "", "UVAG", col), float("nan")) / money,
                             mine_kt=mine, excr_kt=excr, pool_kt=cres, own_kt=own, need_kt=tot["nutNed_lhs"],
                             land_kha=land, pool_scale=kpool,
                             fout_uvag_eur_t=DATA_UVAG_IO_SIMY(fuv.get((capri_ms(r), MANX[col]), float("nan")), infl)
                             / money))
            # the additive need factor's part per ha in each group (add_share_parts; register DEP-10 item 1b): the
            # group's crops with DATA(c, FNUT) at CAPRI's solution, those fertned gives a main-output yield
            # (capri_crop_fertned_parts_2030.csv)
            addph = {}
            if (r, col) in nf:
                for g_ in {ngrp(c) for c in lev}:
                    cs_ = [c for c in lev if ngrp(c) == g_]
                    own_ = {c: lev[c] * v.get((r, "", c, col), 0.0) for c in cs_ if (r, c) in with_data}
                    ap_ = add_share_parts(sum(f("nutNed_lhs", c) for c in cs_), sum(f("nutNed_retention", c) for c in cs_),
                                          sum(f("nutNed_biofix", c) for c in cs_),
                                          sum(w_ / NUTNED_sqrtTerm(c) for c, w_ in own_.items()), sum(own_.values()),
                                          sum(lev[c] for c in own_), *nf[(r, col)])
                    if ap_ is not None:
                        addph[g_] = ap_[1]
                        k_rng.append(ap_[0])
            # model crops
            agg = {}
            for c, x in lev.items():
                mc = rev.get(c, c)
                d = agg.setdefault(mc, dict(levl=0.0, need=0.0, pool=0.0, own=0.0, mine=0.0, add=0.0))
                d["levl"] += x
                # the need's additive part, CAPRI's v_cropNutNeedAddFact x DEFR x SQRT(...) x (1 + techn) per ha of a
                # crop with DATA(c, FNUT) (add_share_parts; register DEP-10 item 1b)
                if (r, c) in with_data:
                    d["add"] += x * addph.get(ngrp(c), 0.0) * NUTNED_sqrtTerm(c) / 1000.0
                # the crop's own need (NITF/PHOF/POTF per ha, net of fixation): CAPRI's nutNed_lhs per crop is its
                # group's need spread by area (GRAE and GRAI, fallow and the arable crops of its group get the same per
                # ha); NUTNED_ sums levl x need over the group's crops
                d["need"] += x * v.get((r, "", c, col), 0.0) / 1000.0
                d["pool"] += pool_raw.get(c, 0.0) * kpool
                # the permanent crops' own residues per crop, CAPRI's NUTNED_ term: levl x DATA(crop, MANx) (the dump's
                # perm_cres per crop is the group's total spread by area; K162)
                d["own"] += (x * v.get((r, "", c, MANX[col]), 0.0) / 1000.0) if ngrp(c) in PERM_NGRP else f("perm_cres", c)
                d["mine"] += f("fertDist_mine", c)
            # (GRAE and GRAI on their own rows here too until 7 November 2026: the model's crops since)
            for mc, d in agg.items():
                mc = mc.lstrip("_")
                L = d["levl"]
                crow.append(dict(capri_region=r, model_crop=mc, nutrient=nut, levl_kha=L,
                                 need_kg_ha=1000.0 * d["need"] / L, pool_kg_ha=1000.0 * d["pool"] / L,
                                 own_kg_ha=1000.0 * d["own"] / L, mine_kg_ha=1000.0 * d["mine"] / L,
                                 add_share=(d["add"] / d["need"] if d["need"] > 0 else 0.0)))
            # priors per crop group (posterior mode per ha of CAPRI's 2030 run, accuracy 1)
            garea = {}
            for c, x in lev.items():
                garea[ngrp(c)] = garea.get(ngrp(c), 0.0) + x
            for g in NGRPS:
                A = garea.get(g, 0.0)
                if A <= 0:
                    continue
                cs = [c for c in lev if ngrp(c) == g]
                fl = lambda s: sum(f(f"fertDist_{s}", c) for c in cs) * 1000.0 / A
                mi, ex, cr = fl("mine"), fl("excr"), (0.0 if g in PERM_NGRP else fl("cres"))
                if mi + ex + cr <= 0:
                    continue
                prow.append(dict(capri_region=r, level="nuts0" if r in nuts0 else "ru", nutrient=nut, ngrp=g,
                                 perm=int(g in PERM_NGRP), area_kha=A, mine_kg_ha=mi, excr_kg_ha=ex, cres_kg_ha=cr,
                                 accuracy=1.0))
    print(f"NUTNED_ identity per crop: worst relative residual {worst_need:.2e}")
    if k_rng:
        kq = np.quantile(k_rng, [0.05, 0.5, 0.95])
        print(f"NUTNED_'s factor DEFR x SQRT(...) x (1 + techn) at CAPRI's solution: 5-50-95% {kq[0]:.3f} {kq[1]:.3f} {kq[2]:.3f}")
    print(f"group need from the crops' own need (sum levl x NITF) against CAPRI's group need: worst {worst_grp:.2e}, "
          f"median {np.median(grp_err) if grp_err else float('nan'):.2e}")
    print(f"ManureNPK_ (EXCRET - GASANI - RUNANI - MTRADE = sum of manure flows): worst {worst_man:.2e}")
    print(f"permanent groups' own residues, sum of levl x MANx against CAPRI's perm_cres: worst {worst_own:.2e}")
    print(f"fertDistMine_ (NETF = sum of mineral flows): worst {worst_min:.2e}")
    cdf = pd.DataFrame(crow).sort_values(["capri_region", "model_crop", "nutrient"])
    rdf = pd.DataFrame(rrow).sort_values(["capri_region", "nutrient"])
    pdf = pd.DataFrame(prow).sort_values(["capri_region", "nutrient", "ngrp"])
    return cdf, rdf, pdf


def main_bas(download: bool) -> None:
    """The base year's four tables (see the docstring) from CAPRI's report at the base year (report_bas)."""
    sys.path.insert(0, str(ROOT / "tools" / "lib"))
    import _money
    from capri_mod.coupling.equations.inflation_and_trend_interpolation import p_inflationFactor
    if download:
        KEEP_BAS.parent.mkdir(parents=True, exist_ok=True)
        write_source(extract_bas(), KEEP_BAS, index=False)
        print(f"kept {KEEP_BAS.relative_to(ROOT)}")
    b = read_source(KEEP_BAS, dtype={"region": str, "item": str, "row": str, "col": str}, keep_default_na=False)
    b["value"] = b["value"].astype(float)
    # the regions as the 2030 path takes them (the dataOut's NUTS 2 regions and countries): the set is not of the year
    src = read_source(SRC, keep_default_na=False)
    regions = sorted({r for r in src.region if len(r) == 8})
    nuts0 = {r for r in regions if r.endswith("000000") and
             any(x.startswith(r[:2]) and not x.endswith("000000") for x in regions)}
    L, Lc = loss_shares(src)
    import build_pesticide_calibration_2030 as PC
    defr30, _sp = PC.defr()
    d17 = {r: x for r, i, x in zip(b.region, b["item"], b.value) if i == "DEFR"}
    dd = [abs(d17[r] / defr30[r] - 1.0) for r in d17 if r in defr30]
    print(f"DEFR: CAPREG's (fert_out) against CAPRI's 2030 reference in {len(dd)} regions: largest relative difference "
          f"{max(dd):.1e}; the 2030 reference's taken in {len([r for r in defr30 if r not in d17])} regions without CAPREG's")
    v, nf, worst = report_bas(b, regions, nuts0, L, Lc, defr30)
    print(f"NUTNED_ at the base year's posterior (CAPRI's ex-post solution): largest relative gap between its sides per "
          f"group {worst:.2e}")
    have = sorted({k[0] for k in v})
    missing = [r for r in regions if r not in have]
    if missing:
        print(f"regions of the 2030 file without base-year records (left out): {missing}")
    fp_ = _read_csv(ENV_BASE / "capri_crop_fertned_parts_2017.csv", usecols=["capri_region", "crop", "o_hp"])
    with_data = {(r_, c_) for r_, c_, o_ in zip(fp_.capri_region, fp_.crop, fp_.o_hp) if o_ > 0}
    money = _money.deflator(2017)
    infl = p_inflationFactor(1.019, 2017, 2017)
    cdf, rdf, pdf = tables(v, have, nuts0 & set(have), nf, with_data, fout_uvag(), infl, money)
    out = ENV_BASE
    sh = pd.DataFrame([dict(region=r, item=i, row=row, col=c, value=x) for (r, i, row, c), x in v.items()
                       if i == "" and row in ("EXCRET", "MTRADE")])
    applied_share(sh).to_csv(out / "manure_npk_applied_share_2017.csv", index=False)
    cdf.to_csv(out / "npk_crop_coefs_2017.csv", index=False)
    rdf.to_csv(out / "npk_region_2017.csv", index=False)
    pdf.to_csv(out / "fert_dist_priors_npk_2017.csv", index=False)
    print(f"npk_crop_coefs_2017.csv {len(cdf)} rows; npk_region_2017.csv {len(rdf)} rows; "
          f"fert_dist_priors_npk_2017.csv {len(pdf)} rows")
    old = _read_csv(out / "fert_dist_priors_2017.csv")
    m = pdf[pdf.nutrient == "N"].merge(old, on=["capri_region", "ngrp"], suffixes=("", "_old"))
    d = max((m[c] - m[c + "_old"]).abs().max() for c in ("mine_kg_ha", "excr_kg_ha", "cres_kg_ha"))
    print(f"N priors against fert_dist_priors_2017.csv: {len(m)} rows of {len(old)}, largest difference {d:.2e} kg/ha")


def main():
    sys.path.insert(0, str(ROOT / "tools" / "lib"))
    import _money
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path, help="a local copy of the raw set's capri/ folder (default: downloaded)")
    ap.add_argument("--capreg-dir", type=Path, default=SOURCES / "capreg")
    ap.add_argument("--out-dir", type=Path, default=None, help="where to write the outputs (default: the year's folder)")
    ap.add_argument("--year", type=int, default=2030, choices=(2017,) + SIMULATION_YEARS,
                    help="a simulation year (CAPRI's reference of the year) or 2017 (the base year)")
    ap.add_argument("--download", action="store_true", help="with --year 2017: read the raw set (else the kept extract)")
    a = ap.parse_args()
    if a.year == 2017:
        return main_bas(a.download)
    year = a.year
    money = _money.deflator(year)
    environment = environment_dir(year)
    out = a.out_dir or environment
    out.mkdir(parents=True, exist_ok=True)
    src_file = src_path(year)
    src = extract(a.raw, year)
    src_file.parent.mkdir(parents=True, exist_ok=True)
    write_source(src, src_file, index=False)
    print(f"extracted {len(src)} rows -> {src_file}")
    src = read_source(src_file, keep_default_na=False)
    applied_share(src).to_csv(out / f"manure_npk_applied_share_{year}.csv", index=False)
    v = {(r.region, r.item, r.row, r.col): r.value for r in src.itertuples(index=False)}
    regions = sorted({r for r in src.region if len(r) == 8})
    nuts0 = {r for r in regions if r.endswith("000000") and
             any(x.startswith(r[:2]) and not x.endswith("000000") for x in regions)}
    # the 2030 invocation keeps CAPRI's sim_ini extracts (the pipeline's one writer of them); 2040 and 2050 read the
    # year's own sim_ini
    nf = need_factors(keep=year == 2030, year=year)
    from capri_mod.coupling.equations.inflation_and_trend_interpolation import p_inflationFactor
    fuv = fout_uvag(keep=year == 2030, year=year)
    infl = p_inflationFactor(1.019, year, 2017)       # CAPRI's p_infl (pol_input/agenda.gms l. 46)
    assert abs(infl / money - 1.0) < 1e-9, (infl, money)
    # the crops with DATA(c, FNUT) at CAPRI's solution of the year: fertned's crops with a main-output yield
    fp_ = _read_csv(environment / f"capri_crop_fertned_parts_{year}.csv", usecols=["capri_region", "crop", "o_hp"])
    with_data = {(r_, c_) for r_, c_, o_ in zip(fp_.capri_region, fp_.crop, fp_.o_hp) if o_ > 0}
    cdf, rdf, pdf = tables(v, regions, nuts0, nf, with_data, fuv, infl, money)
    cdf.to_csv(out / f"npk_crop_coefs_{year}.csv", index=False)
    rdf.to_csv(out / f"npk_region_{year}.csv", index=False)
    pdf.to_csv(out / f"fert_dist_priors_npk_{year}.csv", index=False)
    print(f"npk_crop_coefs_{year}.csv {len(cdf)} rows; npk_region_{year}.csv {len(rdf)} rows; "
          f"fert_dist_priors_npk_{year}.csv {len(pdf)} rows")
    for nut in ("N", "P", "K"):
        q = rdf[rdf.nutrient == nut]
        print(f"  {nut}: mineral efficiency median {q.mine_eff.median():.3f}, manure availability median "
              f"{q.excr_avail.median():.3f}, residue availability median {q.cres_avail.median():.3f}, "
              f"pool scale median {q.pool_scale.median():.3f}, price median {q.uvag_eur_t.median():.0f} EUR/t")
    # the N priors must be those of fert_dist_priors_<year>.csv
    old = _read_csv(environment / f"fert_dist_priors_{year}.csv")
    m = pdf[pdf.nutrient == "N"].merge(old, on=["capri_region", "ngrp"], suffixes=("", "_old"))
    d = max((m[c] - m[c + "_old"]).abs().max() for c in ("mine_kg_ha", "excr_kg_ha", "cres_kg_ha"))
    print(f"N priors against fert_dist_priors_{year}.csv: {len(m)} rows, largest difference {d:.2e} kg/ha")
    # manure P and K per model head (CAPRI 2017 regional totals / the model's herds): base-year coefficients, written
    # with the 2030 invocation
    if year != 2030:
        return
    if a.capreg_dir.exists():
        import build_livestock_output_coef as B
        out_base = ENV_BASE if out == ENV else out
        for item, name in (("MANP", "livestock_manure_p_coef.csv"), ("MANK", "livestock_manure_k_coef.csv")):
            t = B.build(a.capreg_dir, item)
            t.to_csv(out_base / name)
            print(f"{name}: {t.shape[0]} regions x {t.shape[1]} animals")
    else:
        print(f"CAPREG dumps not at {a.capreg_dir}: manure P/K per head not rebuilt")


if __name__ == "__main__":
    main()
