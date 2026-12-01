# fert/fertpar.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/fert/fertpar.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 2 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [259](#e1) | `p_nitrFact` | `capri_mod.supply.equations.fertpar.p_nitrFact_BioFix` | ported |
| [295-308](#e2) | `p_nfixRate_gras` | `capri_mod.supply.equations.fertpar.p_nitrFact_BioFix` | ported |

<a id="e1"></a>
## p_nitrFact (l. 259)

CAPRI-MOD: `capri_mod/supply/equations/fertpar.py`, `p_nitrFact_BioFix`: p_nitrFact(RS, crop, "BioFix"): the share of the crop's nutrient removal fixed biologically (e_BIOFIX, supply/supply_model.gms l. 1438-1461; NUTNED_'s need net of it, l. 1095-1137).

```gams
p_nitrFact(RS,MCACT,"BioFix")         =  p_nitrFact("RALL",MCACT,"BioFix");
```

Departures from CAPRI: none (the region's own FLEG share, 0 where CAPRI's DATA has none, since KNOWN_ISSUES K234).

<a id="e2"></a>
## p_nfixRate_gras (l. 295-308)

CAPRI-MOD: `capri_mod/supply/equations/fertpar.py`, `p_nitrFact_BioFix`: p_nitrFact(RS, crop, "BioFix"): the share of the crop's nutrient removal fixed biologically (e_BIOFIX, supply/supply_model.gms l. 1438-1461; NUTNED_'s need net of it, l. 1095-1137).

```gams
p_nfixRate_gras(MS) $ (NOT p_nfixRate_gras(MS)) = p_nitrFact("RALL","GRAE","BioFix");
p_nitrFact(MS,"OFAR","BioFix") $ p_nfixRate_gras(MS) =  p_nfixRate_gras(MS) * (1.-%data%(MS,"FLEG","LEVL","BAS"))
                             + p_nitrFact("RALL","FLEG","BioFix") *     %data%(MS,"FLEG","LEVL","BAS");
p_nitrFact(MS,GRSACT,"BioFix") $ p_nfixRate_gras(MS) =  p_nfixRate_gras(MS);
p_nitrFact(RS,"OFAR","BioFix") $ sum(map_rr(ms,rs),p_nfixRate_gras(ms)) =  sum(map_rr(ms,rs),p_nfixRate_gras(ms) * (1.-%data%(RS,"FLEG","LEVL","BAS"))
                             + p_nitrFact("RALL","FLEG","BioFix") *     %data%(RS,"FLEG","LEVL","BAS"));
p_nitrFact(RS,GRSACT,"BioFix") $ sum(map_rr(ms,rs),p_nfixRate_gras(ms))  =    sum(map_rr(ms,rs),p_nfixRate_gras(ms));
```

Departures from CAPRI: none (the region's own FLEG share, 0 where CAPRI's DATA has none, since KNOWN_ISSUES K234).
