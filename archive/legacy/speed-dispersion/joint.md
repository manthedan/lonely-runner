# The joint observation through two shifted copies

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#2-the-dispersed-part). Here we use the residue form of (3) before the center assignment.

Fix $`K>K_0+\nu_p(M)`$. Let $`P_K`$ denote the average over shifts by

```math
\Delta_j=Mj/p^{a+K},\qquad 0\le j<p^{a+K}.
```

This is an orthogonal projection on the time circle. For large $`N`$ it fixes $`A`$ since $`b_N\ge a+K`$. Put $`f=B_0(E-e^{-\mu})`$. We have

```math
\begin{aligned}
  |\mathbb E[A f]|&\le\|P_K f\|_2,\\
  \|P_K f\|_2^2
  &=p^{-a-K}\sum_{j=0}^{p^{a+K}-1}
    \mathbb E[f(T)\overline{f(T+\Delta_j)}].
\end{aligned} \tag{9}
```

## 1. Few shifts with common centers

The centers of $`E`$ and its shifted copy lie in the respective families

```math
n/v,\qquad n'/w-\Delta_j,\qquad v,w\in D.
```

If any two agree modulo $`M`$, then the denominator of $`\Delta_j`$ in lowest terms has $`p`$-valuation at most $`a+K_0`$, by taking the least common multiple of $`v,w`$. Hence

```math
p^{K-K_0-\nu_p(M)}\mid j.
```

The fraction of exceptional shifts is at most $`p^{K_0+\nu_p(M)-K}`$. Each costs at most one in (9).

## 2. A fixed length period for both tests

For every remaining shift, the two families are disjoint at the level of centers. We show the corresponding summand of (9) tends to zero uniformly in $`j`$, for fixed $`K`$.

Change variables to $`T'=p^K T`$ on the circle of circumference $`M'=M p^K`$. The shifted test at $`v`$ becomes

```math
\left|N(vT'-n')\right|\le p^K R_v(n),\qquad
n'=p^K n-M(v/p^a)j.
```

The quantity $`v/p^a`$ is an integer. The residue of $`n'`$ modulo $`M'`$ determines whether $`n`$ is integral and, when it is, its residue modulo $`M`$. Thus these are again raw tests of the form (3), on a fixed period independent of $`a`$ and $`N`$. The unshifted test is the same prescription with $`j=0`$.

The event $`E(T)E(T+\Delta_j)=1`$ is the joint void of the two families. Combine their allowed radii at each label and numerator by taking their maximum. This is one test of form (3), now with radius bound $`p^K R`$. Its expected number of distinct hit centers is $`2\mu`$ since the center families are disjoint. The two individual tests still have mean count $`\mu`$.

Use [the slow observation estimate (8)](slow.md#3-successive-blocks-of-speeds) on these three tests with multiplier $`B_0(T)\overline{B_0(T+\Delta_j)}`$, viewed as a function of $`T'`$. It has at most twice the original number of jumps. The factors for the two individual voids are $`e^{-\mu}`$, and the factor for their intersection is $`e^{-2\mu}`$. Thus the summand of (9) is $`o_K(1)`$ by expansion. The estimate is uniform since one may choose any sequence of shifts from the nonexceptional range. The large value of $`p^{a+K}`$ imposes no uniformity requirement on the period or the radius in (8).

We have proved

```math
\limsup_N\|P_K f\|_2^2\le p^{K_0+\nu_p(M)-K}.
```

Now let $`K\to\infty`$. By (9) this proves (4).
