#!/usr/bin/env python3
"""Generate the equation book's listing (docs/equations/listing/) from the code's docstrings.

Every function or class of capri_mod that ports a CAPRI statement quotes it in its docstring after a line "CAPRI's
GAMS (file l. a-b):" (the project lead's decision of 19 November 2026; the quotes are checked against CAPRI star 3.0 by
tools/refactor/check_gams_quotes.py, whose block parser this tool uses). The listing sets those quotes out by CAPRI's
file, in CAPRI's line order, each with the CAPRI-MOD function that writes it, its notation where the docstring gives
one ("In this project's notation:") and its "Departures from CAPRI:" text: a GAMS-style listing of what the model
ports, generated, so it cannot drift from the code.

    python tools/check/make_equation_listing.py          # write docs/equations/listing/
    python tools/check/make_equation_listing.py --check  # exit 1 if the listing is not the code's

The pages cite CAPRI-MOD's functions by module and name, not by line, so an edit elsewhere in a module leaves the
listing unchanged. CAPRI's line numbers are the docstrings' (CAPRI star 3.0).
"""
from __future__ import annotations

import argparse
import ast
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "refactor"))
from check_gams_quotes import blocks, default_file  # noqa: E402  (the quote check's parser)

OUT = ROOT / "docs" / "equations" / "listing"
GMS = re.compile(r"([A-Za-z0-9_./\\]+\.gms)")
LINES = re.compile(r"l\. (\d+)(?:-(\d+))?")
EQ_DEF = re.compile(r"^\s*([A-Za-z_]\w*)\s*(\([^)]*\))?\s*(\$.*?)?\.\.", re.S)
ASSIGN = re.compile(r"^\s*([A-Za-z_%][\w%]*)\s*[(=$]")

# CAPRI's tasks, by the first folder of the file's path (the GUI's tasks; the rest as "other")
TASKS = [("CAPMOD: the simulation's supply model", ("supply/",)),
         ("CAPMOD: the market model", ("arm/", "manuremarket/")),
         ("CAPMOD: the simulation's set-up and steps", ("capmod/", "capmod.gms")),
         ("CAPMOD: the policy files", ("pol_input/", "policy/", "scen/")),
         ("Feed and fertilisation", ("feed/", "fert/")),
         ("Environmental indicators", ("envind/",)),
         ("Reports", ("reports/",)),
         ("CAPTRD: the trend projection", ("captrd/", "captrd.gms")),
         ("Baseline inputs", ("baseline/", "biofuel/")),
         ("CAPREG and the base data", ("capreg/", "coco/", "capdis/", "inputs/")),
         ("Global data and sets", ("global/", "sets.gms", "util/"))]


def task_of(gms: str) -> str:
    for name, prefixes in TASKS:
        if any(gms == p or gms.startswith(p) for p in prefixes):
            return name
    return "Other files"


def slug(gms: str) -> str:
    return gms.replace("/", "__").removesuffix(".gms")


def resolve(name: str, known: dict) -> str:
    """CAPRI's file as a path below gams/ (the header names it with or without its folder)."""
    n = name.strip("`'\"(").replace("\\", "/")
    if "/" in n:
        return n
    hits = sorted(k for k in known if k.endswith("/" + n) or k == n)
    return hits[0] if len(hits) == 1 else n


def paragraph(doc: str, label: str) -> str:
    """The docstring's paragraph that starts with label (its words may run over a line break; "Departures from CAPRI
    (register DEP-n):" too), joined to one line ('' if none)."""
    words = label.rstrip(":").split()
    m = re.search(r"\s+".join(map(re.escape, words)) + r"(\s*\([^)]*\))?:", doc)
    if not m:
        return ""
    rest = (m.group(1) or "").strip() + " " + doc[m.end():] if m.group(1) else doc[m.end():]
    end = re.search(r"\n\s*\n", rest)
    text = rest[:end.start()] if end else rest
    return " ".join(t.strip() for t in text.splitlines()).strip()


def first_sentence(doc: str) -> str:
    head = doc.strip().split("\n\n")[0]
    return " ".join(t.strip() for t in head.splitlines())


def defs_of(tree) -> list:
    """(start, end, qualified name, docstring) of every function and class, innermost last."""
    out = []

    def walk(node, prefix):
        for ch in ast.iter_child_nodes(node):
            if isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                q = f"{prefix}{ch.name}"
                out.append((ch.lineno, ch.end_lineno, q, ast.get_docstring(ch, clean=True) or ""))
                walk(ch, q + ".")
    walk(tree, "")
    return out


def entries(root: Path = ROOT) -> list:
    """One record per quoted block: CAPRI's file and lines, the quote, CAPRI-MOD's module and function, its notes."""
    # the packages tools/refactor/check_gams_quotes.py checks (every equations/ package of capri_mod)
    files = sorted(p for d in sorted((root / "capri_mod").rglob("equations")) if d.is_dir() for p in d.rglob("*.py"))
    raw = []
    for p in files:
        text = p.read_text()
        if "CAPRI's GAMS" not in text:
            continue
        rel = p.relative_to(root).as_posix()
        tree = ast.parse(text)
        defs = defs_of(tree)
        mod_doc = ast.get_docstring(tree, clean=True) or ""
        for ln, head, body in blocks(text):
            if not head.rstrip().endswith(":") or not any(x.strip() for x in body):
                continue                    # a reference to another docstring, or prose naming CAPRI's GAMS
            owner = [d for d in defs if d[0] <= ln <= d[1]]
            qual, doc = (owner[-1][2], owner[-1][3]) if owner else ("(module)", mod_doc)
            names = GMS.findall(head)
            dflt = default_file(rel)
            gms = names[0] if names else (dflt or "")
            cited = LINES.findall(head)
            a = int(cited[0][0]) if cited else 0
            b = int(cited[0][1] or a) if cited else 0
            quote = "\n".join(body).rstrip()
            q = [x for x in quote.splitlines() if x.strip()]
            ind = min((len(x) - len(x.lstrip()) for x in q), default=0)
            quote = "\n".join(x[ind:] if x.strip() else "" for x in quote.splitlines()).strip("\n")
            raw.append(dict(gms=gms, also=names[1:], a=a, b=b, head=head.strip(), quote=quote, module=rel,
                            qual=qual, summary=first_sentence(doc), notation=paragraph(doc, "In this project's notation:"),
                            departures=paragraph(doc, "Departures from CAPRI:") if owner else "",
                            module_departures=paragraph(mod_doc, "Departures from CAPRI:")))
    known = {r["gms"].replace("\\", "/") for r in raw if "/" in r["gms"]}
    for r in raw:
        r["gms"] = resolve(r["gms"], known) if r["gms"] else "(file not named)"
        r["also"] = [resolve(x, known) for x in r["also"]]
        code = "\n".join(x for x in r["quote"].splitlines() if x.strip() and not x.lstrip().startswith(("*", "$", "...")))
        m = EQ_DEF.match(code)
        if m and re.search(r"=[eElLgGnN]=", code):
            r["name"], r["kind"] = m.group(1), "equation"
        else:
            m = ASSIGN.match(code)
            r["name"], r["kind"] = (m.group(1), "statement") if m else (r["qual"].split(".")[-1], "statement")
        d = r["departures"].lower()
        md = r["module_departures"].lower()
        r["status"] = ("ported" if d.startswith("none") else "departure" if d else
                       "the module's: none" if md.startswith("none") else "the module's" if md else "not stated")
    return raw


def mod_anchor(module: str) -> str:
    return "m-" + re.sub(r"[^a-z0-9]+", "-", module.lower()).strip("-")


def md_escape(s: str) -> str:
    return s.replace("|", "\\|")


def render(raw: list) -> dict:
    """{file name: text} of the listing's pages."""
    by = defaultdict(list)
    for r in raw:
        by[r["gms"]].append(r)
    pages = {}
    index = defaultdict(list)
    for gms, rs in by.items():
        rs.sort(key=lambda r: (r["a"], r["b"], r["module"], r["qual"]))
        n_eq = sum(r["kind"] == "equation" for r in rs)
        n_dep = sum(r["status"] in ("departure", "the module's") for r in rs)
        mods = sorted({r["module"] for r in rs})
        index[task_of(gms)].append((gms, len(rs), n_eq, n_dep, mods))
        L = [f"# {gms}", "",
             f"Generated from CAPRI-MOD's docstrings by tools/check/make_equation_listing.py; do not edit. CAPRI's text is "
             f"quoted from CAPRI star 3.0 (gams/{gms}), its line numbers the docstrings' (checked by "
             f"tools/refactor/check_gams_quotes.py). {len(rs)} quoted blocks, {n_eq} of them equations; "
             f"{n_dep} with a departure stated. The equations and their design are the work of the CAPRI developers "
             f"(the CAPRI Network, www.capri-model.org).", "",
             "| CAPRI's lines | CAPRI's name | CAPRI-MOD | Status |", "|---|---|---|---|"]
        for k, r in enumerate(rs, 1):
            ln = f"{r['a']}-{r['b']}" if r["b"] != r["a"] else f"{r['a']}" if r["a"] else "-"
            L.append(f"| [{ln}](#e{k}) | `{r['name']}` | `{r['module'].removesuffix('.py').replace('/', '.')}.{r['qual']}` "
                     f"| {r['status']} |")
        L.append("")
        for k, r in enumerate(rs, 1):
            ln = f"l. {r['a']}-{r['b']}" if r["b"] != r["a"] else f"l. {r['a']}" if r["a"] else ""
            L += [f'<a id="e{k}"></a>', f"## {r['name']} ({ln})" if ln else f"## {r['name']}", "",
                  f"CAPRI-MOD: `{r['module']}`, `{r['qual']}`: {r['summary']}", ""]
            if r["also"]:
                L += ["The quote also cites " + ", ".join(f"[{x}]({slug(x)}.md)" for x in r["also"]) + ".", ""]
            L += ["```gams", r["quote"], "```", ""]
            if r["notation"]:
                L += [f"In CAPRI-MOD's notation: {r['notation']}", ""]
            if r["departures"]:
                L += [f"Departures from CAPRI: {r['departures']}", ""]
            elif r["module_departures"]:
                L += [f"Departures from CAPRI: stated for the block in the module's docstring "
                      f"([{r['module']}](#{mod_anchor(r['module'])})).", ""]
            else:
                L += ["Departures from CAPRI: not stated in the docstring.", ""]
        mods_dep = {r["module"]: r["module_departures"] for r in rs if r["module_departures"] and not r["departures"]}
        if mods_dep:
            L += ["## The modules' departures", "",
                  "The departures the modules' docstrings state for their blocks, for the entries above that state none "
                  "of their own.", ""]
            for mod in sorted(mods_dep):
                L += [f'<a id="{mod_anchor(mod)}"></a>', f"### {mod}", "", f"Departures from CAPRI: {mods_dep[mod]}", ""]
        pages[slug(gms) + ".md"] = "\n".join(L).rstrip() + "\n"
    n_all = len(raw)
    I = ["# The equation book's listing: CAPRI's statements as CAPRI-MOD ports them", "",
         f"Generated by tools/check/make_equation_listing.py from the docstrings of capri_mod (do not edit): "
         f"{n_all} quoted blocks of CAPRI's GAMS from {len(by)} of its files, each with the CAPRI-MOD function that "
         f"writes it and the departures its docstring states. The pages are in CAPRI's line order. The hand-written "
         f"pages of the book (../README.md) take one block each, with the mathematics and both models' values; this "
         f"listing is the complete inventory behind them.", "",
         "Status: *ported* where the docstring states no departure, *departure* where it states one (the text is on the "
         "page; the register, CAPRI_DEPARTURES_REGISTER.md in the private repository at docs/dev/, lists the departures by number), *the module's* or "
         "*the module's: none* where the function's docstring states none and its module's docstring states them for "
         "the block (the market model's and the supply model's equations keep them there), *not stated* where the "
         "docstring has no \"Departures from CAPRI:\" line (its quote is checked all the same).", ""]
    for name, _p in TASKS + [("Other files", ())]:
        rows = sorted(index.get(name, []))
        if not rows:
            continue
        I += [f"## {name}", "", "| CAPRI's file | Blocks | Equations | Departures | CAPRI-MOD modules |", "|---|---|---|---|---|"]
        for gms, n, ne, nd, mods in rows:
            ms = ", ".join(f"`{m.removeprefix('capri_mod/')}`" for m in mods[:4]) + (f" and {len(mods) - 4} more"
                                                                                  if len(mods) > 4 else "")
            I.append(f"| [{gms}]({slug(gms)}.md) | {n} | {ne} | {nd} | {md_escape(ms)} |")
        I.append("")
    pages["README.md"] = "\n".join(I).rstrip() + "\n"
    return pages


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="exit 1 if the listing differs from the code's")
    ap.add_argument("--out", type=Path, default=OUT)
    a = ap.parse_args()
    pages = render(entries())
    if a.check:
        have = {p.name: p.read_text() for p in a.out.glob("*.md")} if a.out.exists() else {}
        bad = sorted(set(have) ^ set(pages)) + sorted(k for k in pages if k in have and have[k] != pages[k])
        print(f"equation listing: {len(pages)} pages, {'up to date' if not bad else str(len(bad)) + ' out of date'}")
        return 1 if bad else 0
    a.out.mkdir(parents=True, exist_ok=True)
    for old in a.out.glob("*.md"):
        if old.name not in pages:
            old.unlink()
    for k, v in pages.items():
        (a.out / k).write_text(v)
    print(f"equation listing: {len(pages)} pages written to {a.out.relative_to(ROOT) if a.out.is_relative_to(ROOT) else a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
