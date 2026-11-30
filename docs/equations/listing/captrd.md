# captrd.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/captrd.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 5 quoted blocks, 0 of them equations; 1 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [514-516](#e1) | `p_data` | `capri_mod.pipeline.captrd.equations.captrd.p_data_LanduseARTO` | departure |
| [579](#e2) | `p_data` | `capri_mod.pipeline.captrd.equations.captrd.p_data_DRMN_DRMX_BASM` | ported |
| [580](#e3) | `p_data` | `capri_mod.pipeline.captrd.equations.captrd.p_data_DRMN_DRMX_BASM` | ported |
| [897](#e4) | `p_data` | `capri_mod.pipeline.captrd.equations.captrd.p_data_LABH` | ported |
| [898](#e5) | `p_data` | `capri_mod.pipeline.captrd.equations.captrd.p_data_LABH` | ported |

<a id="e1"></a>
## p_data (l. 514-516)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/captrd.py`, `p_data_LanduseARTO`: p_data(Rest, LanduseARTO, "LEVL", Years): the land uses (not below zero) scaled to sum to ARTO.

```gams
p_data(Rest,LanduseARTO,"LEVL",Years) $ (SUM(LanduseARTO1,MAX(0,p_data(REst,LanduseARTO1,"LEVL",Years))) $ p_data(REst,"ARTO","LEVL",Years))
    = MAX(0,p_data(REst,LanduseARTO,"LEVL",Years)) * p_data(REst,"ARTO","LEVL",Years)
    / SUM(LanduseARTO1,MAX(0,p_data(REst,LanduseARTO1,"LEVL",Years)));
```

Departures from CAPRI: the port multiplies by ARTO's share, CAPRI by ARTO and then divides (the last digit may differ); the domain condition in the caller (prepare.load_fixes).

<a id="e2"></a>
## p_data (l. 579)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/captrd.py`, `p_data_DRMN_DRMX_BASM`: p_data(Rest, AACT, "DRMN" / "DRMX", "BASM"): the daily dry matter bound times the days.

```gams
p_data(Rest,AACT,"DRMN","BASM")         = DATA2(Rest,AACT,"DRMN","Y") * DATA2(Rest,AACT,"DAYS","Y");
```

Departures from CAPRI: none in the arithmetic; the selection in the caller (prepare.load_basm).

<a id="e3"></a>
## p_data (l. 580)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/captrd.py`, `p_data_DRMN_DRMX_BASM`: p_data(Rest, AACT, "DRMN" / "DRMX", "BASM"): the daily dry matter bound times the days.

```gams
p_data(Rest,AACT,"DRMX","BASM")         = DATA2(Rest,AACT,"DRMX","Y") * DATA2(Rest,AACT,"DAYS","Y");
```

Departures from CAPRI: none in the arithmetic; the selection in the caller (prepare.load_basm).

<a id="e4"></a>
## p_data (l. 897)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/captrd.py`, `p_data_LABH`: p_data(Rest, "GROF", "LABH", YEARS and BASM): the household labour, total less hired.

```gams
p_data(Rest,"GROF","LABH",YEARS)  = p_data(Rest,"GROF","LABO",YEARS) - p_data(Rest,"GROF","LABN",YEARS);
```

Departures from CAPRI: none in the arithmetic; the selection in the caller (prepare.labour_household).

<a id="e5"></a>
## p_data (l. 898)

CAPRI-MOD: `capri_mod/pipeline/captrd/equations/captrd.py`, `p_data_LABH`: p_data(Rest, "GROF", "LABH", YEARS and BASM): the household labour, total less hired.

```gams
p_data(Rest,"GROF","LABH","BASM") = p_data(Rest,"GROF","LABO","BASM") - p_data(Rest,"GROF","LABN","BASM");
```

Departures from CAPRI: none in the arithmetic; the selection in the caller (prepare.labour_household).
