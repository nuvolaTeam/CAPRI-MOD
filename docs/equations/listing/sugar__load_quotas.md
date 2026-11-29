# sugar/load_quotas.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/sugar/load_quotas.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 3 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [41](#e1) | `p_SQuotas` | `capri_mod.pipeline.captrd.equations.load_quotas.p_SQuotas_before1999` | ported |
| [43-45](#e2) | `LOOP` | `capri_mod.pipeline.captrd.equations.load_quotas.p_SQuotas_fill` | ported |
| [49](#e3) | `p_SQuotas` | `capri_mod.pipeline.captrd.equations.load_quotas.p_SQuotas_QUTS` | ported |

<a id="e1"></a>
## p_SQuotas (l. 41)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_quotas.py`, `p_SQuotas_before1999`: p_SQuotas(MSALL, Quotas, years) before 1999: 1999's quota.

```gams
p_SQuotas(MSALL,Quotas,%1)  $ (CALYEA(%1) LT CALYEA("1999")) = p_SQuotas(MSALL,Quotas,"1999");
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.sugar_quotas).

<a id="e2"></a>
## LOOP (l. 43-45)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_quotas.py`, `p_SQuotas_fill`: p_SQuotas(MSALL, Quotas, SIMYY) where the year has none: the year before's (sequentially, a LOOP up to the last year of the run).

```gams
LOOP(SIMYY $ (CALYEA(SIMYY) LE SMAX(%1, CALYEA(%1))),
    p_SQuotas(MSALL,Quotas,SIMYY) $ (NOT p_SQuotas(MSALL,Quotas,SIMYY)) = p_SQuotas(MSALL,Quotas,SIMYY-1);
);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.sugar_quotas).

<a id="e3"></a>
## p_SQuotas (l. 49)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/load_quotas.py`, `p_SQuotas_QUTS`: p_SQuotas(MSALL, "QUTS", years): the A and B quotas summed.

```gams
p_SQuotas(MSALL,"QUTS",%1)  = p_SQuotas(MSALL,"QutB",%1) +p_SQuotas(MSALL,"QutA",%1) ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.sugar_quotas).
