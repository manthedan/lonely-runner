# Recovering the product law

[Results](README.md) · [Measure classification](measures.md)

## 1. First moments and component intensities

Take a process as in [the statement](README.md#1-setting). We assume distinct times, real stationarity, the residue projection laws and finite second moment of the count on a unit time interval. Extra marks lie in a standard Borel space $`E`$ and are unchanged by projection. All fixed integer moduli are available by iterating prime projections.

Write $`\eta`$ for the random intensity measure of the extra marks in the real ergodic component. For a fixed modulus $`n`$, let $`\eta_j`$ be the analogous measure after projection to residue $`j\bmod n`$. By the time-average formula,

```math
\eta=\frac1n\sum_{j\bmod n}\eta_j.
```

Every $`\eta_j`$ has the law of $`\eta`$. For each event of a countable generating algebra in $`E`$ the random intensities have finite second moment. Equality in Jensen for the squares gives $`\eta_j=\eta`$ simultaneously almost surely. Thus the first intensity of the full process in the component is

```math
ds\,\eta(dx)\,d\lambda
```

with Haar probability $`d\lambda`$ on $`K`$. Indeed the rates in the original samples for each residue are $`\eta/n`$. We may condition on $`\eta`$ and still have the projection and stationarity laws, with the given first intensity in almost every component. These observations are also used in [the transfer by pair domination](../prime-removal/transfer.md#1-two-facts-about-projection-laws).

## 2. Pair transport and the initial finite coordinate

Let $`\bar\nu`$ be the expected measure counting ordered pairs with first time in $`[0,1)`$ and strictly positive gap, recording

```math
h=s_j-s_i,\quad a=\lambda_j-\lambda_i,\quad b=(x_i,x_j),
  \quad y=\lambda_i.
```

Write $`\nu`$ for its projection off $`y`$. By stationarity the initial time contributes ordinary Lebesgue measure, so a window of length $`t`$ there gives the factor $`t`$. The measures are finite for $`h\le R`$ by the second moment hypothesis. For every $`n\ge1`$ we have

```math
1_{\{a\in nK\}}\bar\nu
  =\frac1n\sum_{r=0}^{n-1}
((h,a,b,y)\mapsto(nh,na,b,ny+r))_*\bar\nu. \tag{10}
```

Indeed separate the pair count by the common residue and project, using the initial time window of length $`1/n`$. In particular $`\nu`$ satisfies [(1)](exchange.md#1-scaling-a-difference-measure).

On the part with finitely many agreeing primes, (10) gives the full measure by summing its right side for $`n\ge1`$ with input restricted to $`a\in K^\times`$. On the part with infinitely many such primes, **$`y`$ is Haar and independent of all the other entries**. To prove this, fix a modulus $`m`$ and partition the infinite-agreement part by the first agreeing prime $`p>P`$ for any cutoff $`P`$. For each piece use (10) with $`n=p`$. All tests of $`h,a,b`$ and membership in that piece are independent of the choice of $`r`$ on the right. For each fixed original $`y`$, the fraction of $`0\le r<p`$ giving a particular value of $`p y+r\bmod m`$ differs from $`1/m`$ by at most $`1/p`$. Sum the pieces against any nonnegative integrable test of $`h,a,b`$ and let $`P\to\infty`$.

## 3. Normalization from long intervals

Let $`\xi`$ denote the restriction of $`\nu`$ to $`a\in K^\times`$ and use $`\Theta`$ from [the continuous part (8)](measures.md#2-the-distribution-at-fixed-exponent). For $`R>0`$ the total measure on the extra marks up to gap $`R`$ is

```math
\nu\{h\le R,db\}
  = \int \lfloor R/s\rfloor\,\xi(ds,da,db)
  +\int R^\beta\,\Theta(d\beta,db). \tag{11}
```

There is an exact identity of measures on $`E^2`$,

```math
\mathbb E\,\eta^{\otimes2}(db)
  =\int s^{-1}\xi(ds,da,db)+\Theta(\{1\},db). \tag{12}
```

Indeed divide (11) by $`R`$ and test with any pair of indicator functions on the marks. As $`R\to\infty`$ the left tends to the corresponding product intensity averaged over components. This is the mean ergodic theorem applied to counts in unit intervals, or to the first count in $`[0,1)`$ and the second count in $`[1,R)`$ divided by $`R`$. The two endpoint errors are bounded before dividing by $`R`$ by the local second moment and Cauchy–Schwarz.

By Fatou with the constant test, $`1/s`$ is integrable against $`\xi`$. Dominated convergence in both terms gives (12).

## 4. When product pairs follow

Write $`F(R)=\nu\{h\le R\}`$. The finite-agreement contribution to $`F(R)`$ is $`o(R)`$ as $`R\downarrow0`$ by (12) and dominated convergence. The following conditions are therefore equivalent.

1. The part of $`\Theta`$ at $`\beta<1`$ is zero.
2. $`F(R)=O(R)`$ as $`R\downarrow0`$.
3. For every $`\delta>0`$, $`F(R)=O_\delta(R^{1-\delta})`$ as $`R\downarrow0`$.
4. Almost surely each observed pair has at most $`P^{o(1)}`$ agreeing primes up to $`P`$.

Indeed use (11), [the almost sure exponent (9)](measures.md#3-recovering-the-exponent-from-a-single-difference) and countable exhaustion of the initial windows. For the third condition, positive mass in $`\beta<1`$ would already give positive mass in $`\beta\le 1-2\delta`$ for some $`\delta>0`$.

If in addition every pair almost surely has infinitely many agreeing primes, then after conditioning on $`\eta`$ we have the factorial product law. Indeed both almost sure conditions still hold, and so does (10) by §1. Apply (12) after conditioning. Only the term at $`\beta=1`$ remains, giving positive-gap intensity

```math
dh\,d\lambda_i\,d\lambda_j\,\eta(dx_i)\eta(dx_j)
```

by §2 and $`\rho_1`$ Haar. Reversal and real stationarity give the assertion. Conversely this product law after conditioning implies the two almost sure conditions by independent Haar marks. Thus they characterize exactly the process laws giving product pairs upon conditioning. The conditioning is unnecessary at fixed component intensity.

When all pairs agree infinitely often, one may alternatively require that the expected count variance after subtracting the component mean satisfy

```math
\mathbb E (N_T-T\eta(E))^2=O(T)
  \quad(T\to\infty)
```

for the count $`N_T`$ on $`[0,T)`$. Indeed (11) and (12) then give this variance as

```math
T\,\mathbb E\eta(E)+
  2\int_{\{\beta<1\}}
  \frac{T^{1+\beta}}{1+\beta}\,\Theta(d\beta,db).
```

Integrate the positive gap measure with weight $`2(T-h)_+`$ for the factorial second moment. Each exponent in $`(0,1)`$ would exceed linear growth.
