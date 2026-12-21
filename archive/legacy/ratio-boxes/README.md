# Short relations on pairs, fractions and simultaneous returns

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

For two speeds the shortest nonzero integer relation has height

```math
H(v,w)=\frac{\max(v,w)}{\gcd(v,w)}.
```

We give a structural description of lists with many short pair relations. A single rational scale times a set of fractions is the right object. Both dimensions of the fraction set matter. In particular the behavior under inversion of all speeds can change drastically, even though every pair height stays the same.

For comparison, [the common-grid theorem](../grid-inverse/README.md) treats relations on three or more speeds and characterizes extremal return moments for arbitrary lists.

Take sets $`V=V_N`$ of at most $`N`$ distinct positive integers. We impose no bound on their sizes. For $`h>0`$ rational and $`A,B`$ positive integers write

```math
Q(h;A,B)=\{ha/b:1\le a\le A,\ 1\le b\le B\}.
```

Call this a box and $`AB`$ its area. Fractions may always be reduced. We use ordered pairs, allowing the negligible diagonal.

## 1. An inverse theorem

**Theorem 1.** Fix any real $`\theta\ge1`$. The following are equivalent along a sequence $`N\to\infty`$.

* At least $`N^{2-o(1)}`$ ordered pairs in $`V^2`$ have $`H(v,w)\le N^{\theta+o(1)}`$.
* There are $`h,A,B`$ depending on $`N`$ with $`AB\le N^{\theta+o(1)}`$ and $`|V\cap Q(h;A,B)|\ge N^{1-o(1)}`$.

The reverse implication follows by clearing denominators. The forward implication uses two anchors with many common neighbors and a descent in the height exponent. Neither assertion can hold for fixed $`\theta<1`$.

At the minimum exponent the proportion of pairs can be retained.

**Theorem 2.** Let $`0<\delta\le1`$ be fixed. If at least $`(\delta-o(1))N^2`$ ordered pairs have $`H(v,w)\le N^{1+o(1)}`$, then one box of area $`N^{1+o(1)}`$ contains at least $`(\Lambda(\delta)-o(1))N`$ speeds, where

```math
m=\lfloor1/\delta\rfloor,\qquad
\boxed{\displaystyle\Lambda(\delta)=
  \frac{m+\sqrt{m((m+1)\delta-1)}}{m(m+1)}.}
```

This is sharp for every $`\delta`$. In particular $`\Lambda(\delta)\ge\delta`$ with equality at the reciprocals of positive integers. For example, a pair proportion of $`5/8`$ forces at least $`3/4-o(1)`$ of the speeds on one such box when $`|V|=N`$.

[Proofs and bounds for finite graphs](pairs.md). In particular we can control a whole set of neighbors of a dense subset of a box. The scale $`h`$ in either result can be taken to be an integer.

## 2. Height and return statistics inside a box

**Theorem 3.** Let $`V\subset Q(h;A,B)`$ have $`N^{1-o(1)}`$ speeds and let $`AB=N^{1+o(1)}`$. For uniform time on the circle put

```math
X(t)=\#\{v\in V:\|vt\|\le1/N\}.
```

We count every speed, including hits with coincident centers. For every fixed real $`p\ge2`$ we have

```math
\boxed{\quad \mathbb E X^p=A^{p-2}N^{o(1)}.\quad}
```

There is a sequence $`\varepsilon_N\to0`$ such that for $`K=A`$,

```math
\Pr(X\ge K N^{-\varepsilon_N})\ \ge\ K^{-2}N^{-o(1)},
  \qquad \Pr(X\ge K)\le K^{-2}N^{o(1)}.
```

The upper bound holds for every $`K>0`$. For a complete box of integer speeds the lower bound holds even at threshold $`K`$ throughout $`1\le K\le A`$. For fixed $`\epsilon>0`$, the probability of $`X>A N^\epsilon`$ is smaller than every fixed negative power of $`N`$ for large $`N`$. At any time, the hits use at most $`N^{o(1)}`$ distinct rational centers. For a fixed integer $`k\ge2`$, all but a vanishing fraction of the $`k`$-tuples from $`V`$ have

```math
\frac{\max_i v_i}{\gcd(v_1,\ldots,v_k)}
  = AB^{k-1} N^{o(1)}.
```

[Proof and examples](returns.md). The moment argument counts bounded integer numerators at fixed denominators, over all possible least common multiples. Upon replacing the speeds by $`L/v`$ for a common multiple $`L`$, the two parameters $`A,B`$ exchange roles. For example the list $`1,\ldots,N`$ and its reciprocals scaled to integers have identical pair heights but third moments $`N^{1+o(1)}`$ and $`N^{o(1)}`$ respectively.

## 3. A constraint on several pair heights at once

For a subset $`S`$ of $`\{1,\ldots,k\}`$ write $`d_S(i,j)=|\mathbf 1_{i\in S}-\mathbf 1_{j\in S}|`$. A cut metric here is a nonnegative linear combination of these arrays. It may give distance zero to different indices.

**Theorem 4.** Fix $`k\ge2`$, $`C>0`$ and $`0<\epsilon<1`$. Apart from at most $`N^{k-\epsilon+o(1)}`$ tuples from $`V^k`$, every tuple with all $`H(v_i,v_j)\le N^C`$ has the following property. Set the diagonal to zero and use off-diagonal entries

```math
\log_N H(v_i,v_j)-(1-\epsilon).
```

The resulting array is a cut metric. For example on these tuples,

```math
H(v_i,v_l)\le H(v_i,v_j)H(v_j,v_l)/N^{1-\epsilon}
```

for distinct indices. There is also a stronger version for lists of polynomial height and low additive energy.

[Proof and consequences for almost covers](distances.md). In particular the inverse theorem for pairs does not require normalizing the speeds to polynomial size. In an almost cover, after the [polynomial extraction](../fixed-height/README.md) the denominator side of every near-minimal box containing $`N^{1-o(1)}`$ retained speeds is necessarily $`N^{o(1)}`$. This limits the role of boxes with many denominators. The general Lonely Runner conjecture remains open.

## 4. Checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_boxes.py
```

[The finite checks](check_boxes.py) exercise the common-neighbor decomposition, the pair bounds, the sharp coefficient for 4,082 size lists, valuation layers on 19,551 tuples, 70,224 tuple heights and 175 exact return moments. They also compare 140 return tails to the auxiliary events used for a complete box. The proofs do not depend on these computations.
