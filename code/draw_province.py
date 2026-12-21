#!/usr/bin/env python3
"""Draw the province example by the recorded random rule.

Pool: the first-level units of the countries of the worked-example set other than the
United States, whose unit lists the repository records in data/provinces/.  The list of
countries in the pool is the countries/ directory listing, so the pool is a file in the
repository and not a claim in the text.

Rule: sha256 of the seed material as UTF-8, first twelve hex digits as integer n.
  country = pool[n mod len(pool)]
  unit    = units_of(country)[(n // len(pool)) mod len(units)]
"""
import hashlib
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROV = ROOT / "data" / "provinces"
MATERIAL = ("The Human Condition Index|province draw|pool v1|"
            "data/provinces|20 December 2026")


def main():
    pool = sorted(p.stem for p in PROV.glob("*.csv"))
    h = hashlib.sha256(MATERIAL.encode("utf-8")).hexdigest()[:12]
    n = int(h, 16)
    country = pool[n % len(pool)]
    units = [u.strip() for u in (PROV / (country + ".csv")).read_text(encoding="utf-8").splitlines() if u.strip()]
    unit = units[(n // len(pool)) % len(units)]
    rec = {"seed_material": MATERIAL, "seed_hex": h, "seed_integer": n,
           "pool": pool, "pool_size": len(pool), "country": country,
           "country_index": n % len(pool), "unit_count": len(units),
           "unit": unit, "unit_index": (n // len(pool)) % len(units),
           "note": "one draw; replacements only if the drawn unit fails the data test, "
                   "and a failure would be recorded here"}
    out = ROOT / "research" / "province_draw.json"
    out.write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(rec, indent=2))


if __name__ == "__main__":
    main()
