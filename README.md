# The Human Condition Index

**A Quantum Model of Whether Artificial Intelligence Is a Net Positive for Humanity**

Gerald Enrique Nelson Mc Kenzie · Tico Internet LLC · 2026 First Edition ·
Apache License 2.0 · DOI `10.5281/zenodo.25469491`

> **Status: first pass.** The model note is written (`research/model.md`); the research,
> the outline, the manuscript, the code and the covers follow. The DOI above is reserved
> and does not yet resolve.

## The idea

Any bounded human population — a country, a state, a county, a district, a firm, an office —
gets one index of what artificial intelligence has done to the condition of the people
inside it. No AI is the neutral case. The book's question is the sign of that effect, per
unit, not a premise: an AI deployment earns a positive mark only by the human condition it
delivers.

The Index has three channels — poverty (the odds of being out of poverty), the distribution
(the change in the share of people above twice the unit's median) and the wellbeing gained
(leisure hours, real earnings, productivity, life satisfaction, social trust). It is read
through a quantum-probability model of the population's condition: a state over condition
classes, a Born-rule weight for the shares, an operator for the condition, AI as a control.
The formalism is declared as a model, not as physics.

Worked examples are planned on two sides: the larger countries, states and counties, provinces
drawn by a recorded random rule, and organisational units such as a corporate office, a
department, a plant or a public-service office. Every chapter and every example closes with a
decision box that states the meaning for a decision maker, what would change it, and what the
Index cannot say.

## The repository

| path | what it holds |
| --- | --- |
| `source/` | the book: `identity.tex` now; the LaTeX scaffold, front and back matter and chapters later |
| `research/` | `model.md`, `examples.md`, `visuals.md`, `research_log.md`, `corrections.md`, `title_candidates.md`, and later the source ledger |
| `code/` | the model, later: the index computation, standard-library Python |
| `data/` | the computed tables the book prints, later |
| `figures/`, `art/` | figures and cover art, later |
| `build/` | the build and its gates, later |
| `output/` | the built PDF, later |

## Build

Not yet: the pipeline and its gates are set up with the manuscript.
