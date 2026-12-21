# Research log — The Human Condition Index

Chronological decision record. Newest at the bottom.

## 20 December 2026

- Direction fixed by the owner: a Tico Internet LLC title on the Human Condition Index, a
  quantum model of whether artificial intelligence is a net positive or a net negative for
  humanity. Reserved DOI `10.5281/zenodo.25469491` (not yet published; doi.org 404s until
  the owner publishes the record).
- The owner's first formula: `Human Condition Index = Total Population Percentage / Population in Poverty Percentage * (Wealth Distribution) Squared / Exponential Intelligence Gained`.
- Clarifications from the owner, 20 December 2026: the unit is any bounded human population
  (country, state, county, district, firm, office), the same formula at every level; no AI is
  the neutral environment; "intelligence gained" is the change in wellbeing and societal norms
  (fewer hours, more productivity, more earnings); the sign of AI's effect is the book's
  result; "wealth distribution" is the direction (more rich, less poor is positive); the model
  is novel and quantum-like — a wave function of the population's condition.
- Four decisions, 20 December 2026: wellbeing gained multiplies the Index; the distribution
  term is the change against the no-AI baseline; the wave function is a formal
  quantum-probability model declared as a model; "maximum utility" is the best effect
  achievable over feasible policies.
- Six further choices: the poverty line depends on the unit; the richness line is twice the
  unit's median; the wellbeing indicators are equally weighted among those that apply; the
  horizon is 2030; the Index is normalised to be computable at every level, with worked
  examples; the title.
- Title: the owner's working title *The Human Condition Index in the Age of AI*, with a
  subtitle to carry the quantum and an invitation to improve both. Chosen: **The Human
  Condition Index** — *A Quantum Model of Whether Artificial Intelligence Is a Net Positive
  for Humanity* (see `research/title_candidates.md`). One line in `source/identity.tex`
  changes it.
- `research/model.md` written: the first formal reading of the formula with the owner's
  decisions; six open items listed for the research phase.
- Repository scaffolded locally; the GitHub repository is not yet created, and the
  `\bookRepository` line in the identity file is left commented until it is.

## 20 December 2026 (evening)

- Direction from the owner on the worked examples and the reader contract: examples where possible
  from the larger countries, from states and counties, and from provinces of countries chosen by a
  recorded random rule; the organisational side included — a corporate office or any other bounded
  area such as a department, a plant or a public-service office; method at doctoral standard; a
  takeaway box with the meaning in every chapter and every worked example so that decision makers
  can use the result; the book treated as consequential for how AI is handled.
- `research/examples.md` written: the two-sided example set, the random-draw pool and seed rule,
  the series required at each level, what every worked example prints, the decision-box standard,
  the doctoral standard, and the open items.
- `research/model.md` updated: worked examples on the geographical side (country, state or
  province, county) and on the organisational side (a corporate office and two other bounded
  areas).
- The abbreviation "HCI" still stays out of the book text (it collides with human-computer
  interaction); "the Index" and I_u(t) are used.

- Direction from the owner on visuals, 20 December 2026: many visuals, each aimed at the point
  being explained; the look to be chosen between a formal corporate look and a photorealistic
  one. Chosen: the formal corporate look for the interior (white ground, ink and cobalt with a
  sand baseline tone, vector diagrams and data exhibits); photorealism not used in the interior,
  the cover left as a separate art decision.
- `research/visuals.md` written: the choice and its reasons, the difference from the earlier
  title's ivory and oxblood interior, palette, six figure families, figure conventions, the
  unit-card layout, the production rules, an indicative count of 50 to 70 interior figures, and
  the open items.
- `research/examples.md` updated: every worked example prints a unit card with its decision box.

## 20 December 2026 — repository and DOI

- GitHub repository created and pushed: https://github.com/lordxmen2k/The-Human-Condition-Index
  (public, Apache-2.0, description carries the DOI). The local history is pushed to `main`.
- `source/identity.tex`: `\bookRepository` uncommented with the repository address; the DOI
  is used as the book's DOI, with the owner's instruction of 20 December 2026 to use it with
  confidence. The Zenodo record remains the owner's to publish.

## 21 December 2026 — the book built

- `research/source_ledger.md` written: 36 rows verified on 20 December 2026, with the notes on
  the conflicts (809 against 807 metrics; the productivity range by method; the IDB simulation
  against its press coverage).
- `research/outline.md` written: seven parts, twenty-one chapters, each with its sections,
  figures, boxes and sources; the length target lowered to 1,200–1,900 words a chapter as the
  chapters were written.
- The manuscript written: `source/main.tex`, `frontmatter.tex`, `body.tex`, `backmatter.tex`
  and `chapters/ch01..ch21.tex` (38,244 words of prose). `source/preamble.tex` extends the
  decision-brief design with the status flags, the unit-card environment, the reading note and
  the chart house style.
- `code/index.py` written and run: the arithmetic of the book (odds, the floor, the Index, the
  effect, the standardisation, the break-even) and `data/countries.csv` from the World Bank
  extract of 20 December 2026.
- `code/draw_province.py` written and run: the pool of first-level units of the seven countries
  other than the United States (Bangladesh, Brazil, China, India, Indonesia, Nigeria, Pakistan),
  seed material recorded, drawn country Pakistan and unit Islamabad Capital Territory. The draw
  was kept as drawn; the record says the unit is a federal capital territory.
- `code/draw_cover.py` written and run: cover style **blueprint** at attempt 0, no collision
  with the styles already printed in the series.
- Covers built: `build/make_art.py` draws the blueprint plates, `source/cover_front.tex` and
  `cover_back.tex` set the type over them, `build/make_covers.sh` compiles and previews them.
- The build written: `build/check_manuscript.py`, `build/verify.py`, `build/build.sh`. The
  finished book is 151 interior pages plus two cover leaves and passes verify.
- `research/HOUSE_STYLE.md` and `research/WRITER_PACK.md` written; `README.md`,
  `BUILD_NOTES.md` and `ZENODO_METADATA.md` written.
- The standstill on the answer is the finding: the sign is not measured for any population, and
  Part VI's cards print the band that contains zero for every unit.
