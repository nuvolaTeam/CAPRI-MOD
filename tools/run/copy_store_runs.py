"""Copy scenario runs, with their references, from one results store to another of the same layout
(capri_mod/io_results.py), e.g. a run copy's local store into a clone of the published store.

    python tools/run/copy_store_runs.py SRC_STORE DST_STORE RUN_ID [RUN_ID ...]

RUN_ID: a scenario run's id or a unique prefix of it (12 characters, as RUNS.csv shows). For each run, oldest first:
its reference (unless DST already has that run id) and the scenario: their rows of long, summary and iterations,
their records of runs (seq renumbered after DST's last, every other field as in SRC: the run ids, fingerprints,
created times, names and notes are the run's own), the scenario's metadata folder (meta/<run id>/). A run already in
DST (the same id) is not copied again. Then RUNS.csv is rewritten (io_results.write_catalogue) and every copied id is
recomputed from DST's tables alone (io_results.verify_run); the copy stops with an error if one does not match. SRC is
only read.

--sparse: DST is a sparse copy of a published store (its runs table whole, the other tables' _delta_log folders only,
its RUNS.csv), so that a run is added without downloading the store's data (the project lead, 4 December 2026): an
append writes new Parquet files and a new log entry and reads only the log. Every copied id is then recomputed from
the long table's files this copy wrote (DST holds no others), and RUNS.csv is the store's own with the copied runs'
rows added (catalogue's rows of the new records; the older records' names, given from their meta.json, kept as
published). What to upload afterwards: every file of DST the copy wrote (the new Parquet files, log entries, meta
folders) and RUNS.csv; a log entry or a data file that already exists in the published store must not be replaced.

    python tools/run/copy_store_runs.py [--sparse] SRC DST RUN_ID [RUN_ID ...]
"""
from __future__ import annotations

import argparse
import io
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import pandas as pd  # noqa: E402

from capri_mod import io_results as IO  # noqa: E402


def _rows(root: Path, table: str, run_id: str) -> pd.DataFrame:
    return IO._rows_of(root, table, run_id)


def _append(root: Path, table: str, df: pd.DataFrame, merge: bool = True):
    import pyarrow as pa
    from deltalake import write_deltalake
    if not len(df):
        return
    write_deltalake(str(root / table), pa.Table.from_pandas(df, preserve_index=False), mode="append",
                    **({"schema_mode": "merge"} if merge else {}))


def _resolve(runs: pd.DataFrame, rid: str) -> pd.Series:
    m = runs[runs["run_id"].astype(str).str.startswith(rid)]
    if len(m) != 1:
        raise SystemExit(f"{rid}: {len(m)} runs match in the source store")
    rec = m.iloc[0]
    if rec["kind"] != "scenario":
        raise SystemExit(f"{rid}: a {rec['kind']} run; give the scenario run (its reference comes with it)")
    return rec


def _long_files(root: Path) -> list:
    """The long table's Parquet files present in root (in a sparse copy: those the copy wrote)."""
    return sorted((Path(root) / "long").glob("*.parquet"))


def _write_catalogue_sparse(dst: Path, copied) -> Path:
    """RUNS.csv of a sparse copy: the published RUNS.csv with the copied records' catalogue rows (io_results.catalogue
    on the copy, those runs only), newest first."""
    f = dst / "RUNS.csv"
    old = pd.read_csv(f, dtype=str, keep_default_na=False)
    new = IO.catalogue(dst)
    new = new[new["run_id"].isin([c[:12] for c in copied])]
    # the rows as to_csv writes them (io_results.write_catalogue), read back as text
    new = pd.read_csv(io.StringIO(new.to_csv(index=False)), dtype=str, keep_default_na=False)
    if set(new["run_id"]) & set(old["run_id"]):
        raise SystemExit("a copied run is already in the published RUNS.csv")
    out = pd.concat([new, old], ignore_index=True)
    out = out.iloc[sorted(range(len(out)), key=lambda i: -int(out["seq"].iloc[i]))]
    out.to_csv(f, index=False)
    return f


def copy_runs(src: Path, dst: Path, ids, sparse: bool = False) -> list:
    src, dst = Path(src), Path(dst)
    if sparse and _long_files(dst):
        raise SystemExit(f"--sparse: {dst}/long holds Parquet files already: a sparse copy holds the logs only")
    sr = IO._runs(src)
    recs = sorted((_resolve(sr, i) for i in ids), key=lambda r: int(r["seq"]))
    copied = []
    for rec in recs:
        dr = IO._runs(dst)
        have = set(dr["run_id"])
        if rec["run_id"] in have:
            print(f"{rec['run_id'][:12]} {rec['result_name']}: already in the destination")
            continue
        seq = int(dr["seq"].max()) + 1 if len(dr) else 0
        out = []
        ref_id = str(rec["reference_run_id"] or "")
        if ref_id and ref_id not in have:
            ref = sr[sr["run_id"] == ref_id]
            if len(ref) != 1:
                raise SystemExit(f"{rec['run_id'][:12]}: its reference {ref_id[:12]} is not in the source store")
            for t in ("long", "summary", "iterations"):
                _append(dst, t, _rows(src, t, ref_id))
            r = ref.iloc[0].to_dict()
            r["seq"] = seq
            out.append(r)
            copied.append(ref_id)
        for t in ("long", "summary", "iterations"):
            _append(dst, t, _rows(src, t, rec["run_id"]))
        r = rec.to_dict()
        r["seq"] = seq + len(out)
        out.append(r)
        _append(dst, "runs", pd.DataFrame(out)[list(IO.RUNS_COLUMNS)])
        ms, md = IO.meta_dir(src, rec["run_id"]), IO.meta_dir(dst, rec["run_id"])
        if ms.exists():
            shutil.copytree(ms, md, dirs_exist_ok=True)
        copied.append(rec["run_id"])
        print(f"{rec['run_id'][:12]} {rec['result_name']} copied (reference {ref_id[:12]}"
              f"{', copied' if len(out) == 2 else ', already there'})")
    if sparse:
        _write_catalogue_sparse(dst, copied)
    else:
        IO.write_catalogue(dst)
    for rid in copied:
        if not IO.verify_run(dst, rid, long_files=_long_files(dst) if sparse else None):
            raise SystemExit(f"{rid[:12]}: its id does not match its rows and record in the destination")
        print(f"{rid[:12]}: id recomputed from the destination's tables: matches")
    return copied


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sparse", action="store_true", help="DST holds the runs table and the other tables' logs only")
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("run_ids", nargs="+")
    a = ap.parse_args()
    copy_runs(Path(a.src), Path(a.dst), a.run_ids, sparse=a.sparse)
