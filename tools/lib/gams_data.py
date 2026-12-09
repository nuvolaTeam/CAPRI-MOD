"""A reader of CAPRI's GAMS data include files (dat/<subfolder>/<file>.gms, .prn): their data statements as records,
without a GAMS installation, for the raw set (tools/build/publish_capri_data_files.py).

What it reads, from the active lines (tools/lib/gams_preproc.py: $ontext/$offtext, $if branches, %name% substitution
with the caller's control variables; comment lines, * in column 1, skipped; $exit ends the file):
  - TABLE name(domains) text: the header line of column labels (dotted labels for several column dimensions), then
    rows of a row label (dotted, quoted parts allowed, blanks before a dot allowed) and numbers; a line starting with
    "+" starts a new block of column labels; a number belongs to the column label it overlaps (GAMS's rule), checked by
    a second reading that assigns it to the label whose right end is nearest (CAPRI's tables are right-aligned) and
    stops where the two differ; between $ondelim and $offdelim the rows are comma-separated, their values taken by
    position under the block's column labels (a delimited header line ",a,b" where there is one, else the blank-
    separated header);
  - PARAMETER(S) / SET(S) / SCALAR(S) declarations, several per statement, each with its data list / ... / where it
    has one: a parameter's entries "label[.label...] value", a set's "label[.label...] [text]", a scalar's value;
    entries separated by commas or line ends;
  - every other statement (assignments, loops, declarations of models): kept as text with its first line number, not
    evaluated (they are CAPRI's code: a port evaluates them);
  - $include, $batinclude, $gdxin, $load: kept as references (the files are read on their own).
A symbol declared in several statements ($onmulti) gets the records of all, a later value replacing an earlier one,
as GAMS does. Labels keep the case and the quotes' content as written; values are floats, GAMS's special values
named: eps as 0.0 with special "EPS", inf/-inf as +-inf ("+INF", "-INF"), na and undf as NaN ("NA", "UNDF").
"""
from __future__ import annotations

import math
import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

from gams_preproc import preprocess

_SPECIAL = {"eps": (0.0, "EPS"), "inf": (math.inf, "+INF"), "+inf": (math.inf, "+INF"), "-inf": (-math.inf, "-INF"),
            "na": (math.nan, "NA"), "undf": (math.nan, "UNDF")}
_NUM = re.compile(r"^[+-]?(?:\d+\.?\d*|\.\d+)(?:[eEdD][+-]?\d+)?$")
#: a declaration's start: its keyword followed by a name (or alias's parenthesis), so a row label such as "SET.X" or
#: "SETA" is not taken for one
_DECL = re.compile(r"^\s*(tables?|parameters?|sets?|scalars?|alias|acronyms?)(?=\s+[A-Za-z_]|\s*\()(.*)$", re.I | re.S)
_IDENT = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")


def value_of(tok: str, where: str) -> Tuple[float, str]:
    """A GAMS number or special value: (float, special name or "")."""
    t = tok.strip()
    if t.lower() in _SPECIAL:
        return _SPECIAL[t.lower()]
    if not _NUM.match(t):
        raise ValueError(f"{where}: {tok!r} is not a number")
    return float(re.sub(r"[dD]", "e", t)), ""


@dataclass
class Symbol:
    name: str
    kind: str                       # "parameter" or "set"
    domains: List[str]
    text: str = ""
    line: int = 0
    #: {(label, ...): (value, special)} for a parameter, {(label, ...): text} for a set, in reading order
    records: Dict[tuple, object] = field(default_factory=dict)
    #: the values read, each once, in reading order (a replaced value counts too): the check's total
    read_count: int = 0


@dataclass
class GamsData:
    symbols: Dict[str, Symbol] = field(default_factory=dict)            # by lower-case name
    statements: List[Tuple[int, str]] = field(default_factory=list)      # not evaluated
    references: List[Tuple[int, str]] = field(default_factory=list)      # $include ... lines
    undecided: List[Tuple[int, str]] = field(default_factory=list)       # conditions the preprocessor took as false
    #: table cells whose number overlaps no column label: (where, symbol, value, the column given)
    no_overlap: List[Tuple[str, str, str, str]] = field(default_factory=list)
    #: labels in GAMS's "set.<name>" notation (every element of the set <name>, defined outside the file), kept as
    #: written: (where, label)
    set_shortcuts: List[Tuple[str, str]] = field(default_factory=list)


def _labels(s: str) -> List[str]:
    """The dotted parts of a label, quotes removed from quoted parts, blanks around the dots dropped."""
    parts, cur, q = [], "", ""
    for ch in s:
        if q:
            if ch == q:
                q = ""
            else:
                cur += ch
        elif ch in "'\"":
            q = ch
        elif ch == ".":
            parts.append(cur.strip())
            cur = ""
        else:
            cur += ch
    parts.append(cur.strip())
    return parts


def _domains(decl_rest: str) -> Tuple[str, List[str], str]:
    """name, domains and the rest of a declaration's first item."""
    m = re.match(r"\s*([A-Za-z_][A-Za-z0-9_]*)\s*(\(([^)]*)\))?(.*)$", decl_rest, re.S)
    if not m:
        raise ValueError(f"unreadable declaration {decl_rest[:80]!r}")
    doms = [d.strip() for d in m.group(3).split(",")] if m.group(2) else []
    return m.group(1), doms, m.group(4)


class _Reader:
    def __init__(self, where: str):
        self.where = where
        self.out = GamsData()

    def symbol(self, name, kind, doms, text, line) -> Symbol:
        k = name.lower()
        s = self.out.symbols.get(k)
        if s is None:
            s = self.out.symbols[k] = Symbol(name, kind, doms, text.strip(), line)
        elif doms and not s.domains:
            s.domains = doms
        return s

    # -- tables -------------------------------------------------------------------------------------------------
    def table(self, lines: List[Tuple[int, str, bool]], name: str, doms: List[str], text: str, line0: int):
        """lines: (line number, text, delimited) of the table's body, its ';' included."""
        sym = self.symbol(name, "parameter", doms, text, line0)
        where = f"{self.where}: table {name}"
        self._stmt_keys = set()                    # a key twice in one table statement is an error
        head: Optional[List[Tuple[int, int, str]]] = None
        dhead: Optional[List[str]] = None
        for n, s, delim in lines:
            body = s
            end = False
            st = body.rstrip()
            if st.endswith(";"):
                body, end = st[:-1], True
            if not body.strip():
                if end:
                    break
                continue
            if body.lstrip().startswith("+"):
                i = body.index("+")
                body = " " * (i + 1) + body[i + 1:]
                head, dhead = None, None
            if head is None:
                if delim and "," in body:
                    dhead = [c.strip() for c in body.split(",")][1:]
                    head = [(0, 0, c) for c in dhead if c]
                else:
                    head = [(m.start(), m.end(), m.group(0)) for m in re.finditer(r"\S+", body)]
                    dhead = None
                if end:
                    break
                continue
            if delim:
                cells = [c.strip() for c in body.split(",")]
                cols = dhead if dhead is not None else [c for _, _, c in head]
                row = _labels(cells[0])
                vals = cells[1:]
                if len(vals) > len(cols) and any(v for v in vals[len(cols):]):
                    raise ValueError(f"{where} l. {n}: {len(vals)} values for {len(cols)} columns")
                for c, v in zip(cols, vals):
                    if v:
                        self._put(sym, row + _labels(c), v, f"{where} l. {n}")
            else:
                self._fixed_row(sym, head, body, f"{where} l. {n}")
            if end:
                break

    def _fixed_row(self, sym: Symbol, head, s: str, where: str):
        toks = [(m.start(), m.end(), m.group(0)) for m in re.finditer(r"(?:[^\s'\"]|'[^']*'|\"[^\"]*\")+", s)]
        col_dims = len(_labels(head[0][2])) if head else 1
        row_dims = len(sym.domains) - col_dims if sym.domains else None
        # the row label: tokens joined while the label continues ("BL000   .PRIC.AFIS"), up to the first number
        label, j = "", 0
        while j < len(toks):
            nxt = toks[j][2]
            if label and not label.endswith(".") and not nxt.startswith("."):
                if row_dims is None or label.count(".") >= row_dims - 1:
                    break
            label += nxt
            j += 1
        row = _labels(label)
        if row_dims is not None and len(row) != row_dims:
            raise ValueError(f"{where}: row label {label!r} has {len(row)} parts, the table {row_dims}")
        for a, b, v in toks[j:]:
            over = [cn for cs, ce, cn in head if min(b, ce) - max(a, cs) > 0]
            if len(over) > 1:
                raise ValueError(f"{where}: value {v!r} overlaps the column labels {over}")
            if over:
                col = over[0]
            else:
                # no overlap: the label on its right, as the table's right-aligned columns are meant (GAMS's own
                # assignment of such a cell is not documented; counted in no_overlap and listed by the publisher)
                right = [h for h in head if h[0] >= b]
                if not right:
                    raise ValueError(f"{where}: value {v!r} under no column label and right of the last one")
                col = min(right, key=lambda h: h[0])[2]
                self.out.no_overlap.append((where, sym.name, v, col))
            self._put(sym, row + _labels(col), v, where)

    def _put(self, sym: Symbol, key: List[str], v: str, where: str):
        if sym.domains and len(key) != len(sym.domains):
            raise ValueError(f"{where}: {len(key)} labels for {sym.name}'s {len(sym.domains)} dimensions: {key}")
        ks = getattr(self, "_stmt_keys", None)
        if ks is not None:
            if tuple(key) in ks:
                raise ValueError(f"{where}: {key} twice in one statement")
            ks.add(tuple(key))
        sym.records[tuple(key)] = value_of(v, where)
        sym.read_count += 1

    # -- data lists -------------------------------------------------------------------------------------------------
    def declaration(self, kw: str, rest: str, line0: int):
        """PARAMETER(S) / SET(S) / SCALAR(S) / ALIAS / ACRONYM(S): rest is the statement after its keyword."""
        self._stmt_keys = None
        kind = {"p": "parameter", "s": "set"}[kw[0].lower()] if kw[0].lower() in "ps" else kw.lower()
        if kw.lower().startswith("scalar"):
            kind = "scalar"
        if kind in ("alias", "acronym", "acronyms"):
            return
        i, n = 0, len(rest)
        while i < n:
            while i < n and rest[i] in " \t\r\n,":
                i += 1
            if i >= n:
                break
            m = _IDENT.match(rest, i)
            if not m:
                raise ValueError(f"{self.where} l. {line0}: unreadable declaration at {rest[i:i + 60]!r}")
            name = m.group(0)
            i = m.end()
            doms: List[str] = []
            j = i
            while j < n and rest[j] in " \t":
                j += 1
            if j < n and rest[j] == "(":
                k = rest.index(")", j)
                doms = [d.strip() for d in rest[j + 1:k].split(",")]
                i = k + 1
            # the explanatory text: quoted, or up to "/", a comma or the line's end
            while i < n and rest[i] in " \t":
                i += 1
            text = ""
            if i < n and rest[i] in "'\"":
                k = rest.index(rest[i], i + 1)
                text, i = rest[i + 1:k], k + 1
            elif i < n and rest[i] not in "/,\n":
                k = i
                while k < n and rest[k] not in "/,\n":
                    k += 1
                text, i = rest[i:k].strip(), k
            while i < n and rest[i] in " \t\r\n":
                i += 1
            sym = self.symbol(name, "set" if kind == "set" else "parameter", doms if kind != "scalar" else [], text,
                              line0)
            if i < n and rest[i] == "/":
                k = _closing_slash(rest, i + 1)
                if k < 0:
                    raise ValueError(f"{self.where} l. {line0}: {name}: the data list has no closing /")
                self._data_list(sym, kind, rest[i + 1:k], f"{self.where} l. {line0}: {name}")
                i = k + 1

    def _data_list(self, sym: Symbol, kind: str, body: str, where: str):
        if kind == "scalar":
            v = body.strip()
            if v:
                sym.records[()] = value_of(v, where)
                sym.read_count += 1
            return
        for ln in body.splitlines():
            if ln.startswith("*"):
                continue
            for ent in _split_entries(ln):
                e = ent.strip()
                if not e:
                    continue
                if kind == "set":
                    # the label up to the first blank outside quotes and parentheses (blanks around dots joined), the
                    # rest its text
                    lab, txt = _label_and_rest(e)
                    if len(txt) >= 2 and txt[0] == txt[-1] and txt[0] in "'\"":
                        txt = txt[1:-1]
                    for key in _expand(lab, where, self.out.set_shortcuts):
                        if sym.domains and len(key) != len(sym.domains):
                            raise ValueError(f"{where}: {e!r}: {len(key)} labels for {len(sym.domains)} dimensions")
                        sym.records[tuple(key)] = txt
                        sym.read_count += 1
                else:
                    m = re.match(r"(.*?)\s+(\S+)$", e, re.S)
                    if not m:
                        raise ValueError(f"{where}: unreadable entry {e!r}")
                    for key in _expand(m.group(1), where, self.out.set_shortcuts):
                        self._put(sym, key, m.group(2), where)


def _label_and_rest(e: str) -> Tuple[str, str]:
    """A set entry's label (quotes, parentheses and blanks around dots allowed) and its text."""
    q, depth, i = "", 0, 0
    while i < len(e):
        ch = e[i]
        if q:
            q = "" if ch == q else q
        elif ch in "'\"":
            q = ch
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        elif ch in " \t" and depth == 0:
            j = i
            while j < len(e) and e[j] in " \t":
                j += 1
            if not (e[i - 1] == "." or (j < len(e) and e[j] == ".")):
                return e[:i], e[j:].strip()
            i = j
            continue
        i += 1
    return e, ""


def _expand(label: str, where: str, shortcuts: Optional[list] = None) -> List[List[str]]:
    """The keys of a data list's label: blanks outside quotes dropped, dots separating the dimensions, a parenthesised
    list "(a,b)" standing for each of its elements (GAMS's notation); a range "a*b" is not read (an error); GAMS's
    "set.<name>" (every element of a set defined elsewhere) kept as written and recorded in shortcuts."""
    parts, cur, q, depth = [], "", "", 0
    for ch in label:
        if q:
            cur += ch
            q = "" if ch == q else q
        elif ch in "'\"":
            q = ch
            cur += ch
        elif ch == "(":
            depth += 1
            cur += ch
        elif ch == ")":
            depth -= 1
            cur += ch
        elif ch == "." and depth == 0:
            parts.append(cur)
            cur = ""
        elif ch in " \t":
            continue
        else:
            cur += ch
    parts.append(cur)
    keys: List[List[str]] = [[]]
    for p_ in parts:
        if p_.startswith("(") and p_.endswith(")"):
            alts = [_unq(x) for x in _split_entries(p_[1:-1])]
        else:
            alts = [_unq(p_)]
        for a in alts:
            if "*" in a and not (a.startswith("'") or a.startswith('"')):
                raise ValueError(f"{where}: a range {a!r} in {label!r} is not read")
            if shortcuts is not None and re.match(r"(?i)^(set\.|#)[A-Za-z_]\w*$", a.strip()):
                if (where, a.strip()) not in shortcuts:
                    shortcuts.append((where, a.strip()))
        keys = [k + [a.strip()] for k in keys for a in alts]
    return keys


def _unq(x: str) -> str:
    x = x.strip()
    return x[1:-1] if len(x) >= 2 and x[0] == x[-1] and x[0] in "'\"" else x


def _closing_slash(s: str, i: int) -> int:
    """The position of the first "/" from i outside quotes (-1: none)."""
    q = ""
    while i < len(s):
        ch = s[i]
        if q:
            q = "" if ch == q else q
        elif ch in "'\"":
            q = ch
        elif ch == "/":
            return i
        i += 1
    return -1


def _split_entries(ln: str) -> List[str]:
    """A data list's line split at the commas outside quotes and parentheses."""
    out, cur, q, depth = [], "", "", 0
    for ch in ln:
        if q:
            cur += ch
            if ch == q:
                q = ""
        elif ch in "'\"":
            q = ch
            cur += ch
        elif ch == "(":
            depth += 1
            cur += ch
        elif ch == ")":
            depth -= 1
            cur += ch
        elif ch == "," and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    out.append(cur)
    return out


def read_gams_data(text: str, where: str = "", variables: Optional[Dict[str, str]] = None) -> GamsData:
    """The data statements of a GAMS include file's text (see the module's docstring)."""
    pre = preprocess(text, variables)
    rd = _Reader(where)
    rd.out.undecided = list(pre.undecided)
    lines = pre.lines
    delim = False
    i = 0
    while i < len(lines):
        n, s = lines[i]
        st = s.strip()
        low = st.lower()
        if not st or s.startswith("*"):
            i += 1
            continue
        if s.startswith("$"):
            cmd = low.split()[0]
            if cmd == "$ondelim":
                delim = True
            elif cmd == "$offdelim":
                delim = False
            elif cmd == "$exit":
                break
            elif cmd in ("$include", "$batinclude", "$gdxin", "$load", "$loaddc", "$loadm", "$call"):
                rd.out.references.append((n, st))
            i += 1
            continue
        m = _DECL.match(s)
        if m and m.group(1).lower().startswith("table"):
            name, doms, rest = _domains(m.group(2))
            body: List[Tuple[int, str, bool]] = []
            i += 1
            while i < len(lines):
                n2, s2 = lines[i]
                l2 = s2.strip().lower()
                if s2.startswith("$"):
                    if l2.startswith("$ondelim"):
                        delim = True
                    elif l2.startswith("$offdelim"):
                        delim = False
                    i += 1
                    continue
                if _DECL.match(s2) and body and not s2.startswith(" " * 0 + "+"):
                    break                                  # a new declaration: the table ended without ";"
                i += 1
                if s2.startswith("*"):
                    continue
                body.append((n2, s2, delim))
                if s2.rstrip().endswith(";"):
                    break
            rd.table(body, name, doms, rest.strip(), n)
            continue
        # a statement up to its ";" (outside quotes and data lists)
        stmt, n0, q, inlist = "", n, "", False
        while i < len(lines):
            n2, s2 = lines[i]
            i += 1
            if stmt.strip() and not inlist and not q and _DECL.match(s2) and m:
                i -= 1                                     # a new declaration: this one ended without ";"
                break
            if s2.startswith("*") or (s2.startswith("$") and not stmt.strip()):
                continue
            done = False
            for ch in s2:
                stmt += ch
                if q:
                    if ch == q:
                        q = ""
                elif ch in "'\"":
                    q = ch
                elif ch == "/" and m:
                    inlist = not inlist
                elif ch == ";" and not inlist:
                    done = True
                    break
            stmt += "\n"
            if done:
                break
        if m:
            md = _DECL.match(stmt)
            rd.declaration(md.group(1), md.group(2).rstrip().rstrip(";"), n0)
        else:
            rd.out.statements.append((n0, stmt.strip()))
    return rd.out
