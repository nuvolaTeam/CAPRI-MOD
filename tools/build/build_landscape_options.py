"""CAPRI's landscape features for biodiversity (envind/landscape.gms, %ghgTechBiod%; capri_mod/supply/equations/
landscape.py) per regional unit and feature, for the regional model's six feature columns, and the buffer strips'
maximum shares CAPRI's landscape file cuts when both options are on.

CAPRI's settings: premCapMitTech off (l. 139-175 and 476-504 commented out), ghgTechCali off (the calibration
l. 365-572). The file's statements depend on two other switches, so the table holds both cases:
- %ghgTechBuff% (column buff): with the buffer strips the woody and grassy features are net of the strips' initial area
  (l. 118-127) and the features' runoff and leaching effects are scaled by the strips' (l. 242-261);
- with the buffer strips, the strips' MaxShare is cut where the options' cumulative reduction at their maximum shares
  passes 100% (l. 263-301); that reduction counts biochar's leaching effect where biochar.gms is included
  (%ghgTechBioChar% 1, capmod.gms l. 1117, before landscape.gms): landscape_buffer_maxshare.csv, column biochar.
The tillage options' effects always enter (%ghgTechTill% 1 in CAPRI's reference files; tillage.gms is included before
landscape.gms, capmod.gms l. 1118).

Sources:
- the features' shares p_featCharShares: CAPRI's statements, landscape.gms l. 22-53 (LUCAS, national values;
  capri_sources/gams), and the NUTS 2 data p_featCharShares0 (dat/envind/landscape_nuts2.gdx, the project lead's file of
  28 November 2026, on the raw set since; until 9 December 2026 read from capri_sources/received/2026-11-28_dep8),
  extracted to
  capri_data/sources/raw/capri/dat/envind/landscape_nuts2.parquet;
- the soil carbon p_socData, crop land's (capri_data/sources/raw/capri/dat/envind/soc_data.parquet,
  tools/build/build_buffer_strip_options.py's extract);
- DATA(ru, UAAR | arbAct, LEVL, Y) of sim_ini_21730 (capri_data/sources/raw/capri/results/sim_ini_21730/
  mitigation_options_simini.parquet) and DATA(ru, GROF, NMIN | NMAN, Y) (the raw set's results/simini/sim_ini_21730
  as the listing DATA.csv.gz, tools/lib/raw_set.ReferenceDir; extracted to capri_data/sources/raw/capri/results/
  sim_ini_21730/grof_n_inputs_simini.parquet);
- CAPRI's ini calibration run's v_Miti of the features (costsavings_ini_21730_jul15.gdx, the raw set's results/envind),
  extracted to
  capri_data/sources/intermediate/ghgtech/capri_costsavings_landscape_2030.parquet: level 0, marginal Eps (0) and upper
  bound +INF in every unit (the features not active in that run), so costsaving0 is 0 (until 9 December 2026 the
  upper column held the level: tools/lib/_gdx.read_symbol reads no bounds; no reader used it);
- the buffer strips' table (buffer_strip_options.csv: ini_share, max_share, cropyld, no3srun, no3mrun), the tillage
  options' (tillage_options.csv: max_share, no3slea, no3mlea) and biochar's (biochar_option.csv: max_share, no3lea).

Money: CAPRI inflates the cost parameters to the simulation year (l. 550-552); the model's 2017 money divides them by
the same deflator (tools/lib/_money.py), so the table holds the statements' base values. The years of the soil carbon
term: CALYEA(2030) - CALYEA(BAS), 2030 - 2017.

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above; 2017, the base year: the levels and GROF's NMIN and
NMAN at CAPREG's 2017 results (tools/lib/_year_io.option_levels, grof_n; capreg_y), the buffer strips', the tillage
options' and biochar's tables of 2017, the soil carbon term over max(20, years) = 20 years at both years, and
costsaving0 0 as at 2030 (the features in no CAPRI calibration run's model: fixed at 0 in the 2030 ini run, off in
every CAPRI scenario file).

Output: landscape_options_<year>.csv and landscape_buffer_maxshare_<year>.csv in the year's folder
(capri_data/baselines/capri_greendeal_ref/1730/abatement/mitigation/ at 2030, capri_data/2017/abatement/mitigation/ at
2017; capri_data/2017/abatement/mitigation/landscape_options.csv and landscape_buffer_maxshare.csv until 5 December
2026)
        landscape_options_<year>.csv
    region, buff, technology, ini_share, max_share, cost_lin_eur_ha, costsaving0_eur_ha, max_increase, relsubs0,
    relsubs1, subs0, subs1, pmp_sqr, pmp_lin, case, no3lea, no3run, co2ero, co2seq_t_ha, noc_ini_share, woody_pct,
    grassy_pct, wet_pct
        landscape_buffer_maxshare_<year>.csv
    region, biochar, technology, target, ini_share, max_share, max_share_landscape, leach_red_max, run_red_max

    python tools/build/build_landscape_options.py [--check] [--year 2030 | 2017]
"""
from __future__ import annotations

import argparse
import csv
import gzip
import sys
from collections import defaultdict
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib")]
from paths import SOURCES  # noqa: E402  (CAPRI's material outside the repository)
from gams_text import table  # noqa: E402
from _sources_io import read_source, write_source  # noqa: E402
from _money import BASE_YEAR  # noqa: E402
from capri_mod.data.definitions import capri_pairs, capri_set  # noqa: E402
from capri_mod.supply.equations import landscape as L  # noqa: E402

GMS = SOURCES / "gams" / "envind" / "landscape.gms"
RAW = DATA_DIR / "sources" / "raw" / "capri"
NUTS2 = RAW / "dat" / "envind" / "landscape_nuts2.parquet"
SOC = RAW / "dat" / "envind" / "soc_data.parquet"
from _year_io import SIMINI_GROF_N as GROF_N, grof_n, option_levels, ypath  # noqa: E402
SAVINGS = DATA_DIR / "sources" / "intermediate" / "ghgtech" / "capri_costsavings_landscape_2030.parquet"


def _extract():
    """The GDX and sim_ini inputs, from the raw set, to the kept Parquet extracts."""
    from raw_set import ReferenceDir, records
    rec = sorted((str(r[0]), str(r[1]).lower(), float(r[2]))
                 for r in records("dat/envind/landscape_nuts2", "p_featCharShares0"))
    write_source(pd.DataFrame(rec, columns=["region", "featchar", "value"]), NUTS2, index=False)
    ini = "results/envind/costsavings_ini_21730_jul15"
    techs = {t.upper() for t in L.MITI_TECH_BIOD}
    fld = {f: {tuple(r[:-1]): float(r[-1]) for r in records(ini, "v_Miti", field=f)
               if str(r[2]).upper() in techs and str(r[3]).upper() == "BIODIV"}
           for f in ("level", "marginal", "upper")}
    keys = sorted(set().union(*fld.values()))
    rec = [(k[0], k[1], k[2], k[3], "ini", fld["level"].get(k, 0.0), fld["marginal"].get(k, 0.0),
            fld["upper"].get(k, 0.0)) for k in keys]
    write_source(pd.DataFrame(rec, columns=["region", "activity", "technology", "target", "run", "level",
                                            "marginal", "upper"]), SAVINGS, index=False)
    data = ReferenceDir() / "DATA.csv.gz"
    if data.exists():
        rec = []
        with gzip.open(data, "rt", newline="") as fh:
            for r in csv.DictReader(fh):
                if r["d1"] == "GROF" and r["d2"] in ("NMIN", "NMAN") and r["d3"] == "Y":
                    rec.append((r["d0"], r["d2"], float(r["value"])))
        write_source(pd.DataFrame(sorted(rec), columns=["region", "item", "value"]), GROF_N, index=False)


def _calibrated(k1, m0, m1, cs0):
    """The calibration's columns of a feature of cost k1 per ha, initial share m0, maximum share m1."""
    mi = L.MaxIncrease_biod(m1, m0)
    r0, r1, case = L.relSubs_biod(k1, 0.0, m0, mi)
    s0, s1 = L.Subs_biod(r0, k1), L.Subs_biod(r1, k1)
    g2 = L.pmpParsqr_biod(s0, s1, m1, m0)
    return {"ini_share": m0, "max_share": m1, "cost_lin_eur_ha": k1, "costsaving0_eur_ha": cs0, "max_increase": mi,
            "relsubs0": r0, "relsubs1": r1, "subs0": s0, "subs1": s1, "pmp_sqr": g2,
            "pmp_lin": L.pmpParlin_biod(s0, k1, g2, m0, cs0), "case": case}


def main(check: bool = False, year: int = 2030):
    OUT = ypath("abatement/mitigation/landscape_options_{SIMY}.csv", year)
    OUT_BUFF = ypath("abatement/mitigation/landscape_buffer_maxshare_{SIMY}.csv", year)
    if not check and int(year) == 2030:              # the extracts: the 2030 runs' and of no year (read at 2017)
        _extract()
    tab = defaultdict(dict)
    for r, c, v in table(GMS, "p_featCharShares", 1):
        tab[r][c.lower()] = v
    n2 = defaultdict(dict)
    for x in read_source(NUTS2, keep_default_na=False).itertuples(index=False):
        n2[x.region][x.featchar] = float(x.value)
    soc = {(x.region, x.cols.lower()): float(x.value)
           for x in read_source(SOC, keep_default_na=False).itertuples(index=False)}
    sim = option_levels(year)
    uaar = {x.region: float(x.value) for x in sim[sim["cols"] == "UAAR"].itertuples(index=False)}
    arb = {c.upper() for c in capri_set("arbAct")}
    arb_l = defaultdict(float)
    for x in sim[sim["cols"].isin(arb)].itertuples(index=False):
        arb_l[x.region] += float(x.value)
    gn = defaultdict(dict)
    for x in grof_n(year).itertuples(index=False):
        gn[x.region][x.item] = float(x.value)
    sav = read_source(SAVINGS)            # the 2030 ini run's at both years (costsaving0 0; the docstring)
    m0_run = {(x.region, str(x.technology).lower()): float(x.marginal) for x in sav.itertuples(index=False)}
    bt = pd.read_csv(ypath("abatement/mitigation/buffer_strip_options_{SIMY}.csv", year), float_precision="round_trip")
    buff = defaultdict(dict)
    for x in bt.itertuples(index=False):
        buff[x.region][(x.technology, x.target)] = {"ini_share": float(x.ini_share), "max_share": float(x.max_share),
                                                     "cropyld": float(x.cropyld), "no3srun": float(x.no3srun),
                                                     "no3mrun": float(x.no3mrun)}
    tt = pd.read_csv(ypath("abatement/mitigation/tillage_options_{SIMY}.csv", year), float_precision="round_trip")
    till = defaultdict(dict)
    for x in tt.itertuples(index=False):
        till[x.region][x.technology] = {"max_share": float(x.max_share), "no3slea": float(x.no3slea),
                                        "no3mlea": float(x.no3mlea)}
    bc = {x.region: {"max_share": float(x.max_share), "no3lea": float(x.no3lea)}
          for x in pd.read_csv(ypath("abatement/mitigation/biochar_option_{SIMY}.csv", year),
                               float_precision="round_trip").itertuples(index=False)}
    ms_of = {ru.upper(): ms.upper() for ms, ru in capri_pairs("MS_RU")}
    years = int(year) - BASE_YEAR
    k1 = L.costParLin_biod()
    rus = [ru for ru in sorted(ms_of) if uaar.get(ru, 0.0) > 0]
    # the features' shares, initial and maximum shares, and their effects before the 13% cap, per region and case
    pre = {}
    for ru in rus:
        fc = L.p_featCharShares_ru(tab.get(ru, {}), n2.get(ru, {}), tab.get(ms_of[ru], {}))
        for bf in (0, 1):
            f = L.p_featCharShares_noBuff(fc, sum(b["ini_share"] * b["cropyld"] for b in buff.get(ru, {}).values())) \
                if bf else fc
            ini = L.IniShare_biod(f)
            mx = L.MaxShare_biod(ini)
            pre[(ru, bf)] = (f, ini, mx, L.othImpact_runoff_biod(mx, arb_l.get(ru, 0.0), uaar[ru]))
    run_techs = L.mitiTechBiodRun(e for *_, e in pre.values())
    rows, brows = [], []
    for ru in rus:
        co2 = L.othImpact_co2seq_biod(soc.get((ru, "crop"), 0.0), years)
        for bf in (0, 1):
            f, ini0, mx, eff = pre[(ru, bf)]
            noc = L.noc_iniShare_biod(ini0)
            ini = L.IniShare_biod_runCap(ini0, run_techs)
            NMIN, NMAN = gn.get(ru, {}).get("NMIN", 0.0), gn.get(ru, {}).get("NMAN", 0.0)
            if bf:
                eff = L.othImpact_runoff_biod_buff(eff, buff.get(ru, {}), NMIN, NMAN)
                for bcf in (0, 1):
                    lea = L.p_leachRedMax(ini, eff, buff.get(ru, {}), till.get(ru, {}), bc.get(ru, {}) if bcf else {},
                                          NMIN, NMAN)
                    run = L.p_runRedMax(ini, eff, buff.get(ru, {}))
                    for (t, targ), b in buff.get(ru, {}).items():
                        brows.append({"region": ru, "biochar": bcf, "technology": t, "target": targ,
                                      "ini_share": b["ini_share"], "max_share": b["max_share"],
                                      "max_share_landscape": L.MaxShare_buff_biod(b["max_share"], b["ini_share"], t,
                                                                                  max(lea, run)),
                                      "leach_red_max": lea, "run_red_max": run})
            ero = L.othImpact_co2ero_biod(mx)
            for t in L.MITI_TECH_BIOD:
                cs0 = m0_run.get((ru, t.lower()), 0.0) / uaar[ru]
                rows.append({"region": ru, "buff": bf, "technology": t, **_calibrated(k1[t], ini[t], mx[t], cs0),
                             "no3lea": eff.get(t, {}).get("no3lea", 0.0), "no3run": eff.get(t, {}).get("no3run", 0.0),
                             "co2ero": ero.get(t, 0.0), "co2seq_t_ha": co2.get(t, 0.0), "noc_ini_share": noc,
                             "woody_pct": f.get("woody", 0.0), "grassy_pct": f.get("grassy", 0.0),
                             "wet_pct": f.get("wet", 0.0)})
    out = {OUT: pd.DataFrame(rows), OUT_BUFF: pd.DataFrame(brows)}
    o, b = out[OUT], out[OUT_BUFF]
    print(f"landscape features: {o['region'].nunique()} regions; the 13% cap applies to "
          f"{', '.join(run_techs)}; cases " + ", ".join(f"{c}: {n}" for c, n in o['case'].value_counts().items())
          + f"; costsaving0 nonzero in {int((o['costsaving0_eur_ha'] != 0).sum())} cells")
    cut = b[b["max_share_landscape"] < b["max_share"]]
    print(f"buffer strips' MaxShare cut in {cut['region'].nunique()} regions without biochar "
          f"({int((cut['biochar'] == 0).sum())} cells) / with biochar ({int((cut['biochar'] == 1).sum())} cells); "
          f"max(leach, run) median {b[['leach_red_max', 'run_red_max']].max(axis=1).median():.3f}")
    for p, t in out.items():
        if check:
            old = pd.read_csv(p, float_precision="round_trip")
            pd.testing.assert_frame_equal(old, t.astype(old.dtypes.to_dict()), check_exact=False, rtol=1e-12)
            print("unchanged:", p.relative_to(ROOT))
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            t.to_csv(p, index=False)
            print("wrote", p.relative_to(ROOT), len(t))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--year", type=int, default=2030, choices=(2030, 2017))
    _a = ap.parse_args()
    main(_a.check, _a.year)
