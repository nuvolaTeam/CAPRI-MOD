"""CAPRI's endogenous-technology settings: scenario configuration parameters shared by the reference and the
policy run.

In CAPRI a scenario file (pol_input/greendeal/greendeal_scenarios.gms) loads the reference technology file
(refScenMain = pol_input/greendeal/refpol_endotech_all_sup), which sets the technology parameters with
"$if not SETGLOBAL <name> $SETGLOBAL <name> <default>": a value given when the run is launched wins, otherwise
the file's default applies. Because the scenario file loads the reference file, the same values hold in the
reference run and in the policy run; a policy effect is always measured with one set of technologies.

The model follows that: a PolicyScenario carries ``endotech`` overrides, CapriModel.run applies the effective
settings to the scenario AND to the baseline it compares against (the baseline cache is keyed by them).

Settings (refpol_endotech_all_sup.gms):
  ghgTechMYld  accelerated catching up of milk yields (envind/breeding.gms genet_yld); star 3.0 default 0
               (option off). CAPRI's older ecampa reference files (refpol_endotech_set14_ini.gms) set 0.2, the
               value behind JRC121368 Table 17 (genomics on 15% of dairy cows).
  ghgTechFEff  lower energy need of beef cattle and sheep (genet_eff); default 0.1.
  ghgTechLowNFeed  low-nitrogen feeding (envind/low_n_feed.gms lowNFeed): rations cut toward the protein
               requirement; default 1 (option on), as in the JRC121368-era references (the port of CAPRI's feed options).
  fixGenetToIni  CAPRI's %fixGenet_eff_to_iniValues% (envind/breeding.gms l. 65-77): unless it is off, every
               breeding option (GENET_YLD, GENET_EFF, GENET_REP) has MaxShare 0.002, lowered to the max calibration
               run's level where smaller (l. 375-379); off, MaxShare 1. Only CAPRI's agora policy files set it off;
               the star 3.0 Green Deal and the ecampa (JRC121368-era) reference files leave it at its default, so 1
               in both (23 October 2026). JRC121368 Table 17's genomics shares (15% of dairy cows, 9% of other
               ruminants) are above that cap: they came from an earlier CAPRI version.
  ghgTechLineNitr  the feed supplements linseed, nitrate and 3-NOP (envind/line_nitr.gms LINE_Tot, Nitr_Tot, 3NOP_Tot): a switch
               (capmod.gms includes line_nitr.gms unless it is 0); default 1, also in the JRC121368-era references
               (pol_input/ecampa/refpol_endotech_set14_ini.gms) (the port of CAPRI's feed options).
  fallowInAllRmssup  histosol fallowing in every supply region, not only the EU's (envind/no_histosols.gms l. 22-26:
               rmssup_histo); a switch, 1 on. On in star 3.0's Green Deal reference (MitiInAllRmssup on,
               refpol_endotech_all_sup.gms l. 49-60) and in pol_input/ecampa/refpol_endotech_set14td*.gms; not set in
               refpol_endotech_set14_ini.gms. JRC121368 does not state it, so its settings take star 3.0's (1), as
               farm_to_fork_scenario does for everything the report does not state.
  winterCovInAllRmssup  the winter cover (catch crops) in every supply region (envind/cover_crops.gms l. 428-430:
               "we are not modelling mitigation technologies outside the EU" unless it is on); as fallowInAllRmssup, on in star 3.0's Green Deal reference
               (MitiInAllRmssup), 1 in both setting sets.
               With it on, the supply models outside the EU (Norway, the UK, the Western Balkans; Turkey has no
               histosols in CAPRI's data) have the fallowing option where CAPRI's calibration has it.
  ghgTechBuff  the buffer strips along water courses (envind/bufferStrips.gms; capmod.gms l. 1119 includes it at 1),
               with CAPRI's four width classes active (%ghgTechActiveBuff%); 0 in star 3.0's Green Deal group
               (refpol_endotech_all_sup.gms l. 180) and in the JRC121368-era references, 1 in the CAP after 2023
               reference (pol_input/cap_after_2023/refpol_endotech_all.gms l. 181, 225).
  ghgTechGraz, ghgTechBioChar  rotational grazing (envind/grassMiti.gms) and biochar (envind/biochar.gms), capmod.gms
               l. 1121 and 1117; 0 in every CAPRI scenario file (star 3.0), their costs CAPRI's place holders.
  ghgTechBiod  the landscape features for biodiversity (envind/landscape.gms), capmod.gms l. 1120; 0 in every CAPRI
               scenario file (star 3.0), their costs CAPRI's place holders.
"""
from __future__ import annotations

from capri_mod.projection.equations.breeding import (
    p_ghgMiti_costParLin_genet, p_ghgMiti_maxShare_genet, p_ghgMiti_othImpact_genet)
from typing import Dict, Mapping, Optional

import pandas as pd

#: CAPRI star 3.0 defaults (pol_input/greendeal/refpol_endotech_all_sup.gms)
STAR3_DEFAULTS: Dict[str, float] = {"ghgTechMYld": 0.0, "ghgTechFEff": 0.1, "ghgTechLowNFeed": 1.0,
                                    "ghgTechLineNitr": 1.0, "fixGenetToIni": 1.0, "fallowInAllRmssup": 1.0,
                                    "winterCovInAllRmssup": 1.0, "ghgTechAmmEndog": 0.0, "ghgTechBuff": 0.0,
                                    "ghgTechGraz": 0.0, "ghgTechBioChar": 0.0, "ghgTechBiod": 0.0}
#: the setting of CAPRI's JRC121368-era endotech references (pol_input/ecampa/refpol_endotech_set14_ini.gms)
JRC121368_ENDOTECH: Dict[str, float] = {"ghgTechMYld": 0.2, "ghgTechFEff": 0.1, "ghgTechLowNFeed": 1.0,
                                        "ghgTechLineNitr": 1.0, "fixGenetToIni": 1.0, "fallowInAllRmssup": 1.0,
                                        "winterCovInAllRmssup": 1.0, "ghgTechAmmEndog": 1.0, "ghgTechBuff": 0.0,
                                        "ghgTechGraz": 0.0, "ghgTechBioChar": 0.0, "ghgTechBiod": 0.0}

_SCALED = ("d_milk_rel", "d_ener_rel", "d_crpr_rel", "d_drmn_rel", "d_drmx_rel", "d_mann_rel")


def effective(*overrides: Optional[Mapping[str, float]]) -> Dict[str, float]:
    """The run's settings ([endotech] of capri_mod/settings: star 3.0's values by default), then each override in
    turn (launch-time settings win, as $if not SETGLOBAL)."""
    from capri_mod.settings import current as _settings
    out = {k: float(v) for k, v in _settings().section("endotech").items()}
    for o in overrides:
        for k, v in (o or {}).items():
            if k not in STAR3_DEFAULTS:
                raise KeyError(f"unknown endogenous-technology setting {k!r}; known: {sorted(STAR3_DEFAULTS)}")
            out[k] = float(v)
    return out


def key(settings: Mapping[str, float]) -> tuple:
    return tuple(sorted((k, float(v)) for k, v in settings.items()))


def scale_supplement_members(unit: Optional[dict], settings: Mapping[str, float]) -> Optional[dict]:
    """{region: {(animal, option): {member: Series per unit of tech_param}}} (the feed supplements per CAPRI activity,
    register DEP-53) -> at the settings, each member's row as scale_genetics scales an animal's (its option dropped
    where the parameter is 0)."""
    if unit is None:
        return None
    out = {}
    for r, opts in unit.items():
        d = {}
        for k, mem in opts.items():
            sm = scale_genetics({r: {(k, m_): e for m_, e in mem.items()}}, settings)
            if sm and r in sm:
                d[k] = {m_: e for (_, m_), e in sm[r].items()}
        if d:
            out[r] = d
    return out


def scale_genetics(unit: Optional[dict], settings: Mapping[str, float]) -> Optional[dict]:
    """{region: {(animal, option): Series per unit of tech_param}} -> effects at the settings: the d_* columns
    times the parameter, cost_eur_head = max(cost_floor, cost_per_unit x parameter) and cost_var = cost_per_unit x
    parameter (the members' max is taken on their own feed cost, supply/supplement_members.py). An option whose parameter
    is 0 is dropped (breeding.gms defines genet_yld only $ p_ghgTechMYld and genet_eff only $ p_ghgTechFEff); a
    parameter that is a switch (param_switch 1: ghgTechLineNitr) leaves the effects at their values."""
    if unit is None:
        return None
    out = {}
    for r, opts in unit.items():
        d = {}
        for k, e in opts.items():
            p = float(settings.get(str(e.get("tech_param", "")), 0.0) or 0.0) if "tech_param" in e else None
            if p is None:              # an old-format table: already at fixed settings
                d[k] = e
                continue
            if p <= 0:
                continue
            if float(e.get("param_switch", 0.0) or 0.0) > 0:     # an on/off setting (ghgTechLineNitr)
                p = 1.0
            s = e.copy()
            for c in _SCALED:
                if c in s.index:
                    s[c] = p_ghgMiti_othImpact_genet(float(s[c]), p)                 # breeding.gms l. 306-329
            s["cost_eur_head"] = p_ghgMiti_costParLin_genet(float(s["cost_floor"]), float(s["cost_per_unit"]), p)
            # (and the cost's term in the parameter alone, for the members' max with their own feed cost:
            # supply/supplement_members.py supp_members_spec)
            s["cost_var"] = float(s["cost_per_unit"]) * p
            # CAPRI's cost-saving drop between its calibration runs (per unit of the parameter, like the effects)
            if "dsav" in s.index:
                s["dsav"] = float(s["dsav"]) * p if pd.notna(s["dsav"]) else 0.0
            # CAPRI's MaxShare of the breeding options (fixGenetToIni): the eligible share times the cap
            if "max_share" in s.index and pd.notna(s["max_share"]) and float(settings.get("fixGenetToIni", 0.0) or 0.0) > 0:
                s["elig_share"] = p_ghgMiti_maxShare_genet(float(s["elig_share"]), float(s["max_share"]))
            d[k] = s
        if d:
            out[r] = d
    return out
