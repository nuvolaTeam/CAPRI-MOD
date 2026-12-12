"""The supply side at CAPRI's Green Deal 2030 prices (the mirror of tools/check/check_market_gd.py): given CAPRI's own
market prices, do the regional models give CAPRI's supply? (KNOWN_ISSUES K196: the Green Deal's N-surplus dual.)

The run script's Green Deal run (tools/run/run_f2f.py: the baseline, then the scenario) with one change: in the
scenario, after each market solve, the prices handed to the supply models are CAPRI's Green Deal prices over its
reference (capri_data/validation/greendeal_2030/capri_gd_market_2030.csv, tools/build/extract_capri_gd_market.py):

  EU blocks        the producer prices PMRK (scenario over reference) through the market's eu_premium_reg and, weighted
                   by CAPRI's scenario production, eu_premium
  raw milk         per member state CAPRI's PPRI ratio (its PMRK of MILK is a constant of its market data); the EU's and
                   the blocks' milk price as the member states' weighted by CAPRI's milk production
  Norway           sup_price_ratio, CAPRI's PMRK ratio
  young animals    in the scenario cleared between the market solves from the supply models' response (the model's
                   other mode of young_animals), so that they clear at CAPRI's product prices; the market's in-market
                   clearing would clear them at its own product prices, which the supply models no longer see

The market still solves (its side outputs, feed and the dairy blocks' state, are kept); the manure pools stay
endogenous. A commodity without a CAPRI price keeps the market's. With the prices fixed each region's response is its
own, so the run is comparable with CAPRI region by region, also on a subset of regions; quantities set jointly with
the EU's prices (the N-surplus dual, K196) are comparable on the full EU only. A check, not the model: it reads
CAPRI's results, which the model itself never takes (CAPRI's results check, they do not steer).

    python tools/check/check_supply_gd.py OUT.pkl [--regions R1,R2,...] [--label LABEL] [-- run_f2f options]

OUT.log beside OUT.pkl records each market solve's setting of the prices. Without --regions the run's own regions
(the full EU).
"""
from __future__ import annotations

import argparse
import copy
import runpy
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path.insert(0, str(ROOT))

from capri_mod.csvio import read_csv  # noqa: E402

TABLE = DATA_DIR / "validation" / "greendeal_2030" / "capri_gd_market_2030.csv"


def _tables():
    """CAPRI's Green Deal over its reference: the EU blocks' PMRK ratios, the member states' PPRI ratios, CAPRI's
    scenario production (the weights)."""
    t = read_csv(TABLE, keep_default_na=False, na_values=[""])

    def piv(item, col):
        return t[t["item"] == item].pivot_table(index="region", columns="commodity", values=col, aggfunc="sum")
    return piv("PMRK", "scen") / piv("PMRK", "ref"), piv("PPRI", "scen") / piv("PPRI", "ref"), piv("PROD", "scen")


def install(log, flag):
    """The price setting after each market solve of the scenario and the young animals' clearing between the solves
    (wrapping MarketModule.solve, CAPRIModel.run and the young animals' in-market switch)."""
    from capri_mod import model as M
    from capri_mod.coupling import young_animals as YA
    from capri_mod.market.market_module import MarketModule as MM
    PM, PP, PROD = _tables()
    saved = {}

    def ratio(rg, c):
        v = PM.at[rg, c] if (rg in PM.index and c in PM.columns) else np.nan
        return float(v) if (pd.notna(v) and np.isfinite(v) and v > 0) else None

    orig_solve = MM.solve

    def solve(self, *a, **k):
        if saved:
            # the market solves from its own state: the prices set for the supply models taken back first
            for k_, v_ in saved.items():
                if k_ == "dairy_last":
                    self.ev.dairy_last = v_
                else:
                    setattr(self, k_, v_)
            saved.clear()
        eq = orig_solve(self, *a, **k)
        if not flag["scen"]:
            return eq
        flag["n"] += 1
        saved.update(eu_premium=self.eu_premium.copy(), eu_premium_reg=self.eu_premium_reg.copy(),
                     sup_price_ratio=None if self.sup_price_ratio is None else self.sup_price_ratio.copy(),
                     dairy_last=copy.deepcopy(self.ev.dairy_last))
        widx = (eq.world_prices / self.world_prices_base.clip(lower=1e-9)).reindex(self.commodities).fillna(1.0)
        dl = copy.deepcopy(self.ev.dairy_last) if self.ev.dairy_last else None
        msmap = self._ms_block_map()                           # member state -> EU block
        milk_ms = {ms: float(PP.at[ms, "MILK"]) for ms in msmap if ms in PP.index and pd.notna(PP.at[ms, "MILK"])}
        wq = {ms: float(PROD.at[ms, "MILK"]) for ms in milk_ms if ms in PROD.index and pd.notna(PROD.at[ms, "MILK"])}
        milk_rg = {}
        for rg in self.EU:
            m_ = [ms for ms in milk_ms if msmap.get(ms) == rg and wq.get(ms, 0) > 0]
            if m_:
                milk_rg[rg] = sum(milk_ms[ms] * wq[ms] for ms in m_) / sum(wq[ms] for ms in m_)
        reg = self.eu_premium_reg.copy()
        n_set = 0
        for rg in self.EU:
            for c in self.commodities:
                r_ = milk_rg.get(rg) if c == "MILK" else ratio(rg, c)
                if r_ is not None:
                    reg.at[rg, c] = r_ / float(widx[c])
                    n_set += 1
        w = pd.DataFrame({rg: [float(PROD.at[rg, c]) if (rg in PROD.index and c in PROD.columns
                                                          and pd.notna(PROD.at[rg, c])) else 0.0
                               for c in self.commodities] for rg in self.EU}, index=self.commodities).T
        ws = w.sum(axis=0)
        self.eu_premium_reg = reg
        self.eu_premium = ((reg * w).sum(axis=0) / ws.where(ws > 0, 1.0)).where(ws > 0, reg.mean(axis=0))
        if self.sup_price_ratio is not None and len(self.sup_price_ratio):
            spr = self.sup_price_ratio.copy()
            for rg in spr.index:
                for c in spr.columns:
                    r_ = ratio(rg, c)
                    if r_ is not None:
                        spr.at[rg, c] = r_
            self.sup_price_ratio = spr
        if dl and dl.get("ms_price_ratio"):
            eu_m = sum(milk_ms[ms] * wq[ms] for ms in wq) / sum(wq.values()) if wq else None
            if eu_m:
                dl["price_ratio"]["MILK"] = eu_m
            for ms, d_ in dl["ms_price_ratio"].items():
                if ms in milk_ms:
                    d_["MILK"] = milk_ms[ms]
            self.ev.dairy_last = dl
        print(f"market solve {flag['n']}: CAPRI's prices set on {n_set} EU block cells; EU milk "
              f"{dl['price_ratio']['MILK'] if dl else 'n/a'}", file=log, flush=True)
        return eq

    MM.solve = solve
    cls = [c for c in vars(YA).values() if isinstance(c, type) and "_yani_in_market_now" in vars(c)][0]
    orig_inm = cls._yani_in_market_now

    def in_market(self):
        if flag["scen"]:
            self.market_module.seen.yani_state = None          # the market does not clear young animals in the scenario
            return False
        return orig_inm(self)
    cls._yani_in_market_now = in_market
    orig_run = M.CAPRIModel.run

    def run(self, scenario="BASELINE", *a, **k):
        flag["scen"] = not (k.get("custom_scenario") is None and str(scenario).upper() == "BASELINE")
        print(f"run: scenario={scenario!r} custom={k.get('custom_scenario') is not None} -> CAPRI's prices "
              f"{flag['scen']}", file=log, flush=True)
        return orig_run(self, scenario, *a, **k)
    M.CAPRIModel.run = run


def main() -> None:
    argv = sys.argv[1:]
    rest = argv[argv.index("--") + 1:] if "--" in argv else []
    own = argv[:argv.index("--")] if "--" in argv else argv
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("out")
    ap.add_argument("--regions", default=None)
    ap.add_argument("--label", default="supply_at_capri_prices")
    a = ap.parse_args(own)
    import os
    out = str(Path(a.out).resolve())
    os.chdir(ROOT)                                             # the run script's paths are the repository's
    log = open(out + ".log", "w")
    install(log, {"scen": False, "n": 0})
    sys.argv = (["tools/run/run_f2f.py", out, "--scenario", "greendeal2030", "--label", a.label]
                + (["--regions", a.regions] if a.regions else []) + rest)
    runpy.run_path(str(ROOT / "tools" / "run" / "run_f2f.py"), run_name="__main__")


if __name__ == "__main__":
    main()
