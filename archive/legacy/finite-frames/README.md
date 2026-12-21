# Joint lattices of recurrent finite displacements

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

For a random point process with rational scaling and product pairs, finite displacements that recur determine ordinary real lattices. We identify their joint distribution, including the local physical and hidden directions. The proof splits a time parameter into two independent coordinates, giving commuting actions on disjoint pairs of primes. It uses the classification of invariant measures of unipotent groups.

## 1. A product law

Use [the stationary process](../finite-blocks/README.md#1-stationary-process) on $`G=\mathbb R\times F`$, with $`F=\mathbb A_f`$ the finite adèles, $`K=\widehat{\mathbb Z}`$ and $`|K|=1`$. The process has finite positive intensity, product factorial pairs and invariance under translations and simultaneous positive rational dilations $`D_q`$. Extra marks in a standard Borel space are allowed. Work with the components $`\omega`$ for translations of $`F`$ and [the ordered cosets](../finite-blocks/components.md#1-rates-and-ordering) of points with recurring finite displacements.

For one such coset use [the two rational spaces](../finite-siegel/README.md#1-the-two-rational-spaces) $`U,V\subset F`$ of finite displacements and frequencies. Put $`d=\dim U=\dim V\ge2`$. Physical evaluation extends to $`\lambda:U\otimes F\to F`$, and the drift $`u\in U\otimes F`$ satisfies $`\lambda u=1`$, $`V=U^*u`$. Write $`P=1-u\lambda`$. Two cosets are in the same **block** if there is a rational isomorphism $`M:U_i\to U_j`$ and a finite idèle $`b`$ satisfying

```math
Mv=bv\quad(v\in U_i\subset F),\qquad M u_i=b u_j.
\tag{1}
```

A finite idèle has a multiplicative inverse in $`F`$.

Take the [hidden-position metric and finite subgroup](../finite-siegel/lattices.md) from the time window $`[0,h)`$, $`h>0`$. Write $`|v|_h`$ for the resulting Euclidean norm on $`U\otimes\mathbb R`$ and $`M_f=\prod_p M_p\subset\ker\lambda`$ for the compact open subgroup. With $`v_f`$ the finite diagonal of $`v`$ set

```math
D=\{v\in U:\lambda(v_f)\in K,\ Pv_f\in M_f\},
  \qquad \Delta=\operatorname{covol}(D).
```

This is a full lattice. Equip it with the norm $`\Delta^{-1/d}|v|_h`$ and identify the resulting Euclidean space isometrically with $`\mathbb R^d`$ using a uniform orthogonal frame, independently in each coset. At each prime $`p`$ the completion comes with a splitting

```math
D\otimes\mathbb Z_p=u_p\mathbb Z_p\oplus M_p,
\tag{2}
```

a line and a complementary hyperplane over $`\mathbb Z_p`$. The splitting remembers neither a generator nor a basis.

**Theorem 1.** Select finitely many indices in distinct blocks, with dimensions fixed. Allow any further measurable component and time restriction invariant under

```math
(\omega,h)\mapsto(D_q\omega,qh)
  \qquad(q\in\mathbb Q_{>0}). \tag{3}
```

The total restriction, including the index and dimension conditions, must have positive probability for a positive measure set of $`h`$. Then for almost every $`h>0`$ the conditional law at that $`h`$ is as follows.

* The normalized real lattices are independent Haar unimodular lattices.
* Given these lattices, all the splittings (2) are independent over the primes and the selected indices. In any basis of the lattice, each splitting has the uniform law under $`SL_d(\mathbb Z_p)`$.

The probability of the restriction is constant for almost every $`h`$ by invariance under a dense subgroup of translations of $`\log h`$. The result includes the dependence between line and hyperplane at a single prime.

## 2. Consequences

A prime divisor of $`z\in F`$ means a prime $`p`$ where $`z_p\in p\mathbb Z_p`$.

**Theorem 2.** Almost surely for all the cosets at once, two nonzero elements of the spaces $`U_i,V_i`$ have infinitely many common prime divisors exactly in the following cases.

* Both are displacements in a common block, say $`v\in U_i,w\in U_j`$, and $`w`$ is a rational multiple of $`M v`$ for the map in (1).
* Both are frequencies in a common block, say $`a u_i,b' u_j`$, and $`b'`$ is a rational multiple of $`a M^{-1}`$.

This includes $`i=j`$ with $`M=1`$. The map (1) between any two cosets in one block is unique up to rational scalar. In particular two nonzero elements of any single space $`U_i`$ or $`V_i`$ have a ratio in $`F`$ only if that ratio is rational, in every dimension.

Let $`Y`$ be the union of the cosets and $`\Pr_\omega`$ the law in a component.

**Theorem 3.** On any positive component event invariant under all $`D_q`$ and for every fixed bounded time interval $`I`$, the essential infimum of

```math
\Pr_\omega\{Y(I\times K)>0\}
```

is zero. This holds even with infinitely many cosets in the process. The component mean number of points can remain fixed and positive.

## 3. Proof

* [Frames](frames.md) gives a local obstruction to linking different blocks. It constructs the two independent scale coordinates and their arithmetic actions.
* [Positive entropy](positive.md) uses the [mean value theorem](../finite-siegel/README.md#2-exact-mean-values) and intersections of translates under two large primes.
* [Compact orbits](orbits.md) bounds relative entropy by a coding argument and constructs conditional measures along expanding groups.
* [The second action](second.md) forces an invariant unipotent subgroup by counting rational matrices in a conditional entropy estimate.
* [Homogeneous components](groups.md) uses the unipotent measure theorem. Local algebra excludes all proper projections and all graphs across different blocks, proving Theorem 1.
* [Common primes and empty windows](windows.md) proves Theorems 2 and 3.

## 4. Checks

With Python 3.10 or later and assertions enabled run [the finite checks](check.py).

~~~sh
python3 -IB check.py
~~~

The diagnostics check 96 frame changes on 3,744 vectors, with 1,248 inclusions. There are 3,888 base steps using 7,776 compensating powers and 972 commutation tests. Congruence charts for the entropy argument use 2,166 matrices, testing 1,192,326 ordered pairs with 241,320 same-coset outcomes. There are 96 quadratic examples with their reductions, 32 showing rank loss one. The local divisibility checks use 23,382 pairs of a column and a row pairing to one, with 4,104 single hits, 768 simultaneous primal hits, 768 simultaneous dual hits and 1,649 across two mixed tests. The diagnostics address finite calculations only. The entropy and distribution results rely on the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
