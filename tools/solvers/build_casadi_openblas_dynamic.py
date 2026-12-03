"""CasADi's OpenBLAS rebuilt with every CPU's kernels, for CasADi's own IPOPT and MUMPS (the measurement of 2 December
2026; not CAPRI's: CAPRI solves with CONOPT in GAMS).

CasADi's wheel links its sequential MUMPS and its IPOPT against its own OpenBLAS, libcasadi-tp-openblas.so.0: OpenBLAS
0.3.24 with pthreads, MAX_THREADS=16, built for the CORE2 target alone (openblas_get_config() "OpenBLAS 0.3.24
NO_AFFINITY CORE2 MAX_THREADS=16", openblas_get_corename() "CORE2"), so MUMPS's dense kernels run with SSE3 on CPUs
that have AVX2 and AVX-512. This script builds the same OpenBLAS version, with pthreads and the same thread limit, with
the kernels of several CPUs chosen at run time (DYNAMIC_ARCH with DYNAMIC_LIST, CORE2 among them as the control:
OPENBLAS_CORETYPE=CORE2 runs the same binary on CasADi's kernels), shared, under CasADi's library name and soname.

A library already in the process under a soname is the one the dynamic linker binds a dependency of that soname to,
so the library built here, loaded before CasADi's IPOPT plugin (LD_PRELOAD, or loaded early by the process), is the
BLAS of CasADi's MUMPS and IPOPT: nothing else of the wheel changes (MUMPS, METIS 4, IPOPT 3.14.19 as CasADi built
them). Results may differ in the last digits (other kernels, other rounding).

    python tools/solvers/build_casadi_openblas_dynamic.py [--prefix DIR] [--jobs N] [--targets T1,T2,...]

The default prefix is ~/capri-solvers/openblas-casadi-dynamic; the library is PREFIX/lib/libcasadi-tp-openblas.so.0.
Needs git (the source comes from GitHub), make, gcc, gfortran. Each step leaves a stamp file in PREFIX/stamps; --clean
removes the build folder first. Linux only. The binaries are not committed.
"""
from __future__ import annotations

import argparse
import ctypes
import os
import shutil
import subprocess
import sys
from pathlib import Path

#: OpenBLAS at the version of CasADi 3.8's wheel (openblas_get_config of libcasadi-tp-openblas.so.0)
OPENBLAS = ("https://github.com/OpenMathLib/OpenBLAS", "v0.3.24")
#: the kernels built: CasADi's (CORE2, the control) and recent x86-64 server CPUs
TARGETS = "CORE2,HASWELL,SKYLAKEX,COOPERLAKE,SAPPHIRERAPIDS,ZEN"
#: CasADi's library name: LIBSONAMEBASE (Makefile.system l. 1494-1501) makes OpenBLAS's libopenblas
#: libcasadi-tp-openblas, its soname libcasadi-tp-openblas.so.0
LIBSONAMEBASE = "casadi-tp-openblas"
SONAME = "libcasadi-tp-openblas.so.0"
TOOLS = ("git", "make", "gcc", "gfortran", "readelf")


def run(cmd, cwd, log):
    print("  $", " ".join(str(c) for c in cmd), flush=True)
    with open(log, "a", encoding="utf-8") as fh:
        fh.write("\n$ " + " ".join(str(c) for c in cmd) + "\n")
        fh.flush()
        r = subprocess.run([str(c) for c in cmd], cwd=cwd, stdout=fh, stderr=subprocess.STDOUT)
    if r.returncode:
        sys.exit(f"failed ({r.returncode}): see {log}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--prefix", type=Path, default=Path.home() / "capri-solvers" / "openblas-casadi-dynamic")
    ap.add_argument("--jobs", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--targets", default=TARGETS)
    ap.add_argument("--clean", action="store_true")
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
    (prefix / "stamps").mkdir(exist_ok=True)
    log = prefix / "build.log"
    ob = src / "OpenBLAS"
    if not ob.exists():
        run(["git", "clone", "--depth", "1", "-b", OPENBLAS[1], OPENBLAS[0], "OpenBLAS"], src, log)
    opts = ["DYNAMIC_ARCH=1", f"DYNAMIC_LIST={' '.join(a.targets.split(','))}", "USE_THREAD=1", "USE_OPENMP=0",
            "NUM_THREADS=16", "NO_AFFINITY=1", "NO_LAPACKE=1", "NO_STATIC=1", f"LIBSONAMEBASE={LIBSONAMEBASE}"]
    if not (prefix / "stamps" / "openblas").exists():
        run(["make", f"-j{a.jobs}", *opts, "libs", "netlib", "shared"], ob, log)
        run(["make", *opts, f"PREFIX={prefix}", "install"], ob, log)
        (prefix / "stamps" / "openblas").write_text("done\n")
    so = prefix / "lib" / SONAME
    if not so.exists():
        sys.exit(f"{so} was not built")
    dyn = subprocess.run(["readelf", "-d", so], capture_output=True, text=True).stdout
    if f"[{SONAME}]" not in dyn:
        sys.exit(f"{so}: soname is not {SONAME}")
    lib = ctypes.CDLL(str(so))
    lib.openblas_get_config.restype = ctypes.c_char_p
    lib.openblas_get_corename.restype = ctypes.c_char_p
    print(f"built {so}: {lib.openblas_get_config().decode()}; this CPU: {lib.openblas_get_corename().decode()}")
    print(f"use: LD_PRELOAD={so} (OPENBLAS_CORETYPE=CORE2 for CasADi's kernels)")


if __name__ == "__main__":
    main()
