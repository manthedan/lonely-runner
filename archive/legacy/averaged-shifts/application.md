# Arbitrary masks and a remainder

[Main results and proof index](README.md)

## 1. Average first and second moments

Take the [outside winner count](../colored-factors/README.md#3-outside-counts) of a list $`W`$ with deterministic scaled error intervals for its speeds, elected in a prescribed containing list before restricting the intervals. Let $`X_N`$ denote the single count under the hypotheses of Theorem 2 there, or the ordered distinct pair count under the stronger hypotheses of Theorem 3 there. In particular the only additional hypothesis for singles is

```math
|W\cap\mathcal R_i(C)|=o_C(N)\quad\text{for every }i,C, \tag{1}
```

where $`C`$ is any fixed positive integer and

```math
\mathcal R_i(C)=
  \left\{\frac{a_i B_i j+h_i^T k}{s}\in\mathbb N:
|B_i j|+|k|\le C,\quad j\in\mathbb Z^{d_i},\
k\in\mathbb Z^{r_i},\quad 1\le s\le C,\ s\in\mathbb Z\right\}.
```

For any fixed bounded tests $`H_N,F_N`$ at the original time, in the sense of [Theorem A](README.md#1-the-averaged-shift-theorem), and arbitrary $`b_N>0`$, we have

```math
\int_{a_0}^{a_1}
\mathbb E_t\big[(X_N-\mathbb E X_N)
H_N(t)F_N(t+b_N u)\big]\,du=o(1). \tag{2}
```

Indeed the single counts have uniformly bounded second moment. The ordered distinct pair counts under the stated assumptions are uniformly integrable by [the triple estimate](../joint-moments/triples.md#2-uniform-integrability) with [the improved exponent](../ordered-slots/README.md#1-weighted-triples), as used in the single-time theorem. The single-time conditional identities give the required vanishing against all original-time tests, since the extra colors are allowed there. Thus (2) follows from Theorem A. For the uniformly integrable case use a uniform bound on the approximating tests and truncate the count when estimating the approximation errors by Cauchy–Schwarz. One first cuts off the tails to arbitrary accuracy, then chooses the approximation tolerance.

Formula (2) still holds with the count and its mean depending on $`u`$ if all the tested intervals are nested decreasing in $`u`$, or all nested increasing. Indeed use equal subdivisions with mesh $`d`$, freezing the intervals at left endpoints. At fixed subdivision the assertion applies on each subinterval. For the difference of counts the integrated $`L^1`$ cost is at most $`d`$ times the absolute difference of the two endpoint means, by monotonicity and telescoping. The same bound holds for the difference of means. These means are uniformly bounded, so we can send $`d`$ to zero. The same proof works on finitely many pieces with either monotonicity.

## 2. A family alternative

An almost cover is a sequence of lists $`V`$ of at most $`N`$ distinct positive integers with

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
(\|vt\|>1/N\text{ for every }v\in V)\longrightarrow0.
```

Here time is uniform and $`\|y\|`$ is distance to the nearest integer. At any rational center $`n/v`$ elect the smallest speed having that center in the full list. Let $`\omega_v`$ be the fraction of centers won by $`v`$ and put $`M_V(W)=2\sum_{v\in W}\omega_v/N`$ for a sublist $`W`$.

**Theorem B.** Partition an almost cover into $`W`$ and finitely or countably many parts $`U_i`$. Give each $`U_i`$ its own presentation subject to the [colored hypotheses](README.md#1-the-averaged-shift-theorem) on every finite subfamily. Suppose $`W`$ satisfies (1), the limits $`\rho_i=\lim |U_i|/N`$ exist, and

```math
\lim_{J\to\infty}\limsup_N \sum_{i>J}|U_i|/N=0,
  \qquad
  \lim_{C\to\infty}\limsup_N |U_i\setminus\mathcal R_i(C)|/N=0
  \quad\text{for every }i.
```

There is an absolute $`\delta>0`$ such that at least one of these statements holds.

* Some part has $`\rho_i>.51`$ and $`p_N(U_i)\to0`$.
* $`\liminf_N M_V(W)\ge1+\delta`$. In particular $`\liminf_N |W|/N\ge (1+\delta)/2`$.

The parts can have arbitrary selections within their windows, including on the nonzero layers.

**Proof.** Put $`F`$ for the event of missing every $`U_i`$, and $`F_u=F\cap(F-u)`$. From [the two-time comparison](../grid-remainder/comparison.md#2-two-times) use the count $`Z_u`$ of winning intervals of $`W`$ covering the two times $`t,t+u`$ with the same real center lift. For $`u\ge0`$ this uses the intervals $`[-1,1-Nvu]`$ interpreted as empty when necessary. Put $`M=M_V(W)`$ and $`S(u)=\sum_{v\in W}\omega_v\min(vu,2/N)`$. We have for every $`b=b_N>0`$

```math
\mathbb E_{u\in[b,2b]}\mathbb E_t
1_{F_u}\big(Z_u-M+S(u)\big)=o(1). \tag{3}
```

The original-time version at $`u=0`$ holds as well.

Indeed truncate the family to a fixed prefix and keep only the speeds in fixed windows there, at a cost in the probability of $`F_u`$ at most four times the omitted normalized mass. This can be made arbitrarily small by the hypotheses. After tracking each denominator separately the miss of any such retained part is read from finitely many chart colors and fixed levels up to arbitrarily small errors in probability. For example assign one representation to every retained label and color the chosen rational indices. Impose integrality of the vertical coordinate in the original integer basis by the level of the denominator. The vertical test $`|z|\le1`$ has Haar-null boundary. In compact charts there are only finitely many rational positions at the allowed denominators in the bounded physical window, and compact exhaustion costs arbitrarily little. Thus the miss is approximable by tests in Theorem A on every subsequence after extraction. The probability errors are unchanged by translating time, and all changes cost at most a constant times the square root of the errors in (3) by the distinct-center second moment. Formula (2) with nested intervals proves (3) since $`\mathbb E Z_u=M-S(u)`$. Use the original-time theorem for $`u=0`$.

Miss probabilities of any fixed finite set of parts differ by $`o(1)`$ from the product of their individual miss probabilities, by the same approximations and [joint independence](../colored-factors/README.md#2-joint-observations). If all $`\rho_i\le .51`$, the [common-start measure bound](../uniform-turnover/transfer.md#1-a-common-comparison) gives an absolute limiting lower bound $`p_*>0`$ on each miss probability, after deleting $`o(N)`$ possible excess terms. At most four parts have $`\rho_i\ge1/4`$. All others have limiting lower bound $`1-2\rho_i\ge\exp(-4\rho_i)`$. Thus using the finite products and then tightness gives

```math
\liminf\Pr(F)\ge p_*^4 e^{-4}=:\gamma.
```

On $`F`$ a winner from $`W`$ must hit except with probability $`o(1)`$. In particular the formula at zero forces $`M\ge1-o(1)`$. If instead some $`\rho_i>.51`$, then $`\limsup M<1`$, so that formula forces $`\Pr(F)\to0`$. The same product argument on the other parts gives $`p_N(U_i)\to0`$ in this case.

In the case of the lower bound $`\gamma`$, follow the two-time comparison with (3). Suppose $`M\le1+\delta`$ on a subsequence, with $`\delta>0`$ sufficiently small. If $`F_u`$ occurs then except with probability $`o(1)`$ a winner from $`W`$ hits at each of the two times. Unless $`Z_u>0`$, at least two such intervals change their membership, counting all real lifts. Let $`K`$ count changes of these winning intervals. Integrating this alternative and using (3) gives

```math
(S(b)-\delta)\mathbb E_u\Pr(F_u)
  \le \tfrac12\mathbb E_{u,t} K(K-1)+o(1)
  \qquad(u\text{ uniform in }[b,2b]).
```

The right-hand side is $`\ll S(b)^{1+1/10000}+o(1)`$ by [the retained-center estimate](../grid-remainder/comparison.md#2-two-times), equation (3) there. Thus the average in (3) here suffices throughout.

Fix $`J>2/\gamma`$ integral and choose $`b_0>0`$ with $`S(b_0)=2\delta`$, using continuity and $`S(2/N)=M`$. For each $`1\le j<J`$ take $`b=jb_0`$. We have $`2\delta\le S(b)\le2J\delta`$, hence for $`u`$ uniform on $`[b_0,2b_0]`$,

```math
\mathbb E_u\Pr(F_{ju})\ll(2J\delta)^{1/10000}+o(1).
```

For $`R=\sum_{j=0}^{J-1}1_F(t+ju)`$, the inequality $`R(R-1)\ge2(R-1)`$ now implies

```math
2(J\gamma-1)\le C J^2(2J\delta)^{1/10000}
```

for an absolute $`C`$. This is impossible for a sufficiently small absolute $`\delta`$. The theorem follows.

## 3. Given translated arithmetic progressions

Let $`k\ge1`$ be fixed. For arbitrary positive integer steps $`g_1,\ldots,g_k`$ and integral translates $`h_1,\ldots,h_k`$ put

```math
\begin{aligned}
  I_i(D)&=\{\ell:\max(g_i,g_\ell)/\gcd(g_i,g_\ell)\le D\},\\
  \mathcal A_i(D)&=\left\{\frac{g_i j+\sum_{\ell\in I_i(D)}h_\ell k_\ell}{s}
    \in\mathbb N:\ |j|\le DN,\ |k_\ell|\le D,\
    1\le s\le D,\ j,k_\ell,s\in\mathbb Z\right\},\\
  D_i(D)&=\{v\in\mathbb N:v\le D N g_i,\quad g_i/\gcd(g_i,v)\le D\}.
\end{aligned}
```

The index $`N`$ in the data is suppressed. Thus $`\mathcal A_i`$ uses the translates with step comparable to $`g_i`$ at the indicated bound. Write $`[x]=\{1,\ldots,\lfloor x\rfloor\}`$.

**Corollary.** Let $`V`$ almost cover. For fixed $`C>0`$ suppose

```math
\limsup M_V\left(V\setminus\bigcup_i(h_i+g_i[CN])\right)
  \le1+\delta/2,
```

with the absolute $`\delta`$ of Theorem B. In particular it suffices that the progressions together contain at least $`(1/2-\delta/4-o(1))N`$ speeds. Then for **every** $`D_N\to\infty`$

```math
\min_i p_N(V\cap\mathcal A_i(D_N))\to0. \tag{4}
```

On a further subsequence of every subsequence there is a fixed $`i`$ achieving convergence to zero in (4) with

```math
\liminf_N|V\cap D_i(D)|/N>0 \tag{5}
```

for some fixed finite $`D`$. The fraction in (5) need not equal the fraction used in (4).

**Proof.** Extract so that each step ratio is fixed or tends to infinity in reduced height. Group the steps by fixed ratios. In each group take the gcd $`g`$, so the steps in the group are fixed positive integer multiples of $`g`$. Take one horizontal presentation with $`B=1/N`$ and $`a=Ng`$ for this group. Distinct groups have noncomparable bases.

Process the translates $`H`$ of the group as in [the reduction to independent offsets](../mixed-shifts/affine.md#4-applying-the-proposition), starting with an empty offset column $`h`$. If

```math
sH=g j+h^T l,\qquad
s+|j|/N+|l|=O(1),\qquad s\ge1
```

has integral solutions along a subsequence, pass to it and retain a relation. Otherwise append $`H`$ to $`h`$. This preserves absence of nonzero relations of bounded scaled length, since a relation using the new offset would have the displayed form up to sign. This is exactly the [dimension-one requirement](../colored-factors/README.md#1-presentations), regardless of the number of offsets. There are only finitely many steps of extraction.

For fixed bounds the rational windows $`\mathcal R(C_0)`$ of this presentation and the $`\mathcal A_i(D)`$ at any representative $`i`$ of the group contain each other after fixed enlargements for all large $`N`$. Indeed a sufficiently large fixed bound in $`I_i`$ includes every index of the group, and each fixed bound eventually excludes every index outside it. A retained offset is an original translate, and replacing $`g`$ by $`g_i`$ only requires multiplying through by the fixed integer $`g_i/g`$. In the other direction substitute the finitely many relations for discarded translates and clear their bounded denominators. Every resulting horizontal numerator is $`O_D(N)`$ and all offset coefficients and denominators are bounded. In particular a single fixed window per group contains all the given positive speeds of its progressions.

At any fixed integer cutoff $`C_0`$ the $`\mathcal R(C_0)`$ of two groups with steps $`g,g'`$ intersect in $`o_{C_0}(N)`$ elements. Indeed fix the denominators and the layer coefficients. After multiplication by the product of the two denominators the spacing between distinct common values is at least $`\operatorname{lcm}(g,g')`$ and the overlap length is $`O_{C_0}(N\min(g,g'))`$. Now use separation and sum over the finitely many choices.

Take simultaneous limits of the normalized numbers of labels in every fixed window, including the $`D_i(D)`$ at integer $`D`$. Choose a cutoff $`C_N\to\infty`$ so slowly that the fractions in the $`\mathcal R(C_N)`$ converge to the increasing limits of the fixed-window fractions, their pairwise intersections still have size $`o(N)`$ and each $`\mathcal R(C_N)`$ lies in $`\mathcal A_i(D_N)`$ at its representative. Such a choice follows by diagonalization using the fixed enlargements above. Partition their union in $`V`$ among the groups arbitrarily on overlaps. These parts are tight as required by Theorem B, and their complement $`W`$ satisfies (1). It is eventually contained in the complement of the given progressions, so with the original election $`\limsup M_V(W)\le1+\delta/2`$.

By Theorem B one part $`U`$ of limiting density above $`.51`$ almost covers. This gives (4) at its representative. For (5), if every $`D_i(D)`$ at this representative had limiting density zero, then the zero-layer windows of its group would all have density zero in $`V`$. Indeed a positive value $`g j/s`$ from a fixed window is in some fixed $`D_i(D)`$ since $`g_i/g`$ is fixed. By tightness some fixed window carries more than half of $`N`$ labels of $`U`$. This contradicts [the zero-layer criterion](../mixed-shifts/affine.md#2-a-finite-family-of-presentations) applied to $`U`$ alone and this one presentation. This proves both assertions.

**Finite form.** Fix $`k,C`$ and $`\epsilon>0`$. There exist $`\eta>0`$, $`D<\infty`$ such that for all sufficiently large $`N`$, if $`p_N(V)<\eta`$ and the union of the given progressions contains at least $`(1/2-\delta/4)N`$ labels, then some $`i`$ satisfies

```math
p_N(V\cap\mathcal A_i(D))<\epsilon,\qquad
|V\cap D_i(D)|\ge\eta N.
```

Otherwise choose a failing sequence at $`\eta=1/j`$, $`D=j`$, $`N\to\infty`$ and apply (4) and (5) simultaneously. All elements of $`D_i(D)`$ are among the first $`O_D(N)`$ multiples of $`g_i/\gcd(g_i,\lfloor D\rfloor!)`$. Thus this formulation supplies a positive fraction on a linear grid with bounded step quotient, as well as coverage up to $`\epsilon`$ by the indicated rational windows. It makes the gain below half in [the positive-fraction result](../mixed-shifts/affine.md#1-arithmetic-progressions) absolute.
