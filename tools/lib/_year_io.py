"""The year of a builder's run (its --year; KNOWN_ISSUES K253): where the year's files of capri_data live and how they
are named. The base year's (2017) in capri_data/2017, a projected year's in the baseline's folder
(capri_data/baselines/capri_greendeal_ref/1730 for 2030), each named with its year ("_2030", "_2017"), as the model reads
them (capri_mod.data.inputs.year_dir, sim_name)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.paths import DATA_DIR  # noqa: E402  (the data root: capri_mod/paths.py)
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from capri_mod.data.inputs import sim_name, year_dir  # noqa: E402

#: the years a builder of a base-folder file of CAPRI's 2030 run takes: the 2030 run's (the default) and the base year's
YEARS = (2030, 2017)
#: the years a builder converted to every simulation year takes: the base year's and CAPRI's 2030, 2040 and 2050 runs'
ALL_YEARS = (2017, 2030, 2040, 2050)


def ypath(rel_template: str, year: int) -> Path:
    """capri_data/<the year's folder>/<rel_template with "{SIMY}" the year> ("abatement/ammonia/x_{SIMY}.csv")."""
    return year_dir(DATA_DIR, int(year)) / sim_name(rel_template, int(year))


def mann_days(year: int) -> Path:
    """CAPRI's LEVL, MANN and DAYS per region and animal of the year (tools/build/build_ammonia_herd_inputs.py): the 2030
    reference's (2030), CAPREG's 2017 results (2017)."""
    return ypath("abatement/ammonia/capri_mann_days_{SIMY}.csv", year)


def capreg_res_dirs(raw=None):
    """CAPREG's 2017 result folders res_17<CC> of the raw set (capri/results/capreg/res_17*/DATA2.parquet: d1 region,
    d2 column (activity), d3 row (item), d4 "Y", value, special), downloaded from nuvolaTeam/capri-mod-raw without
    `raw`."""
    if raw is None:
        import tempfile
        from huggingface_hub import snapshot_download
        raw = Path(snapshot_download("nuvolaTeam/capri-mod-raw", repo_type="dataset", local_dir=tempfile.mkdtemp(),
                                     allow_patterns=["capri/results/capreg/res_17*/DATA2.parquet"])) / "capri"
    return sorted((Path(raw) / "results" / "capreg").glob("res_17*"))


def capri_regions():
    """CAPRI's regional units and member states (capri_data/codes: regional_units.csv, capri_member_state_codes.csv),
    the regions of CAPMOD's results; CAPREG's results add its NUTS1 rows."""
    import _model_regions as mr
    return frozenset(mr.UNIT_SET | set(mr.MS_OF_PREFIX.values()))


#: CAPRI's animal activities (maact) whose rows the base year's builders read
CAPREG_ANIMALS = ("DCOL", "DCOH", "DCOW", "BULL", "BULH", "BULF", "HEIL", "HEIH", "HEIF", "HEIR", "SCOW", "CAMR",
                  "CAFR", "CAMF", "CAFF", "CALV", "PIGF", "SOWS", "HENS", "POUF", "SHGM", "SHGF", "SHEM", "SHEF",
                  "GOAM", "GOAF")
#: the animals' rows kept (levels, manure N, days, milk yield, the herd)
CAPREG_ANIMAL_ITEMS = ("LEVL", "MANN", "DAYS", "COMI", "YILD", "HERD")
#: the kept extract of CAPREG's 2017 results that the base year's builders of K253 read
CAPREG_Y = DATA_DIR / "sources" / "raw" / "capri" / "results" / "capreg" / "capreg_y_2017.parquet"


def capreg_y(raw=None, refresh=False):
    """CAPREG's 2017 results at "Y" (DATA2 of res_17<CC>, CAPRI's base data: its ex-post run's data(r, col, row, "y"))
    as a table region, activity (DATA2's d2), item (d3), value, on CAPRI's regions (capri_regions): the animals' items
    CAPREG_ANIMAL_ITEMS, every LEVL (the crops, UAAR, ...), the unit values UVAG of every item, the N balance's
    LEACHI and SURSOI ("NITF" column), and the grassland's mineral and manure N, GROF's NMIN and NMAN (the landscape
    features, tools/build/build_landscape_options.py). Read from the kept extract CAPREG_Y; with `raw` (the raw set's capri folder) or
    `refresh` (a download) or without the extract, re-extracted and kept."""
    import pandas as pd
    from _sources_io import read_source, write_source
    if raw is None and not refresh and CAPREG_Y.exists():
        return read_source(CAPREG_Y)
    keep = capri_regions()
    parts = []
    for f in capreg_res_dirs(raw):
        t = pd.read_parquet(f / "DATA2.parquet", columns=["d1", "d2", "d3", "d4", "value", "special"])
        t = t[(t["d4"] == "Y") & (t["special"].fillna("") == "") & t["d1"].isin(keep)]
        m = ((t["d2"].isin(CAPREG_ANIMALS) & t["d3"].isin(CAPREG_ANIMAL_ITEMS)) | (t["d3"] == "LEVL")
             | (t["d2"] == "UVAG") | (t["d2"].isin(["LEACHI", "SURSOI"]) & (t["d3"] == "NITF"))
             | ((t["d2"] == "GROF") & t["d3"].isin(["NMIN", "NMAN"])))
        t = t[m]
        parts.append(pd.DataFrame({"region": t["d1"].values, "activity": t["d2"].values, "item": t["d3"].values,
                                   "value": t["value"].astype(float).values}))
    out = pd.concat(parts).drop_duplicates().sort_values(["region", "activity", "item"]).reset_index(drop=True)
    CAPREG_Y.parent.mkdir(parents=True, exist_ok=True)
    write_source(out, CAPREG_Y, index=False)
    return read_source(CAPREG_Y)


def capri_levels(year: int):
    """CAPRI's activity levels LEVL of the year as a table region x activity (1000 ha, 1000 heads; UAAR among the
    columns): a simulation year, CAPRI's reference run of the year (capri_data/validation/greendeal_<year>/
    capri_marginal_terms_ref_<year>.csv, LEVL; the model's base of the year); 2017, CAPREG's 2017 results at "Y"
    (capreg_y)."""
    import pandas as pd
    if int(year) != 2017:
        terms = pd.read_csv(DATA_DIR / "validation" / f"greendeal_{int(year)}" / f"capri_marginal_terms_ref_{int(year)}.csv",
                            header=None, names=["region", "act", "item", "value"], dtype=str)
        terms["value"] = pd.to_numeric(terms["value"], errors="coerce")
        return terms[terms["item"] == "LEVL"].pivot_table(index="region", columns="act", values="value")
    t = capreg_y()
    t = t[t["item"] == "LEVL"]
    return t.pivot_table(index="region", columns="activity", values="value")


#: DATA(ru, UAAR | arbAct | GRSACT, LEVL, Y) of CAPRI's 2030 sim_ini (the DEP-8 options' levels; tools/build/
#: build_buffer_strip_options.py extracts it)
SIMINI_OPTION_LEVELS = (DATA_DIR / "sources" / "raw" / "capri" / "results" / "sim_ini_21730"
                        / "mitigation_options_simini.parquet")
#: DATA(ru, GROF, NMIN | NMAN, Y) of CAPRI's 2030 sim_ini (tools/build/build_landscape_options.py extracts it)
SIMINI_GROF_N = DATA_DIR / "sources" / "raw" / "capri" / "results" / "sim_ini_21730" / "grof_n_inputs_simini.parquet"


def option_levels(year: int):
    """The levels the DEP-8 options' builders read (buffer strips, landscape features, rotational grazing, biochar), as
    a table region, cols, value of DATA(ru, UAAR | arbAct | GRSACT, LEVL, Y): 2030, CAPRI's 2030 sim_ini
    (SIMINI_OPTION_LEVELS); 2017, CAPREG's 2017 results at "Y" (capreg_y, K253 rule 1)."""
    from _sources_io import read_source
    if int(year) == 2030:
        return read_source(SIMINI_OPTION_LEVELS, keep_default_na=False)
    import pandas as pd
    from capri_mod.data.definitions import capri_set
    keep = {"UAAR"} | {c.upper() for c in capri_set("arbAct")} | {c.upper() for c in capri_set("GRSACT")}
    t = capreg_y()
    t = t[(t["item"] == "LEVL") & t["activity"].str.upper().isin(keep)]
    return pd.DataFrame({"region": t["region"].values, "cols": t["activity"].str.upper().values,
                         "value": t["value"].astype(float).values}).sort_values(["region", "cols"]).reset_index(drop=True)


def grof_n(year: int):
    """DATA(ru, GROF, NMIN | NMAN, Y) as a table region, item, value: 2030, CAPRI's 2030 sim_ini (SIMINI_GROF_N);
    2017, CAPREG's 2017 results at "Y" (capreg_y)."""
    from _sources_io import read_source
    if int(year) == 2030:
        return read_source(SIMINI_GROF_N, keep_default_na=False)
    import pandas as pd
    t = capreg_y()
    t = t[(t["activity"] == "GROF") & t["item"].isin(["NMIN", "NMAN"])]
    return pd.DataFrame({"region": t["region"].values, "item": t["item"].values,
                         "value": t["value"].astype(float).values}).sort_values(["region", "item"]).reset_index(drop=True)
