# A limitation of product formulas away from the lines

[Statement and proof index](README.md)

Here an actual sequence of integer speed lists has a limiting process with translation and positive rational dilation invariance on the adèles, product pair intensity and the following two features.

* In a sufficiently short centered real interval with integral finite coordinates, all actual triples are on agreement lines. The product of the three intensities there is positive.
* In a union of three small rectangles of real coordinates and labels, again with integral finite coordinates, the intensity of ordered triples **outside** the lines strictly exceeds the cube of the intensity of the union.

Thus a general domination by the product measure fails. The example is an arithmetic progression, so there is substantial additive structure. It does not falsify domination for a common centered interval or for lists avoiding short progressions.

## 1. The speed list and the limit

Take $`D=N!`$, $`A=D N^4+1`$ and speeds

```math
v_k=A+Dk,\qquad 1\le k\le N.
```

Use $`A`$ as the speed scale, with supplementary label $`y=k/N`$. The scaled speeds tend uniformly to one. For every fixed prime the speed tags converge uniformly to one. Distinct speeds have gcd dividing $`k-j`$ since they are coprime to $`D`$. In particular all pair heights divided by $`N`$ tend to infinity. The [cluster pair theorem](../cluster-pairs/README.md) and [root construction](../cluster-pairs/process.md) apply. In the limit the finite shears are ordinary translations. On integral finite marks, the expected number of coincident root pairs of different speeds in a fixed real window tends to zero, by summing $`O_T(\gcd(v_k,v_j)/(NA))`$ over $`k\ne j`$. For each speed at most one root can occur there. Hence the ordinary count has bounded second moment by the pair bound, and the limiting intensity is $`ds\,da\,dy`$ on $`y\in[0,1]`$ with no coincident roots. By dilation the same conclusions hold throughout the finite-coordinate space.

For uniform $`t`$ modulo one, write $`At=a_0+\alpha`$ and $`Dt=b_0+\beta`$ with integer parts $`a_0,b_0`$. An ordinary root at label $`k`$ has numerator $`a_0+k b_0+n_k`$ and error

```math
e_k=N(\alpha+k\beta-n_k).
```

Its real coordinate is $`s_k=A e_k/v_k`$. Conditionally on $`\beta`$, $`\alpha`$ is uniform on a rotated mesh of step $`1/D`$ since $`(D,A)=1`$. We can couple to uniform independent $`\alpha',\beta`$ with a change of at most $`1/D`$ modulo one in $`\alpha`$. Correlate the choices of lifts accordingly. Then each error changes by at most $`N/D`$. On bounded error windows the difference $`s_k-e_k`$ is $`o(1)`$ uniformly. For any fixed finite collection of tests with interval boundaries the probability of any hit crossing an error boundary tends to zero, by the first moment of the independent system. In lower bounds using strict interior windows one can just use the uniform error bound.

For three labels $`k_1<k_2<k_3`$ write $`a=k_2-k_1`$ and $`b=k_3-k_1`$. Their integer

```math
\Delta=a(n_{k_3}-n_{k_1})-b(n_{k_2}-n_{k_1})
  =\frac bN\big(e_{k_2}-(1-a/b)e_{k_1}-(a/b)e_{k_3}\big) \tag{1}
```

is unchanged on using the original numerators, and also under the coupling with corresponding lifts. At each prime $`p\le N`$, common agreement implies $`p\mid\Delta`$, since all speeds are $`1\bmod p`$.

## 2. A short interval

Suppose $`|s|<T`$ with $`T<1/2`$. For large $`N`$ every triple there has $`|\Delta|<1`$, hence $`\Delta=0`$. The integral points $`(k_i,n_{k_i})`$ are collinear. Every integral point of their line segment is another root in, say, $`|s|<1`$ by convexity in the $`(k,e)`$ coordinates.
If the larger count is at most $`K`$, the three difference vectors are multiples, with nonzero multipliers of absolute value at most $`K`$, of a single primitive integral vector. This remains true after adding $`a_0+k b_0`$ to the second coordinates. Hence all three agreement tests coincide for $`K<p\le N`$, as they just test divisibility of the respective numerator differences.

Pass first on any fixed finite collection of primes above $`K`$ and then exhaust. The probability of a larger count above $`K`$ tends to zero uniformly as $`K`$ increases, by its first moment. Therefore all actual triples in the short interval have pair agreement sets equal outside finite sets in the limit. In particular they are on [the lines of prime agreement](lines.md).

## 3. Three rectangles

Use the label targets $`y_1=1/8`$, $`y_2=1/2`$, $`y_3=7/8`$. For fixed small $`\delta>0`$ take the three rectangles

```math
|y-y_i|<\delta,\qquad |s-r_i|<20\delta,\qquad
r_1=r_3=0,\qquad r_2=4/3.
```

The union with the integral finite window has intensity $`240\delta^2`$. Fix label triples in the three indicated intervals with $`(a,b)=1`$.

In the independent system of §1 the two phases at $`k_1,k_3`$ are independent uniform, by the integral change of coordinates of determinant $`b`$. Given those phases, the $`b`$ lifts of $`\beta`$ are equally likely and give equally spaced middle phases, since $`(a,b)=1`$. Thus with probability

```math
(2\delta/N)^2\,/b
```

the endpoint errors have absolute value less than $`\delta`$ and the middle error is the convex combination in (1) plus $`N/b`$. More explicitly, conditioned on the endpoint errors, $`\beta`$ is determined modulo $`1/b`$. The integer $`n_{k_3}-n_{k_1}`$ then runs uniformly through the residues modulo $`b`$. Exactly one of them gives $`a(n_{k_3}-n_{k_1})\equiv1\bmod b`$, as required for $`\Delta=1`$.
Here $`b/N=3/4+O(2\delta)`$, so all three errors are strictly inside the rectangles even after the perturbations of §1 for large $`N`$. There are $`\gg\delta^3 N^3`$ such coprime label triples, with an absolute implied constant as $`N\to\infty`$ at fixed $`\delta`$. For each $`k_1`$ the remaining two labels vary in intervals of length $`2\delta N`$. Exclude common prime divisors of $`a,b`$ with the upper bound

```math
\sum_{\ell=2}^N (2\delta N/\ell+1)^2
  \le (2\delta N)^2\sum_{\ell=2}^\infty\ell^{-2}
  +O(N\log N),
```

where $`\sum_{\ell\ge2}\ell^{-2}<1`$.

There is no loss of third mass in passing these triples to the limit. Indeed whenever a triple with $`|\Delta|=1`$ is present, the two difference vectors of its $`(k,n_k)`$ points are an integral basis. The affine map to $`(k/N,e_k)`$ has absolute Jacobian one. Any other point with $`|s|\le2`$ has bounded coordinates relative to this basis and origin at the first point, by the determinant formula for the coefficients. These coefficients are integers, so the total number of points in this larger window is bounded by an absolute constant $`K_0`$. Also no two of the three chosen centers can coincide when $`N`$ is large. A nontrivial shared denominator would force a nontrivial common divisor of their two speeds, which is impossible since every prime factor of $`k_i-k_j`$ divides $`D`$. A shared integer center would give errors at the third speed within $`o(1)`$ of those at the first two, contradicting $`|\Delta|=1`$.

At any fixed finite set of primes count ordered triples passing the corresponding rectangle tests at distinct positions and having no common prime in this set. Cap the count by $`K_0^3`$. The observations converge in distribution by the root limit, since the prime tests are compact open and real and label boundaries have zero intensity. For large $`N`$ every selected triple above is counted below this cap. Thus the limiting expectation is at least $`c\delta^5`$ for an absolute $`c>0`$. Now exhaust the primes by bounded convergence. The same lower bound holds for triples with no common prime at all, which are outside the agreement lines. For small enough $`\delta`$ it exceeds $`(240\delta^2)^3`$.

## 4. The common centered interval behaves differently

For a common centered error interval $`[-T,T]`$ the contribution from $`\Delta\ne0`$ for each given ordered choice of distinct labels in the independent model is at most $`(2T/N)^3`$. To see this order the labels as before, let $`g=(a,b)`$, and write $`d=Ng/b`$. Conditional on the two endpoint errors, uniform and independent on $`[-T,T]`$ given that both hit, the possible middle errors are their convex combination $`W`$ plus integer multiples $`jd`$, each available shift within the interval having probability $`g/b`$ when $`N>2T`$. A nonzero determinant requires $`j\ne0`$. With

```math
f(u)=\Pr\{|W+u|\le T\},
```

we have $`f`$ even and nonincreasing for $`u\ge0`$, since $`W`$ is symmetric in $`[-T,T]`$. Thus

```math
\frac gb \sum_{j\ne0}f(jd)
  \le \frac1N\int_{\mathbb R}f(u)\,du
  =\frac{2T}N.
```

Multiply by the endpoint probabilities to get the claim.

This also bounds the limiting ordered count outside the lines by $`(2T)^3`$. In the limiting process (1) with $`e_i`$ replaced by $`s_i`$ and $`a/N,b/N`$ by the corresponding label differences is integer valued by convergence. Distinct points have distinct labels almost surely by the pair law. The interpolation proof of §2 applies to every triple with $`\Delta=0`$, using a fixed larger real window, so every such triple lies on a line. To bound the remainder, truncate the count and require $`|\Delta|>1/2`$ by the continuous expression. Use the independent system upper bound just proved with any fixed slightly enlarged $`T`$, by the uniform perturbation bound. Then remove the enlargement and the cap. This distinction is why the example leaves a common-window upper bound open.
