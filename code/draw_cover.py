#!/usr/bin/env python3
"""Draw the cover style for this title from the fourteen-style pool.

Rule (as recorded for the series): sha256 of the seed material as UTF-8, the first
twelve hex digits read as an integer n; the pool is shuffled with
random.Random(n); the drawn style is the item at index n mod len(pool).  If the
draw lands on a style already printed in the series, the draw is repeated over the
styles not yet printed, with the material suffixed by "|redraw-1|unused styles only".
"""
import hashlib, json, pathlib, random

POOL = ["watercolour", "Swiss", "blueprint", "holographic", "vaporwave",
        "minimalist geometric", "retro sci-fi pulp", "woodcut", "isometric 3D",
        "paper-cut layers", "vintage NASA poster", "cyberpunk neon", "art deco",
        "ink and line art"]

USED = {"isometric 3D", "vintage NASA poster", "ink and line art", "woodcut",
        "vaporwave", "watercolour", "paper-cut layers"}

TITLE = "The Human Condition Index"
SUB = ("A Quantum Model of Whether Artificial Intelligence Is a Net Positive "
       "for Humanity")
MATERIAL = ("10.5281/zenodo.25469491|" + TITLE + "|" + SUB +
            "|Gerald Enrique Nelson Mc Kenzie|Tico Internet LLC|2026 First Edition")


def draw(material, pool):
    h = hashlib.sha256(material.encode("utf-8")).hexdigest()[:12]
    n = int(h, 16)
    order = list(pool)
    random.Random(n).shuffle(order)
    return h, n, order, order[n % len(order)]


def main():
    h, n, order, style = draw(MATERIAL, POOL)
    draws = [{"attempt": 0, "status": "superseded" if style in USED else "active",
              "seed_material": MATERIAL, "seed_hex": h, "seed_integer": n,
              "pool_size": len(POOL), "pool": POOL, "draw_order": order,
              "drawn_index": n % len(POOL), "drawn_style": style,
              "collision_with_used_styles": style in USED}]
    if style in USED:
        draws[0]["status"] = "superseded"
        draws[0]["superseded_because"] = (
            "%s is already printed in the series; the standing rule is that every title "
            "is drawn from the styles not yet printed" % style)
        draws[0]["superseded_on"] = "21 December 2026"
        unused = [s for s in POOL if s not in USED]
        m2 = MATERIAL + "|redraw-1|unused styles only"
        h2, n2, order2, style2 = draw(m2, unused)
        if style2 in USED:
            raise SystemExit("redraw collided again; record a third attempt")
        draws.append({"attempt": 1, "status": "active",
                      "constraint": "styles not yet printed in the series: " +
                                    ", ".join(unused),
                      "seed_material": m2, "seed_hex": h2, "seed_integer": n2,
                      "pool_size": len(unused), "pool": unused,
                      "draw_order": order2, "drawn_index": n2 % len(unused),
                      "drawn_style": style2})
        style = style2
    rec = {"title": TITLE, "subtitle": SUB,
           "note_on_title": "The owner chose the title and subtitle before this draw; the "
                            "seed material is the reserved DOI, the title, the subtitle and "
                            "the imprint, so the draw stands for the title as fixed.",
           "seed_rule": "sha256 of the seed material as UTF-8, first 12 hex digits read as "
                        "integer n; the pool shuffled with Python random.Random(n); drawn "
                        "style is the item at index n mod len(pool). attempt 1 (redraw after "
                        "collision): same rule on the redraw material over the styles not yet "
                        "printed in the series.",
           "drawn_style": style, "active_attempt": draws[-1]["attempt"], "draws": draws}
    out = pathlib.Path(__file__).resolve().parent.parent / "research" / "cover_draw.json"
    out.write_text(json.dumps(rec, indent=2) + "\n", encoding="utf-8")
    print("drawn style:", style, "| attempt", draws[-1]["attempt"])
    for d in draws:
        print("  attempt %d: %s (index %d, hex %s) %s" %
              (d["attempt"], d["drawn_style"], d["drawn_index"], d["seed_hex"], d["status"]))


if __name__ == "__main__":
    main()
