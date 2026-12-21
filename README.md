# The Human Condition Index

**A Quantum Model of Whether Artificial Intelligence Is a Net Positive for Humanity**

Gerald Enrique Nelson Mc Kenzie · Tico Internet LLC · 2026 First Edition ·
Apache License 2.0 · DOI [10.5281/zenodo.25469491](https://doi.org/10.5281/zenodo.25469491)

## The book

Any bounded human population — a country, a state, a county, a province, a firm, an office —
gets one index of what artificial intelligence has done to the condition of the people inside
it, measured against the same population without it. No AI is the neutral condition. The sign
of the effect is the result: a deployment earns a positive mark only by the condition it
delivers.

The Index has three channels: the odds of being out of poverty; the change in the share of
people above a richness line set at twice the unit's own median; and a wellbeing gain from
five indicators — leisure hours, real earnings, productivity per hour, life satisfaction,
social trust — equally weighted among those that apply, with the weights re-divided and the
missing indicators printed when a series does not exist.

The quantum model the title names is a declared probability model of a population of condition
classes: shares on the diagonal of a density matrix, coherences off it, condition as a diagonal
observable, artificial intelligence as a unitary control. It adds one testable object to a
classical model of the same shares, and Chapter 13 states in advance the test that would reduce
it to decoration.

**The verdict at the facts date (20 December 2026):** the sign of the net effect is not
measured for any population. The record holds levels, exposure and adoption, and an effect
estimate for productivity at the firm level; it holds no effect estimate for the poverty share,
the distribution or trust at any level. The book is the instrument that would measure it, seven
worked examples carrying it to every scale, and the statement of what would settle it.

## What is in the repository

| path | what it holds |
| --- | --- |
| `source/` | the book: `main.tex`, `preamble.tex` (the decision-brief design), `identity.tex`, `frontmatter.tex`, `body.tex`, `backmatter.tex`, `chapters/ch01..ch21.tex`, the two covers and `generated.tex` (written by the build) |
| `research/` | `source_ledger.md` (36 rows, the book's only source of truth), `outline.md`, `model.md`, `examples.md`, `visuals.md`, `HOUSE_STYLE.md`, `WRITER_PACK.md`, `research_log.md`, `corrections.md`, `title_candidates.md`, `cover_draw.json`, `province_draw.json` |
| `code/` | `index.py` (the arithmetic of the book: odds, floor, index, effect, standardisation, break-even), `draw_cover.py`, `draw_province.py` |
| `data/` | `wb_poverty.json`, `wb_pop.json` (World Bank API extract of 20 December 2026), `countries.csv` (written by `code/index.py`), `provinces/` (the first-level unit lists of the province pool) |
| `figures/` | the two cover plates and the two cover PDFs |
| `build/` | `build.sh`, `make_covers.sh`, `make_art.py`, `check_manuscript.py`, `verify.py` |
| `output/` | `The Human Condition Index.pdf` (151 interior pages plus two cover leaves) |
| `fonts/` | Archivo, Source Code Pro, XITS Math (SIL OFL) |

## Build

```sh
sh build/make_covers.sh   # draws the plates and sets the two covers
sh build/build.sh         # gates, word count, the book with its index, page count, verify
```

The build needs XeLaTeX, makeindex, Python 3 with matplotlib and pypdf, and the fonts in
`fonts/`. It rewrites `source/generated.tex` (page and word counts), which the preamble reads,
and it fails if a gate fails: the manuscript check (structure, citations from the ledger, word
floor, banned strings) or the verification of the finished PDF (no errors or warnings, trim
432 × 648 pt, fonts embedded, outline against the contents, decision boxes, safe area of every
word, overfull boxes above 25 pt).

## The two draws

Both are reproducible from the repository.

- **Cover style** (`code/draw_cover.py`, record in `research/cover_draw.json`): sha256 of the
  seed material, first twelve hex digits as an integer, the fourteen-style pool shuffled with
  `random.Random(n)`, the style at index `n mod 14`. Drawn: **blueprint**, first attempt, no
  collision with the seven styles already printed in the series.
- **Province example** (`code/draw_province.py`, record in `research/province_draw.json`): the
  same rule over the seven countries of the worked-example set other than the United States
  whose first-level unit lists are in `data/provinces/`. Drawn: Pakistan, and within it
  Islamabad Capital Territory.

## Licence

The text, the code and the data of this repository are released under the Apache License 2.0.
The typefaces are used under the SIL Open Font License 1.1.
