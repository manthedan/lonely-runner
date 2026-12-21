# A power saving for large sums on shrinking strips

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We prove a quantitative version of [the estimate on shrinking strips](../lift-radial/README.md) when both sides of the box are larger than the reciprocal width by a power. The main step is to lift by the product of many distinct primes at once. A small Fourier supremum then handles the low conductors directly. We use a [squarefree plane estimate](../rough-planes/README.md) at the remaining conductors.

## 1. The theorem

Use $`\mathbb T=\mathbb R/\mathbb Z`$ with probability Haar measure, $`e(x)=e^{2\pi i x}`$, and $`\langle x\rangle`$ for the centered representative in $`[-1/2,1/2)`$. Fix $`\epsilon,\xi>0`$, let $`H\to\infty`$, and take

```math
L_1\ge L_2\ge H^{1+\epsilon},\qquad N=L_1 L_2.
```

Take complex weights $`|b(j)|\le1`$ on integer pairs $`|j_i|\le L_i`$. Suppose

```math
F(v)=\frac1N\sum_j b(j)e(j\cdot v),\qquad
\|F\|_\infty\le H^{-\xi}. \tag{1}
```

We use either uniform $`u\in\mathbb T^2`$ or $`u=st`$ for uniform $`t\in\mathbb T`$ and primitive integer $`s`$ with

```math
\max_i |s_i|L_i\asymp NH. \tag{2}
```

**Theorem 1.** There exists $`c>0`$, depending only on $`\epsilon,\xi`$, such that for either law and any bounded interval $`I`$,

```math
\Pr\left(\left|\frac H N\sum_j b(j)
1_{\{H\langle j\cdot u\rangle\in I\}}\right|> H^{-c}\right)
  \ll \frac H N H^{-c}. \tag{3}
```

The constant may depend on a fixed bound for the endpoints and the comparison constants in (2). One can replace the indicator by $`\phi(H\langle j\cdot u\rangle)`$ for a fixed smooth compactly supported function $`\phi`$, allowing dependence of the constant on the function.

Here is the harmonic version used in the proof. Allow $`H^{o(1)}`$ losses in uniform estimates by writing $`\lesssim`$. Let $`\psi`$ be smooth with support in $`[1,2]`$ and all fixed derivative bounds, including order zero, of size $`H^{o(1)}`$. The functions may vary with $`H`$. Write

```math
S_M(u)=\sum_{m\ge1}\psi(m/M)F(mu).
```

**Theorem 2.** For $`1\le M\le H^{1+o(1)}`$ and either law, there is $`c>0`$ depending only on $`\epsilon,\xi`$ such that eventually

```math
\Pr(|S_M|>H^{-c})\le (M/N) H^{-c}. \tag{4}
```

These estimates do not require $`N`$ to be polynomially bounded in $`H`$. The smoothness in Theorem 2 concerns the harmonic multiplier. The original box weights have only the indicated size and Fourier restrictions.

## 2. Proof guide

1. [The lift at full conductor](lifts.md) obtains a squared bound for the sum of conditional probabilities at many moduli. On exceptional lattice shapes it is important to cap the summands.
2. [Grouping the harmonics](bands.md) assigns a squarefree modulus to each harmonic and uses this bound at every large divisor of the modulus. This proves (4) for weights supported on primitive points and Haar measure.
3. [Transfer](transfer.md) removes the restriction on the support, handles the winding and passes to smooth strip tests.
4. [Boundaries](boundaries.md) proves (3) using separated directions and the individual branches near rational directions.

This concerns windows of width comparable to $`1/H`$. It does not give independence at the narrower scale $`1/N`$ for arbitrary families of speeds.

## 3. Finite checks

Run the [exact checks](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The discrete Fourier tests sum over conjugates of roots of unity. Of 44,099 phase tests, reversing the sign of the added lift alone would fail 9,232. The tests also cover 4,890 parent memberships, 195,000 conductor decompositions, 1,728 primitive blocks, 2,109 reductions and 568 content comparisons. These tests concern finite steps. The estimates as the scales grow require the proofs above.

We use $`(u+a)/r`$ with the corresponding plus sign in the Ramanujan sum in [the full-conductor identity](lifts.md#2-the-lifted-congruence). In [the earlier prime argument](../lift-radial/lifts.md#1-coordinates-and-congruences) the lift is written with a minus sign to match the displayed congruence there. The change from the first version of that prime identity only reindexes a uniform residue average. It leaves the estimate unchanged.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
