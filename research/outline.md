# Outline — The Human Condition Index

Seven parts, twenty-one chapters. Target 1,200–1,900 words per chapter, about 30,000 words of
prose in all, and the gate floor is 1,150. Every chapter opens
with a lead of three to five sentences, ends with a decision box (four fixed parts: What this
means / The decision / What would change it / The limit), and carries at least one finding or
caveat box. Sources are cited with \src{n} and refer to research/source_ledger.md. All numbers
and dates come from the ledger row named in the brief.

## Part I — The Question

### Chapter 1 — The Question the Index Answers
Sections: (1) The question: is artificial intelligence a net positive or a net negative for
humanity? (2) Why a verdict needs a measurement, not a mood: the question is comparative, it is
about people, and it has a date. (3) What people expect: survey figures in [1] (18% know
nothing; 36% never used a tool; five in ten expect their job changed or replaced; six in ten
expect jobs created; one in eight expect job loss). (4) What this book does and does not claim:
it builds the measurement, states the evidence, and reports that the sign is not yet measured
for any population; it is not a technology forecast and not a regulation proposal. (5) Road map
of the seven parts. Box: decision. Figure: none. Sources: 1, 23, 24.

### Chapter 2 — The Unit and the No-AI Baseline
Sections: (1) Any bounded human population: the boundary rule, who is inside (country, state,
county, province, firm, office, department); (2) the same formula at every level; (3) "No AI"
as the neutral baseline: what it means and what it does not (it is not a claim that no AI is
better; it is the reference condition); (4) the counterfactual is a condition, not a forecast;
(5) the horizon: 2026 to 2030 and why a dated verdict is a verdict. Box: finding + caveat.
Sources: 6, 13.

### Chapter 3 — What Is Already Measured
Sections: (1) Level indices: HDI [1], MPI [2], SPI [3], Better Life [4], WHR [5]; what each
reports and that none compares a population with itself without AI. (2) Exposure and
potential: WDR 2026 [6] 4.5% / 14.2%, 16.2% / 18.7%. (3) Readiness: GARI [7] 196 governments,
14 dimensions, 67 indicators; AIPI [8] 174 countries, four categories. (4) AI's effect on
people: ImpactBench [9] 809 metrics, 26 benchmarks, ten models, 48,540 conversations, 68.7%
vs 53.1%, 83.3% agreement, kappa 0.667; the OECD/MIT panel [10]; IEEE 7010 [11]. (5) The
empty cell: no instrument reports a net change against a no-AI baseline for a named
population. Table: the measurement-gap matrix (instrument, unit, output, baseline). Sources:
1,2,3,4,5,6,7,8,9,10,11.

## Part II — The Formula

### Chapter 4 — The Index in One Line
Sections: (1) The three channels in words; (2) the formula
I_u = (1 - p_u)/p_u * (1 + W_u)^2 * exp(g_u) and the baseline I_u^0 = (1 - p_u^0)/p_u^0;
(3) the effect E_u = ln(I_u / I_u^0) = ln(p_u^0/p_u) + 2 ln(1 + W_u) + g_u; (4) the elasticities
1, 2, 1 and what an elasticity means here; (5) reading a magnitude: E = 0.10 is a ratio of
about 1.105; the sign is the result; no AI is E = 0 by construction. Table of symbols. Box:
finding. Sources: 30.

### Chapter 5 — The Poverty Channel
Sections: (1) p, the share below the line; (2) the line depends on the unit: international
$3.00 a day at 2021 PPP [23], national lines, the multidimensional measure [2]; (3) the
global position: 811 million, one in ten, unchanged since 2019; 3.7 billion below $8.30 [24];
MPI 1.2 billion, 18.9% of 6.3 billion in 108 countries, first rise since 2010 [2];
(4) the odds (1-p)/p: equals 1 at p = 0.5, log is additive, 1/p minus 1; (5) the blow-up:
as p approaches 0 the index goes to infinity; a floor or cap must be stated; China's
measured headcount of 0.0% at one decimal [35] is the limiting case; (6) country values for
the worked examples [35]. Figure: the odds curve. Box: caveat. Sources: 2, 23, 24, 35.

### Chapter 6 — The Richness Line
Sections: (1) r and W = r - r^0, the share above the line against the no-AI baseline; (2) the
line at twice the unit's median [26] (official German definition of the income-wealth rate:
equivalised income above 200% of the median); (3) held at the baseline median: crossings of
a fixed line, not a moving target; (4) the square and its asymmetry: 1.1^2 = 1.21 against
0.9^2 = 0.81; (5) the moving median: if the baseline is rolled forward the line moves with
it; (6) concentration the channel sits on: top 10% own three-quarters of global wealth,
bottom half 2% [25]; (7) sensitivity to the multiple 1.5 / 2 / 2.5. Figure: distribution
strip with the line (illustrative inputs). Box: caveat. Sources: 25, 26.

### Chapter 7 — The Wellbeing Multiplier
Sections: (1) the five indicators: leisure hours, real earnings, productivity per hour,
life satisfaction, social trust; (2) standardisation and the mean g; (3) equal weights among
the indicators that apply; (4) the missing-indicator rule: re-divide the weights, print what
was missing; (5) exp(g) as a multiplier: g = 0 is neutral; (6) why the indicator list is a
political choice (Atkinson [30]; New Zealand's 2019 Wellbeing Budget [31]); (7) evidence in
one paragraph per indicator is deferred to Part IV. Box: decision. Sources: 12, 13, 17, 18,
19, 30, 31.

### Chapter 8 — The Effect Against Baseline
Sections: (1) E_u as the log ratio, and why the log; (2) the decomposition into three terms;
(3) the sign: positive, negative, neutral; (4) aggregation over people: sum of N_u E_u, and
the distinction between a unit's average and a population-weighted total; (5) what a change
in p, W or g does to E (worked arithmetic with stated specimen inputs); (6) what E is not:
not an inequality measure, not a welfare level, not a prediction. Table: the three terms and
their elasticities. Box: finding. Sources: 30.

### Chapter 9 — The Horizon and the Best Feasible Path
Sections: (1) why 2026 to 2030; (2) the discounted sum U_u* = max over feasible policy
paths of the sum from 2026 to 2030 of delta^(t-2026) E_u(t); (3) the feasible set: access
rules, redistribution, working-hour norms, training, procurement; bounded by law, budget and
a no-coercion condition; (4) the discount factor as an open choice; (5) report the optimum
beside the no-policy path; a favourable U* can be a finding about the policy assumed;
(6) a public weighting is a political act [31]. Box: decision. Sources: 31.

## Part III — The Quantum Model

### Chapter 10 — Why a Quantum Model
Sections: (1) what the model is declared to be: a formal probability model, not a claim that
physics governs societies; (2) quantum probability in cognition and decision: Busemeyer and
Bruza [27], the Annual Review survey [28]: order effects, conjunction fallacy, interference;
(3) the classical/quantum boundary is contested: a 2026 result derives contextual probability
from minimal decision requirements starting from classical probability [29]; (4) why a density
matrix: a population is a mixture, and mixtures have diagonals and coherences; (5) the cost of
the formalism and the obligation it creates (the test in Chapter 13). Box: caveat. Sources:
27, 28, 29.

### Chapter 11 — Condition Classes and the State
Sections: (1) the basis: condition classes on a grid of income band, hours band and wellbeing
band; (2) the amplitude and the Born weight: share in class j is |a_j|^2 in a pure state;
(3) the density matrix rho: diagonal entries are the shares, off-diagonals are coherence;
(4) positivity and trace one; (5) a three-by-three example drawn in a figure; (6) what
coherence would mean for a population (mobility, access, order effects) and what it does not
mean. Figure: condition-class grid. Box: finding. Sources: 27, 28.

### Chapter 12 — The Observable and the Control
Sections: (1) the observable O = sum over j of o_j |j><j|, scoring each class with its
condition value; (2) the observed condition is Tr(rho O); (3) AI as control: rho maps to
U rho U-dagger with U = exp(-i tau (H_0 + lambda A)); H_0 is the no-AI drift and A the AI
coupling; (4) the effect Tr((rho_pi - rho_0) O); (5) the bridge problem: the Index is a
scalar and the state is an operator; what must be assumed to carry one to the other without
sleight of hand. Box: caveat. Sources: 27.

### Chapter 13 — The Falsification Test
Sections: (1) interference: the cross term between the poverty part and the wellbeing part
of A when rho has coherence; (2) the classical model is the diagonal truncation; (3) the
test: if the diagonal truncation fits as well as the full model, the quantum part is
decoration, and the book says so; (4) what data identify the off-diagonals: mobility between
classes, access, order effects in survey responses; (5) the test as a discipline on the
book's own claim; (6) what the book does not yet have: the data. Box: finding + caveat.
Sources: 27, 28, 29.

## Part IV — The Evidence

### Chapter 14 — Adoption and Exposure
Sections: (1) two kinds of number often read as one; (2) exposure: WDR 2026 [6]: 4.5% of
jobs at risk in low- and middle-income countries, 14.2% in high-income countries; 16.2% and
18.7% productivity potential; (3) adoption: 24.6% of US firms [21]; 20.0% of EU enterprises
in 2025, up from 13.5% in 2024 [22]; the Federal Reserve's reading that most firms are not
using AI intensively or at all [15]; (4) postings: 700 million postings, 110 economies,
nearly 10% lower in more exposed occupations [14]; (5) expectations: six in ten expect jobs
created, one in eight expect job loss [1]; (6) the gap between exposure and adoption is where
the counterfactual lives. Figure: exposure against adoption (real figures, different units,
labelled). Box: decision. Sources: 1, 6, 14, 15, 21, 22.

### Chapter 15 — Productivity, Earnings, Hours
Sections: (1) firm-level: +4% labour productivity, no adverse firm-level employment effect,
gains in medium and large firms, complementarities [12]; (2) aggregate estimates: 0.3–1.0
points a year cautious, 4.4 by exposure extrapolation, about 0.4 by worker-reported time
savings, no visible unemployment or wage effect [13]; investment-based estimates span orders
of magnitude [32]; (3) potential: 16.2% and 18.7% of jobs [6]; (4) hours: the extended
workday [16] and the Korean survey: 51.8% use, working time 3.8% lower, saved time taken as
leisure [17]; (5) the developer study: experienced developers 19% slower [19]; (6) the
simulation: 5.1% GDP over a decade and wages 4.2% higher [20], and the reporting dispute
about the wage sign; (7) the Federal Reserve's caution [15]. Figure: productivity estimates
by method (labelled). Box: decision. Sources: 6, 12, 13, 15, 16, 17, 19, 20, 32.

### Chapter 16 — Poverty and Distribution
Sections: (1) the line: $3.00 a day at 2021 PPP [23]; (2) the count: 811 million, one in ten,
unchanged since 2019; 3.7 billion below $8.30 [24]; (3) multidimensional: 1.2 billion, 18.9%,
first rise since 2010 [2]; (4) distribution: top 10% own three-quarters of wealth, bottom
half 2% [25]; the 200% definition [26]; (5) the honest statement: no study in the ledger
measures AI's causal effect on the poverty share or on the share above twice the median;
(6) what the Index would need: p, the median and r at each level, and the baseline; series
availability by level [33], [34], [36], [35]. Box: caveat. Sources: 2, 23, 24, 25, 26, 33,
34, 35, 36.

### Chapter 17 — Satisfaction, Trust, Agency
Sections: (1) the direct evidence is thin; (2) Germany 2000–2020: no sizeable negative effect
on well-being or mental health; some improvement in health status and satisfaction, linked
to lower physical job intensity [18]; (3) the World Happiness Report 2026's focus on youth
and social media [5]; (4) ImpactBench: 68.7% promoted desirable behaviours, 53.1% avoided
harms; learning and skill development lowest [9]; (5) agency and the MIT–OECD panel [10];
IEEE 7010 [11]; (6) trust: no comparable series at firm or office level; the fifth indicator
is the least operational. Box: decision. Sources: 5, 9, 10, 11, 18.

## Part V — The Counterfactual

### Chapter 18 — The Counterfactual and Its Bands
Sections: (1) identification is the binding constraint; (2) designs: difference-in-differences
[14], instrumented adoption [12]; what each identifies and for what unit; (3) projection over
the horizon: the sign of E_u will often fall inside the band; (4) the sensitivity grid:
indicator weights, elasticities (1, 2, 1), median multiple 1.5 / 2 / 2.5, square or linear,
line choice; (5) the moving median; (6) the rule: report the band, decline a point sign where
the band contains zero; (7) the panel as the nearest instrument [10]. Box: decision. Sources:
10, 12, 14, 26.

## Part VI — The Worked Examples

### Chapter 19 — Worked Examples: Geographic Units
Sections: (1) how to read a unit card: status of every input (measured, specimen, missing);
(2) a large country: poverty share measured [35], other inputs specimen; (3) a state; (4) a
county; (5) a province; (6) what the four cards show: the arithmetic changes nothing about
the missing series, and the missing-indicator rule is printed rather than hidden. Figures:
four unit cards (specimen). Box: decision per card (or one decision box closing the chapter).
Sources: 21, 24, 33, 34, 35.

### Chapter 20 — Worked Examples: Organisational Units
Sections: (1) the boundary of an office: payroll, headcount, contractors, volunteers;
(2) a corporate office; (3) a department or plant; (4) a public-service office; (5) the
low-wage line: national living-wage benchmark, minimum-wage threshold, or the statistical
office's low-pay threshold; print two definitions; (6) p = 0 in a high-earning office: the
floor or cap; (7) privacy: no individual records, small cells suppressed, voluntary anonymous
surveys, consent to be named; (8) specimen cards. Figures: unit cards (specimen). Box:
decision. Sources: 17, 26.

## Part VII — The Verdict

### Chapter 21 — The Decision and the Verdict
Sections: (1) the state of the answer at the facts date: the sign is not measured for any
population; (2) what the evidence supports: productivity positive and dispersed; employment
contested; poverty and distribution unmeasured; subjective well-being not visibly negative;
trust unmeasured; (3) what would settle it: the four tests (falsification; sensitivity grid;
counterfactual band; out-of-sample scoring); (4) what a decision maker can do now: establish
the baseline, name the line, publish the band, adopt the four-part box; (5) what would make
AI a net positive for humanity: the condition written as the Index requires; (6) the six
open items and the research programme; (7) closing statement. Box: decision. Sources: 1–36
as used in the chapter.
