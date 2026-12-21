# Prime-divisible multipliers at bounded Fourier levels

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We study three Fourier sums with one multiplier divisible by a chosen prime and the two other frequencies prime to it. In an exact rearrangement of the integral, the contribution from all angles at which the indicated sums are bounded by a small positive power has a power saving. The range includes comparable speeds of size $`NH`$, multipliers of size $`H`$ and $`N=H^{\nu+o(1)}`$ for every fixed $`\nu>5/2`$.

## 1. A special case

Let $`H\to\infty`$, $`N=H^{\nu+o(1)}`$ for fixed $`\nu>5/2`$, and fix $`0<\kappa<1`$. For $`i=1,2,3`$ take sets $`V_i\subset[NH/2,NH]`$ of at most $`N`$ integers each. Assume

* no translated arithmetic progression of length at most $`N H^\kappa`$ contains $`N H^{-\kappa}`$ or more elements from any one set,
* $`\gcd(v,w)\le H^{1-\kappa}`$ for every $`v\in V_1`$ and $`w\in V_2\cup V_3`$.

Take fixed complex coefficients $`|c_{i,v}|\le1`$ and fixed smooth tests $`\psi_i`$ of compact support away from zero. Put

```math
G_i(t)=\frac1N\sum_{v\in V_i} c_{i,v}
\sum_{m\in\mathbb Z}\psi_i(m/H)e^{2\pi i m v t}.
```

For a sufficiently small fixed $`\gamma>0`$ let $`P=H^{\gamma+o(1)}`$. Use primes $`P\le p\le2P`$ and arbitrary fixed coefficients $`|\alpha_p|\le1`$.

Let $`D_{1,p}`$ be $`G_1`$ restricted to $`p\mid m`$. For $`i=2,3`$ let $`Z_{i,p}`$ be $`G_i`$ restricted to $`p\mid m v`$, and $`B_{i,p}=G_i-Z_{i,p}`$. The integral over the circle obeys

```math
\begin{aligned}
  \sum_p\alpha_p\int D_{1,p}B_{2,p}B_{3,p}
  &=\int\mathcal K ,\\
  \mathcal K&=\sum_p\alpha_p D_{1,p}
    (G_2 G_3-Z_{2,p}Z_{3,p}).
\end{aligned}
```

The cross terms integrate to zero by frequency support.

**Bounded-level conclusion.** For some $`\eta>0`$ let $`\mathcal L`$ be the angles where

```math
|D_{1,p}|,\ |G_2|,\ |G_3|,\ |Z_{2,p}|,\ |Z_{3,p}|
  \le H^\eta\quad\text{for every }p.
```

Then

```math
\int_{\mathcal L}|\mathcal K|
  \ll H^{-\eta} H/N.
```

See [Theorem 5](endpoint.md#1-statement) for the result with independent label and multiplier scales $`Nh,M`$. The upper range there is $`hM^4\le N^2 H^{-\epsilon}`$ with $`1\le h\le H`$, $`H^\epsilon\le M\le H`$ and $`H^{2+\epsilon}\le N\le H^C`$.

The result leaves open the contribution from large values outside $`\mathcal L`$ and the treatment of translated progressions. It does not give an almost-cover obstruction on its own.

## 2. Proof

1. [Rational peaks](peaks.md) shows that many large values of a single label sum near small-denominator fractions force a translated progression. It uses the multiplicity of reduced differences even when distinct differences can lie in the same resolution interval.
2. [Assignment](assignment.md) excludes a common family of large values with approximations using few denominators. The proof uses [the unit group and real transforms](../one-grid/blocks.md) and a dual estimate that permits deletion of prime terms depending on the angle.
3. [Individual prime](individual.md) uses [the prime lift estimate](../projective-lifts/lifts.md) to force such an assignment at shorter multiplier length if $`D_{1,p}`$ and $`B_{2,p}`$ are large together too often.
4. [Aggregate](aggregate.md) treats the sum over primes where individual terms are small, using a path count with the [common denominator estimate](../square-root-grid/occupancy.md). It also limits the overlap of many individual large terms on small sets.
5. [The integral](endpoint.md) combines these estimates and the full-frequency subtraction.

## 3. Finite checks

Run Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The script checks 147,456 reduced difference pairs and 290,564 fibers, 9,216 dual numerator systems, 2,106 lifted Gauss sums, 37,689 prime path branches and 30,960 trilinear frequency identities. It does not verify the analytic estimates.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
