"""The simulation year as a parameter of the run (CAPRI's %SIMY%, the setting projection.sim_year; KB
plans/year2040/YEAR_2040_PLAN_2026-12-03.md step Y1): the inputs of the year by their names "_<SIMY>"
(capri_mod.data.inputs.sim_name), the list of them a projection needs (capri_mod/data/sim_year_inputs.py) and its
check, the projection to the run's year only."""
import re
import subprocess
from pathlib import Path

import pytest

from capri_mod.data.inputs import at_sim_year, sim_name, sim_year, year_dir
from capri_mod.data.sim_year_inputs import (BUILDER_ONLY, SIM_YEAR_INPUTS, TRAJECTORY_INPUTS, check_sim_year_inputs,
                                            missing_sim_year_inputs)
from capri_mod.settings import override
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
DATA = DATA_DIR

#: "{SIMY}" names in the code that are not files of the year: data keys, columns, folder and trajectory names
NOT_FILES = {"{SIMY}", "_{SIMY}", "catc_share_{SIMY}", "catc_cost_eur_ha_{SIMY}", "capri_ref_{SIMY}", "pmp_capri_{SIMY}", "land_market_{SIMY}",
             "land_market_{SIMY}_recipe",
             "scenarios/capri_ref_{SIMY}"}


def test_the_names_take_the_runs_year():
    assert sim_year() == 2030                                     # the default
    assert sim_name("input_coefs_{SIMY}.csv") == "input_coefs_2030.csv"
    assert sim_name("pmp_capri_{SIMY}_mix.csv", 2040) == "pmp_capri_2040_mix.csv"
    with override({"projection.sim_year": 2040}):
        assert sim_year() == 2040 and sim_name("luc_{SIMY}.csv") == "luc_2040.csv"
        assert at_sim_year(2040) and not at_sim_year(2030) and not at_sim_year(None)
        # the resolver puts a file of the year in the baseline's folder of that year (<BAS><SIM>)
        from capri_mod.data.loaders import resolve_data_file
        p = resolve_data_file(DATA, "input_coefs_2040.csv")
        assert p == DATA / "baselines" / "capri_greendeal_ref" / "1740" / "supply" / "input_coefs_2040.csv"
        assert resolve_data_file(DATA, "capri_baseline_surplus_2040.csv") == \
            DATA / "scenarios" / "capri_ref_2040" / "capri_baseline_surplus_2040.csv"


def test_every_input_of_the_year_is_there_at_2030_and_listed():
    """The list holds every file of the 2030 folder (but the builders' own) and every "{SIMY}" file name the model's
    code reads; each is there at 2030."""
    assert missing_sim_year_inputs(2030) == []
    yd = year_dir(DATA, 2030)
    have = {str(p.relative_to(yd)).replace("_2030", "_{SIMY}") for p in yd.rglob("*") if p.is_file()}
    assert have == set(SIM_YEAR_INPUTS) | set(BUILDER_ONLY), sorted(have ^ (set(SIM_YEAR_INPUTS) | set(BUILDER_ONLY)))
    code = subprocess.run(["git", "grep", "-h", "-o", "-E", r"[\"'][A-Za-z_./-]*\{SIMY\}[A-Za-z_./-]*[\"']", "--",
                           "capri_mod", ":!capri_mod/tests"], capture_output=True, text=True, cwd=ROOT).stdout
    names = {n[1:-1] for n in code.split()}
    listed = {f.split("/")[-1] for f in SIM_YEAR_INPUTS + TRAJECTORY_INPUTS + BUILDER_ONLY}
    unlisted = sorted(n for n in names - NOT_FILES if n.split("/")[-1] not in listed)
    assert not unlisted, unlisted
    assert len(names) > 80                                          # the scan finds the code's names


def test_a_year_without_its_inputs_stops_naming_them(tmp_path):
    miss = missing_sim_year_inputs(2040, root=tmp_path)
    assert len(miss) == len(SIM_YEAR_INPUTS) + len(TRAJECTORY_INPUTS)
    assert tmp_path / "baselines" / "capri_greendeal_ref" / "1740" / "supply" / "input_coefs_2040.csv" in miss
    with pytest.raises(FileNotFoundError, match=r"simulation year 2040: 184 of its inputs are missing"):
        check_sim_year_inputs(2040, root=tmp_path)
    check_sim_year_inputs(2030)                                     # the repository's 2030 inputs: nothing missing


def test_no_base_folder_file_holds_capri_s_2030_run(tmp_path, monkeypatch):
    """KNOWN_ISSUES K253: no file of the base folder holds CAPRI's 2030 run without its year since 5 December 2026 (the
    last five, the options of DEP-8, moved to the years' folders); the check of a projection to another year stays for
    a file that would come back: it names it (none at 2030)."""
    import capri_mod.data.sim_year_inputs as M
    assert M.BASE_FOLDER_OF_THE_YEAR == ()
    assert M.base_folder_of_another_year(2040) == []
    for f in ("biochar_option", "buffer_strip_options", "landscape_buffer_maxshare", "landscape_options",
              "rotgraz_option"):
        assert not (DATA / "2017" / "abatement" / "mitigation" / f"{f}.csv").exists(), f
        assert f"abatement/mitigation/{f}_{{SIMY}}.csv" in M.SIM_YEAR_INPUTS, f
        assert f"abatement/mitigation/{f}_{{SIMY}}.csv" in M.BASE_RUN_INPUTS, f
    monkeypatch.setattr(M, "BASE_FOLDER_OF_THE_YEAR", ("abatement/mitigation/an_option.csv",))
    assert M.base_folder_of_another_year(M.BASE_FOLDER_YEAR) == []
    other = M.base_folder_of_another_year(2040)
    assert len(other) == 1 and str(other[0]).endswith("abatement/mitigation/an_option.csv")


def test_the_projection_goes_to_the_runs_year_only():
    """ProjectionModule.run: a year other than projection.sim_year (or the base year, the null trajectory's check)
    stops before any data are read; at another simulation year the missing inputs stop it, named."""
    from types import SimpleNamespace
    from capri_mod.projection.projection_module import ProjectionModule
    p = ProjectionModule.__new__(ProjectionModule)
    p.model = SimpleNamespace(data_dir=str(DATA), base_year="2017")
    p.trajectory = SimpleNamespace(name="capri_ref_2040", is_null=lambda: False, target_years=[2040])
    p.capri_prices_dir = None
    with pytest.raises(ValueError, match=r"projection to \[2040\]: the run's simulation year is 2030"):
        p.check_years([2040])
    p.check_years([2017])                                           # the base year: no inputs of another year
    p.check_years([2030])
    with override({"projection.sim_year": 2040}):
        with pytest.raises(FileNotFoundError, match=r"simulation year 2040: \d+ of its inputs are missing"):
            p.check_years([2040])


def test_the_code_names_no_2030_input():
    """No input of the year is named with a fixed 2030 in the model's code (comments and docstrings aside): the names
    go through sim_name. Left: CAPRI's own constants in the CAPTRD port (capri_mod/pipeline/captrd), the named CAPRI
    scenario greendeal_2030_scenario (its 2030 step), the builders' names in messages (KB plans/year2040, step Y2) and
    the year the base folder's files of CAPRI's 2030 run hold (KNOWN_ISSUES K253)."""
    import io
    import tokenize
    bad = []
    for p in sorted((ROOT / "capri_mod").rglob("*.py")):
        if "tests" in p.parts or "pipeline" in p.parts:
            continue
        src = p.read_text()
        toks = [t for t in tokenize.generate_tokens(io.StringIO(src).readline)
                if t.type not in (tokenize.NL, tokenize.COMMENT)]
        for i, t in enumerate(toks):
            if t.type not in (tokenize.STRING, tokenize.NUMBER, getattr(tokenize, "FSTRING_MIDDLE", -1)):
                continue
            if not re.search(r"(?<!\d)2030(?!\d)", t.string) or re.search(r"build_\w+_2030\.py", t.string):
                continue
            prev = toks[i - 1].type if i else tokenize.NEWLINE
            nxt = toks[i + 1].type if i + 1 < len(toks) else tokenize.NEWLINE
            if t.type == tokenize.STRING and prev in (tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT) \
                    and nxt == tokenize.NEWLINE:
                continue                                             # a docstring
            bad.append(f"{p.relative_to(ROOT)}:{t.start[0]}")
    # and the year the base folder's files of CAPRI's 2030 run hold (BASE_FOLDER_YEAR, KNOWN_ISSUES K253): a fact of
    # those files, not a name of an input
    # (its line found, not written: the input lists above it change length)
    yl = next(i for i, l in enumerate((ROOT / "capri_mod" / "data" / "sim_year_inputs.py").read_text().split("\n"), 1)
              if l.startswith("BASE_FOLDER_YEAR = 2030"))
    assert bad == [f"capri_mod/data/sim_year_inputs.py:{yl}", "capri_mod/policy/greendeal.py:184"], bad


def test_the_year_tables_cached_on_the_class_follow_the_year():
    """The environmental block's class-level caches of the year's tables (_GNB_TOT, _MIN30, _CROP_N, _P_APPL) are
    emptied when the run's simulation year changes (a process holding runs of two years)."""
    from capri_mod.environmental.nitrogen import _year_caches

    class C:
        _GNB_TOT = _MIN30 = _CROP_N = _P_APPL = None

    _year_caches(C)
    C._GNB_TOT, C._MIN30 = "2030 table", {"x": 1}
    _year_caches(C)
    assert C._GNB_TOT == "2030 table"                               # the same year: kept
    with override({"projection.sim_year": 2040}):
        _year_caches(C)
        assert C._GNB_TOT is None and C._MIN30 is None and C._CACHE_SIMY == 2040


def test_a_base_year_run_takes_the_base_years_own_inputs(tmp_path):
    """projection.sim_year = the base year marks a base-year run (CAPRI's ex-post mode, KNOWN_ISSUES K252): the year's
    names resolve in the base year's folder, the simulation year's branches are not taken (at_sim_year false: the
    model's own calibration of the base data), and its inputs are checked (BASE_RUN_INPUTS), naming what is missing."""
    from capri_mod.data.inputs import base_year_run
    from capri_mod.data.sim_year_inputs import BASE_RUN_INPUTS, missing_base_run_inputs
    assert not base_year_run()                                       # the default: 2030
    with override({"projection.sim_year": 2017}):
        assert base_year_run() and not at_sim_year(2017)
        from capri_mod.data.inputs import year_of_file
        assert sim_name("eu_ms_balance_{SIMY}.csv") == "eu_ms_balance_2017.csv"
        assert year_dir(DATA, year_of_file("eu_ms_balance_2017.csv", "2017") or "2017", "2017") == DATA / "2017"
    assert set(BASE_RUN_INPUTS) <= set(SIM_YEAR_INPUTS)               # each is an input of the year
    assert missing_base_run_inputs(DATA) == []                        # all 113 built (K252 (c), K253, K255; 5 December
    miss = missing_base_run_inputs(tmp_path)                          # 2026; K265's onfarm_share, 8 December 2026; the
    assert len(miss) == 113 and all("2017" in m for m in miss)        # switch's animal days; K275's crop_co2_coef, 9
                                                                      # December 2026): a folder without them names each
                                                                      # one, at the base year (111 files, 2 columns)
