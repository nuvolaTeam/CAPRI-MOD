"""CAPRI's two-intensity cattle fattening activities, per model region: bulls BULL/BULH and fattening
heifers HEIL/HEIH (the port of CAPRI's bull and heifer splits; dairy cows DCOL/DCOH are in tools/build/build_dairy_intensity.py).

CAPRI fattens young bulls and heifers in a low- and a high-intensity activity (res_17: equal numbers at
base). They differ in fattening length (DAYS: DE94 bulls 173 vs 270 days, heifers 78 vs 223), slaughter
weight (BEEF per animal 281 vs 422 kg), daily feed needs and manure; each animal takes one young animal
(IBUL, IHEI). The model has one BULF (BULL + BULH) and one HFRS (HEIL + HEIH and the replacement heifers HEIR),
each the sum of its CAPRI activities' levels (animal_numbers.csv, CAPRI's LEVL, since the switch to CAPRI's activity
levels, 9 December 2026, step S1b; until then census heads, i.e. stalls occupied over the year, and every item below
per stall-year: the flow items x 365 / D, the daily items per day, q_z with (365 / (rho D))^2). The split is
represented by the level moved from the high to the low activity, z (1000 head of CAPRI's activity), as for the
dairy split, per unit of CAPRI's level (per animal produced, CAPRI's DATA(activity, row)):

    flow items (MANN, MANP, MANK manure N, P2O5, K2O, BEEF, the young animal IBUL/IHEI) per animal produced
    daily items (ENNE energy, CRPR protein, DRMN / DRMX dry-matter limits) per day x DAYS
    the other inputs INPO per animal produced (dinpo_rel: the Green Deal's input change on the split, K189; 0
    without data)
    CAPRI's income items TOOU, YANI, RESTI, PRME per animal produced (TOIN = FEEDS + YANI + RESTI, rep_sets.gms
    CROWS: the inputs but the feed; dtoou_rel, dyani_rel, dresti_rel, dprme_rel, signed, 0 where the model animal has
    none: the members' margin difference per level moved, without the feed; DEP-9's E3,
    capri_mod/income/split_income.py; 1 December 2026)
  d<item>_rel = (low - high) per level / the model animal's average per level (all its CAPRI activities: for HFRS
               including the replacement heifers HEIR)
  share_low, share_high   level shares of the two activities in the model animal (HFRS: < 1 together)
  q_z        curvature in z from CAPRI's own PMP terms (p_pmpQuadTechn, per CAPRI level): q_low + q_high (over
             rho^2, rho the model's level per CAPRI level, 1)

  <column>_2030  the shares, fattening lengths and d<item>_rel at CAPRI's 2030 calibration point, from CAPRI's 2030
             Green Deal baseline the model's 2030 base is taken from (res_2_1730greendeal_refdefaulta, dataOut at
             2030; tools/lib/paths.BASELINE_REF); the model uses them at the 2030 market year (9 November 2026: before, the 2017
             differences were used at the 2030 point).

Sources: CAPRI 2017 results res_17<MS>.txt; CAPRI's 2030 Green Deal baseline res_2_1730greendeal_refdefaulta
(the _2030 columns); capri_data/sources/intermediate/capreg/pmp_quad_techn.parquet. Regions take their CAPRI region
through tools/lib/_model_regions.py (splits and merges), else the national row.
Output: capri_data/2017/supply/cattle_intensity.csv (region, animal, ...)

    python tools/build/build_cattle_intensity.py [--dump-dir capri_sources/capreg]
"""
from __future__ import annotations
import argparse, glob, importlib.util, re
from collections import defaultdict
from pathlib import Path

import pandas as pd

import functools as _ft
import sys  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "lib"))  # tools/lib/paths.py
from paths import SOURCES, BASELINE_REF  # noqa: E402  (CAPRI's material outside the repository)
from _sources_io import read_source, source_records, write_source  # noqa: E402  (capri_data/sources: Parquet)
_read_csv = _ft.partial(pd.read_csv, float_precision="round_trip")   # floats to the last digit (K82)
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
#: (column suffix, terms per model region): the base year's (CAPREG), CAPRI's 2030 calibration and capri-mod's
#: recipe at 2030 (tools/build/build_intensity_q_2030.py); the model takes the suffix of its PMP source at the 2030 market
#: year (KNOWN_ISSUES K61)
Q_SOURCES = (("", DATA_DIR / "sources" / "intermediate" / "capreg" / "pmp_quad_techn.parquet"),
             ("_capri2030", DATA_DIR / "sources" / "intermediate" / "baseline_pmp" / "intensity_q_capri2030.parquet"),
             ("_recipe2030", DATA_DIR / "sources" / "intermediate" / "baseline_pmp" / "intensity_q_recipe2030.parquet"))
ITEMS = ("LEVL", "DAYS", "MANN", "MANP", "MANK", "BEEF", "IBUL", "IHEI", "ICAM", "ICAF", "YBUL", "YHEI", "YCOW",
         "ENNE", "CRPR", "DRMN", "DRMX", "INPO", "TOOU", "YANI", "RESTI", "PRME")
#: CAPRI's income items per animal but the feed (TOIN = FEEDS + YANI + RESTI, rep_sets.gms CROWS), per stall as the
#: flow items, the columns d<item>_rel (DEP-9's E3)
INCOME = ("TOOU", "YANI", "RESTI", "PRME")
ROW = re.compile(r"^'([A-Z]{2}[0-9A-Z]{6})'\.'(BULL|BULH|HEIL|HEIH|HEIR|CAMF|CAFF|CAMR|CAFR)'\.'(" + "|".join(ITEMS)
                 + r")'\.'Y'\s+(-?\d[\d.]*(?:[Ee][+\-]?\d+)?)")
#: (model animal, split, member a (+z), member b (-z), the model animal's CAPRI members, young items it buys).
#: "int": the intensity pairs (the port of CAPRI's bull and heifer splits); "rep": the replacement heifers HEIR against the high-intensity fattening
#: heifers (HEIR produces replacement cows YCOW instead of beef); "male" / "female": fattening calves (veal) against
#: raising calves (young bulls / heifers sold, YBUL / YHEI), per sex, and "sex": male against female raising calves
#: (22 October 2026: every CAPRI cattle activity with its own level; the young-animal markets per sex, as CAPRI's).
SPLITS = (("BULF", "int", "BULL", "BULH", ("BULL", "BULH"), ("IBUL",)),
          ("HFRS", "int", "HEIL", "HEIH", ("HEIL", "HEIH", "HEIR"), ("IHEI",)),
          ("HFRS", "rep", "HEIR", "HEIH", ("HEIL", "HEIH", "HEIR"), ("IHEI",)),
          ("CALV", "male", "CAMF", "CAMR", ("CAMF", "CAFF", "CAMR", "CAFR"), ("ICAM", "ICAF")),
          ("CALV", "female", "CAFF", "CAFR", ("CAMF", "CAFF", "CAMR", "CAFR"), ("ICAM", "ICAF")),
          ("CALV", "sex", "CAMR", "CAFR", ("CAMF", "CAFF", "CAMR", "CAFR"), ("ICAM", "ICAF")))
FLOW = ("MANN", "MANP", "MANK", "BEEF", "YOUNG")
#: CAPRI's 2030 reference the model's 2030 base comes from (capri_data/scenarios/capri_ref_2030)
REF_2030 = BASELINE_REF
ACTS = ("BULL", "BULH", "HEIL", "HEIH", "HEIR", "CAMF", "CAFF", "CAMR", "CAFR")
DAILY = ("ENNE", "CRPR", "DRMN", "DRMX")
#: the model's young-animal goods (tools/build/build_young_animals.py): CAPRI items produced / used per animal
GOODS_PROD = {"young_m": ("YBUL",), "young_f": ("YHEI",), "cows": ("YCOW",)}
GOODS_USE = {"calves_m": ("ICAM",), "calves_f": ("ICAF",), "young_m": ("IBUL",), "young_f": ("IHEI",)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dump-dir", type=Path, default=SOURCES / "capreg")
    ap.add_argument("--ref-2030", type=Path, default=REF_2030)
    a = ap.parse_args()
    spec_ = importlib.util.spec_from_file_location("_bdi", ROOT / "tools" / "build" / "build_dairy_intensity.py")
    bdi = importlib.util.module_from_spec(spec_); spec_.loader.exec_module(bdi)
    v30 = bdi.read_2030(a.ref_2030, ACTS, ITEMS)
    v = defaultdict(dict)
    for f in glob.glob(str(a.dump_dir / "res_17*.txt")):
        for line in open(f, errors="ignore"):
            m = ROW.match(line)
            if m:
                v[m.group(1)][(m.group(2), m.group(3))] = float(m.group(4))
    spec = importlib.util.spec_from_file_location("_mr", ROOT / "tools" / "lib" / "_model_regions.py")
    mr = importlib.util.module_from_spec(spec); spec.loader.exec_module(mr)
    to_c8 = mr.region_to_capri()
    import sys
    sys.path.insert(0, str(ROOT))
    from capri_mod.data.loaders import load_regional_animal_numbers  # the one table needed (load_all_data read every model input, a dependency cycle in the data pipeline; 29 Oct 2026)
    herds = load_regional_animal_numbers(str(DATA_DIR))
    Q = {sfx: read_source(f).pivot_table(index="model_region", columns="activity", values="value")
         for sfx, f in Q_SOURCES if f.exists()}

    def stall(d, act, young):
        """The CAPRI activity's items per unit of its level (per animal produced: CAPRI's DATA(activity, row); the
        daily items x DAYS), its level "stalls" (the name kept: the weights of the averages and shares) and days.
        Until the switch to CAPRI's activity levels (9 December 2026, step S1b) per stall-year: the flow items x
        365 / DAYS, the daily items per day, the weights LEVL x DAYS / 365."""
        L, D = d.get((act, "LEVL"), 0.0), d.get((act, "DAYS"), 0.0)
        if L <= 0 or D <= 0:
            return None
        rec = {"stalls": L, "days": D}
        for it in ("MANN", "MANP", "MANK", "BEEF", "INPO") + INCOME:
            rec[it] = d.get((act, it), 0.0)
        rec["YOUNG"] = sum(d.get((act, y), 0.0) for y in young) / 1000.0     # young animals per animal produced
        for g, its in GOODS_PROD.items():
            rec["P_" + g] = sum(d.get((act, y), 0.0) for y in its) / 1000.0
        for g, its in GOODS_USE.items():
            rec["U_" + g] = sum(d.get((act, y), 0.0) for y in its) / 1000.0
        for it in DAILY:
            rec[it] = abs(d.get((act, it), 0.0)) * D                          # per animal produced: per day x days
        return rec

    rows = []
    for reg in herds.index:
        for animal, split, lo, hi, members, young in SPLITS:
            H = float(herds.at[reg, animal]) if animal in herds.columns else 0.0
            if not H > 0:
                continue
            src = None
            for c in (to_c8.get(reg), mr.national_code(reg)):
                if c and c in v and stall(v[c], lo, young) and stall(v[c], hi, young):
                    src = c
                    break
            if src is None:
                continue
            d = v[src]
            recs = {x: stall(d, x, young) for x in members}
            recs = {x: r for x, r in recs.items() if r}
            S = sum(r["stalls"] for r in recs.values())
            extra = tuple("P_" + g for g in GOODS_PROD) + tuple("U_" + g for g in GOODS_USE) + ("INPO",) + INCOME
            avg = {it: sum(r[it] * r["stalls"] for r in recs.values()) / S for it in FLOW + DAILY + extra}
            rec = {"region": reg, "animal": animal, "capri_region": src,
                   "share_low": recs[lo]["stalls"] / S, "share_high": recs[hi]["stalls"] / S,
                   "days_low": recs[lo]["days"], "days_high": recs[hi]["days"]}
            ok = True
            for it in FLOW + DAILY:
                if avg[it] <= 0:
                    ok = False
                    break
                rec[f"d{it.lower()}_rel"] = (recs[lo][it] - recs[hi][it]) / avg[it]
            if not ok:
                continue
            # the other inputs per stall (INPO), whose Green Deal change (one percentage per region on every
            # activity's coefficient, pol_input/greendeal/conventional_io.gms; capmod/define_inputs.gms l. 70-73)
            # differs between the members by their base difference (K189's per-head terms); 0 without data
            rec["dinpo_rel"] = (recs[lo]["INPO"] - recs[hi]["INPO"]) / avg["INPO"] if avg["INPO"] > 0 else 0.0
            # CAPRI's income items per stall (DEP-9's E3), signed: 0 where the model animal has none
            for it in INCOME:
                rec[f"d{it.lower()}_rel"] = (recs[lo][it] - recs[hi][it]) / avg[it] if avg[it] > 0 else 0.0
            rho = H / S                                             # the model's level per CAPRI level (1)
            for sfx, q in Q.items():
                ql = q.at[reg, lo] if reg in q.index and lo in q.columns else float("nan")
                qh = q.at[reg, hi] if reg in q.index and hi in q.columns else float("nan")
                # CAPRI's terms on its levels; z moves levels (one unit of z one unit of each activity's level)
                rec["q_z" + sfx] = ql / rho ** 2 + qh / rho ** 2
                rec["q_source" + sfx] = ("CAPRI p_pmpQuadTechn" if sfx != "_recipe2030"
                                         else "capri-mod recipe p_pmpQuadTechn")
                # the shared member's own curvature: the cross term between two splits of the animal that move
                # stalls out of the same member (HFRS int and rep both out of HEIH)
                rec["q_b" + sfx] = qh / rho ** 2
                if sfx == "":
                    rec["heads"] = H
            rec.update({"split": split, "member_low": lo, "member_high": hi})
            # CAPRI's 2030 point: the same terms from the 2030 reference (the region's own CAPRI unit, else its
            # member state's)
            src30 = next((c for c in (to_c8.get(reg), mr.national_code(reg))
                          if c and c in v30 and stall(v30[c], lo, young) and stall(v30[c], hi, young)), None)
            if src30 is not None:
                r30 = {x: stall(v30[src30], x, young) for x in members}
                r30 = {x: r for x, r in r30.items() if r}
                S30 = sum(r["stalls"] for r in r30.values())
                a30 = {it: sum(r[it] * r["stalls"] for r in r30.values()) / S30 for it in FLOW + DAILY + extra}
                if all(a30[it] > 0 for it in FLOW + DAILY):
                    rec.update({"share_low_2030": r30[lo]["stalls"] / S30, "share_high_2030": r30[hi]["stalls"] / S30,
                                "days_low_2030": r30[lo]["days"], "days_high_2030": r30[hi]["days"]})
                    for it in FLOW + DAILY:
                        rec[f"d{it.lower()}_rel_2030"] = (r30[lo][it] - r30[hi][it]) / a30[it]
                    rec["dinpo_rel_2030"] = ((r30[lo]["INPO"] - r30[hi]["INPO"]) / a30["INPO"]
                                             if a30["INPO"] > 0 else 0.0)
                    for it in INCOME:
                        rec[f"d{it.lower()}_rel_2030"] = ((r30[lo][it] - r30[hi][it]) / a30[it]
                                                          if a30[it] > 0 else 0.0)
                    for g in GOODS_PROD:
                        k = "P_" + g
                        rec[f"dprod_{g}_rel_2030"] = (r30[lo][k] - r30[hi][k]) / a30[k] if a30[k] > 0 else 0.0
                    for g in GOODS_USE:
                        k = "U_" + g
                        rec[f"duse_{g}_rel_2030"] = (r30[lo][k] - r30[hi][k]) / a30[k] if a30[k] > 0 else 0.0
            for g in GOODS_PROD:
                k = "P_" + g
                rec[f"dprod_{g}_rel"] = (recs[lo][k] - recs[hi][k]) / avg[k] if avg[k] > 0 else 0.0
            for g in GOODS_USE:
                k = "U_" + g
                rec[f"duse_{g}_rel"] = (recs[lo][k] - recs[hi][k]) / avg[k] if avg[k] > 0 else 0.0
            rows.append(rec)
    out = pd.DataFrame(rows)
    # regions without CAPRI's own PMP terms: the country's median of q_z x heads over the region's
    # heads (REGISTERED fallback, as for the dairy and grassland splits)
    out["ms"] = [mr.national_code(r)[:2] for r in out["region"]]
    for sfx in Q:
        for animal, split, *_ in SPLITS:
            sel = (out["animal"] == animal) & (out["split"] == split)
            qz, qb = "q_z" + sfx, "q_b" + sfx
            own = sel & (out[qz] > 0) & (out[qb] > 0)
            k = (out.loc[sel, qz] * out.loc[sel, "heads"])
            med_ms = k.groupby(out.loc[sel, "ms"]).median()
            # the EU medians over the units they were taken over before CAPRI's other 29 were listed (FALLBACK_UNITS)
            fb = out["region"].isin(mr.FALLBACK_UNITS)
            med_eu = float(k[fb.loc[k.index]].median())
            # the giving-up activity's part of q_z, from the regions with their own terms (country, else EU median)
            fr = (out.loc[own, qb] / out.loc[own, qz])
            fr_ms = fr.groupby(out.loc[own, "ms"]).median()
            fr_fb = fr[fb.loc[fr.index]]
            fr_eu = float(fr_fb.median()) if len(fr_fb) else 0.5
            for i in out.index[sel & ~((out[qz] > 0) & (out[qb] > 0))]:
                km = med_ms.get(out.at[i, "ms"])
                km = med_eu if km is None or km != km else km
                f_ = fr_ms.get(out.at[i, "ms"])
                f_ = fr_eu if f_ is None or f_ != f_ else f_
                out.at[i, qz] = km / out.at[i, "heads"]
                out.at[i, qb] = f_ * out.at[i, qz]
                out.at[i, "q_source" + sfx] = "country median of q x heads (REGISTERED fallback)"
    out = out.drop(columns=["ms"])
    # the base year's columns first, as before the 2030 columns were added
    base_cols = ["region", "animal", "capri_region", "share_low", "share_high", "days_low", "days_high"] + \
        [f"d{it.lower()}_rel" for it in FLOW + DAILY if it not in ("MANP", "MANK")] + ["q_z", "q_source", "heads"]
    # then the columns added before 9 November 2026, then manure P2O5 and K2O, then CAPRI's 2030 point
    new = ["dmanp_rel", "dmank_rel", "dinpo_rel"] + [c for c in out.columns if c.endswith("_2030") and not c.endswith(("_capri2030",
                                                                                                         "_recipe2030"))]
    first = base_cols + [c for c in out.columns if c not in base_cols and c not in new
                         and not (c.endswith("_capri2030") or c.endswith("_recipe2030"))]
    # and CAPRI's income items (DEP-9's E3, 1 December 2026) last
    inc = [f"d{it.lower()}_rel{x_}" for it in INCOME for x_ in ("", "_2030")]
    new = [c for c in new if c not in inc] + inc
    first = [c for c in first if c not in inc]
    out = out[first + [c for c in out.columns if c not in first and c not in new] + new]
    dest = DATA_DIR / "2017" / "supply" / "cattle_intensity.csv"
    out.to_csv(dest, index=False)
    for animal, split, *_ in SPLITS:
        s = out[(out["animal"] == animal) & (out["split"] == split)]
        print(f"{animal} {split}: {len(s)} regions ({int((s.q_source == 'CAPRI p_pmpQuadTechn').sum())} own PMP terms); "
              f"low share median {s.share_low.median():.2f}; per stall low-high/avg median: beef {s.dbeef_rel.median():+.2f}, "
              f"manure N {s.dmann_rel.median():+.2f}, young {s.dyoung_rel.median():+.2f}, energy {s.denne_rel.median():+.2f}")
    print(f"wrote {dest.name}")


if __name__ == "__main__":
    main()
