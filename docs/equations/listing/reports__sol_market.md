# reports/sol_market.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/reports/sol_market.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 3 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [694-695](#e1) | `DATA` | `capri_mod.market.equations.sol_market.DATA_ProcMarg_XXBIOF` | departure |
| [1127-1135](#e2) | `p_trqBilat` | `capri_mod.market.equations.sol_market.p_trqBilat_Rent` | departure |
| [1336-1337](#e3) | `DATA` | `capri_mod.market.equations.sol_market.DATA_UVAB_MARR` | ported |

<a id="e1"></a>
## DATA (l. 694-695)

CAPRI-MOD: `capri_mod/market/equations/sol_market.py`, `DATA_ProcMarg_XXBIOF`: DATA(RMS, "ProcMarg", XXBIOF, SIMY): the biofuel's processing margin, its producer price less its feedstock cost per t of biofuel (the producer price the reference's times the market's price ratio; at the reference the ratio is 1).

```gams
DATA(RMS,"ProcMarg",XX,"%SIMY%")          = v_procMarg.L(RMS,XX);
DATA(RMS,"ProcMarg",XXBIOF,"%SIMY%")      = v_prodPrice.l(RMS,XXBIOF) - v_BiofFeedCost.L(RMS,XXBIOF);
```

Departures from CAPRI: the feedstock cost the CES cost of the model's biofuel state (mu_b), CAPRI's v_BiofFeedCost; the dairy margins (l. 697-700) are the dairy blocks'.

<a id="e2"></a>
## p_trqBilat (l. 1127-1135)

CAPRI-MOD: `capri_mod/market/equations/sol_market.py`, `p_trqBilat_Rent`: p_trqBilat(RMTP, RMTP1, XX, "Rent", SIMY): a quota's rents per flow, before / 1000: the flows' wedge between their rates and the quota's preferential ones on the exporter price plus transport (base), at least 0, times the flows' share of the in-quota imports (X x min(1, Q / fill), fill the quota's imports); arrays over the quota's flows.

```gams
p_trqBilat(RMTP,RMTP1,XX,"Rent","%SIMY%")    $  (  (p_trqBilat(RMTP,RMTP1,XX,"TrqNT","CUR") gt eps)
                                                 $ (p_trqBilat(RMTP,RMTP1,XX,"TrqNT","CUR") ne 1.E+10))
    =   MAX(0,   p_impPrice(RMTP,RMTP1,XX,"%SIMY%")

               - (DATA(RMTP1,"PMrk",XX,"%SIMY%")+v_transpCost.l(RMTP,RMTP1,XX))*p_exchgRateChangeFactor(RMTP,RMTP1)
                          * (1 + 0.01 * p_trqBilat(RMTP,RMTP1,XX,"TaPref","%SIMY%"))
               - p_trqBilat(RMTP,RMTP1,XX,"TsPref","%SIMY%"))

               * MIN(p_trqBilat(RMTP,RMTP1,XX,"ImportsR","%SIMY%"),p_trqBilat(RMTP,RMTP1,XX,"TrqNT","CUR")) * 0.001;
```

In CAPRI-MOD's notation: rent = max(0, base (ta - ta_pref) / 100 + (ts - ts_pref)) X min(1, Q / fill). Departures from CAPRI: the import price's wedge from the flow's rates (the model's sigmoid TRQ regime) and the in-quota imports shared over the quota's flows (CAPRI's min(imports, quota) per bilateral quota); no exchange rate change factor; NaN rates (no rate) read as 0.

Departures from CAPRI: the import price's wedge from the flow's rates (the model's sigmoid TRQ regime) and the in-quota imports shared over the quota's flows (CAPRI's min(imports, quota) per bilateral quota); no exchange rate change factor; NaN rates (no rate) read as 0.

<a id="e3"></a>
## DATA (l. 1336-1337)

CAPRI-MOD: `capri_mod/market/equations/sol_market.py`, `DATA_UVAB_MARR`: DATA(RMSSUP, "UVAB", MARR, SIMY): a market product's unit value at basic prices at the simulation, its unit value in the gross account at the solution plus the base year's wedge between the two, where the base year has a UVAB (the member states' accounts at basic prices, income I2c, capri_mod/income/eaa_ms.py).

```gams
DATA(RMSSUP,"UVAB",MARR,"%SIMY%") $ DATA(RMSSUP,"UVAB",MARR,"BAS")
    = DATA(RMSSUP,"UVAG",MARR,"%SIMY%") + DATA(RMSSUP,"UVAB",MARR,"BAS") - DATA(RMSSUP,"UVAG",MARR,"BAS");
```

In CAPRI-MOD's notation: UVAB = UVAG(SIMY) + UVAB(BAS) - UVAG(BAS), EUR per t; the wedge in the base year's money, as CAPRI's (divided by the money deflator, with UVAG(SIMY), for the model's 2017 money). None where the base year has no UVAB (the statement's condition). Departures from CAPRI: none.

Departures from CAPRI: none.
