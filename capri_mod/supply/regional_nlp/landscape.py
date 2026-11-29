r"""The regional NLP's landscape features for biodiversity (CAPRI's envind/landscape.gms, %ghgTechBiod%; the spec of
capri_mod/supply/abatement.py _biod_spec): the columns v_Miti(cropMiti, feature, BioDiv) of the six features, their cost
on the UAA (GHG_Mit_Cost_, supply_model.gms l. 5052-5056), and, after both the buffer strips' (regional_nlp/
buffer_strips.py) and the features' columns, the rows they share (LscpFeatWood_, LscpFeatGrsy_, LscpFeatAll_,
LscpFeatArea_) and the runoff factors of the N loss cascade (RUNSURFN_, APPLN_: manure; RUNTOTNETF_: mineral N).

In this project's notation, per region with the UAA uaaEqu = U + (L - L0) and the features' shares w_f in [0, MaxShare]
(fixed at the initial share where it is MaxShare, set_miti_bounds.gms l. 340-342), the strips' area A = sum_k v_k
cropyld_k and A0 at the initial shares:

    cost   = uaaEqu x sum_f [(costParLin_f + pmpParLin_f + dabat_f) w_f + 0.5 pmpParSqr_f w_f^2]
    rows   A / 4 + sum_wood w <= max(0.06, A0 / 4 + sum_wood w0);  A / 4 + sum_grsy w <= max(0.06, A0 / 4 + sum_grsy w0)
           A / 2 + sum_f w <= max(0.1, A0 / 2 + sum_f w0)
           SETA_FLOOR + [(A - A0) / 2 + sum_f (w_f - w0_f)] x uaaEqu - (VSET + FALL) <= 0
    factor manure: 1 - sum_k no3mrun_k v_k(NO3MAN) - sum_f no3run_f w_f;  mineral N: 1 - sum_k no3srun_k v_k(NO3SYN) -
           sum_f no3run_f w_f

CAPRI's TotMit_ for the features (sum_f w_f + noc = 1, noc in [0, 1]) holds with noc as its slack, LscpFeatAll_ keeping
the sum far below 1; noc is not a column. The features' leaching effect (LEACHN_ l. 3423) is the accounts'
(environmental/nitrogen.py), as the tillage options' and biochar's; their soil carbon enters CAPRI's GWPCO2SEQ_
(l. 4054-4061), which the model does not have, and the carbon balance report (environmental/carbon_balance.py); their
erosion effect enters CARBERO_, which feeds nothing (register DEP-8), and the soil erosion report.

dabat_f is the calibration's linear term (CapriRegionalNLP.calibrate): the first-order condition at the initial share
with the model's own marginal value of the share in place of CAPRI's costsaving0 (DEP-30's rule, as the buffer strips):
CAPRI's ini calibration run of the jul15 data holds the features fixed at 0 (costsaving0 0).
"""
from __future__ import annotations

import numpy as np

from capri_mod.supply.regional_nlp.buffer_strips import fixed_at_initial


class NLPLandscapeBlock:
    """CapriRegionalNLP's landscape feature columns and cost, and the rows and factors shared with the buffer strips
    (called by _abatement_block after _buffer_block)."""

    def _biod_block(self, spec, y, obj, lbx, ubx, new, nx0):
        import casadi as ca
        from capri_mod.supply.equations.supply_model.mitigation import GHG_Mit_Cost_catc
        bd = spec.get("biod")
        if not bd or not bd.get("techs"):
            return obj
        T = bd["techs"]
        zd = ca.SX.sym("biod", len(T))
        uaa = float(bd["uaa"])
        uaaEqu = self._lscp.get("uaaEqu")
        lc_ = (self.abat.get("buff") or {}).get("land_cols")
        if uaaEqu is None:
            uaaEqu, lc_ = self._uaa_equ(spec, y, uaa)
            self._lscp["uaaEqu"] = uaaEqu
        _da = spec.get("dabat") or {}
        for k, t in enumerate(T):
            c1 = float(t["k1"]) + float(t["lin"]) + float(_da.get(("biod", t["tech"]), 0.0))
            obj = obj + GHG_Mit_Cost_catc(uaaEqu, self._pv(c1), self._pv(0.5 * float(t["sqr"])), zd[k])
        self._lscp["biod"] = {"z": [zd[k] for k in range(len(T))], "techs": T}
        o = nx0 + sum(int(v.shape[0]) for v in new)
        new.append(zd)
        lbx += [float(t["m0"]) if fixed_at_initial(t["m0"], t["ub"]) else 0.0 for t in T]
        ubx += [float(t["ub"]) for t in T]
        self.abat["biod"] = {"off": o, "techs": T, "uaa": uaa, "land_cols": lc_}
        return obj

    def _lscp_block(self, spec, y, g_rows, lbg, ubg, ubx):
        """CAPRI's LscpFeatWood_, LscpFeatGrsy_, LscpFeatAll_ (supply_model.gms l. 4250-4280) and LscpFeatArea_
        (l. 2324-2345: CAPRI's simulation runs; its condition a set-aside activity with a positive upper bound; the
        set-aside floor of the CAP 2023-2027 GAECs is not in the model, 0), and the factors self._buff_man (current,
        base, at the maximum shares) and self._buff_syn (current, base); nothing without either option."""
        import casadi as ca
        from capri_mod.supply.equations.landscape import MITI_TECH_WOOD, MITI_TECH_GRSY
        from capri_mod.supply.equations.supply_model.mitigation import (
            LscpFeatWood_, LscpFeatGrsy_, LscpFeatAll_, LscpFeatArea_)
        from capri_mod.supply.equations.supply_model.n_flow import RUNSURFN_buffFactor, RUNTOTNETF_buffFactor
        self._buff_man = None; self._buff_syn = None
        lp = getattr(self, "_lscp", None) or {}
        bf, bd = lp.get("buff"), lp.get("biod")
        if not bf and not bd:
            return
        A, A0 = (bf["A"], bf["A0"]) if bf else (0.0, 0.0)
        T = bd["techs"] if bd else []
        z = bd["z"] if bd else []
        iw = [k for k, t in enumerate(T) if t["tech"] in MITI_TECH_WOOD]
        ig = [k for k, t in enumerate(T) if t["tech"] in MITI_TECH_GRSY]
        w0 = [float(t["m0"]) for t in T]
        for lhs, lhs0, cap in ((LscpFeatWood_(A, [z[k] for k in iw]), LscpFeatWood_(A0, [w0[k] for k in iw]), 0.06),
                               (LscpFeatGrsy_(A, [z[k] for k in ig]), LscpFeatGrsy_(A0, [w0[k] for k in ig]), 0.06),
                               (LscpFeatAll_(A, z), LscpFeatAll_(A0, w0), 0.1)):
            g_rows.append(lhs); lbg.append(-np.inf); ubg.append(max(cap, float(lhs0)))
        setf = list(dict.fromkeys(int(j) for sp in (spec.get("buff"), spec.get("biod")) if sp
                                  for j in (sp.get("setf") or []) if int(j) < self.n0 and float(ubx[int(j)]) > 0))
        if setf:
            dA = (A - A0) / 2.0
            for k in range(len(T)):
                dA = dA + (z[k] - w0[k])
            g_rows.append(LscpFeatArea_(0.0, dA, lp["uaaEqu"], ca.sum1(y[setf])))
            lbg.append(-np.inf); ubg.append(0.0)
        # the runoff factors with both options' terms (n_flow.py RUNSURFN_buffFactor, RUNTOTNETF_buffFactor)
        e_ = [float(t["no3run"]) for t in T]
        ub_ = [float(t["ub"]) for t in T]
        bm = bf["man"] if bf else ([], [], [], [])
        bs = bf["syn"] if bf else ([], [], [])
        self._buff_man = (RUNSURFN_buffFactor([self._pv(e) for e in bm[0]], bm[1], [self._pv(e) for e in e_], z),
                          RUNSURFN_buffFactor(bm[0], bm[2], e_, w0),
                          RUNSURFN_buffFactor(bm[0], bm[3], e_, ub_))
        self._buff_syn = (RUNTOTNETF_buffFactor([self._pv(e) for e in bs[0]], bs[1], [self._pv(e) for e in e_], z),
                          RUNTOTNETF_buffFactor(bs[0], bs[2], e_, w0))

    def biod_outputs(self, x):
        """{feature: share} of the solution x, or {} without the landscape features."""
        b_ = (getattr(self, "abat", None) or {}).get("biod")
        if not b_:
            return {}
        return {t["tech"]: float(x[b_["off"] + k]) for k, t in enumerate(b_["techs"])}
