"""Another IPOPT library under CasADi's IPOPT interface (supply.nlp_ipopt_library), and its OpenMP threads
(supply.nlp_omp_threads). Not CAPRI's (CAPRI solves with CONOPT in GAMS); register BEYOND-11.

The use: IPOPT with SPRAL's OpenMP factorisation (tools/solvers/build_ipopt_spral_omp.py). CasADi's wheel builds SPRAL
without OpenMP (CasADi 3.8.1's CMakeLists.txt: --disable-openmp; no reason given there), so its IPOPT factorises on one
thread with SPRAL.

How the library is used. CasADi's interface plugin (libcasadi_nlpsol_ipopt.so) needs libipopt.so.3 and looks for it
next to itself (RPATH $ORIGIN). A library of the same soname already in the process is the one the dynamic linker uses,
so the library named here is loaded (RTLD_GLOBAL) before the process's first IPOPT solve, and CasADi's plugin is then
loaded against it. Once CasADi's own libipopt is in the process it is too late: that raises here. The library is
loaded in the process that starts the run, so the supply model's forked workers inherit it.

OpenMP inside the model's process structure (what makes a wheel's OpenMP awkward, measured or read here):

- SPRAL's factorisation fails without OpenMP cancellation (SSIDS flag -53, ssids.f90 l. 1448-1452), which the GNU
  OpenMP runtime reads from OMP_CANCELLATION when it is loaded: set here before the library is loaded, and checked
  after (an OpenMP runtime loaded earlier by another library would have read the environment already).
- OMP_PROC_BIND: SPRAL warns without it (flag 50, a warning, ssids.f90 l. 1454) but every worker process would bind its
  threads to the same first cores; left to the environment (not set here).
- fork: the supply model forks its workers (supply_module.SupplyModule._solve_regions). A process that has run an
  OpenMP parallel region with more than one thread leaves its children hung at their first parallel region (GNU
  libgomp; checked 31 October 2026 with a two-thread region before a fork: the children hung, with one thread they ran).
  So a process that forks solves with one thread, and the threads go to the workers: set_threads below, called with the
  worker count by SupplyModule (the starting process: supply.nlp_omp_threads only where it runs without workers).
- BLAS inside SPRAL: the build's OpenBLAS uses the same OpenMP runtime (USE_OPENMP=1), so BLAS called inside SPRAL's
  threads runs on the calling thread.
- other OpenMP runtimes and runtime libraries in the process (wheels vendor their own: CasADi's libgomp-870cb1d0 for
  its Uno plugin, libgfortran copies in numpy, scipy and CasADi; scikit-learn or PyTorch would bring theirs, an MKL
  numpy Intel's libiomp5, which also answers to GNU's GOMP_ entry points). The model's process has no OpenMP runtime
  today (checked 31 October 2026: numpy, scipy, pandas, pyarrow, CasADi with its IPOPT); this library brings the
  system's GNU libgomp.so.1 and libgfortran.so.5. Three guards:
  (1) the build hides the symbols of its static OpenBLAS, METIS 5 and SPRAL (--exclude-libs): nothing else binds to
      them (CasADi's MUMPS uses its own METIS 4 under the same METIS_ names);
  (2) the library is loaded RTLD_LOCAL: its symbols stay out of the process's global scope. Not RTLD_DEEPBIND (which
      CasADi uses for HSL libraries, its IPOPT patch to IpLibraryLoader.cpp): under it the GNU OpenMP runtime loaded
      with the library did not see the environment (omp_get_cancellation 0 with OMP_CANCELLATION=TRUE set before the
      process started; 1 without DEEPBIND; checked 1 November 2026). Its calls to GOMP_* and omp_* are bound to
      libgomp's versioned symbols (GOMP_4.0, OMP_4.0, ...); a runtime in the global scope (LD_PRELOAD, or a library
      loaded RTLD_GLOBAL) could still take them, which the check of cancellation below and (3) would show;
  (3) the other OpenMP runtimes in the process are reported (other_openmp_runtimes): each has its own threads, which
      set_threads does not control, and the fork rule above holds for them too.
"""
from __future__ import annotations

import contextlib
import ctypes
import os
import re
import warnings
from pathlib import Path
from typing import Optional

_LOADED: Optional[str] = None
_GOMP = None
_OWN_GOMP: Optional[str] = None
_THREADS = 1
_THREADED_PARENT = False


#: the file names of OpenMP runtimes (GNU, LLVM, Intel; a wheel's vendored copy carries a hash: libgomp-870cb1d0.so)
_OMP_RUNTIMES = re.compile(r"^lib(gomp|omp|iomp5|iomp|kmp)([-.].*)?\.so")


def _mapped(maps: Optional[str] = None) -> list:
    """The files mapped into this process (Linux: /proc/self/maps; elsewhere nothing is known)."""
    try:
        if maps is None:
            with open("/proc/self/maps", encoding="utf-8", errors="replace") as fh:
                maps = fh.read()
    except OSError:
        return []
    return sorted({ln.split()[-1] for ln in maps.splitlines() if "/" in ln and len(ln.split()) >= 6})


def _ipopt_in_process() -> list:
    """The libipopt files mapped into this process."""
    return [f for f in _mapped() if os.path.basename(f).startswith("libipopt.so")]


def other_openmp_runtimes(maps: Optional[str] = None, own: Optional[str] = None) -> list:
    """The OpenMP runtimes in the process other than the library's own (own: its libgomp's path)."""
    own_ = os.path.realpath(own) if own else (os.path.realpath(_OWN_GOMP) if _OWN_GOMP else None)
    return [f for f in _mapped(maps) if _OMP_RUNTIMES.match(os.path.basename(f))
            and os.path.realpath(f) != own_]


def resolve(path: str) -> Path:
    """The library's path: absolute, or relative to the repository root (where pyproject.toml is)."""
    p = Path(path).expanduser()
    if not p.is_absolute():
        root = next((q for q in Path(__file__).resolve().parents if (q / "pyproject.toml").exists()), Path.cwd())
        p = root / p
    return p.resolve()


def ensure_loaded(path: str) -> None:
    """Load the IPOPT library at path (once per process) before CasADi's IPOPT interface is loaded."""
    global _LOADED, _GOMP, _OWN_GOMP
    p = str(resolve(path))
    if _LOADED == p:
        return
    if _LOADED is not None:
        raise RuntimeError(f"supply.nlp_ipopt_library: {_LOADED} is loaded in this process; {p} cannot replace it")
    if not os.path.isfile(p):
        raise FileNotFoundError(f"supply.nlp_ipopt_library = {path!r}: no file {p} "
                                f"(tools/solvers/build_ipopt_spral_omp.py builds it)")
    present = [f for f in _ipopt_in_process() if os.path.realpath(f) != os.path.realpath(p)]
    if present:
        raise RuntimeError(f"supply.nlp_ipopt_library = {path!r}: another IPOPT is already loaded in this process "
                           f"({', '.join(present)}); the setting has to be in force before the first IPOPT solve")
    os.environ.setdefault("OMP_CANCELLATION", "TRUE")
    before = set(_mapped())
    ctypes.CDLL(p, mode=ctypes.RTLD_LOCAL)
    _LOADED = p
    # its OpenMP runtime: the GNU libgomp.so.1 mapped with it (or found already in the process under that name)
    gomp = [f for f in _mapped() if os.path.basename(f).startswith("libgomp.so")]
    new = [f for f in gomp if f not in before]
    _OWN_GOMP = (new or gomp or [None])[0]
    _GOMP = ctypes.CDLL(_OWN_GOMP) if _OWN_GOMP else None       # None: an IPOPT without OpenMP
    others = other_openmp_runtimes()
    if others:
        warnings.warn("supply.nlp_ipopt_library: other OpenMP runtimes in this process (" + ", ".join(others) +
                      "): they keep their own threads, which supply.nlp_omp_threads does not set, and a process that "
                      "ran their parallel regions on several threads would hang its forked workers likewise",
                      RuntimeWarning, stacklevel=2)
    if _GOMP is not None:
        if not _GOMP.omp_get_cancellation():
            raise RuntimeError("OpenMP cancellation is off in this process (OMP_CANCELLATION="
                               f"{os.environ.get('OMP_CANCELLATION')!r}, or an OpenMP runtime loaded before the "
                               "IPOPT library read it): SPRAL's factorisation needs it (OMP_CANCELLATION=TRUE)")
        _GOMP.omp_set_num_threads(1)


def loaded() -> Optional[str]:
    return _LOADED


_BUILTIN = False


def prepare_builtin() -> None:
    """SPRAL with CasADi's own IPOPT (supply.nlp_ipopt_library = ""). PyPI's CasADi has no OpenMP there; a CasADi
    built with it (tools/solvers/build_casadi_spral_omp_wheel.py) carries its own libgomp (renamed, next to its
    libipopt), which reads its environment when CasADi's IPOPT plugin is loaded: OMP_CANCELLATION=TRUE and, so that a
    process that will fork starts on one thread, OMP_NUM_THREADS=1 are set here first (unless the environment has
    them); the threads are then set per process as with a library of its own (_attach_builtin)."""
    global _BUILTIN
    if _LOADED is None and not _BUILTIN:
        os.environ.setdefault("OMP_CANCELLATION", "TRUE")
        os.environ.setdefault("OMP_NUM_THREADS", "1")
        _BUILTIN = True


def _attach_builtin() -> None:
    """Once CasADi's IPOPT is in the process: its OpenMP runtime, a libgomp mapped from libipopt's folder (none with
    PyPI's CasADi: nothing to do)."""
    global _GOMP, _OWN_GOMP
    if _GOMP is not None or _LOADED is not None or not _BUILTIN:
        return
    ip = _ipopt_in_process()
    if not ip:
        return
    folder = os.path.dirname(os.path.realpath(ip[0]))
    gomp = [f for f in _mapped() if os.path.basename(f).startswith("libgomp")
            and os.path.dirname(os.path.realpath(f)) == folder]
    if not gomp:
        return
    _OWN_GOMP = gomp[0]
    _GOMP = ctypes.CDLL(_OWN_GOMP)
    if not _GOMP.omp_get_cancellation():
        raise RuntimeError(f"CasADi's IPOPT has OpenMP ({_OWN_GOMP}) but cancellation is off (OMP_CANCELLATION="
                           f"{os.environ.get('OMP_CANCELLATION')!r} when it was loaded): SPRAL's factorisation needs it")
    others = other_openmp_runtimes()
    if others:
        warnings.warn("CasADi's IPOPT with OpenMP: other OpenMP runtimes in this process (" + ", ".join(others) +
                      "): they keep their own threads, which supply.nlp_omp_threads does not set",
                      RuntimeWarning, stacklevel=2)
    _GOMP.omp_set_num_threads(_THREADS)


def active() -> bool:
    """A library of its own loaded, or SPRAL with CasADi's own IPOPT prepared."""
    return _LOADED is not None or _BUILTIN


def set_threads(n: int) -> None:
    """This process's OpenMP threads for the linear solver (one where no OpenMP runtime is loaded: nothing to do)."""
    global _THREADS
    _THREADS = max(1, int(n))
    _attach_builtin()
    if _GOMP is not None:
        _GOMP.omp_set_num_threads(_THREADS)


def threads() -> int:
    return _THREADS


def for_parent(workers: int, configured: int) -> None:
    """The starting process before a regional pass with `workers` workers: one thread where it forks (now or in a
    later pass: `configured` is the worker setting), else supply.nlp_omp_threads. A process that has used more than
    one thread may not fork: raises (the hang it would cause is silent)."""
    global _THREADED_PARENT
    _attach_builtin()
    if _GOMP is None:
        return
    if workers > 1:
        if _THREADED_PARENT:
            raise RuntimeError("the process has run OpenMP with more than one thread and would now fork workers, "
                               "whose OpenMP would hang (GNU libgomp): run.n_workers / CAPRI_WORKERS = 1 or "
                               "supply.nlp_omp_threads = 1")
        set_threads(1)
        return
    from capri_mod.settings import current as _settings
    n = int(_settings().get("supply.nlp_omp_threads"))
    if configured > 1 or n <= 1:
        set_threads(1)
    else:
        set_threads(n)
        _THREADED_PARENT = True


def configured_workers() -> int:
    """The run's worker processes as configured (run.n_workers; 0: the machine's cores), as the regional pass counts
    them before capping by its regions (regional_supply/region_loop.py workers)."""
    from capri_mod.settings import current as _settings
    n = int(_settings().get("run.n_workers") or 0)
    if n == 0:
        try:
            n = len(os.sched_getaffinity(0))
        except AttributeError:
            n = os.cpu_count() or 1
    return max(1, n)


#: the environment's thread counts of the BLAS and OpenMP libraries (capri_mod/__init__.py sets each to 1 by default)
_THREAD_ENV = ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS")


def check_no_mixed(workers: int) -> None:
    """Worker processes and threads are not used together (the project lead, 2 December 2026: "no multiprocesses and
    multithreading together"): with more than one worker process (run.n_workers, the run's configured count) every
    process runs on one thread, so supply.nlp_omp_threads, the environment's OPENBLAS_NUM_THREADS, OMP_NUM_THREADS and
    MKL_NUM_THREADS and CasADi's OpenBLAS must be at 1; raises otherwise. Threads are for a run without workers
    (run.n_workers = 1) and for the market's solves, which run when no worker is alive (market.ipopt_blas_threads)."""
    if int(workers) <= 1:
        return
    from capri_mod.settings import current as _settings
    bad = []
    n = int(_settings().get("supply.nlp_omp_threads"))
    if n > 1:
        bad.append(f"supply.nlp_omp_threads = {n}")
    for v in _THREAD_ENV:
        s = os.environ.get(v, "1").strip() or "1"
        try:
            k = int(s)
        except ValueError:
            k = 2                          # a list or another form: not one thread
        if k != 1:
            bad.append(f"{v}={s}")
    lib = _casadi_openblas()
    if lib is not None and int(lib.openblas_get_num_threads()) > 1:
        bad.append(f"CasADi's OpenBLAS at {int(lib.openblas_get_num_threads())} threads")
    if bad:
        raise RuntimeError(f"{int(workers)} worker processes with threads ({', '.join(bad)}): worker processes and "
                           "threads are not used together; for threads run.n_workers = 1, for the market's solves "
                           "market.ipopt_blas_threads")


def for_market() -> None:
    """The starting process before a market IPOPT solve (market_chain): the threads by for_parent's rule, the run's
    configured workers deciding whether the process will fork (one thread if it will, else supply.nlp_omp_threads).
    Without it a process whose market solve loads the library (a market-only tool, or a run's first loop before its
    second regional pass) solved on one thread (found 1 December 2026: the market battery's "spral-2" at 100% CPU)."""
    for_parent(1, configured_workers())


_CASADI_BLAS = None          # CasADi's OpenBLAS (ctypes), False where the wheel has none


def _casadi_openblas():
    """CasADi's OpenBLAS (its wheel's libcasadi-tp-openblas.so.0, the BLAS of its sequential MUMPS: 0.3.24, pthreads,
    MAX_THREADS=16, the CORE2 kernels), or None where it is not found or lacks the thread calls."""
    global _CASADI_BLAS
    if _CASADI_BLAS is None:
        lib = None
        try:
            import casadi
            p = Path(casadi.__file__).resolve().parent / "libcasadi-tp-openblas.so.0"
            if p.exists():
                lib = ctypes.CDLL(str(p))
                if not all(hasattr(lib, s) for s in ("openblas_set_num_threads", "openblas_get_num_threads")):
                    lib = None
        except (ImportError, OSError):
            lib = None
        _CASADI_BLAS = lib if lib is not None else False
    return _CASADI_BLAS or None


@contextlib.contextmanager
def casadi_blas_threads(n: int):
    """CasADi's OpenBLAS at n threads (0: every core of the process; else capped at them) inside the block
    (market.ipopt_blas_threads: the market's IPOPT solves with
    CasADi's MUMPS, whose only threads are its BLAS's), its threads before restored after. The process runs its
    regional passes' workers with one BLAS thread each (OPENBLAS_NUM_THREADS=1); the market solves in the starting
    process with no workers alive, so the threads are free then. OpenBLAS's pthreads pool shuts down at a fork
    (its pthread_atfork handler), and the count is back at its value before the next pass forks. n = 1, or no CasADi
    OpenBLAS in the process: nothing changes. Not for an IPOPT library of its own (supply.nlp_ipopt_library: its
    BLAS is inside it, its threads supply.nlp_omp_threads, for_market)."""
    n = _threads_of("market.ipopt_blas_threads", n)
    lib = _casadi_openblas() if n > 1 else None
    if lib is None:
        yield
        return
    prev = int(lib.openblas_get_num_threads())
    lib.openblas_set_num_threads(n)
    try:
        yield
    finally:
        lib.openblas_set_num_threads(prev)


def cores() -> int:
    """The cores this process may run on (its CPU affinity; os.cpu_count where the platform has none): the cap of the
    market's thread settings (market.ipopt_blas_threads, market.mkl_threads)."""
    try:
        return max(1, len(os.sched_getaffinity(0)))
    except (AttributeError, OSError):
        return max(1, int(os.cpu_count() or 1))


def _threads_of(name: str, n) -> int:
    """A market thread setting's count: 0 = every core of the process (the default since 4 December 2026, the project
    lead: "all the cores"), else n capped at the cores; below 0 an error."""
    n = int(n)
    if n < 0:
        raise ValueError(f"{name}: {n} (0 for every core, or a count of at least 1)")
    return cores() if n == 0 else min(n, cores())


_MKL = None                  # MKL's thread setters in the process (ctypes), loaded lazily; [] where none is mapped


def _mkl_setters() -> list:
    """MKL's C service function MKL_Set_Num_Threads_Local of each MKL interface mapped in the process: pypardiso's
    libmkl_rt (market.newton_linear_solver "pardiso") and the LP64 interface an IPOPT built against MKL links
    (libmkl_intel_lp64, supply.nlp_ipopt_library with the linear solver "pardisomkl",
    tools/solvers/build_ipopt_pardiso_mkl.py). None is loaded here; the list is kept once one is found. The lower-case
    mkl_set_num_threads_local these libraries also export is the Fortran interface (its argument by reference)."""
    global _MKL
    if _MKL:
        return _MKL
    out = []
    for f in _mapped():
        b = os.path.basename(f)
        if not (b.startswith("libmkl_rt.so") or b.startswith("libmkl_intel_lp64.so")):
            continue
        try:
            fn = ctypes.CDLL(f).MKL_Set_Num_Threads_Local
        except (OSError, AttributeError):
            continue
        fn.restype, fn.argtypes = ctypes.c_int, [ctypes.c_int]
        out.append(fn)
    _MKL = out
    return out


@contextlib.contextmanager
def mkl_threads(n: int):
    """MKL's threads at n (0: every core of the process; else capped at them) for the calling thread inside the block, its setting before
    restored after (market.mkl_threads: the market's PARDISO solves, the chain's Newton through pypardiso and IPOPT's
    "pardisomkl"). The run starts with MKL_NUM_THREADS=1 so that the regional workers run one thread each
    (capri_mod/__init__.py THREAD_LIMITS); MKL ranks its own setting above OpenMP's, so supply.nlp_omp_threads does not
    reach it. The market solves in the starting process with no worker alive (the rule of 2 December 2026: worker
    processes and threads are not used together), and MKL_Set_Num_Threads_Local acts on the calling thread only:
    the count is back at the run's before the next pass forks. n = 1, or no MKL in the process: nothing changes. Call
    it after the library is loaded (pypardiso imported, the IPOPT library loaded)."""
    n = _threads_of("market.mkl_threads", n)
    setters = _mkl_setters() if n > 1 else []
    prev = [fn(n) for fn in setters]
    try:
        yield
    finally:
        for fn, p in reversed(list(zip(setters, prev))):    # in reverse: two interfaces may share MKL's state
            fn(p)


def for_worker() -> None:
    """A forked worker process: supply.nlp_omp_threads."""
    _attach_builtin()
    if _GOMP is None:
        return
    from capri_mod.settings import current as _settings
    set_threads(int(_settings().get("supply.nlp_omp_threads")))
