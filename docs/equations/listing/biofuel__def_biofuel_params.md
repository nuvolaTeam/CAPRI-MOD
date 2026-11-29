# biofuel/def_biofuel_params.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/biofuel/def_biofuel_params.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [419-436](#e1) | `p_dpCESBiof` | `capri_mod.market.equations.def_biofuel_params.p_dpCESBiof` | departure |

<a id="e1"></a>
## p_dpCESBiof (l. 419-436)

CAPRI-MOD: `capri_mod/market/equations/def_biofuel_params.py`, `p_dpCESBiof`: p_dpCESBiof(RMS, XX): a feedstock's CES share parameter in its biofuel, its use over the biofuel's output times (its feedstock cost over the biofuel's CES feedstock cost) ^ rho (arrays over the feedstocks).

```gams
      p_dpCESBiof(RMS,XX) $ (DATA(RMS,"Biof",XX,"CUR") $ v_biofFeedCost.l(RMS,XX) $ sum(Stock_to_fuel(XX,XXBiof),v_prodBiof.l(RMS,XXBioF)))
         = (v_biofProcQuant.l(RMS,XX)
*          * SUM(Stock_to_Fuel(XBioStock,XXBioF),DATA(RMS,"PRCB",XBioStock,"CUR"))
           )
           /[
             SUM(Stock_to_fuel(XX,XXBiof),
*
*                 ---- a share of output production quantity
*
                     v_prodBiof.l(RMS,XXBioF)
*
*                ---- times output prices divided by processing margin
*                     exponent the processing margin
*
                 * (v_biofFeedCost.l(RMS,XXBIOF) / v_biofFeedCost.l(RMS,XX)) ** p_rhoBioFuel(RMS,XXBIOF)

               )
             ];
```

In CAPRI-MOD's notation: dp_x = q_x / X (mu_x / mu_b)^rho. Departures from CAPRI: written as q / X x (mu_x / mu_b)^rho (CAPRI's q / (X (mu_b / mu_x)^rho), the same value up to rounding); the feedstock cost mu_x the price net of the by-products' value (the caller's).

Departures from CAPRI: written as q / X x (mu_x / mu_b)^rho (CAPRI's q / (X (mu_b / mu_x)^rho), the same value up to rounding); the feedstock cost mu_x the price net of the by-products' value (the caller's).
