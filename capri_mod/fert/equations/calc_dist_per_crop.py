r"""The fertiliser estimation's results per crop: the application rates of mineral fertiliser, manure and crop residues
per ha, the mineral share of the N retention and the retention rows (fert/calc_dist_per_crop.gms; CAPRI star 3.0).
fert/ferttrm_cor_tj.gms calls it after the estimation's loop (l. 1685: $BATINCLUDE 'fert\calc_dist_per_crop.gms'
%YEAR% '"Y"'), for CAPREG's base year and CAPMOD's baseline alike.

DATA is the dict {(region, column, row): value} at "Y"; v_fertDist and v_actLevl are the estimation's levels
{key: value}. GAMS's $ on an assignment's left-hand side leaves the other elements unchanged: so do the functions.
"""
from __future__ import annotations


def v_fertDist_perm_cres(v_fertDist: dict, v_actLevl: dict, DATA: dict, p_technFact: dict, regions, PERM_NGRP,
                         CACT_TO_NGRP: dict, FNUT, FOUT_T_N, A) -> None:
    r"""The permanent crops' residues: their own output, as the need balance counts it.

    CAPRI's GAMS (fert/calc_dist_per_crop.gms l. 24-26):

       v_fertDist.l(RUNR,PERM_NGRP,FNUT,"CRES") =
          SUM( (CACT_TO_NGRP(MCACT,PERM_NGRP),FOUT_T_N(FOUT,FNUT),A) $ p_technFact(RUNR,MCACT,"LEVL",A),
             v_actLevl.L(RUNR,MCACT,A) * DATA(RUNR,MCACT,FOUT,"Y") * (p_technFact(RUNR,MCACT,FOUT,A)+1.));
    """
    for r in regions:
        for g in PERM_NGRP:
            for f in FNUT:
                v_fertDist[(r, g, f, "CRES")] = sum(
                    v_actLevl.get((r, c, t), 0.0) * DATA.get((r, c, o), 0.0) * (p_technFact.get((r, c, o, t), 0.0) + 1.0)
                    for c in CACT_TO_NGRP.get(g, ()) for o, ff in FOUT_T_N if ff == f for t in A
                    if p_technFact.get((r, c, "LEVL", t)))


def DATA_fert_dist_rows(DATA: dict, v_fertDist: dict, p_nitrFact: dict, regions, MCACT, CACT_TO_NGRP: dict,
                        FERT_DIST, FNUT_TO_R, DIST_TO_P) -> None:
    r"""Each crop's share of its group's flows, by its net removal: kg per ha of mineral fertiliser, manure and crop
    residues per nutrient (NMIN, NMAN, NCRD, ...); then the mineral share of the N retention (NMIR) and the retention
    rows (NRET, PRET, KRET).

    CAPRI's GAMS (fert/calc_dist_per_crop.gms l. 28-59, %1 = %2 = "Y"):

       DATA(RUNR,MCACT,FERT_DIST,%1) $ SUM(FNUT_TO_R(FNUT,FERT_DIST), DATA(RUNR,MCACT,FNUT,%2)*DATA(RUNR,MCACT,"LEVL",%2))
          =
            SUM(FNUT_TO_R(FNUT,FERT_DIST),
                 DATA(RUNR,MCACT,FNUT,%2)*(1.-p_nitrFact(RUNR,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF"))
                   *  SUM( (DIST_TO_P(FERT_DIST,DISTPOS),CACT_TO_NGRP(MCACT,NGRP)), v_fertDist.l(RUNR,NGRP,FNUT,DISTPOS))
                       /SUM(CACT_TO_NGRP(MCACT1,NGRP) $ CACT_TO_NGRP(MCACT,NGRP),
                                 DATA(RUNR,MCACT1,FNUT,%2)*(1.-p_nitrFact(RUNR,MCACT1,"BioFix") $ SAMEAS(FNUT,"NITF"))*DATA(RUNR,MCACT1,"LEVL",%2))
                                );
       DATA(RUNR,MCACT,"NMIR",%1) $ DATA(RUNR,MCACT,"NITF",%2)
           = DATA(RUNR,MCACT,"NMIN",%1) / DATA(RUNR,MCACT,"NITF",%2) * 100;
       DATA(RUNR,MCACT,FERT_DIST,%1) $ DIST_TO_P(FERT_DIST,"RETE")
           = SUM(FNUT_TO_R(FNUT,FERT_DIST), DATA(RUNR,MCACT,FNUT,%2));

    FNUT_TO_R and DIST_TO_P are lists of pairs (nutrient, row) and (row, position). The first statement assigns every
    row of FERT_DIST; the RETE rows are assigned again by the third (their positions have no flows: 0 by the first)."""
    groups_of = {}
    for g, crops in CACT_TO_NGRP.items():
        for c in crops:
            groups_of.setdefault(c, []).append(g)
    rows_of = {fd: [f for f, r in FNUT_TO_R if r == fd] for fd in FERT_DIST}
    pos_of = {fd: [d for r, d in DIST_TO_P if r == fd] for fd in FERT_DIST}

    def removal(r, c, f):
        return DATA.get((r, c, f), 0.0) * (1.0 - (p_nitrFact.get((r, c, "BIOFIX"), 0.0) if f == "NITF" else 0.0))

    for r in regions:
        for c in MCACT:
            for fd in FERT_DIST:
                if not sum(DATA.get((r, c, f), 0.0) * DATA.get((r, c, "LEVL"), 0.0) for f in rows_of[fd]):
                    continue
                val = 0.0
                for f in rows_of[fd]:
                    flows = sum(v_fertDist.get((r, g, f, d), 0.0) for d in pos_of[fd] for g in groups_of.get(c, ()))
                    denom = sum(removal(r, c1, f) * DATA.get((r, c1, "LEVL"), 0.0)
                                for g in groups_of.get(c, ()) for c1 in CACT_TO_NGRP.get(g, ()))
                    if denom:         # GAMS stops on a division by 0; CAPRI's data have none
                        val += removal(r, c, f) * flows / denom
                DATA[(r, c, fd)] = val
            if DATA.get((r, c, "NITF"), 0.0):
                DATA[(r, c, "NMIR")] = DATA.get((r, c, "NMIN"), 0.0) / DATA[(r, c, "NITF")] * 100.0
            for fd in FERT_DIST:
                if "RETE" in pos_of[fd]:
                    DATA[(r, c, fd)] = sum(DATA.get((r, c, f), 0.0) for f in rows_of[fd])
