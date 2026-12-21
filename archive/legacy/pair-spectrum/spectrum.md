# Mass at an individual prime

[Main results and proof index](README.md)

Use a list $`U`$ of at most $`N`$ distinct positive integer speeds bounded by a fixed power of $`N`$. Assume $`E(U)=o(N^3)`$ and keep its least speed at each center. Let $`r_v\in[0,1]`$ be arbitrary and $`\omega_v`$ its winning fraction as in [Turnover](turnover.md). Write

```math
K=\frac2N\sum_v r_v,\qquad h=\frac2N\sum_v r_v\omega_v,\qquad
D=\frac{\max(x,y,z)}{\gcd(x,y,z)}
```

for the two means and the reduced height on an ordered triple of speeds. Use

```math
H(x,y)=\max(x,y)/\gcd(x,y)
```

as before. Let $`S(x,y,z;t)`$ be a symmetric measurable score in $`[0,1]`$ on ordered triples of distinct winners at three different centers and phase half-widths $`r_v/N`$. Require the following bounds.

1. For each time and two labels the sum of scores over completions is at most eight.
2. The score vanishes unless the full winning count at radius $`1/N`$ is at most $`B`$ for fixed $`B`$.

For positive scores define $`n_v`$ as the hitting numerator on a common real lift of time. Set

```math
\sigma=\sum_{x,y,z}\int S(x,y,z;t)\,dt,\qquad b_1 = 2.6987,\quad b_2=2.69898.
```

## 1. Extracting the high triples

There is a symmetric restriction $`S'\le S`$ on triples with $`D\ge N^{5/2}`$ such that

```math
\sigma\le K^3+\sum_{D<N^{5/2}}\int S(x,y,z;t)\,dt
  +\sum_{x,y,z}\int S'(x,y,z;t)\,dt+o(1). \tag{6}
```

One may replace the cut $`N^{5/2}`$ everywhere by any $`N^{5/2+o(1)}`$. On each retained triple take a primitive integer relation with all entries nonzero,

```math
a x+b y+c z=0,\qquad M=\max(|a|,|b|,|c|)\le N^{1+o(1)}.
```

We require $`a n_x+b n_y+c n_z=0`$ at all its positive scores, the **central** condition. We will have $`D/H(x,y)=N^{o(1)}`$ and likewise at each other pair. The upper bound on $`M`$ makes the relation unique up to sign since the cross product of independent relations has norm at least $`D`$.

To obtain this restriction, set the score to zero on the low triples in the first sum of (6). Use the [varying-width argument](../positive-grid/widths.md#2-deletions-at-the-product-baseline) with phase scale $`1/N`$. Its extra bound in terms of the number of active centers holds with numerator $`B`$, since the full winning count equals that number. The fast-role and unequal-gcd deletions there charge only the corresponding raw products $`8 r_x r_y r_z/N^3`$, up to $`o(1)`$ after summation. Their cutoff exponent may go to zero slowly. On the remaining triples all three pair heights agree with $`D`$ up to subpowers.

Use also [§3 of that argument](../positive-grid/widths.md#3-the-other-triples) through its noncentral estimate. The only lower exponent needed so far on $`D`$ is strictly above two. Indeed for a fixed small $`\delta`$ and a shortest relation longer than $`L_\delta N`$ the raw products suffice up to $`O(\delta)`$ total by the Fourier majorant. For a shorter relation the noncentral levels cost at most the same products up to $`O_\delta(1/(ND))`$ per triple. These product charges are disjoint over triples. Let $`\delta`$ decrease slowly so $`L_\delta=N^{o(1)}`$. The central relation must have all entries nonzero by the distinct centers.

## 2. Weights

Put

```math
w(x,y,z)=\frac{N^2}{8}\int S'(x,y,z;t)\,dt.
```

The following conditions hold after further symmetric restrictions costing $`o(1)`$ in (6):

```math
\begin{gathered}
w\le 1/M,\qquad M w\ge N^{-o(1)}\quad (w>0),\\
|a|,|b|,|c|=M N^{o(1)},\qquad M\ge N^\xi
  \quad\text{for some fixed }\xi>0,\\
\sum_{z:n\mid c} w(x,y,z)\le N^{o(1)}/n
  \quad(n\ge1),
\end{gathered} \tag{7}
```

including the other two orientations. All subpower bounds are uniform.

Indeed, with $`G=\gcd(x,y,z)`$, $`u=\gcd(x,y)/G`$, $`R=H(x,y)/N`$ we have

```math
\frac{(x,y,z)}G\times(n_x,n_y,n_z)=k(a,b,c),\quad
1\le |k|\le\frac{2D}{NM},\quad
d_{xy}=\frac{|x n_y-y n_x|}{\gcd(x,y)}
  =|k|\frac{|c|}{u}\in[1,2R]. \tag{8}
```

The multiplier $`k`$ is integral by primitivity and $`u\mid c`$ by the speed relation. For fixed $`k`$ the numerator triples differ by integer multiples of $`(x,y,z)/G`$. This gives at most $`G`$ classes modulo the speed vector, each costing at most $`2/(NGD)`$ in time. Thus $`w\le1/M`$.

For any positive displacement $`d_{xy}`$ the pair probability is at most $`4/(N^2R)`$ by counting its two signs and $`\gcd(x,y)`$ lifts with the shorter interval. Thus the cap eight gives

```math
\sum_{z:n\mid(c/u)} w(x,y,z)\le 8/n \tag{9}
```

by counting multiples in $`[1,2R]`$. This argument uses no small-displacement deletion. Since $`u=N^{o(1)}`$, sum (9) at $`n/\gcd(n,u)`$ over possible $`u`$ to get the last line of (7). Here $`u`$ and the ratio of the two largest speeds are subpower because $`D/H=N^{o(1)}`$ at every pair. Delete all scores at displacements $`d_{xy}<R/\log N`$, and at either corresponding test on the other pairs. This costs $`O(1/\log N)`$ in (6). Then (8) gives $`|c|=M N^{o(1)}`$, and likewise for the other coefficients.

The total in (6) from central scores with $`M=N^{o(1)}`$ uniformly is $`o(1)`$. Here are the details.

* Fixed heights cost $`o(1)`$ by sparsity. For each fixed nonzero $`a,b,c`$ the number of triples is at most $`\sqrt{N E(U)}`$ by Cauchy–Schwarz on the representations of $`-cz`$ by $`ax+by`$, then on the two scaled difference counts. Thus we can assume $`\min M\to\infty`$ slowly.
* When $`\log M\le(\log N)^{1/2000}`$ apply [Small relations](../rescaled-triples/README.md#1-statement). Divide scores by eight so the completion cap is one, and use $`w\le1/M`$. Every pair height is at least $`N^{5/2-o(1)}`$.
* Above this cut apply [the path theorem](../freeze/README.md#1-the-setting) with exponent $`1/2000`$ and (9), again using the pair heights and $`w\le1/M`$.

## 3. Prime factors and limiting heights

Consider any further family of weight $`N^{2-o(1)}`$ with uniform limits

```math
\mu=\lim\log_N D,\qquad \alpha=\lim\log_N M>0.
```

The [prime factor theorem](../prime-floor/README.md#1-statements) applies by the conditions verified so far. We have $`5/2\le\mu`$, and

```math
(\mu-1)/2\le\alpha\le1-\eta \tag{10}
```

for some absolute $`\eta>0`$. The upper gap is the [uniform loss for the original family](../prime-floor/projection.md#3-the-larger-range-of-height-exponents), using the three divisor bounds and the same fixed exponent margin above two. In particular

```math
A=\mu-1-\alpha\ \ge\ 1/2+\eta>\alpha/2.
```

By the same theorem the weight with $`M w\le N^{-\epsilon}`$ for fixed $`\epsilon>0`$ has a power saving. Also, up to such negligible weight as necessary for fixed exponent tolerances, each coefficient is one prime times a subpower integer. Indeed in $`|c|`$ the product of all factors at primes at most $`N^{A-\epsilon}`$ is below $`N^\epsilon`$ for sufficiently small fixed $`\epsilon`$, and only one prime above the cut can fit. The theorem gives this conclusion on all three coefficients.

To pass to uniform statements, one may always take dyadic bands of the finitely many polynomially bounded quantities on a family of positive score integral. The retained bands have weight $`N^{2-o(1)}`$, and further subsequences give uniform limiting exponents. Thus each range $`N^\rho\le M\le N^{7/10}`$ at fixed $`0<\rho<7/10`$ costs $`o(1)`$ in (6) by (10). Send $`\rho`$ to zero slowly and apply the small-height argument of §2 to remove $`M<N^\rho`$ as well.

On the positive power range any fixed-exponent violation of (7) or of the conclusions above on prime factors would give contrary bands. Remove whole triples having such defects, sending the tolerances slowly to zero. In particular, writing $`p_c=P^+(|c|)`$ for the largest prime factor, all retained triples satisfy

```math
\begin{gathered}
p_c=M N^{o(1)},\qquad
  \frac{\log_N D-1}{2}-o(1)\le \log_N p_c\le1-\eta+o(1),\\
D\ge N^{b_i}\quad\Longrightarrow\quad
\log_N p_c\ \ge\ \frac{b_i}{\rho_i}-o(1),\quad
\rho_1=\frac{296633}{108417},\quad \rho_2=2.71739.
\end{gathered} \tag{11}
```

The last inequality follows by the [schedule comparison](schedule.md) and the identical limiting argument on the indicated triples. The assertions hold at all three coefficients. Every prime displayed survives division by $`u`$ since $`u=N^{o(1)}`$.

## 4. Charging the prime at a fixed pair

For every ordered pair $`x,y`$ and every collected opposite prime $`p`$ we have

```math
\sum_{z:p_c=p} w(x,y,z)
  \le\frac{4r_xr_y\omega_x\omega_y+o(1)}p. \tag{12}
```

The error in the numerator is uniform even at individual primes. Indeed $`p\mid d_{xy}`$ by (8) and §3. So the left side is at most $`N^2`$ times the probability of the two winning hits and that divisibility, by the pointwise cap. We may include zero displacement.

To keep the winning fractions we may delete triples with $`p_c\mid xy`$ at cost $`o(1)`$ in (6). Each pair has boundedly many such candidate primes of exponent at least $`0.7`$ by polynomial height. Use the unmarked probability bound $`4r_xr_y/(pN^2)`$ from the decreasing overlap kernel on nonzero displacements divisible by $`p`$.

For any $`p\nmid xy`$, expand each winning mask as a linear combination of the divisibility indicators $`e\mid n_x`$ over $`e\mid x`$, and similarly $`f\mid n_y`$ over $`f\mid y`$. Möbius inversion gives coefficients bounded by the divisor count, hence all total absolute coefficient costs are subpower. Write

```math
X=x/e,\qquad Y=y/f,\qquad j=\gcd(X,Y),\qquad g=\gcd(x,y).
```

The reduced signed displacement at these two labels, using numerators $`n_x/e,n_y/f`$, is multiplied by $`efj/g`$ to recover the original signed displacement. This multiplier is an integer dividing $`ef`$, so divisibility by $`p`$ is unchanged.

The time intervals have their original lengths $`L_x=2r_x/(Nx)`$ and $`L_y=2r_y/(Ny)`$. Their overlap integral as a function of the real displacement is $`L_x L_y`$ and the variation is at most $`2\min(L_x,L_y)`$. Sum on the mesh $`p/\operatorname{lcm}(X,Y)`$ with multiplicity $`j`$, including all integer translates of centers. This counts the required hits in one period. The result is

```math
\frac{4r_x r_y}{N^2 ef p}
  + O\left(\frac{1}{N H(x,y)}\right),
```

using $`j\le g`$. Recombining gives main term $`4r_x r_y\omega_x\omega_y/(N^2p)`$ and error $`N^{-1+o(1)}/H(x,y)`$. Since $`H(x,y)\ge N^{5/2-o(1)}`$ and $`p\le N^{1+o(1)}`$, this proves (12).

All the small costs used symmetric tests, or can be made symmetric by applying each deletion in all positions. If a deleted prime cost uses a nonzero displacement, the required distinct centers come from the original score.
