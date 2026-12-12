"""The market supply Hessian measured on the supply models (CAPRI's simu_calibration_to_supply: price shocks, the split by member state, the pending measurements).

CAPRIModel's methods, moved unchanged from capri_mod/model.py (the refactor's split into block mixins,
docs/dev/ARCHITECTURE_REFACTOR.md); the module-level names they use are model's, given to this
module once model is loaded (capri_mod.coupling.inject); the annotations are not evaluated.
"""
from __future__ import annotations

from capri_mod import runlog as _runlog

import functools as _functools
import hashlib as _hashlib
from pathlib import Path as _Path
from capri_mod import statekit as _cst   # the state objects' helpers
from capri_mod.data import inputs as _inputs_h
from capri_mod.paths import DATA_DIR

#: the packages whose code cannot change the supply models' price response: the market, the tests, the CAPTRD pipeline
_NOT_SUPPLY_CODE = ("market", "tests", "pipeline")


def _code_without_docstrings(source: str) -> str:
    """A Python file's syntax tree as text, without its comments (the tree has none) and its docstrings (a string
    statement first in a module, class or function body), positions left out: what the code does, not how it is
    written down."""
    import ast
    tree = ast.parse(source)
    for node in ast.walk(tree):
        body = getattr(node, "body", None)
        if (isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and body
                and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant)
                and isinstance(body[0].value.value, str)):
            node.body = body[1:] or [ast.Pass()]
    return ast.dump(tree, include_attributes=False)


@_functools.lru_cache(maxsize=1)
def supply_code_fingerprint() -> str:
    """A hash of the code that can change the supply models' price response: every .py file of capri_mod but the
    market's, the tests' and the CAPTRD pipeline's (path and syntax tree). Part of the cached Hessian's key since 30
    October 2026 (the project lead's decision): before, a change of that code reached the key only through a label added
    by hand, so a change that alters the price response without moving the base could reuse a stale Hessian. Any change
    of the code means one new measurement; since 12 December 2026 (the project lead) its comments and docstrings do not
    (the syntax tree without them, _code_without_docstrings; until then the files' text, a comment included)."""
    root = _Path(__file__).resolve().parents[1]
    h = _hashlib.sha1()
    for f in sorted(root.rglob("*.py")):
        rel = f.relative_to(root)
        if rel.parts[0] in _NOT_SUPPLY_CODE or "__pycache__" in rel.parts:
            continue
        h.update(str(rel).encode())
        h.update(_code_without_docstrings(f.read_text(encoding="utf-8")).encode())
    return h.hexdigest()[:16]


#: the data folders that cannot change the supply models' price response (the market's own data, the checks' references,
#: the schema and the documents)
_NOT_SUPPLY_DATA = ("market", "validation", "schema")


@_functools.lru_cache(maxsize=4)
def supply_data_fingerprint(data_dir=None) -> str:
    """A hash of the data that can change the supply models' price response: every CSV file under the run's data folder
    (capri_data when none is given) but the market's, the validation references' and the schema's (path and content).
    Part of the cached Hessian's key since 5 November 2026 (DEP-22): the 2030 feed PMP slopes changed the price
    response without moving the base totals the key already holds, so a Hessian measured on the old file would have
    been reused. Any change of those files means one new measurement."""
    root = _Path(data_dir) if data_dir else DATA_DIR
    h = _hashlib.sha1()
    for f in sorted(root.rglob("*.csv")):
        rel = f.relative_to(root)
        if any(part in _NOT_SUPPLY_DATA for part in rel.parts):
            continue
        h.update(str(rel).encode())
        h.update(f.read_bytes())
    return h.hexdigest()[:16]


def p_hessNQSupp_NEG_abort(ms_h, derived_rows=()):
    r"""CAPRI's check for negative own-price effects in the market supply Hessian: a member state's diagonal entry
    below 0 stops the run (CAPRI's abort, before the market model would). Checked on the rows CAPRI's p_hessNQSupp has:
    the supply models' own products and young animals; not the feed bulks' rows (FEEDBLK:, the feed use's response,
    CAPRI's feed_trd are columns only) and not the dairy products' rows, which the measurement derives from the milk
    delivered at fixed product shares (their "own-price" entry is milk's response to the product's price times the
    share: CAPRI's supply models produce no dairy products; KNOWN_ISSUES K198).

    CAPRI's GAMS (supply/calibrate_supply.gms l. 482-497):

        *     --- Check for negative diagonal elements on p_hessNqSupp that would trigger an abort in market1:
        *
              p_hessNQSupp(RMS,XX1,"NEG","CAL") $  ((p_hessNQSupp(RMS,XX1,XX1,"CAL") LT 0) $ sum(sameas(RMS,MS),1) )
                   = p_hessNQSupp(RMS,XX1,XX1,"CAL");

              if(SUM((RMS,XX1),p_hessNQSupp(RMS,XX1,"NEG","CAL")) $ sum(sameas(RMS,MS),1),
                 option p_hessNQSupp:3:3:1;

                 execute_unload "%results_out%\arm\chk_abort_neg_own_price_%system.fn%_%system.incline%.gdx" ;
                 abort "Negative own price effects found in %system.fp%%system.fn%.gms, line %system.incline%, look for XX1,'NEG' ",p_hessNQSupp;
        *pw      NOTE: If this abort happens:
        *              1) Check if UVAGs for items with negative own price effects are positive.
        *              2) If that's not the case activate debug_pricescen.gms in supply_model_thread.gms/run_experiments.gms to get the listing
        *              3) You can also try a different GAMS version. Newer gams versions tend to stuck in local optima in asynchronous mode (more efforts would be needed to clarify why)

              );

    ms_h: {member state: frame (rows x, columns y) of dq}; derived_rows: the dairy products' codes. Departures from
    CAPRI: none on the rows checked (exactly < 0); the rows that CAPRI's matrix does not have are not checked."""
    neg = []
    for ms, H in (ms_h or {}).items():
        for x in H.index:
            if x in derived_rows or str(x).startswith("FEEDBLK:") or x not in H.columns:
                continue
            v = float(H.at[x, x])
            if v < 0:
                neg.append((ms, x, v))
    if neg:
        raise RuntimeError("Negative own price effects found in the market supply Hessian (CAPRI's abort, "
                           "calibrate_supply.gms l. 482-497): " + ", ".join(f"{m} {x} {v:.3g}" for m, x, v in neg))


def p_netPutElas(q_scen, q_base, priceShock, yani_use=None):
    r"""CAPRI's simulated point elasticities of the supply models' net put per member state for one price experiment
    (the price of one product raised by %priceShockPercent%, every regional model re-solved; the elasticities CAPRI
    stores as p_elasSupp next to p_hessNqSupp in supply_elas_<...>.gdx, calibrate_supply.gms l. 503-514).

    CAPRI's GAMS (pricescen/reporting.gms l. 82-84, 98-104, 109-112):

          p_netPutElas(MS,ROWS,OM_OBJE_SCEN) $ (v_netPutQuant.l(MS,ROWS) and p_netPutScens(OM_OBJE_SCEN,MS,ROWS))
           = (p_netPutScens(OM_OBJE_SCEN,MS,ROWS)/v_netPutQuant.l(MS,ROWS) -1 ) * 100/%priceShockPercent%;
          ...
    *     --- special calulation for net export of young animals which is expressed relative to the average of supply+demand:
    *
          p_netPutElas(MS,OMYANI,OM_OBJE_SCEN) $ ((v_netPutQuant.l(MS,OMYANI) +2* v_youngAnimUse.l(MS,OMYANI)) GT eps)
           = ( p_netPutScens(OM_OBJE_SCEN,MS,OMYANI)-v_netPutQuant.l(MS,OMYANI) )
            /((v_netPutQuant.l(MS,OMYANI)+2*v_youngAnimUse.l(MS,OMYANI))*.5)     * 100/%priceShockPercent% ;
          ...
          p_netPutElas(MS,ROWS,OM_OBJE_SCEN)     $ ( abs(p_netPutElas(MS,ROWS,OM_OBJE_SCEN))     le 0.001) = 0;

    q_scen, q_base: the experiment's and the base's quantities (frames, member state x row: the market supply
    Hessian's rows, _market_supply_hessian's "bridged"); priceShock: the price's relative change (market.nq_price_shock,
    CAPRI's %priceShockPercent% / 100); yani_use: the base's young-animal use (member state x "YANI:<good>"; CAPRI's
    v_youngAnimUse), whose rows are the net balance (CAPRI's v_netPutQuant of OMYANI). Returns the frame of the
    elasticities (0 where CAPRI's conditions leave none).

    Departures from CAPRI: the rows are the Hessian's: the market product's marketed production, the supply models'
    production x CAPRI's PROD / GROF at the calibration point (bridge._marketed_supply, CAPRI's grofNEprod), where
    CAPRI's are the net put (production less seed and losses at a fixed share, prep_sim.gms l. 160-166, and less
    p_exoDemand; the same elasticity where p_exoDemand is 0), the young animals' net balance as CAPRI's, the feed bulks' use (CAPRI's net put
    of FEED_TRD is minus the feed use: the same ratio)."""
    import numpy as _np
    import pandas as _pd
    qs = q_scen.reindex(index=q_base.index, columns=q_base.columns).fillna(0.0)
    qb = q_base.astype(float)
    with _np.errstate(divide="ignore", invalid="ignore"):
        el = (qs / qb - 1.0) / float(priceShock)
        el = el.where((qb != 0.0) & (qs != 0.0), 0.0)
        for c in [c for c in qb.columns if str(c).startswith("YANI:")]:
            use = (yani_use[c].reindex(qb.index).fillna(0.0) if yani_use is not None and c in yani_use.columns
                   else _pd.Series(0.0, index=qb.index))
            den = qb[c] + 2.0 * use
            el[c] = ((qs[c] - qb[c]) / (den * 0.5) / float(priceShock)).where(den > 0.0, 0.0)
    el = el.replace([_np.inf, -_np.inf], 0.0).fillna(0.0)
    return el.where(el.abs() > 0.001, 0.0)


def p_hessNqSupp_yieldElas(own_prod, p_yieldElas, follows, price_rel):
    r"""CAPRI's yield term on the market supply Hessian's diagonal: its price experiments hold the yields, so it adds
    the yields' own-price response to the measured one (with market.hessian_yields "capri").

    CAPRI's GAMS (supply/calibrate_supply.gms l. 446-455):

          p_hessNqSupp(RMS,XXX,YYY,"CAL") $ sum(sameas(RMS,MS),1)
               = sum( sameas(RMS,MS),
                                               sum( (cap_to_trd(ROWS,XXX),OM_OBJE_SCEN) $ (cap_to_trd(OM_OBJE_SCEN,YYY) $ DATA(MS,"UVAG",OM_OBJE_SCEN,"Y")
                                                         $ (v_netPutQuant.l(MS,ROWS) or xxOMYani(XXX))),

                                                   [    ( p_netPutScens(OM_OBJE_SCEN,MS,ROWS) - v_netPutQuant.l(MS,ROWS) )
                                                      / ( DATA(MS,"UVAG",OM_OBJE_SCEN,"Y")*%priceShockPercent%/100 )

                                                        + sum(pact_to_y(mcact,rows), p_yieldElas(MS,mcact))  $ sameas(XXX,YYY)
                                                         *  v_netPutQuant.l(MS,ROWS)/DATA(MS,"UVAG",OM_OBJE_SCEN,"Y") ] * p_inflationFactor(MS)));

    own_prod: {crop: Series by country} of each crop's own product (kt; CAPRI's v_netPutQuant of the row, see
    p_netPutElas's departures); p_yieldElas: {crop: elasticity} (supply/yield_elas.gms; yield_price_elasticity.csv);
    follows: {crop: (market row, its share of the row's relative price change)}: the row's own crop with 1, durum in
    wheat's row with 0.5 (arm/set_prices.gms l. 57-61, model_price_follows.csv); price_rel: {row: the row's price
    relative to its reference at the measured state} (1 + the price signal; 1 at a baseline). Returns {(country, row):
    term} in the Hessian's units (kt per unit of the price ratio): p_yieldElas x share x production / price_rel.

    Departures from CAPRI: CAPRI's term is per supply row and price experiment (its WHEA sums the SWHE and DWHE rows
    over both experiments' prices); the model shocks one wheat price that moves durum's by half, so durum's term is the
    response of its yield to that. The units are the price ratio (CAPRI's EUR per t: / UVAG x p_inflationFactor)."""
    out = {}
    for c, (row, share) in follows.items():
        e = float(p_yieldElas.get(c, 0.0))
        q = own_prod.get(c)
        if e <= 0.0 or q is None:
            continue
        pr = float(price_rel.get(row, 1.0)) or 1.0
        for cc, v in q.items():
            v = float(v)
            if v and v == v:
                out[(cc, row)] = out.get((cc, row), 0.0) + e * float(share) * v / pr
    return out


class HessianBlock:
    def _measure_pending_hessian(self, pend) -> None:
        """The market supply Hessian of the baseline, measured at the baseline's start on calibrated models (the
        regional models solved once more at the reference prices first; K120; CAPRI's market calibration)."""
        from capri_mod.supply.supply_module import RegionalSupplyModel as _RSMh
        _RSMh.nlp_tol = float(self.nlp_tol_final)          # the baseline's solves after its loop
        try:
            _runlog.current().title("Market supply Hessian of the baseline (calibrate_supply.gms)")
            _t_h = time.time()
            self.market_module.par.supply_hessian = self._market_supply_hessian(pend["price_signal"], pend["supply_results"],
                                                                            pend["regions"])
            self.par.hessian_key = pend["key"]
            _runlog.current().log(f"Market supply Hessian of the baseline measured: {time.time() - _t_h:.0f} s")
        except Exception as _exc:
            warnings.warn(f"market supply Hessian not built ({_exc!r}); the market keeps its own-price "
                          "anticipation", RuntimeWarning, stacklevel=2)
            self.market_module.par.supply_hessian = None
            self.par.hessian_key = pend["key"]
            # recorded, so a run without CAPRI's market supply function shows it in its metadata (r131)
            self.res.market_supply_hessian_info = {"source": "failed", "error": repr(_exc)}

    def _market_supply_hessian(self, price_signal, supply_results, regions):
        """CAPRI's calibration of the market's supply functions to the supply models (supply/calibrate_supply.gms:
        193-508), on this baseline: per product y, the supply models' price of y is raised by 1% (sugar beet with sugar,
        durum with wheat, as the price signal moves them), every regional model re-solved, outputs bridged to the market
        products per member state; H[ms][x, y] = (Q_x(shocked) - Q_x(base)) / (change of y's price relative to base).
        The base is re-solved at the end, so the models leave as they came. Cached on disk by the base solution and
        settings (CAPRI stores it per baseline, supply_elas_*.gdx). Returns {"eu": DataFrame x by y, "ms": {ms: DataFrame}}."""
        import hashlib
        from pathlib import Path as _P
        regs = regions or list(self.data["areas"].index)
        sm = self.supply_module
        pol = dict(getattr(self.seen, "last_spol", {}) or {})
        sig0 = price_signal.copy()

        # young animals (CAPRI xxOmYani in p_hessNQSupp, calibrate_supply.gms l. 437-458): their net balance per country
        # is a row ("YANI:<good>") and their price a column, shocked as the products' are
        from capri_mod.supply.supply_module import young_animal_table as _yat
        yani_goods = sorted({g for rec in _yat().values() for g in rec})

        def bridged(res):
            q_ = self._bridge_supply_to_market(sm.aggregate_supply(res, by_country=True)).fillna(0.0)
            if yani_goods:
                yn = self._young_animal_net_by_country(res)
                for g in yani_goods:
                    q_["YANI:" + g] = pd.Series({cc: v.get(g, 0.0) for cc, v in yn.items()}).reindex(q_.index).fillna(0.0)
            # the supply models' feed bulks per country (kt; CAPRI calibrate_supply.gms l. 521-560: the bulks'
            # response to the prices, p_feedBlkElas of the market's feedBlk_; audit M4): rows "FEEDBLK:<bulk>"
            bk = {}
            for r_, res_ in res.items():
                cc_ = REGION_TO_COUNTRY.get(r_, r_)
                for _a, bl_ in (getattr(res_, "feed_t", None) or {}).items():
                    for b_, t_ in (bl_ or {}).items():
                        if b_ in self.FEED_BULKS:
                            bk[(cc_, b_)] = bk.get((cc_, b_), 0.0) + float(t_) / 1000.0
            for b_ in self.FEED_BULKS:
                q_["FEEDBLK:" + b_] = pd.Series({cc_: v_ for (cc_, bb_), v_ in bk.items() if bb_ == b_}
                                                ).reindex(q_.index).fillna(0.0)
            return q_
        q0 = bridged(supply_results)
        skip = bool(_settings().get("market.hessian_skip_unchanged"))
        # BEYOND CAPRI (market.hessian_method = "kkt"): the shocks' regional solutions from the KKT conditions at the
        # base solution recorded by the base re-solve (capri_regional_nlp.KKT_MODE)
        kkt = str(_settings().get("market.hessian_method")) == "kkt"
        if kkt and not skip:
            raise ValueError('market.hessian_method = "kkt" needs market.hessian_skip_unchanged = true (its base '
                             're-solve records the base points)')
        # the yields held in the price experiments, as CAPRI's, and its yield term on the diagonal
        # (market.hessian_yields "capri", 6 December 2026; p_hessNqSupp_yieldElas)
        fixed_y = str(_settings().get("market.hessian_yields")) == "capri"
        if fixed_y and not skip:
            raise ValueError('market.hessian_yields = "capri" needs market.hessian_skip_unchanged = true (the base is '
                             're-solved with the yields held, as the experiments)')
        from capri_mod.supply.supply_module import RegionalSupplyModel as _RSM_y
        from capri_mod.supply import capri_regional_nlp as _crn_h
        cols_y = [c for c in sig0.index if c in q0.columns and float(q0[c].clip(lower=0).sum()) > float(_settings().get("market.hessian_min_supply_kt"))]
        cols_y += [c for c in self.MARKET_SUPPLY_FEED_COLS if c in sig0.index and c not in cols_y]
        cols_y += ["YANI:" + g for g in yani_goods]
        # the feed bulks' prices held in the product experiments and one experiment per bulk, CAPRI's form
        # (market.hessian_feed_bulks "capri", a measurement for the comparison; KNOWN_ISSUES K266)
        bulk_capri = str(_settings().get("market.hessian_feed_bulks")) == "capri"
        if bulk_capri:
            cols_y += ["FEEDBLK:" + b_ for b_ in self.FEED_BULKS]
        key_src = (repr((sorted(regs), [round(float(v), 3) for v in q0.sum(axis=0).values], list(q0.columns),
                        [round(float(v), 6) for v in sig0.values], self.MARKET_SUPPLY_SHOCK,
                        bool(getattr(self, "use_manure_market", False)), str(getattr(self.par, "endotech_key", "")),
                        # the regional models' calibration (K58): a Hessian measured before the ridge fit is stale
                        "nlp",               # the supply form, when there were two (keeps the cached Hessians' keys)
                        # the PMP terms' source and, for CAPRI's, their year (the cached 2030 keys' "capri2030")
                        (lambda s_: f"capri{_inputs_h.sim_year()}" if s_ == "capri" else s_)(
                            str(getattr(self.supply_module, "pmp_source", "capri"))),
                        tuple(getattr(self.supply_module, "pmp_capri_parts", ())),
                        # capri-mod's own land-type terms (supply.land_terms "recipe"); CAPRI's keep the earlier keys
                        *((("land_terms", "recipe"),)
                          if str(getattr(self.supply_module, "land_terms", "capri")) == "recipe" else ()),
                        float(_settings().get("supply.nlp_cal_ridge")),
                        tuple(yani_goods),
                        # 28 October 2026 (the supply audit's finding S13, ARCHITECTURE_REFACTOR.md section 5.2): activities of a calibrated part without a positive own PMP term
                        # are held at their level; their price response changes, their base level does not, so the
                        # base totals above would not tell a Hessian measured before from one measured after
                        "held-without-own-term",
                        # 28 October 2026 (K79): the regional solves' jump check changes which local optimum is kept
                        ("nlp_jump_check", str(_settings().get("supply.nlp_jump_check"))),
                        # 29 October 2026 (K79): the gain the jump check needs to switch
                        ("nlp_jump_gain", str(_settings().get("supply.nlp_jump_gain"))),
                        # 29 October 2026 (K79): the warm start from the last solution as it is
                        "warm-start-last-solution",
                        # the supply models' rules that change their price response (24 October 2026: the supply audit's findings S6-S10, ARCHITECTURE_REFACTOR.md section 5.2)
                        # (the rules whose switches were removed 27 October 2026 keep their values' place, so the
                        # cached Hessians' keys stay valid)
                        tuple(str(_settings().get(k_)) if k_ else v_ for k_, v_ in (
                            ("", "capri"), ("", "True"),        # need per ha from yield as CAPRI; yield-dependent inputs
                            ("", "True"), ("supply.cap_greening", ""), ("supply.fert_slope_with_saving", ""),
                            ("", "True"), ("", "True"),         # fertiliser options' cost on purchases; catch crops
                            # 26 October 2026 (K75): the NLP form without the lagged fodder band rows
                            ("", "True"))),     # the fodder band rows, removed 27 October 2026
                        # the measurement: every shock from the baseline's state (24 October 2026)
                        "shocks-from-base",
                        # 29 October 2026 (audit M4): the feed bulks' rows recorded as well
                        "feedblk-rows")
                        # differences to the base re-solved from the same state, regions a shock does not reach not
                        # re-solved (27 October 2026, market.hessian_skip_unchanged; off: the key as before)
                        + (("base-resolved-skip-unchanged", "full-solve-state") if skip else ())
                        # IPOPT's linear solver (supply.nlp_linear_solver, 29-30 October 2026): another solver can end a
                        # non-convex region at another local optimum; MUMPS keeps the keys of before
                        + ((("linear-solver", str(_settings().get("supply.nlp_linear_solver")).lower()),)
                           if str(_settings().get("supply.nlp_linear_solver")).lower() != "mumps" else ())
                        # 29 October 2026: the shocks' solutions from the KKT conditions (beyond CAPRI)
                        + (("kkt-step",) if kkt else ())
                        # 6 December 2026: the yields held in the experiments, CAPRI's yield term on the diagonal
                        + ((("hessian-yields", "capri"),) if fixed_y else ())
                        # 8 December 2026 (K266): the feed bulks' prices held in the product experiments and the bulk
                        # columns (a measurement for the comparison)
                        + ((("hessian-feed-bulks", "capri"),) if bulk_capri else ())
                        # 21 November 2026 (K196): the fertiliser options' calibration leaves CAPRI's relSubs0 x
                        # costParLin at their initial share (the only form since its setting was retired on
                        # 23 November 2026; the key part kept, so the Hessians measured since 21 November stay valid)
                        + ("fert-option-relsubs0",)
                        # 23 November 2026 (DEP-14): the supply models' bulk prices as CAPRI's arm/set_prices.gms (the
                        # Laspeyres index; the code sits partly in the market package, outside supply_code_fingerprint)
                        + ("bulk-uvag-laspeyres",)
                        # 30 November 2026 (DEP-30): the fertiliser options' calibration in CAPRI's form ("capri",
                        # the default since 30 November 2026, has the key part; "model_value" keeps the key of before);
                        # the legume share's and the urea substitution's CAPRI form under the same setting (the same
                        # day) changed the supply code and legsh_option.csv, whose fingerprints below mark it
                        + ((("fert-option-cal", "capri"),)
                           if str(_settings().get("supply.fert_option_cal")) == "capri" else ())
                        # 30 November 2026: fertiliser timing on manure off (supply.fert_timing_manure; on, the
                        # default, the code's fingerprint marks it)
                        + ((("fert-timing-manure", "off"),)
                           if not bool(_settings().get("supply.fert_timing_manure")) else ())
                        # 1 December 2026 (DEP-9's G1): the cattle members' PMP block in CAPRI's form ("capri", the
                        # default, has the key part; "schur" the key of before)
                        + ((("cattle-member-pmp", "capri"),)
                           if str(_settings().get("supply.cattle_member_pmp")) == "capri" else ()))
                   # at a scenario's state (market.hessian_scenario_iter): its young-animal and member-state milk
                   # prices too (a baseline's key is unchanged)
                   + (repr((sorted((getattr(sm.seen, "yani_price_ratio", None) or {}).items()),
                            sorted((k_, sorted(v_.items())) for k_, v_ in (getattr(sm.seen, "yani_price_ratio_ms", None) or {}).items()),
                            sorted((getattr(sm.seen, "milk_price_dev_ms", None) or {}).items())))
                      if getattr(self.ev, "hessian_at_scenario", False) else ""))
        key_src += repr(("supply-code", supply_code_fingerprint()))
        key_src += repr(("supply-data", supply_data_fingerprint(getattr(self, "data_dir", None))))
        key = hashlib.sha1(key_src.encode()).hexdigest()[:16]
        cdir = _P(__file__).resolve().parents[2] / ".cache" / "market_supply_hessian"
        # Parquet (binary doubles, exact by construction). The Hessians cached as CSV before 27 October 2026 were
        # converted (read to the last digit, K82, and checked equal) and are no longer read
        cfile = cdir / f"{key}.parquet"
        if cfile.exists():
            from capri_mod import run_manifest
            run_manifest.note_read(cfile)              # the cached Hessian the run uses (run manifest)
            t = pd.read_parquet(cfile)
            ms_h = {ms: g.pivot(index="x", columns="y", values="dq").fillna(0.0) for ms, g in t.groupby("ms")}
            ms_h, eu, sup, blocks = self._split_hessian_ms(ms_h)
            # the point elasticities measured with it (p_netPutElas; none beside a Hessian cached before 6 December
            # 2026)
            efile = cdir / f"{key}.elas.parquet"
            if efile.exists():
                run_manifest.note_read(efile)
                self.res.market_supply_elas = pd.read_parquet(efile)
            else:
                self.res.market_supply_elas = None
            # "products" kept as before (the columns with a response here, the prices shocked when computed); both
            # counts named in either case (29 October 2026)
            self.res.market_supply_hessian_info = {"source": "cache", "file": str(cfile), "products": len(eu.columns),
                                               "prices_shocked": len(cols_y), "columns_with_response": len(eu.columns),
                                               "elasticities": str(efile) if efile.exists() else None}
            _cst.setdefault(self.res, "market_supply_hessian_log", []).append(dict(self.res.market_supply_hessian_info))
            _runlog.current().sub(f"Market supply Hessian read from the cache ({cfile.name}): {len(cols_y)} prices, "
                                  f"{len(eu.columns)} columns with a response")
            return {"eu": eu, "ms": ms_h, "sup": sup, "blocks": blocks}
        import time as _t
        import copy as _cp
        t0 = _t.time()
        # the step's log at the default level (the project lead, 24 November 2026: the step is a full-EU run's longest,
        # 22-42 minutes, and wrote two lines): what is measured, the base re-solve, the progress, the result
        _rl = _runlog.current()
        _n_yani = sum(1 for c in cols_y if c.startswith("YANI:"))
        _n_feed = sum(1 for c in cols_y if c in self.MARKET_SUPPLY_FEED_COLS)
        from capri_mod import THREAD_LIMITS as _thr
        _rl.sub(f"Market supply Hessian not in the cache (key {key}): measuring {len(cols_y)} price shocks "
                f"({len(cols_y) - _n_yani - _n_feed} products, {_n_feed} feed prices, {_n_yani} young animals) on "
                f"{len(regs)} regional models; threads " + ", ".join(f"{v} {__import__('os').environ.get(v, 'unset')}"
                                                                    for v in _thr))
        fb0 = getattr(sm.seen, "feed_bulk_ratio", None)
        # the rations' feed prices inside the regional models (seen.feed_prices, CAPRIModel._update_rations: the member
        # states' bulk price ratios on the feeds' base prices). Each shock sets them from its bulk ratios as the outer
        # loop does; until 10 November 2026 only the bulk ratios were set, so the feeding block bought its feed at the
        # base state's prices in every shock and the feed bulks' own price response (FEEDBLK rows) and the animals'
        # response to feed prices were missing from the Hessian
        fp0 = getattr(sm.seen, "feed_prices", None)
        rm_h = getattr(self.par, "ration_model", None) if fp0 is not None else None
        rows = []
        # every shock starts from the baseline's solution, and the models leave as they came: the regional NLPs' warm
        # starts and path state (_nlp_*) and the N-price loop's state are restored before each shock and after the
        # base re-solve. Chained warm starts let IPOPT end the base re-solve at another stationary point of the
        # non-convex problem (DE11, 24 October 2026: 12 kt off the baseline, and the next baseline from that state
        # 2% less wheat), so the scenario started from a state the baseline never had
        # the regional models' state: the warm-start fields (_nlp*) and everything else a solve leaves for the next one
        # (RegionalSupplyModel.SOLVE_STATE: the ammonia options' linearisation point, rations, splits, last solutions).
        # Until 27 October 2026 only the _nlp* fields were saved: each shock started from the state the previous shock
        # left (the ammonia options' point differed at 1e-36, rations and splits possibly more)
        # the _nlp* fields by their declared list (RegionalSupplyModel.NLP_STATE; the prefix "_nlp" until 2 November
        # 2026, the same set)
        # (the refactor of the supply's parameters and state: an entry is an attribute name or the path of a field in the model's state objects,
        # "sv.nlp_prev"; each field is copied on its own, as before, never a whole object)
        from capri_mod.supply import state as _st

        def _state_paths(mo_):
            nlp_ = tuple(getattr(type(mo_), "NLP_STATE", ()))
            if not skip:                                   # the measurement as before (cached Hessians keep their keys)
                return nlp_
            # with the solve's outputs the coupling reads from the model (COUPLING_READS, 24 November 2026: the last
            # shock's manure value was left for the baseline's manure pool market)
            return nlp_ + tuple(getattr(type(mo_), "SOLVE_STATE", ())) + tuple(getattr(type(mo_), "COUPLING_READS", ()))

        def _snapshot():
            _c = _cp.deepcopy if skip else _cp.copy
            mods = {r_: {k_: _c(_st.get_path(mo_, k_)) for k_ in _state_paths(mo_) if _st.has_path(mo_, k_)}
                    for r_, mo_ in sm._models.items()}
            return mods, {n_: _cp.deepcopy(_st.get_path_or(sm, n_)) for n_ in getattr(sm, "_PAR_STATE", ())}

        def _restore(snap):
            mods, par = snap
            for r_, d_ in mods.items():
                mo_ = sm._models.get(r_)
                if mo_ is None:
                    continue
                for k_ in _state_paths(mo_):
                    if k_ not in d_:
                        _st.del_path(mo_, k_)
                for k_, v_ in d_.items():
                    _st.set_path(mo_, k_, (_cp.deepcopy if skip else _cp.copy)(v_))
            for n_, v_ in par.items():
                if v_ is None:
                    _st.del_path(sm, n_)
                else:
                    _st.set_path(sm, n_, _cp.deepcopy(v_))
        _snap0 = _snapshot()
        yr0 = (getattr(sm.seen, "yani_price_ratio", None), getattr(sm.seen, "yani_price_ratio_ms", None),
               getattr(sm.seen, "yani_price_ratio_m", None))
        q_ref, n_skipped, n_solved = q0, 0, 0

        def _by_capri_ms(f_):
            """a frame by the model's country summed by CAPRI's member state (capri_ms: BE and LU -> BL000000)"""
            return f_.groupby(lambda c_: capri_ms(str(c_))).sum()
        # the base's young-animal use (CAPRI's v_youngAnimUse, the denominator of their elasticities, p_netPutElas)
        yuse_ref = self._young_animal_use_frame(supply_results, q0.index, yani_goods)
        erows = []
        verify = skip and __import__("os").environ.get("CAPRI_HESSIAN_SKIP_VERIFY", "") == "1"
        if skip:
            # the base re-solved from the baseline's state first, each region's first solve fingerprinted: a shock
            # whose first solve in a region has the same inputs (the region does not see the shocked price) would
            # repeat this base solve exactly, so the region is not re-solved and its base result is taken. The
            # differences are taken to this re-solved base: the shocks start from the same state, so a region a shock
            # does not reach contributes exactly 0 (before, the re-solve's departure from the baseline's own solution,
            # up to 0.04 kt in r161, entered every column)
            sm.seen.feed_bulk_ratio = fb0 if fb0 is not None else self.feed_bulk_price_ratios(sig0)
            sm.seen.feed_prices = fp0
            _restore(_snap0)
            sm.res.hess_fp, sm.res.hess_verify = {}, {}
            sm.seen.hess_probe = "record"
            if kkt:
                for mo_ in sm._models.values():
                    _st.discard(mo_.sv, "kkt_base")
                    _st.pop(mo_.res, "kkt_ipopt", None)
                _crn_h.KKT_MODE = "record"
            _t_b = time.time()
            _RSM_y.hess_fixed_yields = fixed_y
            try:
                res_b = sm.run(price_signals=sig0, policy_scenario=pol, regions=regs, verbose=False)
            finally:
                sm.seen.hess_probe = None
                _crn_h.KKT_MODE = None
                _RSM_y.hess_fixed_yields = False
            q_ref = bridged(res_b)
            yuse_ref = self._young_animal_use_frame(res_b, q_ref.index, yani_goods)
            sm.seen.hess_base_res = res_b
            _rl.sub(f"Market supply Hessian: the base re-solved in {time.time() - _t_b:.0f} s, its largest deviation "
                    f"from the baseline {float((q_ref - q0).abs().max().max()):.3g} kt")
        _RSM_y.hess_fixed_yields = fixed_y
        # the bulk prices of the measured state, held in the product experiments with market.hessian_feed_bulks "capri"
        fb_hold = fb0 if fb0 is not None else self.feed_bulk_price_ratios(sig0)
        try:
            _t_h0 = time.time()
            _h_floor = float(_settings().get("market.hessian_entry_floor"))   # Hessian entries below it are dropped
            for _k_y, y in enumerate(cols_y):
                if _k_y and _k_y % int(_settings().get("diagnostics.hessian_progress_every")) == 0:
                    _el = time.time() - _t_h0
                    _rl.sub(f"Market supply Hessian: {_k_y} of {len(cols_y)} price shocks done (last {cols_y[_k_y - 1]}), "
                            f"{_el:.0f} s, about {_el / _k_y * (len(cols_y) - _k_y):.0f} s to go; {n_skipped} of "
                            f"{n_solved} regional solves skipped (inputs unchanged)")
                sig = sig0.copy()
                if y.startswith("YANI:"):
                    # a young animal's price raised by the shock in every regional model (EU and Norway), the products'
                    # prices at the base
                    # (relative to its current price: 1 at a baseline, the scenario's at a scenario's state; Norway's models
                    # their own market's)
                    g_ = y[5:]
                    eu0 = {g: 1.0 for g in yani_goods}
                    eu0.update({g: float(v) for g, v in (yr0[0] or {}).items()})
                    dr = self.MARKET_SUPPLY_SHOCK * eu0.get(g_, 1.0)
                    sm.seen.yani_price_ratio = {**eu0, g_: eu0.get(g_, 1.0) + dr}
                    if yr0[1]:
                        sm.seen.yani_price_ratio_ms = {ms_: {**dict(d_), g_: float(dict(d_).get(g_, 1.0)) * (1.0 + self.MARKET_SUPPLY_SHOCK)}
                                                  for ms_, d_ in yr0[1].items()}
                        dr_ms = {ms_: self.MARKET_SUPPLY_SHOCK * float(dict(d_).get(g_, 1.0)) for ms_, d_ in yr0[1].items()}
                    else:
                        sm.seen.yani_price_ratio_ms, dr_ms = None, {}
                    sm.seen.yani_price_ratio_m = yr0[2]
                    fbr_ = self.feed_bulk_price_ratios(sig)
                elif y.startswith("FEEDBLK:"):
                    # CAPRI's experiment of a feed bulk (calibrate_supply.gms l. 193-198 over OM_OBJE, its feed_trd;
                    # l. 474-478): the bulk's price raised by the shock in every member state, the products' prices
                    # and the other bulks' at the base (market.hessian_feed_bulks "capri")
                    b_ = y[8:]
                    fbr_ = {k_: (float(v_) * (1.0 + self.MARKET_SUPPLY_SHOCK) if k_[1] == b_ else v_)
                            for k_, v_ in fb_hold.items()}
                    dr = self.MARKET_SUPPLY_SHOCK
                    dr_ms = {k_[0]: self.MARKET_SUPPLY_SHOCK * float(v_) for k_, v_ in fb_hold.items() if k_[1] == b_}
                    sm.seen.yani_price_ratio, sm.seen.yani_price_ratio_ms, sm.seen.yani_price_ratio_m = yr0
                else:
                    dr = self.MARKET_SUPPLY_SHOCK * (1.0 + float(sig0.get(y, 0.0)))
                    sig[y] = float(sig0.get(y, 0.0)) + dr
                    for _a_f, _c_f in PRICE_FOLLOWS_EU:          # capri_data/codes/model_price_follows.csv
                        if y == _c_f and _a_f in sig.index:
                            sig[_a_f] = PRICE_FOLLOWS_SHARE[_a_f] * sig[_c_f]
                    sm.seen.yani_price_ratio, sm.seen.yani_price_ratio_ms, sm.seen.yani_price_ratio_m = yr0
                    dr_ms = {}
                    # the bulk prices: with the products' (the model's form), or held, as CAPRI's experiments change the
                    # product's price alone ("capri")
                    fbr_ = fb_hold if bulk_capri else self.feed_bulk_price_ratios(sig)
                sm.seen.feed_bulk_ratio = fbr_
                if rm_h is not None:
                    from capri_mod.feed.ration import feed_prices_by_region as _fpr
                    sm.seen.feed_prices = _fpr(rm_h, sm.seen.feed_bulk_ratio)
                _restore(_snap0)
                if skip:
                    sm.seen.hess_probe, sm.seen.hess_shock = ("verify" if verify else "compare"), y
                if kkt:
                    _crn_h.KKT_MODE = "apply"
                try:
                    res = sm.run(price_signals=sig, policy_scenario=pol, regions=regs, verbose=False)
                finally:
                    sm.seen.hess_probe = None
                    _crn_h.KKT_MODE = None
                n_skipped += sum(1 for r_ in res.values() if getattr(r_, "hess_unchanged", False))
                n_solved += len(res)
                # the price change each country's models saw (Norway's young-animal prices are its own market's)
                div = pd.Series([float(dr_ms.get(capri_ms(str(cc)), dr)) for cc in q0.index], index=q0.index)
                q_s = bridged(res)
                dq = (q_s - q_ref).reindex(index=q0.index, columns=q0.columns).fillna(0.0).div(div, axis=0)
                for ms in dq.index:
                    for x in dq.columns:
                        v = float(dq.at[ms, x])
                        if abs(v) > _h_floor:
                            rows.append((ms, x, y, v))
                # the experiment's point elasticities (CAPRI's p_netPutElas; every shock is the price's relative change
                # market.nq_price_shock, the young animals' and Norway's included), per CAPRI's member state: the
                # quantities summed first (Belgium and Luxembourg are CAPRI's BL000000)
                el = p_netPutElas(_by_capri_ms(q_s), _by_capri_ms(q_ref), self.MARKET_SUPPLY_SHOCK,
                                  _by_capri_ms(yuse_ref))
                for ms in el.index:
                    for x in el.columns:
                        v = float(el.at[ms, x])
                        if v != 0.0:
                            erows.append((ms, x, y, v))
        finally:
            sm.seen.hess_probe = None
            _crn_h.KKT_MODE = None
            _st.pop(sm.seen, "hess_base_res", None)
            _RSM_y.hess_fixed_yields = False
        n_kkt_ipopt = 0
        if kkt:
            for mo_ in sm._models.values():
                n_kkt_ipopt += int(_st.pop(mo_.res, "kkt_ipopt", 0) or 0)
                _st.discard(mo_.sv, "kkt_base")
        # back to the base: the regional models' warm starts and states as the baseline left them
        sm.seen.yani_price_ratio, sm.seen.yani_price_ratio_ms, sm.seen.yani_price_ratio_m = yr0
        sm.seen.feed_bulk_ratio = fb0 if fb0 is not None else self.feed_bulk_price_ratios(sig0)
        sm.seen.feed_prices = fp0
        _restore(_snap0)
        if skip:
            dev = float((q_ref - q0).abs().max().max())          # the base re-solved first
        else:
            res = sm.run(price_signals=sig0, policy_scenario=pol, regions=regs, verbose=False)
            dev = float((bridged(res) - q0).abs().max().max())
        _restore(_snap0)
        bad = sorted(k_ for k_, v_ in (getattr(sm.res, "hess_verify", None) or {}).items() if not v_)
        n_ver = len(getattr(sm.res, "hess_verify", None) or {})
        _st.pop(sm.res, "hess_fp", None)
        _st.pop(sm.res, "hess_verify", None)
        t = pd.DataFrame(rows, columns=["ms", "x", "y", "dq"])
        if fixed_y:
            # CAPRI's yield term on the diagonal (the experiments held the yields), from the re-solved base's production
            agg_b = sm.aggregate_supply(res_b, by_country=True)
            ye = _RSM_y.yield_price_elasticity()
            # CAPRI's v_netPutQuant of the row: the production less the seed and losses at the member state's
            # p_onFarmShare (SUPBAL_, KNOWN_ISSUES K265; the data's onfarm_share)
            from capri_mod.data.definitions import PACT_TO_Y as _P2Y
            _sh = (getattr(self, "data", None) or {}).get("onfarm_share") or {}

            def _net(c_, s_):
                return s_ * pd.Series({cc_: 1.0 - float((_sh.get(capri_ms(str(cc_))) or {}).get(_P2Y.get(c_, c_), 0.0))
                                       for cc_ in s_.index})
            own_b = {c: _net(c, agg_b[f"{c}.{c}"]) for c in ye if f"{c}.{c}" in agg_b.columns}
            follows = {c: (c, 1.0) for c in own_b if c in q0.columns}
            follows.update({a_: (c_, float(PRICE_FOLLOWS_SHARE[a_])) for a_, c_ in PRICE_FOLLOWS_EU
                            if a_ in own_b and c_ in q0.columns and a_ not in q0.columns})
            yt = p_hessNqSupp_yieldElas(own_b, ye, follows, {c: 1.0 + float(sig0.get(c, 0.0)) for c in q0.columns})
            if yt:
                t = (pd.concat([t, pd.DataFrame([(ms_, x_, x_, v_) for (ms_, x_), v_ in yt.items()],
                                                columns=["ms", "x", "y", "dq"])], ignore_index=True)
                     .groupby(["ms", "x", "y"], as_index=False, sort=False)["dq"].sum())
        cdir.mkdir(parents=True, exist_ok=True)
        # written whole, then renamed: another process (parallel test workers, two runs) reads a complete file or none
        import os as _os
        _tmp = cdir / f"{key}.{_os.getpid()}.tmp"
        t.to_parquet(_tmp, index=False)
        # the point elasticities beside it (CAPRI's supply_elas_<...>.gdx holds p_elasSupp with p_hessNqSupp), written
        # first: a reader that finds the Hessian finds them
        te = pd.DataFrame(erows, columns=["ms", "x", "y", "p_netPutElas"])
        _tmpe = cdir / f"{key}.elas.{_os.getpid()}.tmp"
        te.to_parquet(_tmpe, index=False)
        _os.replace(_tmpe, cdir / f"{key}.elas.parquet")
        self.res.market_supply_elas = te
        _os.replace(_tmp, cfile)
        ms_h = {ms: g.pivot(index="x", columns="y", values="dq").fillna(0.0) for ms, g in t.groupby("ms")}
        ms_h, eu, sup, blocks = self._split_hessian_ms(ms_h)
        self.res.market_supply_hessian_info = {"source": "computed", "file": str(cfile), "products": len(cols_y),
                                           "prices_shocked": len(cols_y), "columns_with_response": len(eu.columns),
                                           "seconds": round(_t.time() - t0, 1), "base_resolve_max_dev_kt": dev,
                                           "elasticities": str(cdir / f"{key}.elas.parquet")}
        if kkt:
            # the regional solves of the shocks that IPOPT made (the shock changed the problem's structure)
            self.res.market_supply_hessian_info.update(method="kkt", kkt_ipopt_solves=n_kkt_ipopt)
        if skip:
            self.res.market_supply_hessian_info.update(regions_skipped=n_skipped, regions_shocked=n_solved)
            if verify:
                # CAPRI_HESSIAN_SKIP_VERIFY=1: the regions that would have been skipped were solved; their results must
                # equal the base re-solve's (else the fingerprint misses an input of the regional solve)
                self.res.market_supply_hessian_info.update(verified=n_ver, verify_mismatch=bad[:20])
                if bad:
                    warnings.warn(f"market supply Hessian: {len(bad)} region solves with the base's inputs gave "
                                  f"another result, e.g. {bad[:5]}", RuntimeWarning)
        _cst.setdefault(self.res, "market_supply_hessian_log", []).append(dict(self.res.market_supply_hessian_info))
        _rl.sub(f"Market supply Hessian: {len(eu.columns)} of {len(cols_y)} columns with a response, {len(t)} entries "
                f"above {_h_floor:g}; the base's deviation {dev:.3g} kt"
                + (f"; {n_skipped} of {n_solved} regional solves skipped" if skip else "")
                + (f"; {len(bad)} of {n_ver} skips verified wrong" if verify else "")
                + f"; written to the cache ({cfile.name})")
        return {"eu": eu, "ms": ms_h, "sup": sup, "blocks": blocks}

    def _split_hessian(self, ms_h):
        """_split_hessian_ms without the countries' frames: (eu, sup, blocks)."""
        return HessianBlock._split_hessian_ms(self, ms_h)[1:]

    def _split_hessian_ms(self, ms_h):
        """The market supply Hessian per country summed for the EU, and kept per non-EU market region with supply
        models (Norway: its own market supply function, K56). Norway's shocks are the same products' prices (one
        shock per product for all models; the cross terms between Norway's and the EU's prices do not arise, as each
        market region's supply depends only on the prices its own models see). CAPRI's check on negative own-price
        effects first (p_hessNQSupp_NEG_abort, calibrate_supply.gms), then its rule for the supply regions' products
        with at most 0.10 kt at the trend (arm/simu_calibration_to_supply.gms l. 356-357, the market's hess_trd_zero,
        K230). Returns (the countries' frames after the rule, eu, sup, blocks)."""
        mm = self.market_module
        p_hessNQSupp_NEG_abort(ms_h, set(getattr(mm, "DAIRY_TRADED", {}).values()))
        _z = getattr(mm, "hess_trd_zero", None)
        if callable(_z):
            ms_h = _z(ms_h)
        sup_of = getattr(mm, "sup_region_of_country", lambda c: None)
        eu = self._sum_frames([h for cc, h in ms_h.items() if sup_of(cc) is None])
        sup = {}
        for cc, h in ms_h.items():
            rg = sup_of(cc)
            if rg is not None:
                sup[rg] = h if rg not in sup else sup[rg].add(h, fill_value=0.0)
        # CAPRI's two EU trade blocks: each block's member states, summed (each member state's models see its own
        # block's prices, so the measured response is to that block's price)
        blocks = {}
        bmap = mm._ms_block_map()
        for cc, h in ms_h.items():
            if sup_of(cc) is not None:
                continue
            b_ = bmap.get(cc) or bmap.get(capri_ms(cc))
            if b_ is None:
                raise ValueError(f"member state {cc} has no EU trade block (eu_market_blocks.csv)")
            blocks[b_] = h if b_ not in blocks else blocks[b_].add(h, fill_value=0.0)
        return ms_h, eu, sup, blocks

    @staticmethod
    def _sum_frames(frames):
        out = None
        for f_ in frames:
            out = f_.copy() if out is None else out.add(f_, fill_value=0.0)
        return out.fillna(0.0) if out is not None else pd.DataFrame()
