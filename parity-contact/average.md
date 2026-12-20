# A bound independent of the list and of the lengths

[Statement](README.md) · [Contact at an endpoint](geometry.md)

## 1. Lower bound

Use the joint process in [the statement](README.md#1-the-result) and $`Z`$ outside the full union $`Y`$. Suppose there is a positive invariant event on which $`z=w(Z)\le 1+d`$, where $`d=1/64000`$. For any $`\tau>0`$ we can choose a finite list of blocks $`A`$ so that the event

```math
E=\{z\le1+d,\ w(Y\setminus Y_A)\le\tau\}
```

has positive probability. This follows by countable exhaustion and finite weight. The event is invariant under translations and dilations.

On each positive piece of [Aligned Neighbors](../aligned-neighbors/README.md#1-the-test) for these data, take the additional base observations specified in [Counts §1](../aligned-neighbors/tilts.md#1-cost-of-the-test) before the partition. Use the positive integral $`\Psi`$ of (1) there. Use $`\limsup_*`$ for the iterated upper limit first in its large prime parameter $`N`$, next as $`\delta\downarrow0`$ and last over integral $`H\to\infty`$, and similarly for lower limits. The mass tends to $`\log 2`$. Use the ordinary intervals from $`Z`$ in the cell $`K`$ with the colors given by the two cosets of $`2K`$ inside $`K`$. These intervals and their doubles are locally finite almost surely by integrability of $`2\ell+1`$ against $`\alpha`$. They thus meet the hypotheses of [the deterministic comparison](geometry.md). On $`I=[-M,M]`$, Theorem 1 of Aligned Neighbors gives

```math
\limsup_*\Psi(\mathcal D(I))
  \le 6M(\log 2)(d+2\tau). \tag{4}
```


Fix $`0<a<M/256`$ with

```math
\int_{\ell\notin[8a,M/32]}\ell\,d\alpha<1/1000.
```

This is possible since all lengths are positive with finite integral. For $`I',Q,T`$ of [the length sum](geometry.md#2-summing-lengths), the first intensity on the aligned tests from Theorem 1 of Aligned Neighbors gives

```math
\Psi(T)\le |I'|\Psi(1)/1000,\qquad
\Psi(Q)\le 3\Psi(1)/1000.
```

Indeed $`\alpha_Z\le\alpha`$ at each invariant rate, and the center range for $`Q`$ has length $`2M+\ell\le3\ell`$ for each allowed length. Use increasing bounded tests for these intensity calculations.

Take $`\epsilon=1/2560`$. The sum $`R_\epsilon`$ in (3) is exactly that in Aligned Neighbors with upper length cutoff $`b=M`$. Applying (3) and (4) gives

```math
\frac{\liminf_*\Psi(R_\epsilon)}{M\log 2}
  \ge \frac95\frac{996}{1000}
  -(6+21/\epsilon)(d+2\tau). \tag{5}
```

## 2. Comparison with pairs

Let $`P_\epsilon`$ be the sum of $`L_x`$ over all ordered pairs of distinct intervals of $`Z`$ in $`K`$ at the same cutoffs and the same lower bound $`L_y\ge L_x/8`$, with $`|s_x|\le M`$ and tolerance enlarged to $`2\epsilon(L_x+L_y)`$. By [Aligned Neighbors, Theorem 2](../aligned-neighbors/README.md#1-the-test),

```math
\liminf_*\Psi(R_\epsilon)
  \le 16\liminf_{H\to\infty}
  \left\langle1_{\{H/2\le h\le2H\}}P_\epsilon\right\rangle
  +512 M(d+\tau). \tag{6}
```


The comparison is on a single piece. Combine (5) and (6) and then average with the weights $`\pi`$ of [Mixed Neighbors, Measure §1](../mixed-neighbors/measure.md#1-a-restricted-measure). The left lower bound in (5) is independent of the piece. Fatou's lemma bounds the weighted sum of the lower limits of the nonnegative pair terms in (6) by the lower limit of their sum. At every $`H`$ that sum before taking the limit is exactly

```math
(\log 4)\mathbb E[P_\epsilon\mid E].
```

The widths integrate out because this test only uses the original ordered process with its selections.

Given all affine-invariant data, the ordered pairs in $`Z`$ have product intensity at the actual mark rate by [Pair Criteria §1](../pair-criteria/observations.md#1-mark-rates-and-invariant-data). We need this property only after summing the pieces. On $`E`$, writing $`L,L'`$ for the lengths of two marks,

```math
\begin{aligned}
  \mathbb E[P_\epsilon\mid\text{invariant data}]
  &= 2M\cdot4\epsilon\int_{\substack{a\le L,L'\le M\\L'\ge L/8}}
    L(L+L')\,d\alpha_Z\,d\alpha_Z' \\
  &\le 72 M\epsilon z^2\le 72 M\epsilon(1+d)^2.
\end{aligned}
```

Here each label cell has volume one and $`L+L'\le9L'`$ on the integration domain. Thus only first moments of lengths occur in the upper bound.

Divide by $`M\log 2`$ in (6) and use $`\log 2\ge2/3`$ by convexity of $`1/x`$ on $`[1,2]`$. The result is

```math
\frac95\frac{996}{1000}\le
  (6+21/\epsilon)(d+2\tau)+2304\epsilon(1+d)^2+768(d+\tau).
```

We may choose a new finite list for each $`\tau>0`$. The estimate is uniform in these choices. Let $`\tau\downarrow0`$. With $`d=1/64000`$ and $`\epsilon=1/2560`$ the right side is less than $`1.76`$, whereas the left side is $`1.7928`$. This contradiction proves Theorem 1.
