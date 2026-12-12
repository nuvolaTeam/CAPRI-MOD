"""The long results table (capri_mod/io_results.py): CAPRI's DATAOUT layout, CAPRI's codes declared
in capri_data/codes/results_items.csv, the reference stored once in the Delta store, each run under the SHA-256 of
its results and definition, the pickle's blocks rebuilt.

The run script checks every run's table against its pickle (tools/run/run_f2f.py: "identical to the pickle's
blocks"); these tests check the mechanics on a small set of results in the shape of the model's."""
from __future__ import annotations

import csv
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from capri_mod import io_results as IO
from capri_mod.market.equilibrium import MarketEquilibrium
from capri_mod.supply.supply_module import SupplyResult
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]


def _results(scale=1.0):
    """Two EU regional units and one of Norway's, three trade regions, two commodities."""
    sup = {}
    for reg, k in (("DE110000", 1.0), ("FR240000", 2.0), ("NO080000", 5.0)):
        v = SupplyResult(region_id=reg, activities=pd.Series({"SWHE": 10.0 * k * scale, "DCOW": 3.0 * k}),
                         production={"SWHE.SWHE": 70.0 * k * scale, "DCOW.COMI": 20.0 * k, "DCOW.BEEF": 1.0 * k},
                         gross_margin=100.0 * k, shadow_prices={"arable_land": 0.5 * k})
        v.manure_tech_shares = {("DCOW", "AmmAppHE"): 0.25}
        v.converged = True
        sup[reg] = v
    regs, coms = ["EU27", "USA", "NO000000"], ["SWHE", "MILK"]
    tab = pd.DataFrame([[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]], index=regs, columns=coms) * scale
    flows = pd.DataFrame([[0.5, 0.0]] * 9, columns=coms,
                         index=pd.MultiIndex.from_product([regs, regs], names=["exporter", "importer"]))
    mkt = MarketEquilibrium(world_prices=pd.Series({"SWHE": 180.0, "MILK": 350.0}), domestic_prices=tab * 100,
                            production=tab, consumption=tab * 0.9, trade_flows=flows, net_exports=tab * 0.1,
                            welfare=pd.DataFrame({"CSSP": [1.0, 2.0, 3.0]}, index=regs),
                            excess_demand=pd.Series({"SWHE": 0.0, "MILK": 0.0}))
    env = pd.DataFrame({"ghg_total": [1.0, 2.0, 4.0], "n_use_efficiency": [0.5, 0.6, 0.7]},
                       index=pd.Index(["DE110000", "FR240000", "NO080000"], name="region"))
    lab = pd.DataFrame({"LABT": [1.0, 2.0, 3.0]}, index=["DE110000", "FR240000", "NO080000"])
    return {"supply": sup, "market": mkt, "environmental": env, "labour": lab, "set_aside": lab.rename(
        columns={"LABT": "SETA"}), "metadata": {"n_outer_iterations": 3}, "outer_history": [{"it": 1}]}


def test_the_table_has_dataouts_layout_and_capris_codes():
    t = IO.with_capri_codes(IO.to_long(_results(), "base"))
    assert not t.duplicated(["point", "block", "region", "dim5", "cols", "rows"]).any()
    # the supply's items in rows, the activity in cols: DATA(RU, "SWHE", "LEVL")
    r = t[(t.block == "supply") & (t.region == "DE110000") & (t.cols == "SWHE") & (t.rows == "activities")].iloc[0]
    assert (r.capri_region, r.capri_cols, r.capri_rows, r.value) == ("DE110000", "SWHE", "LEVL", 10.0)
    # the market's items in cols, the product in rows: DATA(RM, "Prod", XX); the model's EU27 is CAPRI's EU27yr19
    r = t[(t.block == "market") & (t.region == "EU27") & (t.cols == "production") & (t.rows == "SWHE")].iloc[0]
    assert (r.capri_region, r.capri_cols, r.capri_rows) == ("EU27yr19", "PROD", "WHEA")
    # bilateral flows: the importer as region, the exporter in dim5 (DATAOUT(RMALL, RMALL1, "ImportQ", XX))
    r = t[(t.cols == "trade_flows") & (t.region == "NO000000") & (t.dim5 == "USA") & (t.rows == "SWHE")].iloc[0]
    assert (r.capri_region, r.capri_dim5, r.capri_cols) == ("NO000000", "USA", "ImportQ")
    # a crop's product's output is CAPRI's GROF (SUPBAL_'s output summed per product); an animal's products and the
    # output per activity and product are not mapped (applies_to; the sets plan's S5b)
    r = t[(t.block == "supply") & (t.region == "DE110000") & (t.cols == "SWHE") & (t.rows == "grof")].iloc[0]
    assert (r.capri_cols, r.capri_rows, r.value) == ("GROF", "SWHE", 70.0)
    r = t[(t.block == "supply") & (t.region == "FR240000") & (t.cols == "COMI") & (t.rows == "grof")].iloc[0]
    assert r.value == 40.0
    # an aggregated activity (DCOW: CAPRI's DCOL and DCOH), an animal's product, the output per activity and product
    # and an unmapped item keep CAPRI's columns empty
    for m in ((t.cols == "DCOW") & (t.rows == "activities"), (t.cols == "COMI") & (t.rows == "grof"),
              t.rows == "production", t.rows == "gross_margin"):
        assert m.any() and (t[m][["capri_region", "capri_cols", "capri_rows"]] == "").all().all()
    # the EU's GROF and production: Norway's regions left out
    eu = t[(t.region == "EU27") & (t.block == "supply") & (t.rows == "grof")]
    assert dict(zip(eu.cols, eu.value)) == {"SWHE": 210.0, "COMI": 60.0, "BEEF": 3.0}
    # EU totals as the run script sums them: Norway's regions left out; no total of a share (n_use_efficiency)
    eu = t[(t.region == "EU27") & (t.block == "supply") & (t.rows == "activities")]
    assert dict(zip(eu.cols, eu.value)) == {"SWHE": 30.0, "DCOW": 9.0}
    env = t[(t.block == "environmental") & (t.region == "EU27")]
    assert dict(zip(env.rows, env.value)) == {"ghg_total": 3.0}
    # an item with fixed CAPRI codes: the region's labour, DATA(RU, "GROF", "LABT")
    r = t[(t.block == "labour") & (t.region == "FR240000")].iloc[0]
    assert (r.capri_cols, r.capri_rows, r.value) == ("GROF", "LABT", 2.0)
    # run metadata and the iterations' record are not rows
    assert not t.block.isin(["metadata", "outer_history"]).any()


def test_the_markets_profit_per_product_is_left_to_the_welfare_products_table():
    """MarketEquilibrium.welfare_products (the non-EU market regions' ProfitAgr per netput, DEP-43) goes into the run's
    welfare_products table (coupling/result_tables.py _welfare_products), not into the market block: no undeclared
    market item (2 December 2026: the six-region Green Deal probe stopped at the store's write on
    ('market', 'welfare_products'))."""
    r = _results()
    r["market"].welfare_products = pd.DataFrame({"ProfitAgr": [1.5, 2.5]}, index=pd.MultiIndex.from_tuples(
        [("USA", "WHEA"), ("USA", "MILK")], names=["region", "product"]))
    t = IO.with_capri_codes(IO.to_long(r, "base"))
    assert not ((t.block == "market") & (t.cols == "welfare_products")).any()


def test_an_undeclared_item_stops_the_table():
    r = _results()
    r["supply"]["DE110000"].no_such_item = 1.0
    with pytest.raises(ValueError, match="no_such_item"):
        IO.with_capri_codes(IO.to_long(r, "base"))


def test_an_emission_tax_runs_table_is_written():
    """CAPRIModel.run's abatement block (the run's emission tax, set only with a tax) is a declared item: the carbon
    tax runs stopped at the writing of their table until 21 November 2026 ('abatement', 'carbon_tax' undeclared)."""
    r = _results()
    r["abatement"] = {"carbon_tax": 50.0}
    t = IO.with_capri_codes(IO.to_long(r, "scen"))
    row = t[(t.block == "abatement") & (t["rows"] == "carbon_tax")]
    assert len(row) == 1 and float(row["value"].iloc[0]) == 50.0 and row["unit"].iloc[0] == "EUR per t CO2-eq"


def test_the_accounts_by_item_and_the_premium_outlays_in_the_table():
    """The gross account by item (results["eaa"], income I2) in block "eaa": GROF, UVAG and EAAG in cols, the item in
    rows (the model's codes: no CAPRI code); the premium outlays (results["feoga"], income I4) in block
    "feoga" by member state, the budgets in cols, the products (CAPRI's codes) in rows as they are. The account's
    SupplyResult field is not written to the supply block again."""
    r = _results()
    items = pd.DataFrame([{"item": "SWHE", "side": "O", "GROF": 615.0, "UVAG": 135.6, "EAAG": 83.394},
                          {"item": "ELEC", "side": "I", "GROF": 0.5, "UVAG": 1000.0, "EAAG": 0.5}])
    r["supply"]["DE110000"].eaa = {"items": items, "TOOU": 83.394, "TOIN": 0.5, "PRME": 1.0, "MGVA": 83.894,
                                   "AGGT": 83.894, "DIFF": 0.0}
    r["eaa"] = {"DE110000": r["supply"]["DE110000"].eaa}
    r["feoga"] = pd.DataFrame({"FEOP": [48.03, 0.2], "budEU": [45.5, 0.15], "budNAT": [3.0, 0.05]},
                              index=pd.MultiIndex.from_tuples([("DE000000", "SWHE"), ("DE000000", "YCOW")]))
    t = IO.with_capri_codes(IO.to_long(r, "base"))
    e = t[t.block == "eaa"].set_index(["region", "cols", "rows"])
    assert e.loc[("DE110000", "GROF", "SWHE"), "value"] == 615.0
    assert e.loc[("DE110000", "EAAG", "SWHE"), ["capri_cols", "unit"]].tolist() == ["", "EUR million"]
    assert e.loc[("DE110000", "UVAG", "ELEC"), "value"] == 1000.0
    f = t[t.block == "feoga"].set_index(["region", "cols", "rows"])
    assert f.loc[("DE000000", "budNAT", "YCOW"), "value"] == 0.05
    assert f.loc[("DE000000", "FEOP", "YCOW"), ["capri_cols", "capri_rows", "unit"]].tolist() == [
        "FEOP", "YCOW", "EUR million"]
    assert not (t[t.block == "supply"].rows == "eaa").any()


def test_every_item_the_supply_module_writes_is_declared():
    """Every field of SupplyResult and every attribute the supply module sets on a regional result is declared in
    results_items.csv, whatever the scenario's options: an item filled only under an option (manure trade's P and K,
    the mineral caps, the nitrate rule) otherwise passes the runs without it and stops the writing of one with it
    (the Green Deal 2030 gate, 3 November 2026: supply.manure_trade_pk). The attributes set on the result as
    `result.x =` or `res.x =` (not `self.res.x`, the regional model's state): the ration fat limit's supp_fat, set as
    res.supp_fat, passed the check written for `result.` only and stopped the writing of a Green Deal run (23 November
    2026)."""
    import dataclasses
    import re
    import capri_mod.supply.supply_module as SM
    # the supply module and its parts (capri_mod/supply/regional_supply, the refactor of 26 November 2026)
    src = "\n".join(q.read_text() for q in [Path(SM.__file__)]
                    + sorted((Path(SM.__file__).parent / "regional_supply").glob("*.py")))
    written = set(re.findall(r"(?<![.\w])(?:result|res)\.([a-z_][a-z0-9_]*)\s*=(?!=)", src))
    fields = {f.name for f in dataclasses.fields(SupplyResult)}
    it = IO.results_items()
    declared = set(it.loc[it.block == "supply", "item"])
    assert written, "no result attribute found in the supply module's source"
    assert sorted((written | fields) - set(IO._SUPPLY_TEXT) - declared) == []


def test_every_capri_code_of_the_items_is_capris():
    """results_items.csv: each CAPRI code is in CAPRI's COLS or ROWS (capri_data/codes/capri), in the dimension the
    item takes, with the place where CAPRI sets it."""
    def codes(f):
        with open(DATA_DIR / "codes" / "capri" / f, newline="") as fh:
            return {r["code"] for r in csv.DictReader(fh)}
    sets = {"cols": codes("COLS.csv"), "rows": codes("ROWS.csv")}
    it = IO.results_items()
    assert not it.duplicated(["block", "item"]).any()
    assert set(it.item_dim) <= {"cols", "rows"}
    assert ((it.item_dim == "cols") == it.block.isin(IO.ITEM_IN_COLS)).all()
    for r in it[it.capri_cols != ""].itertuples():
        assert r.capri_rows != "" and r.capri_source, (r.block, r.item)
        assert r.capri_cols == "*" or r.capri_cols in sets["cols"], (r.block, r.item, r.capri_cols)
        assert r.capri_rows in ("*", "act", "=") or r.capri_rows in sets["rows"], (r.block, r.item, r.capri_rows)


def test_the_reference_is_stored_once_and_the_pickles_blocks_come_back(tmp_path):
    import json
    base, scen = _results(), _results(scale=1.5)
    B, S = (IO.with_capri_codes(IO.to_long(x, p)) for x, p in ((base, "base"), (scen, "scen")))
    # the run's metadata has tuple keys (the young animals' markets, the Hessian's records): written as text
    kw = dict(reference="ref_x", year=2030, fingerprint_parts={"code": "a"},
              meta={"conv": True, "markets": {("EU27", "CALV"): 1.0}}, root=tmp_path)
    r1 = IO.write_run(B, S, scenario="scen_a", **kw)
    r2 = IO.write_run(B, S, scenario="scen_b", **kw)
    assert not r1["reference_reused"] and r2["reference_reused"]
    assert r2["reference_run_id"] == r1["reference_run_id"] != r1["run_id"]
    # another fingerprint (other code or data) stores the reference again, under another id
    r3 = IO.write_run(B, S, scenario="scen_a", **{**kw, "fingerprint_parts": {"code": "b"}})
    assert not r3["reference_reused"] and r3["reference_run_id"] != r1["reference_run_id"]
    runs = IO._runs(tmp_path)
    assert sorted(runs[runs.kind == "reference"].run_id) == sorted([r1["reference_run_id"], r3["reference_run_id"]])
    rb, rs, rec = IO.read_run(tmp_path, "scen_a")
    assert rec["run_id"] == r3["run_id"] and (IO.meta_dir(tmp_path, r3["run_id"]) / "meta.json").is_file()
    assert json.loads((IO.meta_dir(tmp_path, r3["run_id"]) / "meta.json").read_text())["markets"] == {"EU27|CALV": 1.0}
    blocks = IO.pickle_blocks(*IO.as_points(rb, rs))
    assert blocks["act"] == ({"SWHE": 30.0, "DCOW": 9.0}, {"SWHE": 45.0, "DCOW": 9.0})
    assert blocks["base_market"]["prod"] == {"SWHE": 1.0, "MILK": 2.0}
    assert blocks["act_regional"][1]["NO080000"] == {"SWHE": 75.0, "DCOW": 15.0}
    # SUPBAL_'s output per activity and product (production) and its sum per activity (out) of the EU's regions
    assert blocks["production"][0] == {"SWHE.SWHE": 210.0, "DCOW.COMI": 60.0, "DCOW.BEEF": 3.0}
    assert blocks["out"] == ({"SWHE": 210.0, "DCOW": 63.0}, {"SWHE": 315.0, "DCOW": 63.0})
    # a pickle written before (no production block) passes the check without it
    old = {k: v for k, v in blocks.items() if k != "production"}
    assert not IO.check_pickle({**blocks, "production": ({}, {})}, old)
    env = blocks["environmental"][0]
    assert env.loc["FR240000", "n_use_efficiency"] == 0.6 and "EU27" not in env.index
    # check_pickle finds a changed number
    out = {k: v for k, v in blocks.items()}
    out["act"] = ({"SWHE": 30.0, "DCOW": 9.0}, {"SWHE": 45.0 + 1e-12, "DCOW": 9.0})
    assert IO.check_pickle(blocks, out) and not IO.check_pickle(blocks, blocks)


def test_run_ids_are_the_sha256_of_results_and_definition(tmp_path):
    """Each partition's run id is run_id_of its kind, name, reference, definition and rows (64 hex characters),
    recomputed by verify_run from the store; a changed number, another definition or another scenario name gives
    another id; the same run stored twice is stored once."""
    B, S = (IO.with_capri_codes(IO.to_long(_results(s_), p)) for s_, p in ((1.0, "base"), (1.5, "scen")))
    kw = dict(scenario="scen_a", reference="ref_x", year=2030, fingerprint_parts={"code": "a"}, meta={},
              root=tmp_path)
    r = IO.write_run(B, S, **kw)
    assert len(r["run_id"]) == 64 and int(r["run_id"], 16) >= 0 and not r["duplicate"]
    assert IO.verify_run(tmp_path, r["run_id"]) and IO.verify_run(tmp_path, r["reference_run_id"])
    # the id is the recipe's: recomputed here from the rows and the record
    rows = IO.read_partition(tmp_path, "scen_a", r["run_id"])
    assert IO.run_id_of("scenario", "scen_a", r["fingerprint"], IO.rows_digest(rows), r["reference_run_id"]) == r["run_id"]
    # the rows' digest does not depend on their order
    assert IO.rows_digest(rows) == IO.rows_digest(rows.iloc[::-1])
    again = IO.write_run(B, S, **kw)
    assert again["duplicate"] and again["run_id"] == r["run_id"] and len(IO._runs(tmp_path)) == 2
    S2 = S.copy()
    S2.loc[S2.index[0], "value"] = S2["value"].iloc[0] + 1e-12
    assert IO.write_run(B, S2, **kw)["run_id"] != r["run_id"]
    assert IO.write_run(B, S, **{**kw, "scenario_parts": {"overrides": {"x": 1}}})["run_id"] != r["run_id"]
    assert IO.write_run(B, S, **{**kw, "scenario": "scen_b"})["run_id"] != r["run_id"]
    # a run is named by a unique prefix of its id
    assert IO.read_run(tmp_path, "scen_a", r["run_id"][:12])[2]["run_id"] == r["run_id"]


def test_the_tables_are_not_partitioned_and_a_run_is_read_alone(tmp_path):
    """No scenario=/run_id= folders: the tables are unpartitioned Delta tables with scenario and run_id as columns; a
    reader takes one run by its id without the rest; the metadata folder is meta/<run id>/."""
    from deltalake import DeltaTable
    B, S = (IO.with_capri_codes(IO.to_long(_results(), p)) for p in ("base", "scen"))
    r = IO.write_run(B, S, scenario="scen_a", reference="ref_x", year=2030, fingerprint_parts={}, meta={},
                     root=tmp_path, summary={"a": 1.0}, iterations=([{"it": 1}], [{"it": 1}, {"it": 2}]))
    for t in ("long", "summary", "iterations", "runs"):
        dt = DeltaTable(str(tmp_path / t))
        assert dt.metadata().partition_columns == []
        assert not [p for p in (tmp_path / t).iterdir() if "=" in p.name]
    part = DeltaTable(str(tmp_path / "long")).to_pandas(filters=[("run_id", "=", r["reference_run_id"])])
    assert set(part.scenario) == {"ref_x"} and len(part) == len(B)
    assert np.array_equal(np.sort(part.value.to_numpy()), np.sort(B.value.to_numpy()))
    assert sorted(p.name for p in (tmp_path / "meta").iterdir()) == [r["run_id"]]


def test_the_run_metadata_is_declared():
    """capri_mod/run_meta.py: a key the declaration does not have, or a Hessian record of another source, is refused."""
    from pydantic import ValidationError
    from capri_mod.run_meta import HessianRecord, RunManifest
    HessianRecord(source="computed", products=50, seconds=1.0)
    with pytest.raises(ValidationError):
        HessianRecord(source="guessed")
    with pytest.raises(ValidationError):
        HessianRecord(source="cache", new_field=1)
    m = dict(created="2026-11-03 02:00:00 +0100", seconds_recorded=1, git={"commit": "abc", "changed_files": []},
             software={"python": "3.13"}, environment={}, command=["x"], inputs={"a.csv": {"sha256": "0", "bytes": 1}},
             external_inputs={})
    RunManifest(**m)
    with pytest.raises(ValidationError):
        RunManifest(**{**m, "inputs": {"a.csv": {"sha256": "0"}}})
    # another IPOPT library (supply.nlp_ipopt_library): its record in the software (a run with it stopped here until
    # 1 December 2026)
    RunManifest(**{**m, "software": {"python": "3.13", "ipopt_library": {"path": "/x/libipopt.so.3", "sha256": "0",
                                                                      "omp_threads_main_process": 1}}})


def test_a_nested_record_comes_back_exactly():
    """encode_record / decode_record (the run script's EU summaries and the outer iterations' records): types kept
    (tuple, list, array, int, bool, NumPy float, text, None, empty containers, tuple keys)."""
    x = {"a": (1.5, 2, True), "b": [{"k": None, "s": "LU"}, []], ("BULF", "AmmAppHE"): np.float64(0.25),
         "c": np.array([1.0, 2.0]), "d": {}, "e": ()}
    y = IO.decode_record(IO.encode_record(x))
    assert y.keys() == x.keys() and y["a"] == (1.5, 2, True) and type(y["a"][1]) is int and y["a"][2] is True
    assert y["b"] == [{"k": None, "s": "LU"}, []] and type(y[("BULF", "AmmAppHE")]) is np.float64
    assert np.array_equal(y["c"], x["c"]) and y["d"] == {} and y["e"] == ()


def test_the_pickle_comes_back_from_the_store(tmp_path):
    """load_store: the blocks rebuilt from the long rows, the summaries (with the environmental tables' label order)
    and both iteration records."""
    base, scen = _results(), _results(scale=1.5)
    B, S = (IO.with_capri_codes(IO.to_long(x, p)) for x, p in ((base, "base"), (scen, "scen")))
    env = (base["environmental"], scen["environmental"])
    out = {"environmental": env, "adoption": ({"PRECFARM": 0.1}, {"PRECFARM": 0.2}), "histosol": {"fallow": 1.0}}
    IO.write_run(B, S, scenario="s", reference="r", year=2030, fingerprint_parts={}, meta={},
                 root=tmp_path, summary=IO.summary_of({**out, "act": None}),
                 iterations=([{"it": 1, "signal": {"SWHE": 0.0}}], [{"it": 1}, {"it": 2}]))
    got = IO.load_run(f"store:{tmp_path}:s")
    assert got["adoption"] == out["adoption"] and got["histosol"] == {"fallow": 1.0}
    assert list(got["environmental"][0].index) == list(env[0].index)
    assert list(got["environmental"][0].columns) == list(env[0].columns)
    assert got["outer_history"] == ([{"it": 1, "signal": {"SWHE": 0.0}}], [{"it": 1}, {"it": 2}])


def test_runs_are_named_as_capri_names_its_result_files(tmp_path):
    """CAPRI's result names (set_and_store_dataout.gms l. 477: res_<NTSLVL>_<BAS><SIM><scenario><ResId>): the run
    script's names, label, series and status go to the runs table; the scenario's metadata folder gets its run record
    (CAPRI's META: provenance, NUM_RU, NUM_MS, every setting marked changed or [default]) and the store a readable
    catalogue (RUNS.csv). A store written before 9 November 2026 (no naming columns) takes them on its next run, its
    earlier records named afterwards from their meta.json."""
    import pyarrow as pa
    from deltalake import write_deltalake
    assert IO.result_name("greendeal2030", "2017", 2030) == "res_2_1730greendeal2030"
    assert IO.result_name("f2f", 2017, 2030, n_units=20, label="my test/1") == "res_2_1730f2f_20u_my_test_1"
    assert IO.short_name("farm_to_fork_jrc121368") == "f2f_jrc121368" and IO.short_name("not_a_folder") == "not_a_folder"
    meta = {"conv": True, "it": 7, "seconds": 600, "market_converged": {"baseline": True, "scenario": True},
            "nlp_nonoptimal": {"baseline": [], "scenario": ["DE110000"]},
            "settings": {"run": {"base_year": "2017", "manure_trade": True}, "market": {"x": 1.5}},
            "settings_changed": {"market.x": 1.5}, "options": {"regions": "DE110000,FR240000", "label": "t"}}
    assert IO.status_of(meta) == "1 regional solves non-optimal at the end (scenario 1)"
    assert IO.status_of({**meta, "nlp_nonoptimal": {}}) == "ok"
    assert IO.status_of({**meta, "conv": False, "nlp_nonoptimal": {}}) == "not converged in 7 iterations"
    B, S = (IO.with_capri_codes(IO.to_long(_results(s_), p)) for s_, p in ((1.0, "base"), (1.5, "scen")))
    # an earlier store: its runs table without the naming columns
    old = tmp_path / "old"
    r0 = IO.write_run(B, S, scenario="scen_a", reference="ref_x", year=2030, fingerprint_parts={"code": "a"},
                      meta=meta, root=old)
    t = IO._runs(old).drop(columns=list(IO.RUNS_NAMING_COLUMNS))
    import shutil
    shutil.rmtree(old / "runs")
    write_deltalake(str(old / "runs"), pa.Table.from_pandas(t, preserve_index=False))
    assert set(IO.RUNS_NAMING_COLUMNS) <= set(IO._runs(old).columns)
    c = IO.catalogue(old)
    assert list(c["result_name"]) == ["res_2_1730scen_a_2u_t", "res_2_1730ref_x_2u_t"]
    assert c["note"].str.contains("named afterwards").all()
    names = {"result_name": "res_2_1730scen_b_2u_t", "reference_result_name": "res_2_1730ref_x_2u_t", "label": "t",
             "series": "review1", "status": IO.status_of(meta)}
    r1 = IO.write_run(B, S, scenario="scen_b", reference="ref_x", year=2030, fingerprint_parts={"code": "a"},
                      meta=meta, root=old, names=names, units=["DE110000", "FR240000", "NO080000"])
    runs = IO._runs(old).sort_values("seq")
    assert list(runs["result_name"]) == ["", "", "res_2_1730scen_b_2u_t"]        # the reference was reused
    assert runs.iloc[-1]["series"] == "review1" and runs.iloc[-1]["status"] == names["status"]
    cat = pd.read_csv(old / "RUNS.csv", keep_default_na=False)
    assert list(cat["result_name"]) == ["res_2_1730scen_b_2u_t", "res_2_1730scen_a_2u_t", "res_2_1730ref_x_2u_t"]
    assert cat.iloc[0]["run_id"] == r1["run_id"][:12] and cat.iloc[1]["run_id"] == r0["run_id"][:12]
    rr = pd.read_csv(IO.meta_dir(old, r1["run_id"]) / "run_record.csv", keep_default_na=False).set_index("item")
    assert rr.at["NUM_RU", "value"] == "3" and rr.at["NUM_MS", "value"] == "3" and rr.at["MinutesNeeded", "value"] == "10.0"
    assert rr.at["setting market.x", "note"] == "changed" and rr.at["setting run.manure_trade", "note"] == "[default]"
    assert rr.at["result_name", "value"] == "res_2_1730scen_b_2u_t"


def test_the_catalogue_says_what_each_run_starts_from(tmp_path):
    """RUNS.csv distinguishes the runs by what they start from (io_results.calibration_of on each scenario's settings,
    its reference the same): the database (CAPRI's), the PMP terms, the land market's terms and the GL demand terms,
    each CAPRI's or capri-mod's own; a setting a run's settings lack did not exist yet, the code then took CAPRI's."""
    own = {"run": {"base_year": "2017", "baseline": "capri_ref"},
           "supply": {"pmp_source": "recipe", "pmp_capri_parts": ["crops", "animals", "feed", "land"],
                      "land_terms": "recipe"}, "market": {"gl_terms": "recipe"}}
    assert IO.calibration_of(own) == {"data": "CAPRI", "pmp_terms": "own", "land_terms": "own", "demand_terms": "own"}
    capri = {"run": {"baseline": "capri_greendeal_ref"}, "supply": {"pmp_source": "capri2030"}}
    assert IO.calibration_of(capri) == {"data": "CAPRI", "pmp_terms": "CAPRI", "land_terms": "CAPRI",
                                        "demand_terms": "CAPRI"}
    mixed = {"supply": {"pmp_source": "capri", "pmp_capri_parts": ["crops", "animals"], "land_terms": "capri"},
             "market": {"gl_terms": "recipe"}}
    assert IO.calibration_of(mixed)["pmp_terms"] == "CAPRI except feed, land (own)"
    assert IO.calibration_of(mixed)["demand_terms"] == "own"
    B, S = (IO.with_capri_codes(IO.to_long(_results(s_), p)) for s_, p in ((1.0, "base"), (1.5, "scen")))
    meta = {"conv": True, "it": 3, "seconds": 60, "market_converged": {"baseline": True, "scenario": True},
            "nlp_nonoptimal": {}, "settings": own, "settings_changed": {}, "options": {"label": "o"}}
    IO.write_run(B, S, scenario="scen_o", reference="ref_o", year=2030, fingerprint_parts={"code": "a"}, meta=meta,
                 root=tmp_path, names={"result_name": "res_2_1730scen_o_o", "reference_result_name": "res_2_1730ref_o_o",
                                       "label": "o", "series": "", "status": "ok"})
    meta_capri = {**meta, "settings": capri, "options": {"label": "c"}}
    IO.write_run(B, S, scenario="scen_c", reference="ref_c", year=2030, fingerprint_parts={"code": "b"},
                 meta=meta_capri, root=tmp_path, names={"result_name": "res_2_1730scen_c_c",
                                                        "reference_result_name": "res_2_1730ref_c_c", "label": "c",
                                                        "series": "", "status": "ok"})
    cat = pd.read_csv(tmp_path / "RUNS.csv", keep_default_na=False).set_index("result_name")
    for name in ("res_2_1730scen_o_o", "res_2_1730ref_o_o"):
        assert tuple(cat.loc[name, list(IO.CALIBRATION_COLUMNS)]) == ("CAPRI", "own", "own", "own")
    for name in ("res_2_1730scen_c_c", "res_2_1730ref_c_c"):
        assert tuple(cat.loc[name, list(IO.CALIBRATION_COLUMNS)]) == ("CAPRI", "CAPRI", "CAPRI", "CAPRI")


def test_capris_own_runs_are_stored_beside_the_models_with_verifiable_ids(tmp_path):
    """tools/run/store_capri_run.py: a pair of CAPRI's runs (DATAOUT records d1..d5, value) stored as kinds
    capri_reference and capri_scenario; the ids recompute (verify_run); the reference is stored once; the year label
    BAS is the base year; read_run (the model's runs) does not return CAPRI's; the catalogue lists them."""
    def dataout(v):
        return pd.DataFrame({"d1": ["EU27yr19", "EU27yr19", "DE000000"], "d2": ["", "", ""],
                             "d3": ["SWHE", "SWHE", "UVAP"], "d4": ["LEVL", "LEVL", "BEEF"],
                             "d5": ["2030", "BAS", "2030"], "value": [v, 21000.0, float("inf")]})
    ref, s1, s2 = IO.capri_rows(dataout(21476.08), 2017), IO.capri_rows(dataout(21060.71), 2017), \
        IO.capri_rows(dataout(20000.0), 2017)
    assert sorted(ref["year"]) == [2017, 2030, 2030] and set(ref["block"]) == {"capri"}
    assert (ref["capri_cols"] == ref["cols"]).all() and (ref["unit"] == "").all()
    src = {"file": "res_ref.gdx", "sha256": "0" * 64, "meta": {"Date and time": "2026-11-10"}}
    a = IO.write_capri_run(ref, s1, scenario="gd", reference="greendeal_ref", ref_source=src,
                           scen_source={**src, "file": "res_gd.gdx"}, root=tmp_path, names={"result_name": "res_gd"})
    b = IO.write_capri_run(ref, s2, scenario="gd2", reference="greendeal_ref", ref_source=src,
                           scen_source={**src, "file": "res_gd2.gdx"}, root=tmp_path, names={})
    again = IO.write_capri_run(ref, s1, scenario="gd", reference="greendeal_ref", ref_source=src,
                               scen_source={**src, "file": "res_gd.gdx"}, root=tmp_path, names={})
    assert again["duplicate"] and a["reference_run_id"] == b["reference_run_id"]
    runs = IO._runs(tmp_path)
    assert sorted(runs["kind"]) == ["capri_reference", "capri_scenario", "capri_scenario"]
    assert all(IO.verify_run(tmp_path, r) for r in runs["run_id"])
    with pytest.raises(KeyError):
        IO.read_run(tmp_path, "gd")
    cat = IO.catalogue(tmp_path)
    assert set(cat["kind"]) == set(IO.CAPRI_KINDS) and "res_gd" in set(cat["result_name"])
    back = IO.read_partition(tmp_path, "gd", a["run_id"])
    assert np.isinf(back["value"]).sum() == 1 and len(back) == 3
    # batches: the same ids as one frame, and the on-disk sort gives rows_digest's digest (text outside ASCII too)
    many = pd.concat([ref.assign(region=f"R{i:03d}é") for i in range(30)], ignore_index=True).sample(frac=1, random_state=0)
    assert IO.rows_digest_batches([many.iloc[:40], many.iloc[40:]])[0] == IO.rows_digest(many)
    c = IO.write_capri_run(lambda: iter([ref.iloc[:1], ref.iloc[1:]]), lambda: iter([s1]), scenario="gd",
                           reference="greendeal_ref", ref_source=src, scen_source={**src, "file": "res_gd.gdx"},
                           root=tmp_path, names={})
    assert c["duplicate"] and c["run_id"] == a["run_id"]


def test_the_market_regions_lulucf_and_the_emission_tax_blocks():
    """The blocks of the market regions' LULUCF (rows are CAPRI's market regions: no EU sum, the EU's region test does
    not apply to their codes) and of the emission taxes go to the table with their declared items (29 November 2026:
    the first run with a price on the market regions' GLUC stopped at the writing)."""
    r = _results()
    r["lulucf_market"] = pd.DataFrame({"CO2BIO": [1.0, 2.0], "GLUC": [3.0, 4.0], "cost_CROP": [0.5, 0.6]},
                                      index=["AFR_LDC", "USA"])
    r["emission_tax"] = pd.DataFrame({"emiTaxAgr_GWPA": [1.0], "EAAG_emiNetTaxAgr": [1.0]}, index=["DE110000"])
    t = IO.with_capri_codes(IO.to_long(r, "scen"))
    m = t[t.block == "lulucf_market"]
    assert set(m.region) == {"AFR_LDC", "USA"} and len(m) == 6
    e = t[t.block == "emission_tax"].set_index("rows")
    assert e.loc["EAAG_emiNetTaxAgr", ["capri_cols", "capri_rows"]].tolist() == ["EAAG", "emiNetTaxAgr"]
