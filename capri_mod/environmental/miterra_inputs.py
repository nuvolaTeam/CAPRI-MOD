"""MITERRA's tables that envind/ammo.gms loads (envind/ammo.gms l. 241-362: LitRev_non_changeable_parameters.gdx and
LitRev_inputs.gdx with %ammoLitRev% on, Norway's mirrors applied; LitRev_input_manStor.gdx for %endoLeach% on), as
tools/build/build_ammonia_tech_inputs.py writes them (capri_data/2017/abatement/ammonia), keyed as CAPRI's parameters.

The labels are compared without case, as GAMS compares them (the files write NOx, LowEm, Ureum; CAPRI's code NOX,
lowEm, ureum): every label but the region and the year is upper-cased here. The region codes and the years are kept.

    from capri_mod.environmental.miterra_inputs import read_miterra_inputs
    M = read_miterra_inputs()          # {"RCEmissions": {(country, ATMODEL, ITEM): value}, ...}
"""
from __future__ import annotations

import csv
from pathlib import Path
from capri_mod.paths import DATA_DIR

ROOT = Path(__file__).resolve().parents[2]
AMMONIA = DATA_DIR / "2017" / "abatement" / "ammonia"

#: CAPRI's parameter -> (file stem, its key columns in CAPRI's index order). "region" holds MITERRA's country or region
#: (reg), "year" the scenario year; both kept as written, every other label upper-cased.
TABLES = {
    "RCEmissions": ("RCEmissions", ("region", "animal_mitt", "item")),
    "ControlStrategies": ("ControlStrategies", ("region", "animal_mitt", "strategy", "item")),
    "ReducControlStrategies": ("reducControlStrategies", ("region", "animal_mitt", "strategy", "item")),
    "FracEmGrazing": ("FracEmGrazing", ("region", "animal_mitt", "item")),
    "FracEmHouse": ("FracEmHouse", ("region", "animal_mitt", "gas")),
    "FracEmStorage": ("FracEmStorage", ("region", "animal_mitt", "gas")),
    "FracEmAppl": ("FracEmAppl", ("region", "animal_mitt", "gas")),
    "EmFracFert": ("EmFracFert", ("region", "gas", "fertiliser")),
    "ReducEmHouse": ("reducEmHouse", ("region", "animal_mitt", "gas", "tech_class")),
    "ReducEmStorage": ("reducEmStorage", ("region", "animal_mitt", "gas", "tech_class")),
    "ReducBio": ("reducBio", ("region", "animal_mitt", "gas")),
    "NN_CorrFertFactDeviation": ("NN_CorrFertFactDeviation", ("region", "fertiliser", "year")),
    "bNumAniRAINS": ("bNumAniRAINS", ("region", "animal_mitt", "year")),
    "FracUseFert": ("FracUseFert", ("region", "fertiliser")),
    "rLFrest": ("rLFRest", ("region", "item")),
    "rLFManureBasis": ("rLFManureBasis", ("region", "animal_mitt")),
    "rLFManureND": ("rLFManureND", ("region", "animal_mitt")),
    "rCorrND": ("rCorrND", ("region", "item")),
    "CorrND": ("CorrND", ("region", "item")),
    "FracNVZNuts2": ("FracNVZNuts2", ("region",)),
    "ScalarArray": ("ScalarArray", ("item",)),
    "factRunStor": ("p_factRunStor", ("manure_system", "tech_class", "storage_type")),
    "fracStorType": ("p_fracStorType", ("region", "manure_system", "storage_type")),
}
_KEEP_CASE = {"region", "year"}


def read_miterra_inputs(folder: Path = AMMONIA, names=None) -> dict:
    """{CAPRI's parameter: {key tuple (or the region / item alone for one key column): value}} of MITERRA's tables."""
    out = {}
    for name in (names or TABLES):
        stem, cols = TABLES[name]
        table = {}
        with open(folder / f"{stem}.csv", newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                key = tuple(row[c] if c in _KEEP_CASE else row[c].upper() for c in cols)
                table[key[0] if len(key) == 1 else key] = float(row["value"])
        out[name] = table
    return out
