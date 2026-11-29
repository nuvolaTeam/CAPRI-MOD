# policy/aggreg_ppepay.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/policy/aggreg_ppepay.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 2 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [75-77](#e1) | `p_premPaym` | `capri_mod.policy.equations.aggreg_ppepay.p_premPaym_PREMDATA_MS` | departure |
| [109-110](#e2) | `p_premPaym` | `capri_mod.policy.equations.aggreg_ppepay.p_premPaym_Total_PRME` | departure |

<a id="e1"></a>
## p_premPaym (l. 75-77)

CAPRI-MOD: `capri_mod/policy/equations/aggreg_ppepay.py`, `p_premPaym_PREMDATA_MS`: p_premPaym(MSAGG, PPPACT, PSDPAY, PREMDATA) (here PRME over all schemes): a member state's premium of an activity, its units' level-weighted average (sequences over the units with a level, in the same order); None where the sum is 0 or the member state has no level.

```gams
p_premPaym(MSAGG,PPPACT,PSDPAY,PREMDATA) $ (p_premPaym(MSAGG,PPPACT,PSDPAY,"PRMD") and (p_dataCopy(MSAGG,PPPACT,"LEVL","Y") GT eps) and NTSLVL)
    = sum(MAP_RR(MSAGG,SRNUTS1) $ p_premPaym(SRNUTS1,PPPACT,PSDPAY,"PRMD"),
             p_premPaym(SRNUTS1,PPPACT,PSDPAY,PREMDATA)*p_dataCopy(SRNUTS1,PPPACT,"LEVL","Y"))/p_dataCopy(MSAGG,PPPACT,"LEVL","Y");
```

In CAPRI-MOD's notation: P_ms = sum_r P_r L_r / sum_r L_r. Departures from CAPRI: the member state's average taken from its units directly (CAPRI's through NUTS 1, l. 62-64: the same weights), over the premium summed over the schemes (DATA PRME, l. 102-103) and the units' levels (the member state's level their sum).

Departures from CAPRI: the member state's average taken from its units directly (CAPRI's through NUTS 1, l. 62-64: the same weights), over the premium summed over the schemes (DATA PRME, l. 102-103) and the units' levels (the member state's level their sum).

<a id="e2"></a>
## p_premPaym (l. 109-110)

CAPRI-MOD: `capri_mod/policy/equations/aggreg_ppepay.py`, `p_premPaym_Total_PRME`: p_premPaym(RU, "Total", PSDPAY, "PRME"): a unit's payments of a scheme, million EUR: the sum over its activities with a PRMD of PRME x the level / 1000 (sequences in the same order).

```gams
p_premPaym(RU,"Total",PSDPAY,"PRME") = sum(PPPACT $ p_premPaym(RU,PPPACT,PSDPAY,"PRMD"),
            p_premPaym(RU,PPPACT,PSDPAY,"PRME") *p_dataCopy(RU,PPPACT,"LEVL","Y")) * 0.001;
```

Departures from CAPRI: the x 0.001 on each term (the same value up to rounding).
