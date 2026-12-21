# A single faster speed

[Main results and proof index](README.md)

The notation and scores $`S`$ are those of [Zero levels §2](central.md#2-the-capped-mixed-term), after truncating the discarded labels at numerator gcd $`K=N^{o(1)}`$. We require only polynomial height and $`|V|\le N`$.

Partition $`V`$ by the dyadic intervals $`[2^i,2^{i+1})`$. Fix $`\beta>0`$. Take the ordered triples in any union of products of three such parts for which the largest lower endpoint is at least $`N^\beta`$ times the second largest upper endpoint. Write $`\mathcal F`$ for that family, counting only distinct labels. Then

```math
\sum_{\mathcal F}\int S(x,y,z;t)\,dt
  \le\frac8{N^3}|\mathcal F|+O(N^{-c})
```

for some $`c=c(\beta)>0`$. The assertion is one-sided in the following sense. Two fast labels and one slow one need a separate argument if the two large speeds are comparable.

## Averaging the fastest list

Work with a single product. Let $`x,y`$ be the slower labels, bounded by $`B`$, and let $`Z`$ be the fastest part, with speeds at least $`N^\beta B`$. The positions here are only renamed. Put $`J=\lceil N^{1+\beta/2}B\rceil`$, $`\Delta=1/J`$. We will take a partition of the circle into $`J`$ equal cells, choosing its origin below.

Write $`I_z(t)`$ for the raw hit indicator and $`R_Z=\sum_{z\in Z}I_z`$. We can choose the cells so that

```math
\|\mathbb E[R_Z\mid\text{cell}]-2|Z|/N\|_2
  \le N^{-\beta/4+o(1)}. \tag{1}
```

Indeed first average on the sliding interval $`[s,s+\Delta]`$. The overlap of two individual centered hit intervals, at signed displacement on the real line, is even and nonincreasing on the positive half-line. The autocorrelation of the averaging kernel is the symmetric triangle of integral one and maximum $`1/\Delta`$. Convolving the overlap with this triangle preserves both properties, by superposition of interval indicators. The resulting kernel has integral $`4/(N^2zw)`$ and maximum at most $`4/(\Delta N^2zw)`$ for speeds $`z,w`$. Summing at displacements on the mesh $`1/\operatorname{lcm}(z,w)`$ with multiplicity $`(z,w)`$, where parentheses denote gcd, the nonzero displacements therefore cost at most $`4/N^2`$. The zero term costs at most

```math
\frac{4}{\Delta N^2}\frac{(z,w)}{zw}.
```

The displacement formula follows by unfolding the common translates on the real line, as in [Different pair gcds §1](gcd.md#1-conditional-raw-counts). The sum of $`(z,w)/\max(z,w)`$ over the list is $`O(N^{1+o(1)})`$, by ordering the two variables and using $`\sum_{w\le z}(z,w)/z\le\tau(z)`$. Hence the variance of the sliding average is at most $`N^{-\beta/2+o(1)}`$. Use the partition into cells with a common uniformly random origin modulo $`\Delta`$. The expected squared norm on the left of (1) is that variance, so some choice of the origin gives (1). We use this choice in this product. All cell counts below allow this translation.

## Pair score on each cell

Write $`X=X(t)`$ for the retained count in the full list. At every active center there are at most $`K+1`$ labels that can enter a positive score, including the least one. We discard individual terms in which one of the slower hits does not contain the whole cell. We claim this costs $`N^{-\beta/4+o(1)}`$ in expected score.

Let $`A(t)`$ count all endpoint neighborhoods of radius $`\Delta`$ containing $`t`$, with multiplicity, for labels at most $`B`$. For any pair $`v,w`$ of these labels the summed overlap of endpoint neighborhoods is

```math
O\left(\Delta^2 v w+\Delta(v,w)\right).
```

Indeed for each of four choices of endpoint signs the signed displacements form a translated mesh of spacing $`1/\operatorname{lcm}(v,w)`$ with multiplicity $`(v,w)`$. At most $`1+4\Delta\operatorname{lcm}(v,w)`$ mesh points contribute and each costs at most $`2\Delta`$. Thus $`\mathbb E A^2\le N^{-\beta/2+o(1)}`$ by the same divisor sum and $`\sum_{v\le B,\ v\in V}v\le NB`$. The score involving any active slower hit that fails to contain the whole cell is at most

```math
72(K+1)^2 A X.
```

Indeed fix one such hit in any of three positions. At most $`(K+1)^2 X^2`$ choices remain and each score is at most $`24/X`$ when $`X>0`$. Since $`\mathbb E X^2\le6`$ by the distinct-center pair bound, Cauchy gives the desired loss estimate. Only these terms are discarded. No whole cell is discarded.

Now let $`U`$ count the distinct slower centers with a hit containing the entire cell. Here we use **all** speeds at most $`B`$, and $`U\le X`$ throughout the cell. At each such center allow its least slower label and all labels with numerator gcd at most $`K`$, requiring their intervals to contain the cell. This permits at most $`K+1`$ labels. These are cell decisions and admit every possible remaining slower hit that can occur in a positive score. For a pair of these labels $`x,y`$ in the prescribed roles at distinct centers set

```math
Q_{xy}=\min(1,24/\max(1,U)),
```

zero otherwise. A remaining score is dominated by $`Q_{xy} I_z`$. Also $`\int Q_{xy}\le4/N^2`$ by the distinct-center bound and $`\sum Q_{xy}\le24(K+1)^2 U`$ has $`L^2`$ norm $`N^{o(1)}`$. Thus by (1) and Cauchy we may replace $`R_Z`$ in the integral against $`\sum Q_{xy}`$ by $`2|Z|/N`$ at cost $`N^{-\beta/4+o(1)}`$. This gives at most $`8/N^3`$ per ordered triple plus the stated aggregate error. The bound remains true after the logarithmic losses for the dyadic parts.
