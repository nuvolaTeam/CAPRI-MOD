"""CAPRI's fixings of the small production cells in the market model (arm/set_start_val.gms l. 140-141), with
market.capri_small_cells: a cell of a market supply function (ProdNQ_) whose production at the market's base is at most
0.1 kt (raw milk and the dairy products 0.01 kt, the young animals never) keeps its level. The equation is
capri_mod/market/equations/set_start_val.py V_prodQuant_fixed. The cells are those of the files of CAPRI's supply
functions the market reads:
- the non-EU market regions' (noneu_market_supply_nq.csv; SupplyMixin._noneu_nq_params, LandMarketMixin's land rent
  terms, FeedMixin's animal supply terms), except the supply-model products (CAPRI's XX_SUPPLY) of CAPRI's regions
  with supply models (Norway, the UK, Turkey, the Western Balkans), which CAPRI re-bounds before every market solve
  (arm/simu_calibration_to_supply.gms l. 395-399, overriding the fixing);
- the EU member states' (eu_market_supply_nq.csv): the products no supply model produces (EU_MARKET_SUPPLY: other oils
  and fish, not in CAPRI's XX_SUPPLY, so the per-loop bounds of arm/simu_calibration_to_supply.gms l. 395-410 leave
  their fixing in place) and the K83 term of the units outside a run on a subset (CAPRI's switched-off countries leave
  RMSSUP, so l. 140-141 applies to all their products).
The supply regions' per-loop fixings (arm/simu_calibration_to_supply.gms l. 356-357, 375-379, 403-410) need CAPRI's
DATA(RMSSUP, "Prod", XX, "TRD"), which none of the CAPRI material at hand carries (KNOWN_ISSUES K230): not ported."""
from __future__ import annotations

from capri_mod.settings import current as _settings


class SupplyFixingsMixin:
    def _prod_fixed(self) -> frozenset:
        """The production cells CAPRI fixes, {(CAPRI region, CAPRI product)}, from the production at the market's base
        (Data_CAL PROD at CAL: noneu_market_prod.csv, tools/build/build_noneu_market_supply_nq.py, and
        eu_market_supply_base.csv, tools/build/build_eu_market_supply_nq.py); empty without market.capri_small_cells.
        The supply-model products (XX_SUPPLY, from CAPRI's MPACT, PACT_TO_O and CAP_TO_TRD, arm/arm_sets.gms l. 771-773)
        of the non-EU regions with supply models (rmssup) are left to CAPRI's per-loop rules (not ported, K230).
        The files' rows carry no young animals (the builders leave them out), so xxOmYani is false for each. Raw milk's
        own-price term is the dairy block's (capri_mod/market/dairy.py), which has no fixing: a fixed raw milk cell
        stops the run (none at the 2030 base: raw milk is above 0.01 kt wherever it is produced)."""
        if not bool(_settings().get("market.capri_small_cells")):
            return frozenset()
        c = getattr(self, "_prod_fixed_cache", None)
        if c is not None:
            return c
        from capri_mod.data.definitions import capri_pairs, capri_set
        from capri_mod.market.equations.set_start_val import V_prodQuant_fixed
        mlk = set(capri_set("MLK"))
        mpact = set(capri_set("MPACT"))
        o_ = {o for p, o in capri_pairs("PACT_TO_O") if p in mpact}
        xx_supply = {x for r, x in capri_pairs("CAP_TO_TRD") if r in o_}
        inp = self._inp()
        cells = [(t.rms, t.capri_x, float(t.prod_kt)) for t in inp.csv("noneu_market_prod.csv").itertuples(index=False)
                 if not (int(t.rmssup) and t.capri_x in xx_supply)]
        cells += [(t.ms, t.capri_x, float(t.prod_cal))
                  for t in inp.csv("eu_market_supply_base.csv").itertuples(index=False)]
        out = frozenset((r, x) for r, x, q in cells if bool(V_prodQuant_fixed(q, x in mlk, False)))
        milk = sorted(c for c in out if c[1] == "MILK")
        if milk:
            raise NotImplementedError(f"CAPRI fixes the raw milk supply of {milk} (arm/set_start_val.gms l. 141); the "
                                      "model's dairy block keeps its own-price term: not ported")
        self._prod_fixed_cache = out
        return out

    def _prodnq_rows(self, name: str):
        """The rows of a file of CAPRI's market supply functions (noneu_market_supply_nq.csv: CAPRI region rms;
        eu_market_supply_nq.csv: ms) less the rows of the fixed cells (_prod_fixed): CAPRI's ProdNQ_ needs a free
        production (arm/market_model.gms l. 1529-1541), so a fixed cell has no row; the columns of a fixed product in
        the other rows stay (its price is still the market's)."""
        fixed = self._prod_fixed()
        for t in self._inp().csv(name, keep_default_na=False).itertuples(index=False):
            if not fixed or (getattr(t, "rms", None) or t.ms, t.capri_x) not in fixed:
                yield t
