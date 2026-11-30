r"""Auxiliary variables of the regional NLP: an expression of the NLP's variables made a variable of its own, v, with
the equality row v s - expr = 0 (s its scale), as CAPRI's supply model keeps such quantities as variables with their
defining equations (v_nitrBalance(RUNR, "Leach") with LEACHN_, v_emiLoss with the loss cascade's equations).

The problem is the same (the row defines v), and its solution too; what changes is the Hessian of the Lagrangian. A
product of two sums over many variables (GWPN2OLEA_'s terms: the crops' sums times the leaching share, which itself
depends on the purchases, the manure applied and every crop's residues) has a dense Hessian over the union of the sums'
variables; with the sums and the share as variables the products are among a few variables and each defining row keeps
its own, sparse, second derivatives (DE210000 under EUR 50: 31,669 Hessian nonzeros and 896,003 instructions with the
leaching row written out, against 7,491 and 131,657 without it; 30 November 2026, the carbon-tax checkpoint's memory).

The scales are each expression's value at the problem's base point (at least 1), set after the build
(aux_set_scales); the variables' start values follow from the start point (aux_start), in the order they were made
(an expression may use the variables made before it).
"""
from __future__ import annotations

import numpy as np


def aux_row(v, expr, s):
    r"""The defining row of an auxiliary variable, v - expr / s = 0 (v the scaled variable, s its scale): the model's
    own row (no CAPRI equation; CAPRI's corresponding variable has its own defining equation, e.g. LEACHN_ for
    v_nitrBalance(Leach)). Departures from CAPRI: none in the solution."""
    return v - expr / s


class NLPAuxBlock:
    """CapriRegionalNLP's auxiliary variables."""

    def _aux(self, expr, name):
        """expr as an auxiliary variable times its scale (a parameter set after the build), or expr itself where it is a
        number or a bare variable."""
        import casadi as ca
        if not isinstance(expr, ca.SX) or expr.is_constant() or expr.is_symbolic():
            return expr
        lst = self.__dict__.setdefault("_aux_list", [])
        v = ca.SX.sym("aux_" + name)
        k = int(sum(len(a_) for a_ in self._pvals))           # the scale's place in the parameter vector
        s = self._pv(1.0)
        lst.append({"v": v, "e": expr, "s": s, "k": k, "name": name})
        return v * s

    def _aux_close(self, X, g_rows, lbg, ubg, lbx, ubx):
        """The auxiliary variables appended to X (free) with their defining rows (equalities)."""
        import casadi as ca
        lst = getattr(self, "_aux_list", None) or []
        self.aux_off, self.aux_rows = None, []
        if not lst:
            return X
        self.aux_off = int(X.shape[0])
        for a in lst:
            self.aux_rows.append(len(g_rows))
            g_rows.append(aux_row(a["v"], a["e"], a["s"]))
            lbg.append(0.0); ubg.append(0.0)
            lbx.append(-np.inf); ubx.append(np.inf)
        return ca.vertcat(X, *[a["v"] for a in lst])

    def _aux_functions(self):
        import casadi as ca
        lst = getattr(self, "_aux_list", None) or []
        if getattr(self, "_aux_f", None) is None:
            self._aux_f = [ca.Function("aux", [self.X, self.p], [a["e"]]) for a in lst]
        return self._aux_f

    def aux_start(self, x):
        """x with the auxiliary variables at their expressions' values (in the order they were made)."""
        lst = getattr(self, "_aux_list", None) or []
        if not lst or getattr(self, "aux_off", None) is None:
            return x
        x = np.array(x, float)
        for i, (a, f) in enumerate(zip(lst, self._aux_functions())):
            x[self.aux_off + i] = float(f(x, self.pval)) / float(self.pval[a["k"]])
        return x

    def aux_set_scales(self, x):
        """The scales: each expression's value at x (at least 1), in order, the later expressions evaluated with the
        earlier variables at their values."""
        lst = getattr(self, "_aux_list", None) or []
        if not lst or getattr(self, "aux_off", None) is None:
            return
        x = np.array(x, float)
        for i, (a, f) in enumerate(zip(lst, self._aux_functions())):
            val = float(f(x, self.pval))
            s = max(abs(val), 1.0) if np.isfinite(val) else 1.0
            self.pval[a["k"]] = s
            x[self.aux_off + i] = val / s if np.isfinite(val) else 0.0

    # ---------------- the calibration (regional_nlp/calibration.py) ----------------
    def _aux_cal_fix(self, free):
        """The auxiliary variables out of the fit, their rows returned (their multipliers from the variables' own
        first-order conditions after it, aux_cal_mult)."""
        if getattr(self, "aux_off", None) is None:
            return []
        n = len(self.aux_rows)
        free[self.aux_off:self.aux_off + n] = False
        return list(self.aux_rows)

    def _aux_cal_mult(self, J, grad, lam):
        """Each defining row's multiplier from its variable's first-order condition, in reverse order (a variable enters
        the rows of the variables made after it)."""
        if getattr(self, "aux_off", None) is None:
            return
        for i in reversed(range(len(self.aux_rows))):
            gi, xi = self.aux_rows[i], self.aux_off + i
            oth = float(J[:, xi] @ lam) - float(J[gi, xi]) * float(lam[gi])
            lam[gi] = -(float(grad[xi]) + oth) / float(J[gi, xi])
