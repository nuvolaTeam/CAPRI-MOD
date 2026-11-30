r"""CAPRI's options on applied manure (target N2OMAN) in the regional model: fertiliser timing on manure (FERTTIME), with
the inhibitor on manure (NITR_INH; abatement.py _manure_inhibitor_params) the targFertMan options of the Green Deal
group (envind/ghgMiti.gms l. 112-141).

RegionalSupplyModel's methods (a block mixin as abatement.py's); the module-level names they use are supply_module's,
given to this module once supply_module is loaded (capri_mod.utils.mixins.inject_names).

CAPRI's fertiliser timing on manure (envind/ghgMiti.gms l. 126-141, 508-511, 557-565; supply/supply_model.gms):
  - its N2OMAN entries are its N2OSYN ones but QEmitt, which is NOC's, so NMAN = 0 (no effect on the N the crops
    take up; CAPRI: "from the literature review we do not have information on the impact to nitrogen use efficiency");
  - MaxShare = 1 - the grazing share of the manure N, as the inhibitor's;
  - its effects are CAPRI's literature review's on the application N2O, NOx and NH3 and on the manure's runoff and
    leaching (othImpact N2OAPP, NOXAPP, NH3APP, NO3MRUN, NO3MLEA; fert_side_effects.csv FERTTIME_MAN), which enter the
    loss cascade (RUNSURFN_, APPLN_, LEACHN_) and so the manure N the crops get (manExportOrAppl_: MANN x (1 -
    GasRunTot)): where application NH3 rises by more than the runoff falls, the manure keeps less N.
"""
from __future__ import annotations

from capri_mod.params import param
from capri_mod.settings import setting
from capri_mod.units import M_N2O, M_N2O_N
from capri_mod.data.definitions import capri_ms
from capri_mod.supply.equations.ghgmiti import p_ghgMiti_maxShare_N2OMAN, p_ghgMiti_pmpParsqr

#: the model's name of the option (fert_side_effects.csv, SupplyResult.fert_tech_shares)
FERTTIME_MAN = "FERTTIME_MAN"
#: the othImpact items of the options on applied manure: the cascade's keys -> fert_side_effects.csv's items
MAN_ITEMS = {"N2O": "N2OAPP", "NH3": "NH3APP", "NOX": "NOXAPP", "mrun": "NO3MRUN", "mlea": "NO3MLEA"}


class ManureTimingBlock:
    #: CAPRI's fertiliser timing on manure an option of the regional model (S575); false: not (the model until 30
    #: November 2026)
    fert_timing_manure = setting("supply.fert_timing_manure")

    def _manure_option_effects(self, tech, nman):
        """CAPRI's othImpact of an option on applied manure (tech: NITR_INH_MAN or FERTTIME_MAN) per item, 1 - (1 -
        lit)(1 + NMAN) (envind/ghgMiti.gms l. 557-565; n_leaching.fert_effect), keyed as the cascade takes them
        (MAN_ITEMS); 0 where the region's data has no entry."""
        from capri_mod.supply.n_leaching import fert_effect
        from capri_mod.supply.regional_supply.tables import fert_side_value
        out = {}
        for k_, it in MAN_ITEMS.items():
            v_ = fert_side_value(self.data.region_id, tech, it)
            out[k_] = 0.0 if v_ is None else float(fert_effect(v_, nman))
        return out

    def _manure_max_share(self, techs, man_d):
        """The options on applied manure's maximum share, 1 - the grazing share of the manure N (envind/ghgMiti.gms l.
        117-121 and 135-140; equations/ghgmiti.py p_ghgMiti_maxShare_N2OMAN): over the animals' base manure N, with the
        ammonia data's grazing shares."""
        base = self._base_levels()
        tot = graz = 0.0
        for a, subs in techs.items():
            if a not in self.acts:
                continue
            mn = float(man_d.get(a, 0.0) or 0.0) * float(base.get(a, 0.0) or 0.0)
            g = sum(s_["w"] * s_["g"] for s_ in subs)
            tot += mn; graz += mn * g
        return p_ghgMiti_maxShare_N2OMAN(graz, tot)

    def _manure_timing_params(self, rows_acts=()):
        r"""CAPRI's fertiliser timing on applied manure for this region (target N2OMAN), or None where it is not an
        option (FERTTIME not active, no national entry with costParLin > 0, no manure cascade data or MaxShare 0):
        {"nman": 0, "smax", "S0", "slope", "beta_capri", "oi", "v_tax", "man_d"}, costs in EUR per t of manure N.

        CAPRI's GAMS (envind/ghgMiti.gms l. 126-141):

        * --- introduce better timing of fertilizer application also for manure

        * --- we assume the same costs as for better timing of mineral fertilizers
          p_ghgMiti(RALL,"cropMiti","ferttime","N2OMAN",mitiInfo) $ (not sameas(mitiInfo,"qemitt")) = p_ghgMiti(RALL,"cropMiti","ferttime","N2OSYN",mitiInfo);

        * --- from the literature review we do not have information on the impact to nitrogen use efficiency
          p_ghgMiti(RALL,"cropMiti","ferttime","N2OMAN","qemitt") = p_ghgMiti(RALL,"cropMiti","noc","N2OMAN","qemitt");

        * --- better timing can be applied to applied manure but not to manure fallen on pastures during grazing
          p_ghgMiti(RALL,"cropMiti","ferttime","N2OMAN","maxShare")
                 $ sum((MAACT,R_RAGG(Rall,NUTS0)),data(RALL,MAACT,"LEVL","BAS") * data(RALL,MAACT,"MANN","BAS"))
               = 1
               - sum((MAACT,R_RAGG(Rall,NUTS0)),p_Nemidat(NUTS0,MAACT,"N","TypeShare","GRAZ") * data(RALL,MAACT,"LEVL","BAS") * data(RALL,MAACT,"MANN","BAS"))
               / sum((MAACT,R_RAGG(Rall,NUTS0)),data(RALL,MAACT,"LEVL","BAS") * data(RALL,MAACT,"MANN","BAS"));
          p_ghgMiti(RALL,"cropMiti","noc","N2OMAN",mitiInfo) = p_ghgMiti(RALL,"cropMiti","noc","N2OSYN",mitiInfo);
          mitiTech_map(RALL,"cropMiti","ferttime","N2OMAN") = mitiTech_map(RALL,"cropMiti","ferttime","N2OSYN");

        and its calibration (the 'alternative approach', l. 885-916, 1028-1046, 1061-1071): relSubs1 1.2 and relSubs0
        0.2 (the 0.8 / 0 case needs NMAN, p_ghgMiti_relSubs' has_effect), pmpParSqr = costParLin (relSubs1 -
        relSubs0) / MaxShare + the saving term, 0 with NMAN 0 (p_ghgMiti_pmpParsqr), and beta = costParLin (relSubs0 -
        1) - pmpParSqr x 0 + 0 (pmpParlin_fertTechNoSD with NMAN 0).

        In this project's notation: k1 = costParLin, smax = MaxShare, S0 = relSubs0 x k1 (the option's built linear
        cost), slope = pmpParSqr, beta_capri = CAPRI's beta less k1 (relSubs0 - 1), the increment of the linear cost
        in CAPRI's form (supply.fert_option_cal "capri"; 0 here). oi: othImpact per cascade item (MAN_ITEMS). v_tax:
        EUR per t of excreted manure N treated under CAPRI's emission tax (_manure_timing_tax_value). Departures from
        CAPRI: the grazing shares the ammonia data's (as the inhibitor's)."""
        if not bool(type(self).fert_timing_manure):
            return None
        from capri_mod.supply.regional_supply.tables import active_technologies, fert_option_table
        _ms = capri_ms(self.data.region_id)
        ft = next((t for t in fert_option_table().get(_ms, []) if str(t.option).upper() == "FERTTIME"), None)
        act_ = active_technologies()
        if ft is None or (act_ is not None and "FERTTIME" not in act_):
            return None
        k1 = float(ft.costParLin) if ft.costParLin == ft.costParLin else 0.0
        if not k1 > 0:
            return None
        ctx = self._amm_context()
        if ctx is None:
            return None
        techs, man_d, nh3, sub = ctx
        from capri_mod.supply import ammonia_techs as _at
        if not any(_at.cascade_data(s_) is not None for ss in techs.values() for s_ in ss):
            return None                       # its effects are the cascade's; without cascade data it has none
        smax = self._manure_max_share(techs, man_d)
        if smax <= 0:
            return None
        from capri_mod.supply.equations.ghgmiti import p_ghgMiti_relSubs, pmpParlin_fertTechNoSD
        nman = 0.0                                                   # QEmitt(N2OMAN) = NOC's (l. 131-132)
        r1, r0 = p_ghgMiti_relSubs(smax, False, param("MITI_RELSUBS1"), param("MITI_RELSUBS0"),
                                   param("MITI_RELSUBS1_ADOPTED"), has_effect=nman > 0)
        S0, slope = r0 * k1, p_ghgMiti_pmpParsqr(k1, r1, r0, smax, 0.0)
        beta_capri = pmpParlin_fertTechNoSD(k1, r0, slope, 0.0, nman, 0.0) - k1 * (r0 - 1.0)
        oi = self._manure_option_effects(FERTTIME_MAN, nman)
        tax = float(getattr(self.seen, "ghg_tax", 0.0) or 0.0)
        v_tax = self._manure_timing_tax_value(tax, oi, techs, man_d, rows_acts) if tax > 0 else 0.0
        return {"nman": nman, "smax": smax, "S0": S0, "slope": slope, "beta_capri": beta_capri, "oi": oi,
                "v_tax": v_tax, "man_d": man_d, "k1": k1}

    def _manure_timing_tax_value(self, tax, oi, techs, man_d, rows_acts=()) -> float:
        """CAPRI's emission tax on fertiliser timing on manure: EUR per t of excreted manure N treated, the tax on the
        emissions it changes, from the loss cascade at the base option shares and winter cover, at share 1 against 0:
        the direct N2O at application, the indirect N2O of the NOx at application (EF4) and of the surface runoff (EF5),
        x 44/28 x GWP(N2O), weighted over the region's animals by their base manure N; the indirect N2O of its NH3 is
        the NLP's (the NH3 kept in its cascade, regional_nlp/abatement.py). rows_acts: the animals whose manure N2O is
        the NLP's own row (supply.ghg_tax_form "capri_rows"), left out. REGISTERED: the leaching part (NO3MLEA on
        LEACHN_'s manure term) is left out, as the inhibitor's tax value leaves out its runoff and leaching; the
        per-unit value is the cascade's difference at share 1 (it is linear in the share but for N2O's base after NH3
        and NOx)."""
        from capri_mod.environmental.environmental_module import EF_SOIL_N2O_INDIRECT, GWP_N2O
        from capri_mod.supply import ammonia_techs as _at
        k = M_N2O / M_N2O_N * GWP_N2O
        ef5 = param("EF5_LEACHING_N2O")
        base = self._base_levels()
        wc0 = float((self._winter_cover_shares() or (0.0, 0.0))[0])
        fert1 = (float(oi.get("mrun", 0.0)), {g: float(oi.get(g, 0.0)) for g in ("NH3", "NOX", "N2O")})
        e = lambda L: L[("N2O", "Appl")] + EF_SOIL_N2O_INDIRECT * L[("NOX", "Appl")] + ef5 * L[("N", "RunSurf")]
        tot = dv = 0.0
        for a, subs in techs.items():
            mN = float(man_d.get(a, 0.0) or 0.0); x = float(base.get(a, 0.0) or 0.0)
            if a not in self.acts or mN <= 0 or x <= 0:
                continue
            tot += mN * x
            if a in rows_acts:
                continue
            for s_ in subs:
                if _at.cascade_data(s_) is None:
                    continue
                sh0 = {t["tech"]: t["ini"] for t in s_["techs"]}
                w_ = float(s_["w"]) * float(s_.get("mrel", 1.0) or 1.0)
                dv += mN * x * w_ * (e(_at.cascade(s_, sh0, wc0, 1.0, fert=fert1)) - e(_at.cascade(s_, sh0, wc0, 1.0)))
        if tot <= 0:
            return 0.0
        return -tax * k * dv / tot                   # a saving where the emissions fall

    def _nlp_manure_options_spec(self, out):
        """The regional NLP's options on applied manure (out["mni"]: the inhibitor on manure, out["mto"]: fertiliser
        timing on manure), with each option's othImpact for the loss cascade ("oi")."""
        rows_acts = set((out.get("amm") or {}).get("man_rows") or ())
        al = list(self.acts)
        nip = self._manure_inhibitor_params(rows_acts=rows_acts, in_cascade=bool(out.get("amm")))
        if nip is not None:
            out["mni"] = {"w": [(al.index(a_), float(m_)) for a_, m_ in nip["man_d"].items()
                                if a_ in self.acts and float(m_ or 0.0) > 0],
                          "nman": float(nip["nman"]), "smax": nip["smax"], "S0": nip["S0"], "slope": nip["slope"],
                          "vtax": nip["v_tax"], "beta_capri": nip.get("beta_capri"),
                          "oi": self._manure_option_effects("NITR_INH_MAN", float(nip["nman"]))}
            self.ev.nlp_nip = nip
        mtp = self._manure_timing_params(rows_acts=rows_acts) if out.get("amm") else None
        if mtp is not None:
            out["mto"] = {"w": [(al.index(a_), float(m_)) for a_, m_ in mtp["man_d"].items()
                                if a_ in self.acts and float(m_ or 0.0) > 0],
                          "nman": 0.0, "smax": mtp["smax"], "S0": mtp["S0"], "slope": mtp["slope"],
                          "vtax": mtp["v_tax"], "beta_capri": mtp["beta_capri"], "oi": mtp["oi"]}
        self.ev.nlp_mto = mtp
        return out
