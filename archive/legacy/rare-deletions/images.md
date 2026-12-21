# Images at one higher level

[Main results and proof index](README.md)

## 1. The last multiplication

Take the selected times at (18). At each time use **all** the retained primes $`q`$ of (19). Start with ordinary measure on time and counting measure on these primes. By (18) and (12) this gives mass at least

```math
P^{m-2\tau-3\epsilon-o(1)}. \tag{20}
```

For each incidence use [Broadening](widths.md#2-broadening), with $`l=q`$ and

```math
f=\nu_q(y)=\nu_q(z)<\nu_q(x),\qquad
v=q t_1+j/q^f\bmod1.
```

Keep its denominator conditions, costing a fraction $`O(1/q)`$. The two labels $`y,z`$ give hits at width $`Ps`$ at distinct centers with ranks at most $`P^\epsilon`$. Also

```math
q\mid D_{yz}(v)\ne 0.
```

The label $`x/q`$ gives a hit at width $`s`$. Indeed the new numerator at $`x`$, before translating back by an integer, is $`q n_x+jx/q^f`$, divisible by $`q`$. Dividing it and the label leaves center denominator $`c_1/q`$. By (19) the new time is therefore in the event $`A`$ that some key $`(b,l)\in\mathcal B`$ has a reduced fraction of denominator $`b`$ at distance at most $`s/(N2^l)`$. By (14) and the union bound,

```math
|A|\le P^{m-\theta-\tau+o(1)}. \tag{21}
```

Fix $`q`$ and target hits of $`y,z`$ including their real lifts. The density from this incidence, relative to ordinary time at $`v`$, is at most $`1/q`$. Indeed the target label $`y`$ specifies $`f`$ and is itself of level $`f`$. Apply the one-label inverse count of Widths §2. We need no bound on the number of preimages of the key. At every $`t_1`$ we used only one selected triple, and that triple used the fixed $`q`$ at most once. After requiring $`v\in A`$ we can disregard all information about the first anchor.

## 2. Counting the other two hits

Let $`B(v)`$ count all individual hits at width $`Ps`$ of rank at most $`P^\epsilon`$. By first moments and [Projection Cuts](../projection-cuts/scales.md),

```math
\mathbb E B\ll Ps,\qquad
\operatorname{Var} B\le P^{1-\tau+\epsilon+o(1)}.
```

In fact at each reduced denominator there are at most $`P^\epsilon`$ rows in this count, and each has the same radius at all its reduced numerators. The variance estimate permits arbitrary radii. Therefore by (21)

```math
\mathbb E[1_A B^2]
  \le P^{m-\theta-\tau+2(1-\tau)+o(1)}
  + P^{1-\tau+\epsilon+o(1)}. \tag{22}
```

On a target pair of hits with distinct centers let $`W`$ count the distinct primes $`q\in\mathcal P`$ dividing its displacement. Without any rank bound, for each fixed positive integer $`b`$,

```math
\mathbb E\sum_{\mathrm{ordered\ pairs}} W^b
  \ll_b (Ps)^2. \tag{23}
```

Here the pairs are at different centers. One can use the displacement count of [Distinct Tails](../distinct-tails/transport.md#3-two-estimates-on-the-target) directly on real lifts. Indeed with $`D_*=\max(y,z)/(y,z)`$, the displacement has magnitude at most $`2Ps D_*/N`$. At each fixed value, the integrated count of the two numerators is at most $`2Ps/(N D_*)`$, by summing intersections translated in steps of $`1/(y,z)`$. This is valid even when several lifts contribute at the same time. Summing over nonzero values divisible by any given positive integer $`d`$ gives $`O((Ps)^2/(N^2d))`$. Expand the power of $`W`$, using least common multiples and the bounded prime reciprocal sum, and sum over labels to get (23).

Use the density bound in §1 and sum over $`q`$. For $`W>P^\epsilon`$ use (23) with $`b>1+20/\epsilon`$. The contribution is $`O(P^{-10})`$ since $`1/q\le2/P`$ and $`Ps\ll P`$. For all remaining pairs use the bound $`W\le P^\epsilon`$ directly. Thus the image mass is at most

```math
O(P^{-10})+2 P^{-1+\epsilon}\mathbb E[1_A B^2].
```

By (22) its two main terms have exponents at most

```math
m-2\tau-\Delta+\epsilon,\qquad -\tau+2\epsilon
```

up to vanishing errors. Both save a fixed power compared with (20), by (16). This proves Theorem 2.
