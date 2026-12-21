# Rare large sums on shrinking strips in two dimensions

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We sample a rectangular array on the integer points whose projections onto the circle fall in an interval of length comparable to $`1/H`$. The array has vanishing normalized Fourier supremum, with no rate. We prove that sums comparable in magnitude to the expected number of points have probability little-oh of the reciprocal of that number. We allow both a uniform direction on the torus and an integer winding of the circle.

## 1. Statement

Use $`e(t)=\exp(2\pi i t)`$, $`\mathbb T=\mathbb R/\mathbb Z`$ with probability Haar measure, and $`\langle t\rangle\in[-1/2,1/2)`$ for centered fractional part. Suppose

```math
L_1\ge L_2,\quad N=L_1 L_2,\quad H\longrightarrow\infty,\qquad
H\le N^{1/2-\epsilon},\quad L_2\ge H^\eta \tag{1}
```

for fixed positive $`\epsilon,\eta`$. Let $`b(j)`$ be complex numbers of modulus at most one on the integer box $`|j_i|\le L_i`$. Suppose

```math
F(v)=\frac1N\sum_j b(j)e(j\cdot v),\qquad
  \sup_{v\in\mathbb T^2}|F(v)|=o(1). \tag{2}
```

Use either of these two laws for $`u`$.

* $`u`$ is uniform on $`\mathbb T^2`$.
* $`u=s t`$ for uniform $`t\in\mathbb T`$ and a primitive integer vector $`s=(s_1,s_2)`$ with

```math
\max_i L_i |s_i|\asymp N H. \tag{3}
```

**Theorem.** For every fixed bounded interval $`I\subset\mathbb R`$ and fixed $`\delta>0`$,

```math
\Pr\left(\left|\sum_j b(j)1_{\{H\langle j\cdot u\rangle\in I\}}\right|
  >\delta N/H\right)=o(H/N). \tag{4}
```

The same holds with the indicator replaced by $`\phi(H\langle j\cdot u\rangle)`$ for any fixed smooth compactly supported function $`\phi`$.

For example, if the difference of two bounded real arrays satisfies (2), then outside probability $`o(H/N)`$ their sums on the strip differ by at most $`\delta N/H`$, for any fixed tolerance. The conclusion allows any fixed finite collection of intervals, box restrictions in scaled coordinates and congruence classes of the indices. These restrictions preserve (2) by finite Fourier filtering and approximation of the box in mean by trigonometric polynomials on a fixed larger scaled box. Model (3) also permits a common integer multiplier on both coefficients, by invariance of uniform time under multiplication.

The hypothesis in (2) concerns all frequencies. [An irrational character example](example.md) shows that cancellation on fixed scaled boxes and fixed residue classes alone is insufficient.

## 2. Proof

The variance estimate for a band of harmonics gives a big-oh bound on the probability at the scale in (4). To get the strict improvement we compare each band with the frequencies in it divisible by a prime. Conditional averaging over the preimages of multiplication by that prime gives a congruence in three coordinates.

1. [Prime averaging](bands.md) reduces large values at one harmonic scale to smaller scales, first for primitive indices and uniform torus measure.
2. [A lift to the integer lattice](lifts.md) controls the error in this recursion, using the [sieve for planes](../plane-sieve/README.md#1-results). The square-root threshold in (1) comes from requiring volume above the square of the prime scale.
3. [Smoothing and winding](smooth.md) removes primitivity and gives the result with smooth functions in both models.
4. [Sharp intervals](sharp.md) uses a second, finer approximation near rational directions.

In a progression of speeds of the form $`s\cdot j`$, (4) concerns a window on the scale $`1/H`$. In particular the theorem does not by itself estimate mixed counts with two other families at the narrower scale $`1/N`$ of the Lonely Runner problem.

## 3. Checks

Run the [finite checks](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

They test the projection of the harmonics, the transformation of the congruence under a basis change, the multiplicities after winding and the count of branches at a rational direction. The proof of the limiting estimates uses the arguments above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
