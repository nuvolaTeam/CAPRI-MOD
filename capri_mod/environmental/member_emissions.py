r"""The emissions per CAPRI activity of the environmental accounts (DEP-9's E4b): each animal's enteric and manure CH4,
manure N2O, NH3, NOx and the indirect N2O of its manure N per CAPRI activity (the cattle members, CAPRI's activity of
the other animals), the accounts' own terms split so that the activities add up to each animal's item.

EnvironmentalModule's methods (a mixin; the module-level names are environmental_module's, capri_mod.utils.mixins
inject_names). The equations are the accounts' (CAPRI's GAMS in their functions' docstrings):

  CH4ENT   GWPCH4ENT_ per CAPRI activity (supply/supply_model.gms l. 3051-3069, methane.py GWPCH4ENTaact_feed): the
           member's own ration (SupplyResult.member_feed_t, its dry matter at the animal's dry matter share per feed)
           x GE x Ym, the animal's nitrate factor, the member's supplements' factor (ev.supp_ch4_members, DEP-53) or
           the animal's; an animal fed outside the regional model: its heads x the per head factor, by the members'
           heads
  CH4MAN   GWPCH4MAN_ (l. 3111-3117, 3134-3148): x_m x EMISCALC x rel'_m (the members' own per level, per stall-year until 9 December 2026,
           _member_ch4man_delta's profile; 1 without it), and the anaerobic digestion's change of the accounts split
           by sub-activity: x EMISCALC GWP (F1 / F0 - 1) = x EMISCALC GWP sum_m w_m (b0_m - s1_m) k_m / F0
           (ghg.py _ad_ch4_factor's terms)
  N2OMAN, NH3MAN, NOXMAN, NOXAPP, NOXGRA, N2OAMM   the loss cascade per sub-activity (nox.py _cascade_animals: HOUSN_,
           STORN_, APPLN_, GRAZN_ on v_emiLoss), the animal's manure N (on the manure-equivalent heads of the splits and
           genetics) x the sub-activity's manure weight w_m / W x its losses L_m: the accounts' items (compute_indicators,
           compute_nox) are the same sums with the weighted mean shares sum_m w_m L_m / W

Units as the accounts': kt CO2-eq (CH4ENT, CH4MAN, N2OMAN, N2OAMM), kt NH3 (NH3MAN), kt N (NOX*, MANN). The manure N
items only in the cascade form (environment.manure_n_form "cascade"); an animal without the cascade's data takes the
accounts' reference shares (CAPRI's manure N2O factors by stage, its NH3 manure share) over its activities by heads.

Departures from CAPRI: the accounts' (none added here); the anaerobic digestion's change is on the animal's heads x its
per head factor, as the accounts book it.
"""
from __future__ import annotations

import pandas as pd

from capri_mod.params import param
from capri_mod.units import M_N2O, M_N2O_N, M_NH3, M_NH3_N


class MemberEmissionsBlock:
    """EnvironmentalModule's emissions per CAPRI activity."""

    def _activity_heads(self, region, supply_result, acts) -> dict:
        """{animal: {CAPRI activity: level}}: the cattle members' activity levels at the solution (SupplyResult.member_levels),
        else the animal's one CAPRI activity (its ammonia sub-activity, ammonia_tech_model.csv) or the animal itself."""
        tm = (getattr(self.par, "amm_tm", None) or {}).get(region, {})
        mem = getattr(supply_result, "member_levels", None) or {}
        out = {}
        for a in ANIMALS:
            x = float(acts.get(a, 0.0) or 0.0)
            if x <= 0:
                continue
            ms = {m: float(v) for (a_, m), v in mem.items() if a_ == a}
            if ms:
                out[a] = ms
            else:
                subs = tm.get(a) or []
                out[a] = {(str(subs[0]["key"]).partition("|")[2] if len(subs) == 1 else a): x}
        return out

    def _ad_ch4_parts(self, region, animal, ms, s0) -> dict:
        """{CAPRI activity: its part of F1 / F0 - 1} of the anaerobic digestion's factor on manure CH4 (_ad_ch4_factor's
        terms: w (b0 - s1) k / F0 per sub-activity); {} without AD for the animal."""
        from capri_mod.settings import current as _cur
        subs = [sb for sb in ((getattr(self.par, "amm_tm", None) or {}).get(region, {}).get(animal) or []) if sb.get("ad")]
        if not subs:
            return {}
        s1 = float(ms.get((animal, "AD_AnCh"), s0.get("AD_AnCh", 0.0)) or 0.0)
        b0 = float(s0.get("AD_AnCh", 0.0) or 0.0)
        per_sub = bool(_cur().get("supply.amm_member_herds"))
        F0, parts = 0.0, {}
        for sb in subs:
            w = float(sb["w"]) * float(sb.get("mrel", 1.0) or 1.0)
            if per_sub and (animal, sb["key"], None) in ms:
                w = float(ms[(animal, sb["key"], None)])
                b0 = next((float(t["ini"]) for t in sb["techs"] if t["tech"] == "AD_AnCh"), b0)
                s1 = float(ms.get((animal, sb["key"], "AD_AnCh"), b0) or 0.0)
            lg, r = sb["ad"]
            act = sb["key"].partition("|")[2]
            k = 0.0 if (self.ad_dairy_ch4 == "capri" and act in CAPMOD_MEMBERS["DCOW"]) else (1.0 - r) / lg
            F0 += w * (1.0 - b0 * k)
            parts[act] = parts.get(act, 0.0) + w * (b0 - s1) * k
        return {m: v / F0 for m, v in parts.items()} if F0 > 0 else {}

    def member_emissions(self, region, supply_result, acts, acts_c, casc_sh) -> dict:
        """{(animal, CAPRI activity): {item: value}} at the region's solution (module docstring). acts: the animals'
        levels (the enteric and manure CH4's), acts_c: the manure-equivalent heads (the manure N items'), casc_sh: the
        cascade's shares (compute_indicators' _casc_sh; None outside the cascade form)."""
        from capri_mod.supply.equations.supply_model import methane as _ch4m
        from capri_mod.supply.equations.supply_model import n2o as _n2o
        from capri_mod.supply.equations.supply_model.air_water import NOXMAN_
        from capri_mod.data.definitions import MS_CODE
        heads = self._activity_heads(region, supply_result, acts)
        out = {(a, m): {} for a, ms in heads.items() for m in ms}
        # enteric CH4
        _ns = getattr(self.ev, "nitrate_share_now", None) or {}
        _sc = ((getattr(self.ev, "supp_ch4", None) or {}).get(region) or {})
        _smr = ((getattr(self.ev, "supp_ch4_members", None) or {}).get(region) or {})
        fdm = getattr(supply_result, "feed_dm", None) or {}
        ft = getattr(supply_result, "feed_t", None) or {}
        mft = getattr(supply_result, "member_feed_t", None) or {}
        ctry = MS_CODE.get(str(region)[:2], str(region)[:2]) + "000000"
        for a, ms in heads.items():
            X = float(acts.get(a, 0.0) or 0.0)
            _sf = float(_sc.get(a, 1.0))
            _nf = max(0.0, 1.0 - param("NITRATE_CH4_REDUCTION") * float(_ns.get(a, 0.0)))
            fac = self._enteric_factors().get(a) if fdm.get(a) else None
            ge = self.enteric_ge(fac, str(region), ctry) if fac else None    # the region's own in a 2030 run (K245)
            mdm = {}
            for (a_, m_, f_), t_ in mft.items():
                tt = float((ft.get(a_) or {}).get(f_, 0.0) or 0.0)
                if a_ == a and tt > 0:
                    mdm.setdefault(m_, {})[f_] = float(t_) * float(fdm[a_][f_]) / tt
            smm = _smr.get(a)
            for m, x_m in ms.items():
                if ge and m in mdm:
                    gm = self.enteric_ge_member(fac, str(region), m, ge)        # the CAPRI activity's own (K245)
                    kg = sum(float(d) * 1000.0 * float(gm.get(f, gm.get("_mean", 0.0))) for f, d in mdm[m].items())
                    v = _ch4m.GWPCH4ENTaact_feed(kg, fac["ym"], _nf, smm.get(m, smm["_other"]) if smm else _sf)
                elif ge and len(ms) == 1:
                    kg = sum(float(d) * 1000.0 * float(ge.get(f, ge.get("_mean", 0.0))) for f, d in fdm[a].items())
                    v = _ch4m.GWPCH4ENTaact_feed(kg, fac["ym"], _nf, _sf)
                else:
                    v = _ch4m.GWPCH4ENT_(x_m * 1000.0, _ch4m.GWPCH4ENTaact_(self._ch4_per_head("ent", region, a), _nf,
                                                                            _sf))
                out[(a, m)]["CH4ENT"] = v * GWP_CH4
        # manure CH4: the members' own per level (the profile, as _member_ch4man_delta) and the AD's change
        from capri_mod.settings import current as _settings
        prof = self.data.get("ration_members") if hasattr(self, "data") else None
        use_prof = bool(prof) and bool(_settings().get("supply.cattle_member_terms"))
        from capri_mod.policy.premium_response import model_splits
        spl = model_splits(self.data, region) if use_prof else {}
        _ms = getattr(supply_result, "manure_tech_shares", None) or {}
        _msx = self._option_shares(supply_result)
        _s0 = self._manure_n2o_tech(region)[1] if _ms else {}
        for a, ms in heads.items():
            ef = self._ch4_per_head("man", region, a)
            X = float(acts.get(a, 0.0) or 0.0)
            mem = (prof.get((region, a)) or {}) if use_prof else {}
            sp = spl.get(a) or {}
            rel = {m: 1.0 for m in ms}
            # the members' own factors where the solution has the members' herds (heads per CAPRI activity); an animal
            # reported as itself (no member herds: a regional model's first solve, whose split columns wait for its
            # duals, livestock.py _dairy_calibrate_from_duals) keeps its own factor, the members' at their base shares
            # (5 December 2026: a one-loop 2030 run had left IT200000 and ES410000 out of the environmental table,
            # KeyError 'DCOW')
            if mem and set(mem) == set(sp) and set(ms) <= set(mem):
                den = sum(float(sh) * float(mem[m].get("ghg_CH4MAN", 1.0)) for m, (sh, _E) in sp.items())
                if den > 0:
                    rel = {m: float(mem[m].get("ghg_CH4MAN", 1.0)) / den for m in ms}
            ad = self._ad_ch4_parts(region, a, _msx, _s0.get(a, {})) if _ms else {}
            for m, x_m in ms.items():
                v = _ch4m.GWPCH4MAN_(x_m * 1000.0, ef * rel.get(m, 1.0)) * GWP_CH4
                if m in ad:
                    v += _ch4m.GWPCH4MAN_miti(X, ef, GWP_CH4, 1.0 + ad[m])
                out[(a, m)]["CH4MAN"] = v
        # the manure N through the loss cascade per sub-activity
        if casc_sh is not None:
            _wc0, wc1 = self._winter_cover_now(region, supply_result)
            mrun, appl, _ = self.manure_option_terms(region, supply_result)
            bf = self.buff_factors(region, supply_result)
            ef5 = param("EF5_LEACHING_N2O")
            tm = (getattr(self.par, "amm_tm", None) or {}).get(region, {})
            nx = getattr(supply_result, "nitrate_n_extra", None) or {}
            lv = getattr(supply_result, "activities", None)
            lv = {} if lv is None else lv
            done = set()
            for a, x_, _n, items in self._cascade_animals(region, acts_c, _msx, wc1, fert_mrun=mrun, buff=bf["man"][1],
                                                          fert_appl=appl):
                W = sum(w for w, *_ in items)
                if not W > 0 or a not in heads:
                    continue
                done.add(a)
                e_a = self._n_excretion(region, a)
                kt_n = e_a * x_ * 1000.0 / 1e6
                for sb, (w, L, *_r) in zip(tm.get(a) or [], items):
                    m = str(sb["key"]).partition("|")[2]
                    if (a, m) not in out:
                        m = next(iter(heads[a]))
                    f = w / W
                    r = out[(a, m)]
                    n2o = kt_n * f * (L[("N2O", "Hous")] + L[("N2O", "Stor")] + L[("N2O", "Appl")]
                                      + L[("N2O", "Graz")] + L[("N", "RunHous")] * ef5)
                    nh3_n = (kt_n + float(nx.get(a, 0.0)) * float(lv.get(a, 0.0) or 0.0) / 1000.0) * f * sum(
                        L[("NH3", st)] for st in ("Hous", "Stor", "Appl", "Graz"))
                    nox = {"NOXMAN": NOXMAN_(f * (L[("NOX", "Hous")] + L[("NOX", "Stor")]), e_a, x_),
                           "NOXAPP": NOXMAN_(f * L[("NOX", "Appl")], e_a, x_),
                           "NOXGRA": NOXMAN_(f * L[("NOX", "Graz")], e_a, x_)}
                    r["MANN"] = r.get("MANN", 0.0) + kt_n * f
                    r["N2OMAN"] = r.get("N2OMAN", 0.0) + n2o * M_N2O / M_N2O_N * GWP_N2O
                    r["NH3MAN"] = r.get("NH3MAN", 0.0) + nh3_n * M_NH3 / M_NH3_N
                    for k, v in nox.items():
                        r[k] = r.get(k, 0.0) + v
                    r["N2OAMM"] = r.get("N2OAMM", 0.0) + _n2o.GWPN2OAMM_(nh3_n * M_NH3 / M_NH3_N,
                                                                       EF_SOIL_N2O_INDIRECT, GWP_N2O) \
                        + _n2o.GWPN2OAMM_N(sum(nox.values()), EF_SOIL_N2O_INDIRECT, GWP_N2O)
            # the animals without the cascade's data: the accounts' reference shares (CAPRI's factors of manure N2O by
            # stage, the NH3 manure share), over the animal's CAPRI activities by their heads; no NOx (as compute_nox)
            fac3 = (self._nh3_factors().get(region) or {}).get("manure_share", {})
            for a, ms in heads.items():
                x_c = float(acts_c.get(a, 0.0) or 0.0)
                if a in done or x_c <= 0:
                    continue
                kt_n = self._n_excretion(region, a) * x_c * 1000.0 / 1e6
                mf = self._manure_n2o_factor(region, a)
                shr = float(fac3.get(a, 0.0) or 0.0)
                nh3_n = (kt_n + float(nx.get(a, 0.0)) * float(lv.get(a, 0.0) or 0.0) / 1000.0) * shr
                X = sum(ms.values())
                for m, x_m in ms.items():
                    f = x_m / X if X > 0 else 0.0
                    r = out[(a, m)]
                    r["MANN"] = kt_n * f
                    r["N2OMAN"] = kt_n * f * (sum(mf) if mf is not None else 0.0) * M_N2O / M_N2O_N * GWP_N2O
                    r["NH3MAN"] = nh3_n * f * M_NH3 / M_NH3_N
                    r["N2OAMM"] = _n2o.GWPN2OAMM_(nh3_n * f * M_NH3 / M_NH3_N, EF_SOIL_N2O_INDIRECT, GWP_N2O)
        return out
