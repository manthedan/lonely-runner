# Mixed moments in three separated directions

[Main results and proof index](README.md)

## 1. Separation

Let $`N\to\infty`$ and take disjoint lists $`W_1,W_2,W_3,V_0`$ of distinct positive integers in $`[1,N^C]`$, at most $`N`$ in total, $`C`$ fixed. Use uniform time on the unit circle. A speed $`v`$ contributes intervals of radius $`1/(Nv)`$ at the centers $`n/v`$. Within each list keep the longest interval at each actual center. Write $`C_i`$ for this retained count on $`W_i`$ and $`Z`$ for that on $`V_0`$.

Take rationals $`r_i`$ with reduced denominators $`s_i`$ of polynomial size and positive reals $`B_i\in[1,N^C]`$. Put $`R=N^\eta`$ with $`\eta\to0`$ so slowly that $`\log N`$ and the maximal divisor count up to any fixed power of $`N`$ are $`R^{o(1)}`$. Let $`Q=R^{o(1)}\ge1`$. Assume, for $`i\ne j`$,

```math
\operatorname{lcm}(s_i,s_j)\ge c N\min(B_i,B_j),\qquad c>0,
  \qquad D_i(v)=\max(\operatorname{den}(v r_i),v/B_i),
```

and

```math
D_i(v)\le Q\quad(v\in W_i),\qquad
D_i(v)>R\quad(v\in V_0\cup\bigcup_{j\ne i}W_j).
```

Only $`D_i`$ depends on $`v`$ in the first display.

**Claim.** The identities [of the surplus lemma (1)](scalar.md#1-hypotheses-and-notation) hold for these four counts, with errors $`o(1)`$ before taking limits. All four second moments are bounded, and

```math
\int C_i(C_i-1)\le (2|W_i|/N)^2. \tag{8}
```

We strengthen the [two-direction test estimate (11)](../period-two/two.md#4-low-order-test-functions) in two ways. The count paired with an exterior count may use the entire group with small denominators. We also test a third count against two arbitrary bounded functions of the other two counts.

## 2. Cost of shared centers

Take two full grids with $`u,w`$ equally spaced centers and radii $`h,h'`$ sufficiently small. The sum of intersection lengths over pairs of **different** centers is at most $`4uw hh'`$. Indeed each displacement of mesh $`1/\operatorname{lcm}(u,w)`$ occurs $`\gcd(u,w)`$ times. The intersection length as a function of circular distance is decreasing in the weak sense and its integral over the circle is $`4hh'`$. Omitting the zero displacement makes the resulting sum at most its integral times the grid size. This proves (8) by dropping the retention on the distinct-center pairs. The identical argument applies to $`Z`$.

If $`w\notin W_j`$ belongs to one of the other lists, then

```math
\sum_{v\in W_j}\frac{\gcd(v,w)}{\max(v,w)}
  \le R^{-1+o(1)}. \tag{9}
```

First suppose $`w>RB_j`$. The sum of the gcds over $`v\le QB_j`$ is at most $`\sum_{d\mid w}d\lfloor QB_j/d\rfloor\le QB_j\tau(w)`$. Otherwise $`s_j/\gcd(s_j,w)>R`$. For $`v\in W_j`$ a divisor $`q\mid s_j`$ with $`q\le Q`$ satisfies $`s_j/q\mid v`$. Hence for any $`Y\ge1`$

```math
\begin{aligned}
  \sum_{v\in W_j,\ v\le Y}\gcd(v,w)
  &\le \sum_{\substack{q\mid s_j\\q\le Q}}\sum_{d\mid w}
    \frac{dY}{\operatorname{lcm}(d,s_j/q)}
    \le \frac{YQ\tau(w)\tau(s_j)}R.
\end{aligned}
```

Here $`(s_j/q)/\gcd(d,s_j/q)\ge s_j/(q\gcd(w,s_j))`$. Summing on dyadic intervals proves (9).

Consequently in any product of two counts from different lists, even with retention dropped on both sides and radii doubled, the entire contribution from equal centers is $`O(R^{-1+o(1)})`$. For each pair $`v,w`$ it is at most $`4\gcd(v,w)/(N\max(v,w))`$. This estimate will allow simultaneous truncation of two divisor sums.

## 3. Smoothings and subgrids

Set $`a=1/1000`$. For a count from any one list take the positive upper and lower smoothings of [Two directions §4](../period-two/two.md#4-low-order-test-functions). Thus a center $`z`$ on row $`v`$ has the smoothed phase profile at $`v(t-z)`$, periodized in time. This profile is the indicator of $`[-(1\pm R^{-a})/N,(1\pm R^{-a})/N]`$ convolved with $`J=\lceil 10^5(C+1)/\eta\rceil`$ uniform probability densities of radius $`R^{-a}/(JN)`$. Its Fourier transform at $`u\in\mathbb R`$ is bounded by

```math
\frac4N\min\left(1,\frac{JN R^a}{|u|}\right)^J.
```

The retention mask at $`n/v`$ depends on $`\gcd(n,v)`$ since it is determined by the reduced denominator. Möbius inversion writes the mask as

```math
\sum_{d\mid v}\lambda_{v,d}\mathbf1_{\{d\mid n\}},
  \qquad |\lambda_{v,d}|\le\tau(v).
```

For either smoothing discard terms with $`d>R^a`$. Against any test bounded by $`R^{o(1)}`$ the cost in the integral is $`O(R^{-a+o(1)})`$, even for a product of two counts from different lists, truncating both. For a single count the subgrid has total mass at most $`4/(Nd)`$ before the coefficient. For a product with a subgrid $`e\mid w`$, the different-center sum is at most $`16/(N^2de)`$ by Section 2. The equal-center sum after absolute summation still costs $`O(R^{-1+o(1)})`$ by (9) and the divisor bound.

The $`v,d`$ term has frequencies $`m=k v/d`$ and coefficient bounded by

```math
\frac{4\tau(v)}{Nd}
\min\left(1,\frac{JNdR^a}{|k|}\right)^J.
```

Keep only $`|k|\le NdR^{3a}`$, at negligible uniform cost. Indeed beyond this range the power gives a summable tail with ratio at the cutoff at most $`(J R^{-2a})^J\le N^{-90(C+1)}`$, and all other bounds here are polynomial. Denote any such truncated smoothing by a tilde. Its constant coefficient differs from the original mean by $`O(R^{-a+o(1)})`$. At every nonzero frequency, the sum of the absolute individual coefficient bounds there is at most $`N^{-1}R^{o(1)}`$. For $`m\ne0`$ there are at most $`\tau(|m|)`$ choices for $`v/d`$, and then summing $`1/d`$ costs a logarithm.

For $`\widetilde C_j`$ all surviving frequencies satisfy

```math
|m|\le NB_j R^{4a},\qquad \operatorname{den}(m r_j)\le R^{2a}.
```

Indeed $`v\le Q B_j`$ and $`\operatorname{den}(v r_j)\le Q`$. The same support conclusions hold for either choice of sign.

## 4. Polynomial tests

Let $`\mathcal S_i`$ consist of integers $`n`$ with

```math
|n|\le NB_i R^a,\qquad \operatorname{den}(n r_i)\le R^a.
```

Let $`P_i`$ be a trigonometric polynomial supported there, of supremum norm $`R^{o(1)}`$ or less. Write $`Y`$ for either $`Z`$ or $`C_k`$ with $`i,j,k`$ distinct. We prove

```math
\begin{aligned}
  \int P_i Y &=\int P_i\int Y+o(1),\\
  \int P_i C_j Y&=\int P_i\int C_j\int Y+o(1),\\
  \int P_i P_j C_k&=\int P_i P_j\int C_k+o(1).
\end{aligned} \tag{10}
```

Throughout we can use the truncated smoothings of the counts. For a nonnegative test sandwich it between the results with the two positive smoothings before truncation and apply Section 3 to each. For a complex test apply this to the real and imaginary parts shifted by their suprema, and to the corresponding constants. All the errors in this step and the Fourier bounds below save fixed powers of $`R`$.

For two distinct groups there are at most $`R^{8a+o(1)}`$ frequency pairs of given sum or difference under the bounds of Section 3. Indeed at fixed orders, which divide the respective $`s_i`$, the spacing is at least $`\operatorname{lcm}(s_i,s_j)/R^{4a}`$ in an interval of length at most $`2N\min(B_i,B_j)R^{4a}`$. The order choices cost only divisor factors. This applies also to the smaller supports $`\mathcal S_i`$.

For the third line of (10), the constant coefficient of $`\widetilde C_k`$ gives the main term. For each frequency on either polynomial there are at most $`R^{8a+o(1)}`$ matching pairs on the other two factors. Cauchy's inequality over these triples bounds the remaining sum by

```math
N^{-1} R^{8a+o(1)}\|P_i\|_2\|P_j\|_2=o(1),
```

using the nonconstant coefficient bounds of Section 3.

For the first line, a nonzero frequency $`l w/d`$ of $`\widetilde Y`$ on $`\mathcal S_i`$ satisfies $`|l|\le NdR^{3a}`$ and $`D_i(w)>R`$. If $`w>RB_i`$ use $`|l w/d|\le NB_i R^a`$. Otherwise $`s_i/\gcd(s_i,w)>R`$ and $`s_i\mid q l w`$ for some $`q\mid s_i`$ with $`q\le R^a`$. In particular $`l`$ runs through multiples of an integer larger than $`R^{1-a}`$ for each such $`q`$. Thus at fixed $`w,d`$ we have at most $`O(NR^{-1+5a+o(1)})`$ choices in either case. Counting $`w,d`$ as well and using Section 3, the total squared coefficient mass on these nonzero modes is $`O(R^{-1+6a+o(1)})`$. Cauchy gives the first line of (10).

For the second line, the terms with either count at frequency zero are covered by the first line and its counterpart with $`j,k`$ exchanged. At frequency $`n\in\mathcal S_i`$ let $`H(n)`$ be the convolution of the two nonconstant parts of $`\widetilde C_j,\widetilde Y`$. A term satisfies

```math
n=m+l w/d,\qquad
\operatorname{den}(m r_j)\le R^{2a}.
```

At fixed $`n,w,d`$, if $`w>RB_j`$ use $`|m|\le NB_jR^{4a}`$, which gives $`O(1+NR^{-1+5a})`$ choices of $`l`$. Otherwise $`s_j/\gcd(s_j,w)>R`$. Writing $`q=\operatorname{den}(m r_j)`$, the condition $`s_j\mid q(nd-lw)`$ gives at most one residue class for $`l`$ modulo an integer larger than $`R^{1-2a}`$, for each of the $`R^{o(1)}`$ possible $`q`$. Thus at most $`O(N R^{-1+6a+o(1)})`$ choices remain. Summing over at most $`N R^a`$ pairs $`w,d`$, the product of the individual $`w,d,l`$ coefficient and the aggregate coefficient at $`m`$ is bounded by $`N^{-2}R^{o(1)}`$. It follows that

```math
\max_n|H(n)|\ll R^{-1+7a+o(1)}.
```

Conversely fixing $`l,w,d`$ leaves at most $`R^{8a+o(1)}`$ choices for $`n,m`$ by spacing. There are $`O(N^2R^{5a})`$ initial choices, so

```math
\sum_{n\in\mathcal S_i}|H(n)|\ll R^{13a+o(1)}.
```

Hence the squared mass there is $`O(R^{-1+20a+o(1)})`$. This proves (10) by another Cauchy inequality. The second line with $`P_i=1`$ gives the two-count identities.

## 5. Replacing the tests

Let $`F_i`$ be any fixed bounded function of $`C_i`$. There is a $`P_i`$ as in Section 4 with

```math
\|F_i-P_i\|_2=o(1),\qquad
\operatorname{supp}\widehat{|P_i|^2}\subseteq\mathcal S_i.
```

This follows exactly as in [Two directions §6](../period-two/two.md#6-replacing-the-tests). The [logarithmic moment and variation estimates](../period-two/spectral.md#1-a-logarithmic-moment) apply since the count is integer valued and a bounded function on the integers is Lipschitz. Project onto orders $`\le R^{a/3}`$ and take the Fejér mean at cutoff $`\lfloor NB_iR^{a/3}\rfloor`$. The projection costs at most $`\tau(s_i)^2`$ in supremum norm by Möbius inversion, and the lost squared norm is $`o(1)`$ since $`\log Q=o(\log R)`$ and $`\max W_i\le QB_i`$. The smaller cutoffs give the asserted support for the square.

The first line of (10) persists for $`F_i`$ by the second moment bound. In fact

```math
\int |F_i-P_i|^2Y=o(1).
```

Indeed $`\int(|P_i|^2-|F_i|^2)Y=o(1)`$ by (10) and the result just proved for the test $`|F_i|^2`$. The cross term $`\int(P_i-F_i)\overline{F_i}Y`$ is $`o(1)`$ by Cauchy. This weighted approximation for both indices allows replacement in the last line of (10) by Cauchy with weight $`C_k`$.

For the middle line, $`C_jY`$ is uniformly integrable along the sequence. Indeed for any fixed $`M\ge1`$, the first line just proved with the bounded test $`\min(C_j,M)`$ and the two-count identity give

```math
\int_{\{C_j>2M\}} C_jY
  \le 2\int(C_j-M)_+Y
  = 2\int(C_j-M)_+\int Y+o_M(1)\ll 1/M+o_M(1).
```

The contribution on $`C_j\le2M,\,Y>M^2`$ is $`O(1/M)`$ by the second moment of $`Y`$. Now $`\int |P_i|^2 C_jY=O(1)`$ by (10), so on the discarded events the cost of $`P_i`$ is small by weighted Cauchy, and likewise for the bounded $`F_i`$. On the remaining part use ordinary $`L^2`$ approximation at fixed $`M`$, and then send $`M\to\infty`$. This proves the claim.
