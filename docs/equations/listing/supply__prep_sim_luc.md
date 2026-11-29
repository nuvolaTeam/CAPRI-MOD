# supply/prep_sim_luc.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/supply/prep_sim_luc.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 2 quoted blocks, 0 of them equations; 2 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [587-593](#e1) | `v_actLevl_bounds_foreOlndArtif` | `capri_mod.supply.equations.prep_sim_luc.v_actLevl_bounds_foreOlndArtif` | departure |
| [599-605](#e2) | `v_actLevl_lo_floor` | `capri_mod.supply.equations.prep_sim_luc.v_actLevl_lo_floor` | departure |

<a id="e1"></a>
## v_actLevl_bounds_foreOlndArtif (l. 587-593)

CAPRI-MOD: `capri_mod/supply/equations/prep_sim_luc.py`, `v_actLevl_bounds_foreOlndArtif`: (v_actLevl.LO, v_actLevl.UP)(regions, foreOlndArtif, "T"): a land type's bounds, L0 - min(a L0, b ARTO) to L0 + min(9 L0, 0.35 ARTO) (a 0.9 and b 0.35, Corsica 0.98 and 0.75; ARTO the region's total area).

```gams
v_actLevl.LO(%REGIONS%,foreOlndArtif,"T") = v_actLevl.L(%REGIONS%,foreOlndArtif,"T")
                                          - min((.9+0.08 $ sameas(%REGIONS%,"FR830000"))*v_actLevl.L(%REGIONS%,foreOlndArtif,"T"),
                                                (.35+0.4 $ sameas(%REGIONS%,"FR830000"))*%data%(%REGIONS%,"arto","levl","y"));

v_actLevl.up(%REGIONS%,foreOlndArtif,"T") = v_actLevl.L(%REGIONS%,foreOlndArtif,"T")
                                          + min(9*v_actLevl.L(%REGIONS%,foreOlndArtif,"T"),
                                                .35*%data%(%REGIONS%,"arto","levl","y"));
```

Departures from CAPRI: L0 the base areas (CAPRI's current levels: the same at the start); the land classes' bounds of l. 578-584 (CROP, GRSLND) not ported.

<a id="e2"></a>
## v_actLevl_lo_floor (l. 599-605)

CAPRI-MOD: `capri_mod/supply/equations/prep_sim_luc.py`, `v_actLevl_lo_floor`: v_actLevl.lo(REGIONS, "FORE" or "ARTIF", "T") under the landscape floor: forest at least 0.99 of its base, the artificial land 0.997 (share: LUC_FORE_FLOOR, LUC_ARTIF_FLOOR).

```gams
        v_actLevl.lo(%REGIONS%,"FORE","T") $ ( DATA(%REGIONS%,"FALL","FLOOR","Y") $ v_actLevl.L(%REGIONS%,"uaar","T")
                                             $ v_actLevl.range(%REGIONS%,"FORE","T") $ data(%REGIONS%,"fore","levl","y"))
*               usually only a 1% decline is considered plausible...
              = .99* data(%REGIONS%,"fore","levl","y") $ (not data(%REGIONS%,"FORE","FLOOR","y"))
*               but specific land use related policies (like support for carbn farming) might require other bounds
              + data(%REGIONS%,"FORE","FLOOR","y")            $ data(%REGIONS%,"FORE","FLOOR","y")
              ;
```

Departures from CAPRI: no FORE FLOOR of a scenario (none in the Green Deal).
