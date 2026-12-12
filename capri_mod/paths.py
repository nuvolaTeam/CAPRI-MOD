"""Where capri-mod's data are: one data root for the package, its tests and the tools.

CAPRI sets its data and results folders once, as global paths of its settings (the GUI's data and results
directories, %datDir% and %resDir% in the GAMS code), and every program reads from there. capri-mod does the same:
every module, test and tool takes the data folder from here instead of building it from its own location in the
repository, which broke silently when a file moved and ignored a run pointed at another data folder.

The data root is the repository's capri_data folder (next to this package), or the folder the environment variable
CAPRI_DATA_DIR names (for example a copy of the data mounted by the web app)."""
from __future__ import annotations

import os
from pathlib import Path

#: the package's folder (capri_mod) and the repository's root folder above it
PACKAGE_DIR = Path(__file__).resolve().parent
REPOSITORY_DIR = PACKAGE_DIR.parent

#: the data root: CAPRI_DATA_DIR where it is set, else the repository's capri_data
DATA_DIR = (Path(os.environ["CAPRI_DATA_DIR"]).expanduser().resolve() if os.environ.get("CAPRI_DATA_DIR")
            else REPOSITORY_DIR / "capri_data")

#: the code lists: capri-mod's own (codes/) and CAPRI's sets (codes/capri/)
CODES_DIR = DATA_DIR / "codes"
CAPRI_CODES_DIR = CODES_DIR / "capri"


def data_file(*parts: str) -> Path:
    """A file or folder under the data root, e.g. data_file("2017", "feed", "fedtrm_params.csv")."""
    return DATA_DIR.joinpath(*parts)


def data_dir_of(repository) -> Path:
    """The data folder of a repository: DATA_DIR for this one, <repository>/capri_data for another copy (the tests'
    copies of the repository, the clean checkouts of the builders' audit)."""
    repository = Path(repository).resolve()
    return DATA_DIR if repository == REPOSITORY_DIR else repository / "capri_data"

