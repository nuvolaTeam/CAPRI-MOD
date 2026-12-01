r"""The regional model's record of CAPRI's ammonia options and anaerobic digestion at a solution (moved from
capri_mod/supply/abatement.py on 1 December 2026, with the sub-activities on the members' herds, DEP-9's gap G2a):
the N kept and the NH3 saved per unit of the model animal, the options' cost, the reported shares and the
sub-activities' record for the income and the accounts (SupplyResult.amm_subs).

RegionalSupplyModel's methods (a block mixin as abatement.py's); the module-level names they use are supply_module's,
given to this module once supply_module is loaded (capri_mod.utils.mixins.inject_names).

The sub-activity's weights per unit of the model animal's herd X (CAPRI's v_actLevl(MAACT) and its manure N,
GHG_Mit_Cost_ and manExportOrAppl_; regional_nlp/amm_members.py): its share of the animal's units ws and its manure
weight wn, the base share w and w x mrel (ammonia_tech_model.csv) or, on the member's herd at the solution, herd / X
and heads / X.
"""
from __future__ import annotations


def _sub_weights(sub, e=None):
    """(ws, wn) of a sub-activity: its share of the model animal's units and its manure weight per unit of the animal's
    herd, the base w and w x mrel, or herd / X and heads / X on the member's herd at the solution (e)."""
    if e and float(e.get("X", 0.0) or 0.0) > 0:
        return float(e["herd"]) / float(e["X"]), float(e["heads"]) / float(e["X"])
    return float(sub["w"]), float(sub["w"]) * float(sub["mrel"])


class AmmRecordBlock:
    """The regional model's record of the ammonia options at a solution."""

    def _amm_record(self, shares: dict, fert=None, buff=(1.0, 1.0), mem=None):
        """Accounts for given shares {(animal, sub): {tech: share}} (missing: base shares):
        N relief and NH3 saved per activity unit, extra cost per unit, reported shares (share
        of the animal's units) and the shares for the next linearisation. fert: the options on applied manure's
        cascade terms at the solution (ammonia_techs.cascade's fert), buff: the buffer strips' factor (now, base), as
        the NLP's manure N kept (manExportOrAppl_). mem: the sub-activities on the members' herds at the solution
        (supply.amm_member_herds; regional_nlp/amm_members.py amm_member_outputs: {(animal, sub): {"herd", "heads",
        "X"}}): their share of the animal's units herd / X and manure weight heads / X in place of the base share w and
        w x mrel (SupplyResult.amm_subs "w" and "wn")."""
        from capri_mod.supply import ammonia_techs as _at
        self.ev.animal_n_relief, self.res.animal_nh3_saved, self.res.manure_tech_shares = {}, {}, {}
        self.res.animal_n_kept = {}
        self.res.amm_subs = {}
        self.ev.amm_cost = {}
        ctx = self._amm_context()
        if ctx is None:               # no N balance this solve: base shares, for reporting
            for a, subs in self._manure_techs().items():
                if a in self.acts:
                    for s in subs:
                        for t in s["techs"]:
                            k = (a, t["tech"])
                            self.res.manure_tech_shares[k] = self.res.manure_tech_shares.get(k, 0.0) + s["w"] * t["ini"]
            return
        techs, man_d, nh3, sub = ctx
        wc0, wc1 = self._winter_cover_shares()
        last = {}
        for a, subs in techs.items():
            mN, f = float(man_d.get(a, 0.0) or 0.0), float(nh3.get(a, 0.0) or 0.0)
            if a not in self.acts or mN <= 0 or f <= 0:
                continue
            sc = self._amm_scale(subs, mN, f)
            saved = cost = nh3s = 0.0
            for s in subs:
                ini = _at.initial(s)
                sh = dict(ini); sh.update(shares.get((a, s["key"]), {}))
                last[(a, s["key"])] = sh
                e_ = (mem or {}).get((a, s["key"]))
                ws, wn = _sub_weights(s, e_)
                nsc = wn * sc if e_ else s["w"] * sc * s["mrel"]       # the sub-activity's manure N at risk
                # the income report's accounting cost (CAPRI's costParLin, costParSqr at the sub-activity's shares)
                self.res.amm_subs[(a, s["key"])] = {
                    "w": ws, "wn": wn, "stock": float(s["stock"]),
                    "techs": {t["tech"]: (float(sh[t["tech"]]), float(t["k1"]), float(t.get("k2", 0.0)),
                                          float(t.get("rev", 0.0))) for t in s["techs"]}}
                # N kept in the manure (CAPRI's GasRunTot through the cascade) and the NH3 part of it
                saved += nsc * (_at.loss(s, ini, wc0, buff[1]) - _at.loss(s, sh, wc1, buff[0], fert))
                nh3s += nsc * (_at.nh3(s, ini, wc0, buff[1]) - _at.nh3(s, sh, wc1, buff[0], fert))
                cost += ws * s["stock"] * _at.cost(s, sh)
                for t in s["techs"]:
                    k = (a, t["tech"])
                    self.res.manure_tech_shares[k] = self.res.manure_tech_shares.get(k, 0.0) + ws * sh[t["tech"]]
            if abs(saved) > 0 or abs(nh3s) > 0:
                self.ev.animal_n_relief[a] = sub * saved
                self.res.animal_n_kept[a] = saved
                self.res.animal_nh3_saved[a] = nh3s
            self.ev.amm_cost[a] = cost
        self.sv.amm_last = last
