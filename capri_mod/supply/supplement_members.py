r"""CAPRI's animal options per CAPRI activity of the model animal in the regional NLP (register DEP-53; DEP-9's gap
G2): the feed supplements linseed, nitrate and 3-NOP (supply.supplements_per_member), the low-protein feeding lowNFeed
(supply.lownfeed_per_member) and the breeding for feed efficiency genet_eff (supply.genetics_per_member), each
member's share (CAPRI's v_Miti(RUNR, MAACT, tech, target) per MAACT) on the member's own herd, ration and requirements,
in place of one column per model animal.

The data are CAPRI's per activity (supplement_effects_members.csv, tools/build/build_supplement_effects.py;
lownfeed_effects_members.csv, tools/build/build_lownfeed_effects.py; genetics_effects_members.csv,
tools/build/build_genetics_effects.py; at the run's settings, policy/endotech.scale_supplement_members). The NLP's block
is capri_mod/supply/regional_nlp/supplement_members.py.
"""
from __future__ import annotations

from typing import Optional

import numpy as np

from capri_mod.projection.equations.breeding import p_ghgMiti_costParLin_genet, p_ghgMiti_pmpParsqr_genet
from capri_mod.settings import current as _settings

#: the options CAPRI defines per activity in envind/line_nitr.gms
OPTIONS = ("LINE_Tot", "Nitr_Tot", "3NOP_Tot")
#: CAPRI's low-protein feeding, per activity in envind/low_n_feed.gms
OPTIONS_LOWN = ("lowNFeed",)
#: CAPRI's breeding for feed efficiency, per activity in envind/breeding.gms
OPTIONS_GENET = ("genet_eff",)
#: the options whose model-animal column is read by its manure N effect once tied to the members (the tie's weights
#: w_m = d_m mrel_m / d_a, supp_members_spec): CAPRI's factors (1 + v_Miti p_ghgMiti(.., "MANN")) of manExportOrAppl_
MANURE_TIED = OPTIONS_LOWN + OPTIONS_GENET


def _num(e, k, default=0.0) -> float:
    """A member row's number, default where the column is absent or NaN (the low-N feed's and the breeding option's
    rows lack the supplements' ch4ent_rel, shr_of_dm and dm_intake)."""
    v = e.get(k) if hasattr(e, "get") else None
    try:
        v = float(v)
    except (TypeError, ValueError):
        return default
    return v if np.isfinite(v) else default


def _num_or_none(e, k) -> Optional[float]:
    """A member row's number, None where the column is absent or NaN (costsaving0: no CAPRI record)."""
    v = e.get(k) if hasattr(e, "get") else None
    try:
        v = float(v)
    except (TypeError, ValueError):
        return None
    return v if np.isfinite(v) else None


def _ration_cost(r) -> Optional[float]:
    """A ration's base cost per head (EUR: its base feeds at their prices, feed/ration.py Ration x0 and p0)."""
    if r is None or getattr(r, "x0", None) is None or getattr(r, "p0", None) is None:
        return None
    return float(np.dot(np.asarray(r.x0, float), np.asarray(r.p0, float)))


def member_manure_rel(A, labels, acts, mrs, need_row=None) -> Optional[dict]:
    r"""{animal: {member: manure N per model head over the animal's}} of the cattle members (the low-N feed's tie,
    below), from the regional problem's manure N row: the animal's column and its split columns carry MANN_a k and
    MANN_a k d_k (supply/livestock.py: the split's members' difference), and the members' herds are x_m = sum_c p_mc y_c
    (mrs's pairs, nlp.py _member_rations_spec), so MANN_a k sum_m rel_m p_mc = A[row, c] for each of the animal's
    columns c: rel = (P')^-1 a with a = A[row, c] / A[row, X], and sum_m s_m rel_m = 1. The row: N_balance, else the
    crop-need row (need_row). None without either or the members; an animal is left out where its columns are not one
    per member."""
    if not mrs:
        return None
    lab = {l: i for i, l in enumerate(labels)}
    i_n = lab.get("N_balance", need_row)
    if i_n is None or int(i_n) >= A.shape[0]:
        return None
    row = np.asarray(A[int(i_n)], float)
    out = {}
    for a, units in mrs.items():
        ja = list(acts).index(a)
        if not row[ja]:
            continue
        mems = [m for m, _r, _p in units]
        cols = sorted({int(c_) for _m, _r, p_ in units for c_, _v in p_})
        if len(cols) != len(mems) or ja not in cols:
            continue
        P = np.zeros((len(mems), len(cols)))
        for i_, (_m, _r, p_) in enumerate(units):
            for c_, v_ in p_:
                P[i_, cols.index(int(c_))] += float(v_)
        try:
            rel = np.linalg.solve(P.T, row[cols] / row[ja])
        except np.linalg.LinAlgError:
            continue
        if np.all(np.isfinite(rel)) and np.all(rel > 0):
            out[a] = {m: float(r_) for m, r_ in zip(mems, rel)}
    return out or None


def supp_members_spec(tab: Optional[dict], genet_cols: Optional[dict], member_rations: Optional[dict],
                      ghg_cost=None, animal_tab: Optional[dict] = None, mann_rel: Optional[dict] = None,
                      rations: Optional[dict] = None) -> Optional[dict]:
    r"""The members' option shares for the regional NLP, or None (the settings off, no member rations, no data):
    {animal: [{"option", "col": the animal's column (ev.genet_cols), "ghg": its emission tax part per unit of the column
    (ghg_cost((animal, option)), EUR; 0 without), "members": {member: {"unit": "animal|member" (the feeding unit,
    regional_nlp/problem.py), "m1": MaxShare, "c": costParLin per head adopting (cost_eur_head), "gamma": pmpParSqr
    per unit of the share, "r0": relSubs0, "d": {"E": the energy requirement's relative change per unit of the share,
    "P": crude protein's}, "ch4": the enteric CH4's relative change, "shr": ShrOfDM, "D": the dry-matter intake per
    head and year, "w": the member's weight in the tie of the animal's column, "mrel": its manure N per head over the
    animal's, "dm": the low-N feed's relative change of its manure N (0 for the supplements)}}}]}.

    The tie (regional_nlp/supplement_members.py genet_heads_members): the animal's column
    z_{a,o} = sum_m w_m s_{m,o} h_m.
    A supplement's column counts the heads adopting (w_m = 1). The low-N feed's and genet_eff's columns (MANURE_TIED)
    are read by their manure N effect (the column's coefficient in the manure rows, the fertilisation block, the GWP
    rows and the accounts is the animal's d_mann_rel x MANN per head), so their weight makes the effect the members':
    w_m = d_m mrel_m / d_a, d_m the member's relative change of its manure N (CAPRI's othImpact MANN per MAACT,
    manExportOrAppl_), mrel_m its manure N per model head over the animal's (mann_rel, from the regional problem's
    manure row and the members' herds, member_manure_rel) and d_a the animal's (genetics_effects, animal_tab). The
    low-N feed's cost per head adopting is CAPRI's feed cost per place of the activity x its factor (envind/
    low_n_feed.gms l. 129-142): the table's is the model animal's feed cost per head (K194's basis) x the member's
    factor, taken here to the member's own base ration's cost (rations: the members' and the animal's, feed/
    ration.py). genet_eff's is CAPRI's max(2 per place, 0.05 x the feed cost per place x ghgTechFEff) (envind/
    breeding.gms l. 335-341; projection/equations/breeding.py p_ghgMiti_costParLin_genet) per model head of the
    activity: the row's floor per model head (cost_floor) against its term in the parameter (cost_var, the model
    animal's feed cost) taken to the member's own ration's cost, the max taken on the member's.

    CAPRI's pmpParSqr (envind/breeding.gms l. 447-458 with line_nitr.gms's floor 0.1, low_n_feed.gms's 0.05, and the
    cost-saving drop per activity; projection/equations/breeding.py p_ghgMiti_pmpParsqr_genet) is per unit of the share:
    max(floor c, c (relSubs1 - relSubs0) - (costsaving0 - costsaving1)) / (MaxShare - IniShare), IniShare 0."""
    opts = (OPTIONS if bool(_settings().get("supply.supplements_per_member")) else ()) + \
        (OPTIONS_LOWN if bool(_settings().get("supply.lownfeed_per_member")) else ()) + \
        (OPTIONS_GENET if bool(_settings().get("supply.genetics_per_member")) else ())
    if not opts or not tab or not genet_cols or not member_rations:
        return None
    out = {}
    for a, units in member_rations.items():
        mems = {m: r_ for m, r_, _p in units}
        for o in opts:
            j = genet_cols.get((a, o))
            rows = tab.get((a, o))
            if j is None or not rows:
                continue
            lown = o in MANURE_TIED                  # (the low-N feed and genet_eff: the manure N tie)
            if lown:
                ea = (animal_tab or {}).get((a, o))
                d_a = _num(ea, "d_mann_rel") if ea is not None else 0.0
                mr = (mann_rel or {}).get(a) or {}
                fc_a = _ration_cost((rations or {}).get(a))
                if not d_a or set(mr) != set(mems) or not (fc_a and fc_a > 0):
                    continue              # the animal keeps its column (the tie's weights need all three)
            md = {}
            for m, e in rows.items():
                if m not in mems:
                    continue
                m1 = _num(e, "elig_share")
                c = _num(e, "cost_eur_head")
                if lown:
                    fc_m = _ration_cost(mems[m])
                    if fc_m is None:
                        c = 0.0
                    elif o in OPTIONS_GENET:
                        # breeding.gms l. 335-341 on the member's own feed cost
                        c = p_ghgMiti_costParLin_genet(_num(e, "cost_floor"), _num(e, "cost_var") * fc_m / fc_a, 1.0)
                    else:
                        c = c * fc_m / fc_a
                if not (m1 > 0 and c > 0):
                    continue
                r0, r1 = _num(e, "relsubs0"), _num(e, "relsubs1")
                ds = _num(e, "dsav")
                gam = p_ghgMiti_pmpParsqr_genet(c, r1, r0, ds, _num(e, "gamma_floor")) / m1
                w = (_num(e, "d_mann_rel") * float(mr[m]) / d_a) if lown else 1.0
                md[m] = {"unit": f"{a}|{m}", "m1": m1, "c": c, "gamma": gam, "r0": r0,
                         "d": {"E": _num(e, "d_ener_rel"), "P": _num(e, "d_crpr_rel")},
                         "ch4": _num(e, "ch4ent_rel"), "shr": _num(e, "shr_of_dm"), "D": _num(e, "dm_intake"),
                         "w": w, "mrel": float(mr[m]) if lown else 1.0,
                         "dm": _num(e, "d_mann_rel") if lown else 0.0,
                         "cs0": _num_or_none(e, "costsaving0")}
            if md:
                g_ = float(ghg_cost((a, o)) or 0.0) if ghg_cost is not None else 0.0
                out.setdefault(a, []).append({"option": o, "col": int(j), "ghg": g_, "members": md})
    return out or None
