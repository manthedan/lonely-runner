# Joint real lattices with arbitrary residue partitions

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Recurrent real gaps in an all-prime point process give ordinary real lattices. We prove a product Haar law for these lattices in unrelated blocks. Even the deeper digits at a single prime may [read all available coordinates](../prime-branches/README.md). The action on the lattices can consequently involve changes of finite modules depending on the entire sampled configuration. Our argument controls these changes by the information in one residue.

## 1. The law

Use the [stationary process](../finite-blocks/README.md#1-stationary-process) on $`G=\mathbb R\times\mathbb A_f`$ with product factorial pair intensity, translation invariance and invariance under simultaneous positive rational dilations $`D_q`$. Extra marks and the [consistent ordering](../prime-weyl/phases.md#2-ordering-on-the-full-extension) of the recurrent real cosets are allowed. Write $`K=\widehat{\mathbb Z}`$ and let $`\omega`$ be the component for real translations. Use its ordinary cell $`\mathbb R\times K`$. All positive-rate recurrent real classes have [the hidden description](../prime-hidden/README.md#2-the-result) by [real recurrence](../prime-lags/README.md#1-setting).

Choose a finite nonempty list of occupied cosets by index, with fixed dimensions $`r_i\ge2`$ and positive lower bounds on their rates and those of their classes. Use the [rational spaces and lattices](../phase-siegel/README.md#1-the-lattices) of each coset. In one factor of rank $`r`$ the space is $`U\subset\mathbb R`$, physical evaluation is $`L`$ and the drift is $`u\in U_\mathbb R`$ with $`Lu=1`$.
The hidden location of a typical point has an absolutely continuous probability law $`\mu`$, up to translation, on

```math
(U_\mathbb R/\mathbb R u)\times(U\otimes\mathbb A_f).
```

Its marginals give a real body $`K_\infty`$ and compact open modules $`K_\ell`$ at the finite places. Use

```math
\Gamma=\{v\in U:v_\ell\in K_\ell\text{ for every finite }\ell\},
  \qquad \Lambda=\{(Lv,\bar v):v\in\Gamma\},\quad
\Delta=\operatorname{covol}(\Lambda).
```

The real quotient coordinate $`\bar v`$ uses the metric making the covariance of uniform probability on $`K_\infty`$ the identity, and an independent uniform orthogonal frame.

Two cosets are in the same block if there are a rational linear isomorphism $`M:U_i\to U_j`$ and a real $`c\ne0`$ with

```math
L_j M=c L_i,\qquad M u_i=c u_j. \tag{1}
```

For additional observations use any countable list of measurable real component statistics, each unchanged by $`D_q`$ for every prime $`q`$ except on a finite list fixed under all rational dilations. Each statistic can have its own exceptional list, possibly random and measurable. Include the lists themselves.

**Theorem 1.** For indices in distinct blocks the real lattices

```math
\Delta_i^{-1/r_i}\Lambda_i
```

are independent Haar unimodular lattices, conditionally on the additional observations. The index, dimension, rate threshold and block hypotheses are imposed by restriction to events of positive probability.
## 2. Empty windows

For a bounded interval $`I`$ let $`Y_R`$ be the union of all recurrent real cosets. Let $`u_i(\tau)`$ be the component probability of seeing in $`I\times K`$ a candidate of coset $`i`$ with mass at least $`\tau`$. Here the mass of a candidate is the probability of use conditional on its lattice translate in the hidden description. Write $`b_i(\tau)`$ for the rate of actual points with smaller mass. Put

```math
U_R(I)=\sum_i\inf_{n\ge1}\{u_i(1/n)+|I|b_i(1/n)\}
```

with positive integers $`n`$, using zero for missing indices.

**Theorem 2.** On every positive event of components invariant under all positive rational dilations,

```math
\operatorname*{ess\,inf} U_R(I)=0.
```

In particular the probability given the component of seeing any member of $`Y_R`$ in $`I\times K`$ has essential infimum zero there. The number of blocks can be infinite. No covering assumption is used. In particular one may restrict to any positive dilation-invariant event in the full translation-invariant factor, since it is also measurable in the real translation component.

## 3. Argument

1. [The changing modules](modules.md) gives the lattice action over a space of local data. [The cost of changes](cost.md) bounds the total motion outside a finite set of places.
2. [Conditional measures](profiles.md) uses the real expanding shears together with full matrix groups at finitely many places. [Small neighborhoods](stability.md) gives a uniform bound on what can move inside one conditional profile without a unipotent symmetry.
3. [Coding](coding.md) and [large primes](primes.md) prove that a unipotent symmetry must occur. Otherwise conditioning on one profile would give concentration near a real direction, contradicting changes at many large primes.
4. [Rational groups](groups.md) applies the unipotent measure theorem and rules out links between different blocks. [Windows](windows.md) proves Theorem 2.

## 4. Checks

From this directory run Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [script](check.py) tests the following finite operations.

* 183 chains of rank-two modules give 1,098 relative basis identities and 3,294 checks of transported congruences.
* 254 finite laws give 8,128 likelihood identities for nested prefixes and 1,016 maximal bounds.
* On two finite matrix groups there are 108 profiles, 4,680 translations and the same number of stabilizer checks. A choice of symmetry using the subgroup preserves the histogram over all 108 group elements counted with their tests.
* 4,116 pairs of changed representatives have the expected rank drop and exact rational identification, with 3,276 simple reductions.
* 1,296 link normalizations give 32,400 lattice transfers.

The checks illustrate the formulas. The measure and limiting arguments require the proofs above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
