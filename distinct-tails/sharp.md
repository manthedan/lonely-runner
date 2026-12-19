# Divergence at the third moment

[Main results and proof index](README.md)

Let $`L`$ tend to infinity through integers, let $`L^2\le N\le L^3`$ and put $`D=L^{16}`$. Use the $`L^2`$ distinct speeds

```math
V=\{a+D b:1\le a\le L,\quad L<b\le2L\}.
```

They lie in $`[B,2B]`$ with $`B=D(L+1)`$. Write $`X=X_1`$. We will prove

```math
\mathbb E X^3
  \gg (L^2/N)^2\log L. \tag{1}
```

## 1. Many nonparallel rows on a congruence

Call $`q\le\sqrt L`$ good if $`\varphi(q)/q\ge1/5`$. In every $`[Q,2Q)`$ with $`Q`$ sufficiently large and $`2Q\le\sqrt L`$ there are $`\gg Q`$ good integers. Indeed the average of $`\sum_{p\mid q}1/p`$ over this interval is at most $`\sum_{n\ge2}n^{-2}+o(1)<7/10`$. Apply Markov's inequality at $`4/5`$ and use $`\varphi(q)/q\ge1-\sum_{p\mid q}1/p`$.

For good $`q`$, a unit $`r\bmod q`$ and any $`s\bmod q`$, at least $`c L^2/q`$ rows $`(a,b)`$ in our box are primitive and satisfy

```math
ar+bs\equiv0\pmod q \tag{2}
```

with $`c>0`$ absolute. Restrict first to $`\gcd(b,q)=1`$, retaining $`\gg L`$ choices of $`b`$ by complete periods. Each permits one class of $`a`$ modulo $`q`$. By inclusion and exclusion over divisors of $`b`$, the number with $`\gcd(a,b)=1`$ in that class is

```math
\frac{L}{q}\frac{\varphi(b)}b+O(\tau(b)).
```

Here $`\tau`$ counts positive divisors. The sum of the errors is $`O(L\log L)`$ by summing over divisors first. Also

```math
\sum_{b\le 2L} b/\varphi(b)
  \le 2L\prod_p(1+1/(p(p-1)))\ll L
```

by expanding the factors of $`b/\varphi(b)`$. Cauchy–Schwarz on the retained choices gives $`\sum\varphi(b)/b\gg L`$. This proves the claim, since $`q\le\sqrt L`$. All the resulting rows have distinct directions.

## 2. The times

Put $`\rho=1/(4LN)`$. For all the choices in §1 take the events

```math
\|t-r/q\|\le\rho,\qquad \|Dt-s/q\|\le\rho.
```

They are pairwise disjoint for large $`L`$. In the first coordinate different reduced fractions have separation at least $`1/L`$, and a common first coordinate determines $`q,r`$. In the second the remaining alternatives have separation at least $`1/q`$. Every event has measure $`4\rho^2+O(\rho/D)\gg \rho^2`$ by counting whole periods of the second test in the first interval. On it all rows from (2) hit, since $`(a+b)\rho<1/N`$.

Two nonparallel rows offer the same center only if its reduced denominator divides their nonzero determinant, which has magnitude at most $`2L^2`$. Exclude all $`t`$ within $`1/(NB)`$ of a rational of denominator at most $`2L^2`$. This costs $`O(L^4/(NB))=o(\rho^2)`$ even if charged to each event. On the remainder the hits just counted are at distinct centers. Thus

```math
\mathbb E X^3
  \gg \sum_{\substack{q\le\sqrt L\\q\ {\mathrm{good}}}}
q\varphi(q)\rho^2 (L^2/q)^3
  \gg (L^2/N)^2\log L.
```

This proves (1).

## 3. The two examples

For $`N=L^2`$ this gives the logarithmic lower bound. For the sparse-energy variant take $`N=\lceil L^2(\log L)^{1/4}\rceil`$. The additive energy, counting ordered $`v_1+v_2=v_3+v_4`$, is at most $`|V|^3=L^6=o(N^3)`$, and (1) still tends to infinity.

In both cases the gcd of two speeds on nonparallel rows divides their determinant, so their reduced pair height is at least $`B/(2L^2)`$. On each row direction there are at most $`L`$ speeds, giving $`O(L^3)=o(N^2)`$ ordered parallel pairs. The construction keeps a common starting point throughout.
