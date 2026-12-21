# Build notes — The Human Condition Index

## What the build does

1. `code/index.py` recomputes `data/countries.csv` from the World Bank API extract and prints
   the measured table (odds, log odds, the fall in the share that $E=0$ requires).
2. `code/draw_province.py` re-runs the province draw and rewrites `research/province_draw.json`.
3. `build/check_manuscript.py` gates the 21 chapters: chapter and label, lead, three sections,
   a finding or caveat box, a decision box with its four parts, four index entries, a citation
   that is a row of the source ledger, 1,150 words of prose, no banned string, unique labels.
4. The word count is taken from the book's own source and written into `source/generated.tex`
   with the page count, which is iterated to a fixed point through `\bookPages` and
   `\bookWords`.
5. `build/verify.py` checks the finished PDF: LaTeX errors, undefined references, overfull
   hboxes above 25 pt, missing characters, warnings in the log (must be zero), 432 × 648 pt
   trim, embedded fonts, stray control sequences and "??" in the text, at least 21 decision
   boxes, the PDF outline against the table of contents, and the safe area of every word on
   every page.

## As built

- 151 interior pages plus two cover leaves; 38,244 words of prose; 21 chapters in seven parts;
  24 figures, 4 tables, 7 unit cards, 26 decision boxes (10 findings and 13 caveats), an index,
  two data appendices, a glossary and 36 numbered references.
- Interior style: the decision brief (white ground, ink and cobalt, sand baseline), Archivo
  text and display, Source Code Pro code, XITS Math — visibly unlike *The Rank Equality*'s
  ivory and oxblood.
- Cover: blueprint, drawn at attempt 0; front and back are different plates in one system.
- The province draw returned a federal capital territory rather than a province; the record says
  so and the card prints every input as specimen.

## What is declared specimen

Every input on the four geographic cards except the country's poverty share and population is
specimen, and all inputs on the three office cards are specimen, because no named payroll with
written consent and no sub-national series for the five indicators were entered in the ledger
for this edition. The cards demonstrate the arithmetic, the floor and the missing-indicator
rule; they carry no finding about any unit.

## Known limits

- The quantum model's coherence is not estimated; no data in the record identify it, and
  Chapter 13 states the test as a requirement rather than a result.
- The wellbeing standardisation (proportional changes) is one choice among several; the
  sensitivity grid varies the weights, the elasticities, the richness multiple, the median rule
  and the discount factor, and the book says the standardisation is not varied.
- The poverty channel near zero is bounded by the floor of Chapter 5 (the larger of one person
  in the unit and half the last printed digit of the series); the book prints the bound and the
  consequence rather than a value.
- The state, county and province cards use populations printed as specimen; no Census API key
  was available to this edition for the sub-national series.
