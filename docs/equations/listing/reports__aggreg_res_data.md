# reports/aggreg_res_data.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/reports/aggreg_res_data.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 6 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [50-51](#e1) | `R_T_OAGG` | `capri_mod.coupling.equations.aggreg_res_data.R_T_OAGG_REPORT` | ported |
| [53](#e2) | `p_dataCopy` | `capri_mod.coupling.equations.aggreg_res_data.p_dataCopy_GROF_OAGG` | ported |
| [55](#e3) | `p_dataCopy` | `capri_mod.coupling.equations.aggreg_res_data.p_dataCopy_BALPOS_OAGG` | ported |
| [79](#e4) | `p_dataCopy` | `capri_mod.coupling.equations.aggreg_res_data.p_dataCopy_EAAG_OAGG` | ported |
| [83-84](#e5) | `p_dataCopy` | `capri_mod.coupling.equations.aggreg_res_data.p_dataCopy_EAAG_EAAGA` | ported |
| [90-91](#e6) | `p_dataCopy` | `capri_mod.coupling.equations.aggreg_res_data.p_dataCopy_UVAG_OAGG` | ported |

<a id="e1"></a>
## R_T_OAGG (l. 50-51)

CAPRI-MOD: `capri_mod/coupling/equations/aggreg_res_data.py`, `R_T_OAGG_REPORT`: R_T_OAGG as the report's aggregation uses it: CAPRI's links of rows to aggregates less wheat in the cereals and the dairies' raw milk in the other animal products (which double count soft and durum wheat and the farms' milk).

```gams
R_T_OAGG("CERE","WHEA") = NO;
R_T_OAGG("OANP","MILK") = NO;
```

In CAPRI-MOD's notation: the pairs (aggregate, row) of R_T_OAGG but (CERE, WHEA) and (OANP, MILK). Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e2"></a>
## p_dataCopy (l. 53)

CAPRI-MOD: `capri_mod/coupling/equations/aggreg_res_data.py`, `p_dataCopy_GROF_OAGG`: p_dataCopy(RSS, "GROF", OAGG): a product aggregate's gross production, the sum over its rows.

```gams
p_dataCopy(RSS,"GROF",OAGG,%1)     = SUM(R_T_OAGG(OAGG,ROWS), data(RSS,"GROF",ROWS,%1));
```

Departures from CAPRI: none (the model sums it where all of the aggregate's rows are in quantity: eaa_aggregates).

<a id="e3"></a>
## p_dataCopy (l. 55)

CAPRI-MOD: `capri_mod/coupling/equations/aggreg_res_data.py`, `p_dataCopy_BALPOS_OAGG`: p_dataCopy(RSST, BALPOS, OAGG): a product aggregate's balance position (NETF here), the sum over its rows.

```gams
p_dataCopy(RSST,BALPOS,OAGG,%1)    = SUM(R_T_OAGG(OAGG,ROWS), data(RSST,BALPOS,ROWS,%1));
```

Departures from CAPRI: none (as p_dataCopy_GROF_OAGG).

<a id="e4"></a>
## p_dataCopy (l. 79)

CAPRI-MOD: `capri_mod/coupling/equations/aggreg_res_data.py`, `p_dataCopy_EAAG_OAGG`: p_dataCopy(RSS, "EAAG", OAGG): a product aggregate's value in the gross account, the sum over its rows'.

```gams
p_dataCopy(RSS,"EAAG",OAGG,%1)    = SUM(R_T_OAGG(OAGG,ROWS), data(RSS,"EAAG",ROWS,%1));
```

Departures from CAPRI: none.

<a id="e5"></a>
## p_dataCopy (l. 83-84)

CAPRI-MOD: `capri_mod/coupling/equations/aggreg_res_data.py`, `p_dataCopy_EAAG_EAAGA`: p_dataCopy(RSS, "EAAG", EAAGA): an aggregate of the economic accounts (TOOA, CRPA, ANIA, TOIA, CRPI, ANMI, RESI, PRMA, AGGA, RESA), the sum over its members: the rows and the product aggregates already summed (p_dataCopy holds both), and the product aggregates outside ROWS.

```gams
p_dataCopy(RSS,"EAAG",EAAGA,%1)   =   SUM(R_T_OAGG(EAAGA,ROWS),  p_dataCopy(RSS,"EAAG",ROWS,%1))
                                    + SUM(R_T_OAGG(EAAGA,OAGG) $ (not ROWS(OAGG)),  p_dataCopy(RSS,"EAAG",OAGG,%1));
```

Departures from CAPRI: none.

<a id="e6"></a>
## p_dataCopy (l. 90-91)

CAPRI-MOD: `capri_mod/coupling/equations/aggreg_res_data.py`, `p_dataCopy_UVAG_OAGG`: p_dataCopy(RSS, "UVAG", OAGG): a product aggregate's unit value, its value over its production (EUR per t); None where GROF is 0.

```gams
p_dataCopy(RSS,"UVAG",OAGG,%1) $ p_dataCopy(RSS,"GROF",OAGG,%1)
                             = p_dataCopy(RSS,"EAAG",OAGG,%1)/p_dataCopy(RSS,"GROF",OAGG,%1) * 1000.;
```

Departures from CAPRI: none.
