# Mean values and shared primes for finite displacements

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

The finite displacements of a recurrent class span a random rational space in the finite adèles. The associated rotation has a second rational space of frequencies. We prove absolute continuity for every choice of a nonzero element in either space, including choices far outside the observed displacements. We bound the dimensions of subspaces whose elements share infinitely many prime divisors.

## 1. The two rational spaces

Use the [stationary process and ordered cosets](../finite-blocks/README.md#1-stationary-process) on $`G=\mathbb R\times F`$ with $`F=\mathbb A_f`$ and $`K=\widehat{\mathbb Z}`$. The process has finite positive intensity, product factorial pairs, translation invariance and invariance under simultaneous positive rational dilations. Write $`|K|=1`$ for the finite Haar normalization. The ordering is by decreasing positive rate with uniform tie breaking. Each coset of the recurrent part in finite coordinates has a rational space $`U\subset F`$, dimension $`r`$ and drift $`u\in U\otimes F`$. Its frequency space is

```math
V=\{a u:a\in U^*\}\subset F
```

for the rational dual $`U^*`$. The drift evaluation is injective. Such spaces are defined in the components for translations of $`F`$. All conclusions below concern this stationary model, without a coverage hypothesis.

**Theorem 1.** For any fixed Haar null Borel set in $`F`$, almost surely every nonzero element of each $`U,V`$ avoids it. Almost surely, in either of the two spaces of any one coset, any $`k>r/2`$ rationally independent elements have only finitely many common prime divisors. A prime divisor of $`z\in F`$ means a prime $`p`$ with $`z_p\in p\mathbb Z_p`$.

In particular every nonzero element has all its local coordinates nonzero and infinitely many prime divisors. Thus $`r\ge2`$. For every such $`z`$ in a space $`W=U`$ or $`V`$, the subspace

```math
\{w\in W:w/z\in F\}
```

has dimension at most $`\lfloor r/2\rfloor`$. Indeed every finite subset shares all but finitely many of the prime divisors of $`z`$. In ranks two and three, a ratio in $`F`$ of two nonzero elements must therefore be rational. These statements allow the elements to be chosen after observing the component and the process.

## 2. Exact mean values

Fix a coset index. Work on the event of fixed dimension $`r`$ and rate at least a fixed positive constant, using the original expectation with indicators. Use its [hidden positions](../finite-blocks/components.md#2-the-lattice-of-one-coset). Thus $`\lambda:U\otimes F\to F`$ extends physical evaluation, $`\lambda u=1`$ and $`P=1-u\lambda`$. Write $`v_f`$ for the finite diagonal of $`v\in U`$. For a time interval $`[0,h)`$, $`h>0`$, the [construction below](lattices.md) gives a Euclidean metric on $`U\otimes\mathbb R`$ and a compact open subgroup $`M_f\subset\ker\lambda`$, both depending on the component and $`h`$. Use the dual metric on rows and write $`|v|_h,|a|_h`$ for the norms. Let

```math
\Delta=\operatorname{covol}\{v\in U:\lambda(v_f)\in K,\ Pv_f\in M_f\}
```

in this Euclidean metric. The test $`E`$ may be any component and length event invariant under $`(\omega,h)\mapsto(D_q\omega,qh)`$ for all positive rational dilations $`D_q`$, inside the chosen index, rate and dimension restriction. For example one may cut $`h\Delta`$ above and below by positive constants.

**Theorem 2.** For each such $`E`$, at almost every $`h>0`$ and for every nonnegative Borel $`f`$ on $`[0,\infty)\times F`$, we have

```math
\begin{aligned}
  \mathbb E\bigg[1_E
    \sum_{\substack{0\ne a\in U^*\\ a|_{\ker\lambda}\in M_f^\perp}}
    f(|a|_h,a u)\bigg]
  &=\mathbb E[1_E\Delta]\int f(|x|,z)\,dx\,dz,\\
  \mathbb E\bigg[1_E\Delta
    \sum_{\substack{0\ne v\in U\\ Pv_f\in M_f}}
    f(|v|_h,\lambda(v_f))\bigg]
  &=\Pr(E)\int f(|x|,z)\,dx\,dz.
\end{aligned} \tag{1}
```

Here $`dx`$ is ordinary Euclidean volume on $`\mathbb R^r`$, $`dz`$ is Haar on $`F`$ and $`M_f^\perp`$ is the character annihilator. We use $`0\cdot\infty=0`$. The formulas include arbitrary cosets in the finite coordinate, so in particular they give all fixed congruence tests there.

* [Lattices and dilation](lattices.md) sets up the metrics and the two real lattices.
* [Frequency estimates](frequency.md) proves local integrability on cuts using only the second moment of the ambient process, then uses dilation invariance to give the exact dependence on the finite frequency.
* [The mean values](means.md) identifies the multiplier by counting on expanding compact subgroups. A character twist in Poisson summation recovers the original displacements.
* [Shared primes](primes.md) uses the opposite lattice to bound the probability of common prime divisibility and proves Theorem 1.

This is a finite-coordinate counterpart of [the calculation for recurring real gaps](../phase-siegel/README.md). The shared-prime bound concerns one coset at a time. It leaves open the classification of larger spaces and of their joint laws.

## 3. Finite checks

With Python 3.10 or later and assertions enabled run [the diagnostic script](check.py).

~~~sh
python3 -IB check.py
~~~

The checks use 510 finite subgroups, 46,285 character memberships and 202,275 shifted character values. The vector kernel is tested on 2,241 residue calculations, including 1,421 strict bounds and 1,422 positive detections. The determinant identity for orthogonal sections is checked on 120 prime-index lattices with 1,560 sections, including 660 above half rank. These checks address finite steps. The proofs supply the measure and convergence arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
