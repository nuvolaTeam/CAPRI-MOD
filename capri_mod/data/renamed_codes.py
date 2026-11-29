"""The model's codes renamed since a run was written (capri_data/codes/model_codes_renamed.csv), so the check tools and
the results browser read a run written before a rename with the model's current codes.

The cattle rename of 27 November 2026 (register DEP-9): the model's BCOW (CAPRI's SCOW) became SCOW and its BULL (CAPRI's
BULL + BULH) became BULF, CAPRI's own aggregate code. CAPRI's BULL, one of BULF's two activities, keeps its name, so the
old BULL cannot be told from it by itself: a run is taken as written before the rename when it holds an old code that
no current code shares (BCOW; the "unambiguous" column), and in it every old code is renamed except within a mapping or a
label set that holds a CAPRI member of the new code too (BULL beside BULH: CAPRI's activities, kept). A run written
after the rename holds no BCOW and is returned as it is.
"""
from __future__ import annotations

import csv
from functools import lru_cache
from pathlib import Path

import pandas as pd

_FILE = Path(__file__).resolve().parents[2] / "capri_data" / "codes" / "model_codes_renamed.csv"


@lru_cache(maxsize=1)
def renames() -> tuple:
    """(old -> new, the old codes no current code shares, old -> the CAPRI codes beside which an old code is CAPRI's)."""
    with open(_FILE, newline="") as f:
        rows = list(csv.DictReader(f))
    return ({r["old"]: r["new"] for r in rows}, frozenset(r["old"] for r in rows if r["unambiguous"] == "1"),
            {r["old"]: frozenset(x for x in r["capri_beside"].split(";") if x) for r in rows})


def _labels(x) -> set:
    if isinstance(x, dict):
        return {k for k in x if isinstance(k, str)} | {p for k in x if isinstance(k, tuple) for p in k if isinstance(p, str)}
    if isinstance(x, (list, tuple, set, frozenset)):
        return {v for v in x if isinstance(v, str)}
    return set()


def _holds_old(x, old: frozenset, depth: int = 0) -> bool:
    """Whether an old unambiguous code occurs anywhere in x (labels, keys, elements, text columns)."""
    if depth > 12:
        return False
    if isinstance(x, str):
        return x in old
    if isinstance(x, pd.DataFrame):
        return (_holds_old(list(x.index), old, depth + 1) or _holds_old(list(x.columns), old, depth + 1)
                or any(x[c].isin(old).any() for c in x.columns if x[c].dtype == object))
    if isinstance(x, pd.Series):
        return _holds_old(list(x.index), old, depth + 1) or (x.dtype == object and bool(x.isin(old).any()))
    if isinstance(x, pd.Index):
        return _holds_old(list(x), old, depth + 1)
    if isinstance(x, dict):
        return any(_holds_old(k, old, depth + 1) or _holds_old(v, old, depth + 1) for k, v in x.items())
    if isinstance(x, (list, tuple, set, frozenset)):
        return any(_holds_old(v, old, depth + 1) for v in x)
    return False


def _map_for(labels: set) -> dict:
    """The renames that hold among these labels (an old code beside its CAPRI members is CAPRI's)."""
    m, _, beside = renames()
    heads = set(labels) | {str(v).replace(":", ".").replace("_", ".").split(".")[0] for v in labels}
    return {o: n for o, n in m.items() if not (beside.get(o, frozenset()) & heads)}


def _str(k: str, mp: dict) -> str:
    """A label renamed: the code itself, or a composite label led by it (ACT.PRODUCT, ACT_item: BCOW.BEEF)."""
    if k in mp:
        return mp[k]
    for sep in (".", "_", ":"):
        head, s_, rest = k.partition(sep)
        if s_ and head in mp:
            return mp[head] + sep + rest
    return k


def _key(k, mp: dict):
    if isinstance(k, str):
        return _str(k, mp)
    if isinstance(k, tuple):
        return tuple(_key(p, mp) for p in k)
    return k


def _index(ix: pd.Index) -> pd.Index:
    if isinstance(ix, pd.MultiIndex):
        lv = [_index(level) for level in ix.levels]
        return ix.set_levels(lv)
    mp = _map_for({v for v in ix if isinstance(v, str)})
    return ix.map(lambda v: _str(v, mp) if isinstance(v, str) else v) if mp else ix


def _walk(x, depth: int = 0):
    if depth > 12:
        return x
    if isinstance(x, pd.DataFrame):
        y = x.copy()
        y.index, y.columns = _index(y.index), _index(y.columns)
        for c in y.columns:
            if y[c].dtype == object:
                mp = _map_for(set(y[c].dropna().astype(str)))
                if mp:
                    y[c] = y[c].map(lambda v: _str(v, mp) if isinstance(v, str) else v)
        return y
    if isinstance(x, pd.Series):
        y = x.copy()
        y.index = _index(y.index)
        return y
    if isinstance(x, dict):
        mp = _map_for(_labels(x))
        return {_key(k, mp): _walk(v, depth + 1) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        mp = _map_for(_labels(x))
        out = [_str(v, mp) if isinstance(v, str) else _walk(v, depth + 1) for v in x]
        if isinstance(x, list):
            return out
        return type(x)._make(out) if hasattr(x, "_fields") else tuple(out)
    if isinstance(x, (set, frozenset)):
        mp = _map_for(_labels(x))
        return type(x)(_key(v, mp) for v in x)
    return x


def current_codes(run):
    """A run's object (a pickle's dict, a block) with the model's current codes: unchanged unless written before a
    rename (it holds an old unambiguous code)."""
    _, old, _ = renames()
    return _walk(run) if _holds_old(run, old) else run


def current_codes_long(rows: pd.DataFrame) -> pd.DataFrame:
    """The results store's long rows (block, region, dim5, cols, rows, ...) with the model's current codes, block by
    block (a block holding CAPRI's members beside an old code keeps it); unchanged unless written before a rename."""
    _, old, _ = renames()
    if rows.empty or not any(rows[c].isin(old).any() for c in ("cols", "rows") if c in rows.columns):
        return rows
    out = rows.copy()
    for b, ix in out.groupby("block").groups.items():
        for c in ("cols", "rows"):
            if c in out.columns:
                mp = _map_for(set(out.loc[ix, c].astype(str)))
                if mp:
                    out.loc[ix, c] = out.loc[ix, c].map(lambda v: _str(v, mp))
    return out
