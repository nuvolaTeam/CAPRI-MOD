r"""The regional NLP's land-use change block under a carbon price on GLUC: its specification from the regional model
(the land market's columns, the region's estimation data, the start, the histosol columns), for
capri_mod/supply/regional_nlp/luc.py.

CAPRI has the block in its supply model whenever %luc_supply% is on (supply/supply_model.gms l. 80-82: the scenario
runs with REPORTS_ENV on; supply/supply_model_e_list_linear.gms l. 32-46). Without a price on GLUC it changes no other
variable, and the model solves it after the regional solve (capri_mod/environmental/luc.py, the same equations); with
a price (the scenario's lur_tax, CAPRI's p_carbonTax(ru, "GLUC"); seen.gluc_tax) it is in the NLP, so the price reaches
the land types through the transitions' LULUCF emissions as in CAPRI (register DEP-8). The setting supply.luc_in_nlp
(default true) leaves it out (the land then responds to the price through CO2SEQ alone, the form until 29 November
2026).
"""
from __future__ import annotations

from typing import Optional

from capri_mod.data.definitions import LAND_MARKET_TYPES, is_eu
from capri_mod.settings import current as _settings


class LucNLPSpecBlock:
    """RegionalSupplyModel's _luc_spec (capri_mod/supply/nlp.py adds it to the regional NLP's specification)."""

    def _luc_spec(self, n: int) -> Optional[dict]:
        """{"tax": EUR per t CO2-eq, "unit": the region, "cols": {land type: column}, "L0": {land type: base 1000 ha},
        "pri": environmental.luc.LUCModel.priors, "start": {"x": transitions of the free positions, "mu", "lambda"},
        "hist": {CROP | GRSLND: (column, histosol share of the class)}} where the scenario prices GLUC in an EU region
        with CAPRI's land-use change data and the land market's six columns; None otherwise. n: the activities'
        columns (the land types follow them)."""
        tax = float(getattr(self.seen, "gluc_tax", 0.0) or 0.0)
        r = self.data.region_id
        if not tax > 0 or not is_eu(r) or not bool(_settings().get("supply.luc_in_nlp")):
            return None
        from capri_mod.environmental.luc import LUCModel
        pri = LUCModel.get().priors(r)
        lt = list(getattr(self.ev, "land_types_used", None) or [])
        L0 = (getattr(self.data, "land_market", None) or {}).get("base_kha") or {}
        if pri is None or any(t not in lt or t not in L0 for t in LAND_MARKET_TYPES):
            return None
        cols = {t: n + lt.index(t) for t in LAND_MARKET_TYPES}
        # the start: the region's last solve's transitions and duals in this block (sv.luc_nlp_last), else CAPRI's
        # (prep_sim_luc.gms l. 334: v_actLevl.l(lucpos) = the prior mode; the duals 0)
        last = getattr(self.sv, "luc_nlp_last", None)
        if last is not None and len(last.get("x", ())) == len(pri["pos"]):
            st = last
        else:
            st = {"x": [float(v) for v in pri["level_cal"]], "mu": [0.0] * 6, "lambda": [0.0] * 6}
        hist = {}
        h = getattr(self.data, "histosol", None)
        for cls, key in (("CROP", "crop"), ("GRSLND", "grass")):
            j = (getattr(self.ev, "hist_cols", None) or {}).get(key)
            sh = float(h.get(f"share_{key}", 0.0) or 0.0) if h is not None and hasattr(h, "get") else 0.0
            if j is not None and sh > 0:
                hist[cls] = (int(j), sh)
        return {"tax": tax, "unit": r, "cols": cols, "L0": {t: float(L0[t]) for t in LAND_MARKET_TYPES}, "pri": pri,
                "start": {"x": [float(v) for v in st["x"]], "mu": [float(v) for v in st["mu"]],
                          "lambda": [float(v) for v in st["lambda"]]},
                "hist": hist}
