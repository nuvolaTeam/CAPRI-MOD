r"""The regional NLP's land-use change estimation and its LULUCF emissions under a carbon price on GLUC (CAPRI's
supply/supply_model.gms l. 2428-2479, 4000-4009, 4712-4724; the spec of capri_mod/supply/luc_nlp_spec.py).

CAPRI's GAMS (supply/supply_model.gms l. 2430-2432, 2438-2441, 2446-2450, 2454-2460, 2466-2468, 2475-2476):

    e_landTypes_to_LUclass(runr,LUclass) ..
       v_actLevl(runr,LUclass,"T") =E= sum(LandTypesAll, p_shFstInSec(runr,LUclass,LandTypesAll)
                                                        *v_actLevl(runr,LandTypesAll,"T"));
    e_luClassFinal(runr,LUclass1) ..
       v_actLevl(runr,LUClass1,"T")
       =E=  (sum(luc_to_luClass(lucPos,LUclass1),v_actLevl(runr,LUCpos,"T")*p_lucAnnualFac_sup(lucPos)) ) ;
    e_luClassInitial(runr,LUclass)  $ p_lucPrior("initialLandUse",runr,LUclass,"T")..
      sum(luc_from_luClass(lucPos,LUclass),v_actLevl(runr,LUCpos,"T")*p_lucAnnualFac_sup(lucPos))
      / (p_lucPrior("initialLandUse",runr,LUclass,"T"))
      =E=  1;
    e_FocLUC(runr,LUCpos)..
    v_derivativeOfLogDensity(runr,LUCpos)
    + v_derivativeOfLogDensSlak(runr,LUCpos)
    + SUM(LUC_TO_LUclass(LUCpos,LUclass1),v_dualOfLUCtoCurClass(runr,LUclass1))
    + SUM(LUC_FROM_LUclass(LUCpos,LUclass),v_dualOfLUCfromIniClass(runr,LUclass))
    =E= 0;
    e_derivativeOfGammaLUC(runr,LUCpos) $ [p_lucPrior("distributionFamily",runr,LUCpos,"T") eq gammaDensity]..
        v_derivativeOfLogDensity(runr,LUCpos)
        =E= -p_lucPrior("beta",runr,LUCpos,"T") + (p_lucPrior("alpha",runr,LUCpos,"T")-1) * 1/v_actLevl(runr,LUCpos,"T");
    e_lowerBoundLUC(runr,LUCpos) ..
        v_actLevl(runr,LUCpos,"T") =G= p_lucPrior("lower",runr,LUCpos,"T");

and the objective's carbon price on GWPLUC_'s total (l. 4712-4724; capri_mod/supply/equations/supply_model/lulucf.py
GWPLUC_, the rows of the transitions' gases; CO2SEQ is priced by regional_nlp/co2seq.py):

    - sum(ghgs,p_carbonTax(RUNR,ghgs,"perton") * ( v_CO2EquEmis(RUNR,ghgs) * p_globWarmPot(ghgs) - p_carbonTax(RUNR,ghgs,"refGWP")))

In this project's notation, per region: the free transitions x_j = m_j z_j (m_j the prior mode; the spike densities'
transitions are fixed at their modes, prep_sim_luc.gms l. 411-413, and not variables: constants of the balances), the
duals mu_c of the final classes and lambda_c of the initial ones, the final
classes F_c(L) = CAPRI's 2030 class + sum_t p_shFstInSec(c, t) (L_t - L0_t) of the land market's columns L:

    final     sum_j To_cj f_j m_j z_j = F_c(L)                    (scaled by max(1, F_c at the base))
    initial   sum_j From_cj f_j m_j z_j = I_c                     (the first class's left out, below)
    FOC       1 - z_j + m_j z_j (mu_t(j) + lambda_f(j)) / (alpha_j - 1) = 0
    cost     += p_carbonTax(GLUC) x GLUC(x, L, F_hist)            (kt CO2-eq x EUR per t = 1000 EUR)

The FOC is CAPRI's e_FocLUC with e_derivativeOfGammaLUC substituted, multiplied by x_j / (alpha_j - 1) (beta_j m_j =
alpha_j - 1 at the prior's mode): equivalent where x_j > 0 (its lower bound 1e-8, e_lowerBoundLUC), and without the
division IPOPT could not evaluate at a trial point near 0. The duals are determined up to a common shift (mu + k,
lambda - k) and one balance is implied by the others (the land total, fixed by e_artoBal): the first class's initial
dual is held at 0 and its balance left out, as the market's estimation (capri_mod/market/luc.py). v_derivativeOfLogDensSlak
is fixed at 0 in CAPRI's simulations (prep_sim_luc.gms l. 378; widen_bounds.gms frees it only on infeasibility) and
not a variable here. The objective leaves out CAPRI's refGWP (the reference's GLUC, a constant). The rows' coefficients
are CAPRI's (environmental/lulucf.py supply_coefficients); the idled histosols' share of the drained organic soils'
rows is v_Miti = F / (share x the class's area) of the histosol columns F (supply/abatement.py _histosol_columns).

Departures from CAPRI (register DEP-8): the final classes F_c(L) move CAPRI's 2030 classes by the model's land change
(the model's base land types are its own). The priors are CAPRI's (environmental/luc.py, luc_priors_2030.csv).
"""
from __future__ import annotations

import numpy as np


class NLPLucBlock:
    """CapriRegionalNLP's land-use change columns, rows and GLUC price (called by the problem's constructor)."""

    def _luc_block(self, spec, X, y, obj, g_rows, lbg, ubg, lbx, ubx):
        import casadi as ca
        from capri_mod.environmental.lulucf import supply_coefficients, unit_accounts
        from capri_mod.market.luc import LU_CLASSES
        from capri_mod.supply.equations.supply_model.land import e_landTypes_to_LUclass
        self.luc = None
        ls = spec.get("luc")
        if not ls:
            return X, obj
        pv = self._pv
        pri = ls["pri"]
        m = np.asarray(pri["level_cal"], float)
        a1 = np.asarray(pri["alpha"], float) - 1.0
        fac = np.asarray(pri["fac"], float)
        To, Fr = np.asarray(pri["To"], float), np.asarray(pri["From"], float)
        nz = len(m)
        z = ca.SX.sym("luc_z", nz)                       # x_j / m_j
        mu = ca.SX.sym("luc_mu", 6)                      # v_dualOfLUCtoCurClass
        lam = ca.SX.sym("luc_lam", 5)                    # v_dualOfLUCfromIniClass, the first class's held at 0
        lam6 = ca.vertcat(0, lam)
        x = pv(m) * z
        # e_landTypes_to_LUclass: CAPRI's 2030 classes moved by the land columns' change from the base
        dL = {t: y[j] - pv(float(ls["L0"][t])) for t, j in ls["cols"].items()}
        F = e_landTypes_to_LUclass({c: pv(float(pri["classes"][c])) for c in LU_CLASSES}, dL,
                                   pv(pri["shG"]), pv(pri["shW"]), pv(pri["shR"]))
        rows = []
        w = fac * m
        ft, ff = np.asarray(pri["fixed_to"], float), np.asarray(pri["fixed_from"], float)
        for i, c in enumerate(LU_CLASSES):              # e_luClassFinal (the spikes' fixed transitions a constant)
            s_ = max(1.0, abs(float(pri["classes"][c])))
            rows.append((ca.dot(pv(To[i] * w / s_), z) + pv(ft[i] / s_) - F[c] / s_, 0.0))
        for i, c in enumerate(LU_CLASSES[1:], start=1):  # e_luClassInitial (the first class's implied)
            s_ = max(1.0, abs(float(pri["initial"][i])))
            rows.append((ca.dot(pv(Fr[i] * w / s_), z), (float(pri["initial"][i]) - float(ff[i])) / s_))
        r0 = len(g_rows)
        for e_, rhs in rows:
            g_rows.append(e_); lbg.append(rhs); ubg.append(rhs)
        # e_FocLUC with e_derivativeOfGammaLUC, x x_j / (alpha_j - 1)
        dual = ca.mtimes(ca.DM(To.T), mu) + ca.mtimes(ca.DM(Fr.T), lam6)
        foc = 1 - z + pv(m / a1) * z * dual
        r1 = len(g_rows)
        for j in range(nz):
            g_rows.append(foc[j]); lbg.append(0.0); ubg.append(0.0)
        # GWPLUC_'s gases at the transitions, the land and the idled histosols (CO2SEQ: co2seq.py)
        sc = supply_coefficients()
        unit = ls["unit"]
        xs = dict(pri["fixed"])                          # the spike densities' transitions at their modes
        xs.update({k: x[j] for j, k in enumerate(pri["pos"])})
        cols = ls["cols"]
        lev = {"ARAC": y[cols["ARAC"]], "FRUN": y[cols["FRUN"]], "GRAS": y[cols["GRAS"]],
               "CROP": F["CROP"], "GRSLND": F["GRSLND"]}
        area = {"CROP": F["CROP"], "GRSLND": y[cols["GRAS"]]}
        idle = {c: y[j] / (pv(sh) * area[c]) for c, (j, sh) in (ls.get("hist") or {}).items()}
        acc = unit_accounts(unit, sc["coef"], xs, lev, idle, levels_y=sc["levels_y"].get(unit))
        gluc = acc["emissions"]["GLUC"]
        obj = obj + pv(float(ls["tax"])) * gluc
        off = int(X.shape[0])
        X = ca.vertcat(X, z, mu, lam)
        lbx += list(1e-8 / np.maximum(m, 1e-300)) + [-np.inf] * 11
        ubx += [np.inf] * (nz + 11)
        self.luc = {"off": off, "nz": nz, "rows": (r0, r1, r1 + nz), "start": ls["start"], "m": m,
                    "pos": list(pri["pos"]), "gluc": gluc, "X": None}
        return X, obj

    def luc_start(self, x):
        """x with the block's transitions and duals at the spec's start (the last solve's, else the prior modes and
        0)."""
        L = getattr(self, "luc", None)
        if not L:
            return x
        st = L["start"]
        o, nz = L["off"], L["nz"]
        x[o:o + nz] = np.asarray(st["x"], float) / L["m"]
        x[o + nz:o + nz + 6] = np.asarray(st["mu"], float)
        x[o + nz + 6:o + nz + 11] = np.asarray(st["lambda"], float)[1:]
        return x

    def luc_outputs(self, x):
        """{"x": transitions of the free positions (1000 ha, per year for a change), "pos", "mu", "lambda"} of the
        solution x, or None without the block."""
        L = getattr(self, "luc", None)
        if not L:
            return None
        o, nz = L["off"], L["nz"]
        return {"x": [float(v) for v in np.asarray(x[o:o + nz], float) * L["m"]], "pos": L["pos"],
                "mu": [float(v) for v in x[o + nz:o + nz + 6]],
                "lambda": [0.0] + [float(v) for v in x[o + nz + 6:o + nz + 11]]}
