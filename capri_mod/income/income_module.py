"""Farm income by region, as CAPRI's reports compute it.

What it computes
----------------
For each region, agricultural income as CAPRI's reports compute it at the solution (reports/calc_inc_indic.gms, the
activity-based income AGGT of reports/sol_simy.gms l. 2586): the sum over activities of the modified gross value
added, MGVA = TOOU - TOIN + PRME, times the activity level, with the solved ration in the herds' inputs, the crops'
inputs at CAPRI's simulation-year coefficients (at the 2030 market year) and the mitigation options' cost an input and
their revenue an output (income I1, IncomeDistributionModule.income_parts):

    farm income     = sum_a MGVA_a x level_a - mitiI + mitiO   [EUR 1000]
    public support  = sum_a premium_a x level_a          (CAPRI's PRME: the premiums attached to the activities)
    market income   = farm income - public support

The supply models' results carry it (SupplyResult.income, set at each regional solve; SupplyResult.gross_margin is
its MGVA), and the welfare table reports it (coupling/reporting.py _welfare_supply). The policy module's CAP payments
(DirectPaymentsEngine, pillars 1 and 2) are reported beside the income (cap_payments_policy), not added to it: the
premiums are in the net revenues already (until 27 October 2026 they were counted twice).

Not yet CAPRI's: the product-based accounts (the EAA, reports/sol_simy.gms l. 2543-2570, with the fertiliser
purchases at the solution) and the activities' outputs and inputs item by item (income I2; the income inventory,
claude/income_inventory_2026-11-24.md).

Removed on 24 November 2026 (the project lead: follow CAPRI where a decision was pending): the distribution measures
across regions (the support share, income per hectare, a Gini coefficient of income and of payments, the top decile's
share). CAPRI's reports have no such measures; they were CAPRI-MOD's own.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Optional

import numpy as np
import pandas as pd


@dataclass
class IncomeResult:
    """Regional farm income."""

    by_region: pd.DataFrame          # region x {market_income, public_support, farm_income, cap_payments_policy}
    notes: Dict = field(default_factory=dict)


class IncomeDistributionModule:
    """Compute farm income by region (CAPRI's ProfitAgr form). The name is the module's since its start; the
    distribution measures it was named after were removed on 24 November 2026 (module docstring).

    Parameters
    ----------
    data : dict
        The model data dict.
    """

    def __init__(self, data: dict):
        self.data = data

    def income_parts(self, region, res, supply_module) -> dict:
        """A region's income at its solution in CAPRI's form (income I1; reports/calc_inc_indic.gms, sol_simy.gms
        l. 2586), EUR 1000 unless said:
          MGVA      CAPRI's activity-based income AGGT: sum over the activities of their MGVA at the solution x level
                    (coupling/equations/calc_inc_indic.py DATA_MGVA: the linear margin with the solved ration in place
                    of the feed it carries, and a crop's residues' nutrients, the outputs MANN, MANP, MANK of its TOOU
                    at the member state's unit value, DATA_TOOU_FOUT: KNOWN_ISSUES K212, and a fodder crop's output at
                    CAPRI's UVAG(FODDO), crop_fodder_output: K213), with the technology mix's net revenue (and
                    residues, and fodder output at UVAG(FODDO)) on the area moved to T1, with CAPRI's cattle activities'
                    margin difference on the heads the split columns move (MGVA_split), less the mitigation options'
                    cost plus their revenue (coupling/equations/sol_simy.py DATA_AGGT_MGVA)
          PRME      the premiums x levels (CAPRI's PRME, with the technology mix's premium difference and the split
                    columns' members' one; mitiSubs is 0 in the model's runs, mitigation_items' module docstring)
          FEED      the solved ration at its report prices less the feed the margins carry (feed_term)
          mitiI, mitiO, mitiPmp, parts   the mitigation options' items (mitigation_items)
          miti_activity, miti_unsplit   the animal options per CAPRI activity, {"animal|activity": {"mitiI", "mitiO"}}
                    (the ammonia options and anaerobic digestion per sub-activity, the herd options per member), and
                    {animal: mitiI} of the herd options without members (mitigation_items "by_activity", "unsplit")
          MGVA_act  {activity: DATA_MGVA} per ha or head (EUR), the activities with a level
          MGVA_mix  {crop: the technology mix's MGVA per ha moved to T1} (EUR; the area moved is
                    SupplyResult.technology_mix)
          MGVA_split  {split column: income/split_income.py's record}: CAPRI's cattle activities on the dairy and cattle
                    split columns, their MGVA per head moved without the feed (in MGVA x the column's level z) and their
                    premiums (in PRME), DEP-9's E3
          (with the regional NLP's objective at the solution) OBJE, PMPLevl, PMPFeed, PMPLandTrans, agProdSurplus
                    and the objective's other parts: CAPRI's producer surplus (income I3, producer_surplus)
        Margins and premiums are per ha or per head in EUR; levels in 1000 ha or 1000 heads. The emission tax a
        scenario puts on the activities' net revenues (supply/abatement.py _apply_ghg_tax) is not an input: CAPRI's MGVA
        holds no tax (calc_inc_indic.gms l. 30-49), so it is added back."""
        from capri_mod.coupling.equations.calc_inc_indic import DATA_MGVA, DATA_TOOU_FOUT
        from capri_mod.coupling.equations.sol_simy import DATA_AGGT_MGVA
        acts = getattr(res, "activities", None)
        m = getattr(supply_module, "_models", {}).get(region)
        if m is None or acts is None:
            raise ValueError(f"{region}: no solved supply model (run the supply module for the region first)")
        pr = getattr(m, "premiums", None)
        if pr is None:
            raise ValueError(f"{region}: the supply model carries no premiums")
        nr = self.untaxed_net_revenues(m)
        lev = {a: float(acts.get(a, 0.0)) for a in nr.index}
        # CAPRI's crop technologies: the net revenue and premium of T1 less T2 on the area moved to T1 (z); the
        # premium difference is prem_diff_share x the crop's premium (supply/techn_mix.py)
        mz = dict(getattr(res, "technology_mix", None) or {})
        dnr = dict(getattr(getattr(m, "ev", None), "mix_dnr", None) or {})
        tm = getattr(getattr(m, "data", None), "techn_mix", None)
        pmf = dict(getattr(getattr(m, "ev", None), "premium_mix_factor", None) or {})      # the step's cut (K140)
        prem_z = sum(float(tm.at[a, "prem_diff_share"]) * float(pr.get(a, 0.0)) * float(pmf.get(a, 1.0)) * z
                     for a, z in mz.items() if tm is not None and a in tm.index)
        # the herds' feed at the solution (EUR 1000 per animal: the solved ration, the feed the margin carries)
        fd = self.feed_by_animal(res)
        # the crops' inputs at the simulation year's coefficients (CAPRI's TOIN at "Y") against the margins' base cost
        toin = self.crop_toin_y(region, m)
        # the crops' residues' nutrients per ha at the solution (the regional model's nutrient block,
        # supply/fertilisation.py: RegionalResults.last_fout, last_fout_mix for the mix column's T1 - T2)
        fo, fom = self.crop_residue_nutrients(m)
        tfo = {a: DATA_TOOU_FOUT([q for q, _u in d.values()], [u for _q, u in d.values()]) for a, d in fo.items()}
        tfz = {a: DATA_TOOU_FOUT(list(d.values()), [fo[a][k][1] for k in d]) for a, d in fom.items()}
        # the fodder crops' output at CAPRI's UVAG(FODDO), the part fed (KNOWN_ISSUES K213)
        fod = self.crop_fodder_output(region, m, res)
        # the milk for feeding the animals produce (COMF, SGMF, CAPRI's FODDO) at UVAG(FODDO) = its balance's dual at
        # the solution (p_onFarmShare 0: CAPRI's data have no losses of it at "CUR") in place of the value per head
        # their output value carries (CAPRI's UVAG at "BAS")
        mff = self.milk_for_feeding_output(m, res)
        # the cereals' straw at CAPRI's UVAG(STRA), the straw balance's dual (KNOWN_ISSUES K211)
        sto = {a: t * uv for a, (t, uv) in self.crop_straw_output(m, res).items()}
        # CAPRI's pesticide module (supply.pest_disagg "agg5"; income/pesticide_items.py): the crop's output with the
        # yield factor, the aggregates' cost in place of PLAP's in the margin, TOIN_Y and the technology mix
        from capri_mod.income.pesticide_items import pesticide_terms
        pt = pesticide_terms(m)
        nr = nr.copy() if pt else nr
        for a, p_ in pt.items():
            if a in nr.index:
                nr[a] = float(nr[a]) + p_["dR"] + p_["plap_nr"]
            if a in toin:
                toin[a] = (toin[a][0], toin[a][1] - p_["plap_y"] + p_["pesto_cost"])
            if a in dnr:
                dnr[a] = float(dnr[a]) + p_["plap_mix"]

        # the part of the market outputs the farms keep as seed or lose, which the margins leave out (SUPBAL_'s net put)
        # and CAPRI's TOOU holds (KNOWN_ISSUES K265)
        onf, onf_z = self.onfarm_value(m, pt)

        def _fodd(a):
            return {"REV_lin_FODDO": fod[a][1], "TOOU_FODDO": fod[a][0]} if a in fod else {}
        # and the technology mix's T1 - T2 output of a fodder crop the same way (its margin's term, ev.mix_parts)
        mp = dict(getattr(getattr(m, "ev", None), "mix_parts", None) or {})

        def _fodd_z(a):
            if a not in fod or a not in mp:
                return {}
            v_ = float(mp[a]["O"][3])
            return {"REV_lin_FODDO": v_, "TOOU_FODDO": v_ * self.fodder_output_ratio(fod[a])}
        def _mff(a):
            return {"REV_lin_FODDO": mff[a][1], "TOOU_FODDO": mff[a][0]} if a in mff else {}
        mgva = {a: DATA_MGVA(float(nr[a]), fd[a][1] / lev[a], fd[a][0] / lev[a], TOOU_ONFARM=onf.get(a, 0.0), **_mff(a))
                if a in fd else
                DATA_MGVA(float(nr[a]), 0.0, 0.0, *toin[a], TOOU_FOUT=tfo.get(a, 0.0), TOOU_STRA=sto.get(a, 0.0),
                          TOOU_ONFARM=onf.get(a, 0.0), **_fodd(a)) if a in toin else
                DATA_MGVA(float(nr[a]), 0.0, 0.0, TOOU_FOUT=tfo.get(a, 0.0), TOOU_STRA=sto.get(a, 0.0),
                          TOOU_ONFARM=onf.get(a, 0.0), **(_fodd(a) or _mff(a)))
                for a in nr.index if lev[a] > 0}
        mi = self.mitigation_items(region, res, supply_module)
        # the technology mix's MGVA per unit of the area moved to T1, by crop
        # (the straw of T1 - T2: the technology mix's yield difference, CAPRI's p_technFact(STRA) = the main output's)
        mgva_z = {a: DATA_MGVA(float(dnr.get(a, 0.0)), 0.0, 0.0, TOOU_FOUT=tfz.get(a, 0.0), TOOU_ONFARM=onf_z.get(a, 0.0),
                               TOOU_STRA=float(tm.at[a, "yield_diff"]) * sto[a] if a in sto and tm is not None
                               and a in tm.index else 0.0, **_fodd_z(a)) for a in mz}
        # CAPRI's cattle activities on the split columns: the members' margin per head moved without their feed (the
        # solved ration is in the herd's FEED), DEP-9's E3 (income/split_income.py)
        from capri_mod.income.split_income import split_income
        sp = split_income(m, getattr(getattr(m, "res", None), "obj_parts", None))
        out = {"MGVA": DATA_AGGT_MGVA([v for _a, v in mgva.items()] + [mgva_z[a] for a in mz]
                                      + [r_["MGVA"] for r_ in sp.values()],
                                      [lev[a] for a in mgva] + [float(z) for z in mz.values()]
                                      + [r_["z"] for r_ in sp.values()],
                                      mi["mitiI"], mi["mitiO"]),
               "PRME": float(sum(float(pr.get(a, 0.0)) * lev[a] for a in nr.index)) + prem_z
               + float(sum(r_["PRME"] * r_["z"] for r_ in sp.values())),
               "FEED": float(sum(s_ - b_ for s_, b_ in fd.values())),
               "mitiI": mi["mitiI"], "mitiO": mi["mitiO"], "mitiPmp": mi["mitiPmp"], "parts": mi["parts"],
               "miti_activity": mi["by_activity"], "miti_unsplit": mi["unsplit"],
               "MGVA_act": mgva, "MGVA_mix": mgva_z, "MGVA_split": sp}
        ps = self.producer_surplus(region, m, out["MGVA"], toin, split=sp)
        if ps is not None:
            out.update(ps)
        return out

    @staticmethod
    def onfarm_value(m, pt=None) -> tuple:
        """({activity: EUR per ha or head}, {crop: EUR per ha moved to T1}): the part of the activities' market outputs
        at the solution that their farms keep as seed or lose (CAPRI's p_onFarmShare), which the margins leave out as
        CAPRI's LINEAR_ values SUPBAL_'s net put, and CAPRI's TOOU holds (reports/calc_inc_indic.gms l. 30-31; KNOWN_ISSUES
        K265): the regional model's onfarm_values (_compute_net_revenues, at the solve's prices and the yields its
        margins carry), the share of the yields' changes within the solve (ev.nr_items' output items of a crop's
        product, recorded at their whole value) and of the pesticide module's yield factor (pesticide_terms: dR_out - dR,
        `pt`), and per ha moved the share of the technology mix's output difference (ev.mix_parts, at its whole value).
        A fodder crop has none (its output is its fodder balance's: crop_fodder_output)."""
        from capri_mod.data.definitions import CROPS
        ov = getattr(m, "onfarm_values", None)
        out = {str(a): float(v) for a, v in ov.items() if float(v)} if ov is not None else {}
        share = getattr(m, "_netput_share", None)
        ev = getattr(m, "ev", None)
        if share is None:
            return out, {}
        for a, its in (getattr(ev, "nr_items", None) or {}).items():
            s = 1.0 - share(a) if a in CROPS else 0.0
            if s:
                out[a] = out.get(a, 0.0) + s * sum(float(v) for side, it, v, *_r in its if side == "O" and it == a)
        for a, p_ in (pt or {}).items():
            d_ = float(p_.get("dR_out", p_.get("dR", 0.0))) - float(p_.get("dR", 0.0))
            if d_:
                out[a] = out.get(a, 0.0) + d_
        out_z = {}
        for a, d in (getattr(ev, "mix_parts", None) or {}).items():
            s = 1.0 - share(a) if a in CROPS else 0.0
            if s and d and d.get("O"):
                out_z[a] = s * float(d["O"][3])
        return out, out_z

    @staticmethod
    def fodder_output_ratio(rec) -> float:
        """A fodder crop's output at CAPRI's UVAG(FODDO) per EUR of the output its margin carries (crop_fodder_output's
        record): UVAG(FODDO) over the margin's unit value per t of fresh matter; it applies to the technology mix's
        output difference too, valued at the same price (supply/techn_mix.py _mix_linear)."""
        return rec[0] / rec[1] if rec[1] else 1.0

    @staticmethod
    def crop_fodder_output(region, m, res=None) -> dict:
        """{fodder crop: (its fodder output per ha at CAPRI's UVAG(FODDO), the output its margin carries per ha, PSHW,
        p_onFarmShare)} (EUR, the model's money; KNOWN_ISSUES K213).

        CAPRI values a fodder crop's output at the solution at YILD x UVAG(FODDO), UVAG(FODDO) = PSHW x (1 -
        p_onFarmShare) (coupling/equations/sol_simy.py DATA_UVAG_FODDO, FODDMARKUP 0 as in CAPRI's simulations), with
        YILD in CAPRI's unit (t of fresh matter per ha), PSHW the dual of the fodder's balance per t fed and
        p_onFarmShare the member state's seed and losses over its production at the year. Here:
          YILD  the yield the margin carries, its revenue over its producer price (supply_module._compute_net_revenues:
                price x yield), in fresh matter: the grassland's dry-matter yield over CAPRI's dry-matter content of
                grass (grass_dm_content.csv, data/loaders.py _reconcile_grass_yield_units);
          PSHW  the dual of the fodder's balance at the solution per t fed (res's SupplyResult.fodder_duals,
                "fodder_<feed>", EUR per t), as CAPRI's (the dual of its own solution, sol_simy.gms l. 737-753); without
                the solution's duals (res None) the balance's value (data.fodder_balance value_eur_t: at the 2030 market
                year CAPRI's 2030 reference value, fodder_value_2030.csv);
          p_onFarmShare  onfarm_share_<year>.csv (tools/build/build_onfarm_share.py; 0 where CAPRI's data have no
                production, as CAPRI's statement).
        The margin carries the output at the crop's producer price (producer_prices_regional.csv, per t produced; the
        projection does not move the fodder crops' prices): at the base year CAPRI's form gives the margin's output in
        the median region and fodder crop (between 0.89 and 1.09 of it; 1,196 pairs), at 2030 the price stays the base
        year's in real terms while CAPRI's reference values the output at the 2030 dual (Denmark's other fodder: 38.91
        EUR/t produced in the margin against 38.91 x (1 - 0.624) = 14.63). Empty without fodder balances.

        Departures from CAPRI: none (since 26 November 2026, the project lead: "switch it to CAPRI's form"; before,
        PSHW was the balance's base value in a scenario too)."""
        from capri_mod.coupling.equations.sol_simy import DATA_UVAG_FODDO
        from capri_mod.data.definitions import capri_ms
        from capri_mod.projection.prices import FODDER_PRODUCT
        from capri_mod.supply import inputs as _inputs
        fb = getattr(getattr(m, "data", None), "fodder_balance", None) or {}
        rev = getattr(m, "revenues", None)
        pp = getattr(getattr(m, "data", None), "producer_prices", None)
        if not fb or rev is None or pp is None:
            return {}
        inp = _inputs.current()
        year = getattr(m.data, "sim_year", None) or inp.base_year
        name = f"onfarm_share_{int(year)}.csv"

        def load(i):
            t = i.csv(name, "supply")
            return {(str(r.ms), str(r.product)): float(r.onfarm_share) for r in t.itertuples(index=False)}

        def load_dm(i):
            t = i.csv("grass_dm_content.csv", "supply")
            return {str(r_): float(v_) for r_, v_ in zip(t.region, t.drma)}
        share = inp.cached(f"income_{name}", load)
        ms = capri_ms(region)
        dual = getattr(res, "fodder_duals", None) or {}
        out = {}
        for _f, rec in fb.items():
            if rec.get("straw"):
                continue                                   # the cereals' straw: crop_straw_output
            pshw = float(dual.get(f"fodder_{_f}", rec.get("value_eur_t", 0.0)) or 0.0)
            for c in (rec.get("crops") or {}):
                r_ = float(rev.get(c, 0.0) or 0.0) if hasattr(rev, "get") else 0.0
                p_ = float(pp.get(c, 0.0) or 0.0)
                if pshw <= 0 or r_ <= 0 or p_ <= 0 or c in out:
                    continue
                dm = inp.cached("income_grass_dm_content", load_dm)[region] if FODDER_PRODUCT.get(c) == "GRAS" else 1.0
                s = share.get((ms, FODDER_PRODUCT.get(c, c)), 0.0)
                out[c] = (r_ / p_ / dm * DATA_UVAG_FODDO(pshw, s), r_, pshw, s)
        return out

    @staticmethod
    def crop_straw_output(m, res=None) -> dict:
        r"""{crop: (its straw, t per ha produced; CAPRI's UVAG(STRA) at the solution, EUR per t produced)}: the crops of
        the regional model's straw balance (supply.straw_balance; KNOWN_ISSUES K211; data.fodder_balance's FSTR, its
        crops' usable straw per ha u = STRA x (1 - p_onFarmShare(STRA))) with the straw at CAPRI's report value
        UVAG(STRA) = PSHW(STRA) x (1 - p_onFarmShare) + FODDMARKUP (coupling/equations/sol_simy.py DATA_UVAG_FODDO,
        FODDMARKUP 0 as in CAPRI's simulations), PSHW the balance's dual at the solution per t fed (SupplyResult.
        fodder_duals "fodder_FSTR"); so the straw per ha is worth u x PSHW. CAPRI's TOOU holds the straw (PACT_TO_O)
        at that value (reports/calc_inc_indic.gms l. 30-31); the margins hold no straw. Empty without the balance or
        its dual.

        Departures from CAPRI: the straw per ha is the data's (CAPRI's DATA(RU, crop, STRA, Y)), without the pesticide
        module's yield factor that CAPRI's report puts on every output of the crop (only with supply.pest_disagg on)."""
        from capri_mod.coupling.equations.sol_simy import DATA_UVAG_FODDO
        rec = (getattr(getattr(m, "data", None), "fodder_balance", None) or {}).get("FSTR") or {}
        dual = getattr(res, "fodder_duals", None) or {}
        if not rec.get("straw") or "fodder_FSTR" not in dual:
            return {}
        s = float(rec.get("onfarm_share", 0.0) or 0.0)
        uv = DATA_UVAG_FODDO(float(dual["fodder_FSTR"]), s)
        return {c: (float(u) / (1.0 - s) if s < 1.0 else 0.0, uv) for c, u in (rec.get("crops") or {}).items()}

    @staticmethod
    def crop_residue_nutrients(m) -> tuple:
        """({crop: {MANN | MANP | MANK: (kg per ha, EUR per t)}}, {crop: {MANN | MANP | MANK: kg per ha moved}}): the
        crops' residues' nutrients at the region's last solve and the member state's unit value of each (CAPRI's outputs
        of the crops, PACT_TO_O; KNOWN_ISSUES K212), and the technology mix's T1 - T2 of them; recorded by the regional
        model's nutrient block (supply/fertilisation.py _npk_spec), empty where it is not built (outside CAPRI's EU
        data)."""
        r_ = getattr(m, "res", None)
        return dict(getattr(r_, "last_fout", None) or {}), dict(getattr(r_, "last_fout_mix", None) or {})

    @staticmethod
    def untaxed_net_revenues(m) -> pd.Series:
        """The regional model's net revenues per unit at its last solve without the emission tax a scenario charges on
        them (the tax per unit recorded by supply/abatement.py _apply_ghg_tax, ev.ghg_applied; none outside an emission
        tax scenario). The solve's own net revenues are res.nr_solve: the solve restores net_revenues to their state
        before it (SupplyModule.solve), so net_revenues after a solve are not the solve's (until 26 November 2026 the
        income took them: the solve's prices, its Green Deal input changes, organic and pesticide yields and
        young-animal prices were missing from the margins)."""
        nr = getattr(getattr(m, "res", None), "nr_solve", None)
        if nr is None:
            nr = m.net_revenues
        ga = dict(getattr(getattr(m, "ev", None), "ghg_applied", None) or {})
        if not ga:
            return nr
        nr = nr.copy()
        for a, d in ga.items():
            if a in nr.index:
                nr[a] = float(nr[a]) + float(d)
        return nr

    def producer_surplus(self, region, m, MGVA, toin=None, split=None):
        """CAPRI's producer surplus at a region's solution (income I3; reports/sol_simy.gms l. 2578-2595,
        capmod/report_supply_model.gms l. 207-220), EUR 1000, from the regional NLP's objective at the solution by part
        (m.res.obj_parts: CapriRegionalNLP.objective_parts, with the columns' labels and the NLP form's linear
        adjustments, supply/nlp.py) and the region's income MGVA (income_parts):
          OBJE           minus the NLP's objective (sol_simy.py DATA_EAAG_OBJE)
          PMPLevl        minus QUADRA_ over the activity, technology-mix and split columns (report_supply_model.py
                         DATA_EAAG_PMPLevl): the quadratic part 0.5 y'Qy and each column's linear PMP term p_j y_j,
                         p_j = q0_j + LIN_j, q0_j the NLP's linear term (with the calibration's dq), LIN_j the column's
                         gain per unit in CAPRI's LINEAR_ (supply_model.gms l. 4635-4769) on the income's cost basis:
                         - a crop: its margin without the fertiliser cost (the NLP buys the fertilisers in the
                           fertilisation block), the inputs at the simulation year's coefficients where the income takes
                           them (crop_toin_y: TOIN at "Y" less the NPK need's value), without the fodder crops' output
                           (CAPRI's LINEAR_ sells no fodder; the fodder balances carry it);
                         - an animal: its margin without the feed the NLP charges in QUADRF_ (feed_lin);
                         - a technology-mix column: the net revenue of T1 less T2 without its fertiliser cost;
                         - a split column: the members' margin per head moved without their feed, M_k (split: income/
                           split_income.py's records, as income_parts books them in MGVA; DEP-9's E3, 1 December 2026:
                           before, none, the margin's changes in the PMP part with the calibration term from the base
                           duals, which holds the members' base margin difference with their PMP terms; register
                           DEP-54);
                         less each column's emission tax. Register DEP-55: the re-expression on the income's basis.
          PMPFeed        minus the feeds' PMP terms of QUADRF_, sum F (CNST + 0.5 SLOP u) (DATA_EAAG_PMPFeed)
          PMPLandTrans   minus the land columns' terms, LandMarket_'s constant, rents and quadratic (DATA_EAAG_
                         PMPLandTrans)
          agProdSurplus  MGVA + PMPLevl + PMPFeed + PMPLandTrans (DATA_EAAG_agProdSurplus)
          LINEAR_act     sum LIN_j y_j (the columns' part of CAPRI's LINEAR_); feed_price, feed_ghg (QUADRF_'s LINEAR_
                         parts, as costs); obj_other (the other columns: manure trade, options, the entitlement
                         overshoot) and obj_blocks (the options', ration fat and fertilisation blocks), as costs
          obj_residual   the objective less its parts' sum (a check, 0 up to rounding)
          obj_fixed      the fixed activities' columns' terms (CAPRI's FACT, which have no PMP terms: the model's
                         calibration constants of those columns), as a cost (the objective's sign); not in PMPLevl
          pmp_col        {column: p_j} the linear PMP term per unit of each activity, technology-mix and split column
                         (the fixed activities' not among them)
        None where the solve recorded no parts (no NLP solve) or the herds' feed is not in CAPRI's objective form
        (supply.animal_cost_form "toin": the NLP takes the base ration's PMP terms out of the herds' linear terms)."""
        from capri_mod.coupling.equations.report_supply_model import (
            DATA_EAAG_PMPLevl, DATA_EAAG_PMPFeed, DATA_EAAG_PMPLandTrans)
        from capri_mod.coupling.equations.sol_simy import DATA_EAAG_OBJE, DATA_EAAG_agProdSurplus
        from capri_mod.data.definitions import CROPS
        from capri_mod.settings import current as _settings
        from capri_mod.supply.supply_module import FIXED_ACTIVITIES, SupplyModule
        op = getattr(getattr(m, "res", None), "obj_parts", None)
        if not op:
            return None
        if (str(_settings().get("supply.animal_cost_form")) != "capri"
                and (getattr(getattr(m, "seen", None), "feed_rations", None) or {})):
            return None
        cols, y, lin, quad = op["cols"], np.asarray(op["y"], float), np.asarray(op["lin"], float), \
            np.asarray(op["quad"], float)
        n = len(cols)
        op_q0 = np.asarray(op["q0"], float) if op.get("q0") is not None else None
        adj = op.get("lin_adj") or {}
        a_fert = np.asarray(adj.get("fert", np.zeros(n)), float)
        a_tax = np.asarray(adj.get("tax", np.zeros(n)), float)
        if len(a_fert) != n or len(a_tax) != n or len(y) != n:
            return None
        nr = self.untaxed_net_revenues(m)
        ga = dict(getattr(getattr(m, "ev", None), "ghg_applied", None) or {})
        fl = op.get("feed_lin") or {}
        rev = getattr(m, "revenues", None)
        dnr = dict(getattr(getattr(m, "ev", None), "mix_dnr", None) or {})
        sl = op.get("split_lin") or {}
        if split is None:
            from capri_mod.income.split_income import split_income
            split = split_income(m, op)
        toin = self.crop_toin_y(region, m) if toin is None else toin
        npk = self.crop_npk_y(region, m) if toin else {}
        fodder = set(SupplyModule.FODDER_ACTS)
        pmp, linear, land, other, fixed = 0.0, 0.0, 0.0, 0.0, 0.0
        pcol = {}
        for j, lab in enumerate(cols):
            if lab in nr.index:
                a = lab
                if a in CROPS:
                    L = float(nr[a]) + (float(toin[a][0]) - (float(toin[a][1]) - float(npk.get(a, 0.0)))
                                        if a in toin else float(a_fert[j]))
                    if a in fodder and rev is not None:
                        L -= float(rev.get(a, 0.0) or 0.0)
                else:
                    L = float(nr[a]) + float(fl.get(a, 0.0) or 0.0)
                L -= float(ga.get(a, 0.0) or 0.0) + float(a_tax[j])
            elif str(lab).startswith("mix_"):
                L = float(dnr.get(str(lab)[4:], 0.0)) + float(a_fert[j]) - float(a_tax[j])
            elif lab == "dairy_z" or str(lab).startswith("cattle_z_"):
                L = (float(split[lab]["MGVA"]) if lab in split else 0.0) - float((sl.get(j) or (0.0, 0.0))[1]) \
                    - float(a_tax[j])
            elif str(lab).startswith("land_"):
                land += float(lin[j]) + float(quad[j])
                continue
            else:
                other += float(lin[j]) + float(quad[j])
                continue
            linear += L * float(y[j])
            if lab in FIXED_ACTIVITIES:
                # CAPRI's fixed activities (FACT: held at their data level) have no PMP terms (sim_ini_21730's
                # p_pmpCnst has none for OANI, OOIL, FLOW...): the model's terms of their columns are its own
                # calibration's constants, kept apart (obj_fixed), not in PMPLevl (register DEP-55)
                fixed += float(lin[j]) + L * float(y[j]) + float(quad[j])
                continue
            pmp += float(lin[j]) + L * float(y[j]) + float(quad[j])
            pcol[lab] = float(op_q0[j]) + L if op_q0 is not None else float("nan")
        PMPLevl = DATA_EAAG_PMPLevl(pmp)
        PMPFeed = DATA_EAAG_PMPFeed(-float(op["feed_pmp"]))
        PMPLandTrans = DATA_EAAG_PMPLandTrans(land)
        return {"OBJE": DATA_EAAG_OBJE(-float(op["obj"])), "PMPLevl": PMPLevl, "PMPFeed": PMPFeed,
                "PMPLandTrans": PMPLandTrans,
                "agProdSurplus": DATA_EAAG_agProdSurplus(MGVA, PMPLevl, PMPFeed, PMPLandTrans),
                "LINEAR_act": linear, "feed_price": float(op["feed_price"]), "feed_ghg": float(op["feed_ghg"]),
                "obj_other": other, "obj_blocks": float(op["blocks"]), "obj_residual": float(op["residual"]),
                "obj_fixed": fixed, "pmp_col": pcol}

    @staticmethod
    def crop_toin_y(region, m) -> dict:
        """{crop: (the base cost per ha the margin carries, CAPRI's TOIN at the simulation year's coefficients)} (EUR per
        ha, the model's money; coupling/equations/calc_inc_indic.py DATA_TOIN_Y) for the crops of a regional model at
        the 2030 market year with CAPRI's year coefficients (input_coefs_2030.csv iy_uvag_eur_ha) and CAPRI's 2030
        nutrient need (capri_mod/fert/npk.py); empty elsewhere (at the base year CAPRI's "Y" is the base year's data,
        which the margins carry). The margin's base cost is the crop's input cost of the data (variable_costs.csv,
        CAPRI's 2017 TOIN at the regions' 2017 unit values), as supply_module._compute_net_revenues takes it.

        A crop without CAPRI base-year data (no column in variable_costs.csv; CAPRI's new energy crops NECR, a level at
        the simulation year only) has a margin with no base cost (0) and CAPRI's DATA at "Y" holds none of its inputs
        but the fertilisers' need (sim_ini_21730's DATA for NECR at "Y": OCRO, LEVL, LEVL_1, LEVL_2; the fertilisers'
        rows DATA(RU, MCACT, FNUT, "Y") are the crops' need, reports/fert_dist_results.gms l. 197-208), so its yield-
        dependent sum is 0 and its TOIN at "Y" is its NPK need's value (DATA_TOIN_Y; KNOWN_ISSUES K224). Checked
        against CAPRI's 2030 reference (dataOut, a check only): the 119 regional units with NECR give CAPRI's TOIN
        (= its FERT, aggreg_res_data.gms l. 302-303) to 0.001 EUR/ha (Denmark 74.69 in CAPRI's 2030 money)."""
        from capri_mod.coupling.equations.calc_inc_indic import DATA_TOIN_Y
        from capri_mod.data.definitions import CROPS
        from capri_mod.fert.npk import NPKData, NUTRIENTS
        if getattr(getattr(m, "data", None), "input_coefs_y", None) is None or not hasattr(m, "_input_row_y"):
            return {}
        D = NPKData.get()
        cr = D.capri_region(region)
        if cr is None:
            return {}
        regs = {n: D.region(cr, n) for n in NUTRIENTS}
        if any(r_ is None for r_ in regs.values()):
            return {}
        uv = [float(regs[n].uvag_eur_t) if regs[n].uvag_eur_t == regs[n].uvag_eur_t else 0.0 for n in NUTRIENTS]
        tf = float(m._greendeal_tech_progress())
        vc = m.data.variable_costs
        out = {}
        for a in m.net_revenues.index:
            if a not in CROPS:
                continue
            iy = m._input_row_y(a, "iy_uvag_eur_ha")
            c0 = vc.get(a) if hasattr(vc, "get") else None
            if iy is None and c0 is None and getattr(m.data, "sim_year", None) is not None:
                # no CAPRI base-year data (NECR): no input in CAPRI's DATA at "Y" but the fertilisers' need, no base
                # cost in the margin (see the docstring)
                iy, c0 = 0.0, 0.0
            if iy is None or c0 is None or not np.isfinite(float(c0)):
                continue
            out[a] = (float(c0), DATA_TOIN_Y(iy, tf, [D.crop_coef(cr, n, a, "need_kg_ha") for n in NUTRIENTS], uv))
        return out

    @staticmethod
    def crop_npk_y(region, m) -> dict:
        """{crop: the value of CAPRI's 2030 NPK need per ha} (EUR, the model's money), the fertilisers' part of
        crop_toin_y's TOIN (DATA_TOIN_Y with no yield-dependent inputs), for the crops crop_toin_y covers."""
        from capri_mod.coupling.equations.calc_inc_indic import DATA_TOIN_Y
        from capri_mod.fert.npk import NPKData, NUTRIENTS
        toin = IncomeDistributionModule.crop_toin_y(region, m)
        if not toin:
            return {}
        D = NPKData.get()
        cr = D.capri_region(region)
        regs = {n: D.region(cr, n) for n in NUTRIENTS}
        uv = [float(regs[n].uvag_eur_t) if regs[n].uvag_eur_t == regs[n].uvag_eur_t else 0.0 for n in NUTRIENTS]
        return {a: DATA_TOIN_Y(0.0, 1.0, [D.crop_coef(cr, n, a, "need_kg_ha") for n in NUTRIENTS], uv) for a in toin}

    def mitigation_items(self, region, res, supply_module) -> dict:
        """The mitigation options' items of a region's solution in CAPRI's report form (income I1;
        capri_mod/income/mitigation_items.py, reports/sol_simy.gms l. 1049-1465): {"mitiI", "mitiO", "mitiPmp"} in
        EUR 1000 and the blocks' parts. mitiI is the options' accounting cost (an input of TOIN), mitiO their revenue
        (an output of TOOU), mitiPmp their PMP cost (apart, not in MGVA; the blocks that keep CAPRI's PMP parameters
        only). The subsidy is 0 in the model's runs (mitigation_items' module docstring)."""
        from capri_mod.data.definitions import ANIMALS, CROPS_ON_LAND, TILLAGE_CROPS, capri_ms
        from capri_mod.income import mitigation_items as M
        from capri_mod.settings import current as _settings
        from capri_mod.supply import inputs as _inputs
        from capri_mod.policy.endotech import effective as _eff
        from capri_mod.supply.abatement import urea_cost_money as _urea_money
        inp = _inputs.current()

        def _buff_variant():
            return 1 if float(_eff().get("ghgTechBuff", 0.0)) > 0 else 0

        def rows_of(name, folder, key):
            def load(i):
                t = i.csv(name, folder)
                return {tuple(str(getattr(r, k_)).upper() if k_ == "option" else getattr(r, k_) for k_ in key): r
                        for r in t.itertuples(index=False)}
            return inp.cached(f"income_rows_{name}", load)

        m = getattr(supply_module, "_models", {}).get(region)
        acts = getattr(res, "activities", None)
        lev = {a: float(acts.get(a, 0.0) or 0.0) for a in (acts.index if acts is not None else [])}
        npk = getattr(res, "fert_npk", None) or {}
        nN = npk.get("N") or {}
        n_bought = float(nN.get("purchase", 0.0) or 0.0)
        n_manure = sum(float(v or 0.0) for (_g, src), v in (nN.get("flows") or {}).items() if src == "EXCR")
        shares = dict(getattr(res, "fert_tech_shares", None) or {})
        fert_rows = rows_of("fert_options_jul15.csv", "abatement", ("region", "option"))
        parts = {
            "fert": M.fert_options_items(region, shares, getattr(res, "fert_nmin", None) or {}, n_bought, fert_rows),
            # the options on applied manure together (the inhibitor on manure, fertiliser timing on manure)
            "mni": M.manure_options_items(region, shares,
                                          {"NITR_INH_MAN": (getattr(getattr(m, "ev", None), "nlp_nip", None) or {}).get("nman"),
                                           "FERTTIME_MAN": 0.0}, n_manure, fert_rows),
            "amm": M.ammonia_items(getattr(res, "amm_subs", None) or {}, lev),
            "catc": M.winter_cover_items(getattr(res, "cover_crops", None) or {},
                                         rows_of(_inputs.sim_name("winter_cover_option_{SIMY}.csv"), "abatement/mitigation",
                                                 ("region",)).get((region,))),
            "till": M.tillage_items(getattr(res, "till_shares", None) or {},
                                    sum(lev.get(c, 0.0) for c in TILLAGE_CROPS),
                                    {str(t_): r_ for (r_reg, t_), r_ in rows_of(
                                        _inputs.sim_name("tillage_options_{SIMY}.csv"), "abatement/mitigation",
                                        ("region", "technology")).items() if r_reg == region}),
            "buff": M.buffer_strip_items(getattr(res, "buff_shares", None) or {},
                                         sum(x for a, x in lev.items() if a not in ANIMALS),
                                         {(str(t_), str(g_)): r_ for (r_reg, t_, g_), r_ in rows_of(
                                             _inputs.sim_name("buffer_strip_options_{SIMY}.csv"), "abatement/mitigation",
                                             ("region", "technology", "target")).items() if r_reg == region}
                                         if getattr(res, "buff_shares", None) else {}),
            # the landscape features (%ghgTechBiod%): the same statement per feature on the UAA (supply_model.gms
            # l. 5052-5056), landscape_options.csv's rows for the run's %ghgTechBuff%
            "biod": M.buffer_strip_items(getattr(res, "biod_shares", None) or {},
                                         sum(x for a, x in lev.items() if a not in ANIMALS),
                                         {str(t_): r_ for (r_reg, b_, t_), r_ in rows_of(
                                             _inputs.sim_name("landscape_options_{SIMY}.csv"), "abatement/mitigation",
                                             ("region", "buff", "technology")).items()
                                          if r_reg == region and int(b_) == _buff_variant()}
                                         if getattr(res, "biod_shares", None) else {}),
            "graz": M.area_option_items((getattr(res, "graz_biochar_shares", None) or {}).get("graz"),
                                        sum(lev.get(c, 0.0) for c in CROPS_ON_LAND["GRAS"]),
                                        rows_of(_inputs.sim_name("rotgraz_option_{SIMY}.csv"), "abatement/mitigation",
                                                ("region",)).get((region,))
                                        if (getattr(res, "graz_biochar_shares", None) or {}).get("graz") else None),
            "biochar": M.area_option_items((getattr(res, "graz_biochar_shares", None) or {}).get("biochar"),
                                           sum(x for a, x in lev.items() if a not in ANIMALS
                                               and a not in CROPS_ON_LAND["GRAS"]),
                                           rows_of(_inputs.sim_name("biochar_option_{SIMY}.csv"), "abatement/mitigation",
                                                   ("region",)).get((region,))
                                           if (getattr(res, "graz_biochar_shares", None) or {}).get("biochar") else None),
            "legsh": M.legume_share_items(getattr(res, "legsh_share", None), lev.get("OFAR", 0.0),
                                          rows_of(_inputs.sim_name("legsh_option_{SIMY}.csv"), "abatement/mitigation",
                                                  ("region",)).get((region,))),
            "urea": M.urea_substitution_items(getattr(res, "urea_share", None), n_bought,
                                              {a: x for a, x in lev.items() if a not in ANIMALS and x > 0},
                                              rows_of("urea_subst_option.csv", "abatement/mitigation",
                                                      ("ms",)).get((capri_ms(region),)),
                                              form=str(_settings().get("income.urea_cost_base")),
                                              money=_urea_money(getattr(getattr(m, "data", None), "sim_year", None))),
            "hist": M.histosol_fallow_items(getattr(res, "histosol_fallow", None) or {}),
            "herd": M.herd_option_items(getattr(res, "genetics_shift", None) or {},
                                        {k: (v.to_dict() if hasattr(v, "to_dict") else dict(v)) for k, v in
                                         (getattr(getattr(m, "data", None), "genetics_effects", None) or {}).items()},
                                        members=getattr(res, "supp_member_shares", None)),
        }
        out = {k: sum(float(p_.get(k, 0.0) or 0.0) for p_ in parts.values()) for k in ("mitiI", "mitiO", "mitiPmp")}
        out["parts"] = {b_: {k: float(v) for k, v in p_.items() if k in ("mitiI", "mitiO", "mitiPmp")}
                        for b_, p_ in parts.items()}
        # the animal options per CAPRI activity (CAPRI's DATA(RU, PACT, "mitiI"), sol_simy.gms l. 1459-1465, x its level;
        # DEP-9's E4, the members report): {"animal|activity": {"mitiI", "mitiO"}} EUR 1000 of the ammonia options and
        # anaerobic digestion per sub-activity and of the herd options per member, {animal: mitiI} of the herd options
        # without members
        act = {}
        for k_, (c_, r_) in (parts["amm"].get("by_sub") or {}).items():
            e_ = act.setdefault(k_, {"mitiI": 0.0, "mitiO": 0.0})
            e_["mitiI"] += float(c_)
            e_["mitiO"] += float(r_)
        for k_, c_ in (parts["herd"].get("by_member") or {}).items():
            act.setdefault(k_, {"mitiI": 0.0, "mitiO": 0.0})["mitiI"] += float(c_)
        out["by_activity"] = act
        out["unsplit"] = {a_: float(v_) for a_, v_ in (parts["herd"].get("unsplit") or {}).items()}
        return out

    @staticmethod
    def milk_for_feeding_output(m, res) -> dict:
        """{animal: (its milk for feeding per head at the fodder balance's dual at the solution, at the value its output
        value per head carries)} (EUR): the producers of the regional model's milk-for-feeding balances
        (data.fodder_balance's FCOM, FSGM "producers", t per head; projection/prices.py) x the dual of the balance
        ("fodder_<feed>", SupplyResult.fodder_duals) and x the balance's value (value_eur_t, CAPRI's UVAG of the milk for
        feeding). CAPRI's COMF and SGMF are fodder outputs (FODDO): UVAG(FODDO, SIM) = PSHW x (1 - p_onFarmShare) (sol_simy.gms
        l. 753), p_onFarmShare 0 for them in CAPRI's 2030 data. Empty without the solution's duals. The dairy cows' COMF
        at the dual is per head of the solution's herd: the split column's part (z x t x dcomf_rel, the balance's term
        SUPBAL_fodder_split; the sets plan's S5) over the herd X; the value the output value per head carries stays per
        head of the base composition."""
        dual = getattr(res, "fodder_duals", None) or {}
        data = getattr(m, "data", None)
        fb = getattr(data, "fodder_balance", None) or {}
        # the dairy split's milk for feeding per head moved, (COMF_DCOL - COMF_DCOH) / COMF_DCOW, as a factor on the
        # cows' per head output: 1 + dcomf_rel x z / X
        from capri_mod.supply.livestock import _rel
        di = getattr(data, "dairy_intensity", None)
        acts = getattr(res, "activities", None)
        X = float(acts.get("DCOW", 0.0) or 0.0) if acts is not None else 0.0
        dz = float(getattr(res, "dairy_low_shift", 0.0) or 0.0)
        split = {("FCOM", "DCOW"): 1.0 + _rel(di, "dcomf_rel") * dz / X} if X > 0 and dz else {}
        out = {}
        for f, rec in fb.items():
            pr = (rec or {}).get("producers") or {}
            k = f"fodder_{f}"
            if not pr or k not in dual:
                continue
            v0 = float(rec.get("value_eur_t", 0.0) or 0.0)
            for a, t in pr.items():
                o = out.get(a, (0.0, 0.0))
                out[a] = (o[0] + float(t) * split.get((f, a), 1.0) * float(dual[k]), o[1] + float(t) * v0)
        return out

    @staticmethod
    def feed_by_animal(res) -> dict:
        """The herds' feed in CAPRI's TOIN at the solution against the feed their margins carry (income I1; income
        inventory 8.3), EUR 1000 per animal whose feeding is in the regional model: (the solved ration at its report
        prices, the feed value per head the herd's linear term leaves out x the level). The solved ration is
        SupplyResult.feed_t x feed_price: the tradable feeds at the solve's prices, the fodder at the ration's value;
        the feed per head left out is feed_lin, the input cost table's FEED (register DEP-13 step 3). CAPRI's report
        takes the feed per head of the solution (reports/sol_simy.gms l. 254-257, DATA_FEED_SIMY) at the simulation's
        UVAG (calc_inc_indic.gms l. 34-38).

        The fed fodder (the feeds with a balance in the regional model, SupplyResult.fodder_duals "fodder_<feed>", the
        milk for feeding too) takes CAPRI's UVAG(FODDI, SIM) = UVAG(FODDO, SIM) / (1 - p_onFarmShare) with UVAG(FODDO,
        SIM) = PSHW x (1 - p_onFarmShare) + FODDMARKUP (sol_simy.gms l. 753-757), FODDMARKUP 0 as in CAPRI's simulations
        (KNOWN_ISSUES K213): the balance's dual at the solution per t fed (EUR/t, so / 1000 per kg). The fodder crops'
        output and the milk for feeding the animals produce take the same dual (crop_fodder_output,
        milk_for_feeding_output), so in the region's total it is an internal flow. Since 26 November 2026 (the project
        lead: "switch it to CAPRI's form"); before, the fed fodder kept the ration's reference value."""
        lin = getattr(res, "feed_lin", None) or {}
        ft, fp = getattr(res, "feed_t", None) or {}, getattr(res, "feed_price", None) or {}
        acts = getattr(res, "activities", None)
        dual = getattr(res, "fodder_duals", None) or {}

        def price(a, f):
            k = f"fodder_{f}"
            if k in dual:
                return float(dual[k]) / 1000.0                                    # EUR/t -> EUR/kg
            return float((fp.get(a) or {}).get(f, 0.0))
        return {a: (sum(float(t) * price(a, f) for f, t in (ft.get(a) or {}).items()),
                    float(v) * float(acts.get(a, 0.0) if acts is not None else 0.0)) for a, v in lin.items()}

    @staticmethod
    def feed_term(res) -> float:
        """The herds' feed at the solution less the feed their margins carry, summed over the animals (EUR 1000;
        feed_by_animal)."""
        return float(sum(s_ - b_ for s_, b_ in
                         IncomeDistributionModule.feed_by_animal(res).values()))

    def compute(self,
                supply_results: Dict,
                supply_module,
                cap_payments_by_region: Optional[pd.DataFrame] = None) -> IncomeResult:
        """Regional farm income (income_parts: CAPRI's activity-based income at the solution).

        Parameters
        ----------
        supply_results : dict[region -> SupplyResult]
            Each carries ``activities`` (solved levels) and, from the regional solve, ``income`` (income_parts).
        supply_module : SupplyModule
            The module that solved them: its regional models carry the net revenues and premiums per activity.
        cap_payments_by_region : DataFrame, optional
            ``DirectPaymentsEngine.compute_payments_by_region``: its ``total_payments`` (EUR 1000) are reported beside
            the income for comparison (cap_payments_policy), not added to it.
        """
        rows = []
        for region, res in supply_results.items():
            ip = getattr(res, "income", None) or self.income_parts(region, res, supply_module)
            income, support = ip["MGVA"], ip["PRME"]
            pol = (float(cap_payments_by_region.at[region, "total_payments"])
                   if cap_payments_by_region is not None and region in cap_payments_by_region.index else np.nan)
            rows.append({
                "region": region,
                "market_income": income - support,
                "public_support": support,
                "farm_income": income,
                "cap_payments_policy": pol,
            })
        df = pd.DataFrame(rows).set_index("region")
        return IncomeResult(by_region=df, notes={"n_regions": int(len(df))})
