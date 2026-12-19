# From marked hits to the tensor equation

Use the [hypotheses of the product theorem](README.md#1-product-upper-bound). Shrink $`\delta`$ below $`.01`$ if necessary. Split the products into at most three families, each with the same position opposite two large steps. Work throughout with one family, retaining the original scores and caps, and call that position 1. Write $`\lesssim`$ for bounds up to $`N^{o(1)}`$.

## 1. Preparations and a pair bound

At any two original labels $`w_i,w_j`$ let

```math
R=\frac{\max(w_i,w_j)}{N(w_i,w_j)},\qquad
D=\frac{|w_i n_j-w_j n_i|}{(w_i,w_j)}
```

for numerators $`n_i,n_j`$ of hits with distinct centers. Then $`1\le D\le2C_0 R`$. The probability at any fixed $`D`$ is $`O_{C_0}(1/(N^2 R))`$. Indeed for either sign the center pairs have $`(w_i,w_j)`$ lifts on the circle, each with possible intersection length at most $`2C_0/(N\max(w_i,w_j))`$. Thus the probability of distinct-center hits at this pair is $`O_{C_0}(N^{-2})`$ uniformly without any label height bound.

Choose a subpower $`B_0\to\infty`$ at least the square of one plus the number of products. Remove inner indices $`u<N/B_0`$ in every grid $`G a_i[1,N^{1+o(1)}]`$. The cap at that position and any other, with the pair bound, makes the total cost $`o(1)`$. Split the remaining lists into dyadic bands, still with subpower many disjoint products. Each original label in one product is $`w_i=G a_i u_i`$, with $`u_i\in(N h_i/2,N h_i]`$, $`h_i^{\pm1}\lesssim1`$.

For each product define

```math
z=(\log N)^{1-1/\sqrt{\log\log N}},\qquad
k_p=\lceil2\log\log N/\log p\rceil.
```

Remove from $`G`$ the first $`k_p`$ powers of each prime $`p\le z`$, or all available powers if fewer, leaving $`G_0`$. This changes $`G`$ by at most $`\exp(O(z\log\log N))=N^{o(1)}`$. Discard the event that any hit in any original list uses $`w,n`$ with $`p^{k_p}`$ dividing both, for some $`p\le z`$. Its probability is $`O_{C_0}(z/(\log N)^2)=o(1)`$ by first moments, so uniform integrability gives negligible cost. When $`G=1`$ throughout take $`G_0=1`$ and discard no event.

In a given product put $`v_i=w_i/G_0=a_i' u_i`$ with $`a_i'=a_i G/G_0`$. The grid size and gcd hypotheses persist up to subpowers. For some common $`L_0=N^{o(1)}`$, we can discard all triples with $`(v_i,v_j)>L_0`$ at any pair. To see this let $`T=N^{o(1)}`$ tend to infinity dominating the number of products, all $`h_i^{\pm1}`$, the divided step gcds, and divisor counts of all divided labels and steps. Take $`L_0=T^{20}`$.

If a divisor $`D>L_0`$ of $`v_i`$ divides $`v_j`$ with $`D/(D,a'_j)>T^{10}`$, then $`u_j`$ has at most $`N T^{-9}`$ choices per divisor. Otherwise some divisor of $`a'_j`$ larger than $`T^{10}`$ divides $`a'_i u_i`$, restricting $`u_i`$ to at most $`N T^{-8}`$ choices per such divisor. By the two divisor counts there are $`O(N^2 T^{-6})`$ exceptional pairs per product. The pair bound and the fixed cap give a total loss $`o(1)`$.

## 2. Prime weighting on one opposite pair

Use one common window

```math
N^\gamma\le\pi\le N^{\gamma'},\qquad
0<\gamma<\gamma'<\delta/10^5,
```

omitting primes dividing any of the $`a_i'`$ of the products. This deletes subpower many primes of total reciprocal mass $`o(1)`$ by the polynomial bound on the divided steps. Let $`L=\sum_\pi 1/\pi`$, so $`L\to\log(\gamma'/\gamma)`$ by the prime harmonic sum. Put

```math
\Omega(D)=\frac1L\sum_{\pi\mid D}1.
```

The sum uses only the remaining primes. Apply this with $`D`$ of §1 on positions $`2,3`$. On retained triples $`R\gtrsim H`$ because the two divided steps are large, the bands have subpower factors and $`(v_2,v_3)\le L_0`$.

For a uniform integer in $`[1,\lfloor2 C_0 R\rfloor]`$ the prime count in $`\Omega`$ has mean $`L+o(1)`$ and variance at most $`L+o(1)`$ by counting multiples of one prime and two distinct primes, since $`N^{2\gamma'}/R=o(1)`$. Cauchy with the fixed-$`D`$ pair bound gives

```math
\mathbb E\big[\mathbf1_{\text{distinct-center pair hits}}(1-\Omega(D))_+\big]
  \ll_{C_0} N^{-2}(1/\sqrt L+o(1)).
```

The same weight applies to an original pair throughout the family. Therefore by the global cap, replacing the remaining score by $`\Omega(D)`$ times that score incurs total positive deficit at most

```math
O(1/\sqrt L)+o(1), \tag{1}
```

with the constant independent of the window. This argument precedes any individual changes of time.

## 3. Projection to bounded heights

For each product take $`x=G_0 t\bmod1`$, so $`t=(x+j)/G_0`$ for uniform $`j\bmod G_0`$. Write $`m_i=n_i-v_i j`$. The projected windows use $`N(v_i x-m_i)\in I_{i,w_i}`$, and the corresponding marks are

```math
\bar p_{i,v_i}((v_i,m_i))=
  \mathbb E_j\,p_{i,w_i}((w_i,m_i+v_i j)).
```

These depend only on $`(v_i,m_i)`$ and are decreasing in divisibility order. Indeed at any prime, the numerator valuation below the exponent in $`v_i`$ is fixed. Upon reaching that exponent any further powers follow the uniform divisibility law up to the exponent in $`w_i`$. The prime coordinates are independent. The mean over $`m_i\bmod v_i`$ is the original mean over $`n_i\bmod w_i`$.

Original centers are distinct if and only if projected centers are distinct, since $`m_i/v_i=G_0 n_i/w_i-j`$ on a common real lift. The normalized determinant $`D`$ of §1 also remains unchanged. For distinct centers, the expectation over the common $`j`$ of the score off the discarded event is at most

```math
(1+o(1))\prod_i\bar p_{i,v_i}((v_i,m_i))
```

uniformly. We prove this directly.

At each $`p\le z`$ dividing $`G_0`$, all $`v_i`$ are divisible by $`p^{k_p}`$. For these three positions the exclusion in §1 is fixed on the lifts. If it holds at one of them the score is zero. Otherwise the local valuations are all fixed. We may ignore all exclusions from other labels for this upper bound.

At a larger prime $`p\mid G_0`$ hold the other prime coordinates fixed. Each mark is constant or takes its maximum off one residue of $`j\bmod p`$. This follows by testing the first additional divisibility above the exponent of $`p`$ in $`v_i`$. The exceptional residues are distinct unless

```math
p\mid \Delta_{i k}=v_i m_k-v_k m_i
```

for some pair, as is seen by comparing the two affine forms after dividing out the respective $`p`$-parts of $`v_i,v_k`$.

When exceptional residues are disjoint, the mean of the product is at most the product of the three means. Indeed after dividing out the maxima, unless some maximum is zero, write each factor as one minus a decrease in $`[0,1]`$. The product mean is one minus the sum of the mean decreases, bounded by the product of one minus each of them. Otherwise the comparison loses at most $`(1-1/p)^{-3}`$ by the bound on the measure attaining the maximum. Apply these inequalities successively by the Chinese remainder theorem, as averaging preserves monotonicity in the remaining prime coordinates. The determinants $`\Delta_{ik}`$ are nonzero and polynomially bounded. The sum of reciprocals of their prime divisors above $`z`$ is $`o(1)`$, by the prime harmonic sum up to $`\log N`$ and the $`O(\log N/\log\log N)`$ bound on the number above $`\log N`$. This proves the uniform loss claim, regardless of the size of $`G_0`$.

Write $`\mathbf m`$ for the projected numerators and $`g=(v_1,v_2,v_3)`$. We may now replace $`\Omega(D)`$ by $`\Omega(|A^0_1|)`$ with

```math
\mathbf A^0=(\mathbf v/g)\times\mathbf m.
```

This only enlarges the weight since $`|A^0_1|=D(v_2,v_3)/g`$. After bounding the score by the projected product we can drop all pair gcd restrictions, retaining just $`g\le L_0`$. The resulting estimate uses no caps after projection.

## 4. Divisor expansion

Take a common subpower $`B\to\infty`$ dominating $`L_0`$, the number of products, all $`h_i^{\pm1}`$, $`H/a_i'`$ for $`i=2,3`$, every $`a_i'/H`$, every step gcd and all divided label divisor counts. It suffices to prove the bound with error $`O(B^{-2})`$ per product. For this calculation take the projected marks to be zero-one. The general case follows by independent thresholding in the three roles with uniform thresholds and integration, since the weight and the upper bound by products are linear in each role separately.

For one label $`v`$ abbreviate its mark by $`p_v`$. Use the majorant

```math
M_v(m)=\left(\sum_{\substack{d\mid(v,m)\\d\le B^{12}}}
(\mu_{\mathrm{ar}}*p_v)(d)\right)^2
  =\sum_{\substack{b\mid(v,m)\\b\le B^{24}}} c_v(b).
```

Here $`\mu_{\mathrm{ar}}`$ is the Möbius function and $`*`$ is divisor convolution. At an accepted hit every divisor of $`(v,m)`$ has value one by monotonicity, so the truncated convolution sums to one. This proves the majorization. Also

```math
\sum_b |c_v(b)|\le B^4,\qquad
\sum_b c_v(b)/b=\mathbb E_{m\bmod v}p_v((m,v))+O(B^{-7}). \tag{2}
```

Indeed each convolution coefficient has magnitude at most $`B`$ and at most $`B`$ terms occur before squaring. The truncated square agrees with the mark unless $`(v,m)>B^{12}`$, a condition of probability at most $`B^{-11}`$ by the divisor bound.

Take nonnegative smooth functions $`\chi_{i,v}`$ majorizing the interval indicators with integral excess $`O(B^{-4})`$, sup norm one and derivatives of fixed order $`j`$ bounded by $`O_j(B^{4j})`$. We may use only $`O_{C_0}(B^8)`$ functions by rounding endpoints outwards to a regular grid of spacing $`B^{-4}`$, then smoothing each enlarged interval.

Expand the three $`M_v`$. For fixed $`b_i`$ and $`g`$ put

```math
v'_i=v_i/b_i,\qquad g'=(v'_1,v'_2,v'_3),\qquad
w'_i=v'_i/g',\qquad m_i=b_i r_i.
```

The $`w'_i`$ are primitive as a triple. The new tests are
$`\chi_{i,v_i}(b_i N(w'_i g' x-r_i))`$. Centers remain distinct under the change on the common lift. We have

```math
(\mathbf w'\times\mathbf r)_1
  =\frac{g}{g' b_2 b_3}A^0_1.
```

As $`g,g',b_i`$ are subpower, this rational prefactor is a unit at every window prime eventually. Thus the weight is exactly $`\Omega(|(\mathbf w'\times\mathbf r)_1|)`$. Replacing $`g' x`$ by uniform time leaves the integral unchanged by periodicity, including the weight.

Keep fixed choices of $`g'\mid g`$ and the smooth tests. Require both gcds exactly. After imposing individual divisibilities, enforce the remaining primitive triple conditions on $`\mathbf v/g`$ and $`\mathbf w'`$ independently as follows. At each prime choose uniformly an even-parity triple of bits and give each quotient divisible by the prime the corresponding factor equal to twice its bit. Each proper subset of the three bits is independent and unbiased and all three bits cannot be one together. Taking expectations gives exactly the desired indicators, and each realization is supported on primitive triples in both tests. Take independent choices at each prime and test, up to the largest divided label. Each realized weight is subpower since $`2^{\omega(v)}`$ is at most the divisor count of $`v`$.

The new labels retain the grid hypotheses with steps $`a_i'/(a_i',b_i g')`$, since each $`w'_i`$ has that factor and the inner bands change by subpowers. All primes in our window are coprime to the new steps. Use [the tensor equation](tensor.md#1-three-narrow-grids) with $`\delta/2`$ and with prime weights $`1/L`$ on each dyadic prime band, summing the conclusions. The exponent conditions hold since $`\gamma'<\delta/10^5`$. The common multiplicative factor in the main term sums to

```math
\sum_\pi\frac1{L\pi}=1.
```

There are only subpower many choices of all auxiliary parameters and the power saving is uniform by subsequence contradiction.

## 5. Geometry and errors

We recall the kernel for this application to make clear the normalizations. A numerator class $`\mathbf r`$ modulo $`\mathbb Z\mathbf w'`$ corresponds bijectively to

```math
\mathbf m=\mathbf w'\times\mathbf r,\qquad
\mathbf m\cdot\mathbf w'=0,\qquad\mathbf m\in\mathbb Z^3,
```

by primitivity of $`\mathbf w'`$. Indeed an integral $`\mathbf b`$ with $`\mathbf b\cdot\mathbf w'=1`$ gives an inverse via $`\mathbf r=\mathbf m\times\mathbf b`$. Distinct centers require all $`m_i\ne0`$. Here $`\mathbf m`$ is a new variable for the cross product, and the weight in §4 is precisely $`\Omega(|m_1|)`$.

Set $`\mathbf x=\mathbf w'/(NH)`$ and $`\mathbf y=\mathbf m/H`$. Unfolding the uniform time integral over the class gives $`K/(N^2 H)`$, where

```math
K(\mathbf x,\mathbf y)=\int_{\mathbb R}\prod_i
\chi_{i,v_i}\left(
  b_i\left(\frac{\mathbf x\times\mathbf y}{|\mathbf x|^2}
  +s\mathbf x\right)_i
\right)ds.
```

Indeed the orthogonal projection of $`N(\mathbf w' t-\mathbf r)`$ to $`\mathbf x^\perp`$ is $`\mathbf x\times\mathbf y/|\mathbf x|^2`$, and its coefficient along $`\mathbf x`$ varies at rate $`N^2H`$.

For clarity we may from the outset decrease or enlarge $`H`$ by a subpower factor so that the largest original $`a_i' h_i`$ equals $`H`$. Retain the same $`H`$ after divisions. Thus $`|\mathbf x|\le\sqrt3`$ and $`|\mathbf x|\gg B^{-25}`$ for all relevant labels, after increasing $`B`$ if needed. The kernel on $`\mathbf y\perp\mathbf x`$ vanishes outside a fixed compact set in $`\mathbf y`$ by the formula. Multiply by fixed smooth cutoffs in both vector variables, identically one on that support, and a cutoff supported on $`|\mathbf x|\gg B^{-25}`$ and identically one on the required range. The $`s`$ integration then has duration $`O(B^{25})`$, and first derivatives of this extension are bounded by $`O(B^{200})`$ by direct differentiation.

Approximate by a tensor partition of unity in all six coordinates with mesh $`B^{-1000}`$, sampling the extension at one point per piece. The uniform error is $`O(B^{-700})`$. The number of pieces and all fixed derivative bounds are subpower. Factors in $`\mathbf x`$ are individual label weights. To control the discrete error, apply the tensor equation first to a fixed nonnegative smooth tensor majorant of one on the compact support of the approximation and its error, with absolute coefficient weights and the same nonnegative prime weight. Its continuous cost summed over all choices is $`O(B^{25+12})`$ after averaging bits. Indeed the plane in fixed support has bounded area, (2) bounds the absolute mask sums, and each label triple and divisor choice specifies at most one of all the remaining choices. The discrete cost has the same bound up to power errors. Thus the tensor approximation errors total $`o(B^{-2})`$ in both terms, and the analytic power errors remain negligible even after summing all pieces.

By the Jacobian of the coordinate map defining $`K`$,

```math
\frac1{|\mathbf x|}\int_{\mathbf x^\perp} K(\mathbf x,\mathbf y)\,
d\mathcal H^2(\mathbf y)
  =\prod_i b_i^{-1}\int_{\mathbb R^3}
\prod_i\chi_{i,v_i}(z_i)\,d\mathbf z.
```

This no longer depends on $`g'`$ or the changed labels. Average the bits and sum the divisibility expansions back at fixed original labels. Each choice of mask divisors in (2) occurs with its full coefficient. The only remaining restriction is $`g\le L_0`$ on the divided labels. Drop it by nonnegativity since each $`\sum_b c_v(b)/b`$ is a mean of a square. Using (2) and the integral excess of the smooth tests gives the product upper bound to within $`O(B^{-2})`$.

Finally sum over products, allowing the common $`1+o(1)`$ from projection in §3. This loss is harmless since the products of the means have bounded sum by disjointness. The dyadic splits of each product add back its full product of means up to the omitted inner indices, which only enlarge the upper bound on restoration. The remaining loss is (1) in each of at most three families. Send the limiting reciprocal mass $`\log(\gamma'/\gamma)`$ to infinity **after** taking the upper limit in $`N`$. This proves the theorem.
