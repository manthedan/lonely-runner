# The remaining prime factors

[Main results and proof index](README.md)

Use [Gap](gap.md) and [Three successive congruences](walk.md). We finish the proof of [Theorem 2](README.md#2-modular-slopes) for $`D=0`$ and $`\pi<\mu-2`$ by ruling out all possible factorizations of the residual product $`|R S|`$.

## 1. Possible lists of exponents

Set

```math
\delta=\beta-A+\epsilon,\qquad
0<\delta<\beta/4,\qquad t_*=\beta-g>1/2.
```

Here $`A-\epsilon>3/4\ge3\beta/4`$, and the last bound follows from (22) and the choice of $`\epsilon`$. A product of divisors of $`|R|,|S|`$ is admissible when its exponent lies in

```math
[\,2\delta-\epsilon,\ \beta-\delta\,].
```

Every such exponent must equal $`t_*`$ by (18).

Split $`|R S|`$ into a finite list of factors with fixed positive exponents each strictly less than $`t_*`$. Such lists exist on a full restriction. Indeed the prime bound and (22) give $`\pi+2\epsilon<t_*`$. Accumulate prime factors with multiplicity until the exponent first reaches $`\epsilon`$, close that group and repeat, appending any short final remainder to the preceding group. Extract fixed limiting exponents on a full restriction. Each group has exponent at most $`\pi+2\epsilon`$. Each factor may consist of one part from each side of the product.

We classify **every** such list by considering sums over its sublists.

* Each entry is less than $`2\delta-\epsilon`$, since otherwise it would be admissible. Every sum in $`[\delta,\beta/2]`$ equals $`g`$, since its complementary sum is admissible. This interval contains some sum, either an entry or a partial sum first reaching $`\delta`$ if all entries are smaller.
* Thus $`\delta\le g<2\delta-\epsilon`$, the strict upper bound following since $`g<t_*`$. Every entry equals $`g`$ or is smaller than $`\delta`$. Also $`2g>\beta/2`$ if two disjoint sublists of sum $`g`$ exist.

Now take a sublist of sum $`g`$. Any small entry (one less than $`\delta`$) outside it must equal

```math
q=\beta-2g.
```

Indeed adding it gives a sum greater than $`\beta/2`$, since it is greater than $`g`$, and less than $`\beta/2+\delta<\beta-\delta`$. It must therefore give $`t_*`$. There is a disjoint sublist of sum $`g`$. If the complement contains a small entry, remove it to get $`t_*-q=g`$ there. Otherwise take any one entry of the complement. Applying the same observation to this disjoint sublist proves that all small entries everywhere equal $`q`$.

Up to order, every list belongs to the following four types.

```math
(g,g,g),\qquad (g,g,q),\qquad
(g,q,q,q),\qquad(q,q,q,q,q). \tag{23}
```

In the last two cases $`g=2q`$. Indeed with only entries $`g`$ use $`2g>\beta/2`$ and $`g<\beta/2`$ to get exactly three. If there are $`n`$ entries $`g`$ and $`m\ge1`$ small entries $`q`$, then

```math
(n-2)g+(m-1)q=0.
```

For $`n=2`$ this gives $`m=1`$. For $`n\le1`$, one of the disjoint sublists of sum $`g`$ uses only small entries. Write $`g=(k-1)q`$ with $`k\ge3`$ as $`q<\delta\le g`$. Then $`\beta=(2k-1)q`$, and $`(k-2)q<\delta`$ since we cannot have a smaller sum in $`[\delta,\beta/2]`$. Using $`\delta<\beta/4`$ gives $`k=3`$, proving (23).

Choose a list with as many groups as possible, allowing further full restrictions. Each group is then one prime times a subpower. Indeed if the largest prime failed to carry the whole limiting exponent $`a>0`$ of some group, we could restrict with largest prime bounded by $`N^{a-\eta}`$ for some fixed $`0<\eta<a`$. Accumulating prime factors until reaching $`N^{\eta/2}`$ would split the group into two of positive exponent. We use only the leading primes in all subsequent assignments. Fix the side of each prime by restriction.

## 2. A small entry

Suppose a small entry $`q`$ occurs. Use one of its leading primes as the whole subtag in [the walk bound](walk.md#1-a-walk-bound), so $`r=q`$. For each other position in the list, the two positions are jointly contained in an admissible product. Indeed a $`q`$ and a $`g`$ give $`g+q=t_*`$. Two small positions occur only in the last two cases of (23), where three such entries give $`3q=t_*`$.

Hence at $`x,z`$ with this subtag, no other leading prime can be specified on a full restriction. Otherwise the two positions would violate the setting count (19) for the corresponding subtag of the joint admissible product, since the second prime would cost subpower choices. As all residual factors after removal of these primes are subpower, this verifies the whole hypothesis for (20). We get

```math
3g\le1+(6g+q-\mu)_+.
```

But $`q<\beta/4`$ gives $`g>3\beta/8`$. Since $`g<2\beta-2A+\epsilon`$, this gives $`\beta>8(2A-\epsilon)/13>12/13`$. Thus $`3g>1`$. A positive part would require

```math
\mu\le1+3g+q=1+\beta+g<5/2,
```

also impossible.

## 3. Three equal entries

We are left with $`\beta=3g`$, $`t_*=2g`$. In particular

```math
2g<A,\qquad 4g>1.
```

Pair at the original rows to obtain the critical projected family (12), fixing a witnessing pair per record. Its two coefficients together are a product of **six** labelled primes of exponent $`g`$ and subpower factors, by (23) in the two contributing incidences. Their locations in the two coefficients are fixed. We use $`z_1`$ as first endpoint of this family throughout.

Any two prime positions form an admissible assignment at exponent $`\beta`$ since their total exponent $`2g=t_*`$ satisfies (15). Specifying the pair of primes with their positions or specifying the two assigned divisors costs the same up to subpowers, by factorization. Thus every pair has

```math
N^{2+2g+o(1)}
```

settings with $`x,z_1`$ on every full restriction, by [Gap §1](gap.md#1-the-gap). In particular no pair can coincide on a full restriction.

Fix a pair. On some full restriction the pair together with $`x,z_1`$ specifies a third prime, and on no full restriction does it specify two more. Indeed maximize the additional specified factors as in [Pairing](pairing.md#1-assigning-divisors), now starting at height $`\beta`$. The resulting projected height $`\beta'`$ is in $`[A,1]`$ by Gap §1. It is an integer multiple of $`g`$, since it is the exponent of what remains of these six primes and subpower factors. Necessarily $`\beta'=3g`$. Thus for the additional specified exponent we have

```math
2\beta-2g-\beta'=g.
```

One of the remaining primes is specified, choosing its index on a full restriction. Conversely two additional specified primes would yield at least $`2g`$ of additional exponent, contradicting this maximality calculation, which applies from any full restriction.

By taking these restrictions successively, arrange all fifteen specifications at once. If a pair specifies a third prime, each of the other two pairs in this triple also specifies the remaining one on a further full restriction. Indeed the joint list of $`x,z_1`$ and the three primes has size at most $`N^{2+2g+o(1)}`$. For either other pair, settings supporting more than $`N^\eta`$ choices of the third prime number at most $`N^{2+2g-\eta+o(1)}`$. For fixed $`\eta>0`$ they cannot carry a full restriction. Drop them and send $`\eta`$ to zero slowly, for all triples under consideration.

Consequently the pairs of six indices partition into triangles, since every pair specifies a unique completion and the three choices in each triangle agree. This is impossible. Each index has five incident pairs and a triangle through that index uses two of them. This last contradiction settles [Theorem 2](README.md#2-modular-slopes) for $`D=0`$ and $`\pi<\mu-2`$. See [the extension](extension.md) for the full range.
