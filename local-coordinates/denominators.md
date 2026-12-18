# The constraints on coordinate denominators

[Main results and proof index](README.md)

Use the [common rational model](lifting.md). All losses below are $`o(N^2 B^{-40})`$ with $`B=\log T`$.

## 1. Factors absent from the denominator

For each triple write $`r_z=|c|/\gcd(c,d_z)`$, and similarly in the other positions. We claim we can restrict to

```math
\max(r_x,r_y,r_z)\le \exp(T^{1/10}).
\tag{3}
```

For any minor $`\Delta=X_i Y_j-X_j Y_i`$, crossing the vector relation with $`Y`$ gives $`c\mid a d_z\Delta`$ and crossing with $`X`$ gives $`c\mid b d_z\Delta`$. Primitivity shows that $`r_z\mid\Delta`$.

Remove labels with first coordinate zero, of which there are at most $`N\exp(T^{30}+T^{14})/L_1`$ per role. This costs negligible weight by (2). For each participating pair at least one minor $`\Delta_{1j}`$ is nonzero. Indeed if all vanish, $`X,Y`$ are proportional and $`x/y=X_1d_y/(Y_1d_x)`$ has height at most $`N\exp(T^{30}+T^{14})<N^{1+1/100}`$, impossible.

For $`m\le L_1`$ the number of pairs with a specified nonzero minor $`\Delta_{1j}`$ divisible by $`m`$ is at most

```math
N^2\exp(T^{31})\frac{\tau(m)}m.
\tag{4}
```

Here $`\tau`$ counts divisors. Fix the denominators and all coordinates except the first ones. The fraction of first coordinates is at most $`4\gcd(X_j,Y_j,m)/m`$ by complete residues, allowing for the last partial blocks. At least one of $`X_j,Y_j`$ is nonzero. The average over the box of $`\gcd(X_j,m)`$ restricted to $`X_j\ne0`$ is at most $`\tau(m)`$, since the number of nonzero multiples of $`s`$ is at most $`2L_j/s`$. Allow either choice of nonzero coordinate and include the box sizes and at most $`\exp(2T^{14})`$ denominator choices. This proves (4).

Fix a dyadic $`D`$ from $`\exp(T^{1/10})/2`$ to $`\exp T`$. Suppose at some pair the weight with $`D<r_z\le2D`$ exceeds $`T^{-4}`$. By (2), at least $`D T^{-4}`$ distinct such integers divide its chosen nonzero minor. Form ordered tuples of $`k=\lceil T^{60}\rceil`$ of them, repetitions allowed. Their least common multiple $`m`$ is at most $`(2D)^k<L_1`$. With $`\eta=1/2000`$,

```math
\#\{s\le2D:s\mid m\}\le
  (2D)^{1-\eta}\prod_{p\mid m}(1-p^{-1+\eta})^{-1}
  \le D^{1-\eta/2}.
```

Indeed there are $`O(T^{61})`$ prime factors, and the logarithm of the product is $`O_\eta(T^{61\eta})`$ by summing over the smallest integers, which is $`o(\log D)`$.

Consequently at least $`D^{k\eta/3}`$ distinct multiples $`m`$ in this count divide that minor. Summing (4) over $`m\le(2D)^k`$ and $`j`$, and using

```math
\sum_{m\le U}\tau(m)/m\le(1+\log U)^2,
```

shows that there are fewer than $`N^2\exp(-T^{40})`$ such pairs. The exceptional pairs cost at most one each by (2). On every other pair we lose at most $`T^{-4}`$ at this scale. This proves (3) by summing $`O(T)`$ bands and treating all positions.

## 2. Large primes of the denominators

Call a prime large if $`p>T^{200}`$, and frequent if it divides the coordinate denominator of at least $`N/T^{60}`$ labels in any one position. In all there are at most $`O(T^{74})`$ frequent primes by the denominator bound. By (2) we may discard all triples on which any coefficient has a large frequent prime factor.

We can also discard triples on which two denominators share a large infrequent prime. Indeed at fixed $`x`$ at most $`O(T^{14})`$ primes divide $`d_x`$, each infrequent prime affecting at most $`N/T^{60}`$ labels in a second position. Use the pair cap and sum over positions.

Let $`D_x`$ be the full part of $`d_x`$ on large infrequent primes. Then $`D_x\mid a`$. For each participating prime, the other two terms of the vector equation have denominators coprime to it, whereas some entry of $`X`$ is nonzero modulo it. The same argument applies at the other two positions.

The part of $`|a|`$ on primes $`\le T^{200}`$ can be taken at most $`\exp(T^{1/10})`$. Indeed take $`\sigma=1/(200\log T)`$. The discarded weight per $`y,z`$ is bounded by (2) and a sum over possible divisors, giving at most

```math
\exp(-\sigma T^{1/10})\prod_{p\le T^{200}}(1-p^{-1+\sigma})^{-1}
  \le\exp(-\sigma T^{1/10}+O(\log\log T)).
```

Here $`p^\sigma\le e`$ and we used the estimate for the reciprocal sum of primes. Together with (3), this yields

```math
D_x\mid a,\qquad 1\le |a|/D_x\le\exp(2T^{1/10})
\tag{5}
```

and the other two corresponding statements.

## 3. Returning to one pair

We may now assume

```math
\log(h/|c|)\le T^{.15}
```

and likewise in the other positions. Indeed at fixed $`x,y`$, (5) leaves at most $`4\exp(4T^{1/10})`$ choices of $`a,b`$. For each such choice and $`2^j\le h<2^{j+1}`$ the nonzero $`c`$ with $`|c|<h\exp(-T^{.15})`$ number at most $`2^{j+2}\exp(-T^{.15})`$. Each determines $`z`$ and costs at most $`2^{-j}`$. Summing over $`O(T)`$ indices proves the assertion by (2) and the individual weight bound.

For fixed $`x,y`$, the logarithm of $`|c|`$ now lies in $`[\sqrt T/2,T]`$ within $`3T^{.15}`$ of $`\log D_x`$. For large $`T`$ this interval of possibilities has length at most $`T^{1/5}`$. By (1) and the [window estimate](window.md) the weight is $`O(T^{-1/1000})`$ per pair. This contradicts the retained weight $`\gg N^2 B^{-40}`$, as required.
