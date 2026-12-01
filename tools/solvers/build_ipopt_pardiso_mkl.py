"""IPOPT with Intel MKL's PARDISO as a linear solver (IPOPT's linear_solver "pardisomkl"), for CasADi's IPOPT interface
(supply.nlp_ipopt_library), built into a folder of its own outside the repository (the binaries are not committed).

CasADi's wheel carries IPOPT 3.14.19 without MKL: its linear_solver option has no "pardisomkl" (IPOPT rejects it as an
invalid option), and its "pardiso" loads the library of pardiso-project.org at run time (MKL's libmkl_rt there fails:
undefined symbol PARDISO_IPOPT_NEWINTERFACE; checked 1 December 2026). IPOPT's configure enables "pardisomkl" when its
LAPACK is MKL's and MKL has PARDISO (IPOPT_HAS_PARDISO_MKL in the built config). This script builds the IPOPT source
CasADi 3.8.1 builds (github.com/jgillis/Ipopt-1, 3.14.19.mod: IPOPT 3.14.19 with two fixes, an array one element longer
in IpTSymLinearSolver and RTLD_DEEPBIND when loading an HSL library) with:

  - MKL (the pip package "mkl", Intel's Simplified Software Licence) as BLAS, LAPACK and PARDISO, with the GNU OpenMP
    threading layer (libmkl_gnu_thread with libgomp, the OpenMP runtime of the system's gcc), so its threads follow
    MKL_NUM_THREADS / OMP_NUM_THREADS; one thread for reproducible results (or MKL_CBWR set)
  - the run-time loader of HSL libraries (IPOPT's default; hsllib), no MUMPS (CasADi's own IPOPT keeps it), no SPRAL

    python tools/solvers/build_ipopt_pardiso_mkl.py [--prefix DIR] [--jobs N] [--mkl-lib DIR] [--clean]

The default prefix is ~/capri-solvers/ipopt-pardiso-mkl; the library is PREFIX/lib/libipopt.so.3, the value to give
supply.nlp_ipopt_library, with supply.nlp_linear_solver "pardisomkl". MKL's libraries are linked by their own
names (libmkl_*.so.3) with MKL's folder as the library's run path (-Wl,-rpath), so the loader finds them without
LD_LIBRARY_PATH: pip's mkl puts them in the environment's lib folder, which is not on the loader's path in a virtual
environment (the cloud's run of 1 December 2026: ldd "not found" until LD_LIBRARY_PATH was set). Needs git, make,
gcc, g++, gfortran. Each step leaves a stamp file in PREFIX/stamps; --clean removes the build folder first, and the
build folder (the sources) is removed after a successful install (disk). Linux only.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

#: the source: (folder, git repository, tag); CasADi 3.8.1's IPOPT, as tools/solvers/build_ipopt_spral_omp.py
SOURCES = {"Ipopt": ("https://github.com/jgillis/Ipopt-1", "3.14.19.mod")}
TOOLS = ("git", "make", "gcc", "g++", "gfortran", "ldd", "nm")
#: MKL's libraries for the GNU OpenMP threading layer, LP64 interface (the link line of Intel's link-line advisor for
#: gcc, dynamic linking, without the unversioned names the pip package does not ship)
MKL_LIBS = ("libmkl_gnu_thread.so.3", "libmkl_intel_lp64.so.3", "libmkl_core.so.3")


def run(cmd, cwd, log, env=None):
    print("  $", " ".join(str(c) for c in cmd), flush=True)
    with open(log, "a", encoding="utf-8") as fh:
        fh.write("\n$ " + " ".join(str(c) for c in cmd) + "\n")
        fh.flush()
        r = subprocess.run([str(c) for c in cmd], cwd=cwd, stdout=fh, stderr=subprocess.STDOUT,
                           env={**os.environ, **(env or {})})
    if r.returncode:
        sys.exit(f"failed ({r.returncode}): see {log}")


def step(prefix: Path, name: str):
    """True when the step is still to do (no stamp file)."""
    return not (prefix / "stamps" / name).exists()


def done(prefix: Path, name: str):
    (prefix / "stamps").mkdir(parents=True, exist_ok=True)
    (prefix / "stamps" / name).write_text("done\n")


def find_mkl(given) -> Path:
    """The folder of MKL's shared libraries: --mkl-lib, else the pip package mkl's (its installed files' record)."""
    if given is not None:
        d = Path(given).expanduser().resolve()
    else:
        from importlib import metadata
        try:
            files = metadata.files("mkl") or []
        except metadata.PackageNotFoundError:
            files = []
        hits = [Path(f.locate()).resolve() for f in files if f.name == "libmkl_core.so.3"]
        if not hits:
            sys.exit("MKL not found (pip install mkl, or --mkl-lib DIR)")
        d = hits[0].parent
    missing = [n for n in MKL_LIBS if not (d / n).exists()]
    if missing:
        sys.exit(f"MKL's {', '.join(missing)} not in {d}")
    return d


def link_dir(prefix: Path, mkl: Path) -> Path:
    """A folder with the unversioned names the linker's -l flags need (libmkl_core.so -> MKL's libmkl_core.so.3)."""
    d = prefix / "mkl-link"
    d.mkdir(parents=True, exist_ok=True)
    for n in MKL_LIBS:
        ln = d / n.replace(".so.3", ".so")
        if ln.is_symlink() or ln.exists():
            ln.unlink()
        ln.symlink_to(mkl / n)
    return d


def fetch(src: Path, log: Path):
    for d, (url, tag) in SOURCES.items():
        if not (src / d).exists():
            run(["git", "clone", "--depth", "1", "-b", tag, url, d], src, log)


def build_ipopt(src: Path, prefix: Path, jobs: int, log: Path, mkl: Path, lnk: Path):
    if step(prefix, "ipopt"):
        i = src / "Ipopt"
        b = i / "build"
        b.mkdir(exist_ok=True)
        lapack = (f"-L{lnk} -Wl,-rpath-link,{mkl} -Wl,-rpath,{mkl} -lmkl_intel_lp64 -lmkl_gnu_thread -lmkl_core -lgomp "
                  "-lpthread -lm -ldl")
        run([i / "configure", f"--prefix={prefix}", "--disable-java", "--disable-sipopt", "--without-asl",
             "--without-mumps", "--without-spral", "--without-hsl", f"--with-lapack-lflags={lapack}"], b, log)
        hdrs = sorted((b / "src" / "Common").glob("config*.h"))
        if not any("#define IPOPT_HAS_PARDISO_MKL 1" in h.read_text() for h in hdrs):
            sys.exit(f"configure did not find MKL's PARDISO (no IPOPT_HAS_PARDISO_MKL in {[str(h) for h in hdrs]}); "
                     f"see {log}")
        run(["make", f"-j{jobs}"], b, log)
        run(["make", "install"], b, log)
        done(prefix, "ipopt")


def check(prefix: Path):
    """The library and its linked libraries: MKL's, none of CasADi's wheel, nothing missing."""
    so = prefix / "lib" / "libipopt.so.3"
    if not so.exists():
        sys.exit(f"{so} was not built")
    out = subprocess.run(["ldd", so], capture_output=True, text=True).stdout
    print(out)
    bad = [l for l in out.splitlines() if "casadi" in l or "not found" in l]
    if bad:
        sys.exit("unexpected libraries: " + "; ".join(bad))
    if "libmkl_core" not in out:
        sys.exit("libipopt is not linked to MKL")
    print(f"built {so}: supply.nlp_ipopt_library = \"{so}\", supply.nlp_linear_solver = \"pardisomkl\"")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--prefix", type=Path, default=Path.home() / "capri-solvers" / "ipopt-pardiso-mkl")
    ap.add_argument("--jobs", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--mkl-lib", type=Path, default=None, help="the folder of MKL's libmkl_*.so.3")
    ap.add_argument("--clean", action="store_true", help="remove the build folder (the sources) first")
    ap.add_argument("--keep-build", action="store_true", help="keep the build folder after the install")
    a = ap.parse_args()
    if not sys.platform.startswith("linux"):
        sys.exit("Linux only")
    missing = [t for t in TOOLS if shutil.which(t) is None]
    if missing:
        sys.exit("missing build tools: " + ", ".join(missing))
    prefix = a.prefix.expanduser().resolve()
    src = prefix / "build"
    if a.clean and src.exists():
        shutil.rmtree(src)
    src.mkdir(parents=True, exist_ok=True)
    log = prefix / "build.log"
    mkl = find_mkl(a.mkl_lib)
    print(f"building into {prefix} with MKL from {mkl} (log {log})")
    lnk = link_dir(prefix, mkl)
    fetch(src, log)
    build_ipopt(src, prefix, a.jobs, log, mkl, lnk)
    check(prefix)
    if not a.keep_build:
        shutil.rmtree(src, ignore_errors=True)


if __name__ == "__main__":
    main()
