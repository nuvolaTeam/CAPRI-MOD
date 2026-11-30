# captrd/release_comi_yields.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd/release_comi_yields.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 3 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [24-29](#e1) | `V_EstV_lo_COMI_release` | `capri_mod.pipeline.captrd.equations.release_comi_yields.V_EstV_lo_COMI_release` | ported |
| [31-36](#e2) | `V_EstV_up_COMI_release` | `capri_mod.pipeline.captrd.equations.release_comi_yields.V_EstV_up_COMI_release` | ported |
| [39-45](#e3) | `V_EstV_LOSF_COMI_release` | `capri_mod.pipeline.captrd.equations.release_comi_yields.V_EstV_LOSF_COMI_release` | ported |

<a id="e1"></a>
## V_EstV_lo_COMI_release (l. 24-29)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/release_comi_yields.py`, `V_EstV_lo_COMI_release`: V_EstV.LO of a milk yield at its lower bound with a multiplier: x (1 - 1e-4 n)^n.

```gams
V_EstV.LO(Rest,S_ColsEst,"COMI",exAnte) $ (  P_DATA(Rest,S_ColsEst,"COMI","nObs")
                                           $ v_estV.M(Rest,S_ColsEst,"COMI",exAnte)
                                           $ (v_estV.LO(Rest,S_ColsEst,"COMI",exAnte) eq v_estV.L(Rest,S_ColsEst,"COMI",exAnte))
                                           $ PACT_TO_Y(S_ColsEst,"COMI"))

    = V_EstV.LO(Rest,S_ColsEst,"COMI",exAnte) * (1 - (0.0001 * nRepeatedSolves(%REGIOND%)))**nRepeatedSolves(%REGIOND%);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._release_comi).

<a id="e2"></a>
## V_EstV_up_COMI_release (l. 31-36)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/release_comi_yields.py`, `V_EstV_up_COMI_release`: V_EstV.UP of a milk yield at its upper bound with a multiplier: x (1 + 1e-4 n)^n.

```gams
V_EstV.UP(Rest,S_ColsEst,"COMI",exAnte) $ (  P_DATA(Rest,S_ColsEst,"COMI","nObs")
                                           $ v_estV.M(Rest,S_ColsEst,"COMI",exAnte)
                                           $ (v_estV.UP(Rest,S_ColsEst,"COMI",exAnte) eq v_estV.L(Rest,S_ColsEst,"COMI",exAnte))
                                           $ PACT_TO_Y(S_ColsEst,"COMI"))

    = V_EstV.UP(Rest,S_ColsEst,"COMI",exAnte) * (1 + (0.0001 * nRepeatedSolves(%REGIOND%)))**nRepeatedSolves(%REGIOND%);
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._release_comi).

<a id="e3"></a>
## V_EstV_LOSF_COMI_release (l. 39-45)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/release_comi_yields.py`, `V_EstV_LOSF_COMI_release`: V_EstV.UP and .LO of milk's losses with a multiplier after five tries: x 1.005^n and x 0.995^n. Returns (lo, up).

```gams
v_estV.UP(Rest,"LOSF","COMI",exAnte) $ (p_data(Rest,"LOSF","COMI","nObs")
                                        and  (nRepeatedSolves(%REGIOND%) gt 5) and v_estV.M(Rest,"LOSF","COMI",exAnte))
    = v_estV.UP(Rest,"LOSF","COMI",exAnte) * ( 1.005 ** nRepeatedSolves(%REGIOND%) );

v_estV.LO(Rest,"LOSF","COMI",exAnte) $ (p_data(Rest,"LOSF","COMI","nObs")
                                        and  (nRepeatedSolves(%REGIOND%) gt 5) and v_estV.M(Rest,"LOSF","COMI",exAnte))
    = v_estV.LO(Rest,"LOSF","COMI",exAnte) * ( 0.995 ** nRepeatedSolves(%REGIOND%) );
```

Departures from CAPRI: none in the arithmetic; the domain condition, the binding bounds and the loops in the caller (estimate_nlp._release_comi).
