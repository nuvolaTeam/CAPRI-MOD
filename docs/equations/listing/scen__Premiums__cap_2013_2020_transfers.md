# scen/Premiums/cap_2013_2020_transfers.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/scen/Premiums/cap_2013_2020_transfers.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 3 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [89-90](#e1) | `p_cap_2013_2020_transfers_dp_rd` | `capri_mod.policy.equations.cap_2013_2020_transfers.p_cap_2013_2020_transfers_dp_rd` | ported |
| [98-101](#e2) | `LOOP` | `capri_mod.policy.equations.cap_2013_2020_transfers.p_cap_2013_2020_transfers_dp_rd_fill` | departure |
| [109-112](#e3) | `p_premDataE` | `capri_mod.policy.equations.cap_2013_2020_transfers.p_premDataE_natCeilCAP14` | departure |

<a id="e1"></a>
## p_cap_2013_2020_transfers_dp_rd (l. 89-90)

CAPRI-MOD: `capri_mod/policy/equations/cap_2013_2020_transfers.py`, `p_cap_2013_2020_transfers_dp_rd`: p_cap_2013_2020_transfers_dp_rd("abs", MS, SIMYYY): the money transferred to pillar 2, the national ceiling x the percentage / 100.

```gams
p_cap_2013_2020_transfers_dp_rd("abs",MS,SIMYYY)
    = p_natCapBudget(MS,"DPPIL1",SIMYYY) * p_cap_2013_2020_transfers_dp_rd("rel",MS,SIMYYY)/100;
```

Departures from CAPRI: none (p_natCapBudget's pillar 1 the national ceiling, l. 82).

<a id="e2"></a>
## LOOP (l. 98-101)

CAPRI-MOD: `capri_mod/policy/equations/cap_2013_2020_transfers.py`, `p_cap_2013_2020_transfers_dp_rd_fill`: p_cap_2013_2020_transfers_dp_rd("abs", MS, SIMYY) of a year up to the simulation year without a transfer: the year before's (None where neither has one).

```gams
LOOP(SIMYY $ [(calyea(SIMYY) GT 2005) AND (calyea(SIMYY) LE SMAX(SIMY,calyea(SIMY)))],

    p_cap_2013_2020_transfers_dp_rd("abs",MS,SIMYY) $ (NOT p_cap_2013_2020_transfers_dp_rd("abs",MS,SIMYY))
    = p_cap_2013_2020_transfers_dp_rd("abs",MS,SIMYY-1) ;
```

Departures from CAPRI: from the first year of the transfers' table (CAPRI's from 2006: no transfer before it).

<a id="e3"></a>
## p_premDataE (l. 109-112)

CAPRI-MOD: `capri_mod/policy/equations/cap_2013_2020_transfers.py`, `p_premDataE_natCeilCAP14`: p_premDataE(MS, SIMYY, "natCeilCAP14", "CEILVAL") after the transfer: the national ceiling less the money moved to pillar 2, at least 0.

```gams
p_premDataE(MS,SIMYY,"natCeilCAP14","CEILVAL") $ p_premDataE(MS,SIMYY,"natCeilCAP14","CEILVAL")
    = MAX[0, p_premDataE(MS,SIMYY,"natCeilCAP14","CEILVAL")
           - p_cap_2013_2020_transfers_dp_rd("abs",MS,SIMYY)
           + p_cap_2013_2020_transfers_rd_dp("abs",MS,SIMYY)];
```

Departures from CAPRI: the transfer from pillar 2 left out (0, see the module).
