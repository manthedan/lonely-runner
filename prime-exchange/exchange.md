# A comparison under rational dilations

[Main results and proof index](README.md)

## 1. A measure with one residual finite coordinate

Let $`Z`$ have the ordinary Poisson law of [Influence §1](influence.md#1-a-mark-and-an-integral-window), and take a decreasing test $`F`$ as there. Use coordinates

```math
(l,e,d,Z),\qquad
e\in\mathbb R^b,\quad d\in\mathbb A_f,
```

where $`l`$ is a label in a standard Borel space with finite measure $`\sigma`$. Take $`b\ge1`$. Let $`\lambda`$ be a positive measure with the following properties.

* Its projection to $`(l,e,d)`$ is at most $`\sigma(dl)\,de\,dd`$ for Lebesgue and finite adelic Haar measures, the latter giving $`\widehat{\mathbb Z}`$ mass one.
* Its projection to $`Z`$ on every bounded $`e`$ and compact $`d`$ window is absolutely continuous with respect to the ordinary law of $`Z`$.
* With $`T_r(l,e,d,Z)=(l,re,rd,D_rZ)`$ we have $`\lambda(T_r E)=r^\gamma\lambda(E)`$ for some fixed $`\gamma`$ and every positive rational $`r`$.

**Theorem.** For every nonnegative bounded Borel test $`\phi(l,e)`$ supported on a bounded $`e`$ window,

```math
\int_{d\in\widehat{\mathbb Z}}\phi(l,e)F(Z)\,d\lambda
  \le \mathbb E F(Z)
\int_{d\in\widehat{\mathbb Z}}\phi(l,e)\,d\lambda. \tag{1}
```

The same holds with any fixed compact open condition on $`d`$ in place of integrality. In particular no absolute continuity of the *joint* measure in $`(d,Z)`$ is required.

First use $`\phi`$ uniformly continuous in $`e`$ uniformly over $`l`$. Such tests suffice by $`L^1(\sigma\times de)`$ approximation, using the marginal bound.

## 2. Choosing the schedule from $`d`$

Write $`E`$ for the given compact open window. Choose an integer $`m\ge1`$ so $`E`$ is specified by $`md\in\widehat{\mathbb Z}`$ and by $`md`$ modulo $`m^2`$. The case of zero Haar measure is immediate. Use [the bands and blocks](influence.md#2-choices-from-separated-bands) with all primes, further splitting each block into residues modulo $`m^2`$ **before** the size cutoff. The same geometric estimate on omissions holds with a fixed extra factor. The prime reciprocal estimate $`\sum_{p\le x}1/p=\log\log x+O(1)`$, or its asymptotic with constant and vanishing error, gives total retained weight $`k+o(k)`$ and weight $`1+o(1)`$ per band by the latter version.

Under normalized Haar measure on $`E`$, in all these bands the divisibility events are independent with probabilities $`1/p`$. Ignore a band if there is a prime in it with $`p^2\mid d`$. Also ignore it unless there is **exactly one** prime $`p`$ in its retained blocks with $`p\mid d`$. Here divisibility uses the local valuation. Otherwise use that prime and its block. This gives the schedule and a product $`P`$ of the chosen primes.

The probability of choosing a given block is at most $`H_B`$. Each band is used with probability bounded below by a positive constant for large $`k`$, by multiplying the probabilities of nondivisibility and summing over the single prime exceptions. The probability of any square divisibility is negligible by the sum of $`1/p^2`$. Independence between bands gives at least $`\delta'k`$ used bands with probability tending to one for some $`\delta'>0`$. Consequently this schedule satisfies [the influence lemma](influence.md#2-choices-from-separated-bands). Under $`\lambda`$ on a bounded $`e`$ window restricted to $`E`$, every exceptional schedule set of vanishing probability still has vanishing mass by marginal domination.

## 3. Exchanging primes

Use the independent uniform choices of $`Q`$ from the selected blocks. Send a point to $`T_{Q/P}`$ of that point. This preserves $`d\in E`$ and the schedule. Indeed it moves the single valuation one from the prime of $`P`$ to that of $`Q`$ in each selected band, and $`Q/P`$ acts as a unit congruent to one at the prescribed level. All other divisibility tests are unchanged. The reverse operation interchanges $`P,Q`$, with identical transition weight equal to the reciprocal of the product of the block sizes.

For any bounded measurable $`G`$ on the observation space, the integral over $`d\in E`$ of $`\phi(l,e)G(Z)`$ therefore differs by $`o(1)`$ from the integral of

```math
\phi(l,e)\mathbb E_Q G(D_{Q/P}Z).
```

In fact change variables for each schedule and each ordered choice $`P,Q`$. The Jacobian multiplier tends uniformly to one by $`|\log(Q/P)|\le1/k`$. Replacing $`\phi(l,(P/Q)e)`$ by $`\phi(l,e)`$ has vanishing cost by uniform continuity on a common bounded support. The weights sum to one in either direction, and the enlarged window has bounded mass.

For $`G=F`$, apply [the uniform estimate](concentration.md#1-the-estimate). On the common bounded window the exceptional observations have $`\lambda`$-mass tending to zero by absolute continuity on that fixed window. Exceptional schedules were treated in §2. This proves (1).

Only dilations supported on the primes used in the bands are needed. In particular one may use any subset of primes for which the specified size and probability conditions on schedules hold along some unbounded sequence of $`k`$. If the test only uses the integral window $`d\in\widehat{\mathbb Z}`$ there is no congruence splitting.
