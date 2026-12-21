# Lifting a polynomial enlargement to the phase torus

[Main results and proof index](README.md)

## 1. The remaining rational directions

Use one factor and a comparable speed range from [the polynomial enlargement reduction](../slope-exterior/README.md#1-conditional-pairs). Write $`b=aB`$, let $`\gamma`$ be the positive gcd of its entries, and suppose

```math
\|b/\gamma\|
```

exceeds every fixed power of $`N`$ eventually. The rows in $`W`$ are in $`[M/C,CM]`$ for fixed $`C`$, $`M\ge\|a\|`$, and each has a representation

```math
v=b x_v,\qquad x_v\in\mathbb Q^d
```

of polynomial height. Polynomial means $`N^{O(1)}`$ throughout. We pass to subsequences when necessary.

For every fixed integer $`k\ge1`$ form the rational span of the integral columns $`j`$ with $`bj=0`$ and $`\|j\|\le N^k`$. Pass to a subsequence on which its dimension stabilizes for each fixed $`k`$. The limiting dimensions increase to their maximum $`d-r`$ at some fixed $`k_0`$. We have $`r\ge2`$. Indeed $`d-1`$ independent polynomial columns in this kernel would give a polynomial vector of signed minors proportional to $`b`$, contradicting the size of its primitive part.

Complete a basis of the span at $`k_0`$, chosen from its defining columns, to a basis of $`\mathbb Q^d`$ with $`r`$ standard unit vectors. Take these last vectors from a fixed set of indices on a further subsequence. Write $`\pi:\mathbb Q^d\to\mathbb Q^r`$ for the last $`r`$ coordinates in this basis. Its entries have polynomial height by Cramer's rule. If $`\bar b`$ is the restriction of $`b`$ to the selected coordinates, then

```math
b=\bar b\pi,\qquad bx=0\quad\Longleftrightarrow\quad
\pi x=0\quad\text{at polynomial height}. \tag{1}
```

The equivalence holds eventually at any fixed polynomial bound by clearing denominators and using equality of the spans at $`k_0`$ and any larger fixed $`k`$. Put $`y_v=\pi x_v`$. The $`y_v`$ are distinct and nonzero, since $`\bar b y_v=v`$.

## 2. Matching pair tests

Choose a positive integer $`L`$ large enough by divisibility that $`L\pi`$ is integral and $`L y_v/v`$ is integral at every label. No bound on $`L`$ is needed. With $`\tau`$ uniform on $`\mathbb T^r`$ make the replacements

```math
vt\longmapsto L y_v\cdot\tau,\qquad
(bt)j\longmapsto L\pi j\cdot\tau
  \quad(j\in\mathbb Z^d). \tag{2}
```

Use exactly the same numerator masks as at the original speeds. They depend on $`m\bmod v`$ at label $`v`$, hence are well defined. Two different winning labels have zero weight at equal original centers.

For any fixed radius parameter $`p\ge1`$, let $`Y_p`$ count ordered pairs of different winning labels with both errors at most $`1/(pN)`$ before multiplication by $`N`$, and let $`\widetilde Y_p`$ count them after (2). For each continuous compactly supported test $`\Phi`$ of the observed linear lattice at level one,

```math
\mathbb E Y_p\Phi(L_N(t))=
  \mathbb E\widetilde Y_p\Phi(\widetilde L_N(\tau))
  +o(1). \tag{3}
```

The tilde on the lattice means to make the second replacement in (2) in every column. Both pair expectations are bounded. In the scalar case each pair costs $`O(1/N^2)`$ by distinct centers. In the torus two independent directions have independent phases on using the integral vectors $`L y_v/v`$ and $`L y_w/w`$. Parallel ones have the **same** such vector, by applying $`\bar b`$ to their proportionality. So the scalar bound remains valid.

Use [the Fejér approximation](../slope-exterior/README.md#pairs-outside-the-enlargements) in the original $`d`$ variables, before evaluating either set of phases. Thus it suffices to match a polynomial number of Fourier coefficients at polynomial columns $`j`$, with a negligible error per ordered pair and frequency, meaning $`O_A(N^{-A})`$ for every fixed $`A`$. Write

```math
f=bj,\qquad h=\pi j.
```

We have $`|f|/v`$ polynomial on the chosen range.

If $`f=0`$, then $`h=0`$ by (1). For parallel label vectors equality is exact. For independent ones the reduced height $`\max(v,w)/(v,w)`$ is superpolynomial, since a polynomial-height proportionality of $`v,w`$ would lift by (1). The scalar pair integral then agrees with the product of its single means to negligible error. Indeed [the displacement calculation §§2–4](../slope-exterior/displacements.md#2-displacements-and-a-common-character) works at $`f=0`$ with $`q=1`$ and $`\theta=0`$. The zero character alone is selected in §4 there, and (10) there gives $`\lambda=\mu=0`$ in the product integral (3) there.

Suppose $`f\ne0`$. For any integral $`u\in\mathbb Z^r`$ with $`h\cdot u=0`$ use the two integers

```math
u_v=L y_v\cdot u/v,\qquad
u_w=L y_w\cdot u/w.
```

Every representation $`f=\lambda v+\mu w`$ at polynomial rational height satisfies $`h=\lambda y_v+\mu y_w`$ by (1), so $`\lambda v u_v+\mu w u_w=0`$. The [two-coordinate comparison](../slope-exterior/displacements.md#1-pair-and-torus-integrals) shows that the scalar integral with test $`e(ft)`$ agrees, up to negligible error, with the one under

```math
\tau=\bar b^\top t/L+u z,\qquad
t\bmod L,\ z\bmod1 \tag{4}
```

uniform independently, with test $`e(L h\cdot\tau)`$. In fact the test is still $`e(ft)`$, and the phases are $`v(t+u_v z)`$ and $`w(t+u_w z)`$. These masked hits and the test have period one in $`t`$. The comparison is uniform in the pair, column and choice of $`u`$, since a failure would give a contradicting sequence of choices.

At fixed $`N`$ take a rational basis of $`h^\perp`$ scaled to integral vectors $`u_1,\ldots,u_{r-1}`$, and use $`u=\sum_{i=1}^{r-1}T^{i-1}u_i`$ for integers $`T\to\infty`$. The law in (4) tends to Haar on $`\mathbb T^r`$. Indeed any integral character surviving the first variable is perpendicular to $`\bar b^\top`$, and a nonzero such character cannot annihilate every $`u_i`$ because $`\bar b h=f\ne0`$. Its frequency in the second variable is eventually nonzero. The masked hit products with their character are Riemann integrable. Taking this limit therefore matches the required torus integral with the same uniform error. Summing proves (3).
