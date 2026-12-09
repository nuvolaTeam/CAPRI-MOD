"""CAPRI's CO2 from liming per ha and the urea share of mineral N per model region, at a year (KNOWN_ISSUES K275).

CAPRI (envind/gases.gms):

  (16)  EMISCALC(RU,MCACT,A,"CO2LIM",%1) = data(RU,"UAAR","CO2LIM",%1);                                    l. 816
  (17)  EMISCALC(RU,MCACT,A,"CO2UREA",%1) = DATA(RU,MCACT,"NMIN",%1)  * Max(sum(map_rr(MS,RU),FracUseFert(MS,"ureum"))
                                            - v_Miti.L(RU,"cropMiti","UreaSubst","NH3SYN"),0) * 44/28;       l. 833

FracUseFert is the share of the run's year (envind/ammo.gms l. 535: TransCorrFertFactDeviation of the scenario year;
the simulation start sim_ini holds it); the urea substitution's bound is another table, the literature review's
p_fracUseFert (envind/ammo_tech.gms l. 1874, 2354; capri_data/2017/abatement/mitigation/urea_subst_option.csv). Until 9
December 2026 the model's urea share was that literature table at every year (KNOWN_ISSUES K93's reading of 29 October
2026, corrected by K275: the Green Deal run's CO2UREA booked under UreaSubst is the part the option avoids at full
adoption, MINFER x p_fracUseFert x 44/28, not the emission), and its CO2 from liming per ha the base year's.

Sources (the raw set, tools/lib/raw_set.py):
- 2017: CAPREG's DATA2 of res_17<CC> at 'Y' (UAAR's CO2LIM and LEVL); CAPREG's time series FracUseFert of 2017
  (results/capreg/Capreg_tseries/<CC>_17/FracUseFert, the member state's row of its own file; Turkey's TUR_17, row
  TUR), which equals CAPREG's 2017 CO2UREA / NMIN / (44/28) (checked by --check: TUR 0.2632, FR 0.1005, CZ 0.1156);
- 2030: CAPRI's 2030 reference (results/capmod/res_2_1730greendeal_refdefaulta, dataOut at "2030": UAAR's CO2LIM and
  LEVL), the simulation start's FracUseFert (results/simini/sim_ini_21730), which equals the reference's CO2UREA /
  NMIN / (44/28) (checked by --check: TUR 0.2333, AT 0.0759, CZ 0.1404).
A member state CAPRI's data give no share (2030: SE, LT, MT, NO) has 0, as CAPRI's sum over map_rr of no record.
CO2LIM: the region's own row (the model's regions are CAPRI's units, build_capri_base.build_spec), UAAR-weighted; the
member state's row where the region has no UAAR.

Output: environment/crop_co2_coef_<year>.csv in the year's folder (region, co2lim_kg_ha, urea_share)
(capri_data/2017/environment/crop_co2_coef.csv, written by build_ghg_coefs_2017.py, until 9 December 2026).

    python tools/build/build_crop_co2_coef.py --year 2017|2030 [--check]
"""
from __future__ import annotations

import argparse
import sys
from collections import defaultdict
from pathlib import Path

import pandas as pd
import pyarrow.parquet as pq

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "build")]
from raw_set import country_sources, raw_file, symbol  # noqa: E402
from _year_io import ypath  # noqa: E402
from _model_regions import national_code  # noqa: E402

REF_2030 = "results/capmod/res_2_1730greendeal_refdefaulta"
SIM_INI = {2030: "results/simini/sim_ini_21730"}


def capri_uaar(year: int) -> dict:
    """{CAPRI code: {"LEVL": UAAR level, "CO2LIM": UAAR's CO2LIM}} of CAPRI's run of the year."""
    cap: dict = defaultdict(dict)
    if year == 2017:
        for src in country_sources("results/capreg/res_17<CC>"):
            t = symbol(src, "DATA2", columns=["d1", "d2", "d3", "d4", "value"])
            t = t[(t.d4 == "Y") & (t.d2 == "UAAR") & t.d3.isin(["LEVL", "CO2LIM"]) & t.value.notna()]
            for r, i, v in zip(t.d1, t.d3, t.value):
                cap[r][i] = float(v)
    else:
        t = pq.read_table(raw_file(f"{REF_2030}/dataOut.parquet"),
                          filters=[("d3", "=", "UAAR"), ("d4", "in", ["LEVL", "CO2LIM"]), ("d5", "=", str(year))]).to_pandas()
        t = t[(t.d2 == "") & t.value.notna()]
        for r, i, v in zip(t.d1, t.d4, t.value):
            cap[r][i] = float(v)
    return cap


def urea_shares(year: int) -> dict:
    """{member state code ('<MS>000000' or 'TUR'): FracUseFert(MS, "Ureum")} of CAPRI's run of the year."""
    out = {}
    if year == 2017:
        import json
        m = json.load(open(ROOT / "tools" / "pipeline" / "capri_raw_manifest.json"))
        folders = sorted({k.split("/")[4] for k in m["files"] if k.startswith("capri/results/capreg/Capreg_tseries/")
                          and k.endswith("/FracUseFert.parquet")})
        for fo in folders:                                  # AT_17, ..., TUR_17
            cc = fo.split("_")[0]
            own = "TUR" if cc == "TUR" else f"{cc}000000"
            t = symbol(f"results/capreg/Capreg_tseries/{fo}", "FracUseFert")
            t = t[(t.d1 == own) & (t.d2.str.lower() == "ureum")]
            if len(t):
                out[own] = float(t.value.iloc[0])
    else:
        t = symbol(SIM_INI[year], "FracUseFert")
        for r, f, v in zip(t.d1, t.d2, t.value):
            if str(f).lower() == "ureum":
                out[str(r)] = float(v)
    return out


def build(year: int) -> pd.DataFrame:
    import build_capri_base as B
    cap = capri_uaar(year)
    share = urea_shares(year)
    regions = B.units()
    rows = []
    for reg in regions:
        nat = national_code(reg)
        L, lim = cap.get(reg, {}).get("LEVL", 0.0), cap.get(reg, {}).get("CO2LIM", 0.0)
        if not L > 0:                                       # no UAAR in the region's row: the member state's
            lim = cap.get(nat, {}).get("CO2LIM", 0.0)
        rows.append((reg, lim, share.get(nat, 0.0)))
    return pd.DataFrame(rows, columns=["region", "co2lim_kg_ha", "urea_share"]).set_index("region")


def check(year: int, out: pd.DataFrame) -> None:
    """The shares against CAPRI's own CO2UREA / NMIN / (44/28) of the year's run (soft wheat, the member states)."""
    if year == 2017:
        imp = {}
        for src in country_sources("results/capreg/res_17<CC>"):
            t = symbol(src, "DATA2", columns=["d1", "d2", "d3", "d4", "value"])
            t = t[(t.d4 == "Y") & (t.d2 == "SWHE") & t.d3.isin(["CO2UREA", "NMIN"])]
            t = t[t.d1.str.endswith("000000") | (t.d1 == "TUR")]
            for r, g in t.groupby("d1"):
                v = dict(zip(g.d3, g.value))
                if v.get("NMIN"):
                    imp[r] = float(v.get("CO2UREA", 0.0) or 0.0) / float(v["NMIN"]) / (44 / 28)
    else:
        t = pq.read_table(raw_file(f"{REF_2030}/dataOut.parquet"),
                          filters=[("d3", "=", "SWHE"), ("d4", "in", ["CO2UREA", "NMIN"]), ("d5", "=", str(year))]).to_pandas()
        t = t[(t.d2 == "") & (t.d1.str.endswith("000000") | (t.d1 == "TUR"))]
        imp = {}
        for r, g in t.groupby("d1"):
            v = dict(zip(g.d4, g.value))
            if v.get("NMIN"):
                imp[r] = float(v.get("CO2UREA", 0.0) or 0.0) / float(v["NMIN"]) / (44 / 28)
    share = urea_shares(year)
    bad = {r: (round(v, 5), round(share.get(r, 0.0), 5)) for r, v in imp.items() if abs(v - share.get(r, 0.0)) > 5e-5}
    print(f"{year}: CAPRI's implied urea share against the table's, {len(imp)} member states, differing: {bad}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, choices=(2017, 2030), default=2030)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    out = build(a.year)
    dest = ypath("environment/crop_co2_coef_{SIMY}.csv", a.year)
    dest.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(dest)
    print(f"{dest.relative_to(ROOT)}: {len(out)} regions, urea share > 0 in {int((out.urea_share > 0).sum())}, "
          f"CO2LIM median {out.co2lim_kg_ha.median():.3f} kg/ha")
    if a.check:
        check(a.year, out)


if __name__ == "__main__":
    main()
