# A sieve for bounded numbers of residues

[Main results and proof index](README.md)

Let $`P,A,H\to\infty`$ with $`\log A=o(\log H)`$. Suppose a decision $`B(m)\in\{0,1\}`$ is determined by congruence tests of moduli at most $`A`$ with prime divisors at least $`P`$. At each prime suppose all the requested residues at prime powers come from at most $`K`$ compatible towers, for a fixed $`K`$. A tower specifies one residue at each power, consistent on reduction. The number of tests can be arbitrary. Write $`\beta_*`$ for the probability that $`B=1`$ under the ideal law of independent uniform prime-power coordinates, with compatible digits at each prime.

## 1. An approximation by low orders

Let $`H'`$ be any integer with $`H^{1/2}\le H'\le 2H`$. Average $`m`$ on $`H'`$ consecutive integers. We prove, uniformly in the decision and the interval, that

```math
\mathbb E_m B(m)=\beta_*+o(1). \tag{1}
```

In addition, for any $`\xi>0`$ there is an $`F=F(K,\xi)`$ and a trigonometric polynomial $`T(m)`$ with frequencies of denominator at most $`A^F`$ such that for large $`H,P,A`$

```math
\sum_\alpha|\widehat T(\alpha)|^2\le 2,\qquad
\mathbb E_m |T(m)-B(m)|^2\le\xi. \tag{2}
```

The coefficients are grouped at distinct frequencies modulo one. We use the same polynomial on the ideal law, where these characters are orthonormal.

First set all tests of $`p`$-power components requiring two or more digits to false. This changes the decision with probability at most

```math
K \sum_{P\le p\le A}(p^{-2}+1/H')=o(1)
```

under either law. A prime is active if it meets one of its at most $`K`$ first-digit requests. The modified decision $`f`$ depends only on the active primes and their requested digit values.

Place the primes into the bands

```math
A^{2^{-i-1}}<p\le A^{2^{-i}},\qquad i=0,1,\ldots.
```

The ideal active count $`X_i`$ in each band is a sum of independent indicators of total mean at most $`C_K`$, by the dyadic prime estimate. Only finitely many bands are nonempty. A pattern specifies active digits on a subset of primes, at most one digit per prime. For a pattern $`S`$, let $`f(S)`$ denote the decision when exactly that pattern is active, with the empty state used at the other primes. Define

```math
a_S=\sum_{R\subseteq S}(-1)^{|S|-|R|} f(R),\qquad |a_S|\le 2^{|S|}.
```

With $`k_i=J+i`$ for a large fixed integer $`J`$, take

```math
T(m)=\sum_{S:\, |S_i|\le k_i\ \forall i} a_S
\mathbf1_{\{m\text{ meets every request in }S\}},
```

where $`S_i`$ denotes the part in band $`i`$. Each summand is a multiple of a single residue indicator with modulus at most $`A^{\sum_i k_i 2^{-i}}=A^{2J+2}`$. Take $`F=2J+2`$. The sum of absolute coefficients before expanding these indicators into characters is at most $`A^{3F}`$ for large $`A`$. Indeed a squarefree modulus $`a`$ supports at most $`a`$ digit patterns, each costing at most $`2^{\omega(a)}\le a`$, and one sums over $`a\le A^F`$.

At any realized pattern the full expansion gives $`f`$ by inclusion and exclusion. If no band exceeds its limit, $`T=f`$. In general, summing out the bands that meet their limits by inversion first gives

```math
|T|\le\prod_{i:\ X_i>k_i}3^{X_i}. \tag{3}
```

Indeed after summing out the unrestricted bands we are taking differences only over subsets of the remaining active digits, with all unrestricted digits held at their realized values. Summing $`2^{|S|}`$ over those subsets gives (3).

Under the ideal law,

```math
\mathbb E 81^{X_i}\mathbf1_{\{X_i>k_i\}}
  \le 2^{-k_i}\mathbb E 162^{X_i}\le 2^{-k_i}e^{161 C_K}.
```

By independence across bands, $`\mathbb E |T|^4\le\prod_i(1+2^{-k_i}e^{161 C_K})\le 2`$ for $`J`$ sufficiently large. This also proves the coefficient energy bound by orthogonality. Under the interval law the fourth moment changes by at most $`A^{12F}/H'=o(1)`$, since any product of four residue indicators is empty or a single residue indicator, whose mean changes by at most $`1/H'`$. The same comparison works for the first moment.

Finally the chance of any overflow on the interval is at most

```math
\sum_i \mathbb E\binom{X_i}{k_i+1}
  \le\sum_i\frac{C_K^{k_i+1}}{(k_i+1)!}+o(1).
```

This follows by expanding into patterns, first for the ideal law by independence, then on the interval. In this expansion every pattern has modulus at most $`A^{J+1}`$ since $`(J+i+1)2^{-i}\le J+1`$. There are $`O(A^{2J+2})`$ patterns in total, by summing the digit choices over moduli. Cauchy–Schwarz with the fourth moment bound now gives (2) under both laws by taking $`J`$ large in terms of $`K,\xi`$ and then taking the parameters large. Since $`\xi`$ can be arbitrarily small and the first moments of $`T`$ agree up to $`o(1)`$, this also proves (1).

## 2. Prescribed residues and far counts

If $`m`$ is initially uniform on $`[0,H)`$ and $`1\le d\le H^{1/3}`$, then uniformly in $`d`$ and the prescribed class $`m\equiv c\bmod d`$,

```math
\Pr_H(B=1,\ m\equiv c\bmod d)
  =\Pr_*(B=1,\ m\equiv c\bmod d)+o(1)/d. \tag{4}
```

Here $`*`$ denotes the ideal law. Indeed substitute $`m=c+d n`$. At each prime a previous tower is inconsistent with the prescribed digits, already decided, or requests a single compatible tower in the remaining digits of $`n`$. This follows by division by the common power and inversion of the unit part of $`d`$. The number of towers per prime remains at most $`K`$, and the moduli are no larger than before. Apply (1) to the interval of $`n`$, whose length is $`H/d+O(1)\ge H^{1/2}`$, and use the same transformation for the ideal conditional measure.

Now let the decision depend measurably on $`t`$ as well, with the hypotheses uniform at every $`t`$. Write $`\beta_*(t)`$ for its ideal probability. For $`C,\mu`$ and $`Y`$ as in the [far count proposition](far.md), if $`\log A=o(\log Y)`$, then

```math
\int_0^1\left|
\mathbb E_m C(t+m\vartheta) B(t,m)-\mu\beta_*(t)
\right|\,dt=o(1). \tag{5}
```

To see this, subtract $`\mu`$ from $`C`$ using (1). For any fixed $`\xi>0`$ replace the decision by the polynomial in (2) at each $`t`$. This costs at most $`\sqrt{6\xi}`$ in integrated absolute error by Cauchy–Schwarz, since the retained count has second moment at most six by the [distinct-center estimate](../short-relations/moments.md#1-two-nearby-times).

For the polynomial use Cauchy–Schwarz on its frequencies. Its coefficient energy is at most two, and the integrated squared correlations tend to zero by [the far count estimate (2)](far.md) at frequency cutoff $`A^F`$, since $`F`$ is fixed before taking the limit. Let $`\xi`$ tend to zero. This gives (5) without a separate exceptional set for each residue class.
