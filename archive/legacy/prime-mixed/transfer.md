# Several primes at once

[Statement](README.md) · [Setup](setup.md) · [Counting choices](choices.md)

## 1. Restriction and election

In (2) average identically over the multipliers $`n`$ with weights $`\pi_n`$. For each $`n`$ we will keep only labels $`x`$ with $`\nu_p(x)=e_p`$ at every $`p\mid n`$, for both positions. Call this the equality test. By [the profile estimate after (4)](setup.md#3-random-products) the cost tends to zero, using the conditional upper bound on pairs against the ordinary marker count. Do the same for each structural speed $`v=v_N(j)`$. At a prime $`p`$ at least one coefficient after dividing by $`p^{e_p}`$ is a unit, so this structural deletion costs $`O(1/p)`$ by the ordinary horizontal distribution at that fixed modulus. Use (5) to sum. For each fixed $`p`$ we stabilize the reduced coefficients modulo $`p`$ along our extraction.

Put

```math
b=b_{N,n}=\prod_{p\mid n}p^{e_p}.
```

Temporarily use the election within $`W_b=\{x\in W:b\mid x\}`$ in both positions. Only the test labels need pass equality. A change for a tested label $`x`$ with numerator $`l`$ requires $`p\mid l`$ for some $`p\mid n`$, since a removed competitor $`x'`$ would require $`x/\gcd(x,x')\mid l`$, and has smaller valuation somewhere on $`n`$. Thus the change in the distinct-center pair test against the bounded bits in (2) costs $`O(\sum_{p\mid n}1/p)`$. Indeed at either position the old test is a subset of the new one, and we use the conditional pair upper bound for the new tests with the corresponding numerator restriction against the ordinary column count. Again the average is negligible.

## 2. The target observation

Write $`x,y`$ for the sparse labels, $`l_x,l_y`$ for their numerators. For every $`a\bmod n`$ choose a representative divisible by $`m`$. Make the change

```math
\tau=nt+a/b,\qquad l'_x=nl_x+(x/b)a,\quad
l'_y=nl_y+(y/b)a,\quad \ell'=n\ell+(v/b)a. \tag{6}
```

This scales all errors by $`n`$ and carries centers by the same affine map, preserving distinctness. It preserves $`m\mid\ell`$ and the horizontal residual. For $`x`$ obeying the equality test the election within $`W_b`$ has period dividing $`x/b`$ in $`l_x`$, and multiplication by $`n`$ preserves the mask since $`\gcd(n,x/b)=1`$. Indeed all the conditions that a competitor give this center are divisibility tests by divisors of $`x/b`$. The same holds for $`y`$.

For this $`a`$ the inverse requires $`l'_x\equiv(x/b)a\bmod n`$ and the analogous congruences for $`y,v`$. Thus one representative works or none do. At fixed $`a`$ the time image has length $`n N!`$, covering an integral number of target periods since the target restrictions use only moduli dividing $`mn`$. There is no requirement that $`b`$ divide the period. Summing and dividing by $`n`$ gives the same integral with all tests in the target, imposing existence of a common representative and with the outside factor $`1/n`$. The ordinary source cap described after (2) at a fixed representative can be imposed on exactly the corresponding target columns before summing.


Restore the original election on $`W`$ at the target. For a tested label the change again requires a numerator divisible by some $`p\mid n`$, hence $`a\equiv0\bmod p`$ there. The absolute cost is bounded using the full ordinary count on the retained columns in (6) and the distinct-center tests from $`W_b`$ before restoration. Undo (6) in this upper bound at the indicated representatives. Each costs $`O(1)`$ before averaging, by the source conditional pair estimate. This gives total cost $`O(\sum_{p\mid n}1/p)`$. In particular, after the changes all the terms use the *same* target election.

## 3. Exact record

Use that shift and the target observations at all the prime levels simultaneously. For a target sparse hit at $`x`$ define at $`p\in\mathcal P`$

```math
c_p(x)=l'_x/(x/p^{e_p})\bmod p
  \quad\text{when }\nu_p(x)=e_p. \tag{7}
```

The digit is otherwise absent. Use $`c_p(y)`$ and $`c_p(i)`$ analogously, with $`\ell'`$ and $`v`$ at column $`i`$. Thus for a target pair its record consists of

```math
S=\{p\in\mathcal P:c_p(x),c_p(y)\text{ present and equal}\},
  \qquad c=(c_p(x):p\in S).
```

Even when $`e_p`$ varies the sparse digit only calls for a fixed numerator modulus with a label-dependent multiplier. At the marker it is read from the ordinary levels via the reduced coefficients. For $`n`$ write $`n\subset S`$ when every prime dividing it lies in $`S`$. For such $`n`$ let $`\mathcal I_n(c)`$ consist of all target columns in the original horizontal box with

```math
N(v\tau-\ell')\in nJ,\qquad m\mid\ell',\qquad
c_p(i)=c_p\ \text{present for all }p\mid n.
```

Indeed at $`p\mid n`$ the common digit in the transformed tests is $`a/(b/p^{e_p})\bmod p`$. Thus matching all three columns is equivalent to the existence of the representative by the Chinese remainder theorem.

Write $`X_1,X_2`$ for the real scaled errors of a pair in the target and sum over all its elected ordered pairs on the sublists with distinct centers. We have proved

```math
\Delta=o(1)+
  \mathbb E\sum_{\mathrm{pairs}}
\sum_{n\subset S} c_H\,\frac{w^{\omega(n)}}{n^2}
1_{\{X_1\in n I_1,\ X_2\in n I_2\}}
\sum_{i\in\mathcal I_n(c)}\xi_i. \tag{8}
```

The error tends to zero as $`H\to\infty`$. The common target is one ordinary-time observation. At fixed $`H`$ the notation needs only finitely many scaled intervals and mark tests, and (8) can equivalently be expanded into their disjoint cells. Each pair count per cell is nonnegative and has the conditional bounds of [Setup §1](setup.md#1-the-mixed-count-and-the-residual).
