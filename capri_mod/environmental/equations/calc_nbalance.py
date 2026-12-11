r"""CAPRI's gross nutrient balance (reports/calc_nbalance.gms, star 3.0).

Two uses:
- the environmental accounts' phosphate balance (FNUT = PHOF): DATA_RUNANI, DATA_IMPORT, DATA_SURTOT, DATA_SURSOI below,
  used by capri_mod/environmental/phosphorus.py and p_balance.py. For phosphate CAPRI's sums have no BIOFIX, ATMOSD,
  MINSAT, GASANI, GASMIN, RUNMIN or GASRES terms (their $ SAMEAS(FNUT, "NITF") conditions, or no data), so they reduce
  to these forms. The accounts keep t P2O5 (1000 ha x kg/ha); MTRADE enters with ManureTradeReporting on.
- the report itself on CAPRI's DATA {(region, column, row): value} at a year, as CAPREG runs it (capreg.gms l. 2313,
  fert/ferttrm_cor_tj.gms l. 2101): calc_nbalance_report and the blocks it calls (DATA_EXPPRD ... DATA_SURSOI_crops),
  in 1000 t (kg per ha x 1000 ha x 0.001), with %ghgAbatement% off (v_emiLoss.l = p_emiLoss), %ManureTradeNEW% on,
  %stochastics%, %capinv% and %Phoendogenous% off.

The losses read as CAPRI writes them, v_emiLoss.l + p_emiLoss $ (not v_emiLoss.l): here the first non-zero of the two
dicts (_loss). Keys: p_emiLoss {(region, activity or "NETF", matter, emission type)}, p_nitrBalance {(region,
FACTOR)}, p_nitrFact {(region, crop, ITEM)}, the labels upper-cased (capri_mod/environmental/equations/ammo.py).
"""
from __future__ import annotations


def DATA_RUNANI(LEVL, MANP, RunTot):
    r"""DATA(RUNR, "RUNANI", PHOF): one animal's term of the manure P2O5 run off, its level x its manure P2O5 per head x
    its manure N's runoff share RunTot (v_emiLoss.l(N, RunTot), CAPRI's N share applied to P). The caller sums over the
    animals (MAACT).

    CAPRI's GAMS (reports/calc_nbalance.gms l. 103-105):

           DATA(RUNR,"RUNANI",FNUT,%1)       = SUM(MAACT $ DATA(RUNR,MAACT,"LEVL",%1),
                                                     SUM(FOUT_T_N(FOUT, FNUT), DATA(RUNR,MAACT,"LEVL",%1) * DATA(RUNR,MAACT,FOUT,%1)
                                                        * (v_emiLoss.l(RUNR,MAACT,"N","RunTot") + p_emiLoss(RUNR,MAACT,"N","RunTot") $ (not v_emiLoss.l(RUNR,MAACT,"N","RunTot"))))) * 0.001;

    In this project's notation: RUNANI = sum_a L_a MANP_a RunTot_a. Departures from CAPRI: the units (t, not 1000 t: no
    x 0.001); RunTot from the loss cascade at the solution's option shares (capri_mod/environmental/phosphorus.py
    _p_runtot), CAPRI's p_emiLoss fallback where v_emiLoss is 0 not needed (the cascade gives a share everywhere it has
    data; none elsewhere)."""
    return LEVL * MANP * RunTot


def DATA_IMPORT(EXCRET, MTRADE, MINFER, CRESID):
    r"""DATA(RUNR, "IMPORT", PHOF): the phosphate entering the soil, EXCRET - MTRADE + MINFER + CRESID.

    CAPRI's GAMS (reports/calc_nbalance.gms l. 237-243):

           DATA(RUNR,"IMPORT",FNUT,%1)   =    DATA(RUNR,"EXCRET",FNUT,%1)
        $ifi  %ManureTradeReporting% == on         - DATA(RUNR,"MTRADE",FNUT,%1)
                                          + DATA(RUNR,"MINFER",FNUT,%1)
                                          + DATA(RUNR,"BIOFIX",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"ATMOSD",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"MINSAT",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"CRESID",FNUT,%1);

    Departures from CAPRI: none (the NITF terms are 0 for PHOF)."""
    return EXCRET - MTRADE + MINFER + CRESID


def DATA_SURTOT(IMPORT, EXPPRD):
    r"""DATA(RUNR, "SURTOT", PHOF): the gross phosphate surplus, IMPORT - EXPPRD (CAPRI writes the sum out; the same
    additions in the same order).

    CAPRI's GAMS (reports/calc_nbalance.gms l. 305-313):

           DATA(RUNR,"SURTOT",FNUT,%1)   =    DATA(RUNR,"EXCRET",FNUT,%1)
        $ifi  %ManureTradeReporting% == on         - DATA(RUNR,"MTRADE",FNUT,%1)
                                          + DATA(RUNR,"MINFER",FNUT,%1)
                                          + DATA(RUNR,"BIOFIX",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"ATMOSD",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"MINSAT",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"CRESID",FNUT,%1)
                                          - DATA(RUNR,"EXPPRD",FNUT,%1)
                                          ;

    Departures from CAPRI: none."""
    return IMPORT - EXPPRD


def DATA_SURSOI(SURTOT, RUNANI):
    r"""DATA(RUNR, "SURSOI", PHOF): the phosphate surplus to the soil, SURTOT - RUNANI (phosphate has no gaseous losses).

    CAPRI's GAMS (reports/calc_nbalance.gms l. 247-265):

           DATA(RUNR, "SURSOI", FNUT, %1) =
        *   v_nutSurSoiKt.L(RUNR, FNUT) $(v_nutSurSoiKt.L(RUNR, FNUT))
        *                                  + (
                                            DATA(RUNR,"EXCRET",FNUT,%1)
        $ifi  %ManureTradeReporting% == on         - DATA(RUNR,"MTRADE",FNUT,%1)
                                          + DATA(RUNR,"MINFER",FNUT,%1)
                                          + DATA(RUNR,"BIOFIX",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"ATMOSD",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"MINSAT",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"CRESID",FNUT,%1)
                                          - DATA(RUNR,"EXPPRD",FNUT,%1)
                                          - DATA(RUNR,"GASANI",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          - DATA(RUNR,"GASMIN",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          - DATA(RUNR,"RUNANI",FNUT,%1) $ DATA(RUNR,"RUNANI",FNUT,%1)
                                          - DATA(RUNR,"RUNMIN",FNUT,%1) $ DATA(RUNR,"RUNMIN",FNUT,%1)
                                          - DATA(RUNR,"GASRES",FNUT,%1)  $ SAMEAS(FNUT,"NITF")
        *                                   )$(NOT v_nutSurSoiKt.L(RUNR, FNUT))
                                          ;

    Departures from CAPRI: none (the NITF terms are 0 for PHOF; RUNMIN has no data for phosphate)."""
    return SURTOT - RUNANI


# ----------------------------------------------------------------------------------------------------------------------
# The report on CAPRI's DATA at a year (capreg.gms l. 2313, fert/ferttrm_cor_tj.gms l. 2101)
# ----------------------------------------------------------------------------------------------------------------------

def _loss(v_emiLoss: dict, p_emiLoss: dict, key) -> float:
    """v_emiLoss.l(key) + p_emiLoss(key) $ (not v_emiLoss.l(key))."""
    v = v_emiLoss.get(key, 0.0)
    return v if v else p_emiLoss.get(key, 0.0)


def _set(DATA: dict, key, value) -> None:
    if value:
        DATA[key] = value
    else:
        DATA.pop(key, None)


def DATA_EXPPRD(DATA: dict, RUNR, MCACT, FNUT) -> None:
    r"""DATA(RUNR, "EXPPRD", FNUT): the nutrients exported with the crops (their retention), 1000 t.

    CAPRI's GAMS (reports/calc_nbalance.gms l. 57-59, %stochastics% off):

                         DATA(RUNR,"EXPPRD",FNUT,%1) = SUM( (MCACT) ,
                              DATA(RUNR,MCACT,"LEVL",%1)*DATA(RUNR,MCACT,FNUT,%1))* 0.001 ;

    DATA is changed in place. Departures from CAPRI: none."""
    for r in RUNR:
        for f in FNUT:
            _set(DATA, (r, "EXPPRD", f),
                 sum(DATA.get((r, c, "LEVL"), 0.0) * DATA.get((r, c, f), 0.0) for c in MCACT) * 0.001)


def DATA_GASANI_RUNANI_activity(DATA: dict, RUNR, MAACT, p_emiLoss: dict, v_emiLoss: dict) -> None:
    r"""DATA(RUNR, MAACT, "GASANI" | "RUNANI"): an animal's gaseous and runoff losses of manure N per head (kg).

    CAPRI's GAMS (reports/calc_nbalance.gms l. 69-71):

           DATA(RUNR, MAACT, "GASANI", %1) = DATA(RUNR,MAACT,"MANN",%1) *  (v_emiLoss.l(RUNR,MAACT,"N","GASTOT") + p_emiLoss(RUNR,MAACT,"N","GASTOT") $ (not v_emiLoss.l(RUNR,MAACT,"N","GASTOT")));
           DATA(RUNR, MAACT, "RUNANI", %1) = DATA(RUNR,MAACT,"MANN",%1) *  (v_emiLoss.l(RUNR,MAACT,"N","RUNTOT") + p_emiLoss(RUNR,MAACT,"N","RUNTOT") $ (not v_emiLoss.l(RUNR,MAACT,"N","RUNTOT")));

    Departures from CAPRI: none."""
    for r in RUNR:
        for a in MAACT:
            mann = DATA.get((r, a, "MANN"), 0.0)
            _set(DATA, (r, a, "GASANI"), mann * _loss(v_emiLoss, p_emiLoss, (r, a, "N", "GASTOT")))
            _set(DATA, (r, a, "RUNANI"), mann * _loss(v_emiLoss, p_emiLoss, (r, a, "N", "RUNTOT")))


def _manure_sum(DATA: dict, r, MAACT, p_emiLoss: dict, v_emiLoss: dict, matter: str, emission_type: str) -> float:
    """SUM(MAACT $ LEVL, LEVL x MANN x loss(matter, emission type)) x 0.001."""
    return sum(DATA.get((r, a, "LEVL"), 0.0) * DATA.get((r, a, "MANN"), 0.0)
               * _loss(v_emiLoss, p_emiLoss, (r, a, matter, emission_type))
               for a in MAACT if DATA.get((r, a, "LEVL"), 0.0)) * 0.001


def DATA_NH3_manure(DATA: dict, RUNR, MAACT, p_emiLoss: dict, v_emiLoss: dict) -> None:
    r"""DATA(RUNR, "NH3ANI" | "NH3GRA" | "NH3HOU" | "NH3STO" | "NH3APP", "NITF"): the manure's ammonia N in total, at
    grazing, in housing, storage and application, 1000 t; and DATA(RUNR, "GASANI", "NITF"), the manure's gaseous N.

    CAPRI's GAMS (reports/calc_nbalance.gms l. 76-97):

           DATA(RUNR,"NH3ANI","NITF",%1)    = SUM( MAACT $ DATA(RUNR,MAACT,"LEVL",%1),
                                                       DATA(RUNR,MAACT,"LEVL",%1) * DATA(RUNR,MAACT,"MANN",%1)
                                                       * (v_emiLoss.l(RUNR,MAACT,"NH3","GasTot") + p_emiLoss(RUNR,MAACT,"NH3","GasTot") $ (not v_emiLoss.l(RUNR,MAACT,"NH3","GasTot")))) * 0.001;
           DATA(RUNR,"NH3GRA","NITF",%1)    = ... "NH3","Graz" ...
           DATA(RUNR,"NH3HOU","NITF",%1)    = ... "NH3","Hous" ...
           DATA(RUNR,"NH3STO","NITF",%1)    = ... "NH3","Stor" ...
           DATA(RUNR,"NH3APP","NITF",%1)    = ... "NH3","Appl" ...
        *
           DATA(RUNR,"GASANI","NITF",%1)       = SUM( MAACT $ DATA(RUNR,MAACT,"LEVL",%1),
                                                       DATA(RUNR,MAACT,"LEVL",%1) * DATA(RUNR,MAACT,"MANN",%1)
                                                      * (v_emiLoss.l(RUNR,MAACT,"N","GasTot") + p_emiLoss(RUNR,MAACT,"N","GasTot") $ (not v_emiLoss.l(RUNR,MAACT,"N","GasTot")))) * 0.001;

    (the four stages written as the first, with their emission type). Departures from CAPRI: none."""
    for r in RUNR:
        for row, (m, t) in (("NH3ANI", ("NH3", "GASTOT")), ("NH3GRA", ("NH3", "GRAZ")), ("NH3HOU", ("NH3", "HOUS")),
                            ("NH3STO", ("NH3", "STOR")), ("NH3APP", ("NH3", "APPL")), ("GASANI", ("N", "GASTOT"))):
            _set(DATA, (r, row, "NITF"), _manure_sum(DATA, r, MAACT, p_emiLoss, v_emiLoss, m, t))


def DATA_RUNANI_rows(DATA: dict, RUNR, MAACT, FNUT, FOUT_T_N, p_emiLoss: dict, v_emiLoss: dict) -> None:
    r"""DATA(RUNR, "RUNANI", FNUT): the manure's runoff of each nutrient (the manure N's runoff share applied to each
    nutrient), 1000 t. The accounts' per-animal form is DATA_RUNANI.

    CAPRI's GAMS (reports/calc_nbalance.gms l. 103-105):

           DATA(RUNR,"RUNANI",FNUT,%1)       = SUM(MAACT $ DATA(RUNR,MAACT,"LEVL",%1),
                                                     SUM(FOUT_T_N(FOUT, FNUT), DATA(RUNR,MAACT,"LEVL",%1) * DATA(RUNR,MAACT,FOUT,%1)
                                                        * (v_emiLoss.l(RUNR,MAACT,"N","RunTot") + p_emiLoss(RUNR,MAACT,"N","RunTot") $ (not v_emiLoss.l(RUNR,MAACT,"N","RunTot"))))) * 0.001;

    FOUT_T_N: (output, nutrient) pairs. Departures from CAPRI: none."""
    for r in RUNR:
        for f in FNUT:
            outs = [o for o, n in FOUT_T_N if n == f]
            _set(DATA, (r, "RUNANI", f),
                 sum(DATA.get((r, a, "LEVL"), 0.0) * DATA.get((r, a, o), 0.0)
                     * _loss(v_emiLoss, p_emiLoss, (r, a, "N", "RUNTOT"))
                     for a in MAACT if DATA.get((r, a, "LEVL"), 0.0) for o in outs) * 0.001)


def DATA_mineral_rows(DATA: dict, RUNR, FNUT, p_emiLoss: dict, v_emiLoss: dict) -> None:
    r"""DATA(RUNR, "MINFER", FNUT) the mineral fertiliser bought, and its N's gaseous losses, runoff and ammonia
    (GASMIN, RUNMIN, NH3MIN), and the total ammonia NH3TOT, 1000 t.

    CAPRI's GAMS (reports/calc_nbalance.gms l. 116-139, %TIMESERIES% off):

           DATA(RUNR,"MINFER",FNUT,%1) = DATA(RUNR,"NETF",FNUT,%1);
        ...
           DATA(RUNR,"GASMIN","NITF",%1)       = DATA(RUNR,"MINFER","NITF",%1) * (v_emiLoss.l(RUNR,"NETF","N","GasTot") + p_emiLoss(RUNR,"NETF","N","GasTot") $ (not v_emiLoss.l(RUNR,"NETF","N","GasTot"))) ;
        ...
           DATA(RUNR,"RUNMIN","NITF",%1)       = DATA(RUNR,"MINFER","NITF",%1) * (v_emiLoss.l(RUNR,"NETF","N","RunTot") + p_emiLoss(RUNR,"NETF","N","RunTot") $ (not v_emiLoss.l(RUNR,"NETF","N","RunTot"))) ;
        ...
           DATA(RUNR,"NH3MIN","NITF",%1)       = DATA(RUNR,"MINFER","NITF",%1) * (v_emiLoss.l(RUNR,"NETF","NH3","GasTot") + p_emiLoss(RUNR,"NETF","NH3","GasTot") $ (not v_emiLoss.l(RUNR,"NETF","NH3","GasTot")));
        ...
           DATA(RUNR,"NH3TOT","NITF",%1)       = DATA(RUNR,"NH3ANI","NITF",%1) + DATA(RUNR,"NH3MIN","NITF",%1);

    Departures from CAPRI: none."""
    for r in RUNR:
        for f in FNUT:
            _set(DATA, (r, "MINFER", f), DATA.get((r, "NETF", f), 0.0))
        minfer = DATA.get((r, "MINFER", "NITF"), 0.0)
        for row, (m, t) in (("GASMIN", ("N", "GASTOT")), ("RUNMIN", ("N", "RUNTOT")), ("NH3MIN", ("NH3", "GASTOT"))):
            _set(DATA, (r, row, "NITF"), minfer * _loss(v_emiLoss, p_emiLoss, (r, "NETF", m, t)))
        _set(DATA, (r, "NH3TOT", "NITF"), DATA.get((r, "NH3ANI", "NITF"), 0.0) + DATA.get((r, "NH3MIN", "NITF"), 0.0))


def DATA_EXCRET(DATA: dict, RUNR, MAACT, FNUT, FOUT_T_N) -> None:
    r"""DATA(RUNR, "EXCRET", FNUT): the nutrients excreted by the animals, 1000 t.

    CAPRI's GAMS (reports/calc_nbalance.gms l. 144-145):

           DATA(RUNR,"EXCRET",FNUT,%1) = SUM( (MAACT) $ DATA(RUNR,MAACT,"LEVL",%1),  DATA(RUNR,MAACT,"LEVL",%1)
                           *SUM(FOUT_T_N(FOUT,FNUT), DATA(RUNR,MAACT,FOUT,%1)))*0.001;

    Departures from CAPRI: none."""
    for r in RUNR:
        for f in FNUT:
            outs = [o for o, n in FOUT_T_N if n == f]
            _set(DATA, (r, "EXCRET", f),
                 sum(DATA.get((r, a, "LEVL"), 0.0) * sum(DATA.get((r, a, o), 0.0) for o in outs)
                     for a in MAACT if DATA.get((r, a, "LEVL"), 0.0)) * 0.001)


def DATA_MTRADE(DATA: dict, RUNR, FNUT, FOUT_T_N, v_manureExports: dict, v_manureImports: dict) -> None:
    r"""DATA(RUNR, "MTRADE" | "MTRADE_export" | "MTRADE_import", FNUT): the manure's net exports, exports and imports
    of each nutrient in the estimation's solution (%ManureTradeNEW% on), 1000 t.

    CAPRI's GAMS (reports/calc_nbalance.gms l. 172-178):

        $ iftheni  %ManureTradeNEW% == on
        *          exports and imports are positive, hence we substract
                   DATA(RUNR,"MTRADE",FNUT,%1)  =   SUM( FOUT_T_N(FOUT,FNUT), v_manureExports.L(runr,fout) - v_manureImports.L(runr,fout));
                   DATA(RUNR,"MTRADE_export",FNUT,%1)  =   SUM( FOUT_T_N(FOUT,FNUT), v_manureExports.L(runr,fout));
                   DATA(RUNR,"MTRADE_import",FNUT,%1)  =   SUM( FOUT_T_N(FOUT,FNUT), v_manureImports.L(runr,fout));
        $          setglobal ManureTradeReporting on
        $ endif

    v_manureExports, v_manureImports: {(region, output): level}. Departures from CAPRI: none."""
    for r in RUNR:
        for f in FNUT:
            outs = [o for o, n in FOUT_T_N if n == f]
            ex = sum(v_manureExports.get((r, o), 0.0) for o in outs)
            im = sum(v_manureImports.get((r, o), 0.0) for o in outs)
            _set(DATA, (r, "MTRADE", f), ex - im)
            _set(DATA, (r, "MTRADE_export", f), ex)
            _set(DATA, (r, "MTRADE_import", f), im)


def DATA_soil_inputs(DATA: dict, RUNR, MCACT, FNUT, FOUT_T_N, p_nitrBalance: dict, p_nitrFact: dict,
                     p_emiLoss: dict, v_emiLoss: dict) -> None:
    r"""The balance's other inputs and the residues' losses: atmospheric deposition (ATMOSD) and mineralisation
    (MINSAT) on the farmland, the crop residues (CRESID, less the deposition and mineralisation the crops' N delivery
    holds), their N2O (GASRES), the biological fixation per crop and in total (BIOFIX), 1000 t.

    CAPRI's GAMS (reports/calc_nbalance.gms l. 186-228, %ghgAbatement% off):

           DATA(RUNR,"ATMOSD","NITF",%1) = DATA(RUNR,"UAAR","LEVL",%1) * p_nitrBalance(RUNR,"AtmDep") * 0.001 ;
        ...
           DATA(RUNR,"MINSAT","NITF",%1) = DATA(RUNR,"UAAR","LEVL",%1) * p_nitrBalance(RUNR,"Mineralis") * 0.001 ;
        ...
           DATA(RUNR,"CRESID",FNUT,%1) = SUM( MCACT $ DATA(RUNR,MCACT,"LEVL",%1),

                                             DATA(RUNR,MCACT,"LEVL",%1)
                                           * (SUM(FOUT_T_N(FOUT,FNUT), DATA(RUNR,MCACT,FOUT,%1))
                                                 -p_nitrBalance(RUNR,"AtmDep")       $ SAMEAS(FNUT,"NITF")
                                                 -p_nitrBalance(RUNR,"Mineralis")    $ SAMEAS(FNUT,"NITF"))
                                           )*0.001;

           DATA(RUNR,"GASRES",FNUT,%1) = SUM( MCACT $ DATA(RUNR,MCACT,"LEVL",%1),

                                             DATA(RUNR,MCACT,"LEVL",%1)
                                           * SUM(FOUT_T_N(FOUT,FNUT), DATA(RUNR,MCACT,FOUT,%1)))
                                           * (v_emiLoss.l(RUNR,"NETF","N2O","GasTot") + p_emiLoss(RUNR,"NETF","N2O","GasTot")
                                                                       $ (not v_emiLoss.l(RUNR,"NETF","N2O","GasTot"))) $ SAMEAS(FNUT,"NITF")
                                           *0.001;

          DATA(RUNR, MCACT, "BIOFIX", %1) = DATA(RUNR,MCACT,"NITF",%1) * p_nitrFact(RUNR,MCACT,"BioFix");

          DATA(RUNR,"BIOFIX","NITF",%1)
            = SUM( (MCACT) $ DATA(RUNR,MCACT,"LEVL",%1),  DATA(RUNR,MCACT,"LEVL",%1)*DATA(RUNR, MCACT, "BIOFIX", %1)) * 0.001
        ;

    (the comments of the GAMS left out). Departures from CAPRI: none."""
    for r in RUNR:
        uaar = DATA.get((r, "UAAR", "LEVL"), 0.0)
        dep, mineralis = p_nitrBalance.get((r, "ATMDEP"), 0.0), p_nitrBalance.get((r, "MINERALIS"), 0.0)
        _set(DATA, (r, "ATMOSD", "NITF"), uaar * dep * 0.001)
        _set(DATA, (r, "MINSAT", "NITF"), uaar * mineralis * 0.001)
        crops = [c for c in MCACT if DATA.get((r, c, "LEVL"), 0.0)]
        for f in FNUT:
            outs = [o for o, n in FOUT_T_N if n == f]
            _set(DATA, (r, "CRESID", f),
                 sum(DATA[(r, c, "LEVL")] * (sum(DATA.get((r, c, o), 0.0) for o in outs)
                                              - (dep + mineralis if f == "NITF" else 0.0)) for c in crops) * 0.001)
            _set(DATA, (r, "GASRES", f),
                 sum(DATA[(r, c, "LEVL")] * sum(DATA.get((r, c, o), 0.0) for o in outs) for c in crops)
                 * (_loss(v_emiLoss, p_emiLoss, (r, "NETF", "N2O", "GASTOT")) if f == "NITF" else 0.0) * 0.001)
        for c in MCACT:
            _set(DATA, (r, c, "BIOFIX"), DATA.get((r, c, "NITF"), 0.0) * p_nitrFact.get((r, c, "BIOFIX"), 0.0))
        _set(DATA, (r, "BIOFIX", "NITF"),
             sum(DATA[(r, c, "LEVL")] * DATA.get((r, c, "BIOFIX"), 0.0) for c in crops) * 0.001)


def DATA_surplus(DATA: dict, RUNR, FNUT, ManureTradeReporting: bool = True) -> None:
    r"""The balance's sums: the inputs to the soil (IMPORT), the surplus to the soil (SURSOI), the gaseous and runoff
    totals (GASTOT, RUNTOT), the gross surplus (SURTOT), 1000 t.

    CAPRI's GAMS (reports/calc_nbalance.gms l. 237-268, 305-313):

           DATA(RUNR,"IMPORT",FNUT,%1)   =    DATA(RUNR,"EXCRET",FNUT,%1)
        $ifi  %ManureTradeReporting% == on         - DATA(RUNR,"MTRADE",FNUT,%1)
                                          + DATA(RUNR,"MINFER",FNUT,%1)
                                          + DATA(RUNR,"BIOFIX",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"ATMOSD",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"MINSAT",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"CRESID",FNUT,%1);
           DATA(RUNR, "SURSOI", FNUT, %1) =
                                            DATA(RUNR,"EXCRET",FNUT,%1)
        $ifi  %ManureTradeReporting% == on         - DATA(RUNR,"MTRADE",FNUT,%1)
                                          + DATA(RUNR,"MINFER",FNUT,%1)
                                          + DATA(RUNR,"BIOFIX",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"ATMOSD",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"MINSAT",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"CRESID",FNUT,%1)

                                          - DATA(RUNR,"EXPPRD",FNUT,%1)
                                          - DATA(RUNR,"GASANI",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          - DATA(RUNR,"GASMIN",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          - DATA(RUNR,"RUNANI",FNUT,%1) $ DATA(RUNR,"RUNANI",FNUT,%1)
                                          - DATA(RUNR,"RUNMIN",FNUT,%1) $ DATA(RUNR,"RUNMIN",FNUT,%1)
                                          - DATA(RUNR,"GASRES",FNUT,%1)  $ SAMEAS(FNUT,"NITF")
                                          ;
           DATA(RUNR,"GASTOT","NITF",%1)    = DATA(RUNR,"GASANI","NITF",%1)+DATA(RUNR,"GASMIN","NITF",%1);
           DATA(RUNR,"RUNTOT",FNUT,%1)    = DATA(RUNR,"RUNANI",FNUT,%1)+DATA(RUNR,"RUNMIN",FNUT,%1);
        ...
           DATA(RUNR,"SURTOT",FNUT,%1)   =    DATA(RUNR,"EXCRET",FNUT,%1)
        $ifi  %ManureTradeReporting% == on         - DATA(RUNR,"MTRADE",FNUT,%1)
                                          + DATA(RUNR,"MINFER",FNUT,%1)
                                          + DATA(RUNR,"BIOFIX",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"ATMOSD",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"MINSAT",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                          + DATA(RUNR,"CRESID",FNUT,%1)
                                          - DATA(RUNR,"EXPPRD",FNUT,%1)
                                          ;

    (the commented-out lines of the GAMS left out). Departures from CAPRI: none."""
    for r in RUNR:
        for f in FNUT:
            def d(row):
                return DATA.get((r, row, f), 0.0)
            n_only = f == "NITF"
            imports = (d("EXCRET") - (d("MTRADE") if ManureTradeReporting else 0.0) + d("MINFER")
                       + ((d("BIOFIX") + d("ATMOSD") + d("MINSAT")) if n_only else 0.0) + d("CRESID"))
            _set(DATA, (r, "IMPORT", f), imports)
            _set(DATA, (r, "SURSOI", f),
                 imports - d("EXPPRD") - ((d("GASANI") + d("GASMIN")) if n_only else 0.0) - d("RUNANI") - d("RUNMIN")
                 - (d("GASRES") if n_only else 0.0))
            _set(DATA, (r, "RUNTOT", f), d("RUNANI") + d("RUNMIN"))
            _set(DATA, (r, "SURTOT", f), imports - d("EXPPRD"))
        _set(DATA, (r, "GASTOT", "NITF"), DATA.get((r, "GASANI", "NITF"), 0.0) + DATA.get((r, "GASMIN", "NITF"), 0.0))


def DATA_soil_fate(DATA: dict, RUNR, MS, MAP_RR, p_nitrBalance: dict, v_nitrBalance: dict) -> None:
    r"""The surplus to the soil leached (LEACHI), denitrified (DENITR) and accumulated (ACCUMU), 1000 t; the member
    state's the sum over its regions in RUNR.

    CAPRI's GAMS (reports/calc_nbalance.gms l. 290-298, %capinv% off):

           DATA(RUNR,"LEACHI","NITF",%1)  = DATA(RUNR,"SURSOI","NITF",%1)  * (v_nitrBalance.l(RUNR,"Leach") + p_nitrBalance(RUNR,"Leach") $ (not v_nitrBalance.l(RUNR,"Leach")));
           DATA(RUNR,"DENITR","NITF",%1)  = DATA(RUNR,"SURSOI","NITF",%1)  * (v_nitrBalance.l(RUNR,"Denitri") + p_nitrBalance(RUNR,"Denitri") $ (not v_nitrBalance.l(RUNR,"Denitri"))) ;
           DATA(RUNR,"ACCUMU","NITF",%1)  = DATA(RUNR,"SURSOI","NITF",%1)  * (v_nitrBalance.l(RUNR,"Accumul") + p_nitrBalance(RUNR,"Accumul") $ (not v_nitrBalance.l(RUNR,"Accumul")));
        *
        *      ------  NitrBalance positions are not propersly estimated for aggregate regions

           DATA(MS,"LEACHI","NITF",%1) $sum(map_rr(MS, RUNR1), 1)  = sum(map_rr(MS, RUNR1), DATA(RUNR1,"LEACHI","NITF",%1));
           DATA(MS,"DENITR","NITF",%1) $sum(map_rr(MS, RUNR1), 1)  = sum(map_rr(MS, RUNR1), DATA(RUNR1,"DENITR","NITF",%1));
           DATA(MS,"ACCUMU","NITF",%1) $sum(map_rr(MS, RUNR1), 1)  = sum(map_rr(MS, RUNR1), DATA(RUNR1,"ACCUMU","NITF",%1));

    RUNR1 is RUNR's alias (its members at the time). MAP_RR: (region, member) pairs. Departures from CAPRI: none."""
    for r in RUNR:
        sursoi = DATA.get((r, "SURSOI", "NITF"), 0.0)
        for row, factor in (("LEACHI", "LEACH"), ("DENITR", "DENITRI"), ("ACCUMU", "ACCUMUL")):
            v = v_nitrBalance.get((r, factor), 0.0)
            _set(DATA, (r, row, "NITF"), sursoi * (v if v else p_nitrBalance.get((r, factor), 0.0)))
    members = [x for m, x in MAP_RR if m == MS and x in set(RUNR)]
    if members:
        for row in ("LEACHI", "DENITR", "ACCUMU"):
            _set(DATA, (MS, row, "NITF"), sum(DATA.get((x, row, "NITF"), 0.0) for x in members))


def DATA_SURSOI_crops(DATA: dict, RUNR, MCACT, p_emiLoss: dict, p_nitrFact: dict) -> None:
    r"""DATA(RUNR, MCACT, "SURSOI"): each crop's N surplus to the soil per ha (kg), and DATA(RUNR, "UAAR", "SURSOI")
    their mean over the farmland.

    CAPRI's GAMS (reports/calc_nbalance.gms l. 357-364):

          DATA(RUNR,MCACT,"SURSOI",%1)$DATA(RUNR,MCACT,"LEVL",%1)
            =  DATA(RUNR,MCACT,"NMIN",%1)*(1-p_emiLoss(RUNR,"NETF","N","GasRunTot"))
              +DATA(RUNR,MCACT,"NMAN",%1)
              +DATA(RUNR,MCACT,"NCRD",%1)
              -DATA(RUNR,MCACT,"NRET",%1)*(1-p_nitrFact(RUNR,MCACT,"BIOFIX"));
          DATA(RUNR,"UAAR","SURSOI",%1)
            $DATA(RUNR,"UAAR","LEVL",%1)
            =SUM(MCACT$DATA(RUNR,MCACT,"LEVL",%1),DATA(RUNR,MCACT,"LEVL",%1)*DATA(RUNR,MCACT,"SURSOI",%1))/DATA(RUNR,"UAAR","LEVL",%1);

    The crops' NMIN, NMAN, NCRD, NRET are fert/calc_dist_per_crop.gms's (capri_mod/fert/equations/
    calc_dist_per_crop.py). Departures from CAPRI: none."""
    for r in RUNR:
        loss = p_emiLoss.get((r, "NETF", "N", "GASRUNTOT"), 0.0)
        for c in MCACT:
            if DATA.get((r, c, "LEVL"), 0.0):
                _set(DATA, (r, c, "SURSOI"),
                     DATA.get((r, c, "NMIN"), 0.0) * (1 - loss) + DATA.get((r, c, "NMAN"), 0.0)
                     + DATA.get((r, c, "NCRD"), 0.0)
                     - DATA.get((r, c, "NRET"), 0.0) * (1 - p_nitrFact.get((r, c, "BIOFIX"), 0.0)))
        uaar = DATA.get((r, "UAAR", "LEVL"), 0.0)
        if uaar:
            _set(DATA, (r, "UAAR", "SURSOI"),
                 sum(DATA[(r, c, "LEVL")] * DATA.get((r, c, "SURSOI"), 0.0) for c in MCACT
                     if DATA.get((r, c, "LEVL"), 0.0)) / uaar)


def calc_nbalance_report(DATA: dict, RUNR, MS, MAP_RR, MCACT, MAACT, FNUT, FOUT_T_N, p_emiLoss: dict,
                         p_nitrBalance: dict, p_nitrFact: dict, v_manureExports: dict, v_manureImports: dict,
                         v_emiLoss: dict | None = None, v_nitrBalance: dict | None = None,
                         crops_surplus: bool = True) -> None:
    """reports/calc_nbalance.gms on DATA (changed in place) for the regions RUNR, in the file's order, with
    %ghgAbatement% off (v_emiLoss.l = p_emiLoss, l. 41) unless v_emiLoss is given, %ManureTradeNEW% on. crops_surplus:
    the crops' surplus (l. 357-364), which needs fert/calc_dist_per_crop.gms's rows."""
    v = v_emiLoss if v_emiLoss is not None else p_emiLoss
    DATA_EXPPRD(DATA, RUNR, MCACT, FNUT)
    DATA_GASANI_RUNANI_activity(DATA, RUNR, MAACT, p_emiLoss, v)
    DATA_NH3_manure(DATA, RUNR, MAACT, p_emiLoss, v)
    DATA_RUNANI_rows(DATA, RUNR, MAACT, FNUT, FOUT_T_N, p_emiLoss, v)
    DATA_mineral_rows(DATA, RUNR, FNUT, p_emiLoss, v)
    DATA_EXCRET(DATA, RUNR, MAACT, FNUT, FOUT_T_N)
    DATA_MTRADE(DATA, RUNR, FNUT, FOUT_T_N, v_manureExports, v_manureImports)
    DATA_soil_inputs(DATA, RUNR, MCACT, FNUT, FOUT_T_N, p_nitrBalance, p_nitrFact, p_emiLoss, v)
    DATA_surplus(DATA, RUNR, FNUT)
    DATA_soil_fate(DATA, RUNR, MS, MAP_RR, p_nitrBalance, v_nitrBalance or {})
    if crops_surplus:
        DATA_SURSOI_crops(DATA, RUNR, MCACT, p_emiLoss, p_nitrFact)
