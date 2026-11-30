r"""CAPRI's feed supplements per CAPRI activity of the model animal in the regional NLP (register DEP-53;
supply.supplements_per_member): the linseed, nitrate and 3-NOP shares of each member (CAPRI's v_Miti(RUNR, MAACT,
tech, target) per MAACT) on the members' own herds, rations and requirements, in place of one column per model animal.

The data are CAPRI's per activity (supplement_effects_members.csv, tools/build/build_supplement_effects.py; at the run's
settings, policy/endotech.scale_supplement_members). The NLP's block is capri_mod/supply/regional_nlp/supplement_members.py.
"""
from __future__ import annotations

from typing import Optional

import numpy as np

from capri_mod.projection.equations.breeding import p_ghgMiti_pmpParsqr_genet
from capri_mod.settings import current as _settings

#: the options CAPRI defines per activity in envind/line_nitr.gms
OPTIONS = ("LINE_Tot", "Nitr_Tot", "3NOP_Tot")


def supp_members_spec(tab: Optional[dict], genet_cols: Optional[dict], member_rations: Optional[dict],
                      ghg_cost=None) -> Optional[dict]:
    r"""The members' supplement shares for the regional NLP, or None (the setting off, no member rations, no data):
    {animal: [{"option", "col": the animal's column (adopting heads, ev.genet_cols), "ghg": its emission tax part per
    head adopting (ghg_cost((animal, option)), EUR; 0 without), "members": {member: {"unit":
    "animal|member" (the feeding unit, regional_nlp/problem.py), "m1": MaxShare, "c": costParLin per head adopting
    (cost_eur_head), "gamma": pmpParSqr per unit of the share, "r0": relSubs0, "d": {"E": the energy requirement's
    relative change per unit of the share, "P": crude protein's}, "ch4": the enteric CH4's relative change, "shr":
    ShrOfDM, "D": the dry-matter intake per head and year}}}]}.

    CAPRI's pmpParSqr (envind/breeding.gms l. 447-458 with line_nitr.gms's floor 0.1 and its cost-saving drop per
    activity; projection/equations/breeding.py p_ghgMiti_pmpParsqr_genet) is per unit of the share:
    max(floor c, c (relSubs1 - relSubs0) - (costsaving0 - costsaving1)) / (MaxShare - IniShare), IniShare 0."""
    if not bool(_settings().get("supply.supplements_per_member")):
        return None
    if not tab or not genet_cols or not member_rations:
        return None
    out = {}
    for a, units in member_rations.items():
        mems = {m for m, _r, _p in units}
        for o in OPTIONS:
            j = genet_cols.get((a, o))
            rows = tab.get((a, o))
            if j is None or not rows:
                continue
            md = {}
            for m, e in rows.items():
                if m not in mems:
                    continue
                m1 = float(e["elig_share"])
                c = float(e["cost_eur_head"])
                if not (m1 > 0 and c > 0):
                    continue
                r0, r1 = float(e["relsubs0"]), float(e["relsubs1"])
                ds = float(e.get("dsav", 0.0) or 0.0)
                gam = p_ghgMiti_pmpParsqr_genet(c, r1, r0, ds if np.isfinite(ds) else 0.0, float(e["gamma_floor"])) / m1
                md[m] = {"unit": f"{a}|{m}", "m1": m1, "c": c, "gamma": gam, "r0": r0,
                         "d": {"E": float(e["d_ener_rel"]), "P": float(e["d_crpr_rel"])},
                         "ch4": float(e["ch4ent_rel"]), "shr": float(e["shr_of_dm"]), "D": float(e["dm_intake"])}
            if md:
                g_ = float(ghg_cost((a, o)) or 0.0) if ghg_cost is not None else 0.0
                out.setdefault(a, []).append({"option": o, "col": int(j), "ghg": g_, "members": md})
    return out or None
