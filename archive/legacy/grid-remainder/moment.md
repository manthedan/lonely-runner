# A first moment outside the observed grids

[Main results and proof index](README.md)

## 1. Setup

Take at most $`N`$ distinct positive speeds in $`W`$. At the rational center $`n/v`$ of a speed $`v\in W`$ keep only the least speed having that center, in $`W`$ or in a prescribed containing list. Write $`\omega_v`$ for the fraction of centers retained at $`v`$. The election is fixed before any interval restrictions. Count the retained hits with

```math
N(vt-n)\in I_v\subseteq[-K,K]
```

where $`K`$ is fixed and each $`I_v`$ is an arbitrary deterministic interval, possibly empty. Write $`X`$ for the count,

```math
\mu=\mathbb E X=\frac1N\sum_{v\in W}\omega_v|I_v|.
```

We use real lifts, with $`t`$ uniform modulo $`N!`$ for observations and modulo one for the count alone. By the [distinct-center estimate](../progressions/external.md#1-reducing-to-a-conditional-prime-step), $`\mathbb E X^2=O_K(1)`$.

Use a fixed finite family of pairwise separated steps $`g_i`$ as in [the separation theorem](../grid-independence/README.md). In this chapter take the observations at $`g_i t`$, without added phases. Use all ordinary levels and arbitrary horizontal index colors on all lines, including fixed rational multiples with their integrality conventions. The speeds and colors may vary with $`N`$. Assume only

```math
\#\{v\in W:v\le C N g_i,\ g_i/\gcd(g_i,v)\le C\}=o_C(N)
  \qquad(i\ \text{fixed},\ C\ \text{fixed}). \tag{1}
```

**Theorem.** In any joint weak limit in which $`\mu\to\mu_*`$, the conditional mean of $`X`$ given these colored grids is $`\mu_*`$. Equivalently, for a product $`B_N`$ of fixed chart tests with arbitrary bounded marks as in the separation theorem,

```math
\mathbb E (X-\mu)B_N=o(1). \tag{2}
```

Finite sums and bounded approximations in mean square are allowed. In particular one may condition on the hits and misses of arbitrary masks in these grids through any fixed multiples of $`N`$. There is no restriction on the additive energy, pair heights or maximum of $`W`$.

We give the proof by checking the hypotheses actually used in the prime argument for [arbitrary colors](../ray-colors/primes.md). Two changes are needed. The grids need only be separated in pairs, and (1) replaces sparsity of $`W`$.

## 2. Coincident centers

For fixed $`p\ge1`$ write $`A_p`$ for the number of retained hits from $`W`$ at scaled radius $`1/p`$. For a single grid step $`g=g_i`$ and fixed $`R,L>0`$ the required estimate is

```math
\limsup_N\mathbb E A_p\mathbf1_{\{\exists\,1\le j\le RN:
\|gj t\|\le L/(pN)\}}
  \le 4RL/p^2. \tag{3}
```

The same argument gives $`4KRL/p^2`$ for $`A_{p/K}`$. The parameter $`p`$ is fixed through the $`N`$-limit and the displayed constants do not depend on it.

For distinct centers use the convolution bound in [Shared rational centers](../progressions/coincidence.md). For clarity here is the coincidence argument specialized to a single linear grid. Elect the least row $`gj`$ also on the grid. We may assume $`j\ge\delta N`$ by charging the lengths of smaller rows, which cost $`O(\delta/p)`$ for fixed $`L`$. At a shared center of $`v`$ and $`gj`$ the shorter length is an arbitrarily small fraction of the longer if $`v/(gj)`$ is outside a sufficiently large fixed comparison range. The two systems each have at most one interval per center and bounded total length. Thus we can restrict to $`v\asymp gN`$.

Write $`v/g=b/c`$ in lowest terms and $`d=(b,j)`$, so that $`v/(gj)=r/(cq)`$ with $`r=b/d`$ and $`q=j/d`$. Since $`v`$ is integral, $`c\mid g`$. At the common center $`n/v=m/(gj)`$ we have $`r\mid n`$ and $`q\mid m`$. Also $`q\mid j`$. Charge $`q>T`$ to the row intervals. For each $`j`$, a uniform $`m`$ modulo $`gj`$ has probability at most $`\sum_{q\mid j,\ q>T}1/q`$ of this event. Summing the row lengths gives cost

```math
\le \frac{2LR}{p}\sum_{q>T}q^{-2}.
```

For bounded $`q`$ we have $`r\asymp c`$ with fixed comparison constants. For large $`c`$ use the [fixed-ratio divisor window](../progressions/coincidence.md#1-a-divisor-window) on $`n`$ modulo $`v`$. Indeed $`r\mid b\mid v`$, so the density of the union of these divisibility conditions equals its natural density. This tends uniformly to zero as the lower cutoff on $`c`$ tends to infinity. Bounded $`c`$ costs $`o(1)`$ by (1), since $`c=g/\gcd(g,v)`$ and $`v\ll gN`$. Sending the fixed cutoffs to their indicated limits proves (3).

## 3. Ordinary and nilmanifold data

For an ordinary test with the mean subtracted, (2) follows by the proof of [External §1](../progressions/external.md#1-reducing-to-a-conditional-prime-step). Here are the dependencies. The prime averaging identity (8) there uses the fixed election and uniform time. The remainder bound uses the second moment, CRT independence of the finer levels at a fixed finite set of primes and the unmarked joint Haar law. To estimate the prime means at one centered factor, the exceptional source lattices have a point with horizontal coordinate at most $`\epsilon\sqrt p`$ in absolute value and scaled vertical coordinate of size at most $`\epsilon/\sqrt p`$. Nonzero pure vertical points are impossible for large $`N`$. Thus (3) bounds the contribution by $`O(\epsilon^2/p)`$ on taking $`R=L=\epsilon\sqrt p`$. On the remaining compact range the centered index-$`p`$ average tends uniformly to zero by the same proof. These are all the steps for a linear lattice with one horizontal coordinate.

We can include every fixed finite system of [nilmanifold coefficients](../nil-marks/coefficients.md#2-the-observation) in the observations. Apply [the central Fourier mode argument](../nil-marks/prime.md#3-a-central-fourier-mode) and [the descent](../nil-marks/prime.md#4-completing-the-first-moment-argument). Its small-window estimate (5) follows directly from (3) with fixed $`R,L`$, since the new short vector is again in a linear grid lattice. The coefficient law is valid for pairwise separated steps. No other step needs a hypothesis on $`W`$ beyond the election, size and moment bounds. These proofs work first for centered intervals. The subinterval extension in the same reference uses one-sided intervals starting at zero, restriction to sublists with unchanged election and a finite mesh, and applies verbatim at any fixed $`K`$. This proves (2) with structured marks, including bounded-complexity nilsequences at the original indices.

## 4. Arbitrary marks

On a compact chart, group proportional columns of each factor into one mark on their primitive line. Work by extraction from an arbitrary subsequence. Use the bounded cyclic approximations of [the grid argument](../grid-independence/rational.md#3-a-common-approximation), taking the approximations increasingly slowly. More explicitly, include countably many fixed uniformity orders and choose a diagonal approximation on each required window. We can do so using the same nested classes for every order in (4) of that argument. The $`L^2`$ Cauchy bound there allows us to keep the approximation fixed to any desired accuracy in mean square at the tested column. For the diagonal choice one imposes the Cauchy bounds up to each finite stage before advancing the stage. Thus if every mark is replaced, (2) follows from §3 and the uniform second moment of $`X`$.

Expand the difference, and call a resulting product $`b_N`$. Fix a distinguished remainder on one primitive line in one factor. We record the cancellation property needed at each fixed prime cutoff. On a common source chart, with any finitely many rational pullbacks of the marks, if this remainder is alone on its rational line the unweighted integral tends to zero. Indeed in its own grid the calculation in [exact summation](../grid-independence/rational.md#4-exact-summation-for-fixed-shifts) applies with fixed rational forms. Group the other proportional forms, which still give bounded arbitrary functions on their respective lines. The distinguished remainder has vanishing uniformity norms at every fixed order. If its argument is a fixed rational multiple on an integral domain, use that rational form in the cyclic calculation itself and retain the integrality congruence in the weight. For the other grids use [separation of the colored systems](../grid-independence/README.md). Ordinary tests in a common chart can be approximated by sums of products. These arguments also give $`\mathbb E b_N=o(1)`$ without pullbacks.

Now apply the [prime moment calculation, §§1–3](../ray-colors/primes.md). At a prime $`p\equiv1\bmod m`$, with $`m`$ the common initial level, omit the target test if a nonzero source column of the distinguished factor remains bounded in the chosen window after multiplication of its vertical coordinate by $`p`$. The cost against $`A_{p/K}`$ is $`O_K(p^{-2})`$ in upper limit by (3), with the fixed chart bounds implicit. Write $`b_{p,N}`$ for the surviving part of $`b_N(pt)`$. Each primitive target column in this factor now pulls back to a primitive source column divided by $`p`$. On ordinary charts at the finer levels the horizontal arguments are fixed rational linear forms of the original source indices. For each fixed tuple of primes the chart reductions use only finitely many choices on compact ranges. Exhaustion and null boundaries suffice.

The sixth moment argument there uses exactly the preceding cancellation for a prime appearing once with no shared line, and otherwise the unweighted prime line bound $`1/(p+1)`$ in this dimension. For clarity, make a graph on the distinct primes, joining any two sharing a marked line in this factor. The latter bound applies along a spanning forest, exposing each new prime after its parent, since the new line modulo that prime is uniform independently of the old level and the exposed primes. There are boundedly many lines per prime. In every surviving term each component uses at least two of the six slots. For $`l`$ distinct primes in $`[Q,2Q)`$ in $`c`$ components the cost is $`O(Q^{-(l-c)})`$, with $`c\le3`$. Hence for any $`n`$ primes in the block the sixth moment of their sum has upper limit $`O(n^3)`$. Dyadic subdivision gives the maximal partial sum bound $`O(\sqrt Q)`$ in sixth norm.

The prime identity gives $`\mathbb E X b_N`$ up to $`O_K(H_P^{-1/2})`$ as

```math
\frac1{H_P}\sum_{p\le P}\mathbb E X_p(t)b_N(pt),\qquad
H_P=\sum_{p\le P}1/p,
```

where $`X_p`$ uses $`I_v/p`$ and the sums use the indicated primes. The identity follows also for the stated intervals because each has length at most $`2K`$ in the scaled coordinate. The omitted terms cost $`O(1/H_P)`$. In a dyadic block the primes contributing to a given retained hit lie in an interval and the hit is counted by $`A_{Q/K}`$. Thus the block costs at most twice its $`L^{6/5}`$ norm times the sixth norm of the maximal partial sum. The former is $`O_K(Q^{-5/6})`$ by integrality and the second moment. The upper limits are therefore summable in dyadic $`Q`$. Take $`N\to\infty`$ first at fixed $`P`$, then $`P\to\infty`$. This proves (2) for every remainder term.

Fixed compact chart tests and finite mark products suffice by bounded approximation and the second moment. Increasing the levels, charts and mark families gives the asserted conditional expectation.
