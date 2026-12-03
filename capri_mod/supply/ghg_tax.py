"""CAPRI's emission tax in the supply models (ghgTax; supply/supply_model.gms objective, pol_input/ecampa/
carbtax50_endotech_set*.gms; the retirement of the post-solve modules).

CAPRI prices agricultural greenhouse gases inside each regional supply model when a scenario switches the tax on
(%ghgTax% on): the objective carries - p_carbonTax(r, "GGWP") x (v_CO2EquEmis(r, "GGWP") - reference emissions),
EUR per t CO2-eq on the region's global-warming emissions, EU regions only (msNoEU excluded). Emissions are
variables of the supply model (activities, feeding, mitigation options), so the tax works on herd and crop levels,
rations and technology adoption at once; the reference emissions are a constant (a tax beyond, a subsidy below the
reference) and do not move the optimum.

The model's emissions are the environmental module's accounts (EnvironmentalModule.compute_indicators). The tax
enters the regional problem as each column's emission per unit, taken at the baseline solution:

  activities, CAPRI's intensity splits (grassland, dairy, bulls and heifers), breeding / low-N feed / supplement
      options, histosol fallowing: the change of the region's GHG total per unit of the column, by finite
      differences of the accounts at the baseline (one unit = 1000 ha or 1000 heads, so kt per unit = t per ha or
      head);
  feeding (cattle, CAPRI's feed-based CH4ENT: p_emisFeed of envind/gases.gms l. 367-376 in GWPCH4ENT_,
      supply/supply_model.gms l. 3051-3069): per t of each flexible feed fed, its dry
      matter x GE x 4.1868 x Ym / 55.65 x GWP(CH4); the fixed feeds' CH4 per head goes with the animal (the
      accounts' finite difference holds the animals' feed, so their enteric CH4 is not counted twice).

  ammonia options (the manure and ammonia accounts in every EU solve): manure N2O per unit of option share through the accounts' loss cascade ("mtech"),
      plus, in the supply model, the indirect N2O of the NH3 kept and the soil N2O of the mineral N it displaces;
  manure trade (the manure and ammonia accounts in every EU solve): the mineral N bought by the exporter, saved by the importer (sub x soil N2O per t N),
      in the supply model.

Registered: the coefficients are held at the baseline solution (the accounts are close to linear: per-head and
per-ha factors; the mineral N2O follows the balance's substitution); the fertiliser options and land-market columns
carry no emission coefficient of their own (their effects reach the GHG total through mineral N in the accounts, not
in the tax).
"""
from __future__ import annotations

import copy
from typing import Dict, Optional

import numpy as np
from capri_mod.params import param_table
from capri_mod.data.definitions import capri_ms


def _ghg_total(env, res) -> float:
    """CAPRI's GGWP, the tax base: CH4 + N2O + CO2 from liming (supply_model.gms GWPTOT_, GWPCO2_ - CO2 from urea
    is reported, not taxed)."""
    return _ghg_parts(env, res)[0]


def _ghg_parts(env, res):
    """(GGWP, its enteric CH4, its manure N2O and indirect N2O on the loss cascade, its leaching N2O with the housing
    runoff's) of the accounts at a result, kt CO2-eq: the last three are the parts the regional NLP's own rows hold with
    supply.ghg_tax_form "capri_rows" (regional_nlp/gwp_rows.py: GWPCH4ENT_; GWPN2OMAN_, GWPN2OAPP_, GWPN2OGRA_ and
    GWPN2OAMM_'s manure term; GWPN2OLEA_)."""
    ind = env.compute_indicators(res)
    return (float(ind.ghg_ggwp), float(ind.ghg_enteric),
            float(getattr(ind, "ghg_rows_n2oman", 0.0)) + float(getattr(ind, "ghg_rows_n2oamm", 0.0)),
            float(getattr(ind, "ghg_rows_n2olea", 0.0)))


def _enteric_per_t_dm(env, region: str, animal: str, member: Optional[str] = None) -> Optional[Dict[str, float]]:
    """t CO2-eq per t of dry matter of each feed group fed to a cattle animal (None for other animals); with member, a
    CAPRI activity's own (2030 runs: CAPRI's p_emisFeed per MAACT, KNOWN_ISSUES K245), else the animal's."""
    from capri_mod.environmental.environmental_module import GWP_CH4
    fac = env._enteric_factors().get(animal)
    if not fac:
        return None
    ge = env.enteric_ge(fac, str(region), capri_ms(region))
    if not ge:
        return None
    if member is not None:
        ge = env.enteric_ge_member(fac, str(region), member, ge)
    from capri_mod.supply.equations.supply_model.methane import GWPCH4ENTaact_feedCoef
    k = GWPCH4ENTaact_feedCoef(float(fac["ym"]), GWP_CH4)       # CAPRI's p_emisFeed(CH4ENT) per Mcal, CO2-eq
    return {f: float(v) * k for f, v in ge.items()}


def ghg_coefficients(env, region: str, res, rations: Optional[dict]) -> dict:
    """Emission per unit of each regional column at the baseline solution (t CO2-eq per unit).

    Returns {"act": {activity: e}, "grass": e, "dairy": e, "cattle": {animal: e}, "genet": {(animal, option): e},
    "hist": {class: e}, "feed": {(animal, feed): e per t fresh matter of a flexible feed}, "pest": {crop: e per ha and
    unit of the yield factor (pest_yield_coefficients)}}."""
    out = {"act": {}, "grass": 0.0, "dairy": 0.0, "cattle": {}, "genet": {}, "hist": {}, "feed": {}, "pest": {},
           # the enteric CH4's part of each coefficient (the accounts' item by the same differences) and the data of
           # the NLP's GWPCH4ENT_ row (supply.ghg_tax_form "capri_rows"): the feeds' CO2-eq per t of dry matter of the
           # cattle, the tier-1 CH4 per head x GWP of the others, the fixed feeds' CO2-eq per head
           "ent": {"act": {}, "dairy": 0.0, "cattle": {}, "genet": {}, "hist": {}},
           "ent_dm": {}, "ent_dm_m": {}, "ent_head": {}, "fixed_ent": {},
           # the manure N rows' part (the same differences of the accounts' cascade items) of the activities', the
           # split and genetics columns' ("dairy", "cattle", "genet") and the ammonia options' coefficients, per unit
           # and per unit of M (share x heads)
           "man": {"act": {}, "mtech": {}},
           # GWPN2OLEA_'s part (the accounts' leaching N2O and the housing runoff's, the same differences)
           "lea": {"act": {}, "mtech": {}}}
    g0, e0, n0, l0 = _ghg_parts(env, res)
    acts = res.activities
    _ent_last = [0.0]
    _man_last = [0.0]
    _lea_last = [0.0]

    def diff(mutate, h):
        r1 = copy.copy(res)
        mutate(r1, h)
        g1, e1, n1, l1 = _ghg_parts(env, r1)
        _ent_last[0] = (e1 - e0) / h
        _man_last[0] = (n1 - n0) / h
        _lea_last[0] = (l1 - l0) / h
        return (g1 - g0) / h

    for a in acts.index:
        x = float(acts.get(a, 0.0) or 0.0)
        h = max(0.01 * abs(x), 0.01)

        def m(r1, h_, a=a):
            r1.activities = acts.copy()
            r1.activities[a] = float(acts[a]) + h_
        out["act"][a] = diff(m, h)
        out["ent"]["act"][a] = _ent_last[0]
        out["man"]["act"][a] = _man_last[0]
        out["lea"]["act"][a] = _lea_last[0]
    for fld, key in (("dairy_low_shift", "dairy"),):   # (and the grassland split until 7 November 2026)
        def m(r1, h_, fld=fld):
            setattr(r1, fld, float(getattr(res, fld, 0.0) or 0.0) + h_)
        out[key] = diff(m, 0.01)
        out["ent"][key] = _ent_last[0]
        out["man"][key] = _man_last[0]
        out["lea"][key] = _lea_last[0]
    for fld, key in (("cattle_shift", "cattle"), ("genetics_shift", "genet"), ("histosol_fallow", "hist")):
        base = dict(getattr(res, fld, None) or {})
        keys = set(base)
        if fld == "genetics_shift":
            keys |= set(((env.data.get("genetics_effects") or {}).get(region) or {}).keys())
        if fld == "histosol_fallow":
            keys |= {"crop", "grass"}
        if fld == "cattle_shift":
            # the cattle splits' keys; the member splits ("HFRS:rep", "CALV:male", ...) only when they are on
            from capri_mod.supply.supply_module import RegionalSupplyModel as _RSM
            _ms = bool(getattr(_RSM, "use_cattle_member_splits", False))
            keys |= {k for k in ((env.data.get("cattle_intensity") or {}).get(region) or {}) if _ms or ":" not in k}
        for k in keys:
            def m(r1, h_, fld=fld, k=k, base=base):
                d = dict(base)
                d[k] = float(d.get(k, 0.0) or 0.0) + h_
                setattr(r1, fld, d)
            out[key][k] = diff(m, 0.01)
            out["ent"][key][k] = _ent_last[0]
            out["man"].setdefault(key, {})[k] = _man_last[0]
            out["lea"].setdefault(key, {})[k] = _lea_last[0]
    # CAPRI's ammonia options (the manure and ammonia accounts in every EU solve): manure N2O per unit of an animal's option share, through the accounts'
    # loss cascade (housing/storage and application N2O on the N left after NH3 losses), per 1000 heads - so per
    # unit of the regional model's M (share x heads). The NH3 kept and the mineral N it displaces are priced in the supply
    # model from the option's own N saving (SupplyModel._tech_list).
    out["mtech"] = {}
    try:
        eff, s0 = env._manure_n2o_tech(region)
    except Exception:
        eff, s0 = {}, {}
    base_sh = dict(getattr(res, "manure_tech_shares", None) or {})
    base_subs = dict(getattr(res, "amm_subs", None) or {})
    for a in set(eff or {}) | set(s0 or {}):
        x = float(acts.get(a, 0.0) or 0.0)
        if x <= 1e-6:
            continue
        for t in set((eff or {}).get(a) or {}) | set((s0 or {}).get(a) or {}):
            def m(r1, h_, a=a, t=t):
                d = dict(base_sh)
                d[(a, t)] = float(d.get((a, t), (s0.get(a) or {}).get(t, 0.0)) or 0.0) + h_
                r1.manure_tech_shares = d
                # the sub-activities' own shares by the same step (the accounts' cascade takes them first)
                sb = {}
                for k_, v_ in base_subs.items():
                    if k_[0] == a and t in (v_.get("techs") or {}):
                        tt = dict(v_["techs"])
                        tt[t] = (float(tt[t][0]) + h_,) + tuple(tt[t][1:])
                        v_ = dict(v_, techs=tt)
                    sb[k_] = v_
                r1.amm_subs = sb
            out["mtech"][(a, t)] = diff(m, 0.01) / x
            out["man"]["mtech"][(a, t)] = _man_last[0] / x
            out["lea"]["mtech"][(a, t)] = _lea_last[0] / x
    out["pest"] = pest_yield_coefficients(res, diff)
    # cattle feeding: flexible feeds per t fresh matter on the feed columns; the fixed feeds per head on the animal
    for a, r in (rations or {}).items():
        e_dm = _enteric_per_t_dm(env, region, a)
        if not e_dm:
            continue
        fixed = 0.0
        for j, f in enumerate(r.feeds):
            e = float(e_dm.get(f, e_dm.get("_mean", 0.0))) * float(r.dm[j])        # t CO2-eq per t FM
            if r.flex[j]:
                out["feed"][(a, f)] = e
            else:
                fixed += e * float(r.x0[j]) / 1000.0                               # kg FM per head -> t
        if a in out["act"]:
            out["act"][a] += fixed
        out["ent_dm"][a] = dict(e_dm)
        out["fixed_ent"][a] = fixed
        # each CAPRI activity's own (2030 runs, K245): the GWP rows' feeding units with the supplements per member
        gm_ = (((env._enteric_factors().get(a) or {}).get("ge_m") or {}).get(str(region)) or {})
        if gm_:
            out["ent_dm_m"][a] = {m_: dict(_enteric_per_t_dm(env, region, a, m_) or e_dm) for m_ in gm_}
    from capri_mod.environmental.environmental_module import ANIMALS as _AN, GWP_CH4 as _gwp
    for a in _AN:
        try:
            out["ent_head"][a] = float(env._ch4_per_head("ent", region, a)) * _gwp      # kg CO2-eq per head
        except Exception:
            pass
    return out


def pest_yield_coefficients(res, diff) -> dict:
    r"""{crop: t CO2-eq per ha and unit of (v_yldPestFac - 1)}: the change of the tax base when the crop's in-solve
    yield factor moves (the pesticide module), at the baseline solution as the other columns' coefficients, by a
    finite difference of the accounts: the crop's output and its in-solve factor (SupplyResult.insolve_yield) moved
    together, so the accounts' crop residues and fixation move by CAPRI's rows (GWPN2OCRO_ l. 3718-3740, GWPN2OLEA_'s
    fixation and residue terms l. 3881-3905), the mineral N held (the regional model's purchases carry their own tax
    term). Crops of the pesticide module only (res.insolve_yield with supply.pest_disagg "agg5"). Departures from
    CAPRI: as the other coefficients, held at the baseline; GWPN2OFIX_ is outside the tax's base as in CAPRI (GWPN2O_ leaves N2OFIX out of GN2O and GGWP)."""
    from capri_mod.settings import current as _settings
    if str(_settings().get("supply.pest_disagg")) == "none":
        return {}
    isf = dict(getattr(res, "insolve_yield", None) or {})
    acts, go = res.activities, dict(getattr(res, "production", None) or {})
    out = {}
    for a, f in isf.items():
        X = float(acts.get(a, 0.0) or 0.0)
        if not X > 1e-6 or f"{a}.{a}" not in go:
            continue
        tf0 = float(f["tf"])

        def m(r1, h_, a=a, f=f, tf0=tf0):
            d = {k: dict(v) for k, v in isf.items()}
            d[a]["tf"] = tf0 + h_
            r1.insolve_yield = d
            g1 = dict(go)
            g1[f"{a}.{a}"] = float(go[f"{a}.{a}"]) * (1.0 + tf0 + h_) / (1.0 + tf0)
            r1.production = g1
        out[a] = diff(m, 0.01) / X
    return out
