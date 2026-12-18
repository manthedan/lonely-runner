# A translated progression with one growing relation

[Main results and proof index](README.md)

## 1. A frame formula

Use one step and one offset in the [moving-frame convention](../ray-colors/README.md#1-setup). Divide the two integers by their common gcd, which preserves the unweighted phase law. Write them as $`A,B`$, with $`A>0`$ and $`\gcd(A,B)=1`$, and assume

```math
Q=\max(A,|B|/N)\to\infty,\qquad Q=o(N). \tag{1}
```

An initial negative step may be corrected by reversing the time parameter for this unweighted law. At principal level $`m`$ the phases $`(\theta,\phi)`$ are uniform on

```math
A\phi-B\theta=0\bmod m.
```

Indeed they are $`(At,Bt)\bmod m`$ for $`t`$ uniform modulo $`m`$. The first phase is uniform and the second has $`A`$ equiprobable lifts at each first phase.

In one compact frame chart write a representative as

```math
\begin{pmatrix}1/N&0&0\\ N\theta&N&N\phi\\0&0&1\end{pmatrix}
\begin{pmatrix}x&y&z\\a&b&e\\0&0&1\end{pmatrix}
  =\begin{pmatrix}X&Y&Z\\U&V&W\\0&0&1\end{pmatrix},
```

where the middle matrix is integral of determinant one and congruent to the identity modulo $`m`$. Thus $`(X,Y,Z)=(x,y,z)/N`$ and the horizontal index at a column $`v`$ is $`T v`$ for $`T=(x,y,z)`$. Let $`F`$ be a fixed continuous frame weight compactly supported in the chart. It may be extended to a continuous compactly supported function of the six entries. For $`q=(q_1,q_2)`$ put

```math
\lambda=q/Q,\qquad \alpha=A/Q,\qquad \beta=B/(NQ).
```

The unweighted expectation of $`F`$ times any bounded function $`b_N(T)`$ of the indices is

```math
\frac1{m N^2 Q}
\sum_{T,q} b_N(T)\,\Psi(X,Y,Z,\lambda;\alpha), \tag{2}
```

where the sum is over integers subject to

```math
\begin{aligned}
  &T\equiv(1,0,0)\bmod m,\quad q\equiv(B,0)\bmod m,\quad (x,y)=1,\\
  &q_1x+q_2 y-A z=B,
\end{aligned} \tag{3}
```

using $`(x,y)=1`$ for coprimality. The weight is the affine section

```math
\Psi=
  \int F\begin{pmatrix}X&Y&Z\\ U&V&W\\0&0&1\end{pmatrix}
\delta(XV-YU-1)\,
\delta(\lambda_1 U+\lambda_2 V-\alpha W)\,dU\,dV\,dW. \tag{4}
```

Here delta denotes Euclidean measure on the section divided by the volume of the parallelogram of the two constraint rows.

Indeed choose any completion $`a,b`$ and first phase. Then

```math
\begin{pmatrix}x&y\\a&b\end{pmatrix}
\binom{q_1}{q_2}
  =\binom{B+A z}{A\phi-B\theta+A e}
```

parametrizes exactly the integer pairs in (3) as $`\phi`$ ranges over its $`A`$ choices and $`e`$ over $`m\mathbb Z`$. The second coordinate on the right ranges bijectively over $`m\mathbb Z`$. This gives $`A W=q_1 U+q_2 V`$. The sum over completions and integration in $`\theta`$ give the ordinary [linear unfolding](../ray-colors/frames.md#2-unfolding-a-chart) with prefactor $`1/(m N^2)`$ and measure $`\delta(XV-YU-1)dU\,dV`$. The lift probability $`1/A`$ and integration at $`W=(q_1 U+q_2 V)/A`$ give $`Q^{-1}\delta(\lambda_1 U+\lambda_2 V-\alpha W)dW`$. This proves (2).

On the support we have $`|(X,Y)|\gg_F 1`$ and $`|\lambda|\ll_F 1`$, since

```math
\begin{pmatrix}X&Y\\ U&V\end{pmatrix}\lambda^T
  =\binom{\beta+\alpha Z}{\alpha W}
```

and the matrix has determinant one. The squared volume of the two constraint rows is

```math
(\beta+\alpha Z)^2+\alpha^2(X^2+Y^2),
```

uniformly bounded below since $`\max(\alpha,|\beta|)=1`$. Thus we may insert compact cutoffs to the stated bounds and to a positive lower bound on that volume, all identically one where needed. Formula (4) then has a continuous compactly supported extension to all arguments, by solving in two coordinates on a finite set of charts. The modulus of continuity as a function of $`T/N`$ is uniform in all $`q,Q,A,B`$ under consideration.

## 2. Counts and single forms

We need several estimates for (2), including after dropping primitivity of $`(x,y)`$ while retaining the equation.

* For each $`q`$ with $`|q|\ll Q`$ write $`v_q=(q_1,q_2,-A)`$. On a nonempty affine class $`T v_q=B`$ this is a primitive column, since $`\gcd(A,B)=1`$. Here we regard tuples appearing as arguments of $`T`$ as columns. On the support $`|v_q|\asymp Q`$, by (3) if $`|B|/N=Q`$. There are $`O(N^2/Q)`$ possibilities for $`T`$ on this support, also after fixed bounded enlargement of its box for a fixed such $`q`$. Solve for the variable at a largest coordinate. Modulo this coordinate the other two variables meet a single congruence of the full index, and completing the residue boxes costs a bounded factor since $`Q=o(N)`$.
* For fixed $`T`$ in the support, a solution requires $`\gcd(x,y,A)=1`$. The possible $`q`$ lie in a strip of length $`O(Q)`$ and width $`O(A)`$ because $`|(x,y)|\gg N`$. More precisely this estimate applies already with $`x,y`$ fixed and $`|z|\ll N`$ free. Cover the strip by $`O(Q/A)`$ squares of side $`A`$. The congruence $`x q_1+yq_2=B\bmod A`$ admits $`O(A)`$ pairs per square by the gcd condition, and $`z`$ is then determined. Thus the number of triples $`(q_1,q_2,z)`$ at each fixed $`x,y`$ is $`O(Q)`$. Consequently testing primitivity of $`(x,y)`$ only through a fixed prime cutoff $`P`$ costs $`O(1/P)`$ after normalization. Indeed for $`d>P`$, nonzero pairs $`(x,y)`$ both divisible by $`d`$ in the box number $`O((N/d)^2)`$, and $`d\ll N`$. This also gives weight $`O(1/N)`$ per value of every nonzero linear form in $`x,y`$ alone.
* For a fixed integral column $`u=(u_1,u_2,u_3)`$ with $`u_3\ne0`$, outside an arbitrarily small proportion of the $`q`$ box we have

```math
|v_q\times u|\asymp Q,\qquad \gcd(v_q\times u)\ll1. \tag{5}
```

The first two components of the cross product are affine forms in separate coordinates with slopes $`\pm u_3`$. This bounds the exceptional proportion for the length. Each nonzero such pair with gcd exceeding $`D`$ occurs among $`O(\sum_{d>D}(Q/d)^2)`$ possibilities by counting multiples in a fixed multiple of the $`Q`$ box. The zero pair has at most one preimage. This proves (5). At good $`q`$, the number of $`T`$ on the fixed affine class with $`Tu`$ prescribed is $`O(N/Q)`$ since they lie on an integral line of primitive step $`(v_q\times u)/\gcd(v_q\times u)`$ up to sign.

These estimates allow replacement of the structured part of any one color by a fixed-complexity nilmanifold approximation in unweighted $`L^2`$, with errors tending to zero as in [the original approximation](../ray-colors/colors.md#2-approximation-on-the-box). Indeed the bad $`q`$ have arbitrarily small total mass by the first count. The last count summed over $`O(Q^2)`$ good $`q`$ gives normalized weight $`O(1/N)`$ per value, with constants fixed before the approximation accuracy. All estimates also apply to fixed rational columns by clearing denominators.

## 3. An isolated residual on an affine column

Suppose a bounded chart product has a distinguished residual $`r_N(Tu/b_0)`$ with integral argument, $`u_3\ne0`$, $`b_0`$ a fixed positive integer, and no other proportional column. We prove that its unweighted expectation tends to zero. Only this distinguished function needs the orthogonality property from the [color decomposition](../ray-colors/colors.md#2-approximation-on-the-box). All other functions can be arbitrary bounded functions of their own indices.

Use §2, fixing the exceptional proportion and the prime cutoff. Keep good $`q`$, and split $`T`$ into fixed residue classes at a common modulus $`l`$ including all integrality restrictions. Write the other color arguments as $`Tv_j`$ with nonzero integer columns after incorporating fixed denominators into the functions. Add dummy constant factors on nonproportional forms if necessary so there are at least two $`v_j`$. Scale the functions by fixed factors to have modulus at most one. The continuous weight in (4) can be split into four nonnegative bounded ones using real and imaginary parts.

For the factor at $`v_j`$ translate $`T`$ by the transpose of

```math
l b_0 n\,(v_q\times v_j),\qquad
n\in[\rho N/Q]_\pm,
```

with $`\rho>0`$ fixed small. This preserves the affine class, residue conditions and that factor. The distinguished argument changes by

```math
n\, d_j(q),\qquad d_j(q)=l u\cdot(v_q\times v_j).
```

Each $`d_j`$ has a fixed nonzero linear part in $`q_1,q_2`$. Indeed if the first two entries of $`v_j\times u`$ vanished, $`u_3\ne0`$ would force proportionality. The constant part is $`O(Q)`$. The perturbation of $`T/N`$ is $`O(\rho)`$.

Use [the weighted Cauchy–Schwarz argument](../single-kernel/colors.md#2-the-affine-sum) at fixed $`q`$, normalizing by $`N^2/Q`$. The first count of §2 controls the enlarged box uniformly. At each step return the weight to its original argument with error bounded by the fixed modulus at $`O(\rho)`$. The terminal cube averages at each base value are nonnegative. By the final count of §2 the $`2^s`$ power of the normalized absolute sum, for $`s`$ other forms, is therefore bounded by a fixed multiple of

```math
{\mathcal{B}}\big(r_N;(d_j(q)[\rho N/Q]_\pm)_{j=1}^s\big)
  +o_{\rho\to0}(1),
```

using the notation of [the bilinear estimate](averages.md#1-a-one-dimensional-estimate). The error is uniform in $`N,q`$ after the fixed goodness and sieve choices. Average over $`q`$ using nonnegativity to include the full coefficient box, and apply (1) of that estimate since $`Q\to\infty`$ and $`N/Q\to\infty`$. Then decrease $`\rho`$, increase the prime cutoff and decrease the exceptional proportion. This proves cancellation on an isolated affine line, without any assumption on the linear colors.
