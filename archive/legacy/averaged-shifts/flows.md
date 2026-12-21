# Invariant functions of the limiting shears

[Main results and proof index](README.md)

## 1. Active directions

In the finite [system of presentations](README.md#1-the-averaged-shift-theorem), temporarily use only ordinary and fixed-complexity polynomial nilmanifold observations. In each factor we can use the [full coefficient observation](../nil-marks/coefficients.md#2-the-observation) after its [reduction](../nil-marks/reduction.md). The law of finitely many such systems, using one combined reduction in each factor, is [product Haar](../nil-marks/coefficients.md#3-the-limiting-measure). Take any fixed sufficiently divisible principal level.

Study the one-parameter action by left multiplication by the ordinary shears

```math
S_s(x,z,k)=(x,\ z+s(\lambda x+\xi k),\ k), \tag{1}
```

with separate fixed real rows $`\lambda,\xi`$ in each factor. Call a column active in the factor if $`\lambda\ne0`$ or $`\xi k\ne0`$. The remaining systems are defined as follows.

* If $`\lambda\ne0`$, retain nothing from this factor.
* Otherwise retain the linear observation and the offsets restricted to the lattice of $`k\in\mathbb Z^r`$ with $`\xi k=0`$. This sublattice is saturated, so a fixed unimodular change of basis puts the retained offsets first. Retain the coefficient data restricted to this same system.

**Lemma.** The invariant functions of the simultaneous flow are precisely the functions of the remaining systems, modulo null sets. Thus the averages over $`0\le s\le T`$ converge in $`L^2`$ as $`T\to\infty`$ to conditional expectation on those systems.

We give the proof at a fixed level. Increasing levels cause no issue by approximation. We use the following notation for one factor. Let $`E=\mathbb R^{d+1}`$, $`F=E\oplus\mathbb R^r`$ with the last summand for the layers, and

```math
G=\mathrm{SL}(E)\ltimes E^r,\qquad
\mathcal G=G\ltimes U.
```

Here $`U`$ is the [nilpotent coefficient group](../nil-marks/coefficients.md#1-the-coefficient-group-and-its-lattice) on $`F`$ with Lie algebra of the form

```math
\bigoplus_{b\ge1}\mathcal P_b(F)\otimes V_b,
```

where $`\mathcal P_b`$ denotes homogeneous polynomials of degree $`b`$ and the multiplicities $`V_b`$ are fixed rational spaces. The action is by inverse substitution. Include the case $`U=1`$. The spaces with Haar probability are the quotients by the indicated principal lattices, using logarithmic coordinates in rational bases with fixed divisibility. The restriction to retained offsets discards monomials containing any omitted variable, and maps the lattice onto the corresponding lattice. The fixed integral change of layer basis preserves the congruence conventions.

## 2. A nonzero horizontal shear

Suppose $`\lambda\ne0`$. Conjugating by fixed translations in the offsets makes $`\xi=0`$, since $`\lambda`$ maps onto $`\mathbb R`$. Now (1) is a nontrivial elementary unipotent flow up to a choice of linear coordinates. A square-integrable invariant function is invariant under all of $`\mathrm{SL}(E)`$ by [the elementary invariance argument](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step).

It follows by contraction that the function is invariant under $`E^r`$ and under the exponentials of every coefficient monomial involving a variable from $`E`$. Indeed each vector in $`E^r`$ translates the individual offsets and can be treated one component at a time. A one-column translation contracts under a suitable determinant-one diagonal group in a suitable basis. For a monomial involving one linear variable to a positive power and otherwise only layer variables, use the same argument on the dual. Such powers in varying linear coordinates span all homogeneous polynomials in the linear variables. Contraction gives invariance since conjugating a transformation by elements preserving the function leaves the norm of its action minus the function unchanged. Finally every monomial using only layer variables occurs by taking a bracket of an offset translation with one of the linear-variable coefficient directions. This uses inverse substitution, differentiating once in a linear variable and multiplying by one layer variable. Thus the invariant function is fixed by the connected group $`\mathcal G`$, hence is constant.

There are no nonzero eigenfrequencies either. A diagonal conjugation rescales the flow by an arbitrary positive constant, so one such frequency would give uncountably many orthogonal nonzero vectors in a separable Hilbert space. This excludes these factors from joint invariants even in a product with any of the other flows. To recall the argument, a nonzero invariant vector in the tensor product of the mean-zero space of this factor with the remaining space would give a nonzero Hilbert–Schmidt intertwiner from the conjugate of the latter to the former. Composing with its adjoint would give a nonzero compact positive operator commuting with the flow on the mean-zero space. A positive eigenvalue gives a nonzero finite-dimensional invariant space, hence a simultaneous eigenvector for this abelian flow, a contradiction.

## 3. Translation in the offset directions

In the remaining factors $`\lambda=0`$. Use the changed basis of §1 in each factor. Write $`r_0`$ for the number of retained offsets, $`s_0=r-r_0`$ and $`\xi=(0,\xi_*)`$, so the entries of $`\xi_*`$ are linearly independent over $`\mathbb Q`$. If $`s_0=0`$ the action is trivial. Otherwise consider the kernel of restriction to the retained observation,

```math
L=E^{s_0}\ltimes I,
```

where $`I`$ is the kernel in $`U`$ of restriction to $`E\oplus\mathbb R^{r_0}`$. Its Lie algebra consists of the polynomials all of whose monomials use at least one of the omitted layer variables. As in [the one-offset fiber](../translated-colors/fiber.md#1-the-coefficient-fiber), $`L`$ is simply connected and nilpotent. Indeed an offset bracket lowers linear degree and a bracket of many coefficient entries vanishes by nilpotence. More explicitly, in any nonzero iterated bracket only a bounded number of coefficient entries can occur and each of them brings bounded degree for differentiation. The rational brackets and the lattice from §1 give a compact nilmanifold $`L/\Gamma_L`$, with $`\Gamma_L`$ the intersection of the level lattice with $`L`$.

The retained group embeds by giving zero coordinates to the omitted translations and ignoring the omitted variables in its polynomials. Over a local section $`R`$ of its quotient the fiber consists of $`Rn`$ modulo the full lattice with $`n\in L/\Gamma_L`$. Its conditional probability is Haar in $`n`$, by invariance or by disintegrating the semidirect product. Use coordinates

```math
R=(M,1)(1,z_0),
```

where $`M`$ is the retained ordinary frame with linear block $`K`$ and $`z_0`$ is the coefficient in this chart. Let $`e`$ be the last coordinate vector of $`E`$ and $`w=K^{-1}e`$. Time one in (1) acts on the fiber by left multiplication by

```math
l=(1,z_0)^{-1}(w\,\xi_*,1)(1,z_0). \tag{2}
```

Here $`w\,\xi_*`$ denotes the omitted translations with these columns. The formula follows by conjugating the physical translations $`e\,\xi_*`$ by $`R`$.

For each nonzero horizontal character $`\chi`$ of $`L/\Gamma_L`$, the law of $`\chi(l)`$ has no atom at zero modulo one. Indeed the real lift obtained by applying its differential to $`\log l`$ is a polynomial in $`w,\log z_0`$, homogeneous linear in $`w`$. It is a sum of the entries of $`\xi_*`$ times polynomials with rational coefficients, by rationality of the character in the logarithmic lattice coordinates and the finite adjoint expansion. If it vanished identically, independence of the entries of $`\xi_*`$ would give identical vanishing for each single omitted column separately. Thus the differential would kill the linear span of all conjugates of the omitted translations by the retained coefficient group. This span surjects onto the abelianization of $`\operatorname{Lie}(L)`$. It contains the translations and, by differentiation, their brackets with the retained coefficients. The latter span every coefficient monomial with exactly one omitted variable, counted with multiplicity. Every monomial with at least two omitted variables occurs in $`[E^{s_0},\operatorname{Lie}(I)]`$, using differentiation of a monomial with one fewer omitted variable. This would make the character zero. Finally the law of $`w,\log z_0`$ on each chart is absolutely continuous by Haar measure and the submersion $`K\mapsto K^{-1}e`$, proving the assertion for the nonconstant polynomial.

In the product of fibers the same assertion holds for every nonzero horizontal character. It is enough to vary the retained coordinates of a single factor having nonzero component, using independence. The characters are countable, so for almost every retained observation the product translation acts ergodically on its fiber. For instance the [one-variable nilmanifold criterion](../translated-colors/fiber.md#2-the-averaging-claim) gives convergence to Haar of averages along the powers of the fixed translation, since no nonzero horizontal character of the step vanishes modulo one. Consequently every invariant function depends only on the retained systems, as claimed. Their own functions are fixed by (1), so the usual mean ergodic theorem proves the convergence assertion as well.
