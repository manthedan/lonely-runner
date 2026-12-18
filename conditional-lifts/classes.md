# Column classes and a first reduction

[Main results and proof index](README.md)

We prove the [lifting theorem](README.md#1-rational-lifts) with $`\beta=2.698`$ and $`\lambda=1.302`$. Follow the [original notation](../modular-lifts/descent.md#1-statement-and-strategy). For the two unit lists let $`u,v`$ be the size exponents with $`u\ge v`$ after exchanging and inverting if necessary. Let $`B`$ be the sum of the numerator and denominator height bounds in exponents, $`E\le B`$ their actual sum in dense dyadic bands, $`\mu=[M]`$ and $`r=\min(B,u+v)/2`$.

When $`r=0`$ or $`\mu=+\infty`$ use [direct comparison](../modular-lifts/descent.md#4-comparing-two-columns), since $`2E-u-\mu<0`$. Otherwise rescale the size parameter to $`N^r`$, reusing all letters for the new exponents. Then

```math
r=1,\qquad B=2+e,\quad e\ge0,\qquad
u=1+t,\quad t\ge0,\qquad v\ge1-t,\qquad
\nu=\mu-2e\ge2.698.
```

If $`\nu\ge2.7042`$ the [five-prime lifting theorem](../three-omissions/modular.md) already applies. Thus assume $`\nu<2.7042`$. We have $`B<\mu`$ and $`\mu>4E/3`$.

## 1. Records and the next graph

First use the full graph. At a later step we will also use the graph restricted to one class of columns of size exponent $`v-h`$, with

```math
0\le h\le0.0325,\qquad t<0.022
```

in that step. Each graph in use has a dense edge set in the given sizes. Take $`h=0`$ on the full graph. Write $`a`$ for the current row exponent and $`b`$ for the column exponent. Thus $`\{a,b\}=\{u,v-h\}`$. We will exchange the lists only when $`t<0.022`$, so always $`a\ge0.944`$. Then

```math
L=2E-a-\mu\le4-a-\nu,\qquad 2(E-a)\le2.112+2e<\mu.
```

At $`L<0`$ direct comparison suffices.

At $`L\ge0`$ seek [projective records](../modular-lifts/descent.md#2-projective-records) with total auxiliary modulus exponent greater than $`L`$ and storage $`S<b`$. Use all original row positions as labels. On $`m`$ row positions and one common column, a full count means $`N^{ma+b-o(1)}`$ such incidences. On a full count we want to record at most $`N^{S+o(1)}`$ possibilities, determined by the labels except one missing row and by the column. Given all row labels and the record, the normalized slope of the missing row relative to a fixed reference should be determined modulo the auxiliary product up to boundedly many possibilities. We use only columns where the slopes in question are units at those primes. As in the cited proof this gives (3) and (4) there. Group by all row labels except the missing one and by the record, keeping the most frequent normalized residue per missing label in each group.

The [rich groups and column reduction](../modular-lifts/descent.md#3-rich-groups) give a smaller graph from whose dense lift we obtain a dense lift on the current graph. The height sum drops by $`\tau\ge b-S`$ and the exponent of the column side falls by at most $`\tau`$, keeping the other exponent fixed. The uniqueness estimates there use $`2(E-a)<\mu`$ and $`B<\mu`$ as checked above.

Use $`B'=B-\tau`$ as the new height bound, permitting slack when $`E<B`$. In the current normalization the resulting half minimum satisfies $`1-h/2-\tau/2\le r'\le1`$. We use two continuations.

* On the full graph any $`\tau\ge0.001`$ suffices for a bounded descent. Indeed $`2B'-1.302r'\le2B-1.302-1.349\tau`$. In original units the gain is at least $`0.001349r`$, so for positive $`r'`$ the normalized margin $`(\mu-2B+1.302r)/r`$ increases by at least $`0.001349`$ per step. Reorder and normalize anew. After at most five such reductions $`\nu`$ exceeds $`2.7042`$. If the half minimum becomes zero use direct comparison. At any final use of the five-prime result the separation from its threshold is fixed also in original units. If the half minimum remains at least one tenth of its initial value this follows from $`2.7042>\widehat b`$, the five-prime exponent. Otherwise the first gain already exceeds $`(2.7042-2.698)`$ times the current half minimum.
* Even with column loss $`h`$, a drop $`\tau\ge0.022`$ suffices for the five-prime theorem at once, since

```math
\mu-(2B'-1.2958r')
  \ge -0.0062-1.2958h/2+(2-1.2958/2)\tau>0.0024. \tag{1}
```

This proves a dense lift on that class. No further repetition of the class restriction is needed.

All descents thus involve boundedly many steps with fixed margins. The lifts have polynomial height uniformly for fixed input bounds.

## 2. Combining lifts

Suppose $`t<0.022`$. Keep the larger list as rows. Suppose there are disjoint column classes, each of size $`N^{v-h+o(1)}`$, numbering $`N^{h+o(1)}`$ for some $`0\le h\le0.0325`$. Assume that within each class there is a dense graph on which the prescribed ratios admit an exact lift as in the theorem, with uniform subpower losses. The lifts may use a different scale on each class. We claim a dense lift on the original graph.

Write $`b=v-h`$. In each class count ordered choices $`y,y',z`$ of two rows with a common column on these edges. There are $`N^{2u+b-o(1)}`$ by the power mean. Retain that many with the pair $`y,y'`$ having $`N^{b-o(1)}`$ common columns in the class, by trivial counting. For each such pair

```math
\sigma=\frac{R(y,z)}{R(y',z)}\equiv y'/y\pmod M
```

is constant as a rational number on these columns by the exact lift.

Its reduced height is at most $`N^{E-b+o(1)}`$. Indeed write the two fractions $`p/q,p'/q'`$ and put $`g=\gcd(p,p'),\ f=\gcd(q,q')`$. Then $`\sigma`$ reduces up to sign to

```math
\frac{(p/g)(q'/f)}{(p'/g)(q/f)}.
```

The four factors are determined up to subpower choices by divisibility. Once $`g,f`$ are supplied the fractions determine $`z`$ since the column labels are distinct modulo $`M`$. Thus with $`N^{b-o(1)}`$ choices of $`z`$, some $`gf\ge N^{b-o(1)}`$, by counting integer pairs of bounded product. This gives the height bound.

Since $`b\ge0.944`$ we have $`2(E-b)<\mu`$. Cross multiplication now shows that $`\sigma`$ is unique for the pair across **all** these classes. In total there are $`N^{2u+v-o(1)}`$ retained triples by disjointness. Fix the first row $`y_0`$ leaving $`N^{u+v-o(1)}`$ triples. With scale $`y_0`$, take $`Z_z=R(y_0,z)`$ and $`Y_{y'}=\sigma`$ for the corresponding pair $`y_0,y'`$. These are rational units of polynomial height with the required residues and they give the required identities on the surviving edges.

When applying this argument, it suffices to prove a dense lift for every sequence of selected classes with the common exponents. Indeed all parameters have fixed bounds, so with a common polynomial bound the worst loss among the classes tends to zero in exponents. Otherwise a sequence of worst classes on a subsequence would contradict that conclusion.
