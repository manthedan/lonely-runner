# Uniformity for a single prescribed partner

[Main results and proof index](README.md)

[Deterministic theorem and selectors](beatty.md)

## 1. The cost on a shell

We prove a uniform bound on the expected number of selected candidates beyond a cutoff, tending to zero as the cutoff grows. We use the selector densities (5)–(6) of [the deterministic sampling argument](beatty.md#3-smoothing-at-a-fixed-stage), including its unsmoothed version. The slope is now exactly $`\lambda`$. Write $`p_c`$ for the density factor after removing $`\zeta(2)`$, both in the smoothed case and in the unsmoothed case.

For $`Y>0`$ dyadic, consider numerator columns $`gc`$ with $`g\ge1`$, $`c=(m,n)`$ primitive, $`l_c=m+\lambda n>0`$, and

```math
x=g l_c s/d\in[Y,2Y),\qquad
L=dY,\qquad R=d(1+Y).
```

A candidate at any $`t\in B`$ requires $`l_c\ll L/g`$ and $`|n|\ll R/g`$. Let $`\mathcal C_g`$ include all primitive columns with these bounds, using fixed sufficiently large constants. By [the fixed-slope count](tail.md#1-column-counts-on-a-short-interval-of-slopes),

```math
|\mathcal C_g|\ll M_g:=RL/g^2. \tag{1}
```

Consequently only $`g\le C_1\sqrt{RL}\le C_1R`$ matter and $`RL\gg1`$ on any nonempty shell. We take $`C_1\ge2`$ sufficiently large throughout.

At fixed $`x`$ and profinite $`J`$ for the full column, let

```math
\begin{aligned}
  y_g &=d\,x/g,\qquad u_g=J/g \quad(g\mid J),\\
  A_g(w)&=1-H_{\{(g,d)\}}(y_g,u_g,w),\\
  P_g(w)&=M_g^{-1}\sum_{c\in\mathcal C_g}p_c(y_g,u_g,w).
\end{aligned}
```

Here $`w`$ denotes a one-variable coefficient with reference law $`\nu`$. We have $`0\le A_g\le1`$ and $`\int A_g\,d\nu=f_d(x,J)`$ by the multiple reading in [comparison §3](comparison.md#3-actual-bits). It is crucial that $`A_g`$ does not depend on $`c`$.

The expected number of hits on the shell is bounded by a constant times

```math
d\int_Y^{2Y}\int
\sum_{g\mid J}\frac1g
\int A_g P_g\,d\nu\,dJ\,dx. \tag{2}
```

The $`g`$ sum can be restricted to nonempty column sets. To count hits possible anywhere in $`B`$ instead, multiply by $`1+Y`$. Both bounds hold with any further restriction in $`d,x`$, in particular outside the desired cutoff. Indeed for each column use $`s=d\,x/(g l_c)`$, giving Jacobian $`O(1/Y)`$ on the actual range. Averaging over $`t`$ gives another factor $`O(1/(1+Y))`$ unless omitted. The inverse completion and change from $`u_g`$ to $`J`$ cost $`g/d`$ times $`1_{g\mid J}`$, by [the law after (5)](beatty.md#2-the-actual-sample-and-the-selector). The remaining density is $`\zeta(2)p_c`$. Extending the sum over columns by positivity and using $`M_g/(Y(1+Y))=d^2/g^2`$ gives (2).

## 2. Exceptional divisors

Write

```math
D_R(J)=\prod_{p\le C_1R}(1+v_p(J)).
```

This bounds both the number of divisors $`g\le C_1R`$ of $`J`$ and the number of squarefree divisors of $`J`$ supported on the indicated primes.

For any fixed positive integer $`k`$,

```math
\int D_R^k\,dJ\le\prod_{p\le C_1R}(1+O_k(1/p))
  \ll_k(\log(2R))^{O_k(1)}.
```

Indeed the valuations are independent with geometric tails $`p^{-i}`$. For $`z\ge2`$ the estimate $`\sum_{p\le z}1/p\ll\log\log(3z)`$ follows by taking logarithms of the Euler product for $`\zeta(1+1/\log z)\le1+\log z`$. Therefore the set $`D_R>R^{1/64}`$ has measure $`O_a(R^{-a})`$ for every fixed $`a>0`$.

From (4) of [the selector construction](beatty.md#2-the-actual-sample-and-the-selector) and (1) we always have

```math
0\le P_g\ll1+L/g.
```

Thus the sum inside (2) is $`O(R+\log(2R))`$ even on this exceptional set, and its exceptional integral is $`O_a(R^{-a})`$ at each $`x`$. In the next two sections assume $`D_R\le R^{1/64}`$.

## 3. When $`L\ge d^{-1/2}`$

In this case $`RL\gg R^{1/2}`$. Consider first $`g`$ satisfying

```math
\frac{M_g}{1+L/g}\ge R^{1/8}. \tag{3}
```

We claim that

```math
\int\left(P_g-C_2\Psi(u_g)-R^{-1/32}\right)_+\,d\nu
  \ll_a R^{-a} \tag{4}
```

for every fixed $`a>0`$ and a sufficiently large fixed $`C_2`$.

Indeed $`M_g P_g`$ is the sum of conditional expectations on the same field of independent nonnegative variables with mean $`\Psi(u_g)`$ and upper bound $`B_g=C_3(1+L/g)`$ by [the conclusion of the selector argument](beatty.md#3-smoothing-at-a-fixed-stage). Jensen, independence and $`e^x\le1+(e-1)x`$ on $`[0,1]`$ give

```math
\int\exp(M_g P_g/B_g)\,d\nu
  \le\exp\big((e-1)|\mathcal C_g|\Psi(u_g)/B_g\big).
```

Taking $`C_2`$ larger than $`(e-1)|\mathcal C_g|/M_g`$, the probability that the positive part in (4) is nonzero is at most $`\exp(-R^{3/32}/C_3)`$ by (3). The crude bound on $`P_g`$ proves (4).

For all other $`g`$ we have $`(1+L/g)/g\ll R^{-3/16}`$. Indeed if $`L/g\ge1`$, failure of (3) implies $`g\gg R^{7/8}`$. If $`L/g<1`$ it gives $`g^2\gg RL/R^{1/8}\gg R^{3/8}`$. Thus the total crude cost of these $`g`$, using $`\int A_g=f_d(x,J)`$ and $`D_R\le R^{1/64}`$, is $`O(f_d(x,J))`$ in the inner sum of (2). The same holds for the contribution from $`R^{-1/32}`$ in (4). Finally $`\sum_{g\mid J}\Psi(J/g)/g=1`$ by [prime telescoping](tail.md#2-a-primitive-pair). Since $`A_g\le1`$, we have proved for almost every $`x`$ and every fixed $`a>0`$ that

```math
\int \sum_{g\mid J}\frac1g\int A_g P_g\,d\nu\,dJ
  \ll_a\int f_d(x,J)\,dJ+R^{-a}, \tag{5}
```

including the exceptional set of §2.

## 4. Very small positions

Suppose $`L<d^{-1/2}`$. Then $`R\le2d`$ and $`l_c\ll d^{-1/2}`$ throughout each column set. In the defining count (3) of [the selector](beatty.md#2-the-actual-sample-and-the-selector), retain only the coprimality tests at primes at most $`C_1R`$. Write $`\Psi_0`$ for the product defining $`\Psi`$ restricted to those primes. Counting a single residue class modulo each squarefree divisor in the interval of length $`1/l_c`$ gives by inclusion-exclusion

```math
P_c(u_g,\eta)\le\Psi_0(u_g)+l_c D_R(J).
```

The error costs at most one before multiplication by $`l_c`$ on each divisor, regardless of the endpoint and the profinite shift. This uniform upper bound survives every translation and conditional expectation in (6) of the selector argument. Thus $`P_g\ll\Psi_0(u_g)+R^{-1/2+1/64}`$. Now

```math
\sum_{\substack{g\mid J\\g\le C_1R}}\frac1g\Psi_0(J/g)\le1
```

by the same local identity over these primes, enlarging the sum to all divisors supported there. Summing the errors costs at most another factor $`D_R\le R^{1/64}`$ away from the exceptional set. This proves (5) in this case as well.

## 5. Summation and conclusion

Use (5) in (2). The profile contributions have finite sum and their tails vanish by [transport §1](transport.md#1-one-line-information), with weight $`1+x`$ in the case of the stronger moment hypothesis. The $`R^{-a}`$ terms are summable even with this additional weight. Indeed for $`R\in[Q,2Q)`$ with $`Q`$ dyadic we have $`d\le2Q`$, and $`RL\gg1`$ gives $`Y\gg Q^{-2}`$ while $`Y\le2Q`$. There are $`O(Q\log(2Q))`$ such pairs of $`d,Y`$, each costing $`O_a(Q^{2-a})`$ after integration. Take $`a=6`$. Each fixed shell is eventually entirely inside the cutoff. This proves the uniform vanishing of the expected tail counts, both for the smoothed laws and in the transported law using actual bits.

For each fixed cutoff let the smoothing stage tend to infinity. The product of miss probabilities through the cutoff converges in expectation to the transported product by the continuous approximation in [comparison §2](comparison.md#2-the-product-of-miss-probabilities). Indeed (5)–(6) of [the selector argument](beatty.md#2-the-actual-sample-and-the-selector) bound each primitive marginal at fixed $`c`$ by a constant times $`ds\,dJ\,d\nu`$ since $`1+l_c`$ is fixed. By [the exact-slope step](beatty.md#3-smoothing-at-a-fixed-stage) and the uniform tail just proved, the expected limiting product vanishes as the cutoff grows. The expected sum of the individual hit probabilities is finite under the transported law by (2) and (5). Therefore a line is compulsory, and its zero probability of missing transfers to the actual list by the conditional bit identity. This is exactly [comparison §3](comparison.md#3-actual-bits), including the finite-count and continuity argument under the extra moment hypothesis. It proves the deterministic theorem.
