"""CAPRI's material on the raw set (the gated Hugging Face dataset nuvolaTeam/capri-mod-raw): one file, or one symbol.

The raw set holds each CAPRI file as a folder capri/<CAPRI folder>/<file stem>/ (results/capreg/pmppar_17AT/, ...) with
one Parquet per symbol (tools/build/convert_capri_gdx.py: the columns d1 ... dn, then value for a parameter, or level,
marginal, lower, upper, scale for a variable or equation, then special, which names GAMS's special values: EPS is
stored as 0.0, +INF/-INF as inf/-inf, NA and UNDF as NaN) and a _symbols.csv; CAPRI's text, GAMS and Excel data files
as tools/build/publish_capri_data_files.py writes them. tools/pipeline/capri_raw_manifest.json lists every file and the
CAPRI file it comes from (name, SHA-256, size, where CAPRI reads or writes it).

The builders read CAPRI's material from here (the project lead, 29 November and 9 December 2026), not from a local
copy of CAPRI's installation: a file is downloaded once into huggingface_hub's cache, or read from `raw`, a local copy
of the raw set's capri/ folder (the builders' --raw option).

    from raw_set import raw_file, symbol
    q = symbol("results/capreg/pmppar_17AT", "p_pmpQuadTechn")   # d1, d2, d3, d4, value, special
"""
from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

RAW_REPO = "nuvolaTeam/capri-mod-raw"


def raw_file(rel: str, raw: Path | str | None = None) -> Path:
    """The raw set's file capri/<rel>: under `raw` (a local copy of the capri/ folder), else downloaded."""
    if raw is not None:
        return Path(raw) / rel
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(RAW_REPO, f"capri/{rel}", repo_type="dataset"))


def symbol(source: str, name: str, raw: Path | str | None = None, columns: list[str] | None = None) -> pd.DataFrame:
    """The records of symbol `name` of the CAPRI file `source` (its raw-set folder under capri/, e.g.
    "results/capreg/pmppar_17AT"), in the file's order (GDX order: CAPRI's UEL order of the first dimension, then the
    next, ...)."""
    return pd.read_parquet(raw_file(f"{source}/{name}.parquet", raw), columns=columns)


def country_sources(pattern: str) -> list[str]:
    """The raw set's CAPRI files whose folder (under capri/) matches `pattern` with "<CC>" a two-letter country code
    of CAPRI's (e.g. "results/capreg/res_17<CC>"), in the countries' order, from tools/pipeline/capri_raw_manifest.json."""
    import json
    import re
    rx = re.compile("capri/" + "[A-Z]{2}".join(re.escape(p) for p in pattern.split("<CC>")))
    manifest = Path(__file__).resolve().parents[2] / "tools" / "pipeline" / "capri_raw_manifest.json"
    return sorted(k[len("capri/"):] for k in json.loads(manifest.read_text())["sources"] if rx.fullmatch(k))


def capreg_data2(items, raw: Path | str | None = None) -> pd.DataFrame:
    """CAPREG's 2017 results at "Y" for the rows `items`: DATA2 of every country's res_17<CC> (d1 region, d2 column,
    d3 row, d4 "Y"), as region, activity (d2), item (d3), value, in the countries' order and each file's; records
    without a number (NA, UNDF) left out, as the gdxdump listings' readers did until 9 December 2026."""
    items = set(items)
    parts = []
    for src in country_sources("results/capreg/res_17<CC>"):
        t = symbol(src, "DATA2", raw, columns=["d1", "d2", "d3", "d4", "value"])
        t = t[(t.d4 == "Y") & t.d3.isin(items) & t.value.notna()]
        parts.append(pd.DataFrame({"region": t.d1.values, "activity": t.d2.values, "item": t.d3.values,
                                   "value": t.value.astype(float).values}))
    return pd.concat(parts, ignore_index=True)


def text_file(source: str, raw: Path | str | None = None) -> str:
    """The text of a CAPRI text file of the raw set (a GUI batch file, the GUI definition: tools/build/
    publish_capri_data_files.py, kind "text"), as in the file (its _lines.parquet joined, the final line end restored)."""
    import json
    import pyarrow.parquet as pq
    f = pq.ParquetFile(raw_file(f"{source}/_lines.parquet", raw))
    meta = json.loads(f.schema_arrow.metadata[b"capri_text"])
    return "\n".join(f.read(columns=["text"]).column("text").to_pylist()) + ("\n" if meta["final_newline"] else "")


#: CAPMOD's restart file of the 2030 Green Deal reference (sim_ini_21730.gdx: its sets and the calibrated state)
SIMINI = "results/simini/sim_ini_21730"


def reference_listing(name: str, raw: Path | str | None = None, source: str = SIMINI):
    """Symbol `name` of `source` as the text of the listings capri_sources/reference held until 9 December 2026
    (tools/build/build_capri_sets_reference.py: sets/simini_21730/<set>.csv; tools/build/build_simini_reference.py:
    simini/simini_21730/<symbol>.csv.gz), rebuilt from the raw set, so a builder parses it as it parsed the file: a
    set's d0, ..., text; a parameter's d0, ..., value (repr), eps (1 for GAMS's Eps, its value 0); a variable's d0,
    ..., level, eps (the level's Eps), lower, upper, marginal. Returned as an open text stream (io.StringIO)."""
    import csv
    import io
    t = symbol(source, name, raw)
    dims = [c for c in t.columns if re.fullmatch(r"d\d+", c)]
    sp = t["special"].fillna("").astype(str).tolist() if "special" in t else [""] * len(t)
    keys = [t[c].astype(str).tolist() for c in dims]
    buf = io.StringIO(newline="")
    w = csv.writer(buf, lineterminator="\n")
    head = [f"d{k}" for k in range(len(dims))]
    if "text" in t.columns and "value" not in t.columns and "level" not in t.columns:      # a set
        w.writerow(head + ["text"])
        txt = t["text"].fillna("").astype(str).tolist()
        for j in range(len(t)):
            w.writerow([k[j] for k in keys] + [txt[j]])
    elif "value" in t.columns:                                                               # a parameter
        w.writerow(head + ["value", "eps"])
        v = t["value"].astype(float).tolist()
        for j in range(len(t)):
            w.writerow([k[j] for k in keys] + [repr(v[j]), int("value:EPS" in sp[j])])
    else:                                                                                    # a variable
        w.writerow(head + ["level", "eps", "lower", "upper", "marginal"])
        cols = {c: t[c].astype(float).tolist() for c in ("level", "lower", "upper", "marginal")}
        for j in range(len(t)):
            w.writerow([k[j] for k in keys] + [repr(cols["level"][j]), int("level:EPS" in sp[j]),
                                               repr(cols["lower"][j]), repr(cols["upper"][j]),
                                               repr(cols["marginal"][j])])
    buf.seek(0)
    return buf


#: CAPRI's 2030 Green Deal reference (CAPMOD's result file res_2_1730greendeal_refdefaulta.gdx)
REF_2030 = "results/capmod/res_2_1730greendeal_refdefaulta"


def dataout(source: str = REF_2030, filters=None, raw: Path | str | None = None) -> pd.DataFrame:
    """CAPMOD's dataOut of a result file on the raw set: d1 region, d2 (the second dimension, "" for most items), d3 the
    row, d4 the column, d5 the year, value, special; `filters` as pyarrow.parquet.read_table takes them (e.g.
    [("d5", "=", "2030"), ("d4", "in", ["LEVL", "YILD"])]); in the file's order (the gdxdump listings' order). Records
    without a number (NA, UNDF) are left out, as the readers of the gdxdump listings left them out until 9 December
    2026; GAMS's Eps is 0 (special "value:EPS")."""
    import pyarrow.parquet as pq
    t = pq.read_table(raw_file(f"{source}/dataOut.parquet", raw), filters=filters).to_pandas()
    return t[t["value"].notna()].reset_index(drop=True)


def symbols_of(source: str, raw: Path | str | None = None) -> pd.DataFrame:
    """The symbols of a CAPRI file on the raw set (its _symbols.csv: symbol, type, dim, records, text, latin1_strings),
    in the file's order."""
    return pd.read_csv(raw_file(f"{source}/_symbols.csv", raw), keep_default_na=False)
