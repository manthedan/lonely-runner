# A Fourier direction of order divisible by 49

[Main results and proof index](../README.md)

This is the analogue of the [projection theorem](../axis/hidden/README.md) for a character whose order is divisible by $`49`$. The active rows have only two or three points. A pair with a missing middle point creates an extra possible triangle error. The six ways to extend the triangle with a fourth vertex rule out this error.

## 1. Statements

Normalize measures and Fourier coefficients by group order. Write $`G=\mathbb Z/n`$ and $`A=-A\subseteq G`$. A triple $`x,y,x+y`$ is primitive if $`\gcd(x,y,n)=1`$. Take a character $`\chi`$ whose order is divisible by $`7^a`$ but not $`7^{a+1}`$, where $`a\ge2`$.

* **Finite case.** Suppose all prime factors of $`n`$ are one modulo three, $`A`$ contains no primitive triple and $`|\widehat{1_A}(\chi)|\ge.14`$. Then $`|A|\le(n-1)/3`$.
* **Sequential case.** Suppose $`n\to\infty`$ with three and each fixed prime two modulo three eventually absent. Assume $`\mu A\ge1/3-o(1)`$ and the number of primitive triples in $`A`$ is $`o(n^2)`$. If $`\liminf|\widehat{1_A}(\chi)|\ge.14`$, then $`A`$ differs by $`o(n)`$ points from the pullback of the open middle third along a cyclic quotient of order tending to infinity. This order has seven-adic valuation $`a`$, which may vary along the sequence.

In the finite case suppose to the contrary that $`\mu A\ge1/3`$. In the sequential case apply [primitive removal](../../coprime-finite-primes/primitive-removal.md) and intersect with negatives, removing $`o(n)`$ points to exclude all primitive triples. As in the projection theorem we may pass to subsequences for scalar limits and use limiting weak inequalities. All strict estimates have slack.

Let $`G_0`$ be obtained by quotienting out the subgroup of order $`7^{\nu_7(n)-a}`$, so $`\chi`$ factors through $`G_0`$. Let $`H`$ be the quotient of $`G_0`$ by its subgroup of order seven. All prime tests remain visible on $`H`$. Use the [threshold notation](../axis/hidden/project.md). Thus $`B_x(t)`$ on label $`x\in H`$ consists of the columns above $`x`$ in $`G_0`$ whose density in the original group is **strictly greater** than $`t`$. Write $`r=r(x,t)=|B_x(t)|`$. Expectations without a prime are over a uniform label and an independent uniform $`t\in[0,1]`$. In additive relations on rows we use actual lifts to $`G_0`$, so any carry is included.

## 2. Seven ranks

Put

```math
x_i=\Pr(r\ge i+1)\quad(0\le i\le6),\qquad
M=\sum_i x_i\ge7/3,\qquad T_j=\mathbb E(r-2-j)_+.
```

Then

```math
.14\le\sum_{i=0}^6 x_i
  \frac{\sin(\pi(i+1)/7)-\sin(\pi i/7)}{7\sin(\pi/7)}
  \le F=\frac{5x_0+5x_1+3x_2-2x_4-4x_5-5x_6}{35}.
```

Indeed use (3) of [the rank profile](../axis/profile.md) on the threshold representation. With $`c=\cos(\pi/7)`$ the first three numerators after dividing by $`\sin(\pi/7)`$ are $`1,2c-1,4c^2-2c-1`$. Use $`.900<c<.902`$ by the alternating series, so the latter two are in $`(.8,1)`$ and $`(.4,.6)`$. The remaining entries follow by antisymmetry.

Here is the rank test. Let $`l`$ be the number of entries at least $`1/5`$. It is at least two since $`1+6/5<7/3`$. For $`0\le i\le j\le k\le6`$ with $`i+j+k\ge6`$ and $`j<l`$, write $`ijk`$ for the following inequality.

```math
\begin{cases}
  x_i+x_j+x_k\le7/6 & k<l,\\
  x_i+x_j+(31/6)x_k\le2 & k\ge l.
\end{cases} \tag{1}
```

Indeed the row-size cutoff is now eight, since a primitive triangle on $`H`$ allows no zero-sum at all. For the three top sets of sizes $`i+1,j+1,k+1`$, Cauchy–Davenport gives a prescribed sum since their sizes add to at least nine. Apply the hidden-digit rank comparison at their lowest densities, then the averaging over all labels from [Sections 1–2 of the profile](../axis/profile.md). This gives its estimate (4) and hence (5), with no change to the seven-label certificate. The functions are nested and even. The limiting argument also permits equality at the threshold $`1/5`$, since one can first take limits of all the folded means before applying the certificate.

We give the complete short linear combinations proving $`T_1<.546`$. Set $`m=-M\le-7/3`$, $`d=x_l\le1/5`$ when $`l<7`$, and $`e=-x_{l-1}\le-1/5`$. Each line uses the listed inequalities with the given multipliers divided by the common denominator in the second column. The left side after addition is the quantity in the third column.

| $`l`$ | Denominator | Left side | Inequalities and numerators |
| --- | ---: | --- | --- |
| 2 | 13 | $`T_1`$ | $`31(x_3-x_2\le0),18m,49d,6(006),6(015),6(114)`$ |
| 3 | 11 | $`T_1`$ | $`20m,6(006),6(015),2(024),4(114),6(123),4(222)`$ |
| 4 | 31 | $`M`$ | $`8e,6(006),6(015),6(024),7(033),25(123)`$ |
| 5 | 5040 | $`F`$ | $`4254m,3678d,684(006),1479(024),2127(033),2487(114),1069(222)`$ |
| 6 | 8190 | $`F`$ | $`2162m,192(006),1226(015),641(024),1081(033),1053(114),741(222)`$ |
| 7 | 210 | $`F`$ | $`26m,31e,27(006),2(015),14(114),26(123),6(222)`$ |

For the first two lines the bounds are less than $`.293`$ and $`.546`$. The third gives $`M<2.315`$, and the last three give $`F<.107`$, contradictions.

## 3. The tail and the common direction

Let $`\gamma_x=\sum_{p\mid\gcd(x,|H|)}1/p`$ over primes and let $`\gamma'_x`$ omit seven. For $`j=4,5`$ let $`d_j`$ be the probability that the support $`B_x(0)`$ has size at least $`j`$. A marker of size $`j`$ at $`x`$ pairs the rows at $`(y,t)`$ and $`(-x-y,1-t)`$ for all partners $`y`$ of $`x`$, meaning $`\gcd(x,y,|H|)=1`$. The [complementary thresholds](../axis/hidden/project.md#2-complementary-thresholds-and-the-excess-estimate) exclude every zero-sum with the marker, so the two sizes trimmed at any $`2\le u\le 8-j`$ sum to at most $`8-j`$, also for an empty row. Thus

```math
7/3-T_{u-2}\ \le\ \mathbb E\min(r,u)
\ \le\ (8-j)/2+\big(u-(8-j)/2\big)\gamma_x.
```

The following table uses the reciprocal tails of [the marker lemma](../axis/marker.md) with no omitted prime. In particular $`T_2\le3d_5`$, $`T_1\le d_4+T_2`$. The fourth column gives a strict lower bound on the required $`\gamma_x`$ and the fifth an upper bound on $`d_j`$.

| $`j`$ | $`u`$ | Upper bound on $`T_{u-2}`$ | Threshold | Tail |
| --- | --- | --- | --- | --- |
| 5 | 3 | .546 | .19 | .019 |
| 4 | 4 | .057 | .136 | .144 |
| 5 | 3 | .201 | .40 | $`10^{-11}`$ |
| 4 | 4 | $`3\cdot10^{-11}`$ | .16 | .033 |
| 4 | 3 | .0331 | .30 | .00005 |
| 4 | 3 | .000051 | .33 | .000002 |

In particular $`T_1<10^{-5}`$. Put

```math
D=\mathbb E(2-r)_+,\qquad Y=\Pr(r\ge3).
```

Then $`Y\ge1/3+D-.00002`$. By the [difference estimate](../axis/small/geometry.md#1-difference-ranks), applied to the third-largest column density in each row,

```math
Y\le5/13,\qquad D<.0513. \tag{2}
```

For the last bound use $`D\le5/13-1/3+T_1+o(1)`$ with $`T_1<10^{-5}`$. Three sets of size three on a primitive triangle contain a zero-sum, so the three corresponding densities obey the $`L_{13}`$ inequality on partners. The argument is exactly the repeated case of [projection, Section 3](../axis/hidden/project.md#3-orientation).

As before call $`x`$ admissible when $`\gamma'_x\le.145`$ off the multiples of seven and $`\gamma'_x\le.087`$ on them. The excluded density is below $`.0032`$. Every admissible label has $`\gamma_x<.23`$. We now choose a coordinate step on the subgroup of order seven for which **every admissible support lies in three consecutive positions**.

Choose $`x_0`$ with support size at least three and $`\gamma_{x_0}\le.025`$, possible since the excluded probability for the latter condition is below $`.311`$. For any admissible $`x`$ there is a common $`y,t`$ with

```math
r(y,t)\ge3,\qquad r(-x-y,1-t)\ge2,\qquad r(-x_0-y,1-t)\ge2,
```

and $`y`$ a partner of both labels, because $`Y-2D-.23-.025>0`$. With the marker at $`x_0`$ take three of its columns and three from the first row. Their sumset has size at most five. Hence both are progressions of the same step up to sign. This small equality case follows directly in $`\mathbf F_7`$. A nonprogression of size three has all six nonzero differences once, so its three translates have union of size at least six. Two progressions of different steps also give at least six, by checking the steps $`1,2`$ and $`1,3`$. Fix the chosen triple at $`x_0`$, so that the step is fixed. The sum of the marker at $`x`$ with the same progression at $`y`$ again has size at most five. Two positions separated by three in the marker would give six. Thus it lies in a three-position interval, as asserted.

## 4. A triangle of rows with middle points missing

Introduce the [auxiliary coordinate](../axis/hidden/angles.md#2-simple-visible-prime)

```math
C=N^{-1}\mathbb Z/\mathbb Z,\qquad
T(\theta)=1-\frac{13}{7}\|\theta\|,\qquad R_{x,\theta}=B_x(T(\theta))
```

for an arbitrarily large odd prime $`N`$ coprime to $`n`$. Use only the original tests on $`H`$, and take $`\theta`$ uniform on $`C`$. On any primitive triangle of labels in $`H\times C`$, the corresponding rows admit no zero-sum in $`G_0\times C`$. Indeed the thresholds sum to at least $`8/7`$ and Kneser's theorem on the hidden seven-group gives the exclusion, as in the linked argument. If the hidden group is trivial it is immediate. Write $`R(v)`$ for the row of $`v\in H\times C`$ and set

```math
A_0(v)=(2-|R(v)|)_+,\qquad
\mathbb E' A_0\le(14/13)D+o(1).
```

Here $`\mathbb E'`$ uses the new thresholds. Uniformly on each label the threshold law approaches uniform measure on $`[1/14,1]`$ on interval tests. Errors from this discretization can be made arbitrarily small at every fixed input.

Retain the set $`S`$ of admissible augmented labels with $`|R|\ge2`$. Then $`\delta=\Pr(v\notin S)<(14/13)D+.0033<.059`$. Write $`J\subset S`$ for the labels with $`|R|=3`$. The interval of discarded thresholds has length $`1/14`$, so

```math
\mu J\ge (14Y-1)/13-.0033>.2787+(14/13)D. \tag{3}
```

Every row on $`S`$ is a consecutive pair, a consecutive triple or a pair of endpoints with the middle missing. Call the last shape a hole.

We use the centers and representatives of [the center lemma](../axis/center.md#1-triangle-errors), with $`p=7`$. On any primitive triangle $`x_1+x_2+x_3=0`$ in $`S`$, take lifts adding to zero and let $`E`$ be the principal representative modulo seven of the sum of row centers minus $`3\cdot7/2`$. At a tie use either sign for now. If $`w_i`$ are the spans and $`m`$ the negative sum of initial positions modulo seven, then

```math
E\equiv (w_1+w_2+w_3)/2-m-7/2\pmod7.
```

Unless all three rows are holes, the sums of the three offset sets fill the integer interval from zero through $`w_1+w_2+w_3`$. Avoidance gives $`|E|\le1`$. For three holes the offset sumset is $`\{0,2,4,6\}`$. The options $`m=1,5`$ give $`|E|=1.5`$. It remains to exclude $`m=3`$, where the three actual midpoints add to zero in the lifted group.

Assume this last case. Fix lifts of the three increments at their actual midpoints, so that each of the three hole rows becomes $`\{-1,1\}`$ on its corresponding edge. Take $`y`$ uniform in $`H\times C`$. Make a bipartite graph on three left and three right indices, using the six edges $`(i,j)`$ with $`i\ne j`$. Keep the edge if each of the pairs

```math
(y,x_i),\qquad (y,x_j),\qquad(y+x_i,x_k),
  \qquad\{i,j,k\}=\{1,2,3\},
```

is primitive on $`H`$. The last condition is unchanged with $`y-x_j`$ in place of $`y+x_i`$.

For $`y\in J`$ and a kept edge, in coordinates transported along the fixed lifts, any two of the rows at

```math
y,\quad y+x_i,\quad y-x_j
```

avoid differences $`1`$ and $`-1`$. This follows by applying zero-sum avoidance with one of the three hole rows, using symmetry. No membership in $`S`$ is required for the latter two labels. Since $`R(y)`$ is a consecutive triple, the other two rows are subsets of the **same pair** of consecutive positions. If both are nonempty they must be the same singleton. Hence

```math
A_0(y+x_i)+A_0(y-x_j)\ge2.
```

If $`b(y)`$ denotes the maximum matching size, summing over a matching, then over $`y`$, gives

```math
\mathbb E'[1_J(y)b(y)]\le 3\mathbb E' A_0. \tag{4}
```

For each $`i`$ let $`\mathcal P_i`$ be the primes dividing the label $`x_i`$ and $`|H|`$, and put $`b_i=\sum_{p\in\mathcal P_i}1/p`$. The three prime sets are disjoint by primitivity. Say that $`B_i`$ occurs if $`y=0`$ at some prime of $`\mathcal P_i`$. For the two edges missing index $`i`$, write $`C_i^+,C_i^-`$ for failure of the third test in the two cyclic orientations of the graph. At each prime of $`\mathcal P_i`$ this excludes one of two opposite **nonzero** residues of $`y`$, distinct since the prime is odd.

Put $`u=\sum_{i<j} b_i b_j`$ and $`v=\sum_i (b_i^2-\sum_{p\in\mathcal P_i}p^{-2})`$. We have

```math
\mathbb E'(2-b(y))_+\le 2(u+v+u^2). \tag{5}
```

Indeed the probability of at least two $`B_i`$ is at most $`u`$ by independence across prime sets. If only $`B_i`$ occurs, the two edges missing $`i`$ are a matching unless affected by $`C_i^\pm`$. Each lost edge costs at most one, and a simultaneous $`B_i,C_i^\pm`$ requires two different primes, giving total cost at most $`2v`$. When none of the $`B_i`$ occurs, each cyclic orientation gives a three-edge matching before its third tests. A matching number below two requires at least two failed $`C_i^+`$ and at least two failed $`C_j^-`$. These four failures have to use distinct primes. Summing their joint probabilities over all choices of two indices in each orientation gives at most $`u^2`$ by the Chinese remainder theorem. This proves (5).

By admissibility, renumbering the indices if necessary, we can bound $`b_1,b_2`$ by $`.145`$ and $`b_3`$ by $`.23`$. In $`v`$ the third contribution is at most $`.23^2-1/49`$ if $`7\in\mathcal P_3`$, and at most $`.145^2`$ otherwise. Thus $`u<.088`$ and $`v<.075`$, giving $`2(u+v+u^2)<.342`$. But (3)–(5) give, with $`d=14D/13`$,

```math
3d+o(1)\ge 2(.2787+d)-.342,
```

impossible since $`d<.056`$. This excludes $`m=3`$.

## 5. The character

We now have $`|E|\le1.5`$ on every regular triangle. The alternating sum on a tetrahedron vanishes modulo seven and has magnitude at most six, so it vanishes over the reals. Apply [the harmonic argument and extension](../axis/center.md#2-a-real-function-on-increments) on $`H\times C`$ with prime tests only on $`H`$. Its two numerical conditions hold since

```math
18\delta+4\cdot.52<4,\qquad 4\delta<.35.
```

The resulting homomorphism on $`G_0\times C`$ to $`\mathbb R/7\mathbb Z`$ takes value one on the chosen vertical step, with the real endpoint lifts in (4)–(5) of that proof. It can be chosen independent of the auxiliary coordinate. Indeed reflect the real solution of the triangle equations by $`\theta\mapsto-\theta`$ and average it with its reflection before reducing modulo seven. All rows, centers and triangle errors are invariant under that reflection. The extended homomorphism has the same invariance by its formula on decompositions, so vanishes on the odd-order group $`C`$.

The [angular estimate](angles.md) gives the hypotheses of the [common vacancy argument](../all-primes/vacancy.md), completing both proofs. Run [the checker](check.py) for the rank, tail, shape and matching calculations.
