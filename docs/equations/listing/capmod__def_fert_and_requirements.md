# capmod/def_fert_and_requirements.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/capmod/def_fert_and_requirements.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [126](#e1) | `DATA` | `capri_mod.supply.equations.fertned.O_HP` | ported |

<a id="e1"></a>
## DATA (l. 126)

CAPRI-MOD: `capri_mod/supply/equations/fertned.py`, `O_HP`: The crop's main-output yield fertned uses (O_HP, kg per ha of the main output) in the simulation year.

```gams
DATA(RS,MCACT,"O_HP","Y") $ DATA(RS,MCACT,"LEVL","Y")  = 0;
```

Departures from CAPRI: none: the simulation year's form (O_HP zeroed by def_fert_and_requirements.gms l. 126 and rebuilt from the year's yield).
