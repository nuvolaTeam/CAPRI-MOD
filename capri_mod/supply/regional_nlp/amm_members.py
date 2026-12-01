r"""CAPRI's ammonia options and anaerobic digestion on each CAPRI cattle activity's own herd in the regional NLP
(DEP-9's gap G2a; supply.amm_member_herds).

An option's share is CAPRI's v_Miti(RUNR, MAACT, tech) per CAPRI activity (ammonia_tech_model.csv's sub-activities,
e.g. DCOL and DCOH under the model's DCOW). CAPRI charges it per place of that activity and lets it keep the N of that
activity's manure:

CAPRI's GAMS, GHG_Mit_Cost_'s activity level of an animal option (supply/supply_model.gms l. 5033-5044):

        *         - and all needs to be multiplied by activity levels
        *
                * [   sum(A $ (p_technFact(RUNR,PACT,"LEVL",A) $ AACT(PACT)),
                      v_actLevl(RUNR,PACT,A)
        *                 consider that costs are expressed per animal stock (HEAD) not flow (LEVL) in GAINS data
                      * ( (p_animProdDays(RUNR,PACT,"T")/365)                  $ (not SupplTech(allMitiTech))
        *                 Dry Matter consumption times Fat share of Dry matter = Fat consumption
                        + (p_animReq(RUNR,PACT,"T","DRMA" %addtimedim%) * p_animProdDays(RUNR,PACT,"T") / 1000
                            * p_emisFeed(RUNR,PACT,"T",allMitiTech,"ShrOfDM")) $ ( (sameas(allMitiTech,"Line_Tot") or sameas(allMitiTech,"Nitr_Tot") or sameas(allMitiTech,"3NOP_Tot"))
                                                                                 $ catact(PACT)
                                                                                 $ mitiTech_map(MSACT,PACT,allMitiTech,"CH4ENT")))
                         )

CAPRI's GAMS, manExportOrAppl_ (supply/supply_model.gms l. 954-970):

               manExportOrAppl_(RUNR,FOUT) $ SUM( MAACT $ p_technFact(RUNR,MAACT,"LEVL","T"),1) ..

                       v_manExportOrAppl(RUNR,FOUT)
                   =E=
                       SUM( MAACT $ p_technFact(RUNR,MAACT,"LEVL","T"),

                             v_actLevl(RUNR,MAACT,"T") * %data%(RUNR,MAACT,FOUT,"Y") * (p_technFact(RUNR,MAACT,FOUT,"T")+1.)
                           * (1-v_emiLoss(RUNR,MAACT,"N","GasRunTot") $ SAMEAS(FOUT,"MANN"))
        $iftheni.lnf7 %ghgAbatement%==on
        *                                          -- considering a possible modification by mitigation option lowNFeed
                           * (1 + v_Miti(RUNR,MAACT,"lowNFeed","N2OEXCR")*p_ghgMiti(RUNR,MAACT,"lowNFeed","othImpact","MANN") $ SAMEAS(FOUT,"MANN"))
        *                                          -- considering a possible modification by mitigation option rumFedEff
                           * (1 + v_Miti(RUNR,MAACT,"genet_eff","rumFedEff")*p_ghgMiti(RUNR,MAACT,"genet_eff","othImpact","MANN") $ SAMEAS(FOUT,"MANN"))
        *                                          -- considering a possible modification by mitigation option mlkYld
                           * (1 + v_Miti(RUNR,MAACT,"genet_yld","mlkYld")*p_ghgMiti(RUNR,MAACT,"genet_yld","othImpact",FOUT) $ PACT_TO_Y(MAACT,"COMI"))
        $endif.lnf7
                           * 0.001)  ;

Notation: the model holds CAPRI's cattle activities as members of five model animals, x_m = s_m X + sum_k E_mk z_k,
with herd variables h_m >= 0 tied to them (regional_nlp/problem.py). For a sub-activity of member m of animal a:

  places  P_m = stock_s w_s (X0 / h_m0) h_m: the places of CAPRI's activity, proportional to its level (CAPRI's
          v_actLevl(MAACT) x DAYS / 365), equal to the form of before (stock_s w_s X, w_s the sub-activity's share of
          the model animal's units at CAPRI's 2030 levels) at the base, X0 and h_m0 the animal's and the member's base
          herds
  manure  N_m = sc_a rel_m h_m (1 + sum_o d_mo v_mo): the member's manure N (sc_a the animal's N per unit of the loss
          fraction per head, rel_m the member's manure N per head over the animal's from the regional problem's manure
          row, supply/supplement_members.py member_manure_rel; d_mo and v_mo the relative change of the member's manure
          N and the share of the options tied to its manure, MANURE_TIED: the low-N feed with
          supply.lownfeed_per_member, genet_eff with supply.genetics_per_member), plus the animal's other option
          columns' manure N (those per model animal) at the sub-activity's base manure weight mrel_s w_s

Departures from CAPRI: the options' factors on MANN added, not multiplied (CAPRI: (1 + v_lowNFeed p_lowNFeed)(1 +
v_genet_eff p_genet_eff); the cross term v_l v_g p_l p_g is left out, as in the model's manure rows, which are linear
in the option columns); genet_yld's manure effect per model animal (off in the Green Deal: ghgTechMYld 0); the
sub-activities' loss cascade parameters per GAINS category as CAPRI's (atModel_to_PACT).
"""
from __future__ import annotations

from capri_mod.settings import current as _settings


class NLPAmmMembersBlock:
    """CapriRegionalNLP's ammonia sub-activities on the members' herds (the abatement block and the GWP rows use it)."""

    def _amm_members_init(self, spec):
        """Before the abatement block: {(animal, sub-activity key): {"u": the member's feeding unit, "rel": its manure
        N per head over the animal's, "h0": its base herd, "X0": the animal's base herd, "lown": [(share index, d_m)]
        of the low-N feed, "fac": [(share index, d_m)] of every option tied to the member's manure (the low-N feed,
        genet_eff)}}, or {} (setting off, no member herds, an animal whose members' manure is not known)."""
        from capri_mod.supply.supplement_members import MANURE_TIED
        self._amm_mem = {}
        am = spec.get("amm") or {}
        self._amm_spec = am
        mh = getattr(self, "_hx_mem", None) or {}
        mrel = spec.get("mann_rel_members") or {}
        if not am or not mh or not bool(_settings().get("supply.amm_member_herds")):
            return
        units = getattr(self, "feed_units", None) or {}
        sm = getattr(self, "suppm", None)
        lown, fac = {}, {}
        for k, v in enumerate((sm or {}).get("vars") or []):
            if v["o"] in MANURE_TIED and float(v.get("dm", 0.0) or 0.0):
                fac.setdefault((v["a"], v["m"]), []).append((k, float(v["dm"])))
                if v["o"] == "lowNFeed":
                    lown.setdefault((v["a"], v["m"]), []).append((k, float(v["dm"])))
        for a, subs in (am.get("subs") or {}).items():
            if a not in self.act_idx or a not in mrel:
                continue
            X0 = float(self.xb[self.act_idx[a]])
            for sub in subs:
                m = str(sub["key"]).partition("|")[2]
                u = f"{a}|{m}"
                if u not in mh or m not in mrel[a] or u not in units:
                    continue
                h0 = float(sum(float(v_) * float(self.xb[int(c_)]) for c_, v_ in units[u][2]))
                if not (h0 > 0 and X0 > 0):
                    continue
                self._amm_mem[(a, sub["key"])] = {"u": u, "rel": float(mrel[a][m]), "h0": h0, "X0": X0,
                                                  "lown": lown.get((a, m), []), "fac": fac.get((a, m), [])}

    def _amm_herd(self, a, sub, y):
        """The sub-activity's herd in the model animal's heads (GHG_Mit_Cost_'s v_actLevl; its places are this x
        stock_s): w_s (X0 / h_m0) h_m on the member's herd, else w_s X (the model animal's herd x the base share)."""
        e = (getattr(self, "_amm_mem", None) or {}).get((a, sub["key"]))
        if e is None:
            return self._pv(float(sub["w"])) * y[self.act_idx[a]]
        return self._pv(float(sub["w"]) * e["X0"] / e["h0"]) * self._hx_mem[e["u"]]

    def _amm_heads(self, a, sub, y, rest=None):
        """The sub-activity's manure-equivalent heads (its manure N over the animal's N per head, sc_a): rel_m h_m (1 +
        sum_o d_mo v_mo) on the member's herd (the options tied to its manure, "fac"), plus mrel_s w_s x rest (the
        animal's other columns' manure heads: the options per model animal) where given; else mrel_s w_s X (rest None)
        or mrel_s w_s rest (the animal's manure-equivalent heads)."""
        e = (getattr(self, "_amm_mem", None) or {}).get((a, sub["key"]))
        wm = self._pv(float(sub.get("mrel", 1.0) or 1.0) * float(sub["w"]))
        if e is None:
            return wm * (y[self.act_idx[a]] if rest is None else rest)
        h = self._hx_mem[e["u"]]
        n = self._pv(e["rel"]) * h
        sm = getattr(self, "suppm", None)
        for k, d_m in e["fac"]:
            n = n + self._pv(e["rel"] * d_m) * h * sm["s"][k]
        return n if rest is None else n + wm * rest

    def amm_member_terms(self, a, sub):
        """(x_g, x_d, x_m) of the sub-activity on the member's herd for the GWP rows (gwp_rows.N2OMAN_rows): its manure
        heads of the composition alone, rel_m h_m, with the low-N feed (GWPN2OLEA_'s term d), rel_m h_m (1 + d_m v_m),
        and with every option tied to its manure (the low-N feed and genet_eff), rel_m h_m (1 + sum_o d_mo v_mo); None
        where the sub-activity is not on a member's herd."""
        e = (getattr(self, "_amm_mem", None) or {}).get((a, sub["key"]))
        if e is None:
            return None
        h = self._hx_mem[e["u"]]
        x_g = self._pv(e["rel"]) * h
        x_d = x_m = x_g
        sm = getattr(self, "suppm", None)
        for k, d_m in e["lown"]:
            x_d = x_d + self._pv(e["rel"] * d_m) * h * sm["s"][k]
        for k, d_m in e["fac"]:
            x_m = x_m + self._pv(e["rel"] * d_m) * h * sm["s"][k]
        return x_g, x_d, x_m

    def amm_member_outputs(self, x):
        """{(animal, sub-activity key): {"herd": the activity's herd in the animal's heads (w_s X0 h_m / h_m0), "heads":
        its manure-equivalent heads (rel_m h_m (1 + sum_o d_mo v_mo)), "X": the animal's herd}} at the solution x, for
        the accounts (amm_record._amm_record, SupplyResult.amm_subs), or None."""
        import numpy as np
        mem = getattr(self, "_amm_mem", None) or {}
        if not mem:
            return None
        yv = np.asarray(self.f_y(x)).ravel()
        am = (getattr(self, "_man_rows_data", None) or {}).get("am") or getattr(self, "_amm_spec", None) or {}
        subs = {(a, s["key"]): s for a, ss in (am.get("subs") or {}).items() for s in ss}
        sm = getattr(self, "suppm", None)
        out = {}
        for k, e in mem.items():
            sub = subs.get(k)
            if sub is None:
                continue
            # the values at x of _amm_heads' terms (no new parameter symbols once the problem is built)
            h = float(self._value_at(self._hx_mem[e["u"]], x))
            n = e["rel"] * h
            for j_, d_m in e["fac"]:
                n += e["rel"] * d_m * h * float(self._value_at(sm["s"][j_], x))
            out[k] = {"herd": float(sub["w"]) * e["X0"] * h / e["h0"], "heads": n,
                      "X": float(yv[self.act_idx[k[0]]])}
        return out
