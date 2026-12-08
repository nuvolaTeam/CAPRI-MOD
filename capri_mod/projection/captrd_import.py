"""Build a BaselineTrajectory from a CAPRI ``captrd`` trend-results export.

Why this matters
----------------
CAPRI's baseline engine (``captrd``) fits historical trends and reconciles them
against AGLINK/Outlook expert supports, producing a projected data set. Using
*CAPRI's own baseline* as the projection driver is what makes an eventual
scenario-magnitude comparison apples-to-apples: both models then start from the
same view of where the world is heading, so a difference in results is a
difference in economic response rather than in baseline assumptions.

Input format
------------
A ``gdxdump`` of ``p_result`` from ``results/baseline/results_<BAS><SIM>.gdx``::

    'BL000000'.'SWHE'.'YILD'.'2030'.'series'  8515.98,

The five dimensions are ``(region, activity, item, year, datatype)``.

Datatypes, and which one to read
--------------------------------
- ``P_Data`` / ``series`` in *historical* years — observations.
- ``step1``/``step2``/``step3`` — successive fitted-trend steps.
- ``support`` / ``support1`` — the AGLINK expert targets the trend is
  reconciled toward.
- ``BASM`` — a constant base-mean reference; it does **not** vary by projection
  year and is therefore *not* the projection.
- **``series`` in future years** — the final reconciled trend, i.e. CAPRI's
  projected baseline value. This is what the extractor reads. (Verified: for a
  given series ``BASM`` is identical across 2020/2025/2030/2040 while ``series``
  moves, and ``series`` coincides with ``step3`` in projection years.)

Items mapped to trajectory blocks
---------------------------------
``YILD`` -> yields, ``LEVL`` -> herds/areas and, through CAPRI's land aggregates,
the land types. Growth factors are cumulative ratios ``value(target) / value(base)``,
matching the trajectory schema, per region where the base value is > 0, as they
are (trajectory_factors, shared with CAPRI's own reference results,
tools/build/build_trajectory_capri_ref.py). Until 8 December 2026 the trend's
regional factors were kept only where the base value was at least 1 and the
ratio within projection.captrd_factor_bounds [0.2, 5], the per-activity median
of the EU's regions elsewhere (KNOWN_ISSUES K270: 4,003 cells with a level at
2030; CAPRI's CAPTRD projects each region). The base is CAPTRD's base mean BASM,
CAPRI's 2017 results (tools/build/build_captrd_trajectory.py).
"""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Dict, Iterable, Optional

import statistics

_LINE = re.compile(
    r"\s*'([^']+)'\.'([^']+)'\.'([^']+)'\.'(\d+)'\.'([^']+)'\s+([-\d.eE]+)")

#: CAPRI item -> trajectory block
ITEM_TO_BLOCK = {
    "YILD": "yields",
    "LEVL": "herds",       # activity level: herd size for animals, area for crops
    "PRIC": "world_prices",
}

def _iter_rows(path: Path, years: Iterable[str], datatype: str = "series"):
    years = set(str(y) for y in years)
    with open(path, errors="ignore") as fh:
        for line in fh:
            m = _LINE.match(line)
            if not m:
                continue
            region, act, item, year, dtype, value = m.groups()
            if dtype != datatype or year not in years:
                continue
            try:
                yield region, act, item, year, float(value)
            except ValueError:
                continue


#: CAPRI's activities and aggregates the trajectories carry: the model's activities (definitions.ALL_ACTIVITIES), CAPRI's
#: names for them and their parts (the composites below), the land aggregates (tools/build/build_trajectory_capri_ref.py
#: keep set until 8 December 2026). CACR: CAPRI's own calves aggregate, whose YILD the calves' factor takes where it
#: exists (K28); BULL: CAPRI's BULF's low final weight activity (the model's bulls are CAPRI's BULF since 27 November
#: 2026)
def trajectory_activities() -> frozenset:
    from capri_mod.data.definitions import ALL_ACTIVITIES
    return frozenset(ALL_ACTIVITIES) | {
        "MAIZ", "TWIN", "SCOW", "HEIF", "HEIR", "SOWS", "HENS", "POUF", "OFAR", "BULF", "TEXT", "SHGM", "SHGF", "CAMF",
        "CAFF", "CAMR", "CAFR", "CACR", "ARAC", "FRUN", "GRAS", "FALL", "VSET", "DCOL", "DCOH", "BULL", "BULH", "HEIL",
        "HEIH", "PIGF", "ROOF"}


def DATA_landUseAgg_LEVL(v: Dict[tuple, float], years: Iterable[str]) -> None:
    r"""The land aggregates ARAC, FRUN and GRAS where the results hold none: the sum of their crops (CAPRI's
    cropC_to_landAgg, codes/capri/cropC_to_landAgg.csv; sets.gms l. 2945-2959). CAPTRD's series holds GRAS but neither
    ARAC nor FRUN (its ARAB is their sum: Austria's AT12 2030 699.197 + 38.174 = 737.372, CAPRI's 2030 reference's
    ARAC and FRUN to the third decimal). v {(region, activity, item, year): value}, in place.

    CAPRI's GAMS (envind/calc_lulucf_carbon.gms l. 65-68):

        data(rs,LandUseAgg,"Levl",t) $ ((not data(rs,LandUseAgg,"Levl",t)) $ (   sameas(landUseAgg,"ARAC")
                                                                              or sameas(landUseAgg,"FRUN")
                                                                              or sameas(landUseAgg,"GRAS")))
          = sum(CropC_to_landAgg(COLS,landUseAgg),data(rs,cols,"Levl",t))  ;
    """
    from capri_mod.data.inputs import REPO_DATA
    from capri_mod.csvio import read_csv
    m = read_csv(REPO_DATA / "codes" / "capri" / "cropC_to_landAgg.csv", keep_default_na=False)
    members = {a: list(m.loc[m.landuseagg == a, "cols"]) for a in ("ARAC", "FRUN", "GRAS")}
    for reg in {k[0] for k in v}:
        for t in years:
            for agg, cols in members.items():
                if v.get((reg, agg, "LEVL", t)):
                    continue
                x = sum(v.get((reg, c, "LEVL", t), 0.0) for c in cols)
                if x:
                    v[(reg, agg, "LEVL", t)] = x


def model_animal_members() -> Dict[str, tuple]:
    """The model's animals and their CAPRI activities (codes/model_activities.csv; OANI, an index, has no days)."""
    from capri_mod.data.inputs import REPO_DATA
    from capri_mod.csvio import read_csv
    m = read_csv(REPO_DATA / "codes" / "model_activities.csv", keep_default_na=False)
    return {c: tuple(str(x).split(";")) for c, k, x in zip(m.code, m.kind, m.capri_codes) if k == "animal" and c != "OANI"}


def DATA_HERD(v: Dict[tuple, float], days: Dict[tuple, float], reg: str, acts: Iterable[str], yr: str):
    r"""A model animal's herd in CAPRI's stall places (the sum over its CAPRI activities), None where an activity with a
    level has no days. v {(region, activity, "LEVL", year): level}, days {(region, activity, year): days}.

    CAPRI's GAMS (capreg.gms, after the requirements; CAPREG's 2017 results hold it to 1e-8):

        DATA(RS,MAACT,"HERD","Y") = DATA(RS,MAACT,"LEVL","Y") * DATA(RS,MAACT,"DAYS","Y") / 365;
    """
    h = 0.0
    for a in acts:
        lv = v.get((reg, a, "LEVL", yr))
        if not lv:
            continue
        d = days.get((reg, a, yr))
        if d is None:
            return None
        h += lv * d / 365.0
    return h


def trajectory_factors(v: Dict[tuple, float], base: str, target: str,
                       fallback_units: Optional[Iterable[str]] = None,
                       days: Optional[Dict[tuple, float]] = None) -> tuple:
    """CAPRI's results of two years as the trajectory's factors: (growth, regional).

    v {(CAPRI region, activity, item LEVL | YILD, year): value} of the base and the target year; per CAPRI region and
    activity the factor value(target) / value(base) where the base value is > 0, as it is, for the `herds` block (LEVL,
    crops included) and the `yields` block (YILD), and the land types from CAPRI's land aggregates; regions keyed by the
    first four characters of CAPRI's code (national entries XX00). growth: per activity the median of the regional
    factors over `fallback_units` (all subnational regions if None), levels of at least 1.0 in the base year, where at
    least three: the projection's fallback for a trajectory without regional detail only (a region without its own
    factor stops the projection, KNOWN_ISSUES K269). v is completed in place with the model's composites.

    days {(CAPRI region, activity, year): days} (CAPRI's DAYS at the simulation start, base and target): the model's
    animals, CAPRI's stall places (K180), get their herd's factor, DATA_HERD target over base over their CAPRI
    activities, and their yield per head the yield factor times the activities' level factor over the herd factor (the
    output per stall place), under the model's names (KNOWN_ISSUES K271); without days (None) their factors are the
    levels' as before 8 December 2026. An activity with a level and no days raises."""
    b, t = str(base), str(target)
    fallback_units = None if fallback_units is None else set(fallback_units)
    # CAPRI's calves are several activities; the model has one (CALV): their
    # levels as sums (CAPTRD carries the same totals as SHGT and CACR). The model's set-aside SETA is CAPRI's fallow FALL
    # plus its voluntary set-aside VSET (CAPRI_TO_MODEL_ACTIVITY; the set-aside split, KNOWN_ISSUES K111), while CAPRI's
    # own SETA row is VSET alone (res_17IT: IT400000 SETA = VSET = 10.70, FALL 7.22): until 4 November 2026 the model's
    # SETA took that row's growth, or the EU median where a region has no VSET (KNOWN_ISSUES K115)
    # (The model's other fodder OFOD was CAPRI's OFAR plus its fodder roots ROOF until 7 November 2026; OFAR and
    # ROOF are the model's own activities since, with CAPRI's own trajectories.)
    # (and SETA = FALL + VSET until 7 November 2026: VSET and FALL the model's own since)
    # HEIT: the model's heifers HFRS are CAPRI's fattening heifers HEIF (HEIL + HEIH) and its replacement heifers HEIR
    # (codes/model_activities.csv; capri_level_ratio.csv over HEIF + HEIR); until 18 November 2026 HFRS took HEIF's growth
    # alone (KNOWN_ISSUES K172: the 2030 base heifers 4.8% above CAPRI's HEIF + HEIR in CAPRI's units)
    for comp, parts in (("SHGT", ("SHGM", "SHGF")), ("CACR", ("CAMF", "CAFF", "CAMR", "CAFR")), ("HEIT", ("HEIF", "HEIR"))):
        for reg in {k[0] for k in v}:
            for yr in (b, t):
                xs = [v.get((reg, p_, "LEVL", yr)) for p_ in parts]
                if any(x is not None for x in xs):
                    v[(reg, comp, "LEVL", yr)] = sum(x for x in xs if x is not None)
    # Yields of the model's livestock activities that CAPRI's 2030 reference splits (the projection layer at CAPRI's
    # reference regression, found against the EU outlook 2020-2030): the reference reports DCOL/DCOH, HEIL/HEIH,
    # BULL/BULH, CAMF/CAFF and SHGM/SHGF per region but not the model's aggregates, so DCOW, HFRS, BULL, CALV and SHGP
    # had no regional yield factor and no EU one - 2030 output per head stayed at 2017 (EU cow milk 139.6 Mt against
    # CAPRI's 154.3). Their factor is the ratio of the components' level-weighted yields, target over base, the same
    # components in both years. DCOW always so: CAPRI's own DCOW YILD in its 2030 reference is not the milk yield (beef
    # per cow) while the model's DCOW yield is milk per cow. The others take CAPRI's aggregate where it exists in both
    # years (national entries of the reference; every region of CAPTRD's series), else the components.
    for comp, parts, always in (("DCOW", ("DCOL", "DCOH"), True), ("HEIF", ("HEIL", "HEIH"), False),
                                ("BULF", ("BULL", "BULH"), False), ("CACR", ("CAMF", "CAFF"), False)):
        for reg in {k[0] for k in v}:
            if not always and all((reg, comp, "YILD", yr) in v for yr in (b, t)):
                continue
            comp_y = {}
            for yr in (b, t):
                num = den = 0.0
                for p_ in parts:
                    L_, Y_ = v.get((reg, p_, "LEVL", yr)), v.get((reg, p_, "YILD", yr))
                    if L_ is not None and Y_ is not None and L_ > 0 and Y_ > 0:
                        num += L_ * Y_; den += L_
                comp_y[yr] = num / den if den > 0 else None
            if comp_y[b] and comp_y[t]:
                v[(reg, comp, "YILD", b)] = comp_y[b]
                v[(reg, comp, "YILD", t)] = comp_y[t]
    # sheep and goats: the model's activities are CAPRI's SHGM (milk; YILD = milk per head) and SHGF (fattening; YILD =
    # meat per head) since October 2026 (tools/build/build_shg_split.py); their factors are CAPRI's own, no alias needed
    # CAPRI's zeros: GAMS stores no zero, so an activity level the target year's results do not list is 0 where they
    # report the region and the activity elsewhere (UK grain maize MAIZ 5.6 kha in 2017, none in CAPRI's 2030 reference;
    # ES other oilseeds OOIL, PT durum wheat DWHE, DK pulses PULS: 20 cells of 2017 level >= 1). Until 4 November 2026
    # they had no regional factor and took the national or EU one (about 1)
    reg_t = {k[0] for k in v if k[2] == "LEVL" and k[3] == t}
    act_t = {k[1] for k in v if k[2] == "LEVL" and k[3] == t}
    for (reg, act, item, yr), x0 in list(v.items()):
        if item == "LEVL" and yr == b and x0 > 0 and reg in reg_t and act in act_t \
                and (reg, act, "LEVL", t) not in v:
            v[(reg, act, "LEVL", t)] = 0.0
    blocks = {"herds": "LEVL", "yields": "YILD"}
    regional = {k: defaultdict(dict) for k in blocks}
    cells = {k: defaultdict(list) for k in blocks}
    for (reg, act, item, yr), xt in v.items():
        if yr != t:
            continue
        blk = next((k for k, i in blocks.items() if i == item), None)
        x0 = v.get((reg, act, item, b))
        if blk is None or x0 is None or not x0 > 0 or xt < 0:
            continue
        # CAPRI's own target over base, as it is (the model's 2017 levels and yields are CAPRI's 2017 results), so the
        # projection reproduces CAPRI's. Until 4 November 2026 the reference's factors were kept in [0.2, 5] and level
        # factors taken only where the 2017 level is >= 1.0, rules of the trend projection captrd_2030 until 8 December
        # 2026 (France's pulses: 328 kha in 2017, 36.9 in 2030, factor 0.112, held at 0.2; Poland's other crops OCRO
        # yield 11.6 in 2017, 206.5 in 2030, held at 5; KNOWN_ISSUES K116, K270)
        f = xt / x0
        key = reg[:2] + "00" if reg.endswith("000000") else reg[:4]
        regional[blk][key][act] = {t: f}
        # the EU fallback's medians over the units they were taken over before CAPRI's other 29 were listed
        # (FALLBACK_UNITS, 4 November 2026), levels of at least 1.0 in 2017 (a proxy for regions without CAPRI rows:
        # the small cells left out, as before)
        if not reg.endswith("000000") and (fallback_units is None or reg in fallback_units) \
                and (item != "LEVL" or x0 >= 1.0):
            cells[blk][act].append(f)
    # The model's heifers' yield (HFRS) is CAPRI's YILD level-weighted over its members HEIL, HEIH, HEIR
    # (tools/build/build_animal_yields.py); its factor is CAPRI's fattening heifers' HEIF (the alias,
    # build_trajectory_model_keys.py). Where a region's heifers are CAPRI's replacement heifers HEIR alone in both years
    # (no HEIF, HEIL, HEIH: Albania, Bosnia and Herzegovina, Montenegro, Slovakia's four regions), the model's HFRS
    # yield is HEIR's, so its factor is HEIR's own (1.0: YILD 1000 in both years). Until 8 December 2026 these took
    # the EU median of the HEIF factors, 1.026, a stand-in (KNOWN_ISSUES K269)
    for reg in {k[0] for k in v}:
        if any((reg, h, i, yr) in v for h in ("HEIF", "HEIL", "HEIH") for i in ("LEVL", "YILD") for yr in (b, t)):
            continue
        y0, yt = v.get((reg, "HEIR", "YILD", b)), v.get((reg, "HEIR", "YILD", t))
        if y0 and y0 > 0 and yt is not None and yt >= 0:
            key = reg[:2] + "00" if reg.endswith("000000") else reg[:4]
            regional["yields"][key]["HFRS"] = {t: yt / y0}
    # land types (the model's land table) from CAPRI's land aggregates: arable crops ARAC, fruit and nurseries FRUN,
    # grassland GRAS, fallow FALL (CAPRI's 2030 reference has 2.1% less UAA than 2017; without it the projection kept
    # 2017 land and the reconciliation put every crop ~2% above CAPRI's 2030 level)
    for key, acts in regional["herds"].items():          # the model's names for the totals
        for m_, c_ in (("CALV", "CACR"), ("HFRS", "HEIT")):
            if c_ in acts:
                acts[m_] = dict(acts[c_])
    for m_, c_ in (("CALV", "CACR"), ("HFRS", "HEIT")):
        cells["herds"][m_] = list(cells["herds"].get(c_, []))
    # The model's animals are CAPRI's stall places, its HERD (K180: tools/build/build_capri_base.py), which moves with
    # sum LEVL x DAYS of its CAPRI activities; where the days change (bulls, heifers, calves, fattening pigs, broilers,
    # fattening sheep; CAPRI fixes them at the simulation start, sim_ini DATA "DAYS") the level factors were not the
    # herd's: the heifers' (CAPRI's HEIF row, herd-type, plus HEIR's level) within 1% of the herd's in 23% of the
    # regions, the calves' (the four activities' levels) in 50% (KNOWN_ISSUES K271, the project lead's "ok proceed", 8
    # December 2026). The yield per head (the model's yields table: output per stall place, build_animal_yields.py)
    # then moves with the yield times the levels over the herd. Under the model's names; the CAPRI-named entries of
    # the same name (BULF, SCOW, SOWS, PIGF, HENS, POUF, SHGM, SHGF) are the model animals' since.
    if days is not None:
        missing = []
        cells_h = defaultdict(list)
        yalias = {"HFRS": "HEIF", "CALV": "CACR"}
        # CAPRI's regions with days: its supply units (the simulation start holds no regional aggregate, e.g. the NUTS 1
        # rows AT100000 of the reference, which no model region takes); an aggregate keeps no model animal's factor
        with_days = {k[0] for k in days}
        for key in {(r[:2] + "00" if r.endswith("000000") else r[:4]) for r in {k[0] for k in v} - with_days}:
            for blk in ("herds", "yields"):
                for name in model_animal_members():
                    regional[blk].get(key, {}).pop(name, None)
        for name, acts in model_animal_members().items():
            for reg in {k[0] for k in v if k[2] == "LEVL" and k[1] in acts} & with_days:
                hb, ht = DATA_HERD(v, days, reg, acts, b), DATA_HERD(v, days, reg, acts, t)
                if hb is None or ht is None:
                    missing.append((reg, name))
                    continue
                if not hb > 0:
                    continue
                key = reg[:2] + "00" if reg.endswith("000000") else reg[:4]
                fh = ht / hb
                regional["herds"][key][name] = {t: fh}
                lb = sum(v.get((reg, a, "LEVL", b)) or 0.0 for a in acts)
                lt = sum(v.get((reg, a, "LEVL", t)) or 0.0 for a in acts)
                if not reg.endswith("000000") and (fallback_units is None or reg in fallback_units) and lb >= 1.0:
                    cells_h[name].append(fh)
                y = regional["yields"].get(key, {})
                fy = (y.get(name) or y.get(yalias.get(name, name)) or {}).get(t)
                if fy is not None and fh > 0 and lb > 0:
                    regional["yields"][key][name] = {t: fy * (lt / lb) / fh}
        if missing:
            raise ValueError(f"{len(missing)} model animals with a level and no CAPRI days, e.g. {sorted(missing)[:8]}")
        for name, fs in cells_h.items():
            cells["herds"][name] = fs
    land_map = {"ARABLE": "ARAC", "PERMANENT": "FRUN", "GRASSLAND": "GRAS", "FALLOW": "FALL"}
    regional["land"] = defaultdict(dict)
    cells["land"] = defaultdict(list)
    for key, acts in list(regional["herds"].items()):
        for col, ca in land_map.items():
            if ca in acts:
                regional["land"][key][col] = dict(acts[ca])
    for col, ca in land_map.items():
        cells["land"][col] = list(cells["herds"].get(ca, []))
    growth = {k: {act: {t: statistics.median(fs)} for act, fs in c.items() if len(fs) >= 3}
              for k, c in cells.items()}
    return growth, {k: dict(r) for k, r in regional.items()}


def extract_trajectory_rows(
    rows: Iterable[tuple],
    base_year: int,
    target_year: int,
    name: str = "captrd_baseline",
    source: str = "CAPRI captrd trend results (p_result, series), "
                  "reconciled against AGLINK/EU Outlook supports",
    vintage: str = "unknown",
    region_filter: Optional[Iterable[str]] = None,
    fallback_units: Optional[Iterable[str]] = None,
    days: Optional[Dict[tuple, float]] = None,
) -> Dict:
    """A trajectory dict from CAPRI's trend results: rows (region, activity, item, year, value) of p_result's
    "series" (LEVL and YILD of the base and the target year), CAPRI's regions (eight characters) whose first two letters
    are in region_filter; the land aggregates CAPTRD does not hold as CAPRI sums them (DATA_landUseAgg_LEVL), the
    factors as CAPRI's 2030 reference's (trajectory_factors)."""
    base, target = str(base_year), str(target_year)
    keep = trajectory_activities()
    pre = set(region_filter) if region_filter else None
    v: Dict[tuple, float] = {}
    for region, act, item, year, val in rows:
        if item not in ("LEVL", "YILD") or str(year) not in (base, target) or len(region) != 8:
            continue
        if pre is not None and region[:2] not in pre:
            continue
        v[(region, act, item, str(year))] = float(val)
    DATA_landUseAgg_LEVL(v, (base, target))
    v = {k: x for k, x in v.items() if k[1] in keep}
    growth, regional = trajectory_factors(v, base, target, fallback_units, days=days)
    return {
        "name": name,
        "source": source,
        "vintage": vintage,
        "base_year": int(base_year),
        "target_years": [int(target_year)],
        "growth": growth,
        "regional": regional,
        "_provenance": {
            "datatype_read": "series (final reconciled trend in projection years; "
                             "BASM is a constant base-mean, not the projection)",
            "aggregation": "per-activity median of per-region ratios (EU fallback of trajectories without regional "
                           "detail only)",
            "factor_band": "none",
            "min_cells_per_activity": 3,
            "regional_detail": ("per-region factors where the base value is > 0; a target level the results do not "
                                "list is 0 (GAMS stores no zero); the land types from CAPRI's land aggregates, ARAC "
                                "and FRUN the sums of their crops (calc_lulucf_carbon.gms l. 65-68)"),
        },
    }


def extract_trajectory(
    captrd_csv: Path,
    base_year: Optional[int] = None,
    target_year: Optional[int] = None,
    name: str = "captrd_baseline",
    source: str = "CAPRI captrd trend results (p_result, series), "
                  "reconciled against AGLINK/EU Outlook supports",
    vintage: str = "unknown",
    region_filter: Optional[Iterable[str]] = None,
    fallback_units: Optional[Iterable[str]] = None,
) -> Dict:
    """extract_trajectory_rows on a gdxdump of p_result (the module's input format)."""
    if base_year is None:                           # the run's base year (K52f)
        from capri_mod.data.inputs import default_base_year
        base_year = int(default_base_year())
    if target_year is None:                         # the run's simulation year (projection.sim_year)
        from capri_mod.data.inputs import sim_year
        target_year = sim_year()
    out = extract_trajectory_rows(_iter_rows(captrd_csv, (str(base_year), str(target_year))), base_year, target_year,
                                  name, source, vintage, region_filter, fallback_units)
    out["_provenance"]["extracted_from"] = str(captrd_csv)
    return out


def write_trajectory(traj: Dict, path: Path) -> Path:
    Path(path).write_text(json.dumps(traj, indent=1))
    return Path(path)
