r"""CAPRI's winter cover option's initial share (envind/cover_crops.gms, star 3.0): the share of the UAA under catch
crops at the base, the larger of the SAPM 2016 survey's cover-crop share and the area declared as catch crops under
the 2015 ecological focus areas (EFA). The carbon balance's winter cover term reads it (reports/calc_cbalance.gms
l. 706-715; capri_mod/environmental/carbon_balance.py).

The model's winter cover option takes another initial share, CAPRI's 2030 reference catch-crop level over the UAA
(tools/build/build_winter_cover_option.py); this file is CAPRI's own statements.
"""
from __future__ import annotations

from typing import Mapping, Optional


def p_catchCropShSAPM(coverCrop: float, LEVL_nonGrass: float, UAAR: float) -> float:
    r"""p_catchCropShSAPM(rs): SAPM 2016's cover-crop share of the arable land (p_tillageCover(srnuts2, "coverCrop")
    of dat/envind/tillageCover.gdx), turned into a share of the UAA with the crops other than grassland at "Y".

    CAPRI's GAMS (envind/cover_crops.gms l. 309-311 and 331-334):

        Parameter p_catchCropShSAPM16(rall,coverSet);
        execute_load "%datdir%\envind\tillageCover.gdx" p_catchCropShSAPM16=p_tillageCover;
        p_catchCropShSAPM(srnuts2) = p_catchCropShSAPM16(srnuts2,"coverCrop");
        * transform from per arable to per uaar
        p_catchCropShSAPM(rs) $ data(rs,"uaar","levl","y")
             = p_catchCropShSAPM(rs) * sum(mcact $ ((not sameas(mcact,"grae")) and (not sameas(mcact,"grai"))),data(rs,mcact,"levl","y"))
              / data(rs,"uaar","levl","y");

    In this project's notation: s = c x sum_{c not GRAE, GRAI} L_c / UAAR where UAAR. Departures from CAPRI: none."""
    return float(coverCrop) * float(LEVL_nonGrass) / float(UAAR) if UAAR else float(coverCrop)


def p_ccEfa(area_kha: float, UAAR: float) -> float:
    r"""p_ccEfa(rs): the area declared as catch crops under the EFA 2015 (1000 ha, dat/envind/ccEfa.gdx) as a share of
    the UAA at "Y".

    CAPRI's GAMS (envind/cover_crops.gms l. 325-329):

        Parameter p_ccEfa(rall) area declared as catch crops under the efa 2015 in 1000 ha;

        execute_load "%datdir%\envind\ccEfa.gdx" p_ccEfa;

        p_ccEfa(rs) $ data(rs,"uaar","levl","y") = p_ccEfa(rs) / data(rs,"uaar","levl","y");

    Departures from CAPRI: none."""
    return float(area_kha) / float(UAAR) if UAAR else float(area_kha)


def IniShare_WinterCov(catchCropShSAPM: float, ccEfa: Optional[float]) -> float:
    r"""p_ghgMiti(rs, "catc", "winterCov", "CO2SEQ", "IniShare"): the larger of the two shares (premCapMitTech off; the
    Nitrates Directive's minimum of l. 530-533 only with %NDtech% on, off in CAPRI's Green Deal runs).

    CAPRI's GAMS (envind/cover_crops.gms l. 348-349):

        * the initial share is the maximum of the area declared as cover crops under greening or SAPM
        p_ghgMiti(rs,"catc","winterCov","CO2SEQ","IniShare") = max(p_catchCropShSAPM(rs),p_ccEfa(rs));

    ccEfa None: dat/envind/ccEfa.gdx is not in hand, so SAPM's share alone (a missing input, KNOWN_ISSUES K189)."""
    return max(float(catchCropShSAPM), float(ccEfa)) if ccEfa is not None else float(catchCropShSAPM)
