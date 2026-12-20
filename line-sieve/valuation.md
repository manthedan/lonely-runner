# Divisibility of the homogeneous determinant

[Main result](README.md#1-the-result) · [Selection](selection.md)

## 1. Disjoint groups at one prime

Fix an integer $`D\ge1`$ and write $`J=\binom{D+2}{2}`$. From $`J`$ points of $`\mathcal X`$, form a square matrix whose rows are the evaluations on primitive representatives of all monomials of degree $`D`$ in three variables. Its determinant $`\Delta`$ satisfies

```math
|\Delta|\le J!\, P^{CDJ}.
```

Fix a prime $`a`$. Take any collection of disjoint groups of the rows, each group of size $`n`$ reducing into one prescribed line or one prescribed point modulo $`a`$. The prescriptions may differ between groups.

In a group of $`n`$ rows reducing into one line we may change linear coordinates by an integer matrix invertible modulo $`a`$ so that the first coordinate is divisible by $`a`$ on every row of the group. For a group reducing into one point we may arrange the first two coordinates divisible by $`a`$. Thus for any $`n`$ columns used in a minor on these rows, we get the following lower bounds on its $`a`$-adic valuation, with absolute implied constants.

* On a line, for $`n\ge8(D+1)`$ the lower bound is $`\gg n^2/D`$. Each exponent of the first coordinate occurs at most $`D+1`$ times. At least half the columns have exponent at least $`\lfloor n/(2D+2)\rfloor`$.
* At a point, for $`n\ge16`$ the lower bound is $`\gg n^{3/2}`$. The number of monomials with sum of the first two exponents below $`\lfloor\sqrt n/2\rfloor`$ is at most $`n/2`$.

These assertions follow by factoring powers of $`a`$ out of the chosen columns in the new coordinates. They hold in the original coordinates because the inverse coordinate change expresses each monomial as a combination with coefficients of denominator prime to $`a`$. Use multilinearity in the columns of every such minor.

By Laplace expansion using the disjoint groups, the lower bounds for the groups **add** as lower bounds for the valuation of $`\Delta`$. No condition is needed on how the groups for different primes meet.

## 2. A dimension criterion

Assume $`D\asymp_*P^e`$ for fixed $`e>0`$. Suppose for **every** selection of $`J`$ points we may make groups as above, with one type throughout, at any primes $`a`$. Use parameters $`g,u`$ such that the total number of groups is $`\lesssim P^g`$, while the sum of their sizes over groups and primes is $`\gtrsim J P^u`$.

In the line case suppose

```math
2u>g,\qquad e>g-u. \tag{1}
```

Groups smaller than $`8(D+1)`$ account for a negligible part of the sum of sizes. By Cauchy–Schwarz, if $`\Delta\ne0`$ then

```math
\log|\Delta|\gtrsim J^2 P^{2u-g}/D.
```

Here and below we use $`\log a\ge\log 2`$. The upper bound $`\lesssim D J`$ is impossible since $`J\asymp D^2`$.

In the point case suppose

```math
3u>g,\qquad 2e>g-u. \tag{2}
```

Groups smaller than $`16`$ are negligible. Hölder gives

```math
\log|\Delta|\gtrsim J^{3/2} P^{(3u-g)/2},
```

again impossible.

Thus in either case **all** the points used as the pool for the selections of size $`J`$ lie on a single nonzero homogeneous polynomial of degree $`D`$, by the rank of the evaluation matrix over the rationals. The conclusion holds also if the pool has fewer than $`J`$ points.
