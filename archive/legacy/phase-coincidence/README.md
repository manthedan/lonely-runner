# Coinciding returns at a joint phase interaction

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A short integral row at a real recurrent coset has about $`\log\log T`$ returns among primes up to $`T`$. When a Fourier coefficient linking two or more such cosets is nonzero at a residual pair, the corresponding rows must have almost the same sets of return primes. We prove this by counting comparable products that can give the same pulled row. The count uses a high moment of collisions between sums of logarithms.

## 1. Setup

Use the [joint phase experiment](../phase-joint/README.md#1-result) for a stationary all-prime process with product factorial pairs, on its ordered full extension. Work at fixed positive rate thresholds and fixed rational dimensions. Take a finite list of marked cosets of real recurrent classes whose lattice phases at time zero are independent Haar in almost every real ergodic component. This includes cosets in distinct link blocks.

Count ordered pairs of distinct points in the ordinary finite cell $`K=\widehat{\mathbb Z}`$ per unit real time of the first point, which must be residual, meaning without a recurring real gap. The usual preserved pair selections are allowed. Use the data $`z`$ consisting of the real ergodic component $`\omega`$, first finite label $`j\in K`$, displacement $`(s,a)\in\mathbb R\times K`$ and optionally the two extra marks. Write $`\nu`$ for the data measure. Use a fixed bounded real displacement window $`|s|\le R`$, enlarged to $`2R`$ when changing primes.

Take an interacting set $`S`$ of at least two indices. Let $`\tau_{S,z}`$ on their product phase group be the corresponding singular measure from the joint phase law. Put $`\alpha_S(z)=\tau_{S,z}(1)`$. On positive mass let $`\rho_z=\tau_{S,z}/\alpha_S(z)`$, and use the measure $`\alpha_S\,d\nu`$ on data. We normalize this measure to probability on the chosen window whenever giving probability statements, assuming positive total. Every proper projection of $`\rho_z`$ is product Haar.

For $`i\in S`$ use the [lattice conventions](../phase-siegel/README.md#1-the-lattices) for its coset. Write $`U_i`$ for the rational direction space and $`\Gamma_i=\Gamma_i(X)`$ for the lattice in the process $`X`$. For a nonzero rational row $`w_i`$ on $`U_i`$ multiply by the least positive integer making it integral on $`\Gamma_i`$, giving $`\tilde w_i`$. Define the return set $`\mathcal R_{i,T}(w_i)`$ to consist of primes $`p\le T`$ such that, writing $`\Gamma_i^+=\Gamma_i(D_pX)`$,

```math
p\Gamma_i\subseteq\Gamma_i^+\subseteq\Gamma_i,
  \quad[\Gamma_i^+:p\Gamma_i]=p,\quad
\tilde w_i\Gamma_i^+\subseteq p\mathbb Z.
```

Thus we count regular returns. Replacing the multiplier by any fixed clearing integer affects only finitely many primes.

## 2. Results

**Theorem 1.** Use any measurable choice $`w=(w_i)_{i\in S}`$ from $`z`$ with $`w\ne0`$ and $`\widehat\rho_z(w)\ne0`$, on any positive measure set where it is defined. Then all its coordinates are nonzero and, writing $`H=\log\log T`$, we have in probability

```math
|\mathcal R_{i,T}(w_i)|/H\to1,\qquad
|\mathcal R_{i,T}(w_i)\mathbin\triangle
\mathcal R_{j,T}(w_j)|/H\to0
  \quad(i,j\in S). \tag{1}
```

The return sets depend only on the component and the respective rows. The rows may be chosen using both points, but must be fixed as $`T`$ varies.

**Corollary 2.** For a deterministic sequence $`T_n\to\infty`$ there is the following equivalence relation on the disjoint union of the nonzero rational row spaces, almost surely in the ordinary component law. Two rows are equivalent when their return sets have symmetric difference of size

```math
o(\log\log T_n) \tag{2}
```

along this sequence. In each row space, every class with zero adjoined is a rational subspace. The relation is preserved in the common rational identification under positive rational dilations and integral translations of finite labels. At almost every pair on the interaction, simultaneously for all nontrivial Fourier coefficients of $`\rho_z`$ that are nonzero, the participating rows are in a single equivalence class per coefficient.

The results impose necessary conditions. They leave open the existence of singular interactions.

## 3. Proof guide

* [Primes of return](returns.md) gives the ordinary counts and their stability under a fixed dilation.
* [Products in a dyadic interval](products.md) bounds the number of subproducts even after arbitrary deletions. It is a separate lemma on finite sets of primes.
* [Changing the agreement profile](exchange.md) sets up a common lattice in which the allowed image products are described by simultaneous congruences.
* [Counting the rows](comparison.md) uses the mean lattice estimate at a singular event and a finite sieve. We sum over first rows, using the product Haar law on every proper subset of $`S`$ to bound the number of partners.
* [Conclusion](finish.md) compares the resulting count with the number of substitutions and proves the two assertions.
## 4. Finite checks

Run the [exact diagnostics](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

* The bit-difference test enumerates 131,072 sequences with 524,288 steps of the descending rank calculation and checks the binary concentration bound at 460 recorded bases.
* The dyadic test includes repeated primes, arbitrary deletions and collision moments of orders two through five. There are 512 comparisons with a total of 8,221,468 ordered collisions.
* Local module comparisons on 737 pairs of profiles give 34,304 row tests with 652 shared prime cases and 340 exclusions for repeated places.
* The finite sieve checks 112 truncations on 2,310 residue classes.

These checks illustrate the finite calculations. The distributional conclusions and asymptotic bounds use the proofs above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
