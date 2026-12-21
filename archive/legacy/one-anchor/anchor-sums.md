# The product of the primes and a bound for each prime

[Main results and proof index](README.md)

We prove [Theorem 2](README.md) for a [graph with two opposite divisor bounds](no-own.md). Assume for now that each multiplier has a prime of exponent strictly above $`1/2`$. [Theorem 1](anchor.md) supplies these primes in the general graph. For the original triples with three caps they are already available by [the earlier one-prime theorem](../high-primes/main.md), so the present proof applies independently of [the entropy argument](arrays.md).

Write $`|b|=qt`$, $`|c|=ps`$ for these primes $`q,p`$. Use

```math
[p]=\pi=\alpha-g,\qquad [q]=\nu=\alpha-v,\qquad
[s]=g,\qquad[t]=v,\qquad A=(\mu-1)/2.
```

Thus $`0\le g,v<1/2`$. The two-cap cofactor specification of [the full-exponent argument](../prime-pairs/zero.md) gives, on a further large family,

```math
t\ \text{specified by }x,y,p,\qquad
s\ \text{specified by }x,z,q.
```

Fix these choices per setting, and fix $`G`$ per $`x,y`$ and per $`x,z`$, using $`G\mid x`$. Work in common dyadic speed bands with fixed signs. Aggregate weight at fixed $`x,G,y,z`$ is at most $`N^{-\alpha+o(1)}`$ by [the height check](../prime-cells/iteration.md). Throughout, the family is large with total weight $`N^{2-o(1)}`$.

## 1. The sum bound for multipliers

**Theorem 2, first part.** In every such graph,

```math
\pi+\nu\ge\mu-1 .\tag{1}
```

Suppose $`\pi+\nu<\mu-1`$, and interchange the ends if necessary so that $`\pi<A`$. We use the [unweighted slope lemma](../prime-pairs/short-slopes.md) and [its saturation case](saturation.md).

### Two load exponents

For each edge measure the total weights in its two groups, defined by fixing $`x,y,t,s`$ and $`x,z,q,p`$ respectively. Call these weights the two loads. Use joint dyadic bands of these loads

```math
N^{-g-u+o(1)},\qquad N^{-\nu-r+o(1)}
```

on a large restriction. The bounds on original loads persist as upper bounds on every further restriction. We have $`u,r\ge0`$ by the opposite caps, and $`u\le v`$ by counting the $`N^{2+v+g+o(1)}`$ possible settings of the first kind. The occupied settings on the bands number at most $`N^{2+g+u+o(1)}`$ and $`N^{2+\nu+r+o(1)}`$ by summing their original weights. The choice of such bands can be made by ignoring loads below $`N^{-20}`$ since there are at most $`N^{4+o(1)}`$ possible settings of either kind.

We claim

```math
u\le r.\tag{2}
```

At each fixed $`x,z,q,p`$ with remaining mass $`m`$ pair edges with weights $`w_1 w_2/m`$. The marginals equal the remaining weights. We may first retain only settings with $`m\ge N^{-\nu-r-o(1)}`$, with the exponent loss sent to zero sufficiently slowly using the setting count. The unnormalized products thus have total weight at least $`N^{2-\nu-r-o(1)}`$ on any further large restriction of the normalized pairs.

Here $`s`$ is common since it is fixed by $`x,z,q`$. After choosing $`b>0`$ and subtracting equations,

```math
q(t_1Y_1-t_2Y_2)=(a_2-a_1)X.
```

Write $`D=(t_1,t_2)`$, $`\delta=[D]`$ in a common band, and $`h=v-\delta<1/2`$. This gives

```math
(t_1/D)Y_1\equiv(t_2/D)Y_2\pmod{X/(X,D)},\qquad
|(t_1/D)Y_1-(t_2/D)Y_2|\le N^{h+o(1)}X.
```

All hypotheses of the short-slope lemma hold, using $`(t_i,X)=N^{o(1)}`$ and $`(q,X)=1`$. There are at most $`N^{2+h+o(1)}`$ records $`x,G,y_1,y_2`$. Each record gives a unique reduced positive ratio $`(t_1/D)/(t_2/D)`$ for large $`N`$ by cross-determinant spacing, since $`2h<\mu`$. The real comparison restricts the range by the factor $`x/M`$ if $`x`$ is slow.

Guess $`D`$ and $`s`$ at cost $`N^{\delta+g+o(1)}`$. The first edge costs at most $`N^{-g-u+o(1)}`$ at $`x,y_1,t_1,s`$. For each first edge, the second costs at most $`N^{-\alpha+o(1)}`$ by the opposite cap at $`x,z`$ with $`qt_2\mid b_2`$. Thus

```math
2-\nu-r\le 2+h+\delta+g-g-u-\alpha=2-\nu-u,
```

proving (2).

### Pairing at the two cofactors

Return to the joint load bands and pair at $`x,y,t,s`$, again with weights $`w_1w_2/m`$ for the remaining mass $`m`$. We may retain only settings of mass at least $`N^{-g-u-o(1)}`$. This uses the first count of occupied settings, and the resulting normalized total is large. A second edge with the same $`p`$ costs at most $`N^{-\alpha+o(1)}`$ before normalization by the opposite cap on $`ps\mid c_2`$. This is negligible after normalization since $`\pi>1/2>v\ge u`$. Thus we may assume $`p_1\ne p_2`$.

Suppose first that $`q_1\ne q_2`$ on a large restriction of these pairs. Take $`c_l>0`$ and keep a common sign on the $`b_l`$'s. Eliminate $`Y`$ to give

```math
(a_1q_2-a_2 q_1)X+s(q_2p_1 Z_1-q_1p_2 Z_2)=0.
```

Both products have exponent $`\beta=\pi+\nu`$, and their ratio is reduced by the distinctness of primes within each edge and the two exclusions. The congruence modulo $`X/(s,X)`$ and the real comparison of size $`N^{\beta+o(1)}X`$ give at most $`N^{(2\beta-\mu)_++o(1)}`$ choices of the four primes at fixed $`x,G,z_1,z_2`$ by the same spacing argument and factorization.

The first edge at $`x,z_1,q_1,p_1`$ costs at most $`N^{-\nu-r+o(1)}`$. That fixes $`y`$, so the second edge at $`x,G,y,z_2`$ costs at most $`N^{-\alpha+o(1)}`$. Including normalization the cost is therefore

```math
N^{-\nu-r-\alpha+g+u+o(1)}\le N^{-\beta+o(1)}
```

by (2). Hence $`\beta\le1+(2\beta-\mu)_+`$, impossible as $`1<\beta<\mu-1`$.

### The collision case

We are left with a large restriction on which $`q_1=q_2`$. Thus $`b_1=b_2`$. Subtracting gives

```math
(a_1-a_2)X+s(p_1 Z_1-p_2 Z_2)=0.
```

The primes $`p_1,p_2`$ are distinct and each is coprime to $`X`$. The multipliers $`p_1,p_2`$ meet the slope hypotheses at height $`\pi`$, again with subpower modulus loss $`(s,X)`$ and real error at most $`N^{\pi+o(1)}X`$.

At fixed $`x,G,z_1,z_2`$ their reduced ratio, hence both primes, is unique by spacing since $`2\pi<\mu`$. After summing the original second load over the at most $`N^{\nu+o(1)}`$ possibilities for $`q_1`$, the first edge at $`x,z_1,p_1`$ costs at most $`N^{-r+o(1)}`$. For each choice of the first edge the second costs at most $`N^{-\alpha+o(1)}`$ after the first has fixed $`y`$. Thus the aggregate normalized pair weight of each record is at most

```math
N^{-r-\alpha+g+u+o(1)}\le N^{-\pi+o(1)}
```

by (2). The [short-slope graph bound](../prime-pairs/short-slopes.md), §3, gives at most $`N^{2+\pi+o(1)}`$ records, since $`\pi<A`$. We can retain only records of aggregate weight at least $`N^{-\pi-o(1)}`$ at negligible loss by this count. The number retained then has exponent $`2+\pi`$ by the aggregate upper bound.

Apply [the saturation theorem](saturation.md) to these distinct records. Since $`\pi<A`$, on a further set of the same size exponent $`p_2`$ is specified by $`x,z_1`$. The lower weight bound for each record yields a large family of the normalized pairs there. But for any given first edge, $`x,z_1`$ are known, and each listed $`p_2`$ costs at most $`N^{-\alpha+o(1)}`$ before normalization by the original opposite cap on $`p_2 s\mid c_2`$ at $`x,y`$. Including the normalization and list size gives $`N^{u-\pi+o(1)}`$, negligible since $`u<1/2<\pi`$. This contradiction finishes the proof of (1).

## 2. A positive cofactor controls the opposite prime

**Theorem 2, second part.** In the graph of §1,

```math
g>0\quad\Longrightarrow\quad \nu\ge(\mu-1)/2 .\tag{3}
```

In particular the two primes both reach this bound if both cofactor exponents are positive.

Suppose $`g>0`$. At $`x,y,p`$ the specified $`t`$ is fixed, and [the divisor bound in §4 of the exclusion proof](no-own.md) excludes specification of $`q`$ there on any large restriction, since $`[p]<\alpha`$ and $`\nu>1/2>J=\alpha+2-\mu`$. Apply the pair construction of [iteration §2](../prime-cells/iteration.md), with the fixed divisor $`B=t`$. It gives a large graph meeting the same two caps and gcd conditions, with multipliers $`q_2 s_1,q_1 s_2`$ of exponent $`\nu+g\le1`$. The height bound follows from the elementary height check there, as the provisional exponent is less than $`3/2<\mu-1`$. The two primes have common exponent $`\nu>1/2`$, so (1) on this graph gives (3). For an original three-cap family the exclusion of $`q`$ at $`x,y,p`$ follows also directly from iteration Proposition 1.

Consequently in the original three-cap family, whenever at least two cofactor exponents are positive, **every** prime exponent is at least $`(\mu-1)/2`$, or equivalently every cofactor exponent is at most $`L/2`$. For each prime one can choose an opposite positive cofactor in (3). The only possible lower prime has both of the other cofactor exponents zero. The two projected primes are explicit, so this argument starting from the original triples requires only the earlier existence theorem for the initial primes.

## 3. A uniform consequence

The same projection shows that $`g>0`$ implies $`\nu+g\le1`$. Combining this with Theorems 1 and 2 gives

```math
\min(\pi,\nu)\ge\max\big(\mu-1-\alpha,\,2\mu/3-1\big).
```

Indeed $`A\le\alpha\le1`$, so $`\mu\le3`$ and $`A\ge2\mu/3-1`$. If $`\pi<A`$, then $`g=\alpha-\pi>0`$ and $`v=0`$ by (3) with the multipliers interchanged. Therefore $`\nu=\alpha`$ and $`\alpha+g\le1`$. Now $`\pi=\alpha-g\ge2\alpha-1`$, giving

```math
\pi\ge\max(\mu-1-\alpha,2\alpha-1)
  \ge\frac{2(\mu-1-\alpha)+(2\alpha-1)}3=2\mu/3-1.
```

Interchange the roles for $`\nu`$. This recovers the cutoff of the [single opposite divisor bound](../prime-pairs/single.md) in the present graph setting, where the anchor coefficient may vanish and the two endpoints need not have small normalized gcd.
