# arm/widen_bounds.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/arm/widen_bounds.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [48-52](#e1) | `ProdFudge_` | `capri_mod.market.equations.market_model.dairy.ProdFudge_` | the module's |

<a id="e1"></a>
## ProdFudge_ (l. 48-52)

CAPRI-MOD: `capri_mod/market/equations/market_model/dairy.py`, `ProdFudge_`: ProdFudge_(RMS, XX1) (l. 2420-2432) for a dairy product of a region: its output, CAPRI's smooth max(q, 0) of the NQ output q (v_prodQuantNeg; DairyNQ_ writes it there where the lower bound is at most 0), with q0 the output at the calibration point; the mapping is ProcFudge_'s (processing.py), q + z (max(0, u) + log1p(exp(-|u|))) + 1e-11, u = -q / z, z = 0.01 min(1000, max(1e-11, q0)). CasADi.

```gams
  v_prodQuant.LO(RMS,XXX)     $ (      (abs(v_prodQuant.m(RMS,XXX)) gt 0.00)
                                    $  (    v_prodQuant.LO(RMS,XXX) eq v_prodQuant.L(RMS,XXX))
                                    $  (    v_prodQuant.LO(RMS,XXX) ne v_prodQuant.UP(RMS,XXX)))
*   prevent neg. values in MO for FRMI
   = v_prodQuant.L(RMS,XXX) - 10 * max(10,DATA(RMS,"Prod",XXX,"CUR"),abs(v_prodQuant.L(RMS,XXX)));
```

Departures from CAPRI: stated for the block in the module's docstring ([capri_mod/market/equations/market_model/dairy.py](#m-capri-mod-market-equations-market-model-dairy-py)).

## The modules' departures

The departures the modules' docstrings state for their blocks, for the entries above that state none of their own.

<a id="m-capri-mod-market-equations-market-model-dairy-py"></a>
### capri_mod/market/equations/market_model/dairy.py

Departures from CAPRI: the netput linear in z (CAPRI's NQ netput is linear in its normalised prices; the margins' change is linear in the price ratios) and solved with the raw milk, fat and protein prices as the unknowns (Newton steps, one where no output is near 0); the rows unscaled; the processing change of the products (ProcNQ_, audit M9) enters the fat and protein rows. ProdFudge_ applies to every product's output whose change is not exactly 0, where CAPRI applies it once arm/widen_bounds.gms has lowered the output's lower bound to 0 or below (after a solve in which the bound was binding). The block writes ProdFudge_ less its value at the calibration point plus Q0 (ProdFudge_smooth), so the output is Q0 + G z exactly (in double precision) above about 34 z, z = 0.01 min(1000, Q0), within a relative 1e-10 above 20 z and 5e-6 above 10 z, and floored near 0 where CAPRI's bound would bind (at 0 where CAPRI's is at 1e-11 kt); whether CAPRI's bound binds first at a positive level (its start bounds) is not modelled.
