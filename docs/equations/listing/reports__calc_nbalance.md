# reports/calc_nbalance.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/reports/calc_nbalance.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 4 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [103-105](#e1) | `DATA` | `capri_mod.environmental.equations.calc_nbalance.DATA_RUNANI` | departure |
| [237-243](#e2) | `DATA` | `capri_mod.environmental.equations.calc_nbalance.DATA_IMPORT` | ported |
| [247-265](#e3) | `DATA` | `capri_mod.environmental.equations.calc_nbalance.DATA_SURSOI` | ported |
| [305-313](#e4) | `DATA` | `capri_mod.environmental.equations.calc_nbalance.DATA_SURTOT` | ported |

<a id="e1"></a>
## DATA (l. 103-105)

CAPRI-MOD: `capri_mod/environmental/equations/calc_nbalance.py`, `DATA_RUNANI`: DATA(RUNR, "RUNANI", PHOF): one animal's term of the manure P2O5 run off, its level x its manure P2O5 per head x its manure N's runoff share RunTot (v_emiLoss.l(N, RunTot), CAPRI's N share applied to P). The caller sums over the animals (MAACT).

```gams
DATA(RUNR,"RUNANI",FNUT,%1)       = SUM(MAACT $ DATA(RUNR,MAACT,"LEVL",%1),
                                          SUM(FOUT_T_N(FOUT, FNUT), DATA(RUNR,MAACT,"LEVL",%1) * DATA(RUNR,MAACT,FOUT,%1)
                                             * (v_emiLoss.l(RUNR,MAACT,"N","RunTot") + p_emiLoss(RUNR,MAACT,"N","RunTot") $ (not v_emiLoss.l(RUNR,MAACT,"N","RunTot"))))) * 0.001;
```

In CAPRI-MOD's notation: RUNANI = sum_a L_a MANP_a RunTot_a. Departures from CAPRI: the units (t, not 1000 t: no x 0.001); RunTot from the loss cascade at the solution's option shares (capri_mod/environmental/phosphorus.py _p_runtot), CAPRI's p_emiLoss fallback where v_emiLoss is 0 not needed (the cascade gives a share everywhere it has data; none elsewhere).

Departures from CAPRI: the units (t, not 1000 t: no x 0.001); RunTot from the loss cascade at the solution's option shares (capri_mod/environmental/phosphorus.py _p_runtot), CAPRI's p_emiLoss fallback where v_emiLoss is 0 not needed (the cascade gives a share everywhere it has data; none elsewhere).

<a id="e2"></a>
## DATA (l. 237-243)

CAPRI-MOD: `capri_mod/environmental/equations/calc_nbalance.py`, `DATA_IMPORT`: DATA(RUNR, "IMPORT", PHOF): the phosphate entering the soil, EXCRET - MTRADE + MINFER + CRESID.

```gams
   DATA(RUNR,"IMPORT",FNUT,%1)   =    DATA(RUNR,"EXCRET",FNUT,%1)
$ifi  %ManureTradeReporting% == on         - DATA(RUNR,"MTRADE",FNUT,%1)
                                  + DATA(RUNR,"MINFER",FNUT,%1)
                                  + DATA(RUNR,"BIOFIX",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                  + DATA(RUNR,"ATMOSD",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                  + DATA(RUNR,"MINSAT",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                  + DATA(RUNR,"CRESID",FNUT,%1);
```

Departures from CAPRI: none (the NITF terms are 0 for PHOF).

<a id="e3"></a>
## DATA (l. 247-265)

CAPRI-MOD: `capri_mod/environmental/equations/calc_nbalance.py`, `DATA_SURSOI`: DATA(RUNR, "SURSOI", PHOF): the phosphate surplus to the soil, SURTOT - RUNANI (phosphate has no gaseous losses).

```gams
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
```

Departures from CAPRI: none (the NITF terms are 0 for PHOF; RUNMIN has no data for phosphate).

<a id="e4"></a>
## DATA (l. 305-313)

CAPRI-MOD: `capri_mod/environmental/equations/calc_nbalance.py`, `DATA_SURTOT`: DATA(RUNR, "SURTOT", PHOF): the gross phosphate surplus, IMPORT - EXPPRD (CAPRI writes the sum out; the same additions in the same order).

```gams
   DATA(RUNR,"SURTOT",FNUT,%1)   =    DATA(RUNR,"EXCRET",FNUT,%1)
$ifi  %ManureTradeReporting% == on         - DATA(RUNR,"MTRADE",FNUT,%1)
                                  + DATA(RUNR,"MINFER",FNUT,%1)
                                  + DATA(RUNR,"BIOFIX",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                  + DATA(RUNR,"ATMOSD",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                  + DATA(RUNR,"MINSAT",FNUT,%1) $ SAMEAS(FNUT,"NITF")
                                  + DATA(RUNR,"CRESID",FNUT,%1)
                                  - DATA(RUNR,"EXPPRD",FNUT,%1)
                                  ;
```

Departures from CAPRI: none.
