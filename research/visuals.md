# Visual system — The Human Condition Index

Working note, 20 December 2026. It records the owner's direction of that date: many visuals,
each aimed at the point being explained, with the look chosen between a formal corporate look
and a photorealistic one. The choice made here is the **formal corporate look** for the interior.
The cover remains a separate art decision.

## The choice

The interior looks like a serious report: white page ground, ink text, a small flat palette,
vector diagrams and data exhibits drawn from the repository's own data. Photorealism is rejected
for the interior for three reasons.

1. Every visual has a job in this book — to show a definition, a baseline, a decomposition, an
   uncertainty band or a sensitivity. A photograph cannot show a no-AI counterfactual or a
   richness line; it would be decoration in a book whose authority rests on not decorating.
2. Photorealistic images of "AI and society" are generic by construction and would invite the
   reading that the book is illustrative rather than measured.
3. Worked examples must compare a country, a state, a county, a province and an office on the
   same visual grammar. Only a diagrammatic system does that at every scale.

## Difference from the earlier title

The interior of *The Rank Equality* uses an ivory page ground, an oxblood accent and an Alegreya
text face. This book uses a white page ground, an ink and cobalt palette, a sand tone for the
baseline, and a sans-led text face: no ivory, no oxblood, no Alegreya. Flat colour, hairline
rules and no gradients or 3D follow standard report practice and are not a quotation of the
earlier title.

## Palette

| Role | Colour | Hex | Used for |
| --- | --- | --- | --- |
| Ink | near-black | 14181D | text, axes, hairlines |
| Slate | cool grey | 5A6470 | secondary labels, notes, grid |
| Index blue | cobalt | 1F4E9C | the Index; values with AI |
| Baseline sand | warm grey | C8BFA8 | the no-AI baseline, reference lines, bands |
| Positive | deep teal | 136F63 | effects and terms above zero |
| Negative | vermilion | B4472E | effects and terms below zero; warnings |
| Ground | white | FFFFFF | page and figure ground |

Colour is never the only carrier of meaning: sign is also carried by position above or below a
zero rule, by line style, and by a label. Every exhibit is checked in greyscale.

## Figure families

| Family | Purpose | Forms | Where used |
| --- | --- | --- | --- |
| Definition diagrams | Show a term before it is used in arithmetic | the unit and its boundary; the baseline; the three channels; the odds of poverty; the richness line at twice the median; the wellbeing multiplier; the horizon and discounting | Part I, once per term |
| Data exhibits | Show the arithmetic and its uncertainty | decomposition bar; baseline and with-AI dumbbell; counterfactual band; sensitivity grid; distribution strip with the median and the 2x line; small multiples across units | analytical chapters |
| Unit cards | Present one worked example on one page | locator, headline number and band, channel decomposition, five-indicator dumbbell, sensitivity strip, missing-input flags, decision box | every worked example |
| Comparison panels | Place the Index among existing instruments | measurement-gap diagram; two-requirements matrix; exposure-adoption funnel | Part I and the counterfactual chapter |
| Identification diagrams | Show how the baseline is constructed and where it fails | design schematics; assumption list; failure cases | counterfactual chapter |
| Quantum exhibits | Show the model's objects without asserting physics | condition-class grid; diagonal and off-diagonal density matrix; unitary control; full versus diagonal-truncated fit | quantum chapters |

## Conventions

- Every data exhibit carries the no-AI baseline; where the baseline is assumed, the assumption is
  printed on the figure.
- A one-line reading note in plain language sits above each data exhibit, stating what to look
  at; the caption below carries the title, series, year and definitions.
- Uncertainty is always drawn: bands, intervals or scenario ranges, never a bare point where a
  band exists.
- Scales are shared across units wherever units are compared; where they are not, the figure
  says so.
- No 3D, no gradients as data, no pictograms as quantities, no stock photography, no red-green
  pairing as the only contrast.
- Figure numbers are chapter-based (Figure 4.2); every figure is referred to in the text; no
  figure carries a number that is not in `data/` and the source ledger.
- Titles are noun phrases; a figure title never asks a question.

## The unit card

The card is the standard page for every worked example, on both sides. It holds the unit's
locator (a map for a geographic unit, a boundary diagram for an office), the effect with its
band, the three-channel decomposition, the five indicators against baseline, the sign across the
sensitivity grid, the missing-input flags, and the decision box. The same layout serves a country
and an office, so a reader can put two cards side by side and compare like with like. Every
figure on the card comes from the same data file as the example's text.

## Production

- Every figure is generated by a script in `code/` from data in `data/`; no figure is
  hand-edited after generation. Print files are vector (SVG or PDF) unless an element requires
  an image.
- Type sizes and rules in figures match the interior; figure text is no smaller than the small
  print of the book; figure widths fit the 6 x 9 in text block.
- The system is frozen after the first three real exhibits are printed and checked in colour and
  greyscale.
- Indicative count: 6 to 8 definition diagrams; one unit card for each of the 18 to 23 worked
  examples; 4 to 6 quantum exhibits; 4 to 6 maps; comparison and identification panels as the
  outline requires; further data exhibits in the analytical chapters. Order of 50 to 70 interior
  figures in all. The final list is fixed at outline.

## Open items

- Fix the text face and figure fonts with the build: sans-led, not Alegreya.
- Confirm the palette on the printer's proof and in the greyscale test.
- Check figure sizes against the chosen LaTeX text block.
- Build the figure pipeline when the first real series are in `data/`.
- Decide the cover art separately; nothing in this note binds it.
