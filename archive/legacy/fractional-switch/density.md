# Recovering the input time and bounding the output

[Main results and proof index](README.md)

We show that the [new weights](switch.md#3-rank-and-the-assigned-weights) cannot give (17).

## 1. A fixed pair of labels

Fix $`x,z_i`$ and their hits at $`t'`$. We bound the sum of $`w_i w_j/B`$ over all contributions with these first two labels.

By the first identity of (14), (13) and (5) the new displacement at this pair satisfies

```math
|D'_{x z_i}|
  = \frac{[b_{*,i}] S}{[c_{*,i}]}\ C_{0,i} L_j r. \tag{18}
```

Here $`[c_{*,i}]`$ divides $`S`$ by (5). The first factor has no prime divisor above $`N^{\epsilon_0}`$. The three integers $`C_{0,i},L_j,r`$ are therefore chosen from divisors of a known nonzero polynomially bounded integer supported, in those three choices, on primes above $`N^{\epsilon_0}`$. This gives boundedly many possibilities. Fix them.

Now also fix $`B`$ and put $`Z_0=L_j r/B`$. By (13)

```math
\frac{W}{S m_i}\asymp Z_0.
```

In particular $`Z_0\gg N^{3\delta/4}`$ by (6). For every candidate $`i`$ and state we can bound

```math
w_i(s)\ll\frac{\log N}{Z_0}
\sum_{V\in\mathcal V_i(s)}1 \tag{19}
```

by (9). The union of the possible $`V`$ in (19) has size $`O(Z_0/\log N)`$ because $`|V|\ll Z_0`$ and $`[V]=1`$.

For each such signed value $`V`$ the original time modulo one is fixed. Indeed at $`x`$ the numerator modulo $`x`$ is determined from (16) and the original error equals

```math
N(x t-n_x)=\frac{B V}{L_j r}N(x t'-n'_x).
```

The equality follows by taking the ratio $`J/J'`$ at the same $`v`$ and $`W`$. Our input selection at that original time gave only one witness. This fixes $`y`$, the entire state and the first extension $`i`$. For fixed $`j`$ as well there is only one transfer for the chosen $`r`$. The sum of $`w_j`$ over the remaining possibilities at the specified $`L_j`$ is $`O(1)`$ by (9).

Using (19) and the count of $`V`$, we obtain $`O(1/B)`$ per $`B`$ for this pair of output labels, including the bounded number of choices made from (18). In particular the estimate does not require a bound on the number of possible values of the omitted label $`y`$.

## 2. The range of the predicted divisor

In part 1 the sum of $`1/B`$ is bounded by the Euler product over primes above $`N^\epsilon`$ in the polynomial range. In part 2, since (2) applies at $`j`$ and

```math
B/L_j=(B D/c_{*,j})[c_{*,j}],
```

the possible $`B`$ at fixed $`x,L_j`$ belong to $`O((\log N)^{4\kappa})`$ dyadic intervals by (7) and the $`3\kappa`$ in Lemma 3. On each interval the sum of $`1/B`$ is $`O(1/\log N)`$ by the count of rough integers, using $`B>1`$. For the count on an interval of upper endpoint $`T_1`$ one can simply choose a prime factor above $`N^\epsilon`$ and use the prime counting upper bound $`O(T_1/(m\log N))`$ with each remaining factor $`m`$, then sum over $`m`$ by the same Euler product.

Consequently the total weight per ordered pair of output labels is

```math
O((\log N)^{-E+4\kappa}).
```

## 3. The contradiction

Write $`Z`$ for the number of distinct centers supplied by all the labels at the original radius $`T/N`$ at time $`t'`$, and $`M`$ for the maximum of $`\omega(D)`$ over pairs of hits at distinct centers at that time. Use zero for an empty maximum. By the rank bound in [Switch §3](switch.md#3-rank-and-the-assigned-weights), the integrand in (17) is at most

```math
O\big((\log N)^{-E+4\kappa}
Z^2 M\,{\mathbf{1}}_{M\ge 7h/5}\big),
```

using (15) and $`M_{ij}\le M`$.

By [the one-pair estimates](../prime-gap/surplus.md#3-charging-the-output) we have $`\Pr(M\ge7h/5)\ll e^{-h/20}`$ and $`\int M^{10}\ll h^{10}`$. These estimates use only the reciprocal sum $`h`$ for the test primes. In the moment bound one expands just over that set of primes. We have $`\int Z^{5/2}=O(1)`$ by the [distinct-center estimate](../distinct-tails/README.md#1-the-bound). Thus Hölder with exponents $`5/4,10,10`$ bounds the left hand side of (17) by

```math
O\left((\log N)^{-E+4\kappa}\, h\, e^{-h/200}\right)
  =o(h/J_{\mathrm{list}}),
```

since $`h=(\log\log N)/30+o(1)`$ and $`7\kappa<1/6000`$. This contradicts (17), proving Lemma 3 and completing the proof of Theorem 1.
