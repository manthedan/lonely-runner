# Rare choices of primes

[Theorems](README.md) · [The lattice at a selected prime](lattice.md)

## 1. A test of the full profile

Use [the setting of the theorems](README.md#1-setting) at a fixed real window $`|s|\le R`$. Write $`\lambda`$ for ordinary probability on the component $`\omega`$, and $`dj`$ for Haar probability on the finite label $`j\in K`$. Use

```math
H=\log\log T,\qquad I_*=\{p:H^2\le p\le T\},\qquad
A=\{p\in I_*:a\in pK\},
```

with prime indices only, and write $`d(F)=\prod_{p\in F}p`$.

We record a quantitative form of the [short list proof](../phase-lists/prediction.md#2-success-and-cost-of-a-test). For every $`\epsilon>0`$ there is a constant $`C`$ such that for all sufficiently large $`T`$ we can test subsets $`F\subseteq I_*`$ from the observation $`(\omega,j,\Phi)`$. The true $`A`$ passes with probability at least $`1-\epsilon`$ on the normalized singular measure $`\mathbb P_s`$. At each $`(\omega,j)`$ the tests satisfy

```math
m_{\mathrm{Haar}}\{\Phi:F\text{ passes}\}\le
  e^{CH}/d(F). \tag{1}
```

Use zero when the test was left undefined. Indeed, reject all sets containing primes discarded in forming [the retained profiles](../phase-lists/exchange.md#1-the-retained-profiles) or failing the size and bin restrictions there. The actual profile is retained except on vanishing mass by that proof. The singular-part test at $`d=d(F)`$ then has the two claimed bounds by [(12) of Prediction](../phase-lists/prediction.md#2-success-and-cost-of-a-test). The sets of discarded primes in this construction depend only on the component. We may make all choices measurable in the ordinary law, setting tests to zero on null exceptions.

Also the law of $`(\omega,j,\Phi)`$ on $`\mathbb P_s`$ is absolutely continuous with respect to

```math
d\lambda(\omega)\,dj\,dm_{\mathrm{Haar}}(\Phi). \tag{2}
```

This is [the residual first-point argument](../phase-lists/prediction.md#3-the-number-of-accepted-profiles). It is here that we use the hypothesis on the first point.

## 2. Removing a small reciprocal sum

Let $`B_T=B_T(\omega,j)\subseteq I_*`$ be any measurable choice with

```math
H^{-1}\sum_{p\in B_T}\frac1p\longrightarrow0
  \quad\text{in probability under }\lambda\times dj.
\tag{3}
```

Then on $`\mathbb P_s`$,

```math
|A\cap B_T|/H\longrightarrow0 \tag{4}
```

in probability and in mean.

Indeed take $`\delta>0`$ fixed. At given $`(\omega,j)`$, with $`b=\sum_{p\in B_T}1/p`$, the Haar probability that **any** passing $`F`$ has $`|F\cap B_T|\ge\delta H`$ is at most, for $`L>1`$,

```math
e^{CH}L^{-\delta H}
\prod_{p\in I_*}\left(1+\frac{L^{1_{\{p\in B_T\}}}}p\right)
  \le\exp\big((C+1-\delta\log L)H+Lb+O(1)\big).
```

Here we used (1) and the prime reciprocal sum estimate. Choose $`L`$ so the coefficient of $`H`$ is negative, and use (3), capping probabilities by one. Thus the event has probability tending to zero in (2), hence also under $`\mathbb P_s`$. Since $`\epsilon`$ in §1 was arbitrary, this proves convergence in probability in (4). The second moment of $`|A|/H`$ is bounded by domination of the displacement by a constant multiple of Haar and independence of the prime divisibility events there. This proves convergence in mean.

The conclusion also holds with $`I_*`$ replaced by all primes up to $`T`$, since the expected number of extra agreements is $`o(H)`$ by the same domination.

## 3. Several primes

Fix $`k\ge1`$. Suppose $`\mathcal B_T=\mathcal B_T(\omega,j)`$ is a measurable set of ordered $`k`$-tuples of distinct primes in $`I_*`$ with

```math
b_k=\sum_{(p_1,\ldots,p_k)\in\mathcal B_T}
  \frac1{p_1\cdots p_k}=o_{\Pr}(H^k)
```

under $`\lambda\times dj`$. Then $`|\mathcal B_T\cap A^k|=o_{\Pr}(H^k)`$ under $`\mathbb P_s`$, also in mean after normalization.

Take $`\delta>0`$ and suppose a passing set $`F`$ of size at most $`2H`$ has at least $`\delta H^k`$ of the tuples. Choosing one tuple rules out at most $`k^2(2H)^{k-1}`$ other tuples meeting it, counting also the chosen tuple. For $`n=\lfloor cH\rfloor`$ with $`c>0`$ sufficiently small in terms of $`\delta,k`$ there are thus at least $`(\delta H^k/2)^n`$ ordered sequences of $`n`$ disjoint such tuples. By (1), summing over these sequences, the Haar probability that any such $`F`$ passes is bounded by

```math
\frac{e^{CH} b_k^n}{(\delta H^k/2)^n}
\prod_{p\in I_*}(1+1/p).
```

Indeed after prescribing the disjoint tuples, additional primes in $`F`$ cost the displayed product. This tends to zero in probability over $`(\omega,j)`$ by the bound on $`b_k`$. Finish as in §2, using $`|A|\le2H`$ except on vanishing mass and bounded normalized moments of $`|A|`$ of every fixed order by domination. This proof allows the same extension to all primes up to $`T`$.

## 4. Two phases at one pair

Assume that two cosets are marked and their phases $`\Phi_1,\Phi_2`$ have product Haar law in the joint real ergodic components, as for [distinct link blocks](../prime-peaks/rotations.md#3-relations-between-several-spaces). Use the same pair measure for both. The joint distribution of $`(\omega,j,\Phi_1,\Phi_2)`$ there is absolutely continuous with respect to $`\lambda\times dj`$ times product Haar. Indeed in the proof of (2) both phases at the origin belong to the real Kronecker factor, so [the same conditional first moment](../prime-locality/recurrent.md#2-the-extended-process-and-its-factor) gives this statement with the joint Haar law. The component of the original ordered process is retained in $`\omega`$. One may work in any joint lift with the indicated individual ergodic phase lifts and product Haar law.

For each phase use its singular event, that is, a measurable carrier of $`\sigma_{i,z}`$ of conditional Haar measure zero. These events are defined up to pair null sets by the individual decompositions. Their intersection has zero pair measure. Indeed if it has positive mass, its conditional law after normalization is dominated up to constants by each of the two individual singular laws in the corresponding marginal. Apply §1 to both, taking $`\epsilon`$ small enough that the actual $`A`$ passes both tests with probability greater than $`3/4`$ on this intersection.

The displacement is still dominated by Haar up to a constant, so with probability tending to one $`|A|\ge H/2`$. For these sizes $`d(A)\ge H^H`$. Under product Haar of the phases, given $`\omega,j`$, the probability of any such set passing both tests is at most

```math
\sum_{F:\,d(F)\ge H^H}\frac{e^{2CH}}{d(F)^2}
  \le e^{2CH}H^{-H} e^{H+O(1)}.
```

This tends to zero, contradicting absolute continuity. This proves the assertion for simultaneous singular events, without any claim of independence of the conditional measures at pairs.
