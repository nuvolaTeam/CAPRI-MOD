"""The data root is set in one place (capri_mod/paths.py), as CAPRI sets its data and results folders once: no module,
test or tool builds the path to capri_data from its own location in the repository."""
import re
from pathlib import Path

from capri_mod.paths import CAPRI_CODES_DIR, CODES_DIR, DATA_DIR, REPOSITORY_DIR, data_dir_of, data_file

#: a path joined by hand to the data folder: <something> / "capri_data" or <something> / "capri_data/..."
HAND_BUILT_JOIN = re.compile(r"/\s*f?[\"']capri_data(?:[\"']|/)")


def test_no_module_test_or_tool_builds_the_data_path_by_hand():
    allowed = {REPOSITORY_DIR / "capri_mod" / "paths.py", Path(__file__).resolve()}
    files = [p for folder in ("capri_mod", "tools", "capri_gradio") for p in (REPOSITORY_DIR / folder).rglob("*.py")]
    files.append(REPOSITORY_DIR / "dodo.py")
    found = []
    for path in files:
        if path.resolve() in allowed or not path.exists():
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if HAND_BUILT_JOIN.search(line) and not line.lstrip().startswith("#"):
                found.append(f"{path.relative_to(REPOSITORY_DIR)}:{number}")
    assert not found, "use capri_mod.paths (DATA_DIR, data_file, data_dir_of): " + ", ".join(found)


def test_the_data_root_and_its_folders():
    assert DATA_DIR.is_dir() and CODES_DIR.is_dir() and CAPRI_CODES_DIR.is_dir()
    assert data_file("codes", "regional_units.csv") == CODES_DIR / "regional_units.csv"
    assert data_dir_of(REPOSITORY_DIR) == DATA_DIR                              # this repository: the data root
    assert data_dir_of(Path("/tmp/a_copy")) == Path("/tmp/a_copy") / "capri_data"   # another copy: its own folder
