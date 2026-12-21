# Comparing congruence unions arising from speeds

[Main results and proof index](README.md)

Use $`N,R,A,H`$ as in the [Fourier estimate](filter.md), and assume $`A<N/2`$. Take at most $`N`$ distinct positive integer speeds $`v_i\le N^{C_0}`$, with $`C_0`$ fixed. Assign each one a rational $`a_i/d_i`$ in lowest terms of denominator at most $`A`$. Take any common multiple $`L`$ of the $`d_i`$. Use independent uniform $`t,x\in[0,1)`$ and take $`m`$ independent, uniform on either $`[0,H)\cap\mathbb Z`$ or $`[0,L)\cap\mathbb Z`$. Expectations $`\mathbb E_H,\mathbb E_*`$ refer only to $`m`$, and $`\int`$ includes both continuous variables. Write

```math
E_i= \left\{\,\|v_i t+(m+x)a_i/d_i\|\le1/N\,\right\},
  \qquad J=\mathbf1_{\bigcup_i E_i}.
```

At fixed $`t,x`$ each $`E_i`$ is empty or one residue class modulo $`d_i`$, since $`2/N<1/A`$. Use $`J'`$ for the analogous union at $`t+u`$, for any real displacement $`u`$.

**Theorem.** For $`F=1-J`$ or $`F=(1-J)(1-J')`$ one has

```math
\int \mathbb E_H F=\int \mathbb E_* F+o(1).
\tag{1}
```

Given $`B`$ with $`\log A=o(\log B)`$ and $`\log B=o(\log H)`$, let $`T`$ at fixed $`t,x`$ be the orthogonal projection of $`F`$ on characters of $`m\bmod L`$ of reduced denominator at most $`B`$. Then

```math
\int\big(\mathbb E_* |F-T|^2+\mathbb E_H |F-T|^2\big)=o(1).
\tag{2}
```

The errors are uniform in the displacement and assignments. Both $`m`$ laws and the projection use the same real fractional shift $`x`$.

## 1. The single union

Order the speeds increasingly and let $`J_i`$ indicate the union of tests before $`i`$. At a given $`t,x`$ use $`\sigma=\sum_i\Pr_*E_i`$. We have

```math
\int \sigma=\frac2N \#\{i\}\le2.
```

Therefore the [one-sided estimate (2)](filter.md) and Cauchy–Schwarz give

```math
\int\mathbb E_H J\le \int\mathbb E_* J+o(1).
\tag{3}
```

To obtain the reverse inequality apply the one-sided estimate to $`J_i`$ conditional on $`E_i`$, omitting empty $`E_i`$. Write $`m=m_i+d_i l`$ on this class with $`0\le m_i<d_i`$. In the full period $`l`$ now ranges over a period of length $`L/d_i`$ and in the short average over at least $`H/(2A)`$ consecutive integers. Each earlier test becomes empty or a single class of modulus $`d_j/\gcd(d_i,d_j)`$, which divides $`L/d_i`$.

Let $`\sigma_i`$ be the sum of reciprocal moduli of these restricted tests, deleting empty tests and counting identical classes only once. We will prove

```math
\int\sum_i(\Pr_* E_i)\sigma_i\ll_{C_0} R. \tag{4}
```

Given (4), write $`J=\sum_i1_{E_i}(1-J_i)`$ and use $`\Pr_H E_i=(1+O(A/H))\Pr_* E_i`$. The conditional upper estimates yield

```math
\begin{aligned}
  \int\mathbb E_H J
  &\ge\int\mathbb E_* J
    -O\left(\frac1R\int\sum_i(\Pr_* E_i)\sqrt{\sigma_i}\right)-o(1)\\
  &\ge\int\mathbb E_* J-O_{C_0}(R^{-1/2})-o(1).
\end{aligned}
```

Here the uniform error in the conditional estimate can be summed because $`\int\sigma\le2`$. This proves (1) for a single time.

## 2. The conditional weight

Put $`r_i=a_i/(d_i v_i)`$. Under the full law $`(t,(m+x)/L)`$ is uniform modulo one on the two-dimensional torus. The two forms for $`i,j`$ with $`r_i\ne r_j`$ have integral coefficients and nonzero determinant. Their joint hit probability is $`4/N^2`$, so these pairs contribute $`O(1)`$ to (4) even before removing duplicates.

For $`r_i=r_j`$ the tests are ordinary hits at the common time $`t+(m+x)r_i`$. When both hit but with distinct centers, the integrated pair contribution is at most $`4/N^2`$ by the [distinct-center estimate](../short-relations/moments.md#1-two-nearby-times). This also costs $`O(1)`$ in total.

It remains to count coincidences of centers at fixed $`t,x`$ on $`E_i`$. The numerator in test $`i`$ has the form

```math
n_i=n_0+a_i l,\qquad
n_0=\operatorname{round}(v_i t+(m_i+x)a_i/d_i).
```

For earlier $`j`$ with the same direction, set $`h=v_i/\gcd(v_i,v_j)`$. The center $`n_i/v_i`$ belongs to speed $`v_j`$ exactly when $`h\mid n_i`$. This condition alone implies a hit at $`j`$ since $`v_j<v_i`$ gives a larger interval at that center. It describes either no $`l`$ or one class of modulus

```math
h/\gcd(h,a_i)=\operatorname{den}\big((v_j/v_i)a_i\big)
  =\operatorname{den}(d_i a_j/d_j)=d_j/\gcd(d_j,d_i).
```

If nonempty, this is exactly the full restricted test at $`j`$ because it is contained in a single class of that same modulus. Thus all coincident tests with the same $`h`$ can be counted once in $`\sigma_i`$.

For any divisor $`h\mid v_i`$, the integral over $`t`$ of the probability of $`E_i`$ with $`h\mid n_i`$ is $`2/(Nh)`$, even at fixed $`x,m`$, by uniformity of the numerator modulo $`v_i`$ at a hit. Consequently the total cost of coincident tests is at most

```math
\frac2N\sum_i\sum_{h\mid v_i}\frac1h
  \ll_{C_0} R.
```

For completeness take $`z=\log N`$. In the Euler product bound for the divisor sum, primes above $`z`$ cost a bounded factor since at most $`C_0\log N/\log z`$ such primes divide $`v_i`$. For $`p\le z`$ compare the factors $`(1-1/p)^{-1}`$ to $`(1-p^{-1-1/\log z})^{-1}`$. The logarithm of their ratio summed over these primes is at most $`2\sum_{p\le z}(\log p)/(p\log z)=O(1)`$, using $`\sum_{p\le z}\lfloor z/p\rfloor\log p\le z\log z`$. The comparison product is bounded by $`\sum_{n\ge1}n^{-1-1/\log z}\le 1+\log z`$. This proves (4).

## 3. The second displacement and projection

For the single union use $`P`$ from [the Fourier estimate](filter.md), chosen measurably since the test collection takes only finitely many values. Under either law,

```math
\int\mathbb E J(1-P)^2\ll R^{-2}.
```

Also $`\int\mathbb E P^2\le\int\mathbb E J+o(1)`$ under either law by (1) at a single time, (6) of that proof and its full-period contraction. Expanding the square and using Cauchy–Schwarz gives

```math
\int\mathbb E |J-P|^2=o(1).
```

In particular $`1-P`$ approximates $`1-J`$ under both laws. Its translate in $`t`$ has the same estimates. By Cauchy–Schwarz the product of the two approximants differs from $`(1-J)(1-J')`$ in integrated $`L^1`$ by $`o(1)`$ under both laws. The two product averages agree up to $`o(1)`$ by (6) of that proof applied to squares of sums and differences. This proves (1) at two times without bounding any displaced pair count.

Now apply the very same single-union approximation argument to the combined union of tests at the two times. Its integrated reciprocal sum is at most four and (1) has just been proved. We obtain in either case a polynomial $`P_F`$ of frequency denominators at most $`A^{O(R)}`$ which approximates $`F`$ in integrated squared mean under both laws.

Finally the [first order moment of Fourier order](../return-orders/spectral.md#1-charging-one-test) gives $`\mathbb E_*|F-T|^2\le\log A/\log B=o(1)`$ pointwise in $`t,x`$. That argument applies to any period $`L`$ divisible by the moduli, by resampling its prime-power digits. Therefore $`\int\mathbb E_*|T-P_F|^2=o(1)`$. The squared difference is a nonnegative polynomial with frequency denominators at most $`(B A^{O(R)})^2=H^{o(1)}`$, so (6) also gives $`\int\mathbb E_H|T-P_F|^2=o(1)`$. This proves (2).
