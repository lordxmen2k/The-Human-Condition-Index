#!/usr/bin/env python3
"""The Human Condition Index: the arithmetic of the book.

Every number the book prints beside a measured input comes from data/*.json in
this repository, extracted from the World Bank API on 20 December 2026
(research/source_ledger.md, row 35).  Every number that is an assumption is
labelled specimen in the manuscript.  The functions below are the ones the
chapter text writes out.

Definitions
-----------
p     share of the unit's people below the stated poverty line
r     share of the unit's people above the richness line (twice the unit's median)
W     r - r0, the change in that share against the no-AI baseline
g     mean of the standardised changes in the five wellbeing indicators
      s_i = (x_i - x_i0) / x_i0 over the indicators that apply
I^0   (1 - p0) / p0
I     (1 - p) / p * (1 + W)^2 * exp(g)
E     ln(I / I^0) = ln(p0 / p) + 2 ln(1 + W) + g
"""
from __future__ import annotations

import csv
import json
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

INDICATORS = ("leisure", "earnings", "productivity", "satisfaction", "trust")


def odds(p: float) -> float:
    """Odds of being out of poverty, (1 - p) / p."""
    if not 0.0 < p < 1.0:
        raise ValueError("p must lie strictly between 0 and 1: %r" % (p,))
    return (1.0 - p) / p


def p_effective(p: float, n: int, resolution: float = 0.0) -> float:
    """The poverty share as the index enters it.

    The odds (1 - p) / p are undefined at p = 0.  Two limits are real:
    one person in the unit is the smallest non-zero share the unit can
    express, 1 / n; and the series' own reporting resolution, half the last
    printed digit, is the smallest non-zero share the series can distinguish.
    The entry share is the larger of the measured share and those two floors.
    """
    floors = [1.0 / n]
    if resolution > 0:
        floors.append(resolution)
    return max(p, max(floors))


def index(p: float, w: float, g: float) -> float:
    """The Index at a point of time."""
    return odds(p) * (1.0 + w) ** 2 * math.exp(g)


def baseline(p0: float) -> float:
    """The no-AI baseline: the same odds, no distribution change, no wellbeing gain."""
    return odds(p0)


def effect(p0: float, p: float, w: float, g: float) -> float:
    """The effect against the no-AI baseline, in log ratio."""
    return math.log(p0 / p) + 2.0 * math.log(1.0 + w) + g


def terms(p0: float, p: float, w: float, g: float) -> dict:
    """The three terms of E, so that their sum is E."""
    return {"poverty": math.log(p0 / p),
            "distribution": 2.0 * math.log(1.0 + w),
            "wellbeing": g}


def standardise(changes: dict) -> tuple[float, list[str]]:
    """The mean of the standardised changes over the indicators that apply.

    changes maps an indicator name to the pair (baseline value, with-AI value).
    Indicators set to None are missing; the weights are re-divided equally over
    the rest and the missing names are returned so the book can print them.
    """
    vals, missing = {}, []
    for name in INDICATORS:
        pair = changes.get(name)
        if pair is None or pair[0] in (None, 0):
            missing.append(name)
            continue
        x0, x1 = pair
        vals[name] = (x1 - x0) / x0
    if not vals:
        raise ValueError("no indicator applies to this unit")
    g = sum(vals.values()) / len(vals)
    return g, missing


def weighted_total(effects: dict) -> float:
    """Population-weighted effect over units: sum of N_u E_u."""
    return sum(n * e for n, e in effects.values())


def best_path(e_by_year: dict, delta: float) -> float:
    """The discounted sum of E from 2026 to 2030 for one policy path."""
    return sum(delta ** (t - 2026) * e for t, e in sorted(e_by_year.items()))


def breakeven_p0(p: float, w: float, g: float) -> float:
    """The baseline poverty share at which E = 0 for given W and g."""
    return p * math.exp(-(2.0 * math.log(1.0 + w) + g))


def countries():
    """The eight countries of the worked-example set, with measured inputs."""
    pov = {x["countryiso3code"]: (x["value"], x["date"])
           for x in json.loads((DATA / "wb_poverty.json").read_text())[1]
           if x["value"] is not None}
    pop = {x["countryiso3code"]: (x["value"], x["date"])
           for x in json.loads((DATA / "wb_pop.json").read_text())[1]
           if x["value"] is not None}
    names = {"IND": "India", "CHN": "China", "USA": "United States",
             "IDN": "Indonesia", "PAK": "Pakistan", "NGA": "Nigeria",
             "BRA": "Brazil", "BGD": "Bangladesh"}
    rows = []
    for iso, name in names.items():
        p, pyear = pov[iso]
        n, nyear = pop[iso]
        rows.append({"iso": iso, "name": name, "p": p / 100.0, "p_year": pyear,
                     "n": int(n), "n_year": nyear})
    rows.sort(key=lambda r: -r["n"])
    return rows


def main():
    rows = countries()
    out = DATA / "countries.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["iso", "name", "population", "pop_year", "poverty_share",
                     "pov_year", "poverty_line"])
        for r in rows:
            wr.writerow([r["iso"], r["name"], r["n"], r["n_year"],
                         "%.4f" % r["p"], r["p_year"],
                         "USD 3.00 a day, 2021 PPP"])
    print("countries ->", out)
    print()
    print("country            p      year   N             odds      ln odds")
    for r in rows:
        print("%-18s %5.1f%% %6s  %12s  %8.1f  %7.3f" %
              (r["name"], 100 * r["p"], r["p_year"], format(r["n"], ","),
               odds(p_effective(r["p"], r["n"], 0.0005)),
               math.log(odds(p_effective(r["p"], r["n"], 0.0005)))))
    # the floor for the two measured zeros and near-zeros
    print()
    for r in rows:
        pe = p_effective(r["p"], r["n"], 0.0005)
        if pe != r["p"]:
            print("%s: measured %.1f%% enters at %.4f%% (floor), odds %.1f"
                  % (r["name"], 100 * r["p"], 100 * pe, odds(pe)))
    # a specimen card for the United States, to check the arithmetic by hand
    print()
    p0, p, w, g = 0.013, 0.011, 0.020, 0.015
    print("USA specimen: E = %.4f, I/I0 = %.4f" % (effect(p0, p, w, g), math.exp(effect(p0, p, w, g))))
    print("terms:", {k: round(v, 4) for k, v in terms(p0, p, w, g).items()})
    print("breakeven p0 for p=0.011, W=0.02, g=0.015: %.4f" % breakeven_p0(p, w, g))


if __name__ == "__main__":
    main()
