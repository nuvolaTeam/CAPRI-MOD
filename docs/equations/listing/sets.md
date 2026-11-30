# sets.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/sets.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 2 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [5046-5052](#e1) | `IS_members` | `capri_mod.supply.equations.define_objc.IS_members` | ported |
| [5059-5067](#e2) | `IobjCont` | `capri_mod.supply.equations.define_objc.IobjCont` | ported |

<a id="e1"></a>
## IS_members (l. 5046-5052)

CAPRI-MOD: `capri_mod/supply/equations/define_objc.py`, `IS_members`: The members of IS(I), the inputs produced in the sector (fertilisers, feeds, young animals), as sets.gms declares them, from its text (the set is a literal list in CAPRI's code, not exported with sim_ini's sets).

```gams
*
    SET IS(I) Inputs intrasectorally produced /
*
        NITF,  PHOF , POTF,
*       Feedingsstuff + young animals
        FCER , FPRO , FENE , FMIL , FOTH , FGRA,  FCOM, FSGM, FMAI, FROO, FOFA, FSTR,
        ICAM,  ICAF,  IHEI , ICOW , IPIG , IBUL,  ILAM /;
```

Departures from CAPRI: none (the comment lines inside the list are skipped, as GAMS does).

<a id="e2"></a>
## IobjCont (l. 5059-5067)

CAPRI-MOD: `capri_mod/supply/equations/define_objc.py`, `IobjCont`: IobjCont(rows): the directly yield-dependent inputs IY, those of p_linObjeCont: every input but those produced in the sector (IS), the chicks (ICHI), water (IWAT) and the mitigation input (mitiI).

```gams
    SET IY(I) "Directly yield dependent inputs";
    IY(I) $ (NOT IS(I)) = YES;
    IY("ICHI")          = NO;
    IY(IWAT)            = NO;
    IY("mitiI")         = NO;

    SET IobjCont(rows) "yield dependent inputs captured in p_linObjeCont";
    IobjCont(IY)  = YES;
$ifi %PEST_DISAGG%==ON IobjCont(pesModDis) = no;
```

Departures from CAPRI: none (%PEST_DISAGG% off, the reference run's).
