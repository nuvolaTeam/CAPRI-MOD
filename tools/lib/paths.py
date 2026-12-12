"""Locations for the tools: the repository root and any tool by name, wherever it sits under tools/.

    tools/build   builders of the model's data files (capri_data/)
    tools/run     model runs
    tools/check   comparisons and diagnostics
    tools/gams    GAMS export scripts to run in a CAPRI installation
    tools/solvers builds of solver libraries outside the repository (IPOPT with SPRAL in OpenMP)
    tools/lib     modules shared by the tools (_model_regions, _capri_costsavings, this one)

ROOT is found by looking upward for pyproject.toml, so a tool keeps working if it moves between these folders.

CAPRI's own material that the builders read is not in the repository (its size and its licence): it goes in the folder
capri_sources/ at the repository root (not committed), or in the folder the environment variable CAPRI_SOURCES names.
Every location is relative to that folder, never to a particular machine; docs/EXTERNAL_SOURCES.md lists each file,
what it is and where it comes from. CAPRI's files converted for the parity tests are in capri_sources/reference/ (REFERENCE).
"""
from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").exists())
TOOLS = ROOT / "tools"
FOLDERS = ("lib", "build", "run", "check", "gams", "solvers")

#: the model's data: the base years' folders and the baselines' (docs/dev/DATA_LAYOUT.md step (d), 11 November 2026),
#: the package's one data root (capri_mod/paths.py: the repository's capri_data, or $CAPRI_DATA_DIR)
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR as DATA  # noqa: E402
#: the base year whose folder the builders write (the 2017 data of CAPREG and COCO)
BASE_YEAR = "2017"
#: the simulation years whose CAPRI Green Deal reference material the raw set holds (CAPRI's %SIMY%)
SIMULATION_YEARS = ("2030", "2040", "2050")


def capri_year_code(year) -> str:
    """CAPRI's %BAS%%SIMY% in its file names, the base year's last two digits and the simulation year's: "1730" for
    2030, "1740" for 2040 (res_2_1730greendeal_refdefaulta, elas_2_1740defaulta); sim_ini and pmppar prefix a "2"
    (sim_ini_21730, pmppar_21740<CC>)."""
    return BASE_YEAR[-2:] + str(year)[-2:]


def baseline_data(year) -> Path:
    """The folder of a simulation year's baseline data: baselines/capri_ref/<BAS><SIMY> (1730 for 2030)."""
    return DATA / "baselines" / "capri_ref" / capri_year_code(year)


#: the builders' baseline: CAPRI's 2030 reference baseline projected from 2017 (run.baseline = "capri_ref"; the reference
#: run of CAPRI's Green Deal scenario set, res_2_1730greendeal_refdefaulta; the folder capri_greendeal_ref until
#: 12 December 2026)
BASELINE_DATA = baseline_data("2030")


def data_year(year) -> Path:
    """The folder of a year's data the builders write: the base year's own (DATA/<year>), a simulation year's baseline
    folder (baseline_data) for the others (--year 2030, 2040, 2050)."""
    return DATA / BASE_YEAR if str(year) == BASE_YEAR else baseline_data(year)


#: CAPRI's material outside the repository (docs/EXTERNAL_SOURCES.md): capri_sources/ or $CAPRI_SOURCES
SOURCES = Path(os.environ["CAPRI_SOURCES"]).expanduser().resolve() if os.environ.get("CAPRI_SOURCES") \
    else ROOT / "capri_sources"
#: CAPRI's exports as delivered (result listings, market and elasticity exports, GAMS-dumped inputs)
EXPORTS = SOURCES / "exports"
#: CAPRI's 2030 Green Deal baseline (CAPMOD's reference run, greendeal\ref, which lands on CAPMOD's calibration point
#: sim_ini_21730): the point the model's 2030 baseline reproduces and the run CAPRI's Green Deal scenarios are
#: compared with. Every builder of the baseline's levels, yields and coefficients reads it (the project lead's decision of
#: 9 November 2026, docs/BASELINE_REPRODUCTION.md; until then the levels came from the scenario run
#: res_2_1730greendeal_refpol_endotech_all_inidefaulta.csv, CALIBRATION_REF below, which the N cascade checks still read)
BASELINE_REF = EXPORTS / "res_2_1730greendeal_refdefaulta.zip"


def reference_dataout(year):
    """CAPRI's Green Deal reference of a simulation year as the dataOut listing the builders read: for 2030 the export
    as delivered (BASELINE_REF), for 2040 and 2050 the raw set's res_2_17<YY>greendeal_refdefaulta listed as that export
    is (tools/lib/raw_set.py ExportListing; no export of those years was delivered)."""
    if str(year) == "2030":
        return BASELINE_REF
    from raw_set import ExportListing
    return ExportListing(f"res_2_{capri_year_code(year)}greendeal_refdefaulta_dataOut.txt")


#: CAPRI's 2030 Green Deal scenario run refpol_endotech_all_ini (the reference policy with the endogenous mitigation
#: technologies at their initial shares; CAPRI writes its GHG abatement report to results/permits): a scenario from the
#: same calibrated point, not CAPRI's calibration (that is sim_ini_21730, whose 2030 levels the baseline above
#: reproduces; checked 11 November 2026 on 74 member-state levels). Read where the baseline reports nothing for a
#: coefficient CAPRI has (catch crops' input cost in regions without catch crops at the baseline,
#: tools/build/build_cover_crops.py). The name CALIBRATION_REF is historical
CALIBRATION_REF = EXPORTS / "res_2_1730greendeal_refpol_endotech_all_inidefaulta.csv"
#: CAPRI's files converted for the parity tests (tools/build/build_*_reference.py; not committed): capri_sources/
#: reference, or $CAPRI_REFERENCE (capri_reference/ at the repository root until 4 November 2026)
REFERENCE = Path(os.environ["CAPRI_REFERENCE"]).expanduser().resolve() if os.environ.get("CAPRI_REFERENCE") \
    else SOURCES / "reference"

#: the folders under SOURCES and what each holds (the CAPRI archive or export it is unpacked from)
LAYOUT = {
    "exports": "CAPRI's exports as delivered, one file each (res_2_1730*.csv/.zip, markmarket_*.txt, elas_*.csv, "
               "data_market_*.csv, fao_agg_17_*.txt, LitRev*.csv, ...)",
    "gams": "CAPRI's GAMS source tree (gams.zip)",
    "gui": "files of CAPRI's GUI folder: the GUI definition capri_gui_definition.xml and the batch file "
           "batchfiles/greendeal_scen2.txt (GUI.zip)",
    "capreg": "CAPREG's 2017 results res_17<MS>.txt, gdxdump listings (res_17zip.zip)",
    "capri_export": "CAPREG's DATA2 per country, DATA2_<CC>.txt (capri_export_zip.zip)",
    "pmp2030": "CAPRI's 2030 PMP terms pmppar_21730<CC>defaulta.txt and estnlp_results_*.txt "
               "(tools/gams/export_pmp_2030.gms)",
    "feed_export": "CAPRI's feed PMP terms pmppar_17<CC>_feedpmp.csv (feed_export.zip)",
    "land_export": "CAPRI's land-market terms pmppar_17<CC>_*.csv (land_export.zip)",
    "supelas": "CAPRI's supply elasticities supply_elas_2_1720<CC>defaulta.txt "
               "(supply_elas_2_1720REMAINI_NGdefaulta.zip and the single files)",
    "estnlp": "CAPRI's estnlp estimates estnlp_*.txt (estnlp-gtap-trade.zip)",
    "fert": "gdxdump of p_CropNutNeedMultFact, multfact_1730.txt (tools/build/build_overfert_factors.py)",
    "costsavings": "CAPRI's cost savings costsavings_{ini,max}_21730_jul15.csv (costsavings_ini_21730_jul15.zip)",
    "dat": "CAPRI's dat folder as parquet (the project's mirror)",
    "reference": "CAPRI's files converted for the parity tests and two builders (tools/build/build_*_reference.py; "
                 "docs/EXTERNAL_SOURCES.md, \"The reference folder\")",
    "datam_mirror_2040": "the project lead's extracts of CAPRI's 2040 results from the JRC DataM dashboard MRL_TO_LOQ_2 "
                         "(tools/build/build_datam_mirror_2040_reference.py)",
    "gdxlib": "the GDX library libgdxcclib64.so (open source, README section 3), for the builders that read .gdx files",
}


def hint(path) -> str:
    """Where a file of CAPRI's material belongs and where it comes from ("" for any other file)."""
    p = Path(path)
    for loc, name in ((REFERENCE, "capri_sources/reference"), (SOURCES, "capri_sources")):
        try:
            rel = p.relative_to(loc)
        except ValueError:
            continue
        origin = LAYOUT.get(rel.parts[0], "") if loc == SOURCES and rel.parts else \
            "CAPRI's files converted for the parity tests (docs/EXTERNAL_SOURCES.md, \"The reference folder\")"
        return (f"{p} belongs to CAPRI's material, not in git: {name}/" + (f"{rel.parts[0]}/ holds {origin}" if origin
                else "") + ". See docs/EXTERNAL_SOURCES.md (capri_sources may be elsewhere: CAPRI_SOURCES).")
    return ""


def need(path, what: str = "") -> Path:
    """The path, or a FileNotFoundError that says where the file belongs and where it comes from."""
    p = Path(path)
    if p.exists():
        return p
    raise FileNotFoundError(f"{what + ': ' if what else ''}{p} not found. {hint(p)}".rstrip())


_excepthook = sys.excepthook


def _missing_source_hint(kind, exc, tb):
    """A tool that stops on a missing file of CAPRI's material also says where the file belongs and comes from."""
    _excepthook(kind, exc, tb)
    if issubclass(kind, FileNotFoundError) and getattr(exc, "filename", None) and hint(exc.filename):
        print(hint(exc.filename), file=sys.stderr)


sys.excepthook = _missing_source_hint


def tool_file(name: str) -> Path:
    """The file of a tool given its name (with or without .py)."""
    fn = name if name.endswith((".py", ".gms", ".sh")) else f"{name}.py"
    for d in FOLDERS:
        p = TOOLS / d / fn
        if p.exists():
            return p
    raise FileNotFoundError(f"no tool {fn} under {TOOLS} ({', '.join(FOLDERS)})")


def load_tool(name: str):
    """Import a tool as a module by name (the way several builders reuse each other's functions)."""
    p = tool_file(name)
    spec = importlib.util.spec_from_file_location(p.stem, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def add_tool_folders_to_path() -> None:
    for d in reversed(FOLDERS):
        s = str(TOOLS / d)
        if s not in sys.path:
            sys.path.insert(0, s)
