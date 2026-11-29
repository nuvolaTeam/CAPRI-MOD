# reports/def_cbalance.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/reports/def_cbalance.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [2100-2102](#e1) | `p_Cmtillrescov` | `capri_mod.environmental.equations.soil_erosion.p_Cmtillrescov` | ported |

<a id="e1"></a>
## p_Cmtillrescov (l. 2100-2102)

CAPRI-MOD: `capri_mod/environmental/equations/soil_erosion.py`, `p_Cmtillrescov`: p_Cmtillrescov(SRNUTS2): the product of the tillage, cover and residues factors (the fallows' base).

```gams
p_Cmtillrescov(SRNUTS2)= 1 ;
p_Cmtillrescov(SRNUTS2) $(p_CmFactorsData(SRNUTS2,"Ctillage")> 0)
               = p_CmFactorsData(SRNUTS2,"Ctillage") * p_CmFactorsData(SRNUTS2,"Ccover") * p_CmFactorsData(SRNUTS2,"Cresidues")
```

Departures from CAPRI: none.
