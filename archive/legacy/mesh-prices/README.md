# A lower bound on the miss probability above exponent eight thirds

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

At one scale of speeds with small pairwise gcds and a power saving on additive energy, we obtain a positive lower bound on the uncovered measure. Each label may use a different starting point and a different interval length. The threshold $`8/3`$ comes from a six-row determinant comparison, applied at the **least** height of a critical family of harmonic relations.

## 1. Statement

Let $`V=V_N`$ be a list of at most $`N`$ distinct positive integers satisfying

```math
v=N^{\mu+o(1)},\quad (v,w)\le N^{o(1)}
  \quad(v,w\in V,\ v\ne w) \tag{1}
```

uniformly, for a fixed finite $`\mu>8/3`$. Here $`(v,w)`$ is the gcd. Suppose

```math
E(V)=\#\{x+y=z+w:\ x,y,z,w\in V\}\le N^{3-\kappa}
```

for some fixed $`\kappa>0`$. A common divisor may first be removed before testing (1).

Give each $`v`$ a single interval $`A_v`$ on the circle at any position, of length $`m_v\le N^{-1+o(1)}`$ uniformly, and suppose $`\sum_v m_v\le2`$. Write

```math
p_N=\Pr_{t\bmod1}\{vt\notin A_v\text{ for every }v\in V\}
```

for uniform time.

**Theorem.** Under these hypotheses,

```math
\liminf_{N\to\infty} p_N>10^{-6}.
```

In particular this applies at the original common start with $`A_v=[-1/N,1/N]`$. Removing a common divisor preserves the probability by Haar measure. The theorem leaves open the analogous bound with energy only $`o(N^3)`$ and the unrestricted single-grid question.

## 2. The mechanism

* [Small harmonics](harmonics.md) shows that in every critical family the limiting exponent of the largest prime factor of **each** coefficient is greater than $`179/200`$. Thus removing the harmonics with primes at that scale and above costs less than $`1/9`$ of the variance. We use the [minimum-height theorem](../height-spectrum/README.md) to pass from unweighted counts of all harmonics to a family satisfying all three divisor estimates.
* [The shifted test](test.md) takes the departure, common and arrival pieces of the targets under a short translation. The shifted counts have exact first and second moments up to small errors, and the common count has a separate upper bound on the probability of zero. In the third moment we keep one full count and two copies of a single filtered field. An integer inequality using this field forces a larger variance loss, giving the contradiction.

## 3. Checks

Use Python 3.10 or later with assertions enabled.

```sh
python3 -IB check.py
```

The [exact check](check.py) certifies the determinant comparison constants, the quadratic inequality for all nonnegative counts by initial values and increments, and the expectation bounds including the finite mesh. The asymptotic arguments require proof review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
