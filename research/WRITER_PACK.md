# Writer pack — the chapter contract

The contract every chapter of this title keeps. It is short on purpose: the gates in
build/check_manuscript.py enforce the mechanical parts and this file records the rest.

## Shape

1. \chapter{...} \label{ch:NN} and a \chapterlead of three to five sentences: what the chapter
   does, what it uses, what it concludes.
2. Between three and seven \section commands, in the outline's order.
3. One or more \begin{findingbox} or \begin{caveatbox}, and one \begin{decisionbox} with its
   four parts: \textbf{What this means.}, \textbf{The decision.}, \textbf{What would change it.},
   \textbf{The limit.}
4. At least four \idx terms, at least one \src{n} from research/source_ledger.md, and at least
   1,150 words of prose.
5. No \chapter*, no "HCI", no TODO or placeholder, no reference to how the book was made.

## Voice

- Claims are typed: definition, assumption, measured fact with its source, model result,
  inference. A sentence that does neither defines nor sources nor infers is cut.
- Numbers are dated and given a unit. A poverty share carries its line and year; an estimate
  carries its method; a simulation is called a simulation.
- The strongest objection to the chapter's claim is stated and answered or conceded.
- Every decision box carries only what the chapter prints, and recommends only what the chapter
  supports. Where the band contains zero the first sentence says the sign is not identified.
- The prose does not forecast the technology, does not recommend regulation, and does not use
  the sign of the effect as a premise.

## Honesty rules

- A number that is assumed is marked specimen wherever it appears in a card, and the chapter
  says what the arithmetic is for.
- An exposure estimate is never printed as an effect; a benchmark rate is never printed as a
  share of people; a firm-level productivity gain is never printed as a population's gain.
- Where the record disagrees with itself (the 809 against 807 metrics of ImpactBench; the range
  of productivity estimates by method; the IDB simulation against its press coverage) the
  disagreement is printed rather than smoothed.

## Terminology

- The Index, never "HCI"; the effect against baseline $E_u$; the no-AI baseline $I_u^0$; the
  unit $u$; the horizon 2026 to 2030; the richness line at twice the unit's median; the five
  indicators (leisure hours, real earnings, productivity per hour, life satisfaction, social
  trust); the condition classes of the quantum model.
- The quantum model is "a formal probability model" and "a model", never a claim about physics.
