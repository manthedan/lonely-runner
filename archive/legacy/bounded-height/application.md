# From finite residue weights to the runner bound

Throughout write $`N`$ for the number of runners including the observer. We use the [finite question and definition of feasibility](README.md), the [row tests](rows.md) and the [branching theorem](branching.md).

## 1. Statements

Let $`C=7/3=2+c`$, $`c=1/3`$. Take a sequence $`N\to\infty`$ and sets $`V_N`$ of at most $`N`$ distinct positive integers, with $`o(N)`$ outside $`[1,CN]`$. Suppose

```math
D_N(V_N)=|\{t\in\mathbb R/\mathbb Z:\|vt\|>1/N\text{ for every }v\in V_N\}|
  \longrightarrow0.
```

Discard the outliers. This changes $`D_N`$ by $`o(1)`$ since each discarded speed costs at most $`2/N`$. Stability will mean

```math
\min_{g=1,2}|V_N\triangle g\{1,\ldots,N-1\}|=o(N).
\tag{1}
```

It is unchanged by restoring the outliers.

Take the positive-list Fourier compactification of [Appendix A](branching.md), on a subsequence. The properties used here are stated in [Section 4 of the row argument](rows.md). Write its density as $`F`$ on

```math
\mathcal X\times Y,\qquad
\mathcal X=\mathbb R\times\mathbb Z_2\times\mathbb Z_3\times K,\qquad
Y=\prod_{p\ge5}\mathbb Z_p.
```

All prime-indexed products and sums are over primes. Integrals use Lebesgue measure in the real variable and normalized Haar measure on compact groups. We have $`0\le F\le1`$, real support in $`[0,C]`$ and $`\int F\le1`$. No restrictions below apply to the $`\mathcal X`$ coordinates.

**Theorem B.** Fix $`m`$ prime to six, put $`G=\mathbb Z/m`$, and suppose for every family $`|E_k|=k`$, $`1\le k\le m`$, there are feasible laws with uniform average and with $`w_m(G^\times)>0`$. Suppose $`F`$ depends on $`Y`$ only through

* the residue in $`G`$, and
* the set of primes $`p\ge5`$, $`p\nmid m`$ at which the coordinate vanishes modulo $`p`$.

Then (1) holds along this subsequence. In particular the conclusion holds for either $`m=25`$ or $`m=35`$ by the [first](order25/) and [second](order35/) finite theorems.

The hypothesis permits joint dependence on all the listed data and fractional values of $`F`$. For example, if the coarse limiting density on the permitted data alone is binary, it agrees almost everywhere with any refinement, since $`0\le F\le1`$. In general taking conditional means over unseen labels can lose information.

**Theorem C.** If [Conjecture F](README.md) holds, then (1) holds without any hypothesis on the limiting density.

For either stability conclusion, with $`|V_N|=N-1`$ the original sets eventually have clearance at least $`1/N`$ by [the replacement theorem](replacement.md), including the unrestricted insertions. To deduce the exact bound in a class of sequences it suffices that every sequence of failures has a subsequence satisfying the hypotheses, since a failure has $`D_N=0`$. In Theorem C every sequence has a subsequence admitting the compactification, and a subsequence staying a positive normalized distance from both templates would contradict the proof.

## 2. A row inequality for missing residues

We first prove Theorem B. Independently at each prime $`p\ge5`$ not dividing $`m`$, put the prime in one of four sets $`S_1,\ldots,S_4`$ with probability $`1/p`$ per choice, leaving it unassigned with probability $`1-4/p`$. The sets are disjoint. Write $`F_{k,r}`$ on $`\mathcal X`$ for the profile obtained with set $`S_k`$ and residue $`r\in G`$. For a nonempty index set $`J`$ and probability law $`w`$ on $`G`$ use

```math
F_{J,w}=|J|^{-1}\sum_{k\in J}\sum_{r\in G}w(r) F_{k,r}.
```

A single index denotes a singleton. A missing law subscript means the uniform law. For any such averaged profile $`f`$ put

```math
\begin{aligned}
  M(f)&=\int f,\qquad H(f)=3\int_{2<v<C,\ v\in U_6} f(v)\,dv,\\
  T(f)&=3(1-M(f))+H(f),\\
  Z(f;q,d)&=\int_{d<j<2d,\ 0<\nu_2(j)\in2\mathbb Z} f(q-j)\,dj.
\end{aligned}
```

Write $`M_{J,w}, H_{J,w},T_{J,w},Z_{J,w}(q,d)`$ accordingly. Here and below inequalities on a label compare its real coordinate. The condition $`U_6`$ means a unit at both two and three.

Fix the denominator index $`l`$, with $`J`$ the remaining three indices. At $`q\in\mathcal X`$ with real coordinate $`Q=2+d`$, $`0<d<c`$ and $`q\in U_6`$, put

```math
E(q)=\{r:F_{l,r}(q)<1\}.
```

For almost every sampled tuple and almost every such $`q`$, every $`w`$ feasible at any nonempty subset of $`E(q)`$ satisfies

```math
d\ge T_{J,w}+3Z_{J,w}(q,d). \tag{2}
```

We also obtain $`c\ge T_{J,w}`$ for every law feasible at $`G`$, retaining any uniform lower bound on the saving as $`d`$ tends to $`c`$ from above. The proof occupies Sections 2 and 3.

### Transfer from the integer tests

Take a permutation $`(k_1,k_2,k_3)`$ of $`J`$, assigned to the positions

```math
h,\qquad q-h,\qquad q-2h.
```

Use the same index on a multiple by two or three. At modulus $`m`$ these positions have residues $`a,b,b-a`$, and $`q`$ has residue $`a+b`$. Require $`a+b\in E(q)`$ and $`\gcd(a,b,m)=1`$.

We will use implications between individual densities obtained from [Section 4 of the row argument](rows.md). They transfer to the sampled tuples simultaneously for all compatible residue pairs and permutations. Indeed at primes dividing $`m`$ the specified residues of $`h`$ and $`q-h`$ have positive probability and ensure primitivity there. At other primes $`p\ge5`$, the four forms including $`q`$ are distinct projectively modulo $`p`$. For a Haar pair of labels, the chance just one specified form vanishes modulo $`p`$ is $`(p-1)/p^2`$, and all four vanish with probability $`1/p^2`$. The remaining probability $`1-4(p-1)/p^2-1/p^2`$ is positive. The four sampled sets give probabilities $`1/p`$ for each singleton and $`1-4/p`$ for none. Every sampled pattern has a primitive pair and the total variation distance per prime is $`O(p^{-2})`$. Replacing only finitely many factors gives absolute continuity with respect to the distribution of the four Haar divisibility patterns. These finite replacements converge to our law in total variation by the summable tail bound. This proves absolute continuity for the infinite product as well. At two and three $`q`$ itself is a unit. Single-position tests transfer by the individual marginals. Extra marks used in deriving the implications need no dependence hypothesis because they disappear before this transfer.

### The two deficits

Let $`x`$ be the real coordinate of $`h`$ and take $`d<x<Q/2`$. Use the ordinary candidates $`h,q-h`$ of the [row tests](rows.md) and the following extra positions.

* For $`x<1`$ add $`3h`$ to the first direction if $`1-d<x<C/3`$, and $`2(q-h)`$ to the second if $`2(Q-x)\le C`$.
* For $`x>1`$ add one predetermined member of $`2h,2(q-h)`$ which is not divisible by three, in its own direction. The terminal position $`q-2h`$ will be counted separately.

At most one of the directions has an extra position. Write $`\alpha_a`$ for the positive part of one minus the sum of the first-direction densities, with index $`k_1`$ and residue $`a`$ at $`h`$. Use the appropriately multiplied residue at an extra position. Define $`\beta_b`$ similarly in the second direction with index $`k_2`$.

For compatible $`a,b`$ with $`\alpha_a,\beta_b>0`$, the following inequalities hold almost everywhere.

```math
\begin{aligned}
  F_{k_1,2a}(2h)&\ge\alpha_a &&(x<1),\\
  F_{k_3,b-a}(q-2h)&\ge\max(\alpha_a,\beta_b) &&(x<1\text{ or } x>1).
\end{aligned} \tag{3}
```

To see this in the original joint law, condition on the absence of $`q`$. This event has positive conditional probability. Let $`A_0,B_0`$ be the events of absence of all candidates within the first and second directions, respectively, with probabilities $`a_0\ge\alpha_a`$, $`b_0\ge\beta_b`$. They are independent in this conditional law, since only one of them can involve a composite mark. Each is also independent of the mark at $`q-2h`$, and $`B_0`$ is independent of the mark at $`2h`$. These are the three-form calculations with one arbitrary bounded mark in the row argument. On $`A_0\cap B_0`$, the mark at $`q-2h`$ is forced, as is the mark at $`2h`$ for $`x<1`$. Thus the probability of the former times $`a_0`$ and times $`b_0`$ are both at least $`a_0 b_0`$. The probability of the latter times $`b_0`$ is at least $`a_0 b_0`$ when required. This gives (3).

Put $`i=\lfloor28x/Q\rfloor`$. For $`i<4`$ we have $`x<Q/7\le1/3`$. For $`i\ge11`$ we have $`x\ge11Q/28>7/9`$. In both cases when $`x<1`$ we also have $`F_{k_1,2a}(2h)\ge\alpha_a`$ regardless of the second direction or the compatibility condition, by the two-term tests in [Section 2](rows.md).

### Using the tables

Choose $`0<z<1`$ uniformly and put

```math
A=\{a:\alpha_a>z\},\qquad B=\{b:\beta_b>z\}.
```

Use the table for the chosen nonempty subset of $`E(q)`$, forming $`D,U`$ with that subset. When $`x<1`$, order $`2h,q-2h`$ by increasing real coordinate, taking the first as $`h'`$. Its real coordinate $`x'=\min(2x,Q-2x)`$ gives one of the prescribed child bins. Use $`1-z`$ at the child, with indices $`k_1,k_3`$ in the first order and $`k_3,k_1`$ in the opposite order. By (3) and the extra two-term tests, the child's two sets are contained in $`U^c,D^c`$ in the first order and $`D^c,U^c`$ in the second. Any extra positions there can only shrink them. For $`x>1`$, we have $`x/Q>3/7`$ and $`i\ge12`$. For each $`r\in D`$ the terminal density $`F_{k_3,r}(q-2h)`$ is greater than $`z`$. Integrating $`w(D)`$ over $`z`$ therefore costs at most the terminal density averaged with $`w`$.

## 3. Summing without loss at the fold

Average the potential $`P_i(A,B)`$ over $`z`$ and a uniform permutation of $`J`$, obtaining $`P_h`$. Let $`m_h`$ be the sum of the corresponding averaged ordinary and extra densities, excluding the separate terminal position. The mean of $`L`$ is at least $`1-m_h`$, by the positive parts in the deficits and integration in $`z`$. In particular $`m_h-1\ge-P_h`$. At a child the ordered pair of indices is again uniform over distinct members of $`J`$ and $`1-z`$ is uniform. Thus the transition constraint gives

```math
m_{h'}-1\ge P_h-P_{h'}.
```

For $`x>1`$ the terminal density averaged over $`J,w`$ pays at least $`P_h`$ by the terminal constraint.

The fold on $`\mathcal X`$ is injective and measure preserving on $`d<x<1`$. Its image lies in $`d<x'<Q/2`$ up to endpoints. Its inverse divides even labels by two, and divides $`q`$ minus an odd label by two. Doubling expands the real coordinate by two and has index two in the compact factor. Tripling works the same way with index three. Integrating over the rows therefore cancels the potentials. In detail the integral of $`m_h-1`$ is bounded below by minus the integral of $`P_h`$ on the whole domain plus its integral on $`d<x<1`$. The terminal payments cover the remainder. This gives at least $`1-d/2`$ from the rows.

For the count, the law $`w`$ is invariant under multiplication by two and by three. Thus each averaged position contributes the integral of $`f=F_{J,w}`$ over its image. The images are disjoint as in [Section 3 of the row argument](rows.md), leaving every $`U_6`$ label above two unused, of mass $`H_{J,w}/3`$. The ordinary images occupy $`(d,2)`$ and the separate terminal image accounts for the odd part of $`(0,d)`$. Among the even labels of $`(0,d)`$ pair each label of positive even valuation with its half. The measure of such pairs is

```math
d\sum_{k\ge1}2^{-2k-1}=d/6.
```

Each pair pays at least one by $`f(u)+f(2u)\ge1`$ for $`0<u<c`$. The still unused even labels have odd valuation and lie in $`(d/2,d)`$. At $`j`$ twice such a label the row has no predecessor in the summation. Its unspent amount $`m_j-1+P_j`$ is at least $`f(j)+f(q-j)-1`$. The unused half pays at least $`1-f(j)`$ by the same two-term test. Together these supply $`Z_{J,w}(q,d)`$. Hence

```math
M_{J,w}\ge1-d/2+d/6+H_{J,w}/3+Z_{J,w}(q,d),
```

which proves (2).

At the upper endpoint use $`d>c`$ tending to $`c`$, when $`E(q)=G`$. The row tests and disjointness have exceptions on intervals of total length $`O(d-c)`$ as in [Section 2 of the row argument](rows.md). In particular one can discard the part of the $`3h`$ range below two, the part of the low pairs beyond $`c`$, the part of the lowest four bins above $`1/3`$, and the part of $`x>1`$ having $`i<12`$. The lost terms in the count have size $`O(d-c)`$ for fixed tables. For the telescoping bound this follows by dropping the affected transitions and charging their bounded potentials on the omitted set and its image. For fixed $`m`$ and the chosen law the table is finite. We take this endpoint limit before varying $`m`$. Thus the claimed endpoint statement holds.

## 4. Averaging the weights over the first gaps

For each denominator index $`l`$, let $`d_k`$ be the essential infimum of the coordinate $`d>0`$ with $`|E(q)|\ge k`$ among unit labels $`q\in U_6`$. Equivalently take $`d_k=c`$ if this condition holds only on a null set for $`0<d<c`$. When $`d_k<c`$ choose a single $`k`$-element set $`E_k`$ occurring as a subset of $`E(q)`$ on positive-measure sets arbitrarily close to $`d_k`$. This is possible by finite pigeonholing. At $`d_k=c`$ choose any $`k`$-element set using the approach from above. Choose laws $`w_k`$ as in Theorem B. We obtain

```math
H_l\ \ge\ \frac1m\sum_{k=1}^m d_k
\ \ge\ \frac1m\sum_{k=1}^m T_{J,w_k}
\ =\ T_J. \tag{4}
```

For the first inequality, for almost every $`q`$ the number of residues with density one is at least the number of $`k`$ with $`d<d_k`$. Integrate this count and use that $`U_6`$ has measure $`1/3`$. The second inequality follows by (2). The last equality is the uniform average of the laws. None of the $`E_k`$ need be nested.

Sum (4) over $`l`$. Since each of the four indices occurs in three triples $`J`$, the $`H`$ terms cancel and $`\sum_l M_l\ge4`$. Each index has the original marginal law and $`\int F\le1`$. Thus $`\int F=1`$ and almost surely equality holds throughout (4) for every $`l`$. Only the inequalities between the original measurable quantities are needed here. All selections can also be made from fixed finite lists by using the first possible family of subsets in a fixed ordering.

### Why a positive saving is available

Suppose (1) fails on a further subsequence staying a positive normalized distance from both templates. The bounded lists have $`N-o(N)`$ members by the mass equality. Add or delete $`o(N)`$ entries within the height to give them exactly $`N-1`$ members. This preserves the measure hypothesis. By [Theorem 2 of the branching argument](branching.md), on a further subsequence there is $`0<\xi<c`$ such that all but $`o(N)`$ integers satisfying

```math
|v/N-2|<\xi,\qquad 1-\varphi(v)/v<\xi
```

are present. Indeed no higher multiple can be within the height. These counts hold before the changes too.

For $`y\in Y`$ put $`\Delta(y)=1-\prod_{p\mid y}(1-1/p)`$, where $`p\mid y`$ means the $`p`$-coordinate vanishes modulo $`p`$. The same notation applies to a set of primes. Consequently

```math
F(v,y)=1\quad\text{a.e. for }|v-2|<\xi,\quad v\in U_6,\quad
\Delta(y)<\xi/2. \tag{5}
```

Indeed use the corresponding deficit for primes up to $`P`$, which is a finite clopen test. The mean of the omitted loss on bounded-height integers, normalized by $`N`$, is $`O_C(\sum_{p>P}p^{-2})`$. This follows by counting multiples and bounding the loss by the sum of the reciprocals of the omitted prime divisors. Markov's inequality and $`P\to\infty`$ give (5).

There is positive probability that $`\Delta(S_l)<\xi/2`$ for all four sets. Leave every eligible prime up to a fixed large cutoff unassigned. The remaining losses have small expectations independently of this event. In almost every such tuple, (5) holds for every index and every unit residue in $`G`$ throughout the indicated window up to null sets. Thus $`d_m\ge\xi`$ for each $`l`$. Retain the saving in (2) for $`k=m`$. For $`d>\xi/2`$ and $`0<\eta<\xi/2`$ restrict to

```math
v=q-j\in U_6,\qquad 2-\eta<v<2,\qquad \nu_2(j)=2.
```

Then $`d<j<2d`$. These choices have measure $`\eta/12`$, since the valuation condition has probability $`1/8`$, implies $`v`$ odd, and the unit condition at three has probability $`2/3`$. They supply

```math
3Z_{J,w_m}(q,d)\ge\eta\, w_m(G^\times)/4>0.
```

This is uniform up to and beyond $`c`$ in the endpoint argument. Thus $`d_m>T_{J,w_m}`$, contrary to (4). This proves Theorem B.

## 5. Passing to unbounded moduli

We now prove Theorem C. This section assumes both clauses of [Conjecture F](README.md). Take $`m`$ along the specified sequence. This time let $`F_m(v,r)`$ be the conditional mean of the unrestricted $`F`$ over $`Y`$ at residue $`r\in G`$, for each $`v\in\mathcal X`$. Then $`F_m\to F`$ in $`L^1`$ by approximation by finite cylinders and the eventual divisibility property. There is no need for the moduli to be nested.

Fix $`\epsilon>0`$. Call a cell $`(v,r)`$ good when the conditional probability of $`|F-F_m|>\epsilon`$ is below $`1/16`$. On good cells with $`0<v<C`$ put $`B_m=\min(1,F_m+\epsilon)`$, and on the other cells of this real interval put $`B_m=1`$. Put $`B_m=0`$ outside. For uniform $`r`$,

```math
0\le M(B_m)-\int F\le C\epsilon+16\|F-F_m\|_1/\epsilon.
```

Here $`M`$ includes the average over residues. Use $`B_m`$ for all four profiles of Sections 2–4. Write $`M_w,H_w,T_w,Z_w`$ for quantities after averaging over $`r`$ with law $`w`$ and suppress the subscript for uniform weights.

### Transfer to enlarged cells

The implications (3) and the two-term tests on enlarged densities hold exactly up to null sets. For each pair of compatible residues take independent Haar lifts of $`a,b`$ into $`Y`$. Each of the tested positions has the uniform lift in its own cell. For every individual linear form one coefficient is a unit at every prime of $`Y`$, and multiplication by two and three preserves Haar measure. The cost of a common prime outside $`m`$ is at most $`\sum_{p\ge5}p^{-2}<1/4`$. At primes dividing $`m`$ primitivity is already required.

An input cell of enlarged density one cannot supply a missing denominator or participate in a positive deficit. An output cell of density one satisfies the required lower bound automatically. In either implication of (3) we need at most five good cells, namely the denominator, the two ordinary terms, at most one extra term and the one output under test. Thus the probability that any of the required actual densities exceeds its enlargement is at most $`5/16`$. There are primitive lifts satisfying all the needed inequalities simultaneously. The full-measure conditions for the original implications hold on almost every lift at almost every pair of remaining labels by disintegration, since both residue constraints together have positive measure for fixed $`m`$. On such lifts the original deficits are at least the enlarged-profile deficits and the denominator is still missing. Applying the original implication gives the desired bound for the enlarged output. The same argument with one lift applies to the two-term tests. This proves the transfer.

Now (2) and (4) apply, including the endpoint argument, with all four profiles equal. The first clause of the conjecture gives $`H\ge T`$, hence $`M\ge1`$. First let $`m\to\infty`$ and then $`\epsilon\to0`$. Thus $`\int F=1`$.

### Retaining a uniform saving

If stability fails, (5) again holds on a further subsequence. For $`r\in G`$ put

```math
\Delta_m(r)=1-\prod_{p\mid(r,m)}(1-1/p).
```

Fix $`0<\rho<\xi/4`$. At least a fixed proportion $`\sigma>0`$ of residues have $`\Delta_m(r)<\rho`$ for all large $`m`$. To see this, avoid all primes dividing $`m`$ up to a sufficiently large fixed cutoff and apply Markov to the independent tail. For such a residue the conditional expected loss from omitted primes is at most $`\sum_{p\ge5,\,p\nmid m}p^{-2}=o(1)`$, uniformly in the residue. Equation (5) therefore implies that $`F_m\ge1-\epsilon`$ almost everywhere on the window for every such residue when $`m`$ is large at fixed $`\epsilon`$. Hence $`B_m=1`$ there.

Choose $`0<\delta<\min(\rho,\sigma/2)`$. For $`k>(1-\delta)m`$ we have $`d_k\ge\xi`$. Retaining the same $`v=q-j`$ as in Section 4 gives

```math
d_k\ge T_{w_k}+\frac{\eta}{4}w_k\{r:\Delta_m(r)<\delta\}
```

at each of these ranks. By the second clause of the conjecture, $`H\ge T+\eta b_\delta/4`$. Thus $`M\ge1+\eta b_\delta/12`$, contradicting the uniform mass estimate as $`m\to\infty`$ and then $`\epsilon\to0`$. This proves Theorem C. $`\square`$

The result for arbitrary moduli in this last section is conditional. The exact computations for 25 and 35 enter only in the separate applications of Theorem B.
