# A supply of dilations

[Statement](README.md) · [Labels](labels.md) · [Polynomial](polynomial.md)

Call a positive integer $`a`$ suitable for $`h\ge2`$ if for every real $`x\in[1,h]`$ there is an integer $`q\mid a`$ with $`x\le q\le2x`$. We show that for all sufficiently large $`h`$ and all integers $`T\ge h^{11}`$ there are at least

```math
T(\log h)^{-C} \tag{3}
```

such integers in $`[T,2T)`$, for an absolute $`C`$.

Fix a sufficiently large $`Y`$ and put $`Y_j=Y^{(3/2)^j}`$ for $`j\ge0`$. In each prime interval $`[Y_j,Y_{j+1})`$ the sum of the reciprocals is bounded above and below by absolute positive constants by the prime number theorem and partial summation. Choose a fixed power of two $`b\ge Y^2`$, and take $`l`$ least with $`Y_l\ge h`$. Consider every product

```math
d=b p_0\cdots p_{l-1},\qquad p_j\in[Y_j,Y_{j+1})
\text{ prime}.
```

The product up to but excluding $`p_j`$ is at least $`b(Y_j/Y)^2\ge Y_j^2`$ and hence larger than $`p_j`$. In particular $`d\ge h`$. Also

```math
d\le b (Y_l/Y)^3 \le b h^{9/2}.
```

Every multiple of $`d`$ is suitable. The divisors of $`b`$ suffice through $`b`$. If the divisors of a partial product $`u`$ suffice through $`u`$, multiplying them by the next prime $`p\le u`$ also gives the property throughout $`[p,pu]`$. These ranges overlap.

Now let $`a`$ be uniform in $`[T,2T)`$, and let $`Z`$ count the products $`d`$ that divide it. For every pair of products, even equal ones, their least common multiple is at most $`b^2 h^9=o(T)`$. Divisibility probabilities at the two moments are therefore within a constant factor of reciprocal moduli. With $`s_j`$ the prime reciprocal sum in the $`j`$th interval,

```math
\mathbb E Z\gg b^{-1}\prod_{0\le j<l}s_j,\qquad
\mathbb E Z^2\ll b^{-1}\prod_{0\le j<l}(s_j+s_j^2).
```

For the second bound use the first term when the two primes in an interval are equal and the second when they are distinct. Cauchy–Schwarz gives $`\Pr(Z>0)\ge\exp(-O(1+l))`$. This proves (3) since $`l=O(\log\log h)`$.
