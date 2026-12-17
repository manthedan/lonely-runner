# Moments and centers in a box of fractions

[Main results and proof index](README.md)

Assume $`V\subset Q(h;A,B)`$, $`|V|=N^{1-o(1)}`$ and $`AB=N^{1+o(1)}`$. By [the integer scale reduction](pairs.md#2-a-decomposition-with-two-anchors) we may assume $`h`$ is a positive integer. The numerator bound drops by at most a subpower factor since the new area is at least $`|V|`$. We handle the assertion about a complete box using its original integer scale. Write each speed $`ha/b`$ in reduced form in $`a,b`$. Thus $`b\mid h`$. We prove Theorem 3.

## 1. The upper bound

Fix an integer $`k\ge2`$. Put $`J=\lfloor N/2\rfloor`$. Use the nonnegative kernel

```math
F_J(s)=\frac1J\left|\sum_{a=0}^{J-1}e^{2\pi ias}\right|^2.
```

The sine formula gives $`F_J(s)\ge4J/\pi^2`$ when $`\|s\|\le1/N`$. Its Fourier coefficients lie in $`[0,1]`$ and vanish outside $`(-J,J)`$. Therefore

```math
\mathbb E X^k\ll_k N^{-k}\#\{(v_i,m_i)_{i=1}^k:v_i\in V,\ |m_i|\le N,\ \sum_i m_i v_i=0\}.
```

A zero coefficient permits at most $`N`$ choices of speed. For each of the $`j`$ remaining positions put $`x_i=m_i a_i`$. This is a nonzero integer of absolute value at most $`P=AN`$, with at most $`N^{o(1)}`$ factorizations. We must count

```math
\sum_{i=1}^j x_i/b_i=0.
```

The case $`j=0`$ contributes $`O_k(1)`$ to the moment, and $`j=1`$ is impossible.

For fixed $`b_1,\ldots,b_j`$ put $`L=\operatorname{lcm}(b_1,\ldots,b_j)`$. In the first $`j-1`$ coordinates the condition $`\sum_{i<j}x_i/b_i\in(1/b_j)\mathbb Z`$ has density exactly $`b_j/L`$ on the product of the residue groups modulo $`b_i`$. Indeed the image of this sum modulo $`(1/b_j)\mathbb Z`$ is the full group $`(1/L)\mathbb Z/(1/b_j)\mathbb Z`$, by Bézout. Each individual residue occurs $`O(1+P/b_i)\le (P/b_i)N^{o(1)}`$ times in the interval since $`B\le PN^{o(1)}`$. The last numerator is determined. Hence the number of choices is at most $`P^{j-1}b_j N^{o(1)}/L`$.

Each $`L\le B^j`$ arises at most $`\tau(L)^j`$ times. Consequently the total contribution for $`j\ge2`$ is at most

```math
N^{-j}P^{j-1}B N^{o(1)}\sum_{L\le B^j}\frac1L
  =A^{j-2}N^{o(1)}.
```

This proves the upper bound. Hölder interpolation gives it for every fixed real $`p\ge2`$. In particular the second moment bounds $`\Pr(X\ge K)`$ as claimed. Applying Markov with arbitrarily large fixed $`p`$ proves the assertion about $`X>A N^\epsilon`$.

## 2. Lower bounds

Let $`m_b`$ be the number of speeds with denominator $`b`$. If $`m_b>0`$, the event

```math
\|(h/b)t\|\le1/(AN)
```

has measure $`2/(AN)`$ and all $`m_b`$ speeds hit there. Even when these events overlap, the $`p`$th power of their total count dominates the sum of their individual $`p`$th powers. Thus

```math
\mathbb E X^p\ge \frac{2}{AN}\sum_b m_b^p
  \ge \frac{2|V|^p}{AN B^{p-1}}=A^{p-2}N^{-o(1)}.
```

Choose $`\epsilon_N\to0`$ slowly so the part $`X<A N^{-\epsilon_N}`$ contributes at most $`A N^{-\epsilon_N}\mathbb E X^2=o(\mathbb E X^3)`$ to the third moment. On the remaining event Cauchy and the sixth moment give probability at least $`A^{-2}N^{-o(1)}`$.

For the complete box let $`1\le K\le A`$ and $`m=\lceil K\rceil`$. The set $`W=Q(h;\lfloor A/m\rfloor,B)`$ has size at least $`N^{1-o(1)}/m`$. Indeed at least a fixed proportion of numerator and denominator choices are coprime, by the union bound $`\sum_{d\ge2}d^{-2}<1`$. Every $`w\in W`$ supplies the $`m`$ distinct speeds $`w,2w,\ldots,mw`$. Write $`Z`$ for the number of $`w`$ with $`\|wt\|\le 1/(mN)`$. Then

```math
\mathbb E Z=2|W|/(mN),\qquad
\mathbb E Z^2\ll \frac{|W|^2}{(mN)^2}+\frac{|W|}{mN}N^{o(1)}.
```

For the second inequality use the same kernel at scale $`mN`$. The two zero coefficients yield the first term, and the nonzero terms are bounded by [the product count (1)](pairs.md#1-two-counting-estimates) at $`L=mN`$. By Cauchy we have $`\Pr(X\ge m)\ge\Pr(Z>0)\ge K^{-2}N^{-o(1)}`$. The bounds are uniform in $`K`$. Here $`m\ge K`$ and $`m\le 2K`$.

## 3. Centers and tuple heights

Give $`t`$ a real lift. For every hit take the integer $`j`$ nearest to $`vt`$. The center $`j/v`$ satisfies

```math
|ht-jb/a|\le B/(aN).
```

For $`U\le a<2U`$ the distinct rationals $`jb/a`$ are spaced by at least $`1/(4U^2)`$ and lie in an interval of length $`2B/(UN)`$. Thus they number at most $`1+8UB/N`$. Summing over dyadic $`U`$ proves the claim at every time. In particular any time with $`X`$ hits has at least $`X N^{-o(1)}`$ hits with exactly the same center.

For a $`k`$-tuple of reduced fractions $`a_i/b_i`$ set $`L=\operatorname{lcm}(b_i)`$ and $`g=\gcd(a_i)`$. Its height after division by the common gcd is

```math
\frac{L}{g}\max_i(a_i/b_i).
```

Indeed $`\gcd_i(a_i L/b_i)=g`$. Any prime dividing $`L`$ is missing from an entry whose denominator has the maximum valuation at that prime, and the other primes contribute just as in $`g`$.

If the tuple is sampled independently and uniformly in $`V`$, then with probability tending to one all $`a_i=A N^{o(1)}`$, $`b_i=B N^{o(1)}`$, and all pairwise gcds of numerators and all pairwise gcds of denominators are bounded by $`N^{o(1)}`$. For example the number of ordered pairs with $`\gcd(b_1,b_2)>N^\epsilon`$ is at most $`(AB)^2\sum_{d>N^\epsilon}d^{-2}`$, and the number of single speeds with $`a<A N^{-\epsilon}`$ is at most $`AB N^{-\epsilon}`$. Use the analogous bounds for the other two tests, then decrease $`\epsilon`$ slowly. Thus $`L=B^k N^{o(1)}`$, since the ratio $`\prod b_i/L`$ is at most the product of the pairwise gcds. This proves the tuple estimate.
