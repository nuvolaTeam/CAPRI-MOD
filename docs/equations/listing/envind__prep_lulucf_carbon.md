# envind/prep_lulucf_carbon.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/prep_lulucf_carbon.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [58](#e1) | `data_CORF_t` | `capri_mod.environmental.equations.calc_lulucf_carbon.data_CORF_t` | ported |

<a id="e1"></a>
## data_CORF_t (l. 58)

CAPRI-MOD: `capri_mod/environmental/equations/calc_lulucf_carbon.py`, `data_CORF_t`: DATA(MSact, "CORF", CO2BIOfrom | CO2BIOto, t) at the simulation year: COCO2's correction factors (DATA2, loaded at the CRF years, prep_lulucf_carbon.gms l. 58, 65-66) summed over crfLst and divided by card(crfLst), a year without a record counting 0 (l. 204-205). corf_coco2 {(MSact, row, year): factor} (capri_data/2017/ environment/lulucf_corf_coco2.csv). Returns {(MSact, row): factor at t}.

```gams
execute_load "%results_in%\coco\coco2_output.gdx" p_coco=DATA2;
...
data(MSact,"CORF","CO2BIOto",crfYrs) $ (not data(MSact,"CORF","CO2BIOto",crfYrs) ) =p_coco(MSact,"coco2","CORF","CO2BIOto",crfYrs);
data(MSact,"CORF","CO2BIOfrom",crfYrs) $ (not data(MSact,"CORF","CO2BIOfrom",crfYrs) ) =p_coco(MSact,"coco2","CORF","CO2BIOfrom",crfYrs);
...
* Same problem for correction factor from coco2 => take data from crfLst:

 data(MSact,"CORF",rows,t) $ ((not data(MSact,"CORF",rows,t)) $ (sameas(rows,"Co2BioTo") or sameas(rows,"Co2BioFrom")))
   = sum(crfLst, data(MSact,"CORF",rows,crfLst) )/card(crfLst);
```

Departures from CAPRI: none.
