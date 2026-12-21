# Bounded Fourier levels, weighted energy and a common set of small doubling

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A power saving for a smooth multiplier sum on a list with no large intersection with a short arithmetic progression can fail at bounded levels. We characterize this failure for one sum and, under positivity, for several simultaneous sums. We also give a family of examples whose dimension grows.

## 1. Notation

Write $`\lesssim`$ and $`\asymp_*`$ for comparisons allowing factors $`N^{o(1)}`$ as $`N\to\infty`$. All such bounds are uniform over the data in each instance. Take the exponent $`\alpha>4/11`$ from [Active Lifts](../active-lifts/README.md#1-results), with $`\alpha<.37`$. Use

```math
H^{1/\alpha}\le N\le H^C,\qquad
H^\gamma\le M_i\le H,\qquad M_i\asymp_*M=M_1,\qquad
1\le h_i\le H,
```

where $`C>3,\ 0<\gamma<1`$ are fixed and $`1\le i\le r`$ with $`r`$ fixed. Put $`Y_i=Nh_i,\ X_i=Y_i M_i`$. Let $`V_i\subset[Y_i/2,Y_i]`$ have at most $`N`$ positive integer labels. For some fixed $`\kappa>0`$, assume for each $`i`$ that

```math
\text{no translated arithmetic progression of length at most }N^{1+\kappa}
\text{ contains }N^{1-\kappa}\text{ labels in }V_i. \tag{1}
```

Use complex coefficients $`|c_{i,v}|\lesssim1`$ and fixed nonzero smooth functions $`\psi_i`$, possibly complex, with compact support away from zero. With $`e(t)=\exp(2\pi i t)`$ put

```math
F_i(t)=\frac1N\sum_{v\in V_i} c_{i,v} e(vt),\qquad
G_i(t)=\sum_{m\in\mathbb Z}\psi_i(m/M_i)F_i(mt).
```

For fixed $`0<\eta<\min(1/20,\gamma)/4`$, on each arc

```math
t=a/q+u/X_i\bmod1,\qquad
(a,q)=1,\quad 1\le q\le h_i M_i H^\eta,\quad |u|\le H^\eta,
```

take $`Z_i`$ to be the part of $`G_i`$ with $`q\mid v`$. Elsewhere take $`Z_i=0`$. The arcs for each $`i`$ are disjoint by the scales. Write $`R_i=G_i-Z_i`$.

For uniform $`t\bmod1`$ consider the condition that there exist measurable sets $`S`$ with

```math
|S|\gtrsim M/N,\qquad
|R_i(t)|\asymp_*1\quad(t\in S,\ 1\le i\le r). \tag{2}
```

We may equivalently use just the lower bounds $`|R_i|\gtrsim1`$ here. Indeed $`\int|R_i|^2\lesssim M/N`$ by [the square estimate](../raw-center-tail/fourier.md#1-the-subtraction) after rescaling the coefficients. Restrict to a subset of at least half the measure on which $`\sum_i |R_i|^2`$ is at most twice its average on the original set.

## 2. Results

**Theorem 1.** For one sum with any allowed coefficients and test, (2) holds if and only if

```math
N\int_{\mathbb T}|F_1(t)|^4\,dt\gtrsim1. \tag{3}
```

For coefficients one, this says that the additive energy

```math
E(V_1)=\#\{(v,w,x,y)\in V_1^4:v+w=x+y\}
```

is $`N^{3-o(1)}`$. The weighted version has the same interpretation with weights $`c_{1,v}c_{1,w}\overline{c_{1,x}c_{1,y}}`$.

For several sums, call nonzero signed integers $`a_i`$ compatible if $`|a_i|\lesssim1`$ and some common real $`D\asymp_*M`$, $`D>0`$, satisfies

```math
|\psi_i(a_i D/M_i)|\gtrsim1
  \quad(1\le i\le r). \tag{4}
```

**Theorem 2.** For fixed $`r\ge2`$ the following implications hold.

1. If (2) holds, there are compatible $`a_i`$ with

```math
N\int_{\mathbb T}\prod_i |F_i(a_i s)|^2\,ds
\gtrsim1. \tag{5}
```

2. Given compatible $`a_i`$ satisfying (5), there are subsets $`B_i\subset V_i`$ of size $`\gtrsim N`$ and integer translates of the sets $`a_i B_i=\{a_i v:v\in B_i\}`$ contained in a common set $`T\subset\mathbb Z`$ with

```math
|T|\lesssim N,\qquad |T-T|\lesssim N. \tag{6}
```

The first implication is reversible when all coefficients and tests are real and nonnegative. The second is reversible when the coefficients are one. Thus for unweighted lists and nonnegative tests, (2) holds exactly when (6) holds with these translated subsets for some compatible $`a_i`$. The common set in (6) also has $`|T+T|\lesssim N`$.

**Proofs.** [Fourier estimates](frequencies.md) give Theorem 1 and the first part of Theorem 2. For the converse there we use an [elementary count of integers with no small prime factor](sieve.md). [Popular sums](progressions.md) proves the remaining claims about (6). [An example with many digit positions](digits.md) demonstrates that even for (2) at fixed positive levels with unweighted lists, the common set cannot generally be replaced by a subpower union of bounded-rank progressions of volume $`\lesssim N`$, including progressions with individually allowed rational denominators of subpower size.

The comparison (2) uses subpower losses. It does not give an asymptotic formula or a constant-proportion conclusion. The results leave the general single-grid statement and the Lonely Runner conjecture open.

## 3. Checks

With Python 3.10 or later and assertions enabled, run

~~~sh
python3 -IB check.py
~~~

The [finite checks](check.py) test sieve truncations on 1,000 integers, 10,648 multiplier triples, 19,660 separation inequalities, 16,129 sumset comparisons, 14,336 representations in the joint moments and 66,812 digit subsets.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
