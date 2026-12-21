# Short integer relations on almost covers

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose the bad intervals of the Lonely Runner problem almost cover the circle. One can retain an almost cover on which **every integer relation follows from short ones**. After any sufficiently small fixed fraction of deletions, many disjoint sets of $`O((\log\log N)^2)`$ surviving speeds generate a common long arithmetic progression with total coefficient bounds $`O(N)`$. There is no height assumption on the original list.

## 1. Results

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integer speeds and take time $`t`$ uniform modulo one. Write

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for all }v\in V),
```

using distance to the nearest integer. An almost cover has $`p_N(V)\to0`$ as $`N\to\infty`$. Keep the same $`N`$ on every sublist. A relation on $`U`$ is a vector in

```math
\Lambda(U)=\{a\in\mathbb Z^U:\ \textstyle\sum_{v\in U}a_v v=0\}.
```

Its length is $`\sum_v|a_v|`$.

**Theorem 1.** Let $`V`$ be an almost cover. For every $`K_N\to\infty`$ there is an almost cover $`W\subseteq V`$ such that $`\Lambda(W)`$ is generated over $`\mathbb Z`$ by its elements of length at most $`NK_N`$.

In particular, if an assignment $`v\mapsto z_v`$ into any abelian group respects those short relations, then $`z_v=(v/\gcd W)z`$ on $`W`$ for a single group element $`z`$. At polynomial normalized height $`\max V/\gcd V\le N^A`$ we can achieve $`p_N(W)\ll_A p_N(V)+1/K`$ with generators of length at most $`KN`$, whenever $`p_N(V)+1/K`$ is sufficiently small in terms of $`A`$.

**Theorem 2.** For an almost cover $`V`$ put $`m=\lfloor .51N\rfloor+1`$, $`B`$ the $`m`$th smallest speed and $`G`$ the largest positive integer dividing at least $`m`$ speeds. These exist for all large $`N`$ by the [common-start corollary](../torus-lines/README.md#the-direction-that-almost-covers). Write $`R=\log\log N`$. There are absolute constants $`c,C>0`$ and an absolute positive integer $`D_0`$ with the following property.

After any deletion of at most $`cN`$ speeds from $`V`$, for all large $`N`$ we can choose at least $`\lfloor cN/R^2\rfloor`$ disjoint subsets $`S_i`$ of the survivors, with $`|S_i|\le CR^2`$. On each set there are positive integer bounds $`H_{i,s}`$ of sum at most $`CN`$ such that

```math
\boxed{\displaystyle
  D_0G\mid n,\quad |n|\le NB
  \quad\Longrightarrow\quad n=\sum_{s\in S_i} a_s s,
  \qquad a_s\in\mathbb Z,\quad |a_s|\le H_{i,s}.}
```

This holds even with $`\gcd S_i`$ in place of $`D_0G`$. Thus a single progression of $`\gg N^2`$ terms works for every sample and every deletion. The [earlier interval theorem](../period-basis/README.md) allows a larger fraction of deletions and counts representations. Here we shorten the support and bound the sum of the coefficient caps linearly.

## 2. Proofs

1. [Approximating prescribed phases](phases.md) proves a quantitative Kronecker lemma. If $`\max U/\gcd U\le H^A`$ and every relation of length at most $`D_A H`$ has phase error at most $`1/6`$, one rotation gives all the prescribed phases to within $`1/H`$. A translated version of the [common sampling kernel](../common-sample/sample.md) keeps $`D_A`$ independent of the number of labels.
2. [Integral generation](integral.md) shows that spanning the real kernel by short relations suffices at polynomial height, up to a constant factor in length.
3. [The line argument](lines.md) proves Theorem 1. Failure of real spanning gives a second independent direction for the phases. The resulting two-dimensional almost cover has a large collinear subset. We bound the cost of keeping only this subset in terms of the number removed, so the bounds persist through repeated restrictions.
4. [Intervals of multiples](interval.md) proves Theorem 2 using [the improved common samples](../order-filter/returns.md#2-initial-samples-and-arcs). We transfer the real spanning property to a sample and round coefficients there.

These conclusions concern necessary conditions on almost covers. They leave the Lonely Runner Conjecture open.

## 3. Finite checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_generation.py
python3 -IB check_rotation.py
```

[The phase and boundary checks](check_rotation.py) test 41,262 accepted phase triples and 28,348 cross pairs. [The generation checks](check_generation.py) test 248 spanning systems, including two initial bases generating proper sublattices, and 20,778 interval targets. The proofs of the asymptotic statements are independent of these finite examples.
