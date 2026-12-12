"""CAPRI's buffer strips along water courses (envind/bufferStrips.gms, %ghgTechBuff%; capri_mod/supply/equations/
buffer_strips.py) per regional unit, width class and nitrogen target, for the regional model's buffer strip columns.

CAPRI's settings of the CAP after 2023 reference (pol_input/cap_after_2023/refpol_endotech_all.gms, where CAPRI's
files switch the buffer strips on): premCapMitTech off (l. 76), envConst on with NDtech off (l. 397-402: no Nitrates
Directive minimum row), endoLeach on, ghgTechCali off. So the initial shares are the national minimum widths' (no
agri-environment areas) and the calibration is bufferStrips.gms l. 2118-2360.

Sources:
- the minimum widths p_MinBuffer: CAPRI's statements, bufferStrips.gms l. 55-1576 (capri_sources/gams);
- the nitrate vulnerable zones and the slopes (dat/envind/nvz.gdx: p_nvzArea, p_slopeTypes), the metres of water
  course and stagnant water per ha (dat/envind/waterMetersPerHa.gdx: p_waterTMeters) and the soil carbon
  (dat/envind/soc_data.gdx: p_socData), the project lead's files of 28 November 2026, on the raw set since
  (dat/envind/<file>; until 9 December 2026 read from capri_sources/received/2026-11-28_dep8), extracted to
  capri_data/sources/raw/capri/dat/envind/*.parquet;
- CAPRI's ini calibration run's v_Miti marginals of the classes (costsavings_ini_21730_jul15.gdx, the raw set's
  results/envind),
  extracted to capri_data/sources/intermediate/ghgtech/capri_costsavings_buffer_2030.parquet: EPS in every unit (the
  options were not in that run's model), so costsaving0 is 0;
- DATA(ru, UAAR | arbAct, LEVL, Y) of sim_ini_21730 (the raw set's results/simini/sim_ini_21730, as the listing
  DATA.csv.gz of capri_sources/reference/simini/simini_21730: tools/lib/raw_set.ReferenceDir),
  extracted (with GRSACT's levels) to capri_data/sources/raw/capri/results/sim_ini_21730/mitigation_options_simini.parquet;
  ARAB as
  policy/define_greening_limits.gms l. 105 sets it with the ecological set-aside (active in the CAP after 2023
  reference, scen/Premiums/Greening/cap_2023_2027_GAECs.gms l. 23);
- the animals' levels and manure N, LEVL x MANN of CAPRI's MAACT (capri_data/baselines/capri_greendeal_ref/1730/
  abatement/ammonia/capri_mann_days_2030.csv, as the ammonia options' port reads data(rs, maact, "mann", "y")), and
  p_Nemidat's TypeShare of the member state (capri_data/baselines/capri_greendeal_ref/1730/environment/
  manure_n_shares_2030.csv).

Money: CAPRI inflates costParLin, pmpParLin, pmpParSqr, Subs0 and Subs1 to the simulation year (l. 2338-2340); the
model's 2017 money divides them by the same deflator (tools/lib/_money.py), so the table holds the statements' base
values. The years of the soil carbon term: CALYEA(2030) - CALYEA(BAS), 2030 - 2017.

The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above; 2017, the base year: the levels DATA(ru, UAAR |
arbAct, LEVL) and the animals' LEVL x MANN at CAPREG's 2017 results (tools/lib/_year_io.option_levels, capreg_y;
capri_data/2017/abatement/ammonia/capri_mann_days_2017.csv), p_Nemidat's TypeShare of 2017
(capri_data/2017/environment/manure_n_shares_2017.csv), the soil carbon term over max(20, 2017 - 2017) = 20 years as
at 2030 (max(20, 13)), the money the same (the statements' base values), and costsaving0 0 as at 2030: the options
are in no CAPRI calibration run's model (EPS in the 2030 ini run; off in every CAPRI scenario file, so in none of
the base year either).

Output: buffer_strip_options_<year>.csv in the year's folder (capri_data/baselines/capri_greendeal_ref/1730/abatement/
mitigation/buffer_strip_options_2030.csv, capri_data/2017/abatement/mitigation/buffer_strip_options_2017.csv;
capri_data/2017/abatement/mitigation/buffer_strip_options.csv until 5 December 2026)
    region, technology, target, ini_share, max_share, cost_lin_eur_ha, costsaving0_eur_ha, max_increase, relsubs0,
    relsubs1, subs0, subs1, pmp_sqr, pmp_lin, case, cropyld, no3mrun, no3srun, co2ero, co2seq_t_ha, avmin_m,
    meters_per_ha, uaar_kha, arab_kha

    python tools/build/build_buffer_strip_options.py [--check] [--year 2030 | 2017]
"""
from __future__ import annotations

import argparse
import gzip
import csv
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
from gams_text import parameter_list  # noqa: E402
from _sources_io import read_source, write_source  # noqa: E402
from _money import BASE_YEAR  # noqa: E402
from capri_mod.data.definitions import capri_pairs, capri_set  # noqa: E402
from capri_mod.supply.equations import buffer_strips as B  # noqa: E402
from capri_mod.supply.equations.define_greening_limits import DATA_landTypesSlak_LEVL  # noqa: E402

GMS = SOURCES / "gams" / "envind" / "bufferStrips.gms"
RAW = DATA_DIR / "sources" / "raw" / "capri"
#: the raw set's sources (tools/lib/raw_set.records, as tools/lib/_gdx.read_symbol reads the GDX)
EXTRACTS = {"nvz_area": ("dat/envind/nvz", "p_nvzArea", ["region", "nvz", "landuse", "value"]),
            "nvz_slope_types": ("dat/envind/nvz", "p_slopeTypes", ["region", "nvz", "landuse", "slope", "value"]),
            "water_meters_per_ha": ("dat/envind/waterMetersPerHa", "p_waterTMeters", ["region", "water", "value"]),
            "soc_data": ("dat/envind/soc_data", "p_socData", ["region", "cols", "value"])}
INI = "results/envind/costsavings_ini_21730_jul15"
SAVINGS = DATA_DIR / "sources" / "intermediate" / "ghgtech" / "capri_costsavings_buffer_2030.parquet"
from _year_io import SIMINI_OPTION_LEVELS as SIMINI, mann_days, option_levels, ypath  # noqa: E402


def _extract_gdx():
    """The GDX and sim_ini inputs, from the raw set, to the kept Parquet extracts."""
    from raw_set import ReferenceDir, records
    for name, (src, sym, cols) in EXTRACTS.items():
        rec = sorted(tuple(str(x) for x in r[:-1]) + (float(r[-1]),) for r in records(src, sym))
        write_source(pd.DataFrame(rec, columns=cols), RAW / "dat" / "envind" / f"{name}.parquet", index=False)
    techs = {t.upper() for t in B.MITI_TECH_BUFF}
    lv = {tuple(r[:-1]): float(r[-1]) for r in records(INI, "v_Miti") if str(r[2]).upper() in techs}
    mg = {tuple(r[:-1]): float(r[-1]) for r in records(INI, "v_Miti", field="marginal") if str(r[2]).upper() in techs}
    rec = sorted((k[0], k[1], k[2], k[3], "ini", lv.get(k, 0.0), mg.get(k, 0.0)) for k in set(lv) | set(mg))
    write_source(pd.DataFrame(rec, columns=["region", "activity", "technology", "target", "run", "level",
                                            "marginal"]), SAVINGS, index=False)
    data = ReferenceDir() / "DATA.csv.gz"
    if data.exists():
        # the UAA, the arable activities (ARAB) and the grassland activities (GRSACT; the rotational grazing's area,
        # tools/build/build_grazing_biochar_options.py)
        keep = {"UAAR"} | {c.upper() for c in capri_set("arbAct")} | {c.upper() for c in capri_set("GRSACT")}
        rec = []
        with gzip.open(data, "rt", newline="") as fh:
            for r in csv.DictReader(fh):
                if r["d2"] == "LEVL" and r["d3"] == "Y" and r["d1"].upper() in keep:
                    rec.append((r["d0"], r["d1"].upper(), float(r["value"])))
        write_source(pd.DataFrame(sorted(rec), columns=["region", "cols", "value"]), SIMINI, index=False)


def _read(name):
    return read_source(RAW / "dat" / "envind" / f"{name}.parquet", keep_default_na=False)


def main(check: bool = False, year: int = 2030):
    MANN_DAYS = mann_days(year)
    NSHARES = ypath("environment/manure_n_shares_{SIMY}.csv", year)
    OUT = ypath("abatement/mitigation/buffer_strip_options_{SIMY}.csv", year)
    if not check and int(year) == 2030:              # the extracts: the 2030 runs' and of no year (read at 2017)
        _extract_gdx()
    mb = defaultdict(dict)
    for r, wt, nz, ft, sl, _tech, v in parameter_list(GMS, "p_MinBuffer", 6):
        mb[r][(_cap(wt, B.WATER_TYPES), _cap(nz, B.NVZ_TYPES), ft.lower(), _cap(sl, B.SLOPE_TYPES))] = v
    nvz = defaultdict(dict)
    for x in _read("nvz_area").itertuples(index=False):
        nvz[x.region][(_cap(x.nvz, B.NVZ_TYPES), x.landuse.upper())] = float(x.value)
    slo = defaultdict(dict)
    for x in _read("nvz_slope_types").itertuples(index=False):
        slo[x.region][(_cap(x.nvz, B.NVZ_TYPES), x.landuse.upper(), _cap(x.slope, B.SLOPE_TYPES))] = float(x.value)
    met = defaultdict(dict)
    for x in _read("water_meters_per_ha").itertuples(index=False):
        met[x.region][_cap(x.water, B.WATER_TYPES)] = float(x.value)
    soc = {(x.region, x.cols.lower()): float(x.value) for x in _read("soc_data").itertuples(index=False)}
    sim = option_levels(year)
    uaar = {x.region: float(x.value) for x in sim[sim["cols"] == "UAAR"].itertuples(index=False)}
    arb = {c.upper() for c in capri_set("arbAct")}
    lev_c = defaultdict(dict)
    for x in sim[sim["cols"].isin(arb)].itertuples(index=False):
        lev_c[x.region][x.cols] = float(x.value)
    maact = {c.upper() for c in capri_set("MAACT")}
    md = pd.read_csv(MANN_DAYS, float_precision="round_trip")
    md = md[md["activity"].str.upper().isin(maact)]
    an = {k: dict(zip(g["activity"], g["value"])) for k, g in md.groupby(["region", "item"])}
    ns = pd.read_csv(NSHARES, float_precision="round_trip")
    ns = ns[ns["item"] == "TYPESHARE"]
    tsh = defaultdict(dict)
    for x in ns.itertuples(index=False):
        tsh[x.region][(x.maact, x.system.lower())] = float(x.value)
    sav = read_source(SAVINGS)            # the 2030 ini run's at both years (EPS: costsaving0 0; the docstring)
    m0_run = {(x.region, x.technology.upper(), x.target.upper()): float(x.marginal) for x in sav.itertuples(index=False)}
    srn2 = {c.upper() for c in capri_set("SRNUTS2")}
    ms_of = {ru.upper(): ms.upper() for ms, ru in capri_pairs("MS_RU")}
    years = int(year) - BASE_YEAR
    rows = []
    for ru in sorted(ms_of):
        U = uaar.get(ru, 0.0)
        if not U > 0:
            continue
        ms = ms_of[ru]
        minb = B.p_MinBuffer_ru(mb.get(ru, {}), mb.get(ms, {}) if ms != ru else {})
        m_ = met.get(ru, {})
        meters = B.p_waterTypeMeters_srnuts2(m_) if ru in srn2 else {w: m_.get(w, 0.0) for w in B.WATER_TYPES}
        lq = B.p_liqsolFrac(an.get((ru, "LEVL"), {}), an.get((ru, "MANN"), {}), tsh.get(ms, {}))
        av = B.p_avMinBuffer(minb, B.p_waterTypeFrac(meters), B.p_nvzFrac(nvz.get(ru, {})),
                             B.p_slopeFrac(nvz.get(ru, {}), slo.get(ru, {})), lq)
        A = DATA_landTypesSlak_LEVL(lev_c.get(ru, {}), sorted(arb))
        co2 = B.othImpact_co2seq(soc.get((ru, "crop"), 0.0), meters, A, U, years)
        ini = B.IniShare_buff(av)
        yld, k1, run = B.othImpact_cropyld(meters), B.costParLin_buff(meters), B.othImpact_runoff()
        for targ in B.TARG_NITR:
            for t in B.MITI_TECH_BUFF:
                m0, m1 = ini[(t, targ)], 1.0
                mi = B.MaxIncrease_buff(m1, m0)
                r0, r1, case = B.relSubs_buff(k1["Bufferbel1"], 0.0, ini[("Bufferbel1", targ)], mi)
                s0, s1 = B.Subs_buff(r0, k1[t]), B.Subs_buff(r1, k1[t])
                g2 = B.pmpParsqr_buff(s0, s1, m1, m0)
                # costsaving0: v_Miti.m / UAAR of CAPRI's ini run (EPS read as 0, in the run's 2030 money)
                cs0 = m0_run.get((ru, t.upper(), targ), 0.0) / U
                rows.append({"region": ru, "technology": t, "target": targ, "ini_share": m0, "max_share": m1,
                             "cost_lin_eur_ha": k1[t], "costsaving0_eur_ha": cs0, "max_increase": mi, "relsubs0": r0,
                             "relsubs1": r1, "subs0": s0, "subs1": s1, "pmp_sqr": g2,
                             "pmp_lin": B.pmpParlin_buff(s0, k1[t], g2, m0, cs0), "case": case,
                             "cropyld": yld[t], "no3mrun": run[t]["no3mrun"], "no3srun": run[t]["no3srun"],
                             "co2ero": run[t]["co2ero"], "co2seq_t_ha": co2.get(t, 0.0),
                             "avmin_m": av["NMIN" if targ == "NO3SYN" else "MANN"],
                             "meters_per_ha": sum(meters.values()), "uaar_kha": U, "arab_kha": A})
    out = pd.DataFrame(rows)
    print(f"buffer strips: {out['region'].nunique()} regions; initial shares > 0: "
          + ", ".join(f"{t} {targ} {int((g['ini_share'] > 0).sum())}"
                      for (t, targ), g in out.groupby(["technology", "target"], sort=False)))
    print(f"costsaving0 nonzero in {int((out['costsaving0_eur_ha'] != 0).sum())} cells")
    if check:
        old = pd.read_csv(OUT, float_precision="round_trip")
        pd.testing.assert_frame_equal(old, out.astype(old.dtypes.to_dict()), check_exact=False, rtol=1e-12)
        print("unchanged:", OUT.relative_to(ROOT))
        return
    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT, index=False)
    print("wrote", OUT.relative_to(ROOT), len(out))


def _cap(s: str, names) -> str:
    """CAPRI's spelling of a set element (GAMS is case-insensitive)."""
    for n in names:
        if n.lower() == str(s).lower():
            return n
    raise KeyError(s)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--year", type=int, default=2030, choices=(2030, 2017))
    _a = ap.parse_args()
    main(_a.check, _a.year)
