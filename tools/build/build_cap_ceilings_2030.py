"""CAPRI's 2030 CAP budgets and the per-activity premium split by scheme (Pillar I, LFA, Natura 2000, agri-environment).

Source: CAPRI's 2030 Green Deal baseline, dataOut of res_2_1730greendeal_refdefaulta (tools/lib/paths.BASELINE_REF,
the run the model's 2030 base reproduces; its calibration run refpol_endotech_all_ini until 9 November 2026):
  - dataOut(R, '', 'CEILVAL', scheme, '2030'): the budget of each premium scheme, Mio EUR (p_premDataE(...,'ceilval'),
    policy/rd_logic.gms l. 160-170 for the RD schemes, policy/calc_mtr_top.gms for Pillar I), per member state and
    CAPRI NUTS2 region;
  - dataOut(R, 'PRME', activity, scheme, '2030'): the premium per unit of activity paid under each scheme, with
    DPTOTAL the total over schemes;
  - dataOut(R, '', activity, 'LEVL', '2030'): activity levels, to weight CAPRI activities into model activities.

Outputs
  capri_data/baselines/capri_ref/1730/policy/cap_ceilings_2030.csv     CAPRI region x scheme budget (Mio EUR of 2017, K108): DPPIL1, DPPIL2, DPRD_LFA,
                                                    DPRD_N2K, DPAE, DPNAT (national payments: complementary
                                                    national direct payments, Norway's schemes), DPTOTAL (Eps -> 0)
  capri_data/baselines/capri_ref/1730/policy/premium_scheme_shares_2030.csv
                                                    model region x activity: the share of the activity's premium per
                                                    unit paid under DPPIL1, DPRD_LFA, DPRD_N2K, DPAE and DPNAT
                                                    (each over DPTOTAL), level-weighted over the activity's CAPRI members; region
                                                    as tools/lib/_model_regions.region_to_capri, else its member state
  capri_data/baselines/capri_ref/1730/policy/premium_output_shares_2030.csv
                                                    model region x activity x main output: the share of the activity's
                                                    premium per unit paid under each scheme for each main output of its
                                                    CAPRI members (CAPRI's PACT_TO_Y, sets.gms l. 5377-5445; for the
                                                    reports' premium outlays per product, reports/feoga.gms l. 85-109),
                                                    level-weighted as above; over the outputs the shares are
                                                    premium_scheme_shares_2030.csv's. The activities without a main
                                                    output in PACT_TO_Y (FALL, VSET) are left out: the report spreads
                                                    their premiums over the crops (feoga.gms l. 111-158)

They replace, in the payments engine (capri_mod/policy/policy_module.py), the participation shares 30% (ANC),
20% (agri-environment) and 8% (organic) and the "approximate 2023-2027" national envelopes (PROXY_AUDIT S289, S292).

    python tools/build/build_cap_ceilings_2030.py [--src CSV] [--gams DIR] [--year YEAR]

--year 2040 or 2050: the same from CAPRI's reference of that year (res_2_17YYgreendeal_refdefaulta on the raw set:
tools/lib/paths.reference_dataout), its records at that year and its money over the year's deflator, into the year's
folder (capri_data/baselines/capri_ref/17YY/policy/<name>_<year>.csv; 12 December 2026).
"""
from __future__ import annotations

import argparse
import importlib.util
import re
from collections import defaultdict
import sys
from pathlib import Path

import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from paths import BASELINE_REF, SIMULATION_YEARS, SOURCES, data_year, reference_dataout  # noqa: E402  (CAPRI's material, the years)
from _grep import lines  # noqa: E402  (a listing's lines, plain or zipped)
from _sources_io import read_source, write_source  # noqa: E402  (capri_data/sources: Parquet)

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
SRC = BASELINE_REF
SCHEMES = ("DPPIL1", "DPPIL2", "DPRD_LFA", "DPRD_N2K", "DPAE", "DPNAT", "DPTOTAL")
SHARES = ("DPPIL1", "DPRD_LFA", "DPRD_N2K", "DPAE", "DPNAT")
# model activity -> CAPRI activities (crops: tools/build/build_capri_base.CROP_MAP; animals: tools/build/build_livestock_units.ANIMALS)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lib"))
import _model_codes as _MC  # noqa: E402  the model's activities and their CAPRI activities (codes/model_activities.csv)
CROPS = dict(_MC.CROP_MAP)
ANIMALS = dict(_MC.ANIMALS)
MEMBERS = {**CROPS, **ANIMALS}
CAPRI_ACTS = {c for v in MEMBERS.values() for c in v}


def num(s: str) -> float:
    s = s.strip().rstrip(",").strip()
    return 0.0 if s.upper() == "EPS" else float(s)


def read(src: Path, year: int = 2030):
    """(ceil, prme, levl) of the simulation year from the reference's dataOut listing: the schemes' budgets
    {region: {scheme: million EUR}}, the premiums {region: {(activity, scheme): EUR per unit}} and the levels
    {region: {activity: level}} (CAPRI's money of the year)."""
    ceil = defaultdict(dict)
    prme = defaultdict(dict)
    levl = defaultdict(dict)
    y = str(year)
    rx_c = re.compile(r"^'([A-Z0-9_]{8})'\.''\.'CEILVAL'\.'([^']+)'\.'" + y + r"'\s+(\S+)")
    rx_p = re.compile(r"^'([A-Z0-9_]{8})'\.'PRME'\.'([A-Z0-9]+)'\.'([^']+)'\.'" + y + r"'\s+(\S+)")
    rx_l = re.compile(r"^'([A-Z0-9_]{8})'\.''\.'([A-Z0-9]+)'\.'LEVL'\.'" + y + r"'\s+(\S+)")
    for line in lines(src):
        if f"'{y}'" not in line:
            continue
        m = rx_c.match(line)
        if m and m.group(2) in SCHEMES:
            ceil[m.group(1)][m.group(2)] = num(m.group(3)); continue
        m = rx_p.match(line)
        if m and m.group(2) in CAPRI_ACTS and m.group(3) in SHARES + ("DPTOTAL",):
            prme[m.group(1)][(m.group(2), m.group(3))] = num(m.group(4)); continue
        m = rx_l.match(line)
        if m and m.group(2) in CAPRI_ACTS:
            levl[m.group(1)][m.group(2)] = num(m.group(3))
    return ceil, prme, levl


def main_outputs(gams: Path) -> dict:
    """{CAPRI activity: its main output} (CAPRI's PACT_TO_Y, sets.gms l. 5377-5445, read with tools/lib/gams_sets.py);
    one main output per activity, checked."""
    import gams_sets as G
    gs = G.read(gams / "sets.gms", gams, {"BaseYear": "2017", "BAS": "17"})
    p2y = defaultdict(set)
    for act, out in gs.get("PACT_TO_Y"):
        p2y[act.upper()].add(out.upper())
    many = {k: v for k, v in p2y.items() if len(v) != 1}
    assert not many, f"PACT_TO_Y: activities with several main outputs {many}"
    return {k: next(iter(v)) for k, v in p2y.items()}


# ---------------------------------------------------------------------------------------------------------------------
# The base year (--year 2017; KNOWN_ISSUES K252, KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md)
# ---------------------------------------------------------------------------------------------------------------------
REPO = "nuvolaTeam/capri-mod-raw"
BASE = DATA_DIR / "2017" / "policy"
OUT17 = (BASE / "cap_ceilings_2017.csv", BASE / "premium_scheme_shares_2017.csv", BASE / "premium_output_shares_2017.csv")
#: CAPREG's 2017 premiums and levels of the regions outside the EU and Norway (DATA2 PRME and LEVL at "Y" of
#: res_17<CC>), kept by --download
KEEP_NONEU = DATA_DIR / "sources" / "raw" / "capri" / "results" / "capreg" / "prme_noneu_2017.parquet"


def p_aggToPsdPay(gs) -> dict:
    r"""CAPRI's aggregation of the single payments into the aggregates the files carry, {aggregate: set of PSDPAY}
    (gs: CAPRI's policy/policy_sets.gms read with tools/lib/gams_sets.py).

    CAPRI's GAMS (policy/policy_sets.gms l. 1209-1281, the statements of the aggregates used):

        p_aggToPsdPay("DPPIL1",PSDPAY_MTR)    = 1;
        p_aggToPsdPay("DPPIL1",PSDPAY_natCeilcap14_EL)    = 1;
        p_aggToPsdPay("DPTotal",PSDPAY)       = 1;
        p_aggToPsdPay("DPAE",PSDPAY_AE)       = 1;
        p_aggToPsdPay("DPAE",PSDPAY_MITI)        = 1;
        p_aggToPsdPay("DPPIL2",PSDPAY_RD)     = 1;
        p_aggToPsdPay("DPNAT",PSDPAY_NO)      = 1;
        p_aggToPsdPay("DPNAT","DPIRSCOW")     = 1;
        p_aggToPsdPay("DPNAT","DPNONCAP")     = 1;
        p_aggToPsdPay("DPNAT",psdpay_noa)     = 1;
        p_aggToPsdPay("DPPIL1",psdpay_68)     = 1;
        p_aggToPsdPay("DPNAT",psdpay_dcndp)    =1;
        p_aggToPsdPay("DPNAT",psdpay_cndp)    =1;
        ...
        p_aggToPsdPay("DPPIL1",PSDPAY) $ (NOT sum(PSDPAY_AGG $ ( (NOT SAMEAS(PSDPAY_AGG,"DPTotal")) and (NOT SAMEAS(PSDPAY_AGG,"DPMTR"))),
                                                        p_aggToPsdPay(PSDPAY_AGG,PSDPAY))) = 1;

    The last statement gives Pillar I every payment no other aggregate holds; the other aggregates of l. 1209-1270
    (DPSFP, natCeilcap14, DPMTR, dpNoa, dp68, the VCS sub-aggregates, DPCSCS, the 2023 ones) hold sets of the ones
    above (PSDPAY_MTR, PSDPAY_natCeilcap14_EL, psdpay_noa, psdpay_68) or the 2023 payments (PSD_*, none paid at the
    base year: checked by the caller), so the payments they hold are matched already. The single schemes DPRD_LFA and
    DPRD_N2K are payments of their own (PSDPAY_RD). Departures from CAPRI: the 2023 aggregates' sets not read."""
    # labels as GAMS compares them: trailing blanks ignored (policy_sets.gms l. 614 writes "vcs-203-Italy-Protein
    # crops " with one)
    el = lambda name: {(x[0] if isinstance(x, tuple) else x).rstrip() for x in gs.get(name)}  # noqa: E731
    mtr, cap14, ae, miti, rd = (el(n) for n in ("PSDPAY_MTR", "PSDPAY_natCeilcap14_EL", "PSDPAY_AE", "PSDPAY_MITI",
                                                "PSDPAY_RD"))
    nat = el("PSDPAY_NO") | {"DPIRSCOW", "DPNONCAP"} | el("psdpay_noa") | el("PSDPAY_DCNDP") | el("PSDPAY_CNDP")
    p68 = el("PSDPAY_68")
    allp = el("PSDPAY")
    matched = mtr | cap14 | ae | miti | rd | nat | p68
    pil1 = mtr | cap14 | p68 | (allp - matched)
    return {"DPPIL1": pil1, "DPAE": ae | miti, "DPPIL2": rd, "DPNAT": nat, "DPTOTAL": allp,
            "DPRD_LFA": {"DPRD_LFA"}, "DPRD_N2K": {"DPRD_N2K"}}


def extract_noneu() -> pd.DataFrame:
    """CAPREG's 2017 PRME and LEVL per activity (DATA2 at "Y" of res_17<CC>) of the regions outside the EU (not
    members of EU028000) and not Norway's (its premiums are ported, capri_mod/policy/norway.py), from the raw set."""
    import tempfile
    from huggingface_hub import snapshot_download
    from capri_mod.policy import mtr as _mtr
    d = _mtr.data()
    eu = set(_mtr._ms_members(d, "EU028000"))
    rows = []
    with tempfile.TemporaryDirectory() as td:
        p = Path(snapshot_download(REPO, repo_type="dataset", local_dir=td,
                                   allow_patterns=["capri/results/capreg/res_17*/DATA2.parquet"]))
        for f in sorted((p / "capri" / "results" / "capreg").glob("res_17*")):
            t = pd.read_parquet(f / "DATA2.parquet")
            t = t[(t.d4 == "Y") & (t.special.fillna("") == "") & t.d3.isin(["PRME", "LEVL"]) & t.d2.isin(CAPRI_ACTS)]
            t = t[[not (_ms(r, d) in eu or r.startswith("NO")) for r in t.d1]]
            rows += [(r, a, i, float(v)) for r, a, i, v in zip(t.d1, t.d2, t.d3, t.value)]
    return pd.DataFrame(rows, columns=["region", "activity", "item", "value"]).sort_values(
        ["region", "activity", "item"]).reset_index(drop=True)


def _ms(r, d):
    from capri_mod.data.definitions import capri_ms
    return capri_ms(r) or r


def chain_2017(gs):
    """CAPRI's premiums of the base year by scheme, as its ex-post mode computes them: CAPMOD's premium chain of the
    simulation year 2017 (capri_mod/policy/premiums.py: the declared premiums of policy.gms cut by prmcut.gms, which
    writes DATA(RUNR, PPPACT, "PRME", "Y") as their sum, policy/prmcut.gms l. 297-298) at CAPREG's 2017 levels (DATA
    "LEVL" at "BAS", mtr_base_data.csv; DATA "Y" is "BAS" in the ex-post mode, capmod/load_base_data_and_trends.gms
    l. 653-656) for the EU's units at 2017 (EU028000, the UK among them), Norway's (capri_mod/policy/norway.py) and,
    outside the EU, CAPREG's 2017 PRME as the non-CAP payments (DPNONCAP, paid only outside the EU, policy/policy.gms
    l. 355). Returns (ceil {region: {aggregate: million EUR}}, prme {region: {(activity, aggregate): EUR per unit}},
    levl {region: {activity: level}}) in read()'s layout, the aggregates by p_aggToPsdPay."""
    from collections import defaultdict as dd
    from capri_mod.data.definitions import capri_ms
    from capri_mod.policy import mtr as _mtr, norway as _nw, premiums as PM
    from capri_mod.policy.equations.aggreg_ppepay import p_premPaym_PREMDATA_MS
    d = _mtr.data()
    base = _mtr._base(d)
    lev = {(r, a): v for (r, a, i, c), v in base.items() if i == "LEVL" and c == "BAS" and v > 0}
    from capri_mod.csvio import read_csv
    ru = set(read_csv(DATA_DIR / "codes" / "regional_units.csv", keep_default_na=False).region)
    eu = set(_mtr._ms_members(d, "EU028000"))
    units = sorted(u for u in {u for u, _ in lev} & ru if capri_ms(u) in eu)
    levels = {k: v for k, v in lev.items() if k[0] in set(units)}
    yp = PM.year_premiums(units, levels, 2017, 2017)
    cut = {k: v for k, v in yp.cut(levels).items() if v and v != PM.EPS}
    cut.update({k: v for k, v in _nw.norway_premiums(2017).items() if v})
    agg = p_aggToPsdPay(gs)
    unknown = {s for (_, _, s) in cut} - agg["DPTOTAL"]
    if unknown:
        raise SystemExit(f"payments of the base year in no PSDPAY: {sorted(unknown)[:10]}")
    two = {s for (_, _, s) in cut if sum(s in agg[A] for A in ("DPPIL1", "DPPIL2", "DPNAT")) != 1}
    if two:
        raise SystemExit(f"payments in none or several of DPPIL1, DPPIL2, DPNAT: {sorted(two)[:10]}")
    keys = list(SHARES) + ["DPTOTAL"]
    prme = dd(dict)
    for (u, a, s), v in cut.items():
        for A in keys:
            if s in agg[A]:
                prme[u][(a, A)] = prme[u].get((a, A), 0.0) + v
    levl = dd(dict)
    for (u, a), v in lev.items():
        levl[u][a] = v
    # the member states' rows: their units' level-weighted average (policy/aggreg_ppepay.gms l. 75-77)
    by_ms = dd(list)
    for u in {u for (u, _, _) in cut}:
        m = capri_ms(u)
        if m and m != u:
            by_ms[m].append(u)
    for m, us in by_ms.items():
        for a in {a for u in us for (a, _) in prme[u]}:
            ls = [levl[u].get(a, 0.0) for u in us]
            if sum(ls) <= 0:
                continue
            levl[m][a] = sum(ls)
            for A in keys:
                v = p_premPaym_PREMDATA_MS([prme[u].get((a, A), 0.0) for u in us], ls)
                if v is not None:
                    prme[m][(a, A)] = v
    # outside the EU: CAPREG's PRME, all of it DPNONCAP (DPNAT)
    ne = read_source(KEEP_NONEU, keep_default_na=False)
    for r, a, i, v in zip(ne.region, ne.activity, ne["item"], ne.value):
        if i == "LEVL" and v > 0:
            levl[r][a] = float(v)
        elif i == "PRME" and v > 0:
            prme[r][(a, "DPNAT")] = prme[r][(a, "DPTOTAL")] = float(v)
    # the ceilings: each scheme's where CAPRI declares it, else the sum of the declared ones of the region's units
    # (the member state's and NUTS 1 region's dp_bps: its units' shares), then by aggregate
    mp = read_csv(DATA_DIR / "codes" / "capri" / "MAP_RR.csv", keep_default_na=False)
    members = dd(set)
    for r, m in zip(mp.region, mp.member):
        members[str(r)].add(str(m))
    decl = {}
    for (r, sch), c in yp.ceilings.items():
        cv = c.get("CEILVAL") if isinstance(c, dict) else None
        if isinstance(cv, (int, float)) and cv == cv:
            decl[(r, sch)] = float(cv)
    # the regions: the EU's member states, their NUTS 1 regions and units (MAP_RR)
    uset = set(units)
    regs = {m for m in eu} | uset | {n for n, ms_ in members.items() if n not in eu
                                     and re.fullmatch(r"[A-Z]{2}[0-9A-Z]{6}", n) and not n.startswith("EU")
                                     and capri_ms(n) in eu and any(u in uset and u != n for u in ms_)}
    ceil = dd(dict)
    for R in sorted(regs):
        below = [u for u in members.get(R, {R}) if u != R and u in uset]
        for A in ("DPPIL1", "DPPIL2", "DPRD_LFA", "DPRD_N2K", "DPAE", "DPNAT", "DPTOTAL"):
            tot = 0.0
            for sch in agg[A]:
                if (R, sch) in decl:
                    tot += decl[(R, sch)]
                else:
                    tot += sum(decl.get((u, sch), 0.0) for u in below)
            ceil[R][A] = tot
    return ceil, prme, levl


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", type=Path, help="CAPRI's reference dataOut listing of the year (default: "
                                            "paths.reference_dataout; 2030: BASELINE_REF)")
    ap.add_argument("--gams", type=Path, default=SOURCES / "gams")
    ap.add_argument("--year", type=int, default=2030, choices=[2017] + [int(y) for y in SIMULATION_YEARS],
                    help="a simulation year (CAPRI's reference of the year) or 2017 (the base year)")
    ap.add_argument("--download", action="store_true", help="with --year 2017: CAPREG's non-EU premiums from the raw set")
    a = ap.parse_args()
    p2y = main_outputs(a.gams)
    sys.path.insert(0, str(ROOT / "tools" / "lib"))
    import _money
    if a.year == 2017:
        if a.download:
            KEEP_NONEU.parent.mkdir(parents=True, exist_ok=True)
            write_source(extract_noneu(), KEEP_NONEU, index=False)
            print(f"kept {KEEP_NONEU.relative_to(ROOT)}")
        import gams_sets as G
        gs = G.read(a.gams / "policy" / "policy_sets.gms", a.gams, {"BaseYear": "2017", "BAS": "17"})
        ceil, prme, levl = chain_2017(gs)
        money, (out_ceil, out_share, out_output), label = _money.deflator(2017), OUT17, "2017"
    else:
        ceil, prme, levl = read(a.src or (SRC if a.year == 2030 else reference_dataout(a.year)), a.year)
        label = str(a.year)
        folder = data_year(a.year) / "policy"
        folder.mkdir(parents=True, exist_ok=True)
        money, out_ceil, out_share, out_output = (_money.deflator(a.year), folder / f"cap_ceilings_{label}.csv",
                                                  folder / f"premium_scheme_shares_{label}.csv",
                                                  folder / f"premium_output_shares_{label}.csv")
    # member states and their NUTS regions (not the EU aggregates EU, EU27yr19, EU_EAST, A_EU_WEST, ...)
    eu = sorted(r for r in ceil if re.fullmatch(r"[A-Z]{2}[0-9A-Z]{6}", r) and not r.startswith("EU"))
    c = pd.DataFrame({r: {s: ceil[r].get(s, 0.0) for s in SCHEMES} for r in eu}).T[list(SCHEMES)]
    # the budgets in the model's 2017 money, as its premiums: CAPRI's 2030 budgets over its inflation to 2030
    # (tools/lib/_money; KNOWN_ISSUES K108, 31 October 2026: before, CAPRI's 2030 money); the shares are ratios
    c = c / money
    c.index.name = "capri_region"
    c.to_csv(out_ceil)

    sp = importlib.util.spec_from_file_location("_mr", ROOT / "tools" / "lib" / "_model_regions.py")
    mr = importlib.util.module_from_spec(sp); sp.loader.exec_module(mr)
    to_c8 = mr.region_to_capri()
    rows, rows_o = [], []
    for reg in mr.model_regions():
        for act, mem in MEMBERS.items():
            for src in (to_c8.get(reg), mr.national_code(reg)):
                if not src or src not in prme:
                    continue
                w = {x: levl.get(src, {}).get(x, 0.0) for x in mem}
                tot = sum(w[x] * prme[src].get((x, "DPTOTAL"), 0.0) for x in mem)
                if tot <= 0:
                    continue
                row = dict(region=reg, activity=act, capri_region=src)
                for s in SHARES:
                    row[s] = sum(w[x] * prme[src].get((x, s), 0.0) for x in mem) / tot
                rows.append(row)
                # the same by the members' main outputs (feoga.gms l. 85-109: PACT_TO_Y)
                for o in sorted({p2y[x] for x in mem if x in p2y}):
                    ro = dict(region=reg, activity=act, capri_region=src, output=o)
                    for s in SHARES:
                        ro[s] = sum(w[x] * prme[src].get((x, s), 0.0) for x in mem if p2y.get(x) == o) / tot
                    if any(ro[s] for s in SHARES):
                        rows_o.append(ro)
                break
    sh = pd.DataFrame(rows)
    sh.to_csv(out_share, index=False)
    so = pd.DataFrame(rows_o)
    so.to_csv(out_output, index=False)
    # over the outputs, each activity with a main output gives back its scheme shares
    back = so.groupby(["region", "activity"])[list(SHARES)].sum()
    ref = sh.set_index(["region", "activity"])[list(SHARES)].reindex(back.index)
    assert float((back - ref).abs().max().max()) < 1e-9, f"premium_output_shares_{label}: the outputs' shares do not add up"
    nat = int((sh.capri_region.str[2:] == "000000").sum())
    chk = (sh[list(SHARES)].sum(axis=1) - 1.0).abs()
    print(f"cap_ceilings_{label}.csv: {len(c)} CAPRI regions; premium_scheme_shares_{label}.csv: {len(sh)} region x activity "
          f"rows ({nat} from the member-state row); max |sum of shares - 1| = {chk.max():.2e} "
          f"(rows not summing to 1: {int((chk > 1e-6).sum())}); premium_output_shares_{label}.csv: {len(so)} region x "
          f"activity x output rows, {int(so.groupby(['region', 'activity']).size().gt(1).sum())} region x activity "
          f"with more than one main output")


if __name__ == "__main__":
    main()
