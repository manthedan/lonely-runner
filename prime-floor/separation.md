# Separation and the other two estimates

[Main results and proof index](README.md)

Continue with [the time construction](arcs.md). We will use the same notation $`R=\rho/N,\ \rho=N^{-\eta}`$. The bound (8) holds for every sufficiently small fixed $`\eta>0`$. We show that a large pair gcd or a separated fastest speed would force an upper bound of order $`\rho^3 N^{o(1)}`$ plus an error with power saving independent of sufficiently small $`\eta`$.

## 1. Pair gcds

Suppose on a large restriction some pair, denoted $`i,j`$, has $`(i,j)\ge N^\epsilon`$ after the common division in [Arcs §1](arcs.md#1-preparing-the-labels). Write $`k`$ for the third speed. Choose $`0<\eta<\min(\epsilon/20,(\mu-1-\alpha)/2)`$.

We can take a single $`b=(i,j)`$ while retaining mass at least $`\rho^2 N^{-o(1)}`$ in (8). Indeed denote by $`m_b`$ the total remaining mass with this gcd and let $`n_b`$ count labels divisible by $`b`$. Then

```math
m_b\le R^2 N^{o(1)}n_b^2,\qquad
\sum_b\sqrt{m_b}\le\rho N^{o(1)}.
```

Use (8) and sum against the largest square root.

Put $`\theta=b t\bmod1`$. At this projected time use all labels divisible by $`b`$ at speeds divided by $`b`$, and write $`X_b(\theta)`$ for the number of distinct centers at radius $`R`$. Every projected center lifts at every corresponding time and different centers stay different. Indeed in real lifts take $`t=(\theta+j_0)/b`$ and the numerator $`n+j_0 v/b`$ for speed $`v`$ when $`n`$ is the projected numerator. Thus $`X_b(\theta)\le X(t)`$, and

```math
Q(\theta)=\mathbf1_{\{2\le X_b(\theta)\le K\}}
```

is one at every occurrence on the restriction to this gcd.

We have $`\int Q\ll\rho^2`$ by the distinct-center pair estimate. Let $`S`$ count hits on the list of participating $`k`$'s. All have $`(k,b)=1`$ since the triple gcd is one. By [the conditional mean bound](../triple-heights/gcd.md#1-conditional-raw-counts),

```math
\|\mathbb E(S\mid\theta)-\mathbb E S\|_2
  \le N^{-\epsilon/2+o(1)}.
```

The same proof works at $`R\le1/N`$. The distinct-center terms are bounded by the product of the new means using the overlap integral, and coincident-center terms can only decrease with the radius. We have $`\mathbb E S\le2\rho`$.

The retained density is subpower pointwise and vanishes unless $`Q S\ge1`$. Its integral is at most

```math
N^{o(1)}\left(O(\rho^3)+N^{-\epsilon/2}\right),
```

a contradiction. We can therefore restrict all pair gcds to be subpower.

## 2. One fast speed

Suppose one speed has strictly larger exponent than both others. Choose $`\epsilon>0`$ and $`B`$ such that both slower speeds are at most $`B`$ and the faster speed is at least $`B N^\epsilon`$ throughout. Take $`\eta`$ as in §1, using this new $`\epsilon`$. Put $`S`$ equal to the raw count on the faster list.

Take a partition into equal cells of length $`\Delta=1/\lceil B N^{1+\epsilon/2}\rceil`$ for which

```math
\|\mathbb E(S\mid\text{cell})-\mathbb E S\|_2
  \le N^{-\epsilon/4+o(1)}.
```

This is the [fastest-list averaging bound](../triple-heights/fast.md#averaging-the-fastest-list), again valid at radius $`R`$. In its proof the zero displacement bound decreases as the radius shrinks, and the nonzero displacements are bounded by the product of the actual means.

Let $`Q`$ indicate cells containing some time with two hits at different centers on the slower lists at radius $`R`$. These hits persist throughout each such cell at radius $`R+B\Delta\le 2R`$. Thus $`\int Q\ll \rho^2`$. As in §1 the upper bound by $`N^{o(1)} Q S`$ gives integrated mass at most

```math
N^{o(1)}\left(O(\rho^3)+N^{-\epsilon/4}\right).
```

This contradicts (8).

## 3. All three divisor estimates

Use the construction once more at $`\rho=1`$. For any pair of speeds $`i,j`$ in the triple, $`M_{ij}=\max(i,j)`$ has exponent $`\mu`$. At each fixed pair and any given value of $`d_{ij}`$, the mass is at most

```math
N^{o(1)} R/M_{ij}.
```

Indeed the total density is subpower and the pair can occur with this displacement on measure at most $`2R(i,j)/M_{ij}`$ by the spacing in [Arcs §2](arcs.md#2-lifting-the-first-pair). Discarding the terms with $`0<|d_{ij}|\le M_{ij}R N^{-\epsilon}`$ over all pairs costs at most $`N^{-\epsilon+o(1)}`$. Send $`\epsilon`$ to zero sufficiently slowly. Every remaining displacement has exponent $`\mu-1`$, so all three coefficients have exponent $`\alpha`$ by (7).

Give each triple $`N^2`$ times its remaining mass. If $`n`$ divides the coefficient opposite $`i,j`$, then $`n\mid d_{ij}`$ by (7). Since $`0<|d_{ij}|\le2 M_{ij}R`$, at each fixed pair the sum of weights on these triples is at most

```math
N^{2+o(1)}\frac{R}{M_{ij}}\frac{4 M_{ij}R}{n}
  \le N^{o(1)}/n.
```

Divide all weights by a single subpower if needed to make them no larger than the original weights, using the upper bound in Arcs §2. We obtain a large family with all three estimates. If the original weights already satisfy every estimate, the restriction to the surviving triples also works with the original weights.

**Summary.** In the polynomial speed setting, every large family satisfying (1) and (4) gives a further large family on the same triples, with weights decreased if necessary, having comparable coefficients and two largest speeds within subpowers, all three pair gcds subpower after common division, and all three divisor estimates. We call such a family normalized, taking the common division as part of the normalization.

In a normalized family we can require every coefficient to have subpower gcd with each of the other two speeds, after another large restriction. For instance at $`x,y`$ sum (4) over all divisors of $`x`$ exceeding a fixed positive power of $`N`$. Also pairwise coefficient gcds are then subpower because $`(a,b)`$ divides $`z`$ by primitivity. We use these additional restrictions going forward.
