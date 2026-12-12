"""Crop yields, producer prices, input costs and CAP premiums for every model region from CAPRI's 2017 results
(the removal of synthetic data: synthetic data removed, docs/dev/SYNTHETIC_DATA_AUDIT.md A1-A3, A5).

What was wrong. tools/build/build_capri_base.py rebuilt areas and herds from all 27 dumps but its per-hectare pass took only
the FIRST CAPRI activity of each model crop and skipped wine costs and the textile crops; premiums were never rebuilt
at all. So:
  - CAP premiums came from a 192-region extraction (capreg_cap_premium.parquet, CAPRI codes); the other 56 regions, and
    fodder, set-aside, wine and fibre everywhere (codes OFAR, SETA/FALL, TWIN, TEXT never matched), fell back to
    cap_payments.csv's BPS - the loader's random generator written to disk (1,957 region x crop cells);
  - wine and fibre costs were template fills (wine 1,313 EUR/ha against CAPRI's 4,500-8,000); fibre yields a
    lognormal draw (1.5 t/ha against CAPRI's 3.8); wine prices of 36 regions national fills.

Now, per model region (the region map of build_capri_base: renames, merges, splits, Ireland, Norway) and model crop
(build_capri_base.CROP_MAP), over the CAPRI activities a summed into the crop,
with the region's source weights w:
    area      A = sum w LEVL_a
    yield     sum w LEVL_a YILD_a / A                              (t/ha: YILD / 1000)
    price     sum w LEVL_a YILD_a MPRI_a / sum w LEVL_a YILD_a     (revenue / production, EUR/t)
    cost      sum w LEVL_a TOIN_a / A                              (EUR/ha)
    premium   sum w LEVL_a PRME_a / A                              (EUR/ha)
A crop the region does not grow (A = 0) takes its member state's CAPRI values (the national row), so a crop that
enters later has CAPRI's own numbers, not a template. Grass keeps its own yield and price (build_capri_base: dry
matter and MREV-based price; CAPRI's grass price is a dummy of 1,000 EUR/t).

Outputs (this builder is the one writer of the three tables, 29 October 2026):
  capri_data/2017/supply/yields.csv, variable_costs.csv: the crop columns as above; the animal yields from
      build_animal_yields.build(); the animal costs of DCOW, BULF (CAPRI's BULL), PIGF, OANI from build_capri_base.intensive_values
      (TOIN) and of SHGM, SHGF from tools/lib/_sheep_goat.costs
  capri_data/2017/supply/crop_premium.csv               (new: region x model crop, EUR/ha)
  capri_data/sources/intermediate/capreg/capreg_producer_prices.parquet  CAPRI's extract (capreg_producer_prices_extract.parquet) with
      the model-coded crop columns written for all regions and the four animal columns from intensive_values (MPRI)
  capri_data/2017/policy/cap_payments.csv               (the payment engine's per-region rates: BPS = CAPRI's
      premiums per ha of UAA, UAAR PRME; ANC, AES, ORGANIC, COUPLED = 0 - CAPRI's results carry no split by
      instrument. The file held the loader's random draw.)

    python tools/build/build_crop_economics_2017.py [dump dir, default capri_sources/capreg]
"""
from __future__ import annotations
import sys
from collections import defaultdict
from pathlib import Path

import pandas as pd

import functools as _ft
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
sys.path[:0] = [str(ROOT / "tools" / _d) for _d in ("lib", "build", "run", "check")]
import build_capri_base as B  # noqa: E402
import build_animal_yields as AY  # noqa: E402
import _sheep_goat as SG  # noqa: E402
sys.path.insert(0, str(ROOT))
from capri_mod.data import definitions as D  # noqa: E402

#: CAPRI's regional producer prices as extracted (tools/build/extract_all_from_data2.py), CAPRI's codes
PRICES_EXTRACT = DATA_DIR / "sources" / "intermediate" / "capreg" / "capreg_producer_prices_extract.parquet"

ITEMS = ("LEVL", "YILD", "TOIN", "MPRI", "PRME", "MREV", "GRAS")
#: CAPRI's grassland activities (the GRAS item is their grass output); the model's own since 7 November 2026
GRASS = ("GRAE", "GRAI")
GRASS_DM = DATA_DIR / "2017" / "supply" / "grass_dm_content.csv"
PREMIUM = DATA_DIR / "2017" / "supply" / "crop_premium.csv"
PAYMENTS = DATA_DIR / "2017" / "policy" / "cap_payments.csv"


def read(dump_dir: Path) -> dict:
    out: dict = defaultdict(lambda: defaultdict(dict))
    for path in sorted(dump_dir.glob("res_17*.txt")):
        for line in open(path, errors="ignore"):
            m = B._ROW.match(line)
            if m and m.group(3) in ITEMS:
                out[m.group(1)][m.group(3)][m.group(2)] = B._num(m.group(4))
    return out


def crop_codes():
    m = {c: tuple(a) for c, a in B.CROP_MAP.items()}
    return m


def values(capri, sources, codes):
    """(area, yield t/ha, price EUR/t, cost EUR/ha, premium EUR/ha) over the sources, or None without area."""
    A = Q = V = C = P = 0.0
    for c, w in sources:
        it = capri.get(c, {})
        for a in codes:
            lv = w * it.get("LEVL", {}).get(a, 0.0)
            if lv <= 0:
                continue
            y = it.get("YILD", {}).get(a, 0.0)
            A += lv
            Q += lv * y
            V += lv * y * it.get("MPRI", {}).get(a, 0.0)
            C += lv * it.get("TOIN", {}).get(a, 0.0)
            P += lv * it.get("PRME", {}).get(a, 0.0)
    if A <= 0:
        return None
    return A, Q / A / 1000.0, (V / Q if Q > 0 else 0.0), C / A, P / A


def national(reg):
    return MS_CODE.get(reg[:2], reg[:2]) + "000000"


def main(dump_dir: Path):
    capri = read(dump_dir)
    areas = _read_csv(B.AREAS, index_col=0)
    regs = list(areas.index)
    spec = B.build_spec(capri, regs)
    # the three tables built here from scratch, their one writer (29 October 2026): no cell survives from an earlier
    # file. Columns: the model's crops and animals in definitions' order; prices: CAPRI's extract with the model's
    # columns, the four animal columns first from build_capri_base.intensive_values (its rule, unchanged), then the
    # crops below
    # (NECR has no data in CAPREG's base year, its level and output are the simulation year's: necr_2030.csv; KNOWN_ISSUES
    # K138; the schema's unit rules of these tables leave it out the same way, 10_supply_2017.sql)
    cols = [c for c in D.CROPS if c != "NECR"] + list(D.ANIMALS)
    yields = pd.DataFrame(index=pd.Index(regs, name="region"), columns=cols, dtype=float)
    costs = pd.DataFrame(index=pd.Index(regs, name="region"), columns=cols, dtype=float)
    ext = read_source(PRICES_EXTRACT, index_col=0)
    prices = ext.reindex(regs).astype(float)
    prices.index.name = ext.index.name
    price_cols = [c for c in prices.columns if c in B.CROP_MAP or c in B.COST_ANIMALS]
    for reg in regs:
        src = spec.get(reg, ())
        for col, v in B.intensive_values(capri, src, "TOIN", B.COST_ANIMALS).items():
            costs.at[reg, B.COST_COLUMN[col]] = v
        for col, v in B.intensive_values(capri, src, "MPRI", price_cols).items():
            prices.at[reg, col] = v
    wide, _ = AY.build()
    for c in D.ANIMALS:
        yields[c] = wide[c].reindex(regs).fillna(0.0) if c in wide.columns else 0.0
    sg = SG.costs(dump_dir, regs)
    for c in SG.ACTS:
        costs[c] = sg[c].reindex(regs)
    cmap = crop_codes()
    crops = [c for c in cmap if (c in yields.columns or c in costs.columns) and c != "NECR"]
    prem = pd.DataFrame(0.0, index=areas.index, columns=crops)
    n_reg = n_nat = 0
    for reg in areas.index:
        src = spec.get(reg, ())
        nat = ((national(reg), 1.0),)
        for col in crops:
            codes = cmap[col]
            v = values(capri, src, codes) if src else None
            if v is None:
                v = values(capri, nat, codes)
                n_nat += v is not None
            else:
                n_reg += 1
            if v is None:
                # CAPRI has the crop nowhere in the member state: no yield and no cost (0, as the file had for rice
                # outside the rice countries). Until 27 October 2026 such cells kept whatever the file held, in places
                # values of the synthetic template removed in the removal of synthetic data (citrus yield 24.2 t/ha in DE11)
                if col not in GRASS and col in yields.columns:
                    yields.at[reg, col] = 0.0
                if col in costs.columns:
                    costs.at[reg, col] = 0.0
                continue
            _, y, p, cst, pr = v
            if col not in GRASS:
                if col in yields.columns:
                    yields.at[reg, col] = y
                if p > 0:
                    prices.at[reg, col] = p
            if col in costs.columns:
                costs.at[reg, col] = cst
            prem.at[reg, col] = pr
    pay = pd.DataFrame(0.0, index=areas.index, columns=["BPS", "ANC", "AES", "ORGANIC", "COUPLED"])
    for reg in areas.index:
        v = values(capri, spec.get(reg, ()), ("UAAR",)) if spec.get(reg) else None
        v = v or values(capri, ((national(reg), 1.0),), ("UAAR",))
        pay.at[reg, "BPS"] = v[4] if v else 0.0
    pay.index.name = "region"
    pay.to_csv(PAYMENTS)
    # GRASS: CAPRI's dry-matter content (DRMA of GRAS, 0.22 in every region) for the loader's fresh-to-dry conversion,
    # and the grass price on that basis: CAPRI's revenue per ha (MREV; its grass MPRI is a dummy 1,000) over the
    # dry-matter yield (build_capri_base used a share of 0.20). Per grassland activity, CAPRI's GRAE and GRAI, the
    # model's own since 7 November 2026 (before, their aggregate GRAS)
    dm = pd.Series(0.0, index=areas.index, name="drma")
    for reg in areas.index:
        src = spec.get(reg) or ((national(reg), 1.0),)
        vals = [capri.get(c, {}).get("GRAS", {}).get("DRMA", 0.0) for c, _ in src]
        vals = [v for v in vals if v > 0] or [capri.get(national(reg), {}).get("GRAS", {}).get("DRMA", 0.0)]
        dm[reg] = vals[0]
        for g in GRASS:
            mrev = sum(w * capri.get(c, {}).get("LEVL", {}).get(g, 0.0) * capri.get(c, {}).get("MREV", {}).get(g, 0.0)
                       for c, w in src)
            lv = sum(w * capri.get(c, {}).get("LEVL", {}).get(g, 0.0) for c, w in src)
            # CAPRI's grass yield is the GRAS output of the grassland activity (kg fresh matter per ha; its YILD item
            # is the revenue); 56 regions carried a template value (~5 t/ha) instead
            fy = (sum(w * capri.get(c, {}).get("LEVL", {}).get(g, 0.0) * capri.get(c, {}).get("GRAS", {}).get(g, 0.0)
                      for c, w in src) / lv) if lv > 0 else 0.0
            if fy <= 0:
                it_ = capri.get(national(reg), {})
                fy = it_.get("GRAS", {}).get(g, 0.0)
            if g in yields.columns:
                yields.at[reg, g] = fy                  # 0 where CAPRI has no such grassland (Malta)
            raw = float(yields.at[reg, g]) if g in yields.columns else 0.0
            dmy = raw / 1000.0 * dm[reg] if raw > 100 else raw
            if lv > 0 and dmy > 0 and g in prices.columns:
                prices.at[reg, g] = mrev / lv / dmy
    dm.index.name = "region"
    dm.to_csv(GRASS_DM)
    yields.to_csv(B.YIELDS)
    costs.to_csv(B.COSTS)
    write_source(prices, B.PRICES)
    prem.index.name = "region"
    prem.to_csv(PREMIUM)
    print(f"{n_reg} region x crop cells from the region's own CAPRI rows, {n_nat} from its member state; "
          f"wrote yields, costs, prices and {PREMIUM.relative_to(ROOT)}")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else SOURCES / "capreg")
