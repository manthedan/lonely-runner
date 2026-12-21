# The saturated half-interval endpoint

[Main results and proof index](README.md)

We remove the strict bound on $`B`$ in [Completeness through half the interval](half.md). Thus a tight almost cover of size at most $`N`$ containing all but $`o(N)`$ of $`[1,N/2]`$ differs from the full interval by $`o(N)`$ labels, with no other hypotheses.

Indeed by (4) of that proof $`G=B`$, and $`G\le1/2`$. Suppose from now on that $`B=1/2`$. Then

```math
F=0\text{ a.e. on }(1/2,1),\qquad
\int_{1}^{\infty} F(x)\,dx=1/2. \tag{1}
```

We first derive an equality for a whole family of angles. Two observations will rule it out. Ordering of slopes at one angle yields a power bound for the tail density. Then crossings at all other angles can be isolated even in an infinite list.

## 1. Angular saturation

Use $`1/2<v<1`$, $`1/2<a<1`$, additive Haar $`\alpha`$ and independent uniform profinite unit $`\gamma`$. For $`q\ge1`$ and integral $`n`$ put

```math
x=q v+n/2,\qquad J=q\alpha+n\gamma,\qquad
W_{q,n}=1_{\{x>1,\ |a x-q|<1/2\}} f(x,J)
```

where the term is zero off the indicated set. Then almost everywhere, writing $`W=\sum W_{q,n}`$,

```math
W=1,\qquad W_{q,n}W_{q',n'}=0
  \quad\text{if }q n'\ne q' n. \tag{2}
```

At $`a=1`$ these assertions also hold by [the previous equality case](half.md#2-equality-and-ordering-of-the-slopes) with $`d=1-v`$ and $`u=1/2`$. Indeed there $`0\le n\le q`$ follows from eligibility, and the term below $`x=1`$ vanishes by (1).

To obtain the open angular assertion, start with ordinary real bases

```math
(v,(a v-1)/s),\qquad(s,a)
```

and approach $`s=1/2`$ from above. These are smooth frame coordinates on the given open windows. At $`1/2<s<1`$ eligibility requires $`x=q v+n s>0`$ and $`|a x-q|<s`$. On $`q=0`$ only $`n=1`$ is possible, and its probability vanishes by (1). Negative $`q`$ are impossible. Fix a compact angular interval in $`(1/2,1)`$ and take $`s`$ sufficiently near $`1/2`$. Then $`q\ge1`$ requires $`x\ge(1-s)/a>1/2`$, so all terms with $`x<1`$ vanish. As in [the moving boundary argument](half.md#1-moving-the-boundary), the sum of the remaining probabilities is at least one plus the product for any specified pair in distinct directions.

First pass to the unit restriction at every prime and then to $`s=1/2`$. We detail the tail bound. At $`x\gg1`$ we have $`q\asymp x`$, $`|n|\ll x`$. Changing $`v`$ to $`x`$ costs $`1/q`$ and integrating $`a`$ costs at most $`2/x`$. For the unit restriction through primes $`p\le P`$ let $`\rho^{(P)}_{q,n}`$ denote the index density. The estimate (10) of [direct replacements](direct.md#4-passing-to-8) gives

```math
\sum_{1\le q\le X,\ |n|\le X}\rho^{(P)}_{q,n}(J)
  \ll X^2
```

also here, by symmetry in the sign of $`n`$ and the bound $`O(q)`$ on the $`n=0`$ density. The latter uses the bounded density of $`\alpha`$ before full restriction. The estimate holds at the limit as well by (2) of [the moving boundary argument](half.md#1-moving-the-boundary). Consequently the integrated tail for $`x>T`$ costs $`O(\int_T^\infty F)`$ uniformly. Fixed terms pass as in that argument, using $`dx=q\,dv`$ and null angular boundaries, along a full-measure sequence of $`s`$ for the second limit. This proves the lower inequalities for $`W`$.

For fixed $`a`$ and almost every $`x>1`$, there is exactly one positive integer $`q`$ with $`|ax-q|<1/2`$. The possible $`n`$ with $`v\in(1/2,1)`$ then form a complete residue system modulo $`q`$. Their densities sum to $`q`$, cancelling $`dv=dx/q`$. Thus the integral of $`W`$ in $`dv\,d\alpha\,d\gamma`$ equals $`1/2`$, proving (2).

## 2. An occupied line on a rectangle

At $`a=1`$ almost every $`(v,\alpha,\gamma)`$ has a unique occupied primitive direction, with its slope nonincreasing in $`v`$ almost everywhere by [ordering of slopes](half.md#2-equality-and-ordering-of-the-slopes). Thus there are coprime integers $`m\ge1`$, $`0\le h\le m`$, and a nonempty interval $`I\subset(1/2,1)`$ such that, on a positive-measure set of $`\alpha,\gamma`$, the direction $`(m,h)`$ is occupied for almost every $`v\in I`$. Indeed some slope has positive product measure, and its level set at fixed profinite inputs is an interval up to null sets, so one may select a subinterval with rational endpoints.

Write $`y=mv+h/2`$, $`K=m\alpha+h\gamma`$. At $`a=1`$ the sum on this ray is

```math
C(v,K)=\sum_{\substack{j\ge1,\ jy>1\\ |j(y-m)|<1/2}} f(jy,jK).
```

Consequently there is a measurable set $`E`$ of $`K`$ with $`b=\Pr(K\in E)>0`$ on which $`C(v,K)=1`$ for almost every $`v\in I`$. Shrink $`I`$ so that $`|y-m|`$ stays strictly positive on its closure. Then only finitely many $`j`$ matter. Shrink once more to avoid their boundary points. Thus for an open interval of angles $`a`$ sufficiently near one, all these eligible terms remain eligible and $`m-a y`$ stays bounded away from zero. Fix a compact subinterval $`U\subset(1/2,1)`$ of positive length strictly inside that angular interval.

For large $`X`$ take

```math
\mathcal Q_X=\{q\ge1:q/X\in U\},\qquad
I_q=\{n\in\mathbb Z:(X-n/2)/q\in I\}.
```

The sizes $`|\mathcal Q_X|`$ and $`|I_q|`$ are both $`\asymp X`$, each $`I_q`$ is a consecutive block and $`|n|\ll X`$. Also

```math
0<|mn-hq|=2|m X-q y|\ll X
```

at $`v=(X-n/2)/q`$. The eligible angular window $`|a X-q|<1/2`$ is contained in the preceding open interval. By (2), for almost every large $`X`$, simultaneously for these $`q,n`$,

```math
\mathbb E_{\alpha,\gamma}
f(X,q\alpha+n\gamma)1_E(m\alpha+h\gamma)=0. \tag{3}
```

Here one applies (2) at fixed $`q,n`$, changes $`v`$ to $`X`$, and integrates over the positive-length window of $`a`$. There are only countably many pairs.

## 3. Averaged projections in the profinite indices

For $`A\in L^2(\widehat{\mathbb Z})`$ let $`T_X A`$ be the density in $`J=q\alpha+n\gamma`$ of the weight $`A(m\alpha+h\gamma)`$, averaged uniformly over $`q\in\mathcal Q_X`$ and then uniformly over $`n\in I_q`$. For each fixed $`X`$ this is bounded as an operator on $`L^2`$ by Cauchy and the bounded marginal densities. For every $`\epsilon>0`$ we claim

```math
\big\|T_X A-\mathbb E A(m\alpha+h\gamma)\big\|_2
  \ll_\epsilon X^{-1+\epsilon}\|A\|_2. \tag{4}
```

Use additive characters with indices in $`\mathbb Q/\mathbb Z`$. Put $`c(t)=\mathbb E e(t\gamma)`$, $`e(z)=\exp(2\pi i z)`$. For $`t`$ of order $`B`$, this is $`\mu(B)/\varphi(B)`$, with $`\mu`$ the Möbius function, by summing over units. On a finite Fourier polynomial, integrating over $`\alpha`$ gives

```math
\widehat{T_X A}(t)=
  \frac1{|\mathcal Q_X|}\sum_{q\in\mathcal Q_X}
\sum_{m\ell=q t}\widehat A(\ell)\,R_q(t,\ell),
  \qquad R_q(t,\ell)=\frac1{|I_q|}
\sum_{n\in I_q} c(h\ell-n t).
```

The zero coefficient is the stated mean. At $`t\ne0`$ the summands in $`R_q`$ have sum zero over a full period $`B`$, since $`\gamma`$ is a unit. Also

```math
|c(h\ell-nt)|\le |c((hq-mn)t)|
  \le\frac{(hq-mn,B)}{\varphi(B)}.
```

The first bound follows since multiplication by $`m`$ can only decrease the order, by a divisor. For the second use $`\varphi(B)/\varphi(B/d)\le d`$ for $`d\mid B`$. Over one full period the sum of the gcd's is at most $`m B\tau(B)`$, by counting divisors of $`B`$ dividing $`hq-mn`$. Since a nonzero $`hq-mn`$ has size $`O(X)`$ here, we obtain

```math
|R_q(t,\ell)|\ll
\min\left(\frac{B\tau(B)}{X\varphi(B)},
  \frac X{\varphi(B)}\right). \tag{5}
```

For fixed $`t`$ apply Cauchy with weights $`(q,B)`$, using

```math
\sum_{q\in\mathcal Q_X}(q,B)\ll X\tau(B).
```

There are $`m`$ choices of $`\ell`$ per $`q`$. By (5), $`\tau(B)\max_{q,\ell}|R_q|^2\ll_\epsilon X^{-2+\epsilon}`$, separating $`B\le X^2`$ from $`B>X^2`$ and using the elementary subpower bounds for $`\tau(B)`$ and $`B/\varphi(B)`$. Thus

```math
|\widehat{T_X A}(t)|^2\ll_\epsilon X^{-3+\epsilon}
\sum_{q\in\mathcal Q_X}\sum_{m\ell=q t}
  \frac{|\widehat A(\ell)|^2}{(q,B)}.
```

For fixed $`q,\ell`$, the sum of the reciprocal weights over $`t`$ is at most $`\tau(q)`$. Indeed write $`g=(q,B)`$ and $`b_0`$ for the order of $`m\ell`$. Then $`B=g b_0`$, and there are at most $`g`$ solutions of $`q t=m\ell`$ of that order, since multiplication by $`q`$ on the subgroup of order $`B`$ has kernel of size $`g`$. Sum over $`g\mid q`$. This proves (4) by Parseval and density.

Taking $`A=1_E`$ and applying (3) and (4) gives

```math
b F(X)\ll_\epsilon X^{-1+\epsilon}F(X)^{1/2},
  \qquad
F(X)\ll_\epsilon X^{-2+2\epsilon} \tag{6}
```

almost everywhere for large $`X`$. In particular $`\int_{1}^\infty x^{1/2}F(x)\,dx<\infty`$.

## 4. Isolating a change of eligibility

Fix $`q_0\ge1`$ and $`n_0\in\mathbb Z`$. Put

```math
y_0=q_0 v+n_0/2,\qquad a_*(v)=(q_0+1/2)/y_0.
```

Restrict $`v`$ to a compact interval inside $`(1/2,1)`$ on which $`1/2<a_*<1`$. In (2) integrate over this interval and $`\alpha,\gamma`$, taking the mean at $`a\in(a_*-\eta,a_*)`$ minus the mean at $`a\in(a_*,a_*+\eta)`$, for sufficiently small $`\eta>0`$. The difference is zero. For any finite list of columns its limit as $`\eta\downarrow0`$ is just the integral of $`f(y_0,q_0\alpha+n_0\gamma)`$ if the list includes $`(q_0,n_0)`$, and zero otherwise. Indeed another crossing would require

```math
(q_0+1/2)x=(q\pm1/2)y_0.
```

As a linear identity in $`v`$, comparing coefficients forces the plus sign, $`q=q_0`$, $`n=n_0`$. Every other fixed column therefore contributes zero in the limit by bounded convergence.

We verify that the remaining columns can be omitted uniformly. At large $`x`$ an eligible column for this test has $`q\asymp x`$, $`|n|\ll x`$ and

```math
|a_* x-q|\le 1/2+\eta x.
```

Consequently with $`k=q_0 n-q n_0`$,

```math
|k+x|=2|(q_0+1/2)x-q y_0|\ll 1+\eta x.
```

In particular $`k`$ is nonzero of size $`\asymp x`$ for small enough $`\eta`$ and large $`x`$. The angular factor from the two averages is bounded by $`O(1/(1+\eta x))`$, since the window of eligibility has length $`1/x`$. Change $`v`$ to $`x`$, costing $`1/q`$, and bound the index density by

```math
\rho_{q,n}(J)\le (q,n)/\psi(q).
```

At fixed $`x,k`$, the gcd $`g=(q,n)`$ divides $`k`$, and given $`q`$ there is at most one $`n`$. For each possible $`g`$ we have $`\sum_{q\asymp x,\ g\mid q}g\ll x`$. Thus after the $`1/q`$ cost, the sum for fixed $`k`$ is $`O(x^{1/2})`$, by the subpower divisor and totient bounds. There are $`O(1+\eta x)`$ possible $`k`$, cancelled by the angular factor. Therefore the tail $`x>T`$ is bounded by

```math
O\left(\int_T^\infty x^{1/2}F(x)\,dx\right),
```

uniformly negligible by (6). Bounded $`x`$ requires only finitely many columns. This proves that the integral at the specified crossing is zero.

Vary the compact interval and sum over $`n_0`$ at fixed $`q_0`$. Changing $`v`$ to $`y_0`$ and using the same sum of densities as in §1 gives

```math
F=0\quad\text{a.e. on }(q_0+1/2,2q_0+1).
```

These intervals cover $`(3/2,\infty)`$.

## 5. The final window

The only remaining exterior interval is $`(1,3/2)`$. Apply (1) of [the moving boundary argument](half.md#1-moving-the-boundary) at $`u=5/8`$ and $`0<d<1/8`$. For $`M=1`$, $`r=0`$ lies in the missing interval $`(1/2,1)`$, and $`r=1`$ gives $`x=1-d+5/8>3/2`$. For $`M\ge2`$ we have $`x\ge2(1-d)>3/2`$. All these contributions vanish almost everywhere, contradicting that inequality. This completes the proof.
