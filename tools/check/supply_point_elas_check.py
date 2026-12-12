"""CAPRI's point price elasticities of its supply models against the model's (the independence plan's stage 2.5, PMP
check; 6 December 2026).

CAPRI measures its supply models' response after their calibration (supply/calibrate_supply.gms l. 175-222): every
product's price of the objective raised by %priceShockPercent% (1), all regional models re-solved, the net put summed by
member state, p_netPutElas = (scenario / base - 1) x 100 / %priceShockPercent% (pricescen/reporting.gms l. 82-113;
young animals relative to the mean of supply and use), stored as p_elasSupp next to p_hessNqSupp
(results/arm/supply_elas_2_<BAS><SIM><CC>defaulta.gdx, calibrate_supply.gms l. 503-514). The model measures the same
experiment for its market supply Hessian (capri_mod/coupling/hessian.py, _market_supply_hessian, at the baseline's
calibration point) and stores the elasticities beside it (hessian.p_netPutElas, the cache's <key>.elas.parquet).

This check runs the model's baseline of the year on the member states' regions up to that measurement (or reads an
elasticity file a run wrote, --elas) and compares with CAPRI's p_elasSupp of the same year
(capri_data/validation/supply_calibration/capri_p_elasSupp_<year>.csv, with p_hessNQSupp beside it: the star-3.0
distribution's results/arm/supply_elas_2_17<SIM><CC>defaulta files, tools/build/extract_capri_supply_calibration.py;
until 8 December 2026 read from the raw set). CAPRI's results only check, they steer nothing.

    python tools/check/supply_point_elas_check.py [--ms AT,DE | --ms ALL] [--year 2030] [--elas FILE] [--out CSV]
                                                  [--feed-bulks capri] [--set KEY=VALUE ...]

Printed: the own-price elasticities by product (CAPRI, model, ratio), per member state and their summary; the
cross-price elasticities' agreement (sign, correlation). The pairs only in one of the two are counted.

The tolerance (the project lead, 8 December 2026: "ok" to 1% for the pairs where the model and CAPRI use the same
terms, each remaining gap explained in KNOWN_ISSUES): a pair agrees when |model / CAPRI - 1| < 1% (TOL); every own-price
pair outside it is listed, for its KNOWN_ISSUES entry. The 5% and 25% shares are kept as a summary of the spread (bands
chosen for reporting, 6 December 2026, not a tolerance).

The young animals (KNOWN_ISSUES K266): CAPRI's supply calibration measured their price experiments at other unit values
than its 2030 ones (the calibration run's dataOut UVAG, the model's young-animal values at its calibration point), as
its p_hessNqSupp and p_elasSupp of the same experiment show (yani_experiment_uvag). The check prints, per member state
and young animal, both unit values and the model's elasticity at the experiment's one (the model's x their ratio), the
comparison on the same terms.
"""
from __future__ import annotations

import argparse
import contextlib
import io
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
sys.path[:0] = [str(ROOT), str(ROOT / "tools" / "build"), str(ROOT / "tools" / "lib")]
# the young-animal goods' CAPRI products (the builder's balances: produced items)
from build_young_animals_2030 import BAL_BY_SEX  # noqa: E402

RAW = "nuvolaTeam/capri-mod-raw"
#: the tolerance on |model / CAPRI - 1| for the pairs where the model and CAPRI use the same terms (the project lead,
#: 8 December 2026)
TOL = 0.01
#: the model's young-animal rows and columns ("YANI:<good>") -> CAPRI's product
YANI_CODE = {"YANI:" + g: next(iter(items[0])) for g, items in BAL_BY_SEX.items()}


#: CAPRI's supply calibration's p_elasSupp and p_hessNqSupp per member state, kept in the repository
#: (tools/build/extract_capri_supply_calibration.py; until 8 December 2026 read from the raw set)
CAL_DIR = DATA_DIR / "validation" / "supply_calibration"


def _cal_table(name: str, year: int, ccs) -> pd.DataFrame:
    """CAPRI's parameter of the year (capri_p_elasSupp_<year>.csv or capri_p_hessNQSupp_<year>.csv: ms, x, y, value)
    for the member states ccs (the two letters; TU Turkey's TUR)."""
    f = CAL_DIR / f"{name}_{year}.csv"
    if not f.exists():
        print(f"no CAPRI file {f.relative_to(ROOT)} (tools/build/extract_capri_supply_calibration.py)", flush=True)
        return pd.DataFrame(columns=["ms", "x", "y", "value"])
    d = pd.read_csv(f, keep_default_na=False, float_precision="round_trip")
    two = d.ms.map(lambda m: "TU" if m == "TUR" else m[:2])
    miss = sorted(set(ccs) - set(two))
    if miss:
        print(f"{', '.join(miss)}: no CAPRI rows in {f.name}", flush=True)
    return d[two.isin(set(ccs))]


def capri_elas(year: int, ccs) -> pd.DataFrame:
    """CAPRI's p_elasSupp of the year's supply calibration for the member states ccs (the files' two letters, "TU"
    Turkey's): ms (CAPRI's code, AT000000 or TUR), x, y, capri."""
    d = _cal_table("capri_p_elasSupp", year, ccs)
    return pd.DataFrame({"ms": d.ms, "x": d.x, "y": d.y, "capri": d.value.astype(float)}).reset_index(drop=True)


#: CAPRI's young animals (OMYANI) and the input rows of their use (IYANI, O_TO_YANI; global/fromimpact/sets.gms)
YANI_INPUT = {"YCOW": "ICOW", "YHEI": "IHEI", "YBUL": "IBUL", "YCAF": "ICAF", "YCAM": "ICAM", "YLAM": "ILAM",
              "YPIG": "IPIG", "YCHI": "ICHI"}


def p_netPutElas_yani_den(NETF: float, use: float) -> float:
    """The denominator of CAPRI's young-animal elasticity, the mean of supply and use.

    CAPRI's GAMS (pricescen/reporting.gms l. 97-100):

          p_netPutElas(MS,OMYANI,OM_OBJE_SCEN) $ ((v_netPutQuant.l(MS,OMYANI) +2* v_youngAnimUse.l(MS,OMYANI)) GT eps)
           = ( p_netPutScens(OM_OBJE_SCEN,MS,OMYANI)-v_netPutQuant.l(MS,OMYANI) )
            /((v_netPutQuant.l(MS,OMYANI)+2*v_youngAnimUse.l(MS,OMYANI))*.5)     * 100/%priceShockPercent% ;

    NETF: the net put (v_netPutQuant, CAPRI's dataOut NETF), use: v_youngAnimUse (dataOut GROF of the input row)."""
    return (NETF + 2.0 * use) * 0.5


def yani_experiment_uvag(p_elasSupp_jj: float, den_j: float, p_inflationFactor: float, p_hessNqSupp_jj: float) -> float:
    """The unit value DATA(MS,"UVAG",j,"Y") CAPRI's supply calibration held when it measured young animal j's price
    experiment, from the two parameters it wrote of the same experiment (KNOWN_ISSUES K266).

    CAPRI's GAMS (supply/calibrate_supply.gms l. 443-452; the young animals' rows and columns, cap_to_trd(xxOmYani,
    xxOmYani)):

          p_hessNqSupp(RMS,XXX,YYY,"CAL") $ sum(sameas(RMS,MS),1)
               = sum( sameas(RMS,MS), sum( (cap_to_trd(ROWS,XXX),OM_OBJE_SCEN) $ (...),
                   [    ( p_netPutScens(OM_OBJE_SCEN,MS,ROWS) - v_netPutQuant.l(MS,ROWS) )
                      / ( DATA(MS,"UVAG",OM_OBJE_SCEN,"Y")*%priceShockPercent%/100 ) ...] * p_inflationFactor(MS)));

    and p_elasSupp = p_netPutElas (l. 508-509; its young-animal form, p_netPutElas_yani_den): the net put's change is
    p_elasSupp x den x 1% and p_hessNqSupp x DATA(UVAG) x 1% / p_inflationFactor, so DATA(UVAG) = p_elasSupp x den x
    p_inflationFactor / p_hessNqSupp."""
    return p_elasSupp_jj * den_j * p_inflationFactor / p_hessNqSupp_jj


def capri_yani_price_points(year: int, ccs) -> pd.DataFrame:
    """Per member state and young animal: the unit value CAPRI's supply calibration's price experiment held
    (yani_experiment_uvag), the model's at its calibration point (CAPRI's 2030 producer price PPRI since KNOWN_ISSUES
    K267, capri_young_animal_prices_<year>.csv ppri_<year>; CAPRI's reported UVAG before), their ratio, and CAPRI's
    reported UVAG. p_inflationFactor from the same file's beef column (the young animals' rows, p_hessNqSupp x UVAG /
    (p_elasSupp x den)). Columns: ms, x, uvag, model_value, uvag_experiment, ratio, p_inflationFactor. Member states
    without CAPRI's files are said and left out."""
    from huggingface_hub import hf_hub_download
    import pyarrow.dataset as pds
    sim = str(year)[2:]
    mvf = (DATA_DIR / "baselines" / "capri_greendeal_ref" / f"17{sim}" / "trajectories"
           / f"capri_young_animal_prices_{year}.csv")
    mv_ = pd.read_csv(mvf, keep_default_na=False, float_precision="round_trip")
    mv = {(m, p): float(x) for m, p, x in zip(mv_.ms, mv_["product"], mv_[f"ppri_{year}"])}
    out = []
    for cc in ccs:
        try:
            fd = hf_hub_download(RAW, f"capri/results/capmod/res_2_17{sim}cap_after_2014_cal{cc}defaulta/dataOut.parquet",
                                 repo_type="dataset")
        except Exception as e_:
            print(f"{cc}: the young animals' price points not computed, CAPRI's calibration run not reachable "
                  f"({type(e_).__name__})", flush=True)
            continue
        e = _cal_table("capri_p_elasSupp", year, [cc]).set_index(["ms", "x", "y"]).value.astype(float)
        h = _cal_table("capri_p_hessNQSupp", year, [cc]).set_index(["ms", "x", "y"]).value.astype(float)
        d = pds.dataset(fd).to_table(filter=(pds.field("d5") == str(year)) & (pds.field("d2") == "")
                                     & pds.field("d3").isin(["GROF", "NETF", "UVAG"])).to_pandas()
        for ms, dm in d.groupby("d1"):
            if not ms.startswith(cc) or (ms, "YCOW", "YCOW") not in e.index:
                continue
            v = dm.set_index(["d3", "d4"]).value
            den = {g: p_netPutElas_yani_den(float(v.get(("NETF", g), 0.0)), float(v.get(("GROF", i), 0.0)))
                   for g, i in YANI_INPUT.items() if ("GROF", i) in v.index}
            infl = [float(h[(ms, g, "BEEF")]) * float(v[("UVAG", "BEEF")]) / (float(e[(ms, g, "BEEF")]) * den[g])
                    for g in den if (ms, g, "BEEF") in e.index and (ms, g, "BEEF") in h.index
                    and abs(float(e[(ms, g, "BEEF")])) > 0.02 and ("UVAG", "BEEF") in v.index]
            if not infl:
                continue
            pinf = float(np.median(infl))
            for g in den:
                m2 = "TU" if ms == "TUR" else ms[:2]
                if (ms, g, g) in e.index and (ms, g, g) in h.index and float(h[(ms, g, g)]) and (m2, g) in mv:
                    ux = yani_experiment_uvag(float(e[(ms, g, g)]), den[g], pinf, float(h[(ms, g, g)]))
                    out.append(dict(ms=ms, x=g, uvag=float(v.get(("UVAG", g), np.nan)), model_value=mv[(m2, g)],
                                    uvag_experiment=ux, ratio=ux / mv[(m2, g)], p_inflationFactor=pinf))
    return pd.DataFrame(out, columns=["ms", "x", "uvag", "model_value", "uvag_experiment", "ratio",
                                      "p_inflationFactor"])


def model_elas(year: int, ms_list, feed_bulks: str = "", extra_settings=None) -> pd.DataFrame:
    """The model's p_netPutElas at its baseline of the year, measured on the regions of the member states ms_list (the
    two letters of CAPRI's codes): ms (the model's country), x, y, model. feed_bulks: market.hessian_feed_bulks for the
    measurement ("capri": the bulk prices held in the product experiments, as CAPRI's; "" the setting as it is)."""
    from capri_mod.model import CAPRIModel
    from capri_mod.projection import ProjectionModule, BaselineTrajectory
    from capri_mod.data.inputs import trajectories_dir
    from capri_mod.data.definitions import capri_ms
    from capri_mod import settings as _S
    _S.activate(_S.current().replace({"projection.sim_year": int(year),
                                      **({"market.hessian_feed_bulks": feed_bulks} if feed_bulks else {}),
                                      **(extra_settings or {})}))
    m = CAPRIModel(data_dir=str(DATA_DIR), verbose=False)
    traj = BaselineTrajectory.from_file(str(DATA_DIR / "scenarios" / f"capri_ref_{year}"))
    pmod = ProjectionModule(m, traj, capri_prices_dir=str(trajectories_dir(DATA_DIR, year)))
    data, _ = pmod.project_data(year)
    pm = pmod._model_for(data)
    from capri_mod.data.definitions import REGION_TO_COUNTRY
    regions = [r for r in pm.data["areas"].index
               if ms_list == ["ALL"] or capri_ms(REGION_TO_COUNTRY.get(r, r))[:2] in set(ms_list)]
    if not regions:
        raise SystemExit(f"no model region in {ms_list}")
    print(f"the model's {year} baseline on {len(regions)} regions of {','.join(ms_list)}, to the market supply "
          f"Hessian's measurement", flush=True)
    with contextlib.redirect_stdout(io.StringIO()):
        pm.run(scenario="BASELINE", regions=regions, max_outer_iter=1)
    info = dict(getattr(pm.res, "market_supply_hessian_info", None) or {})
    el = getattr(pm.res, "market_supply_elas", None)
    if el is None:
        raise SystemExit(f"the market supply Hessian ({info.get('source')}: {info.get('file')}) has no elasticities "
                         "beside it (cached before 6 December 2026): remove that cache file to measure again")
    print(f"the measurement: {info.get('source')}, {info.get('elasticities')}", flush=True)
    return el.rename(columns={"p_netPutElas": "model"})


def to_capri_codes(el: pd.DataFrame) -> pd.DataFrame:
    """The model's codes to CAPRI's: the member state (capri_ms: AT000000, TUR), the young animals' goods
    (YANI_CODE)."""
    from capri_mod.data.definitions import capri_ms
    e = el.copy()
    e["ms"] = [capri_ms(str(c)) for c in e.ms]
    e["x"] = e.x.map(lambda c: YANI_CODE.get(c, c))
    e["y"] = e.y.map(lambda c: YANI_CODE.get(c, c))
    return e


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ms", default="AT",
                    help="member states, the two letters of CAPRI's codes (comma-separated); ALL: every region of the "
                         "model (or every member state of the --elas file)")
    ap.add_argument("--year", type=int, default=2030)
    ap.add_argument("--elas", type=Path, default=None,
                    help="an elasticity file a run wrote (the Hessian cache's <key>.elas.parquet) instead of a run")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--feed-bulks", default="", choices=("", "capri", "with_products"),
                    help="the measurement's feed bulk prices (market.hessian_feed_bulks): capri holds them in the "
                         "product experiments, as CAPRI's (KNOWN_ISSUES K266)")
    ap.add_argument("--set", action="append", default=[], metavar="KEY=VALUE",
                    help="a setting for the measurement's run, as run_f2f.py's --set (e.g. supply.pmp_source=recipe: "
                         "the recipe's PMP terms, the PMP switch, 9 December 2026); repeatable")
    a = ap.parse_args()
    import json as _json
    extra = {}
    for kv in a.set:
        k, v = kv.split("=", 1)
        try:
            extra[k] = _json.loads(v)
        except ValueError:
            extra[k] = v
    ms_list = [x.strip() for x in a.ms.split(",") if x.strip()]
    if a.elas is not None:
        mod = pd.read_parquet(a.elas).rename(columns={"p_netPutElas": "model"})
    else:
        mod = model_elas(a.year, ms_list, a.feed_bulks, extra)
    mod = to_capri_codes(mod)
    if a.ms != "ALL":
        mod = mod[mod.ms.str[:2].isin(ms_list)]
    ccs = sorted({c[:2] for c in mod.ms}) if a.ms == "ALL" else ms_list
    cap = capri_elas(a.year, ccs)
    if cap.empty:
        # (no CAPRI file reachable, e.g. without access to the raw set: the model's elasticities are in the file the
        # measurement line names; compare them later with --elas)
        print("no CAPRI file reachable: nothing compared", flush=True)
        return
    # the pairs CAPRI reports (its p_elasSupp: rows with an own-price elasticity; supply/calibrate_supply.gms
    # l. 508-509)
    j = cap.merge(mod, on=["ms", "x", "y"], how="left")
    j["model"] = j.model.fillna(0.0)
    own = j[j.x == j.y].copy()
    own["ratio"] = own.model / own.capri
    print(f"\nown-price elasticities, CAPRI's {a.year} supply calibration (p_elasSupp) and the model's (p_netPutElas)")
    for ms, g in own.groupby("ms"):
        print(f"{ms}: " + ", ".join(f"{r.x} {r.capri:.2f}/{r.model:.2f}" for r in g.itertuples()))
    tab = own.groupby("x").agg(n=("ratio", "size"), capri_median=("capri", "median"), model_median=("model", "median"),
                               ratio_median=("ratio", "median"),
                               within_25pct=("ratio", lambda s: float(((s - 1).abs() < 0.25).mean())))
    print("\nby product (member states with CAPRI's own-price elasticity):")
    print(tab.round(2).to_string())
    if own.ms.nunique() > 1:
        bym = own.groupby("ms")["ratio"].agg(n="size", ratio_median="median",
                                             within_5pct=lambda s: float(((s - 1).abs() < 0.05).mean()),
                                             within_25pct=lambda s: float(((s - 1).abs() < 0.25).mean()))
        print("\nby member state:")
        print(bym.round(2).to_string())
    r = own.ratio.replace([np.inf, -np.inf], np.nan).dropna()
    print(f"\nall own-price pairs: {len(own)}, the model's 0 (no response) {int((own.model == 0).sum())}, ratio median "
          f"{r.median():.2f}, within the tolerance ({TOL:.0%}): {((r - 1).abs() < TOL).mean():.1%}; within 5%: "
          f"{((r - 1).abs() < 0.05).mean():.1%}, within 25%: {((r - 1).abs() < 0.25).mean():.1%}, within 50%: "
          f"{((r - 1).abs() < 0.5).mean():.1%}")
    out_ = own[~((own.ratio - 1).abs() < TOL)].sort_values("ratio")
    if len(out_):
        print(f"own-price pairs outside the tolerance ({len(out_)}; each to be explained in KNOWN_ISSUES):")
        for r_ in out_.itertuples():
            print(f"  {r_.ms} {r_.x}: CAPRI {r_.capri:.3f}, model {r_.model:.3f}, ratio {r_.ratio:.3f}")
    # the young animals: the unit value CAPRI's experiment held against the model's at its calibration point (K266,
    # K267: CAPRI's reported UVAG until 8 December 2026, its producer price PPRI since); the model's elasticity at the
    # experiment's unit value is the model's x their ratio (the supply models' response is linear in the price change;
    # the denominators are the base quantities)
    yp = capri_yani_price_points(a.year, sorted({m[:2] for m in own[own.x.isin(list(YANI_INPUT))].ms}))
    if len(yp):
        y_ = own.merge(yp.rename(columns={"ratio": "uv_ratio"}), on=["ms", "x"], how="inner")
        y_["ratio_at_point"] = y_.model * y_.uv_ratio / y_.capri
        print(f"\nthe young animals at the unit value of CAPRI's price experiment (p_hessNqSupp and p_elasSupp; "
              f"p_inflationFactor {yp.p_inflationFactor.min():.4f}-{yp.p_inflationFactor.max():.4f}):")
        for r_ in y_.itertuples():
            print(f"  {r_.ms} {r_.x}: CAPRI's 2030 UVAG {r_.uvag:.1f}, the model's value {r_.model_value:.1f} (PPRI), "
                  f"the experiment's {r_.uvag_experiment:.1f} "
                  f"(x {r_.uv_ratio:.4f}); elasticity CAPRI {r_.capri:.3f}, model {r_.model:.3f}, model at the "
                  f"experiment's unit value {r_.model * r_.uv_ratio:.3f} (ratio {r_.ratio_at_point:.4f})")
        ok = ((y_.ratio_at_point - 1).abs() < TOL)
        print(f"  within the tolerance at the experiment's unit value: {int(ok.sum())} of {len(y_)}; outside: "
              + (", ".join(f"{r_.ms} {r_.x} {r_.ratio_at_point:.3f}" for r_ in y_[~ok].itertuples()) or "none"))
    cr = j[(j.x != j.y)]
    nz = cr[(cr.capri != 0) & (cr.model != 0)]
    print(f"cross-price pairs: {len(cr)} (CAPRI's), the model's nonzero {int((cr.model != 0).sum())}; where both: "
          f"{len(nz)}, same sign {(np.sign(nz.capri) == np.sign(nz.model)).mean():.1%}, correlation "
          f"{nz[['capri', 'model']].corr().iloc[0, 1]:.2f}" if len(nz) > 1 else f"cross-price pairs: {len(cr)}")
    only_m = mod.merge(cap, on=["ms", "x", "y"], how="left")
    only_m = only_m[only_m.capri.isna() & (only_m.x == only_m.y) & ~only_m.x.str.startswith("FEEDBLK:")]
    if len(only_m):
        print(f"own-price elasticities of the model without CAPRI's: {len(only_m)} "
              f"({only_m.x.value_counts().head(12).to_dict()})")
    if a.out:
        j.to_csv(a.out, index=False)


if __name__ == "__main__":
    main()
