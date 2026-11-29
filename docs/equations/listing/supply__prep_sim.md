# supply/prep_sim.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/supply/prep_sim.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [259-263](#e1) | `v_pestiPerHa_l` | `capri_mod.supply.equations.supply_model.pesticides.v_pestiPerHa_l` | ported |

<a id="e1"></a>
## v_pestiPerHa_l (l. 259-263)

CAPRI-MOD: `capri_mod/supply/equations/supply_model/pesticides.py`, `v_pestiPerHa_l`: The application's start: the calibration point, CAPRI's DATA(PESTO, "y") x 0.001 x (1 + p_technFact), which is ApplPerHa of the calibration (supply/cal_pesti.gms l. 32-34).

```gams
$iftheni.pes32 %pest_disagg%==on
*           Applications per ha plus transforming g/ha=>kg/ha:
  v_pestiPerHa.l(%regions%,MCACT,pestoAgg,A) $ p_technFact(%regions%,MCACT,"LEVL",A)
     = Data(%regions%,mCACT,PESTOAGG,"y")*.001*(1+p_technFact(%regions%,MCACT,pestoAgg,A));
```

In CAPRI-MOD's notation: a_cTi = ApplPerHa_cTi. Departures from CAPRI: none.

Departures from CAPRI: none.
