# The bounded boundary when every prime is one modulo three

**AI-assisted computational preprint for independent review, 16 December 2026.** We use the notation and argument through [Section 6 of the main proof](README.md#6-a-growing-boundary-is-impossible). At the end of that section only a bounded number of exterior pairs remain. This supplement handles type III even with fixed small prime factors, provided seven is absent. We prove

```math
\gamma(A_n)=(n-1)/3
```

for all sufficiently large $`n`$ whose prime factors are all one modulo three and at least 13.

The key point is how to charge one imprimitive block size used several times. If a removed exterior pair has already used the cost of this block size, that pair itself forces another missing interior pair. Only repetitions cost anything extra. We bound their frequency by a sixth moment in Sections 5 and 6.

## 1. Local data

Assume a sequence of failures. Recall $`e=1`$, $`E>0`$ and $`H\le E`$, where $`H`$ counts missing interior pairs and $`E`$ counts the remaining exterior pairs. All remaining deviations $`s=hQ`$ are bounded by [localization](README.md#5-localization) and $`P\ge s^{-o(1)}`$. Thus $`h`$ is bounded too. We can pass to subsequences fixing bounded parameters. In this proof every assertion about bounded deviations holds for all sufficiently large indices of the sequence.

For a fixed remaining exterior $`x`$ take $`s=s(x)>0`$, $`d=\gcd(x,n)`$ and $`P=\varphi(d)/d`$. Use $`A(x)`$ for the number of ordered primitive completions with two interior points of negative deviations, and $`F(x)`$ for the number of nonprimitive partners at positive deviations through $`s`$. By [the count (5)](README.md#4-counting-near-the-endpoint),

```math
A(x)=\frac{Ps-\mathbf1_{g=1}\eta h}{3},\qquad
A(x)/2-F(x)=(P/2-1/3)s-2h/3+\mathbf1_{g=1}\eta h/2. \tag{1}
```

Here $`g=\gcd(Q,m)`$, and $`\eta=P`$ when $`g=1`$. Write $`b_0`$ for the number of primitive transitive members. Write $`b_1`$ for the number of imprimitive members less the number of discards. [Equation (4)](README.md#3-a-hypothetical-smaller-cover) gives

```math
E-H\ge (h+5)/6+b_0+b_1. \tag{2}
```

**Primitive members.** For fixed $`x`$, among primitive zero-sum triples containing $`x`$ with all deviations bounded by any one fixed constant, at most one unordered pair of partners can be explained by primitive members. We give the details because the use of a single exceptional pair matters.

We may take the least prime divisor fixed by [Section 7](README.md#7-the-bounded-boundary), so $`n`$ cannot be the square of a prime. In a projective possibility (3) of the main proof, $`r=2`$ is impossible as $`n`$ is odd and one modulo three. For the others $`q^i`$ is bounded by the exact relation in Section 5.1 of that proof, so there are only finitely many bases $`q`$ under consideration.

We use the finiteness of solutions to $`u+v=1`$ with $`u,v`$ rational numbers having prime factors from a fixed finite set, allowing signs and denominators. See [Beukers and Schlickewei, Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf#page=1). Distinct fixed bases $`q,q'`$ giving $`R_r(q)=R_{r'}(q')`$ require

```math
(q'-1)q^r-(q-1)(q')^{r'}=q'-q.
```

Dividing by the nonzero right side bounds the number of such coincidences. Also $`R_r(q)=p^a`$ for a fixed prime $`p`$ would give $`q^r-(q-1)p^a=1`$, again only finitely often. Thus for large indices we need consider either the isolated prime-power type or one projective representation of the degree.

For a fixed representation, distinct splits have disjoint sets of parts up to complementation, by the [argument for prime degree](../prime-normal-coverings/README.md#2-one-transitive-subgroup-at-a-time). Indeed $`i<r-i`$ and $`R_i+R_{r-i}`$ lies strictly between $`R_{r-i}`$ and $`R_{r-i+1}`$. Both individual parts are below $`n/2`$, and these sums are below $`n/2`$ except at $`i=1,q=2`$, where the complement is $`R_{r-1}`$ in that very split. Hence at most one type occurs with a part in $`[x]`$. The sign giving the fixed $`x`$ is unique. This proves the assertion, at a cost of at most $`b_0`$ over all counts involving this $`x`$. An ordered count of pairs divided by two loses at most one from that type.

**Imprimitive members.** For the $`A(x)`$ count, a partition of type (2) in the main proof must designate $`x`$. Its block size is $`d>1`$. As in [Section 8](README.md#8-a-divisor-count-in-type-i), for each contributing sign $`d\mid l`$ and $`h\mid s/d`$. The positive sizes of the two negative deviations are then $`j s/d,(d-j)s/d`$. Thus $`d\mid Q`$, and $`j\equiv2\bmod3`$ since $`Q/d\equiv1\bmod3`$. Exactly $`\varphi(d)/3`$ reduced residues $`j`$ have this property by inclusion-exclusion on divisors of $`d`$.

Let $`J`$ be an upper bound on the number of **ordered** completions thus explained. Take $`J=0`$ if $`d=1`$ or $`d\nmid Q`$. If $`h>1`$ we may always use $`J\le2Ps/(3h)`$ since $`d\le Q`$ in the remaining case. For $`h=1`$ there is at most one contributing sign. By the discard rule $`J=0`$ unless $`C_0=s/d\ge4`$, and always

```math
J\le Ps/(3C_0)\qquad (h=1,\ C_0=s/d).
```

Now pair $`x`$ with a remaining exterior $`y`$ of deviation $`0<s(y)\le s`$. We call this a cross pair. The point $`-x-y`$ has negative deviation $`-s-s(y)`$. If present, and if the triple is primitive and explained by an imprimitive member, its block size $`D>1`$ must satisfy

```math
Q=jC,\qquad s(y)/h=(D-j)C,\qquad
D/2<j<D,\quad (j,D)=1,\quad j,C\equiv2\bmod3. \tag{3}
```

Indeed the designated part has the only negative deviation. Reduce the ratio $`s:s(y)`$ using the exact relation of Section 5.1 in the main proof. As $`D\equiv1`$ and $`Q,s(y)/h\equiv1`$, this gives the stated congruences. Each possible positive deviation $`s(y)`$ determines $`j,D`$, and there is at most one actual partner for that deviation. The integer $`j`$ must divide $`x`$ or $`n-x`$ in positive representatives, and it cannot divide both since $`j\equiv2\bmod3`$. The sign and multiplier in the partition are therefore determined.

## 2. The two counts

Suppose $`x`$ is chosen with at most $`T`$ remaining exterior points of larger deviation. In the first count the $`A(x)`$ completions force at least $`(A(x)-J)/2`$ missing interior pairs before primitive member exceptions. In the second there are at least $`E-T-F(x)`$ primitive cross pairs. They give distinct required holes at negative deviations of absolute value greater than $`s`$, disjoint from the first count. Let $`R`$ be an allowance for imprimitive cross exceptions after any charges to $`b_1`$. We will justify the following inequality in each case,

```math
H\ge E-T+A(x)/2-F(x)-J/2-R-b_1-b_0.
```

The term $`b_0`$ is taken only once by Section 1. The two counts use different sign patterns of deviations, and a triple in the second has just one other part of positive deviation. Combining with (2) requires

```math
T\ge (h+5)/6 + A(x)/2-F(x)-J/2-R. \tag{4}
```

For localization of any individual exterior we also have

```math
E\ge H+b_0+(h+5)/6
  \ge (A(x)-J)/2+(h+5)/6. \tag{5}
```

## 3. More than one lift

Suppose $`h>1`$, so $`h\ge13`$. We may take $`R=(Q-1)/3`$ in (4), without using $`b_1`$. Indeed the other deviation in (3) is strictly smaller and determines the partner. Take $`R=0`$ if $`Q=13`$ or $`19`$ since neither has a divisor two modulo three.

For $`Q\ge4`$, (1) gives $`A(x)\ge Ps/4`$, so (5) gives $`sP\le11E`$ using $`J\le2Ps/(3h)`$. This also holds for $`Q=1`$ by $`h<6E`$. By [the prefix moment bound (8)](README.md#4-counting-near-the-endpoint) at most

```math
24(50/49)\cdot11(0.8)^{49} E <0.005 E
```

remaining points have $`P<0.8`$. Choose $`x`$ maximizing $`s`$ among the others. Use $`T\le0.005E`$ in (4). We have $`0.995E\le(s+2h)/3`$.

If $`Q=1`$, there are at least $`0.995 E>0.995h/6`$ choices at this label, and fewer than $`0.124 h`$ with $`P\le0.9`$ by (7) of the main proof. Choose $`P>0.9`$. Then $`F(x)<h/10`$ and $`J=R=0`$, contradicting (4).

For $`Q\ge4`$, $`T<s/300`$. We show that the right side of (4) exceeds $`s/250`$.

* For $`4\le Q<13`$, $`g=1`$ and $`J=0`$. By (1) the right side is at least $`s/15-h/10-s/39`$.
* For $`Q=13,19`$, the bound $`R=0`$ gives at least $`(0.8(1/2-1/39)-1/3-1/26)s`$.
* For $`Q\ge31`$, use $`R\le s/39`$, giving at least $`(0.8(1/2-1/39)-1/3-1/39-1/62)s`$.
* In the remaining range $`19<Q<31`$, the possible $`Q`$ are $`22,25,28`$. Here $`g=1`$ and $`J=0`$ since no prime one modulo three from 13 on divides $`Q`$. The first estimate applies. The same applies to $`Q=16`$.

These bounds contradict (4).

## 4. A single lift and the charge for one block size

Take $`h=1`$. Now $`d=\gcd(s,n)`$ and $`P=\varphi(d)/d`$. In (3), $`C=\gcd(s,s(y))`$ is coprime to $`n`$ by primitivity. In particular $`C\mid C_0=s/d`$. Also $`\gcd(s,D)=1`$, since $`s=jC`$ and $`(j,D)=1`$.

For each block size $`D`$ actually used to explain a cross exception we can pay for one such exception as follows.

* If no exterior of deviation $`D`$ was discarded, charge one member of that block size to $`b_1`$.
* Otherwise let $`y_0`$ be that discarded exterior. The extra cross pair $`x,y_0`$ is primitive since $`\gcd(s,D)=1`$. It has $`D<s`$, as $`D<2j`$ and $`C\ge2`$. No imprimitive member explains this pair. Such an explanation in (3) would need $`C=\gcd(s,D)=1`$, contrary to $`C\equiv2\bmod3`$. Thus it gives an additional required hole at deviation $`-s-D`$.

All these extra holes are distinct. The discarded partners were omitted in the original two counts, so there is no duplication. The allowance $`b_0`$ applies to both the extra and original holes collectively, since they continue to use the same fixed $`x`$. This proves (4) with $`R`$ the number of imprimitive cross exceptions in excess of the number of distinct block sizes used. In assigning exceptions, if a triple could have either kind of transitive explanation, choose just one.

The following two estimates, proved below, use

```math
U(s)=\sum_{\substack{c\mid s,\ c\ge8\\c\equiv2\bmod3}}1/c.
```

* If $`U(s)\le0.52`$, we may use $`R\le0.053s`$. Whenever $`R>0`$, necessarily $`C_0\ge40`$.
* For every real $`W\ge1`$,

```math
\sum_{1\le s\le W} U(s)^6\le(0.19)^6 W. \tag{6}
```

Equation (5) gives $`Ps\le8E`$ for every remaining exterior. Indeed for $`d>1`$ we have $`A=Ps/3`$ and $`J\le Ps/12`$, while for $`d=1`$ we have $`A=(s-1)/3`$ and $`J=0`$. By (8) of the main proof, then (6) with $`W=8E/0.83`$, the number of remaining exteriors failing $`P\ge0.83`$ or $`U(s)\le0.52`$ is at most

```math
\left(24\frac{50}{49}\cdot8(0.83)^{49}
  +\frac8{0.83}\left(\frac{19}{52}\right)^6\right)E<0.045E.
```

Here every positive deviation occurs at most once. Choose $`x`$ of largest deviation among the others, so $`0.955E\le(s+2)/3`$. We can use $`T\le0.045E<0.016(s+2)`$.

By (1), $`A/2-F\ge (P/2-1/3)s-2/3`$. If $`R=0`$ we have $`J/2\le Ps/24`$. Otherwise $`J/2\le Ps/240`$ since $`C_0\ge40`$. Thus in (4) the right side is at least

```math
\frac13+\left(0.83\left(\frac12-\frac1{240}\right)-\frac13-0.053\right)s
  >\frac13+\frac{s}{40}.
```

In the case $`R=0`$ use $`0.83(1/2-1/24)-1/3`$ for the larger coefficient. This contradicts the bound on $`T`$.

## 5. Counting repeated block sizes

For each $`C\mid C_0`$ with $`C\equiv2\bmod3`$, the candidate block sizes $`D`$ lie strictly between $`j=s/C`$ and $`2j`$ by (3). For fixed $`D,C`$ there is at most one partner. Count these intervals in order of increasing $`C`$. A repeated block size requires an earlier $`C'`$ with $`C/2<C'<C`$. The first possible $`C`$ is 8. Also $`\operatorname{lcm}(C',C)\ge40`$ as checked for $`C<40`$ by direct enumeration. Hence $`C_0\ge40`$ if there is any repetition.

Let $`N(j)`$ count the integers $`D\in(j,2j)`$ all of whose prime factors are one modulo three and at least 13. For $`j\ge10000`$ we have $`N(j)\le j/10`$. Indeed require residue one modulo three and avoid divisibility by $`2,5,7,11,17,23`$. Inclusion-exclusion gives at most

```math
\frac{256}{2737}j+64\le j/10.
```

The [checker](check.py) verifies

```math
\sum_{\substack{j<10000\\j\equiv2\bmod3}}
(10N(j)-j)_+=156.
```

Thus for $`s\ge20000`$,

```math
R\le\sum_{\substack{C\mid s,\ C\ge8\\C\equiv2\bmod3}}N(s/C)
  \le0.1s\,U(s)+15.6.
```

For $`U(s)\le0.52`$ this is at most $`0.053s`$.

For $`s<20000`$, $`s\equiv1\bmod3`$, the checker bounds repetitions directly using **all** $`j\mid s`$, $`j\equiv2\bmod3`$. Adding candidate intervals cannot decrease the number of excess occurrences. Now use increasing $`j`$. The overlap of $`(j,2j)`$ with the previous union is exactly its part through the largest earlier upper endpoint, with the endpoints immaterial since $`2j`$ is even. A prefix sum counts the permitted integers. The resulting bound is at most $`0.026s`$ throughout.

## 6. A sixth moment of divisors

For each prime $`p\ne3`$ take independent random variables $`V_p`$ with $`\Pr(V_p\ge a)=p^{-a}`$ at integers $`a\ge0`$. Say $`c`$ occurs if $`3\nmid c`$ and $`v_p(c)\le V_p`$ for every prime dividing $`c`$. Define $`U`$ as the sum of $`1/c`$ over occurring $`c\ge8`$ congruent to two modulo three. In expanding $`U^6`$ the joint probability for any six divisors is the reciprocal of their least common multiple. The number of positive multiples of this least common multiple through $`W`$ is at most $`W`$ times that reciprocal. By nonnegativity this gives

```math
\sum_{s\le W} U(s)^6\le W\,\mathbb E U^6.
```

Take $`K=20000`$ and let $`\chi`$ be the nonprincipal character modulo three. Use the two finite products over primes $`p\ne3`$ through $`K`$,

```math
A_*=\prod_p \sum_{j=0}^{V_p} p^{-j},\qquad
B_*=\prod_p \sum_{j=0}^{V_p} \chi(p)^j p^{-j}.
```

The part of $`U`$ with no prime factor above $`K`$ is

```math
U_*=\tfrac12(A_*-B_*)-\tfrac12\mathbf1_{V_2>0}
  -\tfrac15\mathbf1_{V_5>0}.
```

The finite computation in [check.py](check.py) proves

```math
\mathbb E U_*^6 < (0.189)^6,\qquad
\mathbb E A_*^6 <28. \tag{7}
```

Expand the sixth power by the multinomial theorem. For powers $`a,b`$ of the two products use independence and multiply local expectations. At two or five require $`V_p>0`$ if its indicator appears with any positive exponent. At each prime sum with probabilities $`(p-1)/p^{j+1}`$ until the first omitted $`j`$ has $`p^j\ge10^{22}`$. Both local factors are positive and at most two, so the omitted expectation is at most $`64/10^{22}`$. The checker rounds each included term down to a multiple of $`10^{-22}`$, adds a rounding unit per term and the tail for the upper endpoint, then rounds the successive products outwards. It takes the correct endpoint for the sign of each term in the expansion.

Finally

```math
0\le U-U_*\le A_*(\exp Z-1),\qquad
Z=\sum_{p>K}\frac{\mathbf1_{V_p>0}}{p-1}.
```

Indeed the product for the additional primes is bounded by $`\exp Z`$. By independence and $`\exp t-1\le2t`$ on $`[0,1]`$,

```math
\mathbb E\exp(KZ)\le\exp\left(\sum_{p>K}\frac{2K}{p(p-1)}\right)
  \le\exp(2)<8.
```

Using $`(\exp Z-1)^6\le Z^6\exp(6Z)\le 720\exp(KZ)/(K-6)^6`$ and independence of $`A_*`$ and $`Z`$ gives

```math
\|U-U_*\|_6\le\frac{(28\cdot720\cdot8)^{1/6}}{K-6}<0.001.
```

The triangle inequality proves (6) and completes the proof.

## Replay

Run `python3 -IB check.py` in this directory. The checker uses only Python's standard library, integer arithmetic and rational arithmetic. It checks the finite moments, the block-size counts and numerical margins. The reduction to those estimates is a written proof.

OpenAI Codex and collaborating AI agents developed the argument under human direction. The [repository license](../../../LICENSE) covers the code and excludes the written mathematics.
