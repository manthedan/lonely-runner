# Reducing to a narrow range of scales

[Graph lemma](README.md#2-notation-and-proof-guide) · [Next step](bad.md)

## 1. Scale selection

Suppose [Lemma 2](README.md#2-notation-and-proof-guide) fails. Use [Double Angles Compression](../double-angles/compression.md) for this $`s`$ and a sequence exhibiting failure. We check the comparisons affected by the increased $`s`$. Take exponents to base $`H`$ and pass to limits after subsequences. In the first minimization, use $`\mu_0,\nu,\alpha,l,t_0`$ for the exponents of $`P,N,h,\ell,P/\ell`$ there. The common divisor exclusions use $`P^2/N`$ saving a fixed power, and the three-edge path bounds in Compression §3 give

```math
\beta_0=3\mu_0-\nu\ge0,\qquad
t_0\le\max(\alpha-\mu_0,\beta_0)\le s.
```

Indeed $`P/Y,P^3/X`$ save powers, and when the bound on $`t_0`$ fails strictly, the two endpoint exponents $`\alpha-\mu_0-t_0,\beta_0-t_0`$ and the mixed exponent $`\alpha-\mu_0+2\beta_0-3t_0`$ are all strictly negative. In particular $`\mu_0\ge1-s/3`$ and

```math
l\ge\min(2\mu_0-\alpha,\nu-2\mu_0)\ge1-s.
```

We keep this first scale throughout and write $`\mu=\mu_0`$, $`t=t_0`$. Keep $`\asymp_*\ell`$ edges per row, denoting the row's label set by $`\mathcal L_x`$. Write

```math
\begin{gathered}
\chi=\log_H K+o(1)=\alpha+2\mu,\qquad
\gamma=\log_H(X/K)+o(1)=\nu-\mu\ge2-s,\\
\lambda=P/\ell,\quad R=K/\lambda^2,\quad
\beta=\beta_0=2\mu-\gamma,\quad b=\max(2t,\beta)\le2s.
\end{gathered} \tag{1}
```

## 2. Putting a small divisor first

We use a shortening argument based on [Dense Completion](../dense-completion/README.md#1-a-graph-lemma), suggested by the contributor of that work.

Suppose on $`\gtrsim K\ell`$ edges we can factor the label as $`p=d a`$, with $`d`$ having a limiting exponent in $`(0,.6]`$. Retain a common dyadic range $`d\asymp D`$ and write $`A=P/D`$, so $`a\asymp_* A`$. Choose one such factorization per edge. Use intermediate cells of width comparable to $`D/X`$, assigning $`d x`$ modulo one to such a cell. Call $`a`$ a continuing label there if it occurs in any of the selected factorizations through that cell. For any continuing label the cell center is sent within $`\lesssim1/Y`$ of one of the original bins. Select a dyadic number $`\asymp L`$ of continuing labels at a cell, retaining $`\gtrsim K\ell`$ paths, and write $`J`$ for the number of intermediate cells used.

On $`\gtrsim K`$ rows there are $`\gtrsim\ell/L`$ distinct first labels $`d`$ taking the row to such a cell. In particular $`\ell/L\lesssim D`$. Apply [the projection square bound (3)](../double-angles/compression.md#1-a-shortest-label-scale) to the $`J`$ cells, at label scale $`A`$ and resolution $`X/D`$. By Cauchy–Schwarz over $`\lesssim R`$ final bins this gives

```math
J L^2\lesssim R A^2(1+J P/X).
```

Indeed the $`J L`$ continuing edges up to constants have squared terminal counts summing to at least a constant times $`J^2 L^2`$ divided by the number of bins. Subpower neighborhoods of bins are allowed in that bound.

As $`R A^2/L^2=K(\ell/L)^2/D^2\lesssim K`$, the term involving $`J`$ can be absorbed by $`K P/X`$ saving a power. Thus

```math
J\lesssim K(\ell/L)^2/D^2. \tag{2}
```

If $`\ell/L`$ grows by a fixed power, use [Dense Completion Lemma 1](../dense-completion/README.md#1-a-graph-lemma) with parameters

```math
P'=D,\qquad N'=D X/K,\qquad h'=K/D^2.
```

Then $`X'=N'h'P'=X`$, $`K'=h'(P')^2=K`$, $`Y'=X/D`$, and $`(P')^3/N'=D^2 K/X`$ saves a fixed power. Both $`N'`$ and $`h'`$ have positive fixed exponent by $`\chi\ge2\mu>1.83`$ and $`\gamma>1.75`$. The rows inherit [the assignment hypothesis](../dense-completion/assignments.md#1-an-assignment-ratio). Indeed an obstruction in its equivalent form gives $`\gtrsim K`$ rows near reduced fractions at $`\lesssim K/(Q U)`$ denominators of size $`\asymp Q`$ and error $`\lesssim U/X`$, with $`Q U\lesssim K`$. Cauchy–Schwarz contradicts the original occupancy bound, allowing subpower enlargements of $`U`$. Thus (2) meets all the bin requirements of that lemma and contradicts growth of $`\ell/L`$.

We are left with $`\ell/L\lesssim1`$. By the same projection bound on the first layer, the number of distinct first edges $`(x,d)`$ is

```math
\lesssim \sqrt{J K D^2}\lesssim K.
```

Here $`K D/X`$ saves a power. Retaining rows with a subpower bound on the number of these edges costs at most half the selected paths if the bound is large enough, since each row contributes $`\lesssim\ell`$ paths. Choosing one most frequent $`d`$ per row gives a divisor of all the selected labels there on $`\gtrsim K\ell`$ retained edges. This contradicts the row-divisor exclusion in [Compression §2](../double-angles/compression.md#2-common-divisors).

We conclude that after negligible deletions every label $`p`$ has a prime $`p^\sharp`$ with

```math
p/p^\sharp\lesssim1. \tag{3}
```

Indeed otherwise on a subsequence there is a fixed $`\xi\in(0,.05)`$ such that some $`\gtrsim K\ell`$ labels have all prime factors below $`P H^{-\xi}`$. A prime above $`H^{.6}`$ would leave a complementary divisor between $`H^{\xi-o(1)}`$ and $`H^{.4+o(1)}`$. Without such a prime, take either a factor of prime size at least $`H^{\xi/2}`$ or a first product crossing that threshold, still with exponent at most $`.6`$. A common dyadic selection contradicts the exclusion just proved. Send $`\xi`$ to zero sufficiently slowly.

In particular each rough part above $`H^\theta`$ with $`\theta=.9`$ consists of exactly this prime. As in [Factors §4](../double-angles/factors.md#4-the-surviving-labels), the projection square bound lets us retain $`\asymp_*K`$ rows of degree $`\asymp_*\ell`$, with edge multiplicity $`\lesssim\lambda`$ at each label and bin, hence bin degree $`\lesssim P\lambda`$.

## 3. Small loss in row degree

We may suppose $`b>s`$. Indeed if $`b\le s`$, apply [Double Angles Lift](../double-angles/lift.md) through [Classes](../double-angles/classes.md) to the current graph. We verify the comparisons, since Double Angles assumes $`s<1/5`$ in the original scale range.

* The data of Factors used in Lift are (1), (3), the spacing and occupancy, and the row and bin bounds just obtained. In Lift (10) choose any sufficiently small positive $`\delta`$ using $`4b<\gamma`$, $`2b+\mu<\gamma`$. Relations (13)–(16) there and the label exclusions use $`\theta>2t`$ and $`\theta>b`$. The resulting exponent $`w=b-a-\tau`$ satisfies $`0\le w\le b\le s`$, with $`a,\tau`$ as in that proof.
* The two [rank ratios](../double-angles/paths.md#1-endpoint-ranks) have exponents at most $`\chi+2b-4\mu=\alpha-2\mu+2b<0`$ and $`2b+\mu-\gamma<0`$. The projection to two coordinates in Paths §2 uses $`3\mu-\chi-\gamma<0`$.
* Use [Paths §3](../double-angles/paths.md#3-the-smaller-losses) for the entire range $`0\le w\le s`$. The required strict exponent is

```math
10w+\chi-2\gamma-2\mu
  \le 10s+3-2(3-s)<0. \tag{4}
```

This gives the preimage conclusion (17) there without using Paths §4.

* The projection in [Paths §5](../double-angles/paths.md#5-projecting-back-to-the-original-rows) and the list count in Classes §1 now hold with the same inequalities of Lift (10). The ambiguity bound in Classes §2 saves a power since $`l>.75`$ for any class tolerance below $`.1`$. The sharing and entropy argument of Classes §3 therefore applies. The denominator bounds in Classes §4 follow by Lift (10), with $`E U\lesssim P^6`$ there by $`\chi\le3`$, $`b\le.25`$, $`\mu>.9`$ and small enough $`\delta`$. Thus the same argument contradicts the occupancy bound.

It remains to consider $`b>s`$. Then

```math
2t>s\ge\beta.
```

## 4. New exponents and distinct images

For the remaining argument use exponents to base $`P`$, with the same notation $`\lesssim`$ for losses up to $`P^{o(1)}`$ since $`\mu>.9`$. Write

```math
a=\alpha/\mu,\qquad T=t/\mu,\qquad
K\asymp_*P^{2+a},\quad\lambda\asymp_*P^T,\qquad
\ell\asymp_*P^{1-T}. \tag{5}
```

Then

```math
s/2<T<1/4,\qquad a+4T<2,\qquad R P/Y\lesssim1. \tag{6}
```

Indeed $`T\le\max(a-1,3-\nu/\mu)`$ from §1. For the first term use $`a\le1/\mu<12/11`$. For the second use $`4\nu>11\ge10\mu+\alpha`$. The last assertion in (6) follows because the exponent to base $`H`$ is $`\beta-2t`$.

Discard any row $`x`$ where two different labels give the same original bin. This costs a fixed power by occupancy. Indeed such a row satisfies $`\|d x\|\lesssim1/Y`$ for a positive label difference $`d\lesssim P`$. Hence it lies within $`\lesssim P/(eX)`$ of a reduced fraction of some denominator $`e\mid d`$. At $`e\asymp Q`$ take $`U\ge1`$ of size $`P/Q`$ up to subpower losses to cover these distances. Since $`Q U\lesssim P`$, Cauchy–Schwarz on the occupancy bound gives for this dyadic range

```math
\sum_{e\asymp Q}n_e(U)
  \lesssim (Q K P H^{-c})^{1/2}
  \lesssim K H^{-c/2},
```

using $`Q\lesssim P`$ and $`K\gtrsim P^2`$. There are only logarithmically many dyadic ranges.

We next [choose poorly predicted label pairs](bad.md).
