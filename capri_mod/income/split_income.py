r"""The income of CAPRI's cattle activities that the regional model holds as members of its animals (DEP-9's E3): the
dairy and cattle split columns' margin per head moved, by CAPRI's income items, for the region's income
(IncomeDistributionModule.income_parts, producer_surplus) and its economic accounts (income/eaa.py).

The equation is coupling/equations/calc_inc_indic.py DATA_MGVA_split: CAPRI's MGVA per activity (reports/
calc_inc_indic.gms l. 41-49) summed over the members a split column moves heads between, without their feed.

Notation (supply/livestock.py, the columns): the split column k of model animal a moves z_k levels (CAPRI's LEVL; stall places until 9 December
2026) of the model animal from one of CAPRI's activities to another (dairy_z: DCOH to DCOL; cattle_z_<key>: CATTLE_SPLIT_MEMBERS); per head
moved, CAPRI's income item I (TOOU; YANI and RESTI, an animal's TOIN being FEEDS + YANI + RESTI, reports/rep_sets.gms
CROWS; PRME) is

    I_k = drel_k(I) x I_a + dI_k

  drel_k(I)  (I of the activity gaining levels - I of the one giving them) per level (CAPRI's item per animal of the
             activity; per stall until 9 December 2026, the flow items x 365 / DAYS) over the model animal's average, the split tables' d<item>_rel at the market year
             (dairy_intensity, cattle_intensity; CAPRI's 2017 results, its 2030 reference at 2030; tools/build/
             build_dairy_intensity.py, build_cattle_intensity.py)
  I_a        the model animal's item per model head as its margin carries it: TOOU livestock_output_value_coef, YANI
             the input cost table's YOUNG, RESTI livestock_cost_coef less the table's FEED and YOUNG (its other
             inputs: ELEC, EGAS, INPO, IPHA, REPB, REPM), PRME livestock_premium_coef at the base (before the scenario's
             premium change)
  dI_k       the solve's change of the item on the column (ev.split_lin's items: the market products' and the young
             animals sold's price changes on TOOU, the young animals bought's on YANI, the Green Deal's other inputs on
             RESTI, the premium cut on PRME)

The feed is apart: the regional NLP feeds each member and the solved ration is the herd's FEED in the income
(feed_by_animal), so a column counts only where its animal's feed is in the NLP's objective (supply.animal_cost_form
"capri", the default: SupplyResult.feed_lin has the animal); elsewhere ("toin") it is left out, as before E3. Its
market products at the solve's prices: MILK, BEEF = drel_k(COMI), drel_k(BEEF) x the model animal's product value per
head at the solution (RegionalSupplyModel.output_items), their quantities drel_k x the product per head
(livestock_output_by_product, t; SUPBAL_split_outputs' terms, in SupplyResult.production).

Departures from CAPRI: the members' items are the model animal's per head times CAPRI's relative differences (the split
tables' form, as the columns' rows), not each CAPRI activity's own values; they are CAPRI's where the model animal's are
(at the base year, DK000000's dairy cows: 4,096.40 EUR output per head, CAPRI's DCOW TOOU of 2017).
"""
from __future__ import annotations

import pandas as pd

from capri_mod.coupling.equations.calc_inc_indic import DATA_MGVA_split

#: CAPRI's income items of the split columns but the feed (calc_inc_indic.gms; TOIN = FEEDS + YANI + RESTI, rep_sets.gms
#: CROWS)
ITEMS = ("TOOU", "YANI", "RESTI", "PRME")
#: the market products of a split column: (the model's output item, CAPRI's product, the split table's term)
PRODUCTS = (("MILK", "COMI", "dcomi_rel"), ("BEEF", "BEEF", "dbeef_rel"))


def _rel(di, k) -> float:
    """A split table's term, 0 where absent or NaN."""
    v = di.get(k) if di is not None else None
    try:
        v = float(v)
    except (TypeError, ValueError):
        return 0.0
    return v if v == v else 0.0


def _per_head(data, table, a, need=True) -> float:
    """The model animal's item per head from one of the regional model's per head tables; a missing value is an error
    where `need` (TOOU, TOIN: the animal's margin has them), else 0 (PRME: no premium)."""
    t = getattr(data, table, None)
    v = t.get(a) if t is not None and hasattr(t, "get") else None
    if v is None or not pd.notna(v):
        if need:
            raise ValueError(f"{getattr(data, 'region_id', '?')} {a}: no {table} for its split columns' income")
        return 0.0
    return float(v)


def split_income(m, op) -> dict:
    """{column label: record} for the split columns of the regional model m at the solve whose objective parts op are
    given (m.res.obj_parts: cols, y, split_lin, feed_lin); {} without them. A record, EUR per head moved but z:
      "j", "a", "z"      the column, its model animal, its level at the solution (1000 heads or stalls moved)
      TOOU, YANI, RESTI, PRME   the items at the solution (module docstring), TOIN their inputs YANI + RESTI (without
                         the feed), "MGVA" M_k (DATA_MGVA_split)
      "base"             {item: drel_k(I) x I_a, "MGVA"}: the same without the solve's changes
      "products"         {model output item: (value per head moved at the solution, CAPRI product, t per head moved
                         or None)}: the market products' part of TOOU
      "manure"           {MANN, MANP, MANK: drel_k}: the manure's terms (the other outputs' manure, income/eaa.py)
    A split_lin record without the items (before 1 December 2026: (margin, tax)) with a margin change, or a column
    whose animal has no row in the input cost table, is an error."""
    if not op:
        return {}
    cols, y = list(op.get("cols") or []), op.get("y")
    sl = op.get("split_lin") or {}
    fl = op.get("feed_lin") or {}
    data = getattr(m, "data", None)
    dti = getattr(data, "dairy_intensity", None)
    ct = getattr(data, "cattle_intensity", None) or {}
    ic = getattr(data, "livestock_input_cost", None)
    oi = getattr(m, "output_items", None) or {}
    ph = getattr(data, "livestock_output_by_product", None)
    out = {}
    for j, lab in enumerate(cols):
        lab = str(lab)
        if lab == "dairy_z":
            a, di = "DCOW", dti
        elif lab.startswith("cattle_z_"):
            key = lab[len("cattle_z_"):]
            a, di = key.split(":")[0], ct.get(key)
        else:
            continue
        if di is None or a not in fl:
            continue
        s = tuple(sl.get(j) or ())
        if len(s) < 6 and s and float(s[0]):
            raise ValueError(f"{getattr(data, 'region_id', '?')} {lab}: split_lin {s} has no items (TOOU, YANI, RESTI, "
                             f"PRME)")
        chg = dict(zip(("TOOU", "YANI", "RESTI", "PRME"), (float(v) for v in s[2:6])))
        if ic is None or a not in ic.index:
            raise ValueError(f"{getattr(data, 'region_id', '?')} {lab}: no input cost table for {a} (YANI, RESTI)")
        item = (lambda i_: float(ic.at[a, i_]) if i_ in ic.columns and pd.notna(ic.at[a, i_]) else 0.0)
        yani = item("YOUNG")
        I_a = {"TOOU": _per_head(data, "livestock_output_value_coef", a), "YANI": yani,
               "RESTI": _per_head(data, "livestock_cost_coef", a) - item("FEED") - yani,
               "PRME": _per_head(data, "livestock_premium_coef", a, need=False)}
        base = {k: _rel(di, f"d{k.lower()}_rel") * I_a[k] for k in ITEMS}
        it = {k: base[k] + chg.get(k, 0.0) for k in ITEMS}
        vals = {o: float(v) for o, _kg, _uv, v in oi.get(a, ())}
        prods = {}
        for o, p, r in PRODUCTS:
            d = _rel(di, r)
            if d and o in vals:
                q = ph.get(f"{a}.{p}") if ph is not None and hasattr(ph, "get") else None
                prods[o] = (d * vals[o], p, d * float(q) if q is not None and pd.notna(q) else None)
        out[lab] = {"j": j, "a": a, "z": float(y[j]), **it, "TOIN": it["YANI"] + it["RESTI"],
                    "MGVA": DATA_MGVA_split(it["TOOU"], it["YANI"], it["RESTI"], it["PRME"]),
                    "base": {**base, "TOIN": base["YANI"] + base["RESTI"],
                             "MGVA": DATA_MGVA_split(base["TOOU"], base["YANI"], base["RESTI"], base["PRME"])},
                    "products": prods,
                    "manure": {k: _rel(di, f"d{k.lower()}_rel") for k in ("MANN", "MANP", "MANK")}}
    return out
