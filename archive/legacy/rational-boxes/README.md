# A bound on boxes of rational ratios

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

In the setting of [a short grid](../short-grid/README.md), one can bound the population in sets with many more than $`N`$ possible labels. In this statement $`A`$ is a large integer and $`B\ge16`$ is real. For a positive integer step $`g`$, set

```math
\mathcal D_g(A,B)=\{v\in\mathbb N:\ v/g=j/a\text{ in lowest terms},
\ 1\le a\le A,\ j\le N/B\}.
```

If $`V_N`$ almost covers at radius $`1/N`$, with $`|V_N|\le N`$, then

```math
\begin{aligned}
  \limsup_{N\to\infty}\frac1N\left(
    \sup_g |V_N\cap\mathcal D_g(A,B)|-|V_N|+\frac N2
    \right)
    \ll \frac{\log\log A}{\log B}
    +\frac{1}{\sqrt B}+\frac1{\log A}.
\end{aligned} \tag{1}
```

The implicit constant is absolute. For example, one may use $`B=A^\theta`$ for any fixed $`0<\theta<1`$. Taking $`A\to\infty`$ after $`N\to\infty`$ makes the right side vanish. The same holds for $`B=\exp((\log\log A)^2)`$. If $`g`$ is a multiple of every denominator through $`A`$, then $`\mathcal D_g`$ contains asymptotically $`\frac NB\sum_{a\le A}\varphi(a)/a`$ candidate labels in the first limit.

We assume $`A`$ sufficiently large. Write $`\rho`$ for a subsequential limit of the density of $`V_N`$ and choose maximizing steps. Use the notation of [the grid profiles](../short-grid/README.md#1-keeping-every-fixed-denominator), including $`F_a(U,J)`$, $`\rho_\infty`$ and the limiting covering inequality there.

## 1. The choice of observations

In [the tilted basis](../short-grid/README.md#2-a-tilted-basis), keep $`Y`$ uniform on $`(0,x)`$ and take $`x,z`$ independently uniform on

```math
\frac{1}{8A}<x<\frac{1}{4A},
  \qquad \sqrt B<z<B/2.
```

Put $`Q=(\log A)^2`$, let $`P>Q`$ and condition the Haar residue matrix on the following events.

* Its first horizontal entry $`\xi`$ is a unit through prime $`P`$.
* Its first vertical entry $`\lambda`$ is a unit at $`Q<p\le P`$.
* Its small-prime part $`\prod_{p\le Q}p^{\nu_p(\lambda)}`$ is at most $`\sqrt B`$.

Before the last condition, the entries of $`\lambda`$ at primes through $`Q`$ are independent Haar. Thus this condition removes a probability

```math
\kappa\le\frac{2}{\log B}\sum_{p\le Q}\frac{\log p}{p-1}
  \ll\frac{\log\log A}{\log B}.
```

We may suppose $`\kappa\le 1/2`$, the other case being immediate in (1). As in the tilted basis calculation, a point on denominator layer $`a`$ has integer determinant $`d`$ and must satisfy

```math
|zU-d|\le ax,\qquad
J\lambda\equiv d\bmod a,\qquad (J,a)=1.
```

Here we have stated the congruence when $`P\ge a`$, so that $`\xi`$ is a unit at all the primes of $`a`$.

If $`d=0`$, the point must be $`m`$ times the first column for some integer $`1\le m\le a/z`$. For fixed $`a`$, once $`P\ge a`$, we would have $`a\mid\lambda`$ and hence $`a\le\sqrt B<z`$, a contradiction.
Also, on every target layer $`a\le A`$, $`0<U\le 1/B`$, we have $`zU+ax<3/4`$, excluding nonzero $`d`$.

For fixed $`a`$ and a bounded real window, the other possible $`d`$ are bounded. As $`P\to\infty`$, averaging in $`Y`$ and summing the horizontal translates gives the intensity $`dU/x`$ for each nonzero determinant. The law of $`J`$ through $`P`$ is Haar independently of $`\lambda`$, by the unit condition on $`\xi`$ and the invariance under adding multiples of the first column. At primes beyond $`P`$ the density of $`J`$ is at most $`1+O(1/P)`$ in product once $`P>|d|`$. For $`J`$ coprime to $`a`$ the probability of the required congruence is at most

```math
\frac{1}{1-\kappa}
  \frac{a_*}{a\varphi(a_*)}1_{(d,a_*)=1},
  \qquad a_*=\prod_{p>Q}p^{\nu_p(a)},
```

by dropping the small-prime product bound in the numerator. Thus the upper limiting price per unit mass off the target is at most

```math
\frac1{1-\kappa}\,\mathbb E_{x,z}
  \frac{a_*}{a x\varphi(a_*)}
\#\{d\in\mathbb Z\setminus\{0\}: (d,a_*)=1,\ |zU-d|\le ax\}. \tag{2}
```

## 2. The tail in the limiting calculation

We justify (2) on all layers by the [uniform tail argument](../short-grid/tails.md), with constants allowed to depend on $`A,B`$ but uniform in $`P>Q`$. Here are the changes.

For $`d=0`$, as before $`a\mid\lambda`$. Now $`a>z>\sqrt B`$, so at least one prime factor of $`a`$ exceeds $`P`$. The density of $`\xi`$ weighted by $`1_{a\mid\lambda}`$ is still $`O_{A,B}((\log P)/a)`$, since the primes through $`Q`$ give at most the unconditional Haar probability for $`\lambda`$ divided by $`1-\kappa`$. The factor $`(\log P)`$ comes from conditioning $`\xi`$ to be a unit through $`P`$. The same bound applies to the joint density in $`(U,J)=(mx,m\xi)`$ for each $`m`$, up to the fixed density of $`x`$, since the real expansion cancels the finite index. The prescribed valuations of $`m`$ at primes through $`P`$ leave $`O(a/\log P)`$ choices as in that proof.

For $`d\ne0`$ the local bound (3) of that argument applies with an extra $`1/(1-\kappa)`$, and $`b`$ there replaced by

```math
b'=\prod_{Q<p\le P}p^{\nu_p(a)}.
```

Indeed first remove the last conditioning in the numerator. The congruence at primes through $`Q`$ contributes $`p^{-\nu_p(a)}`$ on unit $`J`$, with no restriction on $`d`$ there. At other primes the original calculations are unchanged. The sum over determinants uses only $`b'\le a`$ and the same support and slope bounds up to constants depending on $`A,B`$. This proves the required tail bound. In particular one can first let $`P\to\infty`$ on fixed layers and windows, then remove all cutoffs by integrability of the total profile.

## 3. A uniform price

For $`a\le A^4`$ the rough part satisfies

```math
\log\frac{a_*}{\varphi(a_*)}
  \ll \frac{\log a}{Q\log Q}\ll\frac{1}{\log A}.
```

Discard coprimality and average in $`z`$, extending its range down to zero at cost $`(1-2/\sqrt B)^{-1}`$. For any $`R,T>0`$,

```math
\int_0^T \#\{0\ne d\in\mathbb Z:|s-d|\le R\}\,ds
  = \sum_{n\ge1}|[-T,T]\cap[n-R,n+R]|
  \le 2RT.
```

The summands decrease on the positive half-line and their integral there is $`2RT`$. Use $`s=zU`$, $`R=ax`$ and $`T=BU/2`$. This bounds (2) by

```math
2+O\left(\kappa+\frac{1}{\sqrt B}+\frac1{\log A}\right).
```

For $`a>A^4`$ inclusion-exclusion bounds the count in (2) by $`2ax\varphi(a_*)/a_*+O(2^{\omega(a_*)})`$, where $`\omega`$ counts distinct prime factors. Since $`2^{\omega(a_*)}a_*/\varphi(a_*)\ll a^{1/2}`$ by the Euler factors, the price is at most $`2+O(\kappa+A/\sqrt a)`$.

Let $`M`$ be the limiting mass in the target, passing to a subsequence. It is the sum of the profile integrals on the corresponding finitely many windows. Thus the total price in the covering inequality is at most

```math
\left(2+O\left(\kappa+\frac{1}{\sqrt B}
  +\frac1{\log A}\right)\right)(\rho-M),
```

including the charge $`2\rho_\infty`$ in that inequality. This gives (1).

## 4. Finite checks

The [exact checks](check_boxes.py) compare 20,000 symmetric-window integrals and 52,444 congruence probabilities, and test both determinant exclusions on 3,360 target boxes.

```sh
python3 -IB check_boxes.py
```
