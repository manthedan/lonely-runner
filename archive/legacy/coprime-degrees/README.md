# Normal covers of alternating groups of degree coprime to forty-two

**AI-assisted computational preprint for independent review, 16 December 2026.** The number $`\gamma(A_n)`$ is the least number of proper subgroups of the alternating group whose conjugates cover the group. We use an inverse theorem for coprime sums, then count three-cycle partitions in a shrinking neighbourhood of the endpoints of a sum-free interval. In the last case we control the cost of imprimitive exceptions using an exact divisor identity or a sixth moment of a divisor sum.

## 1. Statements

Write $`p(n)`$ for the smallest prime factor and $`\ell`$ for the smallest prime factor congruent to two modulo three, when there is one. For orders coprime to six use the usual two types. In type I such a prime exists. In type III every prime factor is one modulo three. Set

```math
B=
\begin{cases}
  (1+1/\ell)n/3 & \text{type I},\\
  (n-1)/3 & \text{type III}.
\end{cases}
```

**Theorem 1.** For all sufficiently large type I degrees $`n`$ coprime to 42,

```math
\gamma(A_n)=\frac{n+1-B}{2}=\frac{(2\ell-1)n}{6\ell}+\frac12.
```

There is a single threshold for all $`\ell`$, including $`\ell`$ growing with $`n`$.

**Theorem 2.** For all sufficiently large type III degrees $`n`$ coprime to 42,

```math
\gamma(A_n)=(n-1)/3.
```

For every composite type III degree, the right side is an upper bound. The lower bound allows arbitrarily many prime factors, all with arbitrary multiplicities.

Together the two theorems give a formula for every sufficiently large degree coprime to 42. For example the first gives $`(19n+29)/58`$ when $`29`$ is the least prime factor two modulo three. The second gives $`(n-1)/3`$ on the powers of 13. For type III, Section 7 handles the case $`p(n)\to\infty`$ and the [bounded boundary argument](type-iii.md) completes the proof when a prime factor stays fixed. Run `python3 -IB check.py` in this directory to check its arithmetic and the numerical margins below.

The argument is asymptotic and gives no numerical threshold. It uses the [prime-degree result](../prime-normal-coverings/), [stability for coprime sums](../coprime-42/stability.md), and [Eberhard and Mellon, Lemmas 3.1 and 3.2](https://arxiv.org/pdf/2410.06999#page=7). Its finite inputs include exact computations in the stability proof. The deductions here are written proofs.

## 2. Upper bounds

By the prime-degree result we may assume $`n`$ is composite. An intransitive subgroup stabilizing a set of size $`x`$ also stabilizes its complement, and all full stabilizers of subsets of a given size are conjugate in $`A_n`$. Write $`[x]=\{x,n-x\}`$. Use one stabilizer for each such pair outside a symmetric set $`X`$ of omitted sizes, and one transitive subgroup. In each construction the latter is the stabilizer of a system of equal blocks, intersected with $`A_n`$. It covers all full cycles up to conjugacy. More generally a cycle type preserving such a system is covered in full, since an odd permutation preserving the system can adjust the parity of a conjugator.

Given a permutation avoiding the selected subset stabilizers, take the partial sums of its cycle lengths, starting with zero and omitting the final sum. Every difference of distinct partial sums lies modulo $`n`$ in $`X`$. Also the permutation has an odd number of cycles.

In type I set $`X`$ equal to the lift of the open middle third modulo $`\ell`$. It has size $`B`$. Since any two partial sums would be separated by more than $`\ell/3`$ in that quotient, there are at most two cycles, hence just one. Use any proper nontrivial block size dividing $`n`$.

In type III write $`n=3k+1`$ and let $`p=p(n)`$. Give $`x`$ the label $`3^{-1}x\bmod n`$ between zero and $`n-1`$. Use as $`X`$ the preimage of $`[k+1,2k]`$ together with the two actual sizes $`p,n-p`$, whose labels are $`(2n+p)/3,(n-p)/3`$. Take block size $`p`$. The labels of partial sums are separated by at least $`(n-p)/3>n/4`$, since $`n\ge p^2`$ and $`p\ge7`$. Thus only three cycles need checking.

The three labels sum to $`n`$ after simultaneous negation if necessary. Write them as $`(n-s_i)/3`$. Then $`\sum_i s_i=0`$, and the only possible positive $`s_i`$ is $`p`$. If exactly one is positive, the actual cycle lengths are

```math
n-p,\quad a,\quad p-a,\qquad 1\le a<p.
```

Indeed the signed sizes are $`-s_i\bmod n`$ and their positive representatives already sum to $`n`$. With two positive deviations the partition is $`(p,p,n-2p)`$, by reversing the signs. In the first case use a block for the two small cycles. In the second all cycle lengths are multiples of $`p`$. A cycle of length $`jp`$ can be split into $`j`$ blocks of size $`p`$ permuted cyclically. Thus both types are covered. There are $`B+2`$ omitted sizes, proving the second upper bound.

## 3. A hypothetical smaller cover

Work along a sequence of failures, taking a subsequence to fix the type. For type I we may take $`\ell\to\infty`$ by the [fixed-prime application](../coprime-42/stability.md#4-alternating-groups-at-each-fixed-comparison-prime). In type III we can take $`p(n)`$ fixed or tending to infinity. Thus in either type all prime factors are eventually at least 13 and every fixed prime two modulo three eventually fails to divide $`n`$.

Enlarge a minimum cover to maximal subgroups and use $`X=-X`$ for the omitted sizes in $`\{1,\ldots,n-1\}`$. Let $`b\ge1`$ be the number of transitive members, including $`b_0`$ primitive ones. Fix one preserved nontrivial block system for each imprimitive member throughout the proof. Put $`\iota=0`$ in type I and $`\iota=1`$ in type III. A strict improvement on the constructions means

```math
|X|\ge B+2b+2\iota. \tag{1}
```

A zero-sum triple in $`X`$ gives, up to common sign, a partition of $`n`$ into three positive lengths. Permutations of this type are even and no proper union of their cycles has a selected size. Thus some transitive member must contain the type.

Call a triple primitive when no prime dividing $`n`$ divides all three entries. The following list concerns only primitive triples.

* An imprimitive transitive member preserving blocks of size $`d`$ requires a designated part $`t`$ and two other parts

```math
jv,\quad(d-j)v,\quad v=(n-t)/d,\qquad 1\le j<d,
  \qquad d=\gcd(t,n),\quad (j,d)=(v,d)=1. \tag{2}
```

Indeed one orbit of blocks or three such orbits would give a common factor. With two orbits, one is filled by a single cycle, of length $`t`$ divisible by $`d`$. In the other orbit each cycle traverses all $`v`$ blocks. Primitivity gives the two coprimalities and then $`\gcd(t,n)=d`$.
* A primitive member has the possibilities of [Eberhard and Mellon, Lemma 3.2](https://arxiv.org/pdf/2410.06999#page=8). The two isolated forms are $`(1,(n-1)/2,(n-1)/2)`$ at prime powers and $`(1,p-1,p(p-1))`$ at $`n=p^2`$. The other possibility is projective. For a prime power $`q`$ write $`R_j(q)=1+q+\cdots+q^{j-1}`$. Then

```math
n=R_r(q),\qquad (R_i,R_{r-i},(q-1)R_iR_{r-i}),
  \qquad 1\le i\le r/2,\quad (i,r)=1. \tag{3}
```

There are $`O(n\tau(n))`$ ordered primitive triples from (2), where $`\tau`$ counts divisors. For each $`d\mid n`$ there are at most $`n/d`$ choices for $`t`$ and at most $`d`$ for $`j`$. There are $`O(\log^2 n)`$ types in (3), since $`r=O(\log n)`$ and for fixed $`r`$ at most one $`q`$ works. We use the elementary bound $`\tau(v)=v^{o(1)}`$, obtained by bounding $`a+1`$ by $`p^{\epsilon a}`$ on prime powers $`p^a`$ for large $`p`$ and allowing a constant at each of the finitely many smaller primes.

Since $`X=-X`$, the [cyclic stability theorem](../coprime-42/stability.md#1-statement) applies. We get a cyclic quotient of order $`m\to\infty`$ whose open middle third differs from $`X`$ by $`o(n)`$ points after lifting. Write $`n=mh`$, and take the quotient labels in $`\{0,h,\ldots,n-h\}`$,

```math
J(x)=\alpha x\bmod n,\qquad (\alpha,n)=h,\qquad
s(x)=n-3J(x).
```

Thus $`h=o(n)`$. Call $`x`$ interior if $`n/3<J(x)<2n/3`$. Orient each exterior pair in $`X`$ with $`J(x)<n/3`$, taking either sign at label zero. For this orientation $`s(x)>0`$. Negative deviations of small absolute size label interior points near the same endpoint.

Let $`H`$ be the number of missing interior pairs. In case $`h=1`$ only, discard an exterior pair from the count if $`s(x)/d`$ is 1 or 2 for $`d=\gcd(n,x)`$ and some imprimitive member has block size $`d`$. There is at most one discarded pair per such member, since $`s(x)/d\equiv n/d\bmod3`$ and each label is a singleton. The discard only changes the count. The covering restrictions on the original $`X`$ remain in force.

Write $`E`$ for the remaining number of exterior pairs. With $`e\in\{1,2\}`$ the residue of $`m`$ modulo three, the full interior has size $`I=(n-h)/3`$ for $`e=1`$ and $`I=(n+h)/3`$ for $`e=2`$. In the second case the type must be I and $`m\ge\ell`$. In particular $`I\le B`$. By (1),

```math
E\ge H+\iota+(B-I)/2+
\begin{cases}
  b_0 & h=1,\\
  b & h>1.
\end{cases}
\qquad E,H=o(n). \tag{4}
```

We have $`E>0`$. In type I with $`h=1`$ this uses $`n/\ell\ge13`$ for our composite degrees. When $`e=1`$ we always have $`E-H\ge(h-1)/6`$.

## 4. Counting near the endpoint

Fix an oriented remaining exterior $`x`$ and use

```math
s=s(x)=hQ,\qquad d=\gcd(n,x),\qquad
P=P(x)=\varphi(d)/d,\qquad g=\gcd(m,x).
```

Then $`d\mid s`$, $`Q\equiv e\bmod3`$, and $`g=\gcd(m,Q)`$. Write

```math
\eta=\prod_{\substack{p\mid d\\p\nmid m}}(1-1/p).
```

Thus $`P=\eta\varphi(g)/g`$.

Let $`A(x)`$ count the ordered **primitive** completions $`y,z`$ of $`x+y+z=0`$ with negative deviations $`s(y)=-a`$, $`s(z)=-b`$, $`a,b>0`$, $`a+b=s`$. Both points are interior. For $`a/h`$ take the integers strictly between zero and $`Q`$ congruent to $`-e`$ modulo three. For each, $`y`$ has $`h`$ lifts and $`z`$ is determined with the required label. Primitivity means $`\gcd(y,d)=1`$. For primes of $`d`$ dividing $`m`$ this tests divisibility of $`a/h`$, since after division by $`h`$ the label map is multiplication by a unit modulo $`m`$. The other primes exclude one residue each independently among the lifts, leaving fraction $`\eta`$.

For $`s<n/2`$ let $`F(x)`$ count the points $`y`$ with $`0<s(y)\le s`$ for which $`x,y,-x-y`$ is **not** primitive. Use the same calculation with $`1\le s(y)/h\le Q`$ congruent to $`e`$ modulo three. If all primes of $`g`$ are one modulo three we get the exact counts

```math
\begin{aligned}
  A(x)&=\frac{Ps+(2e-3)\mathbf1_{g=1}\eta h}{3},\\
  F(x)&=\frac{(1-P)s+(3-e)(1-\mathbf1_{g=1}\eta)h}{3}.
\end{aligned} \tag{5}
```

Indeed after imposing divisibility by a squarefree $`u\mid g`$, the first progression has $`(Q/u+2e-3)/3`$ terms and the second $`(Q/u+3-e)/3`$. Inclusion-exclusion gives (5). In particular (5) holds along every subsequence with bounded $`Q`$. The first formula holds even at $`s=n`$.

When $`Q\to\infty`$ we always have

```math
A(x)=(1/3+o(1))Ps,\qquad
F(x)=(1-P)s/3+o(s) \quad (s<n/2). \tag{6}
```

Indeed the error in the progression counts, before multiplying by $`\eta h`$, is at most $`2^{\omega(g)}=Q^{o(1)}`$, and $`\varphi(g)/g\ge 2^{-\omega(g)}`$. Here $`\omega`$ counts distinct prime factors. In particular for $`Q\ge2`$ we have $`A(x)\ge(1/4-o(1))Ps`$ by (5) and (6), the smallest ratio at $`g=1,e=1`$ occurring at $`Q=4`$.

For any $`W\ge1`$ there are at most $`W/d'`$ points with $`0<s(x)\le W`$ divisible by a given $`d'\mid n`$. Indeed $`s(x)/h`$ must be divisible by $`\gcd(d',m)`$, and there are $`h\gcd(d',m)/d'`$ such lifts per permissible label. The same bound holds for negative deviations of absolute value at most $`W`$. Expanding the product for $`P(x)^{-50}`$ and using the [fiftieth moment estimate](../coprime-42/README.md#3-local-proof-with-13-and-19) gives

```math
\sum_{0<s(x)\le W} P(x)^{-50}
  \le W\prod_{p\mid n}\left(1+\frac{(p/(p-1))^{50}-1}{p}\right)
  \le24W. \tag{7}
```

We will repeatedly use its consequence

```math
\#\{x:s(x)>0,\ s(x)P(x)\le T,\ P(x)\le u\}
  \le 24\frac{50}{49}T u^{49},\qquad 0<u\le1. \tag{8}
```

Indeed sum $`P(x)^{-50}\min(u,T/s(x))^{50}`$, using (7) by partial summation. The resulting integral over positive real deviations gives (8).

## 5. Localization

We claim that every remaining exterior point satisfies

```math
s(x)P(x)\ll E. \tag{9}
```

For $`Q=1`$ this follows from $`s=h\le6E+1`$ by (4). Bounded $`s`$ is immediate. For $`Q\ge2`$, $`s\to\infty`$, we use the $`A(x)`$ completions. At most $`4H`$ use missing interior points. For all others the partition must be covered by one of the transitive members. We show that a fixed positive fraction on the scale $`Ps`$ escapes the list of transitive possibilities. We can pass to subsequences throughout.

### 5.1. All but one source of exceptions

When $`s>n^{1/4}`$, the primitive group types contribute $`O(\log^2 n)=o(Ps)`$ since $`P\ge s^{-o(1)}`$. For imprimitive types where $`x`$ is not designated, the number is $`n^{o(1)}`$ as well. Indeed up to sign the part represented by $`x`$ is $`jv`$ in (2). Thus $`v`$ divides $`x`$ or $`n-x`$ in positive representatives, and the block size divides $`n`$. These two choices and the sign determine the other parts.

For $`s\le n^{1/4}`$ use signed parts in the actual zero-sum triple, so a simultaneous negation is allowed. In a type (2) with designated signed part $`t`$ and other part $`u`$ we have, with the corresponding index $`j`$,

```math
d's(u)\equiv-j s(t)\pmod n,\qquad d'=\gcd(n,t).
```

Indeed $`d'u\equiv-j t\bmod n`$. Since $`d'\mid s(t)`$ and all absolute deviations are at most $`s`$, this is an equality of integers. The designated part is the one with the unique sign of its deviation. Hence it is $`x`$.

In (3) with $`r\ge3`$ we have $`q^i\le\sqrt n`$ since $`2i\le r-1`$. The deviations of the signed first two parts satisfy

```math
s_1+q^i s_2\equiv0\pmod n
```

by $`R_i+q^iR_{r-i}=n`$. This too holds in the integers. The third deviation is $`(q^i-1)s_2`$, so the first has largest absolute deviation and $`q^i\mid s`$. Each such divisor of $`s`$ gives at most $`O(\log s)`$ choices of $`q`$ and each $`q`$ determines $`r`$. Including $`r=2`$ and the two isolated possibilities, the total is $`s^{o(1)}=o(Ps)`$.

### 5.2. When the fixed part is designated

There are at most $`2\varphi(d)`$ ordered completions, using the two signs of the partition in (2). Put $`C=s/d`$. If $`C\ge13`$ this is at most $`2Ps/13`$, which suffices. Otherwise pass to fixed $`C\le12`$. We need only consider a cover with an imprimitive member of block size $`d`$. Thus $`1<d<n`$ and $`d\to\infty`$.

Using the positive representative of $`x`$, each signed second part is $`jv\bmod n`$ for one of

```math
v=(n-x)/d,\qquad v=-x/d.
```

For that sign write $`3\alpha v=C+l n/d`$ with $`l`$ integral. This is possible since $`3\alpha x\equiv-s\bmod n`$. For a completion we must have

```math
jC+jl n/d\equiv a\pmod n,\qquad 0<a<s,\qquad 0<jC<s.
```

In particular the distance of $`jl/d`$ to the nearest integer is strictly less than $`s/n=C/(n/d)`$. Put $`k=d/\gcd(d,l)`$. We have $`h\mid kC`$ by multiplying the equation for $`3\alpha v`$ by $`k`$. The two signs give $`l`$ values differing by $`3\alpha`$, so at most one of the two $`k`$ values stays bounded. Indeed if both did, $`h`$ would be bounded and $`d`$ would divide $`3\alpha`$ times their product, impossible since $`\gcd(\alpha,n)=h`$.

For $`k\to\infty`$ the fraction of reduced residues $`j\bmod d`$ passing the distance test is at most $`2s/n+o(1)`$. This follows by uniform projection to reduced residues modulo $`k`$ and inclusion-exclusion with error $`O(2^{\omega(k)}/\varphi(k))`$. If $`s/n\to0`$, a bounded $`k>1`$ contributes nothing. Otherwise pass to a fixed value of $`n/d\ge13`$. Here $`Q\to\infty`$ since $`s/n=Q/m`$ and $`m\to\infty`$. For any bounded $`k>1`$ the fraction is at most

```math
\max\left(\frac{2C}{13}\frac{13}{12},\
  \frac{2C}{13}+\frac4{12\cdot18}\right).
```

For prime powers use $`k/\varphi(k)\le13/12`$. For two or more distinct prime factors the symmetric interval count has error at most $`2^{\omega(k)}/\varphi(k)\le4/(12\cdot18)`$ by inclusion-exclusion. In detail each divisor's count of multiples on the circle within distance $`s/n`$ differs from its expected number by at most one when $`s/n\le1/2`$. Larger radii already give a trivial upper bound. Thus if neither $`k`$ equals one the combined cost, divided by $`Ps=C\varphi(d)`$, is at most

```math
\frac2{13}+\max\left(\frac16,\frac2{13}+\frac1{54}\right)+o(1)<\frac13
```

for $`Q\to\infty`$, and is $`o(1)`$ for bounded $`Q`$.

If $`k=1`$, then $`h\mid C`$ forces $`h=1`$. The discard in Section 3 ensures $`C\ge4`$ since $`3\nmid s`$. We have $`a=jC`$, hence $`jC\equiv-n\bmod3`$. At most $`(1/3+o(1))\varphi(d)`$ indices qualify by inclusion-exclusion. Together with the other sign this costs at most

```math
\big(1/12+2/13+o(1)\big)Ps,
```

and $`Q=s\to\infty`$. In all cases the exceptions have a strict margin below the available count in (5) or (6). Thus $`Ps\ll H`$ for growing $`s`$ with $`Q\ge2`$, proving (9).

## 6. A growing boundary is impossible

Suppose $`E\to\infty`$. For each fixed $`K>0`$ there are $`o(E^2)`$ ordered **primitive** zero-sum triples of $`X`$ with all absolute deviations at most $`W=2KE`$. To prove this, consider (2) first. For each designated signed $`t`$, there are at most $`2d`$ choices of ordered partners with $`d=\gcd(n,t)`$. Since $`d\mid s(t)`$ we have $`d\le W`$, and at most $`2W/d`$ choices for $`t`$ by the divisor count before (7). Thus each block size costs $`O(W)`$.

The number of divisors of $`n`$ up to $`W`$ is $`o(W)`$. Indeed they eventually avoid divisibility by each fixed finite list of primes two modulo three. The product of the complementary proportions tends to zero as the list grows. For completeness, the reciprocals of these primes have divergent sum. For $`\sigma>1`$ compare the Euler products of $`\sum_{a\ge1}a^{-\sigma}`$ and

```math
\sum_{j\ge0}\big((3j+1)^{-\sigma}-(3j+2)^{-\sigma}\big).
```

The latter sum stays bounded as $`\sigma\downarrow1`$ by the alternating series bound. The factors at primes one modulo three cancel in the ratio. Convergence of the reciprocal sum at primes two modulo three would bound the ratio, which is impossible.

For primitive members use $`O(\log^2 n)`$ types if $`W>n^{1/4}`$. Otherwise the exact projective relation of Section 5.1 applies since the three deviations sum to zero, being congruent to zero modulo $`n`$ and small. It forces $`q^i\le W`$, giving $`O(W\log(2W))`$ types. This proves the required $`o(E^2)`$ bound.

Let $`K`$ tend to infinity sufficiently slowly that this conclusion persists and $`KE=o(n)`$. By (8) and (9), all but $`o(E)`$ remaining exterior points have $`s\le KE`$. Indeed for $`s>KE`$ one must have $`P\ll1/K`$. By the triple count, after omitting another $`o(E)`$ points, each remaining point belongs to $`o(E)`$ primitive triples in the box of radius $`2KE`$, uniformly. Call the points retained in this paragraph the sampled points.

At any sampled point, for $`Q\ge2`$, the $`A(x)`$ ordered completions must use a missing interior point except for $`o(E)`$ cases. Each missing pair costs at most two ordered completions, since the deviations now lie strictly within one half of the interior. Thus

```math
sP\le 8H+o(E).
```

Here we used (5) and (6), or equivalently their joint lower bound $`(1/4-o(1))sP`$ for $`A(x)`$. For $`Q=1`$, $`sP\le h\le6E+1`$. By (8) at most $`0.004E`$ sampled points have $`P<0.8`$, for all sufficiently large indices.

Maximize $`s`$ among the sampled points with $`P\ge0.8`$. The number of positive-deviation labels with lifts through $`s`$ is $`(s+(3-e)h)/3\le s`$. Thus $`s\ge0.995E`$. Pair the chosen point with every remaining exterior of deviation at most $`s`$, including itself. At most $`F(x)`$ choices give nonprimitive triples. For the other choices the point $`z=-x-y`$ has deviation $`-s-s(y)`$, and must be missing except in $`o(E)`$ cases by the sampling. All these points are distinct and lie in one half of the interior. They are also disjoint from the holes required by the $`A(x)`$ completions since their absolute deviations exceed $`s`$. Therefore

```math
H\ge E-0.005E + A(x)/2-F(x). \tag{10}
```

All $`o(E)`$ errors are absorbed here for sufficiently large indices.

If $`Q\to\infty`$, (6) gives $`A(x)/2-F(x)\ge(1/15-o(1))s`$, a contradiction to (4). For bounded $`Q`$, (5) gives

```math
A(x)/2-F(x)
  =(P/2-1/3)s-(3-e)h/3+\mathbf1_{g=1}\eta h/2. \tag{11}
```

If $`g>1`$ then $`Q\ge13`$ and the right side is at least $`(1/15-2/39)s`$. If $`g=1`$ and $`e=2`$, use $`\eta=P\ge0.8`$ to get at least $`s/15`$. If $`g=1`$, $`e=1`$ and $`Q\ge4`$, add the $`(h-1)/6`$ lower bound for $`E-H`$ in (4), obtaining at least $`s/15-h/10-1/6`$. Each contradicts (10).

Finally suppose $`Q=1`$. At this label there are at least $`0.995E\ge0.995(h-1)/6`$ sampled points with $`P\ge0.8`$. By (7) at most $`24(0.9)^{50}h<0.124h`$ points there have $`P\le0.9`$. Since $`h=s\to\infty`$, we can take $`P>0.9`$ in our choice. Then $`F(x)<h/10`$, and (10) again contradicts (4) since $`0.005E\le0.005h/0.995`$. This proves $`E`$ is bounded.

## 7. The bounded boundary

By (9) and $`P\ge s^{-o(1)}`$, all remaining exterior deviations are bounded. Since $`E>0`$, $`h`$ is bounded too. We can pass to a subsequence fixing the bounded parameters.

**Type III with $`p(n)\to\infty`$.** Here $`h=1`$ and all the remaining exterior points are units since $`\gcd(x,n)\mid s(x)`$. For each one, the point $`-2x`$ lies in the interior with deviation $`-2s(x)`$. If present, the triple $`x,x,-2x`$ is primitive and has three unit parts, ruling out (2). The only possible repeated type from primitive members is $`(1,(n-1)/2,(n-1)/2)`$. Indeed in (3) for $`r\ge3`$ the $`R`$ values are distinct and the product part can equal the larger only for $`q=2,i=1`$, giving that very type. For $`r=2`$, $`n=q+1`$ requires an even $`q`$ and cannot be one modulo three. Thus at most one pair escapes, at a cost of at least one primitive member. All other $`-2x`$ give distinct missing pairs, since doubling is invertible. This gives $`H\ge E-b_0`$, contrary to (4) in type III. This proves Theorem 2 in this case. For the remaining type III case, continue with [the proof with a fixed small prime divisor](type-iii.md).

**Type I.** Put $`L=n/\ell`$. By (4), $`L\le h+6E`$, so $`L`$ is fixed along a subsequence and $`L\ge13`$. All prime divisors of $`L`$ are one modulo three. Thus $`h\mid L`$, $`m=(L/h)\ell`$, $`e=2`$, and

```math
E-H\ge (L-h)/6+b_0. \tag{12}
```

When $`h>1`$ the right side may again use $`b`$ in place of $`b_0`$.

At bounded deviations all primitive group possibilities except possibly the single type $`(1,1,n-2)`$ disappear. Indeed $`n=L\ell`$ is neither a prime power nor a square. If $`r\ge3`$ in (3), the exact relation of Section 5.1 bounds $`q^i`$, so we can fix $`q`$ and must have $`r\to\infty`$. As $`n\equiv2\bmod3`$, necessarily $`q\equiv1\bmod3`$ and $`r\equiv2\bmod3`$. Choose a prime $`a\equiv2\bmod3`$ dividing $`r`$. Then $`R_a(q)\mid n`$ and $`R_a(q)\equiv2\bmod3`$, forcing $`\ell\mid R_a(q)`$. Hence $`a\to\infty`$ and $`a=r`$ eventually, since otherwise $`n/R_a(q)\ge1+q^a>L`$. But for prime $`r\to\infty`$, no fixed prime $`p\mid L`$ can divide $`R_r(q)`$. If $`p\mid q`$ the sum is one modulo $`p`$, if $`p\mid q-1`$ it is $`r`$, and otherwise the order of $`q`$ modulo $`p`$ would be $`r>p-1`$. This contradiction leaves only $`r=2`$. With one part fixed up to sign, the type $`(1,1,n-2)`$ can remove at most one **unordered** required interior pair or one required cross completion in the counts below. The orientation is fixed by the part, and which of the two counts applies is determined by the signs of the deviations. Its cost is covered by $`b_0`$.

## 8. A divisor count in type I

Fix a remaining exterior $`x`$. Its $`d=\gcd(x,n)`$ divides $`L`$ by boundedness of $`s`$. Among the $`A(x)`$ ordered completions, an imprimitive partition must designate $`x`$ by Section 5.1. Let $`J`$ be an upper bound on the number it can cover, summed over all imprimitive members. The block size must equal $`d`$. We may take $`J=0`$ if $`d=1`$. For $`d>1`$ the following choices suffice.

* If $`h=1`$, take $`J=0`$ unless $`s/d\ge5`$, by the discard and $`s/d\equiv2\bmod3`$. Otherwise take $`J=\varphi(d)`$. Indeed in Section 5.2, $`0<a<s`$ and $`jC<s`$ now force $`d\mid l`$ for a sign contributing to the count, since $`d`$ is bounded and $`j`$ is coprime to $`d`$. At most one sign has this property since $`\alpha`$ is a unit.
* If $`h>1`$, the same reasoning forces $`h\mid C=s/d`$, so $`d\mid Q`$. Take $`J=0`$ unless $`d\mid Q`$ and then take $`J=2\varphi(d)`$. In that case $`Q\ge2d`$, so $`J\le Ps/h`$.

We next bound the imprimitive exceptions in the **cross** count, pairing $`x`$ with exterior $`y`$ of deviation at most $`s`$ and requiring $`-x-y`$ missing. Write $`D`$ for the block size of such an exception. The designated part must be $`-x-y`$ up to sign. Thus $`D`$ divides $`s+s(y)`$ and so divides $`L`$. Also $`\gcd(D,d)=1`$ by primitivity. By the exact relation in Section 5.1,

```math
s=jC',\qquad s(y)=(D-j)C',\qquad (j,D)=1,\qquad
D/2<j<D.
```

Here $`C'=(s+s(y))/D`$ is a positive integer, and the strict lower bound follows since $`D`$ is odd. Both deviations are two modulo three, and $`D\equiv1\bmod3`$, so $`C'\equiv1`$ and $`j\equiv2\bmod3`$. In particular $`j`$ cannot divide $`n`$ for large indices since $`j`$ is bounded. For fixed $`D,j`$ at most one sign is possible, as $`j`$ must divide $`x`$ or $`n-x`$ in positive representatives. This also determines the multiplier $`v`$ in (2) and hence $`y`$.

For every $`D>1`$ dividing $`L`$, precisely $`\varphi(D)/6`$ such indices $`j`$ are possible before testing divisibility of the part. Indeed the count in the whole interval $`0<j<D`$ of reduced residues congruent to two modulo three is $`\varphi(D)/3`$ by inclusion-exclusion, since all divisors of $`D`$ are one modulo three. Reflection $`j\mapsto D-j`$ preserves this class. Thus the total number of imprimitive cross exceptions is bounded by

```math
\sum_{\substack{D\mid L,\ D>1\\(D,d)=1}}\frac{\varphi(D)}6
  \le\frac{L/d-1}6. \tag{13}
```

We used $`\sum_{D\mid u}\varphi(D)=u`$ on the largest divisor of $`L`$ coprime to $`d`$.

## 9. Completion of Theorem 1

First, for any remaining exterior $`x`$ with $`P<0.8`$, we have $`d>1`$. The only primitive group type in Section 7 has all parts units. Hence $`H\ge(A(x)-J)/2`$. By (5) and Section 8 this gives $`sP\le15H`$. Indeed $`A(x)\ge Ps/3`$, and $`J\le Ps/5`$ with $`h=1`$ or $`J\le Ps/13`$ otherwise. By (8) the number of these points is at most

```math
24\frac{50}{49}\cdot15(0.8)^{49} H <0.007H
```

when $`H>0`$, and it is zero for $`H=0`$.

Choose a remaining exterior $`x`$ maximizing $`s`$ among those with $`P\ge0.8`$. There is one by $`E\ge H`$ and $`E>0`$. There are at most $`(s+h)/3\le s/2`$ positive-deviation points through $`s`$. Thus $`E\le s/2+0.007H`$, and fewer than $`s/250`$ remaining exterior points have larger deviation.

Repeat the two disjoint counts of Section 6. The first uses at least $`(A(x)-J)/2`$ missing pairs before primitive group exceptions. For the second use every remaining exterior up to $`s`$, allowing $`F(x)`$ nonprimitive choices and (13) imprimitive exceptions. Deduct $`b_0`$ once for the primitive group exceptions across the two counts. We obtain

```math
H\ge E-s/250 +A(x)/2-F(x)-J/2-(L/d-1)/6-b_0.
```

Combined with (12) this implies

```math
A(x)/2-F(x)-J/2+\frac{L-L/d-h+1}6\le s/250. \tag{14}
```

If $`d=1`$, then $`P=\eta=1`$, $`g=1`$ and $`J=0`$. By (11) the left side is $`(s+1)/6`$, a contradiction. Suppose $`d>1`$ and $`h=1`$. Then $`g=d`$ and (11) gives $`(P/2-1/3)s-1/3`$ before the last two terms of (14). Also $`L-L/d\ge d-1`$. If $`J=0`$ this already suffices. Otherwise $`d\le s/5`$, $`s\ge65`$, giving the lower bound

```math
(P/2-1/3)s-(P/2-1/6)d-1/2
  \ge (2P/5-3/10)s-1/2 >s/250.
```

Finally suppose $`d>1`$ and $`h>1`$. Then $`L-L/d-h+1\ge -h/d`$. If $`Q<26`$, we have $`g=1`$ and $`J=0`$, since $`Q`$ is two modulo three and all divisors of $`L`$ greater than one are at least 13 and one modulo three. Thus (11) gives at least $`s/15`$ before the last term. For $`Q\ge26`$ the left side of (14) is at least

```math
s/15-h/3-s/(2h)-h/(6d)
  \ge \left(1/15-1/78-1/26-1/(26\cdot78)\right)s>s/250.
```

Both cases contradict (14). This proves Theorem 1.

OpenAI Codex and collaborating AI agents developed these arguments under human direction. The assertions about sufficiently large degrees are non-effective. The finite checks in the cited preprints do not constitute a formal verification of this argument. The [repository license](../../../LICENSE) covers the code and excludes the written mathematics.
