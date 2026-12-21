# Fourier coefficients at many rational denominators

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

This extends [Simultaneous large Fourier values and short relations](../peak-cubics/README.md#1-statement) from $`\beta>3/2`$ to every $`\beta>1`$. The argument uses peak values on arbitrary subsets of the three lists and counts coefficient directions modulo many denominators.

## 1. Statement

Let $`N\to\infty`$. Use $`\lesssim,\gtrsim,\asymp_*`$ to allow uniform $`N^{o(1)}`$ factors. Fix

```math
0<\alpha<1/2,\qquad \beta>1,\qquad
H=N^\alpha,\quad R=NH^\beta.
```

Take three lists $`U_i`$ of at most $`N`$ distinct positive integers apiece, with $`|U_i-U_i|\lesssim N`$. Lists may overlap. Give nonnegative weights to records $`(x,m)`$ with $`x_i\in U_i`$ and $`m\in\mathbb Z^3`$ primitive,

```math
m\cdot x=0,\qquad |m_i|\asymp_* H.
```

At each record assume that both largest labels have size $`\asymp_* R`$ and each pair gcd of labels is $`\lesssim1`$. For each $`i`$ require the opposite divisor bound

```math
\sum_{x_i,m:\ d\mid m_i} w(x,m)\lesssim1/d
```

at every fixed pair of labels in the other two positions and every positive integer $`d`$.

**Theorem 1.** For some fixed $`\xi>0`$ the total weight is at most $`N^{2-\xi}`$ for all sufficiently large $`N`$.

Equivalently we rule out a subsequence with total weight $`\gtrsim N^2`$. This also gives a finite power formulation. For fixed $`\alpha,\beta`$ there exists a $`\delta>0`$ such that, for all sufficiently large $`N`$, allowing a factor $`N^\delta`$ in all the hypotheses in place of the subpower factors gives an upper bound of $`N^{2-\delta}`$ on the weight. Indeed, failure permits a diagonal choice with $`\delta\downarrow0`$.

Applied to [the critical-triples setting](../critical-triples/README.md#1-statement), this rules out the large restrictions with equal coefficient exponents $`\alpha\in(0,1/2)`$ and normalized label exponent $`\mu>1+\alpha`$ whenever the three lists have the stated small difference sets and the pair gcd hypotheses hold after division. The conversion of divisor bounds is the one in [the application of the additive criterion](../power-heights/README.md#1-statement). The case $`\mu=1+\alpha`$ and the general case without the additive assumption remain open. This does not resolve the unrestricted single-grid question for almost covers or the exact Lonely Runner problem.

## 2. Proof

1. [Packing](packing.md) gives the subset estimate for a large Fourier value. It also extracts a common factor from the denominators and iterates the subset estimate at many residual moduli.
2. [Levels](levels.md) uses the existing [bridge](../peak-cubics/bridge.md) and [center analysis](../peak-cubics/centers.md) with the weakened exponent hypothesis. When one position has many hits away from the first center, the remaining two positions give large difference sets on a single short progression. In the common-center case repeated selection bounds the number of possible residues of the peak multipliers times the center numerator.
3. [Directions](directions.md) integrates at one denominator, distinguishing the numerator classes supplied by those residues. Each vector of residues fixes a direction modulo the residual denominator, giving a second saving in a lattice count.
4. [The final inequalities](finish.md) exclude the remaining cases and prove Theorem 1.

The independent finite checks are listed in [Checks](checks.md).

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
