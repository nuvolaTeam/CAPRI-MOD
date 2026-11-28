r"""CAPRI's soil erosion by water (reports/soil_erosion.gms, star 3.0; called by reports/calc_cbalance.gms l. 135): the
RUSLE soil loss A = R K L S C P per crop, the region's soil loss and the carbon it carries (EROSOI).

CAPRI's p_klsrp holds R x K x LS x P per NUTS 2 region and crop (JRC's 1 km grid averaged); the cover-management factor
C is the crop's cover factor (p_Ccfactor, per member state) times the management factor (p_Cmfactor: tillage and
residues for the arable crops, the summer cover for fallow and set-aside), and the catch crops' cover (p_Cmcovfactor).
At the solution CAPRI runs the file with %carbStep% 2 (reports/sol_simy.gms l. 2682-2684): with the tillage options
(%ghgTechTill% 1) the arable crops' management factor is the options' effect on erosion in place of the exogenous
one (l. 128-131); the buffer strips' and the landscape elements' terms (l. 133-142) only with those options.

One function per statement; the region's %2, the year %1. Units as CAPRI's: p_klsrp in t per ha and year, SLOS in kg
per ha and year, GROF and EROSOI in 1000 t, levels in 1000 ha; the carbon (p_carbErosion) in 1000 t C (levels in
1000 ha x t soil per ha x the carbon share).
"""
from __future__ import annotations

from typing import Dict, Mapping, Optional

#: CAPRI's arable crops of the erosion calculation (reports/def_cbalance.gms l. 170-175, SET CFACTOR_ARAB)
CFACTOR_ARAB = ("TOBA", "FLOW", "TEXT", "POTA", "OFAR", "ROOF", "SUGB", "OIND", "OOIL", "SUNF", "PULS", "TOMA",
                "OCRO", "OVEG", "RAPE", "MAIF", "DWHE", "SWHE", "BARL", "OATS", "OCER", "RYEM", "MAIZ", "SOYA")
#: fallow and set-aside, whose management factor is the summer cover's (l. 152-154)
FALLOW_SETASIDE = ("FALL", "ISET", "VSET")


def p_Cmtillresfactor(Ctillage: Optional[float], Cresidues: Optional[float]) -> float:
    r"""p_Cmtillresfactor(SRNUTS2): the tillage and residues management factor of the region's arable crops.

    CAPRI's GAMS (reports/soil_erosion.gms l. 112-115):

        p_Cmtillresfactor(SRNUTS2)= 1 ;

        p_Cmtillresfactor(SRNUTS2) $(p_CmFactorsData(SRNUTS2,"Ctillage")> 0)
                       = p_CmFactorsData(SRNUTS2,"Ctillage") * p_CmFactorsData(SRNUTS2,"Cresidues");

    Departures from CAPRI: none."""
    if Ctillage is not None and Ctillage > 0:
        return float(Ctillage) * float(Cresidues or 0.0)
    return 1.0


def p_Cmtillrescov(Ctillage: Optional[float], Ccover: Optional[float], Cresidues: Optional[float]) -> float:
    r"""p_Cmtillrescov(SRNUTS2): the product of the tillage, cover and residues factors (the fallows' base).

    CAPRI's GAMS (reports/def_cbalance.gms l. 2100-2102):

        p_Cmtillrescov(SRNUTS2)= 1 ;
        p_Cmtillrescov(SRNUTS2) $(p_CmFactorsData(SRNUTS2,"Ctillage")> 0)
                       = p_CmFactorsData(SRNUTS2,"Ctillage") * p_CmFactorsData(SRNUTS2,"Ccover") * p_CmFactorsData(SRNUTS2,"Cresidues")

    Departures from CAPRI: none."""
    if Ctillage is not None and Ctillage > 0:
        return float(Ctillage) * float(Ccover or 0.0) * float(Cresidues or 0.0)
    return 1.0


def p_sCATC(CATC: float, LEVL_arab: Mapping[str, float]) -> float:
    r"""p_sCATC(%2): the catch crops' share of the arable crops' area (0 without arable crops).

    CAPRI's GAMS (reports/soil_erosion.gms l. 117-118):

        p_sCATC(%2) $ SUM(CFACTOR_ARAB, DATA(%2,CFACTOR_ARAB,"LEVL","%1"))
                        = DATA(%2,"CATC","LEVL","%1") / SUM(CFACTOR_ARAB,DATA(%2,CFACTOR_ARAB,"LEVL","%1"));

    Departures from CAPRI: none."""
    tot = 0.0
    for c in CFACTOR_ARAB:
        tot += float(LEVL_arab.get(c, 0.0) or 0.0)
    return float(CATC) / tot if tot else 0.0


def p_Cmcovfactor(crop: str, sCATC: float) -> float:
    r"""p_Cmcovfactor(SRNUTS2, MCACT): the catch crops' cover factor, 0.8 on the share covered, of the arable crops.

    CAPRI's GAMS (reports/soil_erosion.gms l. 120-121):

        p_Cmcovfactor(SRNUTS2,MCACT) = 1;
        p_Cmcovfactor(SRNUTS2,CFACTOR_ARAB) = 1 * (1 - p_sCATC(SRNUTS2)) + 0.8 * p_sCATC(SRNUTS2);

    Departures from CAPRI: none."""
    if crop in CFACTOR_ARAB:
        return 1.0 * (1.0 - sCATC) + 0.8 * sCATC
    return 1.0


def p_Cmfactor_arab(Cmtillresfactor: float, till: Optional[Mapping[str, tuple]] = None,
                    buff: Optional[Mapping[tuple, tuple]] = None, biod: Optional[Mapping[str, tuple]] = None) -> float:
    r"""p_Cmfactor(SRNUTS2, CFACTOR_ARAB): the arable crops' management factor, the exogenous tillage and residues
    factor, or at the solution with the tillage options 1 - sum over the options of their erosion effect x share; with
    the buffer strips times 1 - sum over the classes and targets of their erosion effect x share / 2 (one strip serves
    both targets); with the landscape features times 1 - sum over the features of their erosion effect x share.

    CAPRI's GAMS (reports/soil_erosion.gms l. 125-143):

        p_Cmfactor(SRNUTS2,MCACT) = 1;
        p_Cmfactor(SRNUTS2,CFACTOR_ARAB) = p_Cmtillresfactor(SRNUTS2);
        $iftheni %carbStep% == 2
        $iftheni %ghgTechTill% == 1
        p_Cmfactor(SRNUTS2,CFACTOR_ARAB) = 1 - sum(mitiTechTill,p_ghgMiti(SRNUTS2,"cropMiti",mitiTechTill,"othImpact","CO2ERO")
                                          * v_Miti.l(SRNUTS2,"cropMiti",mitiTechTill,"CO2SEQ"));
        $endif;
        * impacts of buffer strips and landscape elements should be checked with Maria and Panos (not in the original RUSLE equation)
        $iftheni %ghgTechBuff% == 1
        p_Cmfactor(SRNUTS2,CFACTOR_ARAB) = p_Cmfactor(SRNUTS2,CFACTOR_ARAB)
                                           * (1 - sum((mitiTechBuff,targNitr),p_ghgMiti(SRNUTS2,"cropMiti",mitiTechBuff,"othImpact","CO2ERO")
                                              * v_Miti.l(SRNUTS2,"cropMiti",mitiTechBuff,targNitr) / 2));
        $endif;
        $iftheni %ghgTechBiod% == 1
        p_Cmfactor(SRNUTS2,CFACTOR_ARAB) = p_Cmfactor(SRNUTS2,CFACTOR_ARAB)
                                           * (1 - sum(mitiTechBiod,p_ghgMiti(SRNUTS2,"cropMiti",mitiTechBiod,"othImpact","CO2ERO")
                                              * v_Miti.l(SRNUTS2,"cropMiti",mitiTechBiod,"BioDiv")));
        $endif;
        $endif;

    till: {option: (p_ghgMiti CO2ERO, v_Miti)} at %carbStep% 2 with %ghgTechTill% 1, else None; buff: {(class,
    target): (p_ghgMiti CO2ERO, v_Miti)} at %carbStep% 2 with %ghgTechBuff% 1, else None; biod: {feature: (p_ghgMiti
    CO2ERO, v_Miti)} at %carbStep% 2 with %ghgTechBiod% 1, else None. Departures from CAPRI: none."""
    if till is None:
        out = Cmtillresfactor
    else:
        s = 0.0
        for eff, share in till.values():
            s += float(eff) * float(share)
        out = 1.0 - s
    if buff:
        out *= 1.0 - sum(float(eff) * float(share) for eff, share in buff.values()) / 2.0
    if biod:
        out *= 1.0 - sum(float(eff) * float(share) for eff, share in biod.values())
    return out


def p_Cmfactor_fallow(Cmtillrescov: float, Cmsummercover: float) -> float:
    r"""p_Cmfactor(SRNUTS2, FALL / ISET / VSET): fallow's and set-aside's management factor, the summer cover's on the
    tillage, residues and cover factors, at least 0.2.

    CAPRI's GAMS (reports/soil_erosion.gms l. 152-154):

        p_Cmfactor(SRNUTS2,"FALL") = max(0.2, p_Cmtillrescov(SRNUTS2) * p_Cmsummercover(srnuts2));
        p_Cmfactor(SRNUTS2,"ISET") = max(0.2, p_Cmtillrescov(SRNUTS2) * p_Cmsummercover(srnuts2));
        p_Cmfactor(SRNUTS2,"VSET") = max(0.2, p_Cmtillrescov(SRNUTS2) * p_Cmsummercover(srnuts2));

    Departures from CAPRI: none."""
    return max(0.2, float(Cmtillrescov) * float(Cmsummercover))


def p_soilEros_SLOS(Ccfactor: float, Cmfactor: float, Cmcovfactor: float, KLSRP: float) -> float:
    r"""p_soilEros(%2, MCACT, "SLOS", %1): a crop's soil loss, kg per ha and year, C = Cc x Cm (p_Cfactor, l. 160)
    times the catch crops' cover and R K LS P (the caller keeps the crops with a level).

    CAPRI's GAMS (reports/soil_erosion.gms l. 160-166):

        p_Cfactor(%2,MCACT) = p_Ccfactor(%2,MCACT) * p_Cmfactor(%2,MCACT);


        *******************************************************************************************************************************************************************************************

        * Calculating soil erosion per crop

        p_soilEros(%2,MCACT,"SLOS","%1") $data(%2,MCACT,"levl","%1")=
               p_Cfactor(%2,MCACT)* p_Cmcovfactor(%2,MCACT) * p_klsrp(%2,MCACT,"KLSRP")*1000;

    Departures from CAPRI: none."""
    return Ccfactor * Cmfactor * Cmcovfactor * KLSRP * 1000.0


def p_soilEros_UAAR_SLOS(SLOS: Mapping[str, float], LEVL: Mapping[str, float]) -> float:
    r"""p_soilEros(%2, "UAAR", "SLOS", %1): the region's soil loss per ha, the level-weighted mean over the crops with a
    soil loss (0 without one).

    CAPRI's GAMS (reports/soil_erosion.gms l. 172-175):

        p_soilEros(%2,"UAAR","SLOS","%1") $ sum(mcact $p_soilEros(%2,MCACT,"SLOS","%1"),data(%2,mcact,"levl","%1"))=
               sum(mcact,p_soilEros(%2,MCACT,"SLOS","%1")*data(%2,mcact,"levl","%1"))
                 /sum(mcact $p_soilEros(%2,MCACT,"SLOS","%1"),data(%2,mcact,"levl","%1"));

    Departures from CAPRI: none."""
    num, den = 0.0, 0.0
    for c, s in SLOS.items():
        if s:
            num += s * float(LEVL.get(c, 0.0) or 0.0)
            den += float(LEVL.get(c, 0.0) or 0.0)
    return num / den if den else 0.0


def p_soilEros_GROF_SLOS(UAAR_SLOS: float, LEVL: Mapping[str, float]) -> float:
    r"""p_soilEros(%2, "GROF", "SLOS", %1): the region's soil loss, 1000 t: the mean per ha on every crop's area (the
    crops without factors at the region's mean).

    CAPRI's GAMS (reports/soil_erosion.gms l. 345-346):

        p_soilEros(%2,"GROF","SLOS","%1") $ sum(mcact,data(%2,mcact,"levl","%1"))=
                    p_soilEros(%2,"UAAR","SLOS","%1")*sum(mcact,data(%2,mcact,"levl","%1")) *0.001;

    Departures from CAPRI: none."""
    tot = 0.0
    for v in LEVL.values():
        tot += float(v or 0.0)
    return UAAR_SLOS * tot * 0.001


def DATA_EROSOI_SLOS(SLOS: Mapping[str, float], LEVL: Mapping[str, float]) -> float:
    r"""DATA(%2, "EROSOI", "SLOS", %1): the sum of the crops' soil losses, 1000 t (the crops with factors only).

    CAPRI's GAMS (reports/soil_erosion.gms l. 354):

           DATA(%2,"EROSOI","SLOS","%1") = sum(MCACT,DATA(%2,MCACT,"SLOS","%1")*DATA(%2,MCACT,"LEVL","%1"))*0.001;

    Departures from CAPRI: none."""
    t = 0.0
    for c, s in SLOS.items():
        t += s * float(LEVL.get(c, 0.0) or 0.0)
    return t * 0.001


def DATA_NUTS0_UAAR_SLOS(UAAR_SLOS: Mapping[str, float], LEVL_UAAR: Mapping[str, float]) -> float:
    r"""DATA(NUTS0, "UAAR", "SLOS", %1): a member state's soil loss per ha, its regions' level-weighted mean over the
    regions with one.

    CAPRI's GAMS (reports/soil_erosion.gms l. 358-361):

           DATA(NUTS0,COLS,"SLOS","%1") $sum(map_rr(nuts0,%2) $DATA(%2,COLS,"SLOS","%1"),DATA(%2,COLS,"LEVL","%1"))
                  = sum(map_rr(nuts0,%2),DATA(%2,COLS,"SLOS","%1")*DATA(%2,COLS,"LEVL","%1"))
                    / sum(map_rr(nuts0,%2) $DATA(%2,COLS,"SLOS","%1"),DATA(%2,COLS,"LEVL","%1"));

    (COLS = "UAAR": the regions' UAAR level, DATA(%2, "UAAR", "LEVL"), the caller's). Departures from CAPRI: none."""
    num, den = 0.0, 0.0
    for r, s in UAAR_SLOS.items():
        if s:
            num += s * float(LEVL_UAAR.get(r, 0.0) or 0.0)
            den += float(LEVL_UAAR.get(r, 0.0) or 0.0)
    return num / den if den else 0.0


def DATA_NUTS0_GROF_SLOS(NUTS0_UAAR_SLOS: float, LEVL_crops: float) -> float:
    r"""DATA(NUTS0, "GROF", "SLOS", %1): a member state's soil loss, 1000 t: its mean per ha on its regions' crop area.

    CAPRI's GAMS (reports/soil_erosion.gms l. 362-363):

           DATA(NUTS0,"GROF","SLOS","%1") =
                  DATA(NUTS0,"UAAR","SLOS","%1")*sum((map_rr(nuts0,%2),MCACT),DATA(%2,MCACT,"LEVL","%1"))*0.001;

    Departures from CAPRI: none."""
    return NUTS0_UAAR_SLOS * LEVL_crops * 0.001


def p_carbErosion(Cfactor: Mapping[str, float], Cmcovfactor: Mapping[str, float], KLSRP: Mapping[str, float],
                  LEVL: Mapping[str, float]) -> float:
    r"""p_carbErosion(%2): the carbon lost with the eroded soil, 1000 t C: the soil loss (t per ha) x 2% carbon on the
    arable crops, 4% on grassland (GRAE, GRAI). DATA(%2, "EROSOI", "CARB", %1) of the carbon balance
    (reports/calc_cbalance.gms l. 502).

    CAPRI's GAMS (reports/soil_erosion.gms l. 376-379):

        p_carbErosion(%2) = sum(mcact,p_Cfactor(%2,MCACT)* p_Cmcovfactor(%2,MCACT)
                                           * p_klsrp(%2,MCACT,"klsrp")*data(%2,mcact,"levl","%1")
                                           * [0.02 $ ((not sameas(mcact,"grai")) and (not sameas(mcact,"grae")))
                                             +  0.04 $ (sameas(mcact,"grai") or sameas(mcact,"grae"))]);

    Departures from CAPRI: none."""
    t = 0.0
    for c, k in KLSRP.items():
        share = 0.04 if c in ("GRAI", "GRAE") else 0.02
        t += float(Cfactor.get(c, 0.0)) * float(Cmcovfactor.get(c, 1.0)) * float(k) * float(LEVL.get(c, 0.0) or 0.0) \
            * share
    return t


def soil_erosion(LEVL: Mapping[str, float], CATC: float, KLSRP: Mapping[str, float], Cc: Mapping[str, float],
                 Cm: Mapping[str, Optional[float]], till: Optional[Mapping[str, tuple]] = None,
                 buff: Optional[Mapping[tuple, tuple]] = None,
                 biod: Optional[Mapping[str, tuple]] = None) -> Dict[str, object]:
    """A region's erosion at a solution: the statements above in CAPRI's order (l. 104-175, 345-354, 376-379).

    LEVL {CAPRI crop: 1000 ha} (MCACT), CATC the catch crops' area (1000 ha), KLSRP {crop: t/ha}, Cc {crop: the member
    state's cover factor}, Cm {"ctillage", "ccover", "cresidues", "csummercover"}, till, buff and biod as
    p_Cmfactor_arab's.
    Returns
    {"SLOS": {crop: kg/ha}, "UAAR_SLOS": kg/ha, "GROF_SLOS": 1000 t, "EROSOI_SLOS": 1000 t, "EROSOI_CARB": 1000 t C}."""
    # p_Ccfactor(%2,MCACT) = sum(map_rr(nuts0,%2),p_CcFactorsData(MCACT,NUTS0)) (l. 104)
    tr = p_Cmtillresfactor(Cm.get("ctillage"), Cm.get("cresidues"))
    trc = p_Cmtillrescov(Cm.get("ctillage"), Cm.get("ccover"), Cm.get("cresidues"))
    sc = p_sCATC(CATC, LEVL)
    cm_arab = p_Cmfactor_arab(tr, till, buff, biod)
    cm_fall = p_Cmfactor_fallow(trc, float(Cm.get("csummercover") or 0.0))
    Cfac, cov, slos = {}, {}, {}
    for c, lv in LEVL.items():
        cm = cm_arab if c in CFACTOR_ARAB else (cm_fall if c in FALLOW_SETASIDE else 1.0)
        Cfac[c] = float(Cc.get(c, 0.0)) * cm
        cov[c] = p_Cmcovfactor(c, sc)
        k = KLSRP.get(c)
        if lv and k:
            v = p_soilEros_SLOS(float(Cc.get(c, 0.0)), cm, cov[c], float(k))
            if v:
                slos[c] = v
    u = p_soilEros_UAAR_SLOS(slos, LEVL)
    return {"SLOS": slos, "UAAR_SLOS": u, "GROF_SLOS": p_soilEros_GROF_SLOS(u, LEVL),
            "EROSOI_SLOS": DATA_EROSOI_SLOS(slos, LEVL),
            "EROSOI_CARB": p_carbErosion(Cfac, cov, {c: v for c, v in KLSRP.items() if c in LEVL}, LEVL)}
