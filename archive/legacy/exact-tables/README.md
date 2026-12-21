# One finite rule for all sizes of a bounded grid

**AI-assisted preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

## 1. Exact tables

Let $`N`$ be a positive integer and fix a real $`C\ge1`$. For $`V\subseteq[1,CN]\cap\mathbb Z`$ let

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
\big(\|vt\|>1/N\ \text{for every }v\in V\big).
```

Time is uniform and the norm is distance to the nearest integer. Call a sequence an almost cover if $`p_N(V_N)\to0`$. A strict cover means that **at every time** some member satisfies $`\|vt\|<1/N`$.

A **table** specifies a modulus $`Q`$, a finite subdivision of $`(0,C]`$ into intervals open on the left, and a bit for each interval and residue modulo $`Q`$. It selects $`m`$ according to the bit at $`(m/N,m\bmod Q)`$. Write $`T_N`$ for the set selected and $`w(T)`$ for its mass, the sum over intervals of their lengths times the fraction of residues selected there. Then $`|T_N|=N w(T)+O_T(1)`$.

**Theorem 1.** Suppose $`V_N`$ is an almost cover along any sequence tending to infinity and $`|V_N|/N\to\rho`$. For every $`\epsilon>0`$ there is **one** table $`T`$ such that

```math
|w(T)-\rho|<\epsilon,\qquad
T_N\text{ is a strict cover for every positive integer }N.
```

All internal breakpoints may be rational. The table admits a finite certificate using only linear inequalities and residues. We can also approximate any prescribed finite list of convergent statistics of $`V_N`$ from [the transfer theorem](transfer.md#1-statement), for example distances divided by $`N`$ from fixed tables, and additive energy divided by $`N^3`$. The statement applies after discarding $`o(N)`$ outliers or dividing out a common step.

The same table works for every size, including sizes outside the original sequence. Its modulus and number of intervals can depend on the requested accuracy. No bound on them is asserted. The original lists need not be close in symmetric difference to the table.

## 2. The limiting budget and stability

Let $`s_N(C)`$ be the minimum cardinality of a strict cover under this cutoff, divided by $`N`$. The first $`N`$ speeds suffice by circular pigeonholing. We obtain

```math
\gamma(C)=\lim_{N\to\infty}s_N(C)
  =\inf_{T\ \mathrm{certified}} w(T).
```

Here the certificates are those of [the Farey argument](farey.md). Indeed take minimizers along a subsequence attaining the lower limit and apply Theorem 1. Each certified table bounds the upper limit. The same limit holds for the minimum with $`p_N(V)\le\epsilon_N`$ for any nonnegative $`\epsilon_N\to0`$, by applying the theorem to these minimizers too. The [fixed-height repair theorem](../primitive-removal/README.md) also gives the equality of the asymptotic budgets.

For rational $`C`$ the infimum is over an enumerable list of rational numbers with finite checks. For example, if an almost cover under this cutoff saves a fixed positive fraction of the $`N`$ speeds even on a subsequence, one finite certificate gives counterexamples to Lonely Runner for **every** sufficiently large size. Add arbitrary distinct speeds to reach $`N-1`$ if needed. The converse implication from an isolated counterexample to a fixed fractional saving is not claimed.

If $`B_N/N\to C`$ and $`B_N\ge N`$, the infimum of subsequential limiting masses of almost covers with cutoffs $`B_N`$ still equals $`\gamma(C)`$. Trimming speeds above the smaller cutoff costs $`o(1)`$ in missed probability in either direction. The function $`\gamma`$ is nonincreasing and right-continuous. For right continuity take $`C_j\downarrow C`$, choose strict covers with mass within $`1/j`$ of $`\gamma(C_j)`$ at sufficiently large, increasing sizes, and trim them.
Moreover [repair at a moving cutoff](../moving-cutoff/README.md) gives

```math
\lim_{N\to\infty} N^{-1}\min_{V\subseteq[1,B_N]\text{ strict cover}}|V|
  =\gamma(C)
```

if $`C`$ is nonintegral or $`B_N\ge CN`$ eventually. This proves continuity of $`\gamma`$ away from integers by taking a diagonal sequence for the left limit. A discontinuity at an integer would have to come from the cost of the rational tests in that repair theorem. We do not establish such a discontinuity.

**Stability test.** Fix finitely many reference tables. Every almost cover with at most $`N`$ speeds is within $`o(N)`$ of one of their lists in symmetric difference if and only if along every sequence of certified tables of mass at most $`1+o(1)`$ the least mass of the symmetric difference from a reference table tends to zero. One direction follows by Theorem 1 preserving all the distances, taking errors tending to zero. In the other direction discretize successive tables at sufficiently large sizes and discard the possible $`o(N)`$ excess, changing missed probability by $`o(1)`$. The criterion requires control as the modulus and the subdivision vary.

For context, the [bound at height five](../height-five/README.md) gives $`\gamma(5)>94/125`$. The [bound at seven thirds](../bounded-height/below-two/README.md) gives $`\gamma(7/3)>14/15`$. We obtain a reduction of the remaining questions to finite tables, without improving these numerical bounds here.

## 3. Proof and related work

* [Farey gaps and finite certificates](farey.md) proves Theorem 1 from the general transfer theorem.
* [Exact avoidance for systems of linear forms](transfer.md) states that theorem and reduces it to systems of primitive, pairwise nonproportional forms.
* [The joint distribution of colors](colors.md) constructs the limiting probabilities using polynomial nilsequences.
* [Lifting over one coordinate](fibers.md) proves an exact marginal property for the conditional Haar measures, including the discrete components of the fibers.
* [Choosing a table](choice.md) uses this property to exclude forbidden configurations everywhere and match the required statistics.

A closely related [interval profile theorem in Cinna Davis's collection](https://itsdavis.com/solved-conjectures/results/costello-elvin-interval-limit/) was written by OpenAI Codex on 12 December 2026. Its [proof](https://itsdavis.com/solved-conjectures/results/costello-elvin-interval-limit/proof/) gives approximation of limiting color statistics by finite tables and groups proportional forms by removing small-prime factors. We use the same type of table and grouping. Here a configuration of zero limiting density must be **absent everywhere**, even on boundary faces and with a primitivity condition on the input. We give a separate proof, realizing the polynomial part by a continuous curve in the real coordinate. For related transfer between prime cyclic groups see [Candela and Sisask](https://arxiv.org/abs/1212.3681).

## 4. Finite checks

Run the following with Python 3.10 or newer.

```sh
python3 -IB check_tables.py
python3 -IB check_lifts.py
python3 -IB check_exact_fibers.py
```

The first script verifies finite Farey certificates and countertests. The second illustrates the lattice substitutions, lifting and preservation of congruence components. The third enumerates all 512 and 19,683 joint sheets in two examples of the fiber lemma. It checks uniformity at each primitive row and tests a nonprimitive control. The limiting arguments use the mathematical proofs.
