# Nilsequence inputs

[Main results and proof index](README.md)

Throughout these chapters $`[P]=\{1,\ldots,P\}`$ and $`e(t)=\exp(2\pi i t)`$. All tori and nilmanifolds carry normalized Haar measure. We record the precise inputs and two changes of convention.

## 1. One integer variable

Use [Green and Tao, *The quantitative behaviour of polynomial orbits on nilmanifolds*](https://arxiv.org/abs/0709.3562), abbreviated GT, with their [erratum](https://arxiv.org/abs/1311.6170). Only the single-variable results will be used. In particular we do not invoke the multiparameter Theorem 8.6.

Write

```math
\Psi(n)=F(g(n)\Gamma)
```

on a nilmanifold $`G/\Gamma`$ with filtration $`G_\bullet`$ of degree $`d`$ and adapted Mal'cev basis $`X`$. This means $`G`$ is connected, simply connected and nilpotent, the successive tails of $`X`$ span ideals, the filtration subgroups correspond to tails, and the ordered exponential coordinates $`\psi_X`$ identify $`\Gamma`$ with the integral vectors. The filtration starts at $`G_0=G_1=G`$. Use the right-invariant chain metric in GT Definition 2.2 and its quotient metric. A $`Q`$-rational basis has Lie bracket structure constants of rational height at most $`Q`$. A horizontal character is a continuous homomorphism $`G\to\mathbb R/\mathbb Z`$ vanishing on $`\Gamma`$. Its modulus is the length of its integer coefficient vector in the coordinates $`\psi_X`$.

We require $`g\in\operatorname{poly}(\mathbb Z,G_\bullet)`$, equivalently each coordinate of weight $`i`$ is a real polynomial of degree at most $`i`$ by GT Lemma 6.7. Here a vector of weight $`i`$ belongs to the Lie algebra of $`G_i`$ and falls outside that of $`G_{i+1}`$. By bounded complexity we mean fixed bounds on $`d`$, $`\dim G`$, rationality of $`X`$ and the Lipschitz norm of $`F`$, the sum of the supremum and the Lipschitz constant. We take $`|F|\le1`$. There is no bound on the coefficients of $`g`$. Affine reparametrizations by integers preserve these bounds. Finite products use the direct product group with basis ordered by weight and a Lipschitz function of the separate outputs. The coordinate projections are Lipschitz directly from the chain metric.

A finite orbit is $`\delta`$-equidistributed if the error in averaging any Lipschitz test against Haar measure is at most $`\delta`$ times its Lipschitz norm. Total $`\delta`$-equidistribution requires this on every arithmetic progression inside the index interval of length at least $`\delta`$ times the full length.

We use the following results.

* **GT Theorem 2.9.** If the basis is $`\delta^{-1}`$-rational, $`0<\delta<1/2`$, and the orbit fails $`\delta`$-equidistribution on $`[L]`$, some nonzero horizontal character $`\eta`$ has modulus $`\ll\delta^{-O(1)}`$. In

```math
\eta(g(n))=\sum_{j=0}^d c_j\binom{n}{j}\pmod1
```

one has $`\|c_j\|\ll \delta^{-O(1)}L^{-j}`$ for $`1\le j\le d`$. The constants depend only on dimension and degree. After multiplying $`\eta`$ by $`d!`$ the same bounds hold in ordinary powers with another fixed factor, by the integer coefficients of $`d!\binom{n}{j}`$.
* **GT Theorem 1.19.** For any fixed $`A>0`$ and starting rationality bound $`M_0\ge2`$, some $`M_0\le M\ll M_0^{O_A(1)}`$ gives

```math
g(n)=\varepsilon(n)h(n)\gamma(n)
```

with all three factors polynomial. On $`[P]`$, $`\varepsilon`$ stays within $`M`$ of the identity and changes by at most $`M/P`$ per step. The sequence $`h`$ takes values in a connected rational subgroup $`H`$ and is totally $`M^{-A}`$-equidistributed on $`H/\Gamma_H`$, where $`\Gamma_H=H\cap\Gamma`$. Its basis $`X'`$ consists of linear combinations of $`X`$ of rational height at most $`M`$. Finally $`\gamma(n)\Gamma`$ has period $`r\le M`$ and each of its cosets contains a representative with a positive power at most $`M`$ in $`\Gamma`$. The implicit constants may depend on dimension and degree.

## 2. Cyclic groups

Use [Manners, *Quantitative bounds in the inverse theorem for the Gowers norms over cyclic groups*](https://arxiv.org/abs/1811.00718), Definition 1.1.1 and Theorem 1.1.2. For fixed $`k\ge2`$ and $`\delta>0`$, on any sufficiently large prime cyclic group, every $`1`$-bounded function with $`U^k`$ norm at least $`\delta`$ correlates by at least $`c(k,\delta)>0`$ in absolute value with a $`1`$-bounded nilsequence of bounded complexity depending only on $`k,\delta`$. The sequence has the form $`F\circ p`$ with $`p`$ a polynomial map into a nilmanifold of degree $`k-1`$. We need only the qualitative dependence.

Here is the comparison for Appendix C of that paper.

* The coordinate homeomorphism in Definition C.5 makes the group connected and simply connected. Each layer modulo the next has the indicated additive coordinates. Indeed multiplying two elements of that layer adds the coordinates there by the commutator filtration. The ordered generators thus give a basis on each Lie algebra quotient and together a Lie basis. Every tail spans an ideal by the same strict increase of weight under brackets. The coordinates and integral lattice in Definitions C.5–C.7 are precisely those of GT Definition 2.1. The coordinate commutator in Corollary C.16 has bounded integer coefficients in binomial monomials of bounded degree. Its mixed quadratic terms give the Lie bracket, up to sign convention, so the GT rationality bound is fixed.
* The word metric in Definition C.18 is at most $`\dim G`$ times the GT chain metric. On each link use the ordered exponential word for the difference or its inverse. Both metrics pass to the quotient by infimizing over representatives. Thus Lipschitz bounds for the Manners metric suffice.
* Any map $`n\mapsto an+b`$ from $`\mathbb Z`$ into the cyclic group preserves affine cubes. By Definition C.10 and Remark C.4 its composite with $`p`$ is a polynomial map. **Proposition C.17** lifts this map to a polynomial $`\mathbb Z\to G`$. Propositions C.13 and C.14 give coordinate degrees at most the weights, which is the condition in GT Lemma 6.7. The lift needs no coefficient bound.

Consequently any fixed number of these cyclic functions, after separate affine restrictions along the same integer variable and a fixed Lipschitz combination, is a nilsequence of the kind in §1, with uniform complexity. A change of the integer coefficients or of the prime incurs no additional loss.

## 3. Finite covers for the rational factors

Fix a residue modulo $`r`$ in §1. We will freeze the smooth factor at $`a\in G`$ with $`d_X(a,1)\le M`$. We want to test $`h`$ by $`u\mapsto F(aub\Gamma)`$ where $`b\Gamma`$ is the rational coset for that residue. Write $`M^{O(1)}`$ for polynomial bounds with exponents depending only on the initial complexity, independent of the total equidistribution exponent $`A`$.

Choose $`b`$ with bounded coordinates of height $`M^{O(1)}`$. In detail take a representative $`c`$ with $`c^m\in\Gamma`$, $`1\le m\le M`$. The coordinates of $`c^{mn}`$ are polynomials of bounded degree integral at all integers $`n`$, so evaluating their binomial expansions at $`1/m`$ gives denominators $`M^{O(1)}`$. Reduce $`c`$ on the right by a lattice element to coordinates in $`[0,1)`$ by GT Lemma A.14. The multiplication polynomials of GT Lemma A.3 have bounded degree and rational height $`M^{O(1)}`$, so denominators remain polynomially bounded. This argument uses a separate denominator for each coset.

The intersections $`H\cap G_i`$ are connected by exponential coordinates and have rational Lie bases of height $`M^{O(1)}`$ in $`X`$, by the basis $`X'`$ and linear algebra in bounded dimension. They form a filtration on $`H`$ for which $`h`$ is polynomial, since the successive group differences lie in both factors of each intersection. GT Proposition A.10 supplies an adapted basis $`Y`$ of $`H/\Gamma_H`$ of height $`M^{O(1)}`$ in $`X`$. In particular the structure constants of $`Y`$ and both changes of Lie basis between $`Y`$ and $`X'`$ have that bound.

There is an integer $`D\le M^{O(1)}`$ for which

```math
\Lambda_b=\{u\in H:\psi_Y(u)\in D\mathbb Z^{\dim H}\}
\subseteq \Gamma_H\cap b\Gamma b^{-1}
```

is a lattice with basis $`DY`$. Indeed, multiplication and inversion in $`Y`$ have linear parts addition and negation and higher terms of bounded degree and height $`M^{O(1)}`$. Also $`u\mapsto\psi_X(b^{-1}ub)`$ in $`Y`$ coordinates is polynomial of such complexity with zero constant, by GT Lemmas A.2 and A.3. Take $`D`$ divisible by the denominators of these finitely many coefficients. Then the multiples of $`D`$ are closed under the group operations and conjugation as displayed sends them to integral $`X`$ coordinates. The subgroup has finite index in $`\Gamma_H`$, as one can reduce coordinates in order by right multiplication by powers of $`\exp(DY_i)`$ to leave each integer coordinate between $`0`$ and $`D-1`$. This also proves the asserted basis property. Its rationality is $`M^{O(1)}`$.

On this cover the test

```math
u\Lambda_b\longmapsto F(aub\Gamma)
```

is well-defined with Lipschitz norm $`M^{O(1)}`$. To see the bound, the distance from $`a`$ to the identity gives $`X`$ coordinates $`M^{O(1)}`$ by GT Lemma A.4. A chain link in $`DY`$ coordinates of length at most one has image difference in $`G`$ conjugated by $`a`$ and independent of $`b`$. In coordinates this is a polynomial of height in absolute value $`M^{O(1)}`$ with zero constant, so its size is $`M^{O(1)}`$ times the link length. Use the inverse difference if needed, use boundedness for longer links and take infima on the quotient.

Finally if $`\zeta`$ is a nonzero horizontal character for $`H/\Lambda_b`$ of modulus $`M^{O(1)}`$, then $`D\zeta`$ vanishes on $`\Gamma_H`$. Its coefficients in $`Y`$ are those of $`\zeta`$ in $`DY`$, and passage to $`X'`$ preserves a bound $`M^{O(1)}`$ by the linear basis change applied to the differential. The character remains nonzero by connectedness. This supplies a character on the space where total equidistribution is known.
