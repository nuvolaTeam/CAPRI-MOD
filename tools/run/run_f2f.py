"""Run a scenario at the simulation year (default the Farm-to-Fork scenario, JRC121368 set-up, at 2030) and save the
results.

Baseline and scenario for the simulation year (--year, the setting projection.sim_year, CAPRI's %SIMY%: 2030 by
default) through the projection module, with the model's default
settings unless options say otherwise. Saves a pickle read by tools/check/compare_runs.py:
EU27 domestic price changes, activity and output totals (base, scenario), the
environmental tables (base, scenario) and convergence metadata; beside it OUT.settings.toml (the effective settings)
and OUT.manifest.json (the run manifest: commit, software, every input read with its SHA-256; capri_mod/run_manifest.py).

Usage: python tools/run/run_f2f.py OUT.pkl [--year 2030] [--scenario f2f|greendeal|greendeal2030|carbontax]
                                       [--targets lndscpTarg=0,orgTarg=0,pestRedu=0,surpRedu=0]
                                       [--settings FILE.toml] [--set section.key=value] ...
(tools/run/run_f2f_2030.py until 4 December 2026, when the year became a parameter.)
Any setting of capri_mod/settings/defaults.toml is changed with --set (e.g. --set market.biofuel_markets=false,
--set diagnostics.trace_outer=true for the outer-loop trace) or a --settings file.
"""
import os as _os
import sys as _sys
# one BLAS / OpenMP thread per process unless the environment sets more: the regional solves fork a worker per
# core and each started one thread per core in every library (capri_mod/__init__.py THREAD_LIMITS; KNOWN_ISSUES
# K198); the libraries read the variables when they load, so before this script imports NumPy
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    _os.environ.setdefault(_v, "1")
# reproducible runs: the model iterates sets of names in a few places, and Python randomises string hashing per
# process, which changed results by up to ~0.2% between two runs of the same scenario (degenerate regions more).
# A fixed hash seed makes a run repeat exactly (the milk price re-check).
if _os.environ.get("PYTHONHASHSEED") != "0":
    _os.environ["PYTHONHASHSEED"] = "0"
    _os.execv(_sys.executable, [_sys.executable] + _sys.argv)
import argparse
import json
import pickle
import sys
import time
import warnings
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)


_T_START = time.time()



def _lown_adopting(v) -> dict:
    """{(animal, option): the heads adopting in manure-N heads of the animal} of a regional result: the option columns
    (genetics_shift), and for the options tied to the members' manure (the low-N feed and genet_eff per member,
    supply.lownfeed_per_member, genetics_per_member; supplement_members.MANURE_TIED) the members' heads adopting x their
    manure N per head over the animal's (supp_member_shares' mrel) in place of the animal's column."""
    from capri_mod.supply.supplement_members import MANURE_TIED
    out = dict(getattr(v, "genetics_shift", None) or {})
    mem = {}
    for (a_, o_, _m), d_ in (getattr(v, "supp_member_shares", None) or {}).items():
        if o_ in MANURE_TIED:
            mem[(a_, o_)] = mem.get((a_, o_), 0.0) + float(d_["heads"]) * float(d_.get("mrel", 1.0))
    out.update(mem)
    return out


def _option_heads(v) -> dict:
    """{(animal, option): 1000 heads adopting} of a regional result: the option columns (genetics_shift; heads for the
    breeding options and the supplements per model animal), and for the options tied to the members' manure (the
    low-N feed and genet_eff per member, whose animal column is then the members' manure N effect, not heads) the
    members' heads adopting summed."""
    from capri_mod.supply.supplement_members import MANURE_TIED
    out = dict(getattr(v, "genetics_shift", None) or {})
    mem = {}
    for (a_, o_, _m), d_ in (getattr(v, "supp_member_shares", None) or {}).items():
        if o_ in MANURE_TIED:
            mem[(a_, o_)] = mem.get((a_, o_), 0.0) + float(d_["heads"])
    out.update(mem)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--year", type=int, default=None,
                    help="the simulation year (CAPRI's %%SIMY%%; the setting projection.sim_year, 2030 by default): the "
                         "baseline's inputs of that year (capri_data/baselines/<baseline>/<BAS><SIM>) and the trajectory "
                         "to it; a year without its inputs stops the run, naming them")
    ap.add_argument("--regions", default="", help="diagnostics: a comma-separated subset of regions")
    ap.add_argument("--manure-market", action="store_true", help="manure trade on (overrides the scenario)")
    ap.add_argument("--endotech", default="",
                    help="CAPRI endogenous-technology settings for baseline and scenario, e.g. ghgTechMYld=0.2 "
                         "(default: star 3.0's refpol_endotech_all_sup, ghgTechMYld 0, ghgTechFEff 0.1); "
                         "'jrc121368' = the JRC121368-era references (ghgTechMYld 0.2)")
    ap.add_argument("--carbon-tax", type=float, default=None,
                    help="CAPRI's emission tax (ghgTax), EUR/t CO2-eq on the EU regions' emissions inside the supply "
                         "models; with --scenario carbontax the only shock (carbtax50_endotech_*.gms), else added to "
                         "the scenario")
    ap.add_argument("--scenario", default="f2f",
                    help="'f2f' (default): Farm-to-Fork with JRC121368's own settings (tiered surplus rule with its "
                         "36%% cap, no manure trade, milk-yield genomics 0.2: policy.greendeal.farm_to_fork_scenario); "
                         "'greendeal': CAPRI star 3.0's Green Deal group as its files set it (surptot.gms: every "
                         "region's surplus/ha cut by surpRedu%%, manure trade on, genomics 0), with --targets values "
                         "(default: greendeal_scenario's defaults lnds10 org25 pest50 mine00 surp50 applied in 2030); "
                         "'greendeal2030': CAPRI's own 2030 step of its Green Deal series (lnds8 org18 pest20 "
                         "mine13crp surp30, CAPRI's batch: policy.greendeal.greendeal_targets(2030)); or a scenario folder's name "
                         "(capri_data/scenarios/<name>/; f2f, greendeal2030 and carbontax without --targets are "
                         "read from their folders)")
    ap.add_argument("--pesticide-rule", default="", choices=("", "jrc121368", "star3"),
                    help="yield effect of the pesticide target: 'jrc121368' (10%% at a 50%% cut) or 'star3' (none, "
                         "CAPRI star 3.0's Green Deal group); default: the scenario's (f2f jrc121368, greendeal star3)")
    ap.add_argument("--no-manure-market", action="store_true", help="manure trade off (overrides the scenario)")
    ap.add_argument("--pest-disagg", default="", choices=("", "none", "agg5"),
                    help="CAPRI's pesticide module for the scenario and its baseline (overrides the scenario's: the "
                         "Green Deal group's 'none' as CAPRI's Green Deal step; otherwise the setting "
                         "supply.pest_disagg, 'agg5' by default)")
    ap.add_argument("--biofuel-markets", action="store_true", help="endogenous biofuel markets on (BIOF_M)")
    ap.add_argument("--biofuel-mandate", type=float, default=None,
                    help="EU and UK blending mandates x this factor (CAPRI change_biof_mandate.gms)")
    ap.add_argument("--no-biofuel-markets", action="store_true",
                    help="biofuel quantities fixed at the reference (CAPRI without BIOF_M; overrides the scenario)")
    ap.add_argument("--surplus-rule", default="", choices=("", "jrc121368", "star3"),
                    help="override the scenario's nutrient-surplus rule")
    ap.add_argument("--mine-redu", default="", choices=("", "00", "20", "10crp", "13crp", "17crp", "20crp"),
                    help="CAPRI's mineral fertiliser reduction (Green Deal mineRedu; minfert_redu_*.gms)")
    ap.add_argument("--targets", default="", help="CAPRI switches to change, e.g. "
                    "'lndscpTarg=0,orgTarg=0,pestRedu=0' for the nitrogen-balance target alone")
    ap.add_argument("--capped-regions", default="",
                    help="sensitivity: regions given JRC121368's 36%% cut instead of the nine highest "
                         "CAPRI baseline surpluses per ha (comma list; '+' prefix adds to the nine)")
    ap.add_argument("--trajectory", default="capri_ref",
                    help="the baseline trajectory to the year: capri_ref (CAPRI's reference of the year, capri_ref_<year>, "
                         "default), captrd (CAPRI's trend "
                         "projection) or a scenario folder name in capri_data/scenarios")
    ap.add_argument("--scenarios-dir", default="",
                    help="a folder of your own scenarios (python -m capri_mod.scenarios new/check), looked in before "
                         "capri_data/scenarios (the setting run.scenarios_dir)")
    ap.add_argument("--settings", action="append", default=[],
                    help="a TOML settings file (capri_mod/settings/defaults.toml's keys); repeatable, later files win")
    ap.add_argument("--set", action="append", default=[],
                    help="one setting, e.g. --set market.biofuel_markets=false (after the files and the flags)")
    ap.add_argument("--label", default="",
                    help="your name for the run, appended to its result name (res_2_<BAS><SIM><scenario>[_<n>u]_<label>) "
                         "and shown in the store's catalogue (results/RUNS.csv)")
    ap.add_argument("--series", default="",
                    help="a series the run belongs to (e.g. a sensitivity or a review round), shown in RUNS.csv")
    ap.add_argument("--base-prices", action="store_true",
                    help="keep the base year's prices in the year's baseline (default: CAPRI's prices of the year in "
                         "base-year money)")
    a = ap.parse_args()
    Path(a.out).expanduser().resolve().parent.mkdir(parents=True, exist_ok=True)   # e.g. runs/ in the repository
    warnings.filterwarnings("ignore")
    # a regional solve whose last IPOPT point is kept (non-optimal, as CAPRI) is always shown
    warnings.filterwarnings("always", message=".*IPOPT's last point kept")
    warnings.filterwarnings("always", message="CAPRI's stop rule not evaluated")
    warnings.filterwarnings("always", message="market supply Hessian not built")
    warnings.filterwarnings("always", message="scenario market supply Hessian not measured")
    warnings.filterwarnings("always", message="bilateral market did not converge")
    warnings.filterwarnings("always", message="CAPRI's crop-group fertiliser allocation")
    # the supply models' welfare table (coupling/reporting.py _welfare_supply): a failure leaves the table out
    warnings.filterwarnings("always", message="welfare: ")
    # the accounts computed after the run (they warn instead of stopping it)
    for _m in ("carbon balance failed", "LULUCF accounts failed", "emission tax report failed"):
        warnings.filterwarnings("always", message=_m)
    sys.path.insert(0, str(ROOT))
    # the run manifest (capri_mod/run_manifest.py): the code, software and every input file the run reads, with its
    # SHA-256; recording starts before the data are read
    from capri_mod import run_manifest
    run_manifest.start()
    from capri_mod.model import CAPRIModel
    from capri_mod.projection import ProjectionModule, BaselineTrajectory
    from capri_mod.policy.greendeal import greendeal_scenario
    # the run's settings (capri_mod/settings): defaults.toml, then --settings files, then the flags below, then --set
    from capri_mod import settings as _S
    ov = {}
    flag_map = [  # (flag on, setting, value); every other setting: --set or --settings
        (bool(a.capped_regions), "supply.jrc_capped_override", a.capped_regions),
        (bool(a.scenarios_dir), "run.scenarios_dir", a.scenarios_dir),
    ]
    for on, k, v in flag_map:
        if on:
            ov[k] = v
    if a.year is not None:
        ov["projection.sim_year"] = int(a.year)
    import tomllib as _tl
    for kv in a.set:
        k, v = kv.split("=", 1)
        try:                                           # a TOML value (true, 0.5, [1, 2], "text") ...
            ov[k.strip()] = _tl.loads(f"v = {v.strip()}")["v"]
        except _tl.TOMLDecodeError:                    # ... or a bare word, taken as text
            ov[k.strip()] = v.strip()
    run_settings = _S.load(a.settings, overrides=ov)
    _S.activate(run_settings)
    # the run's log (capri_mod/runlog.py, setting run.verbosity): CAPRI's titles and run-log lines, the model's own
    # timed lines at "detailed"; written also beside the output (<out>.log) with the step report as CSV
    # (<out>_steps.csv, <out>_iterchg.csv), unless run.log_file / run.step_report name other places
    from capri_mod import runlog as _RL
    _stem = str(a.out).rsplit(".", 1)[0]
    _rl = _RL.configure(file=str(run_settings.get("run.log_file") or "") or _stem + ".log",
                        step_report=str(run_settings.get("run.step_report") or "") or _stem, t0=_T_START)
    _rl.log(f"{_RL.PROGRAM} run started: {' '.join(sys.argv[1:])}")
    _rl.log("Data preparation")
    CAPRIModel.progress, CAPRIModel.progress_t0 = True, _T_START
    # a subset of regions (--regions) is solved on the whole data set: the EU's units outside it stay in the data and
    # supply the market through their member states' CAPRI market supply functions (KNOWN_ISSUES K83); until 31 October
    # 2026 the model was built on the subset's data alone, so the EU market had the whole EU's demand and the subset's
    # supply only
    _subset = [x for x in a.regions.split(",") if x] or None
    m = CAPRIModel(data_dir=str(DATA_DIR), verbose=_rl.at("debug"))
    _rl.log("Data preparation done")
    t0 = time.time()
    # CAPRI simulates from its calibrated reference of the year (CAPMOD's reference run); the trend projection (CAPTRD)
    # is that calibration's input and stays available (--trajectory captrd)
    _sy = int(run_settings.get("projection.sim_year"))      # the simulation year (--year)
    _tf = {"capri_ref": f"capri_ref_{_sy}", "captrd": f"captrd_{_sy}"}.get(a.trajectory, a.trajectory)
    traj = BaselineTrajectory.from_file(str(DATA_DIR / "scenarios" / _tf))
    kw = {k: (v if k == "mineRedu" else int(v)) for k, v in (x.split("=") for x in a.targets.split(",") if x)}
    from capri_mod.data.inputs import trajectories_dir, base_year_run
    # the base year's prices: asked for (--base-prices), or a run of the base year (CAPRI's ex-post mode, %SIMY% =
    # %BASY%, has no trend prices; the base year has no trajectories folder). Until 9 December 2026 a base-year run
    # needed --base-prices, else it stopped on the simulation year's missing price files (feed_cereal_mix_2017.csv)
    _pdir = None if (a.base_prices or base_year_run()) else str(trajectories_dir(DATA_DIR, _sy))
    pmod = ProjectionModule(m, traj, capri_prices_dir=_pdir)
    from capri_mod.policy.endotech import JRC121368_ENDOTECH, effective
    _et = (dict(JRC121368_ENDOTECH) if a.endotech.lower() == "jrc121368"
           else {k: float(v) for k, v in (x.split("=") for x in a.endotech.split(",") if x)})
    from capri_mod.policy.greendeal import farm_to_fork_scenario
    # the scenario folders (capri_data/scenarios/<name>/): a folder's name, or the short names of
    # the scenarios defined there when no --targets change them
    from capri_mod.scenarios import definition as _SD
    _folders = {k for k, v in _SD.available().items() if v == "scenario"}
    _short = {"f2f": "farm_to_fork_jrc121368",
              "greendeal2030": "greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00",
              "carbontax": "CARBON_TAX_50"}
    _folder = a.scenario if a.scenario in _folders else (
        _short.get(a.scenario) if not kw and not (a.scenario == "carbontax" and a.carbon_tax not in (None, 50.0))
        else None)
    if a.scenario not in _folders and a.scenario not in ("f2f", "greendeal", "greendeal2030", "carbontax"):
        ap.error(f"--scenario {a.scenario!r}: one of f2f, greendeal, greendeal2030, carbontax or a scenario folder "
                 f"({sorted(_folders)})")
    if a.scenario == "greendeal2030" and _sy != 2030:      # the scenario's own year, not the run's
        ap.error(f"--scenario greendeal2030 is CAPRI's 2030 step of its Green Deal series; the run's year is {_sy}")
    if _folder is not None:
        _sdef = _SD.load(_folder)
        _scen = _SD.to_policy_scenario(_sdef)
        if _sdef.reference_note:
            print(f"note: {_sdef.name}: {_sdef.reference_note}", flush=True)
    elif a.scenario == "carbontax":
        from capri_mod.scenarios.scenarios import carbon_tax_scenario
        _scen = carbon_tax_scenario(a.carbon_tax if a.carbon_tax is not None else 50.0)
    elif a.scenario == "f2f" and not kw:
        _scen = farm_to_fork_scenario()
    elif a.scenario == "greendeal2030":
        from capri_mod.policy.greendeal import greendeal_2030_scenario
        _scen = greendeal_2030_scenario(**kw)
    else:
        _scen = greendeal_scenario(**kw) if a.scenario == "greendeal" else farm_to_fork_scenario()
        if a.scenario == "f2f":           # F2F settings with other targets
            _g = greendeal_scenario(**kw, surplus_rule="jrc121368" if kw.get("surpRedu", 50) in (0, 50) else "star3")
            for _f in ("set_aside_requirement", "organic_area_target", "pesticide_reduction", "nutrient_surplus_target",
                       "surplus_rule", "surplus_cut"):
                setattr(_scen, _f, getattr(_g, _f))
    # command-line overrides of the scenario's settings: the scenario keeps its name (since 3 November 2026, the
    # project lead's decision; --mine-redu renamed a Green Deal scenario before); each override is recorded in the
    # run's metadata (meta.scenario_overrides) and in its run id
    _over = {}
    for on, field, value in ((a.surplus_rule, "surplus_rule", a.surplus_rule),
                             (a.pesticide_rule, "pesticide_rule", a.pesticide_rule),
                             (a.pest_disagg, "pest_disagg", a.pest_disagg),
                             (a.manure_market, "manure_trade", True), (a.no_manure_market, "manure_trade", False),
                             (a.biofuel_markets, "biofuel_markets", True),
                             (a.no_biofuel_markets, "biofuel_markets", False),
                             (a.biofuel_mandate is not None, "biofuel_mandate", a.biofuel_mandate),
                             (a.mine_redu, "mineral_redu", a.mine_redu),
                             (a.carbon_tax is not None, "carbon_tax",
                              float(a.carbon_tax) if a.carbon_tax is not None else None),
                             (a.endotech, "endotech", effective(_et) if a.endotech else None)):
        now = effective(_scen.endotech) if field == "endotech" else getattr(_scen, field)
        if on and now != value:
            _over[field] = value
            setattr(_scen, field, value)
    _scen.endotech = effective(_scen.endotech)
    _rl.title(f"Projection to {_sy}: baseline, then {_scen.name}")
    res = pmod.run(policy_scenario=_scen, years=[_sy], **({"regions": _subset} if _subset else {}))
    _rl.title("Generate tables and write the results")
    b, s = res.baseline[_sy], res.scenario[_sy]
    _pmm = (getattr(pmod, "_last_projected_model", None) or m).market_module
    db, ds = b["market"].domestic_prices.loc["EU27"], s["market"].domestic_prices.loc["EU27"]

    # the adoption shares below are EU27 shares: the regions outside the EU (Norway's, no EU mitigation options, msNoEU;
    # the UK's, Turkey's and the Western Balkans' where run.supply_countries_outside_eu selects them) left out (K56)
    from capri_mod.data.definitions import is_eu as _is_eu
    sEU = {r_: v_ for r_, v_ in s["supply"].items() if _is_eu(str(r_))}
    bEU = {r_: v_ for r_, v_ in b["supply"].items() if _is_eu(str(r_))}
    def by_activity(p):
        """{activity: the sum of its products} of {"ACT.PRODUCT": value}, in the order of the keys (as
        io_results.pickle_blocks's out)"""
        o = {}
        for k, v in p.items():
            a_ = str(k).partition(".")[0]
            o[a_] = o.get(a_, 0.0) + float(v)
        return o

    def agg(r, f):
        """EU27 totals of the regional results: the regions outside the EU left out (CAPRI's EU27 figures, KNOWN_ISSUES
        K56; until 23 November 2026 Norway's alone, which put the other countries' units into the EU's totals when
        their supply models were in the run)."""
        o = {}
        for reg_, v in r["supply"].items():
            if not _is_eu(str(reg_)):
                continue
            for k, x in getattr(v, f).items():
                if np.isfinite(x):
                    o[k] = o.get(k, 0.0) + float(x)
        return o
    # EU adoption of CAPRI's technologies, as JRC121368 Table 17 reports it (adoption rate =
    # the technology's share v_Miti averaged over the EU; the baseline column matches CAPRI's
    # initial shares weighted by manure N - housing 12 vs 17, covers 14 vs 13, air purification
    # 0 vs 0 - while shares of eligible units do not: 38 and 33). Fertiliser options: share of
    # crop area (regions weighted by crop area). Ammonia options: share of animal units weighted
    # by excreted N (units x N per head); 'eligible' = the options' maximum shares, same weights.
    from capri_mod.data.definitions import CROPS, CROPS_ON_LAND, NO_WORLD_PRICE
    env = m.env_module

    def adoption(r):
        fert_num, fert_den, amm = {}, 0.0, {}
        for reg, v in r["supply"].items():
            area = sum(float(v.activities.get(c, 0.0)) for c in CROPS if np.isfinite(v.activities.get(c, 0.0)))
            fs = getattr(v, "fert_tech_shares", None) or {}
            if fs:
                fert_den += area
                for k, sh in fs.items():
                    fert_num[k] = fert_num.get(k, 0.0) + sh * area
            for (act, tech), sh in (getattr(v, "manure_tech_shares", None) or {}).items():
                x = float(v.activities.get(act, 0.0))
                wN = x * float(env._n_excretion(reg, act) or 0.0)
                a_ = amm.setdefault(tech, [0.0, 0.0]); a_[0] += sh * wN
        # denominator: excreted N of all animals with any ammonia option
        den = 0.0
        for reg, v in r["supply"].items():
            acts = {act for (act, _t) in (getattr(v, "manure_tech_shares", None) or {})}
            den += sum(float(v.activities.get(a, 0.0)) * float(env._n_excretion(reg, a) or 0.0) for a in acts)
        return ({k: n / fert_den for k, n in fert_num.items()} if fert_den > 0 else {},
                {k: n / den for k, (n, _) in amm.items()} if den > 0 else {})
    md = s.get("metadata", {}) or {}
    # adoption of the animal options as CAPRI reports shares of herds: livestock units (LEVW; livestock_units.csv)
    # of the heads adopting over the livestock units of the eligible heads (the option's eligible share of the
    # herd, before CAPRI's MaxShare cap), and the cap's ceiling on the same base ("capped"); baseline and scenario
    _gu, _lu = m.data.get("genetics_effects_unit") or {}, m.data.get("livestock_units")

    def adoption_lu(sup, opt):
        ad = el = cp = 0.0
        for r_, v in sup.items():
            for (a_, o_), e in (_gu.get(r_) or {}).items():
                if o_ != opt:
                    continue
                w = (float(_lu.at[r_, a_]) if _lu is not None and r_ in _lu.index and a_ in _lu.columns
                     and _lu.at[r_, a_] == _lu.at[r_, a_] else 1.0)
                x = float(v.activities.get(a_, 0.0) or 0.0)
                es = float(e.get("elig_share", 0.0) or 0.0)
                ms = float(e["max_share"]) if "max_share" in e and e["max_share"] == e["max_share"] else 1.0
                el += w * es * x
                cp += w * es * min(ms, 1.0) * x
                ad += w * float(_option_heads(v).get((a_, o_), 0.0) or 0.0)
        return {"adopting": ad, "eligible": el, "capped": cp}

    out = {"prices": {c: float(ds[c] / db[c] - 1) for c in db.index if db[c] > 0},
           "act": (agg(b, "activities"), agg(s, "activities")),
           # SUPBAL_'s output per activity and product, "ACT.PRODUCT" (SupplyResult.production; the sets plan's S5b),
           # and its sum per activity (the gross output per activity of the runs before 3 December 2026)
           "production": (agg(b, "production"), agg(s, "production")),
           "out": tuple(by_activity(agg(x, "production")) for x in (b, s)),
           # EU production of the market commodities (1000 t), baseline and scenario
           "prod": tuple({c: float(x["market"].production.loc["EU27"].get(c, float("nan")))
                          for c in ("BEEF", "PORK", "POUM", "MILK", "EGGS", "SGMT")} for x in (b, s)),
           "environmental": (b["environmental"], s["environmental"]),
           # EU biofuel block: feedstock use by commodity and feedstock, baseline and
           # scenario (MarketEquilibrium.biofuel)
           "biofuel": tuple(getattr(x["market"], "biofuel", None) for x in (b, s)),
           # CAPRI's land-use change outside the EU (MarketEquilibrium.luc, luc_market): per non-EU region with the
           # land block, final land per UNFCCC class and the 36 transitions (1000 ha), baseline, scenario
           "luc_market": tuple(getattr(x["market"], "luc", None) for x in (b, s)),
           # CAPRI's inner fertiliser distribution (region x crop group, kg N/ha by source), baseline, scenario
           "fert_dist": tuple((x.get("fert_dist").to_dict("records") if x.get("fert_dist") is not None else None)
                              for x in (b, s)),
           # EU market balance of the dairy chain, baseline and scenario (1000 t)
           "dairy": tuple({c: (float(x["market"].production.loc["EU27"].get(c, float("nan"))),
                               float(x["market"].consumption.loc["EU27"].get(c, float("nan"))))
                           for c in x["market"].production.columns
                           if c in ("MILK", "BUTT", "SMIP", "CHES", "WHEP", "FRMI", "CREM", "COCM", "WMIO", "CASE")}
                          for x in (b, s)),
           # the dairy block itself (MarketEquilibrium.dairy) and the EU premium, baseline and scenario
           "dairy_block": tuple(getattr(x["market"], "dairy", None) for x in (b, s)),
           "adoption": adoption(s), "adoption_base": adoption(b),
           # CAPRI's catch crops under the Farm-to-Fork requirement (1000 ha): baseline, scenario,
           # area that can carry one (eligible), EU regions with a requirement
           # CAPRI's dairy split: cows moved from DCOH to DCOL (1000 heads) and the dairy herd
           # CAPRI's histosol fallowing: idled histosol area (1000 ha) and the histosol area (eligible)
           "histosol": {"fallow": sum(sum(float(x_) for x_ in (getattr(v, "histosol_fallow", None) or {}).values())
                                      for v in s["supply"].values()),
                        "eligible": float(sum(
                            (float(m.data["histosol"].at[reg, "share_crop"]) * sum(float(v.activities.get(c, 0.0)) for c in CROPS
                                                                       if c not in CROPS_ON_LAND["GRAS"])
                             + float(m.data["histosol"].at[reg, "share_grass"])
                             * sum(float(v.activities.get(g, 0.0)) for g in CROPS_ON_LAND["GRAS"]))
                            for reg, v in s["supply"].items() if m.data.get("histosol") is not None and reg in m.data["histosol"].index))},
           # CAPRI's entitlement limit (def_endCut.gms, K136) per region: cut, limit, eligible area, overshoot, the
           # premium lost and the row's dual; baseline, scenario
           "entitlements": tuple({reg: dict(getattr(v, "entitlements", None) or {}) for reg, v in x["supply"].items()
                                  if getattr(v, "entitlements", None)} for x in (b, s)),
           # cattle genomics (breeding.gms): heads adopting and all heads of the animals concerned, scenario
           "endotech": dict(_scen.endotech),
           "scenario_settings": {"name": _scen.name, "surplus_rule": _scen.surplus_rule,
                                 "manure_trade": _scen.manure_trade, "biofuel_markets": _scen.biofuel_markets,
                                 "pest_disagg": (_scen.pest_disagg if _scen.pest_disagg is not None
                                                 else str(run_settings.get("supply.pest_disagg"))),
                                 "biofuel_mandate": _scen.biofuel_mandate,
                                 "mineral_redu": _scen.mineral_redu,
                                 "endotech": dict(_scen.endotech)},
           # biofuel markets (MarketEquilibrium.biofuel): EU feedstock use, every region's biofuel output, use and
           # price ratio, EU member states' first-generation output and processing margin; baseline, scenario
           "biofuel": tuple(getattr(x["market"], "biofuel", None) for x in (b, s)),
           # CAPRI's inner fertiliser distribution (region x crop group, kg N/ha by source), baseline, scenario
           "fert_dist": tuple((x.get("fert_dist").to_dict("records") if x.get("fert_dist") is not None else None)
                              for x in (b, s)),
           # EU market levels of the BASELINE (1000 t, EUR/t), for tools/check/compare_baseline_capri.py
           "base_market": {"prod": b["market"].production.loc["EU27"].astype(float).to_dict(),
                           "cons": b["market"].consumption.loc["EU27"].astype(float).to_dict(),
                           "net_exports": (b["market"].net_exports.loc["EU27"].astype(float).to_dict()
                                           if "EU27" in b["market"].net_exports.index else {}),
                           "price": db.astype(float).to_dict(),
                           "world": {c: v for c, v in b["market"].world_prices.astype(float).items() if c not in NO_WORLD_PRICE}},
           # EU market levels of the SCENARIO (1000 t; EUR/t at the reported domestic price)
           "scen_market": {"prod": s["market"].production.loc["EU27"].astype(float).to_dict(),
                           "cons": s["market"].consumption.loc["EU27"].astype(float).to_dict(),
                           "net_exports": (s["market"].net_exports.loc["EU27"].astype(float).to_dict()
                                           if "EU27" in s["market"].net_exports.index else {}),
                           "price": s["market"].domestic_prices.loc["EU27"].astype(float).to_dict(),
                           "world": {c: v for c, v in s["market"].world_prices.astype(float).items() if c not in NO_WORLD_PRICE}},
           # CAPRI's welfare report (docs/WELFARE.md), base and scenario: the market's components per market region
           # (EUR million, changes against the calibration point; tariffs and quota rents levels) and the supply
           # models' MGVA and premiums' budget cost per supply region (EUR million, levels)
           "welfare": tuple({"market": (x["market"].welfare.astype(float).to_dict("index")
                                        if getattr(x["market"], "welfare", None) is not None else None),
                             "supply": (x["welfare_supply"].astype(float).to_dict("index")
                                        if x.get("welfare_supply") is not None else None)} for x in (b, s)),
           # the outer loop's state per iteration, base and scenario (signals, targets, young-animal prices, member
           # states' milk, EU herds; KNOWN_ISSUES K75)
           "outer_history": tuple(x.get("outer_history") for x in (b, s)),
           # raw milk per market region, base and scenario: production, use, domestic price (EUR/t). Raw milk is not
           # traded in CAPRI, so production equals use in every region (audit M11)
           "raw_milk": {lab: {rg: (float(x["market"].production.at[rg, "MILK"]),
                                   float(x["market"].consumption.at[rg, "MILK"]),
                                   float(x["market"].domestic_prices.at[rg, "MILK"]))
                              for rg in x["market"].production.index}
                        for lab, x in (("base", b), ("scen", s)) if "MILK" in x["market"].production.columns},
           # EU market regions (CAPRI's two trade blocks with --eu-blocks): production, use, price, base and scenario,
           # and the flows between them
           "eu_regions": {lab: {rg: {"prod": x["market"].production.loc[rg].astype(float).to_dict(),
                                     "cons": x["market"].consumption.loc[rg].astype(float).to_dict(),
                                     "price": x["market"].domestic_prices.loc[rg].astype(float).to_dict()}
                                for rg in getattr(_pmm, "EU", ("EU27",))}
                          for lab, x in (("base", b), ("scen", s))},
           "eu_block_flows": {lab: (x["market"].trade_flows.loc[[(e, i) for e in getattr(_pmm, "EU", ()) for i in getattr(_pmm, "EU", ()) if e != i]].astype(float).to_dict()
                                    if len(getattr(_pmm, "EU", ())) > 1 else {})
                              for lab, x in (("base", b), ("scen", s))},
           "adoption_lu": {opt: {"base": adoption_lu(bEU, opt), "scen": adoption_lu(sEU, opt),
                                 "weights": "livestock_units" if _lu is not None else "heads"}
                           for opt in ("genet_yld", "genet_eff", "lowNFeed", "LINE_Tot", "Nitr_Tot")},
           # (heads adopting: with genet_eff per member, supply.genetics_per_member, the members' heads)
           "genetics": {opt: {"adopting": sum(float(z_) for v in sEU.values()
                                               for (a_, o_), z_ in _option_heads(v).items() if o_ == opt),
                              "heads": sum(float(v.activities.get(a_, 0.0)) for v in sEU.values()
                                           for a_ in (("DCOW",) if opt == "genet_yld" else ("BULF", "SCOW", "CALV", "HFRS", "SHGF")))}
                        for opt in ("genet_yld", "genet_eff")},
           # CAPRI's low-nitrogen feeding (the port of CAPRI's feed options): manure N of the heads adopting / manure N of all heads (base
           # manure N per head of each region and animal), scenario
           # (with the low-N feed per member, supply.lownfeed_per_member, the members' heads adopting x their manure N
           # per head over the animal's: the animal's column is then their manure N effect, not heads)
           "lownfeed": (lambda mn: {"adopting_n": sum(float(z_) * float(mn.at[r, a_]) for r, v in sEU.items()
                                                       for (a_, o_), z_ in _lown_adopting(v).items()
                                                       if o_ == "lowNFeed" and r in mn.index and a_ in mn.columns
                                                       and mn.at[r, a_] == mn.at[r, a_]),
                                      "manure_n": sum(float(v.activities.get(a_, 0.0)) * float(mn.at[r, a_]) for r, v in sEU.items()
                                                      if r in mn.index for a_ in mn.columns if mn.at[r, a_] == mn.at[r, a_])})(
               m.data.get("livestock_manure_n_coef")) if m.data.get("livestock_manure_n_coef") is not None else None,
           # CAPRI's feed supplements (the port of CAPRI's feed options): cattle heads fed linseed / nitrate, of all cattle heads, scenario
           "supplements": {opt: {"adopting": sum(float(z_) for v in sEU.values()
                                                  for (a_, o_), z_ in (getattr(v, "genetics_shift", None) or {}).items() if o_ == opt),
                                 "heads": sum(float(v.activities.get(a_, 0.0)) for v in sEU.values()
                                              for a_ in ("DCOW", "SCOW", "BULF", "HFRS", "CALV"))}
                           for opt in ("LINE_Tot", "Nitr_Tot")},
           "dairy_split": {"low_shift": sum(float(getattr(v, "dairy_low_shift", 0.0) or 0.0) for v in sEU.values()),
                           "cows": sum(float(v.activities.get("DCOW", 0.0)) for v in sEU.values())},
           # bulls and heifers (the port of CAPRI's bull and heifer splits): low-intensity stalls, baseline and scenario (share_low x heads + z)
           # CAPRI's cattle activities inside the model's animals: the "low" activity's stalls (BULL; HEIL; HEIR for
           # HFRS:rep; fattening calves CAMF / CAFF for CALV:male / female), baseline and scenario (share x heads + z)
           "cattle_split": {k: {"low_base": sum(float(((m.data.get("cattle_intensity") or {}).get(r) or {}).get(k, {}).get("share_low", 0.0))
                                                * float(bEU[r].activities.get(k.split(":")[0], 0.0)) for r in bEU),
                                "low": sum(float(((m.data.get("cattle_intensity") or {}).get(r) or {}).get(k, {}).get("share_low", 0.0))
                                           * float(v.activities.get(k.split(":")[0], 0.0)) + float((getattr(v, "cattle_shift", None) or {}).get(k, 0.0))
                                           for r, v in sEU.items()),
                                "heads_base": sum(float(bEU[r].activities.get(k.split(":")[0], 0.0)) for r in bEU
                                                  if k in (((m.data.get("cattle_intensity") or {}).get(r)) or {})),
                                "heads": sum(float(v.activities.get(k.split(":")[0], 0.0)) for r, v in sEU.items()
                                             if k in (((m.data.get("cattle_intensity") or {}).get(r)) or {}))}
                            for k in ("BULF", "HFRS", "HFRS:rep", "CALV:male", "CALV:female")},
           # CAPRI's labour accounts (million hours: LABT, LABF, LABP) and set-aside split (1000 ha; premiums million
           # EUR), EU27 sums (Norway out), baseline and scenario
           "labour": tuple((lambda t: {k: float(t.loc[[r_ for r_ in t.index if _is_eu(str(r_))], k].sum())
                                       for k in t.columns} if t is not None else None)(x.get("labour")) for x in (b, s)),
           "set_aside": tuple((lambda t: {k: float(t.loc[[r_ for r_ in t.index if _is_eu(str(r_))], k].sum())
                                          for k in t.columns} if t is not None else None)(x.get("set_aside")) for x in (b, s)),
           "cover_crops": {k: sum(float((getattr(v, "cover_crops", None) or {}).get(f, 0.0) or 0.0)
                                  for v in sEU.values())
                           for k, f in (("base", "base"), ("scenario", "req"), ("eligible", "potential"))},
           # per region (1000 ha; t N; shares of UAAR): the base share's area, the run's area, the BioFix N the regional
           # model counts (K204), UAAR and the requirement's share (e_minCoverCrops), baseline and scenario
           "cover_crops_regional": tuple({reg: {k: float((getattr(v, "cover_crops", None) or {}).get(f, 0.0) or 0.0)
                                                for k, f in (("base", "base"), ("area", "req"), ("biofix_n", "biofix_n"),
                                                             ("uaa", "uaa"), ("lb_share", "lb_share"))}
                                          for reg, v in x["supply"].items()} for x in (b, s)),
           # per region: N-balance price (EUR/kg N), technology shares (diagnostics)
           "act_regional": tuple({reg: {k: float(x_) for k, x_ in v.activities.items() if np.isfinite(x_)}
                                  for reg, v in x["supply"].items()} for x in (b, s)),
           # per region and animal: the solved feed (t) and its value per kg in the report (EUR/kg), baseline and
           # scenario (income, CAPRI's TOIN at the solution: reports/calc_inc_indic.gms, sol_simy.gms l. 254-257)
           "feed_regional": tuple({reg: {"t": dict(getattr(v, "feed_t", None) or {}),
                                         "price": dict(getattr(v, "feed_price", None) or {}),
                                         "lin": dict(getattr(v, "feed_lin", None) or {}),
                                         "fodder_duals": dict(getattr(v, "fodder_duals", None) or {})}
                                   for reg, v in x["supply"].items()} for x in (b, s)),
           # the regions' income at the solution in CAPRI's form (income I1, SupplyResult.income, EUR 1000; MGVA per
           # activity in EUR per ha or head), base and scenario
           "income_regional": tuple({reg: {k_: v_ for k_, v_ in (getattr(v, "income", None) or {}).items()}
                                     for reg, v in x["supply"].items()} for x in (b, s)),
           # the regions' gross account by item (income I2, SupplyResult.eaa, EUR million: the items as records,
           # TOOU, TOIN, PRME, MGVA, AGGT, DIFF; income I2b's purchases as records, EAAP, EAAB), base and scenario
           "eaa_regional": tuple({reg: ({k_: (v_.to_dict("records") if hasattr(v_, "columns") else v_)
                                         for k_, v_ in v.eaa.items()} if getattr(v, "eaa", None) else None)
                                  for reg, v in x["supply"].items()} for x in (b, s)),
           # the member states' accounts at producer and basic prices (income I2c, results["eaa_ms"]: the items as
           # records, EAAP's and EAAB's totals; EUR million), base and scenario
           "eaa_ms": tuple(({ms: {"items": v["items"].to_dict("records"), "EAAP": v["EAAP"], "EAAB": v.get("EAAB"),
                                  "EAAG": v.get("EAAG"),
                                  "aggregates": (v["aggregates"].to_dict("records")
                                                 if v.get("aggregates") is not None else None)}
                             for ms, v in x["eaa_ms"].items()} if x.get("eaa_ms") else None) for x in (b, s)),
           # the premium outlays per member state and product and their budgets (income I4, results["feoga"], EUR
           # million), base and scenario
           "feoga": tuple(({ms: {o: {c: float(v) for c, v in r_.items()} for (_m, o), r_ in g.iterrows()}
                            for ms, g in x["feoga"].groupby(level=0)} if x.get("feoga") is not None else None)
                          for x in (b, s)),
           # CAPRI's carbon balance and soil carbon sequestration per unit (reports/calc_cbalance.gms, results
           # ["carbon"]) and the LULUCF block with CO2SEQ (results["lulucf"]), {unit: {item: value}}, base and scenario
           "carbon": tuple((x["carbon"].to_dict("index") if x.get("carbon") is not None else None) for x in (b, s)),
           "lulucf": tuple((x["lulucf"].to_dict("index") if x.get("lulucf") is not None else None) for x in (b, s)),
           # CAPRI's report of the emission taxes (EUR million; capri_mod/income/emission_tax.py), base and scenario
           "emission_tax": tuple((x["emission_tax"].to_dict("index") if x.get("emission_tax") is not None else None)
                                 for x in (b, s)),
           # the market's LULUCF block outside the EU under a GLUC price there (capri_mod/market/lulucf.py)
           "lulucf_market": tuple((x["lulucf_market"].to_dict("index") if x.get("lulucf_market") is not None else None)
                                  for x in (b, s)),
           # the farms' profit and the domestic support per member state and market product (results
           # ["welfare_products"], EUR million), base and scenario
           "welfare_products": tuple(({ms: {o: {c: float(v) for c, v in r_.items() if v == v}
                                            for (_m, o), r_ in g.iterrows()}
                                       for ms, g in x["welfare_products"].groupby(level=0)}
                                      if x.get("welfare_products") is not None else None) for x in (b, s)),
           "regional": {reg: {"lam": float((getattr(v, "shadow_prices", {}) or {}).get("N_balance", 0.0) or 0.0),
                              "fert": dict(getattr(v, "fert_tech_shares", None) or {}),
                              # the tillage options' and the urea substitution's shares (21 November 2026)
                              "till": dict(getattr(v, "till_shares", None) or {}),
                              # the buffer strips' shares, "class|target" (endotech.ghgTechBuff; 28 November 2026)
                              "buff": {f"{t_}|{g_}": float(x_) for (t_, g_), x_ in
                                       (getattr(v, "buff_shares", None) or {}).items()},
                              # the landscape features', rotational grazing's and biochar's shares (ghgTechBiod,
                              # ghgTechGraz, ghgTechBioChar)
                              "biod": dict(getattr(v, "biod_shares", None) or {}),
                              "graz_biochar": dict(getattr(v, "graz_biochar_shares", None) or {}),
                              "urea": getattr(v, "urea_share", None),
                              "legsh": getattr(v, "legsh_share", None),
                              # the feed supplements per member (supply.supplements_per_member, DEP-53): "animal|option|
                              # member" -> {share, heads adopting (1000 heads), herd, ch4, c}, and the option columns
                              "suppm": ({"|".join(k_): {q_: float(w_) for q_, w_ in d_.items()}
                                         for k_, d_ in getattr(v, "supp_member_shares").items()}
                                        if getattr(v, "supp_member_shares", None) else None),
                              "genet_z": {f"{a_}|{o_}": float(z_) for (a_, o_), z_ in
                                          (getattr(v, "genetics_shift", None) or {}).items()},
                              # CAPRI's cattle activities' levels x_m (CAPRI's LEVL), baseline and scenario
                              # (supply.cattle_member_terms; DEP-9)
                              "members": {f"{a_}|{m_}": float(x_) for (a_, m_), x_ in
                                          (getattr(v, "member_levels", None) or {}).items()},
                              "members_base": {f"{a_}|{m_}": float(x_) for (a_, m_), x_ in
                                               (getattr(b["supply"].get(reg), "member_levels", None) or {}).items()},
                              # the results per CAPRI cattle activity, baseline and scenario (DEP-9's E4,
                              # capri_mod/income/members_report.py): "animal|member" -> {item: value}
                              "member_report": tuple({f"{a_}|{m_}": dict(d_) for (a_, m_), d_ in
                                                      (getattr(x_, "member_report", None) or {}).items()}
                                                     for x_ in (b["supply"].get(reg), v)),
                              "activity_emissions": tuple({f"{a_}|{m_}": dict(d_) for (a_, m_), d_ in
                                                           (getattr(x_, "activity_emissions", None) or {}).items()}
                                                          for x_ in (b["supply"].get(reg), v)),
                              # the cattle members' items per CAPRI animal in CAPRI's codes and units (E4d)
                              "activity_capri": tuple({f"{a_}|{m_}": dict(d_) for (a_, m_), d_ in
                                                       (getattr(x_, "activity_capri", None) or {}).items()}
                                                      for x_ in (b["supply"].get(reg), v)),
                              # CAPRI's GWP rows at the solution (supply.ghg_tax_form "capri_rows"), kt CO2-eq per row
                              "gwp_rows": {k_: float(x_) for k_, x_ in (getattr(v, "gwp_rows", None) or {}).items()},
                              "amm": {f"{a_}|{t_}": float(x_) for (a_, t_), x_ in (getattr(v, "manure_tech_shares", None) or {}).items()},
                              # every constraint's shadow price, the manure trade and the land types
                              "duals": {k_: float(x_) for k_, x_ in (getattr(v, "shadow_prices", {}) or {}).items()
                                        if x_ is not None and np.isfinite(x_)},
                              "manure_trade": tuple(float(t_) for t_ in (getattr(v, "manure_trade", None) or (0.0, 0.0))),
                              "land_types": dict(getattr(v, "land_types", None) or {}),
                              "n_target_relaxed": bool(getattr(v, "n_target_relaxed", False)),
                              # (0, the N balance's shortfall): the first item was the landscape floor's, which is
                              # no longer relaxed (K84, 27 October 2026); kept so earlier runs compare
                              "shortfall": (0.0, float(getattr(v, "balance_shortfall", 0.0) or 0.0)),
                              "manure_pool_price": float((getattr((getattr(pmod, "_last_projected_model", None) or m).supply_module.seen, "manure_pool_price", None) or {}).get(reg[:2], 0.0) or 0.0)}
                        for reg, v in s["supply"].items()},
           # the buffer strips' shares at the base solution, "class|target" (endotech.ghgTechBuff; at their initial
           # shares where the calibration holds)
           "buff_base": {reg: {f"{t_}|{g_}": float(x_) for (t_, g_), x_ in (getattr(v, "buff_shares", None) or {}).items()}
                         for reg, v in b["supply"].items() if getattr(v, "buff_shares", None)},
           "biod_base": {reg: dict(v.biod_shares) for reg, v in b["supply"].items() if getattr(v, "biod_shares", None)},
           "graz_biochar_base": {reg: dict(v.graz_biochar_shares) for reg, v in b["supply"].items()
                                 if getattr(v, "graz_biochar_shares", None)},
           # baseline manure trade per region (t N exported, imported), for the check against CAPRI's MTRADE
           "manure_trade_base": {reg: tuple(float(t_) for t_ in (getattr(v, "manure_trade", None) or (0.0, 0.0)))
                                 for reg, v in b["supply"].items()},
           "meta": {"conv": md.get("outer_converged"), "it": md.get("n_outer_iterations"),
                    "young_animals": (md.get("young_animal_prices"), md.get("young_animal_imbalance")),
                    "young_animal_markets": md.get("young_animal_markets"),
                    "seconds": round(time.time() - t0), "options": vars(a), "scenario_overrides": _over,
                    # the effective settings of the run (also written next to the pickle as <out>.settings.toml)
                    "settings": run_settings.to_dict(), "settings_changed": run_settings.diff(),
                    "market_supply_hessian": getattr((getattr(pmod, "_last_projected_model", None) or m).res,
                                                     "market_supply_hessian_info", None),
                    "market_supply_hessian_log": getattr((getattr(pmod, "_last_projected_model", None) or m).res,
                                                         "market_supply_hessian_log", None),
                    "base_iterations": b.get("metadata", {}).get("n_outer_iterations"),
                    # CAPRI's stop rule at the last iteration, baseline and scenario (capri_mod/utils/capri_stop.py)
                    "capri_stop": {lab_: (d_.get("metadata") or {}).get("capri_stop") for lab_, d_ in (("base", b), ("scen", s))},
                    # the regional solves' jump check per iteration (supply.nlp_jump_check, K79): the regions checked
                    # and those it switched to another start's solution (the detail per region: outer_history)
                    "nlp_jump_check": {lab_: (d_.get("metadata") or {}).get("nlp_jump_check") for lab_, d_ in (("base", b), ("scen", s))},
                     "prices": pmod.price_summary,
                     # regions where CAPRI's form failed (K55, K57): JRC121368's relaxed N target, or IPOPT's last point
                     # kept (non-optimal, as CAPRI)
                     "nlp_fallback": {lab_: dict((d_.get("metadata") or {}).get("nlp_fallback") or {})
                                      for lab_, d_ in (("baseline", b), ("scenario", s))},
                     # Norway's last price gap and product (K56; out of the convergence test from iteration 15)
                     "nor_price_gap": (s.get("metadata") or {}).get("nor_price_gap"),
                     "market_calibration_bound_hits": {lab_: (d_.get("metadata") or {}).get("market_calibration_bound_hits")
                                                       for lab_, d_ in (("base", b), ("scen", s))},
                     "pmp_source": (s.get("metadata") or {}).get("pmp_source"),
                     "pmp_capri_parts": (s.get("metadata") or {}).get("pmp_capri_parts"),
                     # regions whose NLP form needed the Green Deal's mineral caps relaxed (KNOWN_ISSUES K50)
                     "nlp_relaxed": dict((s.get("metadata") or {}).get("nlp_relaxed") or {}),
                     # regions whose last IPOPT point was kept (non-optimal, as CAPRI keeps a non-optimal solve)
                     "nlp_nonoptimal": {lab_: sorted(r_ for r_, v_ in d_["supply"].items()
                                                     if getattr(v_, "nlp_nonoptimal", None))
                                        for lab_, d_ in (("baseline", b), ("scenario", s))},
                     # the final market solve of the baseline and of the scenario met its balances (residual < 1e-7)
                     "market_converged": {lab_: bool(getattr(d_["market"], "converged", True))
                                          for lab_, d_ in (("baseline", b), ("scenario", s))}}}
    _pmm = (getattr(pmod, "_last_projected_model", None) or m).market_module
    out["eu_premium"] = {c: float(v) for c, v in (getattr(_pmm, "eu_premium", None) if getattr(_pmm, "eu_premium", None) is not None else {}).items()}
    # diagnostics: the final regional problems of selected regions (CAPRI_DUMP_REGIONS=SE32,NL34)
    import os as _os
    _dump = [r_ for r_ in _os.environ.get("CAPRI_DUMP_REGIONS", "").split(",") if r_]
    if _dump:
        _d = {}
        _pm = getattr(pmod, "_last_projected_model", None) or m       # the scenario's own model
        for r_ in _dump:
            md_ = _pm.supply_module._models.get(r_)
            if md_ is None:
                continue
            # the model's fields by attribute name or by their path in its state objects; the
            # dump's keys are the field names without the object and the leading underscore
            _d[r_] = {k_.rpartition(".")[2].lstrip("_"):
                      getattr(getattr(md_, k_.rpartition(".")[0]) if "." in k_ else md_, k_.rpartition(".")[2], None)
                      for k_ in ("res.last_aug", "res.last_plain", "ev.row_labels", "ev.land_types_used",
                                 "res.fert_tech_shares", "ev.n_intensity", "ev.cover", "ev.fall_floor", "res.last_grass_z",
                                 "ev.last_duals")}
            _d[r_].update({"acts": list(md_.acts), "Q": md_.Q, "f": md_.f, "net_revenues": md_.net_revenues.copy(),
                           "base": md_._base_levels(), "nb_price": getattr(_pm.supply_module.sv, "nbal_state", {}).get(r_),
                           "surplus_row": getattr(md_.ev, "surplus_row", None),
                           "balance_coefs": _pm.supply_module._balance_coefs(r_, md_)})
        pickle.dump(_d, open(a.out.replace(".pkl", "_dump.pkl"), "wb"))
    out["meta"]["run_manifest"] = run_manifest.finish()
    pickle.dump(out, open(a.out, "wb"))
    run_settings.save(str(a.out).rsplit(".", 1)[0] + ".settings.toml")
    with open(str(a.out).rsplit(".", 1)[0] + ".manifest.json", "w") as fh_:
        json.dump(out["meta"]["run_manifest"], fh_, indent=1)
    # the metadata against its declaration (capri_mod/run_meta.py): after the pickle is saved, so a
    # change of the metadata stops the run's table, never its results
    from capri_mod.run_meta import ResultsMeta
    ResultsMeta.model_validate(out["meta"])
    _results_dir = str(run_settings.get("run.results_dir") or "")
    if _results_dir:
        # the long results table (capri_mod/io_results.py): the scenario's rows and its reference's,
        # stored once; read back and checked against this pickle's blocks
        from capri_mod import io_results as _IO
        _rroot = Path(_results_dir) if Path(_results_dir).is_absolute() else ROOT / _results_dir
        _fam = _folder or _short.get(a.scenario) or {"greendeal": _short["greendeal2030"]}.get(a.scenario,
                                                                                                _short["f2f"])
        _ref = _SD.load(_fam).reference
        _git = out["meta"]["run_manifest"].get("git") or {}
        _own = (f"capri_data/scenarios/{_tf}/", f"capri_data/scenarios/{_ref}/")
        _fp = {"reference": _ref, "trajectory": _tf, "years": [_sy], "regions": _subset,
               "endotech": dict(_scen.endotech), "manure_trade": _scen.manure_trade,
               "biofuel_markets": _scen.biofuel_markets,
               "settings": {sec: {k: v for k, v in kv.items() if (sec, k) not in (("run", "scenarios_dir"),
                                                                                  ("run", "results_dir"))}
                            for sec, kv in run_settings.to_dict().items() if sec != "diagnostics"},
               "commit": _git.get("commit"), "data_tree": _git.get("data_tree"),
               # git's porcelain lines ("XY path"): an uncommitted file enters by its content
               "changed_files": {f: (__import__("hashlib").sha256((ROOT / f[2:].strip()).read_bytes()).hexdigest()
                                     if (ROOT / f[2:].strip()).is_file() else None)
                                 for f in _git.get("changed_files") or []},
               # the input files the reference depends on: the scenario folders other than its trajectory's and its
               # own are read for the scenario, the market Hessian's cache is a cache
               "inputs": {k: v for k, v in (out["meta"]["run_manifest"].get("inputs") or {}).items()
                          if not k.startswith(".cache/")
                          and (not k.startswith("capri_data/scenarios/") or k.startswith(_own))},
               "software": out["meta"]["run_manifest"].get("software")}
        # what the scenario adds to its reference's definition: the overrides on the command line and the scenario
        # files read (the reference's fingerprint leaves them out); with the results they make the run id
        _by = run_settings.get("run.base_year")
        _nu = len(_subset) if _subset else None
        _sparts = {"overrides": _over,
                   "inputs": {k: v for k, v in (out["meta"]["run_manifest"].get("inputs") or {}).items()
                              if k.startswith("capri_data/scenarios/")}}
        _rec = _IO.write_run(_IO.with_capri_codes(_IO.to_long(b, "base")), _IO.with_capri_codes(_IO.to_long(s, "scen")),
                             scenario=_scen.name, reference=_ref, year=_sy, fingerprint_parts=_fp,
                             scenario_parts=_sparts, meta=out["meta"], root=_rroot, summary=_IO.summary_of(out),
                             iterations=out["outer_history"],
                             created=(out["meta"]["run_manifest"].get("created") or None),
                             # CAPRI's result names (io_results.result_name), the label and series, the solve status
                             names={"result_name": _IO.result_name(_IO.short_name(_scen.name), _by, _sy,
                                                                   n_units=_nu, label=a.label),
                                    "reference_result_name": _IO.result_name(_IO.short_name(_ref), _by, _sy,
                                                                             n_units=_nu, label=a.label),
                                    "label": a.label, "series": a.series, "status": _IO.status_of(out["meta"])},
                             units=sorted(s["supply"]))
        _rid = _rec["run_id"]
        if _rec.get("duplicate"):
            print(f"long table: {_scen.name} {_rid[:12]} already stored (the same results and definition)", flush=True)
        _md = _IO.meta_dir(_rroot, _rid)
        if not _rec.get("duplicate"):               # an identical run keeps the first one's metadata
            run_settings.save(str(_md / "settings.toml"))
            with open(_md / "manifest.json", "w") as fh_:
                json.dump(out["meta"]["run_manifest"], fh_, indent=1)
        # the whole pickle (its metadata apart) rebuilt from the store must equal it exactly: the gate's comparison
        # (tools/check/compare_pickles_exact.py walk) at tolerance zero
        import importlib.util as _ilu
        _sp = _ilu.spec_from_file_location("_cmp", ROOT / "tools" / "check" / "compare_pickles_exact.py")
        _cmp = _ilu.module_from_spec(_sp)
        _sp.loader.exec_module(_cmp)
        _st = _IO.load_store(_rroot, _scen.name, _rid)
        _d = []
        for _k in out:
            if _k != "meta":
                _cmp.walk(out[_k], _st.get(_k), f"$.{_k}", _d, 0.0, set())
        print(f"long table: {_rroot / 'long'} | {_rec.get('result_name') or _scen.name} ({_scen.name}) {_rid}: "
              f"{_rec['rows']} rows, status {_rec.get('status') or '-'}; reference {_ref} "
              f"{_rec['reference_run_id']}" + (" (reused)" if _rec["reference_reused"] else "")
              + (" | the pickle rebuilt from the store: identical" if not _d
                 else f" | {len(_d)} DIFFERENCES between the pickle and the store"), flush=True)
        if _d:
            print("\n".join(map(str, _d[:20])), flush=True)
            sys.exit(1)
    _no = out["meta"]["nlp_nonoptimal"]
    _rl.log(f"{_RL.PROGRAM} went through all steps and is now finished")
    _rl.always(f"saved {a.out} | converged {out['meta']['conv']} in {out['meta']['it']} iterations, "
               f"{out['meta']['seconds']} s"
               f" | non-optimal regional solves kept: baseline {len(_no['baseline'])}, scenario {len(_no['scenario'])}"
               + (f" ({', '.join(_no['baseline'] + _no['scenario'])})" if _no['baseline'] or _no['scenario'] else "")
               + f" | PMP {out['meta'].get('pmp_source')}"
               + (f", NLP relaxed (mineral caps; foc_fb: DEP-49's retry): {out['meta']['nlp_relaxed']}" if out['meta'].get('nlp_relaxed') else "")
               + ("" if all(out["meta"]["market_converged"].values()) else
                  f" | MARKET NOT CONVERGED: {[k_ for k_, v_ in out['meta']['market_converged'].items() if not v_]}"))


if __name__ == "__main__":
    main()
