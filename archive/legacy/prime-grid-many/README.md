# Three unrestricted primes in the divisibility counts of a tight grid

**AI-assisted computational preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

The lower bound of three quarters holds with arbitrary powers of **three** exceptional primes. The previous [two-prime argument](../prime-pair-grid/README.md) used a common list of integers at each scale and tested that list on a single rational grid. Here we combine many rational grids with different cardinality requirements. We also need an inequality at scales where the common list is unavailable.

## 1. Statement

Take sets $`A_N`$ of at most $`N`$ distinct positive integers. Assume almost coverage and tightness,

```math
\begin{split}
\Pr_\theta\big(\exists j\in A_N:\|j\theta\|\le1/N\big)&\longrightarrow1,\\
  \lim_{C\to\infty}\limsup_{N\to\infty}
|A_N\setminus[1,CN]|/N&=0.
\end{split}
```

Here $`\theta`$ is uniform modulo one, and the norm is distance to the nearest integer. Fix a set $`P`$ of three distinct primes. For a positive integer $`m`$ let $`d(m)`$ be its largest divisor supported on $`P`$. On each fixed interval $`0<a<b<\infty`$ write

```math
L_N(m)=\#\{j\in A_N:a<j/N<b,\ m\mid j\}.
```

**Theorem.** Suppose on every such interval and for every fixed positive integer $`m`$ we have

```math
L_N(m)=\frac{d(m)}{m} L_N(d(m))+o(N). \tag{1}
```

Then $`\liminf |A_N|/N>0.751`$.

More generally let $`P`$ consist of three primes and any further fixed set of primes whose reciprocals sum to at most $`1/1000`$, using the whole of $`P`$ in (1). Then $`\liminf |A_N|/N>0.7503`$.

Only divisibility frequencies are prescribed. No joint independence of the decisions to include different integers is assumed. The conclusions apply also after removing $`o(N)`$ speeds and dividing the remainder by any common factor, if the resulting list satisfies the hypotheses. Indeed the removed speeds cost $`o(1)`$ in hit probability, and division preserves that probability. The argument leaves the case of unrestricted divisibility frequencies open.

## 2. Counting at two ranges of scales

Pass to a subsequence giving the lower limit $`\rho`$ of the size divided by $`N`$, and suppose $`\rho\le0.751`$. Use both the [profile and common list](../scalar-frames/README.md#2-results) and the [transversal criterion](../diagonal-frames/transversal.md#5-vanishing-vertical-coordinate), passing further to a common subsequence.

For a set of primes $`U\subseteq P`$ put $`c_U=\prod_{p\in U}(1-1/p)>0`$. In the profile $`f(x,J)`$, $`x`$ is the scaled label, $`J`$ is its original index in the profinite integers and the reference measure is $`dx`$ times additive Haar probability. Write $`d(J)`$ for the part of $`J`$ supported on $`P`$, finite almost surely, and $`F_d(x)`$ for the mean of $`f(x,J)`$ given $`d(J)=d`$. By (1) the average of $`f(x,J)`$ over multiplication of $`J`$ by all profinite units is $`F_{d(J)}(x)`$ almost everywhere, as proved in [Scalar frames §1](../scalar-frames/README.md#1-setting-and-profiles).

Define

```math
S(t)=\sum_{m\ge1}F_{d(m)}(m/t),\qquad
\rho=c_P\sum_d\frac1d\int_0^\infty F_d(x)\,dx. \tag{2}
```

The second identity follows from tightness and the probabilities $`c_P/d`$ of the classes, summing over positive integers supported on $`P`$.

**Large arguments.** For almost every $`t>1`$ there is a random finite list $`A`$ of distinct positive integers which covers the whole circle at radius $`1/t`$ almost surely, with $`\Pr(m\in A)=F_{d(m)}(m/t)`$. In particular

```math
\mathbb E|A|=S(t),\qquad
\mathbb E\#(A\cap q\mathbb Z)=S(t/q) \quad(q\ \text{prime outside }P).
\tag{3}
```

Here $`d(qm)=d(m)`$ gives the second equality even when $`t/q<1`$. For nonintegral $`t>1`$ each covering list has size at least

```math
K(t)=\max\{\min(15,\lfloor t\rfloor),\,1+\lfloor t/2\rfloor\}.
```

The second bound follows by length. For the first we use the finite Lonely Runner theorem through fourteen positive speeds, exactly as in [the two-prime proof §2](../prime-pair-grid/README.md#2-two-scales-from-one-finite-cover). We depend on the external computer-assisted results cited there. A list of size $`j<\min(15,\lfloor t\rfloor)`$ admits a time with every distance at least $`1/(j+1)>1/t`$.

**Small arguments.** We claim

```math
S(t)\ge1\qquad\text{for almost every }\quad 1/2<t<500/751. \tag{4}
```

Take $`s=1/t`$, so $`2\rho<s<2`$ and $`s>1`$. Sample the profinite index $`\alpha`$ by additive Haar probability conditioned to be a unit at every prime in $`P`$. This is an absolutely continuous change with conditioning probability $`c_P`$. At a typical such $`\alpha`$, the quantity $`\rho_{1,\alpha}`$ in [the transversal criterion](../diagonal-frames/transversal.md#5-vanishing-vertical-coordinate) equals $`\rho`$. Indeed the conditional distribution of $`J`$ there imposes only $`\gcd(J,\alpha)=1`$, an event of positive probability. This law is invariant under units and the condition concerns only primes outside $`P`$. Unit averaging therefore reduces the integral to that of $`F_{d(J)}(x)`$ with its original distribution of $`d(J)`$.

By the criterion, in the limiting pattern of selections at the multiples of $`(s,\alpha)`$, some positive multiple is selected almost surely. Sum the single selection probabilities $`f(ms,m\alpha)`$ and then average in $`\alpha`$. For fixed $`m`$, the distribution of $`m\alpha`$ is absolutely continuous and unit invariant, with part on $`P`$ equal to $`d(m)`$. Hence the sum of the averaged probabilities is $`S(t)`$. This proves (4).

## 3. Combining rational grids

On an elementary interval $`a<t<b`$ with $`a\ge1`$, take $`k=K(a)`$. Thus $`|A|\ge k`$. We test several odd primes $`q`$ outside $`P`$, with $`b\le q`$ and $`z=\lfloor q/t\rfloor`$ constant throughout the interval.

If $`A`$ contains no multiple of $`q`$, consider all times $`i/q`$ with $`i`$ a unit modulo $`q`$. With signs identified there are $`n=(q-1)/2`$ such classes. A speed $`m`$ covers the classes $`m^{-1}\{1,\ldots,z\}`$, numbering at most $`z`$. This forces $`|A|\ge h_q=\lceil n/z\rceil`$.

For $`z=2`$ use instead

```math
h_q=\frac{n}{d}\left\lceil\frac d2\right\rceil,\qquad
d=\min\{j\ge1:2^j\equiv\pm1\bmod q\}.
```

The doubling permutation has $`n/d`$ cycles, each of length $`d`$. Each speed covers the two ends of an edge in a single cycle. Each cycle therefore costs at least $`\lceil d/2\rceil`$ speeds.

Use a nonnegative weight $`w`$ and numbers $`v_q\ge0`$ on these tests. Require $`h_q>k`$ on the support and

```math
\sum_{q:h_q\le j}v_q\le w(j-k)\qquad(j\ge k,\ j\text{ integral}). \tag{5}
```

It suffices to check this at the distinct $`h_q`$ in the support. We obtain

```math
wS(t)+\sum_q v_q S(t/q)\ \ge\ wk+\sum_q v_q. \tag{6}
```

Indeed for a list of size $`j`$, every test with $`h_q>j`$ has a multiple in the list. The other tests together cost at most $`w(j-k)`$. Take expectations and apply (3). In particular one speed may pay several tests through different divisibilities. Deleting tests preserves (5), so we can omit every $`q\in P`$ when using a table prepared for a subset of $`P`$.

## 4. Integration and costs

Each table in [the certificate](prices.txt) names a finite subset $`R`$ of $`P`$. The marker `P` is followed by the primes of $`R`$, possibly none. Every subsequent row up to the next marker is

```text
a b w q_1 v_1 q_2 v_2 ...
```

The endpoints are rational. The weights $`w,v_i`$ are given in units of $`10^{-7}`$. With $`a\ge1`$ apply (6) with the listed tests outside $`P`$. For $`a<1`$ apply (4) on the indicated interval with weight $`w`$ and no tests. Integrate with $`dt/t^2`$. Each ordinary row contributes

```math
(1/a-1/b)\left(wk+\sum_{q\notin P}v_q\right)
```

to the demand, and each row using (4) contributes $`(1/a-1/b)w`$. Write $`D_P`$ for the sum.

To bound the cost, retain even the terms with $`q\in P`$ in the following price. Sum the base weights $`w\mathbf1_{(a,b)}`$ for $`a\ge1`$. Separately sum the weights for (4) and the extra functions

```math
\frac{v_q}q\mathbf1_{(a/q,b/q)},
```

where the factor comes from changing variables in the corresponding integral of $`S(t/q)`$. Replace this separate sum by its essential supremum on each cell with cuts $`i/60`$ for $`12\le i\le60`$ and the extra cut $`500/751`$. These cells cover its support up to endpoints. Add the resulting step function to the base weights to get $`B(t)`$.

For any prime set $`U`$ put

```math
W_U(y)=\sum_{r\ge1:\ p\nmid r\ \forall p\in U}\frac{B(r/y)}r.
```

The verifier produces a number $`M\ge1`$ bounding $`W_R`$ almost everywhere, hence also bounding $`W_P`$. By (2) and Tonelli, writing $`m=dr`$ with $`d=d(m)`$ and substituting $`x=m/t`$,

```math
\begin{aligned}
  D_P &\le \int_0^\infty B(t)S(t)\frac{dt}{t^2}\\
  &=\sum_d\frac1d\int_0^\infty F_d(x) W_P(x/d)\,dx
    \le M\rho/c_P.
\end{aligned} \tag{7}
```

For each three-prime set $`P`$, the calculation in §5 exhibits a table with $`R\subseteq P`$ and

```math
c_P D_P/M>7511/10000. \tag{8}
```

This contradicts $`\rho\le0.751`$. With extra primes as in §1, take the table for the original three primes. Every extra prime exceeds all the test primes, which are less than $`1000`$. Thus the demand stays the same and the density factor decreases by a factor no worse than $`999/1000`$, by the product inequality. We obtain the promised bound since $`0.7511\cdot0.999>0.7503`$.

## 5. Exact verification

The [checker](check_many.py) verifies (5) by sorting tests by $`h_q`$ and checking every partial sum including the end of each tie. It computes the small-argument prices by sweeping the endpoints of the extra functions and the rows using (4).

Write $`J(t)=B(t)/t`$ using a right-continuous representative of $`B`$. Off the breakpoints

```math
W_R(y)=\frac1y\sum_{r:\ p\nmid r\ \forall p\in R} J(r/y).
```

By inclusion and exclusion, the number of positive integers through $`x`$ avoiding $`R`$ differs from $`c_R x`$ by at most $`E=\max(1,2^{|R|-1})`$. For nonempty $`R`$ the two signs each have $`2^{|R|-1}`$ floor errors. Thus for $`y>H`$ summation by parts gives

```math
W_R(y)\le c_R\int J(t)\,dt+\frac{E}{H}\operatorname{Var}(J).
```

The variation is twice the sum of the positive jumps of $`J`$, since $`J`$ is nonincreasing between jumps and vanishes at both ends. On each interval of constant $`B`$ the script uses a trapezoidal upper bound on 32 equal parts by convexity of $`1/t`$, rounding each part up to a multiple of $`10^{-18}`$. The cutoff $`H`$ begins at 64 and doubles while the resulting bound exceeds one and $`H<1024`$. The final bound is retained even if greater than one.

For $`0<y\le H`$, start $`W_R`$ at zero. Each jump $`z`$ of $`B`$ at $`x`$ gives a jump $`-z/r`$ at $`y=r/x`$ for every allowed $`r\le Hx`$. Round each such signed change toward positive infinity to a multiple of $`10^{-18}`$, then combine equal breakpoints. The largest running sum is an upper bound. Use for $`M`$ the maximum of one and the two bounds.

For (8) it suffices to check triples through the largest prime used in any table, either as a member of $`R`$ or as a test prime, together with the next three primes. Replace any primes beyond the largest used by the same number of smallest distinct primes beyond it. This preserves the applicable tables and the demands, and can only decrease $`c_P`$.

Run from this directory with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_many.py
```

The certificate contains 44 tables and 3,157 rows. The script checks 111,449 breakpoints in the cost sweeps and 52,394 prime triples. Linear programming was used to find weights. Their verification uses only integer and rational arithmetic, taking the common list, the transversal criterion and the finite Lonely Runner results as mathematical inputs.

The [repository license](../../../LICENSE) applies to code and excludes the written mathematics.
