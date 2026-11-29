# envind/cover_crops.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/envind/cover_crops.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 3 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [309-311](#e1) | `p_catchCropShSAPM` | `capri_mod.supply.equations.cover_crops.p_catchCropShSAPM` | ported |
| [325-329](#e2) | `p_ccEfa` | `capri_mod.supply.equations.cover_crops.p_ccEfa` | ported |
| [348-349](#e3) | `p_ghgMiti` | `capri_mod.supply.equations.cover_crops.IniShare_WinterCov` | ported |

<a id="e1"></a>
## p_catchCropShSAPM (l. 309-311)

CAPRI-MOD: `capri_mod/supply/equations/cover_crops.py`, `p_catchCropShSAPM`: p_catchCropShSAPM(rs): SAPM 2016's cover-crop share of the arable land (p_tillageCover(srnuts2, "coverCrop") of dat/envind/tillageCover.gdx), turned into a share of the UAA with the crops other than grassland at "Y".

```gams
Parameter p_catchCropShSAPM16(rall,coverSet);
execute_load "%datdir%\envind\tillageCover.gdx" p_catchCropShSAPM16=p_tillageCover;
p_catchCropShSAPM(srnuts2) = p_catchCropShSAPM16(srnuts2,"coverCrop");
...
* transform from per arable to per uaar
p_catchCropShSAPM(rs) $ data(rs,"uaar","levl","y")
     = p_catchCropShSAPM(rs) * sum(mcact $ ((not sameas(mcact,"grae")) and (not sameas(mcact,"grai"))),data(rs,mcact,"levl","y"))
      / data(rs,"uaar","levl","y");
```

In CAPRI-MOD's notation: s = c x sum_{c not GRAE, GRAI} L_c / UAAR where UAAR. Departures from CAPRI: none.

Departures from CAPRI: none.

<a id="e2"></a>
## p_ccEfa (l. 325-329)

CAPRI-MOD: `capri_mod/supply/equations/cover_crops.py`, `p_ccEfa`: p_ccEfa(rs): the area declared as catch crops under the EFA 2015 (1000 ha, dat/envind/ccEfa.gdx) as a share of the UAA at "Y".

```gams
Parameter p_ccEfa(rall) area declared as catch crops under the efa 2015 in 1000 ha;

execute_load "%datdir%\envind\ccEfa.gdx" p_ccEfa;

p_ccEfa(rs) $ data(rs,"uaar","levl","y") = p_ccEfa(rs) / data(rs,"uaar","levl","y");
```

Departures from CAPRI: none.

<a id="e3"></a>
## p_ghgMiti (l. 348-349)

CAPRI-MOD: `capri_mod/supply/equations/cover_crops.py`, `IniShare_WinterCov`: p_ghgMiti(rs, "catc", "winterCov", "CO2SEQ", "IniShare"): the larger of the two shares (premCapMitTech off; the Nitrates Directive's minimum of l. 530-533 only with %NDtech% on, off in CAPRI's Green Deal runs).

```gams
* the initial share is the maximum of the area declared as cover crops under greening or SAPM
p_ghgMiti(rs,"catc","winterCov","CO2SEQ","IniShare") = max(p_catchCropShSAPM(rs),p_ccEfa(rs));
```

Departures from CAPRI: none.
