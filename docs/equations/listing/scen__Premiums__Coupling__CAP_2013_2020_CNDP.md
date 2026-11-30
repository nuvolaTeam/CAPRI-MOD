# scen/Premiums/Coupling/CAP_2013_2020_CNDP.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/scen/Premiums/Coupling/CAP_2013_2020_CNDP.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [65-67](#e1) | `p_premDataE` | `capri_mod.policy.equations.cap_2013_2020_cndp.p_premDataE_PSGROUP` | departure |

<a id="e1"></a>
## p_premDataE (l. 65-67)

CAPRI-MOD: `capri_mod/policy/equations/cap_2013_2020_cndp.py`, `p_premDataE_PSGROUP`: p_premDataE(MS, SIMYY, psdpay_dcndp, psgroup): a decoupled complementary payment's rate per unit of its group, its ceiling x 1000 over the member state's level of the group's activities (the caller keeps a level above 0).

```gams
p_premDataE(MS,SIMYY,psdpay_dcndp,psgroup) $( SUM(PACT $ psg_to_a(psgroup,PACT), DATA(MS,PACT,"LEVL","Y"))  and psdpay_to_psgroup(psdpay_dcndp,psgroup))
                                             = p_premDataE(MS,SIMYY,psdpay_dcndp,"ceilval") * 1000
                                                  /SUM(PACT $ psg_to_a(psgroup,PACT), DATA(MS,PACT,"LEVL","Y") ) ;
```

Departures from CAPRI: with the year's ceiling (each data year's before the fill, so the last one's; the caller's) and the units' levels summed to the member state.
