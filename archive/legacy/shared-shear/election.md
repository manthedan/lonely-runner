# The miss formulas and the original winning labels

[Main results and proof index](README.md)

We prove [Theorem 2](README.md#2-a-finite-consequence).

## 1. The limiting observations

Pass to a subsequence on which the distributions of $`e_v`$ on $`L`$, with weight $`1/N`$ per label, converge on $`\mathbb Z\cup\{-\infty,+\infty\}`$. There is no limiting mass at $`-\infty`$ by (1). Choose $`j_N\to\infty`$ sufficiently slowly and write

```math
L_0=\{v\in L:e_v\le j_N\},\qquad L_+=L\setminus L_0,
```

so $`e_v`$ is tight on $`L_0`$ in both directions. For example require the counts on $`[-j_N,j_N]`$ divided by $`N`$ to differ by $`o(1)`$ from the limiting measure of that interval. The estimates on the lower tails then suffice.

Use the [joint construction](enrichment.md#2-joint-root-limits), with $`F`$ the full observation of the upper list $`L_+`$. The slow variable $`J`$ records the miss on $`S`$ at the compact quotient sample after every positive rational dilation. This is a countable binary vector. As in [the slow observation argument](../poisson-separation/layers.md#3-a-finite-extension), take joint subsequential limits with this vector. The entries are permuted by dilations. Real shifts fix it in the limit since the probability of a change at fixed dilation $`r`$ under shift $`t`$ is at most

```math
\frac{2|rt|}{NB}\sum_{v\in S}v=o(1).
```

Write $`J_1`$ for the undilated miss indicator.

By [Proposition 3](enrichment.md#1-the-statement-for-a-joint-limit) the enlarged process $`Z`$ is Poisson and independent of $`(Y,F,J)`$. Almost surely it shares no time with $`F`$, by independence and the diffuse time intensity. It shares no time with $`Y`$ by construction.

## 2. Lengths and voids

The ordinary hit test on a root is

```math
a\in\widehat{\mathbb Z},\qquad |s x|\le1. \tag{11}
```

In the finite construction it uses exactly the original common time, since integrality of $`v(\beta-z)`$ is equivalent to $`vz\in\mathbb Z`$. At a time count one hit if any root in the requested lists passes (11).

For compact speed and tag cuts with null boundaries this is a bounded-window test with null boundary by the raw intensity bound. Joint void probabilities and mean counts of times therefore converge by the grouping and second moment arguments in [§2 of the construction](enrichment.md#2-joint-root-limits). Omitting speeds outside such cuts costs at most $`2/N`$ per omitted label for both the void probability and the mean count. Thus the limits below for $`H,L`$ hold by exhaustion using tightness. For $`L_+`$ use compact tag cuts including zero. The corresponding full hit counts in the limits have finite means by the same bounds.

Let $`z`$ be the mean count of times passing (11) in $`Z`$ with both types allowed, and $`z_0`$ its mean count using only roots of type $`L_0`$. Put

```math
b=\Pr(J_1=1,\ \text{no hit in }Y\text{ or }F).
```

By independence and the Poisson law for $`Z`$,

```math
p_N(V)\longrightarrow b e^{-z},\qquad
p_N(V\setminus H)\longrightarrow b e^{-z_0}. \tag{12}
```

These identities use joint convergence of the original hit tests. No continuity assumption on the operation of forming the infinite enlarged marks is needed.

The mean count of distinct hit times on a finite list is precisely the sum of lengths elected inside that list, since the intervals at a common center are nested. Therefore

```math
m_N(H\cup L)-m_N(L)\longrightarrow z-z_0,\qquad z\le2,
```

by the same convergence and the disjointness of times of $`Z`$ from $`Y,F`$. To add $`S`$ to both lists, first discard from $`H`$ the speeds below $`B/C`$, paying at most $`2/N`$ per discarded label in either gain. At a center shared by $`S`$ and the remaining $`H`$, the longest interval from $`H`$ has length at most $`C\sup_{v\in S}(v/B)`$ times the longest one from $`S`$. Thus the change in the gain on adding $`S`$ is at most $`2C\sup_{v\in S}(v/B)=o_C(1)`$ since $`m_N(S)\le2`$. Now let $`C`$ increase. This proves the first formula in (3) using (12).

## 3. Keeping the original winners

Use compact speed and tag cuts as above, excluding a fraction at most $`\epsilon`$ of the labels in $`H\cup L`$ relative to $`N`$. Ignore the event of any hit among the excluded $`H`$ labels, of probability at most $`2\epsilon`$.

On the remaining event, a miss by all retained original winners outside $`H`$ forces a miss on $`S`$. Indeed every tested $`H`$ speed is faster than every speed of $`S`$ for large $`N`$. A slow hit would be won at its center by some speed outside $`H`$, since an excluded $`H`$ winner there would also have hit. Moreover every hit on a tested $`L`$ label must be accompanied at the same center by a hit on a tested $`H`$ label. Otherwise the winning interval at that center would hit and be retained.

This necessary event uses only the slow bit and joint finite-window grouping. Pass to the limit. Every tested hit in $`Y`$ or $`F`$ violates that requirement, since no $`H`$ root occurs at the time. Thus

```math
\limsup_N p_N^{\mathrm{old}}(V\setminus H)
  \le 2\epsilon+
  \Pr(J_1=1,\ \text{no tested hit in }Y\text{ or }F).
```

Exhaust the windows and send $`\epsilon`$ to zero. The upper bound is $`b`$, at most $`e^2`$ times the limit of $`p_N(V)`$ by (12). Every subsequence permits these extractions, proving (3) as stated.

For example the need to distinguish a miss bound from a bound on newly won length is visible already at a single center. When $`H`$ wins at a center that is also present on $`L`$, dropping $`H`$ can give a new winning interval to $`L`$. The proof controls what is missed without using any of these new intervals.
