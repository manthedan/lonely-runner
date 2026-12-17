# Counting zero-sum-free tuples at positive density

**AI-assisted preprint for independent review, 17 December 2026.** An ordered tuple in an abelian group is *zero-sum-free* if no nonempty set of its positions sums to zero. Entries may repeat. Write $`Z(G,d)`$ for the number of such $`d`$-tuples.

**Theorem 1.** Fix $`0<\eta<1`$. Uniformly for $`\eta n\le d\le n-1`$,

```math
\boxed{\displaystyle
  Z(\mathbb Z/n,d)=\varphi(n)\binom{n-1}{d}
  \big(1+O_\eta(\exp(-c_\eta n))\big)}
```

for some $`c_\eta>0`$. Except for an exponentially small fraction, a zero-sum-free tuple has a unique expression

```math
x_i=u a_i,\qquad u\in(\mathbb Z/n)^\times,\quad
a_i\in\mathbb Z_{>0},\qquad\sum_i a_i<n.
```

[Chebolu and Sissokho, Theorem 1A](https://arxiv.org/pdf/2201.01714#page=2) give the main term as an exact count for $`d>n/2`$. See also [Savchev and Chen, Theorem 8](https://arxiv.org/pdf/math/0602568#page=2) on the long-tuple structure. Below half one must allow exceptions. For instance $`(1,4,5)`$ modulo eight is zero-sum-free but the possible sums of positive representatives in a generator are ten and fourteen. We work throughout the linear range, including lengths below half.

The [application to projective cubes](holes.md) gives the exact minimizing sets of sizes $`4d-1`$, $`4d-2`$ and $`4d-3`$ in $`\mathbb Z/(4d)`$ for all sufficiently large powers of two $`d`$, counting ordered generating tuples. For two and three omissions the centered sets have exponentially more cubes than the minimizing sets.

## 1. The general count

The proof works for finite abelian groups with a cyclic factor whose size is a positive fraction of the order. Let $`e`$ be the exponent of $`G`$, $`n=|G|=te`$. Thus $`G\simeq\mathbb Z/e\oplus T`$ with $`|T|=t`$. We use additive notation. Let $`a`$ be the maximum length of a zero-sum-free tuple in $`T`$, allowing length zero. For the rest of the paper fix $`t`$ and take $`\eta e\le d\le e+a-1`$. All exponential savings are uniform in this range for fixed $`t,\eta`$.

For each surjection $`\pi:G\to\mathbb Z/e`$ put $`K=\ker\pi`$. For a zero-sum-free tuple $`y\in K^r`$ let $`b(y)`$ be the number of its distinct subset sums **including zero**. For $`r=0`$ use the empty tuple with $`b=1`$.

**Theorem 2.** In this range $`Z(G,d)`$ equals the following sum times $`1+O(\exp(-c e))`$ for some $`c>0`$.

```math
\sum_{\pi}\sum_{r=0}^{\min(t-1,d-1)}
\binom dr\!
\sum_{\substack{y\in K^r\\y\ \text{zero-sum-free}}}
  \left[
  t^k\binom{e-1}{k}
  +t^{k-1}(t-b(y))\binom{e-1}{k-1}
\right],\qquad k=d-r. \tag{1}
```

Here and below we take $`e`$ sufficiently large, so $`k\ge2`$ in the sum. Use zero for binomial coefficients with lower index larger than the upper one. The group $`K`$ has size $`t`$. For $`t=1`$ the second term vanishes and we recover Theorem 1.

**Meaning of the sum.** Call a surjection a representation of a zero-sum-free tuple when the sum of the least nonnegative representatives of its projected entries is at most $`e`$. Formula (1) counts the tuples with multiplicity equal to the number of their representations. The $`r`$ entries in $`K`$, listed in their original order, form $`y`$. Necessarily $`r\le t-1`$ by distinct partial sums including zero. The other $`k`$ projections are positive.

* For total below $`e`$, there are $`\binom{e-1}k`$ positive compositions over all such totals, by the partial sums. All $`t^k`$ lifts work.
* For total exactly $`e`$ there are $`\binom{e-1}{k-1}`$ compositions. The sum of the $`k`$ lifted entries is uniform in $`K`$ with $`t^{k-1}`$ choices for each value. It must avoid the negatives of all subset sums of $`y`$. This condition suffices because any subset with zero projection must use all the positive entries or none of them.

We show that all but an exponentially small fraction of the tuples have exactly one representation. The argument is by extracting the limiting distribution of the entries of a single tuple with large entropy. Its frequently repeated entries generate a rank-one group with a finite torsion group. At the entropy maximum we can account for every entry, including the infrequent ones.

## 2. Compactness of the multiplicities

Write the distinct entries of a zero-sum-free tuple as $`x_1,x_2,\ldots`$ in order of decreasing multiplicities $`m_i`$, breaking ties arbitrarily. Pad the multiplicities by zeros. We use the classical estimate that $`j`$ distinct zero-sum-free elements have at least $`j^2/9`$ distinct nonempty subset sums, due to Olson. See [Olson](https://doi.org/10.4064/aa-28-2-147-156) and the [historical bounds and references in Gao et al.](https://chaol.org/math/pdfs/Sums_of_sets_of_abelian_group_elements.pdf#page=2). No sharp constant is needed.

We have

```math
m_j j^2\le9n. \tag{2}
```

Take $`m_j`$ disjoint blocks each containing one copy of each of the first $`j`$ labels. In each block translate its nonempty subset sums by the sum of **all** preceding blocks. These translated sets are disjoint. An equality between two of them would say that the omitted entries of the earlier block, the intervening blocks and a nonempty choice in the later block sum to zero.

Put $`p_i=m_i/d`$ and $`\mathcal H(p)=-\sum_i p_i\log p_i`$ with $`0\log0=0`$. All logarithms are natural. By (2), $`p_i\ll_{t,\eta}i^{-2}`$. Thus along any sequence with $`e\to\infty`$ we can pass to a subsequence with $`d/e\to\gamma`$ and $`p_i\to P_i`$ at each index. Then

```math
\sum_i P_i=1,\qquad \mathcal H(p)\to\mathcal H(P),
```

by summable domination, using $`O_{t,\eta}(\log(2i)/i^2)`$ for the entropy tail. Moreover there are only $`\exp(O(\sqrt n\log n))`$ possible multiplicity lists with their labels, since the support has at most $`3\sqrt n`$ points. A list gives at most $`\exp(d\mathcal H(p))`$ ordered tuples by the multinomial bound.

## 3. Coordinates of the frequent entries

Call an index frequent if $`P_i>0`$. We retain just these indices for the following construction. We use subsequences throughout. For every fixed finite initial list of frequent indices and each fixed integer relation, arrange by diagonal selection that the relation either holds eventually or fails eventually. In particular no relation with all coefficients nonnegative and at least one positive can hold, by zero-sum-freeness.

For any two frequent indices $`i,j`$, some positive integers $`a,b`$ satisfy $`a x_i=b x_j`$ eventually. Indeed consider the rectangular array $`u x_i+v x_j`$ for $`0\le u\le m_i`$ and $`0\le v\le m_j`$. Some value occurs at least $`c_0 n`$ times for a fixed $`c_0>0`$, since both multiplicities are linear in $`n`$. Its positions are pairwise incomparable in the coordinate order. Sorting by increasing first coordinate gives strictly decreasing second coordinates. The total variation in the two coordinates is at most $`2d`$, so two successive positions differ by bounded nonzero steps. Their difference gives the relation, by stabilization of the finitely many possibilities.

For a fixed initial list form the abelian group on those generators modulo all eventual relations. It has rank one by the pair relations and absence of positive relations. Write it as $`\mathbb Z\oplus T'`$ by the structure theorem, choosing the sign so that each generator has coordinates

```math
(q_i,z_i),\qquad q_i\ge1,\qquad z_i\in T'.
```

Put $`h=|T'|`$. For large indices in our sequence there is a homomorphism of this group to the current $`G`$ sending each generator to $`x_i`$. Indeed the lattice of relations is finitely generated and each of its generators eventually holds. The homomorphism is injective on $`T'`$ since each of its finitely many nonzero elements corresponds to a relation that eventually fails. Write $`w`$ for the image of $`(1,0)`$, identify $`T'`$ with its image, and let $`L`$ be the order of $`w`$ modulo $`T'`$. Then

```math
h L\le n,\qquad L\mid e.
```

Also $`L`$ grows at least linearly in $`n`$, since each $`x_i`$ in the list has order greater than $`m_i`$ and the group generated by the images has order $`hL`$.

### Filling a long interval

With $`W=\sum_i m_i q_i`$ over the fixed list, the subset sums in the abstract group contain

```math
[C,W-C]\times T' \tag{3}
```

for a constant $`C\ge1`$ depending on the list and its eventual relations. Indeed any $`a\in[0,W]`$ is a sum $`\sum_i u_i q_i`$ with $`u_i=(a/W)m_i`$ real. Round each down. To reach a target $`(a,z)`$ the remaining error has bounded integral first coordinate and arbitrary torsion component. The finitely many errors have representations by bounded **signed** combinations of the generators. Since each $`m_i/W`$ has positive limit, choosing $`C`$ large makes every rounded coefficient at least the correction bound away from both ends. This proves (3).

If $`L\le W-C`$, we can take first coordinate $`L`$ and the torsion component canceling $`Lw`$, contradicting zero-sum-freeness. Hence $`W\le L+O(1)`$, so

```math
\gamma\sum_i P_i q_i\le\min(1,t/h). \tag{4}
```

### Stabilization

The abstract groups of consecutive initial lists embed into one another because all relations on an earlier list were included. The orders of their torsion groups are nondecreasing. The first coordinate of the first generator is multiplied by the positive integer index on the free parts at each inclusion. Both this coordinate and $`h`$ are bounded by (4) applied to the first term, as $`P_1>0`$. Hence eventually both are constant. An inclusion with equal torsion size and index one on the free parts is an isomorphism. For a finite list of frequent indices just use the last group.

We can therefore use the same coordinates $`\mathbb Z\oplus T'`$ for all frequent indices. Their pairs $`(q_i,z_i)`$ are distinct because the labels are distinct. For any fixed finite initial list past stabilization the images of $`w,T'`$ may be chosen from the same initial generators. The homomorphisms agree on every such list for all sufficiently large $`n`$ depending on the list. Passing to increasing lists in (4) gives that inequality with the sum over all frequent indices.

## 4. The entropy maximum

For $`s\ge1`$ set

```math
g(s)=s\log s-(s-1)\log(s-1).
```

A law on the positive integers of mean at most $`s`$ has entropy at most $`g(s)`$. For $`s>1`$ this follows by comparison with the geometric law $`s^{-1}(1-1/s)^{j-1}`$, using nonnegativity of relative entropy. Equality requires this law. For $`s=1`$ the result is immediate. With up to $`h`$ labels at each integer the bound becomes $`\log h+g(s)`$, and equality requires all $`h`$ labels with equal conditional probabilities at every level of positive mass.

By (4) we thus have

```math
\mathcal H(P)
  \le \log h+g\!\left(\frac{\min(1,t/h)}{\gamma}\right)
  \le \log t+g(1/\gamma). \tag{5}
```

The input to $`g`$ is at least one. If $`h<t`$ the second inequality is strict. If $`h>t`$ use strict increase of $`g(s)-\log s`$ on $`[1,\infty)`$, since its derivative for $`s>1`$ is $`\log(s/(s-1))-1/s>0`$. Hence equality forces $`h=t`$.

Suppose now that $`\mathcal H(P)=\log t+g(1/\gamma)`$. For $`\gamma<1`$ we have all labels $`(q,z)`$ for $`q\ge1`$ and $`z\in T'`$, with masses

```math
P(q,z)=\frac{\gamma}{t}(1-\gamma)^{q-1}.
```

When $`\gamma=1`$ we have just the uniform distribution on the $`t`$ labels at level one. In either case the sum on the left of (4) over all labels equals one. Choose a fixed initial list past stabilization, containing all labels at level one and with $`\gamma\sum P_i q_i>0.9`$ on that list. For large $`n`$, its weight $`W`$ exceeds $`0.9 e`$. Thus $`L>e/2`$, and $`L\mid e`$ gives $`L=e`$. Since $`h=t`$, the image is all of $`G`$, and projection modulo $`T'`$ defines a surjection

```math
\pi:G\longrightarrow\mathbb Z/e,\qquad \pi(w)=1.
```

In particular all entries of the fixed list have projection $`q_i`$ in least nonnegative representatives for large $`n`$.

## 5. From a finite list to the entire tuple

For this list, (3) holds even throughout $`[1,W-1]\times T'`$. For the bounded distances from the bottom we can use just level one, with all $`t`$ torsion components available in growing quantities. Complementing inside the list gives the top. As in §3 it follows that $`W\le e`$.

If any outside entry has a positive representative $`r`$ with $`r>e-W`$, then $`1\le e-r\le W-1`$. Some sum in the list cancels this entry, impossible. Thus each positive outside representative is at most $`e-W`$. If their sum exceeds $`e-W`$, take the first partial sum exceeding it. This sum is at most $`2(e-W)<e`$, and again can be canceled by the list. This proves that $`\pi`$ represents the entire tuple.

Any other representation would send all the fixed labels to bounded nonnegative integers in least representatives, since their multiplicities are linear in $`e`$. The differences of level-one labels generate $`T'`$ and have order at most $`t`$. Their images, differences of bounded integers modulo $`e`$, must vanish for large $`e`$. Thus the other map factors through $`\pi`$ as multiplication by a unit $`v`$ modulo $`e`$. Its value on the label $`(1,0)`$ bounds the positive representative of $`v`$ by a constant. On the fixed list all projected values are therefore $`v q_i`$ without reduction for large $`e`$. Since $`W>0.9 e`$ and $`vW\le e`$, we have $`v=1`$.

## 6. Exponential saving

All sufficiently large tuples in any sequence giving equality in (5) after the indicated extractions have a unique representation. Consequently there is a constant $`c_0>0`$ such that every zero-sum-free tuple with other than one representation satisfies

```math
\mathcal H(p)\le\log t+g(\max(1,e/d))-c_0
```

for sufficiently large $`e`$. Otherwise we could extract a sequence approaching or exceeding the bound without the $`c_0`$ term and obtain equality in (5), a contradiction.

By §2 the number of these exceptional ordered tuples is at most

```math
\exp\big(d(\log t+g(\max(1,e/d))-c_0)+O(\sqrt n\log n)\big).
```

Each can appear only polynomially many times in (1), since $`G`$ is generated by at most $`1+\log_2 t`$ elements. On the other hand, if $`d<e`$, using just one surjection and positive projected entries gives at least

```math
t^d\binom{e-1}{d}=\exp\big(d(\log t+g(\max(1,e/d)))+O_\eta(\log e)\big)
```

tuples by the uniform factorial estimate, using $`\binom{e-1}{d}=(1-d/e)\binom ed`$. For $`d\ge e`$ take a fixed length-$`a`$ zero-sum-free tuple in the kernel of the canonical projection and all other projections equal to one. There are $`d-a\le e-1`$ positive projections, so this works for all $`t^{d-a}`$ lifts. This has the same logarithmic lower bound. This proves Theorem 2 with a relative exponential error, and gives Theorem 1 since a surjection from the cyclic group to itself is multiplication by a unit. $`\square`$
