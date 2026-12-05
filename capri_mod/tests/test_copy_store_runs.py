"""tools/run/copy_store_runs.py: a scenario run and its reference copied from one results store into another, the
copied ids recomputed from the destination; --sparse: the copy into a store of which only the runs table, the other
tables' logs and RUNS.csv are at hand (the published stores, the project lead, 4 December 2026), whose new files laid
over the published store give the same store as the full copy."""
from __future__ import annotations

import importlib.util
import shutil
from pathlib import Path

import pandas as pd
import pytest
from deltalake import DeltaTable

from capri_mod import io_results as IO
from capri_mod.tests.test_results_long import _results

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location("copy_store_runs", ROOT / "tools" / "run" / "copy_store_runs.py")
C = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(C)

TABLES = ("runs", "long", "summary", "iterations")


def _store(root, scenario, code, scale):
    B, S = (IO.with_capri_codes(IO.to_long(_results(s), p)) for s, p in ((1.0, "base"), (scale, "scen")))
    r = IO.write_run(B, S, scenario=scenario, reference="ref_x", year=2030, fingerprint_parts={"code": code},
                     meta={"conv": True}, root=root, summary={"a": scale},
                     iterations=([{"it": 1}], [{"it": 1}, {"it": 2}]))
    IO.write_catalogue(root)
    return r


def _sparse_of(published, dst):
    """What a sparse copy holds: the runs table whole, the other tables' logs, RUNS.csv (and no meta folders)."""
    shutil.copytree(published / "runs", dst / "runs")
    for t in TABLES[1:]:
        shutil.copytree(published / t / "_delta_log", dst / t / "_delta_log")
    shutil.copy(published / "RUNS.csv", dst / "RUNS.csv")


def _rows(root, t):
    df = DeltaTable(str(root / t)).to_pandas()
    return df.sort_values(list(df.columns)).reset_index(drop=True)


def test_a_sparse_copy_laid_over_the_published_store_is_the_full_copy(tmp_path):
    pub, src = tmp_path / "published", tmp_path / "src"
    _store(pub, "scen_a", "a", 1.5)
    r = _store(src, "scen_b", "b", 2.0)                   # another reference (another fingerprint) and its scenario
    full, sparse = tmp_path / "full", tmp_path / "sparse"
    shutil.copytree(pub, full)
    assert C.copy_runs(src, full, [r["run_id"][:12]]) == [r["reference_run_id"], r["run_id"]]
    sparse.mkdir()
    _sparse_of(pub, sparse)
    assert C.copy_runs(src, sparse, [r["run_id"][:12]], sparse=True) == [r["reference_run_id"], r["run_id"]]
    # the sparse copy wrote new files only: none of the published store's is changed
    new = [p.relative_to(sparse) for p in sparse.rglob("*") if p.is_file()]
    for p in new:
        if (pub / p).exists() and p.name != "RUNS.csv":
            assert (pub / p).read_bytes() == (sparse / p).read_bytes(), p
    # laid over the published store, its files give the full copy's store
    over = tmp_path / "over"
    shutil.copytree(pub, over)
    for p in new:
        (over / p).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(sparse / p, over / p)
    for t in TABLES:
        assert DeltaTable(str(over / t)).version() == DeltaTable(str(full / t)).version()
        pd.testing.assert_frame_equal(_rows(over, t), _rows(full, t))
    assert (over / "RUNS.csv").read_text() == (full / "RUNS.csv").read_text()
    assert sorted(p.name for p in (over / "meta").iterdir()) == sorted(p.name for p in (full / "meta").iterdir())
    for rid in IO._runs(over)["run_id"]:
        assert IO.verify_run(over, rid)


def test_a_sparse_copy_stops_on_a_store_with_data_and_on_a_run_already_published(tmp_path):
    pub, src = tmp_path / "published", tmp_path / "src"
    _store(pub, "scen_a", "a", 1.5)
    r = _store(src, "scen_b", "b", 2.0)
    with pytest.raises(SystemExit, match="holds Parquet files already"):
        C.copy_runs(src, pub, [r["run_id"][:12]], sparse=True)
    # a run whose record the published runs table holds is not copied again
    sparse = tmp_path / "sparse"
    sparse.mkdir()
    _sparse_of(pub, sparse)
    ra = IO._runs(pub)
    a = ra[ra["kind"] == "scenario"]["run_id"].iloc[0]
    assert C.copy_runs(pub, sparse, [a[:12]], sparse=True) == []
