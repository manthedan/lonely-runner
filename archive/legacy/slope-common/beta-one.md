# A second moment with unit and multiplier restrictions

[Main results and proof index](README.md)

This note uses [the local notation](../slope-radial/local.md) and [the expansion](../slope-radial/phases.md). Write $`X=M/N`$, assume $`\|B\|\ll X^{-2-\epsilon}`$, $`0<\epsilon<1/10`$, and take positive parameters

```math
10^6 d(\kappa+\rho)<\epsilon.
```

Throughout this note $`\beta=1`$, so $`G=\gamma/\delta`$, $`A=C\delta`$, $`W=w/G`$, and $`(W,A)=1`$. We restrict to $`\delta\le X^\kappa`$, $`U\ge X^{1/12}`$ and $`D\mid C`$, $`D\le L^{o(1)}`$ as in the local cuts. The narrowing prime $`q`$ is fixed before taking $`N\to\infty`$.

## 1. An aggregate over numerator divisors

Write $`\vartheta(y)=\varphi(y)/y`$ and $`\nu=a^\top/v\in\Lambda_v^*`$ using the original row $`a`$, so $`\nu`$ has index one. Let $`K\ge1`$ be dyadic, $`K\le X^\kappa`$, and

```math
H_D=U/(qKD).
```

For positive $`k\le X^\kappa`$, $`(k,C)=1`$, take the following sums, writing $`a`$ also for an integer numerator in reduced ratios:

```math
S_k(W)=\frac{qK}{U^2\delta}\sum_D D
\sum_{\substack{1\le |a|\ll H_D,\ 1\le c\ll H_D\delta\\
(a,c)=1,\ (c,C/D)=1,\ k\mid c}}
\sum_{\substack{\xi\in\Lambda_{v,D}^*\\|\xi|\le X^\rho}}
A_{D,a,c,\xi}\ e\left(\frac{a\bar c\,\eta_\xi W}{C}\right).
\tag{1}
```

Here $`e(x)=\exp(2\pi i x)`$, $`\bar c`$ is the inverse modulo $`C/D`$, and the index $`\eta_\xi`$ is divisible by $`D`$. The coefficients are independent of $`W`$, bounded by $`O_J((1+|\xi|)^{-J})`$ for arbitrarily large fixed $`J`$, and vanish on the first axis. All results also hold when the coefficients depend on a bounded number of classes of $`W`$, by summing the estimates for the separate classes.

For $`R\le X^{4\kappa}`$ and $`E\mid C\delta g_v`$ with $`(E,R)=1`$ define

```math
\mathcal M_R(S)=
  \frac1N\sum_{\substack{1\le W\ll A\\
R\mid W,\ (E,W)=1}}|S(W)|^2.
```

We assume $`C\mid E`$, hence $`(R,C)=1`$. We prove

```math
\mathcal M_R(S_k)\ll
  \frac{\vartheta(E)}{\vartheta(C)}\,
  \frac1{R k}+O_q(X^{-1/50}). \tag{2}
```

The first implied constant is independent of $`q,K,k,R`$.

To see the application, write $`s=i/D=c n`$, $`u=a n`$ with $`K\le|n|<2K`$ and $`(a,c)=1`$ in the character expansion. The inverse of $`m/D`$ modulo $`C/D`$ equals $`W/(c n)`$ there. Thus the signed test has exactly the phase of (1), and the normalized coefficient before summing $`n`$ is bounded by $`qD/(U^2\delta)`$ times the Fourier decay. A condition $`l\mid i`$ with $`(l,C)=1`$ splits according to $`k=(l,c)`$ and $`l/k\mid n`$, giving a sum of the form (1) multiplied by $`k/l`$ for each $`k\mid l`$. This bound also holds when $`K<l/k`$, by the fact that $`n`$ is nonzero.

## 2. Sieve and completion

At primes dividing $`C`$ the sum of reciprocals above $`L^\kappa`$ is $`o(1)`$ by [the local divisor estimates](../slope-radial/local.md#2-divisors-near-this-length). The same holds for $`\delta`$ and $`g_v`$, since both are $`O(L)`$. For $`E`$ we can drop the primes above $`L^\kappa`$. Expand the remaining unit indicator by inclusion-exclusion, stopping any product on first exceeding $`L^\kappa`$. Use a pointwise upper bound by omitting stopped negative terms and dropping the remaining unit restriction in stopped positive terms. The result is a sum of $`L^{o(1)}`$ signed divisibility tests $`t\mid W`$ with $`t\le L^{2\kappa}`$. Indeed every product is squarefree, each appears once, and the number of available products follows from the local divisor estimate on $`C`$ and the ordinary divisor bounds on $`\delta,g_v`$. The sum of their signed reciprocal weights is at most

```math
(1+o(1))\vartheta(E)+L^{-\kappa+o(1)}
  \ll\vartheta(E).
```

This follows by taking expectations at uniform residues in the expansion before and after stopping. Here $`\vartheta(E)\ge L^{-o(1)}`$, for example by bounding the small-prime product using Mertens' estimate and using the negligible large-prime tail. The same sieve proves that among $`1\le m\le Y`$, $`Y\ge L^{3\kappa}`$, there are $`O(Y\vartheta(E'))`$ integers coprime to any divisor $`E'`$ of $`E`$.

Use a fixed nonnegative smooth majorant of the $`W/A`$ interval, rapidly decreasing with compactly supported Fourier transform. Poisson summation on $`Rt\mid W`$ gives a sum with prefactor $`A/(NRt)=U\delta/(Rt)`$ over

```math
Rt(\lambda-\lambda')\equiv r_0\bmod C,\qquad
|r_0|\ll Rt/\delta,\quad
\lambda=a\bar c\,\eta_\xi\bmod C.
```

The Fourier multiplier is bounded and is the same constant for $`r_0=0`$ at every $`t`$. Clearing denominators gives

```math
Rt\,c c'\left(\frac ac\xi-\frac{a'}{c'}\xi'\right)
  -r_0 c c'\nu\in B^{-\top}\mathbb Z^d.
```

The vector has length $`O(X^{2+6\kappa+\rho})`$ since $`U\delta\ll X`$ and $`L\ll X`$. The shape assumption forces it to vanish.

For zero physical shift this rational equality alone need not imply $`\lambda=\lambda'`$ modulo $`C`$. To use the signed sieve without such an implication, note that when the equality holds, $`c c'(\lambda-\lambda')\equiv0\bmod C`$. Thus the order of the difference divides $`(C,cc')`$. Any nontrivial order allowed for $`r_0=0`$ divides $`t`$ since $`(C,R)=1`$. We handle the possible nonzero differences below.

For each fixed pair of frequencies in this rational equality let $`b`$ be the exact order of their difference. In fact the signed sieve always gives a factor $`O(\vartheta(E))`$ here. If $`b`$ is not a squarefree product of retained primes no term survives. Otherwise the reciprocal sum restricted to $`b\mid t`$ differs by $`O(L^{-\kappa+o(1)})`$ from the corresponding unrestricted inclusion-exclusion over all products of the retained primes. To check this, group the descendants of each stopped product $`t_0`$. Their signed reciprocal sum subject to $`b\mid t`$ has magnitude at most $`1/t_0`$. It is zero if a necessary prime was skipped earlier, and otherwise is $`1/t_0`$ times a product of factors $`1/p`$ and $`1-1/p`$ up to sign. The full sum has magnitude the unit density at the retained primes divided by $`\varphi(b)`$. This proves the asserted factor before taking absolute values of the frequency coefficients.

For $`r_0\ne0`$ the prescribed nonzero difference of rational vectors gives a power saving. If $`\xi,\xi'`$ are linearly independent, each fixed pair determines both fractions exactly. This costs $`O(X^{2d\rho}U^2)`$ pairs by the box bounds. Otherwise both are on the line of $`\nu`$. Each is an integer multiple of one primitive generator with multiplier $`O(X^\rho\sqrt U)`$ by the missing first axis. The number of tuples with any prescribed difference on this line is at most

```math
X^{d\rho+o(1)} (U/(qK))^2\delta\sqrt U.
```

Indeed by Cauchy–Schwarz under translation it suffices to count equal products of a fraction and a multiplier. The divisor bound gives $`X^{o(1)}`$ choices for the factorization after the unreduced product numerator and denominator are fixed. More explicitly, for a reduced product $`b/f`$ the number of its representations is at most $`X^{o(1)}`$ times the number of admissible common factors $`t`$ with $`|b|t\ll (U/(qK))X^\rho\sqrt U`$, $`ft\ll(U/(qK))\delta`$ and $`t\ll X^\rho\sqrt U`$. Summing the square by dyadic $`t`$ costs the product of those first two upper bounds times a subpower. This proves the claim.

After restoring the prefactors in (1) and the completion, all nonzero shifts together therefore cost at most

```math
O_q\left(X^{2d\rho+10\kappa+o(1)}
(U^{-1}+U^{-1/2})\right)\ll_q X^{-1/50}.
```

Here one can count $`O(X^{6\kappa})`$ shifts per sieve term, and $`D,D'`$ and the number of their choices have subpower size. This estimate uses $`U\ge X^{1/12}`$.

## 3. Two unequal heights on one line

For the remaining zero difference take $`D\ge D'`$, write $`F=[D,D']`$ for their least common multiple, and write

```math
H=H_D,\qquad H'=H_{D'},\qquad \eta=1/8.
```

Use a dyadic scale $`1\le Z\le X^\rho`$ for the largest frequency, with the initial scale including the unit ball. We bound the count of exact coincidences by

```math
\ll_d \frac{Z^d U}{F}\frac{\delta}{k}\,\vartheta(C/D)
HH'\left(\frac{D'}D\right)^\eta J(F),
  \qquad
J(F)=\prod_{p\mid F}(1+C_d p^{-\eta}). \tag{3}
```

Write the two coordinate vectors as $`i w,j w`$ with $`w`$ primitive and put $`z=\max(|i|,|j|)/(i,j)`$. For these multipliers the count of fraction pairs is

```math
\ll\frac{\delta}k\vartheta(C/D)
HH'\left(\frac{H}{H'}\right)^\eta
z^{-1+2\eta}. \tag{4}
```

Indeed we have the direct bound $`O(H^2(\delta/k)\vartheta(C/D))`$ from the first fraction alone, applying the sieve to $`c/k`$. For a second bound replace $`c,c'`$ by $`c/k,c'/k`$ since the equality uses both multiples. The resulting ratios are still reduced. Write $`i/j=p/r`$ in lowest terms with $`r>0`$. Passing from the first ratio to the second multiplies by $`p/r`$, so the numerator and denominator of the second are $`pa/(\alpha\beta)`$ and $`r(c/k)/(\alpha\beta)`$ with

```math
\alpha=(p,c/k),\qquad \beta=(r,a).
```

If $`z=|p|`$, use $`|a|\ll H'\alpha\beta/z`$, $`\beta\mid a`$, and count $`(c/k)/\alpha\ll H\delta/(k\alpha)`$ coprime to $`C/D`$. If $`z=r`$, use $`|a|\ll H`$, $`\beta\mid a`$, and $`(c/k)/\alpha\ll H'\delta\beta/(kz)`$ with the same unit test. These applications of the sieve are valid since $`z\ll Z\sqrt U`$ and $`H/(kZ\sqrt U)\gg L^{3\kappa}`$ eventually, by the chosen margins. The second bound is therefore

```math
O\big(\vartheta(C/D)(\delta/k)HH'\tau(|p|)\tau(r)/z\big).
```

Interpolate with weights $`\eta,1-\eta`$ respectively and absorb the ordinary divisor functions in the slack $`z^\eta`$ to prove (4).

Let $`T\le\max(|i|,|j|)<2T`$ dyadically and put $`\lambda=(F,\operatorname{lcm}(|i|,|j|))`$. The index of $`w`$ is divisible by $`F/\lambda`$ by the two conditions $`D\mid i\eta_w`$, $`D'\mid j\eta_w`$. For $`T\le L^{1/10}`$ the number of possible generators is at most

```math
O_d\left(\frac{Z^d U}{T^2}\frac{\lambda}F\right).
```

In fact the long sides with $`T_l\gg L`$ from [the generation statement](../slope-radial/local.md#4-dual-coordinates) have lengths $`\gg ZL/T`$ in the shrunk box and their indices generate modulo $`C`$. Count whole blocks of side $`F/\lambda`$ there, at a bounded enlargement, so the congruence costs its full modulus. The bound for the unrestricted box uses the two longest sides, since $`w`$ is off the first axis. For $`T>L^{1/10}`$ use the unrestricted count $`O_d(Z^d U/T^2)`$.

We have

```math
\sum_{1\le |i|,|j|\le2T}
(i,j)^{1-2\eta}\lambda^{1-\eta}
  \ll T^2 J(F).
```

To see this, factor the summand over primes. Off $`F`$, bound by the sum over common divisors of the corresponding prime-power weights. Their average cost is at most $`\prod_p(1+\sum_{r\ge1}p^{-(1+2\eta)r})`$. On primes dividing $`F`$ the summand is bounded by the corresponding part of $`|ij|^{1-\eta}`$ using $`\gcd(i,j)\operatorname{lcm}(|i|,|j|)=|ij|`$. Replace each weight by its sum over divisors. The average cost there is at most $`\prod_{p\mid F}(1-p^{-\eta})^{-2}\le J(F)`$ with a suitable constant. These averages use only the count of nonzero multiples and coprimality between distinct primes.

Since $`\lambda^\eta\ll T^{2\eta}`$, summing the generator bounds with $`z^{-1+2\eta}`$ therefore costs

```math
O_d\left(\frac{Z^d U}{F}J(F)
\sum_{T\text{ dyadic}} T^{-1+4\eta}\right).
```

The omission of $`1/F`$ above $`L^{1/10}`$ costs only a bounded factor by the convergent tail and $`F=L^{o(1)}`$. This proves (3).

## 4. Summing the coefficients

Sum the dyadic $`Z`$ with rapid decay. The contribution of (3) to (2) is at most a constant times

```math
\frac{\vartheta(E)}{Rk}
\sum_{\substack{D,D'\mid C\\D\ge D'}}
  \frac{J([D,D'])\,\vartheta(C/D)}{[D,D']}
  \left(\frac{D'}D\right)^\eta.
```

Here $`qK H_D D=U`$, giving exact cancellation of the size parameters. Use $`\vartheta(C/D)\le\vartheta(C)/\vartheta(D)`$, absorbing $`1/\vartheta(D)`$ by increasing the constant in $`J`$. Write $`D=gx,D'=gy`$ with $`(x,y)=1`$, $`y\le x`$. After removing $`\vartheta(C)`$, the sum is bounded by

```math
\sum_{g\mid C}\frac{J(g)}{g}
\sum_{x\mid C}\frac{J(x)}{x^{1+\eta}}
\sum_{y\le x}\frac{J(y)}{y^{1-\eta}}
  \ll \vartheta(C)^{-2}.
```

In fact $`\sum_{y\le x}J(y)\ll x`$ by expanding the product, and $`\sum_{x\mid C} J(x)/x\ll\vartheta(C)^{-1}`$ by the Euler product. This proves (2).

## 5. A second winner restriction

At fixed $`l\le X^\kappa`$, $`(l,C)=1`$, write $`S_{(l)}`$ for a sum with the restriction $`l\mid i`$ in §1. By Cauchy–Schwarz and (2),

```math
\mathcal M_R(S_{(l)})
  \ll \frac{\vartheta(E)}{\vartheta(C)}\frac{\tau(l)^2}{Rl}
  +O_q(X^{-1/60}).
```

Indeed the multipliers $`k/l`$ contribute $`\sum_{k\mid l} k/l^2\le\tau(l)/l`$. For a corresponding positive majorant using the central bump plus its translates in place of the signed test, its zero frequency costs at most

```math
\ll \frac{qK}{U^2\delta}\sum_{k\mid l}\frac{k}{l}
\sum_{D\mid C}D H_D^2\frac{\delta}{k}\vartheta(C/D)
  =\frac{\tau(l)}{qKl}.
```

This uses the sieve on $`c/k`$ and $`\sum_{D\mid C}\vartheta(C/D)/D=1`$.

The following form of Hölder is useful for an arbitrary collection of coefficients $`b_l(W)`$ with $`|b_l(W)|\ll_\zeta l^\zeta`$ for a fixed $`\zeta=1/100`$. Use it for $`l\le X^\kappa`$, $`l\mid W`$ and $`(l,E)=1`$:

```math
\left|\sum_l b_l(W) S_{(l)}(W)\right|^3
  \ll
  \left(\sum_{l\mid W}l^{-3/4}\right)^2
\sum_l l^{3/2+3\zeta}|S_{(l)}(W)|^3. \tag{5}
```

Use the original finite $`l`$ range, with only the same coprimality conditions, also in the parenthesis. Suppose $`R_0\le X^\kappa`$, $`(R_0,E)=1`$ is required to divide $`W`$. Expand the first factor in (5) using $`l',l''`$. Then $`R=[R_0,l,l',l'']`$ is an admissible modulus in (2).

When the cube at fixed $`l`$ is bounded by its square times a positive majorant as above, the **zero frequency of the third factor** costs at most

```math
\ll_\eta \frac{\vartheta(E)}{\vartheta(C)}\frac{R_0^\eta}{qK R_0}
  +O_q(X^{-1/100})
```

for any fixed $`\eta>0`$, in the sum over these $`W`$ divided by $`N`$. Indeed apart from the prefactors we need only bound

```math
\sum_{l,l',l''\ge1}
  \frac{l^{-1/2+3\zeta}\tau(l)^3(l'l'')^{-3/4}}
{[R_0,l,l',l'']}.
```

The Euler factor outside $`R_0`$ is $`1+O(p^{-1.4})`$ and for $`p^b\parallel R_0`$ it is at most $`p^{-b}(1+O(p^{-.4}))`$ by discarding the other exponents in the denominator. This proves the claim. The error in this use of (2) remains negligible since all three indices are at most $`X^\kappa`$. This calculation isolates only the zero-frequency term. The terms with three nonzero frequencies and the costs of the outer divisor parameters are separate issues.
