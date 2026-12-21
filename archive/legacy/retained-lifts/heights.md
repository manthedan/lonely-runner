# Choosing the normalization

[Main results and proof index](README.md)

## 1. Weighted medians and the standard ranks

Suppose $`d(V)\to0`$ as in [Theorem 2](README.md). Take $`B`$ and $`m_p`$ to be medians of $`v,\nu_p(v)`$ in their supports, weighted by retained fractions. Put $`G=\prod_p p^{m_p}`$. Write $`m=\lfloor .51 N\rfloor+1`$, let $`B_*`$ be the $`m`$-th smallest speed and let $`g_*`$ be the largest positive integer dividing at least $`m`$ labels. These ranks exist eventually by [the ordinary common-start bound](../torus-lines/README.md#the-direction-that-almost-covers), since the ordinary missed measure is at most $`d(V)`$.

There are absolute constants in

```math
B\asymp B_*,\qquad
  \frac{G}{\gcd(G,g_*)}+\frac{g_*}{\gcd(G,g_*)}\ll1. \tag{18}
```

Indeed the [strict median bands](../retained-bands/README.md#1-single-bands) give an absolute $`C>1`$ such that the labels in $`[B/C,CB]`$ have mass greater than one. For every prime the same holds for $`p^{|\nu_p(v)-m_p|}\le C`$. Each band therefore has more than $`N/2`$ labels and intersects any subset of at least $`m`$ labels. Thus $`B/C\le B_*`$ and $`g_*/\gcd(G,g_*)`$ divides $`L=\operatorname{lcm}(1,\ldots,\lfloor C\rfloor)`$. Also $`CB`$ bounds a strict majority on the scale $`N`$, and each prime power dividing $`G/\gcd(G,L)`$ divides a strict majority. By [the uniform ratio bounds](../uniform-turnover/simultaneous.md#2-uniform-ratios), $`B_*\ll CB`$ and the lcm of all these prime powers together with $`g_*`$ is at most a constant times $`g_*`$. This proves (18).

By [the polynomial height reduction](../weighted-returns/normalization.md#1-the-reduced-list), $`B_*/g_*\le N^{C_0}`$ for an absolute $`C_0`$ eventually. In particular the normalized height $`H`$ of the medians is at most polynomial. Even when the input speeds are arbitrarily large, on every minimal sublist for retained coverage each denominator $`G/\gcd(G,v)`$ is bounded by a fixed power of $`\log N`$ after omission of any prescribed fraction of $`N`$ labels. The exponent may depend on that fraction. One may use $`g_*`$ in place of $`G`$ by (18).

## 2. Shared-center charges

There is an absolute $`\epsilon>0`$ such that for every fixed $`b\ge1`$ we can use the weaker [shared-center test](../retained-returns/README.md#1-result) in Theorem 2. To specify this test, for $`T\subseteq V`$ let $`C_b(f,T)`$ be the sum of retained lengths at those centers where the retained label $`v`$ has no substitute $`w\in T`$ at the same center with $`w\le b v`$. Any ordinary center of the substitute counts. Assume retained almost coverage as before. Choose an upper speed bound $`B'`$ and let $`G'`$ be the lcm of any finite family of positive integers $`q`$, taking one for the empty family. Suppose

```math
C_b(f,\{v:v\le B'\})\le1+\epsilon,\qquad
C_b(f,\{v:q\mid v\})\le1+\epsilon
  \quad\text{for each }q.
```

Then (2) and (3) hold with $`B',G'`$ in place of $`B,G`$, using $`H'=\max(1,B'/(NG'))`$. One can use the smaller scale $`\min(\log\log(e^e H'),\log\log(e^e N))`$ in these conclusions.

To see this, take $`\epsilon`$ small enough that the bands in §1 have mass $`>1+3\epsilon`$ for an absolute $`C`$. For $`D>1`$, retained labels $`v>DB'`$ at centers with a substitute of speed at most $`B'`$ contribute at most $`2/D`$ in mass. Indeed charge the shorter length to the substitute, with at most one charge at each center. Thus

```math
M\{v:v>DB'\}\le1+\epsilon+2/D.
```

Also for every prime power $`p^a\mid G'`$, the charge of its multiples is at most $`1+\epsilon`$ by inclusion. By [the prime-power charge estimate](../retained-returns/credit.md#1-simultaneous-restrictions),

```math
M\{v:p^a/\gcd(p^a,v)\ge D\}\le1+\epsilon+2b/D.
```

Indeed any multiple at a center of a label in this last set must have numerator divisible by $`p^{\lceil\log_p D\rceil}`$. Such centers cost at most $`2/D`$ in total ordinary length on the multiples, before allowing the factor $`b`$.

Take $`D>2b/\epsilon`$ fixed. The strict bands force $`B\le CDB'`$ and $`p^{\nu_p(G')-m_p}\le CD`$ for all $`p`$. Thus $`G'/\gcd(G',G)`$ is bounded in terms of $`b`$. This gives

```math
\frac{G'}{\gcd(G',v)}\ll_b b_v,\qquad
H\ll_b\min(H',N^{C_0}),
```

using (18) as well. The assertion follows from (3) for the medians, and its implication (2) on extracting minimal sublists.
