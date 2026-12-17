# A gap below five eighths for projective three-cubes

**AI-assisted preprint for independent review, 17 December 2026.** Let $`G`$ be a finite abelian group. A projective three-cube in $`A\subseteq G`$ consists of

```math
x,\ y,\ z,\ x+y,\ x+z,\ y+z,\ x+y+z\in A.
```

Repetitions are allowed. Write $`\alpha=|A|/|G|`$. All densities inside a coset or subgroup are relative to its size.

**Theorem.** Suppose $`3\nmid |G|`$ and the Sylow 2-subgroup of $`G`$ is cyclic, possibly trivial. If $`A`$ is cube-free and $`\alpha\ge 5/8-10^{-3}`$, then $`8\mid |G|`$ and

```math
\boxed{\quad A\ \subseteq\ (G\setminus 2G)\ \cup\ (4G\setminus 8G).\quad}
```

Thus the maximum density is $`5/8`$ when $`8\mid |G|`$, with a unique extremizer. Any element outside the displayed set costs a fixed positive fraction of the group. This holds in particular in every cyclic group of order prime to three.

The other finite abelian groups have a larger maximum. A noncyclic Sylow 2-subgroup gives a quotient $`(\mathbb Z/2)^2`$ whose nonzero elements are cube-free by linear dependence. Their full preimage has density $`3/4`$, best possible by the link argument below. For cyclic Sylow 2-subgroup and $`3\mid |G|`$, the maximum is $`2/3`$. The nonzero elements in a quotient of order three work by considering the four partial sums starting at zero. [Section 5](#5-the-other-two-thresholds) also gives the corresponding containment results within $`10^{-3}`$ of both these bounds.

**Background.** [Long and Wagner, Conjectures 1.12 and 5.1](https://arxiv.org/pdf/1810.01225#page=21) give the $`5/8`$ prediction and the construction for cyclic groups of order $`2^n`$ with $`n\ge3`$. [Prove2Me](https://prove2.me/theorems/c040c7bf-4d05-41b6-8b0d-77c53c1ba8f8) lists the dyadic bound for $`n\ge4`$ as proved. See also [the formal work of sometik179](https://prove2.me/theorems/335612ce-dc1b-40db-bce4-88fa27f920eb) on large links. We have not independently replayed that development. [Meng](https://doi.org/10.37236/14052) gives the cyclic $`2/3`$ bound. [Ranđelović, Theorem 1 and Proposition 2](https://arxiv.org/pdf/2611.23559#page=2) proves a uniform gap below $`2/3`$ at cyclic orders prime to three and the $`5/8`$ bound when at least two thirds of the odd residues are present. We use the repeated generators and parity tests of that paper. Our focus is the uniform containment theorem above. We make no claim of priority for the dyadic bound.

The [sharp counting theorem](counts.md) determines the exact minimum number of cubes in an interval of sizes above each attained threshold. See [the finite quotient checks](check.py).

The sums here are in a group. The [integer interval](../interval-cubes/) and [primitive symmetric](../even-cubes/) problems have different hypotheses.

**Idea.** If $`u,2u`$ belong to $`A`$, the complement and two translates cover the group. Comparing the cover with its translate makes $`3u`$ an approximate period of $`A`$. Differences of these approximate periods have links too large to be sum-free at any member of $`A`$. This puts a large difference set in the complement. Adjoining zero before taking differences prevents a loss from periodicity. The only other possible case near the bound requires a separate parity argument.

## 1. Three elementary facts

**Links.** If $`A`$ is cube-free then at each $`t\in A`$ the set $`L_t=A\cap(A-t)`$ is sum-free. Indeed $`x,y,x+y\in L_t`$ gives a cube on $`x,y,t`$. Any sum-free set is disjoint from its translate by each of its members, so has density at most $`1/2`$. Since $`|L_t|/|G|\ge2\alpha-1`$, every cube-free set has density at most $`3/4`$.

**Doubles.** Suppose the Sylow 2-subgroup is cyclic. The subgroup $`E=2G`$ has index at most two. If $`u,2u\in A`$ then there is no $`z`$ with $`z,z+u,z+2u\in A`$, by the cube on $`u,u,z`$. Averaging over $`z`$ gives $`\alpha\le2/3`$. Otherwise $`\alpha+c\le1`$ where $`c`$ is the density in $`E`$, since doubling is uniform onto $`E`$. As $`c\ge 2\alpha-1`$ this again gives $`\alpha\le2/3`$. The same bound holds inside every subgroup.

**Differences.** We use the elementary subgroup argument behind the isoperimetric proof of Kneser's theorem. For nonempty $`B\subseteq F`$ in a finite abelian group with $`B-B\ne F`$, there is a proper subgroup $`H`$ of $`F`$ such that, if $`B`$ meets $`r`$ cosets of $`H`$,

```math
(r-1)|H|\le |B|-1,\qquad
|B-B|\ge |B|+(r-1)|H|. \tag{1}
```

To see this minimize $`|V+B|-|V|=\kappa`$ over nonempty $`V`$ with $`V+B\ne F`$. A singleton gives $`\kappa\le |B|-1`$. Among minimizers take one of smallest size and translate it to contain zero. The set $`W=-(F\setminus(V+B))`$ is nonempty and $`W+B`$ avoids $`-V`$, so $`|W+B|-|W|\le\kappa`$. Thus $`W`$ also minimizes, giving $`2|V|+\kappa\le |F|`$.

For $`v\in V`$ put $`J=V\cap(V+v)`$ and $`U=V\cup(V+v)`$. The intersection contains $`v`$, so

```math
|J+B|+|U+B|\le2|V+B|,\qquad |J+B|\ge|J|+\kappa.
```

Hence $`|U+B|\le |U|+\kappa\le2|V|-1+\kappa<|F|`$. Both sets must minimize, so $`J=V`$ by minimal size. Thus $`V+v=V`$ for all $`v\in V`$, making $`V=H`$ a subgroup. Now $`\kappa=(r-1)|H|`$. Applying the minimum to $`-B`$ proves (1).

We will also use the following consequence for any nonempty sum-free set of density $`\ell`$ in $`F`$. Applying (1) to it is legitimate because its differences miss the set itself. With $`q=[F:H]`$ we get

```math
q\ell\le r,\qquad (r-1)/q\le 1-2\ell. \tag{2}
```

In particular for $`\ell>0.45`$ we have $`q=2`$ and $`r=1`$. Indeed $`q(3\ell-1)\le1`$ and $`q\ge2`$. The set must then lie in the nonzero coset, since a sum-free subset of the subgroup has density at most $`1/4`$ in $`F`$.

## 2. The even subgroup

Assume throughout §§2–4 that $`3\nmid |G|`$ and the Sylow 2-subgroup is cyclic. Tripling is an automorphism. Every subgroup and quotient also has cyclic Sylow 2-subgroup. A subgroup of index two, if present, is unique. We use residues modulo $`2^k`$ only when $`2^k\mid |G|`$, identifying $`G/2^kG`$ with $`\mathbb Z/2^k`$.

Suppose $`A`$ is cube-free and

```math
\alpha\ge 5/8-\delta,\qquad \delta=10^{-3}.
```

We show that either the conclusion holds or

```math
c\ge 7/12-2\delta. \tag{3}
```

For odd order $`c=\alpha`$, so assume $`|G|`$ is even. Let $`b`$ denote the density on the odd coset, $`d`$ the density inside $`4G`$ and $`a`$ the density on the image of the odd coset under doubling. This image is $`E\setminus4G`$ when $`4G\ne E`$, and $`E`$ otherwise. Since $`x,2x,3x`$ cannot all belong to $`A`$, averaging over odd $`x`$ yields

```math
2b+a\le2,\qquad a+d=2c,\qquad 2b+a+d=4\alpha,\qquad d\ge1/2-4\delta. \tag{4}
```

If $`b\le2/3`$ then $`c=2\alpha-b`$ gives (3). Suppose $`b>2/3`$. There is no $`u\in E`$ with $`u,2u\in A`$, by averaging $`z,z+u,z+2u`$ over odd $`z`$. Thus $`c+d\le1`$, so $`c\le1/2+4\delta`$ and $`b\ge3/4-6\delta`$.

### The narrow range up to three quarters is impossible

Consider first $`3/4-6\delta\le b\le3/4`$. Then $`c\ge1/2-2\delta`$. Put $`C=A\cap E`$ and $`f=\mathbf1_C`$ on $`E`$. For uniform $`z\in E`$ we have

```math
\Pr(f(2z)\ne 1-f(z))=1-c-d\le6\delta. \tag{5}
```

For each $`x\in C`$ there is a $`y`$ with $`y,x+y\in C`$. Otherwise $`f(z+x)=1-f(z)`$ except on a fraction $`1-2c\le4\delta`$. Applying this twice yields $`f(z+2x)=f(z)`$ except on a fraction at most $`8\delta`$, thus at most $`16\delta`$ inside $`2E`$. But applying (5) to $`z,z+x`$ gives $`f(2z+2x)=1-f(2z)`$ except on a fraction at most $`16\delta`$, a contradiction since $`2z`$ is uniform in $`2E`$.

Identify the odd coset with $`E`$ by translation and let $`B`$ be its missing set, of density $`\beta=1-b`$. Set

```math
h(x)=\mathbb E_{z\in E}\mathbf1_B(z)\mathbf1_B(z+x).
```

For each $`x\in C`$ take $`y`$ as above. For every odd $`z`$ at least one of $`z,z+x,z+y,z+x+y`$ must be missing from $`A`$, by the cube on $`x,y,z`$. The four translates of $`B`$ cover $`E`$. Group them into two pairs separated by $`x`$, each of union density $`2\beta-h(x)`$. Thus $`1\le2(2\beta-h(x))`$ and $`h(x)\le12\delta`$. By (5), for all but a fraction $`6\delta`$ of $`x`$ at least one of $`x,2x`$ is in $`C`$. Therefore, using $`h\le\beta\le0.256`$,

```math
\beta^4\le\mathbb E_{x\in E}h(x)h(2x)\le12\delta\beta+6\delta\beta^2\le0.003466.
```

For the first inequality the middle expression equals

```math
\mathbb E_{t\in E}\left(\mathbb E_{z\in E}\mathbf1_B(z)\mathbf1_B(2z+t)\right)^2
```

by expanding the square and taking $`x`$ to be the difference of the two $`z`$ variables. Use Cauchy–Schwarz. This contradicts $`\beta\ge1/4`$.

### Above three quarters

Now $`b>3/4`$. The subset $`C`$ of $`E`$ is sum-free, since any triple $`x,y,x+y`$ in it would extend to a cube by choosing an odd $`z`$ for which $`z,z+x,z+y,z+x+y\in A`$. In particular $`A\cap4G`$ is sum-free of density $`d\ge1/2-4\delta`$ inside $`4G`$. By (2) we must have $`8\mid |G|`$ and this subset lies entirely in residue four modulo eight. In residue four, $`A`$ has density at least $`1-8\delta`$.

The double of a uniform element of $`E\setminus4G`$ is uniform in residue four, so sum-freeness gives $`a\le8\delta`$. It follows from $`d\le1/2`$ and (4) that $`b\ge1-6\delta`$, so in each odd residue modulo eight $`A`$ has density at least $`1-24\delta`$.

If some $`u\in A`$ were two modulo four, choose an odd residue $`i`$ with $`2i\equiv u\bmod 8`$. Take independent uniform $`x,z`$ in residues $`i,4-i`$ and put $`y=u-x`$. The four odd terms $`x,y,z,x+y+z`$ are each uniform in their respective odd residues, and $`x+z,y+z`$ are uniform in residue four. By the union bound all six belong to $`A`$ for some choice. Since $`x+y=u`$, this is impossible. Thus the asserted containment holds.

For later use, whenever (3) holds and the order is even we also have $`b\ge7/12-2\delta`$ since $`c\le2/3`$ by §1.

## 3. Large links

Suppose (3) holds. We claim that for every $`t\in A`$,

```math
\ell=|L_t|/|G| < 3/8-7\delta. \tag{6}
```

If the order is even then $`L_t`$ meets the evens. Indeed $`2c>1`$ when comparing the even layer with its translate by even $`t`$, and $`b+c>1`$ for odd $`t`$.

Suppose (6) fails. Apply (2) to $`L_t`$. Since $`q(3\ell-1)\le1`$ we have $`q\le9`$. As $`3\nmid q`$, the possible pairs $`(q,r)`$ are

```math
(2,1),\ (4,2),\ (5,2),\ (8,3).
```

We record a simple observation. If the sum of the relative densities in two cosets of the same subgroup exceeds one, then their differences fill the difference coset. The same holds for sums by reflection. We apply it to $`L_t`$, whose differences miss $`L_t`$.

* At $`q=2`$ the single coset must be odd, since a sum-free subset of $`E`$ has density at most $`1/4`$ in $`G`$. This contradicts the even member.
* At $`q=4`$ the two relative densities add to at least $`4\ell>1`$. The differences fill coset zero and both signs of the difference of the two classes. Thus neither class can be zero, and a pair containing two modulo four would have the other class odd and covered by the differences. Again both classes must be odd.

**Index five.** Both occupied cosets have relative density at least $`5\ell-1\ge0.84`$. Their residues in $`\mathbb Z/5`$ therefore form a sum-free pair, necessarily $`\{1,-1\}`$ after scaling. Write $`p_i`$ for the relative density of $`A`$ in residue $`i`$ and $`\eta=2-p_1-p_{-1}\le1/8+35\delta`$. For $`i=\pm2`$ the forbidden $`x,2x,3x`$ give

```math
p_i\le 2(1-p_{2i})+(1-p_{3i}),
```

since doubling has fibers of size at most two and tripling is bijective. Hence $`p_2+p_{-2}\le3\eta`$. Even using only $`p_0\le3/4`$ we get $`5\alpha\le2+2\eta+3/4<5(5/8-\delta)`$, a contradiction.

**Index eight.** The three occupied cosets in $`L_t`$ have total relative deficit at most $`\eta=3-8\ell\le56\delta`$. In particular their residues form a sum-free triple in $`\mathbb Z/8`$ with an even member. This must be $`\{1,4,7\}`$ after scaling. Indeed zero is impossible and the only candidate with two even nonzero members would have to use two and six, as any other pair doubles into four. But two and six forbid every odd residue by doubling. If the only even residue is two, the odd residues avoiding that double must be three and seven, whose sum is two. The case of six follows by negation. With four the only possible odd pairs are $`\{\pm1\}`$ or $`\{\pm3\}`$.

Now the density in $`E\setminus4G`$ is at least $`2c-1\ge1/6-4\delta`$. Its doubles are uniform in residue four, where $`A`$ has density at least $`1-\eta`$. Thus there is a $`u\in A`$ two modulo four with $`2u\in A`$. For either residue $`i\in\{3,5\}`$ modulo eight, a progression of step $`u`$ can use residue $`i`$ as one endpoint and $`\{-1,1\}`$ as its other two residues. None is contained in $`A`$. Averaging the free initial point shows that $`A`$ has density at most $`\eta`$ on each of three and five. This gives $`b\le(1+\eta)/2`$, contradicting the last bound of §2. This proves (6).

## 4. Approximate periods

Let $`n=|G|`$, $`S=\{u\in A:2u\in A\}`$, $`D=S\cup\{0\}`$ and $`C=G\setminus A`$. We have

```math
|S|/n\ge\alpha+c-1\ge 5/24-3\delta. \tag{7}
```

Put $`\rho(w)=|C\setminus(C+w)|/n=\alpha-|A\cap(A-w)|/n`$. This is half the normalized symmetric difference, so it is even and subadditive. For $`u\in S`$ we have

```math
C\cup(C+u)\cup(C+2u)=G
```

by the forbidden progression of step $`u`$. The complement of $`(C+u)\cup(C+2u)`$ lies in both $`C`$ and $`C+3u`$ by comparing the cover with its translate. This complement has density at least $`2\alpha-1`$. Thus $`\rho(3u)\le 2-3\alpha`$, also true at $`u=0`$. For any $`w\in 3\cdot(D-D)`$, where the dot means dilation by three, this gives

```math
|A\cap(A-w)|/n\ge\alpha-2(2-3\alpha)\ge3/8-7\delta.
```

By (6),

```math
3\cdot(D-D)\ \cap A=\varnothing. \tag{8}
```

Every subgroup contained in $`D-D`$ misses $`A`$ since tripling permutes it. Thus $`D-D`$ is a proper subset of $`F=\langle D\rangle`$, as $`S`$ is nonempty by (7). Apply (1) with $`B=D`$ inside $`F`$. We have $`r\ge2`$ since $`D`$ contains zero and generates $`F`$. From $`|D|>(r-1)|H|\ge r|H|/2`$, some occupied coset is more than half full. Its differences contain $`H`$, whence $`H\cap D=\{0\}`$ by (8). The other $`r-1`$ cosets must contain $`S`$. Now (1) gives

```math
|D-D|\ge |D|+(r-1)|H|\ge 2|S|+1>(3/8+\delta)n.
```

This contradicts (8), since $`|C|\le(3/8+\delta)n`$. This completes the proof of containment.

Finally the displayed extremizer is cube-free. Modulo eight it consists of the odd residues and four. Two even generators would sum to zero. With exactly two odd generators their sum must be four, making the total zero. With three odd generators all three pair sums must be four. That forces the generators to coincide modulo eight, but an odd double is two or six. This proves sharpness. $`\square`$

## 5. The other two thresholds

We keep $`\delta=10^{-3}`$. The following statements complete the containment result for the other two classes of groups. In each, the displayed form with no deletions describes every extremizer.

### The two-thirds threshold

**Theorem.** Suppose $`G`$ has cyclic Sylow 2-subgroup, $`A`$ is cube-free and $`\alpha\ge2/3-\delta`$. There is a surjective homomorphism $`\chi:G\to\mathbb Z/3`$ with $`A\subseteq G\setminus\ker\chi`$.

First take $`u`$ with $`u,2u\in A`$. To see that one must exist, if none exists then $`\alpha+c\le1`$. This is impossible in odd order. In even order $`b=2\alpha-c\ge3\alpha-1\ge1-3\delta`$ in the notation of §2. By extending triples with an odd generator as in §2, $`A\cap E`$ is sum-free. On the image of the odd coset under doubling, the density is at most $`1-b\le3\delta`$, since every odd preimage of a member of $`A`$ must be missing. In $`4G`$ it is at most $`1/2`$ by sum-freeness. Hence $`c\le1/4+3\delta/2`$, contradicting $`c\ge2\alpha-1`$. This proves existence without assuming that tripling is invertible.

For uniform $`x`$, at most two of $`x,x+u,x+2u`$ lie in $`A`$, and two do so except with probability at most $`2-3\alpha\le3\delta`$. Call $`x`$ good if each of the five consecutive triples in $`x+iu`$ for $`0\le i\le6`$ has exactly two hits. All but a fraction $`15\delta`$ are good. At a good $`x`$ the pattern repeats with period three, so define $`f(x)\in\mathbb Z/3`$ by

```math
x+iu\in A\quad\Longleftrightarrow\quad f(x)+i\ne0
  \qquad(0\le i\le6).
```

Set $`f(x)=0`$ elsewhere. If $`x,y,x+y`$ are good then $`f(x+y)=f(x)+f(y)`$. Otherwise represent the nonzero difference $`f(x)+f(y)-f(x+y)`$ by $`d\in\{1,2\}`$. Choose $`i,j\in\{0,1,2\}`$ with $`f(x)+i=f(y)+j=d`$ in the quotient. Then $`f(x+y)+i+j=d`$ too. The cube on $`x+iu,y+ju,du`$ is in $`A`$ since $`d,2d`$ are nonzero modulo three and $`du\in A`$. This is a contradiction.

Here are details of the elementary repair of an approximate homomorphism. On independent uniform arguments the addition test for $`f`$ fails with probability at most $`\lambda=45\delta`$. For every fixed $`x`$ put $`D_x(y)=f(x+y)-f(y)`$. At independent uniform $`y,z`$, the two tests at $`(x+y,z)`$ and $`(y,z)`$ show $`D_x(y+z)=D_x(y)`$ with probability at least $`1-2\lambda`$. Thus the most common value $`\chi(x)`$ of $`D_x`$ has frequency at least $`1-2\lambda`$, by independence of $`y,y+z`$. For fixed $`x,v`$ choose $`y`$ at which all three terms of

```math
D_{x+v}(y)=D_x(v+y)+D_v(y)
```

take their most common values. This is possible since $`6\lambda<1`$, and proves additivity of $`\chi`$. For each good $`x`$, the value $`D_x(y)`$ is $`f(x)`$ whenever $`y,x+y`$ are both good, so with probability at least $`1-30\delta`$. Thus $`\chi(x)=f(x)`$ on every good point. It follows that $`A`$ differs from $`\{\chi\ne0\}`$ in density at most $`15\delta`$. In particular $`\chi`$ is nonzero, hence surjective.

If $`x\in A\cap\ker\chi`$, choose independent uniform $`y,z`$ with $`\chi(y)=\chi(z)=1`$. Each of the six remaining sums in the cube is uniform on a nonzero coset, so the probability that any is missing is at most $`6\cdot3\cdot15\delta<1`$. This proves the theorem.

### The three-quarters threshold

**Theorem.** In any finite abelian $`G`$, if $`A`$ is cube-free and $`\alpha\ge3/4-\delta`$, there is a surjective homomorphism $`\chi:G\to(\mathbb Z/2)^2`$ with $`A\subseteq G\setminus\ker\chi`$.

As in §4 let $`C=G\setminus A`$, with density $`\beta\in[1/4,1/4+\delta]`$, and set $`h(t)=|C\cap(C+t)|/|G|`$. For $`t\in A`$ the sum-free link has density $`1-2\beta+h(t)\le1/2`$, so $`h(t)\le2\delta`$. Since $`\mathbb E_t h(t)=\beta^2`$,

```math
\frac1{|G|}\sum_{t\in C}(\beta-h(t))\le2\delta.
```

The set $`B=\{t:\beta-h(t)<1/16\}`$ contains zero and has density at least $`\beta-32\delta>0.21`$. Subadditivity of the translation distance gives $`\beta-h(t)<1/8`$ for $`t\in B-B`$, so $`B-B\subseteq C`$.

Put $`K=\langle B\rangle`$. If $`B-B\ne K`$, apply (1) in $`K`$. We have $`r\ge2`$ since $`B`$ contains zero and generates $`K`$. Then $`|B-B|\ge |B|+(r-1)|H|\ge3|B|/2>|C|`$, impossible. Thus $`K=B-B`$ has density between $`0.21`$ and $`1/4+\delta`$, so has index four.

The quotient $`G/K`$ cannot be cyclic. Otherwise independent uniform $`x,y,z`$ in residue one give all seven sums in nonzero residues, with probability at most $`7\cdot4\delta`$ that any is missing. Thus the quotient is $`(\mathbb Z/2)^2`$ and $`K`$ misses $`A`$, as asserted. $`\square`$
