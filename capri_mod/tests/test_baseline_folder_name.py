"""The baseline folder's former name (capri_greendeal_ref, renamed capri_ref on 12 December 2026): runs saved before
then name it in their settings and manifests; both resolve to the current folder."""
from pathlib import Path

from capri_mod.data.inputs import FORMER_BASELINE_NAMES, year_dir
from capri_mod.run_manifest import compare


def test_a_former_baseline_name_resolves_to_the_current_folder():
    root = Path("capri_data")
    for former, current in FORMER_BASELINE_NAMES.items():
        assert year_dir(root, 2030, "2017", former) == year_dir(root, 2030, "2017", current)
    assert year_dir(root, 2030, "2017", "capri_ref") == root / "baselines" / "capri_ref" / "1730"


def test_manifests_with_the_former_folder_compare_by_hash():
    file_name = "supply/pmp_capri_2030.csv"
    old = {"inputs": {f"capri_data/baselines/capri_greendeal_ref/1730/{file_name}": {"sha256": "a"}}}
    same = {"inputs": {f"capri_data/baselines/capri_ref/1730/{file_name}": {"sha256": "a"}}}
    changed = {"inputs": {f"capri_data/baselines/capri_ref/1730/{file_name}": {"sha256": "b"}}}
    result = compare(old, same)
    assert not result["inputs_only_first"] and not result["inputs_only_second"] and not result["inputs_differ"]
    assert compare(old, changed)["inputs_differ"] == [f"capri_data/baselines/capri_ref/1730/{file_name}"]
