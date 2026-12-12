"""CAPRI's 2030 rations and requirements as factors on the model's 2017 rations (the port of CAPRI's 2030 rations and fodder).

The 2030 baseline took each animal's 2017 ration scaled by one factor (its projected requirements), so every feed moved
alike - grass, silage maize and other fodder as much as concentrates. CAPRI's 2030 reference has its own rations: in
Upper Bavaria a dairy cow (DCOL) eats 6% more grass, 12% less silage maize and 29% more other fodder per head than in
2017. With the 2017 mix the projected fodder use did not match the projected fodder output (other fodder 13-28% below
its projected area in some regions, silage maize 2-6%).

Per group of CAPRI and model regions (tools/lib/_model_regions.capri_groups) and model animal (the CAPRI activities of
tools/build/build_feed_ration.CAPRI_TO_MODEL, the bulls' and heifers' elementary ones in both years: ELEMENTARY,
KNOWN_ISSUES K201), per feed and per requirement:

    factor = (sum_a LEVL_a,2030 x item_a,2030 / sum_a LEVL_a,2030) / (same in 2017)
             x (sum_a LEVL_a,2030 / sum_a LEVL_a,2017) / (the model's herd growth to 2030)

the per-animal-produced factor (the first line, until 2 December 2026) turned to a factor per model head (the second
line, per_head_factor; KNOWN_ISSUES K244): the model's 2030 total of each item is then CAPRI's, whatever the model's
head counts (a stall place: CAPRI's HERD, K180; the herd's growth the projection's, the trajectory capri_ref_2030's
herd factor weighted by the group's 2017 herds). Where the herd grows as the activities' level (dairy cows, sows,
fattening pigs) the two lines are equal.

items: the feeds (kg per head), ENNE and CRPR per day x DAYS, DRMN and |DRMX| x DAYS, and (the removal of synthetic data) manure and
enteric methane per head, CH4MAN and CH4ENT (items ghg_CH4MAN, ghg_CH4ENT: the 2030 factors on the 2017 per-head
methane of tools/build/build_ghg_coefs_2017.py). Groups without regional rows take
their member state's factor (national rows). The 2017 side is CAPRI's 2017 results (res_17<MS>.txt). The 2030 side
(--source):

- capri_ref (the default): CAPRI's 2030 Green Deal baseline (res_2_1730greendeal_refdefaulta, tools/lib/paths.
  BASELINE_REF; its calibration run refpol_endotech_all_ini until 9 November 2026), the solved reference. Output:
  capri_data/baselines/capri_ref/1730/trajectories/capri_ref_ration_2030.csv and capri_ref_fodder_2030.csv;
- chain: CAPRI's feed chain of 2030 as ported (capri_mod/feed/chain.py, on CAPREG's base year and CAPRI's trends:
  tools/lib/feed_chain_inputs.py), the simulation's start that CAPRI writes to sim_ini, per regional unit and CAPRI
  activity (read_2030_chain), with the methane per head (capri_mod/environmental/methane_per_head.py: DATA's CH4MAN
  and CH4ENT as gascoeff, digestibility and gases give them, the ration's CH4ENT for the cattle; tools/check/
  check_methane_2017.py reproduces CAPREG's 2017 values with it) on the rations of CAPRI's report at the solution,
  the start's feed input coefficients (reports/sol_simy.gms l. 254-257; tools/lib/methane_inputs.
  with_report_rations), not the trend rations of the year's data at "Y". The national rows are the member
  state's regional units together, in both years. The fodder fed per ha from the start's feed use of the fodder bulks
  (read_2030_chain). Output: chain_ration_2030.csv and chain_fodder_2030.csv beside CAPRI's, and
  chain_ration_members_2030.csv, the profile of CAPRI's activities within a model animal (member_rows).

(region, animal, item, factor, level); factors in [0, 5] (feeds) and [0.2, 5] (requirements).

    python tools/build/build_ration_trajectory_2030.py [--source capri_ref|chain] [--year 2030 | 2040 | 2050] [--ref CSV]
        [--dump-dir DIR]

The year (--year, capri_ref only): 2030 (the default) as above; 2040 and 2050 alike, the factors of CAPRI's reference
run of the year (paths.reference_dataout) on the 2017 rations over the herds' growth of the year's trajectory
(capri_ref_<year>), into baselines/capri_ref/1740 and 1750/trajectories under the year's names.
"""
from __future__ import annotations
import argparse, collections, importlib.util, re, sys
from pathlib import Path

import pandas as pd

import functools as _ft
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from _grep import grep  # noqa: E402  (grep -E in Python: any system)
from paths import SOURCES  # noqa: E402  (CAPRI's material outside the repository)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
import sys as _sys
_sys.path[:0] = [str(ROOT)] + [str(ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]
from _model_regions import CTRY as MS_CODE  # noqa: E402  CAPRI member-state codes (capri_member_state_codes.csv)


def outputs(year: int = 2030) -> dict:
    """The year's output files (its trajectories folder, each name with the year)."""
    from capri_mod.data.inputs import year_dir
    d = year_dir(DATA_DIR, year) / "trajectories"
    return {k: d / f"{k}_{year}.csv" for k in ("capri_ref_ration", "capri_ref_fodder", "chain_ration", "chain_fodder",
                                               "chain_ration_members")}
ITEMS = ("LEVL", "DAYS", "ENNE", "CRPR", "DRMN", "DRMX", "CH4MAN", "CH4ENT")
#: the bulls' and heifers' CAPRI activities of the factors (KNOWN_ISSUES K201): CAPRI's elementary activities in both
#: years, as its requirement rows take them (REQSN_ and REQSE_: p_animReq x p_animProdDays of each activity,
#: supply/supply_model.gms l. 521-590). The 2017 ration builder's aggregates BULF and HEIF have no DAYS in CAPRI's
#: 2030 reference, so until 24 November 2026 the bulls had no 2030 factor (their 2030 ration and requirements the
#: 2017 ones x the projected yield factor) and the heifers' 2030 total was HEIR's alone against HEIF + HEIR in 2017
ELEMENTARY = {"BULF": ("BULL", "BULH"), "HFRS": ("HEIL", "HEIH", "HEIR")}


def capri_activities(c2m: dict) -> dict:
    """The CAPRI activity -> model animal map of the factors: the 2017 ration builder's (build_feed_ration
    .CAPRI_TO_MODEL) with the bulls' and heifers' elementary activities (ELEMENTARY) in place of theirs."""
    out = {ca: ma for ca, ma in c2m.items() if ma not in ELEMENTARY}
    for ma, acts in ELEMENTARY.items():
        out.update({ca: ma for ca in acts})
    return out


def _load(name):
    from paths import tool_file as _tool_file      # tools/lib/paths.py: a tool by name, in whichever tools/ folder
    spec = importlib.util.spec_from_file_location(name, _tool_file(name))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def read_2030_capri(ref: Path, C2M: dict, want: set, year: int = 2030) -> dict:
    """CAPRI's results of the activities in its reference run of the year: {(region, CAPRI activity): {item: value}}."""
    out = collections.defaultdict(dict)
    acts_alt = "|".join(C2M)
    txt = grep(rf"^'[A-Z]{{2}}[0-9A-Z]{{6}}'\.''\.'({acts_alt})'\.'[A-Z0-9]+'\.'{year}'", str(ref))
    p30 = re.compile(r"^'([A-Z]{2}[0-9A-Z]{6})'\.''\.'([A-Z0-9]+)'\.'([A-Z0-9]+)'\.'" + str(year)
                     + r"'\s+(-?[\d.Ee+\-]+|[Ee][Pp][Ss])")
    for line in txt.splitlines():
        m = p30.match(line)
        if m and m.group(3) in want:
            v = 0.0 if m.group(4).lower() == "eps" else float(m.group(4))
            out[(m.group(1), m.group(2))][m.group(3)] = v
    return out


def read_2017(dump_dir: Path, C2M: dict, want: set, fr) -> dict:
    """CAPRI's 2017 results of the activities (res_17<MS>.txt): {(region, CAPRI activity): {item: value}}."""
    out = collections.defaultdict(dict)
    for f in sorted(dump_dir.glob("res_17*.txt")):
        for line in open(f, errors="ignore"):
            m = fr.ROW.match(line.strip())
            if m and m.group(2) in C2M and m.group(3) in want:
                v = 0.0 if m.group(4).lower() == "eps" else float(m.group(4))
                out[(m.group(1), m.group(2))][m.group(3)] = v
    return out


def read_2030_chain(C2M: dict, FEEDS, raw: Path | None = None) -> tuple:
    """The chain's simulation start (capri_mod/feed/chain.py) of every member state with CAPREG's base year, per
    regional unit and CAPRI activity: LEVL and DAYS at "Y", the feeds per head (the start's v_feedInpCoeff) and ENNE,
    CRPR, DRMN, DRMX per day (p_animReq), each over the activity's technologies weighted by their shares p_technFact,
    as CAPRI's DATA(RU, activity, FEED, "Y") sums them (fedtrm_cal_pw.gms's DATA_feeding). Returns ({(region,
    activity): {item: value}}, {member state: its regional units}, the fodder's 2030 side {(region, CAPRI fodder
    product, FEDM | LEVL): value}). The fodder fed, FEDM, is the start's feed use of the fodder bulk, DATA(RU, "GROF",
    FODDI, "TRD") as adjust.gms l. 72-73 recomputes it from the start's coefficients (the start's analogue of the
    reports' FEDM, reports/sol_simy.gms l. 269-273: v_feedQuantReg at the solution), mapped to its product by
    FEED_TO_O; LEVL the crop's level at "Y" (GRAS: GRAE and GRAI together where GRAS has none)."""
    from capri_mod.data.definitions import capri_set
    from capri_mod.environmental import methane_per_head
    from capri_mod.environmental.equations import ammo_ch4
    from capri_mod.feed import chain
    import feed_chain_inputs as fci
    import methane_inputs
    from capri_mod.data.definitions import capri_pairs
    out, units, fod = collections.defaultdict(dict), {}, {}
    A = capri_set("A")
    prods = set(FCROP.values())
    bulk_of = {o: f for f, o in capri_pairs("FEED_TO_O") if o in prods}
    for ms in capri_set("MS"):
        cc = ms[:2]
        if not (fci.CAPREG_BASE / f"{cc}.csv.gz").exists():
            print(f"  {ms}: no CAPREG base year, left out")
            continue
        ci = fci.chain_inputs(cc, raw)
        res = chain.feed_chain(ci)
        st, fic, days = res.st, res.a.v_feedInpCoeff_L, res.si.DATA_DAYS_Y
        units[ms] = list(res.d.RU)
        # the methane per head (capri_mod/environmental/methane_per_head.py: gascoeff, digestibility and gases) as
        # CAPRI's report at the solution computes it (reports/sol_simy.gms l. 254-257 and 1627 on): the rations from
        # the start's feed input coefficients, which the calibrated reference reproduces (the year's data at "Y" carry
        # the trend rations, create_sim_ini_gdx.gms l. 311); MITERRA's scenario year of the simulation year,
        # %ghgAbatement% off (the reference run's), %CH4ENTfromFEED% on; DATA's CH4ENT and CH4MAN per head
        DATA_ = methane_inputs.with_report_rations(methane_inputs.data_at(res.D, res.regions), fic,
                                                   st.p_maxFeedShare, st.p_technFact)
        mi_ = methane_inputs.methane_inputs(DATA_, res.regions, ms, st.p_technFact, st,
                                            scen_year=ammo_ch4.ScenYear(ci.SIMY))
        ch4 = methane_per_head.data_per_activity(mi_, methane_per_head.methane_per_head(mi_))
        for r in res.d.RU:
            for ca in C2M:
                lv = res.D.get(r, ca, "LEVL", "Y")
                if not lv:
                    continue
                sh = {t: st.tf(r, ca, "LEVL", t) for t in A}
                d = {"LEVL": lv, "DAYS": days.get((r, ca), 0.0)}
                for fe in FEEDS:
                    d[fe] = sum(fic.get((r, ca, t, fe), 0.0) * s for t, s in sh.items() if s)
                for q in ("ENNE", "CRPR", "DRMN", "DRMX"):
                    d[q] = sum(st.p_animReq.get((r, ca, t, q), 0.0) * s for t, s in sh.items() if s)
                for q in ("CH4MAN", "CH4ENT"):
                    d[q] = ch4.get((r, ca), {}).get(q, 0.0)
                out[(r, ca)] = d
        for r in res.d.RU:
            for o, f in bulk_of.items():
                fe = res.a.DATA_TRD.get((r, "GROF", f), 0.0)
                lv = res.D.get(r, o, "LEVL", "Y") or (sum(res.D.get(r, c, "LEVL", "Y") for c in ("GRAE", "GRAI"))
                                                      if o == "GRAS" else 0.0)
                if fe:
                    fod[(r, o, "FEDM")] = fe
                if lv:
                    fod[(r, o, "LEVL")] = lv
        print(f"  {ms}: {len(res.d.RU)} units, {sum(1 for k in out if k[0] in set(res.d.RU))} activities")
    return out, units, fod


def totals(data: dict, yr: str, codes, animal: str, C2M: dict, FEEDS) -> dict | None:
    """LEVL-weighted per-head items over the CAPRI activities of a model animal in a set of CAPRI regions."""
    lv_sum, acc = 0.0, collections.defaultdict(float)
    for c in codes:
        for ca, ma in C2M.items():
            if ma != animal:
                continue
            d = data[yr].get((c, ca))
            if not d:
                continue
            lv, days = d.get("LEVL", 0.0), d.get("DAYS", 0.0)
            if lv <= 0 or days <= 0:
                continue
            lv_sum += lv
            for fe in FEEDS:
                acc[fe] += lv * d.get(fe, 0.0)
            for q in ("ENNE", "CRPR"):
                acc["req_" + q] += lv * d.get(q, 0.0) * days
            acc["req_DMIN"] += lv * d.get("DRMN", 0.0) * days
            acc["req_DMAX"] += lv * abs(d.get("DRMX", 0.0)) * days
            for q in ("CH4MAN", "CH4ENT"):                   # methane per head (the removal of synthetic data)
                acc["ghg_" + q] += lv * d.get(q, 0.0)
    return ({k: v / lv_sum for k, v in acc.items()} if lv_sum > 0 else None)


def levl_sum(data: dict, yr: str, codes, animal: str, C2M: dict) -> float:
    """The CAPRI activities' level of a model animal in a set of CAPRI regions (the weight sum of totals())."""
    out = 0.0
    for c in codes:
        for ca, ma in C2M.items():
            d = data[yr].get((c, ca)) if ma == animal else None
            if d and d.get("LEVL", 0.0) > 0 and d.get("DAYS", 0.0) > 0:
                out += d["LEVL"]
    return out


def herd_growth(herds, traj, regs, animal: str, year: int = 2030):
    """The model's herd growth to the year of a group of model regions: the trajectory's herd factor (capri_ref_<year>, as
    the projection applies it, capri_mod/projection/projection_module.py) weighted by the regions' 2017 herds
    (the model's, capri_mod/data/loaders.load_regional_animal_numbers: its animal names); None without herds."""
    if herds is None or traj is None or animal not in getattr(herds, "columns", ()):
        return None
    num = den = 0.0
    for r in regs:
        if r in herds.index:
            h = float(herds.at[r, animal] or 0.0)
            if h > 0:
                num += h * float(traj.factor("herds", animal, year, region=r))
                den += h
    return num / den if den > 0 else None


def per_head_factor(t30k: float, v17: float, l30: float, l17: float, hg) -> float:
    """The 2030 over 2017 factor of an item per model head (KNOWN_ISSUES K244): CAPRI's total of the item over the
    model's herd, the total's growth (sum L x item) over the herd's (hg, herd_growth); the model's 2030 total is then
    CAPRI's, whatever a head counts (a stall place, CAPRI's HERD, K180; CAPRI's per-animal items are per animal produced).
    Until 2 December 2026 the per-animal-produced factor t30 / v17, which is per head only where the herd grows as the
    level (the bulls' and heifers' aggregate activities BULF, HEIT grow as stall places: their 2030 feed 0.971-1.019 of
    CAPRI's). Without the herd's growth the level's (the earlier factor)."""
    g = (l30 / l17) if hg is None else float(hg)
    return (t30k * l30) / (v17 * l17) / g if g > 0 and l17 > 0 else t30k / v17


def ration_rows(data: dict, groups: dict, herds, C2M: dict, FEEDS, national, traj=None, year: int = 2030) -> list:
    """The factors per head per group of regions and model animal (per_head_factor), then per member state where a model
    region has no regional rows (national(ms): the CAPRI regions of the member state's row)."""
    animals = sorted(set(C2M.values()))
    rows, covered = [], set()
    for g, (codes, regs) in groups.items():
        for an in animals:
            t17, t30 = totals(data, "2017", codes, an, C2M, FEEDS), totals(data, "sim", codes, an, C2M, FEEDS)
            if not t17 or not t30:
                continue
            l17, l30 = levl_sum(data, "2017", codes, an, C2M), levl_sum(data, "sim", codes, an, C2M)
            hg = herd_growth(herds, traj, regs, an, year)
            for k, v17 in t17.items():
                if v17 > 0 and k in t30:
                    f = min(max(per_head_factor(t30[k], v17, l30, l17, hg), 0.0 if not k.startswith("req_") else 0.2), 5.0)
                    for r in regs:
                        rows.append((r, an, k, f, "region"))
                        covered.add((r, an))
    # national factors where a model region has no regional CAPRI rows
    for r in herds.index:
        ms = MS_CODE.get(r[:2], r[:2]) + "000000"
        for an in animals:
            if (r, an) in covered:
                continue
            codes = national(ms)
            t17, t30 = totals(data, "2017", codes, an, C2M, FEEDS), totals(data, "sim", codes, an, C2M, FEEDS)
            if not t17 or not t30:
                continue
            l17, l30 = levl_sum(data, "2017", codes, an, C2M), levl_sum(data, "sim", codes, an, C2M)
            hg = herd_growth(herds, traj, [r], an, year)
            for k, v17 in t17.items():
                if v17 > 0 and k in t30:
                    f = per_head_factor(t30[k], v17, l30, l17, hg)
                    rows.append((r, an, k, min(max(f, 0.0 if not k.startswith("req_") else 0.2), 5.0), "member state"))
    return rows


def member_rows(data: dict, groups: dict, herds, C2M: dict, FEEDS, national) -> list:
    """The members' profile within their model animal at 2030, per group of regions (the factors' groups, then the
    member state where a model region has no regional rows): for each model animal with more than one CAPRI activity
    (the cattle: DCOW, BULF, HFRS, CALV) and each member, its item per stall-year over the model animal's (rel), for
    the feeds, the requirements and the methane, its share of the animal's stalls (STALL_share), of its level
    (LEVL_share) and its stall-years per animal produced (STALL_years = DAYS / 365, LEVL-weighted).

    The model's animals are in stalls (census heads; tools/build/build_cattle_intensity.py: an activity of fattening
    length D turns over 365 / D animals per stall-year), CAPRI's per-head items per animal produced (totals). Per
    stall: T_m / S_m with T_m = L_m x the member's per-head item and S_m = L_m D_m / 365 its stalls, so
    rel_m = (T_m / S_m) / (T / S) over the animal's T and S; sum_m STALL_share_m rel_m = 1 by construction. The model
    takes each member's ration as the animal's x rel normalised to its own base member shares
    (capri_mod/feed/ration.py member_rations; supply.cattle_member_terms)."""
    animals = sorted({ma for ma in C2M.values() if sum(1 for v in C2M.values() if v == ma) > 1})
    rows, covered = [], set()

    def one(codes, an):
        t = totals(data, "sim", codes, an, C2M, FEEDS)
        if not t:
            return []
        lv, st = {}, {}
        for ca, ma in C2M.items():
            if ma != an:
                continue
            for c in codes:
                d = data["sim"].get((c, ca), {})
                l_, days = d.get("LEVL", 0.0), d.get("DAYS", 0.0)
                if days > 0 and l_ > 0:
                    lv[ca] = lv.get(ca, 0.0) + l_
                    st[ca] = st.get(ca, 0.0) + l_ * days / 365.0
        L, S = sum(lv.values()), sum(st.values())
        out = []
        for ca, l_ in sorted(lv.items()):
            if l_ <= 0 or L <= 0 or S <= 0:
                continue
            tm = totals(data, "sim", codes, an, {ca: an}, FEEDS) or {}
            out += [(ca, "LEVL_share", l_ / L), (ca, "STALL_share", st[ca] / S), (ca, "STALL_years", st[ca] / l_)]
            for k, v in t.items():
                if v > 0 and k in tm:
                    # (T_m / S_m) / (T / S) = (tm x L_m / S_m) / (t x L / S)
                    out.append((ca, k, (tm[k] * l_ / st[ca]) / (v * L / S)))
        return out

    for g, (codes, regs) in groups.items():
        for an in animals:
            for ca, k, v in one(codes, an):
                for r in regs:
                    rows.append((r, an, ca, k, v, "region"))
                    covered.add((r, an))
    for r in herds.index:
        ms = MS_CODE.get(r[:2], r[:2]) + "000000"
        for an in animals:
            if (r, an) in covered:
                continue
            for ca, k, v in one(national(ms), an):
                rows.append((r, an, ca, k, v, "member state"))
    return rows


#: the model's fodder crops and CAPRI's fodder products whose use per ha they take: GRAE and GRAI take CAPRI's whole
#: grassland GRAS's (CAPRI's FEDM of grass is not split by activity)
FCROP = {"GRAE": "GRAS", "GRAI": "GRAS", "MAIF": "MAIF", "OFAR": "OFAR", "ROOF": "ROOF"}


def fodder_rows(ref: Path, dump_dir: Path, groups: dict, herds, fdat30: dict | None = None, year: int = 2030) -> list:
    """FODDER per ha (the fodder balance's usable fodder, u = fed quantity / area): CAPRI's FEDM over LEVL of the fodder
    crop, 2030 over 2017 (yield, losses and the non-feed use, e.g. silage maize for biogas in Germany: INDM 3.6 of 6.9
    Mt in Upper Bavaria's 2030 reference); per group, else member state. The model's fodder crop -> CAPRI's: GRAE and
    GRAI take the use per ha of CAPRI's whole grassland GRAS (CAPRI's FEDM of grass is not split by activity); (OFOD:
    OFAR alone until 7 November 2026)."""
    fcrop = FCROP
    fdat = {"2017": {}, "sim": {}}
    if fdat30 is not None:                               # the chain's start (read_2030_chain)
        fdat["sim"] = dict(fdat30)
        ref = None
    pf30 = re.compile(r"^'([A-Z]{2}[0-9A-Z]{6})'\.''\.'(FEDM|LEVL)'\.'(GRAS|MAIF|OFAR|ROOF)'\.'" + str(year)
                      + r"'\s+(-?[\d.Ee+\-]+)")
    txt = grep(r"^'[A-Z]{2}[0-9A-Z]{6}'\.''\.'(FEDM|LEVL)'\.'(GRAS|MAIF|OFAR|ROOF)'\.'" + str(year) + "'",
               str(ref)) if ref else ""
    for line in txt.splitlines():
        m = pf30.match(line)
        if m:
            fdat["sim"][(m.group(1), m.group(3), m.group(2))] = float(m.group(4))
    pl30 = re.compile(r"^'([A-Z]{2}[0-9A-Z]{6})'\.''\.'(GRAS|MAIF|OFAR|ROOF)'\.'LEVL'\.'" + str(year)
                      + r"'\s+(-?[\d.Ee+\-]+)")
    txt = grep(r"^'[A-Z]{2}[0-9A-Z]{6}'\.''\.'(GRAS|MAIF|OFAR|ROOF)'\.'LEVL'\.'" + str(year) + "'",
               str(ref)) if ref else ""
    for line in txt.splitlines():
        m = pl30.match(line)
        if m:
            fdat["sim"][(m.group(1), m.group(2), "LEVL")] = float(m.group(3))
    p17 = re.compile(r"^'([A-Z]{2}[0-9A-Z]{6})'\.'(FEDM|GRAS|MAIF|OFAR|ROOF)'\.'(GRAS|MAIF|OFAR|ROOF|LEVL)'\.'Y'\s+(-?[\d.Ee+\-]+)")
    for f in sorted(dump_dir.glob("res_17*.txt")):
        for line in open(f, errors="ignore"):
            m = p17.match(line)
            if not m:
                continue
            if m.group(2) == "FEDM" and m.group(3) in fcrop.values():
                fdat["2017"][(m.group(1), m.group(3), "FEDM")] = float(m.group(4))
            elif m.group(3) == "LEVL" and m.group(2) in fcrop.values():
                fdat["2017"][(m.group(1), m.group(2), "LEVL")] = float(m.group(4))

    def u_ratio(codes, cc):
        num = {}
        for yr in ("2017", "sim"):
            fe = sum(fdat[yr].get((c, cc, "FEDM"), 0.0) for c in codes)
            lv = sum(fdat[yr].get((c, cc, "LEVL"), 0.0) for c in codes)
            if fe <= 0 or lv <= 0:
                return None
            num[yr] = fe / lv
        return min(max(num["sim"] / num["2017"], 0.2), 5.0)

    frows, fcov = [], set()
    for g, (codes, regs) in groups.items():
        for mc, cc in fcrop.items():
            f_ = u_ratio(codes, cc)
            if f_ is not None:
                for r in regs:
                    frows.append((r, mc, f_, "region")); fcov.add((r, mc))
    for r in herds.index:
        ms = MS_CODE.get(r[:2], r[:2]) + "000000"
        for mc, cc in fcrop.items():
            if (r, mc) not in fcov:
                f_ = u_ratio([ms], cc)
                if f_ is not None:
                    frows.append((r, mc, f_, "member state"))
    return frows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", choices=("capri_ref", "chain"), default="capri_ref")
    ap.add_argument("--year", type=int, default=2030, choices=(2030, 2040, 2050),
                    help="the simulation year (chain: 2030, the year the feed chain is ported for)")
    ap.add_argument("--ref", type=Path, default=None,
                    help="CAPRI's reference run of the year (dataOut listing; default paths.reference_dataout(year))")
    ap.add_argument("--dump-dir", type=Path, default=SOURCES / "capreg")
    ap.add_argument("--raw", type=Path, default=None, help="chain: a local copy of the raw dataset's capri/ folder")
    a = ap.parse_args()
    if a.source == "chain" and a.year != 2030:
        raise SystemExit("--source chain: the feed chain's start is ported for 2030 only")
    from paths import reference_dataout
    a.ref = a.ref or reference_dataout(a.year)
    O = outputs(a.year)
    fr = _load("build_feed_ration")
    mr = _load("_model_regions")
    FEEDS, C2M = fr.FEEDS, capri_activities(fr.CAPRI_TO_MODEL)
    want = set(FEEDS) | set(ITEMS)
    data = {"2017": read_2017(a.dump_dir, C2M, want, fr)}
    if a.source == "chain":
        data["sim"], units, fod30 = read_2030_chain(C2M, FEEDS, a.raw)
        national = lambda ms: units.get(ms, [ms])                    # noqa: E731
        out_path = O["chain_ration"]
    else:
        data["sim"] = read_2030_capri(a.ref, C2M, want, a.year)
        national = lambda ms: [ms]                                   # noqa: E731
        out_path = O["capri_ref_ration"]
    herds = _read_csv(DATA_DIR / "2017" / "supply" / "animal_numbers.csv", index_col=0)
    c2g, groups = mr.capri_groups(list(herds.index))
    sys.path.insert(0, str(ROOT))
    from capri_mod.projection.trajectory import BaselineTrajectory
    from capri_mod.projection.projection_module import RATION_FACTOR_TRAJECTORY      # the projection's guard (K244)
    from capri_mod.data.inputs import sim_name
    traj = BaselineTrajectory.from_file(DATA_DIR / "scenarios" / sim_name(RATION_FACTOR_TRAJECTORY, a.year))  # herds' growth
    # the herds' growth on the model's own herds (its animal names: CAPRI's HEIF is the model's HFRS)
    from capri_mod.data.loaders import load_regional_animal_numbers
    rows = ration_rows(data, groups, load_regional_animal_numbers(DATA_DIR), C2M, FEEDS, national, traj, a.year)
    fo_path = O["capri_ref_fodder"] if a.source == "capri_ref" else O["chain_fodder"]
    fo = pd.DataFrame(fodder_rows(a.ref, a.dump_dir, groups, herds, fod30 if a.source == "chain" else None, a.year),
                      columns=["region", "crop", "factor", "level"])
    fo.to_csv(fo_path, index=False)
    print(f"wrote {fo_path.relative_to(ROOT)}: {len(fo)} rows; median {fo.groupby('crop')['factor'].median().round(3).to_dict()}")
    out = pd.DataFrame(rows, columns=["region", "animal", "item", "factor", "level"])
    out.to_csv(out_path, index=False)
    if a.source == "chain":
        mem = pd.DataFrame(member_rows(data, groups, herds, C2M, FEEDS, national),
                           columns=["region", "animal", "member", "item", "rel", "level"])
        mem.to_csv(O["chain_ration_members"], index=False)
        print(f"wrote {O['chain_ration_members'].relative_to(ROOT)}: {len(mem)} rows, "
              f"{mem[['region', 'member']].drop_duplicates().shape[0]} region x member")
    med = out.groupby("item")["factor"].median().to_dict()
    print(f"wrote {out_path.relative_to(ROOT)}: {len(out)} rows, {out[['region', 'animal']].drop_duplicates().shape[0]} "
          f"region x animal; median factors { {k: round(v, 3) for k, v in med.items()} }")


if __name__ == "__main__":
    main()
