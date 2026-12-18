# Preparing the coefficients and slopes

[Main results and proof index](README.md)

Assume the [theorem](README.md) fails, so the total weight is at least a constant times $`N^2`$ along a subsequence. Use dyadic $`T`$ to select

```math
T/2\le\log h\le T,\qquad
(\log N)^\epsilon\le T=o(\log N).
```

Writing $`B=\log T`$, one such band has weight at least $`N^2 B^{-2}`$ because there are $`O(\log\log N)`$ bands and $`\log\log N\ll_\epsilon B`$. Set

```math
H=\exp T,\qquad P=\exp(B^2).
```

## 1. Divisors of the normalized coefficients

Call $`d`$ admissible if $`d\le H`$ and its part supported on primes $`\le P`$ is at most $`\exp(T/B)`$. We may require every $`|a_i'|`$ to be admissible. Indeed at a fixed opposite pair the cost for the excluded smooth part is bounded using [the opposite estimate](README.md#1-the-setting) by

```math
K\exp(-T/B^3)\prod_{p\le P}(1-p^{-1+B^{-2}})^{-1}
  \le\exp(-T/B^3+O(B^3)).
```

Sum over possible smooth divisors and use $`p^{B^{-2}}\le e`$ together with the reciprocal prime sum. This is negligible even after summing over all pairs and positions, relative to the selected weight.

A nonzero integer of size at most $`N^A`$ with fixed $`A`$ has only $`\exp(O_{A,\epsilon}(T/B))`$ admissible positive divisors. There are at most $`\exp(T/B)`$ choices for the smooth part and at most $`T/B^2`$ further primes, counted with multiplicity, each from a list of length $`O_A(\log N)`$.

We can thus discard triples where

```math
\gcd(a_x',yz)>\exp(T/\sqrt B)
```

or either permutation. At a given pair $`y,z`$ sum the bound $`K/d`$ over admissible divisors of $`yz`$ above the cutoff. Again this costs negligible weight. It follows that

```math
\gcd(a_y,a_z)=\exp(o(T)) \tag{1}
```

and similarly at all pairs. Indeed this gcd divides $`x`$ by primitivity. Since $`u_y,u_z`$ are coprime, the gcd divides $`\gcd(a_y',x)\gcd(a_z',x)`$.

## 2. The cost at a fixed ratio

Fix $`y,z`$ and a ratio $`a_y/a_z=b/c`$ in lowest terms. Then $`a_x`$ divides the nonzero integer $`by+cz`$, and by (1) there are at most $`\exp(o(T))`$ choices of the signed common multiplier on $`b,c`$.

Take bands $`e^{t-1}<h\le e^t`$ with $`t`$ integral and $`T/2\le t\le T+1`$. For $`s=1-\epsilon/2`$ and $`1\le n\le N^{C+2}`$,

```math
\#\{d\mid n:1\le d\le e^t\}
  \le e^{st}\prod_{p\mid n}(1-p^{-s})^{-1}
  \le\exp(st+o(T)).
```

Indeed there are $`O_C(\log N)`$ primes in the product. Summing over the smallest integers above one bounds its logarithm by $`O_{C,\epsilon}((\log N)^{1-s})=o(T)`$. Use this for $`|by+cz|`$. Since the signed coefficients determine $`x`$ and each edge costs at most $`e^{1-t}`$, summing over the bands bounds the load at this pair and slope by

```math
\exp(-\epsilon T/5). \tag{2}
```

In particular we can discard all triples with largest speed more than $`H^4`$ times the smallest. For example if $`x<z/H^4`$ then

```math
|y/z+a_z/a_y|\le H x/z < H^{-3}.
```

At fixed $`y,z`$ there is at most one such ratio of height at most $`H`$ by spacing, so (2) bounds the loss. Use all permutations. We still have weight at least $`N^2/(2B^2)`$.
