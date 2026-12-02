"""market.ipopt_blas_threads: CasADi's OpenBLAS (the BLAS of its sequential MUMPS) at the setting's threads inside the
market's IPOPT solves, its threads before restored after (capri_mod/utils/ipopt_library.py casadi_blas_threads)."""
import pytest

from capri_mod.settings import defaults
from capri_mod.utils import ipopt_library as il


def test_the_market_takes_its_blas_threads_and_gives_them_back():
    assert defaults().get("market.ipopt_blas_threads") == 1
    lib = il._casadi_openblas()
    if lib is None:
        pytest.skip("no CasADi OpenBLAS in this installation")
    before = int(lib.openblas_get_num_threads())
    with il.casadi_blas_threads(1):
        assert int(lib.openblas_get_num_threads()) == before          # 1: nothing changes
    with il.casadi_blas_threads(2):
        assert int(lib.openblas_get_num_threads()) == 2
    assert int(lib.openblas_get_num_threads()) == before
    with pytest.raises(RuntimeError), il.casadi_blas_threads(3):
        raise RuntimeError("a failed solve")
    assert int(lib.openblas_get_num_threads()) == before              # restored on an error too
    with pytest.raises(ValueError), il.casadi_blas_threads(0):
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
