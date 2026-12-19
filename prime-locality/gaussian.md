# Independent Gaussian input

[Results](README.md) · [Products](products.md)

## 1. Conditional intensity

Let $`B`$ be any stationary background as in [the Poisson statement](poisson.md#1-conditional-prediction) and replace the Poisson input by Gaussian white noise $`W`$ on $`G`$, independent of $`B`$. Thus $`W(g)`$ are jointly centered Gaussian and $`\mathbb E W(g)W(h)=\int gh`$ for real tests in $`L^2(G)`$. Use the usual induced action on tests and assume joint invariance including the output $`X`$. As before $`X`$ is a nonnegative random measure of finite intensity satisfying [the variance bound (5)](marks.md#1-hypotheses).

Then

```math
\mathbb E[X\mid B,W]=\mathbb E[X\mid B]. \tag{12}
```

In particular any such output determined by the background and this extra noise is determined by the background alone.

For the proof take $`k\ge2`$ independent copies $`W_1,\ldots,W_k`$ independent of $`B`$, put $`W=k^{-1/2}\sum_i W_i`$, and sample $`X`$ given $`B,W`$ according to the original law. The resulting law is invariant by uniqueness of conditional laws, since the sum construction commutes with the actions. Gaussian fields here can be specified on a countable orthonormal basis, with other linear tests obtained by mean square limits. Invariance under each fixed transformation suffices.

For a real unit vector $`g`$ in $`L^2(G)`$ put $`S=W(g)`$ and $`S_i=W_i(g)`$. By [product orthogonality](products.md#3-orthogonality-to-products) for these independent fields, any bounded $`u`$ and any bounded compactly supported test $`f`$,

```math
\mathbb E\left[X(f)u(B)\prod_{i=1}^k S_i\right]=0.
```

Given $`W`$, the $`S_i`$ have mean $`S/\sqrt k`$ and covariance entries $`\delta_{ij}-1/k`$. Indeed their residuals from these means are Gaussian and orthogonal to every linear test of $`W`$. Thus

```math
\mathbb E\left[\prod_i e^{t_i S_i-t_i^2/2}\mid W\right]
  =\exp\!\left(\frac{\sum_i t_i}{\sqrt k}S
  -\frac{(\sum_i t_i)^2}{2k}\right).
```

The coefficient of $`\prod_i t_i`$ gives

```math
\mathbb E\left[\prod_i S_i\mid W\right]
  =k^{-k/2} H_k(S),
```

where $`H_k`$ is specified by $`\exp(tS-t^2/2)=\sum_k H_k(S)t^k/k!`$. Our conditional construction now gives $`\mathbb E[X(f)u(B)H_k(S)]=0`$.

For each fixed $`f,g`$, the conditional expectation of $`X(f)`$ given $`B,S`$ is therefore affine in $`S`$ for almost every background. To check this, subtract the linear combination of $`1,S`$ with the correct conditional zeroth and first moments. All Hermite moments of the remainder vanish, since the higher polynomials are orthogonal to $`1,S`$ by the defining exponential formula. Hence all polynomial moments vanish. A square integrable density relative to the Gaussian measure has an entire Laplace transform by Cauchy–Schwarz, so its vanishing moments imply zero by Fourier uniqueness.

For nonnegative $`f`$ the affine expression must be nonnegative, forcing it to be constant in $`S`$. Every linear test is available, so the same identity holds given the whole field by testing characteristic functions of finite lists and exhausting a countable basis. This proves (12).


## 2. Several kinds of input

Suppose an equivariant factor with the same nonnegativity and variance hypotheses uses independent Gaussian noise, independent Poisson data with individual marks, and independent variables at points of a background process of finite local second moments. Assume the noises are mutually independent and independent of the background in the indicated conditional sense.

Use (12) first with all other data in the background to eliminate the Gaussian input. Then use [the Poisson theorem](poisson.md#1-conditional-prediction) with the attached variables still available. Finally the [attached variables theorem](marks.md#1-hypotheses) with Poisson data still available makes the output off the background points independent of the attached variables as a function, and confines their effects to their own points. Almost surely the Poisson points are disjoint from all background points. Thus off these two sets the output is determined by the original background alone, by conditional independence. At a background point only its own attached variable is additionally available and at a Poisson point only its location and own mark. For the latter conclusion, use insertion as in the Poisson proof and integrate out the attached variables.

In particular without an initial background point process or any other background data, a simple output can only be an independent thinning by a fixed test of the Poisson marks. It cannot give a hard interval cover with bounded lengths in the ordinary gate. There is positive probability of no Poisson point in any fixed bounded interval with finite coordinates in $`K`$.
