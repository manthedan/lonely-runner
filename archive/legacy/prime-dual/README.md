# Finite-coordinate recurrence predicts time as well as position

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For a process carrying real times and finite adèle coordinates, one can search for recurring finite differences while ignoring the real gaps. We prove that each such pair belongs to a class of positive density. Within a class the finite coordinates split into positive-density cosets of a single finite-dimensional rational space. The associated arithmetic lattice has an extra property. In its hidden coordinates the time of each occupied position is given by a measurable function. The result concerns a different action from [the real recurrence theorem](../prime-peaks/README.md).

## 1. Process

Let $`K=\widehat{\mathbb Z}`$ and $`F=\mathbb A_f=\bigcup_{n\ge1}n^{-1}K`$ be the finite adèles, with Haar measure giving $`K`$ mass one. Suppose $`X`$ is a point process on $`G=\mathbb R\times F`$, with points $`(s_i,z_i)`$, satisfying the following hypotheses.

* Its law is stationary under translations by $`G`$ and invariant under $`(s,z)\mapsto(qs,qz)`$ for every rational $`q>0`$.
* The intensity is $`c\,ds\,dz`$ for $`0<c<\infty`$, and the ordered distinct pair intensity is its product square.

Thus both real times and finite coordinates are distinct almost surely. The [all-prime processes](../prime-lags/README.md#1-setting) with product pairs have such an extension after a common independent Haar translation of the labels. On $`\mathbb R\times n^{-1}K`$ divide the translated process by $`n`$ in both coordinates. Consistency comes from projection to residue zero, as in [the extension argument](../prime-peaks/coefficients.md#1-the-finite-coordinates).

Use **ergodic components for translations by $`F`$**. For a bounded interval $`I`$ of positive length let $`X_I`$ be the process on $`F`$ of finite coordinates with times in $`I`$. In a component let $`\gamma_I`$ be its measure of displacements per unit $`F`$ volume of roots, and let $`\sigma_I`$ be its centered count spectrum. A peak means an atom of $`\sigma_I`$. A pair of distinct points has a recurring finite displacement if $`z_j-z_i`$ is an atom of $`\gamma_I`$ for some bounded interval containing their times. Equivalently one can use just the windows $`[-k,k)`$ with positive integers $`k`$.


## 2. Results

**Theorem 1.** Having a recurring finite displacement, with equality allowed, is an equivalence relation on the observed points almost surely. Every nonsingleton class has a positive rate per unit $`G`$ volume. Its rate per unit $`F`$ volume in every time interval is that constant times the interval length. Moreover it splits into cosets of a single finite-dimensional rational subspace $`U\subset F`$ of dimension at least two. Every occupied coset in this splitting has a positive rate in the same sense.

**Theorem 2.** Mark one occupied coset in this splitting. On a stationary extension of each typical marked component, in a rational basis of $`U`$ of size $`r`$, there is a compact rotation

```math
(\mathbb R^r\times F^r)/\mathbb Q^r
```

with Haar phase and action $`z\mapsto(0,u z)`$ for a vector $`u\in F^r`$ with rationally independent coordinates. The phase gives a countable list of candidate finite positions together with their hidden coordinates $`y`$. Each position in this list also has a prescribed real time $`S(y)`$ if used. The mean occupancy given this phase is a function $`f(y)\in[0,1]`$. Each superlevel $`\{f>\delta\}`$ for $`\delta>0`$ has hidden volume in the time range $`S(y)\in I`$ proportional to $`|I|`$. The marked law here means summing over the cosets above any positive rate threshold and normalizing when this has positive mass.

**Theorem 3.** Let $`\mathcal K_F`$ be the Kronecker factor for $`F`$ within its ergodic components, including the component itself. The actual points at atoms of the conditional mean $`\Theta=\mathbb E[X\mid\mathcal K_F]`$ on $`G`$ are precisely the points in nonsingleton classes of Theorem 1. The remaining points have constant intensity conditionally on this factor.

For every fixed bounded interval $`I`$ of positive length the following events agree almost surely.

1. Some nonsingleton class is present.
2. There is a nonzero atom of $`\gamma_I`$.
3. There is a peak of $`\sigma_I`$.
4. Some point with time in $`I`$ lies at an atom of $`\Theta`$.

There is also an exact [law of the normalized masses](scales.md#2-laws-of-the-atoms) for both kinds of atoms. No coverage hypothesis is made. Recurrence here refers to averaging in the finite adèles. The results do not establish recurring real gaps, and do not settle the existence of a cover.


## 3. Proof guide

1. [Scaling](scales.md) averages over the window parameter jointly with the finite displacement or dual frequency, then applies a Wiener test.
2. [Classes](classes.md) turns these frequencies of occurrence into a collision estimate for a countable displacement cocycle.
3. [The drift](drift.md) extracts centers with finite additive error. The centers define a continuous character into the finite adèles modulo $`K`$, which lifts to a linear direction in a finite-dimensional rational space after extending scalars.
4. [Cosets](cosets.md) proves positivity in every occupied coset and rules out dimension one by the inverse condition on the physical direction.
5. [Coordinates](coordinates.md) constructs the lattice extension. The squared intensity for time windows forces the hidden distributions of disjoint intervals to have disjoint supports.
6. [Prediction](prediction.md) combines the lattice candidates with the Wiener test on the remaining points.


## 4. Finite checks

Run [the diagnostics](check.py) with assertions enabled.

~~~sh
python3 -IB check.py
~~~

The tests exercise 2,048 finite transforms, 12,288 smoothings, 61,440 threshold comparisons, 405 local lifts, 59,535 additive defects, 102,720 position projections, and 65,536 interval splits with 2,401 equality cases. These are checks of finite identities. The limiting and ergodic arguments require separate review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
