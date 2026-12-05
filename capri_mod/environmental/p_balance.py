"""CAPRI's gross phosphate balance (reports/calc_nbalance.gms with FNUT = PHOF), in P2O5 as CAPRI reports it.

Items (CAPRI's names; calc_nbalance.gms line numbers):
  EXCRET  manure P2O5 excreted, sum over animals of level x MANP                                   (l. 144-146)
  MTRADE  manure P2O5 net exports (exports - imports)                                               (l. 175, ManureTradeNEW)
  MINFER  mineral P2O5 bought, NETF = -v_netPutQuant(PHOF)                                          (l. 115)
  CRESID  P2O5 in crop residues, sum over crops of level x the crop's residue output (MANP of a crop)  (l. 197-207)
  EXPPRD  P2O5 removed with crop products, sum over crops of level x retention (PRET)          (l. 45-59)
  RUNANI  manure P2O5 run off, sum over animals of level x MANP x the N runoff share RunTot      (l. 71, 103-106)
  IMPORT  = EXCRET - MTRADE + MINFER + CRESID                                                       (l. 237-243)
  SURTOT  = IMPORT - EXPPRD          (the gross balance; CAPRI's surplus to soil or water)          (l. 305-313)
  SURSOI  = SURTOT - RUNANI          (P has no gaseous losses)                                      (l. 247-262)
CAPRI reports them in 1000 t P2O5 and per ha of UAAR; the environmental accounts keep t P2O5 (1000 ha x kg/ha, as the
N items). P2O5 is CAPRI's unit for phosphate throughout (PHOF, MANP, PRET, PCRD); P = P2O5 x 0.4364.

Data: capri_data/baselines/capri_greendeal_ref/1730/environment/p_balance_crop_coefs_2030.csv (retention and residue output per ha of the model's
crops, tools/build/build_p_balance.py); manure P2O5 per head and CAPRI's crop nutrient balance for P (NPKData,
capri_mod/fert/npk.py, the data of the regional model's fertilisation block).
"""
from __future__ import annotations

from capri_mod.data.inputs import sim_name as _sim_name
from typing import Dict, Optional

import pandas as pd
from capri_mod.data.definitions import capri_ms  # noqa: E402  (TUR for Turkey's units)
from capri_mod.environmental.equations.calc_nbalance import DATA_IMPORT, DATA_SURSOI, DATA_SURTOT

ITEMS = ("EXCRET", "MTRADE", "MINFER", "CRESID", "EXPPRD", "RUNANI", "IMPORT", "SURTOT", "SURSOI")


def balance(excret: float, mtrade: float, minfer: float, cresid: float, expprd: float, runani: float) -> Dict[str, float]:
    """CAPRI's P balance from its items (calc_nbalance.gms with FNUT = PHOF; units as given): its sums IMPORT, SURTOT,
    SURSOI (environmental/equations/calc_nbalance.py)."""
    imp = DATA_IMPORT(excret, mtrade, minfer, cresid)
    surtot = DATA_SURTOT(imp, expprd)
    return {"EXCRET": excret, "MTRADE": mtrade, "MINFER": minfer, "CRESID": cresid, "EXPPRD": expprd,
            "RUNANI": runani, "IMPORT": imp, "SURTOT": surtot, "SURSOI": DATA_SURSOI(surtot, runani)}


class PCropCoefs:
    """CAPRI's P2O5 retention (pret) and residue output (pcrd) per ha of the model's crops, per CAPRI region."""
    _inst = None

    def __init__(self, data_dir: Optional[str] = None):
        from capri_mod.data.inputs import RunInputs, current
        inp = RunInputs(data_dir, current().base_year) if data_dir else current()
        t = inp.csv(_sim_name("p_balance_crop_coefs_{SIMY}.csv"), "environment")
        self.c = {(r.capri_region, r.model_crop): (float(r.pret_kg_ha), float(r.pcrd_kg_ha))
                  for r in t.itertuples(index=False)}

    @classmethod
    def get(cls) -> "PCropCoefs":
        if cls._inst is None:
            cls._inst = cls()
        return cls._inst

    def coef(self, capri_region: str, crop: str):
        """(retention, residue output) kg P2O5/ha; a crop CAPRI does not grow in the region takes the country's
        (as NPKData.crop_coef), else (0, 0)."""
        for r in (capri_region, capri_ms(capri_region)):
            v = self.c.get((r, crop))
            if v is not None:
                return v
        return 0.0, 0.0


def nutned_mineral(D, capri_region: str, need, own, own_perm, pool, mine0, xb, x, sq, E0: float,
                   E: float, own_perm_y=None, pool_y=None) -> Optional[float]:
    """Mineral P2O5 bought (t) from CAPRI's NUTNED_ for P summed over the crop groups, the equation of the regional
    model's fertilisation block (capri_regional_nlp._fert_block, data SupplyModel._npk_spec):

        kappa x sum_c need_c sq_c x_c - gc x sum_c own_perm_c x_c = eff x MINE + g0 x E + gc x C

    with the arable residue pool C = sum_c pool_c x_c, the permanent groups' own residues own_perm_c (own_c x the crop's
    share in a permanent group), manure applied E, sq_c = CAPRI's need factor of the yield
    (capri_mod.fert.npk.need_yield_factor), and kappa the need factor that closes the equation at the base levels xb with CAPRI's mineral flows mine0, as the block computes it:
    kappa x need0 - gc x own0 = eff x M0 + g0 x E0 + gc x C0 (CAPRI's v_cropNutNeedMultFact, calibrated at the
    base and fixed in simulation), or, where that leaves a permanent group no need of its own, the need net of the own
    residues scaled together (capri_mod.fert.npk.need_multiplier).
    Arguments are dicts by model crop (kg/ha, 1000 ha) and t (GRAE and GRAI among the crops since 7 November 2026;
    before, a grass argument added the grassland split column). Used where there is no regional solution (the accounts at the base data); at the
    NLP form's solution the sum of its NUTNED_ rows is this equation exactly. None without CAPRI's data.
    own_perm_y, pool_y: the own residues and the pool's coefficients at the current yields (fert/fertned.gms rerun, as
    the block's: fertilisation.py, K189), on the solution's side; None: the base ones (kappa always takes those)."""
    R = D.region(capri_region, "P")
    if R is None:
        return None
    eff = float(R.mine_eff) if R.mine_eff == R.mine_eff else 1.0
    g0 = float(R.excr_avail) if R.excr_avail == R.excr_avail else 0.0
    gc = float(R.cres_avail) if R.cres_avail == R.cres_avail else 0.0
    dot = lambda c, lv: sum(float(c.get(k, 0.0)) * float(v) for k, v in lv.items())
    need0 = dot(need, xb)
    # as the block (SupplyModel._npk_spec; capri_mod.fert.npk.need_multiplier): CAPRI's form where it leaves the
    # permanent groups a positive need, else the need net of their own residues scaled together
    from capri_mod.fert.npk import PERM_NGRP, need_multiplier
    sh = D.crop_shares(capri_region)
    perm_g = [(sum(float(need.get(c, 0.0)) * float((sh.get(c) or {}).get(g, 0.0)) * float(v) for c, v in xb.items()),
               sum(float(own.get(c, 0.0)) * float((sh.get(c) or {}).get(g, 0.0)) * float(v) for c, v in xb.items()))
              for g in PERM_NGRP]
    kappa, own_scaled = need_multiplier(eff * dot(mine0, xb) + g0 * E0 + gc * dot(pool, xb), need0, dot(own, xb), gc,
                                        perm_g)
    N = sum(float(need.get(k, 0.0)) * float(sq.get(k, 1.0)) * float(v) for k, v in x.items())
    own_x = gc * dot(own_perm if own_perm_y is None else own_perm_y, x)
    M = ((kappa * (N - own_x) if own_scaled else kappa * N - own_x) - g0 * E
         - gc * dot(pool if pool_y is None else pool_y, x)) / eff
    return M                          # kg/ha x 1000 ha = t, as E
