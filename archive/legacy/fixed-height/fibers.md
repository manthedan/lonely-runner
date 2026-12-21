# Keeping a common divisor

[Main results and proof index](README.md)

**Proposition.** Let $`g`$ be a positive integer, allowed to vary arbitrarily with $`N`$. If $`p_N(V)\to0`$ and $`|V\cap g\mathbb Z|\ge(1/2+\epsilon)N`$ with fixed $`\epsilon>0`$, there are divisors $`D\mid g`$ with

```math
\log D\le 2\log N\exp(-\sqrt{\log\log N})
```

for all large $`N`$ such that $`p_N(V\cap (g/D)\mathbb Z)\to0`$.

This proof uses the heavy-center argument of [Polynomial height §5](../polynomial-height/concentration.md#5-heavy-centers-for-m1) in an exact one-dimensional fiber. The main differences are a small-prime cutoff costing $`N^{o(1)}`$, the use of only an upper first moment after conditioning, and an argument for rows of unbounded denominator. The last is essential since the size of $`g`$ is unrestricted.

## 1. Exposing a divisor

Write $`L=\log N`$, $`R=\log L`$, $`P=L\exp(-\sqrt R)/R^3`$. Initially put $`d_0(v)=g/\gcd(g,v)`$ and

```math
b(v)=\max_{p<P}\nu_p(d_0(v))\log p
```

where $`p`$ ranges over primes and the empty maximum is zero. Pick $`T\in[R^3,2R^3]`$ such that $`o(N)`$ speeds have $`T<b(v)\le T+6R`$. This follows by averaging over $`T`$ in that interval. Discard those speeds, losing $`o(1)`$ in covered measure. No multiple of $`g`$ is discarded. Set

```math
D=\gcd\left(g,\prod_{p<P}p^{\lfloor T/\log p\rfloor}\right),
  \qquad G=g/D.
```

We have $`\log D\le2PR^3`$ as claimed. This working divisor divides the prescribed $`D_N(g)`$ of Theorem 2, so all retained core multiples of $`G`$ are also multiples of $`g/D_N(g)`$. Proving small avoidance for the former suffices.

Write $`v/G=a/d`$ in lowest terms, so $`d\mid G`$ and $`d=d_0(v)/\gcd(d_0(v),D)`$. On the remaining list every $`d`$ with a prime factor below $`P`$ contains a prime power $`p^{\nu_p(d)}>L^6`$ with $`p<P`$. Indeed such a row has $`b(v)>T+6R`$. Say $`d`$ is rough when all its prime factors are at least $`P`$. We will use three estimates.

* For $`d\le N^2`$ not rough the sum of $`1/d`$ over all **distinct remaining denominators** is $`o(1)`$. For each $`p<P`$ sum over multiples of the smallest power of $`p`$ exceeding $`L^6`$. The total is at most $`P(1+2L)/L^6`$.
* For fixed $`K`$ the number of distinct remaining $`d`$ up to $`KN`$ is $`o_K(N)`$. The preceding estimate handles those not rough. The others are coprime to any fixed primorial eventually. Count them by periodicity and then use divergence of the prime reciprocal sum.
* Uniformly for integers $`b\le N^2`$,

```math
\sum_{\substack{p\mid b\\p\ge P}}1/p=o(1). \tag{1}
```

The sum between $`P`$ and $`L`$ tends to zero by Mertens' estimate or by the dyadic prime bound $`O(X/\log X)`$ on $`[X,2X]`$. Above $`L`$ it is $`O(1/\log L)`$ by counting factors using $`\log b\le2L`$.

## 2. Projected intervals

Use $`t=(x+y)/G`$, with $`x`$ uniform in $`[0,1)`$ and $`y`$ independently uniform modulo $`G`$. The core speeds with $`d=1`$ depend only on $`x`$ for their hit tests. For $`d>1`$ the hit condition is a union over integers $`j`$ of

```math
|a x-j|\le d/N,\qquad a y\equiv -j\bmod d. \tag{2}
```

Call $`z=j/a`$ the projected center, with real lifts used for the distance. At a fixed $`x`$, whenever the interval condition in (2) holds, the congruence is a single residue of probability $`1/d`$. For a reduced center $`z=c/q`$ we have $`q\mid a`$, hence $`(q,d)=1`$, and the congruence is equivalent to $`q y\equiv-c\bmod d`$. This description is consistent across all active rows with that center.

We split the rows with $`d>1`$ into three classes.

* Short rough rows have $`d\le N/2`$ and $`d`$ rough.
* Other short rows have $`d\le N/2`$ and $`d`$ not rough.
* Long rows have $`d>N/2`$.

Among short rows keep at most one interval per denominator $`d`$ at each projected center. Use the least available $`a`$ there, which gives the largest radius $`d/(Na)`$ and the same congruence. This preserves the union at every $`(x,y)`$. At each reduced denominator $`q`$ the selection and the radii are the same for all reduced numerators, since availability depends only on $`q\mid a`$. The radius times $`q`$ is at most $`1/2`$. Lifts of a fixed center modulo one have disjoint neighborhoods up to endpoints, so the following sums as functions of $`x`$ can be read on the circle.

### Short rough rows

Let $`c_z(x)`$ be the sum of the weights $`1/d`$ of the active retained short rough rows at $`z`$. The integral of $`\Lambda=\sum_z c_z`$ is at most $`2n_r/N`$, where $`n_r`$ counts these rows **before** merging. This follows by integrating (2) or summing $`a`$ times the weighted interval length at each speed.

Fix a small $`\lambda>0`$. A center with $`c_z(x)>\lambda`$ is called heavy at $`x`$. For the other centers,

```math
\sum_{z:\ c_z(x)\le\lambda} c_z(x)
  \le \sum_z\min(\lambda,c_z(x))=:Q_\lambda(x).
```

Each clipped profile is a nonincreasing step function of distance from its center and is identical at every numerator in the reduced grid. Thus it is a sum of centered interval indicators with nonnegative weights summing to at most $`\lambda`$. By [Scales (1)](scales.md) we have

```math
\int Q_\lambda\le 2n_r/N,\qquad
\operatorname{Var}(Q_\lambda)\ll\sqrt\lambda
  \quad(0<\lambda\le1). \tag{3}
```

### Other short rows

The sum of active weights at each reduced center is $`o(1)`$ by the first estimate of §1 and the one-interval rule. Apply Scales (1) directly. The sum of the active weights of these rows is at most $`2n_s/N+o(1)`$ in the sense that the positive part of its excess tends to zero in $`L^1`$. Here $`n_s`$ is their number before merging.

### Long rows

For $`N/2<d\le N^2`$ use all occurrences in (2), including all real translates. The sum of their conditional probabilities is

```math
Y(x)=\sum_v\frac1d \sum_{j\in\mathbb Z}
\mathbf1_{\{|a x-j|\le d/N\}}.
```

This differs from $`2n_l/N`$ by $`o(1)`$ in $`L^1`$, where $`n_l`$ counts the rows in this range. To see this, first omit $`d>KN`$ with fixed $`K\ge1`$, at a cost in the centered sum at most $`1/K`$ uniformly, by counting integers in an interval. For the remaining rows the centered periodic function in $`a x`$ has Fourier coefficients of absolute value at most $`1/(\pi d |m|)`$ at $`m\ne0`$. Truncating at $`|m|\le H`$ costs $`O(H^{-1/2})`$ in total $`L^2`$ by the triangle inequality. At each fixed $`m\ne0`$, the frequencies $`m a`$ have maximum multiplicity $`o_K(N)`$, since for a given numerator there is at most one row per denominator and we have the second estimate of §1. By orthogonality their sum at this harmonic has squared $`L^2`$ norm $`o_K(N)\cdot O(N/N^2)=o_K(1)`$. Let $`H`$ and then $`K`$ tend to infinity after $`N`$.

Rows with $`d>N^2`$ will be bounded directly after conditioning.

## 3. Conditioning on heavy centers

Fix $`x`$ such that $`\Lambda(x)\le C`$ with $`C`$ fixed. At most $`C/\lambda`$ centers are heavy. Let $`B`$ be the event in $`y`$ that all tests (2) at heavy centers from the short rough class fail. Write $`\Pr_y`$ for probabilities at the given $`x`$.

For any subfamily of these tests, let $`B'`$ mean its avoidance. Let $`b\mid G`$ and first condition on avoiding just the tests in this subfamily of modulus coprime to $`b`$. These constraints are independent of $`y\bmod b`$. For each remaining test choose a prime $`p\mid b`$ dividing its modulus, so $`p\ge P`$. At that prime the test requires the single residue $`q y\equiv-c\bmod p`$ for its center $`z=c/q`$. Hence, for each prime, avoiding at most $`C/\lambda`$ residues suffices to block all tests assigned to that prime. By CRT the conditional cost of this further avoidance is at most

```math
\Delta(b)=\frac{C}{\lambda}
\sum_{p\mid b,\ p\ge P}1/p. \tag{4}
```

In particular for any event $`J`$ determined by $`y\bmod b`$,

```math
\Pr_y(J\mid B')\le\Pr_y(J)/(1-\Delta(b)) \tag{5}
```

provided $`B'`$ has positive probability and $`\Delta(b)<1`$. Indeed the coprime constraints alone leave the numerator probability at most $`\Pr_y(J)`$ relative to them, and the denominator probability is at least $`1-\Delta(b)`$ relative to them.

Apply (5) in sequence, each time taking $`b=d`$ for the next heavy test, so (1) gives $`\Delta(b)=o(1)`$ for fixed $`C,\lambda`$. Each test has conditional probability at most $`2/d`$, with $`d\ge P\to\infty`$. This proves positivity at every step and

```math
\Pr_y(B)\ge\exp(-4C), \tag{6}
```

by $`\log(1-2/d)\ge-4/d`$ for large $`d`$ and the definition of $`\Lambda`$.

For every remaining test of (2) with $`d\le N^2`$, use (5) with $`B'=B`$ and $`b=d`$. Its probability increases by a factor at most $`1+o(1)`$, uniformly. This also applies to the other short rows and all the real translates for the long rows in this range.

### Arbitrary larger denominators

When $`d>N^2`$, take $`b`$ to be the shortest initial product exceeding $`N^2`$ in any ordering of the complete prime-power factors of $`d`$. Then $`(b,d/b)=1`$ and $`\Delta(b)=o(1)`$, by (1) on the product before the last factor, with at most one extra summand $`1/P`$ inside (4).

Condition on all prime coordinates of $`y`$ outside the primes of $`b`$. Given avoidance of the tests in $`B`$ whose moduli are coprime to $`b`$, the other tests in $`B`$ still cost at most $`\Delta(b)`$ by exactly the residue argument above, even with these outside coordinates fixed. Before imposing the latter tests, $`y\bmod b`$ is uniform and $`y\bmod (d/b)`$ fixed. The phase

```math
a(x+y)/d\bmod 1
```

is therefore uniform on a translated grid of $`b`$ points, since $`(a,d)=1`$. The probability that this row hits, conditionally on $`B`$ and the outside coordinates, is at most

```math
\frac{2/N+1/b}{1-\Delta(b)}\le(1+o(1))\,2/N. \tag{7}
```

This bound is uniform over the possible outside coordinates and hence also holds given $`B`$ alone. We have used the limited prime sum for $`b`$ without assuming any such estimate for $`d`$.

## 4. Conclusion

Suppose along a subsequence the set of $`x`$ avoiding all core speeds has measure at least $`\eta>0`$. Choose $`C`$ fixed large enough that $`\Lambda>C`$ costs at most $`\eta/4`$ in measure, using $`\int\Lambda\le2`$. Choose $`\lambda`$ small enough in terms of $`\eta,\epsilon`$ that by (3) the probability of $`Q_\lambda>2n_r/N+\epsilon/4`$ is at most $`\eta/4`$. Outside another set of measure $`o(1)`$ the other short and the long projected sums through $`N^2`$ cost at most $`2(n_s+n_l)/N+\epsilon/4`$ together.

Thus on a set of $`x`$ of measure at least $`\eta/3`$ for large $`N`$, the core is avoided and, given $`B`$, the total remaining conditional hit probability by the union bound and (5), (7) is at most

```math
(1+o(1))\left(2\,\#\{v:d>1\}/N+\epsilon/2\right)
  \le 1-\epsilon.
```

Here the counts refer to the speeds left after §1, of which at least $`(1/2+\epsilon)N`$ are core speeds. By (6) the total avoidance probability is at least $`(\eta/3)\epsilon\exp(-4C)`$, contradicting almost coverage even after accounting for the $`o(N)`$ discarded rows. This proves the proposition, including the prescribed divisor by §1.

## 5. Quantitative transfer

Here is the estimate in [the introduction (1)](README.md). Keep the working core from §1. In the proof of [Scales](scales.md) let $`V_0`$ denote the slow list and put $`\beta_f=2|V\setminus V_0|/N`$. That proof without the covering hypothesis gives

```math
p_N(V)\ge(1-\beta_f)p_N(V_0)-o(1).
```

Put $`\beta_s=2|V_0\setminus U_*|/N`$, so $`\beta_s+\beta_f=\beta`$. Work with $`V_0`$ for the fiber calculation, and write $`F`$ for the set of $`x`$ avoiding its working core. Then $`p=|F|\ge s`$ since the prescribed list $`U`$ contains that core. The discarded rows of §1 cost only $`o(1)`$.

Choose $`\lambda`$ tending to zero sufficiently slowly. More precisely take an integer $`J\to\infty`$ slowly enough that (4) tends to zero uniformly in all the uses in §3 with $`C=J`$ and $`\lambda\ge2^{-2J}`$. The same uniformity applies to the selected product in (7), since its bound for (4) adds just $`1/P`$ to the prime sum in (1). For some $`\lambda=2^{-j}`$ with $`J\le j<2J`$ we have

```math
\int\lambda\,\#\{z:c_z(x)>\lambda\}\,dx\le 2\int\Lambda/J.
```

Indeed the sum of all dyadic thresholds strictly below any number is at most twice that number. Write $`H(x)`$ for the sum of the $`c_z(x)`$ at the heavy centers, and let $`h=\int H`$. Then

```math
0\le h\le\beta_s,\qquad
\int Q_\lambda\le2n_r/N-h+o(1).
```

By (3), the total projected weight of short rough tests away from heavy centers exceeds $`2n_r/N-h`$ by at most an error with positive part tending to zero in $`L^1`$.

Where $`\Lambda\le J`$, the product proof of (6) now gives

```math
\Pr_y(B)\ge\exp(-(1+o(1))H(x)).
```

Here each conditional probability is at most $`(1+o(1))/d`$ with $`d\ge P`$. The logarithmic estimate is uniform, and replacing the right side by $`\exp(-H(x))`$ changes it by $`o(1)`$ in $`L^1`$ since $`\int H\le2`$. The set $`\Lambda>J`$ has measure $`o(1)`$. By (5), (7) and the other estimates of §2, the total conditional probability bound for the remaining hits on the good set is at most $`\beta_s-h`$ up to an $`L^1`$ error tending to zero. In particular we get, for $`p>0`$,

```math
p_N(V_0)\ge(1-\beta_s+h)\int_F e^{-H(x)}\,dx-o(1)
  \ge (1-\beta_s+h)p\,e^{-h/p}-o(1)
```

by Jensen. The right side is increasing in $`p`$ before the error. Since

```math
(1-\beta_f)(1-\beta_s+h)\ge1-\beta+h,
```

we obtain $`p_N(V)\ge(1-\beta+h)s e^{-h/s}-o(1)`$ for $`s>0`$. The last expression before the error is log-concave in $`h`$ on $`[0,\beta]`$, so takes its minimum at one of the endpoints. This proves the stated estimate. The case $`s=0`$ is immediate.
