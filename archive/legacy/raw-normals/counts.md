# A lower bound from one normal

[Main results and proof index](README.md)

## 1. The cubic integral

Use a finite set $`U`$ of at most $`3N`$ distinct positive integers and at each speed $`x`$ a radius $`\rho_x>0`$. Write $`S=\sum_x \rho_x`$. At uniform time $`t\bmod1`$, choose a common real lift and count all pairs $`(x,n)`$ with

```math
|x t-n|\le \rho_x.
```

The center is $`n/x`$ on the real line. Let $`C`$ be the largest number of hits at one center, taking $`C=0`$ if there are no hits. Write $`T`$ for the number left after deleting that center. Let $`U_3`$ count ordered triples of hits at pairwise distinct centers. Repeated labels are allowed.

For $`S\ll N`$, we claim

```math
\mathbb E U_3\lesssim (1+S)^3. \tag{4}
```

Indeed the number of triples is at most $`T^3+3C T^2\ll T^3+C^2 T`$. We have $`T\le 2S+3N`$. Below $`1024(1+2S)`$ the contribution to $`\mathbb E T^3`$ is at most a constant times $`(1+S)^3`$. Above this threshold apply [the raw upper tail](../raw-center-tail/tail.md#1-statement) with $`\mu=2S`$ to each dyadic band of counts. This costs $`\lesssim 1+S^2`$ in total by taking the fixed exponent loss arbitrarily small, using that $`\mu^2\log^+(1/\mu)`$ is bounded at zero.

For $`C^2 T`$ count two ordered hits at one center, allowing repetitions, with a third hit at any different center. For fixed first two labels $`x,y`$, put $`g=\gcd(x,y)`$. Their common centers are of the form $`n/g`$, $`n`$ integral, and the two hits there are equivalent to one hit at $`g`$ of radius

```math
\rho_{xy}=\min(g\rho_x/x,g\rho_y/y)
  \le\frac g{\sqrt{xy}}\sqrt{\rho_x\rho_y}.
```

By the pair estimate for distinct centers with unequal radii and the operator norm bound in [Raw Center Tail §2](../raw-center-tail/tail.md#2-the-variance-and-an-arithmetic-bound),

```math
\mathbb E C^2 T
  \le4\sum_{x,y,z\in U}\rho_{xy}\rho_z
  \lesssim S^2.
```

This proves (4). In particular it applies to the union of three lists with their respective radii, using the largest of the available radii for each label. We may inflate all those radii by a fixed constant.

## 2. Lifting multiples of a normal

Give the three lists arbitrary positive radii $`r_i`$, and let $`w,V,J,R`$ be as in [Theorem 2](README.md#2-unequal-scales). For a fixed triple of labels we may push time forward by $`t\mapsto G t\bmod 1`$, using a compatible real lift. This preserves uniform measure. We can therefore count the integer vectors $`n`$ with

```math
|w_i t-n_i|\le 2r_i \tag{5}
```

at the new time. Translating the new lift by an integer translates $`n`$ by a multiple of $`w`$, preserving its cross product with $`w`$.

For any normal and each integer

```math
1\le d\le V R/J,
```

there are integer solutions of $`w\times n=d a`$. Indeed choose $`u\in\mathbb Z^3`$ with $`w\cdot u=1`$ and take $`n=-d\,u\times a`$. All solutions are $`n+k w`$, $`k\in\mathbb Z`$, since $`w`$ is primitive. Every pair of centers is distinct by the nonzero coordinates of $`a`$.

Write $`w'_i=w_i/r_i,\ n'_i=n_i/r_i`$. Then

```math
\|w'\times n'\|_\infty=d J/R\le V.
```

Choose $`l`$ with $`w'_l=V`$. At $`t_0=n'_l/V`$ the residuals $`|w'_i t_0-n'_i|`$ are all at most one by the last display. Thus (5) holds for $`|t-t_0|\le1/V`$. Summing over all solutions $`n+k w`$ and integrating on one period gives at least $`2/V`$ by unfolding, including when this interval is longer than one period.

The chosen normal and $`d`$ are recovered uniquely from any of the hits so counted, since $`a`$ is primitive with its first entry positive. Consequently each normal with $`V R\ge J`$ contributes at least

```math
\frac2V\lfloor VR/J\rfloor\ge R/J
```

to the expected number of triples at three distinct centers. By (4), if $`\sum n_i r_i\ll N`$ we have

```math
\sum_{v,a:\ V R\ge J}\frac R J
  \lesssim \left(1+\sum_i n_i r_i\right)^3. \tag{6}
```

This gives Theorem 2.

## 3. The common radius

For $`1\le M\le N`$ take $`r_i=1/M`$. The test in (6) becomes $`D\ge M h`$, and $`R/J=1/(M^2 h)`$. Thus

```math
\sum_{v,a:\ D\ge M h}\frac1h
  \lesssim M^2(1+3N/M)^3\ll N^3/M.
```

For $`M>N`$ use the case $`M=N`$ by inclusion. For $`0<M<1`$ the same argument applies directly with the deterministic count of at most $`O(N/M)`$ hits at the doubled radius, giving $`O((N/M)^3)`$ in (4) even for these larger radii. This proves Theorem 1.
