"""CAPRI's cattle genomics options per model region and animal (envind/breeding.gms).

genet_yld - dairy cows with higher milk yields (MRUMI producing COMI: the model's DCOW):
  TOP     = mean projected 2030 milk yield of DK, PT, SE, FI (CAPRI's trends; per DCOL / DCOH)
  gain    = ghgTechMYld x min(Y x (1 - curb), max(0, TOP - Y)); curbs HR 0.6, LT 0.6, KO 0.6, SI 0.2, PL 0.2
            ghgTechMYld = 0.2 (CAPRI's endotech references of the JRC121368 era, pol_input/ecampa/
            refpol_endotech_set14_ini.gms; the 2030 Green Deal file in this installation sets 0, but
            JRC121368 Table 17 shows the option adopted on 15% of dairy cows)
  requirements recomputed for the new yield with breeding.gms's own functions (fat 4%, live weight 600 kg):
      energy  NEL + NEM + NEP + NEA:  NEL = (0.4 x 4 + 1.47) x milk, NEM = 600^0.75 x 0.386 x 365,
              NEP = 0.10 NEM, NEA = 0.17 NEM x (365 - HD)/365 x (1 - Et/100)   (MITERRA HD, Et)
      protein CRPR = (14 x 4 + 28)/1000 x milk + (117 + 0.6 x 600)/1000 x 365 + 1.3 x 42
      dry matter DRMN = (0.0185 x 600 + 0.305 x FCM) x 305 + 0.0185 x 600 x 60, FCM = milk / 305;
              DRMX = 1.2 DRMN
      manure N  = CRPR / 6 - N exports (milk 0.0054 kg N / kg)  -> change per cow = (0.084/6 - 0.0054) x gain
  impacts = new / old - 1 (as breeding.gms against p_animReqLit); the manure change is taken relative to the
  model's own manure N per cow
  cost    costParLin = max(20, 0.1 x gain x UVAG(COMI) / 1000) EUR per cow
genet_eff - non-dairy ruminants with lower energy need (MRUMI not producing COMI, not HEIR, not SHGM):
  energy -ghgTechFEff (0.1), protein -0.5 x 0.1, manure N = CRPR change x (MANN + CRPR_EXPT) / MANN per CAPRI
  activity (breeding.gms l. 326-329, the members' rows below), the model animal's the members' mean weighted by
  CAPRI's manure N of the activities (MANN x LEVL at the simulation year: the animal's relative change of its
  manure N when its activities adopt alike); where CAPRI has no such data for the region, the model's own: (MANN +
  N exports) / MANN with N exports in beef (0.022 / 0.54 kg N per kg carcass) and sheep and goat meat (same factor)
  (the form for every region until 1 December 2026, the project lead's "ok" to CAPRI's values);
  cost max(2, 0.05 x annual feed cost per place x 0.1); eligible share of the model animal: HFRS only its
  fattening heifers HEIF (not HEIR, cattle_intensity share_low + share_high), SHGF (not SHGM)
Calibration terms (breeding.gms Part 2): relSubs1 = 1.2 (cost > 0), relSubs0 = 0.01 (genet_yld) / 0.10
(genet_eff), IniShare 0; max_share CAPRI's MaxShare with its cap on (0.002, breeding.gms l. 65-77, lowered to the
max calibration run's level + 2e-6, l. 375-379), applied by the model with the setting fixGenetToIni (MaxShare 1
with it off, as CAPRI's agora files).

The technology parameters ghgTechMYld and ghgTechFEff are SCENARIO SETTINGS in CAPRI (pol_input/greendeal/
refpol_endotech_all_sup.gms: "$if not SETGLOBAL ghgTechMYld $SETGLOBAL ghgTechMYld 0", ghgTechFEff 0.1), loaded
by the scenario configuration for the reference and the policy run alike. Every effect above is linear in its
parameter and the cost is max(floor, linear term), so the table is written PER UNIT of the parameter and the
model scales it with the run's settings (capri_mod/policy/endotech.py); an option whose parameter is 0 does not
exist (breeding.gms: genet_yld only $ p_ghgTechMYld, genet_eff only $ p_ghgTechFEff).

Output: capri_data/2017/abatement/mitigation/genetics_effects.csv
  region, animal, option, tech_param, elig_share, d_milk_rel, d_ener_rel, d_crpr_rel, d_drmn_rel, d_drmx_rel,
  d_mann_rel (per unit of tech_param), cost_floor, cost_per_unit (EUR per head; cost = max(floor, per_unit x
  parameter)), relsubs0, relsubs1, max_share, dsav (CAPRI's cost-saving drop between its ini and max calibration
  runs, EUR per model head adopting per unit of the parameter; tools/lib/_capri_costsavings.py)
and capri_data/2017/abatement/mitigation/genetics_effects_members.csv, genet_eff per CAPRI activity of the model
animal (register DEP-53's second stage: CAPRI's v_Miti(RU, MAACT, "genet_eff", "rumFedEff") per activity, the members
of EFF_MEMBERS; supply.genetics_per_member): the columns of genetics_effects.csv with member, gamma_floor, levl_capri
(the activity's 2030 LEVL, the reference's, as the cost-saving drop's) and herd_per_levl (the member's 2030 model heads per CAPRI level unit, tools/lib/_member_heads.py; K244) and costsaving0 (CAPRI's ini-run marginal value of the share per model head, tools/lib/_capri_costsavings.py costsaving0_members; supply.animal_option_cal "capri", register DEP-30), each
activity's own
  max_share  min(0.002, its max calibration run's level + 2e-6) (breeding.gms l. 65-77, 375-379), elig_share 1 (each
             activity eligible in full; HEIR is not a member: l. 53-57)
  d_mann_rel -0.5 (MANN + CRPR_EXPT) / MANN of the activity (l. 326-329) at the simulation year as CAPRI's simulation
             has them when breeding.gms runs (capmod.gms l. 1090-1098: after req_or_man_fnc.gms, with low_n_feed.gms;
             build_lownfeed_effects.mann_crpr_expt_2030, KNOWN_ISSUES K203), in place of the model animal's 2017 manure
             N and its meat's N
  cost_floor EUR 2 per place (l. 335-341) per model head of the activity: x its places per CAPRI level unit (DAYS /
             365, ammonia_tech_model.csv's stock_factor of the sub-activity) / its model heads per level unit
             (herd_per_levl), in the model's money
  cost_per_unit 0.05 x the model animal's feed cost per head (the table's basis; the model takes it to the member's
             own ration's cost, supply/supplement_members.py) - the cost is max(floor, per unit x parameter) with the
             member's own feed cost
  dsav       the activity's own cost-saving drop (costsaving_drop_members) per unit of the parameter
The table's genet_eff d_mann_rel is the members' mean weighted by CAPRI's MANN x LEVL (above); its cost floor, eligible
share and MaxShare stay the model animal's (its stock factor and level ratio; the share of HEIL + HEIH in HFRS).


The year (--year, KNOWN_ISSUES K253): 2030 (the default) as above, written as genetics_effects_2030.csv and genetics_effects_members_2030.csv (capri_data/2017/abatement/
mitigation/genetics_effects*.csv until 5 December 2026) in capri_data/baselines/
capri_greendeal_ref/1730/abatement/mitigation; 2017, the base year, written as genetics_effects_2017.csv and genetics_effects_members_2017.csv in capri_data/2017/abatement/
mitigation: CAPRI's terms of these options come from its simulation year's calibration (the requirements of its 2030 feed
calibration in sim_ini_21730, its ini and max calibration runs, the 2030 member heads per CAPRI level unit), and CAPRI's
counterparts at the base year (an ex-post sim_ini, ini and max runs at 2017) are in no file in hand: the base year takes
the 2030 calibration's terms per head (the project lead's choice (b) for the market's terms, 4 December 2026, applied by
analogy) without CAPRI's ini-run costsaving0 (empty), so that the regional model takes its own marginal value at the
initial share (DEP-30's rule, capri_mod/supply/regional_nlp/supplement_members.py: the rule for a member without CAPRI's
record) and the base year's base point is each option's optimum.

    python tools/build/build_genetics_effects.py [--dump-dir capri_sources/capreg] [--raw RAW_CAPRI_DIR] [--year 2030 | 2017]
"""
from __future__ import annotations
import argparse, glob, importlib.util, re
from collections import defaultdict
from pathlib import Path

import pandas as pd

import functools as _ft
import sys  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from paths import SOURCES  # noqa: E402  (CAPRI's material outside the repository)
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
import sys as _sys
_sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]
from _model_regions import CTRY as MS_CODE  # noqa: E402  CAPRI member-state codes (capri_member_state_codes.csv)
M = DATA_DIR / "2017" / "abatement" / "mitigation"
A = DATA_DIR / "2017" / "abatement" / "ammonia"
CURB = {"HR": 0.6, "LT": 0.6, "KO": 0.6, "SI": 0.2, "PL": 0.2}
NEM = 600 ** 0.75 * 0.386 * 365
NEL_KG = 0.4 * 4.0 + 1.47
CRPR_KG, CRPR_FIX = (14 * 4.0 + 28) / 1000, (117 + 0.6 * 600) / 1000 * 365 + 1.3 * 42
DRMN_KG, DRMN_FIX = 0.305, 0.0185 * 600 * 305 + 0.0185 * 600 * 60
N_KG_MILK = CRPR_KG / 6.0 - 0.0054
EFF_ANIMALS = ("BULF", "SCOW", "CALV", "HFRS", "SHGF")
#: CAPRI's maximum adoption share of the breeding options with %fixGenet_eff_to_iniValues% not off (breeding.gms l. 74)
GENET_CAP = 0.002
#: CAPRI's activities of each model animal carrying genet_eff (the max calibration run's records)
EFF_MEMBERS = {"BULF": ("BULL", "BULH"), "SCOW": ("SCOW",), "CALV": ("CAMF", "CAFF", "CAMR", "CAFR"),
               "HFRS": ("HEIL", "HEIH"), "SHGF": ("SHGF",)}
#: ghgTechFEff of CAPRI's calibration runs (capri_costsavings_2030.parquet; the 2030 reference's setting)
RUN_FEFF = 0.1
MEAT = {"BULF": "BEEF", "SCOW": "BEEF", "CALV": "BEEF", "HFRS": "BEEF", "SHGF": "SGMT"}
CTRY = MS_CODE


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dump-dir", type=Path, default=SOURCES / "capreg")
    ap.add_argument("--raw", type=Path, default=None, help="a local copy of the raw set's capri/ folder (CAPREG's DATA2)")
    ap.add_argument("--year", type=int, default=2030, choices=(2030, 2017))
    a = ap.parse_args()
    from _year_io import ypath
    OUT, OUT_M = (ypath(f"abatement/mitigation/{n}_{{SIMY}}.csv", a.year) for n in ("genetics_effects", "genetics_effects_members"))
    spec = importlib.util.spec_from_file_location("_mr", ROOT / "tools" / "lib" / "_model_regions.py")
    mr = importlib.util.module_from_spec(spec); spec.loader.exec_module(mr)
    to_c8 = mr.region_to_capri()
    # CAPRI's maximum adoption shares of the breeding options (breeding.gms l. 65-77): 0.002 for every TechGenet option
    # unless %fixGenet_eff_to_iniValues% is off (only CAPRI's agora policy files set it); l. 375-379 lower it to the max
    # calibration run's level + 2e-6 where that is smaller (costsavings_max_21730_jul15.gdx ->
    # capri_data/sources/intermediate/ghgtech/capri_costsavings_2030.parquet: genet_eff 0.001999 in every record, so 0.002 stays).
    # Written as column max_share; the model applies it with the setting fixGenetToIni (capri_mod/policy/endotech.py)
    _cs = read_source(DATA_DIR / "sources" / "intermediate" / "ghgtech" / "capri_costsavings_2030.parquet")
    _cs = _cs[(_cs.technology.str.upper() == "GENET_EFF") & (_cs.run == "max")]
    EFF_MAX = {(r.region, r.activity): float(r.level) for r in _cs.itertuples() if pd.notna(r.level)}

    t = _read_csv(ypath("abatement/mitigation/trends_milk_yield_{SIMY}.csv", 2030))     # CAPRI's trends_1730 (K253)
    Y = {(r.region, r.activity): float(r.milk_yield_kg) for r in t.itertuples()}
    top = {x: sum(Y.get((c, x), 0.0) for c in ("DK000000", "PT000000", "SE000000", "FI000000")) / 4 for x in ("DCOL", "DCOH")}
    md = _read_csv(A.parents[2] / "baselines" / "capri_greendeal_ref" / "1730" / "abatement" / "ammonia" / "capri_mann_days_2030.csv")
    L = {(r.region, r.activity): float(r.value) for r in md[md.item == "LEVL"].itertuples()}
    rce = _read_csv(A / "RCEmissions.csv")
    R = {(r.region, r.animal_mitt, r.item): r.value for r in rce.itertuples()}
    uv = read_source(DATA_DIR / "sources" / "raw" / "capri" / "capri_baseline" / "capri_uvag_store_1730.parquet")
    UV = {(r.region, r.product): float(r.uvag_2030) for r in uv.itertuples()}
    # CAPRI's costs of the options are in its money of the simulation year (the 2030 UVAG of COMI, the floors of 20 and 2
    # EUR per place, breeding.gms l. 287-289, 335-341); the model's in 2017 money: over CAPRI's inflation to 2030
    # (tools/lib/_money; KNOWN_ISSUES K108, 31 October 2026: before, 2030 money). Not changed here: genet_eff's feed cost
    # from the 2017 ration prices where CAPRI takes the simulation year's unit values (a price-year question, K108)
    import _money
    money = _money.deflator(2030)
    mann = _read_csv(DATA_DIR / "2017" / "environment" / "livestock_manure_n_coef.csv", index_col=0)
    prod = _read_csv(DATA_DIR / "2017" / "supply" / "livestock_output_by_product_coef.csv", index_col=0)
    ci = _read_csv(DATA_DIR / "2017" / "supply" / "cattle_intensity.csv")
    # the intensity pair's row (split "int": HEIL + HEIH, the fattening heifers); the file also holds the member
    # splits' rows (HEIR against HEIH, ...) since 22 October 2026
    if "split" in ci.columns:
        ci = ci[ci.split.fillna("int") == "int"]
    heif = {r.region: float(r.share_low) + float(r.share_high) for r in ci[ci.animal == "HFRS"].itertuples()}
    sys.path.insert(0, str(ROOT))
    from capri_mod.data.nested_tables import read_feed_rations
    rations = read_feed_rations(DATA_DIR / "2017" / "feed" / "feed_ration_2017.csv")
    # CAPRI's cost per animal PLACE (GHG_Mit_Cost_: v_Miti x LEVL x DAYS / 365; the floors 2 and 20 EUR of
    # breeding.gms are per place) -> per model head: x places per model head = stock factor (DAYS / 365 per CAPRI
    # level unit, the sub-activities' level-weighted mean, ammonia_tech_model.csv) / capri_level_ratio (model heads per
    # CAPRI unit), as the ammonia options' costs (K63). The proportional part is per model head already (feed cost per
    # model head; CAPRI's division by DAYS / 365 cancels against the places). Before 23 October 2026 the floors were
    # per model head (they bind for calves and fattening sheep)
    _at = _read_csv(ypath("abatement/ammonia/ammonia_tech_model_{SIMY}.csv", 2030),       # the 2030 run's (K253)
                      usecols=["region", "animal", "sub", "weight", "stock_factor"]).drop_duplicates(["region", "animal", "sub"])
    _at["ws"] = _at.weight * _at.stock_factor
    _g = _at.groupby(["region", "animal"])[["ws", "weight"]].sum()
    SF = (_g.ws / _g.weight).to_dict()
    SF_SUB = {(r.region, r.sub.partition("|")[2]): float(r.stock_factor) for r in _at.itertuples()}
    _ratio = _read_csv(DATA_DIR / "2017" / "supply" / "capri_level_ratio.csv", index_col=0)

    def per_head(floor_place, reg, an):
        """A floor per animal place in EUR per model head (None without the stock factor or the level ratio)."""
        sf = SF.get((reg, an))
        rr = float(_ratio.at[reg, an]) if reg in _ratio.index and an in _ratio.columns and pd.notna(_ratio.at[reg, an]) else None
        if sf is None or not rr or rr <= 0:
            return None
        return floor_place * float(sf) / rr
    # sheep and goats: SHGF share of SHGM + SHGF (res_17 levels)
    lev = defaultdict(dict)
    pat = re.compile(r"^'([A-Z]{2}[0-9A-Z]{6})'\.'(SHGM|SHGF)'\.'LEVL'\.'Y'\s+([-\d.Ee+]+)")
    for f in glob.glob(str(a.dump_dir / "res_17*.txt")):
        for line in open(f, errors="ignore"):
            m = pat.match(line)
            if m:
                lev[m.group(1)][m.group(2)] = float(m.group(3))

    def shgf_share(c8, ms):
        for c in (c8, ms):
            d = lev.get(c)
            if d and (d.get("SHGM", 0) + d.get("SHGF", 0)) > 0:
                return d.get("SHGF", 0.0) / (d.get("SHGM", 0.0) + d.get("SHGF", 0.0))
        return None

    def milk_gain(c8):
        num = den = y0 = 0.0
        for x in ("DCOL", "DCOH"):
            y, lv = Y.get((c8, x)), L.get((c8, x), 0.0)
            if not y or not lv:
                continue
            g = min(y * (1 - CURB.get(c8[:2], 0.0)), max(0.0, top[x] - y))
            num += lv * g; y0 += lv * y; den += lv
        return (y0 / den, num / den) if den > 0 else None

    rows, mrows = [], []
    # the members' data (genetics_effects_members.csv, the docstring): CAPRI's simulation-year MANN and CRPR_EXPT, CAPREG's
    # HERD / LEVL
    _sp = importlib.util.spec_from_file_location("blne", ROOT / "tools" / "build" / "build_lownfeed_effects.py")
    blne = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(blne)
    _mem_acts = {x for an in ("BULF", "SCOW", "CALV", "HFRS", "SHGF") for x in EFF_MEMBERS[an]}
    D30 = blne.mann_crpr_expt_2030(_mem_acts)
    from _member_heads import member_heads_per_levl_2030         # the 2030 run's member heads (K244)
    HL = member_heads_per_levl_2030(_mem_acts, a.raw)

    def first(d, keys):
        for k in keys:
            if d.get(k) is not None:
                return d[k]
        return None
    for reg in mr.model_regions():
        ms = mr.national_code(reg)
        c8 = to_c8.get(reg, ms)
        ctry = CTRY.get(reg[:2], reg[:2]) + "000000"
        # genet_yld
        mg = milk_gain(c8) or milk_gain(ms)
        mn = float(mann.at[reg, "DCOW"]) if reg in mann.index and pd.notna(mann.at[reg, "DCOW"]) else 0.0
        if mg and mn > 0:
            y, g = mg
            hd, et = R.get((ctry, "DAICOW_L", "HD"), 365.0), R.get((ctry, "DAICOW_L", "Et"), 0.0) or 0.0
            nea = 0.17 * NEM * max(0.0, 365 - hd) / 365 * (1 - et / 100)
            E = NEL_KG * y + 1.1 * NEM + nea
            uvc = UV.get((ms, "COMI"), 0.0)
            rows.append(dict(region=reg, animal="DCOW", option="genet_yld", tech_param="ghgTechMYld", elig_share=1.0,
                             d_milk_rel=g / y, d_ener_rel=NEL_KG * g / E,
                             d_crpr_rel=CRPR_KG * g / (CRPR_KG * y + CRPR_FIX),
                             d_drmn_rel=DRMN_KG * g / (DRMN_KG * y + DRMN_FIX),
                             d_drmx_rel=DRMN_KG * g / (DRMN_KG * y + DRMN_FIX),
                             d_mann_rel=N_KG_MILK * g / mn,
                             cost_floor=per_head(20.0 / money, reg, "DCOW") or 20.0 / money,
                             cost_per_unit=0.1 * g * uvc / 1000.0 / money,
                             relsubs0=0.01, relsubs1=1.2,
                             max_share=GENET_CAP))
        # genet_eff
        for an in EFF_ANIMALS:
            if reg not in mann.index or an not in mann.columns or not (float(mann.at[reg, an] or 0) > 0):
                continue
            el = 1.0
            if an == "HFRS":
                el = heif.get(reg)
            # sheep and goats: CAPRI's option applies to SHGF (fattening) only; since the split SHGF is its own
            # activity (eligible share 1); before, SHGP took SHGF's share of the herd
            if not el:
                continue
            # CAPRI's max share with the cap on: 0.002, lowered to the max run's level + 2e-6 where smaller (mean over
            # the animal's CAPRI members; regions without a record in the max run, Norway's, keep the code's 0.002)
            _mx = [EFF_MAX.get((c8, x), EFF_MAX.get((ms, x))) for x in EFF_MEMBERS[an]]
            _mx = [min(GENET_CAP, v + 2e-6) for v in _mx if v is not None]
            msh = sum(_mx) / len(_mx) if _mx else GENET_CAP
            mt = f"{an}.{MEAT[an]}"
            meat_t = float(prod.at[reg, mt]) if (reg in prod.index and mt in prod.columns and pd.notna(prod.at[reg, mt])) else 0.0
            expt = meat_t * 1000 * 0.022 / 0.54                   # kg N per head
            mN = float(mann.at[reg, an])
            rr = (rations.get(reg) or {}).get(an)
            fc = sum(float(rr["ration"][f]) * float(rr["price"][f]) for f in rr["ration"]) if rr else 0.0
            rows.append(dict(region=reg, animal=an, option="genet_eff", tech_param="ghgTechFEff", elig_share=el,
                             d_milk_rel=0.0, d_ener_rel=-1.0, d_crpr_rel=-0.5, d_drmn_rel=0.0, d_drmx_rel=0.0,
                             d_mann_rel=-0.5 * (mN + expt) / mN,
                             cost_floor=per_head(2.0 / money, reg, an) or 2.0 / money, cost_per_unit=0.05 * fc, relsubs0=0.10,
                             relsubs1=1.2, max_share=msh))
            # the activities' own rows (CAPRI's v_Miti per MAACT; an activity without CAPRI's level, manure N, places or
            # CAPREG's heads per level unit has none, so no share)
            for x in EFF_MEMBERS[an]:
                lv = first(L, [(c8, x), (ms, x)])
                mann_x = first(D30, [(c8, x, "MANN"), (ms, x, "MANN")])
                expt_x = first(D30, [(c8, x, "CRPR_EXPT"), (ms, x, "CRPR_EXPT")]) or 0.0
                sf_x = SF_SUB.get((reg, x))
                hl_x = first(HL, [(c8, x), (ms, x)])
                if not (lv and lv > 0 and mann_x and mann_x > 0 and sf_x and hl_x and hl_x > 0):
                    continue
                mx_x = first(EFF_MAX, [(c8, x), (ms, x)])
                mrows.append(dict(region=reg, animal=an, member=x, option="genet_eff", tech_param="ghgTechFEff",
                                  elig_share=1.0, d_milk_rel=0.0, d_ener_rel=-1.0, d_crpr_rel=-0.5, d_drmn_rel=0.0,
                                  d_drmx_rel=0.0, d_mann_rel=-0.5 * (mann_x + expt_x) / mann_x,
                                  cost_floor=2.0 / money * sf_x / hl_x, cost_per_unit=0.05 * fc, relsubs0=0.10,
                                  relsubs1=1.2, gamma_floor=0.2,
                                  max_share=min(GENET_CAP, mx_x + 2e-6) if mx_x is not None else GENET_CAP,
                                  levl_capri=lv, herd_per_levl=hl_x))
    out = pd.DataFrame(rows)
    # CAPRI's cost-saving drop between its ini and max calibration runs (breeding.gms l. 447-458), per model head
    # adopting and per unit of the parameter: the runs are at the 2030 reference's ghgTechFEff 0.1 (pol_input/
    # greendeal/refpol_endotech_all_sup.gms); genet_yld has no records (ghgTechMYld 0 there): empty, i.e. no drop
    from _capri_costsavings import costsaving_drop
    ds = costsaving_drop(EFF_MEMBERS, "GENET_EFF")
    out["dsav"] = [ds[(r.region, r.animal)] / RUN_FEFF if (r.option == "genet_eff" and (r.region, r.animal) in ds)
                   else float("nan") for r in out.itertuples()]
    # the members (register DEP-53's second stage): each activity's own cost-saving drop per unit of the parameter
    from _capri_costsavings import costsaving_drop_members
    memdf = pd.DataFrame(mrows)
    dsm = costsaving_drop_members(EFF_MEMBERS, "GENET_EFF", HL)
    memdf["dsav"] = [dsm[(r.region, r.animal, r.member)] / RUN_FEFF if (r.region, r.animal, r.member) in dsm
                     else float("nan") for r in memdf.itertuples()]
    # CAPRI's ini-run marginal value of the share per model head (supply.animal_option_cal "capri", register DEP-30;
    # a marginal at the share, not a drop over the run's parameter range: not over RUN_FEFF; the model's own value at
    # the base is CAPRI's within 1.1% this way, 2 December 2026)
    from _capri_costsavings import costsaving0_members
    cs0 = costsaving0_members(EFF_MEMBERS, "GENET_EFF", HL)
    memdf["costsaving0"] = [cs0.get((r.region, r.animal, r.member), float("nan")) for r in memdf.itertuples()]
    if a.year != 2030:
        memdf["costsaving0"] = float("nan")               # no ini calibration run of the base year (the docstring)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    memdf.to_csv(OUT_M, index=False)
    # the model animal's manure N change: the members' weighted by CAPRI's manure N of the activities, MANN x LEVL
    _mn = [first(D30, [(to_c8.get(r.region, mr.national_code(r.region)), r.member, "MANN"),
                       (mr.national_code(r.region), r.member, "MANN")]) for r in memdf.itertuples()]
    _w = memdf.assign(wn=memdf.levl_capri * pd.Series(_mn, index=memdf.index, dtype=float))
    _w = _w.assign(wd=_w.wn * _w.d_mann_rel).groupby(["region", "animal"])[["wd", "wn"]].sum()
    agg = (_w.wd / _w.wn).to_dict()
    ge = out.option == "genet_eff"
    old_d = out.loc[ge].set_index(["region", "animal"]).d_mann_rel
    keys = list(zip(out.region, out.animal))
    out["d_mann_rel"] = [agg.get(k, d) if g_ else d for k, d, g_ in zip(keys, out.d_mann_rel, ge)]
    new_d = out.loc[ge].set_index(["region", "animal"]).d_mann_rel
    n_own = sum(1 for k in old_d.index if k not in agg)
    out.to_csv(OUT, index=False)
    print(f"genetics_effects_members.csv: {len(memdf)} member rows of {memdf.groupby(['region', 'animal']).ngroups} "
          f"region-animals ({memdf.dsav.isna().sum()} without CAPRI's cost-saving drop); the table's genet_eff manure N "
          f"change from CAPRI's members in {len(old_d) - n_own} of {len(old_d)} region-animals (the model's own in "
          f"{n_own}), against the model's own: median {(new_d / old_d - 1).median():+.1%}, range "
          f"{(new_d / old_d - 1).min():+.1%} to {(new_d / old_d - 1).max():+.1%}")
    y = out[out.option == "genet_yld"]; e = out[out.option == "genet_eff"]
    print(f"genet_yld per unit of ghgTechMYld: {len(y)} regions; milk +{y.d_milk_rel.median():.1%} (median, max "
          f"{y.d_milk_rel.max():.1%}); at 0.2: milk +{0.2 * y.d_milk_rel.median():.1%}, cost median EUR "
          f"{(y.cost_per_unit * 0.2).clip(lower=20).median():.0f}/cow")
    print(f"genet_eff per unit of ghgTechFEff: {len(e)} region-animals; manure N {e.d_mann_rel.median():+.1%} (median); "
          f"at 0.1 cost median EUR {(e.cost_per_unit * 0.1).clip(lower=2).median():.1f}/head; eligible HFRS "
          f"{e[e.animal=='HFRS'].elig_share.median():.2f}, "
          f"SHGF {e[e.animal=='SHGF'].elig_share.median():.2f}")


if __name__ == "__main__":
    main()
