"""Publish a batch of CAPRI's data files that are not GDX (GAMS data include files .gms and .prn, Excel workbooks .xlsx
and .xls) to the gated Hugging Face dataset nuvolaTeam/capri-mod-raw, as tools/build/publish_raw_batch.py publishes
CAPRI's GDX files: only Parquet (and the CSV listings), one file at a time, each checked, uploaded, entered in the
manifest (tools/pipeline/capri_raw_manifest.json: the files, the source's name, SHA-256 and size, its location in
CAPRI's installation, trusted) and the stage emptied.

GAMS data files (tools/lib/gams_data.py, without a GAMS installation): one Parquet file per symbol in the GDX
converter's layout (tools/build/convert_capri_gdx.py): the index positions as text columns d1..dN; a parameter's
value (float) and special (GAMS's special values named: EPS as 0.0, +INF/-INF, NA and UNDF as NaN); a set's text; the
symbol's type, dimension, domains, explanatory text and record count, the source file's name and SHA-256 and the
control variables the file was read with, in the Parquet metadata (key "capri_gms", JSON); _symbols.csv (symbol,
type, dim, records, text, latin1_strings); _statements.csv (line, kind, text) where the file has any: its statements
that are not data (CAPRI's code inside the file: assignments, loops; kind "statement", not evaluated: a port evaluates
them), its $include/$gdxin lines ("reference"), and the table cells whose number overlaps no column label
("no_overlap": symbol, value, the column given; tools/lib/gams_data.py: the label on its right, GAMS's own
assignment of such a cell not being documented), and the labels in GAMS's "set.<name>" notation, kept as written
("set_shortcut": every element of a set defined outside the file). Checked: every number of a table row assigned once (no key twice in
a statement, no number over two labels), the Parquet read back equal to the records.

Excel workbooks: one Parquet file per sheet (row and col, 1-based; cell, its A1 reference; value for a number or a
boolean; text for a text, a date (ISO) or an error; formula, the cell's formula where it has one), read with openpyxl
(the cached values, the formulas from a second pass) and checked cell by cell against a second reading with calamine
(python_calamine); the sheet's name in the metadata (key "capri_xlsx") and _symbols.csv (symbol: the sheet's file
name, type "sheet", dim 2, records: its cells, text: the sheet's name).

Text files that are neither GAMS nor Excel (CAPRI's GUI batch files and its GUI definition, .xml; kind "text"): the
file's lines as one Parquet file _lines.parquet (line, 1-based; text, the line as in the file, a Windows line end's
carriage return kept), the encoding (UTF-8 where the file is valid UTF-8, else Latin-1, both read back byte for byte),
whether the file ends with a line end, its name and SHA-256 in the metadata (key "capri_text"); checked by rebuilding
the file's bytes from the Parquet (tools/lib/raw_set.text_file reads it back).

The batch is a CSV with the columns src, folder (its folder in CAPRI's installation: dat/<subfolder>, gui/...),
location ("code: <statement>" or "inferred: <reason>"), trusted (yes/no) and, optionally, kind (gams, xlsx or text;
by default from the extension: .gms .prn .inc .set .txt gams, .xlsx .xlsm .xls xlsx, .xml text); the Parquet goes to
capri/<folder>/<file name without extension>/. A file whose SHA-256 the manifest's sources already list is skipped; a folder listed with another
source is an error.

    python tools/build/publish_capri_data_files.py BATCH.csv STAGE_DIR --date YYYY-MM-DD [--note TEXT]
        [--var NAME=VALUE ...] [--check-only]
--var: a control variable of the files' $if conditions (CAPRI's %name%; a condition the reader cannot decide stops
the file). --check-only: convert and check every file to the stage, upload nothing. The Hugging Face token is the one
huggingface_hub finds (its token file); it is never printed.
"""
from __future__ import annotations

import argparse
import csv
import datetime as _dt
import json
import math
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "tools" / "lib"), str(ROOT / "tools" / "build")]
from gams_data import read_gams_data  # noqa: E402
from gams_text import read_text  # noqa: E402
from make_raw_manifest import OUT, REPO, sha256  # noqa: E402


def _nonascii(xs) -> int:
    return sum(1 for x in xs if isinstance(x, str) and any(ord(c) > 127 for c in x))


def _safe(name: str) -> str:
    """A sheet's or symbol's file name: characters other than letters, digits, '_', '-' and '.' as '_'."""
    return re.sub(r"[^A-Za-z0-9_.-]", "_", name)


def convert_gams(src: Path, out: Path, variables: dict) -> list:
    import pyarrow as pa
    import pyarrow.parquet as pq
    d = read_gams_data(read_text(src), src.name, variables)
    if d.undecided:
        raise SystemExit(f"{src}: conditions not decided (give them with --var): {d.undecided[:5]}")
    info = {"file": src.name, "sha256": sha256(src)}
    out.mkdir(parents=True, exist_ok=True)
    listing, files = [], set()
    for sym in d.symbols.values():
        dim = len(next(iter(sym.records))) if sym.records else len(sym.domains)
        if sym.domains and dim != len(sym.domains):
            raise SystemExit(f"{src}: {sym.name}: records of {dim} labels for {len(sym.domains)} domains")
        keys = list(sym.records)
        dcols = {f"d{i + 1}": [k[i] for k in keys] for i in range(dim)}
        if sym.kind == "set":
            cols = {**dcols, "text": [sym.records[k] for k in keys]}
            types = [pa.string()] * (dim + 1)
        else:
            vals = [sym.records[k] for k in keys]
            cols = {**dcols, "value": [v for v, _ in vals], "special": [sp for _, sp in vals]}
            types = [pa.string()] * dim + [pa.float64(), pa.string()]
        meta = {"symbol": sym.name, "type": sym.kind, "dim": dim, "domains": sym.domains or ["*"] * dim,
                "text": sym.text, "records": len(keys), "line": sym.line, "source": info, "variables": variables}
        schema = pa.schema(list(zip(cols, types))).with_metadata({"capri_gms": json.dumps(meta)})
        fn = _safe(sym.name)
        if fn.lower() in files:
            raise SystemExit(f"{src}: two symbols with the file name {fn}")
        files.add(fn.lower())
        pq.write_table(pa.table(cols, schema=schema), str(out / f"{fn}.parquet"), compression="zstd")
        back = pq.read_table(str(out / f"{fn}.parquet")).to_pydict()
        bk = [tuple(back[f"d{i + 1}"][j] for i in range(dim)) for j in range(len(keys))]
        if bk != keys:
            raise SystemExit(f"{src}: {sym.name}: the Parquet's labels read back differ")
        if sym.kind == "set":
            ok = back["text"] == cols["text"]
        else:
            ok = all((a == b or (math.isnan(a) and math.isnan(b))) and sa == sb for a, b, sa, sb in
                     zip(back["value"], cols["value"], back["special"], cols["special"]))
        if not ok:
            raise SystemExit(f"{src}: {sym.name}: the Parquet's values read back differ")
        listing.append((sym.name, sym.kind, dim, len(keys), sym.text,
                        _nonascii([x for c in dcols.values() for x in c] + [sym.text])))
    rows = ([(n, "statement", t) for n, t in d.statements] + [(n, "reference", t) for n, t in d.references]
            + [(int(w.rsplit(" l. ", 1)[1]) if " l. " in w else 0, "no_overlap", f"{s} {v} -> {c}")
               for w, s, v, c in d.no_overlap]
            + [(int(w.split(" l. ", 1)[1].split(":")[0]) if " l. " in w else 0, "set_shortcut",
                f"{lab}: every element of the set {lab.split('.', 1)[-1].lstrip('#')} (defined outside this file), "
                f"kept as written") for w, lab in d.set_shortcuts])
    if rows:
        with open(out / "_statements.csv", "w", newline="", encoding="utf-8") as fh:
            wr = csv.writer(fh, lineterminator="\n")
            wr.writerow(["line", "kind", "text"])
            wr.writerows(sorted(rows, key=lambda r: (r[0], r[1])))
    return listing, len(d.statements), len(d.no_overlap)


#: Excel's error values (openpyxl gives them as text)
_XL_ERRORS = ("#N/A", "#DIV/0!", "#VALUE!", "#REF!", "#NAME?", "#NUM!", "#NULL!", "#GETTING_DATA", "#SPILL!", "#CALC!")


def _cell_of_openpyxl(v):
    """(value, text) of a cell's cached value."""
    if v is None:
        return None
    if isinstance(v, bool):
        return float(v), "TRUE" if v else "FALSE"
    if isinstance(v, (int, float)):
        return float(v), ""
    if isinstance(v, (_dt.datetime, _dt.date, _dt.time)):
        return math.nan, v.isoformat()
    s = str(v)
    return (None if s == "" else (math.nan, s))


def convert_xlsx(src: Path, out: Path) -> list:
    import openpyxl
    import pyarrow as pa
    import pyarrow.parquet as pq
    from python_calamine import CalamineWorkbook
    info = {"file": src.name, "sha256": sha256(src)}
    out.mkdir(parents=True, exist_ok=True)
    wb = openpyxl.load_workbook(src, read_only=True, data_only=True)
    wf = openpyxl.load_workbook(src, read_only=True, data_only=False)
    cal = CalamineWorkbook.from_path(str(src))
    listing, files = [], set()
    for ws in wb.worksheets:
        name = ws.title
        cells = {}
        for row in ws.iter_rows():
            for c in row:
                if getattr(c, "value", None) is None:
                    continue
                vt = _cell_of_openpyxl(c.value)
                if vt is not None:
                    cells[(c.row, c.column)] = [vt[0], vt[1], ""]
        for row in wf[name].iter_rows():
            for c in row:
                v = getattr(c, "value", None)
                if isinstance(v, str) and v.startswith("="):
                    cells.setdefault((c.row, c.column), [math.nan, "", ""])[2] = v
                elif v is not None and not isinstance(v, str) and type(v).__name__ in ("ArrayFormula", "DataTableFormula"):
                    cells.setdefault((c.row, c.column), [math.nan, "", ""])[2] = str(getattr(v, "text", v))
        # the second reading: calamine's values, cell by cell
        grid = cal.get_sheet_by_name(name).to_python(skip_empty_area=False)
        cal_cells = {}
        for i, r in enumerate(grid, 1):
            for j, v in enumerate(r, 1):
                if v is None or v == "":
                    continue
                cal_cells[(i, j)] = v
        for k, (val, txt, _) in cells.items():
            cv = cal_cells.get(k)
            if txt in ("TRUE", "FALSE") and isinstance(cv, bool):
                same = float(cv) == val
            elif not math.isnan(val):
                same = isinstance(cv, (int, float)) and not isinstance(cv, bool) and float(cv) == val
            elif isinstance(cv, (_dt.datetime, _dt.date, _dt.time)):
                same = cv.isoformat()[:len(txt)] == txt[:len(cv.isoformat())]
            elif txt in _XL_ERRORS:
                same = cv is None or str(cv) == txt     # calamine gives an error cell as empty
            else:
                same = str(cv) == txt or (cv is None and txt == "")
            if not same:
                raise SystemExit(f"{src} [{name}] {k}: openpyxl {val!r} {txt!r}, calamine {cv!r}")
        extra = [k for k in cal_cells if k not in cells]
        if extra:
            raise SystemExit(f"{src} [{name}]: calamine reads {len(extra)} cells openpyxl does not, e.g. {extra[:3]}")
        keys = sorted(cells)
        from openpyxl.utils import get_column_letter
        cols = {"row": [r for r, _ in keys], "col": [c for _, c in keys],
                "cell": [f"{get_column_letter(c)}{r}" for r, c in keys],
                "value": [cells[k][0] for k in keys], "text": [cells[k][1] for k in keys],
                "formula": [cells[k][2] for k in keys]}
        meta = {"sheet": name, "records": len(keys), "source": info,
                "reading": "openpyxl cached values and formulas; checked against python_calamine"}
        schema = pa.schema([("row", pa.int32()), ("col", pa.int32()), ("cell", pa.string()), ("value", pa.float64()),
                            ("text", pa.string()), ("formula", pa.string())]).with_metadata(
            {"capri_xlsx": json.dumps(meta)})
        fn = _safe(name)
        if fn.lower() in files:
            raise SystemExit(f"{src}: two sheets with the file name {fn}")
        files.add(fn.lower())
        pq.write_table(pa.table(cols, schema=schema), str(out / f"{fn}.parquet"), compression="zstd")
        back = pq.read_table(str(out / f"{fn}.parquet")).to_pydict()
        if back["cell"] != cols["cell"] or back["text"] != cols["text"] or not all(
                a == b or (math.isnan(a) and math.isnan(b)) for a, b in zip(back["value"], cols["value"])):
            raise SystemExit(f"{src} [{name}]: the Parquet read back differs")
        listing.append((fn, "sheet", 2, len(keys), name, _nonascii(cols["text"] + [name])))
    return listing, 0, 0


def convert_text(src: Path, out: Path) -> list:
    """The file's lines (module docstring, kind "text"), checked by rebuilding its bytes."""
    import hashlib
    import pyarrow as pa
    import pyarrow.parquet as pq
    raw = src.read_bytes()
    try:
        text, enc = raw.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        text, enc = raw.decode("latin-1"), "latin-1"
    final = text.endswith("\n")
    lines = (text[:-1] if final else text).split("\n")
    meta = {"file": src.name, "sha256": hashlib.sha256(raw).hexdigest(), "encoding": enc, "final_newline": final,
            "lines": len(lines)}
    out.mkdir(parents=True, exist_ok=True)
    schema = pa.schema([("line", pa.int32()), ("text", pa.string())],
                       metadata={"capri_text": json.dumps(meta)})
    pq.write_table(pa.table({"line": list(range(1, len(lines) + 1)), "text": lines}, schema=schema),
                   str(out / "_lines.parquet"), compression="zstd")
    back = pq.read_table(str(out / "_lines.parquet")).to_pydict()["text"]
    if ("\n".join(back) + ("\n" if final else "")).encode(enc) != raw:
        raise SystemExit(f"{src}: the Parquet's lines do not rebuild the file")
    return [("_lines", "text", 1, len(lines), f"the lines of {src.name} ({enc})", _nonascii(lines))], 0, 0


def convert(src: Path, out: Path, variables: dict, kind: str = ""):
    ext = src.suffix.lower()
    kind = kind or ("gams" if ext in (".gms", ".prn", ".inc", ".set", ".txt") else
                    "xlsx" if ext in (".xlsx", ".xlsm", ".xls") else "text" if ext == ".xml" else "")
    if kind == "gams":
        listing, n_stmt, n_no = convert_gams(src, out, variables)
    elif kind == "xlsx":
        listing, n_stmt, n_no = convert_xlsx(src, out)
    elif kind == "text":
        listing, n_stmt, n_no = convert_text(src, out)
    else:
        raise SystemExit(f"{src}: no reader for {ext}")
    with open(out / "_symbols.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh, lineterminator="\n")
        wr.writerow(["symbol", "type", "dim", "records", "text", "latin1_strings"])
        wr.writerows(listing)
    return listing, n_stmt, n_no


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("batch", type=Path)
    ap.add_argument("stage", type=Path)
    ap.add_argument("--date", required=True)
    ap.add_argument("--note", default="")
    ap.add_argument("--var", action="append", default=[])
    ap.add_argument("--check-only", action="store_true")
    a = ap.parse_args()
    variables = dict(x.split("=", 1) for x in a.var)
    man = json.loads(OUT.read_text())
    man.setdefault("sources", {})
    known = {e["sha256"] for e in man["sources"].values()}
    ver = {"date": a.date, "note": a.note, "files_added": 0}
    if not a.check_only:
        from huggingface_hub import HfApi
        api = HfApi()
        man.setdefault("history", []).append(ver)
    with open(a.batch, newline="") as fh:
        rows = list(csv.DictReader(fh))
    for i, r in enumerate(rows, 1):
        src = Path(r["src"])
        dest = f"capri/{r['folder']}/{src.stem}"
        h = sha256(src)
        if h in known:
            print(f"[{i}/{len(rows)}] {dest}: already published (same SHA-256), skipped", flush=True)
            continue
        if dest in man["sources"]:
            sys.exit(f"{dest}: listed with another source")
        if a.stage.exists():
            shutil.rmtree(a.stage)
        up = a.stage / "upload"
        listing, n_stmt, n_no = convert(src, up / dest, variables, (r.get("kind") or "").strip())
        files = sorted(x for x in up.rglob("*") if x.is_file())
        entries = {x.relative_to(up).as_posix(): {"sha256": sha256(x), "size": x.stat().st_size} for x in files}
        desc = (f"{len(listing)} symbols, {sum(x[3] for x in listing)} records"
                + (f", {n_stmt} statements kept as text" if n_stmt else "")
                + (f", {n_no} cells without overlap" if n_no else ""))
        if a.check_only:
            print(f"[{i}/{len(rows)}] {dest}: {desc} (checked)", flush=True)
            continue
        for k, e in entries.items():
            if k in man["files"] and man["files"][k]["sha256"] != e["sha256"]:
                sys.exit(f"{k}: listed with another SHA-256")
        ci = api.upload_folder(repo_id=REPO, repo_type="dataset", folder_path=str(up),
                               commit_message=f"{a.date}: {dest}")
        man["revision"] = ci.oid
        new = [k for k in entries if k not in man["files"]]
        man["files"].update(entries)
        man["sources"][dest] = {"file": src.name, "sha256": h, "size": src.stat().st_size, "location": r["location"],
                                "trusted": r["trusted"].strip().lower() in ("yes", "true", "1")}
        ver["files_added"] += len(new)
        known.add(h)
        man["files"] = dict(sorted(man["files"].items()))
        man["sources"] = dict(sorted(man["sources"].items()))
        OUT.write_text(json.dumps(man, indent=1) + "\n")
        print(f"[{i}/{len(rows)}] {dest}: {desc}, {len(entries)} files uploaded", flush=True)
        shutil.rmtree(a.stage)
    if not a.check_only:
        print(f"{OUT.relative_to(ROOT)}: {ver['files_added']} files added ({a.date}), {len(man['files'])} in all")


if __name__ == "__main__":
    main()
