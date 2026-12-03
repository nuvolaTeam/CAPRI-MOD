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
    def _cascade_animals(self, region, acts, ms, wc, initial=False, fert_mrun=0.0, buff=1.0, fert_appl=None,
                         reference=None):
        """[(animal, level, t N excreted, [(weight, losses, shares, effects)])]: each animal's sub-activities through
        CAPRI's cascade (n_flow.py losses, CAPRI's v_emiLoss) at the current option shares ms (or the initial shares),
        the winter cover share wc (RUNSURFN_, APPLN_) and the buffer strips' factor buff (buff_factors); the weight of
        a sub-activity is its manure N's; animals without cascade data are left out. Moved from nitrogen.py
        _leach_animals on 29 November 2026, unchanged, so that the NOx and the leaching take one pass. fert_mrun,
        fert_appl: the options on applied manure's terms (manure_option_terms): the runoff term in RUNSURFN_'s and
        APPLN_'s runoff factor (l. 3283-3286, 3309-3312; until 30 November 2026 in RUNSURFN_'s alone) and APPLN_'s
        application terms by gas (l. 3319-3326). reference (None: the accounts' baseline, ghg.py _gases_at_reference):
        each animal with the cascade's data takes CAPRI's 2030 reference losses (_reference_gas_losses) as one item of
        weight 1, no options, where the table has the animal (K189)."""
        from capri_mod.supply import ammonia_techs as _at
        from capri_mod.supply.equations.supply_model import n_flow as _nf
        out = []
        self._manure_n2o_tech(region)                 # loads CAPRI's sub-activities (ammonia_tech_model.csv)
        tm = (getattr(self.par, "amm_tm", None) or {}).get(region, {})
        ref = self._reference_gas_losses(region) if (self._gases_at_reference() if reference is None else reference) \
            else {}
        for a_ in ANIMALS:
            x_ = float(acts.get(a_, 0.0) or 0.0)
            subs = tm.get(a_) or []
            if x_ <= 0 or not subs or any(_at.cascade_data(sb) is None for sb in subs):
                continue
            n_a = self._n_excretion(region, a_) * x_ * 1000.0 / 1e3          # kg/head x 1000 heads -> t N
            if a_ in ref:
                out.append((a_, x_, n_a, [(1.0, ref[a_], {}, {})]))
                continue
            sh = {k[1]: v for k, v in (ms or {}).items() if len(k) == 2 and k[0] == a_}
            items = []
            for sb in subs:
                # the sub-activity's manure weight: at the solution on the member's herd (_option_shares), else its
                # base share x its manure N per head over the animal's
                w = (ms or {}).get((a_, sb["key"], None))
                w = float(sb["w"]) * float(sb.get("mrel", 1.0) or 1.0) if w is None else float(w)
                s_ = {t["tech"]: t["ini"] for t in sb["techs"]}
                if not initial:
                    # the sub-activity's own shares where the solution has them (CAPRI's v_Miti per MAACT), else the
                    # animal's (the sub-activities' weighted mean)
                    s_ = {t_: (ms or {}).get((a_, sb["key"], t_), sh.get(t_, v_)) for t_, v_ in s_.items()}
                f, rsurf, eff = _at.cascade_data(sb)
                m = 1.0 - param("WINTERCOV_NO3_REDUCTION") * wc - fert_mrun
                L = _nf.losses(f, rsurf, s_, eff, m_runsurf=(m, buff), m_appl_run=m * buff, fert_appl=fert_appl)
                items.append((w, L, s_, eff))
            out.append((a_, x_, n_a, items))
        return out

    def _leach_animals(self, region, acts, ms, wc, initial=False, fert_mrun=0.0, buff=1.0, fert_appl=None):
        """Per animal (t N excreted, RunSurf, GasRunTot, sum over the application options of no3mlea x share, RunHous) through
        CAPRI's cascade at the current option shares ms (or the initial shares), the sub-activities weighted by their
        manure N; animals without cascade data are left out. buff: the buffer strips' factor of RUNSURFN_ and APPLN_
        (buff_factors); fert_mrun, fert_appl: the options on applied manure's terms (manure_option_terms). Moved from
        nitrogen.py on 3 December 2026, the housing runoff added (CAPRI's NO3RUN_ on RunTot)."""
        from capri_mod.supply.n_leaching import APPL
        out = []
        # the cascade's pass (nox.py _cascade_animals, shared with the NOx account), accumulated in the order of
        # this method until 29 November 2026
        for _a, _x, n_a, items in self._cascade_animals(region, acts, ms, wc, initial=initial, fert_mrun=fert_mrun,
                                                       buff=buff, fert_appl=fert_appl):
            W = RS = GR = AG = RH = 0.0
            for w, L, s_, eff in items:
                W += w
                RS += w * L[("N", "RunSurf")]
                RH += w * L[("N", "RunHous")]
                GR += w * L[("N", "GasRunTot")]
                AG += w * sum(float(eff.get((t_, "no3mlea"), 0.0)) * float(s_.get(t_, 0.0)) for t_ in APPL)
            if W > 0:
                out.append((n_a, RS / W, GR / W, AG / W, RH / W))
        return out

    def manure_option_terms(self, region, supply_result):
        """The options on applied manure at a solution (the inhibitor on manure NITR_INH_MAN, fertiliser timing on
        manure FERTTIME_MAN; SupplyResult.fert_tech_shares) for the cascade: (sum_o s_o othImpact_o NO3MRUN, {gas: sum_o
        s_o othImpact_o <gas>APP}, sum_o s_o othImpact_o NO3MLEA), othImpact = 1 - (1 - lit)(1 + NMAN) (envind/
        ghgMiti.gms l. 557-565, NMAN SupplyResult.fert_nmin's: the inhibitor's, timing's 0)."""
        from capri_mod.supply import n_leaching as _nl
        from capri_mod.supply.supply_module import fert_side_value as _fsv
        fs = getattr(supply_result, "fert_tech_shares", None) or {}
        nmin = getattr(supply_result, "fert_nmin", None) or {}
        mrun, mlea, appl = 0.0, 0.0, {"NH3": 0.0, "NOX": 0.0, "N2O": 0.0}
        for tech in ("NITR_INH_MAN", "FERTTIME_MAN"):
            s_ = float(fs.get(tech, 0.0) or 0.0)
            if not s_ > 0:
                continue
            nm = float(nmin.get(tech, 0.0) or 0.0)
            oi = lambda item: 0.0 if _fsv(region, tech, item) is None else _nl.fert_effect(_fsv(region, tech, item), nm)
            mrun += s_ * oi("NO3MRUN")
            mlea += s_ * oi("NO3MLEA")
            for g in appl:
                appl[g] += s_ * oi(f"{g}APP")
        return mrun, appl, mlea

    @staticmethod
    def _option_shares(supply_result) -> dict:
        """The ammonia options' shares of a solution for the cascade's pass: {(animal, option): the sub-activities'
        weighted mean} (manure_tech_shares) and {(animal, sub-activity, option): the sub-activity's share} (amm_subs,
        where the solution has them), and {(animal, sub-activity, None): its manure weight per unit of the animal's
        herd} where the solution holds it on the member's herd (amm_subs "wn"; supply.amm_member_herds, DEP-9's gap
        G2a; _cascade_animals)."""
        ms = dict(getattr(supply_result, "manure_tech_shares", None) or {})
        for (a_, key), d in (getattr(supply_result, "amm_subs", None) or {}).items():
            for t_, v in (d.get("techs") or {}).items():
                ms[(a_, key, t_)] = float(v[0])
            if d.get("wn") is not None:
                ms[(a_, key, None)] = float(d["wn"])
        return ms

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

    def manure_cascade_shares(self, region, acts, supply_result=None, initial=False):
        """{animal: {(gas, stage): share of the excreted manure N}} through CAPRI's loss cascade at the solution's
        option shares (or CAPRI's initial shares), winter cover, the options on applied manure and buffer strips: the
        animal's sub-activities weighted by their manure N (v_emiLoss of HOUSN_, STORN_, APPLN_, GRAZN_; n_flow.py
        losses). Gases N2O, NH3, NOX; stages Hous, Stor, Appl, Graz; and ("N", "RunHous"), the housing runoff (RUNHOUSN_,
        the accounts' indirect N2O of gases.gms l. 751-752, KNOWN_ISSUES K226). None without the cascade's data for the
        region."""
        from capri_mod.supply import n_cascade as _nc, n_leaching as _nl
        rs = _nl.capri_region(region)
        g = _nc.load()[1].get(rs) if rs else None
        if not g:
            return None
        _wc0, wc1 = self._winter_cover_now(region, supply_result)
        # the options on applied manure at the solution, none at CAPRI's initial shares (IniShare 0)
        mrun, appl, _ = self.manure_option_terms(region, supply_result) if not initial else (0.0, None, 0.0)
        bf = self.buff_factors(region, supply_result)
        ms = self._option_shares(supply_result)
        out = {}
        for a_, _x, _n, items in self._cascade_animals(region, acts, ms, _wc0 if initial else wc1, initial=initial,
                                                        fert_mrun=mrun, buff=bf["man"][1], fert_appl=appl):
            W = sum(w for w, *_ in items)
            if not W > 0:
                continue
            out[a_] = {(gas, st): sum(w * L[(gas, st)] for w, L, *_ in items) / W
                       for gas in ("N2O", "NH3", "NOX") for st in ("Hous", "Stor", "Appl", "Graz")}
            out[a_][("N", "RunHous")] = sum(w * L[("N", "RunHous")] for w, L, *_ in items) / W
        return out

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
        mrun, appl, _ = self.manure_option_terms(region, supply_result)
        bf = self.buff_factors(region, supply_result)
        ms = self._option_shares(supply_result)
        man = app = gra = 0.0
        for a_, x_, _n, items in self._cascade_animals(region, acts, ms, wc1, fert_mrun=mrun, buff=bf["man"][1],
                                                        fert_appl=appl):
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
