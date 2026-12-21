# Normal covering numbers of alternating groups of prime degree

**AI-assisted preprint for independent review, 16 December 2026.** The formula uses the classification of primitive groups with a full cycle and the tables of elements with few cycles. There is no numerical cutoff or computer search in the proof of Theorem 1. We also [classify the omitted sizes in minimum covers for large primes](minimum.md).

## 1. The formula

Write $`\gamma(G)`$ for the least number of proper subgroups whose conjugates cover $`G`$.

**Theorem 1.** For every prime $`p\ge5`$,

```math
\gamma(A_p)=
  \left\lfloor\frac{p+1}{3}\right\rfloor
  -\mathbf 1_{\{p=17\}}.
```

[Eberhard and Mellon, Proposition 4.3](https://arxiv.org/pdf/2410.06999#page=9) prove the formula for primes above 36 outside the projective degrees $`(q^d-1)/(q-1)`$. We use the known upper bounds and their connection between three-part partitions and additive triples. The key observation is that one transitive member of a normal cover accounts for at most two representations of any fixed omitted size as a difference of omitted sizes, apart from a few small degrees. Three translates of the omitted set then give the lower bound. There is no need to bound the number of projective representations of a prime.

## 2. One transitive subgroup at a time

For a positive part $`a<p`$, write $`[a]=\{a,p-a\}`$. A cycle type with three parts is an unordered partition of $`p`$ into three positive lengths, counting fixed points as cycles.

**Lemma.** Let $`p\ge13`$ be prime, $`p\ne17`$. In any one proper transitive subgroup of $`A_p`$, two distinct three-part cycle types cannot contain parts from the same pair $`[a]`$.

**Proof.** A transitive group of prime degree is primitive. Its order is divisible by $`p`$, so it contains a full cycle. Apply [Jones, Theorem 1.2(1)](https://arxiv.org/pdf/1209.5169#page=1). We give the possibilities up to permutation isomorphism.

* In $`\operatorname{AGL}_1(p)`$ a nontranslation has one fixed point and other cycles of equal length. The only possible type here is $`(1,(p-1)/2,(p-1)/2)`$.
* For $`M_{23}`$ in degree 23 the possibilities are $`(1,11,11)`$, $`(2,7,14)`$ and $`(3,5,15)`$ by [Guest, Morris, Praeger and Spiga, Table 4](https://arxiv.org/pdf/1307.6881#page=6). Their pairs are disjoint.
* The remaining possibility is a subgroup of $`\operatorname{P\Gamma L}_d(q)`$ in its projective action, where $`p=1+q+\cdots+q^{d-1}`$ and $`q`$ is a prime power. Here $`d`$ must be prime by factorization. Fix this representation of the subgroup.

Put $`R_j=1+q+\cdots+q^{j-1}`$. By [Guest, Morris, Praeger and Spiga, Theorem 4.3](https://arxiv.org/pdf/1307.6881#page=9) and [Table 2](https://arxiv.org/pdf/1307.6881#page=5) with the product exponent equal to one, the only possible three-part types in our range come from line 7,

```math
(R_i,R_{d-i},p-R_i-R_{d-i}),
  \qquad 1\le i\le d/2. \tag{1}
```

Indeed the equal thirds need degree divisible by three. Among the special lines 9–23, a three-part type in a prime degree at least 13 occurs only at 17. We may ignore further restrictions in line 7.

There is a single split when $`d=2`$. Otherwise put $`j=d-i>i`$. Up to signs the three lengths are represented by

```math
R_i,\quad R_j,\quad R_i+R_j.
```

The first two are at most $`R_{d-1}=(p-1)/q<p/2`$, and over all splits each index occurs once. The sum lies strictly between $`R_j`$ and $`R_{j+1}`$ since $`R_i<q^j`$. Thus these sums are distinct and miss all the single lengths. For $`i\ge2`$ they are below $`R_{d-1}`$. For $`i=1`$ the sum $`1+(p-1)/q`$ is still below $`p/2`$ if $`q\ge3`$. If $`q=2`$ its negative is $`R_{d-1}`$, a repetition within that same split. This proves the lemma. $`\square`$

## 3. Three translates

Enlarge a minimum normal cover to maximal subgroups. The intransitive members are stabilizers of nonempty proper subsets. Each has two complementary orbit sizes, and all stabilizers for the same size are conjugate under $`A_p`$ by a parity adjustment within a part. Let $`X=-X\subseteq\mathbf F_p^\times`$ consist of the omitted sizes. If $`b`$ members are transitive, then

```math
\gamma(A_p)=(p-1-|X|)/2+b,\qquad b\ge1, \tag{2}
```

since the full cycles are even.

For $`t\in X`$, put $`r(t)=|X\cap(X+t)|`$. A representation $`t=y-z`$ with $`y,z\in X`$ gives the zero-sum triple $`(t,z,-y)`$. Using positive representatives and negating all three if needed gives a partition of $`p`$. Its permutations are even and no proper union of their cycles has a covered size, by symmetry of $`X`$. Thus some transitive member must contain an element of this type.

At each fixed $`t`$, a given unordered type accounts for at most two representations. It cannot contain both $`t`$ and $`p-t`$, so the sign used in obtaining the partition is determined. The other two parts have at most two orders. By the lemma,

```math
r(t)\le2b \quad(t\in X). \tag{3}
```

If there is a triple $`u+v+w=0`$ in $`X`$, use the three sets

```math
X,\quad X+u,\quad X-v.
```

Their pairwise intersections have sizes $`r(u),r(v),r(w)`$. By inclusion-exclusion,

```math
3|X|\le p+r(u)+r(v)+r(w)\le p+6b. \tag{4}
```

If there is no such triple, $`X+X`$ misses $`X`$ and Cauchy–Davenport gives $`3|X|\le p+1`$ for nonempty $`X`$. Thus (4) always holds. Substitution in (2) cancels the transitive count, giving

```math
\gamma(A_p)\ge p/3-1/2.
```

Rounding up yields the claimed lower bound for both prime residues modulo three.

The upper bound $`\lfloor(p+1)/3\rfloor`$ is [Eberhard and Mellon, Propositions 2.1 and 2.3](https://arxiv.org/pdf/2410.06999#page=4). Here is the construction. Use one transitive member $`\operatorname{AGL}_1(p)\cap A_p`$. It covers all full cycles up to conjugacy by Sylow's theorem. For $`p=3k+2`$ take all sizes $`1,\ldots,k`$, since any permutation with at least three cycles has a cycle of length at most $`k`$. For $`p=3k+1`$ omit the symmetric set of sizes $`X`$ defined by

```math
(k+1)X=[k,2k+1]\pmod p.
```

Take one stabilizer per complementary pair outside $`X`$, hence $`k-1`$ stabilizers. If no proper union of cycles has a covered size, the successive partial sums of cycle lengths, starting at zero and stopping before the last sum, after multiplication by $`k+1`$ have pairwise circular distance at least $`k`$. There are at most three. With three cycles the normalized parts, after a possible simultaneous negation, must be $`(k,k,k+1)`$, since they sum to $`p`$ and are at least $`k`$. This corresponds to $`(1,(p-1)/2,(p-1)/2)`$ before normalization, as $`(k+1)(p-1)/2\equiv k\bmod p`$. Multiplication by a generator of the squares in the field realizes that type. Its entire type is covered under $`A_p`$-conjugacy, since equal cycles give an odd permutation in the centralizer. The sign condition excludes two cycles. This proves the upper bound.

## 4. The four remaining degrees

At five and seven the upper bound is two. A single proper subgroup cannot suffice in any finite group, since the number of its conjugates is at most its index and all contain the identity.

At eleven the possible three-part types in proper transitive subgroups are contained in

```math
(1,5,5),\quad (2,3,6),\quad (1,2,8).
```

This follows from Jones's list and [Tables 4–5](https://arxiv.org/pdf/1307.6881#page=6) for $`M_{11}`$ and $`\operatorname{PSL}_2(11)`$. The affine type is included and there is no projective representation of eleven as $`R_d`$. If the cover had at most three members, $`X`$ would contain at least three pairs $`[a]`$ by (2). On pairs, doubling has cycle

```math
1,2,4,3,5,1.
```

Adjacent selected pairs force a repeated-part partition, so only the edge from five to one is allowed. Selecting at least three vertices then forces $`1,4,5`$, which would require the unavailable partition $`(1,4,6)`$. Thus the minimum is four.

At seventeen the possibilities are contained in

```math
(1,1,15),\quad (1,8,8),\quad (2,3,12),\quad (2,5,10)
```

by the affine case and [Table 2, lines 7 and 13](https://arxiv.org/pdf/1307.6881#page=5) at $`d=2,q=16`$. These are the only projective parameters since $`q`$ must divide 16 and $`1+q+\cdots+q^{d-2}=16/q`$ is odd. Doubling on pairs has cycles

```math
1,2,4,8,1\qquad\text{and}\qquad 3,6,5,7,3.
```

Only the edges from one to two and from eight to one can have both endpoints selected. Four cover members would require at least five selected pairs by (2). This forces $`1,2,8`$ and either $`3,5`$ or $`6,7`$. The first choice requires $`(1,2,14)`$, the second $`(1,6,10)`$, both impossible.

To attain five take subset stabilizers for $`3,4,6,7`$ and

```math
\operatorname{P\Gamma L}_2(16)\cap A_{17}
```

on the projective line. This group is proper by its order and contains a full cycle, since $`\operatorname{PGL}_2(16)`$ is transitive and a 17-cycle is even. The omitted sizes are $`\pm1,\pm2,\pm5,\pm8`$. Multiplication by five sends them to $`[5,12]`$. As in Section 3 there can be at most three cycles if no proper union has a covered size. For three cycles the only partitions with all parts omitted are $`(1,1,15)`$ and $`(1,8,8)`$.

Multiplication by a generator of $`\mathbf F_{16}^\times`$ gives the former. For the latter choose $`a`$ of absolute trace one and use $`z\mapsto z^2+a`$. Such an $`a`$ exists since the trace polynomial $`z+z^2+z^4+z^8`$ is nonzero of degree eight and takes values in $`\mathbf F_2`$. The fourth power of the map is translation by one, so each finite point has orbit length eight, while infinity is fixed. Both permutations are even and each centralizer contains an odd permutation. Thus all permutations of both types are covered. This proves Theorem 1.

## 5. Scope and credit

[Minimum covers](minimum.md) gives a further classification for all sufficiently large primes. An optional [integer check](check.py) tests the combinatorics of the small cases, the disjointness argument for projective parameters, and the examples in the classification. Run `python3 -IB check.py` from this directory. It checks 5,867 projective parameter pairs for the disjointness in (1), 970 normalized patterns for the elementary size and partition conditions, and explicit permutations at degree 17. The proofs do not rely on this computation.

OpenAI Codex and collaborating AI agents developed this work under human direction. The omitted-size framework and the improved upper bound for primes congruent to one modulo three are from [Eberhard and Mellon](https://doi.org/10.1112/blms.70154). The other upper bound is due to Bubboloni and Praeger, Theorem A of their 2011 paper, as credited in [Proposition 2.1](https://arxiv.org/pdf/2410.06999#page=4). The group classification inputs are [Jones](https://arxiv.org/abs/1209.5169) and [Guest, Morris, Praeger and Spiga](https://arxiv.org/abs/1307.6881). We make no priority claim about the small values.
