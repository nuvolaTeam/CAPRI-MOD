"""market.ipopt_blas_threads: CasADi's OpenBLAS (the BLAS of its sequential MUMPS) at the setting's threads inside the
market's IPOPT solves, its threads before restored after (capri_mod/utils/ipopt_library.py casadi_blas_threads);
market.mkl_threads: MKL's threads inside the market's PARDISO solves likewise (mkl_threads)."""
import pytest

from capri_mod.settings import defaults
from capri_mod.utils import ipopt_library as il


def test_the_market_takes_its_blas_threads_and_gives_them_back():
    assert defaults().get("market.ipopt_blas_threads") == 0         # every core (the project lead, 4 December 2026)
    lib = il._casadi_openblas()
    if lib is None:
        pytest.skip("no CasADi OpenBLAS in this installation")
    before = int(lib.openblas_get_num_threads())
    with il.casadi_blas_threads(1):
        assert int(lib.openblas_get_num_threads()) == before          # 1: nothing changes
    with il.casadi_blas_threads(2):
        assert int(lib.openblas_get_num_threads()) == min(2, il.cores())
    with il.casadi_blas_threads(10 ** 4):
        assert int(lib.openblas_get_num_threads()) == il.cores()      # capped at the process's cores
    with il.casadi_blas_threads(0):
        assert int(lib.openblas_get_num_threads()) == (il.cores() if il.cores() > 1 else before)   # 0: every core
    assert int(lib.openblas_get_num_threads()) == before
    with pytest.raises(RuntimeError), il.casadi_blas_threads(3):
        raise RuntimeError("a failed solve")
    assert int(lib.openblas_get_num_threads()) == before              # restored on an error too
    with pytest.raises(ValueError), il.casadi_blas_threads(-1):
        pass


def test_worker_processes_and_threads_are_not_used_together(monkeypatch):
    """ipopt_library.check_no_mixed (the project lead, 2 December 2026: "no multiprocesses and multithreading
    together"): with more than one worker every thread count must be 1 (supply.nlp_omp_threads, the environment's
    OPENBLAS_NUM_THREADS, OMP_NUM_THREADS, MKL_NUM_THREADS, CasADi's OpenBLAS); one worker may take threads."""
    from capri_mod.settings import override
    for v in il._THREAD_ENV:
        monkeypatch.setenv(v, "1")
    il.check_no_mixed(2)                                              # every count 1
    with override({"supply.nlp_omp_threads": 2}):
        il.check_no_mixed(1)                                          # no workers: threads allowed
        with pytest.raises(RuntimeError, match="supply.nlp_omp_threads = 2"):
            il.check_no_mixed(2)
    monkeypatch.setenv("OPENBLAS_NUM_THREADS", "4")
    with pytest.raises(RuntimeError, match="OPENBLAS_NUM_THREADS=4"):
        il.check_no_mixed(3)
    monkeypatch.setenv("OPENBLAS_NUM_THREADS", "1")
    if il._casadi_openblas() is not None:
        with il.casadi_blas_threads(2), pytest.raises(RuntimeError, match="CasADi's OpenBLAS at 2 threads"):
            il.check_no_mixed(2)
    il.check_no_mixed(2)


def test_the_market_takes_mkls_threads_for_pardiso_and_gives_them_back(monkeypatch):
    """market.mkl_threads: MKL's threads (MKL_Set_Num_Threads_Local, the calling thread's) at the setting's count, capped
    at the cores, inside the block and the run's one thread after; the solve's result the same at 1 and n threads."""
    import ctypes
    import numpy as np
    import scipy.sparse as sp
    assert defaults().get("market.mkl_threads") == 0                # every core
    pypardiso = pytest.importorskip("pypardiso")
    from pypardiso.scipy_aliases import pypardiso_solver
    get = pypardiso_solver.libmkl.MKL_Get_Max_Threads
    get.restype = ctypes.c_int
    m = 20                                                            # a 3-D convection-diffusion operator, n = 8000
    eye = sp.eye(m)
    T = sp.diags([-1.2, 4.0, -0.8], [-1, 0, 1], shape=(m, m))
    A = (sp.kron(sp.kron(T, eye), eye) + sp.kron(sp.kron(eye, T), eye) + sp.kron(sp.kron(eye, eye), T)).tocsr()
    b = np.random.default_rng(0).standard_normal(A.shape[0])
    il._MKL = None
    with il.mkl_threads(1):
        x1 = pypardiso.spsolve(A, b)
    before = int(get())
    with il.mkl_threads(2):
        assert int(get()) == min(2, il.cores())
        x2 = pypardiso.spsolve(A, b)
    assert int(get()) == before                                       # given back
    with il.mkl_threads(10 ** 4):
        assert int(get()) == il.cores()                               # capped
    with il.mkl_threads(0):
        assert int(get()) == (il.cores() if il.cores() > 1 else before)   # 0: every core
    assert int(get()) == before
    np.testing.assert_allclose(x2, x1, rtol=1e-12, atol=0)
    with pytest.raises(ValueError), il.mkl_threads(-1):
        pass
