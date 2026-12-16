# Alternating groups in every sufficiently large odd degree divisible by three

**Preprint for independent review, 16 December 2026.** AI-assisted mathematics. We combine the [primitive difference theorems](README.md) with a separate polynomial argument for degrees three times a prime. This removes the fixed-prime restriction in [the earlier result](../coprime-thirds/). There is no proof-assistant verification.

## 1. Result

The normal covering number $`\gamma(G)`$ is the least number of proper subgroups whose conjugates cover $`G`$.

**Theorem.** For all sufficiently large odd $`n`$ divisible by three, the answer is as follows. In the last two rows write $`n=3m`$, with $`\gcd(m,15)=1`$, and let $`q`$ be the smallest prime divisor of $`m`$.

| Degree | $`\gamma(A_n)`$ |
| --- | --- |
| $`15\mid n`$ | $`4n/15+2`$ |
| $`9\mid n,\ 5\nmid n`$ | $`(5n+9)/18`$ |
| $`n=3m`$, $`m`$ composite | $`m-m/q+2`$ |
| $`n=3q`$, $`q`$ prime | $`q-1`$ |

The last formula also extends outside the table’s coprimality convention at $`q=5`$. It holds for every prime $`q>3`$, using a [short finite check](small.py) for $`5,7,11`$. The first two rows are [previous results](../coprime-thirds/#1-statements). In the composite row the prime $`q`$ may grow arbitrarily. All minimum covers by maximal subgroups in that row have the following form, up to conjugating members and reordering.

* Use subset stabilizers at sizes divisible by neither three nor $`q`$, one per complementary pair.
* For each $`r=3,q`$ use one block-system stabilizer, with block size $`r`$ or $`n/r`$. The choices are independent.

The upper bound and this classification for fixed $`q`$ in the composite row are also in [the previous paper](../coprime-thirds/#6-an-exact-covering-count-from-stability). Hence it suffices to treat sequences with $`q\to\infty`$ and to prove the separate prime row. Sections 6 and 7 prove that row directly, using only the common reduction of Section 2 and the stated group results.

## 2. Subset sizes

Enlarge all members of a minimum cover to maximal proper subgroups. No two of them are conjugate by minimality. A maximal intransitive member is a subset stabilizer by containment. Let $`X`$ be the symmetric set of sizes in $`\{1,\ldots,n-1\}`$ for which there is no such member, identifying complementary sizes. Let $`b`$ count the transitive members. An $`n`$-cycle requires $`b\ge1`$.

Use the Chinese remainder coordinates modulo three and modulo $`m`$. Define

```math
 \begin{aligned}
  Y&=\{u\in\mathbb Z/m:(1,u)\in X\},& s&=|Y|,\\
  T&=\{u\in\mathbb Z/m:(0,u)\notin X\},& t&=|T|.
 \end{aligned}
```

The labels present in class two are $`-Y`$. We have $`T=-T`$ and $`0\in T`$. Thus $`|X|=m-t+2s`$ and

```math
             \gamma(A_n)=m-s+(t-1)/2+b.                           \tag{1}
```

We recall [Eberhard and Mellon, Lemmas 3.1 and 3.2](https://arxiv.org/pdf/2410.06999#page=7) for $`n>36`$. A partition of $`n`$ into three positive parts from $`X`$ gives an even cycle type which must be supplied by a transitive member. For a triple with gcd one we have the following restrictions.

* If the member is imprimitive with block size $`B`$, some part $`c`$ is singled out and the other two parts $`u,v`$ obey

```math
              B\mid c,n,\qquad (n-c)/B\mid u,v .
```

Indeed one orbit on blocks would force the number of blocks to divide the gcd, and three orbits would force $`B`$ to divide the gcd. With two orbits, one accounts for the single cycle $`c`$. In particular $`(n-c)/\gcd(c,n)`$ divides both other parts.

* Among all proper primitive members only $`O(\log^2 n)`$ ordered triples with gcd one are possible. The only family requiring a count has

```math
   n=1+P+\cdots+P^{d-1},\qquad
   (A_i,A_j,(P-1)A_i A_j),\quad
   A_i=(P^i-1)/(P-1),\quad i+j=d ,
```

with $`P`$ a prime power. There are $`O(\log n)`$ exponents, each determining the base and allowing $`O(\log n)`$ splits. The remaining cases require $`n`$ itself to be a prime power.

Any three nonzero labels in $`X`$ summing to zero modulo $`n`$ give such a partition after negating all if their positive representatives sum to $`2n`$. Primitivity of the partition means that no prime dividing $`n`$ divides all three.

## 3. The hypotheses for primitive differences

Take $`m`$ composite and $`q\to\infty`$, and put $`k=m/q\ge\sqrt m`$. By the upper bound and (1),

```math
               2s-t\ge2k+2b-5\ge2k-3 .                           \tag{2}
```

In particular $`s\ge k-1`$. The exceptions $`\mathcal E`$ of the [difference theorems](README.md#1-statements) correspond to the triples

```math
                     (1,x),\quad (2,-y),\quad(0,y-x)
```

from $`X`$, for $`x,y\in Y`$, $`\gcd(x,y,m)=1`$, $`x-y\notin T`$. Their partitions have gcd one.

For a fixed positive part $`a`$, when some other part $`c`$ is singled out, $`n-c`$ must be a product of a divisor of $`n`$ and a divisor of $`a`$. This gives $`\tau(n)\tau(a)=n^{o(1)}`$ possibilities by the divisor bound. When $`a`$ itself is singled out there are at most $`\gcd(a,n)`$ choices, by counting multiples of $`(n-a)/\gcd(a,n)`$ below $`n-a`$. Fixing an input or a difference fixes one of the parts up to negation, and its gcd with $`n`$ is at most three times the gcd of the fixed label with $`m`$. This proves the local bound (1) of the difference paper. Globally, for any singled part at least one of the two input parts is not singled out. Fix that input and use the divisor count, giving

```math
                         |\mathcal E|\le s n^{o(1)}=o(s^2).
```

We also have $`s/m\le1/3+o(1)`$. Indeed consider $`x,y,z\in Y`$ with $`x+y+z=0`$ modulo $`m`$, using three class-one lifts. Only $`o(m^2)`$ pairs can be nonprimitive by the prime square sum, and the same divisor argument gives at most $`m n^{o(1)}`$ primitive pairs. Thus the sum equation on $`Y,Y,-Y`$ has solution fraction tending to zero. Apply [the truncated representation estimate (5)](../coprime-thirds/#4-sparse-solutions-and-a-near-equality-lemma) with any fixed lower bound $`r`$ on the least prime factor and then let $`r\to\infty`$. Explicitly, a density exceeding $`1/3`$ by a fixed positive amount gives positive solution density for sufficiently large fixed $`r`$ and then sufficiently small fixed truncation parameter.

By [Theorem 2](README.md#1-statements) applied with (2), there is a prime $`p\mid m`$ with

```math
             p/q\to1,\qquad |Y\mathbin{\triangle}pG|=o(k),
             \qquad t=o(k),\qquad G=\mathbb Z/m .                   \tag{3}
```

## 4. Excluding every foreign label

Set $`u=|Y\setminus pG|`$ and $`v=|pG\setminus Y|`$. By (2),

```math
                  2v+t\le 2u+3,
```

since $`|pG|\le k`$. Suppose some point outside $`pG`$ is present. Its class-one lift or the negative of that lift gives a size $`0<a<n/2`$ in $`X`$ divisible by neither three nor $`p`$. Put

```math
   g=\gcd(a,n),\qquad l=(n-a)/g>1,\qquad
   w(a)=\prod_{r\mid g,\ r\ {\rm prime}}(1-1/r).
```

Both $`g,l`$ are prime to $`3p`$. Count $`0<c<n-a`$ with $`p\mid c`$, $`c\equiv-a\bmod3`$, $`\gcd(c,g)=1`$, $`l\nmid c`$. The count before the last exclusion is $`(n-a)w(a)/(3p)+O(\tau(n))`$ by inclusion-exclusion. If $`l`$ and $`g`$ share a prime, there is no loss. Otherwise the excluded count has main term divided by $`l`$ with the same error bound. Hence we have at least $`kw(a)/5-O(\tau(n))`$ choices eventually by (3).

At most $`v+t`$ are lost because $`c`$ or $`n-a-c`$ is missing from $`X`$. The remaining triples have gcd one. Singling out $`a`$ is impossible by $`l\nmid c`$. The other cases in Section 2 cost only $`n^{o(1)}`$ choices for this fixed $`a`$. Hence with $`e=u/k=o(1)`$,

```math
                         w(a)\ll e+n^{o(1)}/k.
```

Negation does not affect the weight. Over all class-one labels $`a`$ the sum of $`w(a)^{-2}-1`$ is

```math
         m\left(\prod_{r\mid m,\ r\ {\rm prime}}
            \left(1+\frac{(1-1/r)^{-2}-1}{r}\right)-1\right)=O(k)
```

by the prime square sum. Restricting this estimate to the $`u`$ exceptional labels gives $`e\ll e^2+n^{o(1)}/k^2`$. Thus $`u\le n^{o(1)}/k=o(1)`$, forcing $`u=0`$.

Since $`s\ge k-1`$, now $`p=q`$. Indeed if $`p>q`$ then $`k-m/p=(p-q)m/(pq)\ge2`$. Thus $`X`$ is contained in the union of the multiples of three and $`q`$, with zero excluded. At most one complementary pair of nonzero sizes is missing from that union, by $`2v+t\le3`$.

## 5. The transitive members

The observation that simplifies the witnesses is parity. For a three-cycle type with all three cycle lengths odd, the two-orbit option on blocks is impossible. For any singled part $`c`$, the quotient $`(n-c)/B`$ is even since $`B\mid n`$ is odd. It cannot divide either of the remaining odd parts. Thus when the gcd of the three lengths is a prime $`r`$, an imprimitive member has block size $`r`$ or $`n/r`$.

First force block size three or $`m`$. Use the cycle lengths

```math
                          (3a,3c,3(m-a-c))
```

with $`c\in\{5,7,11\}`$, $`a\in\{13,17,19\}`$ and $`c\nmid m-a`$. We can ensure all lengths belong to $`X`$. Choose $`c`$ avoiding the one possible missing complementary pair. The three choices of $`a`$ have distinct residues modulo $`c`$, so at most one fails the divisibility test. Also $`a`$ and $`a+c`$ range over disjoint sets for fixed $`c`$, so the missing pair rules out at most one choice in total for large $`m`$. The gcd of the lengths is three. Raising a permutation of this type to the power $`3(m-a-c)`$ moves the second cycle and has bounded support. This rules out primitive members by [Babai's bound in Maróti, Theorem 3.1](https://link.springer.com/article/10.1007/s00013-023-01905-7).

A different transitive member is necessary. Use

```math
                        (jq,jq,(3k-2j)q)
```

with $`j=1`$ or $`5`$, choosing the alternative that avoids the possible missing pair. This is possible since $`1,2,5,10`$ are distinct and small compared with $`3k`$. The gcd is $`q`$ as $`q\to\infty`$ and $`k`$ has no smaller prime factors. This type cannot lie in the member just forced, by the parity observation. Hence $`b\ge2`$. The containment of $`X`$ from Section 4 and (1) now give $`\gamma(A_n)\ge m-k+2`$. Equality forces $`b=2`$, $`s=k`$ and $`t=1`$.

To classify the second transitive member, now use

```math
                           (3q,q,(3k-4)q).
```

All three lengths are in $`X`$. This type has gcd $`q`$ and is again unavailable to the first member. The power with exponent $`(3k-4)q`$ acts nontrivially on the first cycle and has support at most $`4q=O(\sqrt n)`$. If the member were primitive, [Liebeck's theorem as stated in Maróti, Theorem 3.2](https://link.springer.com/article/10.1007/s00013-023-01905-7) would therefore put it in a product action on subsets. The degree is not a proper power since $`3\parallel n`$. Thus the action is induced by permutations on the $`j`$-subsets of an $`l`$-set, $`2\le j\le l/2`$, $`l\to\infty`$. The case $`j=1`$ would contain the full alternating group.

No such induced permutation has just three cycles for large $`l`$. In fact its number of orbits on $`j`$-subsets is at least that on pairs. The linear map from real functions on $`i`$-subsets to those on $`(i+1)`$-subsets given by summing over inclusions is equivariant and injective for $`i<l/2`$. To see this, call it $`U_i`$. In the counting inner product,

```math
                   U_i^*U_i-U_{i-1}U_{i-1}^*=(l-2i)I
```

by counting common neighbors. Apply these maps to the fixed subspaces. The number of pair orbits tends to infinity, since a point cycle of length $`d`$ gives $`\lfloor d/2\rfloor`$ orbits within it, and any two distinct point cycles give at least one orbit between them.

The member is therefore imprimitive of block size $`q`$ or $`n/q`$. Maximality makes both members full block-system stabilizers. The [block-system argument in the preceding paper](../coprime-thirds/#7-forced-block-sizes-and-classification) proves uniqueness of the defining nontrivial system for each and hence maximality of each listed choice, using the cycle witnesses here to rule out proper primitive overgroups. The construction there works with either choice independently. This proves the composite row.

## 6. Three times a prime

Let $`n=3q`$ with $`q>3`$ prime. We retain the notation of Section 2, with $`m=q`$.

**An upper bound with one additional pair of sizes omitted.** Let $`a\in\{1,2\}`$ be congruent to $`q`$ modulo three. Use a block-system stabilizer with block size $`q`$, and take the intransitive stabilizers leaving exactly the sizes

```math
           X=\{3,6,\ldots,3q-3\}\cup\{q,2q,a,3q-a\}
```

uncovered. This means one stabilizer per complementary pair outside $`X`$. Formula (1) gives $`q-1`$ members.

If all cycle lengths are divisible by three or all by $`q`$, the permutation preserves a system of three blocks of size $`q`$ by splitting each cycle into three by position, or by partitioning each into blocks of size $`q`$, respectively. Assume otherwise and suppose all proper nonempty sums of cycle lengths are in $`X`$. There must be such a sum prime to $`3q`$. Indeed if no individual length is prime to $`3q`$, add a multiple of three prime to $`q`$ to a multiple of $`q`$ prime to three. There are at least three cycles since the cycle count is odd. Taking complements if necessary therefore gives a sum equal to $`a`$. This forces an actual cycle of length $`a`$, the smallest size in $`X`$.

For every other length $`c`$ we have $`c,a+c\in X`$, forcing $`c=q-a`$ or $`2q`$. For a multiple of three this follows by reduction modulo three. For $`c=a,q`$ the sum has residue $`-a`$ and is less than $`2q`$, impossible. The remaining lengths cannot all equal $`q-a`$, since $`3q-a=3(q-a)+2a`$ and $`0<2a<q-a`$ for $`q\ge7`$. For $`q=5`$ this would require $`3\mid13`$. Hence the type is $`(a,q-a,2q)`$, also covered by the chosen block system. One block carries the first two cycles and the other two blocks alternate along the last cycle. All systems of a fixed size are conjugate under $`A_n`$ by a parity correction inside a block.

**Primitive possibilities.** For the rest of this section take $`q\ge13`$. For the lower bound take any minimum cover. A primitive transitive member supplying a three-part type of gcd one must be in the geometric-series case of Section 2. We describe all possibilities.

* If $`P\equiv1\bmod3`$, then $`3\mid d`$ and $`P^2+P+1>3`$ divides $`3q`$. As it is divisible by three, it must equal $`3q`$, so $`d=3`$. Only one base is possible. The type is $`(1,P+1,P^2-1)`$ with residues $`1,2,0`$.
* If $`P\equiv-1\bmod3`$, then $`d`$ is even and $`P+1`$ divides $`3q`$. If $`d>2`$ this forces $`P=2`$ and $`3q=(2^{d/2}-1)(2^{d/2}+1)`$, impossible for $`q\ge13`$ since one factor would be three. Thus $`d=2`$, with type $`(1,1,n-2)`$ and residues $`1,1,1`$.
* The case $`3\mid P`$ cannot arise.

Remove from $`Y`$ the labels zero and one, if present. The remainder $`Z`$ has no $`x+y+z=0`$ in $`\mathbb F_q`$. Otherwise the class-one lifts give, up to simultaneous negation, three unit lengths all in the same nonzero class modulo three. A block size must divide some length, which is impossible. The only primitive possibility would use the length one and require the label one in the original class-one lifts. Cauchy–Davenport applied to $`Z+Z`$ disjoint from $`-Z`$ now gives

```math
                     s\le (q+1)/3+2\le (q+1)/2.                    \tag{4}
```

**Three costs.** Write $`e_q,e_3,e_*`$ for the three indicators that the cover includes a transitive member of block size $`q`$, of block size three, or primitive, respectively. The sum of the indicators is at most $`b`$ since full maximal block stabilizers have a unique defining nontrivial system. Let $`B`$ be $`Y`$ with zero deleted if $`e_q=1`$, and put $`l=|B|`$.

Take $`x,y\in B`$ with $`x-y\notin T`$. They are distinct, so the three labels $`(1,x),(2,-y),(0,y-x)`$ yield a partition of gcd one. A member of block size $`q`$ cannot supply it. The singled length would have to be divisible by $`q`$, which is ruled out by the deletion and distinctness.

A member of block size three would have to single out the class-zero length. The other two lengths are then positive multiples of one third of their sum, so they have ratio $`1:2`$. Consequently

```math
                          (x+2y)(2x+y)=0\quad\text{in }\mathbb F_q.
```

A primitive member can account for at most two differences over all such pairs. The unique possible type has one length in each class, with the class-zero length $`P^2-1`$, and negation gives the other sign. Enlarge $`T`$ by these possible labels if $`e_*=1`$, calling the enlarged set $`T'`$. Thus $`|T'|\le t+2e_*`$.

If $`e_3=0`$, Cauchy–Davenport and (4) give $`|T'|\ge 2l-1`$. If $`e_3=1`$, we claim $`|T'|\ge2l-3`$. This is immediate for $`l<2`$. Otherwise suppose $`|T'|\le2l-4`$, and choose a monic polynomial $`f`$ of degree $`2l-4`$ vanishing on $`T'`$. Then

```math
                       (x+2y)(2x+y) f(x-y)
```

vanishes on $`B\times B`$. But its coefficient at $`x^{l-1}y^{l-1}`$ is

```math
            (-1)^{l-2}\binom{2l-4}{l-2}\frac{l+3}{l-1}\ne0
                        \quad\text{in }\mathbb F_q,
```

by (4). This is impossible. Indeed taking the remainder in each variable modulo $`\prod_{v\in B}(X-v)`$ preserves that coefficient by total degree, yet gives the zero polynomial by interpolation on the grid.

In either case $`t\ge 2s-1-2(e_q+e_3+e_*)\ge2s-1-2b`$. Substitution in (1) proves $`\gamma(A_{3q})\ge q-1`$, completing the argument for $`q\ge13`$.

## 7. The three small primes and supplementary tests

For $`q=5,7,11`$ we use the same upper bound. For the lower bound the [finite proof](small.py) uses only the elementary two-orbit condition of Section 2 and [Jones, Theorem 1.2](https://arxiv.org/pdf/1209.5169#page=1). A proper primitive subgroup of $`A_n`$ cannot contain a three-part type $`(a,b,c)`$ with $`1<a\le n-3`$ and $`\gcd(a,bc)=1`$. Indeed raising to the power $`bc`$ isolates an $`a`$-cycle with at least three fixed points.

Try every nonempty collection of the three possibilities for transitive members from Section 6. Charge one member for each possibility, even if there are several primitive members. If the cost is $`j`$, try every choice of exactly $`q-2-j`$ intransitive sizes from $`1`$ through $`\lfloor n/2\rfloor`$, padding if necessary. Ignore triples with nontrivial gcd. Also ignore any triple allowed by the two-orbit test for a chosen block size, or not excluded by Jones if the primitive option is present. For each choice the program finds a remaining triple for which none of the three complementary pairs of sizes was chosen. This rules out a cover of size at most $`q-2`$. The three runs try 85, 1,035 and 80,938 choices, respectively.

A separate [supplementary search](check.py) tests the proof at primes $`13\le q\le47`$. It enumerates cycle partitions that escape the proposed intransitive members and tests for an invariant three-block system. For the lower bound it checks the three-part constraints by branching on omitted sizes, using the unrestricted geometric-series list from Section 2 in place of Jones. It also expands the polynomial coefficient directly. All ten primes passed. This second search is optional.

Run in this directory with Python 3.10 or later.

```sh
python3 -IB small.py
python3 -IB check.py 47
```

## Credit

OpenAI Codex and collaborating AI agents generated this work under human direction. We use the normal covering method and transitive-subgroup restrictions of [Eberhard and Mellon](https://doi.org/10.1112/blms.70154), the standard two-prime construction from [Bubboloni, Praeger and Spiga](https://arxiv.org/pdf/1310.2911#page=8), and the polynomial method for restricted sums. We welcome independent review.
