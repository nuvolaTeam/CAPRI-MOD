"""CAPRI's carbon balance and soil carbon sequestration at the run's solution (reports/calc_cbalance.gms at %carbstep%
= 2, after the market: reports/sol_simy.gms l. 2682-2684), per regional unit: the year's items from the unit's supply
result, the environmental accounts and the market, CAPRI's statements in carbon_balance.region_balance.

    from capri_mod.environmental.carbon_report import carbon_results
    tab = carbon_results(supply_results, env_df, env_module, feed_ms, options_on)

The items at the solution and where they come from:
  crops' levels           SupplyResult.activities (CAPRI's codes, codes/model_activities.csv), ISET (iset), the
                          idled histosols IHISCR, IHISGR (histosol_fallow); UAAR their sum (CAPRI's UAAR = sum MCACT)
  the residues per ha     cropresidues.gms at the scenario's yields of the year (SupplyResult.yields_y: the yields
                          before the solve's price response, CAPRI's DATA(.., "Y") of the run), IPCC's table as CAPRI
                          maps it (crop_residue_ipcc.csv)
  animals                 the model's animals split into CAPRI's activities by their levels at "Y" (CAPRI's DATA(RU,
                          MAACT, LEVL, Y), carbon_animals_2030.csv; the project lead's choice of 28 November 2026 until
                          DEP-9's members): each member with the model animal's ration per head (feed_t / level), its
                          own young animals bought per head (CAPRI's at "Y"), the model animal's manure N per head
                          (EnvironmentalModule._n_excretion)
  manure methane          the unit's manure CH4 of the accounts (ghg_manure_ch4 / GWP_CH4), all animals together
  manure trade            SupplyResult.manure_trade (net exports = exports - imports, t N)
  straw                   produced: the crops' levels x their straw per ha at "Y" (crop_residues_2030.csv
                          stra_kg_ha); fed: the rations' FSTR
  member states' feed use the market's bulks per member state and CAPRI product at its solution (MarketModule
                          ev.feed_now_ms, CAPRI's DATA(NUTS0, "FEDM", product); the project lead's choice of 28
                          November 2026), the fodder bulks' products from the units' rations
  the options             with CAPRI's %ghgAbatement% on (the Green Deal group, an emission tax): the winter cover's
                          term (CAPRI's initial share, wintercov_inishare_2030.csv; the catch crops, cover_crops
                          "req"), the tillage options' (till_shares, tillage_options.csv's initial shares), the
                          landscape features', buffer strips', rotational grazing's and biochar's where their switches
                          are on (biod_shares, buff_shares, graz_biochar_shares; their tables' initial shares and
                          othImpact CO2SEQ) and the legume share's (legsh_share; leg_share.othImpact_CO2SEQ_LegSh)
  remaining land          the LUC estimation's CRPCRP and GRSGRS (SupplyResult.luc)

Departures from CAPRI (the inputs, not the statements): the cattle's members carry their model animal's ration and
manure N per head (DEP-9); the straw per ha is the year's at "Y" (CAPRI's DATA(RU, crop, STRA, %SIMY%) moves with the
scenario's data). The winter cover's initial share is CAPRI's (cover_crops.IniShare_WinterCov: SAPM's share or the EFA
2015 catch-crop area, the larger).
"""
from __future__ import annotations

from capri_mod.data.inputs import sim_name as _sim_name
from collections import defaultdict
from typing import Dict, Mapping, Optional

import pandas as pd

from capri_mod.environmental.carbon_balance import CarbonData, region_balance

#: the model's market product codes in the bulks against CAPRI's FEED_TO_O rows (feed_bulks_eu_<year>.csv: WHEA, CAPRI's wheat
#: market, holds the soft and durum wheat of FCER; their carbon contents differ by 2e-4)
BULK_PRODUCT_ROW = {"WHEA": "SWHE"}
#: the fodder bulks' single products (FEED_TO_O)
FODDER_ROW = {"FGRA": "GRAS", "FMAI": "MAIF", "FOFA": "OFAR", "FROO": "ROOF", "FCOM": "COMF", "FSGM": "SGMF",
              "FSTR": "STRA"}
ITEMS = ("EXCRET", "MTRADE", "CH4MAN", "CO2MAN", "RUNANI", "INPGRA", "INPAPP", "CRESID", "CO2SEQ", "CO2SEQcrop",
         "CO2SEQgrass", "CO2SOI_CRPCRP", "CO2SOI_GRSGRS", "SLOS_UAAR", "SLOS_GROF", "EROSOI_SLOS", "EROSOI_CARB")


def unit_erosion(R: "CarbonRunData", unit: str, x: Mapping, till_on: bool) -> dict:
    """The unit's soil erosion at the solution (equations/soil_erosion.py soil_erosion, CAPRI's %carbStep% 2): its
    crops' levels and catch crops of the carbon balance's items x, its factors, and with the tillage options (CAPRI's
    %ghgTechTill% 1, the options on: %ghgAbatement%) their erosion effects at the solution's shares."""
    from capri_mod.data.definitions import capri_ms
    from capri_mod.environmental.equations import soil_erosion as E
    lv = {c: v for c, v in x["LEVL"].items() if c in R.D.MCACT}
    till = None
    if till_on and "till" in x:
        till = {o: (R.till_co2ero.get((unit, o), 0.0), s_) for o, (s_, _ini) in x["till"].items()}
    # the buffer strips' and the landscape features' erosion effects at the solution's shares (%ghgTechBuff%,
    # %ghgTechBiod% 1; soil_erosion.gms l. 132-142)
    buff = x.get("buff") if till_on else None
    biod = x.get("biod") if till_on else None
    return E.soil_erosion(lv, float(x.get("CATC", 0.0)), R.klsrp.get(unit, {}), R.cc.get(capri_ms(unit), {}),
                          R.cm.get(unit, {}), till, buff, biod)


def _option_rows(name: str, region: str, **where) -> list:
    """The rows of an option table of abatement/mitigation for region (and the columns' values in where); name the
    table's file name with the year as "{SIMY}" ("biochar_option_{SIMY}.csv": the run's year's file, K253), cached
    under the name without the year ("biochar_option")."""
    from capri_mod.data.inputs import current, sim_name
    t = current().cached(name.split("_{SIMY}")[0], lambda inp: inp.csv(sim_name(name), "abatement/mitigation"))
    m = t["region"] == region
    for k, v in where.items():
        m &= t[k] == v
    return list(t[m].itertuples(index=False))


class CarbonRunData:
    """The run's side of the carbon balance's data (module docstring)."""
    _inst = None

    def __init__(self, inputs=None):
        from capri_mod.data.inputs import current
        from capri_mod.data.definitions import capri_set
        inp = inputs or current()
        self.D = CarbonData.load(inp)
        ma = inp.csv("model_activities.csv", "codes", keep_default_na=False)
        self.capri_of = {str(c): str(m).split(";") for c, m in zip(ma.code, ma.capri_codes)}
        rows = lambda n: inp.csv(n, "environment").itertuples(index=False)  # noqa: E731
        self.anim = defaultdict(dict)
        for r in rows(_sim_name("carbon_animals_{SIMY}.csv")):
            self.anim[(r.region, r.maact)][r.item] = float(r.value)
        self.ipcc = defaultdict(dict)
        for r in rows("crop_residue_ipcc.csv"):
            self.ipcc[r.activity][r.par] = float(r.value)
        self.stra = {(r.region, r.activity): float(r.stra_kg_ha) for r in rows(_sim_name("crop_residues_{SIMY}.csv"))}
        self.wc_ini = {r.region: float(r.ini_share) for r in rows(_sim_name("wintercov_inishare_{SIMY}.csv"))}
        till = inp.csv(_sim_name("tillage_options_{SIMY}.csv"), "abatement/mitigation")       # the run's year (K253)
        self.till_ini = {(r.region, str(r.technology).upper()): float(r.ini_share) for r in till.itertuples(index=False)}
        leg = inp.csv(_sim_name("legsh_option_{SIMY}.csv"), "abatement/mitigation")           # the run's year (K253)
        self.legsh = {r.region: (float(r.fleg_share), float(r.nfix_rate_gras)) for r in leg.itertuples(index=False)}
        self.iyani = tuple(str(y).upper() for y in capri_set("IYANI"))
        # CAPRI's soil erosion factors (reports/soil_erosion.gms; tools/build/build_soil_erosion_factors.py)
        self.klsrp = defaultdict(dict)
        for r in rows("soil_erosion_klsrp.csv"):
            if r.klsrp == r.klsrp:
                self.klsrp[r.region][r.crop] = float(r.klsrp)
        self.cc = defaultdict(dict)
        for r in rows("soil_erosion_cc_factors.csv"):
            self.cc[r.country][r.crop] = float(r.cc)
        self.cm = {r.region: {"ctillage": float(r.ctillage) if r.ctillage == r.ctillage else None,
                              "ccover": float(r.ccover) if r.ccover == r.ccover else None,
                              "cresidues": float(r.cresidues) if r.cresidues == r.cresidues else None,
                              "csummercover": float(r.csummercover) if r.csummercover == r.csummercover else None}
                   for r in rows("soil_erosion_cm_factors.csv")}
        self.till_co2ero = {(r.region, str(r.technology).upper()): float(r.co2ero) for r in till.itertuples(index=False)}

    @classmethod
    def get(cls) -> "CarbonRunData":
        if cls._inst is None:
            cls._inst = cls()
        return cls._inst

    def members(self, unit: str, animal: str) -> Dict[str, float]:
        """{CAPRI activity: its share of the model animal's level} by the levels at "Y"; equal shares where none."""
        ms = [m for m in self.capri_of.get(animal, []) if m in self.D.MAACT]
        lv = {m: self.anim.get((unit, m), {}).get("LEVL", 0.0) for m in ms}
        s = sum(lv.values())
        return {m: v / s for m, v in lv.items()} if s > 0 else {m: 1.0 / len(ms) for m in ms}


def _residues_at(R: CarbonRunData, unit: str, yields_y: Mapping[str, float], crops: Mapping[str, float]) -> dict:
    """{CAPRI crop: (CRag, CRbg)} at the run's yields of the year (kg per ha; cropresidues.gms, O_HP = the year's yield
    in kg per ha, fertned.gms), where the unit has a level and the yield; the year's data (crop_residues_2030.csv)
    where the run gives no yield."""
    from capri_mod.environmental.equations import cropresidues as CR
    out = dict(R.D.residues.get(unit, {}))
    for a in crops:
        y = yields_y.get(a)
        if y is None or not R.ipcc.get(a):
            continue
        r = CR.crop_residues(float(y) * 1000.0, R.stra.get((unit, a), 0.0), R.ipcc[a])
        out[a] = (r["CRag"], r["CRbg"])
    return out


def unit_items(R: CarbonRunData, unit: str, res, ch4man_kt: float, mann_head: Mapping[str, float],
               fedm_ms: Mapping[str, float], options_on: bool) -> dict:
    """The year's items x of carbon_balance.region_balance for one regional unit (module docstring)."""
    from capri_mod.data.definitions import ANIMALS, CROPS
    acts = getattr(res, "activities", None)
    acts = acts.to_dict() if hasattr(acts, "to_dict") else dict(acts or {})
    L, yld = {}, {}
    ys = dict(getattr(res, "yields_y", None) or {})
    for c in CROPS:
        v = float(acts.get(c, 0.0) or 0.0)
        for cc in R.capri_of.get(c, [c]):
            if cc in R.D.MCACT and v:
                L[cc] = L.get(cc, 0.0) + v
                if c in ys:
                    yld[cc] = float(ys[c])
    if float(getattr(res, "iset", 0.0) or 0.0):
        L["ISET"] = float(res.iset)
    hf = dict(getattr(res, "histosol_fallow", None) or {})
    for k, cc in (("crop", "IHISCR"), ("grass", "IHISGR")):
        if float(hf.get(k, 0.0) or 0.0):
            L[cc] = float(hf[k])
    crops = dict(L)
    feed_t = dict(getattr(res, "feed_t", None) or {})
    feed, iyani, mann = {}, {}, {}
    for a in ANIMALS:
        la = float(acts.get(a, 0.0) or 0.0)
        if la <= 0:
            continue
        ph = {f: float(q) / la for f, q in (feed_t.get(a) or {}).items()}       # t per 1000 head = kg per head
        for m, w in R.members(unit, a).items():
            L[m] = L.get(m, 0.0) + la * w
            feed[m] = ph
            iyani[m] = {y: v for y, v in R.anim.get((unit, m), {}).items() if y in R.iyani}
            mann[m] = float(mann_head.get(a, 0.0))
    stra = sum(v * R.stra.get((unit, a), 0.0) for a, v in crops.items()) * 0.001
    fstr = sum(float((q or {}).get("FSTR", 0.0)) for q in feed_t.values()) * 0.001
    mt = tuple(getattr(res, "manure_trade", None) or (0.0, 0.0))
    cc = dict(getattr(res, "cover_crops", None) or {})
    luc = (getattr(res, "luc", None) or {}).get("transitions") or {}
    x = {"LEVL": L, "UAAR": sum(crops.values()), "CATC": float(cc.get("req", 0.0) or 0.0), "feed": feed,
         "iyani": iyani, "MANN": mann, "CH4MAN_kt": float(ch4man_kt), "FEDM_MS": dict(fedm_ms),
         "GROF_STRA": stra, "FEDM_STRA": fstr, "LOSF_STRA": max(0.0, stra - fstr),
         "MTRADE_NITF": (float(mt[0]) - float(mt[1])) * 0.001,
         "LEVL_luc": {k: float(luc.get(k, 0.0) or 0.0) for k in ("CRPCRP", "GRSGRS")},
         "residues": _residues_at(R, unit, yld, crops)}
    if options_on:
        x["wintercov"] = {"IniShare": R.wc_ini.get(unit, 0.0)}
        ts = dict(getattr(res, "till_shares", None) or {})
        x["till"] = {o.upper(): (float(s), R.till_ini.get((unit, o.upper()), 0.0)) for o, s in ts.items()
                     if (unit, o.upper()) in R.till_ini}
        bs = dict(getattr(res, "buff_shares", None) or {})
        if bs:
            from capri_mod.supply.equations.buffer_strips import othImpact_runoff
            ef = othImpact_runoff()
            x["buff"] = {k_: (ef[k_[0]]["co2ero"], float(v_)) for k_, v_ in bs.items() if k_[0] in ef}
            x["buff_co2seq"] = {(r.technology, r.target): (float(r.co2seq_t_ha), float(bs[(r.technology, r.target)]),
                                                           float(r.ini_share))
                                for r in _option_rows("buffer_strip_options_{SIMY}.csv", unit)
                                if (r.technology, r.target) in bs}
        ds = dict(getattr(res, "biod_shares", None) or {})
        if ds:
            from capri_mod.policy.endotech import effective as _eff
            rows_ = [r for r in _option_rows("landscape_options_{SIMY}.csv", unit,
                                             buff=1 if float(_eff().get("ghgTechBuff", 0.0)) > 0 else 0)
                     if r.technology in ds]
            x["biod"] = {r.technology: (float(r.co2ero), float(ds[r.technology])) for r in rows_}
            x["biod_co2seq"] = {r.technology: (float(r.co2seq_t_ha), float(ds[r.technology]), float(r.ini_share))
                                for r in rows_}
        gb = dict(getattr(res, "graz_biochar_shares", None) or {})
        for k_, name in (("graz", "rotgraz_option_{SIMY}.csv"), ("biochar", "biochar_option_{SIMY}.csv")):
            if gb.get(k_) is not None:
                r_ = _option_rows(name, unit)
                if r_:
                    x[f"{k_}_co2seq"] = (float(r_[0].co2seq_t_ha), float(gb[k_]), float(r_[0].ini_share))
        ls = getattr(res, "legsh_share", None)
        if ls is not None and unit in R.legsh:
            from capri_mod.supply.equations.leg_share import othImpact_CO2SEQ_LegSh
            fl, nf = R.legsh[unit]
            x["legsh"] = (othImpact_CO2SEQ_LegSh(fl, nf, R.D.CALYEA_SIM, R.D.CALYEA_BAS), float(ls))
    return x


def feed_by_member_state(supply_results: Mapping, feed_ms: Optional[Mapping], ms_of: Mapping[str, str]) -> dict:
    """{member state: {CAPRI product: 1000 t}}: the market's bulks per product at its solution (feed_ms, WHEA as SWHE)
    and the fodder bulks' products from the units' rations (t, the single product of each fodder bulk)."""
    out = defaultdict(lambda: defaultdict(float))
    for ms, d in (feed_ms or {}).items():
        for p, q in d.items():
            out[ms][BULK_PRODUCT_ROW.get(p, p)] += float(q)
    for u, res in supply_results.items():
        for a, fd in (getattr(res, "feed_t", None) or {}).items():
            for f, q in (fd or {}).items():
                if f in FODDER_ROW:
                    out[ms_of.get(u, u)][FODDER_ROW[f]] += float(q) * 0.001
    return {k: dict(v) for k, v in out.items()}


def carbon_results(supply_results: Mapping, env_df, env_module, feed_ms: Optional[Mapping], options_on: bool):
    """Region x ITEMS (1000 t C; CO2SEQ 1000 t CO2, GROF's; CO2SEQcrop, CO2SEQgrass the crops' and the grassland's
    (GRAE, GRAI) CO2SEQ per ha, level-weighted, and the CO2SOI of CRPCRP and GRSGRS, kg CO2 per ha; the soil erosion,
    reports/soil_erosion.gms: SLOS_UAAR kg per ha, SLOS_GROF and EROSOI_SLOS 1000 t of soil, EROSOI_CARB 1000 t C,
    CAPRI's DATA(EROSOI, CARB), calc_cbalance.gms l. 502), or None."""
    from capri_mod.data.definitions import ANIMALS, capri_pairs
    from capri_mod.environmental.environmental_module import GWP_CH4
    if not supply_results:
        return None
    R = CarbonRunData.get()
    ms_of = {ru: ms for ms, ru in capri_pairs("MS_RU")}
    fedm = feed_by_member_state(supply_results, feed_ms, ms_of)
    rows = {}
    for u, res in supply_results.items():
        if u not in R.D.capreg:
            continue
        ch4 = float(env_df.at[u, "ghg_manure_ch4"]) / float(GWP_CH4) \
            if (env_df is not None and u in env_df.index and "ghg_manure_ch4" in env_df.columns) else 0.0
        mann = {a: float(env_module._n_excretion(u, a)) for a in ANIMALS} if env_module is not None else {}
        ms = ms_of.get(u, u)
        x = unit_items(R, u, res, ch4, mann, fedm.get(ms, {}), options_on)
        b = region_balance(R.D, u, ms, x)
        seq, lv = b["CO2SEQ"], x["LEVL"]
        mean = lambda acts: (sum(seq[a] * lv[a] for a in acts) / sum(lv[a] for a in acts)  # noqa: E731
                             if acts and sum(lv[a] for a in acts) > 0 else 0.0)
        rows[u] = {**{k: b[k] for k in ITEMS[:8]}, "CO2SEQ": b["GROF_CO2SEQ"],
                   "CO2SEQcrop": mean([a for a in seq if a not in ("GRAE", "GRAI")]),
                   "CO2SEQgrass": mean([a for a in seq if a in ("GRAE", "GRAI")]),
                   "CO2SOI_CRPCRP": b["CO2SOI"]["CRPCRP"], "CO2SOI_GRSGRS": b["CO2SOI"]["GRSGRS"]}
        er = unit_erosion(R, u, x, options_on)
        rows[u].update({"SLOS_UAAR": er["UAAR_SLOS"], "SLOS_GROF": er["GROF_SLOS"], "EROSOI_SLOS": er["EROSOI_SLOS"],
                        "EROSOI_CARB": er["EROSOI_CARB"]})
    return pd.DataFrame(rows).T[list(ITEMS)] if rows else None
