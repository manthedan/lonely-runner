# Marked hits on three grids

Use the grid hypotheses of [the tensor equation](trilinear.md#1-three-grids) on labels $`v_i`$, without any triple primitivity condition. Labels may carry different intervals $`I_{i,v}\subseteq[-C_0,C_0]`$ for fixed $`C_0`$, and marks $`p_{i,v}\in[0,1]`$ on divisors of $`v`$ decreasing in divisibility order. Let

```math
\mu_i=\frac1N\sum_v |I_{i,v}|
\mathbb E_{n\bmod v} p_{i,v}((n,v)).
```

A hit uses $`N(vt-n)\in I_{i,v}`$ and has center $`n/v`$, for $`t`$ uniform on the circle. Write $`g=(v_1,v_2,v_3)`$. On all triples with $`g\le L`$ where $`1\le L=H^{o(1)}`$, the expected sum of products of marks on hits at three distinct centers is

```math
\le \mu_1\mu_2\mu_3+o(1). \tag{1}
```

In this statement $`L`$ can be enlarged to dominate any fixed finite collection of subpowers. The error can be $`o(1/A)`$ for any prescribed $`1\le A=H^{o(1)}`$, uniformly in these intervals, marks and label lists. In particular products can be summed over any subpower number of choices of three lists. We may assume at most $`N`$ labels per list by bounded splitting if necessary.

## 1. Expansion

We take a new subpower $`B\to\infty`$ larger than $`A,L`$, all label divisor counts, all $`h_i^{\pm1},H/a_i`$ at the two large steps and all $`a_i/H`$. Increase it also to bound every step gcd. Assume first that the marks are zero-one. The general case follows by independent uniform thresholds in the three roles and integration.

Use [the divisibility majorant](../prime-window/transfer.md#1-a-divisibility-majorant)

```math
M_v(n)=\left(\sum_{\substack{d\mid(v,n)\\d\le B^{12}}}
(\mu_{\mathrm{ar}}*p_v)(d)\right)^2
  =\sum_{\substack{b\mid(v,n)\\b\le B^{24}}} c_v(b).
```

Here $`\mu_{\mathrm{ar}}`$ is the Möbius function, $`*`$ denotes divisor convolution, and the role index is suppressed. In a nonempty mask every divisor of an accepted gcd has value one, so the truncated convolution at that hit sums to one. Empty masks give zero. Thus $`M_v`$ majorizes the mark. As in the cited proof,

```math
\sum_b|c_v(b)|\le B^4,\qquad
\sum_b c_v(b)/b=\mathbb E_{n\bmod v}p_v((n,v))+O(B^{-7}). \tag{2}
```

Take nonnegative smooth functions $`\chi_{i,v}`$ majorizing the interval indicators with integral excess $`O(B^{-4})`$, sup norm one and derivatives of fixed order $`j`$ bounded by $`O_j(B^{4j})`$. We may use only $`O_{C_0}(B^8)`$ functions by rounding endpoints outwards to a regular grid of spacing $`B^{-4}`$, then smoothing each enlarged interval. Their integrals may depend on the label through this choice.

In the upper estimate expand the three $`M_v`$. For fixed $`b_i`$ and $`g`$ put

```math
v_i'=v_i/b_i,\qquad g'=(v_1',v_2',v_3'),\qquad
w_i=v_i'/g',\qquad n_i=b_i r_i.
```

The $`w_i`$ are primitive as a triple. The new tests are
$`\chi_{i,v_i}(b_iN(w_i g't-r_i))`$. Centers remain distinct under the change on the common lift. Replacing $`g't`$ by uniform time leaves the integral unchanged by periodicity.

Keep fixed choices of $`g'\mid g`$ and the smooth tests. Require both gcds exactly. After imposing the individual divisibilities, realize the two remaining primitive triple indicators by independent bit tests as in [Transfer §3](../prime-window/transfer.md#3-linear-restrictions). Explicitly at each prime choose uniformly an even-parity triple of bits and give each quotient divisible by the prime the corresponding factor equal to twice its bit. Each proper subset of the three bits is independent and unbiased, and all three bits cannot be one together. Taking expectations gives exactly the desired indicators and each realization is supported on primitive triples in both tests. Take independent choices at each prime and test, up to the largest label. Each individual weight is subpower since $`2^{\omega(v)}`$ is at most the divisor count of $`v`$.

The new labels retain the grid hypotheses with steps $`a_i/(a_i,b_i g')`$, as each $`w_i`$ has that factor and the new inner band differs from the old one by a subpower rescaling. We may thus use [the tensor equation](trilinear.md#1-three-grids) on each separated term. All parameters outside the label sums have subpower many choices.

## 2. Geometry

We recall the kernel for this application to make clear the normalizations. A numerator class $`\mathbf r`$ modulo $`\mathbb Z\mathbf w`$ corresponds bijectively to

```math
\mathbf m=\mathbf w\times\mathbf r,\qquad
\mathbf m\cdot\mathbf w=0,\qquad\mathbf m\in\mathbb Z^3,
```

by primitivity of $`\mathbf w`$. Indeed an integral $`\mathbf b`$ with $`\mathbf b\cdot\mathbf w=1`$ gives an inverse via $`\mathbf r=\mathbf m\times\mathbf b`$. Distinct centers require all $`m_i\ne0`$.

Set $`\mathbf x=\mathbf w/(NH)`$ and $`\mathbf y=\mathbf m/H`$. Unfolding the uniform time integral over the class gives $`K/(N^2 H)`$, where

```math
K(\mathbf x,\mathbf y)=\int_{\mathbb R}\prod_i
\chi_{i,v_i}\left(
  b_i\left(\frac{\mathbf x\times\mathbf y}{|\mathbf x|^2}
  +s\mathbf x\right)_i
\right)ds.
```

Indeed the orthogonal projection of $`N(\mathbf w t-\mathbf r)`$ to $`\mathbf x^\perp`$ is $`\mathbf x\times\mathbf y/|\mathbf x|^2`$, and its coefficient along $`\mathbf x`$ varies at rate $`N^2H`$.

For clarity we may from the outset decrease or enlarge $`H`$ by a subpower factor so that the largest original $`a_i h_i`$ equals $`H`$. Retain the same $`H`$ after divisions. Thus $`|\mathbf x|\le\sqrt3`$ and $`|\mathbf x|\gg B^{-25}`$ for all relevant labels, after increasing $`B`$ if needed. The kernel on $`\mathbf y\perp\mathbf x`$ vanishes outside a fixed compact set in $`\mathbf y`$ by the formula. Multiply by fixed smooth cutoffs in both vector variables, identically one on that support, and a cutoff supported on $`|\mathbf x|\gg B^{-25}`$ and identically one on the required range. The $`s`$ integration then has duration $`O(B^{25})`$, and first derivatives of this extension are bounded by $`O(B^{200})`$ by direct differentiation.

Approximate by a tensor partition of unity in all six coordinates with mesh $`B^{-1000}`$, sampling the extension at one point per piece. The uniform error is $`O(B^{-700})`$. The number of pieces and all fixed derivative bounds are subpower. Factors in $`\mathbf x`$ are individual label weights. To control the discrete error, apply the tensor equation first to a fixed nonnegative smooth tensor majorant of one on the compact support of the approximation and its error, with absolute coefficient weights. Its continuous cost summed over all choices is $`O(B^{25+12})`$ after averaging bits. Indeed the plane in fixed support has bounded area, (2) bounds the absolute mask sums, and each label triple and divisor choice specifies at most one of all the remaining choices. The discrete cost has the same bound up to power errors. Thus the tensor approximation errors total $`o(B^{-2})`$ in both terms, and the analytic power errors remain negligible even after summing all pieces.

By the Jacobian of the coordinate map defining $`K`$,

```math
\frac1{|\mathbf x|}\int_{\mathbf x^\perp} K(\mathbf x,\mathbf y)\,
d\mathcal H^2(\mathbf y)
  =\prod_i b_i^{-1}\int_{\mathbb R^3}
\prod_i\chi_{i,v_i}(z_i)\,d\mathbf z.
```

This no longer depends on $`g'`$ or the changed labels. Average the bits and sum the divisibility expansions back at fixed original labels. Each choice of mask divisors in (2) occurs with its full coefficient. The only remaining restriction is $`g\le L`$ on the original labels. Drop it by nonnegativity since each $`\sum_b c_v(b)/b`$ is a mean of a square. Using (2) and the integral excess of the smooth tests now proves (1).

## 3. Large common factors and pair caps

We give the version with simultaneous products and unrestricted common factors. Start with three lists of at most $`N`$ labels and marks as above, and scores as in [the main statement](README.md#1-marked-hits). Consider the specified union of disjoint triple products. Use only these products in this section.

We explain how to keep all errors uniform. First suppose in each product the labels already satisfy the hypotheses on $`v_i`$ above. The triple gcd cutoff in (1) costs $`o(1)`$ in the scored quantity after summing over products. Indeed put $`B_0=N^{o(1)}`$ tending to infinity and dominating the number of products, all the coordinate factors $`h_i`$, the pairwise step gcds, and all divisor counts in the lists. Take $`L=B_0^{20}`$. Even one pair with gcd greater than $`L`$ has at most $`O(N^2 B_0^{-6})`$ possibilities per product. To see this, some divisor $`D>L`$ of $`v_1`$ divides $`v_2`$. For $`D/(D,a_2)>B_0^{10}`$ there are at most $`N B_0^{-9}`$ choices of $`u_2`$ per such divisor. Otherwise a divisor of $`a_2`$ larger than $`B_0^{10}`$ divides $`a_1u_1`$, giving at most $`N B_0^{-8}`$ choices of $`u_1`$ per such divisor. These bounds suffice by the two divisor counts.

The probability of distinct-center hits at any fixed pair is $`O_{C_0}(N^{-2})`$ by [the interval comparison](../relative-grid/lifts.md#3-the-pair-calculation-on-the-projection) with denominators one. Thus these exceptional pairs cost $`o(1)`$ after summing the fixed pair cap. Now (1) with $`A=B_0`$ gives the product bound on the remaining scores.

In general the original labels in a product can have an arbitrary common multiplier $`G`$ relative to such grids. We work product by product with [the local product estimate](../relative-grid/lifts.md#2-the-local-product-estimate). We recall the details to keep track of the single exceptional event. Put

```math
z=(\log N)^{1-1/\sqrt{\log\log N}},\qquad
k_p=\lceil 2\log\log N/\log p\rceil.
```

For each $`p\le z`$ discard every time when some hit uses a label and a numerator both divisible by $`p^{k_p}`$. The event has total probability $`O_{C_0}(z/(\log N)^2)=o(1)`$ by first moments on the three original lists. Uniform integrability of their total score suffices to discard it.

For each product remove from $`G`$ the first $`k_p`$ powers of each $`p\le z`$, or all if fewer, leaving $`G_0`$. As $`G/G_0=N^{o(1)}`$, the labels divided by $`G_0`$ satisfy the grid hypotheses after a subpower increase of the steps. Call these divided labels $`v`$. Project onto $`x=G_0 t\bmod1`$. A hit on this circle uses $`N(vx-m)\in I`$. Conditional on $`x`$, its original numerator is $`m+vj`$ with $`j`$ uniform modulo $`G_0`$. The projected mark

```math
\bar p_v(m)=\mathbb E_j
p_{G_0v}((m+vj,G_0 v))
```

is decreasing in $`(v,m)`$ and preserves the mean. Distinct centers remain distinct on the common real lift.

By the cited estimate with denominators one, off the discarded event the projected score is bounded by $`(1+o(1))`$ times the product of the three projected marks, uniformly. Indeed at small primes still dividing $`G_0`$ all $`v`$ are divisible by $`p^{k_p}`$, so all valuations of interest are fixed or the hit is discarded. At larger primes, the exceptional first digits at which each mark can decrease are distinct except possibly at prime divisors of $`v_i m_j-v_j m_i`$. These nonzero integers are polynomially bounded, so the sum of reciprocals of their prime divisors larger than $`z`$ is uniformly $`o(1)`$. The factor $`1+o(1)`$ therefore applies once to the sum of all nonnegative product bounds.

The projected scores have the same pair caps for each product by averaging. We may divide out the uniform factor just obtained and apply the first case of this section. The single means are unchanged, so their products add to precisely the stated upper bound. No rate of uniform integrability or bound on $`G`$ is needed.
