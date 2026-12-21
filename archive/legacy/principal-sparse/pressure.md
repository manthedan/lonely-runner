# The two coverage costs

[Main results and proof index](README.md)

We prove [Theorem B](README.md#3-a-more-general-inequality). Take the disjoint lists $`L,H`$ in that theorem, with tight parts and sparse remainders $`R_L,R_H`$. Use [the lattice presentations](bands.md#3-lattice-presentations-and-sizes-of-coefficients) of the tight parts. We may choose any fixed finite integral prefixes of the classes, enlarging them in separate presentations as needed. The numerical densities and winning masses stay fixed on all further extractions.

## 1. Conditioning on slow misses

Let $`f_N`$ indicate no selected hit in $`L`$, using the original winning masks. Its boundary has at most $`2N\max(L\cup\{0\})=o(NB)`$ points. Let $`\mathcal O`$ denote all the limiting uncolored lattice observations in dimensions $`d\ge2`$, including congruences and offsets, and only the linear observations with levels when $`d=1`$.

Take joint subsequential limits of these observations, $`f_N`$, each fixed structured part's raw count, and the two sparse remainders' selected counts. Every fixed structured count is uniformly integrable by [Incidence §1](../progressions/incidence.md#1-conditional-counts). The selected counts have bounded second moments by [External §1](../progressions/external.md#1-reducing-to-a-conditional-prime-step). Write

```math
P=\mathbb E[f\mid\mathcal O],\qquad
S=\mathbb E[X_L\mid\mathcal O],\qquad
T=\mathbb E[X_H\mid\mathcal O],
```

where $`f`$ is the limit of the slow miss indicator and $`X_L,X_H`$ are the sums of raw counts over the **higher-dimensional structured parts** of $`L,H`$ respectively. We count each label with just its positive sign, so these conditional expectations are half the corresponding signed expressions in [Horizontal §1](../progressions/horizontal.md#1-classes-and-rational-layers).

By [Theorem C](flow.md#2-the-conditional-statement),

```math
\mathbb E[X_H f\mid\mathcal O]=T P. \tag{18}
```

Indeed the statement applies to each fixed higher-dimensional part from $`H`$, after the splitting into bounded speed ratios in [Bands §2](bands.md#2-partition-for-theorem-b). Condition (4) passes to sublists. First include any further finite system of observations, then exhaust the levels and classes by conditional expectation. Sum the resulting nonnegative identities. By [External](../progressions/external.md) the selected counts on $`R_L,R_H`$ have conditional expectations $`m_L,m_H`$ respectively. We use these latter statements without the multiplier $`f`$.

Let $`D_1`$ indicate at least one raw hit in any one-dimensional structured part from either list, and write $`Q_1=\mathbb E[D_1\mid\mathcal O]`$. These definitions make sense for the countable systems, since the expected number of raw hits in a tail is at most twice its limiting label density. The following inequalities hold almost surely.

```math
\begin{aligned}
  P&\ge 1-m_L-S-Q_1,\\
  P(1-T)&\le m_H+Q_1.
\end{aligned} \tag{19}
```

For the first, a selected hit in $`L`$ is either a selected remainder hit or a raw hit in a structured part. For the second, when $`f_N=1`$, the selected hits in $`H`$ cover all but $`o(1)`$ in probability by hypothesis. Use (18) on the higher-dimensional part and bound the other contributions by their unweighted counts or hit indicators. Formally first use a finite prefix, allowing error at most twice the omitted label fraction in either probability statement. Pass to joint limits, using the discrete topology for counts and indicators. Exhaust the prefixes and take conditional expectations. This proves (19).

## 2. Removing the one-dimensional terms

For every $`\epsilon>0`$, on a positive-probability event depending only on the one-dimensional linear observations, $`Q_1\le\epsilon`$. This is [the short-vector test of Horizontal §2](../progressions/horizontal.md#2-independent-extra-offsets-and-dimension-one). To recall it, discard a tail of small limiting density. Since all one-dimensional layers are nonzero by (1), after averaging over their offsets the conditional mean of the tail is twice that density. In the finitely many prefix classes require a sufficiently short primitive vector in each linear lattice. Every occupied bounded layer window then has many points in a fixed enlargement by addition of the short vector. Its expected enlarged count after offset averaging is bounded. This gives arbitrarily small conditional probability of even one hit in the prefix, by the uncolored lattice law and domination by full windows.

The conditional quantities $`S,T`$ are functions of higher-dimensional observations alone by [Incidence §6](../progressions/incidence.md#6-other-independent-observation-factors). These observations are independent of the one-dimensional linear data. Put $`a=1-m_L>0`$, which follows from $`m_L\le2r_L\le2(1-h)<1`$. Thus on the above event (19) implies

```math
(1-T)_+\,(a-S-\epsilon)_+\le m_H+\epsilon.
```

By independence this inequality holds almost surely on the higher-dimensional observation space. Let $`\epsilon\downarrow0`$. Since $`T,S\ge0`$,

```math
a-a T-S\ \le\ (1-T)_+(a-S)_+\ \le\ m_H.
```

In particular

```math
a\le a T+S+m_H\qquad\text{almost surely}. \tag{20}
```

No independence between the slow miss indicator and the one-dimensional observations is required.

## 3. A common horizontal test

Let $`\sigma_H,\sigma_L`$ be the limiting label densities of the higher-dimensional structured parts of $`H,L`$. For each fixed class the conditional mean of its unsigned raw count is twice its density in the original Haar law. The [horizontal test in dimensions at least two](../progressions/horizontal.md#3-an-absolutely-continuous-horizontal-test-in-dimension-dge2) reduces this cost to at most the density on an integral prefix, with a tail bound of twice the remaining density. We use the same test for the two lists inside a class.

More explicitly, fix finitely many higher-dimensional classes and choose finite prefixes whose labels are in integral coordinates. Let the total higher-dimensional structured density outside these prefixes be at most $`\gamma`$. Use independently the absolutely continuous test measures of [Horizontal §§3–5](../progressions/horizontal.md) on those classes. The test of a merged prefix uses only its presentation and support bounds. Estimate (5) there applies to either subcollection by keeping only its index densities in the nonnegative sums. Equivalently one may weight the nonnegative densities for the $`H`$ subcollection by $`a\le1`$ and those for the $`L`$ subcollection by one. The bounds, including the tail calculation, apply unchanged since the combined densities are no greater than the full ones and have the same support restrictions. In the normalization there, signed counts cost at most twice the weighted prefix density and four times the weighted tail density in the upper limit. Our unsigned counts divide these estimates by two. Classes outside the test retain their ordinary expectations.

The almost sure inequality (20) holds under every such absolutely continuous test. Taking the indicated limits of the horizontal tests gives

```math
a\le a\sigma_H+\sigma_L+\gamma+m_H.
```

Presentations may vary with the finite prefixes, as in [the exclusion of a tight family](../progressions/README.md#3-the-bound-and-the-exclusion-of-equality). This does not affect the masses or the density bounds. Let $`\gamma\downarrow0`$ and use $`\sigma_H\le h-r_H`$, $`\sigma_L\le l-r_L`$ to get

```math
(1-m_L)(1-h+r_H)\le l-r_L+m_H,
```

as claimed.
