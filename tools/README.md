# tools/

Scripts around the model, by role. Run every tool from the repository root, e.g.
`python tools/run/run_f2f.py OUT.pkl`.

| Folder | Content |
|---|---|
| `build/` | Builders of the model's data files in `capri_data/` (and of the CAPRI reference copies in `capri_reference/`). Each data file names its builder in `capri_data/DATA_SOURCING_REGISTRY.json` or in its own docstring. |
| `run/` | Model runs: `run_f2f.py` (Farm-to-Fork / Green Deal 2030), `run_vcs_2030.py`, `run_policy_comparison.py`, and the test runner `run_tests.py` (used by the Dockerfile). |
| `check/` | Comparisons with CAPRI and diagnostics. They write only reports (`capri_data/validation/`, or paths given on the command line). |
| `gams/` | GAMS export scripts to run in a CAPRI installation; they produce the extracts the builders read. |
| `solvers/` | Builds of solver libraries kept outside the repository: `build_ipopt_spral_omp.py` (IPOPT with SPRAL in OpenMP) and `build_ipopt_pardiso_mkl.py` (IPOPT with Intel MKL's PARDISO, linear solver `pardisomkl`), each for `supply.nlp_ipopt_library`. Their benchmark against MUMPS: `check/bench_ipopt_linear_solvers.py`. |
| `refactor/` | Tools of the code refactors: `split_class.py`, `split_regional_model.py` (the block mixins of the supply side), `supply_equations_inventory.py` (CAPRI's supply-model equations against the model's code, `docs/dev/supply_equations_inventory.csv`; docs/dev/EQUATION_REFACTOR_BRIEF.md). |
| `lib/` | Modules shared by the tools: `_model_regions.py` (model ↔ CAPRI regions), `_capri_costsavings.py`, and `paths.py`. `paths.py` finds the repository root and any tool by name (`tool_file`, `load_tool`). |

`pipeline/builders.json` declares, per builder invocation, the files it reads and writes (generated from a traced run
by `check/make_pipeline.py`); `dodo.py` at the repository root runs the builders with doit in the order those
declarations give, and `check/rebuild_from_blank.py` checks that the whole data set is reproduced from the sources
(docs/dev/DATA_PIPELINE_DOIT.md).

A tool that imports another adds the folders to `sys.path`:

```
sys.path[:0] = [str(ROOT / "tools" / d) for d in ("lib", "build", "run", "check")]
```

or loads it by name with `paths.tool_file` or `paths.load_tool`. ROOT is the repository root:
`Path(__file__).resolve().parents[2]` from a file in one of these folders.

## Reorganised on 23 October 2026

The 166 files of the flat `tools/` folder were moved into these folders. Every reference was updated: imports,
paths, subprocess calls, tests, the Dockerfile, docs and data catalogues. Docs and code comments that describe
history may still name a removed tool.

**Removed: no longer used, superseded, or one-off migrations already applied.**
- **Superseded GAMS and shell exports:**
  - `dump_all_res.gms`, `extract_capreg.gms`: replaced by `gams/dump_capreg_explicit.gms`;
  - `dump_capmod_market.gms`: replaced by `gams/dump_capmod_base1717.gms`;
  - `dump_remaining_four.gms`: replaced by `gams/dump_remaining_corrected.gms`;
  - `extract_capri_remaining.sh`: an early version of the exports, its outputs read by nothing.
- **Report generators with fixed text about an early data state:** `build_reference.py`, `build_report.py` (they
  wrote PDFs outside the repository).
- **Diagnostics that no longer work:**
  - `checks/ad_check.py`, hard-coded to another copy of the repository; its logic is in
    `build/build_ad_option.py`;
  - `diag_n_abatement.py`, which set attributes the model no longer has.
- **One-off migrations, already applied:** `build_pig_split.py` (its tables are rebuilt by the regular builders; `build_shg_split.py`, the sheep-and-goat
  split, retired on 29 October 2026 once a rebuild without it reproduced every file), `build_tabo_split.py`, `build_text_merge.py`, `merge_coco_yields.py`, `merge_capreg_yields.py`,
  `validate_capreg_yields.py`, `normalize_activity_codes.py`. Today's builders write the files these patched. Their
  reports in `capri_data/validation/` are kept as the record.
- **Builders of files no code reads:**
  - `build_genetics_milk.py` and its `genetics_milk_yield.csv`;
  - `extract_armington_from_source.py` and its `sources/capri_source/capri_armington_*` (the Armington terms come
    from `build/build_bilateral_market.py`).

**Kept as a record although nothing reads its output:** `gams/dump_elas1717.gms`, the only record of how
`capri_data/2017/supply/capri_supply_elas_market_2017.csv` (`capri_supply_elas_market_1717.csv` until 4 December
2026) was extracted.
