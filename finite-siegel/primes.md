# Shared prime divisors

[Results](README.md) · [Mean values](means.md)

## 1. Absolute continuity

Fix the index, dimension and rate threshold as in Theorem 2. Apply [(1)](README.md#2-exact-mean-values) at a single admissible $`h`$, using just this event $`E`$. For any fixed Haar null set, both expected counts there vanish. Every rational row or vector can be multiplied by an integer to pass its hidden finite test. Indeed the required subgroup is compact open and the coordinates are finite adèles. Taking all positive integer multiples of the null set, still a null set, gives the first assertion of Theorem 1. Exhaust the choices of indices, dimensions and rate thresholds.

A zero coordinate is Haar null, and almost every finite adèle has infinitely many prime divisors. The latter follows on $`K`$ from independence and divergence of the prime reciprocal sum, then on each $`(n!)^{-1}K`$ by scaling. This gives both claims about individual elements.

## 2. Common primes

Fix $`h`$ as before. In a Euclidean lattice $`D`$ of rank $`r`$ and covolume $`d`$, suppose that there are $`k`$ independent vectors of norm at most $`B`$. If $`k=r`$ then $`d\le B^r`$. Otherwise, the dual lattice contains a nonzero vector of norm

```math
\le C_r (B^k/d)^{1/(r-k)} \tag{10}
```

orthogonal to all those vectors. Indeed the full section of $`D`$ by their span has covolume at most $`B^k`$ in that span. Extend a basis of the section to a lattice basis by primitivity. Projecting the remaining vectors orthogonally gives a lattice of covolume at least $`d/B^k`$. Its dual in the orthogonal complement is the required section of the dual of $`D`$, so the usual lattice volume bound gives (10).

Clear denominators of any $`k`$ given elements of $`U`$ or of $`V`$ by one integer so that all corresponding vectors or rows lie in $`\Lambda(K)`$ or $`\Lambda^\vee(K)`$ respectively. If the elements shared infinitely many primes then the physical tests would all hold with $`pK`$ in place of $`K`$ at those primes. Use countably many bounds $`B\ge1`$ on their norms and $`D_0\ge1`$ with $`D_0^{-1}\le\Delta\le D_0`$.

* For rows take $`D=\Lambda^\vee(pK)`$, with $`d=p/\Delta`$. For $`k=r`$ only bounded $`p`$ can occur. Otherwise by (10) and [(3)](lattices.md#2-physical-restrictions) the event implies a nonzero vector in $`\Lambda(p^{-1}K)`$ of norm $`\le C p^{-1/(r-k)}`$ with $`C`$ fixed. By the second identity of (1) and $`\Delta\ge1/D_0`$ the probability on our cut is

```math
O(p^{1-r/(r-k)})=O(p^{-k/(r-k)}). \tag{11}
```

* For vectors take $`D=\Lambda(pK)`$, with $`d=p\Delta`$. Apply the first identity of (1) to $`\Lambda^\vee(p^{-1}K)`$ on the invariant restriction $`h\Delta\le M`$ with any integer $`M\ge hD_0`$. Use an $`h`$ chosen simultaneously for all these countably many restrictions. This gives the same bound, with the same direct exclusion of $`k=r`$ at large primes.

For $`k>r/2`$ the probabilities are summable. The bounds count the existence of any such independent tuple, so Borel–Cantelli and the countable exhaustion finish Theorem 1.
