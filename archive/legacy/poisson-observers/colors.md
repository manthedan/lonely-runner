# Amplification with windows and recovery of raw counts

[Main results and proof index](README.md)

## 1. Equality on the miss

Use the setting of [Lemma 3](windows.md#1-fixed-windows-and-independent-levels). We claim

```math
\mathbb E[F_H P]=(\mathbb E F_H)(\mathbb E P)+o(1). \tag{7}
```

We check every use of the slow event in [pair amplification](../pair-amplification/README.md#2-proof-map).

First consider the count of all centers on a fixed compact fast scale $`[A,LA]`$ in two separated bounded intervals of $`NA(t-z)`$. Use a large fixed prime $`p\nmid D`$. In the normalization multiplying all labels and scales by $`p^{K_N}=N^{o(1)}`$ tending to infinity, keep the menu choices of the original labels. The miss at time $`t`$ on the multiplied list is the original miss at $`p^{K_N}t`$, directly by (3). After multiplication every fixed integral power $`p^e`$ with $`e\in\mathbb Z`$ gives integral slow labels still divisible by $`D`$, for large $`N`$.

For the [conditioning on many events](../pair-amplification/amplification.md#2-many-slow-events) use the bits $`F_e`$ testing absence of

```math
p^e NB(t-n/(p^e h))\in J_{h,n\bmod D}
  \qquad(h\in H,\ n\in\mathbb Z). \tag{8}
```

We now use the normalized labels and scales. The bit $`F_0`$ is $`F_H`$. For any fixed finite collection of $`e`$ the product is again a miss test of type (3), using labels $`p^e h`$ and windows $`p^{-e}J_{h,c}`$. If a new label occurs more than once, take the union of its windows at each residue. This is another finite menu. The slow list remains in a compact range at scale $`B`$. For each fixed exponent the old and new defects divide each other up to a factor $`p^{|e|}`$, so both denominator conditions persist.

The bit $`F_e`$ is read on the marked Poisson process at rational dilation $`p^e`$, because $`D\mid p^e h`$ gives the residue identity of [Slow windows §3](windows.md#3-many-shifts-and-products-of-primes) also for negative $`e`$. The real window is bounded before this dilation. Thus the same intensity overlap $`O(p^{-|e-e'|})`$ proves the mixing used in that argument, including the step with the conditional expectation of the fast count given all the bits.

For $`j_i=iJ`$ as in that proof set $`G_0=\prod_l F_{-j_l}`$. For the transported pairs with smaller valuation $`b`$ far below the slow labels, the [transport identity](../pair-amplification/transport.md#1-the-copies) takes the form

```math
G_0(p^{j_i}u+r/p^b)=\prod_l F_{j_i-j_l}(u).
```

In fact the change of numerator at $`p^{-j_l}h`$ is $`rh/p^{b+j_l}`$, a multiple of $`D`$. The factor $`p^{-j_l}`$ in the real test on the left becomes $`p^{j_i-j_l}`$ on the right. Every use of a nonnegative pair test or its complement on the enlarged square is covered by Lemma 3. In particular its fast level may be any fixed $`p`$-power in [the image test](../pair-amplification/transport.md#2-recognizing-the-images), since all normalized fast labels are eventually divisible by that power. Translating a copy by $`O(1/(NA))`$ still changes $`G_0`$ on a set of probability $`O(B/A)`$, with constants depending on the fixed dilations. This gives the same contradiction by conditional variance.

In [removing the valuation cuts](../pair-amplification/cuts.md) the lower-label averaging follows from the first shift application in [Slow windows §2](windows.md#2-poisson-law-and-shifts), with the higher tests unchanged under the shifts because $`p\nmid D`$. At a compact valuation part, its slow miss is a bounded-window observation of its full process, using the integral residue $`-a\bmod D`$. This is also true of the higher slow list in the shift-invariant observation there, so the prime-time independence assertion applies. The cost of deleting slow labels is still bounded by (4). The small parts use the first-moment assertion of Lemma 3.

Finally the [speed partition and completion](../pair-amplification/speeds.md) use only the boundary count of the slow event and the first and second moment comparisons. The completion at a fast representative works with (5), because on period $`M`$ the denominator and reduced numerator identify all competing fast labels and their marks. This yields (7) with the two prescribed fast assignments. All uses of a fast level other than $`M`$ were in the intermediate proof for the count of all centers.

## 2. Slow vacancy bits

Return to the period $`D`$ in [Theorem 1](README.md#1-a-finite-assertion). For a single slow count in (1), (7) gives

```math
\mathbb E[P\,\mathbf1_{\{U_j=0\}}]=\mathbb E P\,\Pr(U_j=0)+o(1). \tag{9}
```

Indeed first take a compact range of $`h/B`$. Round all interval endpoints after converting (1) to the real coordinate $`NB(t-n/h)`$ by multiplying them by $`B/h`$. A common mesh of width $`\epsilon`$ now gives a finite menu of bounded unions of intervals. The probability of any discrepancy is $`O(\epsilon)`$ by summing over the slow labels, with constants depending on the compact range. Take time $`t/D`$ on the unit circle and labels $`Dh,Dv`$ with scale $`DB`$. This preserves the menu and gives precisely the independent levels in (7) with $`M=D`$. The ratio condition for the fast list is unchanged, as are the slow hypotheses up to fixed factors. The fast tests are uniformly integrable by the distinct-center theorem, so one may send $`\epsilon`$ to zero. Removing the slow compact range uses the same argument, with the probability of changing a count bounded by $`2R/N`$ per omitted slow label, since the original windows lie in $`[-R,R]`$.

Equation (9) applies also to products of finitely many such vacancy bits. Indeed the product is one vacancy using unions of the intervals. Thus (2) holds with $`U`$ replaced by the vector of vacancy bits, by expansion of any bounded function on a fixed finite cube. Equivalently, its correlation with $`P-\mathbb E P`$ is $`o(1)`$ uniformly over all functions bounded by one in absolute value.

## 3. Coloring the slow labels

We now count arbitrary multiplicities. Color the slow labels independently and uniformly with $`b`$ colors, independently of time. For the $`j`$th test of (1) approximate $`U_j`$ by the number of nonempty colors of that test. Each nonemptiness is one minus a vacancy indicator of the preceding kind, for a fixed coloring.

Here is the error estimate. Let $`W`$ count slow hits in the entire enclosing phase box $`[-R,R]`$. For large $`N`$ this contains at most one numerator at each label, and $`\mathbb E W\le 2RC`$. For any fixed $`L`$, averaging over the coloring,

```math
\Pr(\text{any discrepancy in the vector})
  \le 2RC/L+\binom L2/b. \tag{10}
```

Indeed if $`W\le L`$ it suffices that all present labels have different colors. The same condition serves for every test even when a single center has many witnesses. Choose a deterministic coloring with probability of error at most the right side, separately for each $`N`$.

For fixed $`L,b`$ all bounded functions of the approximating vector satisfy (2) in the correlation form of §2. By uniform integrability of $`P`$, choosing $`L`$ and then $`b`$ sufficiently large makes the upper limit of the error in this correlation arbitrarily small uniformly over the bounded functions. Taking the supremum over functions of $`U`$ of magnitude at most one gives exactly the norm in (2), proving Theorem 1.
