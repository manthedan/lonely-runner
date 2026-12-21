# Minimum covers at large prime degrees

This is a supplement to the [prime-degree formula](README.md). We describe all possible omitted sizes and which cycle types the transitive members must supply. Here covers use one representative per conjugacy class of subgroups, with every intransitive member a full subset stabilizer. This includes minimum covers by maximal subgroups. No effective lower cutoff for the classification is claimed.

## 1. List of patterns

Use the notation of the main proof. Let $`X\subseteq\mathbf F_p^\times`$ be the symmetric set of omitted sizes. Choose a multiplier $`s\in\mathbf F_p^\times`$ and write $`Y=sX`$. For a residue $`u\ne0`$ in the normalized coordinates let $`t`$ be the smaller positive representative of $`\pm s^{-1}u`$. The **requirement at $`u`$** means that a transitive member contains the cycle type

```math
(t,t,p-2t).
```

**Theorem 2.** For all sufficiently large primes $`p`$, a minimum cover has the following description for some $`s`$. Take one stabilizer for each complementary pair outside $`X`$. Take the indicated number $`b`$ of proper transitive members of $`A_p`$ and impose all the listed requirements. Conversely every such choice gives a minimum cover.

If $`p=3k+1`$, use $`Y=[k,2k+1]`$, $`b=1`$, with the requirement at $`k`$.

If $`p=3k+2`$, start with $`Y=[m,p-m]`$ and delete both $`m+j`$ and $`p-m-j`$ at every listed offset $`j`$.

| $`m`$ | Deleted offsets | $`b`$ | Requirements |
| --- | --- | ---: | --- |
| $`k+1`$ | none | 1 | none |
| $`k`$ | $`1`$ | 1 | $`k`$ |
| $`k`$ | $`2`$ | 1 | $`k+1`$ |
| $`k`$ | none | 2 | $`k`$ and $`k+1`$ |
| $`k-1`$ | $`1,2`$ | 1 | $`k-1`$ |
| $`k-1`$ | $`1,3`$ | 1 | $`k-1`$ |

A requirement can be supplied only at $`t=(p-1)/2`$, or at $`t=1`$ when $`p-1`$ is a power of two. These alternatives are attained by the even affine group and the even part of $`\operatorname{PGL}_2(p-1)`$ respectively, the latter by multiplication by a generator of the multiplicative group of the field. In particular the two-member row for transitive subgroups is possible exactly for $`p-1`$ a power of two. In that case take $`s=k`$, so $`s(p-1)/2\equiv k+1`$. Every one-requirement row can use the affine type after choosing $`s`$.

To verify these restrictions on repeated parts, inspect the [main lemma](README.md#2-one-transitive-subgroup-at-a-time). In a projective type $`(R_i,R_j,(q-1)R_iR_j)`$ with $`i\le j`$ and $`i+j`$ prime, the first two agree only at $`i=j=1`$, giving the type $`(1,1,p-2)`$. The third equals the second only for $`q=2,i=1`$, yielding the affine type. Equality of the first and third forces $`q=2,j=1`$, which would give $`p=3`$. Each transitive member therefore supplies at most one repeated-part type at these degrees.

## 2. Localization

By the main proof, for $`p=3k+1`$ and $`p=3k+2`$ respectively,

```math
|X|=k+2b,\qquad |X|=k-1+2b. \tag{1}
```

There are only $`O((\log p)^2)`$ possible three-part types in all proper transitive subgroups combined. Indeed each projective dimension is bounded by $`1+\log_2 p`$, determines at most one field size, and has at most that many splits. Each type gives at most twelve ordered zero-sum triples in $`X`$, allowing both signs and permutations. Thus $`X`$ has a symmetric sum-free subset $`B`$ of size $`n\ge p/3-O((\log p)^2)`$ by deleting all entries of those triples and their negatives. By Cauchy–Davenport $`n\le(p+1)/3`$.

Apply [Deshouillers and Lev, Theorem 1](https://arxiv.org/pdf/0705.4536#page=2) to $`B`$, since $`n>0.318p`$ for large $`p`$. There is $`s`$ with

```math
sB\subseteq[n,p-n].
```

This interval has $`p-3n+1=O((\log p)^2)`$ vacancies. Let $`m`$ be the minimum positive representative in $`Y=sX`$. If $`m<n`$, the interval alone has $`p-2n+1-m`$ ordered differences equal to $`m`$ before vacancies. At most twice the number of vacancies are lost. Since all zero-sum triples in $`Y`$ number $`O((\log p)^2)`$, we get

```math
m=p/3+O((\log p)^2).
```

The upper estimate follows from symmetry and (1). In particular $`Y\subseteq[m,p-m]`$.

Put $`D=p-3m`$. When $`D\ge0`$, the partners $`y,z\in Y`$ of $`m`$ with $`m+y+z=p`$ are sought in $`[m,m+D]`$, strictly below $`p/2`$ for large $`p`$. By symmetry, at most $`(p-2m+1-|Y|)/2`$ elements of this short interval are missing. We obtain at least

```math
D+1-(p-2m+1-|Y|)=|Y|-m
```

ordered pairs. The bound (3) of the [main proof](README.md#3-three-translates) applies to the original size $`s^{-1}m`$, so there are at most $`2b`$ such pairs. Hence

```math
m\ge |Y|-2b. \tag{2}
```

This also holds if $`D<0`$ by (1).

For $`p=3k+1`$, (2) gives $`m\ge k`$. The capacity $`p-2m+1\ge k+2b`$ then forces $`m=k,b=1`$ and no vacancies. The sole partition up to sign in normalized coordinates is $`(k,k,k+1)`$.

For $`p=3k+2`$, we get $`k-1\le m\le k+1`$. At $`m=k+1`$ the interval is full and $`b=1`$. At $`m=k`$ there are $`2-b`$ vacancies below $`p/2`$. The two possible partitions are $`(k,k,k+2)`$ and $`(k,k+1,k+1)`$. If $`b=1`$ exactly one must be destroyed by the single vacancy, since a single group supplies at most one repeated type. If $`b=2`$, both requirements remain. These give the first four rows.

## 3. The last two rows

Let $`p=3k+2`$ and $`m=k-1`$. Now $`D=5`$. A partition containing $`m`$ with three distinct normalized parts must have offsets from $`m`$ equal to $`(0,1,4)`$ or $`(0,2,3)`$. We exclude both even if the prime has several projective representations.

Such a partition must have arisen, after a possible simultaneous sign change, from

```math
u=R_i,\quad v=R_{d-i},\quad w=p-u-v,\qquad
p=u+Qv,\quad Q=q^i,
```

where $`i<d-i`$. Write $`a,b',c'`$ for three times the normalized parts minus $`p`$, in the order corresponding to $`u,v,w`$. As unordered lists these are

```math
(-5,-2,7)\quad\text{or}\quad(-5,1,4).
```

Since the same signed multiplier was used for all parts, $`av-b'u\equiv0\bmod p`$. If $`Q\ge15`$, its absolute value is at most $`7(u+v)<14p/Q<p`$, so $`av=b'u`$. But $`u,v`$ are coprime, since $`u+Qv=p`$ is prime, and $`Q=q^i\le q^{d-i-1}\le v`$, so $`p\le v+v^2`$. As a result $`v`$ tends to infinity, contradicting $`v\mid b'`$ and $`0<|b'|\le7`$.

For $`Q\le14`$, the congruence $`a+Qb'\equiv0\bmod p`$ is an integer equality for large $`p`$. The only possible integer ratio $`Q\ge2`$ in the two lists is five. This forces $`q=5,i=1`$, which gives $`p=1+5+\cdots+5^{d-1}\equiv1\bmod3`$ for odd prime $`d`$. That contradicts $`p=3k+2`$.

Thus the only partition still possible through $`m`$ is the one with offsets $`(0,0,5)`$. The lower bound $`|Y|-m=2b`$ from Section 2 forces $`b=1`$ and this partition must occur. Of the two vacancies on the lower half, one must break $`(0,1,4)`$ and the other $`(0,2,3)`$. If offset one survives, at least one of $`(1,1,3)`$ and $`(1,2,2)`$ survives too. Its repeated type differs from $`(0,0,5)`$, impossible. Thus the two deleted offsets are $`1,2`$ or $`1,3`$, as claimed.

## 4. Sufficiency

For each listed pattern, direct summation of offsets to $`D`$ gives precisely the stated requirements, up to simultaneous negation. Indeed when $`D=5`$ the only offsets remaining in any partition are $`(0,0,5)`$. If no proper union of cycles has a covered size, normalized partial sums have pairwise circular distance at least $`m`$. Since $`4m>p`$ for large $`p`$, at most three cycles are possible. Sign excludes two cycles, repeated cycle lengths allow the parity adjustment for conjugacy, and by Sylow's theorem every transitive member covers all full cycles up to conjugacy. Counting with (1) and the formula in Theorem 1 proves minimality.
