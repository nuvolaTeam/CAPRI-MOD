"""MarketModule: CAPRI's welfare report for the market's agents (reports/welfare.gms; audit M7).

Part of capri_mod.market.market_module.MarketModule (a mixin). Reporting only: nothing here feeds back into the
solve.

CAPRI measures each agent's welfare with the agent's own behavioural function, integrated over the price changes
from the calibration point to the simulation (reports/welfare.gms):

  CSSP          consumers: the money metric of the Generalised Leontief demand system per behavioural region, one
                good's price after the other (l. 95-140)
  ProfitProc    processing industry: the normalised quadratic processing functions (ProcNQ_) and oilseed crushing
                (margins, ProcMargO_) per behavioural region (l. 155-200), the biofuel processors' margin x output and
                the value of the residual feeds of the regions with supply models (l. 186-213)
  ProfitDairy   dairies: the normalised quadratic dairy function (DairyNQ_) in the processing margins (ProcMargM_),
                raw milk an input (l. 205-260)
  ProfitAgr     farms of the regions without supply models: CAPRI's NQ supply function (l. 265-300). The regions
                with supply models (the EU, Norway) take the supply models' gross value added (l. 360-380, l. 800-806);
                that is not a market quantity (model level, capri_mod/model.py)
  ProfitFeed    feed users of the regions without supply models (FeedNQ_; l. 455-540)
  TariffRev     tariffs on every bilateral flow (l. 545-605)
  TRQRents      quota rents, half to the importer, half to the exporter (l. 610-650)

The model's functions are CAPRI's where the model has them (GL demand, ProcNQ_, crushing, DairyNQ_, the non-EU raw
milk supply, the bilateral import prices, TRQs); its non-EU supply and feed demand are constant-elasticity functions
(CAPRI: NQ functions; docs/dev/ARCHITECTURE_REFACTOR.md 5.1, M3), so their integrals are the integrals of those
functions. Each component is the exact integral of the function the market solved with:
  - a linear (NQ) function with a symmetric Hessian: integral = sum_i (q0_i + dq_i / 2) dp_i, the value CAPRI's
    good-by-good sum gives for a quadratic profit function (independent of the order);
  - the GL money metric: CAPRI's good-by-good sequence (it depends on the order: the goods in CAPRI's order,
    gl_demand_goods_<year>.csv);
  - the constant-elasticity non-EU feed demand with cross-price terms: good by good in the model's commodity order
    (its integral depends on the order, as CAPRI's GL money metric does).

Values are levels, as CAPRI reports them (EUR million; the project lead's decision, 28 October 2026): the change from
the market's calibration point plus CAPRI's base value of each component, set by its conventions (welfare.gms):
household expenditure at the calibration point (CSSP), processing x price or crushing margin (ProfitProc), dairy
products x processing margin (ProfitDairy), the revenue of the regions without supply models less their land and
feed-energy netputs (ProfitAgr, with CAPRI's SUPREMA land accounts, as its 2030 reference), minus 20% of their feed
cost (ProfitFeed). The base values per CAPRI region are CAPRI's own data, computed with those formulas by
tools/build/build_welfare_base.py (welfare_base_2030.csv); CSSP and ProfitDairy reproduce the levels of CAPRI's 2030
reference run exactly. TariffRev and TRQRents are levels by construction. A comparison of two runs takes the difference
of the levels (CAPRIModel.compare), in which the base values cancel.
"""

from __future__ import annotations

from capri_mod.data.inputs import sim_name as _sim_name
from typing import Dict, Optional

import numpy as np
import pandas as pd
from capri_mod.market.equations.sol_market import DATA_ProcMarg_XXBIOF, p_trqBilat_Rent
from capri_mod.market.equations.welfare import (
    PS_Y, p_cnstLU, p_cnstNQSupp, p_hessLU, p_welfareRes_CSSP, p_welfareRes_ProfitAgr_landRows,
    p_welfareRes_ProfitAgr_XX1, p_welfareRes_ProfitFeed,
    p_welfareRes_ProfitLanduse, p_welfareRes_ProfitProc, p_welfareRes_ProfitProc_RESIMPX, p_welfareRes_ProfitProc_XXBIOF,
    p_welfareRes_Welfare)
from capri_mod.settings import current as _settings

#: CAPRI's luEla, the land types with behavioural parameters in the market model (arm/arm_sets.gms l. 378-385), in the
#: order the land owners' welfare shifts their rents one after the other (reports/welfare.gms l. 376). GAMS loops in
#: the universe's label order, not the set's declaration order (FODFAL, FRUN, TCRP, FORE, ARTIF, OLND); the order here
#: was found, not read from CAPRI's universe: it reproduces CAPRI's Green Deal ProfitLandUse exactly in the 45 regions,
#: the declaration order differs by up to 5.8e-6 of the value (test_noneu_land_welfare.py, 1 December 2026)
LU_ELA = ("FORE", "ARTIF", "OLND", "TCRP", "FODFAL", "FRUN")


class WelfareMixin:
    """MarketModule methods for CAPRI's welfare report (reports/welfare.gms)."""

    #: the components of the market's welfare report (EUR million, levels as CAPRI's: base value plus change)
    WELFARE_COMPONENTS = ("CSSP", "ProfitProc", "ProfitDairy", "ProfitAgr", "ProfitFeed", "TariffRev", "ProfitLandUse",
                          "TRQRents")

    # ------------------------------------------------------------------
    # consumers: the GL money metric (reports/welfare.gms l. 95-140)
    # ------------------------------------------------------------------
    @staticmethod
    def _gl_money_metric(e: dict, p_sim: np.ndarray) -> np.ndarray:
        """CAPRI's equivalent variation of one behavioural region, good by good (EUR per head): the prices move from
        the calibration point to the simulation one good after the other, in CAPRI's order; step k is
            G(P_cal) / G(P_y) x (Y - sum_j d_j P_y,j) - (Y - sum_j d_j P_cal,j)
        with P_cal the prices before the step and P_y after it (G = sum_ij b_ij sqrt(p_i p_j)); a good without an
        own b term (p_pbGL(XX1,XX1) = 0) has no step of its own, its price moves all the same. Returns the step
        values per good."""
        B, d, Y = e["B"], e["d"], e["Y"]
        ps_cal = e["p0"].astype(float).copy()
        ps_y = ps_cal.copy()
        ev = np.zeros(len(ps_cal))
        for k in range(len(ps_cal)):
            ps_y[k] = p_sim[k]
            if B[k, k] != 0.0:
                ev[k] = p_welfareRes_CSSP(B, d, Y, ps_cal, ps_y)
            ps_cal[k] = ps_y[k]
        return ev

    def _welfare_cssp(self, PR: np.ndarray) -> Dict[str, float]:
        """CSSP per model region (EUR million): CAPRI's money metric per behavioural region at the consumer prices
        the GL demand saw (gl_food_ratio: CPRI0 + (PR - 1) ARM1P0, floored at 5% of CPRI0), x inhabitants."""
        prm = self._gl_params()
        Rr = {r: i for i, r in enumerate(self.regions)}
        out: Dict[str, float] = {}
        for mr, ents in (prm.get("groups") or {}).items():
            i = Rr[mr]
            for e in ents:
                col = e["col"]
                m = col >= 0
                p = PS_Y(e["p0"], PR[i, col[m]], e["arm1p"], m)
                ev = self._gl_money_metric(e, p)
                out[mr] = out.get(mr, 0.0) + float(ev.sum()) * e["inha"] / 1000.0
        return out

    # ------------------------------------------------------------------
    # processing industry (l. 155-200)
    # ------------------------------------------------------------------
    def _welfare_proc_tables(self) -> dict:
        """Per behavioural region: the processing Hessian h / INPE (symmetric) and the Armington prices ARM1P of its
        goods, and CAPRI's base processing (processing_nq_hessian_<year>.csv, processing_nq_base_<year>.csv: the run's
        year, KNOWN_ISSUES K253)."""
        cached = getattr(self, "_welf_proc_cache", None)
        if cached is not None:
            return cached
        inp = self._inp()
        hh = inp.csv(_sim_name("processing_nq_hessian_{SIMY}.csv"), keep_default_na=False, na_values=[""])
        bb = inp.csv(_sim_name("processing_nq_base_{SIMY}.csv"), keep_default_na=False, na_values=[""])
        inpe = bb.groupby("rms")["inpe"].first().to_dict()

        def mreg(rms, mr):
            if mr == "EU27":
                return self.eu_region_of_ms(rms) or mr
            return mr
        H, ap, reg = {}, {}, {}
        for r in hh.itertuples(index=False):
            R = mreg(r.rms, r.model_region)
            reg[r.rms] = R
            k = H.setdefault(r.rms, {})
            v = float(r.h) / float(inpe[r.rms])
            k[(r.x, r.y)] = k.get((r.x, r.y), 0.0) + v
            if r.x != r.y:
                k[(r.y, r.x)] = k.get((r.y, r.x), 0.0) + v
            ap[(r.rms, r.x)] = float(r.arm1p_x)
            ap[(r.rms, r.y)] = float(r.arm1p_y)
        q = {}
        for r in bb.itertuples(index=False):
            q[(r.rms, r.commodity)] = float(r.proc_kt)
            reg.setdefault(r.rms, mreg(r.rms, r.model_region))
        out = {"H": H, "arm1p": ap, "q": q, "region": reg}
        self._welf_proc_cache = out
        return out

    def _welfare_proc_nq(self, PR: np.ndarray, P0: np.ndarray) -> Dict[str, float]:
        """ProfitProc of the ProcNQ_ processing (the products other than oilseeds and biofuels) per model region: per
        behavioural region, the processed goods are inputs priced at the Armington price, so
            change = - sum_x (q0_x + dq_x / 2) dp_x,   dp_x = ARM1P_x (PR_x - 1),   dq_x = - sum_y H_xy dp_y
        (the model's ProcNQ_, before ProcFudge_ as in CAPRI's report); q0 the model region's base processing P0
        spread over its behavioural regions by CAPRI's processing; for the dairy products (processed in the dairy
        blocks, ProcNQ_ per member state since audit M9) the behavioural region's own base processing."""
        pq = self._proc_nq_params() or {}
        tb = self._welfare_proc_tables()
        Rr = {r: i for i, r in enumerate(self.regions)}
        Cc = {c: j for j, c in enumerate(self.commodities)}
        skip = set(self.CRUSH_CHAINS) | set(self._PROC_NQ_SKIP)
        dairy = set(self.DAIRY_TRADED.values())
        active = {k for k in (pq.get("share") or {}) if k[1] not in skip and k[1] in Cc and k[0] in Rr
                  and P0[Rr[k[0]], Cc[k[1]]] > 0}
        tot = {}
        for (rms, c), v in tb["q"].items():
            R = tb["region"].get(rms)
            if (R, c) in active and rms in tb["H"]:
                tot[(R, c)] = tot.get((R, c), 0.0) + v
        out: Dict[str, float] = {}
        for rms, Hr in tb["H"].items():
            R = tb["region"].get(rms)
            if R not in Rr:
                continue
            i = Rr[R]
            dp = {}
            for (x, y) in Hr:
                for g in (x, y):
                    if g not in dp and g in Cc and g not in self.CRUSH_CHAINS:
                        dp[g] = tb["arm1p"].get((rms, g), 0.0) * (PR[i, Cc[g]] - 1.0)
            val = 0.0
            for x in {x for (x, _) in Hr}:
                if x in dairy:
                    q0 = tb["q"].get((rms, x), 0.0)
                    if q0 <= 0 or x not in dp:
                        continue
                elif (R, x) not in active or tot.get((R, x), 0.0) <= 0:
                    continue
                else:
                    q0 = P0[i, Cc[x]] * tb["q"].get((rms, x), 0.0) / tot[(R, x)]
                dq = -sum(h * dp.get(y, 0.0) for (x_, y), h in Hr.items() if x_ == x)
                val -= p_welfareRes_ProfitProc(q0, dq, dp.get(x, 0.0))
            out[R] = out.get(R, 0.0) + val / 1000.0
        return out

    def _welfare_crush(self, crush_prices: pd.DataFrame) -> Dict[str, float]:
        """ProfitProc of oilseed crushing per model region: per behavioural region and seed, the crush is linear in
        the crushing margins (ProcNQ_ on ProcMargO_), so change = sum_s (q0_s + dq_s / 2) dm_s (q0 the region's base
        crush spread as _crush_state spreads it, dq before ProcFudge_)."""
        det: dict = {}
        self._crush_state(crush_prices, detail=det)
        out: Dict[str, float] = {}
        for (r, s, rms), (q0, dq, dm) in det.items():
            out[r] = out.get(r, 0.0) + (q0 + 0.5 * dq) * dm / 1000.0
        return out

    def _welfare_biofuel_byproducts(self, r: pd.DataFrame, S: pd.DataFrame) -> Dict[str, float]:
        """The other two parts of CAPRI's ProfitProc (welfare.gms l. 186-213), per model region, EUR million:
          biofuel processors: margin x first-generation output, simulation less reference, the margin the biofuel's
              producer price less the feedstock cost per t of biofuel (reports/sol_market.gms l. 695: v_prodPrice -
              v_BiofFeedCost; here PPRI0 x the price ratio - mu_b, the CES feedstock cost of biofuel_state);
          residual feeds of the regions with supply models (RESIMPX: FENI, FPRI; the EU): the change of their output
              value, output x producer price."""
        out: Dict[str, float] = {}
        st = self.ev.biof_state
        bm = self._biofuel_market_params() or {}
        bp = self._biofuel_params() or {}
        if st is not None and bm:
            rows = bm.get("rows", {})
            scale = self.biofuel_output_scale or {}
            for g in bp.get("groups", []):
                key = (g["ms"], g["fuel"])
                d = rows.get(key)
                reg = g["region"]
                if d is None or key not in st["X"] or key not in st["mub"] or reg not in r.index or g["fuel"] not in r.columns:
                    continue
                mub0 = self._biofuel_feed_group(g, {}, 1.0, 1.0)[1]
                x0 = g["X0"] * float(scale.get(g["fuel"], 1.0))
                m1 = DATA_ProcMarg_XXBIOF(float(d["ppri"]), float(r.at[reg, g["fuel"]]), float(st["mub"][key]))
                m0 = DATA_ProcMarg_XXBIOF(float(d["ppri"]), 1.0, mub0)
                out[reg] = out.get(reg, 0.0) + p_welfareRes_ProfitProc_XXBIOF(m1, float(st["X"][key]), m0, x0)
        fp = self._feed_byproduct_params() or {}
        dom0 = self._dom0()
        for reg in self.EU:
            if reg not in S.index:
                continue
            for p in (fp.get("products") or {}):
                if p not in S.columns or p not in r.columns or reg not in dom0.index:
                    continue
                p0 = float(dom0.at[reg, p])
                q0 = float(self.par.base_production.at[reg, p])
                out[reg] = out.get(reg, 0.0) + p_welfareRes_ProfitProc_RESIMPX(float(S.at[reg, p]), p0,
                                                                                float(r.at[reg, p]), q0)
        return out

    # ------------------------------------------------------------------
    # dairies (l. 205-260) and the non-EU raw milk supply (part of ProfitAgr)
    # ------------------------------------------------------------------
    @staticmethod
    def _dairy_profit(prm: dict, z: np.ndarray) -> float:
        """One dairy block (one behavioural region): netputs = the products' output and minus the raw milk taken,
        prices = their processing margins (ProcMargM_: price less the fat and protein values; for raw milk CAPRI's
        welfare reverses the sign of its row, l. 227-229); with the block's linear DairyNQ_,
        change = sum_k n0_k dm_k + 1/2 sum_k dn_k dm_k, EUR 1000."""
        Mm = prm.get("Mm")
        if Mm is None:
            return 0.0
        dm = Mm @ z
        dQ = prm["G"] @ z
        sgn = np.ones(len(prm["items"]))
        sgn[prm["iM"]] = -1.0
        return float(np.sum(sgn * (prm["Q0"] + 0.5 * dQ) * dm))

    def _welfare_dairy(self) -> Dict[str, Dict[str, float]]:
        """ProfitDairy per model region from the last dairy solutions (the EU member states' blocks and the non-EU
        trade regions' blocks), and the non-EU farms' profit from raw milk (CAPRI's raw milk supply function, ProdNQ_
        MILK: change = sum over the behavioural regions of (Q0 + dQ / 2) dp_MILK, dQ with the cross-price terms; the
        other products' share of the integral is in ProfitAgr). {"dairy": {...}, "milk": {...}}."""
        out = {"dairy": {}, "milk": {}}
        dp = self._dairy_params() or {}
        last = self.ev.dairy_last or {}
        msz = last.get("ms_z") or {}
        for ms, prm in (dp.get("ms") or {}).items():
            z = msz.get(ms)
            if z is None:
                continue
            rg = self.eu_region_of_ms(ms) or self.EU[0]
            out["dairy"][rg] = out["dairy"].get(rg, 0.0) + self._dairy_profit(prm, z) / 1000.0
        wp = self._dairy_world_params() or {}
        wl = self.ev.dairy_world_last or {}
        for tr, prm in wp.items():
            res = wl.get(tr)
            if res is None or "z" not in res:
                continue
            z = res["z"]
            for rms, a in (prm.get("rms") or {}).items():
                out["dairy"][tr] = out["dairy"].get(tr, 0.0) + self._dairy_profit(a, z) / 1000.0
                if res.get("milk_supply_ratio") is not None and a.get("SM", 0.0) > 0:
                    # CAPRI's raw milk supply function: its own-price change and its change from the other prices
                    dQ = a["SM"] * z[a["iM"]] + float((res.get("milk_shift_rms") or {}).get(rms, 0.0))
                    dpm = a["pM"] * z[a["iM"]]
                    out["milk"][tr] = out["milk"].get(tr, 0.0) + (a["Q0"][a["iM"]] + 0.5 * dQ) * dpm / 1000.0
        return out

    # ------------------------------------------------------------------
    # farms and feed users of the regions without supply models (l. 265-300, 455-540)
    # ------------------------------------------------------------------
    def _welfare_agr_feed(self, r: pd.DataFrame, S: pd.DataFrame, PR: np.ndarray, F0: np.ndarray,
                          REF: np.ndarray) -> Dict[str, Dict[str, float]]:
        """ProfitAgr and ProfitFeed of the market regions without supply models (CAPRI: not RMSSUP).

        ProfitAgr: with CAPRI's market supply functions (ProdNQ_) the integral of the linear supply
        over the price changes, p0 (rr - 1) (q0 + dq / 2) per product; otherwise the integral of the model's
        constant-elasticity supply S = S0 rr^e over the region's own price,
        S0 p0 (rr^(e+1) - 1) / (e + 1), for the cells whose supply is that function at the solution (crushing, the
        dairy blocks, raw milk, biofuels and residual feeds have their own blocks: their supply differs from it).
        ProfitFeed: minus the integral of the feed demand F = F0 prod_j PR_j^e_cj (p_ElasFeed), good by good in the
        model's commodity order; with CAPRI's feed functions (FeedNQ_, audit M3) the integral of the linear
        functions as reports/welfare.gms l. 500-515 (path-independent for a symmetric Hessian): minus REF (PR - 1)
        (F0 + dF / 2) per product, plus each behavioural region's feed energy, FEDE0 (phi - 1) (E0 + dE / 2), dE the
        change of the energy fed (CAPRI integrates the FEDE row of its Hessian; REGISTERED: the energy fed stands for
        it, equal to the energy needed at the solution by FeedBal_)."""
        out = {"agr": {}, "feed": {}}
        dom0 = self._dom0()
        ev_regs, cols, EVm = getattr(self, "_welf_supply_EV", (None, None, None))
        skip = set(self.EU) | set(getattr(self, "SUP", ()))
        for reg in S.index:
            if (reg in skip or reg not in r.index or reg not in self.par.base_production.index or ev_regs is None
                    or reg not in ev_regs):
                continue
            EV = EVm[ev_regs.index(reg)]
            nq = (getattr(self, "_welf_noneu_nq", None) or {}).get(reg) or {}
            v = 0.0
            for j, c in enumerate(cols):
                s0 = float(self.par.base_production.at[reg, c])
                p0 = float(dom0.at[reg, c]) if (reg in dom0.index and c in dom0.columns) else 0.0
                rr = max(float(r.at[reg, c]), 1e-6) if c in r.columns else 1.0
                if c == "MILK" or s0 <= 0 or not p0 > 0 or rr == 1.0:
                    continue                                  # raw milk: the dairy blocks' (or fixed, not traded)
                if c in nq:
                    # CAPRI's market supply function (ProdNQ_, linear in the prices): the profit change is the
                    # integral of the supply over the price change, p0 (r - 1) (q0 + dq / 2) on the straight path
                    # (exact for the linear function with CAPRI's symmetric Hessian)
                    q0_, dq_ = nq[c]
                    if abs(float(S.at[reg, c]) - max(q0_ + dq_, 0.0)) <= 1e-9 * max(1.0, q0_):
                        v += p0 * (rr - 1.0) * (q0_ + 0.5 * dq_)
                    continue
                e = float(EV[j])
                if abs(float(S.at[reg, c]) - s0 * rr ** e) > 1e-9 * max(1.0, s0):
                    continue                                  # not the elasticity function: another block's
                v += s0 * p0 * (np.log(rr) if abs(e + 1.0) < 1e-12 else (rr ** (e + 1.0) - 1.0) / (e + 1.0))
            out["agr"][reg] = v / 1000.0 + self._welfare_agr_land(reg, r, {c for c in nq if c in cols})
        Rr = {x: i for i, x in enumerate(self.regions)}
        Cc = {c: j for j, c in enumerate(self.commodities)}
        fdp = self._feed_demand_params() or {}
        covered = set()
        P_ = self._noneu_feed_params()
        covered = {d.get("tr") for d in P_["rms"].values()}
        PRd = pd.DataFrame(PR, index=self.regions, columns=self.commodities)
        _wl = self.ev.dairy_world_last or {}
        _wp = self._dairy_world_params() or {}
        _mr = {g: 1.0 + float(v["z"][_wp[g]["iM"]]) for g, v in _wl.items() if g in _wp and "z" in v}
        fede = self.noneu_fede(PRd, r, _mr, self.land_by_type(self.ev.land_now))
        g = self.noneu_feed_change(PRd, fede)
        dairy_fed = set(self.DAIRY_TRADED.values())
        en = {}
        for t in self._inp().csv(_sim_name("noneu_feed_energy_{SIMY}.csv")).itertuples(index=False):
            en[t.rms] = (float(t.fede_kcal), float(t.fede_price))
        for reg in covered:
            if reg in skip or reg not in Rr:
                continue
            i = Rr[reg]
            v = 0.0
            for c, j in Cc.items():
                if c in dairy_fed or not (F0[i, j] > 0 and REF[i, j] > 0):
                    continue
                dF = F0[i, j] * g.get((reg, c), 0.0)
                v -= p_welfareRes_ProfitFeed(REF[i, j], PR[i, j], F0[i, j], dF)
            for rms, d in P_["rms"].items():
                if d.get("tr") != reg or rms not in en:
                    continue
                ph = float(fede.get(rms, 1.0))
                dE = sum(d["kcal"].get(x, 0.0) * sum(h * ((ph if y == "FEDE" else float(PRd.at[reg, y])) - 1.0)
                                                      for y, h in d["terms"].get(x, {}).items()
                                                      if y == "FEDE" or y in PRd.columns)
                         for x in d["feed0"])
                v += p_welfareRes_ProfitFeed(en[rms][1], ph, en[rms][0], dE)
            out["feed"][reg] = v / 1000.0
        by_reg: Dict[str, list] = {}
        _dairy = set(self.DAIRY_TRADED.values())
        for (reg, c), prm in fdp.items():
            if reg in covered and c not in _dairy:
                continue                                     # CAPRI's feed functions above; the dairy products fed
            by_reg.setdefault(reg, []).append((c, prm))      # keep the FMIL block (as the demand)
        for reg, items in by_reg.items():
            if reg in skip or reg not in Rr:
                continue
            i = Rr[reg]
            v = 0.0
            for c, prm in items:
                j = Cc[c]
                if not (F0[i, j] > 0 and REF[i, j] > 0):
                    continue
                rc = PR[i, j]
                ec = float(prm["elasticities"].get(c, 0.0))
                # the goods before c in the order are at their simulation prices, the later ones at base
                C = 1.0
                for jn, e in prm["elasticities"].items():
                    if jn != c and jn in Cc and Cc[jn] < j and REF[i, Cc[jn]] > 0:
                        C *= PR[i, Cc[jn]] ** e
                I = np.log(rc) if abs(ec + 1.0) < 1e-12 else (rc ** (ec + 1.0) - 1.0) / (ec + 1.0)
                v -= F0[i, j] * REF[i, j] * C * I
            out["feed"][reg] = out["feed"].get(reg, 0.0) + v / 1000.0
        return out

    def _noneu_land_welfare_params(self) -> dict:
        """CAPRI's land owners' normalised quadratic revenue function per non-EU CAPRI region with a land market
        (reports/welfare.gms l. 349-360): {rms: {"tr": trade region, "lu": its luEla types with land and rent, "lev",
        "rent": the trend point's land (1000 ha) and rents (EUR per ha; noneu_land_market_<year>.csv, CAPRI's LEVL and D_AREA at
        the calibration point), "inpe": DATA(RMS, "PPri", "Inpe", "TRD"), "H": {(a, b): p_hessLU}, "c": {a: p_cnstLU}}}
        (noneu_land_elas_<year>.csv: p_elasLU at "Cal", tools/build/build_noneu_land_welfare.py); {} without the files."""
        cached = getattr(self, "_land_welf_cache", None)
        if cached is not None:
            return cached
        inp = self._inp()
        el = inp.csv(_sim_name("noneu_land_elas_{SIMY}.csv"), required=False, keep_default_na=False)
        lm = inp.csv(_sim_name("noneu_land_market_{SIMY}.csv"), required=False, keep_default_na=False)
        out: dict = {}
        if el is not None and lm is not None:
            E = {rms: g for rms, g in el.groupby("rms", sort=True)}
            for rms, g in lm.groupby("rms", sort=True):
                if rms not in E:
                    continue
                lev = {u: float(v) for u, v in zip(g.lu, g.land_kha)}
                rnt = {u: float(v) for u, v in zip(g.lu, g.rent)}
                L = [u for u in LU_ELA if lev.get(u) and rnt.get(u)]
                e = E[rms]
                inpe = float(e.inpe.iloc[0])
                H = {(a, b): p_hessLU(float(v), lev[a], rnt[b], inpe)
                     for a, b, v in zip(e.lu, e.lu1, e.elas) if a in L and b in L and float(v) != 0.0}
                c = {a: p_cnstLU(lev[a], {b: h for (a_, b), h in H.items() if a_ == a}, rnt, inpe) for a in L}
                out[rms] = {"tr": str(g.trade_region.iloc[0]), "lu": L, "lev": lev, "rent": rnt, "inpe": inpe,
                            "H": H, "c": c}
        self._land_welf_cache = out
        return out

    def _welfare_agr_land(self, reg: str, r: pd.DataFrame, products: set) -> float:
        """The land rows of ProfitAgr of trade region reg (CAPRI's ProdNQ_ land netputs TCRP, FODFAL, FRUN in the farms'
        profit with %supremaMrk%, reports/welfare.gms l. 296-328; p_welfareRes_ProfitAgr_landRows), EUR million, summed
        over its CAPRI regions with a land market: the rents' change at the land solve's (ev.land_now), the products'
        price ratios r, the raw milk's of the dairy block, FEDE's of the feed energy balance (ev.fede_now); products the
        products whose rows the products' part integrates (and raw milk, _welfare_dairy's). The rows' sign by
        market.welfare_land_rows: "capri" as CAPRI's code has it (the market's sign: a higher rent raises the profit),
        "consistent" turned back as l. 297-303 do for LAND (the farms pay it). 0 without a land market (until 2
        December 2026 always 0: register DEP-43)."""
        P = self._noneu_land_params()
        dr_all = self.land_by_type(getattr(self.ev, "land_now", None)) or {}
        if not P or not dr_all or reg not in r.index:
            return 0.0
        sign = 1.0 if str(_settings().get("market.welfare_land_rows")) == "capri" else -1.0
        P0all = self._welf_land_prices()
        _wl = self.ev.dairy_world_last or {}
        _wp = self._dairy_world_params() or {}
        _mr = {g: 1.0 + float(v["z"][_wp[g]["iM"]]) for g, v in _wl.items() if g in _wp and "z" in v}
        milk_rms = {m for m, a in ((_wp.get(reg) or {}).get("rms") or {}).items() if a.get("SM", 0.0) > 0} \
            if reg in _mr else set()
        fede = self.ev.fede_now or {}
        ra = r.loc[reg]
        v = 0.0
        for rms, d in P.items():
            if d["tr"] != reg or rms not in dr_all or not d["free"]:
                continue
            fl = [d["lu"][i] for i in d["free"]]
            rho = {y: float(ra[y]) for y in ra.index}
            rho["MILK"] = float(_mr.get(reg, 1.0))
            rho["FEDE"] = float(fede.get(rms, 1.0))
            rows = {l: {y: h for y, h in d["rows"][l].items() if y in rho} for l in fl}
            H_land = {(fl[i], fl[j]): float(d["H"][i, j]) for i in range(len(fl)) for j in range(len(fl))
                      if d["H"][i, j] != 0.0}
            keep = set(products) | ({"MILK"} if rms in milk_rms else set())
            prod = {z: t for z, t in d["prod"].items() if z in keep}
            # the FEDE row's land columns (its cross terms with the land rows): reports/welfare.gms l. 301-302 turn the
            # FEDE row, so g_Fl = -g_lF, the land row's FEDE coefficient by the symmetry of CAPRI's p_hessNQSupp (rows
            # hold g_lF x P0_FEDE); until 2 December 2026 left out (register DEP-43)
            p0f = float(P0all.get(rms, {}).get("FEDE", 0.0) or 0.0)
            if p0f > 0 and "FEDE" in rho:
                gF = {l: -float(rows[l]["FEDE"]) / p0f for l in fl if float(rows.get(l, {}).get("FEDE", 0.0) or 0.0)}
                if gF:
                    prod["FEDE"] = gF
            rent0 = {d["lu"][i]: float(d["rent0"][i]) for i in d["free"]}
            v += p_welfareRes_ProfitAgr_landRows(dict(zip(fl, map(float, d["L0"]))), rent0, dr_all[rms], rows, rho,
                                                 H_land, prod, P0all.get(rms, {}), rho, sign)
        return v

    def _welfare_xx1_params(self) -> dict:
        """CAPRI's market supply functions per non-EU CAPRI region in its welfare report's form (reports/welfare.gms
        l. 289-339), from the model's tables: {rms: {"tr", "inpe", "order": the netputs to attribute in CAPRI's label
        order (noneu_supply_order.csv; FEDE, the last, left out: its own diagonal is not in the tables), "hess":
        {(z, y): H_zy} after the welfare's turn of the FEDE row (l. 301-302; the land rows as the market has them,
        arm/market1.gms l. 593), "cnst": {z: c_z} (arm/cal_cnst_terms.gms, p_cnstNQSupp), "ps0": {z: normalised price
        at the calibration point}, "ppri0", "supp", "q0": {z: price, support, quantity there}, "code": {z: the model's
        code}, "XX": the products}}; {} without the order file. The FEDE row is the FEDE column of every row, the land
        rows' turned back (CAPRI's Hessian is symmetric before market1.gms turns the land rows)."""
        cached = getattr(self, "_welf_xx1_cache", None)
        if cached is not None:
            return cached
        inp = self._inp()
        od = inp.csv("noneu_supply_order.csv", required=False, keep_default_na=False)
        out: dict = {}
        if od is None:
            self._welf_xx1_cache = out
            return out
        pos = {str(x): int(p) for x, p in zip(od.capri_x, od.position)}
        nq = inp.csv(_sim_name("noneu_market_supply_nq_{SIMY}.csv"), keep_default_na=False)
        prod = inp.csv(_sim_name("noneu_market_prod_{SIMY}.csv"), keep_default_na=False)
        q_prod = {(t.rms, t.capri_x): float(t.prod_kt) for t in prod.itertuples(index=False)}
        lm = inp.csv(_sim_name("noneu_land_market_{SIMY}.csv"), keep_default_na=False)
        q_land = {(t.rms, t.lu): float(t.land_kha) for t in lm.itertuples(index=False)}
        fe = {t.rms: (float(t.fede_kcal), float(t.fede_price)) for t in
              inp.csv(_sim_name("noneu_feed_energy_{SIMY}.csv"), keep_default_na=False).itertuples(index=False)}
        lands = {str(u) for u in lm.lu}                         # the land types (the land market's, xx1Land among them)
        for rms, g in nq.groupby("rms", sort=True):
            inpe = float(g.inpe.iloc[0])
            H = {(t.capri_x, t.capri_y): float(t.h) for t in g.itertuples(index=False) if t.capri_y != ""}
            ppri0 = {t.capri_y: float(t.ppri_y) for t in g.itertuples(index=False) if t.capri_y != ""}
            supp = {t.capri_y: float(t.support_y or 0.0) for t in g.itertuples(index=False) if t.capri_y != ""}
            code = {t.capri_x: t.x for t in g.itertuples(index=False)}
            code.update({t.capri_y: t.y for t in g.itertuples(index=False) if t.capri_y != ""})
            rows_ = list(dict.fromkeys(g.capri_x))
            q0 = {z: (q_land.get((rms, z), 0.0) if z in lands else q_prod.get((rms, z), 0.0)) for z in rows_}
            if rms in fe:
                q0["FEDE"], ppri0["FEDE"] = fe[rms]
            ps0 = {z: p / inpe for z, p in ppri0.items()}
            # ProdNQ_'s constants (cal_cnst_terms.gms), the market's Hessian (land rows turned, FEDE row not there)
            priced = {y: ps0[y] for y in ps0 if q0.get(y, 0.0) > 0.0}
            cnst = {x: p_cnstNQSupp(q0[x], {y: h for (a, y), h in H.items() if a == x}, priced)
                    for x in rows_ if q0.get(x, 0.0) > 0.0 and any(a == x for (a, _) in H)}
            # the FEDE row: CAPRI's symmetric H_Fy = H_yF (a land row's FEDE entry turned back), then l. 301-302's turn
            if "FEDE" in ps0:
                for (a, y), h in list(H.items()):
                    if y == "FEDE" and a != "FEDE":
                        H[("FEDE", a)] = -(-h if a in lands else h)
            order = sorted((z for z in rows_ if z in pos and z != "FEDE"), key=pos.get)
            out[rms] = {"tr": str(g.trade_region.iloc[0]), "inpe": inpe, "order": order, "hess": H, "cnst": cnst,
                        "ps0": ps0, "ppri0": ppri0, "supp": supp, "q0": q0, "code": code,
                        "XX": {z for z in rows_ if z not in lands}, "lands": {z for z in rows_ if z in lands}}
        self._welf_xx1_cache = out
        return out

    def _welfare_agr_xx1(self, r: pd.DataFrame) -> Optional[pd.DataFrame]:
        """CAPRI's farms' profit per netput of the market regions without supply models (p_welfareRes(RMS, "ProfitAgr",
        XX1), reports/welfare.gms l. 289-339; p_welfareRes_ProfitAgr_XX1), at the market solution: the products'
        prices from their market price ratios r (the producer price moves by its market part, (PPRI0 - support) x
        (r - 1), as in ProdNQ_'s table), raw milk's from its dairy block, the land types' rents from the land solve
        (ev.land_now), FEDE held at the calibration point (CAPRI shifts it last). Rows (trade region, CAPRI's product
        code), column ProfitAgr, EUR million (levels: the change plus the netput's value at the trend point, CAPRI's
        market data at the calibration point); summed over a trade region's CAPRI regions. None without the order file.
        The model's total ProfitAgr is not changed by it (its sum of the products' integrals and the land rows).
        Switzerland's raw milk: the table carries no support for it (CAPRI's PS_CAL adds PSEd + PSEi + AREP (1 - DECP)),
        so its row is not CAPRI's (the one region; KB plans/dep43/PRODUCTS_ATTRIBUTION_2026-12-02.md)."""
        P = self._welfare_xx1_params()
        if not P:
            return None
        skip = set(self.EU) | set(getattr(self, "SUP", ()))
        dr_all = self.land_by_type(getattr(self.ev, "land_now", None)) or {}
        _wl = self.ev.dairy_world_last or {}
        _wp = self._dairy_world_params() or {}
        _mr = {g: 1.0 + float(v["z"][_wp[g]["iM"]]) for g, v in _wl.items() if g in _wp and "z" in v}
        acc: Dict[tuple, float] = {}
        for rms, d in P.items():
            reg = d["tr"]
            if reg in skip or reg not in r.index or not d["order"]:
                continue
            ra = r.loc[reg]
            ps_y = dict(d["ps0"])
            for z in d["order"]:
                if z in d["lands"]:
                    ps_y[z] = (d["ppri0"][z] + float((dr_all.get(rms) or {}).get(z, 0.0))) / d["inpe"]
                    continue
                c = d["code"].get(z)
                rho = float(_mr.get(reg, 1.0)) if z == "MILK" else (float(ra[c]) if c in ra.index else 1.0)
                p0, sp = d["ppri0"].get(z, 0.0), d["supp"].get(z, 0.0)
                ps_y[z] = (p0 + (p0 - sp) * (rho - 1.0)) / d["inpe"]
            ppri_trd = {z: d["ppri0"].get(z, 0.0) for z in d["order"]}
            v = p_welfareRes_ProfitAgr_XX1(d["order"], d["cnst"], d["hess"], d["ps0"], ps_y, d["inpe"], d["q0"],
                                           ppri_trd, d["XX"])
            for z, w in v.items():
                acc[(reg, z)] = acc.get((reg, z), 0.0) + float(w)
        if not acc:
            return None
        idx = pd.MultiIndex.from_tuples(list(acc), names=["region", "product"])
        return pd.DataFrame({"ProfitAgr": list(acc.values())}, index=idx)

    def _welf_land_prices(self) -> Dict[str, Dict[str, float]]:
        """{rms: {product: CAPRI's base producer price with its support (ppri_y + support_y of
        noneu_market_supply_nq_<year>.csv: DATA PPri, and for raw milk PSEd + PSEi + AREP (1 - DECP), at the calibration
        point)}}, the P0 of the land rows' cross terms."""
        c = getattr(self, "_welf_land_p0", None)
        if c is None:
            c = {}
            for t in self._inp().csv(_sim_name("noneu_market_supply_nq_{SIMY}.csv"), keep_default_na=False).itertuples(index=False):
                c.setdefault(t.rms, {})[t.y] = float(t.ppri_y) + float(t.support_y or 0.0)
            self._welf_land_p0 = c
        return c

    def _welfare_landuse(self) -> Dict[str, float]:
        """ProfitLandUse of the market regions without supply models (CAPRI's land owners, reports/welfare.gms
        l. 345-405 with %supremaMrk% on): per CAPRI region the land owners' surplus over its land types at the market's
        rents (the free rents TCRP, FODFAL, FRUN at the land solve's, ev.land_now; forest, artificial and other land
        at their calibration rents, as CAPRI's), summed to the trade regions; EUR million in CAPRI's money, levels
        (the types' rent income at the trend point plus the change). Until 2 December 2026 not reported (register
        DEP-43)."""
        P = self._noneu_land_welfare_params()
        if not P:
            return {}
        dr = self.land_by_type(getattr(self.ev, "land_now", None)) or {}
        out: Dict[str, float] = {}
        skip = set(self.EU) | set(getattr(self, "SUP", ()))
        for rms, d in P.items():
            if d["tr"] in skip or d["tr"] not in self.regions:
                continue
            sim = {u: d["rent"][u] + float((dr.get(rms) or {}).get(u, 0.0)) for u in d["lu"]}
            W = p_welfareRes_ProfitLanduse(d["lu"], d["lev"], d["rent"], sim, d["inpe"], d["H"], d["c"])
            out[d["tr"]] = out.get(d["tr"], 0.0) + float(sum(W.values()))
        return out

    # ------------------------------------------------------------------
    # tariffs and quota rents (l. 545-650)
    # ------------------------------------------------------------------
    def _welfare_trade(self, r: pd.DataFrame, D: pd.DataFrame, pc: dict) -> Dict[str, Dict[str, float]]:
        """TariffRev and TRQRents per model region (EUR million, levels: CAPRI's are levels too, no base offset).

        Per flow from exporter j to importer i (i != j, not between the EU's trade blocks): the importer pays the
        import price p_ij (CAPRI impPrice_: (Fob + transport)(1 + ad valorem) + specific, with the TRQ regime);
        exporter's price and transport are a0_ij r_j + tc_ij; the wedge X_ij (p_ij - a0_ij r_j - tc_ij) is tariffs
        plus, under an EU quota, the quota rent: CAPRI's rent = (import price - in-quota price) x min(imports under
        the quota, quota) (reports/sol_market.gms l. 1127), here gap x sigmoid(fill) x min(share x imports, quota),
        the import price under the sigmoid regime being the in-quota price plus sigmoid x gap. The rent goes half to
        the importer, half to the exporter (welfare.gms l. 646-659); tariffs to the importer."""
        tar: Dict[str, float] = {}
        rent: Dict[str, float] = {}
        R = list(self.regions)
        eu = set(self.EU)
        for c, sc in (self.par.bilat or {}).items():
            if c not in r.columns or c not in pc:
                continue
            rc = r[c].reindex(R).to_numpy(dtype=float)
            p = pc[c]
            X, _ = sc.flows(D[c].reindex(R).to_numpy(dtype=float), rc, p)
            tc = sc.tc if sc.tc is not None else np.zeros_like(sc.a0)
            wedge = p - sc.a0 * rc[None, :] - tc
            n = len(R)
            rent_ij = np.zeros((n, n))
            # CAPRI's quota rents (reports/sol_market.gms l. 1127): (import price - the in-quota price) x the in-quota
            # imports, min(imports, TrqNT); here per flow: the flow's rates over the quota's preferential ones on its
            # exporter price plus transport, on the flow's share of the in-quota imports (bilateral quotas, then the
            # global quotas' flows)
            if getattr(sc, "trq_sigma", None) is not None:
                ta, ts = sc._trq_rates(sc.trq_sigma, sc.trq_sigmaW)
                base = sc.a0 * rc[None, :] + tc
                for k, q in enumerate(sc.trq_quotas or ()):
                    ixq = np.ix_(q["rows"], q["cols"])
                    fill = float(X[ixq].sum())
                    if fill <= 0 or q["Q"] <= 0:
                        continue
                    rent_ij[ixq] = p_trqBilat_Rent(base[ixq], ta[ixq], q["ta_pref"], ts[ixq], q["ts_pref"], X[ixq],
                                                   q["Q"], fill)
                for g in sc.trq_globals or ():
                    imp = float(X[g["cover"]].sum())
                    if imp <= 0 or g["Q"] <= 0:
                        continue
                    rent_ij[g["cover"]] = p_trqBilat_Rent(base, ta, g["ta_pref"], ts, g["ts_pref"], X, g["Q"],
                                                          imp)[g["cover"]]
            for i, imp in enumerate(R):
                for j, exp in enumerate(R):
                    if i == j or X[i, j] <= 0 or (imp in eu and exp in eu):
                        continue
                    w = float(X[i, j] * wedge[i, j])
                    rt = max(0.0, float(rent_ij[i, j]))
                    tar[imp] = tar.get(imp, 0.0) + (w - rt) / 1000.0
                    rent[imp] = rent.get(imp, 0.0) + 0.5 * rt / 1000.0
                    rent[exp] = rent.get(exp, 0.0) + 0.5 * rt / 1000.0
        return {"tariff": tar, "rent": rent}

    def _welfare_base(self) -> Dict[str, Dict[str, float]]:
        """CAPRI's base value of each component per model region (welfare_base_2030.csv: per CAPRI region, summed
        to the model's market regions; the EU's member states to their trade block)."""
        cached = getattr(self, "_welf_base_cache", None)
        if cached is not None:
            return cached
        bb = self._inp().csv(_sim_name("welfare_base_{SIMY}.csv"))
        out: Dict[str, Dict[str, float]] = {}
        for rms, mr, comp, v in bb[["rms", "model_region", "component", "value"]].itertuples(index=False):
            if mr == "EU27":
                mr = self.eu_region_of_ms(rms) or mr
            d = out.setdefault(str(mr), {})
            d[str(comp)] = d.get(str(comp), 0.0) + float(v)
        self._welf_base_cache = out
        return out

    # ------------------------------------------------------------------
    # the report
    # ------------------------------------------------------------------
    def _capri_welfare(self, r: pd.DataFrame, PAr: pd.DataFrame, S: pd.DataFrame, D: pd.DataFrame,
                       pc: dict) -> pd.DataFrame:
        """CAPRI's welfare components per market region at the market solution (EUR million, levels: CAPRI's base
        value plus the change from the calibration point), and their sum, Welfare. The EU's and Norway's
        farm profit, land rents and budget (ProfitAgr, ProfitLandUse, PSEs of the regions with supply models) come
        from the supply models (model level)."""
        ev = getattr(self, "_welfare_eval", None) or {}
        PR, P0, F0, REF = ev.get("PR"), ev.get("P0"), ev.get("F0"), ev.get("REF")
        rows = {reg: dict.fromkeys(self.WELFARE_COMPONENTS, 0.0) for reg in self.regions}
        if PR is None:
            return pd.DataFrame.from_dict(rows, orient="index")

        def add(comp, d):
            for reg, v in (d or {}).items():
                if reg in rows:
                    rows[reg][comp] += float(v)
        add("CSSP", self._welfare_cssp(PR))
        add("ProfitProc", self._welfare_proc_nq(PR, P0))
        if self._crush_params():
            dom0 = self._dom0()
            dp = dom0.reindex(index=r.index, columns=r.columns) * PAr
            oc = sorted({x for v in self.CRUSH_CHAINS.values() for x in v if x in r.columns})
            dp[oc] = dom0.reindex(index=r.index, columns=oc) * r[oc]
            add("ProfitProc", self._welfare_crush(dp))
        add("ProfitProc", self._welfare_biofuel_byproducts(r, S))
        dy = self._welfare_dairy()
        add("ProfitDairy", dy["dairy"])
        add("ProfitAgr", dy["milk"])
        af = self._welfare_agr_feed(r, S, PR, F0, REF)
        add("ProfitAgr", af["agr"])
        add("ProfitFeed", af["feed"])
        tr = self._welfare_trade(r, D, pc)
        add("TariffRev", tr["tariff"])
        add("TRQRents", tr["rent"])
        add("ProfitLandUse", self._welfare_landuse())
        for reg, comps in self._welfare_base().items():           # CAPRI's levels: the base values
            if reg in rows:
                for comp, v in comps.items():
                    if comp in rows[reg]:
                        rows[reg][comp] += float(v)
        df = pd.DataFrame.from_dict(rows, orient="index")
        df["Welfare"] = p_welfareRes_Welfare(df[list(self.WELFARE_COMPONENTS)])
        df.index.name = "region"
        return df
