"""Reading a symbol of a CAPRI GDX file with GAMS's GDX library (gams.core.gdx; libgdxcclib64.so, README section 3).

    from _gdx import read_symbol
    rows = read_symbol(path, "p_landscapeTargets", gdxlib)      # [(key1, ..., value), ...], EPS as 0.0
    rows = read_symbol(path, "p_rdBudget", eps="EPS")            # EPS as the marker given
    rows = read_symbol(path, "v_Miti", field="marginal")         # a variable's marginals

The library's folder: the argument, else the environment variable CAPRI_GDXLIB, else capri_sources/gdxlib
(tools/lib/paths.py, docs/EXTERNAL_SOURCES.md).
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import SOURCES  # noqa: E402


def read_symbol(path, name: str, gdxlib: str | None = None, eps=0.0, field: str = "level") -> list[tuple]:
    """The records of symbol name in the GDX file path: (keys..., value), the level (a parameter's value) or with
    field "marginal" a variable's or equation's marginal; EPS as the value given (0.0 by default; a record written EPS
    is nonzero in a GAMS condition, so a caller that needs the difference passes a marker); UNDF and NA raise."""
    import gams.core.gdx as g
    lib = gdxlib or os.environ.get("CAPRI_GDXLIB") or str(SOURCES / "gdxlib")
    h = g.new_gdxHandle_tp()
    ok, msg = g.gdxCreateD(h, lib, g.GMS_SSSIZE)
    if not ok:
        raise RuntimeError(f"GDX library not loaded from {lib!r}: {msg}")
    try:
        if not g.gdxOpenRead(h, str(Path(path)))[0]:
            raise RuntimeError(f"cannot open {path}")
        ok, idx = g.gdxFindSymbol(h, name)
        if not ok:
            raise KeyError(f"{path}: no symbol {name}")
        sv = g.doubleArray(g.GMS_SVIDX_MAX)
        g.gdxGetSpecialValues(h, sv)
        eps_value, undf, na = sv[g.GMS_SVIDX_EPS], sv[g.GMS_SVIDX_UNDEF], sv[g.GMS_SVIDX_NA]
        _, n = g.gdxDataReadStrStart(h, idx)
        out = []
        for _ in range(n):
            _, keys, vals, _ = g.gdxDataReadStr(h)
            v = vals[g.GMS_VAL_MARGINAL if field == "marginal" else g.GMS_VAL_LEVEL]
            if v == eps_value:
                out.append((*keys, eps))
                continue
            elif v in (undf, na):
                raise ValueError(f"{path}: special value {v} at {keys}")
            out.append((*keys, float(v)))
        g.gdxDataReadDone(h)
        g.gdxClose(h)
        return out
    finally:
        g.gdxFree(h)
