# Model note — The Human Condition Index

Working specification, first pass, 20 December 2026. It records the owner's decisions of
20 December 2026 and the first formal reading of them. This note is not the book: the
research phase comes first, and every quantity named here is tied to a source in
`research/source_ledger.md` before the book states it.

## What the Index is for

For any bounded human population $u$ — a country, a state, a county, a district, a firm, an
office — the **Human Condition Index** measures the net effect of artificial intelligence
on the condition of the people inside it, against a no-AI baseline. No AI is neutral. The
sign of the effect is the book's result, not its premise: an AI deployment earns a positive
mark only by the human condition it delivers.

## The unit and the notation

| symbol | meaning |
| --- | --- |
| $u$ | the unit: any bounded human population; the line between inside and outside is stated with every result |
| $t$ | the year; 2026 is the current year, 2030 the forecast horizon |
| $N_u(t)$ | the unit's population |
| $p_u(t)$ | share of the unit's people below the poverty line |
| $r_u(t)$ | share of the unit's people above the richness line |
| $W_u(t)$ | the distribution change, $r_u(t) - r_u^0(t)$ |
| $g_u(t)$ | the wellbeing gain, the mean of the standardised changes in the five indicators below |
| $(\cdot)^0$ | the no-AI counterfactual at the same date |

## The three channels

### 1. Poverty

The owner's *Total Population Percentage / Population in Poverty Percentage* is $1/p$ if the
numerator is the whole population. The working form uses the **odds of being out of
poverty**, $(1-p)/p$: it equals $1$ at half the unit in poverty, and its logarithm is
additive. The two forms differ by the constant and the offset $1/p - 1$; the book states
which it uses.

### 2. Distribution

The owner: "if AI generates more rich people and less poor it is a net positive, reverse is
negative". The fall in the poor share is already carried by the poverty term, so the
distribution term carries the movement above the richness line. The line is **twice the
unit's median** (owner's choice), held at the unit's baseline median so that the term
measures people crossing a line and not a moving line. The signed change $W_u$ is the
channel: more people above the line than at the baseline is $W_u > 0$.

### 3. Wellbeing gained

The owner: "how the changes by AI are having an effect in the population well being and
societal norms ... working less hours and being more productive or earning more". Five
indicators, equally weighted among those that apply:

1. leisure hours;
2. real earnings;
3. productivity per hour;
4. life satisfaction;
5. social trust.

Each change is standardised and averaged; $g_u = 0$ at the baseline. The rule for missing
indicators (the weights are re-divided equally among the indicators that exist) and the
scales are fixed in the research phase.

## The index and the effect

$$
I_u(t) = \frac{1-p_u(t)}{p_u(t)}\,\bigl(1 + W_u(t)\bigr)^2\,\exp\bigl(g_u(t)\bigr),
\qquad
I_u^0 = \frac{1-p_u^0}{p_u^0}.
$$

$$
E_u(t) = \ln\frac{I_u(t)}{I_u^0}
= \ln\frac{p_u^0}{p_u(t)} + 2\ln\bigl(1+W_u(t)\bigr) + g_u(t).
$$

$E_u > 0$: net positive in $u$ at $t$. $E_u < 0$: net negative. $E_u = 0$: neutral; no AI is
$E_u = 0$ by construction. The three channels enter with elasticities $1$, $2$, $1$; the
owner's square of the distribution term is the middle one.

Two properties to keep in view. $W_u$ is signed, so $(1+W_u)^2$ is above $1$ for $W_u > 0$ and
below $1$ for $W_u < 0$ and the sign of the term follows the sign of $W_u$; but the square
makes a gain worth more than an equal loss ($1.1^2 = 1.21$ against $0.9^2 = 0.81$), which is
an asymmetry the research phase has to justify or replace. And $p_u \to 0$ sends $I_u$ to
infinity, so the Index needs a stated floor or cap.

## Maximum utility

$$
U_u^* = \max_{\pi \in \Pi_u} \sum_{t=2026}^{2030} \delta^{\,t-2026}\, E_u(t;\pi),
$$

over feasible policy paths $\pi$: access rules, redistribution, working-hour norms, training,
procurement. $\Pi_u$ is bounded by the unit's law, its budget and the no-coercion condition.
"Current and future utility" is the sum; "maximum" is the maximum; the sign of $U_u^*$ is the
book's answer for that unit. For humanity the sum is population-weighted over units,
$\sum_u N_u U_u^*$.

## The quantum model (owner's choice, 20 December 2026)

A formal quantum-probability model of the population's condition, declared in the book as a
model and not as a claim that physical quantum mechanics governs societies.

- **Basis.** Condition classes $|j\rangle$: a grid over (income band relative to the unit's
  median) $\times$ (hours band) $\times$ (wellbeing band).
- **State.** One person in class $j$ carries amplitude $a_j$; the share of the unit in class
  $j$ is the Born weight $|a_j|^2$ (pure state). A population is a mixture, so its state is a
  density matrix $\rho$: the diagonal entries are the shares, the off-diagonal entries are the
  coherence between classes.
- **Observable.** A Hermitian operator $O = \sum_j o_j |j\rangle\langle j|$ scores each class;
  $\langle O\rangle = \mathrm{Tr}(\rho O)$ is the observed condition.
- **AI as control.** Over a year $\rho \mapsto U\rho U^\dagger$ with
  $U = \exp(-i\tau(H_0 + \lambda A))$, $H_0$ the no-AI drift and $A$ the AI coupling; the
  effect is $\mathrm{Tr}((\rho_\pi - \rho_0) O)$.
- **Interference** is the cross term between the poverty and the wellbeing parts of $A$ when
  $\rho$ has coherence; the classical model is the diagonal truncation.
- **What the book owes the reader.** Which data identify the off-diagonals (mobility, access,
  order effects in the survey), and the falsification test: if the diagonal truncation fits as
  well, the quantum part is decoration, and the book says so.

The bridge from this formalism to $E_u$ above is the first thing the research phase has to
settle: the Index is a number and the state is an operator, and the book has to carry the one
to the other without sleight of hand.

## Normalisation: one formula at every level

- The Index is unit-free: every term is a share, a ratio to the unit's own median, or a
  standardised change. A country, a county and a firm are computed by the same formula; money
  is in units of the unit's own baseline median.
- Worked examples are printed on two sides: geographical units at country, state or province,
  and county level, and organisational units at office level — a corporate office and two
  other bounded areas. Each example carries its data source, its date and a decision box; the
  whole set is specified in `research/examples.md`.
- Poverty line: the owner's answer is that the line depends on the unit under discussion (the
  international $2.15 a day PPP line, a national line, the UNDP multidimensional measure; at
  firm level a low-wage line). It is named with every result.

## Open items for the research phase

1. The poverty line, per unit type.
2. The five indicators' scales and the missing-indicator rule.
3. The discount factor $\delta$, and whether the sum starts in 2026 or later.
4. The identification strategy for the no-AI counterfactual.
5. Whether the weights $(1,2,1)$ stay fixed or are estimated.
6. What identifies the coherence terms in the quantum model.

## Decision record (20 December 2026)

- Unit: any bounded human population; one formula at every level. (Owner.)
- No AI is neutral; the sign of the effect is the result. (Owner.)
- Wellbeing gained multiplies the Index (numerator). (Owner.)
- The distribution term is the change against the no-AI baseline. (Owner.)
- Wave function: a formal quantum-probability model, declared as a model. (Owner.)
- "Maximum utility": the best effect achievable over feasible policies. (Owner.)
- Richness line: twice the unit's median. (Owner.)
- Indicators: all that apply, equally weighted. (Owner.)
- Horizon: 2030. (Owner.)
