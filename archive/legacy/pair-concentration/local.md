# GCD sums on a bounded set of slopes

[Main results and proof index](README.md)

Let $`W`$ consist of at most $`N`$ distinct integers. For $`d>0`$ put $`r(d)=|\{(x,y)\in W^2:x-y=d\}|`$. For positive integers $`d,e`$ put

```math
H(d,e)=\max(d,e)/\gcd(d,e).
```

For $`G\ge2`$ let

```math
\mathcal D_G(f,g)=\frac{1}{N^3}\sum_{H(d,e)\le G}\frac{f(d)g(e)}{H(d,e)},
  \qquad \rho(f)=\frac1{N^3}\sum_{d>0}f(d)^2.
```

**Lemma 1.** For $`0\le f,g\le r`$ and integer $`m\ge2`$,

```math
\mathcal D_G(f,g)
  \ll
(\rho(f)\rho(g))^{(1-1/m)/2}
(1+2m\log G)^{2m+1}. \tag{1}
```

The constant is absolute. We localize the [Bloom–Walker random multiplicative function method](https://arxiv.org/pdf/1806.07849) to ratios of height at most $`G`$. The size of $`W`$ need not bound $`G`$ or the converse.

## 1. Energy on any finite set of slopes

For $`s`$ positive rational let $`P(s)=\sum_{d/e=s}r(d)r(e)`$. We first show for any finite set $`S`$ of such slopes

```math
\sum_{s\in S}P(s)^2\ll N^6\log(2+|S|). \tag{2}
```

Indeed this follows from $`|\{s:P(s)\ge v\}|\ll N^6/v^2`$. For $`0<v\le4N^2`$ use $`\sum P(s)\le N^4`$. For $`4N^2<v\le N^3`$ consider the lines of slope $`s`$ through points of $`W^2`$.
A line with $`k`$ points contributes $`\binom{k}{2}`$ to $`P(s)`$. Those with $`k<v/(2N^2)`$ contribute less than $`v/2`$ together for any one slope. For $`2\le u\le N`$ the number of lines containing at least $`u`$ points is $`\ll N^4/u^3`$. Summing in dyadic ranges from $`v/(2N^2)`$ gives total contribution $`\ll N^6/v`$ across all slopes, as required. Finally $`P(s)\le N^3`$ since three coordinates determine the fourth. Ordering by decreasing $`P`$ now gives (2).

Here is the standard crossing argument for the line bound. Join consecutive collinear points along each of $`M`$ qualifying lines. The resulting straight-line graph is simple, has at most $`N^2`$ vertices, at least $`(u-1)M`$ edges and at most $`M^2`$ crossing pairs. Every subgraph has edge count at most three times its vertex count plus its number of crossing pairs by deleting an edge for each crossing and applying the planar graph bound. Retain vertices independently with probability $`z`$. Each crossing uses four distinct vertices, so

```math
z^2(u-1)M\le 3zN^2+z^4 M^2.
```

If $`(u-1)M\le 6N^2`$ the result follows from $`u\le N`$. Otherwise take $`z=6N^2/((u-1)M)`$.

## 2. A localized moment

Let the $`X_p`$ be independent uniform unit complex numbers indexed by the primes, extended completely multiplicatively to positive rationals. Write

```math
F=\sum_d f(d)X_d,\qquad Z=\sum_{a\le G}X_a/\sqrt a.
```

Orthogonality gives $`\mathbb E|F|^2=N^3\rho(f)`$. Put $`Z^m\overline Z^m=\sum_s c_s X_s`$.
The coefficients are nonnegative, with at most $`G^{2m}`$ possible indices. Applying (2), Cauchy–Schwarz and orthogonality,

```math
\mathbb E |F|^2 |Z|^{2m}
  \le \sum_{s:c_s>0}P(s)c_s
  \ll N^3(1+2m\log G)^{1/2}(\mathbb E|Z|^{4m})^{1/2}.
```

For $`d_j(n)`$ counting ordered $`j`$-factorizations,

```math
\mathbb E |Z|^{4m}
  \le \sum_{n\le G^{2m}}d_{2m}(n)^2/n
  \le \sum_{n\le G^{2m}}d_{4m^2}(n)/n
  \le (1+2m\log G)^{4m^2}.
```

Indeed $`d_j(n)^2\le d_{j^2}(n)`$ since each pair of factorizations can be realized as the row and column products of a $`j`$ by $`j`$ array. For each prime distribute its exponent into a nonnegative integer matrix with the prescribed margins.

By Hölder, $`\mathbb E |F|^2|Z|^2`$ is at most

```math
(\mathbb E|F|^2)^{1-1/m}(\mathbb E |F|^2|Z|^{2m})^{1/m}.
```

Define $`F'`$ from $`g`$ as $`F`$ was defined from $`f`$. In $`\mathbb E F\overline {F'}|Z|^2`$, each pair with $`H(d,e)\le G`$ receives at least $`1/H(d,e)`$ times $`f(d)g(e)`$ from the choice $`a=e/\gcd(d,e)`$ on the $`F`$ side and $`b=d/\gcd(d,e)`$ on the other. Cauchy–Schwarz now proves (1).
