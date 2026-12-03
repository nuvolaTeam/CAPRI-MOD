"""
CAPRI Environmental Module
==========================
Computes environmental indicators from supply module outputs.

Indicators implemented:
  1. GHG emissions (CH4, N2O, CO2) following IPCC Tier 1/2 methodology
  2. Nitrogen balance (inputs - outputs = surplus, a pollution proxy)
  3. Phosphate balance (CAPRI's gross balance in P2O5, calc_nbalance.gms)
  4. Land use indicators (UAA, crop diversity)
  5. Pesticide use index (simplified)
  6. Ammonia emissions (NH3)
  7. Water use / irrigation demand

References:
  - IPCC (2019) Refinement to the 2006 GL for National GHG Inventories
  - EEA (2020) European Environment Agency nitrogen indicators
  - CAPRI Environmental Module documentation (Pérez-Domínguez et al. 2016)
"""

import numpy as np
import pandas as pd
from dataclasses import dataclass, field
from typing import Dict, Optional

from capri_mod.params import param, param_table
from capri_mod.environmental.equations.gases import EMISCALC_CO2UREA
from capri_mod.supply.equations.line_nitr import p_ghgMiti_AComLN
from capri_mod.data.definitions import CROPS_ON_LAND as _CROPS_ON_LAND
from capri_mod.settings import setting
from capri_mod.settings import current as _settings
from capri_mod.units import M_N2O, M_N2O_N, M_NH3, M_NH3_N
from capri_mod.data.definitions import CAPRI_MEMBERS, CAPMOD_MEMBERS, CAPRI_CACT_TO_NGRP, CAPRI_PERM_NGRP
from capri_mod.fert.npk import need_yield_factor
from capri_mod.data.definitions import (
    CROPS, ANIMALS, ALL_ACTIVITIES, NUTRIENTS, GHG_TYPES,
)
from capri_mod.data.definitions import MS_CODE, capri_ms, IdentityMap
from capri_mod.tableio import read_input
from capri_mod.data import inputs as _inputs


# ---------------------------------------------------------------------------
# IPCC FACTORS AS CAPRI USES THEM (envind/gases.gms; GHGInv/tables2006ipcc.gms)
# ---------------------------------------------------------------------------
# N2O from mineral and residue N: EF1 direct 1%, volatilised share 10% x EF4 1% (gases.gms N2OSYN, N2OCRO)
EF_SOIL_N2O_DIRECT   = param("EF_SOIL_N2O_DIRECT")
EF_SOIL_N2O_INDIRECT = param("EF_SOIL_N2O_INDIRECT")
# global warming potentials, AR4 (UNFCCC reporting, CAPRI p_globWarmPot)
GWP_CH4 = param("GWP_CH4")
GWP_N2O = param("GWP_N2O")
# Every other coefficient of the accounts is CAPRI's own regional data (manure N, manure N2O shares, ammonia
# shares, manure and enteric CH4 per head, liming and urea CO2, crop N, deposition). The IPCC Tier 1 and
# literature tables that stood here as fallbacks were removed with the synthetic data (October 2026, docs/dev/SYNTHETIC_DATA_AUDIT.md): a
# region without CAPRI's data now fails loudly instead of taking a generic value.


@dataclass
class EnvironmentalIndicators:
    """Environmental indicators for a region or aggregate.

    The @dataclass decorator had gone missing, so constructing it with its
    fields raised a TypeError - the second of two errors that left every
    model run's environmental table empty.
    """
    region: str

    # GHG (kt CO2-equivalent)
    ghg_enteric: float = 0.0
    ghg_manure_ch4: float = 0.0
    #: CAPRI's CH4RIC (supply_model.gms GWPCH4RIC_), kt CO2-eq: PARI's level x 200 kg CH4 per ha x GWP
    ghg_rice_ch4: float = 0.0
    ghg_manure_n2o: float = 0.0
    ghg_soil_n2o: float = 0.0
    ghg_histosol_n2o: float = 0.0
    #: of ghg_manure_n2o: the ammonia technologies' effect against their base shares (direct and
    #: through the loss cascade), kt CO2eq - JRC121368 Table 18 reports the same split
    ghg_manure_n2o_tech: float = 0.0
    ghg_residue_n2o: float = 0.0
    ghg_indirect_n2o: float = 0.0
    #: of ghg_manure_n2o and ghg_indirect_n2o, the parts CAPRI's GWP rows hold inside the regional NLP with
    #: supply.ghg_tax_form "capri_rows" (regional_nlp/gwp_rows.py), kt CO2-eq: GWPN2OMAN_ + GWPN2OAPP_ + GWPN2OGRA_
    #: and GWPN2OAMM_'s manure term on the cascade's losses of the animals with cascade data (without the housing
    #: runoff's leaching part, the nitrate's extra manure N and the manure inhibitor's extra NH3); 0 in the
    #: reference_shares form
    ghg_rows_n2oman: float = 0.0
    ghg_rows_n2oamm: float = 0.0
    ghg_rows_n2olea: float = 0.0
    #: indirect N2O of the N leached and run off from the fields (CAPRI gases.gms N2OLEA allocated to crops;
    #: capri_mod/supply/n_leaching.py); the housing runoff's is in ghg_manure_n2o
    ghg_leaching_n2o: float = 0.0
    #: CAPRI's N2O of the crops' biological fixation (gases N2OFIX, supply_model.gms GWPN2OFIX_), kt CO2-eq: reported
    #: only, as CAPRI keeps it out of GN2O and GGWP (GWPN2O_), so out of ghg_total, ghg_ggwp and the emission tax
    ghg_fixation_n2o: float = 0.0
    #: CAPRI's leaching share of the soil surplus (v_nitrBalance(Leach)) and the N leached and run off from the
    #: fields that carries the indirect N2O (t N)
    leach_share: float = 0.0
    n_runoff_leached: float = 0.0
    ghg_liming: float = 0.0
    ghg_urea: float = 0.0
    #: all items; non-CO2 (CH4 + N2O, JRC121368's "non-CO2 GHG"); CAPRI's GGWP, the emission tax's base
    #: (supply_model.gms GWPTOT_: CH4 + N2O + GCO2, GCO2 = liming only)
    ghg_total: float = 0.0
    ghg_non_co2: float = 0.0
    ghg_ggwp: float = 0.0

    # NOx (kt NOx-N): CAPRI's NOXMAN_, NOXAPP_, NOXGRA_, the mineral N's (its report item NOXSYN) and NOXTOT_ (nox.py
    # compute_nox; since 29 November 2026)
    nox_manure: float = 0.0
    nox_application: float = 0.0
    nox_grazing: float = 0.0
    nox_mineral: float = 0.0
    nox_total: float = 0.0

    # Nitrogen (t N: area in 1000 ha x kg N/ha)
    n_mineral_input: float = 0.0
    n_organic_input: float = 0.0          # the manure N on the region's own land: EXCRET - exports (imports apart)
    #: CAPRI's EXCRET and MTRADE (reports/calc_nbalance.gms): the manure N excreted and its net exports (the base
    #: trade's levels plus the trade columns' change), t N; n_organic_input + the base imports = EXCRET - MTRADE
    n_manure_excretion: float = 0.0
    n_manure_net_export: float = 0.0
    n_fixation: float = 0.0
    #: of which the catch crops' BioFix N (CAPRI's e_BIOFIX CATC term, supply_model.gms l. 1442), t N
    n_fixation_catch_crops: float = 0.0
    n_deposition: float = 0.0
    n_crop_uptake: float = 0.0
    n_animal_products: float = 0.0
    n_surplus: float = 0.0        # Gross N surplus (potential pollution)
    n_use_efficiency: float = 0.0  # NUE = outputs / inputs

    # Phosphate: CAPRI's gross P balance, in P2O5 as CAPRI reports phosphate (reports/calc_nbalance.gms, FNUT = PHOF;
    # compute_phosphorus_balance). t P2O5 (1000 ha x kg/ha, as the N items; CAPRI's tables are in 1000 t P2O5;
    # P = 0.4364 x P2O5)
    p_input: float = 0.0               # IMPORT = EXCRET - MTRADE + MINFER + CRESID
    p_uptake: float = 0.0              # EXPPRD: removal with crop products (retention)
    p_surplus: float = 0.0             # SURTOT = IMPORT - EXPPRD, the gross balance
    p_mineral_input: float = 0.0       # MINFER: mineral P2O5 bought
    p_manure_excretion: float = 0.0    # EXCRET
    p_manure_net_export: float = 0.0   # MTRADE: manure P2O5 exported less imported
    p_crop_residues: float = 0.0       # CRESID
    p_runoff: float = 0.0              # RUNANI: manure P2O5 run off (CAPRI's N runoff share)
    p_surplus_soil: float = 0.0        # SURSOI = SURTOT - RUNANI

    # Ammonia (kt NH3)
    nh3_livestock: float = 0.0
    nh3_soils: float = 0.0
    nh3_total: float = 0.0

    # Land use (1000 ha)
    uaa_total: float = 0.0
    arable_land: float = 0.0
    permanent_crops: float = 0.0
    grassland: float = 0.0
    #: area under organic farming added by the scenario's organic area target (1000 ha): each crop's area x its
    #: converted share (the regional model's ev.organic_conv, organic_area.gms). CAPRI's targets are percentage points
    #: above the baseline's organic area, which neither CAPRI's data nor capri-mod's hold, so it is 0 without a target
    organic_area: float = 0.0

    # Biodiversity proxy
    shannon_crop_diversity: float = 0.0

    def to_series(self) -> pd.Series:
        return pd.Series(self.__dict__)


# ---------------------------------------------------------------------------
# ENVIRONMENTAL MODULE
# ---------------------------------------------------------------------------

# the refactor's split into block mixins: the module's methods in mixin modules of this package
from capri_mod.environmental.ghg import GHGBlock  # noqa: E402
from capri_mod.environmental.nitrogen import NitrogenBlock  # noqa: E402
from capri_mod.environmental.ammonia import AmmoniaBlock  # noqa: E402
from capri_mod.environmental.nox import NoxBlock  # noqa: E402
from capri_mod.environmental.phosphorus import PhosphorusBlock  # noqa: E402
from capri_mod.environmental.biodiversity import BiodiversityBlock  # noqa: E402
from capri_mod.environmental.member_emissions import MemberEmissionsBlock  # noqa: E402


from capri_mod.environmental.state import EnvStateMixin  # par, ev, seen, res


def _supp_ch4_factor(l):
    """The feed supplements' factor on enteric CH4, 1 + sum_o s_o r_o, with linseed and nitrate on the same animals
    (CAPRI's AComLN): their effects multiply; 3-NOP adds (line_nitr.gms l. 110-122, 124-134: supply/equations/
    line_nitr.py p_ghgMiti_AComLN; ghgMiti.gms sums the options' QEmitt changes). l: {option: (share, r)}."""
    f = 1.0 + sum(s_ * r_ for s_, r_ in l.values())
    if "LINE_Tot" in l and "Nitr_Tot" in l:
        (sL, rL), (sN, rN) = l["LINE_Tot"], l["Nitr_Tot"]
        f += p_ghgMiti_AComLN(rL, rN, sL, sN)
    return f

class EnvironmentalModule(EnvStateMixin, GHGBlock, NitrogenBlock, AmmoniaBlock, NoxBlock, PhosphorusBlock,
                          BiodiversityBlock, MemberEmissionsBlock):
    """
    Computes environmental indicators from supply module outputs.

    Takes SupplyResult objects and nutrient data, returns
    EnvironmentalIndicators for each region.
    """


    def _split_manure_heads(self, region, supply_result, rel="dmann_rel") -> dict:
        """{animal: manure-equivalent heads} of the dairy and cattle split columns of the region's solution: z heads
        (stalls) moved to the low-intensity activity carry `rel` (dmann_rel, dmanp_rel or dmank_rel: CAPRI's MANN,
        MANP or MANK per head, low - high, over the animal's average; dairy_intensity, cattle_intensity) of a head's
        manure each, as the regional model's manure rows (RegionalSupplyModel._split_manure_factors)."""
        out = {}
        if supply_result is None or not hasattr(self, "data"):
            return out
        _dz = float(getattr(supply_result, "dairy_low_shift", 0.0) or 0.0)
        _dtab = self.data.get("dairy_intensity")
        if _dz and _dtab is not None and region in _dtab.index and rel in _dtab.columns:
            out["DCOW"] = _dz * float(_dtab.at[region, rel])
        # the bull and heifer splits and the calves' the same way, every split of the animal (key "BULF",
        # "HFRS:rep", "CALV:male", ...)
        _ctab = (self.data.get("cattle_intensity") or {}).get(region)
        for _k, _z in (getattr(supply_result, "cattle_shift", None) or {}).items():
            _a = _k.split(":")[0]
            if _z and _ctab and _k in _ctab and rel in _ctab[_k].index:
                out[_a] = float(out.get(_a, 0.0)) + float(_z) * float(_ctab[_k][rel])
        return {a: v for a, v in out.items() if v}
    def _member_ch4man_delta(self, region, supply_result) -> float:
        r"""The CAPRI cattle activities' own manure CH4 against the model animal's per head (kt CO2-eq; with
        supply.cattle_member_terms): each member's herd x_m = s_m X + sum_k E_mk z_k (premium_response.model_splits,
        the solution's shifts) at the animal's CH4MAN per head times the member's own per stall-year
        (chain_ration_members_2030.csv's ghg_CH4MAN, normalised to the base member shares as the rations,
        feed/ration.py member_rations), less the animal's per head on X: sum_k z_k sum_m E_mk CH4MAN rel'_m.

        CAPRI's GAMS (supply/supply_model.gms l. 3111-3117):

            GWPCH4MAN_(RUNR)  ..
        *
                v_CO2EquEmis(RUNR,"CH4MAN") =E=
        *
                     SUM( (R_RAGG(RUNR,MSACT),MAACT,A) $ p_technFact(RUNR,MAACT,"LEVL",A),
                        v_actLevl(RUNR,MAACT,A)
                        * EMISCALC(RUNR,MAACT,A,"CH4MAN","Y")

        each CAPRI activity at its own level and emission per head (then x 0.001 and the mitigation options' factors,
        l. 3118-3126, as the model animal's). Departures from CAPRI: the members' emission per stall-year from the ported feed chain's
        2030 start relative to the animal's (the model's per head coefficient is the animal's); 0 without the profile
        (an animal with fewer than two members in the profile, or the setting off)."""
        from capri_mod.settings import current as _settings
        prof = self.data.get("ration_members") if hasattr(self, "data") else None
        if not prof or supply_result is None or not bool(_settings().get("supply.cattle_member_terms")):
            return 0.0
        from capri_mod.policy.premium_response import model_splits, shifts
        from capri_mod.supply.equations.supply_model import methane as _ch4m
        z = shifts(supply_result)
        if not any(z.values()):
            return 0.0
        out = 0.0
        for a, split in model_splits(self.data, region).items():
            mem = prof.get((region, a)) or {}
            if set(mem) != set(split):
                continue
            ef = self._ch4_per_head("man", region, a)
            den = sum(float(sh) * float(mem[m].get("ghg_CH4MAN", 1.0)) for m, (sh, _E) in split.items())
            if not ef or den <= 0:
                continue
            for m, (sh, E) in split.items():
                dz = sum(e * float(z.get(k, 0.0) or 0.0) for k, e in E.items())      # x_m - s_m X, 1000 stalls
                out += _ch4m.GWPCH4MAN_(dz * 1000.0, ef * float(mem[m].get("ghg_CH4MAN", 1.0)) / den) * GWP_CH4
        return out

    def __init__(self, data: dict):
        self.data = data
        # Mineral N per ha: CAPRI's regional NMIN (data["mineral_n_regional"], _base_mineral_rate). A national
        # table without builder (data["nutrients"], nutrient_coefs.csv) stood under it until 29 October 2026 and gave
        # fallow and set-aside 4.8 kg N/ha where CAPRI applies none (KNOWN_ISSUES K100). A removal x yield x efficiency
        # derivation (FertilizerModule) was removed on 23 October 2026 (PROXY_AUDIT S213, S214).




    #: model crop -> its CAPRI crops (pooled by level): the crosswalk's data and supply-model members
    #: (codes/model_activities.csv; GRAS's own row is dropped from the data wherever GRAE or GRAI is there)
    _CAPRI_CROP = CAPRI_MEMBERS
    _CROP_N = None


    #: CAPRI (eq. 5.10, fertiliser distribution): "crop residues can be re-distributed among crop
    #: groups for annual arable crops but not for grassland and permanent crops, where it stays
    #: with the crop that produced it"
    #: crops whose own residues cover their own need, CAPRI's permanent crop groups (supply/define_ngrp_sets.gms
    #: PERM_NGRP: GRAS, and PERM = OLIV, TABO, TAGR, TWIN, CITR, APPL); every other crop draws on the arable residue
    #: pool (fertDistCres_). Other fruit (VEGE in CAPRI) and nurseries (OAFC) were here until the port of CAPRI's inner fertiliser model.
    OWN_RESIDUE_CROPS = frozenset(c for c in CROPS if any(CAPRI_CACT_TO_NGRP.get(m) in CAPRI_PERM_NGRP
                                                          for m in CAPRI_MEMBERS[c]))   # CACT_TO_NGRP, PERM_NGRP


    _ENT_CACHE = None


    _FERT_SIDE = None


    #: anaerobic digestion on dairy cows' manure CH4: "fix" applies CAPRI's CH4 factor to DCOL/DCOH as to the other
    #: animals (the user's decision, 20 October 2026); "capri" reproduces CAPRI as coded, where ad_data_and_cali.gms
    #: l. 588 zeroes the NOC CH4MAN_3k factor the dairy macro needs, so dairy AD has no CH4 effect (docs/dev/AD_SPEC.md)
    ad_dairy_ch4 = setting("environment.ad_dairy_ch4")


    # ------------------------------------------------------------------------------------------------------------------
    # PHOSPHATE (P2O5) BALANCE: CAPRI's reports/calc_nbalance.gms with FNUT = PHOF (capri_mod/environmental/p_balance.py)
    # ------------------------------------------------------------------------------------------------------------------


    def compute_indicators(
        self,
        supply_result,  # SupplyResult
        land: Optional[pd.Series] = None,
    ) -> EnvironmentalIndicators:
        """
        Compute full set of environmental indicators for one region.

        Parameters
        ----------
        supply_result : SupplyResult from supply module
        land          : land availability series for the region
        """
        acts   = supply_result.activities
        region = supply_result.region_id
        # nitrate shares of this region's rations, BEFORE the GHG calculation uses them
        self.ev.nitrate_share_now = dict(getattr(supply_result, "nitrate_share", None) or {})
        # CAPRI's feed supplements (envind/line_nitr.gms; the port of CAPRI's feed options): enteric CH4 per head of the adopting share
        # x (1 + ch4ent_rel) - linseed -25%, nitrate -15%; both on the same animals (AComLN) multiply, the
        # overlap taken as large as the shares allow (CAPRI's maximum run puts all its linseed on nitrate
        # cows; without an emission price the split is not determined: REGISTERED)
        _supp, _smem = {}, {}
        _lvs = getattr(supply_result, "activities", None)
        _gtab_s = (self.data.get("genetics_effects") or {}).get(region) if hasattr(self, "data") else None
        if _gtab_s and _lvs is not None:
            _sh = {}
            for (_ga, _go), _gz in (getattr(supply_result, "genetics_shift", None) or {}).items():
                _e = _gtab_s.get((_ga, _go))
                _h = float(_lvs.get(_ga, 0.0) or 0.0)
                if _e is None or _h <= 0 or not _gz or "ch4ent_rel" not in _e.index or not pd.notna(_e["ch4ent_rel"]):
                    continue
                _sh.setdefault(_ga, {})[_go] = (min(1.0, max(0.0, float(_gz) / _h)), float(_e["ch4ent_rel"]))
            for _ga, _l in _sh.items():
                _supp[_ga] = max(0.0, _supp_ch4_factor(_l))
            # the feed supplements per CAPRI activity (supply.supplements_per_member, register DEP-53): each member's own
            # factor on its own shares and CH4 changes, the animal's other options on z / X (the regional NLP's
            # CH4ENT_rows per feeding unit); "_other" for a member without supplements
            _mo = {}
            for (_ga, _go, _gm), _d in (getattr(supply_result, "supp_member_shares", None) or {}).items():
                if float(_d["ch4"]) == 0.0:     # (the low-N feed and genet_eff per member: no enteric CH4 factor)
                    continue
                _mo.setdefault(_ga, {}).setdefault(_gm, {})[_go] = (float(_d["share"]), float(_d["ch4"]))
            for _ga, _mm in _mo.items():
                _so = {o_ for l_ in _mm.values() for o_ in l_}
                _oth = {o_: v_ for o_, v_ in (_sh.get(_ga) or {}).items() if o_ not in _so}
                _smem[_ga] = {m_: max(0.0, _supp_ch4_factor(dict(_oth, **l_))) for m_, l_ in _mm.items()}
                _smem[_ga]["_other"] = max(0.0, _supp_ch4_factor(_oth))
        if not hasattr(self.ev, "supp_ch4"):
            self.ev.supp_ch4 = {}
        self.ev.supp_ch4[region] = _supp
        # the members' feed dry matter (t; their feed in t x the feed's dry matter share of the animal's ration)
        _mdm = {}
        _fdm_, _ft_ = getattr(supply_result, "feed_dm", None) or {}, getattr(supply_result, "feed_t", None) or {}
        for (_a, _m, _f), _t in (getattr(supply_result, "member_feed_t", None) or {}).items():
            _tt = float((_ft_.get(_a) or {}).get(_f, 0.0) or 0.0)
            if _a in _smem and _tt > 0:
                _mdm.setdefault(_a, {}).setdefault(_m, {})[_f] = float(_t) * float(_fdm_[_a][_f]) / _tt
        if getattr(self.ev, "supp_ch4_members", None) is None:
            self.ev.supp_ch4_members = {}
        self.ev.supp_ch4_members[region] = {a_: d_ for a_, d_ in _smem.items() if a_ in _mdm}
        self.ev.member_feed_dm_now = _mdm
        # feed dry matter per animal (feeding inside the supply model), and the region
        self.ev.feed_dm_now = dict(getattr(supply_result, "feed_dm", None) or {})
        self.ev.region_now = region

        yields = self.data["yields"].loc[region] if region in self.data["yields"].index \
                 else pd.Series(dtype=float)
        # Crop uptake must use the yields of THIS solution, not the base year's:
        # under a scenario, lower fertiliser, pesticide and organic yields lower
        # uptake too. With base yields the accounts counted the fertiliser cut
        # but not the lost uptake, so the reported nitrogen surplus fell far more
        # than it did (Farm-to-Fork: -47.5% against the constraint's own cut).
        # Realised yield = the crop's own product (SUPBAL_'s output, SupplyResult.production ACT.ACT) / area, wherever
        # both are positive.
        try:
            go = getattr(supply_result, "production", None)
            ac = getattr(supply_result, "activities", None)
            if go is not None and ac is not None:
                realised = {c: float(go[f"{c}.{c}"]) / float(ac[c]) for c in CROPS
                            if f"{c}.{c}" in go and c in ac.index
                            and float(ac[c]) > 1e-9 and float(go[f"{c}.{c}"]) > 0}
                if realised:
                    yields = yields.copy()
                    for c, v in realised.items():
                        yields[c] = v
        except Exception:
            pass

        if land is None:
            land = self.data["land"].loc[region] if region in self.data["land"].index \
                   else pd.Series(dtype=float)

        # GHG
        mint = dict(getattr(supply_result, "n_intensity", {}) or {})
        ghg = self.compute_ghg(acts, region)

        # CAPRI's in-solve yield factors (the technology mix, the pesticide module's v_yldPestFac: SupplyResult.
        # insolve_yield, {crop: {"tf", "ned"}}) multiply the crops' removal, residues, fixation and need as CAPRI's rows do
        # (e_EXPPRD, e_CRESID, e_BIOFIX, NUTNED_ x (1 + tf), x (1 + (v_yldPestFac - 1))); fertned's rule on the yields
        # (need_yield_factor) is for the data's yields, the realised yield over those factors. Until 27 November 2026
        # the realised yield went through fertned's rule whole, the in-solve factors with it.
        _isf = dict(getattr(supply_result, "insolve_yield", None) or {}) if supply_result is not None else {}
        yields_n = yields
        if _isf and hasattr(yields, "copy"):
            yields_n = yields.copy()
            for c, f_ in _isf.items():
                if c in yields_n.index and 1.0 + float(f_["tf"]) > 0:
                    yields_n[c] = float(yields_n[c]) / (1.0 + float(f_["tf"]))
        _tfx = {c: (float(f_["tf"]), float(f_["ned"])) for c, f_ in _isf.items()} or None
        # Nitrogen (the straw part of crop need follows the yields before the price response: need_yield_factor)
        _pf = (getattr(supply_result, "yield_price_factor", None) or {}) if supply_result is not None else {}
        _ysc = {c: float(yields_n.get(c)) / f for c, f in _pf.items()
                if f > 0 and hasattr(yields_n, "get") and yields_n.get(c) is not None} or None
        nb = self.compute_nitrogen_balance(acts, yields_n, region, mint, yields_scen=_ysc, techn_fact=_tfx)
        _nb_raw = dict(nb)
        # the idled histosols keep their deposition (CAPRI's iHisCr, iHisGr: MANN = AtmDep, in e_ATMOSD / e_CRESID and in
        # the residue pool fertDistCres_; K184), as the supply model's histosol columns do
        _idl = sum(float(v or 0.0) for v in (getattr(supply_result, "histosol_fallow", None) or {}).values()) \
            if supply_result is not None else 0.0
        _dtab = self.data.get("n_deposition_regional") if hasattr(self, "data") else None
        if _idl > 0 and _dtab is not None and region in getattr(_dtab, "index", []):
            from capri_mod.supply.equations.supply_model.n_surplus import SURTOT_idlHis, e_ATMOSD
            from capri_mod.supply.equations.supply_model.nutrients import fertDistCres_idlHis
            _dha = float(_dtab.at[region, "deposition_kg_n_per_ha"])
            nb["n_deposition"] = float(nb["n_deposition"]) + e_ATMOSD(_idl, _dha)
            nb["n_surplus"] = float(nb["n_surplus"]) + SURTOT_idlHis(_idl, _dha)
            _nb_raw["n_residue_pool"] = float(_nb_raw.get("n_residue_pool", 0.0) or 0.0) + fertDistCres_idlHis(_idl, _dha)
        if _idl > 0:
            # CAPRI's liming CO2 on every crop activity with a level, the idled histosols IHISCR and IHISGR among them
            # (GWPCO2LIM_ over MCACT; their EMISCALC(CO2LIM) the region's per ha value, K189)
            from capri_mod.supply.equations.supply_model.gwp import GWPCO2LIM_
            ghg["CO2_LIME"] = float(ghg.get("CO2_LIME", 0.0)) + GWPCO2LIM_(_idl, self._co2_coefs(region)[0])
        # MANURE MARKET (when on): the region's endogenous manure trade and its
        # allocated mineral N (fertiliser allocation) replace the fixed-rule
        # values, so the reported balance is the one the regional model met.
        _mt = getattr(supply_result, "manure_trade", None)
        _ma = getattr(supply_result, "mineral_n_alloc", None)
        if _mt and (abs(_mt[0]) > 0 or abs(_mt[1]) > 0):
            # traded manure, with the balance's own linear substitution:
            # organic +-1, mineral -+a, surplus +-(1 - a) per t (net imports)
            _d = float(_mt[1]) - float(_mt[0])
            _a = float(getattr(supply_result, "manure_availability", 0.0) or 0.0)   # substitution factor used (0 at the floor)
            nb["n_organic_input"] = float(nb["n_organic_input"]) + _d
            nb["n_mineral_input"] = float(nb["n_mineral_input"]) - _a * _d
            nb["n_surplus"] = float(nb["n_surplus"]) + (1.0 - _a) * _d
        # CAPRI's MTRADE: the manure N market's plan where the run has it (reports/calc_nbalance.gms l. 175), else the trade
        _mp = getattr(supply_result, "manure_trade_plan", None) or _mt
        if _mp:
            nb["n_manure_net_export"] = float(nb.get("n_manure_net_export", 0.0)) - (float(_mp[1]) - float(_mp[0]))
        # (CAPRI's grassland split was a column z here until 7 November 2026: GRAE and GRAI are activities since)
        # CAPRI's dairy split: z cows at DCOL instead of DCOH excrete
        # (MANN_DCOL - MANN_DCOH) / MANN_DCOW of a cow's manure N more each - the supply model's
        # manure rows use the same factor. Accounted as k = z x that factor manure-equivalent cows:
        # the balance and manure N2O with and without them (enteric CH4 already follows the cows'
        # feed; manure CH4 per head is left unchanged: REGISTERED)
        _kk = self._split_manure_heads(region, supply_result, "dmann_rel")
        # cattle genomics (breeding.gms): g animals adopting excrete d_mann_rel more (genet_yld) or less
        # (genet_eff) manure N each; enteric CH4 follows the animals' feed as for the splits
        _gtab = (self.data.get("genetics_effects") or {}).get(region) if hasattr(self, "data") else None
        for (_ga, _go), _gz in (getattr(supply_result, "genetics_shift", None) or {}).items():
            if _gz and _gtab and (_ga, _go) in _gtab:
                _kk[_ga] = float(_kk.get(_ga, 0.0)) + float(_gz) * float(_gtab[(_ga, _go)]["d_mann_rel"])
        _acts_k = None
        if _kk:
            _acts_k = dict(acts) if isinstance(acts, dict) else acts.copy()
            for _a, _v in _kk.items():
                _acts_k[_a] = float(_acts_k.get(_a, 0.0)) + _v
            _nb_k = self.compute_nitrogen_balance(_acts_k, yields_n, region, mint, yields_scen=_ysc, techn_fact=_tfx)
            _nb_0 = self.compute_nitrogen_balance(acts, yields_n, region, mint, yields_scen=_ysc, techn_fact=_tfx)
            for _k in ("n_organic_input", "n_mineral_input", "n_mineral_plain", "n_surplus", "n_manure_applied",
                       "n_manure_excretion", "n_manure_net_export"):
                if _k in nb and _k in _nb_k:
                    nb[_k] = float(nb[_k]) + float(_nb_k[_k]) - float(_nb_0[_k])
            _g_k = self.compute_ghg(_acts_k, region)
            if "N2O_MAN" in ghg:
                ghg["N2O_MAN"] += float(_g_k.get("N2O_MAN", 0.0)) - float(ghg["N2O_MAN"])
        # the CAPRI cattle activities' own manure CH4 (supply.cattle_member_terms; the members' composition)
        _dcm = self._member_ch4man_delta(region, supply_result)
        if _dcm:
            ghg["CH4_MAN"] = float(ghg.get("CH4_MAN", 0.0)) + _dcm
        _rel = getattr(supply_result, "animal_n_relief", None) or {}
        self.ev.nh3_saved_last = 0.0                  # per region: never carried over
        self.ev.n_kept_last = 0.0
        self.ev.nitrate_share_now = dict(getattr(supply_result, "nitrate_share", None) or {})
        self.ev.nitrate_nh3_extra = 0.0
        _nx = getattr(supply_result, "nitrate_n_extra", None) or {}
        if _nx:
            # nitrate N excreted: manure like any other (organic +, mineral - sub, surplus + (1 - sub))
            _lv2 = getattr(supply_result, "activities", None)
            if _lv2 is None:
                _lv2 = {}
            _sb = float(getattr(supply_result, "n_substitution", 0.0) or 0.0)
            _dx = sum(float(v) * float(_lv2.get(a, 0.0)) for a, v in _nx.items())
            nb["n_organic_input"] = float(nb["n_organic_input"]) + _dx
            nb["n_manure_excretion"] = float(nb.get("n_manure_excretion", 0.0)) + _dx
            nb["n_mineral_input"] = float(nb["n_mineral_input"]) - _sb * _dx
            nb["n_surplus"] = float(nb["n_surplus"]) + (1.0 - _sb) * _dx
            _fs = (self._nh3_factors().get(region) or {}).get("manure_share", {}) if region else {}
            self.ev.nitrate_nh3_extra = sum(float(v) * float(_lv2.get(a, 0.0)) * float(_fs.get(a, 0.0)) for a, v in _nx.items())
        if _rel:
            _lv = getattr(supply_result, "activities", None)
            if _lv is None:
                _lv = {}
            _d = sum(float(v) * float(_lv.get(a, 0.0)) for a, v in _rel.items())
            nb["n_mineral_input"] = float(nb["n_mineral_input"]) - _d
            nb["n_surplus"] = float(nb["n_surplus"]) - _d
            self.ev.nh3_saved_last = sum(float(v) * float(_lv.get(a, 0.0))
                                       for a, v in (getattr(supply_result, "animal_nh3_saved", None) or {}).items())
            # N kept in the manure: every loss CAPRI's cascade has (GasRunTot), the NH3 above being part of it
            _kp = getattr(supply_result, "animal_n_kept", None)
            self.ev.n_kept_last = (sum(float(v) * float(_lv.get(a, 0.0)) for a, v in _kp.items()) if _kp
                                 else self.ev.nh3_saved_last)
        if _ma is not None:
            _d = float(_ma) - float(nb["n_mineral_input"])
            nb["n_mineral_input"] = float(_ma)
            nb["n_surplus"] = float(nb["n_surplus"]) + _d
        # CAPRI's catch crops (the share the NLP form chose, or the Farm-to-Fork requirement: supply result's
        # cover_crops): their N (BioFix x area) is an input of the balance and supplies crop need; with mineral N
        # allocated in the supply model it is already net of it, else it replaces mineral N here. The NLP form
        # reports the BioFix N its rows count (biofix_n: none in CAPRI's reference form, K188; on the whole area,
        # e_BIOFIX l. 1442, K204); the requirement's form the N of the area above the base share
        _cv = getattr(supply_result, "cover_crops", None) or {}
        if "biofix_n" in _cv:
            _cn = float(_cv.get("biofix_n", 0.0) or 0.0)
        else:
            _cn = float(_cv.get("delta", 0.0) or 0.0) * float(_cv.get("biofix", 0.0) or 0.0) * 1000.0
        nb["n_fixation_catch_crops"] = _cn
        # CAPRI's legume share in temporary grassland (envind/leg_share.gms): OFAR's fixation x othImpact x v more
        # (e_BIOFIX, supply_model.gms l. 1456-1457), an input of the balance; its N need is the regional model's (the
        # mineral N allocated there is net of it)
        _lv_, _lo_ = self.legsh_effect(region, supply_result) if supply_result is not None else (0.0, 0.0)
        if _lv_ > 0 and _lo_ > 0 and float(acts.get("OFAR", 0.0) or 0.0) > 0:
            from capri_mod.supply.equations.supply_model.n_surplus import e_BIOFIX_legSh
            _fx = float(self.unit_nitrogen_balance("OFAR", yields_n, region, mint, yields_scen=_ysc,
                                                   techn_fact=(_tfx or {}).get("OFAR")).get("n_fixation", 0.0)
                        or 0.0) * float(acts.get("OFAR", 0.0))
            _cn = _cn + e_BIOFIX_legSh(_fx, _lo_, _lv_)
        if _cn != 0:
            nb["n_fixation"] = float(nb["n_fixation"]) + _cn
            nb["n_surplus"] = float(nb["n_surplus"]) + _cn
            if _ma is None:
                _r = min(_cn, max(0.0, float(nb["n_mineral_input"])))
                nb["n_mineral_input"] = float(nb["n_mineral_input"]) - _r
                nb["n_surplus"] = float(nb["n_surplus"]) - _r
        # CAPRI's inner fertiliser distribution model (star 3.0 default useInnerFertDistModel): the region's
        # mineral N, manure N applied and arable residue pool distributed over CAPRI's crop groups, with the
        # mineral fertiliser reduction's regulations when the scenario has them (reporting; the regional totals
        # are the balance's own)
        try:
            _fdm = getattr(supply_result, "fert_dist_model", None)
            if _fdm:
                # the allocation the regional model solved (CAPRI reports v_fertDist of its supply model): the inner
                # model at the model's own totals, or the coupled NLP where it had no solution there
                # the caps the NLP solved with (K182: not the cap spec's group_caps, which come from another
                # allocation, the inner model at the accounts' base totals)
                _gc = _fdm.get("mine_caps") or {}
                self.ev.fert_dist_now = [
                    dict(region=region, capri_region=_fdm.get("capri_region"), ngrp=g, area_kha=float(A),
                         mine_kg_ha=float(_fdm["flows"].get((g, "MINE"), 0.0)) / A if A > 0 else 0.0,
                         excr_kg_ha=float(_fdm["flows"].get((g, "EXCR"), 0.0)) / A if A > 0 else 0.0,
                         cres_kg_ha=float(_fdm["flows"].get((g, "CRES"), 0.0)) / A if A > 0 else 0.0,
                         mine_cap_kg_ha=float(_gc.get(g, float("nan"))) if _gc else float("nan"),
                         cap_scale=1.0, converged=True)
                    for g, A in _fdm["area"].items()]
            else:
                self.ev.fert_dist_now = self.fert_distribution(region, acts, yields, nb, _nb_raw,
                                                             getattr(supply_result, "mineral_cap", None),
                                                             getattr(supply_result, "fert_dist_mode_crops", None),
                                                             getattr(supply_result, "fert_dist_priors", None),
                                                             yields_scen=_ysc)
        except Exception as _exc:
            import warnings as _w
            _w.warn(f"inner fertiliser distribution failed for {region}: {_exc!r}")
            self.ev.fert_dist_now = None
        # soil N2O from MINERAL fertiliser (CAPRI N2OSYN; JRC121368's "N2O mineral fertiliser"): the
        # balance's own mineral N (after substitution, yield effects, technologies, catch crops) x
        # (direct + volatilised share x indirect factor). It used to be crops' N coefficients (16.6 Mt N
        # in the EU, mineral and organic) rescaled by the mineral ratio, so manure-borne soil N2O moved
        # with mineral N; manure N2O is N2O_MAN. Crop residues are their own source (CAPRI N2OCRO).
        # The factors are CAPRI's (gases.gms (7) N2OSYN = NMIN x emiLoss(NETF, N2O) and the mineral part of (9) N2OAMM =
        # NMIN x (emiLoss(NETF, NH3) + emiLoss(NETF, NOx)) x EF4), from the region's MITERRA loss fractions (K74, the supply audit's finding S12 of ARCHITECTURE_REFACTOR.md section 5.2,
        # 27 October 2026; before, IPCC's EF1 + 10% x EF4 everywhere); IPCC's where CAPRI's fractions are missing
        from capri_mod.supply.equations.supply_model import n2o as _n2o   # CAPRI's N2O block
        _dn = self._mineral_n2o_n(region)
        if "N2O_SOIL" in ghg:
            ghg["N2O_SOIL"] = _n2o.GWPN2OSYN_(max(0.0, float(nb.get("n_mineral_input", 0.0))) / 1000.0,
                                              _dn[0], _dn[1], GWP_N2O)
        # (x the member state's residues returned to the soil, CAPRI's 1 - N2OREGIO's burned, fuel and feed shares)
        ghg["N2O_CRO"] = _n2o.GWPN2OCRO_(max(0.0, float(nb.get("n_crop_residues", 0.0) or 0.0)) / 1000.0,
                                         EF_SOIL_N2O_DIRECT, GWP_N2O, self._residue_regio(region))
        # CAPRI's N2O of the crops' biological fixation as its accounts report it (envind/gases.gms l. 600-616,
        # EMISCALC N2OFIX; the supply model's GWPN2OFIX_ l. 3743-3761 the same on DATA(crop, NITF)): out of the N2O
        # total GN2O (GWPN2O_ l. 3920-3941), so neither in GGWP nor in the emission tax's base; the accounts' crop
        # fixation on the report's basis (n_fixation_n2o_basis: the reported NITF, the catch crops' and the legume
        # share's out, as gases.gms) x CAPRI's v_cropNutNeedMultFact(NITF) of the region
        from capri_mod.supply.regional_supply.tables import overfert_factor as _ovf
        _mf = float(_ovf(region)) if region else 1.0         # every unit has one (an error otherwise, K74)
        ghg_fix_n2o = _n2o.GWPN2OFIX_(max(0.0, float(nb.get("n_fixation_n2o_basis", 0.0) or 0.0)) / 1000.0, _mf,
                                      EF_SOIL_N2O_DIRECT, GWP_N2O)
        # CO2 from urea on the same mineral N (CAPRI gases.gms (17): NMIN x urea share x 44/28)
        from capri_mod.supply.equations.supply_model.gwp import GWPCO2UREA_, GWPTOT_
        ghg["CO2_UREA"] = GWPCO2UREA_(max(0.0, float(nb.get("n_mineral_input", 0.0))) / 1000.0,
                                      self._co2_coefs(region)[1])
        # with the urea substitution, CAPRI's NMIN x max(urea share - v, 0) x 44/28 (gases.gms l. 833-835:
        # environmental/equations/gases.py EMISCALC_CO2UREA): the urea share less the share switched, over the urea
        # share (both LitRev's p_fracUseFert since 29 October 2026, K93)
        _uv = self.urea_effect(region, supply_result)[0] if region else 0.0
        if _uv > 0 and ghg.get("CO2_UREA"):
            _fu = self.urea_effect(region, supply_result, frac=True)
            if _fu and _fu > 0:
                ghg["CO2_UREA"] = EMISCALC_CO2UREA(ghg["CO2_UREA"], _fu, _uv)

        # CAPRI's N2O from drained organic soils (gases.gms N2OHIS, agriculture): per ha of the land-use
        # class, its organic-soil share x the climate-weighted IPCC 2013 factor (tools/build/build_histosol.py),
        # on the area in use; the fallowed histosol area emits nothing (QEmitt = 0 in the Green Deal runs)
        _ht = self.data.get("histosol") if hasattr(self, "data") else None
        if _ht is not None and region in _ht.index:
            _h = _ht.loc[region]
            _fa = getattr(supply_result, "histosol_fallow", None) or {}
            _gr = _CROPS_ON_LAND["GRAS"]     # GRAE, GRAI (GRAS until 7 November 2026)
            _crop_area = sum(float(acts.get(c, 0.0) or 0.0) for c in CROPS if c not in _gr)
            _n2o_t = _n2o.GWPN2OHIS_(_crop_area, float(_h.get("n2o_t_ha_crop", 0.0) or 0.0),
                                     sum(float(acts.get(g, 0.0) or 0.0) for g in _gr),
                                     float(_h.get("n2o_t_ha_grass", 0.0) or 0.0))
            for _c in ("crop", "grass"):
                _f = float(_fa.get(_c, 0.0) or 0.0)
                if _f > 0:
                    _n2o_t -= _n2o.GWPN2OHIS_idle(_f, float(_h.get(f"ef_n2o_{_c}", 0.0) or 0.0))
            ghg["N2O_HIS"] = max(0.0, _n2o_t) * GWP_N2O      # 1000 ha x t N2O/ha = kt N2O -> kt CO2-eq
        # crop-residue N2O of the catch crops' BioFix N counted above (CAPRI gases.gms N2OCRO: BioFix x area x EF1)
        if _cn != 0:
            ghg["N2O_CRO"] = ghg.get("N2O_CRO", 0.0) + _n2o.GWPN2OCRO_(_cn / 1e3, EF_SOIL_N2O_DIRECT, GWP_N2O)   # t N -> kt
        # CAPRI's technology effects on manure N2O (v_emiLoss in gases.gms; manure_n2o_tech.csv):
        # per animal, housing/storage N2O x (1 - sum_t s_t r_hou_t) / (1 - sum_t s0_t r_hou_t) and
        # application N2O likewise with r_app (low-emission spreading raises it), at the regional
        # model's option shares s against CAPRI's initial shares s0; inhibitors on manure cut
        # application N2O by their share x CAPRI's literature effect (N2OAPP; NMAN left out: REGISTERED); fertiliser
        # timing on manure is counted in the cascade form alone (environment.manure_n_form "cascade", the default)
        _ms = getattr(supply_result, "manure_tech_shares", None) or {}
        _n2o_tech = 0.0
        _casc = str(_settings().get("environment.manure_n_form")) == "cascade" and bool(region)
        if _ms and region and not _casc:
            _eff, _s0 = self._manure_n2o_tech(region)
            _sni = float((getattr(supply_result, "fert_tech_shares", None) or {}).get("NITR_INH_MAN", 0.0) or 0.0)
            _lit = 0.0
            if _sni > 0:
                from capri_mod.supply.supply_module import fert_side_value as _fsv
                _lit = float(_fsv(region, "NITR_INH_MAN", "N2OAPP") or 0.0)
            _dm = 0.0
            for a_ in ANIMALS:
                _mf = self._manure_n2o_factor(region, a_)
                x_ = float(acts.get(a_, 0.0) or 0.0)
                if _mf is None or x_ <= 0:
                    continue
                e_ = _eff.get(a_, {})
                sh = {t: v for (aa, t), v in _ms.items() if aa == a_}
                b_ = _s0.get(a_, {})
                _full = self._manure_n2o_full(region, a_, sh, b_, self._winter_cover_now(region, supply_result))
                if _full is not None:
                    # CAPRI's cascade (HOUSN_, STORN_, APPLN_ with every option's effect on every gas): the N2O
                    # at the shares s against the base shares s0, per stage
                    fh, fa = _full[0], _full[1] * (1.0 - _sni * _lit)
                    kt_n = self._n_excretion(region, a_) * x_ * 1000.0 / 1e6
                    _dm += kt_n * (_mf[0] * (fh - 1.0) + _mf[1] * (fa - 1.0))
                    continue
                h1 = sum(sh.get(t, b_.get(t, 0.0)) * rr[0] for t, rr in e_.items())
                h0 = sum(b_.get(t, 0.0) * rr[0] for t, rr in e_.items())
                p1 = sum(sh.get(t, b_.get(t, 0.0)) * rr[1] for t, rr in e_.items())
                p0 = sum(b_.get(t, 0.0) * rr[1] for t, rr in e_.items())
                fh = (1.0 - h1) / (1.0 - h0) if h0 < 1.0 else 1.0
                fa = ((1.0 - p1) / (1.0 - p0) if p0 < 1.0 else 1.0) * (1.0 - _sni * _lit)
                # CAPRI's loss cascade (HOUSN_, APPLN_): the N2O factors apply to the N LEFT after
                # NH3 losses at the same stage, so NH3 kept by covers, housing or low-emission
                # spreading flows on and raises N2O downstream - JRC121368 Table 18: housing and
                # storage technologies +0.9 Mt CO2eq, application technologies +5.2 Mt
                ch, ca_ = self._manure_n2o_cascade(region, a_, sh, b_)
                fh *= ch
                fa *= ca_
                kt_n = self._n_excretion(region, a_) * x_ * 1000.0 / 1e6
                _dm += kt_n * (_mf[0] * (fh - 1.0) + _mf[1] * (fa - 1.0))
            ghg["N2O_MAN"] = ghg.get("N2O_MAN", 0.0) + _dm * M_N2O / M_N2O_N * GWP_N2O
            _n2o_tech = _dm * M_N2O / M_N2O_N * GWP_N2O
        # environment.manure_n_form "cascade": the manure N2O of every stage from CAPRI's loss cascade at the solution
        # (GWPN2OMAN_, GWPN2OAPP_, GWPN2OGRA_ on v_emiLoss), with the herds' manure-equivalent heads of the splits and
        # genetics; the housing runoff's indirect N2O as gases.gms l. 751-752, MANN x v_emiLoss(N, RunHous) x EF5 at the
        # cascade's shares (until 30 November 2026 f_lea, CAPRI's 2017 result: KNOWN_ISSUES K226); the options' effect
        # is the cascade at the shares against the cascade at CAPRI's initial shares
        _casc_sh = None
        _rows_n2o_n = _rows_vol_n = 0.0       # kt N2O-N, kt (NH3 + NOx)-N: the GWP rows' parts (capri_rows)
        _rows_lea_n = 0.0                     # kt N2O-N: the housing runoff's leaching part (GWPN2OLEA_'s term b)
        if _casc:
            _acts_c = _acts_k if _acts_k is not None else acts
            _casc_sh = self.manure_cascade_shares(region, _acts_c, supply_result)
            if _casc_sh is not None:
                _cs0 = self.manure_cascade_shares(region, _acts_c, supply_result, initial=True) or {}
                # (the options on applied manure, the inhibitor on manure and fertiliser timing on manure, are in the
                # cascade's APPLN_ at the solution, nox.py manure_option_terms; until 30 November 2026 the inhibitor's
                # N2OAPP literature effect was a factor on L(N2O, Appl) here)
                _n1 = _n0 = 0.0
                _ef5 = param("EF5_LEACHING_N2O")
                for a_ in ANIMALS:
                    x_ = float(_acts_c.get(a_, 0.0) or 0.0)
                    _mf = self._manure_n2o_factor(region, a_)
                    if x_ <= 0:
                        continue
                    kt_n = self._n_excretion(region, a_) * x_ * 1000.0 / 1e6
                    sh1, sh0 = _casc_sh.get(a_), _cs0.get(a_)
                    if sh1 is None:
                        # no cascade data for the animal: the reference's shares
                        _f = sum(_mf) if _mf is not None else 0.0
                        _n1 += kt_n * _f; _n0 += kt_n * _f
                        continue
                    for sh_, acc in ((sh1, 1), (sh0 if sh0 is not None else sh1, 0)):
                        st_ = kt_n * (sh_[("N2O", "Hous")] + sh_[("N2O", "Stor")] + sh_[("N2O", "Appl")]
                                      + sh_[("N2O", "Graz")])
                        f_lea = sh_[("N", "RunHous")] * _ef5          # gases.gms l. 751-752 (t N2O-N per t N)
                        v_ = st_ + kt_n * f_lea
                        if acc:
                            _n1 += v_
                            # (on the manure-equivalent heads of the splits and genetics, as the NLP's rows)
                            _rows_n2o_n += st_
                            _rows_lea_n += kt_n * f_lea
                        else:
                            _n0 += v_
                ghg["N2O_MAN"] = _n1 * M_N2O / M_N2O_N * GWP_N2O
                _n2o_tech = (_n1 - _n0) * M_N2O / M_N2O_N * GWP_N2O
        # CAPRI's anaerobic digestion on manure CH4 (supply_model.gms GWPCH4MAN_, MC_GHG_Miti_Factor): per sub-activity
        # 1 - v (1 - QE_AD / QE_NOC), v = s / (L (1 - G)), at the shares s against the base shares (both manure N forms)
        if _ms and region:
            _s0 = self._manure_n2o_tech(region)[1]
            from capri_mod.supply.equations.supply_model.methane import GWPCH4MAN_miti
            _dch4 = 0.0
            _msx = self._option_shares(supply_result)     # with each sub-activity's share and manure weight (nox.py)
            for a_ in ANIMALS:
                x_ = float(acts.get(a_, 0.0) or 0.0)
                f_ = self._ad_ch4_factor(region, a_, _msx, _s0.get(a_, {}))
                if f_ is None or x_ <= 0:
                    continue
                _dch4 += GWPCH4MAN_miti(x_, self._ch4_per_head("man", region, a_), GWP_CH4, f_)
            if _dch4:
                ghg["CH4_MAN"] = ghg.get("CH4_MAN", 0.0) + _dch4
        # CAPRI's emission side effects of nitrification inhibitors on mineral N
        # (p_litRevFertTechs, envind/ghgMiti.gms l. 552-555): per kg of N under the option the
        # emission factor is (1 - lit) x (1 + NMIN) times NOC's, NMIN being the option's N saving,
        # already in the mineral input. Weight: the option's share of mineral N (area share s,
        # N per ha lowered by 1 + NMIN). Direct soil N2O takes the N2O factor; the volatilisation
        # path of indirect N2O and mineral NH3 take the NH3 factor.
        f_side = self.fert_side_factors(region, getattr(supply_result, "fert_tech_shares", None),
                                        getattr(supply_result, "fert_nmin", None))
        if f_side and "N2O_SOIL" in ghg:
            _dir = _dn[0] / (_dn[0] + _dn[1]) if (_dn[0] + _dn[1]) > 0 else 1.0
            _old = ghg["N2O_SOIL"]
            ghg["N2O_SOIL"] = _old * (_dir * f_side["N2OSYN"] + (1.0 - _dir) * f_side["NH3SYN"])
        # the tillage options on the direct N2O of mineral N (GASTOTNETF_, supply_model.gms l. 3392-3393: - sum over
        # ConsTill and NoTill of othImpact N2OSYN x share; envind/tillage.gms l. 579-582), at their shares against the
        # base's term, as the regional model's loss cascade (supply.till_n2o_form; register DEP-52)
        _tl = self.till_effects(region, supply_result) if region else None
        if _tl is not None and "N2O_SOIL" in ghg and 1.0 - _tl["n2o"][0] > 0:
            _dir = _dn[0] / (_dn[0] + _dn[1]) if (_dn[0] + _dn[1]) > 0 else 1.0
            ghg["N2O_SOIL"] = ghg["N2O_SOIL"] * (
                _dir * (1.0 - _tl["n2o"][1]) / (1.0 - _tl["n2o"][0]) + (1.0 - _dir))
        # CAPRI's leaching of the soil surplus (LEACHN_) and the indirect N2O of leached and run-off N allocated to
        # crops (gases.gms N2OLEA; capri_mod/supply/n_leaching.py), on the manure-equivalent heads of the split and
        # genetics columns where there are any, as the balance and the manure N2O above (until 30 November 2026 on
        # the herds: DK's manure N basis 3.4% above the row's at EUR 50 with lowNFeed adopted)
        _lea = self.leaching(region, _acts_k if _acts_k is not None else acts, nb, supply_result)
        if _lea is not None:
            ghg["N2O_LEA"] = _n2o.GWPN2OLEA_co2(_lea["n2o_n"], GWP_N2O)       # t N2O-N -> kt CO2-eq
        # total after every adjustment of soil N2O (it was summed before the mineral-input
        # rescaling above, so GHG total missed the substitution and yield effects on soil N2O)
        ghg_total = sum(ghg.values())

        # NOx (CAPRI's NOXMAN_, NOXAPP_, NOXGRA_, NOXTOT_; nox.py)
        # (with the cascade form on the manure-equivalent heads of the splits and genetics, as its N2O and NH3)
        _nox = self.compute_nox(region, _acts_k if (_casc_sh is not None and _acts_k is not None) else acts, nb,
                                supply_result) or {}

        # Biodiversity
        bio = self.compute_biodiversity_indicators(acts, land)

        # Ammonia
        nh3 = self.compute_ammonia(_acts_k if _acts_k is not None else acts, region,
                                   mineral_n_kt=float(nb.get("n_mineral_input", 0.0)) / 1000.0)
        if _casc_sh is not None:
            # environment.manure_n_form "cascade": the manure NH3 of every stage from CAPRI's loss cascade at the
            # solution (NH3MAN_ on v_emiLoss), the nitrate's extra manure N through the same shares; the options' NH3
            # kept is then in the shares (no ev.nh3_saved_last below); animals without cascade data at the reference's
            _fac3 = (self._nh3_factors().get(region) or {}).get("manure_share", {})
            _acts_c = _acts_k if _acts_k is not None else acts
            _nx = getattr(supply_result, "nitrate_n_extra", None) or {}
            _lv2 = getattr(supply_result, "activities", None)
            if _lv2 is None:
                _lv2 = {}
            man_n = 0.0
            for a_ in ANIMALS:
                x_ = float(_acts_c.get(a_, 0.0) or 0.0)
                sh_ = _casc_sh.get(a_)
                shr = (sum(sh_[("NH3", st)] for st in ("Hous", "Stor", "Appl", "Graz")) if sh_ is not None
                       else float(_fac3.get(a_, 0.0) or 0.0))
                if x_ > 0:
                    man_n += self._n_excretion(region, a_) * x_ * 1000.0 / 1e6 * shr
                    if sh_ is not None:
                        # (on the manure-equivalent heads, as the N2O's rows part above)
                        _rows_vol_n += (self._n_excretion(region, a_) * x_ * 1000.0 / 1e6
                                        * sum(sh_[(g_, st)] for g_ in ("NH3", "NOX")
                                              for st in ("Hous", "Stor", "Appl", "Graz")))
                if a_ in _nx:
                    man_n += float(_nx[a_]) * float(_lv2.get(a_, 0.0)) * shr / 1000.0      # t N -> kt N
            nh3 = dict(nh3)
            _d = man_n * M_NH3 / M_NH3_N - float(nh3.get("nh3_livestock", 0.0))
            nh3["nh3_livestock"] = man_n * M_NH3 / M_NH3_N
            nh3["nh3_total"] = float(nh3.get("nh3_total", 0.0)) + _d
        if f_side and nh3.get("nh3_soils"):
            nh3 = dict(nh3)
            _d = float(nh3["nh3_soils"]) * (f_side["NH3SYN"] - 1.0)
            nh3["nh3_soils"] = float(nh3["nh3_soils"]) + _d
            nh3["nh3_total"] = float(nh3["nh3_total"]) + _d
        # CAPRI's urea substitution on the NH3 of mineral N (GASTOTNETF_, supply_model.gms l. 3372-3377: x (1 - v x
        # othImpact NH3SYN); envind/ammo_tech.gms l. 2358-2361), its initial share 0
        _uv, _ue = self.urea_effect(region, supply_result) if region else (0.0, 0.0)
        if _uv > 0 and nh3.get("nh3_soils"):
            nh3 = dict(nh3)
            _d = -float(nh3["nh3_soils"]) * _uv * _ue
            nh3["nh3_soils"] = float(nh3["nh3_soils"]) + _d
            nh3["nh3_total"] = float(nh3["nh3_total"]) + _d
        # CAPRI's inhibitors on applied manure raise application NH3 (p_litRevFertTechs NH3APP,
        # supply model's _apply_manure_inhibitor): t NH3-N per activity unit -> kt NH3; in the cascade form the options
        # on applied manure are in the cascade's APPLN_ (nox.py manure_option_terms; since 30 November 2026)
        _ni = (getattr(supply_result, "manure_ni_nh3", None) or {}) if _casc_sh is None else {}
        if _ni:
            _lv3 = getattr(supply_result, "activities", None)
            if _lv3 is None:
                _lv3 = {}
            _d = sum(float(v) * float(_lv3.get(a, 0.0)) for a, v in _ni.items()) / 1000.0 * M_NH3 / M_NH3_N
            if _d:
                nh3 = dict(nh3)
                nh3["nh3_livestock"] = float(nh3["nh3_livestock"]) + _d
                nh3["nh3_total"] = float(nh3["nh3_total"]) + _d
        # CAPRI's ammonia technologies: N kept from volatilising (t N) -> kt NH3
        _sv = float(getattr(self.ev, "nh3_saved_last", 0.0) or 0.0) - float(getattr(self.ev, "nitrate_nh3_extra", 0.0) or 0.0)
        if _sv != 0 and _casc_sh is None:
            _d = _sv / 1000.0 * M_NH3 / M_NH3_N
            nh3 = dict(nh3)
            nh3["nh3_livestock"] = max(0.0, float(nh3["nh3_livestock"]) - _d)
            nh3["nh3_total"] = max(0.0, float(nh3["nh3_total"]) - _d)
        # indirect N2O from volatilised manure NH3 (CAPRI N2OAMM: NH3-N x EF4), after every NH3
        # adjustment; the GHG total is summed again with it
        if nh3.get("nh3_livestock"):
            ghg["N2O_IND"] = _n2o.GWPN2OAMM_(float(nh3["nh3_livestock"]), EF_SOIL_N2O_INDIRECT, GWP_N2O)
            if _casc_sh is not None:
                # the cascade form: GWPN2OAMM_'s manure term takes the NOx of every stage too, as CAPRI's
                ghg["N2O_IND"] += _n2o.GWPN2OAMM_N(float(_nox.get("nox_manure", 0.0)) + float(
                    _nox.get("nox_application", 0.0)) + float(_nox.get("nox_grazing", 0.0)), EF_SOIL_N2O_INDIRECT,
                    GWP_N2O)
            ghg_total = sum(ghg.values())

        # Land use, CAPRI's aggregates (sets.gms landUse_TO_landUseAgg): arable crops ARAC (paddy, fallow and set-aside,
        # every other arable crop including fodder on arable land, silage maize, tobacco and textile crops), permanent
        # crops FRUN (fruit, olives, nurseries, vineyards), grassland GRAS. Before October 2026 tobacco and the textile
        # crops counted as permanent crops, silage maize and other fodder as grassland, nurseries nowhere.
        # CAPRI's gross phosphate balance (P2O5); a failure leaves the P items empty, not the region
        try:
            pb = self.compute_phosphorus_balance(acts, yields, region, supply_result)
        except Exception as _exc:
            import warnings as _w
            _w.warn(f"phosphate balance failed for {region}: {_exc!r}")
            from capri_mod.environmental.p_balance import ITEMS as _PIT
            pb = {k: float("nan") for k in _PIT}
        _oc = getattr(supply_result, "organic_conv", None) or {}
        organic = sum(float(acts.get(c, 0.0) or 0.0) * (1.0 - float(v)) for c, v in _oc.items() if c in CROPS)

        PERM = _CROPS_ON_LAND["FRUN"]      # the crops on permanent-crop land (model_activity_classes.csv)
        perm   = sum(acts.get(c, 0.0) for c in PERM)
        grass  = sum(acts.get(g, 0.0) for g in _CROPS_ON_LAND["GRAS"])
        arable = sum(acts.get(c, 0.0) for c in CROPS if c not in PERM + _CROPS_ON_LAND["GRAS"])
        # the idled histosols stay in their land type, as in CAPRI's land balance (LandBalNoSlak_: the crops and the
        # idled area together are the land type; dataOut's GRAS includes IHISGR, ARAC IHISCR, UAAR both)
        _hf = getattr(supply_result, "histosol_fallow", None) or {}
        arable += float(_hf.get("crop", 0.0) or 0.0)
        grass += float(_hf.get("grass", 0.0) or 0.0)

        # the emissions per CAPRI activity (DEP-9's E4b, environmental/member_emissions.py), the results' item
        supply_result.activity_emissions = self.member_emissions(
            region, supply_result, acts, _acts_k if _acts_k is not None else acts, _casc_sh) or None
        from capri_mod.income.members_report import capri_activity_items      # E4d: CAPRI's per animal items
        supply_result.activity_capri = capri_activity_items(getattr(supply_result, "member_report", None),
                                                            supply_result.activity_emissions) or None
        return EnvironmentalIndicators(
            region=region,
            # GHG
            ghg_enteric=ghg["CH4_ENT"],
            ghg_manure_ch4=ghg["CH4_MAN"],
            ghg_rice_ch4=float(ghg.get("CH4_RIC", 0.0)),
            ghg_manure_n2o=ghg["N2O_MAN"],
            ghg_soil_n2o=ghg["N2O_SOIL"],
            ghg_histosol_n2o=float(ghg.get("N2O_HIS", 0.0)),
            ghg_manure_n2o_tech=float(_n2o_tech),
            ghg_residue_n2o=float(ghg.get("N2O_CRO", 0.0)),
            ghg_indirect_n2o=float(ghg.get("N2O_IND", 0.0)),
            ghg_rows_n2oman=float(_rows_n2o_n) * M_N2O / M_N2O_N * GWP_N2O,
            ghg_rows_n2oamm=_n2o.GWPN2OAMM_N(float(_rows_vol_n), EF_SOIL_N2O_INDIRECT, GWP_N2O),
            # GWPN2OLEA_'s part (capri_rows): the leaching N2O and the housing runoff's in N2O_MAN
            ghg_rows_n2olea=float(ghg.get("N2O_LEA", 0.0)) + float(_rows_lea_n) * M_N2O / M_N2O_N * GWP_N2O,
            ghg_leaching_n2o=float(ghg.get("N2O_LEA", 0.0)),
            ghg_fixation_n2o=float(ghg_fix_n2o),
            leach_share=float(_lea["share"]) if _lea is not None else 0.0,
            n_runoff_leached=float(_lea["n_runoff_leached"]) if _lea is not None else 0.0,
            ghg_liming=ghg["CO2_LIME"],
            ghg_urea=float(ghg.get("CO2_UREA", 0.0)),
            ghg_total=ghg_total,
            ghg_non_co2=ghg_total - float(ghg.get("CO2_LIME", 0.0)) - float(ghg.get("CO2_UREA", 0.0)),
            ghg_ggwp=GWPTOT_(ghg_total, float(ghg.get("CO2_UREA", 0.0))),
            # NOx
            nox_manure=float(_nox.get("nox_manure", 0.0)),
            nox_application=float(_nox.get("nox_application", 0.0)),
            nox_grazing=float(_nox.get("nox_grazing", 0.0)),
            nox_mineral=float(_nox.get("nox_mineral", 0.0)),
            nox_total=float(_nox.get("nox_total", 0.0)),
            # Nitrogen
            n_mineral_input=nb["n_mineral_input"],
            n_organic_input=nb["n_organic_input"],
            n_manure_excretion=float(nb.get("n_manure_excretion", 0.0) or 0.0),
            n_manure_net_export=float(nb.get("n_manure_net_export", 0.0) or 0.0),
            n_fixation=nb["n_fixation"],
            n_fixation_catch_crops=float(nb.get("n_fixation_catch_crops", 0.0) or 0.0),
            n_deposition=nb["n_deposition"],
            n_crop_uptake=nb["n_crop_uptake"],
            n_animal_products=nb["n_animal_products"],
            n_surplus=nb["n_surplus"],
            n_use_efficiency=nb["n_use_efficiency"],
            # Phosphate (t P2O5)
            p_input=pb["IMPORT"],
            p_uptake=pb["EXPPRD"],
            p_surplus=pb["SURTOT"],
            p_mineral_input=pb["MINFER"],
            p_manure_excretion=pb["EXCRET"],
            p_manure_net_export=pb["MTRADE"],
            p_crop_residues=pb["CRESID"],
            p_runoff=pb["RUNANI"],
            p_surplus_soil=pb["SURSOI"],
            # Ammonia
            nh3_livestock=nh3["nh3_livestock"],
            nh3_soils=nh3["nh3_soils"],
            nh3_total=nh3["nh3_total"],
            # Land
            uaa_total=arable + perm + grass,
            arable_land=arable,
            permanent_crops=perm,
            grassland=grass,
            organic_area=organic,
            # Biodiversity
            shannon_crop_diversity=bio["shannon_crop_diversity"],
        )

    def run_all_regions(
        self,
        supply_results: Dict,  # {region: SupplyResult}
        verbose: bool = False,
    ) -> pd.DataFrame:
        """
        Compute environmental indicators for all regions.
        Returns DataFrame with one row per region.
        """
        rows = []
        fd = []
        for i, (region, result) in enumerate(supply_results.items()):
            if verbose and i % int(_settings().get("diagnostics.progress_every_regions")) == 0:
                print(f"  Environmental module: region {i+1}/{len(supply_results)}")
            try:
                self.ev.fert_dist_now = None
                ind = self.compute_indicators(result)
                rows.append(ind.to_series())
                fd.extend(self.ev.fert_dist_now or [])
            except Exception as _e:
                import warnings as _w
                _w.warn(f"environmental indicators failed for {region}: {_e!r} - region left out of the table")
                if verbose:
                    print(f"    Warning: {region} environmental calc failed: {_e}")

        # CAPRI's inner fertiliser distribution per region and crop group (CAPRIModel.run: results["fert_dist"])
        self.res.last_fert_dist = pd.DataFrame(fd)
        if not rows:
            return pd.DataFrame()

        df = pd.DataFrame(rows).set_index("region")
        return df


# the refactor's split into block mixins: the mixin modules' methods see this module's names (capri_mod/utils/mixins.py)
from capri_mod.utils.mixins import inject_names as _inject_names  # noqa: E402
_inject_names(globals(), ["capri_mod.environmental." + _m for _m in ("ghg", "nitrogen", "ammonia", "nox",
                                                                     "phosphorus", "biodiversity", "member_emissions")])
