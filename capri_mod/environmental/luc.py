"""CAPRI's land-use change (LUC) transition model (supply/supply_model.gms e_landTypes_to_LUclass, e_luClassInitial,
e_luClassFinal, e_FocLUC, e_derivativeOfGammaLUC; priors supply/prep_sim_luc.gms), for one region at the land types of
its regional solution.

  classes   CROP = ARAC + FRUN; GRSLND = GRAS + shG OLND; WETLND = INLW + shW OLND; RESLND = shR OLND; FORE; ARTIF
  T_ij      transitions from initial class i to final class j (1000 ha per year for changes, remaining in full)
  e_luClassInitial   sum_j T_ij f_ij = initial area of i
  e_luClassFinal     sum_i T_ij f_ij = final area of j     (f = the step length for changes, 1 for remaining)
  e_FocLUC           (alpha_ij - 1) / T_ij - beta_ij + dual_j + dual_i = 0   (gamma priors, relative standard error 1;
                     a transition with prior mode 0 is fixed at 0, CAPRI's spike density)
CAPRI's first-order conditions carry the duals without the step length f, so they are those of the posterior mode
weighted by f, the maximum of sum f (alpha - 1) log T - f beta T under the adding-up constraints (concave, unique),
solved as the market's estimation is (capri_mod/market/luc.py solve_region: Newton on the duals of the balances, the
transitions in closed form from e_FocLUC). Until 29 November 2026 the unweighted posterior mode was solved here (IPOPT),
which is not CAPRI's system where f differs from 1 and the balances bind (in a 12-unit Green Deal run the yearly
off-diagonal transitions moved by up to 0.03 thousand ha, NL230000 GRSCRP 0.741 -> 0.771; the reference point the
same).

Data: capri_data/baselines/capri_greendeal_ref/1730/environment/luc_2030.csv (tools/build/build_luc_2030.py, CAPRI's 2030
reference: the initial classes, the annual factor, CAPRI's 2030 classes and OLND's shares) and luc_priors_2030.csv
(tools/build/build_luc_priors_2030.py: CAPRI's simulation priors, supply/prep_sim_luc.gms l. 226-412, from CAPREG's
base-year matrix and the EU default matrix; a spike density fixes its transition at the mode). The final classes are
CAPRI's 2030 classes moved by the change in the model's land types from its base. With these priors CAPRI's 2030
transitions are the posterior at CAPRI's 2030 classes in all 250 units (within 3.6e-10). Until 29 November 2026 the
prior modes were CAPRI's 2030 solution itself (its posterior): with every gamma prior at relative standard error 1
(alpha - 1 the same for all), 1/x = 1/m - (mu_t + lambda_f) / (alpha - 1) at the first-order conditions, and the two
priors' 1/m differ by a term of the duals' form, so both give the same posterior at any final classes, except the
spike transitions with a positive mode (84, each below 1e-4 thousand ha), which CAPRI fixes. CAPRI's prior is the form
another simulation year or the model's own baseline needs (KNOWN_ISSUES K223).

Solved after the regional supply model, not inside it, where GLUC has no price: without a price on LULUCF emissions
the block enters neither the objective nor any other equation of the regional model, so its solution given the land
types is the same (docs/dev/NLP_PORT_DESIGN.md). Under a GLUC price the regional NLP carries the same equations
(capri_mod/supply/regional_nlp/luc.py).
"""
from __future__ import annotations

from capri_mod.data.inputs import sim_name as _sim_name
from typing import Dict, Optional

import numpy as np

from capri_mod.data.definitions import LAND_MARKET_TYPES   # the land market's free land types
from capri_mod.supply.equations.supply_model.land import e_landTypes_to_LUclass

CLS = {"CRP": "CROP", "FOR": "FORE", "ART": "ARTIF", "GRS": "GRSLND", "WET": "WETLND", "RES": "RESLND"}


def code_of(cls_name: str) -> str:
    """The 3-letter code of a land class (CLS's key: CROP -> CRP)."""
    return {v: k for k, v in CLS.items()}[cls_name]


class LUCModel:
    _inst = None

    def __init__(self, data_dir: Optional[str] = None):
        from capri_mod.data.inputs import RunInputs, current
        inp = RunInputs(data_dir, current().base_year) if data_dir else current()
        t = inp.csv(_sim_name("luc_{SIMY}.csv"), "environment")
        self.v = {r: dict(zip(d.item, d.value)) for r, d in t.groupby("capri_region")}
        pr = inp.csv(_sim_name("luc_priors_{SIMY}.csv"), "environment", keep_default_na=False)
        self.pr = {r: {lp: (float(m_), str(d_)) for lp, m_, d_ in zip(g.lucpos, g["mode"], g.density)}
                   for r, g in pr.groupby("capri_region")}
        self._priors: Dict[str, Optional[dict]] = {}

    @classmethod
    def get(cls) -> "LUCModel":
        if cls._inst is None:
            cls._inst = cls()
        return cls._inst

    def priors(self, capri_region: str) -> Optional[dict]:
        """The region's estimation data in capri_mod/market/luc.py solve_region's form, over the transitions with a
        gamma prior: {"keys": the 36 codes, "free": their mask, "pos", "From", "To" (classes in market.luc.LU_CLASSES
        order x the free transitions), "fac", "alpha", "beta", "lower", "level_cal" (the modes), "initial", "step",
        "shG", "shW", "shR", "classes" (CAPRI's 2030 final classes), "fixed" {lucpos: 1000 ha} (the spike densities'
        transitions at their modes, prep_sim_luc.gms l. 411-413), "fixed_to", "fixed_from" (their annual-factor
        weighted sums per final and initial class)}; None outside CAPRI's data."""
        c = self._priors.get(capri_region)
        if c is not None or capri_region in self._priors:
            return c
        v, pr = self.v.get(capri_region), self.pr.get(capri_region)
        if v is None or pr is None:
            self._priors[capri_region] = None
            return None
        from capri_mod.market.luc import LU_CLASSES
        from capri_mod.supply.equations.supply_model.land import p_lucPrior_gamma
        f = float(v.get("step", 1.0))
        keys = [i + j for i in CLS for j in CLS]
        mode = np.array([pr[k][0] for k in keys])
        free = np.array([pr[k][1] == "gamma" for k in keys])
        pos = [k for k, ok in zip(keys, free) if ok]
        m = mode[free]
        a1, beta = p_lucPrior_gamma(m)
        fixed = {k: float(x) for k, x, ok in zip(keys, mode, free) if not ok}
        fw = lambda k: 1.0 if k[:3] == k[3:] else f
        d = {"keys": keys, "free": free, "pos": pos, "fixed": fixed,
             "fixed_to": np.array([sum(fw(k) * x for k, x in fixed.items() if CLS[k[3:]] == c_) for c_ in LU_CLASSES]),
             "fixed_from": np.array([sum(fw(k) * x for k, x in fixed.items() if CLS[k[:3]] == c_) for c_ in LU_CLASSES]),
             "From": np.array([[1.0 if CLS[k[:3]] == c_ else 0.0 for k in pos] for c_ in LU_CLASSES]),
             "To": np.array([[1.0 if CLS[k[3:]] == c_ else 0.0 for k in pos] for c_ in LU_CLASSES]),
             "fac": np.array([1.0 if k[:3] == k[3:] else f for k in pos]), "alpha": a1 + 1.0, "beta": beta,
             "lower": np.full(len(pos), 1e-8), "level_cal": m,
             "initial": np.array([float(v.get("INI" + code_of(c_), 0.0)) for c_ in LU_CLASSES]),
             "step": f, "shG": float(v["shG"]), "shW": float(v["shW"]), "shR": float(v["shR"]),
             "classes": {c_: float(v.get(c_, 0.0)) for c_ in CLS.values()}}
        self._priors[capri_region] = d
        return d

    def solve(self, capri_region: str, d_land: Dict[str, float]) -> Optional[dict]:
        """Transitions of the region at land types changed by d_land {ARAC, FRUN, GRAS, FORE, OLND, ARTIF: 1000 ha} from
        the base. Returns {"transitions": {from+to: 1000 ha per year}, "initial": {...}, "final": {...}, "step", "ok",
        "violation", "mu", "lambda"} (mu, lambda: the duals of the final and initial classes' balances, CAPRI's
        v_dualOfLUCtoCurClass and v_dualOfLUCfromIniClass, in market.luc.LU_CLASSES order)."""
        d = self.priors(capri_region)
        if d is None:
            return None
        from capri_mod.market.luc import LU_CLASSES, solve_region
        from capri_mod.settings import current as _settings
        final = dict(d["classes"])
        dl = {k: float(d_land.get(k, 0.0) or 0.0) for k in LAND_MARKET_TYPES}   # codes/model_land_types.csv
        e_landTypes_to_LUclass(final, dl, d["shG"], d["shW"], d["shR"])
        ini = dict(zip(LU_CLASSES, (float(x) for x in d["initial"])))
        if any(x < 0 for x in final.values()):
            return {"transitions": {}, "initial": ini, "final": final, "step": d["step"], "ok": False,
                    "violation": float("nan")}
        # the region's total area is fixed (ARTO); land types moved among themselves keep it, rounding aside
        s_f, s_i = sum(final.values()), sum(ini.values())
        if s_f > 0:
            final = {k: x * s_i / s_f for k, x in final.items()}
        st = _settings()
        # the spike densities' transitions at their modes, out of the balances
        fin_free = {c_: float(final[c_]) - float(d["fixed_to"][i]) for i, c_ in enumerate(LU_CLASSES)}
        d_free = dict(d, initial=np.asarray(d["initial"], float) - d["fixed_from"])
        x, info = solve_region(d_free, fin_free, max_iter=int(st.get("environment.luc_max_iter")),
                               tol=float(st.get("environment.luc_tol")))
        T = dict.fromkeys(d["keys"], 0.0)
        T.update(d["fixed"])
        T.update(zip(d["pos"], (float(t) for t in x)))
        b = np.concatenate([[float(final[c_]) for c_ in LU_CLASSES], d["initial"]])
        viol = float(info["residual"])
        return {"transitions": T, "initial": ini, "final": final, "step": d["step"],
                "ok": bool(np.all(np.isfinite(x))) and viol <= 1e-6 * max(1.0, float(np.max(np.abs(b)))),
                "violation": viol, "mu": info["mu"], "lambda": info["lambda"]}
