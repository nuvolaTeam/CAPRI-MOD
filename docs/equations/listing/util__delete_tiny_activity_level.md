# util/delete_tiny_activity_level.gms

Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is quoted from CAPRI star 3.0 (gams/util/delete_tiny_activity_level.gms), its line numbers the docstrings' (checked by tools/refactor/check_gams_quotes.py). 1 quoted blocks, 0 of them equations; 0 with a departure stated. The equations and their design are the work of the CAPRI developers (the CAPRI Network, www.capri-model.org).

| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |
|---|---|---|---|
| [7-28](#e1) | `p_problem3D` | `capri_mod.projection.equations.year_data.trends.delete_tiny_activity_level` | ported |

<a id="e1"></a>
## p_problem3D (l. 7-28)

CAPRI-MOD: `capri_mod/projection/equations/year_data/trends.py`, `delete_tiny_activity_level`: Activity levels below tol (less than 1 ha or head) deleted with their coefficients; the region's gross production of their inputs and outputs re-computed; and the member states' levels, gross production and coefficients re-aggregated where a region's changed. Returns CAPRI's p_problem3D (the cells flagged).

```gams
    p_problem3D(ru,mpact,"levl") $ [(DATA(ru,mpact,"levl","%POS%") gt 0) and DATA(ru,mpact,"levl","%POS%") lt %tol%] = 1;
    p_problem3D(ru,"GROF",io) $ sum(mpact $ (pact_to_io(mpact,io) and p_problem3D(ru,mpact,"levl")), 1) = 1;

    DATA(ru,mpact,"levl","%POS%") $ p_problem3D(ru,mpact,"levl") = 0;
    DATA(ru,mpact,io,"%POS%") $ p_problem3D(ru,mpact,"levl") = 0;

*   The following corrections following the deletion of tiny levels seem necessary, but provoke problems
*   It seems like IO coefficients are missing in some cases, so that re-computing GROF becomes impossible here.
    DATA(ru,"grof",io,"%POS%") $ p_problem3D(ru,"GROF",io)
      = sum(mpact $ pact_to_io(mpact,io), data(ru,mpact,"levl","%POS%") * data(ru,mpact,io,"%POS%")) / 1000;

    DATA(ms,mpact,"levl","%POS%") $ sum(map_rr(ms,ru), p_problem3D(ru,mpact,"levl"))
      = sum(map_rr(ms,ru), DATA(ru,mpact,"levl","%POS%"));

    DATA(ms,"GROF",IO,"%POS%") $ sum(map_rr(ms,ru), p_problem3D(ru,"GROF",io))
      = sum(map_rr(ms,ru), DATA(ru,"GROF",io,"%POS%"));

    DATA(ms,mpact,IO,"%POS%") $ [sum(map_rr(ms,ru), p_problem3D(ru,"GROF",io))
                            and data(ms,mpact,"levl","%POS%")
                            and pact_to_io(mpact,io)]
      = sum(map_rr(ms,ru), data(ru,mpact,"levl","%POS%") * data(ru,mpact,io,"%POS%"))
      / sum(map_rr(ms,ru), data(ru,mpact,"levl","%POS%"));
```

Departures from CAPRI: none.
