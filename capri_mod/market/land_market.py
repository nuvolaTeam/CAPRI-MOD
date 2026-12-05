"""MarketModule: CAPRI's market land block outside the EU (arm/market_model.gms l. 1543-1572, 1696-1790): the land
markets of the non-EU CAPRI regions without supply models, their parameters, the rents that clear them at the market's
prices and the products' supply terms in the rents.

Part of capri_mod.market.market_module.MarketModule (a mixin); moved out of supply.py on 29 November 2026, with the
land solve split per region for the LULUCF block's GLUC cost (capri_mod/market/lulucf.py). CAPRI references are in
the methods' docstrings."""
from __future__ import annotations

from typing import Optional

import numpy as np
import pandas as pd

from capri_mod.data.inputs import sim_name as _sim_name
from capri_mod.settings import current as _settings


class LandMarketMixin:
    """The non-EU land markets of MarketModule (CAPRI's LandSupplyMNL_, LndSupplyEqualsDemand_, rentFromProdpriceLand_;
    the equations in capri_mod/market/equations/market_model/land.py)."""

    def _noneu_land_params(self) -> dict:
        """Per non-EU CAPRI region with a land market (tools/build/build_noneu_market_supply_nq.py
        build_land_market): {rms: {"tr": trade region, "lu": the MNL's land types, "free": indexes of the free rents
        (TCRP, FODFAL, FRUN), "alu", "B" (p_bLu, per EUR/ha), "avail" (ARTO - INLW, 1000 ha), "rent0", "L0" (the free
        types' land at calibration), "H" (free x free: the land demand rows' rent terms, p_hessNQSupp / INPE, 1000 ha
        per EUR/ha; the rows' sign turned as arm/market1.gms l. 593), "rows" ({lu: {y: h_ratio}}: the land demand's
        terms in the model prices, MILK and FEDE), "prod" ({x: {lu: h / INPE}}: the products' and raw milk's terms in
        the rents)}."""
        c = getattr(self, "_noneu_land_cache", None)
        if c is not None:
            return c
        out: dict = {}
        inp = self._inp()
        eu_ = set(self.EU)
        lm = inp.csv(_sim_name("noneu_land_market_{SIMY}.csv"), keep_default_na=False)
        for rms, g in lm.groupby("rms", sort=True):
            tr = str(g.trade_region.iloc[0])
            if tr not in self.regions or tr in eu_:
                continue
            g = g.set_index("lu")
            lus = [u for u in ("FORE", "ARTIF", "OLND") + self.MARKET_LAND if u in g.index]
            free = [i for i, u in enumerate(lus) if int(g.at[u, "endogenous"]) == 1]
            out[rms] = {"tr": tr, "lu": lus, "free": free, "alu": g.loc[lus, "alu"].to_numpy(dtype=float),
                        "B": np.zeros((len(lus), len(lus))), "avail": float(g.avail_kha.iloc[0]),
                        "rent0": g.loc[lus, "rent"].to_numpy(dtype=float),
                        "L0": np.array([float(g.at[lus[i], "land_kha"]) for i in free]),
                        "H": np.zeros((len(free), len(free))), "rows": {lus[i]: {} for i in free}, "prod": {}}
        for t in inp.csv(_sim_name("noneu_land_mnl_{SIMY}.csv"), keep_default_na=False).itertuples(index=False):
            d = out.get(t.rms)
            if d is not None and t.lu in d["lu"] and t.lu1 in d["lu"]:
                d["B"][d["lu"].index(t.lu), d["lu"].index(t.lu1)] = float(t.b)
        land = set(self.MARKET_LAND)
        for t in self._prodnq_rows(_sim_name("noneu_market_supply_nq_{SIMY}.csv")):   # less the fixed small cells
            d = out.get(t.rms)
            if d is None or not t.y:
                continue
            fl = [d["lu"][i] for i in d["free"]]
            if t.x in land:
                if t.x not in fl:
                    continue
                if t.y in land:
                    if t.y in fl:
                        d["H"][fl.index(t.x), fl.index(t.y)] += float(t.h) / float(t.inpe)
                else:
                    d["rows"][t.x][t.y] = d["rows"][t.x].get(t.y, 0.0) + float(t.h_ratio)
            elif t.y in fl:
                p_ = d["prod"].setdefault(t.x, {})
                p_[t.y] = p_.get(t.y, 0.0) + float(t.h) / float(t.inpe)
        self._noneu_land_cache = out
        return out

    def noneu_land_solve(self, ratio: pd.DataFrame, milk_ratio: Optional[dict] = None,
                         fede: Optional[dict] = None, start: Optional[dict] = None) -> dict:
        """The rents of the non-EU land markets at the market's prices: per CAPRI region the free rents r (TCRP,
        FODFAL, FRUN) at which the MNL land supply equals the land demand of ProdNQ_,

            (ARTO - INLW) exp(aLU_l + sum_k bLu_lk r_k) / sum_m exp(aLU_m + sum_k bLu_mk r_k)
                = L0_l + sum_y h_ly (price ratio_y - 1) + sum_k H_lk (r_k - r0_k)          (l free),

        LandSupplyMNL_ = LndSupplyEqualsDemand_ with ProdNQ_'s land rows (arm/market_model.gms l. 1543-1572, 1696-1745;
        the rents of FORE, ARTIF, OLND fixed; rent = producer price + PSEd, rentFromProdpriceLand_, so the change of the
        rent is the change of the land's producer price). Newton's method on the three rents from start (the latest
        solution) or the calibration point. ratio: the trade regions' producer price ratios (regions x commodities);
        milk_ratio: {trade region: raw milk price ratio}; fede: {CAPRI region: FEDE ratio}. Returns {rms: the change
        of the free rents from calibration (EUR/ha), in the order of params["free"]}."""
        P = self._noneu_land_params()
        gcs = getattr(self.ev, "gluc_cost_now", None) or {}
        out = {}
        for rms, d in P.items():
            if d["tr"] not in ratio.index or not d["free"]:
                continue
            out[rms] = self.noneu_land_region(rms, ratio, milk_ratio, fede, (start or {}).get(rms), gcs.get(rms))
        return out

    def noneu_land_base(self, rms: str, ratio: pd.DataFrame, milk_ratio: Optional[dict] = None,
                        fede: Optional[dict] = None) -> np.ndarray:
        """The free types' land demand of CAPRI region rms at the market's prices before the rents' terms: L0 + the
        ProdNQ_ land rows' terms in the prices, raw milk and feed energy (noneu_land_solve's arguments)."""
        d = self._noneu_land_params()[rms]
        tr = d["tr"]
        ra = ratio.loc[tr]
        mr = milk_ratio or {}
        fe = fede or {}
        fl = [d["lu"][i] for i in d["free"]]
        base = d["L0"].copy()
        for i, u in enumerate(fl):
            v = 0.0
            for y, h in d["rows"][u].items():
                if y == "FEDE":
                    v += h * (float(fe.get(rms, 1.0)) - 1.0)
                elif y == "MILK":
                    v += h * (float(mr.get(tr, 1.0)) - 1.0)
                elif y in ra.index:
                    v += h * (float(ra[y]) - 1.0)
            base[i] += v
        return base

    def noneu_land_region(self, rms: str, ratio: pd.DataFrame, milk_ratio: Optional[dict] = None,
                          fede: Optional[dict] = None, start=None, gc=None, base=None) -> np.ndarray:
        """The change of the free rents (EUR/ha) that clears CAPRI region rms's land market (noneu_land_solve), from
        start (None: the calibration point), with gc the land types' GLUC cost per ha in the rents (None: none) and
        base noneu_land_base's demand (None: computed)."""
        d = self._noneu_land_params()[rms]
        if base is None:
            base = self.noneu_land_base(rms, ratio, milk_ratio, fede)
        fr = np.asarray(d["free"])
        dr = np.array(start if start is not None else np.zeros(len(fr)), dtype=float)
        scale = np.maximum(d["L0"], 1.0)
        # the land block's equations written once in CasADi (supply_ad.land_residual_function), with their exact
        # Jacobian; this Newton is the solver until the whole-market system takes the rents as unknowns (with the
        # GLUC cost per ha of the region's land types in the rents under a price on the market regions' GLUC,
        # lulucf_market: capri_mod/market/lulucf.py; zeros without one)
        lf = self.__dict__.setdefault("_land_fn_cache", {}).get(rms)
        if lf is None or lf[0] is not d:
            from capri_mod.market.supply_ad import land_residual_function
            lf = (d, land_residual_function(f"land_{rms}", d))
            self._land_fn_cache[rms] = lf
        g = np.zeros(len(d["lu"])) if gc is None else np.asarray(gc, float)

        def F(dr_):
            Fv, J = lf[1](dr_, base, g)
            return np.asarray(Fv).ravel(), np.asarray(J).reshape(len(fr), len(fr))
        Fv, J = F(dr)
        _stall_tol = float(_settings().get("market.land_stall_tol"))
        for _ in range(100):
            if np.max(np.abs(Fv) / scale) < 1e-13:
                break
            step = np.linalg.solve(J, -Fv)
            t = 1.0
            n0 = np.max(np.abs(Fv) / scale)
            while True:
                F1, J1 = F(dr + t * step)
                if np.max(np.abs(F1) / scale) < n0 or t < 1e-6:
                    break
                t *= 0.5
            dr, Fv, J = dr + t * step, F1, J1
        else:
            # the 1e-13 target not met in 100 steps: accepted where the residual is within market.land_stall_tol
            # (round-off: the line search no longer reduces it), else the run stops
            if not np.max(np.abs(Fv) / scale) < _stall_tol:
                raise RuntimeError(f"market: the land market of {rms} did not clear (residual {np.max(np.abs(Fv)):.3g})")
        return dr

    def land_by_type(self, land: Optional[dict]) -> Optional[dict]:
        """{rms: change of the free rents} (noneu_land_solve) as {rms: {land type: EUR/ha}}; None for None."""
        if not land:
            return None
        P = self._noneu_land_params()
        return {rms: dict(zip([P[rms]["lu"][i] for i in P[rms]["free"]], (float(x) for x in v)))
                for rms, v in land.items() if rms in P}

    def _noneu_land_shift(self, reg, by_rms: bool = False) -> dict:
        """The change of the supply of the trade region's products from its CAPRI regions' land rents (ProdNQ_'s
        terms in the rents, kt): {x: kt}, or {x: {rms: kt}} with by_rms."""
        land = self.ev.land_now or {}
        out: dict = {}
        for rms, d in self._noneu_land_params().items():
            if d["tr"] != reg or rms not in land:
                continue
            fl = [d["lu"][i] for i in d["free"]]
            dr = dict(zip(fl, land[rms]))
            for x, t in d["prod"].items():
                v = sum(h * dr.get(u, 0.0) for u, h in t.items())
                if by_rms:
                    out.setdefault(x, {})[rms] = out.get(x, {}).get(rms, 0.0) + v
                else:
                    out[x] = out.get(x, 0.0) + v
        return out
