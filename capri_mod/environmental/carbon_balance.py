"""CAPRI's carbon balance of a regional unit and the soil carbon sequestration per crop (reports/calc_cbalance.gms,
approach B, %carbstep% = 2), from the year's items: CAPRI's statements in capri_mod/environmental/equations/
calc_cbalance.py and cropresidues.py, run here in CAPRI's order (calc_cbalance.gms l. 31-776).

    from capri_mod.environmental.carbon_balance import CarbonData, region_balance
    out = region_balance(CarbonData.load(), region, member_state, x)     # x: the year's items, see region_balance

Data (tools/build/build_carbon_balance.py): the products' composition and carbon contents and the young animals'
carbon (capri_data/2017/environment/carbon_product_shares.csv, carbon_product_contents.csv, carbon_young_animals.csv),
the century model's slopes and options (carbon_century_slopes.csv, carbon_century_options.csv), CAPREG's 2017
balance (carbon_balance_capreg_2017.csv); at the simulation year the crops' residues (capri_data/baselines/
capri_greendeal_ref/1730/environment/crop_residues_2030.csv), the dry matter and energy contents
(carbon_dm_energy_2030.csv) and MITERRA's manure shares and runoff factors (manure_n_shares_2030.csv).
"""
from __future__ import annotations

from capri_mod.data.inputs import sim_name as _sim_name
from dataclasses import dataclass
from typing import Dict, Mapping, Tuple

from capri_mod.environmental.equations import calc_cbalance as CB

@dataclass
class CarbonData:
    """The carbon balance's data (module docstring), labels upper case."""
    share: Dict[str, Dict[str, float]]
    cont: Dict[str, float]
    yani: Dict[str, float]
    slopes: Dict[Tuple[str, str], float]
    options: Dict[Tuple[str, str], Tuple[float, float]]
    capreg: Dict[str, Dict[str, float]]
    residues: Dict[str, Dict[str, Tuple[float, float]]]
    dm_energy: Dict[Tuple[str, str], Tuple[float, float]]
    nemi: Dict[Tuple[str, str, str, str], float]
    FEED_TO_O: tuple
    FEED: tuple
    ManuType: tuple
    GRSACT: tuple
    MCACT: tuple
    MAACT: tuple
    tillset: frozenset
    CALYEA_BAS: float = 0.0      # CAPRI's CALYEA("BAS"), the base year (the run's data base year)
    CALYEA_SIM: float = 0.0      # CALYEA("20%SIM%"), the simulation year (projection.sim_year)

    @classmethod
    def load(cls, inputs=None) -> "CarbonData":
        from capri_mod.data.definitions import capri_pairs, capri_set
        from capri_mod.settings import current as settings
        if inputs is None:
            from capri_mod.data.inputs import current
            inputs = current()
        rd = lambda n, d: inputs.csv(n, d)  # noqa: E731
        share: Dict[str, Dict[str, float]] = {}
        for r in rd("carbon_product_shares.csv", "environment").itertuples(index=False):
            share.setdefault(r.row, {})[r.item] = float(r.value)
        rows = lambda n: rd(n, "environment").itertuples(index=False)  # noqa: E731
        cont = {r.row: float(r.carbon) for r in rows("carbon_product_contents.csv")}
        yani = {r.ioyani: float(r.kg_c_head) for r in rows("carbon_young_animals.csv")}
        slopes = {(r.region, r.item.upper()): float(r.value)
                  for r in rd("carbon_century_slopes.csv", "environment").itertuples(index=False)}
        options = {(r.region, r.option.upper()): (float(r.dsoc_t_c_ha), float(r.cinput_t_c_ha))
                   for r in rd("carbon_century_options.csv", "environment").itertuples(index=False)}
        capreg: Dict[str, Dict[str, float]] = {}
        for r in rd("carbon_balance_capreg_2017.csv", "environment").itertuples(index=False):
            capreg.setdefault(r.region, {})[r.item] = float(r.value)
        residues: Dict[str, Dict[str, Tuple[float, float]]] = {}
        for r in rd(_sim_name("crop_residues_{SIMY}.csv"), "environment").itertuples(index=False):
            residues.setdefault(r.region, {})[r.activity] = (float(r.crag_kg_dm_ha), float(r.crbg_kg_dm_ha))
        dm_energy = {(r.region, r.row): (float(r.drma), float(r.enne))
                     for r in rd(_sim_name("carbon_dm_energy_{SIMY}.csv"), "environment").itertuples(index=False)}
        nemi = {(r.region, r.maact, r.item, r.system): float(r.value)
                for r in rd(_sim_name("manure_n_shares_{SIMY}.csv"), "environment").itertuples(index=False)}
        up = lambda xs: tuple(str(x).upper() for x in xs)  # noqa: E731
        return cls(share=share, cont=cont, yani=yani, slopes=slopes, options=options, capreg=capreg,
                   residues=residues, dm_energy=dm_energy, nemi=nemi,
                   FEED_TO_O=tuple((f.upper(), o.upper()) for f, o in capri_pairs("FEED_TO_O")),
                   FEED=up(capri_set("FEED")), ManuType=up(capri_set("ManuType")), GRSACT=up(capri_set("GRSACT")),
                   MCACT=up(capri_set("MCACT")), MAACT=up(capri_set("MAACT")),
                   tillset=frozenset(up(capri_set("CFACTOR_ARAB"))),
                   CALYEA_BAS=float(inputs.base_year), CALYEA_SIM=float(settings().get("projection.sim_year")))

    def dm(self, region: str, ms: str, row: str) -> float:
        return CB.p_dryMatterContent(self.dm_energy.get((region, row), (0.0, 0.0))[0],
                                     self.dm_energy.get((ms, row), (0.0, 0.0))[0])

    def enne(self, region: str, ms: str, row: str) -> float:
        return CB.p_dryMatterContent(self.dm_energy.get((region, row), (0.0, 0.0))[1],
                                     self.dm_energy.get((ms, row), (0.0, 0.0))[1])


def region_balance(D: CarbonData, region: str, ms: str, x: Mapping) -> dict:
    """The carbon balance of the regional unit region (member state ms) at the year's items x:
      LEVL {activity: level} (1000 ha, 1000 head; the crops and animals, CAPRI's codes), UAAR, CATC (1000 ha);
      feed {animal: {feed bulk: kg per head}}, iyani {animal: {young animal: per 1000 head}}, CH4MAN (or CH4MAN_kt,
      the unit's total in 1000 t CH4), MANN {animal: kg
      per head}; FEDM_MS {product: 1000 t} of the member state; GROF_STRA, FEDM_STRA, LOSF_STRA (1000 t); MTRADE_NITF
      (1000 t N, net exports; 0 without the manure trade); LEVL_luc {"CRPCRP", "GRSGRS": 1000 ha} (optional);
      residues {crop: (CRag, CRbg) kg DM per ha} (optional; the data's at "Y" otherwise);
      the options (absent: the switch off): wintercov {"IniShare": s0} (%ghgTechWinterCov% = 1), till {option: (share,
      IniShare)} (%ghgTechTill% = 1), biod_co2seq {feature: (othImpact CO2SEQ, share, IniShare)} (%ghgTechBiod% = 1),
      buff_co2seq {(class, target): (othImpact CO2SEQ, share, IniShare)} (%ghgTechBuff% = 1), graz_co2seq and
      biochar_co2seq (othImpact CO2SEQ, share, IniShare) (%ghgTechGraz%, %ghgTechBioChar% = 1), legsh (othImpact,
      v_Miti(OFAR, LegSh, BioFix)) (%ghgTechLegSh% not 0).
    Returns {"CARB": {animal: kg C per head}, the items EXCRET ... CRESID (1000 t C), "CO2SEQ": {crop: kg CO2 per ha},
    "GROF_CO2SEQ" (1000 t CO2), "CO2SOI": {CRPCRP, GRSGRS: kg CO2 per ha}}."""
    L = {a: float(v) for a, v in (x.get("LEVL") or {}).items()}
    fedm = x.get("FEDM_MS") or {}
    cFeed = CB.p_carbonContFeed(fedm, D.cont, D.FEED_TO_O)
    resp = CB.p_respFeedIntake(fedm, D.share, D.FEED_TO_O, D.FEED)
    DM = {f: D.dm(region, ms, f) for f in D.FEED}
    EN = {f: D.enne(region, ms, f) for f in D.FEED}
    anim = [a for a in D.MAACT if a in L]
    CARB = {a: CB.DATA_MAACT_CARB((x.get("feed") or {}).get(a, {}), DM, cFeed, (x.get("iyani") or {}).get(a, {}),
                                  D.yani, EN, resp) for a in anim}
    LA = {a: L[a] for a in anim}
    out: dict = {"CARB": CARB}
    out["EXCRET"] = CB.DATA_EXCRET_CARB(LA, CARB)
    out["MTRADE"] = CB.DATA_MTRADE_CARB(float(x.get("MTRADE_NITF", 0.0) or 0.0), LA, x.get("MANN") or {},
                                        out["EXCRET"])
    if x.get("CH4MAN_kt") is not None:
        # the unit's manure CH4 of all animals together (1000 t CH4): CAPRI's sum over the animals with one term
        out["CH4MAN"] = CB.DATA_CH4MAN_CARB({"_": 1.0}, {"_": float(x["CH4MAN_kt"]) * 1000.0})
    else:
        out["CH4MAN"] = CB.DATA_CH4MAN_CARB(LA, x.get("CH4MAN") or {})
    out["CO2MAN"] = CB.DATA_CO2MAN_CARB(out["CH4MAN"])
    graz = {a: D.nemi.get((ms, a, "TYPESHARE", "GRAZ"), 0.0) for a in anim}
    ts = {(a, m): D.nemi.get((ms, a, "TYPESHARE", m), 0.0) for a in anim for m in D.ManuType}
    ro = {(a, m): D.nemi.get((region, a, "RUNOFF", m), 0.0) for a in anim for m in D.ManuType}
    out["RUNANI"] = CB.DATA_RUNANI_CARB(LA, CARB, graz, ts, ro, D.ManuType)
    out["INPGRA"] = CB.DATA_INPGRA_CARB(LA, CARB, graz)
    out["LOSF_STRA"] = CB.DATA_LOSF_STRA(x.get("GROF_STRA", 0.0), x.get("FEDM_STRA", 0.0), x.get("LOSF_STRA", 0.0))
    out["INPAPP"] = CB.DATA_INPAPP_CARB(out["EXCRET"], out["LOSF_STRA"], D.dm(region, ms, "STRA"),
                                        D.cont.get("STRA", 0.0), out["INPGRA"], out["MTRADE"], out["CH4MAN"],
                                        out["CO2MAN"], out["RUNANI"])
    crops = {a: L[a] for a in D.MCACT if a in L}
    res = x.get("residues") if x.get("residues") is not None else D.residues.get(region, {})
    CRag = {a: v[0] for a, v in res.items()}
    CRbg = {a: v[1] for a, v in res.items()}
    wc_in = D.options.get((region, "WINTERCOV"), (0.0, 0.0))[1]
    till = x.get("till")
    till_area = sum(v for a, v in crops.items() if a in D.tillset)
    out["CRESID"] = CB.DATA_CRESID_CARB(crops, CRag, CRbg, float(x.get("CATC", 0.0) or 0.0), wc_in, till_area,
                                        {o: (s, D.options.get((region, o.upper()), (0.0, 0.0))[1])
                                         for o, (s, _s0) in till.items()} if till else None)
    UAAR = float(x.get("UAAR", 0.0) or 0.0)
    cap = D.capreg.get(region, {})
    bas = CB.p_carbSeqBas({k: cap.get(k, 0.0) for k in ("CRESID", "INPGRA", "INPAPP")}, cap.get("UAAR", 0.0), UAAR)
    base = CB.DATA_MCACT_CO2SEQ(CRag, CRbg, crops, bas, D.slopes.get((region, "CRESSLOPE"), 0.0),
                                D.slopes.get((region, "CMANSLOPE"), 0.0), out["INPGRA"], out["INPAPP"], UAAR,
                                D.CALYEA_SIM, D.CALYEA_BAS)
    seq = {a: base for a, v in crops.items() if v and UAAR}
    wc = x.get("wintercov")
    if wc is not None:
        oi = CB.p_ghgMiti_othImpact_CO2SEQ(D.options.get((region, "WINTERCOV"), (0.0, 0.0))[0], D.CALYEA_SIM,
                                           D.CALYEA_BAS)
        ng = sum(v for a, v in crops.items() if a not in ("GRAE", "GRAI"))
        t = CB.DATA_MCACT_CO2SEQ_WinterCov(oi, float(x.get("CATC", 0.0) or 0.0), float(wc["IniShare"]), UAAR, ng)
        for a in seq:
            if a not in ("GRAE", "GRAI"):
                seq[a] += t
    if till:
        t = CB.DATA_MCACT_CO2SEQ_Till({o: (CB.p_ghgMiti_othImpact_CO2SEQ(
            D.options.get((region, o.upper()), (0.0, 0.0))[0], D.CALYEA_SIM, D.CALYEA_BAS), s, s0)
            for o, (s, s0) in till.items()})
        for a in seq:
            if a in D.tillset:
                seq[a] += t
    # the landscape features', buffer strips', rotational grazing's and biochar's terms, in CAPRI's order
    # (calc_cbalance.gms l. 730-764): the crops other than grassland, the grassland activities for the grazing
    ng_ = [a for a in seq if a not in ("GRAE", "GRAI")]
    for key, f, acts in (("biod_co2seq", CB.DATA_MCACT_CO2SEQ_Biod, ng_), ("buff_co2seq", CB.DATA_MCACT_CO2SEQ_Buff, ng_),
                         ("graz_co2seq", lambda v: CB.DATA_GRSACT_CO2SEQ_Graz(*v), [a for a in seq if a in D.GRSACT]),
                         ("biochar_co2seq", lambda v: CB.DATA_MCACT_CO2SEQ_BioChar(*v), ng_)):
        if x.get(key) is not None:
            t = f(x[key])
            for a in acts:
                seq[a] += t
    lg = x.get("legsh")
    if lg is not None and "OFAR" in seq:
        seq["OFAR"] += CB.DATA_OFAR_CO2SEQ_LegSh(*lg)
    out["CO2SEQ"] = seq
    out["GROF_CO2SEQ"] = CB.DATA_GROF_CO2SEQ(seq, crops)
    luc = x.get("LEVL_luc") or {}
    out["CO2SOI"] = {
        "GRSGRS": CB.DATA_CO2SOI_remaining(seq, crops, [a for a in D.GRSACT if a != "IHISGR"], luc.get("GRSGRS", 0.0)),
        "CRPCRP": CB.DATA_CO2SOI_remaining(seq, crops, [a for a in D.MCACT if a not in ("GRAE", "GRAI")],
                                           luc.get("CRPCRP", 0.0))}
    return out
