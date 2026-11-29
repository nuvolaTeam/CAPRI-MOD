# policy/reformsugarquotas.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/policy/reformsugarquotas.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 6 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [82-84](#e1) | `p_squotas` | `capri_mod.pipeline.captrd.equations.reformsugarquotas.p_squotas_reform` | ported |
| [84](#e2) | `p_squotas` | `capri_mod.pipeline.captrd.equations.reformsugarquotas.p_squotas_quts` | ported |
| [89-90](#e3) | `p_PPSQRenounce` | `capri_mod.pipeline.captrd.equations.reformsugarquotas.p_PPSQ_cumulated` | ported |
| [92-107](#e4) | `%2` | `capri_mod.pipeline.captrd.equations.reformsugarquotas.p_data_quotas_suga` | ported |
| [133-134](#e5) | `%2` | `capri_mod.pipeline.captrd.equations.reformsugarquotas.p_data_quotas_suga_small` | ported |
| [139-142](#e6) | `%2` | `capri_mod.pipeline.captrd.equations.reformsugarquotas.p_data_quotas_suga_no_quota` | departure |

<a id="e1"></a>
## p_squotas (l. 82-84)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/reformsugarquotas.py`, `p_squotas_reform`: p_squotas(msall, "quta" / "qutb" / "quts", simyy) from 2006: the B quota moved into A, B kept at 0.001 where there is an A quota. Returns (A, B or None where A is zero: no record).

```gams
p_squotas(msall,"quta",simyy) $ (calyea(simyy) GE calyea("2006")) = p_squotas(msall,"quta",simyy) + p_squotas(msall,"qutb",simyy);
p_squotas(msall,"qutb",simyy) $ ((calyea(simyy) GE calyea("2006")) AND p_squotas(msall,"quta",simyy)) = 0.001;
p_squotas(MSALL,"quts",simyy1) = p_squotas(MSALL,"quta",simyy1) + p_squotas(MSALL,"qutb",simyy1);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.sugar_quotas).

<a id="e2"></a>
## p_squotas (l. 84)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/reformsugarquotas.py`, `p_squotas_quts`: p_squotas(MSALL, "quts", simyy1): the A and B quotas summed, on the years of the run.

```gams
p_squotas(MSALL,"quts",simyy1) = p_squotas(MSALL,"quta",simyy1) + p_squotas(MSALL,"qutb",simyy1);
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.sugar_quotas).

<a id="e3"></a>
## p_PPSQRenounce (l. 89-90)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/reformsugarquotas.py`, `p_PPSQ_cumulated`: p_PPSQRenounce / p_PPSQCBuyBack(MSALL, %lY%): the renunciation or the buy-back cumulated up to the year.

```gams
p_PPSQRenounce(MSALL,%lY%) = SUM(simyy $ (calyea(simyy) LE calyea(simyy1)), p_PPSQRenounce(MSALL,simyy));
p_PPSQCBuyBack(MSALL,%lY%) = SUM(simyy $ (calyea(simyy) LE calyea(simyy1)), p_PPSQCBuyBack(MSALL,simyy));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.sugar_quotas).

<a id="e4"></a>
## %2 (l. 92-107)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/reformsugarquotas.py`, `p_data_quotas_suga`: p_data(MSALL, quotas, "suga", simyy1): the quota plus the buy-back, less the renunciation and the withdrawals, distributed over the A and B quotas by their shares; at least 0.0001 (where there is a quota).

```gams
    %2(MSALL,quotas,"suga",simyy1) $ p_squotas(MSALL,"quts",simyy1) = max(0.0001,

*   Basic quotas...
          p_squotas(MSALL,quotas,simyy1)

*   ...plus C buy-back...
        + ( p_PPSQCBuyBack(MSALL,%lY%)

*   ...minus accumulated renunciation...
          - p_PPSQRenounce(MSALL,%lY%)

*   ...minus temporary withdrawals of commission...
          - p_PPSQWithdraw(MSALL,simyy1))

*   ...distributed proportionally over A and B quotas.
        * p_squotas(MSALL,quotas,simyy1)/p_squotas(MSALL,"quts",simyy1));
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.sugar_quotas).

<a id="e5"></a>
## %2 (l. 133-134)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/reformsugarquotas.py`, `p_data_quotas_suga_small`: p_data(MSALL, quotas, "suga", simyy1) of at most 1: near zero (1e-6) for the EU's members that year, else none.

```gams
%2(MSALL,quotas,"suga",simyy1) $ (%2(MSALL,quotas,"suga",simyy1) Le 1)
   = 1.E-6 $ MAP_RRT("EU",MSALL,SIMYY1)  ;
```

Departures from CAPRI: none in the arithmetic; the domain condition and the loops over the sets in the caller (policy.sugar_quotas).

<a id="e6"></a>
## %2 (l. 139-142)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/reformsugarquotas.py`, `p_data_quotas_suga_no_quota`: p_data(MSALL, quotas, "suga", simyy1) from 2017 under an Aglink version without sugar quotas (noSugQuotaAglinkVersion, %expost% off): none.

```gams
 %2(MSALL,quotas,"suga",simyy1) $ ((calyea(simyy1) ge calyea("2017")) $ sum(sameas(curAglinkVersion,noSugQuotaAglinkVersion),1))
    = 0
$ifi %MODE%==CAPMOD + eps
    ;
```

Departures from CAPRI: the + eps of %MODE%==CAPMOD (l. 141) is not CAPTRD's; the domain condition in the caller (policy.sugar_quotas).
