# A strict tail estimate for large clusters of hits

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We prove a power saving over the raw cubic tail bound after removing the most populated center. The result holds at polynomial speed scales under an exclusion of dense subsets of centered progressions of rank at most two.

## 1. Theorem

Fix $`0<\epsilon<1/10`$ and $`C>3`$. Let $`H\to\infty`$ and use real scales

```math
H^{5/2+\epsilon}\le N\le H^C,\qquad
1\le h\le H,\qquad Y=N h,\qquad
H^\epsilon\le A\le M\le H,\qquad L=M/A.
```

Assume

```math
L^3\le N H^{-\epsilon}. \tag{1}
```

Let $`V\subset[Y/2,Y]`$ consist of at most $`N`$ integers. A hit is a pair $`(v,n)\in V\times\mathbb Z`$ with $`|vt-n|\le1/M`$ at a uniform time $`t`$ modulo one. Use a real lift and call $`n/v`$ its center. Write $`T(t)`$ for the count after deleting **all** hits at one most populated center, with $`T=0`$ when there are no hits.

Say $`V`$ has a dense progression at tolerance $`\kappa>0`$ if some set

```math
\{i a+j b:i,j\in\mathbb Z,\quad |i|\le I,\ |j|\le J\}
```

contains at least $`N H^{-\kappa}`$ labels of $`V`$, with integers $`a,b`$, nonnegative integers $`I,J`$, and $`(2I+1)(2J+1)\le N H^\kappa`$. Repetitions are allowed.

**Theorem 1.** For each fixed $`\kappa>0`$ there is a $`\delta>0`$ depending only on $`\epsilon,C,\kappa`$ such that, in the absence of a dense progression at tolerance $`\kappa`$, for all sufficiently large $`H`$,

```math
\Pr\{T(t)\ge H^{-\delta} N A/M\}
  \le H^{-\delta}\frac{M}{N A^3}. \tag{2}
```

This includes a saving in the threshold. The scale $`M/(N A^3)`$ is the estimate up to subpowers from [the raw count theorem](../raw-center-tail/tail.md#1-statement) at the threshold $`N A/M`$. For $`M=h=H`$, (1) holds throughout $`A\ge H^{1/6}`$, and for lower levels when $`N`$ is sufficiently large.

**Convention.** Write $`\lesssim`$ for an upper bound up to a factor $`H^{o(1)}`$ and $`\asymp_*`$ for the two-sided version, uniformly over the data under consideration. We often work by subsequences, fixing limiting exponents to base $`H`$. A quantity of positive exponent is one whose limiting exponent is strictly positive. Vanishing losses in a finite chain can be chosen by a diagonal sequence. In particular failure to obtain a fixed saving, when only a lower bound up to subpowers is forbidden, would give a contradicting sequence by letting the saving tend to zero.

The proof gives a dense progression with volume $`\lesssim N`$ and $`\gtrsim N`$ labels along a subsequence whenever the lower bound $`T\gtrsim N A/M`$ holds on a set of measure $`\gtrsim M/(N A^3)`$. We may exclude throughout any translated arithmetic progression of length $`\lesssim N`$ containing $`\gtrsim N`$ labels. Indeed one may take its intercept as a second generator with coefficient bound one.

## 2. A Fourier consequence

Use the smooth sum $`G`$ and the residual $`R`$ in [the rational subtraction](../raw-center-tail/fourier.md#1-the-subtraction). Thus

```math
G(t)=\frac1N\sum_{v\in V} c_v
\sum_m\psi(m/M)\exp(2\pi i m v t)
```

with $`|c_v|\le1`$ and $`\psi`$ smooth with compact support away from zero. For fixed $`0<\eta<\epsilon/4`$, on an arc $`|t-a/q|\le H^\eta/(Y M)`$ at a reduced fraction with $`q\le h M H^\eta`$, remove the labels with $`q\mid v`$ to get $`R(t)`$. Elsewhere set $`R=G`$.

**Corollary.** Under the hypotheses of Theorem 1 and in the absence of the stated dense progression there is a $`\delta'>0`$ such that

```math
|\{t:|R(t)|\ge A\}|
  \le H^{-\delta'}\frac M{N A^3}
```

for all sufficiently large $`H`$. The threshold for $`H`$ can be taken uniform over families of $`\psi`$ with common compact support away from zero and bounded derivatives of each fixed order.

Indeed let $`\delta`$ be the exponent of Theorem 1 with $`\epsilon/2`$ replacing $`\epsilon`$. Choose $`0<\gamma<\min(\eta/2,\delta/4)`$. As in [the raw Fourier bound](../raw-center-tail/fourier.md#1-the-subtraction), $`|R|\ge A`$ forces $`\gg N A/M`$ hits at radius $`H^\gamma/M`$ even after deleting one most populated center.

In fact by Poisson summation the labels without such a hit contribute $`o(1)`$ together, and every other label contributes $`O(M/N)`$. A center with at least half of the hits on the remaining labels would be within $`2H^\gamma/(YM)`$ with denominator $`\ll h M/A`$, so its labels would already be removed. Restoring labels before deleting a most populated center can only increase the resulting count. Apply (2) at $`M/H^\gamma,A/H^\gamma`$, with $`L`$ unchanged, giving the result with $`\delta'=\delta/2`$.

## 3. Proof guide

1. [Two primes](transfer.md) produce a positive kernel test of length $`\asymp_* L`$ and a shorter return condition at each surviving time. A version of the centered row inverse treats $`L\lesssim1`$.
2. [Rational approximations](assignments.md) exclude concentration of the new times near a small number of denominators. The deletion of a largest center allows a choice of label weights depending on the assigned denominator.
3. [Repeated paths](paths.md) force large values of a single exponential sum on labels, each with many preimages carrying an extra congruence.
4. [Content](content.md) removes common divisors from the label and numerator. The remaining incidences give predictions at prime powers using a projective direction modulo a divisor of the multiplier.
5. [Prediction](prediction.md) uses the moment bound for primitive tests on projective lines at arbitrary moduli. For a short range of small positive exponents we also count intersections of congruence lattices.

## 4. Checks

Use Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) checks the denominator-dependent deletion on 26,660 inputs, the congruences from two primes on 45,048 incidences including 13,828 with $`p\mid m`$, the local index bound on 6,320 combinations, and 54,947 exponent choices in the moment argument. The analytic proofs require separate verification.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
