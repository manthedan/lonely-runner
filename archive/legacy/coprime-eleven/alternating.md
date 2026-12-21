# Alternating groups at multiples of eleven

**AI-assisted preprint for independent review, 16 December 2026.** We deduce an exact normal covering number from the [four-elevenths theorem](README.md). We also determine, to first order in the worst case, how many extra subgroups are needed before the omitted intransitive sizes can leave the extremal pattern. There are two different sharp constants, depending on whether the number of exceptions is bounded. The arguments here are written proofs. The additive input has a computer-checked certificate.

## 1. Results

A normal cover of a finite group is a collection of proper subgroups whose conjugates together cover the group. Write $`\gamma`$ for the minimum number of members. We work in $`A_n`$ with $`n`$ odd. A **size** $`1\le j<n`$ denotes the stabilizer of a $`j`$-element subset. Complementary sizes give the same subgroup up to conjugacy. We take intransitive members to be full subset stabilizers, as holds in particular for covers by maximal subgroups. We count representatives up to conjugacy.

**Theorem 1.** As $`n\to\infty`$ with $`\gcd(n,30)=1`$ we have

```math
\gamma(A_n)\ge 7n/22-o(n).
```

When $`11\nmid n`$ the coefficient can be increased by $`1/600000`$. For every sufficiently large $`n`$ in this range with $`11\mid n`$,

```math
\gamma(A_n)=\frac{7n+11}{22}.
```

In each minimum cover of the indicated form, the omitted sizes are precisely

```math
S=\{j\bmod n:j\bmod 11\in a\{4,5,6,7\}\}
```

for some $`a\ne0\bmod11`$. There is one transitive member. Conversely any such choice of $`S`$ works with any proper transitive member whose conjugates cover all $`n`$-cycles.

**Theorem 2.** Suppose $`11\mid n`$, $`\gcd(n,30)=1`$ and the cover has $`\gamma(A_n)+en`$ members with $`e=o(1)`$. Write $`X`$ for the omitted sizes. Some $`S`$ as above satisfies $`|X\triangle S|=o(n)`$ and is unique as a set for large $`n`$. Put $`d=|X\setminus S|/n`$. With natural logarithms and Euler's constant $`\gamma_E`$, put

```math
c=\frac{3}{16}\exp(-\gamma_E).
```

Along any such sequence with $`d>0`$,

```math
\liminf e\log\log(1/d)\ \ge\ \frac9{11}c. \tag{1}
```

If $`nd\to\infty`$, the right side improves to $`c`$. Both constants are best possible, even with equality in the limit. In particular the first appearance of a misplaced omission requires at least

```math
\left(\frac{27}{176}\exp(-\gamma_E)-o(1)\right)
  \frac{n}{\log\log n}
```

extra members, and this is attained asymptotically along a sequence of degrees.

The proofs use the reduction of [Eberhard and Mellon](https://doi.org/10.1112/blms.70154). The argument with a single omitted size extends the [case of five](../coprime-six/#7-the-exact-covering-number). Counting both signs of that size gives the sharp constants. Section 6 gives a transfer statement for other fixed primes.

## 2. From a cover to a sparse set

Let $`b`$ count the transitive members. With the convention of Section 1 the cover size is

```math
(n-1-|X|)/2+b,\qquad b\ge1. \tag{2}
```

Indeed the orbits of each intransitive member have exactly the two complementary sizes. The conjugacy of stabilizers of the same size follows by adjusting parity within one side. Full cycles are even and need transitive members. For a lower bound on $`\gamma`$ one can enlarge to maximal subgroups and discard duplicates.

We recall the argument of the [odd-degree paper, Section 6](../odd-normal-coverings/#6-normal-coverings). The set $`X=-X`$ has $`o(n^2)`$ pairs $`x,y`$ with $`x,y,x+y\in X`$ and $`\gcd(x,y,n)=1`$. Such a pair gives, up to negating both entries, a partition $`x+y+z=n`$ into three positive sizes in $`X`$ with gcd one. The corresponding permutations are even, and no intransitive member covers them. By [Eberhard and Mellon, Lemmas 3.1 and 3.2](https://arxiv.org/pdf/2410.06999#page=7), for $`n>36`$ the following list suffices.

* In the imprimitive case, some part $`t`$ satisfies $`(n-t)/\gcd(n,t)`$ dividing both other parts. There are at most $`\gcd(n,t)`$ choices at each $`t`$, hence $`O(n\tau(n))`$ ordered partitions in all, where $`\tau`$ counts positive divisors.
* The primitive subgroup case adds $`O((\log n)^2)`$ partitions. Besides two isolated forms, the list comes from $`n=1+q+\cdots+q^{r-1}`$. There are $`O(\log n)`$ choices for $`r`$, at most one $`q`$ for each and fewer than $`r`$ splits of $`r`$.

By [uniform removal](../coprime-finite-primes/primitive-removal.md) we may discard $`o(n)`$ elements to make $`X`$ coprime-sum-free, meaning that no pair as above remains. The [four-elevenths theorem](README.md) now gives both asymptotic lower bounds via (2), including the improvement when eleven is absent.

When $`11\mid n`$ and $`n>11`$, take all sizes outside $`S`$, one member per complementary pair. A permutation with at least three cycles has a single cycle or a union of two cycles of a covered size, since $`S`$ is sum-free. Two cycles have odd sign. For the full cycles one can take the stabilizer of a system of blocks of size eleven, using the orbits of the $`(n/11)`$-th power of each full cycle. All such systems are conjugate under $`A_n`$ by adjusting parity in one block. This proves the upper bound in Theorem 1.

For covers within $`o(n)`$ of this upper bound or smaller, (2) gives $`|X|\ge 4n/11-o(n)`$. The same removal and the stability conclusion of the four-elevenths theorem give

```math
d=|X\setminus S|/n=o(1),\qquad h=|S\setminus X|/n=o(1)
```

for some $`S`$. Distinct patterns differ on at least $`n/11`$ residues. If the signed excess over $`(7n+11)/22`$ divided by $`n`$ is $`e`$, then

```math
2e=h-d+2(b-1)/n. \tag{3}
```

## 3. The cost of an exception

Fix $`x\in X\setminus S`$, $`0<x<n`$. Set

```math
g=\gcd(x,n),\quad m=n/g,\quad r=x/g,\qquad
W(x)=\prod_{\substack{p\mid g\\p\ne11}}(1-1/p).
```

We claim that, uniformly in this choice,

```math
h\ \ge\ \frac{1-2/m}{11}W(x)-n^{-1+o(1)}
  \quad (11\nmid x). \tag{4}
```

When $`11\mid x`$ the same estimate holds with a factor two on the main term.

Choose two residues $`u,v`$ of the pattern modulo eleven with $`u+v=-x\bmod11`$. They exist since the sumset of the four classes is their complement. Let $`y\equiv u\bmod11`$ and $`z=-x-y\bmod n`$ in positive representatives. Then $`z\equiv v\bmod11`$. Require $`\gcd(y,g)=1`$. Split these pairs into two parts.

* For $`0<y<n-x`$, we have $`x+y+z=n`$. Exclude $`(m-r)\mid y`$.
* For $`n-x<y<n`$, use $`(n-x)+(n-y)+(n-z)=n`$. Exclude $`r\mid(n-y)`$.

These exclusions remove the imprimitive case singling out the fixed part. In the first interval, before the exclusion, the count is $`(n-x)W(x)/11+O(\tau(n))`$ by inclusion-exclusion. If $`m-r`$ shares a prime with $`11g`$, no point satisfies the excluded divisibility. Otherwise its count is the same main term divided by $`m-r`$, with the same error bound. This also covers $`m-r=1`$. Apply the analogous calculation to $`n-y`$ in the second interval. Since $`n-x=g(m-r)`$ and $`x=gr`$, at least

```math
(n-2g)W(x)/11-O(\tau(n)) \tag{5}
```

pairs remain.

If $`y,z\in X`$, the partition needs a transitive member, by symmetry of $`X`$. In the first interval, singling out $`y`$ requires $`(n-y)/\gcd(n,y)\mid x`$. Thus $`n-y`$ is a product of a divisor of $`n`$ and a divisor of $`x`$. This gives at most $`\tau(n)\tau(x)`$ choices. Use the same bound for $`z`$, and replace $`x`$ by $`n-x`$ in the other interval. The primitive subgroup case adds only $`O((\log n)^2)`$. In all this costs $`n^{o(1)}`$ pairs, by the elementary divisor bound.

Every other pair in (5) has a hole of $`S\setminus X`$ in class $`u`$ or $`v`$. If $`11\nmid x`$, the two classes are not opposite. When distinct they contain at most $`hn/2`$ holes together by symmetry, and each hole costs at most one pair for this ordered choice of classes. When equal there are at most $`hn/2`$ holes in the class and each costs at most two pairs. This proves (4). If $`11\mid x`$, use (5) for all four choices of $`u`$ with $`v=-u`$. Each hole costs at most two pairs in total, proving the stronger assertion.

As $`11\nmid x`$ implies $`11\mid m`$, and otherwise $`m\ge7`$, the coefficient multiplying $`W(x)/11`$ is always at least $`9/11`$. It is at least $`1-o(1)`$ if $`m\to\infty`$.

## 4. Choosing an exception with a large product

Assume $`d>0`$ and put $`R=\log(1/d)`$, $`s=R\log R`$. Then $`R\to\infty`$. Over all residues the inverse moment factors by the Chinese remainder theorem,

```math
\mathbb E W^{-s}
  =\prod_{\substack{p\mid n\\p\ne11}}
  \left(1+\frac{(1-1/p)^{-s}-1}{p}\right).
```

For $`p\le s`$ bound each factor by $`(1-1/p)^{-s}`$. For $`p>s`$ the logarithm of the factor is $`O(s/p^2)`$, totaling $`O(1)`$ even on summing over integers. By [Mertens' product formula](../primitive-matching/matching-stability.md#6-the-elementary-product-estimate), omitting $`2,3,5,11`$ gives

```math
(\mathbb E W^{-s})^{1/s}\le (1+o(1))\frac{\log R}{C},
  \qquad C=\frac{33}{8}\exp(-\gamma_E)=22c.
```

In any set of at least $`dn/2`$ residues the minimum of $`W^{-1}`$ is at most this bound times $`(2/d)^{1/s}=1+o(1)`$. Hence there is an exception with

```math
W(x)\ge(1-o(1))C/\log R.
```

If $`nd\to\infty`$, we may also insist on $`m\to\infty`$. The number of residues of order at most $`H`$ is at most $`\sum_{j\le H} j`$, so exclude them for $`H=\lfloor(nd)^{1/3}\rfloor`$ first.

Combining (3) and (4) proves (1) and its refinement for signed excess over the upper bound. Here $`d\log R=o(1)`$ and $`\log R\le\log\log n`$. In particular a cover at or below that upper bound has no exceptions eventually. Then (3) forces $`h=0`$, $`b=1`$ and $`e=0`$. The transitive member must supply all full cycles. This proves Theorem 1 and the lower bounds of Theorem 2.

## 5. Sharp examples

Let $`g`$ be the product of primes $`7\le p\le Y`$ other than eleven, with $`Y\to\infty`$. Write

```math
W=\prod_{p\mid g}(1-1/p)\sim C/\log Y.
```

We have $`\log\log g\sim\log Y`$. Indeed $`\log g\le Y\log Y`$, and for each fixed $`0<\alpha<1`$ the sum of $`(\log p)/p`$ over $`Y^\alpha<p\le Y`$ is $`(1-\alpha)\log Y+O(1)`$ by the [same elementary estimates](../primitive-matching/matching-stability.md#6-the-elementary-product-estimate), giving $`\log g\gg_\alpha Y^\alpha`$. In both examples we prescribe $`X`$ and take all other sizes. We add the stabilizers of block systems of size $`p`$ for each $`p\mid g`$. They cover every permutation whose cycle lengths have a common factor with $`g`$, since cycles of length divisible by $`p`$ can be split into blocks of size $`p`$ permuted cyclically. These members also cover full cycles. Their number is negligible compared with $`n/\log Y`$.

All omitted sizes in both examples lie modulo eleven in $`a\{3,4,5,6,7,8\}`$ for some $`a\ne0`$. If a permutation has no covered proper union of cycles, take the successive partial sums of the cycle lengths, starting at zero and stopping before the final sum. After dividing by $`a`$ modulo eleven, any two have circular distance at least three. Hence there are at most three cycles. As the sign is even, it remains only to cover three-part partitions with every part in $`X`$.

**Two exceptional sizes.** Let $`n=11g`$, $`x=g`$ and choose $`a`$ by $`3a=x\bmod11`$. Start with $`S`$ and adjoin $`x,n-x`$. For each unordered pair of positive integers

```math
y+z=10g,\qquad y,z\equiv4a\bmod11,\qquad
\gcd(y,g)=1,\quad 10\nmid y,
```

delete one member and its negative from the pattern. Both conditions on $`y`$ are symmetric in the pair. These unordered pairs are disjoint and their negatives have residue $`7a`$. By the count of Section 3, using $`\gcd(10,11g)=1`$, the fraction deleted is

```math
h=\frac9{121}W+o(W).
```

Indeed the ordered count is $`9gW/11+O(\tau(n))`$, and a possible diagonal changes the deletion count by at most one.

Add one more block stabilizer of block size $`g`$. In any three-part partition to be covered, at least one part is exceptional since $`S`$ is sum-free. Two exceptional parts force all parts divisible by $`g`$. If the exceptional part is $`10g`$, the remaining parts lie in a single block of size $`g`$, with the long cycle on ten further blocks. If the part is $`g`$ and the others are in $`S`$, both others have residue $`4a`$, since this is the only pair summing to $`-3a`$ inside the four classes. The deletion leaves only pairs with a common prime factor with $`g`$ or with lengths both divisible by ten. In the latter case put the $`g`$-cycle in one block and interleave the other two cycles on ten blocks of size $`g`$, assigning successive points cyclically to those blocks. This is a cover. Now $`d=2/n`$ and (3) gives $`e\log\log(1/d)\to 9c/11`$.

**Unboundedly many exceptional sizes.** Let $`n=11g^2`$ and $`a=1`$. Adjoin to $`S`$ all multiples of $`g`$ in the classes $`\pm3`$ modulo eleven. From each opposite pair of units modulo $`g`$ choose one residue. Delete every size in class four modulo eleven whose reduction modulo $`g`$ is a chosen residue, together with its negative. Then

```math
d=\frac{2}{11g},\qquad h=W/11.
```

As before, two exceptional parts give a common factor. For exactly one exceptional part in class three, the other two must both be in class four and opposite modulo $`g`$. They cannot both remain if they are units modulo $`g`$. Otherwise all three share a factor with $`g`$. The negative classes work identically. Hence this too is a cover, and (3) gives $`e\log\log(1/d)\to c`$.

In both examples $`S`$ is the unique asymptotically close pattern. The choices of block stabilizers need only give an upper bound on the number of transitive members.

The supplementary [example checker](examples.py) tests 16 instances of these constructions. It enumerates all 2,767 remaining three-part partitions and checks block feasibility directly by partitioning cycles into orbits of blocks. Run `python3 -IB examples.py` in this directory. The finite examples are independent of the asymptotic proofs.

## 6. Transfer at other fixed primes

Fix a prime $`\ell=3k+2\ge5`$. Suppose $`n\to\infty`$ through odd multiples of $`\ell`$, and assume that any coprime-sum-free set with at least $`(\ell+1)n/(3\ell)-o(n)`$ elements is within $`o(n)`$ elements of a lift of a nonzero dilate of $`[k+1,2k+1]`$ modulo $`\ell`$. It suffices that this hold on every subsequence for sets of the indicated size.

Then for all sufficiently large degrees in the family,

```math
\gamma(A_n)=\frac{(2\ell-1)n}{6\ell}+\frac12.
```

The description of minimum covers in Theorem 1 holds with this new pattern. Indeed Section 2 applies unchanged, since sums of the indicated interval fill its complement. For the individual bound (4), use $`W`$ omitting $`\ell`$ in place of eleven. If $`\ell\nmid x`$ the bound is $`(1-2/m)W(x)/\ell-n^{-1+o(1)}`$. If $`\ell\mid x`$, summing over all $`k+1`$ classes gives an extra factor $`(k+1)/2\ge1`$. In either case $`m\ge3`$. Section 4 applies with the Mertens product omitting just two and $`\ell`$ if necessary. Its positive constant suffices to eliminate all exceptions at a minimum.

For example, for each fixed $`\ell`$ there is a threshold $`R(\ell)`$ such that this exact conclusion holds if $`n\ge R(\ell)`$, $`\gcd(n,6)=1`$, the least prime divisor congruent to two modulo three is $`\ell`$, and at most three distinct prime divisors are below $`R(\ell)`$. Otherwise take failures with the threshold tending to infinity. The [compact stability argument](../coprime-middle/#3-a-concentration-statement) gives the required hypothesis on that sequence, since the fourth distinct prime divisor tends to infinity and $`\ell`$ is fixed. This is an existence statement with no effective threshold.

OpenAI Codex and collaborating AI agents developed this argument under human direction. It builds on [Eberhard and Mellon](https://arxiv.org/abs/2410.06999) for the covering problem and on the [product estimate for coprime matchings](../primitive-matching/matching-stability.md) for the scale of stability.
