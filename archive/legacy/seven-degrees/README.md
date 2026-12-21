# Alternating groups when seven divides the degree

**AI-assisted computational preprint for independent review, 16 December 2026.** This is a continuation of [the normal covering formula away from seven](../coprime-degrees/). We remove the restriction at seven from the part of that argument that starts with an approximate middle third. One consequence is an exact formula in a range of degrees including powers of seven. The numerical bounds in the proof have an [integer checker](check.py). The proof itself has no formal verification.

## 1. Results

Let $`\gamma(A_n)`$ be the least number of proper subgroups of the alternating group whose conjugates cover the group. Write $`\ell`$ for the least prime divisor of $`n`$ congruent to two modulo three when one exists.

**Theorem 1.** There exists an absolute $`R`$ with the following property. Suppose $`n\ge R`$, $`\gcd(n,6)=1`$, and at most three distinct prime factors of $`n`$ are below $`R`$. Then

```math
\gamma(A_n)=
\begin{cases}
  (2\ell-1)n/(6\ell)+1/2 & \text{if }\ell\text{ exists},\\
  (n-1)/3 & \text{otherwise}.
\end{cases}
```

There is no restriction on exponents or on the number of larger prime factors. In particular this gives $`(7^k-1)/3`$ at every sufficiently large power $`7^k`$. The threshold is ineffective.

The [previous proof](../coprime-degrees/) handles every sufficiently large $`n`$ prime to 42. Below we work with $`7\mid n`$ and $`\gcd(n,6)=1`$. Call the first case in the formula type I and the second type III.

**Theorem 2, local form.** Take a sequence $`n\to\infty`$ of type III, or of type I with $`\ell\to\infty`$. Suppose that at each degree there is a cover with fewer members than in the displayed formula. Enlarge the groups to maximal ones and let $`X=-X`$ be the omitted subset sizes as in [the cover reduction](../coprime-degrees/#3-a-hypothetical-smaller-cover). Then it is impossible to have

```math
|X\triangle \pi^{-1}(I_m)|=o(n),\qquad
I_m=\{u:m/3<u<2m/3\},\qquad
\pi:\mathbb Z/n\twoheadrightarrow\mathbb Z/m,\quad m\to\infty.
```

This statement allows arbitrarily many small prime factors.

**Deduction of Theorem 1.** If there are failures for arbitrarily large $`R`$, pass to a sequence on which the fourth distinct prime divisor tends to infinity, using $`+\infty`$ if absent. We may restrict to multiples of seven. The [upper bounds](../coprime-degrees/#2-upper-bounds) apply unchanged. If $`\ell`$ stays fixed on a subsequence, use the [fixed-prime transfer](../coprime-eleven/alternating.md#6-transfer-at-other-fixed-primes), including its last paragraph. Otherwise take one of the sequences in Theorem 2. The cover reduction gives $`|X|\ge n/3`$ and $`O(n\tau(n)+\log^2 n)`$ primitive triples in $`X`$, where $`\tau`$ is the divisor count. The [concentration statement](../coprime-middle/#3-a-concentration-statement) gives exactly the forbidden approximation, proving Theorem 1.

The remaining input for an unrestricted result by this route is concentration at degrees with many small prime factors, including seven. Throughout we use [Eberhard and Mellon, Lemmas 3.1 and 3.2](https://arxiv.org/pdf/2410.06999#page=7) as in the previous proof.

## 2. Counting conventions

Assume the forbidden approximation. Retain the notation and elementary deductions of [Sections 3 and 4](../coprime-degrees/#3-a-hypothetical-smaller-cover), except for the discard rule and moment bounds specified here. In particular put

```math
n=mh,\quad J(x)=\alpha x\bmod n,\quad \gcd(\alpha,n)=h,\quad
s(x)=n-3J(x),\quad e=m\bmod3.
```

The labels $`J`$ have representatives from zero to $`n-1`$ and give the quotient after dividing by $`h`$. The omitted sizes come in pairs $`\{x,n-x\}`$. Write $`H`$ for the number of interior pairs missing from $`X`$, with interior defined by $`n/3<J<2n/3`$. For an exterior pair in $`X`$ orient $`x`$ by $`s=s(x)>0`$, taking either sign at label zero. Use

```math
Q=s/h,\qquad d=\gcd(n,x),\qquad P=\varphi(d)/d,\qquad
g=\gcd(Q,m)=\gcd(x,m),\qquad
\eta=P/(\varphi(g)/g).
```

In particular $`d\mid s`$ and $`Q\equiv e\bmod3`$.

Fix one nontrivial block system for each imprimitive transitive member. Discard an exterior pair from the count if some such member has block size $`d`$, $`s/d`$ is one or two, and either $`h=1`$ or $`n/d\le40`$. This last alternative is new. At each $`d`$ at most one pair is discarded. Indeed $`C=s/d\equiv n/d\bmod3`$ is determined and

```math
3\alpha (x/d)\equiv-C\pmod {n/d}.
```

Since $`C=1,2`$ is coprime to $`n/d`$, this determines $`x/d`$ uniquely. All discarded points remain in $`X`$.

Write $`E`$ for the remaining exterior count, $`b_0`$ for the number of primitive transitive members, $`b_1`$ for the number of imprimitive transitive members less the number of discards. With $`I`$ the number of interior points and $`B`$ as in [the previous statements](../coprime-degrees/#1-statements), we have

```math
E,H=o(n),\qquad E-H\ge(B-I)/2+\iota+b_0+b_1,
  \qquad I=(n+(2e-3)h)/3, \tag{1}
```

where $`\iota`$ is one in type III and zero in type I. In particular $`E\ge H`$, and $`E-H\ge(h-1)/6`$ when $`e=1`$. Also $`E>0`$. The only concern is $`I=B`$ in type I, requiring $`m=\ell`$, so $`h=n/\ell\ge7`$. A discard would require $`h\mid d`$ since $`h\mid s`$ and $`C=1,2`$. This forces $`n/d=\ell>40`$ eventually, so such a discard is impossible. At least one transitive member is needed for full cycles.

Let $`A(x)`$ count ordered primitive completions $`x+y+z=0`$ with negative deviations $`-a,-b`$ summing to $`-s`$. For $`s<n/2`$ write $`F(x)`$ for the number of nonprimitive partners $`y`$ with $`0<s(y)\le s`$, counting all such points regardless of membership in $`X`$. Here primitive means that no prime dividing $`n`$ divides all three parts. The [counts (5) and (6)](../coprime-degrees/#4-counting-near-the-endpoint) hold. In particular for bounded $`Q`$,

```math
\begin{aligned}
  A(x)&=(Ps+(2e-3)\mathbf1_{g=1}\eta h)/3,\\
  A(x)/2-F(x)&=(P/2-1/3)s-(3-e)h/3+\mathbf1_{g=1}\eta h/2.
\end{aligned} \tag{2}
```

Every prime of $`n`$ in any bounded range is eventually one modulo three. For $`Q\to\infty`$ use $`A=(P/3+o(P))s`$ and $`F=(1-P)s/3+o(s)`$ when defined. For $`Q\ge2`$ one has $`A\ge(1/4-o(1))Ps`$.

## 3. Doubling and localization

We prove $`sP\ll E`$ at every remaining exterior point. For $`Q=1`$ use (1). For bounded $`s`$ use $`E>0`$. Otherwise assume $`Q\ge2`$, $`s\to\infty`$ along a subsequence. At most $`4H`$ of the $`A(x)`$ completions involve missing interior pairs. As in [Section 5.1](../coprime-degrees/#51-all-but-one-source-of-exceptions), only $`o(Ps)`$ completions come from primitive group types or from imprimitive types without $`x`$ designated. Those arguments use no lower bound of 13 on the prime factors. We give a shorter argument for the remaining exceptions.

In a partition designating $`x`$, the block size must be $`d>1`$. Write $`t=n/d`$ and $`C=s/d`$. For each of the signs the second part is $`jv\bmod n`$ with

```math
v=(n-x)/d\quad\text{or}\quad v=-x/d,\qquad
1\le j<d,\quad \gcd(j,d)=1.
```

For fixed $`v`$ the indices giving the required negative deviations are symmetric under $`j\mapsto d-j`$, exchanging the two partners. They also satisfy $`n/3<J(jv)<2n/3`$. Take any qualifying $`j<d/2`$. Then $`2j`$ does not qualify, since doubling carries this interval outside itself. Thus $`d-2j`$ does not qualify either. These two images are distinct for each $`j`$, and are disjoint over all $`j<d/2`$ by parity. At most half the reduced residues qualify. The two signs together cost at most

```math
\varphi(d)=Ps/C. \tag{3}
```

This suffices if $`C\ge5`$, or if $`C=4`$ and $`Q\to\infty`$. There is no $`C=3`$.

In the remaining cases $`h>1`$ and $`t>40`$ eventually. For $`C=1,2`$ this follows from the discard. For bounded $`Q`$ and $`C=4`$ it follows from $`s\to\infty`$ and $`s/n=Q/m\to0`$. Use the congruence of [Section 5.2](../coprime-degrees/#52-when-the-fixed-part-is-designated). For either sign put

```math
3\alpha v=C+lt,\qquad k=d/\gcd(d,l).
```

A qualifying index has $`\|jl/d\|<C/t`$. Also $`h\mid kC`$, so $`k>1`$ since $`h\ge7`$ and $`\gcd(C,h)=1`$. The reduced residues project uniformly to the reduced residues modulo $`k`$. If $`k`$ is a prime power the fraction passing this test is at most $`(2C/t)(7/6)`$. Otherwise inclusion-exclusion gives at most $`2C/t+4/(6\cdot12)`$, since $`2^{\omega(k)}/\varphi(k)`$ is at most $`4/(6\cdot12)`$ for these $`k`$. Each bound is below $`0.106C`$. Thus the two signs together cost at most $`0.212Ps`$, completing the proof of localization.

Consequently when $`E`$ stays bounded so do all remaining deviations, by $`P\ge s^{-o(1)}`$. We next rule out growing $`E`$.

## 4. Choice of exterior point

We use the following estimates, proved in Sections 8 and 9.

* Among all points with $`s>0,\ sP\le L`$, fewer than $`0.00114L`$ have $`P\le3/4`$, for $`L>0`$. For $`P\le u\to0`$ the corresponding bound is $`o(L)`$.
* On the $`h`$ lifts of one label, the mean of $`1-\eta`$ is below $`0.035`$, and below $`0.014`$ when $`7\mid m`$. On a label with $`g=1`$ the proportion with $`P\le0.855`$ is below $`0.16`$.

We describe a comparison also used in the bounded case. Choose a point maximizing $`s`$ among a retained collection of at least $`0.982E`$ remaining exterior points, all with $`P\ge3/4`$. Let $`T`$ bound the number of omitted points in this choice, using $`T\le0.018E`$. The number of positive-deviation points through $`s`$ is $`(s+(3-e)h)/3`$, hence

```math
0.982E\le(s+(3-e)h)/3,\quad
T\le\frac{18}{982}\frac{s+(3-e)h}{3}. \tag{4}
```

In particular $`T<0.010s`$ at $`Q\ge4`$ or $`e=2`$, and $`T<0.0075s`$ at $`Q\ge10`$. At $`Q\ge40`$ use $`T<0.007s`$.

We will occasionally choose a better $`x`$ at this very label. Define $`K`$ to be the number of **retained** points on it. Use $`F'`$ in place of $`F`$ in the cross count below, where $`F'=F`$ except that when $`g>1`$ we take

```math
F'=F-(h-K).
```

Indeed every lift at this label shares a prime of $`g`$ with $`x`$, so exactly $`h-K`$ of the nonprimitive partners on it are outside the retained set. This convention allows the loss $`T`$ once across all labels.

If $`Q=1`$, then $`g=1`$ and $`K\ge0.982E\ge0.982(h-1)/6`$. When $`E\to\infty`$ this exceeds $`0.16h`$ eventually, since $`h\to\infty`$. In bounded type III we have $`E\ge(h+5)/6`$ by (1). Thus in either situation choose $`P>0.855`$ at that label. This gives $`F=(1-P)h<0.145h`$, and $`F+T<h/6`$ with a fixed proportional margin.

For $`Q=7,13`$ with $`g>1`$, if $`K\ge h/2`$, we can take a point with

```math
P> (6/7)0.97\quad(Q=7),\qquad
P> (12/13)0.92\quad(Q=13). \tag{5}
```

Indeed $`g=Q`$ and the mean bounds above apply to $`\eta`$ by Markov's inequality. If $`K<h/2`$ we have the saving $`F-F'>h/2`$ instead.

## 5. An unbounded number of exterior points

Suppose $`E\to\infty`$. The [sampling argument of Section 6](../coprime-degrees/#6-a-growing-boundary-is-impossible) applies verbatim with the new localization and the $`o(L)`$ count in Section 4. To recall it, at each fixed $`K_0`$ the box of absolute deviations up to $`2K_0 E`$ contains $`o(E^2)`$ primitive triples in $`X`$. Each imprimitive block size contributes $`O(K_0 E)`$, only $`o(K_0 E)`$ divisors occur, and the estimate for primitive groups is unchanged. Take $`K_0`$ growing sufficiently slowly with $`K_0 E=o(n)`$. Outside $`o(E)`$ remaining exterior points, all have $`s\le K_0 E`$ and each belongs to $`o(E)`$ primitive triples of $`X`$ in this box. At these sampled points $`sP\le 8H+o(E)`$ for $`Q\ge2`$ by the $`A`$ count (a missing pair costs at most two ordered completions in this box), and $`sP\le h\le6E+1`$ for $`Q=1`$.

Omit additionally the sampled points with $`P<3/4`$, costing fewer than $`0.011 E`$ by Section 4. Use the choice there. The negative deviations of the two interior partners force at least $`A/2-o(E)`$ missing interior pairs. Pairing $`x`$ with every retained exterior point through $`s`$ forces at least another $`E-T-F'-o(E)`$ missing pairs, at negative deviations of absolute value strictly above $`s`$. They are distinct since $`x`$ is fixed, and all deviations under consideration lie in the same half of the interior. Thus

```math
T+o(E)\ \ge\ (B-I)/2+\iota+A/2-F'. \tag{6}
```

For $`Q\to\infty`$, the right side is at least $`(1/24-o(1))s`$. For bounded $`Q`$ use (2). When $`e=2`$ and $`g=1`$ the right side is at least $`s/24`$. If $`e=2`$ and $`g>1`$ then $`Q\ge14`$, since its divisor $`g`$ is one modulo three. The bound $`s/24-h/3`$ suffices. For $`e=1`$ retain $`(h-1)/6`$ in (6). At $`Q=1`$ the comparison in Section 4 gives a contradiction. For $`Q\ge4`$ and $`g=1`$ we have the lower bound

```math
s/24-h/8-1/6\ge s/96-1/6.
```

For $`g>1`$ use $`s/24-h/2-1/6`$, which suffices at $`Q\ge16`$. For the remaining possibilities $`Q=7,13`$ either $`F-F'>h/2`$ or (5) holds, giving more than $`0.010s-1/6`$ in both cases. All bounds contradict (4) and (6), since $`s\gg E`$. This proves $`E=O(1)`$.

## 6. Bounded type I

All remaining exterior deviations and $`h`$ are bounded by Section 3. Pass to a subsequence fixing the bounded parameters. Write $`L=n/\ell`$. By (1), $`L\le h+6E`$, so $`L`$ is fixed, $`L\ge7`$, $`h\mid L`$ and $`m=(L/h)\ell`$, $`e=2`$. In particular

```math
E-H\ge(L-h)/6+b_0+b_1. \tag{7}
```

The primitive group analysis of [Section 7](../coprime-degrees/#7-the-bounded-boundary) applies. Only the partition $`(1,1,n-2)`$ can arise at bounded deviations. For fixed $`x`$ its cost in the two counts is at most $`b_0`$ altogether.

We use [the divisor count of Section 8](../coprime-degrees/#8-a-divisor-count-in-type-i), with a sharpening for the first count. Here $`d\mid L`$. Let $`J_0`$ be the number of ordered $`A`$ completions allowed by the imprimitive partitions of the block sizes in the cover. It is zero unless $`d>1`$, $`d\mid Q`$, and the cover includes this block size. In all cases

```math
J_0\le(1+\mathbf1_{d\mid h})\,\varphi(d)/3. \tag{8}
```

Indeed a contributing sign has $`d\mid l`$ in Section 3, by bounded $`s`$ and $`\gcd(j,d)=1`$. Hence $`h\mid C`$ and $`d\mid Q`$. The partners have negative deviations of absolute sizes $`jC,(d-j)C`$. Thus $`j\equiv2\bmod3`$ since $`Q/d\equiv e\bmod3`$ and $`jQ/d\equiv-e\bmod3`$. All divisors of $`d`$ are one modulo three, giving exactly $`\varphi(d)/3`$ such reduced indices by inclusion-exclusion. The two $`l`$ values differ by $`3\alpha`$, so both signs require $`d\mid h`$. If $`h=1`$ and $`J_0>0`$, the discard implies $`C\ge5`$. If $`h>1`$ then $`C\ge2h`$ whenever $`J_0>0`$.

Consequently $`A\ge Ps/3`$ and $`J_0\le Ps/15`$, so $`E\ge(A-J_0)/2`$ gives $`Ps\le 8E`$. Use Section 4 to retain those with $`P\ge3/4`$. The imprimitive cost in the cross count is at most $`(L/d-1)/6`$ by [equation (13)](../coprime-degrees/#8-a-divisor-count-in-type-i). In detail each block size $`D`$ here divides $`L`$, is coprime to $`d`$, and contributes at most $`\varphi(D)/6`$ partners, since $`D/2<j<D`$ and $`j\equiv2\bmod3`$. Summing uses $`\sum_{D\mid u}\varphi(D)=u`$ for the largest divisor $`u`$ of $`L`$ coprime to $`d`$. The two counts with (7) require

```math
T\ge A/2-F-J_0/2+(L-L/d-h+1)/6. \tag{9}
```

At $`d=1`$ the right side is $`(s+1)/6`$. At $`d>1`$, $`h=1`$ we have $`g=d`$, $`s\ge2d\ge14`$ and $`L-L/d\ge d-1\ge3J_0`$, giving at least $`s/24-1/3`$.

Suppose $`d>1`$ and $`h>1`$. By (8), $`J_0\le Ps/(3h)`$, giving $`(P/2-1/3)s-J_0/2\ge(10/21\cdot3/4-1/3)s=s/42`$. For $`g=1`$ the remaining terms give at least $`h/24-h/(6d)>0`$. For $`g>1`$ we have $`L\ge hg`$ since $`g\mid m`$ and $`g`$ is bounded. Thus $`L-L/d-h+1\ge5h`$, more than sufficient to pay for $`-h/3`$. In all cases the right side exceeds $`0.010s`$, contradicting (4).

## 7. Bounded type III

Here $`e=1`$. All deviations used are bounded, as is $`h`$. We need only consider remaining exterior points and their two counts. The [primitive-member proof](../coprime-degrees/type-iii.md#1-local-data) applies without change since seven is fixed. It uses [Beukers and Schlickewei, Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf#page=1) to exclude multiple projective representations from the bounded list of possible bases. For a fixed $`x`$ at most one primitive unordered completion at bounded deviations can be explained by primitive groups.

The same bound (8) on $`J_0`$ applies since $`Q/d\equiv e\bmod3`$ whenever $`d\mid Q`$. When $`h=1`$ and $`J_0>0`$ we have $`C\ge4`$ by the discard. When $`h>1`$ we have $`C\ge h`$ if $`J_0>0`$. The two counts require

```math
\begin{aligned}
  E&\ge(A-J_0)/2+(h+5)/6,\\
  T&\ge (h+5)/6 + A/2-F'-J_0/2-R_0,
\end{aligned} \tag{10}
```

where $`R_0`$ counts cross exceptions from imprimitive groups **in excess of one per block size**. We justify this last convention.

As in [the imprimitive calculation](../coprime-degrees/type-iii.md#1-local-data), such a cross exception of block size $`D`$ is of the form

```math
Q=j c,\qquad s(y)/h=(D-j)c,\qquad
D/2<j<D,\quad \gcd(j,D)=1,\quad j,c\equiv2\bmod3. \tag{11}
```

The designated part has the unique negative deviation. The exact integer relation gives $`s=j C^\prime`$ and $`s(y)=(D-j)C^\prime`$ for a positive integer $`C^\prime`$. Since $`h`$ divides both and $`\gcd(j,D)=1`$, $`h\mid C^\prime`$ and $`c=C^\prime/h`$. The multiplier $`v`$ in [the partition (2)](../coprime-degrees/#3-a-hypothetical-smaller-cover) is coprime to $`D`$ and also to $`n/D`$, since the designated part has gcd exactly $`D`$ with $`n`$. Thus $`d=\gcd(j,n)`$, so $`d\mid j`$ and $`c\mid Q/d`$. For fixed $`j,D`$ there is at most one actual $`y`$, since $`j`$ divides $`x`$ or $`n-x`$ and cannot divide both. The sign and multiplier are thereby fixed.

We can charge one such exception per block size to $`b_1`$ in (1) whenever no pair was discarded for $`D`$. For $`h>1`$ every contributing $`D`$ is bounded by (11), so no such discard occurred. For $`h=1`$ a discard of deviation $`D`$ forces one extra hole as in [the single-lift argument](../coprime-degrees/type-iii.md#4-a-single-lift-and-the-charge-for-one-block-size). In fact $`c=\gcd(s,s(y))`$ is coprime to $`n`$ by primitivity, hence $`\gcd(s,D)=1`$. The discarded partner gives a primitive pair with $`x`$ and has $`D<s`$. Its common divisor of deviations is one, precluding (11). These extra requirements are distinct from each other and from those counted already. The primitive-member allowance $`b_0`$ still applies to the combined counts. This proves (10).

For a positive integer $`v`$ put

```math
U(v)=\sum_{\substack{c\mid v,\ c\ge8\\ c\equiv2\bmod3}}\frac1c,
  \qquad
U_n(v)=\sum_{\substack{c\mid v,\ c\ge8\\ c\equiv2\bmod3,\ (c,n)=1}}\frac1c.
```

We use the following estimates, with proofs in Sections 8 and 9.
* Repetitions require $`d\mid Q`$ and $`Q/d\ge40`$. At $`h>1`$ and $`U(Q)\le1`$ we have $`R_0\le0.111Q`$.
* At $`h=1`$ we have $`R_0\le0.03s`$ if $`s<500000`$. At $`s\ge500000`$ we have $`R_0\le (0.11 U_n(s)+0.00014)s`$.

### Multiple lifts

Take $`h\ge7`$. From (10) we have $`Ps\le11E`$. Indeed for $`Q=1`$ use $`h<6E`$. Otherwise $`A\ge Ps/4`$. If $`J_0>0`$ we even have $`Q\ge7`$, $`A\ge2Ps/7`$ and $`J_0\le2Ps/21`$. Retain the points with $`P\ge3/4`$ and $`U(Q)\le1`$ and choose $`x`$ as in Section 4. Section 9 gives fewer than $`0.018E`$ omissions.

The right side of the second inequality of (10), before subtracting $`J_0/2`$ and $`R_0`$, is

```math
(P/2-1/3)s - h/2 +5/6+\mathbf1_{g=1}\eta h/2 +F-F'. \tag{12}
```

At $`Q=1`$ use Section 4 directly, since $`A=J_0=R_0=0`$. If $`R_0>0`$, then $`Q\ge40`$, $`C=hQ/d\ge40h`$ and $`J_0/2\le Ps/(120h)`$. Thus (10) gives

```math
T/s\ge (3/4)(1/2-1/840)-1/3-1/80-0.111/7>0.010,
```

contrary to (4).

Suppose $`Q\ge4`$ and $`R_0=0`$. If $`J_0=0`$, the lower bounds used in Section 5 with $`e=1`$ apply without an error term. They suffice even at $`Q=7,13`$ when $`g=1`$, and for $`g>1`$ we make the same choice at these two labels as in Section 4. At those labels we verify the possibility $`J_0>0`$ below.

If $`J_0>0`$, then $`1<d\mid Q`$. When $`Q>d`$, we have $`Q\ge4d\ge28`$ and $`J_0/2\le Ps/(12h)`$. Even dropping the last three positive or zero terms of (12) gives

```math
T/s\ge (3/4)(1/2-1/84)-1/3-1/56>0.010.
```

Now $`Q=d`$. If $`Q\ge31`$ then $`J_0/2\le Ps/42`$. Indeed when $`d\nmid h`$ use just one sign in (8), and otherwise use $`h\ge d`$. So

```math
T/s\ge (3/4)(1/2-1/42)-1/3-1/62>0.0075.
```

Both contradict (4).

The remaining possibilities for $`Q=d`$ are $`7,13,19`$. For the latter two $`P\ge12/13`$ and $`J_0/2\le Ps/21`$, giving $`T/s\ge(12/13)(1/2-1/21)-1/3-1/26>0.010`$. At $`Q=d=7`$, $`P=6/7`$, $`J_0/2\le2`$, and (12) is at least $`(h+5)/6`$. With only one sign we subtract at most one, which suffices. With two signs we have $`7\mid h`$ and $`(h-7)/6>0.010s`$ if $`h>7`$. If $`h=7`$ and $`g=1`$, the term $`\eta h/2`$ suffices. If $`h=g=7`$ and $`K<h/2`$, the saving $`F-F'>h/2`$ suffices. Finally if $`h=g=7`$ and $`K\ge h/2`$, every point on this label has $`P=6/7`$, since $`\gcd(Q,m)=7`$ and $`d\mid s=49`$. There is at most one point on this label having $`d=7`$ and a contributing sign. Indeed the congruence for $`v`$ becomes

```math
-3(\alpha/7)(x/7)\equiv1\pmod m,
```

since $`n/d=m`$. It determines $`x`$ modulo $`n`$. Choose a different retained point. It has $`J_0=0`$, and its $`P`$ still satisfies (5). This finishes the case $`h>1`$.

### A single lift

Let $`h=1`$. As in [the previous calculation](../coprime-degrees/type-iii.md#4-a-single-lift-and-the-charge-for-one-block-size), $`Ps\le8E`$ by (10), since $`A=Ps/3,\ J_0\le Ps/12`$ when $`d>1`$, and $`A=(s-1)/3,\ J_0=0`$ otherwise.

Retain $`P\ge3/4`$, with the following additional condition for the half-open bands of $`P`$ between successive lower endpoints. The last band includes $`P=1`$.

| Lower endpoint | Upper bound on $`U_n(s)`$ |
| ---: | ---: |
| 0.75 | 0.267 |
| 0.77 | 0.355 |
| 0.79 | 0.440 |
| 0.82 | 0.580 |
| 0.86 | 0.750 |

Section 9 gives fewer than $`0.018E`$ omissions. Take a largest $`s`$ in the retained set, with no further choice at that label. Now $`T\le(18/982)(s+2)/3`$. When $`R_0=0`$ the second lower bound in (10) is at least

```math
1/3+((3/4)(11/24)-1/3)s>1/3+0.010s.
```

When $`R_0>0`$ we have $`J_0/2\le Ps/240`$ since $`C\ge40`$. In each band the right side of the second inequality of (10) is at least

```math
1/3+\left(119P/240-1/3-\max(0.03,0.11U_n(s)+0.00014)\right)s
  >1/3+0.008s
```

by the table. Both contradict (4). This proves the theorem subject to the numerical estimates.

## 8. Interval repetitions

In (11) relax the set of possible block sizes $`D`$ to all integers greater than one with every prime factor one modulo three. The number of occurrences beyond the first cannot decrease on adding intervals or candidate block sizes. Each $`c\mid Q/d`$ with $`c\equiv2\bmod3`$ gives the interval $`(j,2j)`$ for $`j=Q/c`$. A repetition in order of increasing $`c`$ needs a previous $`c'`$ strictly between $`c/2`$ and $`c`$. Thus $`c\ge8`$ and $`\operatorname{lcm}(c,c')\ge40`$, the latter checked directly for $`c<40`$. In the single-lift case we can also insist on $`\gcd(c,n)=1`$.

Write $`N(j)`$ for the relaxed count of $`D`$ in $`(j,2j)`$. For $`j\ge500000`$,

```math
N(j)\le \frac j3\prod_{p\in\{2,5,11,17,23,29\}}(1-1/p)+64
  <0.11 j
```

by counting the integers one modulo three avoiding those six primes. Through smaller $`j\equiv2\bmod3`$ the [checker](check.py) finds

```math
\sum_j(100N(j)-11j)_+=6794.
```

Consequently for $`Q\ge500000`$,

```math
R_0\le 0.11 Q U(Q)+67.94.
```

Use $`U_n`$ in place of $`U`$ in the single-lift case. At smaller $`Q\equiv1\bmod3`$ we count the repetitions directly, allowing all $`c\mid Q`$ congruent to two modulo three. For each $`Q`$, take increasing $`c`$, so the $`j`$ decrease. The new overlap is exactly the part of $`(j,2j)`$ above the preceding left endpoint, or empty for the first interval. A sieve and prefix sums count the candidates in that part. The resulting upper bounds are $`0.04Q`$ throughout and $`0.03Q`$ if divisors $`c`$ divisible by seven are omitted. The latter omission is valid when $`h=1`$ since $`7\mid n`$. These are the estimates used in Section 7.

## 9. Joint exceptional counts

### Small totient ratios

Separate the primes $`7,13,19`$. For each squarefree $`a\mid7\cdot13\cdot19`$ put $`t_a=\varphi(a)/a`$. Group the points by $`\gcd(d,7\cdot13\cdot19)=a`$. Then $`P=t_a P_1`$, where $`P_1`$ uses primes beyond 19 only. For a positive integer $`r`$ put

```math
C_r=\frac1{1-2r/20000}
\prod_{\substack{19<p\le20000\\p\equiv1\bmod3\\p\ {\mathrm{prime}}}}
  \left(1+\frac{(p/(p-1))^r-1}{p}\right).
```

We use the following values of $`r`$.

```math
5,7,10,15,20,24,30,40,55,70,85,100,125,150,175,200,225,250,275.
```

For all sufficiently late indices

```math
\sum_{\substack{0<s(x)\le W\\a\mid d}} P_1^{-r}\le C_r W/a,
```

where $`P_1`$ always means the contribution of primes beyond 19. Indeed there are at most $`W/d'`$ points divisible by $`d'`$ for $`d'\mid n`$, by [the label count](../coprime-degrees/#4-counting-near-the-endpoint). A nondivisor $`a`$ gives an empty sum. Expand the product into nonnegative terms for squarefree divisors. All primes of $`n`$ up to the cutoff are eventually one modulo three. Beyond the cutoff the extra product is at most $`\exp(2r/20000)`$, since $`(p/(p-1))^r-1\le2r/(p-1)`$ and $`\sum_{p>20000}1/(p(p-1))\le1/20000`$. This gives the prefactor.

For $`sP\le L`$ and $`P\le u`$, sum $`P_1^{-r}\min(u,L/s)^r/t_a^r`$ on each part, a majorant for the desired indicator there. Partial summation gives an upper bound $`L C(u)`$ on the number of these points, with

```math
C(u)=\sum_a\min_r\left\{\frac{r C_r}{(r-1)a t_a}
  \left(\frac u{t_a}\right)^{r-1}\right\}.
```

Indeed the integral of $`\min(u,L/s)^r`$ over $`s>0`$ is $`L r u^{r-1}/(r-1)`$. In particular $`C(u)=o(1)`$ as $`u\to0`$. The checker gives the following strict upper bounds, with successive products rounded upwards on a grid of $`10^{-22}`$.

```math
\begin{array}{c|rrrrr}
  u&0.75&0.77&0.79&0.82&0.86\\
  10^5 C(u)<&114&530&1960&4230&24500
\end{array}
```

On the $`h`$ lifts of a fixed label each prime $`p\mid n`$ outside $`m`$ divides a proportion $`1/p`$, with independent divisibility. Thus the mean of $`1-\eta`$ is at most the sum of their reciprocal squares. Including the elementary tail $`1/20000`$ gives the stated bounds $`0.035`$ and $`0.014`$ when seven is excluded from the sum in the second case. With $`g=1`$ the proportion with $`P\le0.855`$ is at most $`1/7+14(0.855)^{50}<0.16`$. Here separate multiples of seven and use the same product calculation at $`r=50`$ with primes from 13 on, giving an upper bound of 14.

### The two sources of exceptional points

The [sixth moment argument](../coprime-degrees/type-iii.md#6-a-sixth-moment-of-divisors) gives

```math
\sum_{1\le v\le W}U(v)^6\le (0.19)^6 W.
```

At $`h>1`$, $`Ps\le11E`$ in the bounded type III case. At most $`11 C(0.75)E`$ points fail the totient cutoff. For the others $`Q\le 44E/(3h)`$, with at most $`h`$ lifts per $`Q`$. The total omitted proportion is at most

```math
11 C(0.75)+(44/3)(0.19)^6<0.018.
```

For $`h=1`$ the label $`s`$ determines $`x`$ and $`d=\gcd(s,n)`$. We exploit the joint estimate

```math
\sum_{\substack{s>0,\ sP\le L\\P\le u}} U_n(s)^6
  \le (0.166)^6 L C(u), \tag{13}
```

where the sum is over the points in the totient estimate. In its prefix calculation, insert $`U_n(s)^6`$. Each term in this sixth power asks for divisibility of $`s`$ by the least common multiple of six integers coprime to $`n`$. This condition is coprime to every divisibility condition from the Euler product and from $`a`$. Hence it costs at most the corresponding reciprocal factor in the prefix bound, by counting positive integers through $`W`$. This is exactly the expectation in the earlier sixth moment argument, now omitting all primes of $`n`$, in particular seven. Repeating [that computation](../coprime-degrees/type-iii.md#6-a-sixth-moment-of-divisors) with seven excluded, the norm of the product expression through 20000 is below $`0.165`$, and the bound $`0.001`$ for the tail is unchanged. This proves (13) by the same partial summation. With no restriction on $`P`$ we may also use the bound $`(0.166)^6 W`$ on $`s\le W`$.

In the five rows of the table in Section 7 call the endpoints $`u_i`$ and the bounds $`v_i`$, with $`1\le i\le5`$. Set $`c_i`$ equal to the displayed upper bound for $`C(u_i)`$, and $`c_6=1/u_5`$ using the unweighted moment for the last band. Since $`Ps\le8E`$, the total omitted proportion in this case is bounded above by

```math
8c_1+8\sum_{i=1}^5 c_{i+1}
(0.166/v_i)^6<0.018.
```

This completes the proof.

Run `python3 -IB check.py` in this directory. In addition to the bounds proved by exhaustive checks or rational arithmetic the program includes small examples of the discard and doubling arguments. These examples play no role in the proof.

OpenAI Codex and collaborating AI agents developed the proof and checks under human direction. The [project license](../../../LICENSE) covers the code and excludes the written mathematics.
