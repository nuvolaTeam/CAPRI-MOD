r"""The regional NLP's buffer strips along water courses (CAPRI's envind/bufferStrips.gms, %ghgTechBuff%; the spec of
capri_mod/supply/abatement.py _buff_spec), and rotational grazing and biochar (envind/grassMiti.gms, biochar.gms;
_graz_biochar_spec, _graz_biochar_block): the columns v_Miti(cropMiti, class, NO3MAN | NO3SYN), their cost on the UAA
(GHG_Mit_Cost_) and CAPRI's row buffer_. The rows the strips share with the landscape features (LscpFeatWood_,
LscpFeatGrsy_, LscpFeatAll_, LscpFeatArea_) and the runoff factors the N loss cascade takes (RUNSURFN_, APPLN_: manure;
RUNTOTNETF_: mineral N) are written after both options' columns (regional_nlp/landscape.py _lscp_block).

In this project's notation, per region with the UAA U + (L - L0) (the current land, as the winter cover's uaaEqu,
K186), the shares v_k of the classes k in [0, MaxShare] per target (fixed at the initial share where it is MaxShare,
CAPRI's set_miti_bounds.gms l. 287-289):

    cost   = uaaEqu x sum_k [(costParLin_k + pmpParLin_k + dabat_k) v_k + 0.5 pmpParSqr_k v_k^2]
    rows   v_wide - v_narrow <= 0 (each target)

dabat_k is the calibration's linear term (CapriRegionalNLP.calibrate): the first-order condition at the initial share
with the model's own marginal value of the share in place of CAPRI's costsaving0 (DEP-30's rule, as the tillage
options): CAPRI's ini calibration run of the jul15 data has no buffer strips in its model (costsaving0 EPS, 0).
"""
from __future__ import annotations

import numpy as np


def fixed_at_initial(m0: float, ub: float) -> bool:
    """CAPRI's v_Miti.fx at IniShare where MaxShare - IniShare is 0 (supply/set_miti_bounds.gms l. 287-289 for the
    buffer strips, l. 340-342 for the landscape features)."""
    return not (float(ub) - float(m0))


class NLPBufferStripsBlock:
    """CapriRegionalNLP's buffer strip columns, cost and buffer_ rows (called by _abatement_block)."""

    def _uaa_equ(self, spec, y, uaa):
        """CAPRI's v_actLevl(uaaEqu): the base UAA plus the change of the land columns (the winter cover's form)."""
        import casadi as ca
        npk_ = spec.get("npk") or {}
        lc_ = [int(j) for j in (npk_.get("land_cols") or npk_.get("crop_cols") or []) if int(j) < self.n0]
        uaaEqu = (self._pv(uaa - float(sum(self.xb[j] for j in lc_))) + ca.sum1(y[lc_])) if lc_ else self._pv(uaa)
        return uaaEqu, lc_

    def _buffer_block(self, spec, y, obj, g_rows, lbg, ubg, lbx, ubx, new, nx0):
        import casadi as ca
        from capri_mod.supply.equations.supply_model.mitigation import GHG_Mit_Cost_catc, buffer_, LscpFeat_buffArea
        self._lscp = {}
        bs = spec.get("buff")
        if not bs or not bs.get("techs"):
            return obj
        T = bs["techs"]
        zb = ca.SX.sym("buff", len(T))
        uaa = float(bs["uaa"])
        uaaEqu, lc_ = self._uaa_equ(spec, y, uaa)
        _da = spec.get("dabat") or {}
        for k, t in enumerate(T):
            c1 = float(t["k1"]) + float(t["lin"]) + float(_da.get(("buff", t["tech"], t["targ"]), 0.0))
            obj = obj + GHG_Mit_Cost_catc(uaaEqu, self._pv(c1), self._pv(0.5 * float(t["sqr"])), zb[k])
        # buffer_: every wider class on land with each narrower one, per target (CAPRI's order of mitiTechBuff)
        for targ in sorted({t["targ"] for t in T}):
            ks = [k for k, t in enumerate(T) if t["targ"] == targ]
            for i, ki in enumerate(ks):
                for kj in ks[:i]:
                    g_rows.append(buffer_(zb[ki], zb[kj])); lbg.append(-np.inf); ubg.append(0.0)
        # the strips' area (twice: one strip serves both targets) for the rows shared with the landscape features, and
        # the runoff terms per target (regional_nlp/landscape.py _lscp_block)
        cy = [float(t["cropyld"]) for t in T]
        man = [k for k, t in enumerate(T) if t["targ"] == "NO3MAN"]
        syn = [k for k, t in enumerate(T) if t["targ"] == "NO3SYN"]
        self._lscp["buff"] = {
            "A": LscpFeat_buffArea([zb[k] for k in range(len(T))], [self._pv(c) for c in cy]),
            "A0": LscpFeat_buffArea([float(t["m0"]) for t in T], cy),
            "man": ([float(T[k]["no3mrun"]) for k in man], [zb[k] for k in man], [float(T[k]["m0"]) for k in man],
                    [float(T[k]["ub"]) for k in man]),
            "syn": ([float(T[k]["no3srun"]) for k in syn], [zb[k] for k in syn], [float(T[k]["m0"]) for k in syn]),
            "z": [zb[k] for k in range(len(T))], "techs": T}
        self._lscp["uaaEqu"] = uaaEqu
        o = nx0 + sum(int(v.shape[0]) for v in new)
        new.append(zb)
        lbx += [float(t["m0"]) if fixed_at_initial(t["m0"], t["ub"]) else 0.0 for t in T]
        ubx += [float(t["ub"]) for t in T]
        self.abat["buff"] = {"off": o, "techs": T, "uaa": uaa, "land_cols": lc_}
        return obj

    def _graz_biochar_block(self, spec, y, obj, lbx, ubx, new, nx0):
        """CAPRI's rotational grazing (envind/grassMiti.gms) and biochar (envind/biochar.gms), one column each: the
        share v_Miti(grasMiti, rotGraz, co2seq) of the grassland, v_Miti(uaarMiti, bioChar, co2seq) of the crops other
        than grassland, between 0 and MaxShare, the cost on that area (GHG_Mit_Cost_, supply_model.gms l. 5079-5082,
        5097-5098; mitigation.py GHG_Mit_Cost_till's form, the area the columns' levels). No other row of the regional
        model reads them: their soil carbon enters CAPRI's GWPCO2SEQ_ with v_Miti.l (l. 4073, 4078) and biochar's
        leaching effect enters LEACHN_ (l. 3424), the accounts' (environmental/nitrogen.py). The calibration's linear
        term puts each first-order condition at the initial share (DEP-30's rule), so the shares stay there unless a
        scenario pays for them."""
        import casadi as ca
        from capri_mod.supply.equations.supply_model.mitigation import GHG_Mit_Cost_till
        _da = spec.get("dabat") or {}
        self._gb_z = {}
        for key in ("graz", "biochar"):
            sp = spec.get(key)
            if not sp:
                continue
            z = ca.SX.sym(key, 1)
            area = self._lin(y, [(int(c_), 1.0) for c_ in sp["cols"]])
            c1 = float(sp["k1"]) + float(sp["lin"]) + float(_da.get((key,), 0.0))
            obj = obj + GHG_Mit_Cost_till(area, self._pv(c1), self._pv(0.5 * float(sp["sqr"])), z[0])
            self._gb_z[key] = (z[0], area, sp)                           # GWPCO2SEQ_'s terms (6), (7) (co2seq.py)
            o = nx0 + sum(int(v.shape[0]) for v in new)
            new.append(z)
            lbx += [0.0]; ubx += [float(sp["ub"])]
            self.abat[key] = {"off": o, "m0": float(sp["m0"]), "subs0": float(sp["subs0"]),
                              "area0": sum(float(self.xb[int(c_)]) for c_ in sp["cols"] if int(c_) < len(self.xb))}
        return obj

    def buff_outputs(self, x):
        """{(class, target): share} of the solution x, or {} without the buffer strips."""
        b_ = (getattr(self, "abat", None) or {}).get("buff")
        if not b_:
            return {}
        return {(t["tech"], t["targ"]): float(x[b_["off"] + k]) for k, t in enumerate(b_["techs"])}
