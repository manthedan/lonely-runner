# A repeated gain at one coefficient

[Main results and proof index](README.md)

Use [normalized families](separation.md#3-all-three-divisor-estimates) and [projections](projection.md). Let $`\nu=\mu-2>0`$. We may assume $`\nu\le1`$ since [the coefficient bound](../coefficient-recovery/consequences.md#1-every-proper-omission) gives $`\alpha\ge\mu-2`$ by considering the normalized family with anchor $`x`$ and both other multipliers. All orientations satisfy the required hypotheses by normalization.

## 1. Omitting less than the gap above two

First we rule out any large family admitting a divisor $`S`$ of $`|c|`$ with

```math
0<g=[S]<\nu. \tag{15}
```

Fix positive $`t,\gamma`$ with $`g<\gamma`$ and $`t+\gamma<\nu`$. Also fix

```math
0<\ell<\min(t,g).
```

At the start of each step put $`d=|c|/S`$ and let $`U`$ consist of the prime powers in $`|a|`$ at primes $`\le N^t`$. By [the smooth factor theorem](../tagged-paths/README.md#2-theorems) at anchor $`y`$, $`U`$ is specified by $`y,x`$ and the part of $`|c|`$ supported on primes above $`N^\gamma`$, on a further large family. This last part divides $`d`$ since $`[S]<\gamma`$, so listing the divisors of $`d`$ gives the specification by $`x,y,d`$ required in [the projection](projection.md#1-an-omission).

The projected exponent always satisfies

```math
\beta=e+g\le\alpha+g\le1+g<\mu-1.
```

Thus [the conclusion of the projection](projection.md#4-what-the-projection-preserves) gives a new normalized family in which $`|c'|`$ still has a divisor of exponent $`g`$, and (14) increases the exponent of the small-prime part at the first role by at least $`\ell`$. Keep the same roles at the next step.

All necessary gcd and speed hypotheses were restored before the next iteration. The limiting height exponent can change, but remains at most one. Repeating more than $`1/\ell`$ times is impossible by (14). This proves the exclusion of (15), in every role.

## 2. Arbitrary omissions and small weights

Now take any omitted factor $`S`$ of exponent $`g>0`$. We claim that in [the projection construction](projection.md#1-an-omission)

```math
e+g\ge\mu-1. \tag{16}
```

In fact if $`e+g<\mu-1`$ then take $`0<\ell<\min(g,\nu)`$. We obtain a new normalized family with the auxiliary prime $`l`$ of exponent $`\ell`$ in $`a'`$ by §4 there. The subpower loss cannot remove this prime. This contradicts §1. The trivial choice $`U=1`$ suffices. More generally any specified factor $`F`$ of $`|b|`$ at $`x,y,d`$ satisfies

```math
[F]\le\alpha+g-(\mu-1).
```

Indeed it suffices to treat a maximal such factor as in that construction.

Since $`e\le\alpha`$, (16) implies

```math
g\ge \mu-1-\alpha=A
```

for **every** omitted factor of positive exponent. In particular, taking the whole of $`|c|`$ gives (5). No coefficient can satisfy (2) on a large family. If it did, we would have $`A>\epsilon`$, and by multiplying the indicated prime factors with repetition up to a first product at least $`N^{\epsilon/2}`$ we obtain a divisor of exponent between $`\epsilon/2`$ and $`A-\epsilon/2`$ on a subsequence.

If instead (9) holds, use $`d=|c|`$, $`S=1`$, $`U=1`$. Then $`\beta=e\le1<\mu-1`$ and we may take $`0<\ell<\min(\kappa,\nu)`$. The projection again contradicts §1. Thus no such large family exists.

## 3. The weighted and reciprocal statements

For polynomial speeds, any failure of (3) gives on a subsequence a set of marked settings with reciprocal sum $`N^{2-o(1)}`$. Indeed summing $`1/j`$ over all possible positive integers $`j`$ of polynomial size costs at most $`N^{o(1)}`$ at fixed $`x,y`$. Pass to one type of marking with large reciprocal sum.

* If a coefficient defect occurs, choose one witnessing triple per setting with weight $`1/h`$.
* For a setting with $`m\ge N^\epsilon`$ completions, use every such triple and give it weight $`1/(m h)`$.

In both cases the assignments do not conflict by uniqueness at a triple, the total weight is large by $`[h]=[c]`$, and summing $`1/j`$ over multiples of $`n`$ gives (4). Normalize by [the time and separation argument](separation.md#3-all-three-divisor-estimates). The procedure does not increase weights. The coefficients are unchanged, so the resulting normalized family still has a coefficient defect in the first case. This is impossible by comparability and §2. In the second case it satisfies (9) with $`\kappa=\epsilon/2`$, again impossible. This proves Theorem 1.

Finally, for any weights in Theorem 2, the total weight at a fixed setting $`x,y,j`$ is at most $`N^{o(1)}/j`$ by (4) with $`n=j`$. Thus (3) handles every marked setting. The remaining exception $`h w\le N^{-\epsilon}`$ is impossible on a large restriction by the same normalization and (9). This proves Theorem 2 in the polynomial case. See [unrestricted speeds](unrestricted.md) for the other case.
