# Worked examples and decision boxes

Working note, 20 December 2026. It records the owner's direction of that date: worked examples
on two sides — geographical units at country, state or province, and county level, taken where
possible from the larger countries and from provinces of countries drawn by a recorded random
rule, and organisational units at office level, a corporate office or any other bounded area
such as a department, a plant or a public-service office; the method held to a doctoral
standard; and a takeaway box with the meaning in every chapter and every worked example, for
decision makers. Every series named here is a candidate until it is entered in
`research/source_ledger.md` with its edition, year and definition.

## The example set

| Level | Units | Selection rule | Printed |
| --- | --- | --- | --- |
| Country | Large countries, spanning income groups and regions | Population at or above a threshold stated in the chapter | 6 to 8 |
| State | States of the United States | The larger states by population, in one country so the series are comparable | 3 or 4 |
| County | Counties within the chosen states | The largest counties of each chosen state | 3 or 4 |
| Province | First-level units of other countries | Countries and provinces drawn by a recorded random rule; one province per country | 3 or 4 |
| Corporate office | One office, headquarters or site | Named with written consent and verifiable payroll; otherwise declared illustrative with benchmark inputs | 1 |
| Other organisational areas | A department or plant; a public-service office | Chosen for contrast in work and pay structure; named or declared illustrative on the same rule | 2 |

The country, state and county examples are chosen for comparability and for what the series can
support. The province examples are drawn at random for a different reason: a hand-picked set
would invite the objection that the examples were selected for the result. Random selection does
not make the examples a probability sample of provinces, and the chapter says so; it is a guard
against selection on the outcome, not an estimator.

## The pool and the draw

The pool for the province draw is every country with population at or above 20 million that
publishes, for its first-level units, a poverty rate and a median income with a documented
reference date. From the pool, countries are drawn with a seed recorded in the repository, and
within each drawn country one first-level unit is drawn in the same way. A drawn country or unit
that fails the data test is replaced by the next draw, and the failure is recorded rather than
passed over. The pool, the seed and the resulting list are printed in an appendix, so that a
reader can repeat the draw.

## Series required at each level

| Term | Country | State or province | County | Status |
| --- | --- | --- | --- | --- |
| Share below the poverty line | World Bank poverty series and national lines | Census and state statistical office series | Small-area poverty estimates | Candidate; line named with every figure |
| Median and richness line | Household distribution data | Census income series | Census five-year estimates | Candidate; median at each level |
| Share above twice the median | Computed from the same distribution data | Same | Same | Candidate; definition to fix |
| Leisure hours | ILO or national labour force survey | State labour force series | Rarely published | Candidate; expect missing |
| Real earnings | National accounts and labour force survey | Earnings series | Quarterly or annual earnings series | Candidate |
| Productivity per hour | Output per hour from national accounts | State output and hours | Output may exist without hours | Candidate; expect missing |
| Life satisfaction | Gallup World Poll through the World Happiness Report | Not annual at state level | Not published | Candidate; expect missing |
| Social trust | OECD Trust Survey and national surveys | Rarely subnational | Not published | Candidate; expect missing |
| AI exposure and adoption | IMF and Oxford Insights indices | No standard series | No standard series | Counterfactual to be constructed |

The table is the honest part of the plan. At county level the poverty and income series exist
and several of the five wellbeing series do not; the county example will therefore exercise the
missing-indicator rule, and the book prints the re-divided weights rather than filling gaps with
invented numbers.

## The organisational side

The same formula is computed for an organisational unit: a corporate office; a department or a
plant inside a larger firm; a public-service office such as a hospital department, a school or a
registry. The boundary of the unit is part of the definition — payroll, headcount, contractors,
volunteers — and each chapter states which people are inside.

The organisational examples are chosen to contrast in work and pay structure, not for the result.
Where a named unit has given written consent and its payroll can be verified, the example uses
it; otherwise the example is a declared illustrative unit whose inputs come from published sector
benchmarks, labelled illustrative, and not written up as a finding about a real firm.

Three model decisions are forced into the open by the office example. The low-wage line has to be
chosen from a published convention — a national living-wage benchmark, a minimum-wage threshold,
or the statistical office's low-pay threshold — and the example prints the result under at least
two definitions. The odds form of the poverty channel needs its floor or cap when the poverty
share is zero, as it can be in an office of high earners. And the missing-indicator rule does most
of the work, because an internal survey is the only source for life satisfaction and trust and is
often absent.

Privacy is part of the method. No individual record is printed, cells below a stated minimum size
are suppressed and reported as ranges, staff surveys are voluntary and anonymised, and the unit is
named only with consent. A refusal or a missing survey is recorded as missing, not as a neutral
result.

| Term | Series at organisational level | Status |
| --- | --- | --- |
| Share below the low-wage line | Payroll against a named low-wage convention | Candidate; two definitions printed |
| Median and richness line | Internal earnings distribution | Candidate |
| Share above twice the median | Internal earnings distribution | Candidate |
| Leisure hours | Contracted and actual hours from payroll or time records | Candidate |
| Real earnings | Payroll | Candidate |
| Productivity per hour | Output per hour where the unit has a countable output | Expect missing |
| Life satisfaction | Voluntary anonymised staff survey | Expect missing without a survey |
| Social trust | Voluntary anonymised staff survey | Expect missing without a survey |
| AI exposure and adoption | Tools used in the unit, from the unit's own record | Unit record, not an external series |

## What every worked example prints

1. The unit: name, boundary, population and year, and why it is in the set.
2. The inputs: the poverty share and the line; the median; the share above twice the median;
   the five indicators; each with its series, year, definition and source-ledger entry.
3. The baseline: the no-AI path for the unit, the assumption behind it, and what is measured
   rather than projected.
4. The arithmetic: the Index, the effect against baseline, and the decomposition into the
   poverty, distribution and wellbeing terms.
5. The uncertainty: the band on the effect from input uncertainty and from the baseline
   assumption, and which inputs are missing and how the rule handles them.
6. The sensitivity: the sign under the weight grid, the median multiple at 1.5, twice and 2.5
   times the median, the square and the linear form, and the indicator weights.
7. The limits: what this number does not say, including what it does not establish about AI.
8. The unit card and the decision box; the card carries the headline number, the channel
   decomposition, the sensitivity strip and the box on one page (see `research/visuals.md`).

## The decision box

One box closes every chapter and every worked example. It is a distillation, never the first
appearance of a fact, and it carries no number that is not printed in the chapter or example
beside it.

> **What this means.** One sentence on what the result says about the condition of the people in
> the unit.
>
> **The decision.** What choice it bears on and what the number does and does not support.
>
> **What would change it.** The condition under which the sign or the advice flips.
>
> **The limit.** What the Index cannot tell the decision maker.

Length 80 to 160 words. If the sign of the effect falls inside the band, the first sentence says
so. A box never recommends a policy the chapter's evidence does not support. The four parts are
the same in every box, so that a reader who turns to the boxes alone still meets the same
questions in the same order.

## The doctoral standard

- Concepts are defined before use, with notation, and no concept is carried by metaphor alone.
- Claims are typed: definition, assumption, measured fact with source, model result, inference.
- Every quantitative claim carries its source, year, unit and definition; the poverty line and
  the median are named with every figure.
- Uncertainty is shown as a band or a range, not hidden in prose.
- Any counterfactual claim names its assumption and its design; where identification fails, the
  number is labelled illustrative.
- Each chapter names the strongest objection to its claim and answers it or concedes it.
- The printed numbers are produced by the code and the data in the repository.
- Formal results appear where they do work in the argument, not as ornament.

## Open items for the research phase

- Fill the series tables from the source ledger, with edition, year and definition for each series.
- Fix the population threshold for the large countries and the states.
- Write the consent and suppression protocol for named organisational units.
- Choose the two low-wage line conventions printed in the office example.
- State the floor or cap for a zero poverty share and apply it in the office example.
- Fix the three organisational examples (a corporate office, a department or plant, a
  public-service office) and whether each is named or illustrative.
- Record the province pool, seed and draw; print the failures that required a replacement.
- Choose the counties inside the chosen states so that definitions are shared.
- Fix the missing-indicator rule and apply it in the county example (open item 2 of the model note).
- Test the box wording on one worked example before using it throughout.

## As built, 21 December 2026

What the first edition actually did, where it differs from the plan above.

- Countries: the rule implemented is mechanical and printed in Appendix A of the book — the eight
  most populous countries for which the repository holds both a 2025 population and a poverty
  headcount at the 3.00 dollar line (India, China, United States, Indonesia, Pakistan, Nigeria,
  Brazil, Bangladesh). No country was added or removed after its poverty share was read.
- States and counties: the four most populous states of the United States, and the most populous
  county of each (California, Texas, Florida, New York; Los Angeles, Harris, Miami-Dade, Kings).
  Population alone.
- Province: the pool is the first-level unit lists of the countries of the worked-example set
  other than the United States whose lists the repository holds in `data/provinces/`
  (Bangladesh 8, Brazil 27, China 31, India 28, Indonesia 38, Nigeria 37, Pakistan 5). The draw
  uses the same seed rule as the cover; the seed material and the result are recorded in
  `research/province_draw.json`. Drawn: Pakistan; Islamabad Capital Territory. No replacement
  was taken: the unit is a federal capital territory rather than a province in the ordinary
  sense, and the card prints every input as specimen. The replacement rule above is now read as
  applying only to a drawn unit that is not a first-level unit of the country drawn.
- Population threshold for the countries: the rule of the eight most populous with data replaces
  the plan's "at or above a threshold", and is stated in the chapter and the appendix.
- Cards: four geographic cards and three organisational cards are printed; the cards of Part VI
  exercise the floor, the missing-indicator rule and the privacy rules rather than printing
  measured effects, because no measured series for the five indicators exists at those levels in
  the ledger.
- The floor: `p` enters the odds at the larger of the measured share, one person in the unit
  (1/N) and half the last printed digit of the series (rho). Where both dates are at the floor,
  the poverty term of the effect is exactly zero (Chapter 20, the public-service office).
- Low-wage line: two definitions printed, a living-wage benchmark and a statutory or low-pay
  threshold; the card is computed under the living-wage definition with the other share beneath.
