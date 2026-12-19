# Character estimates on a band

Use the conventions of [Projected sampling](projected.md#1-proposition). This chapter records estimates for one list at a time. All norms on finite groups use counting measure. Real integrals are Lebesgue integrals.

## 1. Arithmetic of the lifts

Write $`b_0=b`$ on the $`X,Y`$ lists and $`b_0=1`$ on the scalar list of (3) there. Denote the labels generically by $`z\lesssim N b_0`$, and define $`F,G`$ as in (2) there with this list and step. Use $`c=1`$ on the scalar list. The $`X`$ and scalar lists have $`z\asymp_* N b_0`$. We use the $`Y`$ list only with bounded up to subpower real offset.

Take $`t=a/q+u/(NH)`$ on a band $`q\asymp Q,\ |u|\asymp U`$ with $`U\ge1`$, or $`|u|\le O(1)`$ with $`U=1`$. Use $`P=Q U\lesssim H^2`$. Split the lifts according to $`g=(a+jq,b_0)`$ and put

```math
B=b_0/g,\qquad
\theta=(t+j)/b_0=w/(Bq)+u/(NH b_0),\qquad
w=(a+jq)/g.
```

Thus $`(g,q)=1`$, and for all $`a\bmod q`$ reduced and $`j\bmod b_0`$ with the indicated gcd, $`w`$ runs exactly once over the units modulo $`Bq`$. With $`a`$ fixed, it runs over the fiber of $`a/g`$ modulo $`q`$. All reductions between unit groups here are onto with equal fibers by the Chinese remainder theorem.

Split the multipliers $`m`$ in $`G`$ by $`d=(m,Bq)`$. Write

```math
\delta=(d,q),\quad s=d/\delta,\quad r=q/\delta,\quad
A=Bq/d=(B/s)r,\quad L=H/d,\quad m=dn.
```

Here $`d\mid Bq,\ s\mid B,\ s\lesssim1,\ (n,A)=1`$. Indeed $`s\mid m`$ so the gcd support gives this bound. We have $`L\gtrsim1`$ on nonempty pieces. The contribution at this $`d`$ is

```math
G_{q,d}(w,u)=
  \sum_{(n,A)=1}\psi(n/L)c(dn)
F\left(\frac{nw}A+\frac{nu}{LN b_0}\right). \tag{1}
```

It depends only on the reduction of $`w\bmod A`$. The lift multiplicity from units modulo $`A`$ to those modulo $`Bq`$ is at most $`d`$.

For the analytic estimates we take $`u>0`$ with $`u\asymp U`$. A negative band simply reverses the real sign in the input below. For $`|u|\le C`$ and $`U=1`$, translate $`u`$ by $`2C+1`$. The compensating phase is a fixed exponential of a constant times $`(m/H)(z/(N b_0))`$. It is a sum of separated functions of its two arguments with subpower cost. For example multiply by smooth cutoffs on a square of side $`H^{o(1)}`$ containing the supports and take a Fourier series there. The absolute coefficient sums with any fixed derivative weights cost $`H^{o(1)}`$ by repeated differentiation and summation. One may truncate at frequency $`H^{o(1)}`$ with error smaller than every fixed negative power of $`H`$, by diagonal choice of the derivative order and truncation.

These changes preserve the allowed weights and the support of $`c`$. We may thus use (1), allowing a sign $`\pm`$ in front of its real term.

Choose a smooth function $`\rho`$ supported in $`[H^{-o(1)},H^{o(1)}]`$ with all fixed derivatives $`\lesssim1`$, equal to one on the needed range of $`nu/(LU)`$. The input is

```math
F_A(w,v)=\rho(v/U) F\left(w/A\ \pm v/(N b_0)\right),
  \quad w\in\mathcal U_A,\quad v>0,\qquad
E_A=\sum_{w\in\mathcal U_A}\int_0^\infty |F_A(w,v)|^2\,dv,
```

where $`\mathcal U_A=(\mathbb Z/A\mathbb Z)^\times`$, a singleton also for $`A=1`$. The operator of (1) takes an input $`f`$ to

```math
T f(w,u)=\sum_{(n,A)=1}\psi(n/L)c(dn)\, f(nw,nu/L)
```

before lifting the output to modulus $`Bq`$.

## 2. Additive sampling

When $`A=C r`$ with $`C\mid b_0`$, and $`r`$ ranges over distinct integers comparable up to subpowers to $`R`$, all divisible by $`h_0`$, we have

```math
\sum_{r} E_{C r}
  \lesssim b_0\left(1+\frac{R^2 U}{h_0 N}\right). \tag{2}
```

Indeed the reduced fractions have spacing $`\gtrsim h_0/(C R^2)`$ by their common factor $`C h_0`$ in the denominators. Thus the real intervals have overlap at most $`\lesssim1+R^2 U/(h_0 N)`$, and $`N b_0\int|F|^2\lesssim b_0`$ by Parseval. For a single $`A`$ we always have $`E_A\lesssim b_0`$ by the same proof since $`A U\lesssim b_0 H^2`$.

## 3. Characters and the real frequency

Use the basis $`\chi/\sqrt{\varphi(A)}`$ on $`\mathcal U_A`$, with $`\chi`$ a multiplicative character and $`\varphi`$ Euler's totient function. For the real coordinate take $`v=e^y`$, multiply the input by $`e^{y/2}`$ and take the Fourier transform with kernel $`\exp(-i\tau y)`$. These transformations preserve squared norm with counting measure on characters and $`d\tau/(2\pi)`$ on frequencies. The multiplier of $`T`$ is

```math
\lambda_\chi(\tau)=
  \sum_{(n,A)=1}\psi(n/L)c(dn)(n/L)^{-1/2+i\tau}\chi(n).
\tag{3}
```

In particular $`|\lambda|\lesssim L`$. We may smoothly cut off to $`|\tau|\le U H^{o(1)}`$ in $`T F_A`$, at an error smaller than any fixed negative power on $`u\asymp_* U`$. Indeed differentiation in the logarithmic variable of order $`j`$ has cost at most $`U^j H^{o(1)}`$ per label before the elementary normalizing factors. Use integration by parts and diagonal choice as in §1. We use a cutoff between zero and one, obtained by dilating one fixed smooth function equal to one near zero.

For a character of conductor $`f`$ the following additional estimate holds through the cutoff, with a possible exception at the principal character on $`|\tau|\le H^{o(1)}`$.

```math
|\lambda|^2\lesssim L(f U)^{3/8}. \tag{4}
```

Here and below choose the exceptional subpower interval sufficiently large. To see (4) first expand $`c(dn)`$ into a subpower combination of divisibility tests $`l\mid n`$ by Möbius inversion over the divisors of $`b_0`$. Any additional divisibility condition in the multiplier can be combined with these by least common multiples. Pass to the inducing primitive character, removing extra coprimality by another such expansion. Each new length $`M`$ is $`L`$ divided by an integer, with the same smooth test at that scale and harmless character factors.

For $`f>1`$ use [the hybrid character bound and Mellin proof](../energy-height/finite.md#5-an-estimate-from-characters). They give $`\lesssim\sqrt M(f(1+|\tau|))^{3/16}`$ for this sum. The test $`x^{-1/2}\psi(x)`$ has Mellin transforms decreasing faster than any fixed inverse power on each needed vertical line, with a subpower constant for each fixed power, so the same proof applies. At $`f=1`$ the [conductor-one argument](../prime-window/operator.md#3-a-character-estimate) gives this bound after subtracting

```math
M\int_0^\infty
\psi(t)t^{-1/2+i\tau}\,dt.
```

This term is negligible beyond the stated exceptional interval by integration by parts with diagonal choice. These arguments allow all nonempty lengths $`M\gtrsim1`$, using the trivial estimate for $`M\lesssim1`$.

We also use at $`U\lesssim1`$, for all nonprincipal characters,

```math
|\lambda|\lesssim\sqrt f. \tag{5}
```

After the same reductions, complete the smooth sum by Poisson summation modulo $`f`$. The zero frequency vanishes, and every nonzero frequency has Gauss sum bounded by $`\sqrt f`$ by [multiplicative orthogonality](../energy-height/finite.md#5-an-estimate-from-characters). The remaining sum is bounded by a subpower times

```math
\frac M{\sqrt f}
\sum_{j\ne0}(1+|j|M/f)^{-2}\ll\sqrt f.
```

This proves (5) since $`|\tau|\lesssim1`$ here. We will bound the entire principal term separately whenever $`U\lesssim1`$.

## 4. Moments of the multiplier

For a divisor $`A_1\mid A`$, take any one character times all characters lifted from $`\mathcal U_{A_1}`$. On this coset, for every fixed integer $`j\ge1`$,

```math
\sum_{\chi}\int_{\mathrm{cutoff}}|\lambda_\chi(\tau)|^{2j}\,d\tau
  \lesssim L^j(A_1 U+L^j). \tag{6}
```

Indeed majorize the cutoff by a smooth nonnegative window of width $`U H^{o(1)}`$. In the $`j`$-fold product each integer $`n\asymp_*L^j`$ has coefficient $`\lesssim1`$ by the divisor bound. Character orthogonality in the square forces $`n'\equiv n\bmod A_1`$, and the integrated weight is bounded by

```math
\lesssim U\left(1+U|\log(n'/n)|\right)^{-2}.
```

For each $`n`$ the sum of the decreasing majorant over $`n'`$ is $`\lesssim U+L^j/A_1`$. Multiply by the number of $`n`$ and the count of characters to give (6). Taking $`A_1=A`$ uses all characters. Each $`A_1`$ groups them according to their restrictions to the kernel of reduction to $`\mathcal U_{A_1}`$. In fact such equal restrictions are equivalent to cancellation of their ratio on the kernel, hence to the ratio factoring through that reduction.

## 5. Individual transformed inputs

For the $`X`$ and scalar lists, the transformed input at $`(\chi,\tau)`$ is bounded by

```math
\lesssim\sqrt{A/f}. \tag{7}
```

To see this, take one label $`z`$ in $`F_A`$. In the arithmetic part the sum of $`\overline{\chi(w)} e(w z/A)`$ over units is bounded by $`\lesssim A/\sqrt f`$. Indeed write the character using its primitive character and expand the remaining unit condition by Möbius inversion. For each divisor $`l`$ of $`A`$ coprime to $`f`$ that occurs, summing on multiples of $`l`$ leaves a complete sum modulo $`A/l`$, of magnitude at most $`(A/(lf))\sqrt f`$ by lifting from the primitive Gauss sum. The character normalization thus gives $`\lesssim\sqrt{A/f}`$.

The remaining integral has amplitude $`\rho(v/U) v^{-1/2}`$ and phase $`\pm 2\pi z v/(N b_0)-\tau\log v`$. It is $`\lesssim1`$. For instance in the logarithmic variable the amplitude and its total variation are $`\lesssim\sqrt U`$, and the phase has second derivative of constant sign and magnitude $`\gtrsim U`$ since $`z\asymp_*N b_0`$. Split at absolute first derivative $`\sqrt U`$. The central interval has length $`\lesssim1/\sqrt U`$, and on either side integrate by parts with the monotone reciprocal derivative. Summing the normalized label weights proves (7). For $`U`$ growing as a positive power, the transform on $`|\tau|\lesssim1`$ is negligible to any fixed power by repeated integration by parts. In particular the principal exception of (4) can then be dropped.

On inversion, at $`u\asymp_*U`$, each spectral entry thus contributes at most

```math
\lesssim\frac{|\lambda|}{\sqrt{f U}} \tag{8}
```

per unit Fourier measure. For any spectral set, when averaging squared absolute output over $`w`$ in one fiber above a fixed $`a\bmod q`$, one may sum the squared contributions of the separate cosets of §4 with $`A_1=(A,q)`$. Indeed a character modulo $`A`$ is read on $`\mathcal U_{Bq}`$ by reduction, and the fiber direction is the kernel of reduction to $`\mathcal U_q`$. The image of this kernel in $`\mathcal U_A`$ is exactly the kernel of reduction to $`\mathcal U_{A_1}`$ by the simultaneous congruence criterion and lifting units. Thus different cosets are orthogonal on this fiber with normalized counting measure. Here

```math
A_1=(A,q)=r(B/s,\delta)\asymp_* r
```

since $`(m,b_0)\lesssim1`$. This accounts also for primes shared by $`B`$ and $`q`$.

## 6. Principal character on a short real band

If $`U\lesssim1`$ the entire arithmetic principal character contribution in (1) is at most

```math
\lesssim \frac{H}{B q}
\sum_{\ell\mid A}\ell \mu_\ell,\qquad
\mu_\ell=\frac1N\#\{z:\ell\mid z\}. \tag{9}
```

This applies also to the $`Y`$ list. Indeed before the real transform the arithmetic principal entry just averages $`F_A`$ over the units. At each label the average of $`e(w z/A)`$ has magnitude at most

```math
\frac1{\varphi(A)}
\sum_{\ell\mid(A,z)}\ell
```

by expanding the unit condition by Möbius inversion. Multiply by the subpower bound for normalized label weights, sum over $`n`$ and use $`L/A=H/(B q)`$ to obtain (9).

For each list

```math
\sum_{\ell\lesssim N b_0}\mu_\ell\lesssim1,\qquad
\ell\mu_\ell\lesssim b_0
```

by the divisor bound and direct counting. In particular for the scalar list the bound in (9) is $`\lesssim H/q`$.
