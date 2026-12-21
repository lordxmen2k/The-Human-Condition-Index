# House style — The Human Condition Index

The interior style of this title, fixed with the first edition. It is a different style from
*The Rank Equality* (ivory ground, oxblood accent, Alegreya) and must not drift back toward it.

## Ground and palette

| Role | Colour | Hex | Used for |
| --- | --- | --- | --- |
| Page ground | white | FFFFFF | every page |
| Ink | 14181D | body text, axes, hairlines |
| Slate | 5A6470 | secondary text, running labels, caption notes |
| Cobalt | 1F4E9C | the Index, chapter labels, rules, links, decision boxes |
| Cobalt deep | 15356B | unused at present; held for emphasis |
| Sand | C8BFA8 | the no-AI baseline, second rules, reference lines |
| Panel | F4F2EC | finding boxes, table headers |
| Panel blue | EDF1F7 | decision boxes |
| Teal | 136F63 | effects above zero, findings |
| Vermilion | B4472E | effects below zero, caveats, missing status |
| Hair | D9D5CB | table rules, figure gridlines |

Colour never carries meaning alone: every sign is also printed as a word or a position, and the
status flags are printed as words, not as coloured dots.

## Type

- Text and display: **Archivo** (TeX Live OTF, SIL OFL). Display is SemiBold; labels are
  Medium with letter-spacing on the covers.
- Code: **Source Code Pro** (SIL OFL).
- Mathematics: **XITS Math** (SIL OFL).
- Chapter openers: label "CHAPTER NN" in cobalt 9.6 pt, title in display 21 pt, ink rule over
  sand rule.
- Part openers: "PART N" in cobalt, title in display 26 pt, ink rule, then the part account in
  small text.
- Section: display 12.2 pt; subsection: Medium bold 10.2 pt in slate.

## Page and folios

6 × 9 in trim; inner margin 0.80 in, outer 0.60 in, top 0.78 in, bottom 0.72 in. Roman folios
in the front matter, arabic in the body. Running head: short title on the verso in slate caps,
chapter number and title on the recto in cobalt. Nothing on part and chapter opening pages.

## Boxes

- **Finding** — panel ground, 2.2 pt teal left rule, label in teal caps.
- **Caveat** — white ground, 1.8 pt vermilion left rule.
- **Decision box** — panel blue ground, 2.6 pt cobalt left rule, label "DECISION BOX" in cobalt;
  four parts in a fixed order: what this means, the decision, what would change it, the limit.
  Decision boxes are set unbreakable so the four parts always print on one page.
- **Unit card** — white ground, 2.6 pt cobalt left rule, header line "unit — level, boundary",
  then the inputs table (input, value, date and source, status), then the decomposition, sign,
  missing and privacy lines. Unbreakable: a card is never split across pages.

## Status flags

\statusMeasured (teal), \statusDerived (cobalt), \statusSpecimen (slate), \statusMissing
(vermilion), always as a word in the last column of the inputs table.

## Figures

Drawn in TikZ/pgfplots inside the chapter files, from the coordinates computed by code/index.py
and from the ledger's figures; the cover plate is drawn by build/make_art.py. Thin axes, no
gridline furniture, tick labels 6.6 pt in slate, legend fonts 6.6 pt, series in cobalt, slate
and sand, positives in teal, negatives in vermilion. A short reading note in slate sits below
each data exhibit, between the figure and its caption. Every figure is either measured from a
ledger row or declared illustrative in its caption.

## Covers

Style drawn for this title: **blueprint** (research/cover_draw.json, attempt 0, first draw, no
collision). White line on a ground of Prussian blue (163A5F), a 0.17 in drawing grid, a double
sheet frame with corner ticks, and three exhibit drawings on the front (odds curve; the state of
a unit as a 3 × 3 matrix; the effect against baseline) and one on the back (the three channels as
three traces). The type is set over the plate in LaTeX in Archivo; the plate carries the figure
labels and tick numbers. Front and back are different plates with the same system.
