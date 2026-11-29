# feed/feed_decl.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/feed/feed_decl.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [146-157](#e1) | `p_NutContManureKgM3` | `capri_mod.feed.equations.manure_output.state.p_NutContManureKgM3_per_kg_day` | ported |

<a id="e1"></a>
## p_NutContManureKgM3 (l. 146-157)

CAPRI-MOD: `capri_mod/feed/equations/manure_output/state.py`, `p_NutContManureKgM3_per_kg_day`: The manure nutrient contents per kg of live weight and day (CATTLE, SOWS, PIGF, POULTRY) from CAPRI's contents per cubic metre (CATT, SWINE, POUL) and its manure volumes per animal.

```gams
  p_NutContManureKgM3("CATTLE",FOUT)   = p_NutContManureKgM3("CATT",FOUT) * 18./(500.*365.);
*
*  5 m3 per sow and year, here converted per kg lievweight and day
  p_NutContManureKgM3("SOWS" ,FOUT)   = p_NutContManureKgM3("SWINE",FOUT) * 5.  / (200.*365.+10.*15.*42.);
*
* 1.9 M3 per pork fattening stable place and year in Germany,
* typical slaughtered weight 90 kg
*
  p_NutContManureKgM3("PIGF" ,FOUT)    = p_NutContManureKgM3("SWINE",FOUT) * 1.9 / ( (90./0.78-20)*0.5 * 143. * 2.3 );
*
*  8 m3 per 100 laying hens, here converted per kg lievweight and day
  p_NutContManureKgM3("POULTRY",FOUT)  = p_NutContManureKgM3("POUL",FOUT) * 8./( 1.9*365.*100.);
```

In CAPRI-MOD's notation: c(CATTLE) = c(CATT) x 18 / (500 x 365), c(SOWS) = c(SWINE) x 5 / (200 x 365 + 10 x 15 x 42), c(PIGF) = c(SWINE) x 1.9 / ((90 / 0.78 - 20) x 0.5 x 143 x 2.3), c(POULTRY) = c(POUL) x 8 / (1.9 x 365 x 100), for MANN, MANP and MANK. Departures from CAPRI: none.

Departures from CAPRI: none.
