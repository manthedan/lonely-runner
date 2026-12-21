# Counting three intervals with all digits at five and seven

**AI-assisted computational preprint for independent review, 17 December 2026.** The new finite comparison has six variables. The argument also uses the [weight theorem above four fifths](../five-matches/). The limiting arguments here have no formal verification.

## 1. Result

Let $`N`$ count the runners including the observer. Set $`c=1/3`$, $`C=2+c`$. Take at most $`N`$ distinct positive integer speeds $`V_N`$ with $`o(N)`$ outside $`[1,CN]`$. Suppose

```math
|\{t\in\mathbb R/\mathbb Z:\ \|tv\|>1/N \text{ for all }v\in V_N\}|\longrightarrow0.
```

Discard the outliers, which changes this measure by $`o(1)`$. Use a subsequence admitting the positive-list limiting density $`F`$ of the [row tests, Section 4](../rows.md). The real position is in units of $`N`$. The other coordinates record the profinite label and a compact Fourier group $`K`$.

**Theorem.** Suppose that at the primes $`p\ge11`$ the density $`F`$ depends only on the set of primes dividing the label. We allow arbitrary joint dependence on this set, the real position, $`K`$ and the **entire** coordinates at two, three, five and seven. Then on this subsequence

```math
\min_{g=1,2}|V_N\triangle g\{1,\ldots,N-1\}|=o(N).
```

For $`|V_N|=N-1`$, this gives a time with all distances at least $`1/N`$ for all sufficiently late members of the subsequence, by the [replacement theorem](../replacement.md). Both conclusions include the original outliers. In particular the residue data at five and seven can involve arbitrary powers of both primes in the same problem.

The [reflection theorem](../reflection/) allows arbitrary dependence at every prime except five, where it assumes dependence through divisibility. The two results cover different cases. The general conjecture remains open in this work.

We count gaps immediately above two, immediately below two, and immediately above one. For the last count the obstruction is joint absence of a denominator and its double. That count forces a saving even in some rows which already paid for a vacancy elsewhere. At five we use a single weight theorem to get an additional contribution beyond the interval guaranteed to be completely full.

## 2. Sampling and notation

Independently at each prime $`p\ge11`$, assign $`p`$ to one of eleven sets with probability $`1/p`$ per set, leaving it unassigned with probability $`1-11/p`$. Fix the divisibility set to the $`i`$th sample in $`F`$, obtaining a profile $`F_i`$ on

```math
\mathcal X=\mathbb R\times\mathbb Z_2\times\mathbb Z_3
\times\mathbb Z_5\times\mathbb Z_7\times K.
```

Use Lebesgue measure times normalized Haar measure. Positions such as $`h,q`$ include the labels, and their inequalities without congruences refer to the real coordinate. All assertions about densities are up to null sets. Write $`U_6`$ for units at two and three. Write $`U`$ for units at all four displayed primes, and $`U'`$ for units at two, three and seven divisible by five. Put

```math
\alpha=3\Pr(U)=24/35,\qquad \beta=3\Pr(U')=6/35.
```

For each $`i`$ take the largest widths in $`[0,c]`$ having the following properties.

```math
\begin{array}{lll}
  a_i & 2<v<2+a_i,\ v\in U & F_i(v)=1,\\
  a'_i & 2<v<2+a'_i,\ v\in U' & F_i(v)=1,\\
  b_i & 2-b_i<v<2,\ v\in U & F_i(v)=1,\\
  r_i & 1<v<1+r_i/2,\ v\in U & F_i(v)+F_i(2v)\ge1.
\end{array}
```

Write $`b=\min_i b_i`$, $`r=\min_i r_i`$. Define

```math
\begin{aligned}
  M_i&=\int F_i,\qquad z_i=3(1-M_i),\\
  H_i&=3\int_{2<v<C,\ v\in U_6}F_i(v)\,dv,\qquad
    D_i=z_i+H_i,\qquad H_i\ge\alpha a_i+\beta a'_i,\\
  E_i(x)&=3\int_{2-x<v<2,\ 2\mid v}F_i(v)\,dv.
\end{aligned}
```

In particular $`H_i`$ uses the entire indicated mass. Let $`D_i^\circ`$ be the same price with the Haar measure conditioned on being a unit at five in both integrals, keeping the constant three in the definition of $`z_i`$. Subscripts $`J`$ on quantities and angle brackets with subscript $`J`$ denote averages over that index set. Bars give the average over all eleven.

### Transfer rule

Use the disintegrated laws of the [row tests, Section 4](../rows.md) before sampling. In any fixed two nonproportional integer directions, a bounded mark in the first direction and the occupancy mark in the second are conditionally independent given the two base labels. In particular this holds for the joint absence mark at $`q,2q`$ in the first direction. The same two-form change of variables gives the correct marginal at $`2q`$. Thus $`F(q)+F(2q)<1`$ gives positive probability of joint absence and conditioning on that absence preserves the individual densities in other directions. For three nonproportional forms we use the stated three-form result when needed, with at most one composite mark.

After taking expectations, sample distinct indices for the distinct directions of each inequality in individual densities. Multiples by two and three keep the index. We need at most five directions at a time, distinct projectively at each prime $`p\ge11`$. For $`k`$ such directions the probabilities under the sample are $`1/p`$ per single zero and $`1-k/p`$ for no zeros. For a Haar pair they are $`(p-1)/p^2`$ per single zero and $`1-k(p-1)/p^2-1/p^2`$ for no zeros. The additional possibility of all zeros has probability $`1/p^2`$. As in the [application, Section 2](../application.md), the summable total variation discrepancies and finite-coordinate absolute continuity imply absolute continuity for the infinite products. Indeed replacing only finitely many factors gives absolutely continuous laws converging in total variation. The assignments guarantee primitivity at these primes. At the other primes we impose primitivity directly. The one-direction tests transfer by the marginal. We can work on a full-measure set of tuples for all these rules simultaneously.

For fixed denominator index $`i`$, a uniform assignment of the other directions to distinct indices in $`J`$ gives the same marginal average on each. In the row counts we use the uniform ordered-pair law again at the successor, with the required order. The assignments need only agree in distribution when adding integrated inequalities.

## 3. Lower and positive tests

Let $`J`$ have at least four indices. If it omits a minimizing index for $`b`$ and $`b<c`$, we have

```math
\frac32 b\ \ge\ E_J(b)+
  \left\langle z_j+\alpha\big(b+\min(c-b,a_j)\big)+
  \beta\min(c-b,a'_j)\right\rangle_J. \tag{1}
```

If it omits a minimizing index for $`r`$ and $`r<c`$, then

```math
E_J(r)\ \ge\ \left\langle z_j+
  \frac\alpha2\big(a_j+\min(r,a_j)+r\big)
  +\frac\beta2\big(a'_j+\min(r,a'_j)\big)\right\rangle_J. \tag{2}
```

The same functions $`E_J`$ occur in both. They are nondecreasing and $`3/2`$-Lipschitz.

### Below two

Use a gap $`F_i(q)<1`$ at $`Q=2-x`$ in $`U`$, $`0<x<c`$, for a minimizing index $`i`$. By the [lower row count](../reflection/rows.md#2-below-two), on $`0<h<Q/2`$ the candidates $`h,q-h`$, together with $`q+h`$ for $`h>c`$ when within height, have total integrated cost at least $`Q/2`$. To recall the transfer, below $`c`$ a vacancy of both ordinary positions forces both $`2h,q-2h`$. For ordinary densities $`X,Y`$ the vacancy term $`(1-X)(1-Y)`$ is bounded by the product of the two successor densities by conditional independence. Above $`c`$ the extra density is at least $`(1-X)(1-Y)`$, taking zero outside the height. The products pay for all vacancies under $`h\mapsto2h`$, measure preserving onto its image since real expansion cancels the index two at the compact coordinates. In $`J`$ use three distinct indices for $`h,q-h,q-2h`$ or for $`h,q-h,q+h`$ as appropriate. The assignments of Section 2 give the count on the mean profile.

No charged position is in $`(2-x,2)`$ or $`(2,2+c-x)`$. Three times the unused mass in the first interval includes $`E_J(x)`$ and at least $`\alpha\min(x,b)`$ on $`U`$. In the second it includes the guaranteed widths on $`U,U'`$ truncated at $`c-x`$. Letting $`x\to b`$ through gaps gives (1).

### Above one

Now take $`Q=1+s`$, $`0<s<1/6`$, $`x=2s`$, with $`q\in U`$ and $`F_i(q)+F_i(2q)<1`$. We first establish the following integer tests conditional on $`q,2q`$ being absent. Temporarily the letters inside congruences and integer linear forms denote the integers before normalization. Write $`y=h/N`$ and suppose $`(h,q)=1`$.

* For $`0<y<1-s`$ the column $`h,q+h,2q+h`$ contains a selected speed.
* For $`0<y<c-2s`$, if $`h,q+h`$ are absent, then $`2h`$ is present and at least one of $`q+2h,2q+2h,2q+3h`$ is present.

The tests hold up to $`o(N^2)`$ exceptional pairs. For the first, put $`Y=Q-y>2s`$ and choose $`a h\equiv1\bmod q`$. At $`t=(a-z/N)/q`$ with $`z=s/Y+0^+`$ a hit by a speed $`v`$ of normalized size $`w`$ needs

```math
v\equiv jh\bmod q,\qquad |j-zw|\le Q.
```

For $`j=-1`$ the smallest position $`Y`$ already fails, and smaller $`j`$ fail as well. Multiples of $`q`$ are absent. Since $`z<1/2`$, $`j\ge3`$ is impossible. At the limiting value $`z=s/Y`$ a hit with $`j=2`$ needs $`w=\ell Q-2Y`$ and $`Y\le\ell s`$. Hence $`\ell\ge3`$ and $`w\ge\ell(1-s)>C`$. Only $`j=1`$ remains.

For the second test the [low pair rule](../rows.md#2-three-directions-besides-the-denominator) gives $`2h`$. Put $`u=h`$, $`v=q+h`$. Arrange the two errors at $`u,v`$ to be $`R/N,-S/N`$, respectively, where

```math
(Q+y)R+yS=1,\qquad R=(1-y)/Q-0^+.
```

This is possible by coprimality. Choose integers $`a_0,b_0`$ with $`u b_0-v a_0=1`$ and use $`ut=a_0+R/N`$, $`vt=b_0-S/N`$. At the limiting value $`S=1-R`$. With the strict perturbation we have $`R>2/3`$, $`0<R,S<1`$, $`R+S>1`$, $`2R-S>1`$. Any hit is $`au+bv`$ for integers $`a,b`$ with $`|aR-bS|\le1`$, by expanding the speed and nearest integer in the unimodular basis. Opposite signs are impossible, so $`a,b\ge0`$. Height gives $`b\le2`$. For $`b=0`$ only $`a=1`$ is possible and for $`b=1`$ only $`a=0,1`$. For $`b=2`$ a term with $`a\ge2`$ requires $`y\le(c-2s)/4`$, where $`(1-y)/Q>3/4`$, hence $`2R-2S>1`$ after a sufficiently small perturbation. Deleting $`h,q+h`$ leaves just the claimed possibilities.

For both tests trim the boundaries in $`s,y`$ and the finitely many equality lines on a trimmed domain. Choose perturbations small enough that all exclusions have fixed strict margins there. Each violation gives a successful interval of length $`\gg N^{-2}`$ within $`O(N^{-2})`$ of a reduced fraction with denominator at most $`3N`$. In the first test the fraction recovers $`q`$ and $`h`$. In the second $`a_0/u`$ recovers $`u`$ and $`v\bmod u`$, with bounded multiplicity since $`u/N`$ is bounded below after trimming. Fraction spacing gives bounded overlap as in the row tests. Letting the trims shrink proves the exception estimates.

### Paying for the excess in the columns

At true labels under the joint absence condition let $`m(h)`$ be the sum of densities at $`h,q+h,2q+h`$. Then $`m(h)\ge1`$ for $`0<h<1-s`$. For $`h<c-2s`$ we also have

```math
m(h)-1+m(2h)-1+F(2q+3h)\ \ge\ F(2q+h).
```

Indeed if either of the first two column positions is present, its column pays for the last. Otherwise $`2h`$ is present and the second test supplies an extra speed in its column or $`2q+3h`$. This is a configuration inequality, so we may take conditional expectations. Cancel the common term $`F(2q+h)`$ before sampling. The other directions besides $`q`$ are just $`h,q+h,q+2h,2q+3h`$, up to doubling. Their pairwise determinants have no prime factor above three. Hence the inequality and $`m\ge1`$ both hold on the mean profile over $`J`$, using distinct assignments in each.

Sum over $`h,3h,9h,\ldots`$ starting at $`h\in U_6`$, $`h<c-2s`$, stopping when the last high position is reached. The terms at $`2q+3h`$ telescope, with the last beyond height. The columns at $`3^k h`$ and $`2\cdot3^k h`$ are distinct in the integral by the two- and three-adic valuations. The latter columns exist since $`2(c-2s)<1-s`$. Multiplication by two or three preserves measure onto its image. Thus in addition to the basic column cost $`1-s`$ we can charge the mass at every $`2q+h`$ with $`h\in U_6`$, $`0<h<c-2s`$.

The columns leave $`(1-s,1+s)`$ and $`(2,2+2s)`$ unused. On each profile $`j`$ we retain the following contributions after multiplication by three.

* The mass on $`(1-s,1)`$ is at least $`3s-E_j(2s)`$ by the two-term test for $`C/3<v<1`$ and doubling.
* On $`(1,1+s)`$ in $`U`$ and its even doubled image, retain at least $`\alpha\min(2s,r)/2`$ by the positive guarantee.
* Above two retain all guaranteed $`U,U'`$ widths through depth $`2s`$ and the half with the same sign as $`q`$ modulo three beyond that depth. In the latter half $`v-2q`$ is a unit at both two and three, so the telescoping count pays. This gives $`\alpha(a_j+\min(2s,a_j))/2`$ and the corresponding term with $`\beta,a'_j`$.

These charges are disjoint. Combining them with $`3(1-s)`$ and letting $`2s\to r`$ through failures gives (2).

## 4. Extra savings in the upper count

For $`d\ge0`$ put $`B_d=\min(d,b)`$ and $`A_k(d)=\min(d,(2^k r-(2^k-2)d)_+)`$. Use

```math
\begin{aligned}
  L(d)&=\frac{\alpha}{3} B_d+\frac{3}{35} A_2(d)
    +\frac{11}{560}A_4(d)+\frac{3}{640}A_6(d)\\
  &\hspace{15mm}+\frac{3}{56}\big(B_d-(d-2r)_+-A_2(d)\big)_+,\\
  L^\circ(d)&=\frac27 B_d.
\end{aligned}
```

For **every triple** $`J`$ omitting $`i`$ we have

```math
a_i\ge D_J+L(a_i),\qquad
a'_i\ge D_J^\circ+L^\circ(a'_i). \tag{3}
```

Fix an upper gap in $`U`$ at $`Q=2+d`$, $`0<d<c`$. Recall the [ordinary count](../rows.md#3-counting-the-rows) and its [fractional version](../rows.md#4-the-limiting-tests-with-fractional-densities). On rows $`d<h<Q/2`$ use $`h,q-h`$ and the specified extras. For $`1<h<Q/2`$ use $`2h`$ as the even extra if $`3\nmid h`$, otherwise $`2(q-h)`$. Use the three indices of $`J`$ in a uniform permutation on $`h,q-h,q-2h`$. If $`X,Y`$ are the ordinary densities, a row below one spends at least $`1+XY`$ less a vacancy term bounded by the ordinary product at its successor under the fold $`h\mapsto\min(2h,q-2h)`$. A terminal row above one spends at least $`1+XY`$. The products cancel the vacancy terms upon integration. The ordinary row cost is $`1-d/2`$. Its images include the odd labels in $`(0,d)`$, via the terminal term $`q-2h`$, and leave out all $`U_6`$ positions above two.

There are two sources of unspent mass.

1. At an even row $`j`$ with $`d<j<2d`$ there is no predecessor, so the available surplus is at least $`(F(j)+F(q-j)-1)_+`$, using the indicated sampled profiles for the two entries. Indeed the row sum less one plus its vacancy term is nonnegative and dominates the untruncated expression.
2. At a terminal row $`h\in U`$ with $`2(h-1)<r`$ the entire density at $`u=q-2h`$ can be kept in reserve. In fact $`X+F(2h)\ge1`$, so $`X+Y+F(2h)-1\ge XY`$ before using $`u`$. Call such a row secured.

To combine these sources, for the even row $`j`$ put $`k=\nu_2(j)`$, $`u=j/2^k`$, $`\tau=j-d`$ in the real coordinate and $`h=(q-u)/2`$. We have $`1<h<Q/2`$. Use the same profile at $`u`$ and all its doubles through $`j`$. Place the other two indices on $`h,q-h`$ in the terminal row, and use the index of $`q-h`$ also at $`q-j`$ in the even row. This coupling has the correct separate marginals on the terminal triple and the even ordinary pair. It requires no joint primitivity assertion involving all their positions. The maps are measure preserving on their images. In particular $`j\mapsto u`$ over all $`k`$ partitions the odd part of $`(0,d)`$ by the real intervals $`(d/2^k,d/2^{k-1})`$.

Write $`X_i`$ for the density at $`2^iu`$, $`Y_0`$ for the one at $`q-j`$. For $`0\le i<k`$ we have $`X_i+X_{i+1}\ge1`$ by the low pair test. The terms $`X_1,\ldots,X_{k-1}`$ are unused even positions below $`d`$. The usual baseline of $`\lfloor(k-1)/2\rfloor`$ pairs integrates to $`d/6`$, pairing each positive even valuation below $`d`$ with its half. Beyond that baseline we can keep

```math
\begin{array}{c|cc}
  &\text{secured}&\text{otherwise}\\ \hline
  k\text{ even}&1&Y_0\\
  k\text{ odd}&Y_0&0
\end{array}.
```

Pair starting with $`X_0`$ when secured and with $`X_1`$ otherwise. A final unpaired $`X_{k-1}`$ together with $`(X_k+Y_0-1)_+`$ pays for $`Y_0`$.

The row cost, baseline and excluded high speeds already give $`M_J\ge1-d/3+H_J/3`$. Thus the table gives a saving in the lower bound on $`d`$ at three times its integral. At all positive even valuations of $`j`$ keep the guarantee on $`q-j\in U`$, $`\tau<b`$. Its coefficient is $`3(1/6)(2/3)\alpha=\alpha/3`$, where $`1/6`$ is the total measure of those valuations and $`2/3`$ is the unit constraint at three.

For a further saving, the real condition on the terminal row is

```math
\tau>(2^k-1)d-2^k r,\qquad 0<\tau<d.
```

Write $`I_k`$ for this interval. Its length is $`A_k(d)`$ and $`I_{k+1}\subseteq I_k`$. In the compact coordinates, conditional on valuation $`k`$, $`u`$ is uniform on odd labels. For both $`h,q-j`$ to be units at five and seven the probability is

```math
W_k=\prod_{p=5,7}\left(1-\frac{1+\mathbf1_{p\nmid 2^k-1}}p\right).
```

For odd $`k`$ the probability of both being in $`U_6`$ is $`1/6`$, requiring $`h`$ odd and $`3\mid u`$. For even $`k`$ the event $`h\in U_6`$ has probability $`1/3`$ and implies $`q-j\in U_6`$. Including the factor three and the valuation measure $`2^{-k-1}`$, the extra gains are at least

```math
\begin{cases}
  W_k |I_k\cap(0,b)|/2^{k+2}, & k\text{ odd},\\
  \big(\alpha A_k(d)-W_k |I_k\cap(0,b)|\big)/2^{k+1}, & k\text{ even}.
\end{cases}
```

For $`k=1,\ldots,6`$ the numerators of $`W_k`$ over 35 are $`15,15,18,20,15,18`$. Pairing consecutive terms gives the coefficients of $`A_2,A_4,A_6`$ above. In the first pair the excess intersection length is at least $`(B_d-(d-2r)_+-A_2(d))_+`$. This proves the first bound in (3) by approach through gaps.

At a gap in $`U'`$ condition all speed positions on units at five. For fixed $`q`$ divisible by five all directions used in the upper count are units there when $`h`$ is, and all changes of variables preserve this conditional measure. Just the positive even valuations with $`q-j\in U`$, $`\tau<b`$ give $`3(1/6)(2/3)(6/7)B_d=L^\circ(d)`$. This gives the second bound. At capped widths take $`d\downarrow c`$ from above as in the [application, Section 3](../application.md). The row and low-pair exceptions have measure $`O(d-c)`$. In the refined calculation we only need the first six valuations for the additional saving, and the same bound applies to discarded pieces by measure preservation.

## 5. A second speed law at five

For $`0\le B\le b`$ and any triple $`J`$ omitting $`i`$, put

```math
P_J=\tfrac53 D_J-\tfrac23 D^\circ_J+\tfrac4{21} B.
```

Then $`P_J\le c`$. At almost every $`d\in(B,c)`$ with $`d<P_J`$, the mean of $`F_i(2+d)`$ conditional on units at two, three and seven is at least $`1/5`$.

Indeed fix those unit labels and all other denominator coordinates except five. A mean over five strictly below $`1/5`$ gives a set of gaps $`F_i<1`$ of measure strictly above $`4/5`$. On a finite quotient at five use the [weight theorem](../five-matches/#1-result-and-sharpness) on those missing sums. The speed law $`w`$ gives probability $`1/3`$ to multiples of five and $`2/3`$ to units, uniformly within each. In the [application, Sections 2 and 3](../application.md) it gives

```math
d\ \ge\ \tfrac53 D_J-\tfrac23 D^\circ_J+\tfrac4{21}B.
```

Here are details of the transfer.

* Keep the seven-adic speed label uniform. The seven-adic denominator is fixed and a unit, so the ordinary pairing and the fold are valid on this factor. Use the same three distinct sampled indices as in Section 4. They have the correct successor law. At five use the table on the finite quotient, which takes only primitive pairs. In the notation of the application the two positive deficits are thresholded at $`z`$ and the successor uses $`1-z`$. The transition inequalities pay for the intervening rows. At a terminal row the difference density pays the terminal potential. Thus the high mass and prices are integrated against $`w`$, giving $`\tfrac53 D_J-\tfrac23 D_J^\circ`$.
* In particular at an even row $`j`$ with no predecessor the remaining row sum less one plus its nonnegative potential dominates the mean of $`F(j)+F(q-j)-1`$ with each speed averaged against $`w`$. At positive even valuations the unpaired $`j/2`$ pays at least the mean of $`1-F(j)`$, since $`w`$ is invariant under doubling. Keep the guarantee on the reflected speed in $`U`$ for $`0<j-d<B`$. Its coefficient is $`3(1/6)(2/3)(6/7)(2/3)=4/21`$. The estimates use the marginal law on the reflected speed and do not condition the table on that speed.
* To justify the finite quotient, enlarge only the five-adic cells as in the [application, Section 5](../application.md). Given the other coordinates and a residue modulo $`5^e`$, use the conditional mean plus $`\epsilon`$, capped at one, if the conditional probability of deviation by more than $`\epsilon`$ is below $`1/16`$. Otherwise use one inside the height. Outside the height use zero. Each required implication on two compatible residues transfers by taking independent uniform lifts of the inputs. Every position has a marginally uniform lift in its cell. At most five good cells have to dominate their original values in a single implication, so compatible lifts exist. Bad input cells have no positive deficit, and a bad output cell supplies the required lower bound. The same proof applies to the low pair test. There is no omitted common-prime cost here, by the assignments in Section 2. The guaranteed intervals on $`U`$ remain full.
* Send $`e`$ to infinity and $`\epsilon`$ to zero along a subsequence with convergence in $`L^1`$ and almost everywhere, simultaneously for the eleven profiles. This follows by approximation by cylinders and the bound $`C\epsilon+16\|F_i-\mathbb E(F_i\mid\text{cell})\|_1/\epsilon`$ on the excess total mass. The same convergence holds for the prices since the weights relative to Haar measure are bounded. At almost every fixed remaining denominator label with gap measure above $`4/5`$, the enlarged gap measure is eventually above $`4/5`$, by almost-everywhere convergence and Fatou's lemma. Thus the displayed bound passes to the limit. To prove $`P_J\le c`$ use all missing sums immediately above height at each fixed quotient before taking this limit.

These arguments give the claimed occupancy estimate. For any subsequent common rescaling with $`c\ge1`$ put $`B=\min(1,b)`$ and $`t=\overline{\min(1,a'_i)}`$. Counting first up to depth one, then beyond one, yields

```math
\begin{aligned}
  P&=\tfrac53\bar D-\tfrac23\overline{D^\circ}+\tfrac4{21}B\le c,\\
  \bar H&\ge\alpha\overline{\min(1,a_i)}+\beta t+\tfrac6{35}(P-1).
\end{aligned}\tag{4}
```

Indeed apply the estimate for each triple and average over triples avoiding $`i`$, then over $`i`$. The coefficient above one is $`(6/7)(1/5)`$ and a negative last contribution is harmless.

## 6. Normalization and the effect of the eleven profiles

Suppose $`\bar z\ge0`$ and $`\bar D>0`$. Both $`L,L^\circ`$ vanish at zero and have every secant slope between $`-3/10`$ and $`7/20`$. For $`L`$ one may write the two terms involving $`A_2`$ as

```math
(3/35-3/56) A_2 + (3/56)\max(A_2,B_d-(d-2r)_+).
```

Each part has upper slope at most one before its coefficient. The decreasing portions of $`A_2,A_4,A_6`$ have disjoint interiors and slopes $`-2,-14,-62`$, respectively. In the decreasing portions of $`A_4,A_6`$ we have $`d<2r`$, so the maximum has nonnegative slope there. This gives the stated bounds, since $`62(3/640)<3/10`$ and the sum of the upper slopes is at most $`\alpha/3+3/35+11/560+3/640<7/20`$.

There is a unique positive $`s`$ such that $`s=\bar D+L(s)`$. Divide the widths, cap, prices and mass quantities by $`s`$, scaling the arguments of $`E,L,L^\circ`$ accordingly. Equations (1)–(3) are homogeneous. Write

```math
D=\bar D=1-L(1),\quad B=\min(1,b),\quad R=\min(1,r),
  \quad t=\overline{\min(1,a'_i)},\quad \Delta=D-\alpha.
```

Order the eleven $`D_i`$ decreasingly. Write $`k`$ for the mean of the largest three minus $`D`$, and $`e_i=(D_i-D_4)_+/3`$. The largest triple mean avoiding $`i`$ is $`D+k-e_i`$. Since $`D_4\ge D-3k/8`$,

```math
\sum e_i\le11k/8,\qquad \sum(e_i-k)_+\le3k/8.
```

By (3) and the two secant bounds,

```math
a_i-1\ge \tfrac{10}{13}(k-e_i)_+
  -\tfrac{20}{13}(e_i-k)_+.
```

In particular

```math
\begin{aligned}
  c&\ge1+.769 k, &
  \overline{(1-a_i)_+}&\le .053 k,&
  \bar a&\ge 1+.64 k,\\
  D&\ge \alpha(1+.64 k)+\beta t. &&&
\end{aligned} \tag{5}
```

For the mean bound the coefficient is at least $`(10/13)(7/8-3/88)>.64`$. The last inequality uses $`\bar z\ge0`$.

If $`t<10/11`$, then

```math
\overline{D^\circ}\le t-L^\circ(t)
  = t-\tfrac27\min(B,t).
```

Indeed, otherwise use the same ordering argument on $`D_i^\circ`$, writing $`k',e'_i`$ for its spread and exceptions. Comparing (3) to $`t`$ gives

```math
a'_i-t>\tfrac{10}{13}(k'-e'_i)_+
  -\tfrac{20}{13}(e'_i-k')_+.
```

There is at most one exceptional index with $`e'_i>k'`$. Without such an index every clipped width exceeds $`t`$, a contradiction. With an exception, all ten others have $`e'_i\le3k'/8`$ and hence width above $`t+(10/13)(5k'/8)`$. The single deficit is at most $`(20/13)(3k'/8)`$. Thus either the ten others clip to one, implying $`t\ge10/11`$, or the mean of the clipped widths exceeds $`t`$, again impossible.

Consequently, for $`t<10/11`$ put

```math
p=\tfrac53D-\tfrac23(t-\tfrac27\min(B,t))+\tfrac4{21}B.
```

By (4)–(5) and $`\bar z\ge0`$,

```math
c\ge p,\qquad
D\ge\alpha(1-.053k)+\beta t+\tfrac6{35}(p-1). \tag{6}
```

For $`t<8/11`$ we have a further restriction,

```math
c\ge\tfrac53(D+k)-\tfrac{11}{12}t+\tfrac4{21} B. \tag{6a}
```

Indeed choose the triple $`J`$ with largest $`D_J`$. Among its eight remaining indices there is one with $`\min(1,a'_i)\le11t/8<1`$, giving $`D_J^\circ\le a'_i\le11t/8`$ by (3). Use $`c\ge P_J`$ in Section 5.

## 7. Combining the two sides

Put $`m=\min(c,1+B)`$. The required consequences of (1)–(2) are

```math
\begin{aligned}
  \tfrac32 B&\ge\alpha m-.1\Delta-.415 k+1.1\beta(t-B)_+
  &&(B<1),\\
  (\tfrac32-\alpha)R&\ge\alpha/2-.1\Delta-.415 k+.55\beta t
  &&(R<1),\\
  \tfrac32\max(B,R)&\ge\alpha(m+1/2+R)-\tfrac49\Delta-.84 k
    +\tfrac{11\beta}{9}\big((t-B)_++t/2\big)
  &&(B,R<1).
\end{aligned} \tag{7}
```

To verify them, when using either inequality alone take $`J`$ to be all but a minimizing index. When adding them omit both minimizing indices, omitting one further index if the two agree, so $`|J|=9`$. Write $`O`$ for the omitted indices, $`d_i=(1-a_i)_+`$ and $`t_i=\min(1,a'_i)`$. Then

```math
\sum_{j\in J}z_j\ge -\sum_{i\in O}z_i
  \ge -|O|\Delta -\sum_{i\in O}(D_i-D)
  -\alpha\sum_{i\in O}d_i+\beta\sum_{i\in O}t_i.
```

The sum of one or two omitted deviations is at most $`3.75 k`$ or $`3.375 k`$, respectively, since $`D_3,D_2\ge D-3k/8`$. In either estimate $`\alpha\sum d_i\le .40 k`$ by (5). For $`j\in J`$ use

```math
\begin{aligned}
  B+\min(c-B,a_j)&\ge m-d_j, &
  \min(c-B,a'_j)&\ge(t_j-B)_+,\\
  (a_j+\min(R,a_j)+R)/2&\ge 1/2+R-d_j, &
  (a'_j+\min(R,a'_j))/2&\ge t_j/2.
\end{aligned}
```

Combine these with $`\sum(t_i-B)_+\ge11(t-B)_+`$. In the first two inequalities use $`0\le E_J(x)\le3x/2`$. In their sum use $`E_J(R)-E_J(B)\le3(R-B)_+/2`$. These give (7) since $`2(3.375+.40)/9<.84`$.

## 8. Exact check and conclusion

The additional upper bounds used are immediate from $`D=1-L(1)`$,

```math
\begin{aligned}
  D&\le1-\alpha B/3,\\
  D&\le1-\alpha B/3-(3/56)(B-(1-2R)_+),\\
  D&\le1-\alpha B/3-11/100\qquad(R=1).
\end{aligned} \tag{8}
```

The last uses $`3/35+11/560+3/640=493/4480>11/100`$. The six nonnegative variables $`k,t,B,R,D,c`$ with $`t,B,R,D\le1`$ cannot satisfy (5)–(8), including (6a). Run the [rational checker](check.py) with

    python3 -IB check.py

It splits at $`B=1,R=1,R=1/2,B=R,c=1+B`$ where the relevant comparison occurs, and at $`t=8/11,10/11`$, using $`t=B`$ also below the latter threshold. For simplicity it retains some inconsistent cases. The two alternatives in each positive part of (7) are both required. This gives 78 linear systems. For each the checker finds a nonnegative rational combination of the affine rows written as $`f\ge0`$. It separately checks that all variable coefficients in the combination are nonpositive and that its constant is negative. The smallest margin is $`9/549200`$ with coefficients summing to at most one. The checker also tests the local residue counts and the rounded constants. It does not check the limiting argument or the separate [weight computation](../five-matches/check.py).

This contradiction proves $`\bar z\le0`$ and shows that equality forces $`\bar D=0`$. The expected value of $`\bar z`$ is $`3(1-\int F)\ge0`$ by the marginal law of each sample, so $`\bar z=\bar D=\bar H=0`$ almost surely. Thus the total limiting mass is one and there is no positive mass above two in $`U_6`$.

If stability fails on a further subsequence, adjust the retained lists by $`o(N)`$ positions within the height to size $`N-1`$. The measure hypothesis is preserved. By the [branching theorem, Theorem 2](../branching.md), on a further subsequence there is a fixed small $`\xi>0`$ for which all but $`o(N)`$ integers with $`2<q/N<2+\xi`$ and $`1-\varphi(q)/q<\xi`$ are present, since no higher multiple is in range. Such integers in $`U_6`$ have positive lower density in that interval. Indeed first avoid every prime through a large fixed cutoff $`P`$ and then bound the remaining mean deficit by $`\sum_{p>P}p^{-2}`$ in the limit, by progression counts and truncation as in the [application, Section 4](../application.md). This contradicts the vanishing upper mass. Restoring the outliers proves the result.

OpenAI Codex and collaborating AI agents developed this argument and checker under human direction. The [repository license](../../../../LICENSE) covers the code and excludes the written mathematics.
