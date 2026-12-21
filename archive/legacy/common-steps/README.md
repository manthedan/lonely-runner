# A common step for large residuals near rational points

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We identify the obstruction to extending the conditional estimate from one list to a joint trigger with no individual progression exclusions. At the level of exponents there must be one short progression step, allowing a different translation for each list.

## 1. Statements

Use [the smooth multiplier setup of Conditional Peaks](../conditional-peaks/deletion.md#1-statement) with a fixed positive number $`k`$ of roles. Thus $`N,H\to\infty`$,

```math
H^{1/\alpha}\le N\le H^C,\qquad 0<h_i\le H,\qquad
H^\gamma\le M_i\le H,\qquad M_i\asymp_* M=M_1,
```

where $`\alpha>4/11`$ is as in [Active Lifts](../active-lifts/README.md#1-results) with $`\alpha<.37`$, $`C>3`$, $`0<\gamma<1`$. Write $`\lesssim`$ and $`\asymp_*`$ for comparisons up to subpower factors. Put $`Y_i=N h_i`$, $`X_i=Y_i M_i`$, $`K_i=h_i M_i^2`$. Each list $`V_i\subset[Y_i/2,Y_i]`$ contains at most $`N`$ positive integers. Write

```math
G_i(t)=\sum_{m\in\mathbb Z}\psi_i(m/M_i) F_i(mt),\qquad
F_i(s)=N^{-1}\sum_{v\in V_i} c_{i,v}\exp(2\pi i v s),
```

with complex $`|c_{i,v}|\lesssim1`$ and smooth tests of common compact support away from zero, with each fixed derivative bounded by a subpower. Take $`R_i=G_i-Z_i`$, where $`Z_i`$ consists of the terms on labels divisible by $`q`$ on each arc

```math
t=a/q+u/X_i\bmod1,\quad (a,q)=1,\quad
1\le q\le h_i M_i H^\eta,\quad |u|\le H^\eta,
```

and is zero elsewhere, for fixed $`0<\eta<\min(1/20,\gamma)/4`$.

Recall [the assignment ratio with no restriction on widths](../conditional-peaks/README.md#1-assignments-of-arbitrary-widths),

```math
\mathcal A(S)=\sup_{\mathcal F}
  \frac{|S\cap\mathcal C(\mathcal F)|}{M/N+\sum_{(q,w)\in\mathcal F} q w}.
```

Here $`S`$ is a measurable set on the circle. $`\mathcal C(\mathcal F)`$ takes the union over the finite family of arcs of radius $`w>0`$ about all fractions of the indicated positive integer denominator $`q`$.

**Theorem 1.** Let $`S`$ be a measurable set of times with

```math
|R_i(t)|\gtrsim1\quad(1\le i\le k,\ t\in S),
  \qquad \mathcal A(S)\gtrsim1.
```

Then there is one integer $`g\ge1`$, $`g\lesssim\min_i h_i`$, such that each $`V_i`$ has $`\gtrsim N`$ labels on a translate of a progression of step $`g`$ and length $`\lesssim N`$. Moreover on a subset of $`S`$ of measure $`\gtrsim M/N`$ we have

```math
t=a/q+\theta\bmod1,\quad (a,q)=1,\quad g\mid q,\quad
q\asymp_* g M,\qquad |\theta|\asymp_*1/(N q).
```

**Corollary 2.** Fix $`\kappa>0`$. Suppose there is no positive integer $`g`$ such that each $`V_i`$ has at least $`N^{1-\kappa}`$ labels on a translate of a progression of step $`g`$ and length at most $`N^{1+\kappa}`$. Set

```math
S_a=\{t:\min_i |R_i(t)|\ge H^{-a}\}.
```

Then for some fixed $`a>0`$ we have $`\mathcal A(S_a)\lesssim H^{-a}`$.

Indeed otherwise taking $`a`$ tending to zero produces Theorem 1 along a subsequence, contradicting the exclusion.

Consequently [Conditional Peaks (5)](../conditional-peaks/deletion.md#1-statement) holds on $`S_a`$, including for arbitrary additional roles satisfying the scale conditions. Explicitly, fix $`\xi>0`$. In each of the given or additional roles write $`G_{i,\mathrm{low}}`$ for $`G_i`$ restricted to $`|F_i(mt)|\le H^{-\xi}`$. For some fixed $`b>0`$, eventually

```math
\left|\{t\in S_a:\max_i(|G_{i,\mathrm{low}}(t)|+|Z_i(t)|)
  \ge H^{-b}\}\right|
  \le H^{-b} M/N.
```

The corollary also holds with the [subpower extensions of the scales and supports](../conditional-peaks/deletion.md#4-subpower-changes-of-support-and-scale). Indeed split the profiles dyadically and apply the comparison of subtractions there. A large residual still forces a large individual piece in each role. There are subpower many tuples. Each tuple has the same original progression exclusion and subpower-comparable $`M`$ in the ratio, so a union bound gives the conclusion with a smaller fixed $`a`$.

## 2. Proof and checks

[Overlaps of arcs](overlap.md) place all roles on one family of reduced fractions with offsets at least their respective natural widths up to subpower losses. [The divisors of the denominators](steps.md) then yield Theorem 1.

With Python 3.10 or later and assertions enabled, run

~~~sh
python3 -IB check.py
~~~

The [checks](check.py) test 105,625 residue pairs, 3,136 overlap bounds, 108,000 common-step comparisons and 54,096 divisor cases.

These results do not prove the general single-grid statement or the Lonely Runner conjecture.

OpenAI Codex and collaborating AI agents developed these proofs and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
