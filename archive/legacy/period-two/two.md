# Two approximate rational directions at an arbitrary return scale

[Main results and proof index](README.md)

Let $`V\subset [1,N^C]`$ consist of at most $`N`$ distinct positive integers, $`C`$ fixed. A hit at uniform time $`t\in\mathbb T`$ means $`\|vt\|\le 1/N`$, and $`p_N(V)`$ is the probability of no hit. Suppose $`p_N(V)\to0`$. Fix $`0<\epsilon<1/2`$. Let $`X\to\infty`$ arbitrarily slowly and suppose there are two rationals $`r_1,r_2`$ such that all but at most $`(1/2-\epsilon)N`$ rows have

```math
|v(\theta-r_i)|\le 1/(NX),\qquad vr_i\in\mathbb Z
  \quad\text{for at least one }i\in\{1,2\}. \tag{1}
```

Call a row near if $`\|v\theta\|\le 1/(NX)`$, including any other rows satisfying this tolerance.

**Claim.** There is an almost-covering sublist $`W`$, and an $`i\in\{1,2\}`$, possibly depending on $`N`$, such that

```math
vr_i=\operatorname{round}(v\theta)\quad\text{for all near }v\in W.
```

The constants need not be effective. There is no restriction on the denominators of $`r_1,r_2`$. The proof uses [frequency separation](spectral.md) and [cyclic approximation](cyclic.md). It allows all the rows outside (1) to have arbitrary approximants or none.

## 1. Preparation

We may decrease $`X`$ to ensure $`X=N^{o(1)}`$ since that strengthens the required conclusion. Write $`U_i`$ for the rows satisfying (1) on line $`i`$. If $`r_1=r_2`$ use one copy. If there is just one nonempty line, take $`s`$ its reduced denominator and $`B`$ its maximum speed. The [simultaneous divisor theorem with speed cutoff](../tight-divisor/strength.md#2-arbitrarily-many-divisors) gives a sublist still almost covering on which $`v\le LB`$ and $`s/\gcd(s,L)\mid v`$, for $`L=k!`$ with $`k\to\infty`$ so slowly that $`L^2\le X`$.

Then $`vr_i`$ has denominator dividing $`L`$, and on a near row is within $`(L+1)/(NX)<1/L`$ of the nearest integer to $`v\theta`$. The same proof applies if one line has $`o(N)`$ rows, since the margin can be halved. The case of no nonempty line contradicts almost coverage by the union bound. It therefore suffices to rule out a sequence of failures with both $`|U_i|\gg N`$ and $`r_1\ne r_2`$. Write $`s_i=\operatorname{den}(r_i)`$.

As in [the weighted lift](lift.md#1-preparing-the-rational-directions), assign to each row its rational $`r`$ with

```math
\operatorname{den}(vr)\le N^{1/20},\qquad
|v(\theta-r)|\le N^{-1+1/20}
```

when it exists. It is unique by spacing. Take $`P\to\infty`$ so slowly that one can use $`J\to\infty`$ choices $`H=\lfloor X^{1/2}P^{4j}\rfloor\le X^{3/4}`$, $`1\le j\le J`$, with $`PH<X`$. At one choice only $`o(N)`$ assigned rows have

```math
1/(NPH)<|v(\theta-r)|\le P/(NH).
```

This follows by disjointness of the indicated error ranges. Delete these rows, which costs $`o(1)`$ in the covered measure. We do not change $`\theta`$. Call a row grouped if it is assigned and $`|v(\theta-r)|\le1/(NPH)`$. All near rows are grouped.

For $`i=1,2`$ let $`B_i`$ be the largest grouped speed assigned the rational $`r_i`$, including nonintegral approximants. Then

```math
L=\operatorname{lcm}(s_1,s_2)\ge
  \tfrac12 NPH\min(B_1,B_2). \tag{2}
```

Indeed $`1/L\le|r_1-r_2|\le(1/B_1+1/B_2)/(NPH)`$. Write $`d_i(v)=\operatorname{den}(vr_i)`$.

Choose $`\eta\downarrow0`$ sufficiently slowly, put $`R=N^\eta`$ and $`Q=N^{\eta^2}`$, and remove $`o(N)`$ more rows so that each

```math
D_i(v)=\max(d_i(v),v/B_i)
```

is either at most $`Q`$ or larger than $`R`$. To justify the choice take candidate exponents $`\eta_j=2^{-2^j}`$ on a long interval of indices whose lower end tends to infinity and whose upper end grows as slowly as needed. The excluded ranges are disjoint, so the removal follows by averaging, counting both indices $`i`$. Require in particular $`P\le Q`$ and $`\tau(n)\le Q`$ throughout any fixed polynomial range used below, by the divisor bound. We write $`R^{o(1)}`$ for quantities bounded by every fixed positive power of $`R`$ eventually, allowing any fixed powers of $`Q`$ and $`\log N`$.

Put

```math
W_i=\{v:D_i(v)\le Q\},\quad T_i=W_i\setminus U_i,\quad
V_0=V\setminus(W_1\cup W_2)
```

on the remaining list. We keep the original $`B_i`$. The two $`W_i`$ are disjoint, since a common speed would satisfy $`L\mid v d_1(v)d_2(v)`$ and $`v\le Q\min(B_1,B_2)`$, contrary to (2). Each contains its original core $`U_i`$. Indeed on that core $`D_i(v)\le1`$, and $`D_j(v)\le R`$ would yield $`L\le QR^2\min(B_1,B_2)`$, impossible by (2). Every near row in $`W_i`$ satisfies the desired equality, since $`vr_i`$ has denominator at most $`Q`$ and

```math
|vr_i-\operatorname{round}(v\theta)|\le Q/(NPH)+1/(NX)<1/Q.
```

It therefore suffices to prove $`\min_i p_N(W_i)\to0`$.

## 2. Counts

For a list $`S`$ let $`C_S`$ be the retained count, using just one interval at each actual center, that of the smallest speed in $`S`$ with this center. Write

```math
C_i=C_{U_i},\quad F_i=C_{T_i},\quad Z=C_{V_0},\qquad
A_i=\mathbf1_{\{C_{W_i}=0\}},\quad B_i^0=\mathbf1_{\{C_i=0\}},\quad
E_i=(C_i-1)_+.
```

All the counts have bounded second moment by the [weighted variance bound](../fixed-height/scales.md). The events $`C_{W_i}=0`$ and $`C_i+F_i=0`$ coincide. Denote means by

```math
\mu_i=\int C_i,\quad h_i=\int F_i,\quad
\beta=\int Z,\quad p_i=\int A_i,\quad b_i=\int B_i^0,\quad e_i=\int E_i.
```

In particular

```math
b_i=1-\mu_i+e_i,\qquad
\mu_1+\mu_2+h_1+h_2+\beta\le 2,\qquad
h_1+h_2+\beta\le1-2\epsilon. \tag{3}
```

For $`i\ne j`$, [frequency separation (5)](spectral.md#2-two-distinct-directions) gives

```math
\int A_i C_j=p_i\mu_j+o(1),\quad
\int A_i F_j=p_i h_j+o(1),\quad
\int F_i E_j=h_i e_j+o(1). \tag{4}
```

For the last identity write $`E_j=C_j-1+B_j^0`$. The argument applies unchanged with (2) in place of its spacing hypothesis $`L\gg N\min(\max W_1,\max W_2)`$, since this loses at most a factor $`Q=N^{o(1)}`$ in its frequency count. Moreover

```math
\int B_i^0 E_j=b_i e_j+o(1) \tag{5}
```

by the same argument for $`C_j`$ and ordinary independence up to $`o(1)`$ of the two core indicators. For the latter their common nonzero frequencies are multiples of $`L`$, so use (2) and [the indicator tail estimate (3)](spectral.md#1-a-logarithmic-moment) on the slower side.

The additional estimates we need are

```math
\begin{aligned}
  \int A_i Z&=p_i\beta+o(1),\\
  \int A_i C_j Z&=p_i\mu_j\beta+o(1),\\
  \int B_i^0 E_j Z&=b_i e_j\beta+o(1).
\end{aligned}\tag{6}
```

Here the products involve actual counts on the time circle. The middle identity needs both a Fourier estimate and a truncation argument. We first give the deduction to clarify the role of each estimate.

## 3. The deduction

Suppose on a subsequence both $`p_i`$ are bounded below. Pass to joint limits of the bounded quantities above, keeping the notation for their limits. Write $`M_{ij}`$ for the limit of $`\int A_i E_j`$, passing further if needed. Since $`A_i\ge B_i^0-F_i`$, (4) and (5) give

```math
M_{ij}\ge (b_i-h_i)e_j. \tag{7}
```

On $`A_i B_j^0=1`$, all remaining hits are counted by $`F_j`$ or $`Z`$, except that all may fail on a set of measure $`o(1)`$. Consequently

```math
\int A_i B_j^0\le\int A_i(F_j+Z)+o(1),\qquad
\int A_i B_j^0(1-Z)\le\int A_i F_j+o(1).
```

Using $`B_j^0=1-C_j+E_j`$, the first inequality gives

```math
M_{ij}\le p_i(h_j+\beta-1+\mu_j)
  \le p_i(1-\mu_i-h_i). \tag{8}
```

The second gives, by (6) and $`A_i E_j Z\le B_i^0 E_j Z`$,

```math
p_i D_j\le b_i e_j\beta-M_{ij},\qquad
D_j=(1-\beta)(1-\mu_j)-h_j. \tag{9}
```

By (8), $`1-\mu_i-h_i\ge0`$, so $`b_i-h_i\ge e_i\ge0`$. If $`D_j>0`$, then (7) and (9) imply $`e_j>0`$ and $`\beta b_i>b_i-h_i`$. In the case $`b_i-h_i>0`$ combine (7)–(9) to get

```math
D_j\le(1-\mu_i-h_i)\left(\frac{\beta b_i}{b_i-h_i}-1\right)
  \le h_i-(1-\beta)b_i\le-D_i. \tag{10}
```

The case $`b_i-h_i=0`$ is impossible. Indeed then $`e_i=0`$ and $`\mu_i+h_i=1`$. By the first inequality of (8), $`\mu_j+h_j+\beta\ge1`$. Equality is therefore forced in the total mass bound of (3). In particular the discarded mass $`2|U_i|/N-\int C_i`$ tends to zero on the sequence. Together with $`e_i=0`$ this contradicts the [packing gap](../torus-lines/packing.md) for the positive proportion of rows in $`U_i`$, applied at a fixed smaller total width.

By (3),

```math
D_1+D_2\ge\beta(1-\beta-h_1-h_2)\ge2\epsilon\beta.
```

If $`\beta>0`$, some $`D_j>0`$, contradicting (10). If $`\beta=0`$, (9) gives $`D_j\le0`$ for both indices, forcing both to vanish. Then $`M_{ij}=0`$ by (9) and $`e_j=0`$ by (7). Again $`b_j-h_j=0`$ is impossible. This proves the deduction.

## 4. Low-order test functions

We prove the first two lines of (6). All estimates here are on the original sequence, before passing to limits. For each $`i`$ we have the two classes of frequencies

```math
\mathcal S_i=\{n:\operatorname{den}(n r_i)\le R^{1/1000},\
|n|\le NB_i R^{1/1000}\}.
```

For a trigonometric polynomial $`P_i`$ supported on $`\mathcal S_i`$ with $`\|P_i\|_\infty\le R^{o(1)}`$ we claim

```math
\int P_i Z=\beta\int P_i+o(1),\qquad
\int P_i C_j Z=\mu_j\beta\int P_i+o(1)\quad(i\ne j).
\tag{11}
```

For the second assertion it is enough throughout to consider nonnegative polynomials, or real polynomials shifted by constants within the same size bound. We provide direct bounds for the smoothing errors as well.

We describe explicit positive upper and lower smoothings of the retained counts. Put $`a=1/1000`$, $`\delta=R^{-a}`$ and choose $`J=\lceil 10^5(C+1)/\eta\rceil`$, so $`J=R^{o(1)}`$ by the slow choice of $`\eta`$. In phase coordinates on the real line replace the interval of radius $`1/N`$ by the interval of radius $`(1\pm\delta)/N`$ convolved with $`J`$ copies of the uniform probability density on $`[-\delta/(JN),\delta/(JN)]`$. The plus version dominates the original interval and the minus version is dominated by it up to endpoints. Their integrals are $`2(1\pm\delta)/N`$, and their Fourier transforms at real frequency $`u`$ are bounded by

```math
\frac{4}{N}\min\left(1,\frac{JN}{\delta |u|}\right)^J. \tag{12}
```

For each retained center of a speed $`v`$ use this smoothed profile at the phase distance $`v(t-z)`$, periodizing on the time circle. Denote the resulting counts by $`C_j^\pm,Z^\pm`$.

The first assertion in (11) and the second for nonnegative $`P_i`$ will follow by squeezing between the two smoothings. All errors below are $`O(R^{-c})`$ for some absolute $`c>0`$ up to factors $`R^{o(1)}`$, so one may then shift a signed real polynomial by its supremum norm and subtract. The complex case follows by linearity.

As in [the proof of (2)](spectral.md#1-a-logarithmic-moment), the Fourier coefficients of $`C_j^\pm`$ at nonzero $`m`$ in a fixed polynomial range are $`N^{-1}R^{o(1)}`$ in absolute value or smaller, by the Ramanujan sum bound and (12). They are supported on multiples of $`s_j`$. We can truncate at $`|m|\le NB_j R^{3a}`$ with uniform error $`O(N^{-10(C+1)})`$. Indeed for larger $`m`$ use the trivial bound $`v`$ on the numerator sum for each row and apply (12) at $`|u|=|m|/v`$, summing the rapidly decreasing tail. The constant coefficient is $`(1\pm\delta)\int C_j`$.

For a speed $`w\in V_0`$ expand the retained numerator mask as

```math
r_w(h)=\sum_{d\mid(w,h)}a_w(d),\qquad |a_w(d)|\le\tau(w).
```

This is ordinary Möbius inversion on the divisors of $`w`$. We may truncate to $`d\le R^a`$, with error $`O(R^{-a+o(1)})`$ when integrated against $`P_i`$ or $`P_i C_j^\pm`$. The error against $`P_i`$ alone is immediate from the mass bound $`4/(Nd)`$ for a row on the subgrid $`w/d`$. We give the product argument.

For a fixed $`w,d`$, the contribution from coincident centers against $`C_j^\pm`$ is at most $`4/(Nd)`$ because at most one interval of $`C_j^\pm`$ is retained at each point of the $`w/d`$-grid. For distinct centers use the enclosing intervals of radii $`2/(Nw)`$ and $`2/(Nv)`$ for any row $`v`$ of $`C_j^\pm`$. If $`G=\gcd(w/d,v)`$ and $`L'=\operatorname{lcm}(w/d,v)`$, the nonzero displacements contribute at most

```math
G\sum_{h\ne0}\Phi(h/L')\le G L'\int_{\mathbb R}\Phi
  =16/(N^2 d),
```

where $`\Phi`$ is the real overlap length, even and decreasing on the positive half-line until zero. Sum over $`v`$, then over $`w,d`$ with the divisor bounds to get the claimed error. This also controls the change in the constant coefficient of $`Z^\pm`$.

The term at $`w,d`$ on this subgrid has frequencies $`k w/d`$, and each coefficient has absolute value at most $`4\tau(w)/(Nd)`$ by (12) at $`u=k/d`$. Keep only $`|k|\le N d R^{3a}`$, with negligible uniform error by (12). The part with $`k=0`$ gives the required main terms in (11) up to the smoothing and truncation errors. Indeed

```math
\int P_i C_j^\pm=(1\pm\delta)\mu_j\int P_i+o(1),
```

since for each $`q\le R^a`$ the frequencies with $`s_i\mid nq`$ and $`s_j\mid n`$ have spacing at least $`L/q`$, so (2) gives $`O(R^{5a})`$ nonzero frequencies in the intersection even by summing over all $`q`$. Each has the preceding small coefficient of $`C_j^\pm`$.

## 5. The nonconstant sums

For the nonzero $`k`$ terms first consider the pairing with $`P_i`$ alone. Their coefficient at each nonzero frequency $`n`$ of polynomial size is at most $`N^{-1}R^{o(1)}`$ in absolute value. Indeed $`w/d`$ must divide $`n`$, and for each $`w/d`$ summing $`1/d`$ over $`d\le R^a`$ costs $`O(\log N)`$. The number of pairs $`k,w`$ at any fixed $`d`$ contributing on $`\mathcal S_i`$ is at most

```math
O\big(N^{2}R^{-1+5a+o(1)}\big).
```

To see this, for each $`w`$ either $`d_i(w)>R`$ or $`w>RB_i`$. In the first case $`s_i\mid q k w`$ for some $`q\le R^a`$, so $`k`$ is a multiple of $`d_i(w)/\gcd(d_i(w),q)`$. Sum the resulting count over the eligible $`q`$, which can be taken to divide $`s_i`$ and hence number only $`R^{o(1)}`$. In the second case $`|k| w/d\le NB_i R^a`$ bounds $`|k|`$ directly. The displayed bound follows using $`d\le R^a`$. Summing over $`d`$ and using the coefficient bound gives squared norm $`O(R^{-1+6a+o(1)})`$ on these modes. Cauchy proves the first assertion in (11). The same argument handles the constant coefficient of $`C_j^\pm`$ in the second assertion.

It remains to handle the nonzero $`m`$ from $`C_j^\pm`$ and nonzero $`k`$ simultaneously. On $`\mathcal S_i`$, write $`H(n)`$ for the sum of the products of their Fourier coefficients subject to

```math
m+k w/d=n,\qquad s_j\mid m.
```

For fixed $`n,w,d`$ the admissible $`k`$ number $`O(NR^{-1+4a})`$. Indeed if $`d_j(w)>R`$, then $`k w\equiv n d\bmod s_j`$ gives a single class modulo $`d_j(w)`$ if soluble. Otherwise $`w>RB_j`$, and $`|k w/d-n|\le NB_j R^{3a}`$ gives the same bound. Summing over at most $`N`$ speeds and $`R^a`$ divisors with the individual coefficient bounds gives

```math
\max_n |H(n)|\le R^{-1+5a+o(1)}.
```

In the other direction, for each fixed $`k,w,d`$ and $`q\le R^a`$, the $`n`$ with $`s_i\mid nq`$ and $`s_j\mid n-k w/d`$ have spacing at least $`L/q`$. The simultaneous bounds on $`|n|`$ and $`|m|`$ restrict $`n`$ to an interval of length at most $`2N\min(B_i,B_j)R^{3a}`$. Thus (2) bounds the number of $`n`$ for each fixed $`k,w,d`$ by $`O(R^{5a})`$, even summing over $`q`$. There are at most $`O(N^2R^{5a})`$ choices of $`k,w,d`$, each product of coefficients at most $`N^{-2}R^{o(1)}`$. Consequently

```math
\sum_n |H(n)|\le R^{10a+o(1)},\qquad
\sum_n |H(n)|^2\le R^{-1+15a+o(1)}.
```

Another Cauchy gives (11).

## 6. Replacing the tests

For $`F=A_i`$ or $`B_i^0`$ there is a trigonometric polynomial $`P_i`$ supported in $`\mathcal S_i`$ with

```math
\|P_i-F\|_2=o(1),\qquad \|P_i\|_\infty\le R^{o(1)}, \tag{13}
```

such that $`|P_i|^2`$ is also supported in $`\mathcal S_i`$.

Indeed project onto modes with $`\operatorname{den}(nr_i)\le R^{a/3}`$. By [the logarithmic moment estimate (1)](spectral.md#1-a-logarithmic-moment) this costs squared norm $`O(\log Q/\log R)=o(1)`$. The projection has operator norm at most $`\tau(s_i)^2`$ on bounded functions. For each exact order $`q\mid s_i`$, write the projection by Möbius inversion as a signed sum of at most $`\tau(q)`$ projections onto orders dividing a divisor of $`q`$, each of which averages a subgroup of shifts. Sum over the allowed orders. Finally take the Fejér mean at cutoff $`\lfloor NB_i R^{a/3}\rfloor`$. The cost in $`L^2`$ tends to zero by [the tail estimate (3)](spectral.md#1-a-logarithmic-moment) with $`\max W_i\le QB_i`$, splitting at $`NB_i R^{a/6}`$ to bound the change of the multipliers on the low frequencies. This averaging preserves the asserted supremum bound. Taking differences of supported frequencies multiplies their denominators at worst and doubles the frequency cutoff, proving the support claim for $`|P_i|^2`$.

By the bounded second moment of $`Z`$, (13) suffices to replace $`P_i`$ by $`F`$ in the first assertion of (11). For the second pairing we first prove uniform integrability of $`C_j Z`$. For fixed positive integer $`K`$,

```math
\int \min(C_j,K) Z
  =\beta\int\min(C_j,K)+o(1).
```

Indeed the bounded truncated count has period $`1/s_j`$ and variation $`O(NB_j)`$, since truncation is Lipschitz. Its Fejér mean at cutoff $`NB_j R^{a/3}`$ converges to it in $`L^2`$ by the same tail argument (with constant depending on $`K`$), and is a test on $`\mathcal S_j`$. Use the first assertion of (11) with indices interchanged. On the other hand $`\int C_j Z=\mu_j\beta+o(1)`$ by (11) with constant test one.

Subtracting and using the second moment bound for $`C_j`$ yields

```math
\int_{\{C_j>2K\}} C_j Z\le 2\int (C_j-K)_+ Z\ll 1/K+o_K(1).
```

On $`C_j\le2K`$, the part with $`Z>K^2`$ costs $`O(1/K)`$ by the second moment of $`Z`$. This proves uniform integrability.

Now (11) applied to $`|P_i|^2`$ gives

```math
\int |P_i|^2 C_j Z=\mu_j\beta\int |P_i|^2+o(1)=O(1).
```

The tails just estimated therefore contribute $`O(1/\sqrt K)+o_K(1)`$ to the pairing with $`P_i`$, by weighted Cauchy. They have negligible cost also with the bounded $`F`$. On the bounded remainder use (13). This proves the second assertion in (11) with $`F`$ replacing $`P_i`$, and hence the first two identities of (6).

## 7. The two core events

For the last identity of (6), it remains to prove

```math
\int B_i^0 B_j^0 Z=b_i b_j\beta+o(1). \tag{14}
```

Indeed we already have the other two pairings with $`B_i^0`$ for $`E_j=C_j-1+B_j^0`$.

Use the uniform time $`t+(x+m)\theta`$ with $`t,x`$ independently uniform on $`[0,1)`$ and $`m`$ uniform on the integers $`0,\dots,H-1`$. For line $`i`$ replace its core phases by $`vt+(v r_i)x`$, with total change $`O(H/X)=o(1)`$ in hit probability. This replacement costs $`o(1)`$ even paired with $`Z`$, by Cauchy. The resulting indicators are bounded functions of the two independent primitive phases $`s_i(t+x r_i)`$, each of mean $`b_i`$. We keep the notation $`B_i^0`$ for these lifted indicators in the rest of this section.

Retain the original masks for $`Z`$, chosen within $`V_0`$, for every subcollection in the following argument. Split off the grouped rows with $`q_v=\operatorname{den}(vr)\le P`$ and use the rational shift $`r`$ in place of $`\theta`$ on them.

The integrated absolute error of this replacement is $`O(1/P)`$ by interval symmetric differences, even for the retained masks. For each common $`r=r_0/s`$ let $`C_r`$ denote the contribution of this subcollection, and set

```math
M_r(t)=\mathbb E_{y\bmod s} C_r(t+y/s).
```

The mean in $`m`$ of the exact-shift counts may be replaced by $`\sum_r M_r(t+x r)`$ in $`L^1`$, at cost $`o(1)`$. Here the masks may have period $`s`$ rather than $`q_v`$ along the orbit. To justify the estimate use the projected centers in [the cyclic lemma §1](cyclic.md#1-a-projected-center). For each fixed $`x`$, in a group with rational $`r`$ write $`t+xr=(u+y)/s`$ modulo one, with $`u`$ uniform on $`[0,1)`$ and $`y`$ independently uniform modulo $`s`$. At each projected center the profile as a function of $`y`$ is a translated gcd mask of size at most one. The sum of the squared errors within these centers after averaging $`m`$, integrated and summed over all groups, is $`O(\delta_H)`$ by (4) there, with $`\delta_H\to0`$ uniformly in the moduli. The expected total number of active projected centers is at most

```math
\sum_v 2 q_v/N\le2P
```

by counting the unmarked intervals in the projected phase. Hence Cauchy gives $`O(\sqrt{P\delta_H})`$ for the sum of the $`L^1`$ errors. Take $`P`$ in §1 slowly enough that this tends to zero for all $`H\ge X^{1/2}`$ used here.

The remaining rows of $`V_0`$ satisfy the hypotheses of [the cyclic lemma](cyclic.md) with $`Y=P`$, by the gap in §1. Apply its conclusion. In total $`\mathbb E_m Z(t+(x+m)\theta)`$ may now be replaced in $`L^1`$ by the ungrouped mean plus the sum of $`M_r(t+xr)`$ over all grouped parts of $`V_0`$, combining those with the same $`r`$. These means sum to $`\beta`$.

For either distinguished direction $`r_i`$ all grouped rows in $`V_0`$ have $`q_v>R`$, since $`v\le B_i`$ and $`D_i(v)>R`$. At any projected center their aggregate weight is at most $`\tau(s_i)/R=o(1)`$. Indeed all active rows with the same denominator require the same residue modulo that denominator, and the original masks charge at most one per actual center. The reduced-center profiles have the same weights and radii at all reduced numerators by the unit symmetry in [the weighted lift §3](lift.md#3-cost-at-a-projected-center), and all radii are small enough since $`q_v\le N^{1/20}`$. Hence the weighted variance bound replaces each such $`M_{r_i}`$ by its mean at cost $`o(1)`$.

Finally each $`M_r`$ off the two distinguished directions has nonzero Fourier coefficients bounded by $`N^{-1+o(1)}`$ at polynomially bounded frequencies, since it is a periodic projection of a sum of retained rows. Its total variation is polynomially bounded. Thus [the two-direction Fourier estimate (6)](lift.md#5-testing-two-core-directions) applies to the lifted core indicators, giving total error $`o(1)`$ upon replacing all other projected counts by their means. This proves (14), completing the proof.
