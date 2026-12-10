r"""The results per CAPRI cattle activity (DEP-9's E4): each member's level, outputs, manure, young animals, feed and
income at a regional solution, from its model animal's values and the split columns' differences.

The regional model holds CAPRI's cattle activities of a model animal a as members m with levels

    x_m = s_m X + sum_k E_mk z_k

(supply/livestock.py; X the animal's level, s_m the members' base stall shares, z_k the split columns' levels, E_mk = +1
for the activity split k moves heads to and -1 for the one it takes them from). An item I per head of the members holds

    sum_m s_m I_m = I_a            the model animal's per head value (at the base composition)
    sum_m E_mk I_m = D_k(I)        each split column's difference per head moved

with n members and n - 1 splits forming a tree over them (CALV: male CAMF-CAMR, female CAFF-CAFR, sex CAMR-CAFR), so the
system T' (I_m) = (I_a, D_k) is square (member_values), and sum_m I_m x_m = I_a X + sum_k z_k D_k: the members' totals
add up to what the model holds of the animal and its split columns.

Items, per unit of the member's level (CAPRI's LEVL since 9 December 2026; per head in place, a stall, before):
  LEVL, share     x_m (1000 heads) and s_m
  COMI, BEEF      t: the animal's product per head (livestock_output_by_product), D_k = drel_k x it (dcomi_rel,
                  dbeef_rel)
  MANN, MANP, MANK   kg: the manure per head (fert/npk.py manure_coef_table), with dmann_rel, dmanp_rel, dmank_rel
  P_<good>, U_<good>  heads: the young animals produced and used per head (the young-animal tables), with
                  dprod_<good>_rel and duse_<good>_rel (dyoung_rel where a cattle split has no duse term), as the
                  regional NLP's young-animal columns (LivestockBlock.young_animal_columns)
  FEED_t, FEED    the member's solved ration (SupplyResult.member_feed_t, t) and its value per head at the income's
                  prices (IncomeDistributionModule.feed_by_animal: the fodder at its balance's dual)
  TOOU, TOIN, PRME, MGVA   EUR at the solution, CAPRI's items of each activity (reports/calc_inc_indic.gms l. 30-49):
                  the animal's without its feed (its output items, its premium, its MGVA without the solved ration)
                  with the split columns' records (income/split_income.py, D_k without the feed), then the member's own
                  feed and options: TOIN_m = (YANI + RESTI)_m + FEED_m (TOIN = FEEDS + YANI + RESTI, reports/rep_sets.gms
                  CROWS; RESTI with mitiI), TOOU_m with mitiO, MGVA_m = TOOU_m - TOIN_m + PRME_m
  YANI, RESTI     EUR at the solution, CAPRI's inputs but the feed: the young animals bought (the animal's input cost
                  table's YOUNG with the solve's change on it, ev.nr_items) and the rest, with the split records' YANI
                  and RESTI, RESTI with the member's mitiI; YANI_m + RESTI_m = TOIN_m - FEED_m
  mitiI, mitiO    EUR per level: the animal options' accounting cost and revenue on the member (CAPRI's
                  DATA(RU, MAACT, "mitiI"), "mitiO", reports/sol_simy.gms l. 1459-1465, in its RESTI and TOOU,
                  rep_sets.gms CROWS): the ammonia options and anaerobic digestion of its sub-activity, the herd
                  options of its own shares (supply.supplements_per_member, lownfeed_per_member, genetics_per_member), the herd options
                  without members at the animal's share (income_parts' miti_activity, miti_unsplit); in TOOU_m, TOIN_m
                  and MGVA_m, so sum_m MGVA_m x_m = MGVA_a X + sum_k z_k M_k - sum_m (mitiI - mitiO)_m x_m (the
                  region's income books the options apart, DATA_AGGT_MGVA)
  LEVL_CAPRI, HEADS_PER_LEVL   CAPRI's level of the member (1000 head of its activity: for the fattening activities
                  the animals fattened over the year) and the model's level per unit of it (1 at the base since the switch to
                  CAPRI's activity levels of 9 December 2026; stall places per level before), by the conversion
                  of the members' QUADRA_ (supply/livestock.py _member_pmp_block): HEADS_PER_LEVL = s_m X0 / L_m, L_m
                  CAPRI's 2030 level (pmp_capri_2030_cattle_members.csv), X0 the animal's 2030 base herd, so LEVL_CAPRI
                  = x_m / HEADS_PER_LEVL is CAPRI's own level at the base; an item per CAPRI animal is the item per
                  level x HEADS_PER_LEVL. Only where the regional model holds CAPRI's 2030 terms of the members (the
                  2030 market year with CAPRI's 2030 PMP terms of the animals)

Departures from CAPRI: CAPRI holds each activity's own coefficients; the members' values here are the model animal's per
head values with the split tables' relative differences (DEP-9's split form), CAPRI's own where the model animal's are
(at the base year). Per head is per unit of the model's level: CAPRI's per animal of the activity since the switch (per head in place,
not per CAPRI animal produced, before: LEVL x 365 / DAYS for the fattening activities)."""
from __future__ import annotations

import numpy as np
import pandas as pd

#: the market products of the members: the split tables' term and the per head product (livestock_output_by_product)
PRODUCTS = (("COMI", "dcomi_rel"), ("BEEF", "dbeef_rel"))
#: the manure per head: the item, its nutrient in manure_coef_table, the split tables' term
MANURE = (("MANN", "N", "dmann_rel"), ("MANP", "P", "dmanp_rel"), ("MANK", "K", "dmank_rel"))


def _rel(di, k) -> float:
    v = di.get(k) if di is not None else None
    try:
        v = float(v)
    except (TypeError, ValueError):
        return 0.0
    return v if v == v else 0.0


def _duse(lab, di, g) -> float:
    """The split's term of the young animals used, as the regional NLP's (LivestockBlock.young_animal_columns): the
    dairy split's duse_<good>_rel; a cattle split's, or its dyoung_rel where it has none."""
    if lab == "dairy_z":
        return _rel(di, f"duse_{g}_rel")
    v = di.get(f"duse_{g}_rel")
    try:
        v = float(v)
    except (TypeError, ValueError):
        v = float("nan")
    return v if v == v else _rel(di, "dyoung_rel")


def member_values(shares: dict, splits: list, v_a: float, d: list) -> dict:
    """{member: I_m} solving sum_m s_m I_m = v_a and, for each split (gains, gives) with its difference d_k, I_gains -
    I_gives = d_k (module docstring). shares {member: s_m}; splits and d in the same order. A system that is not
    square, or singular, is an error."""
    ms = sorted(shares)
    n = len(ms)
    if len(splits) != n - 1:
        raise ValueError(f"{n} members {ms} need {n - 1} splits, not {len(splits)}")
    A = np.zeros((n, n))
    b = np.zeros(n)
    A[0] = [float(shares[m]) for m in ms]
    b[0] = float(v_a)
    for i, ((g, t), dk) in enumerate(zip(splits, d), start=1):
        A[i, ms.index(g)] += 1.0
        A[i, ms.index(t)] -= 1.0
        b[i] = float(dk)
    return dict(zip(ms, np.linalg.solve(A, b)))


def animal_splits(m, op) -> dict:
    """{animal: {"shares": {member: s_m}, "splits": [(label, (gains, gives), split table row)]}} of the split columns of
    the regional model m at the solve whose objective parts op are given (the columns placed in it)."""
    from capri_mod.data.definitions import CATTLE_SPLITS
    data = getattr(m, "data", None)
    dti = getattr(data, "dairy_intensity", None)
    ct = getattr(data, "cattle_intensity", None) or {}
    out = {}
    for lab in (str(c) for c in (op or {}).get("cols") or []):
        if lab == "dairy_z" and dti is not None:
            a, pair, di = "DCOW", ("DCOL", "DCOH"), dti
        elif lab.startswith("cattle_z_") and lab[len("cattle_z_"):] in ct:
            key = lab[len("cattle_z_"):]
            a, pair, di = key.split(":")[0], tuple(CATTLE_SPLITS[key]), ct[key]
        else:
            continue
        e = out.setdefault(a, {"shares": {}, "splits": []})
        s_lo = float(di["share_low"])
        e["shares"].setdefault(pair[0], s_lo)
        e["shares"].setdefault(pair[1], float(di["share_high"]) if "share_high" in di.index else 1.0 - s_lo)
        e["splits"].append((lab, pair, di))
    return out


def members_report(region, res, m) -> dict:
    """{(animal, member): {item: value}} at the regional solution (module docstring), for the animals with split columns
    in the solve; {} without the solve's objective parts or its income (SupplyResult.income, income_parts)."""
    from capri_mod.fert.npk import manure_coef_table
    from capri_mod.income.income_module import IncomeDistributionModule as IDM
    op = getattr(getattr(m, "res", None), "obj_parts", None)
    ip = getattr(res, "income", None) or {}
    sp = ip.get("MGVA_split") or {}
    acts = getattr(res, "activities", None)
    if not op or acts is None or "MGVA_act" not in ip:
        return {}
    data = m.data
    ph = getattr(data, "livestock_output_by_product", None)
    ycoef = m._young_animal_coefs() if hasattr(m, "_young_animal_coefs") else {}
    fd = IDM.feed_by_animal(res)
    mff = IDM.milk_for_feeding_output(m, res)
    dual = getattr(res, "fodder_duals", None) or {}
    fp = getattr(res, "feed_price", None) or {}
    mft = getattr(res, "member_feed_t", None) or {}
    pr = getattr(m, "premiums", None)
    man = {it: manure_coef_table(n) for it, n, _r in MANURE}
    y = dict(zip((str(c) for c in op["cols"]), np.asarray(op["y"], float)))
    out = {}
    for a, e in animal_splits(m, op).items():
        X = float(acts.get(a, 0.0) or 0.0)
        if not X > 0 or a not in ip["MGVA_act"]:
            continue
        sh, spl = e["shares"], e["splits"]
        pairs = [p for _l, p, _d in spl]
        z = [float(y[l_]) for l_, _p, _d in spl]
        rec = {mm: {"LEVL": sh[mm] * X, "share": sh[mm]} for mm in sh}
        for (l_, (g, t), _d), zk in zip(spl, z):
            rec[g]["LEVL"] += zk
            rec[t]["LEVL"] -= zk
        # CAPRI's level of the member (E4c), by the conversion of the members' QUADRA_ (livestock.py
        # _member_pmp_block): CAPRI's 2030 level L_m on the member's 2030 base herd s_m X0
        lc = (getattr(data, "cattle_member_pmp", None) or {}).get(a) or {}
        X0 = float(m._base_levels().get(a, 0.0) or 0.0) if hasattr(m, "_base_levels") else 0.0
        if X0 > 0 and set(lc) == set(sh) and all(sh[mm] > 0 and float(lc[mm][1]) > 0 for mm in sh):
            for mm, r in rec.items():
                r["HEADS_PER_LEVL"] = sh[mm] * X0 / float(lc[mm][1])
                r["LEVL_CAPRI"] = r["LEVL"] / r["HEADS_PER_LEVL"]

        def put(item, v_a, d):
            for mm, v in member_values(sh, pairs, v_a, d).items():
                rec[mm][item] = float(v)
        for p, r in PRODUCTS:
            q = ph.get(f"{a}.{p}") if ph is not None and hasattr(ph, "get") else None
            if q is not None and pd.notna(q):
                put(p, float(q), [_rel(di, r) * float(q) for _l, _p, di in spl])
        for it, _n, r in MANURE:
            t_ = man[it]
            if region in t_.index and a in t_.columns and pd.notna(t_.at[region, a]):
                q = float(t_.at[region, a])
                put(it, q, [_rel(di, r) * q for _l, _p, di in spl])
        for g, yr in ycoef.items():
            p_ = float((yr.get("produce") or {}).get(a, 0.0) or 0.0)
            u_ = float((yr.get("use") or {}).get(a, 0.0) or 0.0)
            if p_:
                put(f"P_{g}", p_, [_rel(di, f"dprod_{g}_rel") * p_ for _l, _p, di in spl])
            if u_:
                put(f"U_{g}", u_, [_duse(lab_, di, g) * u_ for lab_, _p, di in spl])
        # the income items at the solution without the feed, then each member's own feed; the output value: the output
        # items with the solve's later changes of the outputs (ev.nr_items, as the accounts by item, income/eaa.py)
        tou = sum(float(v) for _o, _kg, _uv, v in (getattr(m, "output_items", None) or {}).get(a, ()))
        tou += sum(float(v) for side, _i, v, _kg, _uv in (getattr(getattr(m, "ev", None), "nr_items", None) or {})
                   .get(a, ()) if side == "O")
        if a in mff:
            tou += float(mff[a][0]) - float(mff[a][1])
        prm = float(pr.get(a, 0.0)) if pr is not None else 0.0
        feed_a = float(fd[a][0]) / X if a in fd else 0.0
        mg_nf = float(ip["MGVA_act"][a]) + feed_a
        recs = [sp.get(l_) for l_, _p, _d in spl]
        if any(r_ is None for r_ in recs):
            continue
        put("TOOU", tou, [r_["TOOU"] for r_ in recs])
        put("PRME", prm, [r_["PRME"] for r_ in recs])
        put("TOIN_nf", tou + prm - mg_nf, [r_["TOIN"] for r_ in recs])      # YANI + RESTI: the inputs but the feed
        # CAPRI's YANI (the young animals bought: the input cost table's YOUNG with the solve's change on it, as the
        # accounts book it, income/eaa.py) and RESTI (the rest of the inputs but the feed)
        ic = getattr(data, "livestock_input_cost", None)
        if ic is not None and a in ic.index and all("YANI" in r_ for r_ in recs):
            y0 = ic.at[a, "YOUNG"] if "YOUNG" in ic.columns else float("nan")
            yan = (float(y0) if pd.notna(y0) else 0.0) + sum(
                float(v) for side, it, v, _kg, _uv in (getattr(getattr(m, "ev", None), "nr_items", None) or {})
                .get(a, ()) if side == "I" and it == "YOUNG")
            put("YANI", yan, [r_["YANI"] for r_ in recs])
            put("RESTI", tou + prm - mg_nf - yan, [r_["RESTI"] for r_ in recs])

        def price(f):
            k = f"fodder_{f}"
            return float(dual[k]) / 1000.0 if k in dual else float((fp.get(a) or {}).get(f, 0.0))
        # the animal options' cost and revenue per CAPRI activity (CAPRI's mitiI in RESTI, mitiO in TOOU, reports/
        # sol_simy.gms l. 1459-1465, rep_sets.gms CROWS): the ammonia options and anaerobic digestion per sub-activity
        # and the herd options per member (income_parts' miti_activity), the herd options without members at the
        # animal's one share (heads adopting share x x_m: the breeding options, register DEP-53's second stage)
        ma, mu = ip.get("miti_activity") or {}, ip.get("miti_unsplit") or {}
        for mm, r in rec.items():
            ft = {f: float(t) for (a_, m_, f), t in mft.items() if a_ == a and m_ == mm}
            r["FEED_t"] = float(sum(ft.values()))
            r["FEED"] = (sum(t * price(f) for f, t in ft.items()) / r["LEVL"]) if r["LEVL"] > 0 else 0.0
            e_ = ma.get(f"{a}|{mm}") or {}
            mi = float(e_.get("mitiI", 0.0)) + float(mu.get(a, 0.0)) * r["LEVL"] / X
            mo = float(e_.get("mitiO", 0.0))
            r["mitiI"] = mi / r["LEVL"] if r["LEVL"] > 0 else 0.0
            r["mitiO"] = mo / r["LEVL"] if r["LEVL"] > 0 else 0.0
            r["TOIN"] = r.pop("TOIN_nf") + r["FEED"] + r["mitiI"]
            if "RESTI" in r:
                r["RESTI"] += r["mitiI"]
            r["TOOU"] += r["mitiO"]
            r["MGVA"] = r["TOOU"] - r["TOIN"] + r["PRME"]
            out[(a, mm)] = r
    return out


#: the member report's items per level as CAPRI's per animal items (E4d): (CAPRI's item, the report's item,
#: the factor from its unit to CAPRI's: t to kg 1000)
CAPRI_PER_HEAD = (("COMI", "COMI", 1000.0), ("BEEF", "BEEF", 1000.0), ("MANN", "MANN", 1.0), ("MANP", "MANP", 1.0),
                  ("MANK", "MANK", 1.0), ("TOOU", "TOOU", 1.0), ("TOIN", "TOIN", 1.0), ("FEEDS", "FEED", 1.0),
                  ("YANI", "YANI", 1.0), ("RESTI", "RESTI", 1.0), ("PRME", "PRME", 1.0), ("MGVA", "MGVA", 1.0),
                  ("mitiI", "mitiI", 1.0), ("mitiO", "mitiO", 1.0))


def capri_activity_items(member_report, activity_emissions) -> dict:
    """{(animal, CAPRI activity): {CAPRI's item: value per CAPRI animal}} of the cattle members (DEP-9's E4d), CAPRI's
    per activity items of dataOut (reports/rep_sets.gms) in CAPRI's units, where the member report has CAPRI's level
    (LEVL_CAPRI, E4c):
      LEVL                     1000 head (CAPRI's level, LEVL_CAPRI)
      COMI, BEEF               kg per animal; MANN, MANP, MANK kg of N, P2O5, K2O per animal
      TOOU, TOIN, FEEDS, YANI, RESTI, PRME, MGVA   EUR per animal in the model's money (2017 prices; CAPRI's dataOut is
                               in the year's money); FEEDS the member's solved ration (FEED)
      mitiI, mitiO             EUR per animal in the model's money: the animal options' cost and revenue (CAPRI's
                               dataOut items are these deflated to its base year, sol_simy.gms l. 1450-1465)
      CH4ENT, CH4MAN, GCH4     kg CH4 per animal (GCH4 = CH4ENT + CH4MAN)
      N2OAMM                   kg N2O per animal (indirect, from the manure's NH3 and NOx)
      N2OMAN+N2OAPP+N2OGRA     kg N2O per animal: the accounts' manure N2O (the loss cascade's housing, storage,
                               application and grazing), CAPRI's three items together
      GNH3                     kg N per animal (NH3-N: CAPRI's NH3MAN + NH3APP + NH3GRA)
      NOXMAN, NOXAPP, NOXGRA   kg N per animal
    from the report's values per level x HEADS_PER_LEVL and the emissions per activity (activity_emissions:
    kt CO2-eq, kt NH3, kt N) over CAPRI's level. {} without them."""
    from capri_mod.params import param
    from capri_mod.units import M_NH3, M_NH3_N
    gch4, gn2o = float(param("GWP_CH4")), float(param("GWP_N2O"))
    em = activity_emissions or {}
    out = {}
    for k, r in (member_report or {}).items():
        hpl, lc = r.get("HEADS_PER_LEVL"), r.get("LEVL_CAPRI")
        if hpl is None or lc is None:
            continue
        v = {"LEVL": float(lc)}
        for code, it, f in CAPRI_PER_HEAD:
            if it in r:
                v[code] = float(r[it]) * f * float(hpl)
        e = em.get(k) or {}
        if e and lc > 0:
            per = 1000.0 / float(lc)                     # kt per 1000 animals to kg per animal
            for code, it, f in (("CH4ENT", "CH4ENT", 1.0 / gch4), ("CH4MAN", "CH4MAN", 1.0 / gch4),
                                ("N2OAMM", "N2OAMM", 1.0 / gn2o), ("N2OMAN+N2OAPP+N2OGRA", "N2OMAN", 1.0 / gn2o),
                                ("GNH3", "NH3MAN", M_NH3_N / M_NH3), ("NOXMAN", "NOXMAN", 1.0),
                                ("NOXAPP", "NOXAPP", 1.0), ("NOXGRA", "NOXGRA", 1.0)):
                if it in e:
                    v[code] = float(e[it]) * f * per
            if "CH4ENT" in v and "CH4MAN" in v:
                v["GCH4"] = v["CH4ENT"] + v["CH4MAN"]
        out[k] = v
    return out

