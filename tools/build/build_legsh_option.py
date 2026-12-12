"""CAPRI's increased legume share in temporary grassland (LegSh; envind/leg_share.gms) per model region, for the
regional model's legume share column (capri_mod/supply/abatement.py _legsh_spec).

CAPRI's Green Deal settings (pol_input/greendeal/refpol_endotech_all_sup.gms: ghgAbatement on, %ghgTechLegSh% 1 l. 148,
LegSh in the active list l. 213-222, premCapMitTech off) give the option where the member state has it in mitiTech_map
(27 member states in sim_ini_21730): one share v of other arable fodder (OFAR), 0 <= v <= MaxShare (1), IniShare 0
(miti_data_jul15 has none); OFAR's fixation x (1 + othImpact x v) in NUTNED_, e_BIOFIX and the fixation's N2O; its cost
per ha of OFAR. The statements as named functions: capri_mod/supply/equations/leg_share.py.

Per region the table carries:
  - othImpact (the member state's, l. 33-36 and 45-47) and the part of OFAR's N need in NUTNED_ the option removes at
    v = 1 (need_share: D b o k / (D (1 - b) k + a), NUTNED_LegSh_needShare), from CAPRI's simulation data:
    DATA(r, OFAR, NITF, Y) and p_nitrFact(r, OFAR, BioFix) as fertned.gms and fertpar.gms set them
    (capri_crop_n_coefs_2030.csv: data_nitf, biofix_rate; tools/build/build_capri_crop_n_coefs.py),
    v_cropNutNeedMultFact(r, NITF, T) (crop_nut_need_mult_fact_2030.csv: the same for T, T1 and T2 in sim_ini_21730) and
    v_cropNutNeedAddFact(r, NITF) (sim_ini_21730);
  - the cost parameters of the member state (miti_data_jul15: costParLin, pmpParLin = Subs0 - costParLin, pmpParSqr =
    Subs1 - Subs0), inflated to the simulation year as envind/ghgMiti.gms l. 155-158 does (p_infl^(2030 - 2017)), on
    the temporary grassland part of OFAR (x (1 - FLEG), l. 40-42), over the model's deflator(2030) (tools/lib/_money.py),
    so in the model's (2017) money;
  - leg_share.gms's p_fertCostGains (l. 53-73, p_fertCostGains in leg_share.py), CAPRI's addition to pmpParLin: the N
    need the option removes at share 1 at the member state's unit value of mineral N, with DEFR = p_nitrFact(r, ALL,
    DEFR) as tools/build/build_pesticide_calibration_2030.py defr() recovers it from CAPRI's 2030 reference, 1 -
    p_emiLoss(r, NETF, N, GasRunTot) (npk_region_2030.csv mine_eff of N, 1 + the reported loss over the mineral N;
    tools/build/build_npk_balance_2030.py) and the unit value of NITF in the model's money (its uvag_eur_t) and p_technFact(r, OFAR, Yield/NITF, T)
    (techn_fact_2030.parquet; none for OFAR at T, so 0 as in CAPRI). The regional model adds it to pmp_lin with
    supply.fert_option_cal = "capri" (capri_mod/supply/calibration.py). Against CAPRI's 2030 reference
    (res_greendeal_refpol_endotech_all_ini_21730.gdx, pmpParLin - pmp_lin, both in one money): 182 of the 185 regions
    within 5e-9 relative; UKN00000 +22.6 %, FI130000 +0.52 %, FI200000 +0.50 % (KNOWN_ISSUES K234: 1 - GasRunTot,
    othImpact and the unit value are CAPRI's there, so the difference is in D b k DEFR).
Rows only where the option acts: othImpact > 0 (it is 0 where the member state's grassland rate is at least 0.15: EE,
EL, HU, IT among those with the option; EL, HU and IT have no cost data either) and OFAR has data in the region.

Sources: capri_data/sources/raw/capri/dat/scen/ghgtech/miti_data_jul15_p_ghgMiti.parquet (CAPRI's miti_data_jul15.gdx),
sim_ini_21730's mitiTech_map, capri_sources/gams/fert/fertpar.gms (p_nitrFact's RALL rates, p_nfixRate_gras; read as
build_capri_crop_n_coefs.py reads them), sim_ini_21730's DATA (the FLEG share at BAS), v_cropNutNeedAddFact and p_infl
(the raw set's results/simini/sim_ini_21730, tools/lib/raw_set.reference_listing; capri_sources/reference until 9
December 2026), the two tables above,
capri_data/baselines/capri_greendeal_ref/1730/environment/npk_region_2030.csv,
capri_data/sources/intermediate/technology/techn_fact_2030.parquet, and DEFR's inputs (build_pesticide_calibration_2030
defr()).

Output: legsh_option_<year>.csv in the year's folder (capri_data/2017/abatement/mitigation/legsh_option.csv until
5 December 2026)
    region, ms, fleg_share, nfix_rate_gras, biofix_ofar, othimpact_biofix, data_nitf_ofar, mult_fact_nitf,
    add_fact_nitf, need_share, cost_lin_eur_ha, pmp_lin, pmp_sqr, subs0, subs1, max_share, fert_cost_gains

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above, to capri_data/baselines/capri_greendeal_ref/1730/
abatement/mitigation/legsh_option_2030.csv; 2017, the base year, CAPRI's ex-post data: capri_crop_n_coefs_2017.csv,
crop_nut_need_mult_fact_2017.csv and npk_region_2017.csv (CAPREG's 2017 data, K252), v_cropNutNeedAddFact at "BAS"
(priFertDist's p_CropNutNeedAddFact, the kept extract capri_data/sources/raw/capri/results/fert/npk_bas.parquet), no
technology factor (CAPRI's p_technFact at the base year: none; for OFAR at T none at 2030 either), CAPRI's inflation
p_infl ** 0 (1); DEFR CAPRI's constant (defr(); CAPREG's fert_out DEFR the same within 1e-8), to
capri_data/2017/abatement/mitigation/legsh_option_2017.csv.

    python tools/build/build_legsh_option.py [--check] [--year 2030 | 2017]
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "tools" / "lib")); sys.path.insert(0, str(ROOT / "tools" / "build"))
from paths import SOURCES  # noqa: E402  (CAPRI's material outside the repository)
from _money import deflator                                             # noqa: E402
from raw_set import reference_listing                                  # noqa: E402  (sim_ini_21730 on the raw set)
from build_capri_crop_n_coefs import capri_tables, simini               # noqa: E402  (fertpar.gms's tables, DATA)
from capri_mod.supply.equations.fertpar import p_nitrFact_BioFix        # noqa: E402
from build_pesticide_calibration_2030 import defr                       # noqa: E402  (p_nitrFact(r, ALL, DEFR))
from capri_mod.supply.equations.leg_share import (                     # noqa: E402
    othImpact_BioFix_LegSh_full, LegSh_costPar, othImpact_BioFix_LegSh, NUTNED_LegSh_needShare, p_fertCostGains)

MITI = DATA_DIR / "sources" / "raw" / "capri" / "dat" / "scen" / "ghgtech" / "miti_data_jul15_p_ghgMiti.parquet"
TECHF = DATA_DIR / "sources" / "intermediate" / "technology" / "techn_fact_2030.parquet"
UNITS = DATA_DIR / "codes" / "regional_units.csv"
SIM, BAS = 2030, 2017
NPK_BAS = DATA_DIR / "sources" / "raw" / "capri" / "results" / "fert" / "npk_bas.parquet"


def _addfact() -> dict:
    """v_cropNutNeedAddFact(r, NITF) of sim_ini_21730 (its level)."""
    fh = reference_listing("v_cropNutNeedAddFact")
    return {r["d0"].upper(): float(r["level"]) for r in csv.DictReader(fh) if r["d1"].upper() == "NITF"}


def _addfact_bas() -> dict:
    """v_cropNutNeedAddFact(r, NITF) at the base year: priFertDist's p_CropNutNeedAddFact at "BAS" (npk_bas.parquet)."""
    b = pd.read_parquet(NPK_BAS)
    b = b[(b["item"] == "add") & (b["col"] == "NITF")]
    return {str(r).upper(): float(v) for r, v in zip(b["region"], b["value"])}


def main(check: bool = False, year: int = SIM):
    from _year_io import ypath
    OUT = ypath("abatement/mitigation/legsh_option_{SIMY}.csv", year)
    CROPN_, MULT_, NPK_ = (ypath(f"environment/{n}_{{SIMY}}.csv", year)
                           for n in ("capri_crop_n_coefs", "crop_nut_need_mult_fact", "npk_region"))
    T = capri_tables(SOURCES / "gams")
    _, fleg = simini(reference_listing("DATA"))
    m = pd.read_csv(reference_listing("mitiTech_map"))
    ms_on = {str(r).upper() for r, t in zip(m.iloc[:, 0], m.iloc[:, 2]) if str(t).upper() == "LEGSH"}
    miti = pd.read_parquet(MITI)
    miti = miti[miti["technology"].str.upper() == "LEGSH"]
    par = {(str(r).upper(), str(i)): float(v) for r, i, v in zip(miti["region"], miti["info"], miti["value"])}
    p_infl = float(pd.read_csv(reference_listing("p_infl"), float_precision="round_trip")["value"].iloc[0])
    infl = p_infl ** (int(year) - BAS) / deflator(int(year))
    cn = pd.read_csv(CROPN_, float_precision="round_trip")
    cn = cn[cn["crop"] == "OFAR"].set_index("capri_region")
    kap = pd.read_csv(MULT_, float_precision="round_trip").set_index("capri_region")["x"]
    add = _addfact() if int(year) == SIM else _addfact_bas()
    DEFR, spread = defr()
    assert spread < 1e-6, spread
    npk = pd.read_csv(NPK_, float_precision="round_trip")
    npk = npk[(npk["nutrient"] == "N") & (npk["level"] == "ru")].set_index("capri_region")
    tf = pd.read_parquet(TECHF)
    tf = tf[(tf["activity"] == "OFAR") & (tf["tech"] == "T")]
    if int(year) != SIM:
        tf = tf.iloc[0:0]                                            # no technology factor at the base year
    TF = {(r, w): float(x) for r, w, x in zip(tf["region"], tf["row"], tf["value"])}
    units = pd.read_csv(UNITS).set_index("region")["capri_ms"]
    bf_fleg, bf_grae = T["rall"].get("FLEG", 0.0), T["rall"].get("GRAE", 0.0)
    rows = []
    for reg, ms in units.items():
        ms = str(ms).upper()
        if ms not in ms_on or (ms, "costParLin") not in par or reg not in cn.index:
            continue
        g = T["nfix"].get(ms)
        g_ = float(g) if g else float(bf_grae)                       # fertpar.gms l. 295: the GRAE rate where none
        # the region's own DATA(r, FLEG, LEVL, BAS), 0 where CAPRI's DATA has none (leg_share.gms l. 40-43 takes
        # DATA(RS, ...) of the region; UKN00000, FI130000, FI200000 have none in sim_ini_21730): until 30 November 2026
        # the member state's share stood in (KNOWN_ISSUES K234)
        s_ms, s_r = fleg.get(ms, 0.0), fleg.get(reg, 0.0)
        o = othImpact_BioFix_LegSh(othImpact_BioFix_LegSh_full(g_, s_ms, bf_fleg),
                                   p_nitrFact_BioFix("OFAR", 0.0, g, s_ms, bf_fleg, bf_grae))
        if not o > 0:
            continue
        D, b = float(cn.at[reg, "data_nitf"]), float(cn.at[reg, "biofix_rate"])
        k, a = float(kap.get(reg, float("nan"))), float(add.get(reg, 0.0))
        if not (D > 0 and k == k):
            continue
        cost = {i: LegSh_costPar(par.get((ms, i), 0.0), s_r) * infl for i in ("costParLin", "pmpParLin", "pmpParSqr",
                                                                               "subs0", "subs1")}
        rows.append({"region": reg, "ms": ms, "fleg_share": s_r, "nfix_rate_gras": g_, "biofix_ofar": b,
                     "othimpact_biofix": o, "data_nitf_ofar": D, "mult_fact_nitf": k, "add_fact_nitf": a,
                     "need_share": NUTNED_LegSh_needShare(D, b, o, k, a),
                     "cost_lin_eur_ha": cost["costParLin"], "pmp_lin": cost["pmpParLin"], "pmp_sqr": cost["pmpParSqr"],
                     "subs0": cost["subs0"], "subs1": cost["subs1"], "max_share": par.get((ms, "MaxShare"), 1.0),
                     "fert_cost_gains": p_fertCostGains(D, b, o, k, DEFR[reg], 1.0 - float(npk.at[reg, "mine_eff"]),
                                                        float(npk.at[reg, "uvag_eur_t"]), TF.get((reg, "Yield"), 0.0),
                                                        TF.get((reg, "NITF"), 0.0))})
    out = pd.DataFrame(rows)
    print(f"legume share: {len(out)} regions in {out['ms'].nunique()} member states; othImpact median "
          f"{out['othimpact_biofix'].median():.3f}, need share median {out['need_share'].median():.4f}; "
          f"inflation x deflator {infl:.12f}")
    if check:
        old = pd.read_csv(OUT, float_precision="round_trip")
        pd.testing.assert_frame_equal(old, out[old.columns].astype(old.dtypes.to_dict()), check_exact=False, rtol=1e-12)
        if list(old.columns) != list(out.columns):
            print("the table lacks the columns", [c for c in out.columns if c not in old.columns])
        print("unchanged:", OUT.relative_to(ROOT))
        return
    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT, index=False)
    print("wrote", OUT.relative_to(ROOT), len(out))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--year", type=int, default=SIM, choices=(SIM, BAS))
    _a = ap.parse_args()
    main(_a.check, _a.year)
