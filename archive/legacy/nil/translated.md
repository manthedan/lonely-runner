# A fixed number of important directions with arbitrary translations

[Main results and proof index](README.md)

Let $`L`$ be a primitive integral character on a torus and consider distinct positive multipliers $`v`$ on this direction, with hit tests

```math
\|v L(x)-\theta_v\|\le1/N.
```

We can orient the character either way by reversing all phases. We allow arbitrary starting phases and arbitrary heights. The number of rows on all directions together is at most $`N`$.

Write $`Z_L(t)=\sum_v\mathbf1_{\{\|vt-\theta_v\|\le1/N\}}`$, $`Y_L=\mathbf1_{Z_L>0}`$ and

```math
m_L=\int Z_L=2\#\{v\}/N,\qquad
p_L=\int(1-Y_L),\qquad
\Delta_L=\int(Z_L-Y_L).
```

These measure the raw widths, miss probability and loss from overlapping hits on that line. The letter $`L`$ will also index the line. We use just one primitive character for each line.

## 1. The only exceptional lists for an upper bound

Say the list on $`L`$ satisfies the following condition for every fixed $`A>0`$ as $`N\to\infty`$,

```math
\sup_{D\in\mathbb N}
\#\{v:\ v\mid D,\quad D/v\le AN\}=o_A(N). \tag{1}
```

For example this holds if after division by a common factor its multipliers are at most $`N^C`$ for fixed $`C`$. In fact if any are counted, that common factor divides $`D`$, the reduced $`D`$ is at most $`AN^{C+1}`$, and the count is bounded by its divisor count.

Under (1), for any fixed number of pairwise nonparallel integral characters $`L,L_1,\ldots,L_k`$ and measurable functions $`0\le B_i\le1`$,

```math
\int Y_L(L(x))\prod_{i=1}^k B_i(L_i(x))\,dx
  \le m_L\int\prod_{i=1}^k B_i(L_i(x))\,dx+o(1). \tag{2}
```

The error is uniform in the tests. This upper bound needs no moment assumption on $`Z_L`$.

Indeed we first verify the [mesh sampling assertion](mixing.md#1-sampling-the-count) for $`Z_L`$. Take each $`\theta_v`$ in $`[-1/2,1/2]`$. Repeat [the height-free proof](heights.md) with its interval centered at $`\theta_v/v`$ instead of zero. The only bounds needed for steps, endpoint deletion and freezing are that $`|m_v|\le P/(2v)+P/(Nv)+1`$ in the notation there and that the interval length is $`2/(Nv)`$. With the first and last numerator omitted, all the mesh indices still lie in $`[P]`$. The step allowance and the progression test are unchanged, since the index of the first term of any progression stays of order at most $`P`$. Now every list (7) there costs $`o(1)`$ by (1), even for the raw counts, since each speed has mean $`2/N`$. This proves the assertion.

In [the proof on the prime mesh](mixing.md#3-return-to-the-torus) replace the bounded tests by their approximations **against $`Y_L`$**, and do not center this factor. For $`k\ge2`$ use the same inverse iteration with real projection to $`[0,1]`$ at every step. This projection cannot increase distance to a target in $`[0,1]`$, and is Lipschitz. By the generalized von Neumann estimate the error is at most $`k\epsilon`$ for tolerance $`\epsilon`$. Each approximating factor is now nonnegative. Bound $`Y_L`$ by $`Z_L`$ and apply the sampling assertion to the product of approximants at each transverse point. This gives the factor $`m_L`$ times the unweighted mean of the product, which can be returned to the original tests by the same $`k\epsilon`$ estimate against the constant one. All mesh integrations of the original functions after continuous approximation of the tests can be made arbitrarily precise as before. Letting $`\epsilon\downarrow0`$ proves (2). The cases $`k\le1`$ follow by Haar measure.

## 2. A loss for reciprocal divisors

We claim that

```math
\Delta_L=o(1)\quad\Longrightarrow\quad (1)
\tag{3}
```

uniformly in all phases. Suppose (1) fails. There exist fixed $`\eta>0`$, $`A<\infty`$, choices of $`D`$ and a subsequence on which at least $`\eta N`$ multipliers have

```math
v=D/d,\qquad \eta N\le d\le AN. \tag{4}
```

Indeed complementary divisors below $`\eta N`$ account for at most $`\eta N`$ speeds.

Choose a small fixed $`\epsilon>0`$. All but at most $`\eta N/2`$ of these $`d`$ have a prime factor $`p>N^\epsilon`$ and no repeated prime factor above that limit. For the first assertion, the sum of the logarithms of all small prime factors with multiplicity over all $`d\le AN`$ is at most

```math
AN\sum_{p\le N^\epsilon}\frac{\log p}{p-1}
  \ll A N\epsilon\log N
```

by [the elementary prime sums](../index-colors/divisors.md). Each number in (4) with only small prime factors contributes at least $`\log(\eta N)`$. For the second assertion use $`AN\sum_{n>N^\epsilon}n^{-2}=o(N)`$.

Independently mark each prime above $`N^\epsilon`$ dividing $`D`$ with probability $`1/2`$. Among the remaining $`d`$ each has at most $`2/\epsilon`$ such prime factors for large $`N`$. Fix a choice retaining at least $`cN`$ denominators for which exactly one prime is marked among their factors, with $`c>0`$ depending only on the fixed parameters. Each retained denominator has the form $`d=pm`$ with $`p`$ marked, $`p\nmid m`$ and $`m`$ divisible by no marked prime.

At uniform time $`t`$ write $`Dt=j+y`$, with $`j`$ uniform modulo $`D`$ and $`y`$ independently uniform on $`[0,1)`$. Given $`y`$, a row in (4) requires

```math
j\bmod d\in S_d(y),\qquad
S_d(y)=\{n\bmod d:\|(n+y)/d-\theta_{D/d}\|\le1/N\}.
```

There are at most $`2A+2`$ residues in each such set. Expose $`y`$ and the components of $`j`$ at all unmarked primes. The events of at least one hit in each group with given marked prime $`p`$ are then independent by the Chinese remainder theorem. Write $`q_p`$ for their conditional probabilities. With

```math
B_p=\sum_{d=pm}\sum_{n\in S_d(y)}
\mathbf1_{\{j\equiv n\bmod m\}}
```

on that group, we have $`q_p\le B_p/p`$. At fixed $`y`$, for two terms with respective moduli $`m,m'`$ the probability of compatibility with $`j`$ is at most $`\gcd(m,m')/(mm')`$. There is at most one row per $`m`$ in this group. Hence

```math
\mathbb E B_p^2
  \ll_A\sum_{m,m'\le AN/p}\frac{\gcd(m,m')}{mm'}
  \ll_A(1+\log N)^3.
```

For the last bound sum over any common divisor $`b`$ using $`\gcd(m,m')\le\sum_{b\mid m,m'} b`$ and use the harmonic sum twice. Thus

```math
\sum_p\mathbb E q_p^2=o(1).
```

Let $`w\ge2c`$ denote the sum of the raw widths in the retained sublist, so $`\sum_p\mathbb E q_p\le w`$. Its miss probability satisfies

```math
\mathbb E\prod_p(1-q_p)
  \ge \mathbb E\exp(-\sum_p q_p)-\sum_p\mathbb E q_p^2
  \ge e^{-w}-o(1).
```

The first inequality follows by telescoping since $`0\le e^{-q}-(1-q)\le q^2`$ for $`0\le q\le1`$, and the second is Jensen's inequality. The retained sublist alone therefore loses at least $`w-1+e^{-w}-o(1)`$ to overlaps, bounded away from zero. Adding rows can only increase this loss. This contradiction proves (3).

## 3. An almost cover

Order the directions by decreasing $`m_i=m_{L_i}`$. Require tightness of this distribution in the sense

```math
\lim_{J\to\infty}\limsup_{N\to\infty}
\sum_{i>J}m_i=0. \tag{5}
```

This means a bounded number of directions accounts for all but an arbitrarily small fraction of the allowed budget. Put $`p_i=p_{L_i}`$ and let $`p`$ be the miss probability using every direction. Missing entries have $`m_i=0`$, $`p_i=1`$.

If (1) holds on every fixed direction index $`i\ge3`$, then

```math
p\ge p_1p_2\prod_{i\ge3}(1-m_i)-o(1)
  \ge e^{-2}p_1p_2-o(1). \tag{6}
```

For a fixed initial segment, the first two miss events have product mean by pairwise independence. At each further step apply (2) to the product of earlier miss indicators. The probability of avoiding the enlarged segment is at least $`1-m_i`$ times the preceding probability, up to $`o(1)`$. We have $`m_i\le2/3`$ for $`i\ge3`$ as the total width is at most two. Charge the tail by its raw widths, then use (5). Finally

```math
\sum_{i\ge3}-\log(1-m_i)
  \le\sum_{i\ge3}\frac{m_i}{1-m_3}
  \le\frac{2-m_1-m_2}{1-m_3}\le2.
```

**Theorem.** For the distinct multipliers and arbitrary phases specified above, assume (5). Then

```math
p\to0\quad\Longrightarrow\quad
\min(p_1,p_2)\to0.
```

In particular a selected direction alone almost covers. It must contain at least $`(1/2-o(1))N`$ rows.

To prove the assertion suppose on a subsequence $`p\to0`$ and both $`p_1,p_2`$ stay above some fixed $`\alpha>0`$. The other $`p_i`$ are at least $`1/3`$. Replace the forbidden union on each line by its disjoint arcs on the primitive phase, of total width $`1-p_i=m_i-\Delta_{L_i}`$. If $`\sum_i\Delta_{L_i}\ge\sigma>0`$ on a further subsequence, each line has merged width at most $`1-\min(\alpha,1/3)`$ and every subspace of dimension at least two has total width at most $`2-\sigma`$. The [volume lemma](../torus-lines/volume.md#appendix-a-a-lower-bound-on-the-measure-of-avoidance) with $`\rho=\max(1-\min(\alpha,1/3),1-\sigma/2)`$ gives a fixed positive lower bound for $`p`$. Thus $`\sum_i\Delta_{L_i}\to0`$. By (3) we can apply (6), which is again a contradiction.

The statement allows arbitrary distinct positive integer multipliers in each direction and arbitrary phase translations. It gives no uniqueness claim at the half endpoint. The tightness assumption (5) concerns the ordered sizes of directions. The [earlier torus theorem](../torus-lines/README.md) covers diffuse direction masses under an assumption on how many aligned groups each direction requires.

## 4. Repeated multipliers

In fact the first two directions in §3 may have arbitrarily repeated multipliers. Among the other directions let $`n_{i,v}`$ be the number of copies of the signed row $`vL_i`$ after orientation. It suffices to assume

```math
\lim_{M\to\infty}\limsup_{N\to\infty}
  \frac1N\sum_{i\ge3}\sum_{v:\,n_{i,v}>M}n_{i,v}=0
\tag{7}
```

in addition to (5).

Indeed if $`\min(p_1,p_2)`$ stays positive on a subsequence of almost coverage, the volume argument still gives $`\sum_i\Delta_{L_i}\to0`$. Fix a direction index $`i\ge3`$ and split its rows into sublists with distinct multipliers by using a fixed ordering of the copies at each $`v`$, the $`j`$th sublist consisting of all $`j`$th copies present. Each sublist has vanishing loss from overlap, so (2) holds on each fixed one by (3). Apply the union bound over the first $`M`$ sublists **against the same earlier tests**, charging the rest by their mean. Thus the error in (2) on the whole direction has limsup at most $`\limsup_N(2/N)\sum_{v:\,n_{i,v}>M} n_{i,v}`$. Sending $`M`$ to infinity proves (2) for this direction. The product argument giving (6) and the contradiction now apply without change.
