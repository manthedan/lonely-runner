# A further prime in the coefficient of the anchor

[Main results and proof index](README.md)

We prove [Theorems 2 and 3](README.md#2-partial-specification-of-the-other-coefficients). Use (3) and suppose (11) holds. The [residue calculation](keys.md#3-the-projection) gives

```math
l=w-h+t>0.
```

## 1. Retaining both divisors

Fix any $`0<\lambda<\min(l,A)`$ and take the primes $`p`$ in $`[N^\lambda,2N^\lambda]`$. At each prime omit the settings where $`p\mid xT U W`$. Each setting loses only boundedly many primes since all integers involved are polynomial in size. Thus all but boundedly many of the primes keep at least half the settings.

At such a prime, within each key group the remaining settings by

```math
U y/W\bmod p.
```

Use all ordered pairs within the groups. The count of keys has exponent $`2+h-w-l`$ by the multiplicities and the number of settings. We get at least $`N^{2+h-w+l-\lambda-o(1)}=N^{2+t-\lambda-o(1)}`$ pairs by Cauchy–Schwarz. Pairs with the same label $`y`$ cost at most $`N^{2+h-w+o(1)}`$ by [the equal-label calculation](keys.md#1-keys), negligible by $`\lambda<l`$.

For different labels, [equation (13)](keys.md#1-keys) gives

```math
U_1 W_2 y_1-U_2 W_1 y_2=k x,\qquad k\ne0,\qquad
p T\mid k. \tag{16}
```

Indeed $`p`$ divides the left side by the grouping and is coprime to $`xT`$. Sum over primes, of number $`N^{\lambda+o(1)}`$ by the prime number theorem. Each nonzero $`k`$ has only boundedly many of these primes, and (16) recovers the settings up to subpowers. We therefore have $`N^{2+t+o(1)}`$ different records (16).

## 2. The size bound

Suppose $`\tau+\lambda+A>t`$. Then

```math
|k|/(pT)\le N^{t-\tau-\lambda+o(1)}
```

has exponent bounded strictly below $`A`$. The prime factors of $`pT`$ also lie strictly below $`A`$ in exponent since $`\pi<A`$ and $`\lambda<A`$. Thus all prime factors of $`k`$ are at most $`N^{A-\epsilon}`$ for a fixed $`\epsilon>0`$ eventually. This survives passing to the primitive part of $`k`$ regardless of any common factor. The [one smooth coefficient theorem](../raw-relations/README.md#1-statements) gives a strict saving over $`N^{2+t}`$ for the number of (16), a contradiction. Here the bound on the maximum coefficient in (16) is $`N^{t+o(1)}`$, and signs and multiples are allowed by the cited theorem.

Thus $`\tau+\lambda+A\le t`$ for every $`0<\lambda<\min(l,A)`$. Since $`t\le1<2A`$, we get

```math
l\le t-\tau-A.
```

Substituting $`l=w-h+t`$ proves (7) in the case (11), and otherwise the first term of the maximum suffices. This proves Theorem 3.

To obtain Theorem 2 use $`t=h`$ with $`U=1`$, $`W=|c|`$ or with $`U=|b|`$, $`W=1`$, after fixing signs and imposing (9). The regular degree hypothesis persists on full restriction. The number of records at any unmarked row of degree $`N^{r+o(1)}`$ is a sum over its marks of the marked degrees. This proves the assertion about the number of choices as well.
