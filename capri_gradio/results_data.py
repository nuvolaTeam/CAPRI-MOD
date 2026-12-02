"""The results browser's reading layer (capri_gradio/results_browser.py): read-only over a results store.

A results store (the run script's run.results_dir; capri_mod/io_results.py) holds
  runs/                 one record per stored run (a reference's or a scenario's), its run id the SHA-256 of its
                        results and its definition (io_results.run_id_of)
  long/                 the results in CAPRI's DATAOUT layout, scenario and run_id as columns (not partitioned)
  summary/, iterations/ the run script's EU summaries and the outer iterations' records (encode_record's rows)
  meta/<run id>/        meta.json, settings.toml, manifest.json
The page shows a run id's first ID_SHOWN characters; a unique prefix names a run.
This module turns them into the tables the browser shows; it writes nothing. The comparisons with CAPRI use the check
tools' own code and references (tools/check/compare_baseline_capri.py, tools/check/compare_runs.py), so the browser
shows the same numbers they print.
"""
from __future__ import annotations

import importlib.util
import json
from functools import lru_cache
from pathlib import Path
from typing import Optional, Sequence

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
__import__("sys").path.insert(0, str(ROOT))
from capri_mod import io_results as IO  # noqa: E402
from capri_mod.data.definitions import CROPS  # noqa: E402

#: the dimensions of a stored row a view can filter on and pivot by, with the browser's names for them
DIMS = {"region": "region", "rows": "item (rows)", "cols": "column (cols)", "dim5": "dim5"}
#: the values a view can show for a scenario run
MEASURES = ("scenario", "baseline", "scenario - baseline", "% change")


def default_store() -> Path:
    """The store the run script writes to: the setting run.results_dir, relative to the repository's root."""
    from capri_mod.settings import current
    d = str(current().get("run.results_dir") or "results")
    return Path(d) if Path(d).is_absolute() else ROOT / d


# --------------------------------------------------------------------------- #
# Runs and their metadata
# --------------------------------------------------------------------------- #
def _full(root, scenario: str, run_id: str) -> str:
    """A scenario run's whole id from a unique prefix (the labels' ID_SHOWN characters)."""
    return run_id if len(run_id) == 64 else run_record(root, scenario, run_id)["run_id"]


def read_meta(root, scenario: str, run_id: str) -> dict:
    p = IO.meta_dir(root, _full(root, scenario, run_id)) / "meta.json"
    return json.loads(p.read_text()) if p.is_file() else {}


def read_settings(root, scenario: str, run_id: str) -> str:
    p = IO.meta_dir(root, _full(root, scenario, run_id)) / "settings.toml"
    return p.read_text() if p.is_file() else ""


def _flat_text(d) -> str:
    """A settings or overrides record as "key=value" text ("" when empty)."""
    if not d:
        return ""
    out = []

    def walk(x, pre):
        if isinstance(x, dict):
            for k, v in x.items():
                walk(v, f"{pre}.{k}" if pre else str(k))
        else:
            out.append(f"{pre}={x}")
    walk(d, "")
    return "; ".join(out)


def runs(root) -> pd.DataFrame:
    """The store's scenario runs, newest first, with their convergence, settings changed and code version."""
    r = IO._runs(Path(root))
    if r.empty:
        return pd.DataFrame(columns=["seq", "created", "result name", "label", "series", "status", "scenario", "run_id", "reference", "reference_run_id",
                                     "converged", "market converged", "base iterations", "iterations", "seconds",
                                     "regions", "settings changed", "overrides", "commit", "note"])
    rows = []
    # CAPRI-style result names and the solve status (io_results.catalogue: given afterwards to earlier runs)
    cat = IO.catalogue(Path(root)).set_index("run_id")
    for rec in r[r["kind"] == "scenario"].sort_values("seq", ascending=False).to_dict("records"):
        m = read_meta(root, rec["scenario"], rec["run_id"])
        c = cat.loc[str(rec["run_id"])[:12]] if str(rec["run_id"])[:12] in cat.index else {}
        mc = m.get("market_converged") or {}
        reg = str((m.get("options") or {}).get("regions") or "")
        git = ((m.get("run_manifest") or {}).get("git") or {})
        rows.append({"seq": int(rec["seq"]), "created": rec["created"],
                     "result name": c.get("result_name", "") if len(c) else "", "label": rec.get("label") or "",
                     "series": rec.get("series") or "", "status": c.get("status", "") if len(c) else "",
                     "scenario": rec["scenario"],
                     "run_id": rec["run_id"], "reference": rec["reference"],
                     "reference_run_id": rec["reference_run_id"], "converged": m.get("conv"),
                     "market converged": "/".join(str(mc.get(k, "")) for k in ("baseline", "scenario")) if mc else "",
                     "base iterations": m.get("base_iterations"), "iterations": m.get("it"),
                     "seconds": m.get("seconds"),
                     "regions": len([x for x in reg.split(",") if x]) or "all",
                     "settings changed": _flat_text(m.get("settings_changed")),
                     "overrides": _flat_text(m.get("scenario_overrides")),
                     "commit": (f"{str(git.get('commit', ''))[:7]} {git.get('branch') or ''}".strip()
                                + (f" +{len(git.get('changed_files') or [])} changed"
                                   if git.get("changed_files") else "")),
                     "note": rec.get("note") or ""})
    return pd.DataFrame(rows)


#: the characters of a run id shown in the page's labels (a unique prefix names a run, as a git commit's)
ID_SHOWN = 12


#: the scenario of CAPRI's Green Deal run that the "Green Deal 2030 · CAPRI's run" comparison holds (capri_data/
#: validation/greendeal_2030: CAPRI's 2030 step res_2_1730greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00),
#: and the Farm-to-Fork scenarios JRC121368's figures are for (farm_to_fork_jrc121368 and its variants)
GD_CAPRI_SCENARIO = "greendeal_lnds8_org18_pest20_mine13crp_surp30_diet00_oth00"
F2F_SCENARIO_PREFIX = "farm_to_fork"


def capri_comparison_holds(scenario: str, kind: str):
    """(True, "") where the comparison kind ("Green Deal 2030 · ..." or "Farm-to-Fork 2030 · ...") holds CAPRI's result
    for the run's scenario, else (False, why): each comparison has CAPRI's result of one scenario, and a run of another
    (a carbon-tax run against CAPRI's Green Deal step) would read the two policies' difference as the model's gap."""
    f2f = kind.startswith("Farm-to-Fork")
    if (scenario.startswith(F2F_SCENARIO_PREFIX) if f2f else scenario == GD_CAPRI_SCENARIO):
        return True, ""
    want = F2F_SCENARIO_PREFIX + "..." if f2f else GD_CAPRI_SCENARIO
    return False, (f"This comparison holds CAPRI's result for the scenario {want} only; the run is {scenario}, for "
                   "which no CAPRI result is held (for a carbon-tax run, CAPRI's run of the tax scenario is requested "
                   "from the CAPRI team). Its 2030 baseline can be compared in the '2030 baseline' tab.")

def run_label(scenario: str, run_id: str) -> str:
    return f"{scenario} | {run_id[:ID_SHOWN]}"


def run_shown(scenario: str, run_id: str, created="") -> str:
    """What a run dropdown shows: the run's date and time (its record's created, to the minute; first, so a long
    scenario name does not hide it), then the label."""
    d = str(created or "")[:16]
    return f"{d} · {run_label(scenario, run_id)}" if d else run_label(scenario, run_id)


def run_choices(root) -> list:
    """The store's runs for a dropdown, newest first: (shown text with the date, the label the callbacks parse)."""
    r = runs(root)
    return [(run_shown(s, i, c), run_label(s, i)) for s, i, c in zip(r["scenario"], r["run_id"], r["created"])]


# --------------------------------------------------------------------------- #
# Names beside the codes
# --------------------------------------------------------------------------- #
CODES = ROOT / "capri_data" / "codes"


def _texts(name: str) -> dict:
    t = pd.read_csv(CODES / "capri" / f"{name}.csv", dtype=str, keep_default_na=False)
    return {c: " ".join(x.split()) for c, x in zip(t["code"], t["text"]) if x.strip()}


def _mapped(fname: str, col: str) -> dict:
    """A model code -> the CAPRI codes it stands for, where they are not the code itself."""
    m = pd.read_csv(CODES / fname, dtype=str, keep_default_na=False)
    out = {}
    for c, v in zip(m["code"], m[col]):
        caps = [x for x in v.split(";") if x]
        if caps and caps != [c]:
            out[c] = caps
    return out


@lru_cache(maxsize=1)
def _name_tables() -> dict:
    rows, cols = _texts("ROWS"), _texts("COLS")
    return {"own": {**cols, **rows},           # ROWS's text where both sets have one (products, items)
            "rall": _texts("RALL"),
            "acts": _mapped("model_activities.csv", "capri_codes"),
            "comm": _mapped("model_commodities.csv", "capri_code"),
            "trade": _mapped("model_trade_regions.csv", "capri_rm")}


def _joined(names: list) -> str:
    """Several CAPRI texts as one name: their common leading words, then what differs ("Male adult fattening activity
    (low final weight / high final weight)"); joined by " + " where they share no word."""
    if len(names) == 1:
        return names[0]
    words = [n.split() for n in names]
    k = 0
    while all(len(w) > k + 1 for w in words) and len({w[k] for w in words}) == 1:
        k += 1
    if k == 0:
        return " + ".join(names)
    return " ".join(words[0][:k]) + " (" + " / ".join(" ".join(w[k:]) for w in words) + ")"


def code_name(code, dim: str = "", block: Optional[str] = None) -> str:
    """A code's name from CAPRI's own texts (capri_data/codes/capri: ROWS.csv, then COLS.csv; RALL.csv for regions).
    A model code standing for other CAPRI codes is named by them (codes/model_activities.csv for an activity,
    model_commodities.csv for a product of the market block, model_trade_regions.csv for a market region; several
    CAPRI codes joined by " + "). A composite code (a|b) is named part by part. "" where nothing names it."""
    c = str(code or "")
    if not c:
        return ""
    T = _name_tables()

    def join(caps, table):
        names = [table.get(x, "") for x in caps]
        return _joined(names) if all(names) else ""

    regional = dim == "region" or (block == "market" and dim == "dim5")
    if regional and c in T["rall"]:
        return T["rall"][c]
    if block == "market" and c in T["comm"]:
        n = join(T["comm"][c], T["own"])
        if n:
            return n
    if block != "market" and c in T["acts"]:
        n = join(T["acts"][c], T["own"])
        if n:
            return n
    if c in T["own"]:
        return T["own"][c]
    if c in T["rall"]:
        return T["rall"][c]
    if c in T["trade"]:
        n = join(T["trade"][c], T["rall"])
        if n:
            return n
    if "|" in c:
        parts = c.split("|")
        named = [code_name(p, dim, block) for p in parts]
        if any(named):
            return " | ".join(n or p for n, p in zip(named, parts))
    return ""


#: the characters of a name shown beside its code in dropdowns and charts (the tables' name columns keep it whole)
NAME_SHOWN = 48


def code_label(code, dim: str = "", block: Optional[str] = None) -> str:
    """The code with its name beside it ("SWHE · Soft wheat"), the name cut at NAME_SHOWN characters; or the code
    alone (no name, or a name that only repeats the code)."""
    n = code_name(code, dim, block)
    if not n or n.strip().lower() == str(code).lower():
        return str(code)
    return f"{code} · {n if len(n) <= NAME_SHOWN else n[:NAME_SHOWN - 1].rstrip() + '…'}"


def with_names(df: pd.DataFrame, block: Optional[str] = None) -> pd.DataFrame:
    """A table of stored rows with a name column after each of region, rows, cols and dim5 that has a named value."""
    d = df.copy()
    blocks = d["block"] if (block is None and "block" in d.columns) else pd.Series(block, index=d.index)
    for dim in ("region", "rows", "cols", "dim5"):
        if dim in d.columns:
            keys = list(zip(d[dim], blocks))
            named = {k: code_name(k[0], dim, k[1]) for k in set(keys)}
            names = pd.Series([named[k] for k in keys], index=d.index, dtype=object)
            if names.astype(bool).any():
                d.insert(d.columns.get_loc(dim) + 1, f"{dim} name", names)
    return d


def parse_label(label: str) -> tuple:
    s, r = label.split(" | ")
    return s.strip(), r.strip()


def run_record(root, scenario: str, run_id: str) -> dict:
    """A scenario run's record, by its id or a unique prefix of it (the labels show ID_SHOWN characters)."""
    r = IO._runs(Path(root))
    r = r[(r["scenario"] == scenario) & (r["run_id"].astype(str).str.startswith(run_id)) & (r["kind"] == "scenario")]
    if len(r) != 1:
        raise KeyError(f"{root}: {len(r)} stored scenario runs {scenario} {run_id}")
    return r.iloc[0].to_dict()


def run_summary(root, scenario: str, run_id: str) -> dict:
    """The run's metadata worth reading first: convergence, solver fallbacks, settings changed, the code version."""
    m = read_meta(root, scenario, run_id)
    keep = ("conv", "it", "base_iterations", "seconds", "market_converged", "capri_stop", "settings_changed",
            "scenario_overrides", "nlp_fallback", "nlp_relaxed", "nlp_nonoptimal", "market_calibration_bound_hits",
            "nor_price_gap", "pmp_source", "market_supply_hessian")
    out = {k: m[k] for k in keep if k in m}
    opt = m.get("options") or {}
    out["options"] = {k: v for k, v in opt.items() if v not in (None, "", False)}
    man = m.get("run_manifest") or {}
    out["run_manifest"] = {"created": man.get("created"), "git": {k: v for k, v in (man.get("git") or {}).items()
                                                                if k in ("commit", "branch", "changed_files")}}
    return out


# --------------------------------------------------------------------------- #
# The outer iterations
# --------------------------------------------------------------------------- #
#: the convergence measures of an outer iteration (capri_mod/model.py, outer_history[...]["conv"])
CONV_MEASURES = {"last_change": "largest price change since the last iteration",
                 "gap": "largest gap of the price signal to its target",
                 "capri.max": "CAPRI's stop test (capmod/price_forecast.gms): largest change of a member state's "
                              "production, feed use or price since the last iteration, %",
                 "yani": "young animals' market imbalance",
                 "nbal": "largest nitrogen-balance price update",
                 "pool": "manure pool imbalance",
                 "cal": "market calibration residual"}


def _iter_record(root, scenario: str, run_id: str) -> list:
    rec = IO._record(root, "iterations", scenario, run_id)
    return rec if isinstance(rec, list) else []


def iterations(root, scenario: str, run_id: str) -> pd.DataFrame:
    """The baseline's and the scenario's outer iterations, one row per iteration and convergence measure (long, for a
    line chart): point, it, measure, value."""
    rec = run_record(root, scenario, run_id)
    rows = []
    for point, (s, r) in (("baseline", (rec["reference"], rec["reference_run_id"])),
                          ("scenario", (scenario, rec["run_id"]))):
        for x in _iter_record(root, s, r):
            c = x.get("conv") or {}
            vals = {k: c.get(k) for k in CONV_MEASURES if "." not in k}
            vals["capri.max"] = (c.get("capri") or {}).get("max")
            for k, v in vals.items():
                if isinstance(v, (int, float)) and np.isfinite(v):
                    rows.append({"point": point, "it": int(x.get("it", 0)), "measure": k, "value": float(v)})
    return pd.DataFrame(rows, columns=["point", "it", "measure", "value"])


# --------------------------------------------------------------------------- #
# Results: one run's scenario against its baseline, two runs against each other
# --------------------------------------------------------------------------- #
_KEY = ["block", "region", "dim5", "cols", "rows"]


@lru_cache(maxsize=8)
def _partition(root: str, scenario: str, run_id: str) -> pd.DataFrame:
    return IO.read_partition(root, scenario, run_id)


def points(root, scenario: str, run_id: str) -> tuple:
    """(baseline rows, scenario rows) of a stored scenario run."""
    rec = run_record(root, scenario, run_id)
    return (_partition(str(root), rec["reference"], rec["reference_run_id"]),
            _partition(str(root), scenario, rec["run_id"]))


def _filtered(df: pd.DataFrame, block: Optional[str], filters: dict) -> pd.DataFrame:
    if block:
        df = df[df["block"] == block]
    for dim, vals in (filters or {}).items():
        if vals:
            df = df[df[dim].isin(list(vals))]
    return df


def choices(df: pd.DataFrame, block: Optional[str], filters: dict, dim: str) -> list:
    """The values of a dimension left after the block and the OTHER dimensions' filters."""
    other = {k: v for k, v in (filters or {}).items() if k != dim}
    return sorted(map(str, _filtered(df, block, other)[dim].unique()))


def joined(a: pd.DataFrame, b: pd.DataFrame, block: Optional[str], filters: dict) -> pd.DataFrame:
    """Two sets of rows matched on block, region, dim5, cols and rows: a, b, b - a and the % change (b / a - 1, NaN
    where a is 0). A row in one set only keeps NaN on the other side."""
    a_, b_ = _filtered(a, block, filters), _filtered(b, block, filters)
    m = a_[_KEY + ["unit", "value"]].merge(b_[_KEY + ["unit", "value"]], on=_KEY, how="outer",
                                           suffixes=("_a", "_b"))
    m["unit"] = m["unit_a"].fillna(m["unit_b"]).fillna("")
    m = m.drop(columns=["unit_a", "unit_b"]).rename(columns={"value_a": "a", "value_b": "b"})
    m["b - a"] = m["b"] - m["a"]
    with np.errstate(divide="ignore", invalid="ignore"):
        m["% change"] = np.where(m["a"].abs() > 0, (m["b"] / m["a"] - 1.0) * 100.0, np.nan)
    return m.sort_values(_KEY).reset_index(drop=True)


def scenario_vs_baseline(root, scenario: str, run_id: str, block: Optional[str], filters: dict) -> pd.DataFrame:
    base, scen = points(root, scenario, run_id)
    return joined(base, scen, block, filters).rename(
        columns={"a": "baseline", "b": "scenario", "b - a": "scenario - baseline"})


def pivot(df: pd.DataFrame, measure: str, row_dim: str, col_dim: str) -> pd.DataFrame:
    """A joined table as CAPRI's GUI shows it: one dimension down, one across, one measure in the cells. The cells
    are single stored rows: the other dimensions must be fixed by the filters, else the view says so (no sums: units
    and prices do not add up)."""
    if df.empty:
        return pd.DataFrame()
    keys = [row_dim] + ([col_dim] if col_dim and col_dim != row_dim else [])
    dup = df.duplicated(keys, keep=False)
    if dup.any():
        free = [d for d in DIMS if d not in keys and df[d].nunique() > 1]
        raise ValueError("several stored rows per cell: fix " + ", ".join(DIMS[d] for d in free)
                         + " with a filter, or pivot by it")
    if len(keys) == 1:
        return df.set_index(row_dim)[[measure]]
    return df.pivot(index=row_dim, columns=col_dim, values=measure)


def compare_runs(root_a, label_a: str, point_a: str, root_b, label_b: str, point_b: str,
                 block: Optional[str], filters: dict) -> pd.DataFrame:
    """Two stored runs' rows (each its baseline or its scenario) matched: A, B, B - A, % change."""
    sa, ra = parse_label(label_a)
    sb, rb = parse_label(label_b)
    a = points(root_a, sa, ra)[0 if point_a == "baseline" else 1]
    b = points(root_b, sb, rb)[0 if point_b == "baseline" else 1]
    return joined(a, b, block, filters).rename(columns={"a": "A", "b": "B", "b - a": "B - A"})


def deviation_summary(df: pd.DataFrame, a: str, b: str) -> pd.DataFrame:
    """Per block and column (cols): rows matched, rows in one run only, rows that differ, the largest and the median
    absolute relative difference (|b - a| / max(|a|, |b|), 0 where both are 0)."""
    if df.empty:
        return pd.DataFrame()
    x = df.copy()
    both = x[a].notna() & x[b].notna()
    den = np.maximum(x[a].abs(), x[b].abs())
    with np.errstate(divide="ignore", invalid="ignore"):
        x["rel"] = np.where(den > 0, (x[b] - x[a]).abs() / den, 0.0)
    x["both"], x["differ"] = both, both & (x[a] != x[b])
    g = x.groupby(["block", "cols"], dropna=False)
    out = pd.DataFrame({"rows matched": g["both"].sum(), "one run only": g["both"].apply(lambda s: int((~s).sum())),
                        "rows differing": g["differ"].sum(),
                        "max |rel diff| %": g.apply(lambda d: d.loc[d["both"], "rel"].max() * 100,
                                                    include_groups=False),
                        "median |rel diff| %": g.apply(lambda d: d.loc[d["both"], "rel"].median() * 100,
                                                       include_groups=False)})
    return out.reset_index().sort_values("max |rel diff| %", ascending=False, na_position="last")


# --------------------------------------------------------------------------- #
# Against CAPRI: the check tools' comparisons, on a stored run
# --------------------------------------------------------------------------- #
def _tool(name: str):
    spec = importlib.util.spec_from_file_location(f"_check_{name}", ROOT / "tools" / "check" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _loaded(root, scenario: str, run_id: str) -> dict:
    return IO.load_store(str(root), scenario, run_id)


def baseline_vs_capri(root, scenario: str, run_id: str) -> pd.DataFrame:
    """tools/check/compare_baseline_capri.py on the run: the model's 2030 baseline against CAPRI's own 2030 reference
    (EU27 activity levels, animals in CAPRI's units, market production and domestic use; market prices against CAPRI's
    member states' market prices, KNOWN_ISSUES K171)."""
    o = _loaded(root, scenario, run_id)
    if not o.get("base_market"):
        return pd.DataFrame()
    rows = _tool("compare_baseline_capri").rows(o)
    df = pd.DataFrame(rows, columns=["block", "model code", "CAPRI code", "model", "CAPRI"])
    df["dev %"] = (df["model"] / df["CAPRI"] - 1.0) * 100.0
    return df


def jrc_indicators(root, labels: Sequence[str]) -> pd.DataFrame:
    """tools/check/compare_runs.py's indicators (% change from the baseline, EU27) for one or more runs, beside the
    Farm-to-Fork figures JRC121368 published from CAPRI."""
    cr = _tool("compare_runs")
    cols = {}
    for lab in labels:
        s, r = parse_label(lab)
        cols[lab] = cr.indicators(_loaded(root, s, r))
    df = pd.DataFrame(cols)
    df["JRC121368 (CAPRI)"] = pd.Series(cr.CAPRI)
    df.index.name = "indicator"
    return df.reset_index()


# --------------------------------------------------------------------------- #
# Maps and member-state charts: the regional units' results on NUTS 2024
# --------------------------------------------------------------------------- #
#: units of stored rows whose values add up over regions (areas, heads, quantities, emissions, money, hours); a row of
#: another unit, or of none recorded, is never summed: where a map or a member-state bar would need a sum of it, the
#: value is left empty
ADDITIVE_UNIT_PREFIXES = ("1000 ha", "1000 t", "1000 heads", "kt", "t ", "EUR 1000", "EUR million", "million hours")


def additive(unit: str) -> bool:
    u = str(unit or "")
    return any(u.startswith(p) for p in ADDITIVE_UNIT_PREFIXES)


@lru_cache(maxsize=1)
def _outside_units() -> pd.DataFrame:
    """CAPRI's units the NUTS-2024 table does not link, one shape each (capri_gradio/geo/units_outside_nuts2024.csv,
    build_units_outside_nuts2024.py): the UK on NUTS 2021 level 1, the Western Balkans' countries and Turkey's NUTS-1
    regions on NUTS 2024; nuts_id, country, name, capri_unit, nuts_version, nuts_level, nuts_codes, geometry."""
    return pd.read_csv(Path(__file__).resolve().parent / "geo" / "units_outside_nuts2024.csv", keep_default_na=False)


def nuts_mapping() -> pd.DataFrame:
    """CAPRI's regional units linked to NUTS-2024 regions (capri_mod/nuts_reporting.py): capri_unit, nuts2024, group,
    weight (the region's share of its group's utilised agricultural area); for the maps, with the units outside that
    table (_outside_units: the UK, the Western Balkans, Turkey), one shape per unit (column nuts2024 then holds the
    shape's NUTS code: a NUTS-2021 level-1 code for the UK, a country or NUTS-1 code of NUTS 2024 for the others)."""
    from capri_mod import nuts_reporting as NR
    m = NR.load_mapping()
    o = _outside_units()
    o = o[~o["capri_unit"].isin(m["capri_unit"])]
    g0 = int(m["group"].max()) + 1
    o = pd.DataFrame({"capri_unit": o["capri_unit"].to_numpy(), "nuts2024": o["nuts_id"].to_numpy(),
                      "group": range(g0, g0 + len(o)), "uaa_ha": float("nan"), "weight": 1.0})
    return pd.concat([m, o], ignore_index=True)


@lru_cache(maxsize=1)
def nuts_geometry() -> dict:
    """The NUTS-2024 level-2 boundaries (capri_gradio/geo/nuts2024_level2.csv, Eurostat GISCO), with the units outside
    the NUTS-2024 table one shape each (_outside_units), as a GeoJSON FeatureCollection with id = NUTS code."""
    g = pd.read_csv(Path(__file__).resolve().parent / "geo" / "nuts2024_level2.csv")
    # the units outside the NUTS-2024 table, one shape each, in place of the NUTS-2 regions they cover (the Western
    # Balkans' and Turkey's; the UK is not in NUTS 2024)
    o = _outside_units()
    g = g[~g["country"].isin(set(o.loc[o["nuts_version"].astype(str) == "2024", "country"]))]
    g = pd.concat([g, o[["nuts_id", "country", "name", "geometry"]]], ignore_index=True)
    return {"type": "FeatureCollection",
            "features": [{"type": "Feature", "id": r.nuts_id, "properties": {"name": r.name, "country": r.country},
                          "geometry": json.loads(r.geometry)} for r in g.itertuples()]}


def unit_values(root, scenario: str, run_id: str, block: str, cols: str, rows: str, dim5: str = "") -> pd.DataFrame:
    """One stored item for every regional unit of a run: capri_unit, unit (of measure), baseline, scenario."""
    units = set(nuts_mapping()["capri_unit"])
    j = scenario_vs_baseline(root, scenario, run_id, block,
                             {"cols": [cols], "rows": [rows], "dim5": [dim5]})
    j = j[j["region"].isin(units)]
    return j.rename(columns={"region": "capri_unit"})[["capri_unit", "unit", "baseline", "scenario"]]


def _measure(base, scen, measure):
    if measure == "baseline":
        return base
    if measure == "scenario":
        return scen
    if measure == "scenario - baseline":
        return scen - base
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(np.abs(base) > 0, (scen / base - 1.0) * 100.0, np.nan)


def map_frame(values: pd.DataFrame, measure: str) -> pd.DataFrame:
    """The unit values on NUTS-2024 regions: nuts2024, value, units (the CAPRI units it comes from), note.
    - a group of one unit: its value; for an additive item a level (baseline, scenario, change) is split by the
      region's weight, a % change is the unit's;
    - a group of several units: the group's sum for an additive item (split as above), else empty (a mean of rates,
      prices or shares would need weights this table does not hold)."""
    m = nuts_mapping()
    v = values.set_index("capri_unit")
    add = bool(len(values)) and additive(values["unit"].iloc[0])
    out = []
    for gid, g in m.groupby("group"):
        us = sorted(set(g["capri_unit"]) & set(v.index))
        regs = g.drop_duplicates("nuts2024")
        if not us:
            continue
        note = ""
        if len(us) == 1:
            b, s = float(v.at[us[0], "baseline"]), float(v.at[us[0], "scenario"])
        elif add:
            b, s = float(v.loc[us, "baseline"].sum()), float(v.loc[us, "scenario"].sum())
            note = "sum of " + ", ".join(us)
        else:
            b = s = float("nan")
            note = f"{len(us)} units, item not additive: no value"
        val = float(_measure(np.array(b), np.array(s), measure))
        for r in regs.itertuples():
            share = r.weight if (add and measure != "% change" and len(regs) > 1) else 1.0
            out.append({"nuts2024": r.nuts2024, "value": val * share, "units": ", ".join(us),
                        "note": note + (f"; {share:.0%} of the group (UAA weight)" if share != 1.0 else "")})
    return pd.DataFrame(out, columns=["nuts2024", "value", "units", "note"])


def member_state_frame(values: pd.DataFrame, measure: str) -> pd.DataFrame:
    """The unit values summed by CAPRI member state (the units' first two letters) for an additive item:
    member_state, baseline, scenario, value; empty for an item that does not add up."""
    if values.empty or not additive(values["unit"].iloc[0]):
        return pd.DataFrame(columns=["member_state", "baseline", "scenario", "value"])
    ms = (values.assign(member_state=values["capri_unit"].str[:2])
          .groupby("member_state")[["baseline", "scenario"]].sum())
    ms["value"] = _measure(ms["baseline"].to_numpy(float), ms["scenario"].to_numpy(float), measure)
    return ms.reset_index()


def regional_items(root, scenario: str, run_id: str) -> pd.DataFrame:
    """The items a run holds for every regional unit: block, cols, rows, dim5, unit, additive."""
    base, scen = points(root, scenario, run_id)
    units = set(nuts_mapping()["capri_unit"])
    s = scen[scen["region"].isin(units)]
    it = s.groupby(["block", "cols", "rows", "dim5"], dropna=False).agg(unit=("unit", "first"),
                                                                        n=("region", "nunique")).reset_index()
    it["additive"] = it["unit"].map(additive)
    return it[it["n"] >= 2].drop(columns="n")


# --------------------------------------------------------------------------- #
# Green Deal 2030 against CAPRI's: tools/check/compare_capri_gd.py on a stored run
# --------------------------------------------------------------------------- #
#: the N balance items compared: label -> (the model's environmental account column(s), CAPRI's dataOut item(s) with
#: NITF, the measure). Both in 1000 t N (the model's accounts are in t). A pair of columns is the first less the second:
#: the manure applied, EXCRET - MTRADE. The model's n_organic_input is not compared: it is the manure kept on the
#: region's own land (excretion less exports, the base imports apart), which has no item of CAPRI's (until 2 December
#: 2026 it stood against EXCRET, which mixed the manure trade's response into the excretion's). The net manure exports
#: are compared by their change in 1000 t ("diff"): a net trade has no meaningful % change. Runs stored before the
#: accounts reported n_manure_excretion and n_manure_net_export (2 December 2026) take the excretion from the
#: emissions per CAPRI activity (activity_emissions MANN) and show no trade items.
GD_N_ITEMS = {"mineral fertiliser (MINFER)": (("n_mineral_input",), ("MINFER",), "pct"),
              "manure excreted (EXCRET)": (("n_manure_excretion",), ("EXCRET",), "pct"),
              "manure net exports (MTRADE)": (("n_manure_net_export",), ("MTRADE",), "diff"),
              "manure applied (EXCRET - MTRADE)": (("n_manure_excretion", "n_manure_net_export"),
                                                   ("EXCRET", "MTRADE"), "pct"),
              "biological fixation (BIOFIX)": (("n_fixation",), ("BIOFIX",), "pct"),
              "atmospheric deposition (ATMOSD)": (("n_deposition",), ("ATMOSD",), "pct"),
              "removal with crop products (EXPPRD)": (("n_crop_uptake",), ("EXPPRD",), "pct"),
              "gross surplus (SURTOT)": (("n_surplus",), ("SURTOT",), "pct")}
#: the model's accounts in t, CAPRI's dataOut in 1000 t
GD_N_UNIT_FACTOR = 1.0e-3


#: the groups of JRC121368's Farm-to-Fork indicators in the comparison (tools/check/compare_runs.py's names)
F2F_GROUPS = {"prices": ("cereal price", "oilseed price", "veg+perm price", "beef price", "pork price",
                         "poultry price", "milk price"),
              "herds and production": ("dairy cows", "beef animals", "pigs", "poultry", "sheep+goats", "cereals prod",
                                       "oilseeds prod", "veg+perm prod", "beef production", "UAA"),
              "environment": ("N surplus", "ammonia", "fertiliser N2O", "manure N2O", "enteric CH4", "manure CH4",
                              "GHG total")}


def f2f_jrc(root, scenario: str, run_id: str) -> pd.DataFrame:
    """A Farm-to-Fork 2030 run's indicators (% change from its baseline, EU27; tools/check/compare_runs.py) beside the
    figures JRC121368 published from CAPRI (capri_data/validation/farm_to_fork_2030/jrc121368_eu27.csv): group,
    indicator, model_pct, jrc_pct, gap_pts, kind (table, text or a reading of the report's chart) and source."""
    cr = _tool("compare_runs")
    mod = cr.indicators(_loaded(root, scenario, run_id))
    ref = pd.read_csv(cr.JRC121368_FILE).set_index("indicator")
    rows = []
    for grp, names in F2F_GROUPS.items():
        for k in names:
            if k in ref.index:
                m = mod.get(k)
                rows.append(dict(group=grp, indicator=k, model_pct=(float(m) if m is not None else float("nan")),
                                 jrc_pct=float(ref.at[k, "value_pct"]), kind=ref.at[k, "kind"],
                                 source=ref.at[k, "source"]))
    df = pd.DataFrame(rows)
    df["gap_pts"] = df["model_pct"] - df["jrc_pct"]
    return df


def _gd_tool():
    return _tool("compare_capri_gd")


def gd_capri_effect() -> pd.DataFrame:
    """CAPRI's Green Deal 2030 step against its reference (capri_data/validation/greendeal_2030/capri_gd_effect.csv):
    region, activity, item, ref, scen, pct_change."""
    return _gd_tool().capri_effect()


def gd_capri_effect_outside_eu() -> pd.DataFrame:
    """CAPRI's Green Deal 2030 step against its reference for the regional units outside the EU and Norway (the UK,
    the Western Balkans, Turkey), their levels (LEVL; capri_data/validation/greendeal_2030/capri_gd_effect_outside_eu.csv,
    tools/build/extract_capri_gd_pair.py): region, activity, item, ref, scen, pct_change. Apart from gd_capri_effect,
    which holds the member states."""
    from capri_mod.tableio import read_input
    return read_input(Path(__file__).resolve().parents[1] / "capri_data" / "validation" / "greendeal_2030"
                      / "capri_gd_effect_outside_eu.csv")


def _eu_regions(regions) -> list:
    return [r for r in regions if not str(r).startswith("NO")]


def gd_activities(root, scenario: str, run_id: str) -> pd.DataFrame:
    """The activity levels' % changes, the model's and CAPRI's, EU27 and per member state (compare_capri_gd)."""
    return _gd_tool().activity_table(_loaded(root, scenario, run_id), gd_capri_effect(), by_ms=True)


def gd_prices(root, scenario: str, run_id: str) -> pd.DataFrame:
    """The EU market prices' % changes, the model's against CAPRI's member states' market prices PMRK weighted by their
    production (raw milk: CAPRI's EU27yr19 UVAP; compare_capri_gd, KNOWN_ISSUES K171)."""
    return _gd_tool().price_table(_loaded(root, scenario, run_id), gd_capri_effect())


def gd_yields(root, scenario: str, run_id: str) -> pd.DataFrame:
    """The EU crop yields' % changes: the model's EU output over its EU area, against CAPRI's EU27yr19 YILD, for the
    crops compare_capri_gd maps one to one."""
    o = _loaded(root, scenario, run_id)
    c = gd_capri_effect()
    c = c[(c["region"] == "EU27yr19") & (c["item"] == "YILD")].set_index("activity")
    (ab, as_), (ob, os_) = o["act"], o["out"]
    rows = []
    for a, cc in _gd_tool().ACTIVITIES.items():
        if a not in CROPS or len(cc) != 1 or cc[0] not in c.index:
            continue
        if not (ab.get(a, 0) > 0 and as_.get(a, 0) > 0 and ob.get(a, 0) > 0):
            continue
        model = 100.0 * ((os_.get(a, 0.0) / as_[a]) / (ob[a] / ab[a]) - 1.0)
        rows.append((a, float(c.at[cc[0], "pct_change"]), model))
    t = pd.DataFrame(rows, columns=["crop", "capri_pct", "model_pct"])
    t["gap_pts"] = t["model_pct"] - t["capri_pct"]
    return t


def _excretion_from_activities(o: dict) -> tuple:
    """(reference, scenario) {region: manure N excreted, t}: the run's emissions per CAPRI activity summed (MANN in kt N,
    supply activity_emissions), for the runs stored without the accounts' n_manure_excretion."""
    out = ({}, {})
    for reg, d in (o.get("regional") or {}).items():
        ae = d.get("activity_emissions") if isinstance(d, dict) else None
        if not ae:
            continue
        for k in (0, 1):
            out[k][reg] = 1e3 * sum(float(v.get("MANN", 0.0) or 0.0) for v in (ae[k] or {}).values())
    return out


def gd_n_balance(root, scenario: str, run_id: str) -> pd.DataFrame:
    """The N balance items (GD_N_ITEMS), EU27 and per member state, over the EU's regional units only (definitions.is_eu;
    until 2 December 2026 every unit but Norway's, so the EU27 row held the UK, Turkey and the Western Balkans against
    CAPRI's EU27yr19): region, item, measure, the model's and CAPRI's reference and scenario (1000 t N), their changes
    (1000 t N) and % changes, and the gap (points for "pct", 1000 t N for "diff")."""
    from capri_mod.data.definitions import is_eu
    o = _loaded(root, scenario, run_id)
    eb, es = (e.copy() for e in o["environmental"])
    if "n_manure_excretion" not in eb.columns or "n_manure_excretion" not in es.columns:
        xb, xs = _excretion_from_activities(o)
        if xb and xs:
            eb["n_manure_excretion"], es["n_manure_excretion"] = pd.Series(xb), pd.Series(xs)
    c = gd_capri_effect()
    c = c[c["item"] == "NITF"].set_index(["region", "activity"])
    regs = [r for r in eb.index if is_eu(str(r))]
    groups = [("EU27", "EU27yr19", regs)]
    groups += [(m, f"{m}000000", [r for r in regs if str(r)[:2] == m]) for m in sorted({str(r)[:2] for r in regs})]
    rows = []
    for label, creg, rr in groups:
        for name, (mc, cc, measure) in GD_N_ITEMS.items():
            if not all(k in eb.columns and k in es.columns for k in mc) or not all((creg, k) in c.index for k in cc):
                continue
            sg = [1.0] + [-1.0] * (len(mc) - 1)
            mb = sum(g * float(eb.reindex(rr)[k].sum()) for g, k in zip(sg, mc)) * GD_N_UNIT_FACTOR
            ms_ = sum(g * float(es.reindex(rr)[k].sum()) for g, k in zip(sg, mc)) * GD_N_UNIT_FACTOR
            cb = sum(g * float(c.at[(creg, k), "ref"]) for g, k in zip(sg, cc))
            cs = sum(g * float(c.at[(creg, k), "scen"]) for g, k in zip(sg, cc))
            rows.append((label, name, measure, mb, ms_, cb, cs))
    t = pd.DataFrame(rows, columns=["region", "item", "measure", "model_ref", "model_scen", "capri_ref", "capri_scen"])
    t["model_diff"] = t["model_scen"] - t["model_ref"]
    t["capri_diff"] = t["capri_scen"] - t["capri_ref"]
    with np.errstate(divide="ignore", invalid="ignore"):
        pct = t["measure"] == "pct"
        t["model_pct"] = np.where(pct, 100.0 * (t["model_scen"] / t["model_ref"] - 1.0), np.nan)
        t["capri_pct"] = np.where(pct, 100.0 * (t["capri_scen"] / t["capri_ref"] - 1.0), np.nan)
    t["gap_pts"] = np.where(pct, t["model_pct"] - t["capri_pct"], t["model_diff"] - t["capri_diff"])
    return t


def gd_regional(root, scenario: str, run_id: str, activity: str) -> pd.DataFrame:
    """One activity's level in every regional unit both have, the model's and CAPRI's (summing CAPRI's activities that
    compare_capri_gd maps to it): capri_unit, model_ref, model_scen, capri_ref, capri_scen, model_pct, capri_pct."""
    o = _loaded(root, scenario, run_id)
    b, s = o["act_regional"]
    cc = _gd_tool().ACTIVITIES.get(activity, [activity])
    c = pd.concat([gd_capri_effect(), gd_capri_effect_outside_eu()], ignore_index=True)  # the maps' other units
    c = c[(c["item"] == "LEVL") & c["activity"].isin(cc)].groupby("region")[["ref", "scen"]].sum()
    rows = []
    for r in _eu_regions(b):
        if r not in c.index:
            continue
        rows.append((r, float(b[r].get(activity, 0.0)), float(s.get(r, {}).get(activity, 0.0)),
                     float(c.at[r, "ref"]), float(c.at[r, "scen"])))
    t = pd.DataFrame(rows, columns=["capri_unit", "model_ref", "model_scen", "capri_ref", "capri_scen"])
    with np.errstate(divide="ignore", invalid="ignore"):
        t["model_pct"] = np.where(t["model_ref"] > 0, 100.0 * (t["model_scen"] / t["model_ref"] - 1.0), np.nan)
        t["capri_pct"] = np.where(t["capri_ref"] > 0, 100.0 * (t["capri_scen"] / t["capri_ref"] - 1.0), np.nan)
    return t


def gd_unit_values(regional: pd.DataFrame, who: str) -> pd.DataFrame:
    """gd_regional's model or CAPRI columns in unit_values' layout (capri_unit, unit, baseline, scenario), for
    map_frame."""
    return pd.DataFrame({"capri_unit": regional["capri_unit"], "unit": "1000 ha or 1000 heads",
                         "baseline": regional[f"{who}_ref"], "scenario": regional[f"{who}_scen"]})
