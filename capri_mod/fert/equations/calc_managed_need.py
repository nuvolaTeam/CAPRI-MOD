r"""The crops' managed ("planned", valued) nutrient need from their retention and the estimated need factors, and the
regions' total (fert/calc_managed_need.gms; CAPRI star 3.0). CAPREG's base-year task calls it after the fertiliser
estimation and the aggregation (capreg.gms l. 2431: $batinclude 'fert\calc_managed_need.gms' "'Y'"): from there on
DATA(region, crop, FNUT) holds the managed need, not the retention (capri_mod/pipeline/capreg/base_year_fert.py).

DATA is the dict {(region, column, row): value} at "Y"; L holds the estimation's levels {variable name: {key: level}}
(v_cropNutNeedMultFact, v_cropNutNeedAddFact), the aggregates' as ferttrm_cor_tj.aggregate_solution_to_RAGG leaves
them. Labels as the port's keys: p_nitrFact's "BIOFIX", "DEFR", p_technFact's "Yield".
"""
from __future__ import annotations


def DATA_managed_need(DATA: dict, L: dict, p_technFact: dict, p_nitrFact: dict, RUNR, MCACT, FNUT, A) -> None:
    r"""Each crop's managed need per ha replaces its retention; the regions' GROF of the nutrients is their total.

    CAPRI's GAMS (fert/calc_managed_need.gms l. 27-56, %1 = "Y"):

       DATA(RUNR,MCACT,FNUT,%1) $ DATA(RUNR,MCACT,"LEVL",%1)
            =
         SUM(A $  p_technFact(RUNR,MCACT,"LEVL",A),
          (DATA(RUNR,MCACT,FNUT,"Y")
              * (1-p_nitrFact(RUNR,MCACT,"BioFix") $ SAMEAS(FNUT,"NITF"))
                   * v_cropNutNeedMultFact.L(RUNR,FNUT,A)
              + v_cropNutNeedAddFact.L(RUNR,FNUT))
              * (   p_nitrFact(RUNR,"ALL","DEFR") $ SAMEAS(FNUT,"NITF")
                  + 1 $ (NOT SAMEAS(FNUT,"NITF")))
              * SQRT(   (1.+p_technFact(RUNR,MCACT,"yield",A))
                      + 0.2 $ SAMEAS(MCACT,"GRAI")
                      - 0.2 $ SAMEAS(MCACT,"GRAE"))
              * p_technFact(RUNR,MCACT,"LEVL",A)
              * (1.+p_technFact(RUNR,MCACT,FNUT,A))
         );
       DATA(RUNR,"GROF",FNUT,%1)
         = SUM(MCACT $ DATA(RUNR,MCACT,"LEVL",%1),
               DATA(RUNR,MCACT,"LEVL",%1) * DATA(RUNR,MCACT,FNUT,%1)) * 0.001;

    Each element reads only its own retention, so the order of assignment does not matter. Unlike NUTNED_, the SQRT
    term has no $ on the retention: a crop without retention (fallow) gets the additive factor's need."""
    D, tf = DATA, p_technFact
    mult, add = L["v_cropNutNeedMultFact"], L["v_cropNutNeedAddFact"]
    for r in RUNR:
        defr = p_nitrFact.get((r, "ALL", "DEFR"), 0.0)
        for c in MCACT:
            if not D.get((r, c, "LEVL"), 0.0):
                continue
            shift = (0.2 if c == "GRAI" else 0.0) - (0.2 if c == "GRAE" else 0.0)
            for f in FNUT:
                bio = (1.0 - p_nitrFact.get((r, c, "BIOFIX"), 0.0)) if f == "NITF" else 1.0
                ret = D.get((r, c, f), 0.0)
                D[(r, c, f)] = sum((ret * bio * mult.get((r, f, t), 0.0) + add.get((r, f), 0.0))
                                   * (defr if f == "NITF" else 1.0)
                                   * (1.0 + tf.get((r, c, "Yield", t), 0.0) + shift) ** 0.5
                                   * tf[(r, c, "LEVL", t)] * (1.0 + tf.get((r, c, f, t), 0.0))
                                   for t in A if tf.get((r, c, "LEVL", t)))
        for f in FNUT:
            D[(r, "GROF", f)] = sum(D.get((r, c, "LEVL"), 0.0) * D.get((r, c, f), 0.0) for c in MCACT
                                    if D.get((r, c, "LEVL"), 0.0)) * 0.001
