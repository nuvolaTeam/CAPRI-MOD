# supply/pmp_terms/impose_upper_bound_on_elasticity.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/supply/pmp_terms/impose_upper_bound_on_elasticity.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [19-34](#e1) | `p_pmpQuadTechn` | `capri_mod.supply.equations.impose_upper_bound_on_elasticity.p_pmpQuadTechn_dampening` | departure |

<a id="e1"></a>
## p_pmpQuadTechn (l. 19-34)

CAPRI-MOD: `capri_mod/supply/equations/impose_upper_bound_on_elasticity.py`, `p_pmpQuadTechn_dampening`: The dampened own-price elasticity of p_pmpQuadTechn(RU, QACT, A, A): an elasticity above p_elasHigh becomes min(8, sqrt(e) + p_elasHigh - sqrt(p_elasHigh)) (8: ELAS_CAP), the others pass (arrays).

```gams
    p_pmpQuadTechn(RU,QACT,A,A) $ (p_testElas(RU,QACT,A,"dampening","before") GT p_elasHigh(QACT))
    =
*       1./(MIN(8,sqrt(p_testElas(RU,QACT,A,"dampening","before"))+2.5)
*pw130319 (1) The previous original dampening formula is not dampening, but INCREASING the elasticity for 4.5<p_testelas(before)<4.66
*         (2) The hardcoded threshold is cumbersome to modify
*         => The following formula gives ALMOST the same results but solves issues #1 + #2:
      1./(MIN(8,sqrt(p_testElas(RU,QACT,A,"dampening","before"))+p_elasHigh(QACT)-sqrt(p_elasHigh(QACT)))
            * (1 $ (Not QCACT(QACT)) + (1. - 0.2 * SQRT(DATA(RU,QACT,"LEVL","Y")/ (DATA(RU,"ARAB","LEVL","Y") $ ((NOT (SAMEAS(QACT,"GRAE") or SAMEAS(QACT,"GRAI"))) and QCACT(QACT))
                                                                               + DATA(RU,"GRAS","LEVL","Y") $ (SAMEAS(QACT,"GRAE") or SAMEAS(QACT,"GRAI"))))) $ QCACT(QACT)))
*
*      --- the maximum of the costs, the land rents or
*          the revenues plus premiums, in average over the technologies
*          to mimick the initialization from estimated ones
*
        * p_revenues(RU,QACT,A)
                              / (DATA(RU,QACT,"LEVL","Y") *  p_technFact(RU,QACT,"LEVL",A));
```

Departures from CAPRI: the elasticity itself dampened (CAPRI sets the PMP term from it; the share term, 1 - 0.2 sqrt(the crop's share), and the revenues per level are capri_pmp.py's share_term and its build); a negative elasticity's root taken at 0.
