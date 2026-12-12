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

import os
import re
from pathlib import Path

import pandas as pd

RAW_REPO = "nuvolaTeam/capri-mod-raw"


#: the prefix of a source capri-mod builds itself in CAPRI's layout (capri_data/sources/intermediate/<rest>): its own
#: sim_ini of a year where CAPRI's is not on the raw set (tools/build/build_sim_ini_data.py)
OWN = "own/"


def raw_file(rel: str, raw: Path | str | None = None) -> Path:
    """The raw set's file capri/<rel>: under `raw` (a local copy of the capri/ folder), else downloaded; a source of
    capri-mod's own (OWN + <path under capri_data/sources/intermediate>) from the repository's data folder."""
    if rel.startswith(OWN):
        from capri_mod.paths import DATA_DIR
        return DATA_DIR / "sources" / "intermediate" / rel[len(OWN):]
    if raw is not None:
        return Path(raw) / rel
    from huggingface_hub import hf_hub_download
    return Path(hf_hub_download(RAW_REPO, f"capri/{rel}", repo_type="dataset"))


def symbol(source: str, name: str, raw: Path | str | None = None, columns: list[str] | None = None) -> pd.DataFrame:
    """The records of symbol `name` of the CAPRI file `source` (its raw-set folder under capri/, e.g.
    "results/capreg/pmppar_17AT"), in the file's order (GDX order: CAPRI's UEL order of the first dimension, then the
    next, ...)."""
    return pd.read_parquet(raw_file(f"{source}/{name}.parquet", raw), columns=columns)


def sim_ini_source(year) -> str:
    """The source of sim_ini of a simulation year: CAPRI's on the raw set (results/simini/sim_ini_2<BAS><SIM>) where it
    is (2030), else capri-mod's own (OWN + simini/sim_ini_2<BAS><SIM>, tools/build/build_sim_ini_data.py)."""
    from paths import capri_year_code
    name = f"sim_ini_2{capri_year_code(year)}"
    capri = f"results/simini/{name}"
    return capri if f"capri/{capri}" in raw_sources() else f"{OWN}simini/{name}"


def raw_sources() -> set[str]:
    """The names of the raw set's sources (capri/<folder>/<file stem>), from tools/pipeline/capri_raw_manifest.json: whether a
    CAPRI file of a year is on the raw set (e.g. "capri/results/simini/sim_ini_21740")."""
    import json
    manifest = Path(__file__).resolve().parents[2] / "tools" / "pipeline" / "capri_raw_manifest.json"
    return set(json.loads(manifest.read_text())["sources"])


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


def text_file(source: str, raw: Path | str | None = None, as_bytes: bool = False):
    """The text of a CAPRI text file of the raw set (a GUI batch file, the GUI definition: tools/build/
    publish_capri_data_files.py, kind "text"), as in the file (its _lines.parquet joined, the final line end restored);
    with as_bytes the file's bytes (the text in its encoding: for an XML parser, which reads the declaration)."""
    import json
    import pyarrow.parquet as pq
    f = pq.ParquetFile(raw_file(f"{source}/_lines.parquet", raw))
    meta = json.loads(f.schema_arrow.metadata[b"capri_text"])
    text = "\n".join(f.read(columns=["text"]).column("text").to_pylist()) + ("\n" if meta["final_newline"] else "")
    return text.encode(meta["encoding"]) if as_bytes else text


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
        # capri-mod's own sim_ini holds a variable's level alone (tools/build/build_sim_ini_data.py): its bounds and
        # marginal are written as nan
        cols = {c: t[c].astype(float).tolist() if c in t.columns else [float("nan")] * len(t)
                for c in ("level", "lower", "upper", "marginal")}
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
    return pd.read_csv(raw_file(f"{source}/_symbols.csv", raw), keep_default_na=False, float_precision="round_trip")


def _dump_value(v: float, sp: str, field: str = "value") -> str:
    """A value as the gdxdump listings write it, the number with Python's repr (all its digits; gdxdump writes 15):
    GAMS's special values by name (Eps, NA, +Inf, -Inf, Undf), a whole number without decimals."""
    for lab, txt in (("EPS", "Eps"), ("NA", "NA"), ("+INF", "+Inf"), ("-INF", "-Inf"), ("UNDF", "Undf")):
        if f"{field}:{lab}" in sp:
            return txt
    v = float(v)
    return str(int(v)) if v.is_integer() and abs(v) < 1e15 else repr(v)


def _dump_text(t: str, element: bool = False) -> str:
    """A text as gdxdump writes it (as its listings of CAPRI's files show): a symbol's explanatory text quoted where it
    holds a comma, a semicolon or a slash; an element's text where it holds anything but letters, digits and _ % . - +
    \\ (a blank too)."""
    t = t or ""
    plain = (re.fullmatch(r"[A-Za-z0-9_%.\-+\\]*", t) if element else not re.search(r"[,;/]", t))
    return t if plain else "'" + t.replace("'", "") + "'"


def gdxdump_file(source: str, symbols=None, raw: Path | str | None = None) -> Path:
    """A CAPRI GDX file of the raw set as the text gdxdump writes of it (the exports CAPRI's users made with gdxdump
    and the builders' readers parse: "$onEmpty", then per symbol "Parameter name(*,...) text /", one record a line,
    'k1'.'k2' value, the last closed by " /;"; sets with their elements' texts), for `symbols` (default: every one), in
    the file's order. The numbers carry all their digits (gdxdump's listings 15; the builders read both); an acronym's
    value is its number (the raw set does not keep the acronyms' names); a subnormal value is left out, as gdxdump
    leaves it out; Latin-1 text, as gdxdump's. The cache file's name carries a version of this writer (v3). Written once into a cache folder
    ($CAPRI_RAW_CACHE, default ~/.cache/capri-mod/gdxdump), named by the source's SHA-256 in the manifest, and reused."""
    import json
    import os
    man = json.loads((Path(__file__).resolve().parents[2] / "tools" / "pipeline" / "capri_raw_manifest.json").read_text())
    sha = man["sources"][f"capri/{source}"]["sha256"]
    syms = symbols_of(source, raw)
    names = [n for n in syms.symbol if symbols is None or n in symbols]
    cache = Path(os.environ.get("CAPRI_RAW_CACHE", Path.home() / ".cache" / "capri-mod" / "gdxdump"))
    out = cache / f"{source.replace('/', '__')}__{sha[:16]}__v3__{'+'.join(names) if symbols else 'all'}.txt"
    if out.exists():
        return out
    cache.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".part")
    # Latin-1, as gdxdump writes CAPRI's texts (a character outside it, none in CAPRI's files, replaced)
    with open(tmp, "w", encoding="latin-1", errors="replace", newline="\n") as fh:
        fh.write("$onEmpty\n")
        for name in names:
            row = syms[syms.symbol == name].iloc[0]
            t = symbol(source, name, raw)
            dims = [c for c in t.columns if re.fullmatch(r"d\d+", c)]
            kind = {"parameter": "Parameter", "set": "Set", "alias": "Set", "variable": "Variable",
                    "equation": "Equation"}.get(row["type"], "Parameter")
            head = f"{kind} {name}" + (f"({','.join('*' * len(dims))})" if dims else "")
            txt = _dump_text(str(row.get("text") or ""))
            fh.write("\n" + head + (" " + txt if txt else "") + " /")
            if not len(t):
                fh.write(" /;\n")
                continue
            fh.write("\n")
            if kind == "Parameter":
                # gdxdump leaves out a record whose value is subnormal (below 2.2e-308: CAPRI's 4.4e-323 in p_Lus), as
                # it leaves out zeros; GAMS's Eps is kept
                spc = t["special"].fillna("").astype(str)
                t = t[(t["value"].abs() >= 2.2250738585072014e-308) | spc.str.contains("value:")
                      | t["value"].isna()].reset_index(drop=True)
            if not len(t):
                fh.write(" /;\n")
                continue
            keys = [t[c].astype(str).tolist() for c in dims]
            sp = t["special"].fillna("").astype(str).tolist() if "special" in t else [""] * len(t)
            n = len(t)
            for j in range(n):
                k = ".".join("'" + kc[j] + "'" for kc in keys)
                if kind == "Set":
                    tx = str(t["text"].iloc[j] or "") if "text" in t else ""
                    line = k + (" " + _dump_text(tx, element=True) if tx else "")
                elif kind == "Parameter":
                    line = k + " " + _dump_value(t["value"].iloc[j], sp[j])
                else:                                         # a variable's level (gdxdump writes each field)
                    line = k + ".L " + _dump_value(t["level"].iloc[j], sp[j], "level")
                fh.write(line + (" /;\n" if j == n - 1 else ", \n"))
    tmp.rename(out)
    return out


#: CAPRI's exports the builders read until 9 December 2026 (capri_sources/exports: gdxdump listings of CAPRI's GDX
#: files, docs/EXTERNAL_SOURCES.md), and the raw set's file and symbols each lists
EXPORTS_ON_RAW = {
    # the 2017 calibration run's dataOut, CAPRI's ex-post market solution (_calibration.MARKET_DUMP[2017])
    "market_base_1717.txt": ("results/capmod/res_0_1717cap_after_2014_cal_from_data_caldefaulta", ("dataOut",)),
    # the 2030 Green Deal reference's dataOut (also gd_full.txt and the zip res_2_1730greendeal_refdefaulta.zip)
    "markmarket_greendeal_1730et_base_1717.txt": (REF_2030, ("dataOut",)),
    "data_market_1730defaulta.csv": ("results/baseline/data_market_1730defaulta", None),
    "elas_2_1730defaulta.csv": ("results/arm/elas_2_1730defaulta", None),
    "fao_agg_17_datamarket.txt": ("results/global/FAO_agg_17_defaulta", ("p_dataMarket",)),
    "res_2_1730greendeal_refpol_endotech_all_inidefaulta.csv":
        ("results/capmod/res_2_1730greendeal_refpol_endotech_all_inidefaulta", ("dataOut",)),
    # CAPRI's estimated crop elasticities PELA (dat/estnlp/results.gdx; the dump capri_sources/estnlp held)
    "estnlp_PELA.txt": ("dat/estnlp/results", ("PELA",)),
}
# the same exports of CAPRI's 2040 and 2050 Green Deal references, named as the 2030 ones (no GUI export of them was
# delivered: the names stand for the raw set's files of the year, read the same way)
for _code in ("1740", "1750"):
    EXPORTS_ON_RAW.update({
        f"markmarket_greendeal_{_code}et_base_1717.txt": (f"results/capmod/res_2_{_code}greendeal_refdefaulta", ("dataOut",)),
        f"data_market_{_code}defaulta.csv": (f"results/baseline/data_market_{_code}defaulta", None),
        f"elas_2_{_code}defaulta.csv": (f"results/arm/elas_2_{_code}defaulta", None),
        f"res_2_{_code}greendeal_refpol_endotech_all_inidefaulta.csv":
            (f"results/capmod/res_2_{_code}greendeal_refpol_endotech_all_inidefaulta", ("dataOut",)),
    })


def dataout_listing(source: str, raw: Path | str | None = None) -> Path:
    """dataOut of a CAPMOD result file of the raw set listed as the 2030 reference's export was delivered
    (res_2_1730greendeal_refdefaulta.zip, res_2_1730greendeal_refdefaulta_dataOut.txt): one record a line in the file's
    order, 'region'.'column'.'row'.'item'.'year' then the value as Python writes it (all its digits), Eps for an EPS
    value, inf and -inf, NA; no header, no separators. Written once into the cache folder ($CAPRI_RAW_CACHE, default
    ~/.cache/capri-mod/gdxdump), named by the source's SHA-256 in the manifest, and reused."""
    import json
    import os
    man = json.loads((Path(__file__).resolve().parents[2] / "tools" / "pipeline" / "capri_raw_manifest.json").read_text())
    sha = man["sources"][f"capri/{source}"]["sha256"]
    cache = Path(os.environ.get("CAPRI_RAW_CACHE", Path.home() / ".cache" / "capri-mod" / "gdxdump"))
    out = cache / f"{source.replace('/', '__')}__{sha[:16]}__export1__dataOut.txt"
    if out.exists():
        return out
    cache.mkdir(parents=True, exist_ok=True)
    table = symbol(source, "dataOut", raw)
    special_text = {"value:EPS": "Eps", "value:+INF": "inf", "value:-INF": "-inf", "value:NA": "NA"}
    keys = [table[c].astype(str).tolist() for c in ("d1", "d2", "d3", "d4", "d5")]
    values = table["value"].tolist()
    specials = table["special"].fillna("").astype(str).tolist() if "special" in table else [""] * len(table)
    tmp = out.with_suffix(".part")
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        for j in range(len(values)):
            key = ".".join("'" + column[j] + "'" for column in keys)
            fh.write(key + " " + (special_text.get(specials[j]) or repr(float(values[j]))) + "\n")
    tmp.rename(out)
    return out


def export_listing(name: str, raw: Path | str | None = None) -> Path:
    """The listing a builder read as CAPRI's export `name` until 9 December 2026, now written from the raw set
    (gdxdump_file; EXPORTS_ON_RAW; supply_elas_2_1720<CC>defaulta.txt: that country's p_ElasSupp). Same records, all
    their digits (checked against the exports, 9 December 2026: keys equal, values within 5e-15)."""
    m = re.fullmatch(r"supply_elas_2_1720([A-Z]{2})defaulta\.txt", name)
    if m:
        return gdxdump_file(f"results/arm/supply_elas_2_1720{m[1]}defaulta", ["p_ElasSupp"], raw)
    m = re.fullmatch(r"(res_2_17\d\dgreendeal_refdefaulta)_dataOut\.txt", name)
    if m:                                       # a reference's dataOut as the 2030 export lists it (dataout_listing)
        return dataout_listing(f"results/capmod/{m[1]}", raw)
    src, syms = EXPORTS_ON_RAW[name]
    return gdxdump_file(src, list(syms) if syms else None, raw)


class ExportListing(os.PathLike):
    """A path to export_listing(name), written when the path is first used (open(), str(), os.fspath()), so a builder
    can name it at module level without writing the listing on import. .name is the export's name, .exists() True."""

    def __init__(self, name: str, raw: Path | str | None = None):
        self.name, self._raw, self._path = name, raw, None

    def __fspath__(self) -> str:
        if self._path is None:
            self._path = export_listing(self.name, self._raw)
        return str(self._path)

    __str__ = __fspath__

    def exists(self) -> bool:
        return True

    @property
    def stem(self) -> str:
        return Path(self.name).stem

    @property
    def suffix(self) -> str:
        return Path(self.name).suffix

    def __repr__(self) -> str:
        return f"ExportListing({self.name!r})"


class ReferenceDir:
    """The folders capri_sources/reference/simini/simini_21730 and sets/simini_21730 (the listings of sim_ini_21730
    a builder read until 9 December 2026), rebuilt from the raw set on demand (`/ "_acronyms.csv"`: the raw set's copy of
    the listing's acronym table): `ReferenceDir() / "DATA.csv.gz"` is the
    path of that listing (reference_listing's text; gzip-compressed for a name ending .gz), written once into the cache
    folder ($CAPRI_RAW_CACHE, default ~/.cache/capri-mod/gdxdump) and named by the source's SHA-256 in the manifest."""

    def __init__(self, source: str = SIMINI, raw: Path | str | None = None):
        self.source, self._raw = source, raw

    def __truediv__(self, name: str) -> Path:
        import gzip
        import json
        if name == "_acronyms.csv":                 # the file's acronym table (number, name, description), as kept
            return raw_file(f"{self.source}/_acronyms.csv", self._raw)
        stem, gz = name.split(".")[0], name.endswith(".gz")
        if self.source.startswith(OWN):             # capri-mod's own source: named by its symbol file's content
            import hashlib
            sha = hashlib.sha256(raw_file(f"{self.source}/{stem}.parquet").read_bytes()).hexdigest()
        else:
            man = json.loads((Path(__file__).resolve().parents[2] / "tools" / "pipeline" / "capri_raw_manifest.json")
                             .read_text())
            sha = man["sources"][f"capri/{self.source}"]["sha256"]
        cache = Path(os.environ.get("CAPRI_RAW_CACHE", Path.home() / ".cache" / "capri-mod" / "gdxdump"))
        out = cache / f"{self.source.replace('/', '__')}__{sha[:16]}__ref1__{stem}.csv{'.gz' if gz else ''}"
        if not out.exists():
            cache.mkdir(parents=True, exist_ok=True)
            text = reference_listing(stem, self._raw, self.source).read()
            tmp = out.with_name(out.name + ".part")
            if gz:
                with gzip.open(tmp, "wt", encoding="utf-8", newline="") as fh:
                    fh.write(text)
            else:
                tmp.write_text(text, encoding="utf-8")
            tmp.rename(out)
        return out

    def exists(self) -> bool:
        return True


def records(source: str, name: str, field: str = "level", eps=0.0, raw: Path | str | None = None) -> list[tuple]:
    """The records of symbol `name` of a CAPRI GDX file on the raw set as tools/lib/_gdx.read_symbol reads them from
    the GDX: (keys..., value), a parameter's value or a variable's level (field "level"), with field "marginal" a
    variable's or equation's marginal; GAMS's Eps as `eps`; UNDF and NA raise. A set's records: (keys..., its element
    text) (read_symbol gives the text's number there, which no builder reads)."""
    t = symbol(source, name, raw)
    if "text" in t.columns and "value" not in t.columns and field not in t.columns:
        dims = [c for c in t.columns if re.fullmatch(r"d\d+", c)]
        return list(zip(*(t[c].astype(str).tolist() for c in dims), t["text"].fillna("").astype(str).tolist()))
    col = "value" if "value" in t.columns else field
    lab = "value" if col == "value" else field
    dims = [c for c in t.columns if re.fullmatch(r"d\d+", c)]
    sp = t["special"].fillna("").astype(str).tolist() if "special" in t else [""] * len(t)
    vals = t[col].astype(float).tolist()
    keys = list(zip(*(t[c].astype(str).tolist() for c in dims))) if dims else [()] * len(t)
    out = []
    for k, v, s in zip(keys, vals, sp):
        if f"{lab}:EPS" in s:
            out.append((*k, eps))
        elif f"{lab}:NA" in s or f"{lab}:UNDF" in s:
            raise ValueError(f"{source}: special value at {k} of {name}")
        else:
            out.append((*k, v))
    return out
