"""NOx of the environmental accounts: CAPRI's NOXMAN_, NOXAPP_, NOXGRA_ and NOXTOT_ (supply/supply_model.gms
l. 3526-3581; capri_mod/supply/equations/supply_model/air_water.py), and the animals' pass through CAPRI's N loss
cascade that the NOx and the leaching (nitrogen.py) share.

EnvironmentalModule's methods (a block mixin, capri_mod/utils/mixins.py); the module-level names they use are
environmental_module's, given to this module once environmental_module is loaded (inject_names); the annotations are
not evaluated.

Until 29 November 2026 the accounts reported no NOx (KNOWN_ISSUES K189): the cascade's NOx shares entered only the N
losses and the mineral N's indirect N2O.
"""
from __future__ import annotations


class NoxBlock:
    def _cascade_animals(self, region, acts, ms, wc, initial=False, fert_mrun=0.0, buff=1.0):
        """[(animal, level, t N excreted, [(weight, losses, shares, effects)])]: each animal's sub-activities through
        CAPRI's cascade (n_flow.py losses, CAPRI's v_emiLoss) at the current option shares ms (or the initial shares),
        the winter cover share wc (RUNSURFN_, APPLN_) and the buffer strips' factor buff (buff_factors); the weight of
        a sub-activity is its manure N's; animals without cascade data are left out. Moved from nitrogen.py
        _leach_animals on 29 November 2026, unchanged, so that the NOx and the leaching take one pass."""
        from capri_mod.supply import ammonia_techs as _at
        from capri_mod.supply.equations.supply_model import n_flow as _nf
        out = []
        tm = (getattr(self.par, "amm_tm", None) or {}).get(region, {})
        for a_ in ANIMALS:
            x_ = float(acts.get(a_, 0.0) or 0.0)
            subs = tm.get(a_) or []
            if x_ <= 0 or not subs or any(_at.cascade_data(sb) is None for sb in subs):
                continue
            n_a = self._n_excretion(region, a_) * x_ * 1000.0 / 1e3          # kg/head x 1000 heads -> t N
            sh = {t: v for (aa, t), v in (ms or {}).items() if aa == a_}
            items = []
            for sb in subs:
                w = float(sb["w"]) * float(sb.get("mrel", 1.0) or 1.0)
                s_ = {t["tech"]: t["ini"] for t in sb["techs"]}
                if not initial:
                    s_ = {t_: sh.get(t_, v_) for t_, v_ in s_.items()}
                f, rsurf, eff = _at.cascade_data(sb)
                m = 1.0 - param("WINTERCOV_NO3_REDUCTION") * wc - fert_mrun
                L = _nf.losses(f, rsurf, s_, eff, m_runsurf=(m, buff),
                               m_appl_run=(1.0 - param("WINTERCOV_NO3_REDUCTION") * wc) * buff)
                items.append((w, L, s_, eff))
            out.append((a_, x_, n_a, items))
        return out

    def _inhibitor_factor(self, region, shares, nmin, item):
        """The nitrification inhibitor's factor on an emission of mineral N (fert_side_effects.csv's item, as
        fert_side_factors: F = 1 - w + w (1 - lit) (1 + NMIN), w the option's share of mineral N); 1 without adoption
        or without the item in the region's data."""
        s = float((shares or {}).get("NITR_INH", 0.0) or 0.0)
        if not s > 0:
            return 1.0
        cls = type(self)
        if cls._FERT_SIDE is None:
            tab = _inputs.current().csv("fert_side_effects.csv", "abatement")
            cls._FERT_SIDE = {(r.region, r.technology, r.item): float(r.value) for r in tab.itertuples()}
        lit = cls._FERT_SIDE.get((region, "NITR_INH", item))
        if lit is None:
            return 1.0
        nm = float((nmin or {}).get("NITR_INH", 0.0) or 0.0)
        s = min(s, 1.0)
        w = (s / (1.0 + nm)) / (s / (1.0 + nm) + 1.0 - s)
        from capri_mod.supply.equations.ghgmiti import p_ghgMiti_othImpact_mitisyn       # ghgMiti.gms l. 552-555
        return p_ghgMiti_othImpact_mitisyn(lit, nm, w)

    def compute_nox(self, region, acts, nb, supply_result=None):
        """CAPRI's NOx from agriculture at a solution, kt NOx-N (air_water.py NOXMAN_, NOXTOT_min, NOXTOT_):
          nox_manure       NOXMAN_, housing and storage: sum over the animals of the cascade's L(NOX, Hous) + L(NOX,
                           Stor) at the solution's option shares and winter cover x the animal's manure N
          nox_application  NOXAPP_, L(NOX, Appl)
          nox_grazing      NOXGRA_, L(NOX, Graz)
          nox_mineral      the mineral N bought (nb's n_mineral_input) x GASTOTNETF_'s NOx share (netf_NOX of
                           n_cascade_region.csv) x the nitrification inhibitor's NOXSYN factor; CAPRI's report item
                           NOXSYN
          nox_total        NOXTOT_, their sum
        None without the cascade's data for the region. Departures from CAPRI: as NH3MAN_'s, without the lowNFeed,
        genet_eff and genet_yld factors on the manure N; of the fertiliser options' NOXSYN effects only the inhibitor's
        (fert_side_effects.csv holds no other), as the accounts' N2OSYN and NH3SYN."""
        from capri_mod.supply import n_cascade as _nc, n_leaching as _nl
        from capri_mod.supply.equations.supply_model import n_flow as _nf
        from capri_mod.supply.equations.supply_model.air_water import NOXMAN_, NOXTOT_, NOXTOT_min
        rs = _nl.capri_region(region)
        g = _nc.load()[1].get(rs) if rs else None
        if not g:
            return None
        _wc0, wc1 = self._winter_cover_now(region, supply_result)
        fs = getattr(supply_result, "fert_tech_shares", None) or {}
        nmin = getattr(supply_result, "fert_nmin", None) or {}
        s_nim = float(fs.get("NITR_INH_MAN", 0.0) or 0.0)
        e_mrun = 0.0
        if s_nim:
            from capri_mod.supply.supply_module import fert_side_value as _fsv
            v_ = _fsv(region, "NITR_INH_MAN", "NO3MRUN")
            e_mrun = 0.0 if v_ is None else _nl.fert_effect(v_, nmin.get("NITR_INH_MAN", 0.0))
        bf = self.buff_factors(region, supply_result)
        ms = getattr(supply_result, "manure_tech_shares", None) or {}
        man = app = gra = 0.0
        for a_, x_, _n, items in self._cascade_animals(region, acts, ms, wc1, fert_mrun=s_nim * e_mrun,
                                                        buff=bf["man"][1]):
            W = sum(w for w, *_ in items)
            if not W > 0:
                continue
            e_a = self._n_excretion(region, a_)
            man += NOXMAN_(sum(w * (L[("NOX", "Hous")] + L[("NOX", "Stor")]) for w, L, *_ in items) / W, e_a, x_)
            app += NOXMAN_(sum(w * L[("NOX", "Appl")] for w, L, *_ in items) / W, e_a, x_)
            gra += NOXMAN_(sum(w * L[("NOX", "Graz")] for w, L, *_ in items) / W, e_a, x_)
        nf = _nf.netf(g, float(g.get("run_surf", 0.0)))
        M_kt = float(nb.get("n_mineral_input", 0.0) or 0.0) / 1000.0                          # t N -> kt N
        mineral = NOXTOT_min(nf["NOX"] * self._inhibitor_factor(region, fs, nmin, "NOXSYN"), M_kt)
        return {"nox_manure": man, "nox_application": app, "nox_grazing": gra, "nox_mineral": mineral,
                "nox_total": NOXTOT_(man + app + gra, mineral)}
