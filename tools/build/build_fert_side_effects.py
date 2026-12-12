"""CAPRI's emission side effects of nitrification inhibitors on mineral fertiliser, per model region.

CAPRI's literature review (dat/scen/ghgtech/LitRevFertTech.gdx, p_litRevFertTechs, from
prep_data_LitRev.gms) gives, per region, the relative change in emissions of a hectare fertilised
with the option against one without it: nitrification inhibitors on mineral N cut N2O by about 19%
and NOx by 19%, and raise NH3 by about 12% (negative value = increase). envind/ghgMiti.gms
(l. 552-555) turns this into the option's change of the emission factor per kg of N, since the
option's N saving (othImpact NMIN) is counted apart:

    EF(option) / EF(NOC) = (1 - lit) x (1 + NMIN)

NOx (NOXSYN) of mineral N is carried since 14 November 2026, from the full dump: the model keeps no NOx account, but
CAPRI's mineral N losses (GASTOTNETF_, supply_model.gms l. 3368-3394) include the NOx lost, so the option's NOx effect
changes how much of the N bought reaches the crops (NUTNED_, l. 1143; capri_mod/supply/capri_regional_nlp.py). Nitrate leaching and runoff effects: capmod has
endoLeach on (capmod/set_global_variables.gms l. 55), so CAPRI keeps them (ghgMiti.gms l. 568-573 zeroes them only
with endoLeach off): NITR_INH on mineral N NO3SLEA and NO3SRUN (system Mineral), NITR_INH_MAN NO3MLEA and NO3MRUN,
weighted as ghgMiti.gms l. 557-565 does: liquid and solid entries by CAPRI's liquid share (n_cascade_factors tsl,
national as p_Nemidat TypeShare), animals by manure N x level of the base year, data(rs, maact, "mann" | "levl", "bas")
(CAPREG's 2017 results, capri_mann_days_2017.csv; CAPRI's 2030 run's until 5 December 2026, KNOWN_ISSUES K261), over the
animals of the CAPRI region (srnuts2), else of the member state. The file is of no year: CAPRI weights by the base
year's animals whatever the simulation year. The leaching share (LEACHN_) and the runoff of
mineral N (RUNTOTNETF_) and of manure (RUNSURFN_) use the option's change of the factor 1 - (1 - lit) x (1 + NMIN)
(1 + NMAN for manure), computed where NMIN is known (capri_mod/supply/n_leaching.py). 
The options on applied manure (target N2OMAN): the nitrification inhibitor (technology NITR_INH_MAN here) and,
since 30 November 2026, CAPRI's fertiliser timing on manure (FERTTIME_MAN here; envind/ghgMiti.gms l. 126-141). CAPRI's
entries per animal and manure system (N2OAPP, NOXAPP, NH3APP, NO3MRUN, NO3MLEA) enter ghgMiti.gms l. 557-565 weighted
by the animals' manure N and their liquid/solid shares (man_weighted); the value written is the weighted literature
effect, before CAPRI's NMAN term (the model takes othImpact = 1 - (1 - lit)(1 + NMAN) where it knows NMAN,
n_leaching.fert_effect). Until 30 November 2026 the inhibitor's N2OAPP and NH3APP were the plain means over the
animals and systems (NH3APP is the same for every animal and system, so only N2OAPP moves) and NOXAPP was not
carried.

Source: capri_data/sources/raw/capri/dat/scen/ghgtech/LitRevFertTech_p_litRevFertTechs.parquet (the records used, from the
gdxdump of the installation's LitRevFertTech.gdx; the full dump is LitRevFertTech_p_litRevFertTechs_all.parquet beside
it, converted from the gdxdump text by tools/build/convert_sources.py; the NO3 records are read from the full
dump into LitRevFertTech_p_litRevFertTechs_no3.parquet). Model regions take their CAPRI region, else the national entry,
else (multi-region countries whose model region has no CAPRI counterpart: city states, recent NUTS
splits, Norway) the median over the country's CAPRI regions (REGISTERED; the values vary little
within a country).
Output: capri_data/2017/abatement/fert_side_effects.csv (region, technology, item, value)

    python tools/build/build_fert_side_effects.py
"""
from __future__ import annotations
import sys
import importlib.util, json
from pathlib import Path

import pandas as pd

import functools as _ft
import sys as _sys_nc  # noqa: E402
_sys_nc.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2] / "tools" / "lib"))
from _model_regions import national_code as _national_code  # noqa: E402  (TUR for Turkey's units, 4 November 2026)
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
ITEMS = ("N2OSYN", "NH3SYN")
NOX_MIN = ("NOXSYN",)
MAN_ITEMS = ("NH3APP", "N2OAPP")
NO3_MIN = ("NO3SLEA", "NO3SRUN")
NO3_MAN = ("NO3MLEA", "NO3MRUN")
#: the options on applied manure: CAPRI's technology -> the model's (target N2OMAN), and their items (mitiman)
MAN_TECHS = {"NITR_INH": "NITR_INH_MAN", "FERTTIME": "FERTTIME_MAN"}
MAN_NOX = ("NOXAPP",)
RAW = DATA_DIR / "sources" / "raw" / "capri" / "dat" / "scen" / "ghgtech"
INTER = DATA_DIR / "sources" / "intermediate" / "ghgtech"


def no3_records():
    """The NO3 records of NITR_INH from the full dump (LitRevFertTech_p_litRevFertTechs_all.parquet, the gdxdump converted
    by tools/build/convert_sources.py) -> LitRevFertTech_p_litRevFertTechs_no3.parquet (region, technology,
    activity, system, item, value)."""
    out = INTER / "LitRevFertTech_p_litRevFertTechs_no3.parquet"
    full = read_source(RAW / "LitRevFertTech_p_litRevFertTechs_all.parquet", dtype=str, keep_default_na=False)
    full = full[(full["technology"] == "NITR_INH") & full["item"].str.fullmatch(r"NO3[A-Z]+")]
    write_source(full.astype({"value": float}), out, index=False)
    return read_source(out)


def no3_weighted():
    """(region, technology, item) -> value: NITR_INH's NO3 effects on mineral N as given (system Mineral)."""
    raw = no3_records()
    out = {}
    mn = raw[(raw["system"].str.lower() == "mineral") & raw["item"].isin(NO3_MIN)]
    for r in mn.itertuples():
        out[(r.region, "NITR_INH", r.item)] = float(r.value)
    return out


def man_weighted():
    r"""(region, model technology, item) -> the weighted literature effect of the options on applied manure
    (NITR_INH_MAN, FERTTIME_MAN) on N2OAPP, NOXAPP, NH3APP, NO3MRUN and NO3MLEA, as CAPRI weights it: the liquid and
    solid entries by the liquid share (n_cascade_factors tsl, national as p_Nemidat TypeShare) and the animals by
    manure N x level of the base year (capri_mann_days_2017.csv, CAPREG's 2017 LEVL and MANN: CAPRI's "bas"), over the
    animals of the CAPRI region (srnuts2), else of the member state.

    CAPRI's GAMS (envind/ghgMiti.gms l. 557-565):

        p_ghgMiti(rs,"cropMiti",allTechFert,"othImpact",mitiman)
            $ (p_ghgMiti(rs,"CropMiti","NOC","N2OMAN","QEmitt") and p_ghgMiti(rs,"CropMiti",allTechFert,"N2OMAN","QEmitt")
            and sum(maact, data(rs,maact,"mann","bas") * data(rs,maact,"levl","bas"))
            and sum(maact,p_litRevFertTechs(rs,allTechFert,maact,"solid",mitiman)))
            =    [(1-sum((nuts0,maact) $ map_rr(nuts0,rs),(p_litRevFertTechs(rs,allTechFert,maact,"liquid",mitiman) * p_Nemidat(nuts0,maact,"N","TypeShare","Liquid")
                   + p_litRevFertTechs(rs,allTechFert,maact,"solid",mitiman)*p_Nemidat(nuts0,maact,"N","TypeShare","solid"))
                    * data(rs,maact,"mann","bas") * data(rs,maact,"levl","bas"))
                   / sum(maact, data(rs,maact,"mann","bas") * data(rs,maact,"levl","bas")))
                 * (p_ghgMiti(rs,"cropMiti",allTechFert,"othImpact","NMAN")+1) -1] *(-1);

    In this project's notation: X = sum_a (lit_liq,a TS_liq,a + lit_sol,a TS_sol,a) w_a / sum_a w_a; CAPRI's othImpact
    = [(1 - X)(1 + NMAN) - 1](-1), here written as X (the model applies the NMAN term, n_leaching.fert_effect;
    FERTTIME_MAN's NMAN is 0, so its othImpact is X). Departures from CAPRI: none since 5 December 2026 (KNOWN_ISSUES
    K261: until then the weights w_a were MANN x LEVL of CAPRI's 2030 run, "Y", where CAPRI's are of the base year,
    "bas"; against CAPRI's reference gdx, 234 regions, NH3APP and NO3MRUN were equal, N2OAPP and NOXAPP a median 0.0009
    apart, at most 0.034, NO3MLEA at most 0.011)."""
    full = read_source(RAW / "LitRevFertTech_p_litRevFertTechs_all.parquet", dtype=str, keep_default_na=False)
    items = MAN_ITEMS + MAN_NOX + NO3_MAN
    mm = full[full["technology"].isin(sorted(MAN_TECHS)) & full["system"].isin(["LIQUID", "SOLID"])
              & full["item"].isin(items)].astype({"value": float})
    from _year_io import ypath
    A = DATA_DIR / "2017" / "abatement" / "ammonia"
    fac = _read_csv(ypath("abatement/ammonia/n_cascade_factors_{SIMY}.csv", 2017))      # tsl: of no year (K253, K261)
    tsl = {(r.region[:2], r.activity): float(r.value) for r in fac[fac.factor == "tsl"].itertuples()
           if r.region.endswith("000000")}
    md = _read_csv(ypath("abatement/ammonia/capri_mann_days_{SIMY}.csv", 2017))         # CAPRI's "bas" (K261)
    md = md[md["item"].isin(["LEVL", "MANN"])].pivot_table(index=["region", "activity"], columns="item",
                                                           values="value", aggfunc="first").fillna(0.0)
    w = (md["LEVL"] * md["MANN"]).to_dict()
    out = {}
    for tech, mtech in sorted(MAN_TECHS.items()):
        mt = mm[mm["technology"] == tech]
        lit = {(r.region, r.activity, r.system, r.item): float(r.value) for r in mt.itertuples()}
        for reg in sorted({k[0] for k in lit}):
            for it in items:
                # sorted: the weighted sum's order fixed (a set's order follows the process's string hashing, which
                # moved the mean's last digit between runs)
                acts = sorted({k[1] for k in lit if k[0] == reg and k[3] == it})
                if not acts:
                    continue
                src = reg if any((reg, a) in w for a in acts) else _national_code(reg)
                num = den = 0.0
                for a in acts:
                    wa = float(w.get((src, a), 0.0))
                    if wa <= 0:
                        continue
                    L = tsl.get((reg[:2], a), 0.0)
                    num += (lit.get((reg, a, "LIQUID", it), 0.0) * L + lit.get((reg, a, "SOLID", it), 0.0) * (1 - L)) * wa
                    den += wa
                if den > 0:
                    out[(reg, mtech, it)] = num / den
    return out


def main():
    spec = importlib.util.spec_from_file_location("_mr", ROOT / "tools" / "lib" / "_model_regions.py")
    mr = importlib.util.module_from_spec(spec); spec.loader.exec_module(mr)
    raw = read_source(DATA_DIR / "sources" / "raw" / "capri" / "dat" / "scen" / "ghgtech" / "LitRevFertTech_p_litRevFertTechs.parquet")
    m = raw[(raw["system"] == "Mineral") & raw["item"].isin(ITEMS)][["region", "technology", "item", "value"]]
    mm = pd.DataFrame([(r, t_, i, v) for (r, t_, i), v in man_weighted().items()],
                      columns=["region", "technology", "item", "value"])
    no3 = pd.DataFrame([(r, t_, i, v) for (r, t_, i), v in no3_weighted().items()],
                       columns=["region", "technology", "item", "value"])
    # the NOx records of the mineral-N options, from the full dump (the records file holds N2OSYN and NH3SYN only)
    full = read_source(RAW / "LitRevFertTech_p_litRevFertTechs_all.parquet", dtype=str, keep_default_na=False)
    nox = full[(full["system"] == "Mineral") & full["item"].isin(NOX_MIN)
               & full["technology"].isin(sorted(set(m["technology"])))][["region", "technology", "item", "value"]]
    nox = nox.astype({"value": float})
    d = pd.concat([m, mm[["region", "technology", "item", "value"]], no3, nox], ignore_index=True)
    KEYS = ([(t, i) for t in sorted(set(m["technology"])) for i in ITEMS]
            + [(mt, i) for mt in sorted(MAN_TECHS.values()) for i in MAN_ITEMS]
            + [("NITR_INH", i) for i in NO3_MIN] + [(mt, i) for mt in sorted(MAN_TECHS.values()) for i in NO3_MAN])
    # optional items: written where the chosen source has them (Norway's entries have no NOx record)
    OPT = ([(t, i) for t in sorted(set(m["technology"])) for i in NOX_MIN]
           + [(mt, i) for mt in sorted(MAN_TECHS.values()) for i in MAN_NOX])
    val = {(r.region, r.technology, r.item): float(r.value) for r in d.itertuples()}
    import importlib.util as _ilu_
    _sp_ = _ilu_.spec_from_file_location("_mr_", ROOT / "tools" / "lib" / "_model_regions.py")
    _mr_ = _ilu_.module_from_spec(_sp_); _sp_.loader.exec_module(_mr_)
    to_c8 = _mr_.region_to_capri()          # correspondence + NUTS splits and merges (tools/lib/_model_regions.py)
    med = d.assign(ms=d["region"].str[:2]).groupby(["ms", "technology", "item"])["value"].median().to_dict()
    rows, n_reg, n_nat, n_med = [], 0, 0, 0
    for reg in mr.model_regions():
        for src, kind in ((to_c8.get(reg), "regional"), (mr.national_code(reg), "national")):
            if src and all((src, t, i) in val for t, i in KEYS):
                for t, i in KEYS + OPT:
                    if (src, t, i) in val:
                        rows.append((reg, t, i, val[(src, t, i)], src))
                n_reg += kind == "regional"; n_nat += kind == "national"
                break
        else:
            ms = mr.national_code(reg)[:2]
            if all((ms, t, i) in med for t, i in KEYS):
                for t, i in KEYS + OPT:
                    if (ms, t, i) in med:
                        rows.append((reg, t, i, med[(ms, t, i)], ms + " median"))
                n_med += 1
    out = pd.DataFrame(rows, columns=["region", "technology", "item", "value", "capri_region"])
    dest = DATA_DIR / "2017" / "abatement" / "fert_side_effects.csv"
    out.to_csv(dest, index=False)
    print(f"wrote {dest.name}: {out.region.nunique()} regions ({n_reg} regional, {n_nat} national entries, {n_med} country medians); "
          + ", ".join(f"{i} median {out[out.item == i].value.median():+.3f}" for i in ITEMS + NOX_MIN + MAN_ITEMS + MAN_NOX + NO3_MIN + NO3_MAN))


if __name__ == "__main__":
    main()
