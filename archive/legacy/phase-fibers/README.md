# Conditional phase classes and lines through a residual point

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We show that a line through a residual point contains at most one real recurrent point, even when one also counts unoccupied candidate positions. We also give a geometric description of the singular part of the phase law at a pair. The description removes all but finitely many exceptional agreement primes and provides unique lifts of phase differences within each of countably many classes.

## 1. Lines

Use the [stationary all-prime process](../ratio-root/README.md#1-the-stationary-model) with product factorial pairs, restricted to the ordinary cell with finite coordinates in $`K=\widehat{\mathbb Z}`$. A point is residual if it has no recurring real gap. For the other points use the [real recurring classes](../prime-lags/README.md) with the [positive-rate rational cosets](../prime-hidden/README.md) and [link blocks](../prime-ratios/coverage.md#1-the-classes-to-be-removed) in the ordered full extension.

A [line](../ratio-root/README.md#1-the-stationary-model) through a pair contains a further point if and only if the three finite coordinates agree modulo infinitely many primes. Such a triple agrees together at $`(1+o(1))\sum_{p\le T}1/p`$ primes through $`T`$.

**Theorem 1.** Almost surely every line containing a residual point contains at most one real recurrent point. More generally, take as candidates all the atoms of the conditional intensity of the recurring points on the real Kronecker factor. Include the candidates, occupied or otherwise, in the line construction. Each line through a residual point still contains at most one candidate.

The conclusion concerns points in the ordinary cell. There is no covering assumption.
## 2. Lattices of agreements

Fix a positive-rate coset $`C`$ using the [ordered process](../prime-layers/choices.md#1-lists-fixed-throughout-the-process) $`X`$, with its index, rational dimension $`r`$ and the positive rate thresholds fixed throughout. Use the [lattices and coordinates](../phase-siegel/README.md#1-the-lattices) of $`C`$. In particular $`U`$ is its rational direction space, $`K_\ell(X)`$ its local module at the finite prime $`\ell`$ and $`\Gamma(X)`$ the lattice in $`U`$ imposing all those local conditions.

Count ordered pairs of distinct ordinary points per unit time of the first point, on arbitrary bounded gap windows. The first finite coordinate is $`j`$ and the real and finite displacements are $`s,a`$. Write $`z`$ for this data including the real ergodic component $`\omega`$ and any allowed marks as in [the pair law](../prime-layers/change.md#1-pair-measure). Write $`n\mid a`$ for $`a\in nK`$, calling $`p\mid a`$ an agreement. Write

```math
X_n=D_{1/n}(X-j_n),\qquad j_n\equiv j\bmod n,
```

where the integer is subtracted only in the finite coordinates and $`D_b`$ multiplies all positions by $`b`$.
**Theorem 2.** Almost surely for all sufficiently large agreement primes,

```math
p\Gamma(X_p)\subset\Gamma(X)
  \quad\text{with index }p. \tag{1}
```

Simultaneously for every product $`d`$ of finitely many distinct such primes,

```math
d K_\ell(X_d)=
\begin{cases}
  \ell K_\ell(X_\ell)&\ell\mid d,\\
  K_\ell(X)&\ell\nmid d.
\end{cases} \tag{2}
```

These claims apply to arbitrary first points.

Use the [invariant lists](../prime-layers/choices.md#1-lists-fixed-throughout-the-process) $`J_\ell`$ of at most $`r`$ primes that may affect the hidden marginal at $`\ell`$. Define

```math
d_\ell=\prod_{p\in J_\ell}p^{v_p(a)},\qquad
M_\ell(z)=d_\ell K_\ell(X_{d_\ell}),\qquad
M(z)=\prod_\ell M_\ell(z). \tag{3}
```

Each valuation is finite almost surely. Then $`M`$ is a compact Haar-null subgroup of $`U\otimes\mathbb A_f`$. At all sufficiently large places its local factors are given by (2) with $`\ell\mid a`$ in place of $`\ell\mid d`$. Under a pair change

```math
X'=D_{q/d}(X-j_d)+b,\qquad d\mid a,\qquad
d,q\ge1,\quad b\in\mathbb Z, \tag{4}
```

it satisfies $`M(z')=(q/d) M(z)`$ exactly.
## 3. Conditional law of a phase

Require now a residual first point, with the same optional data and preserved selections as in [the digit theorem](../phase-sequences/README.md#1-setting). At the first point take the phase of $`C`$, a point of the solenoid

```math
G_C=(U_\mathbb R\times(U\otimes\mathbb A_f))/U
```

with the rational space embedded diagonally. Write $`\pi`$ for this quotient map. The conditional law given $`z`$ is $`\alpha_z m_{\mathrm{Haar}}+(1-\alpha_z)\rho_z`$ with $`\rho_z`$ singular. Define the subgroup

```math
E_z=\pi(U_\mathbb R\times M(z)).
```

**Theorem 3.** Almost everywhere in the data where $`\alpha_z<1`$, the map $`\pi`$ on $`U_\mathbb R\times M(z)`$ is injective, and $`\rho_z`$ is supported on a countable union of cosets of $`E_z`$. Each coset is Haar-null. Within each coset the unique lifted differences are multiplied by $`q/d`$ under (4).

The theorem identifies the singular part by the positive masses of the individual cosets. It leaves open how mass is distributed within one coset.

[Exchanging all agreements](exchange.md) proves (1)–(2). [Local laws](local.md) prove the assertions about (3) and give a simultaneous test for the actual points of $`C`$. [Phase differences](lifts.md) proves Theorem 3. [Lines](lines.md) gives the phase tests on a line. [Candidate positions](candidates.md) gives a shorter independent proof of Theorem 1 in its full strength.
## 4. Checks

Run [the script](check.py) with Python 3.10 or later and assertions enabled.

~~~sh
python3 -IB check.py
~~~

* The exchange tests 9,558 origin and clock choices and 3,367 marked product incidences including 192 prime incidences.
* The local tests give 1,296 matches on prescribed sets of users, and 46,656 comparisons of valuation products, including 33,552 where the residual displacement shares factors with the change and contributes a nontrivial user part.
* For 236 affine lines the script checks 903 distinct parallel pairs and 9,799 intersections of different directions.
* On a small integer box it verifies 300 pairs giving 207 shared digits, and 32 identities between collision probabilities and sums of squared masses after normalization.

These are checks of the finite calculations. The probability and limiting arguments are in the text.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
