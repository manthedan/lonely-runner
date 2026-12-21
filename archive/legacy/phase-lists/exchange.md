# Replacing an agreement profile

[Theorem](README.md) · [Larger windows](windows.md) · [Prediction](prediction.md)

## 1. The retained profiles

Use $`I,H`$ of [the array](windows.md#1-the-array). All probabilities of discards refer to the finite pair measure on $`|s|\le R`$ or a measure bounded by it. The displacement of the whole process has Haar intensity even given the full set of lists $`J_A`$, by [the invariant event calculation](../prime-layers/change.md#1-pair-measure). It thus suffices for profile discards to use a Haar finite displacement $`a`$ given these lists.

With loss $`o(1)`$ none of the excluded primes of $`I_*`$ divides $`a`$, and none of $`p\in I`$ has $`a\in p^2K`$. Indeed use the reciprocal bound of §1 of the array and $`\sum_{p\ge H^2}p^{-2}=o(1)`$. Set

```math
d=\prod_{p\in I:\,a\in pK}p.
```

We may impose that $`d`$ have at most $`2H`$ prime factors and $`\log d\le H\log T`$, with further loss $`o(1)`$. The number of factors has mean and variance at most $`H+O(1)`$ by independence and the prime reciprocal sum estimate, and the mean of $`\log d`$ is $`O(\log T)`$.

For $`i\ge0`$, $`P=2^i`$, let $`\mathcal D_i`$ consist of all squarefree products in $`[P,2P)`$ of at most $`2H`$ primes in $`I`$, including $`1`$ when applicable. Write $`M_i=|\mathcal D_i|`$. Keep only $`i\le H\log T/\log 2`$ with

```math
M_i\ge P e^{-2H}. \tag{6}
```

Indeed, for any given $`d`$ prescribing valuation one at its prime factors and zero elsewhere in $`I`$ has Haar probability

```math
\frac1d\prod_{p\in I}(1-1/p).
```

Thus the loss from the lower bound in (6) is at most $`O(H e^H)e^{-2H}=o(1)`$. From now on we work on these bins with the prescribed valuations on $`I`$. No extra restrictions such as $`\log d\le H\log T`$ are needed within them.

## 2. Exchange and its two marginals

For a retained profile $`d\in\mathcal D_i`$ choose $`q`$ uniformly in $`\mathcal D_i`$ and $`b`$ uniformly in $`\{0,\ldots,q-1\}`$. Put $`j_0`$ equal to the representative of $`j\bmod d`$ between $`0`$ and $`d-1`$. Send the full process to

```math
X'_q=D_q X_0+b,\qquad
X_0=D_{1/d}(X-j_0). \tag{7}
```

Additions and subtractions of integers here affect only the finite coordinates. The new displacement is $`(s',a')=(q/d)(s,a)`$, with $`|s'|\le2R`$ and with profile precisely $`q`$ on $`I`$. The invariant lists and thus $`I`$ are unchanged. For fixed $`d,q,j_0,b`$ the two data sets correspond bijectively, including the specified residue of each first point. Indeed the inverse uses $`D_{d/q}`$ after subtracting $`b`$ and then adds $`j_0`$. This works also when $`q,d`$ share factors.

As in [phase transport](../prime-layers/phase.md#1-conditioning-and-transport), the phase changes in joint law by

```math
\Phi'=(q/d)\Phi+c_\omega, \tag{8}
```

with a constant depending also on the fixed integers in (7). This follows by composing the prime changes, or lifting to the common process and projecting to both residues. In particular the rational space and drift are the same. Countably many such transformations may be used simultaneously. We use measurable constants. For example on each component match the two joint laws of configuration and phase by a translation. The set of translations doing so is nonempty and compact since integration of bounded continuous tests depends continuously on the translation in the compact phase group. In basis coordinates a countable determining family and nested finite covers of vanishing mesh give a measurable choice. By the bijection of data, the conditional phase law is carried to the new conditional phase law. The same holds separately for its singular part since the phase change preserves Haar measure.

The source marginal of this experiment is bounded by the pair measure on $`|s|\le R`$, including phase, and the target marginal by that on $`|s'|\le 2R`$. To check the latter, fix the invariant lists, $`i,d,q`$. At fixed $`j_0,b`$ the transformed pairs have first label congruent to $`b\bmod q`$. The time interval of roots has length $`q/d`$ instead of one. Summing over $`j_0`$ and averaging over $`b`$ gives the factor $`(q/d)d/q=1`$ on the target profile $`q`$, using real stationarity and the prescribed target root residue. Summing over the $`M_i`$ source profiles costs exactly the reciprocal of the probability of choosing $`q`$. Distinct target profiles are disjoint, and any additional restrictions of the source only decrease these measures. This also proves both bounds with the singular parts alone.

## 3. Counting repeated frequencies

For an ordinary configuration $`X`$ use the lattice, norm and overlap notation of [the small pairing estimate](../prime-layers/short.md#1-phase-and-lattice). Fix $`B\ge1`$ and an arbitrarily small tolerance for target losses.

**Lemma 2.** We can test each target component alone, discarding at most the given tolerance in target mass for large $`T`$, such that the following holds. At fixed $`\omega,d,j_0`$, use arbitrary choices of $`b`$ in (7). For any fixed nonzero rational row $`w`$ the number of different $`q`$ at passing targets with

```math
w=(q/d)w_q,\qquad w_q\in\Gamma^*(X'_q),\qquad
\|w_q\|_{*,X'_q}\le B \tag{9}
```

is at most $`\exp(C H)`$ for a fixed $`C`$. This count does not charge for different choices of $`b`$ at a given $`q`$.

Choose $`a_*>0`$ small and require $`a_B(X'_q)\ge2a_*`$ and [Lemma 1](windows.md#1-the-array) at each passing target. Require in addition at most $`C_0H`$ marked primes in $`I`$, where $`p`$ is marked in $`X'`$ if $`D_pX'`$ has overlap $`a_B\ge a_*`$ and a nonzero integral dual row of norm at most $`B`$ and pairing with $`u`$ of magnitude at most $`B/p`$. The ordinary expected number of marks is

```math
O_B\left(\sum_{p\le T}1/(a_*p)\right)
  =O_B(H/a_*)
```

by invariance under $`D_p`$ and [the small pairing estimate](../prime-layers/short.md#2-a-count-in-a-time-interval). These cuts suffice for the tolerance by first taking $`a_*`$ small, then $`C_0`$ large and finally $`T`$ large. We use the target bound in §2 and absolute continuity of the component marginal of the fixed target pair window with respect to the ordinary law.

Fix one passing choice $`q,b_q`$ realizing (9). For a second such $`v,b_v`$ let

```math
g=(q,v),\qquad Q=q/g,\qquad V=v/g.
```

The components of $`D_V X'_q`$ and $`D_Q X'_v`$ differ by an integral translation in finite coordinates, so their modules agree. For each $`s\mid Q`$ prime we have $`l_{X'_v}(s)=l_{X_0}(s)`$ by [(3)](windows.md#1-the-array) since $`s\nmid v`$. Put aside the primes in

```math
\bigcup_{\substack{s\mid q,\ s\ {\mathrm{prime}}\\
l_{X_0}(s)\ {\mathrm{defined}}}}
J_{l_{X_0}(s)}.
```

There are at most $`2rH`$, independently of $`v`$.

We claim that every prime $`p\mid V`$ outside this union is marked in $`X'_q`$. Take $`l=l_{X'_q}(p)`$. At every place $`\ell\ne l`$ the row $`w_q/p`$ is integral on $`K_\ell(D_pX'_q)=pK_\ell(X'_q)`$. At $`l`$ none of the primes dividing $`Q`$ has exceptional place $`l`$ in $`X'_v`$, since $`p\in J_l`$. Thus [(4)](windows.md#1-the-array) gives

```math
(V/p) K_l(D_p X'_q)
\subseteq K_l(D_V X'_q)
  = K_l(D_Q X'_v)=Q K_l(X'_v).
```

Here we use all subproducts, first adjoining the factors of $`V/p`$, and on the other side those of $`Q`$. Since $`w_q/p=(V/p) w_v/Q`$, we have integrality also at $`l`$. By [(5)](windows.md#1-the-array) this row has norm at most $`B`$ in $`D_pX'_q`$, and the overlap there is at least $`a_*`$. Its real pairing is bounded by $`B/p`$. This proves the claim.

Every prime factor of $`v`$ therefore belongs to the fixed set of primes dividing $`q`$, put aside, or marked in $`X'_q`$. There are at most $`(2+2r+C_0)H`$ such primes. Since $`v`$ is squarefree this proves Lemma 2.
