# envind/def_gascoeff.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/def_gascoeff.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [422-423](#e1) | `Resid` | `capri_mod.supply.equations.def_gascoeff.Resid` | not stated |

<a id="e1"></a>
## Resid (l. 422-423)

CAPRI-MOD: `capri_mod/supply/equations/def_gascoeff.py`, `Resid`: Resid(CROPO, FNUT): the nutrient of the crop residues left on the field per t of harvested material (kg per t).

```gams
Resid(CROPO,FNUT) $ (NINDEX(CROPO) AND ((NOT SUM(PACT_TO_Y(CERE,CROPO),1.)) OR SAMEAS(CROPO,"MAIZ")))
                                            = p_nutContCropOutput(cropo, fnut) / Nindex(cropo);
```

Departures from CAPRI: not stated in the docstring.
