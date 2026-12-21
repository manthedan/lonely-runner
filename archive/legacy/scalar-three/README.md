# Stability through three times the runner count without a congruence input

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

The finite sets of multipliers obtained from [diagonal frames](../diagonal-frames/README.md) satisfy many inequalities besides a lower bound for their size. We use unequal costs for the different multipliers. This gives stability on a grid through $`3N`$ under a hypothesis on the selection of fixed patterns of multiples. In particular it works for an arbitrary fixed measurable profile in the real coordinate, implemented by approximation in normalized symmetric difference.

## 1. Statement

Take sets $`V_N`$ of at most $`N`$ distinct positive integer speeds. Allow arbitrary positive integer steps $`g_N`$ and suppose that all but $`o(N)`$ speeds lie in $`g_N\{1,\ldots,3N\}`$. Put

```math
A_N=\{j\in\{1,\ldots,3N\}: g_N j\in V_N\}.
```

Assume the [horizontal test hypothesis](../diagonal-frames/diagonal.md#1-statement) for $`A_N`$ **with the congruence input omitted**. It applies to every finite list of functions

```math
j\longmapsto\prod_{d\in D}(1-1_{A_N}(dj))
```

for fixed finite sets $`D`$ of positive integers. The approximations can use real position and the independent polynomial nilmanifold marks of that hypothesis. The residuals must pass all the indicated tests, including ones using congruences. Merely having the same density in each fixed residue class on each subinterval is a weaker condition.

**Theorem.** Write $`p_N(V_N)`$ for the probability at uniform $`t`$ modulo one that $`\|vt\|>1/N`$ for every $`v\in V_N`$, where $`\|\cdot\|`$ denotes distance to the nearest integer. Then

```math
p_N(V_N)\longrightarrow0
  \quad\Longrightarrow\quad
|V_N\mathbin{\triangle}g_N\{1,\ldots,N-1\}|=o(N).
```

Consequently for $`|V_N|=N-1`$ the usual Lonely Runner conclusion holds eventually. There is a $`t`$ with $`\|vt\|\ge1/N`$ for every $`v\in V_N`$.

For example, suppose that for each $`\epsilon>0`$ there is a fixed finite union $`U`$ of intervals in $`(0,3]`$ for which

```math
\limsup_N \frac1N
  \left|A_N\mathbin{\triangle}\{j:j/N\in U\}\right|
  \le\epsilon.
```

The hypothesis holds by approximation with Lipschitz functions. For a fixed multiplier the error in a sum over its multiples is at most the error in the full sum, and the errors of the finitely many functions can be added. The interval approximation also explains the meaning of a measurable profile here. Values on a countable sample are not specified by the class of a measurable set modulo null sets.

## 2. Two consequences of almost coverage

Removing the exceptional speeds changes the hit probability by at most $`2/N`$ per speed, and the common step can be divided out by invariance of uniform time. Assume almost coverage. On a further subsequence of an arbitrary subsequence take a limiting density

```math
\frac1N\sum_{j\in A_N}\delta_{j/N}\ \to\ F(x)\,dx
```

with $`0\le F\le1`$, supported in $`[0,3]`$, and $`\int F\le1`$. Use the joint extraction in [the diagonal argument](../diagonal-frames/diagonal.md#2-diagonal-inequality). The profile on the real coordinate and the profinite integers is independent of the latter coordinate. Indeed the approximations with no congruence input have the same weak mean at every fixed residue by the coefficient law, and the residual bound applies on every fixed residue. Let the accuracy tend to zero. We need two facts.

1. For almost every $`0<s<1`$ there is a law on subsets $`A`$ of $`\{1,\ldots,\lfloor3/s\rfloor\}`$ with $`\Pr(m\in A)=F(ms)`$ and with

```math
\min_{m\in A}\|mt\|\le s
  \qquad\text{for all }t\in\mathbb R/\mathbb Z
```

almost surely. This is [the common list of multiples](../diagonal-frames/diagonal.md#5-a-common-list-of-multiples), before applying any finite Lonely Runner theorem. The support bound discards all higher indices almost surely. Coverage at almost every time for each such finite list implies coverage everywhere by continuity.
2. For almost every $`x\in(0,1)`$ and every positive integer $`k`$ with $`\sum_{m=1}^k F(mx)<1`$, we have

```math
\sum_{d\ge1}\int_{|zy-d|\le x}F(y)\,dy\ \ge x
  \qquad\text{for almost every }z\in(1/(k+1),1/k). \tag{1}
```

Indeed at almost every profinite label the central miss probability is positive by the union bound. Invoke [the transversal test](../diagonal-frames/transversal.md#1-setup), whose conditional densities here are all $`F`$.

The first fact retains the joint selection on a sampled list. In the second only one-point densities appear.

## 3. The comparison

Write $`h=1/17`$ and put

```math
M=\int_0^h(1-F),\qquad D=\int_h^1(1-F),\qquad T=\int_1^3 F.
```

The total mass bound says $`T\le M+D`$. We prove two estimates.

* [The finite price calculation](prices.md) gives $`99998D\le86155T`$ from the first fact.
* [The small indices](small.md) give $`M\le(11h/5)T`$ from (1).

Since $`86155/99998+11/85<1`$, all three integrals vanish. Thus $`F=1_{(0,1)}`$ almost everywhere. The convergence of the counts in $`[0,1]`$ and $`(1,3]`$ proves the symmetric difference conclusion, which therefore holds on the original sequence. If the non-strict clearance conclusion failed on a subsequence of lists of size $`N-1`$, we would have $`p_N(V_N)=0`$ there. Stability and the [replacement theorem](../bounded-height/replacement.md#statement) give a contradiction.

## 4. Replay

The [checker](check_prices.py) uses [integer prices](prices.txt) and a [finite search](cover.cpp). Run it with Python 3.10 or later, assertions enabled, and a C++20 compiler available as `c++`.

```sh
python3 -IB check_prices.py
```

It checks all 66 finite comparisons, both price bounds over 805 intervals, the two analytic constant estimates and the strict final inequality. The limiting arguments are in the proofs. No general finite Lonely Runner result is needed as input to this certificate.
