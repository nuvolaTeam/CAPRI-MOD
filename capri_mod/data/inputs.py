"""The run's data adapter: the code that reads the model's input files (the refactor's data adapters,
docs/dev/ARCHITECTURE_REFACTOR.md, layer "data adapters"; the market has its own, capri_mod/market/inputs.py).

Every input is located in the data directory and base year of the run:
    <data_dir>/<base_year>/<area>/<file>   area: supply, abatement, environment, feed, policy, market
    <data_dir>/baselines/<baseline>/<BAS><SIM>/<area>/<file>
                                           a file of another year (its name carries it, "_2030"): the run's baseline
                                           (run.baseline) projected to that year, CAPRI's Green Deal reference
                                           capri_data/baselines/capri_ref/1730 (year_dir;
                                           docs/dev/DATA_LAYOUT.md steps (b) and (d): capri_data/2030 from 10
                                           November 2026, under the base year's folder before)
    <data_dir>/codes/<file>                the codes and cross-vintage mappings (capri_data/shared until 10 November 2026)
    <data_dir>/sources/<sub>/<file>         CAPRI exports read as inputs
Before 30 October 2026 the supply, environment, fertiliser and water code read a fixed capri_data/2017 path next to
the package (and the PMP elasticity table a path relative to the working directory), so another data directory or
base year was ignored.

The run's inputs are set once (use: SupplyModule sets them from the model's data directory and base year); the tables
the code keeps at module or class level are cached on the inputs object (cached), so a run on another data directory
or base year reads its own files. capri_mod/supply/inputs.py is the supply package's name for it.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Callable, Optional

import pandas as pd

from capri_mod.tableio import read_input
from capri_mod.paths import DATA_DIR

REPO_DATA = DATA_DIR


def year_of_file(name: str, base_year: str) -> Optional[str]:
    """The year a file's name carries ("land_rents_2030.csv", "pmp_capri_2030_animals.csv": "2030") where it is not
    the base year; None otherwise. Such a file lives in <data_dir>/<year>/ (DATA_LAYOUT step (b)). A year range
    ("cap_greening_2013_2020.csv") names the period a base-year file covers, not a year folder: it is skipped."""
    import re
    m = re.search(r"_((?:19|20)\d\d)(?=[_.])", re.sub(r"(?:19|20)\d\d_(?:19|20)\d\d", "", name))
    return m.group(1) if m and m.group(1) != str(base_year) else None
AREAS = ("supply", "abatement", "environment", "feed", "policy", "market")


def default_baseline() -> str:
    """The settings' baseline (run.baseline): the folder under <data_dir>/baselines whose projection the run uses."""
    from capri_mod.settings import current as _settings
    return str(_settings().get("run.baseline"))


def year_dir(root, year, base_year=None, baseline=None) -> Path:
    """The folder of a year's inputs: the base year's own, <root>/<base_year>; another year's, the baseline's projection
    from the base year to it, <root>/baselines/<baseline>/<BAS><SIM> (baseline: run.baseline; <BAS><SIM>: the last
    two digits of the base year and of the year, as CAPRI names its results, %BAS%%SIM%: 1730). The data
    directory keeps only the base years; a baseline, CAPRI's or another, has its own folder (docs/dev/DATA_LAYOUT.md
    step (d), the project lead, 11 November 2026; capri_data/2030 until then)."""
    by = str(base_year) if base_year is not None else default_base_year()
    if str(year) == by:
        return Path(root) / by
    name = baseline or default_baseline()
    # the folder's earlier name, as runs saved before 12 December 2026 record it in their settings
    name = FORMER_BASELINE_NAMES.get(name, name)
    return Path(root) / "baselines" / name / f"{by[-2:]}{str(year)[-2:]}"


#: a baseline folder's former names -> its name (capri_greendeal_ref: CAPRI's reference baseline, renamed capri_ref on
#: 12 December 2026, the project lead: the baseline is not a Green Deal scenario)
FORMER_BASELINE_NAMES = {"capri_greendeal_ref": "capri_ref"}


def sim_year() -> int:
    """The run's simulation year, CAPRI's %SIMY% (the setting projection.sim_year): the year of the projected inputs the
    run reads, in <root>/baselines/<baseline>/<BAS><SIM> (year_dir) under names that carry the year ("_<SIMY>",
    sim_name). One per run, as CAPRI's CAPMOD run has one %SIMY% (ProjectionModule.run projects to it)."""
    from capri_mod.settings import current as _settings
    return int(_settings().get("projection.sim_year"))


def sim_name(template: str, year=None) -> str:
    """A projected input's name at the run's simulation year (or `year`): "{SIMY}" replaced by the year
    ("input_coefs_{SIMY}.csv" -> "input_coefs_2030.csv", "capri_ref_{SIMY}" -> "capri_ref_2030")."""
    return str(template).replace("{SIMY}", str(int(year) if year is not None else sim_year()))


def base_year_run() -> bool:
    """True where the run's simulation year is its base year (projection.sim_year = run.base_year): a run of the base
    year's data set on the base year's own inputs, CAPRI's ex-post mode (%SIMY% = %BASY%: the trend and the simulation
    year's columns are the base year's, capmod/load_base_data_and_trends.gms l. 653-656; the fertiliser block at "bas",
    capmod/load_fert_baseline.gms l. 140-141; the market's calibration point DATA_CAL at "BAS", arm/load_cal.gms
    l. 170-245). The inputs it reads under the year's names are listed in capri_mod/data/sim_year_inputs.py
    (BASE_RUN_INPUTS) and live in the base year's folder (year_dir). A run of the base year's data set at another
    simulation year takes that year's inputs in these blocks and says so in its log (KNOWN_ISSUES K252; the project
    lead's choice, 4 December 2026: design A of KB plans/year2040/K252C_BASE_YEAR_INPUTS_PLAN_2026-12-04.md)."""
    return sim_year() == int(default_base_year())


def at_sim_year(year) -> bool:
    """True where `year` (a data set's market year, capri_mod.data.inputs.market_year) is the run's simulation year:
    the data set is the projection's, and the inputs of the simulation year (CAPRI's calibration at %SIMY%) apply.
    False in a base-year run (base_year_run): its data set is the base year's and the model's own calibration of it
    applies (K252, design A)."""
    return year is not None and int(year) == sim_year() and not base_year_run()


def trajectories_dir(root, year, base_year=None, baseline=None) -> Path:
    """The baseline's projection tables from the base year to year (prices, premiums, rations, fodder: the projection
    layer's, capri_mod/projection), <year_dir>/trajectories."""
    return year_dir(root, year, base_year, baseline) / "trajectories"


class RunInputs:
    """Paths and readers of the model's inputs for one data directory and base year."""

    def __init__(self, data_dir: Optional[Path] = None, base_year: Optional[str] = None):
        self.root = Path(data_dir) if data_dir else REPO_DATA
        self.base_year = str(base_year) if base_year is not None else default_base_year()
        self.cache: dict = {}
        #: the year of CAPRI's data the run's data set is calibrated to (market_year), set by SupplyModule from its
        #: data; None: the base year. Read where a table has a version per calibration year that the code reads
        #: without the data set at hand (the young-animal coefficients, KNOWN_ISSUES K178)
        self.market_year: Optional[int] = None

    # -- locations -----------------------------------------------------------------------------------------------
    def path(self, name: str, where: str) -> Path:
        """Where: an area of the base year (AREAS, with a subfolder: "abatement/ammonia"; a file whose name carries another
        year in that year's folder, year_of_file), "codes",
        "scenarios/<folder>" (a scenario group's or reference's data) or "root" (the data
        directory itself). Not "sources/<sub>": the model reads no file under capri_data/sources (refused since
        3 November 2026; the builders read it)."""
        if where == "root":
            return self.root / name
        if where.startswith("sources/") or where == "sources":
            raise ValueError(f"{where!r}: the model reads no file under capri_data/sources (the builders' extracts of CAPRI's material, capri_data/sources/README.md); a builder writes what the model needs as an input (3 November 2026)")
        if where == "codes" or where.startswith("scenarios/"):
            return self.root / where / name
        if where.split("/")[0] in AREAS:
            return year_dir(self.root, year_of_file(name, self.base_year) or self.base_year, self.base_year) / where / name
        raise ValueError(f"unknown input location {where!r}")

    def exists(self, name: str, where: str) -> bool:
        return self.path(name, where).exists()

    # -- readers -------------------------------------------------------------------------------------------------
    def csv(self, name: str, where: str, required: bool = True, **read_kw) -> Optional[pd.DataFrame]:
        """The table as pandas reads it with read_kw; None for a missing input that is not required."""
        p = self.path(name, where)
        if not p.exists():
            if required:
                raise FileNotFoundError(f"input {p} is missing")
            return None
        return read_input(p, **read_kw)

    def json(self, name: str, where: str, required: bool = True) -> Any:
        p = self.path(name, where)
        if not p.exists():
            if required:
                raise FileNotFoundError(f"input {p} is missing")
            return None
        with open(p) as fh:
            return json.load(fh)

    def rows(self, name: str, where: str, required: bool = True) -> Optional[list]:
        """The rows of a CSV as dicts of strings (csv.DictReader), None for a missing input that is not required."""
        return self.rows_at(self.path(name, where), required)

    def rows_at(self, p: Path, required: bool = True) -> Optional[list]:
        """rows of a CSV at a path this object located (path, resolve)."""
        import csv
        p = Path(p)
        if not p.exists():
            if required:
                raise FileNotFoundError(f"input {p} is missing")
            return None
        with open(p, newline="") as fh:
            return list(csv.DictReader(fh))

    def resolve(self, name: str) -> Optional[Path]:
        """The location capri_mod.data.loaders.resolve_data_file gives a file of its catalogue (shared, the base year's
        category folder, or the data directory itself)."""
        from capri_mod.data.loaders import resolve_data_file
        return resolve_data_file(self.root, name, base_year=self.base_year)

    def need(self, path: Path) -> Path:
        """path, which must exist (a missing input stops the run, naming the file)."""
        if path is None or not Path(path).exists():
            raise FileNotFoundError(f"input {path} is missing")
        return Path(path)

    def read(self, path: Path, **read_kw) -> pd.DataFrame:
        """A table at a path this object located (path, resolve)."""
        return read_input(path, **read_kw)

    def parameters(self) -> dict:
        """The model's parameters, {(name, key): value}, from <data_dir>/codes/model_parameters.csv (capri_mod.params;
        read through the run's inputs, not from a path next to the package)."""
        def _load(s):
            import csv
            tab = {}
            with open(s.need(s.path("model_parameters.csv", "codes")), newline="") as f:
                for r in csv.DictReader(f):
                    k = (r["name"], r.get("key") or "")
                    if k in tab:
                        raise ValueError(f"model_parameters.csv: duplicate {k}")
                    tab[k] = float(r["value"])
            return tab
        return self.cached("model_parameters", _load)

    def cached(self, key: str, load: Callable[["RunInputs"], Any]) -> Any:
        """load(self), computed once per inputs object."""
        if key not in self.cache:
            self.cache[key] = load(self)
        return self.cache[key]


_CURRENT: Optional[RunInputs] = None


def default_base_year() -> str:
    """The settings' base year (run.base_year), the default of every reader without one (KNOWN_ISSUES K52f, 2 November
    2026: the base year is a parameter of the run, no reader fixes 2017)."""
    from capri_mod.settings import current as _settings
    return str(_settings().get("run.base_year"))


def base_year() -> str:
    """The run's base year (the current inputs')."""
    return current().base_year


#: money_deflator's values by (data root, base year, year): the file read once per run's inputs (5 ms a call; the
#: income's simulation-year coefficients called it per crop and solve, a quarter of a mini-EU run's time)
_DEFLATORS: dict = {}


def money_deflator(year, inputs: Optional["RunInputs"] = None) -> float:
    """CAPRI's money of `year` per unit of the model's (the base year's) money, at run time: the deflator of the
    baseline's capri_price_ratios_<year>.csv (trajectories_dir), the first EU member state's in the file's order, the
    number tools/lib/_money.deflator gives the builders (KNOWN_ISSUES K108, K174); 1 for the base year. The model's
    runs of another year work in base-year money: CAPRI's prices and premiums of that year over this number. A term
    the model takes from CAPRI's own money of the year at run time (the entitlement cut, K174) is divided by it."""
    inp = inputs if inputs is not None else current()
    if str(year) == str(inp.base_year):
        return 1.0
    key = (str(inp.root), str(inp.base_year), int(year))
    if key in _DEFLATORS:
        return _DEFLATORS[key]
    from capri_mod.data.definitions import is_eu
    p = trajectories_dir(inp.root, year, inp.base_year) / f"capri_price_ratios_{int(year)}.csv"
    d = [float(r["deflator"]) for r in inp.rows_at(p) if is_eu(r["ms"])]
    if not d:
        raise ValueError(f"{p.name}: no EU member state")
    if max(d) - min(d) > 1e-12 * max(d):
        raise ValueError(f"{p.name}: the deflator is not one value ({min(d)} to {max(d)})")
    _DEFLATORS[key] = d[0]
    return d[0]


def market_year(data) -> int:
    """The year of CAPRI's market data a data set is calibrated to: data["market_year"] (the projection layer sets it),
    else the data's base year, else the run's."""
    d = data if isinstance(data, dict) else {}
    return int(d.get("market_year") or d.get("base_year") or base_year())


def check_base_year(data_dir, base_year) -> None:
    """Stop where the data directory has no folder for the base year, naming the years it has (a missing file in it
    stops the run where it is read, naming the file)."""
    root = Path(data_dir) if data_dir else REPO_DATA
    if not (root / str(base_year)).is_dir():
        have = sorted(p.name for p in root.iterdir() if p.is_dir() and p.name.isdigit()) if root.is_dir() else []
        raise FileNotFoundError(f"base year {base_year}: no data folder {root / str(base_year)} "
                                f"(base years with data in {root}: {', '.join(have) or 'none'})")


def use(inputs: RunInputs) -> RunInputs:
    """Make inputs the run's inputs (SupplyModule sets it when built)."""
    global _CURRENT
    _CURRENT = inputs
    return inputs


def current() -> RunInputs:
    """The run's inputs; the repository's data and base year 2017 when no SupplyModule has set them."""
    global _CURRENT
    if _CURRENT is None:
        _CURRENT = RunInputs()
    return _CURRENT
