# Prime denominators and one prescribed column

[Main results and proof index](README.md)

## 1. Rational changes of time

Retain [the ordinary data and candidates](candidates.md). We use the transformation from $`\theta`$ to $`t=j\theta/p`$ for positive integers $`j`$ and primes $`p\nmid j`$. It acts bijectively on the ordinary observations at all principal levels, preserving their joint Haar law. It identifies rational columns in the source and target at every layer. The real position and finite coordinates transform by

```math
(x,z,k)\longmapsto (x,jz/p,k),\qquad
(u,l,k)\longmapsto(u,jl/p,k). \tag{3}
```

Indeed use $`D_\rho=\operatorname{diag}(I_d,\rho,I_r)`$ on the extended space, with $`\rho=j/p`$. In a source frame the target integral module consists of $`q\in\mathbb Q^{d+1+r}`$ with $`D_\rho\Gamma q`$ integral at every prime, now using extended $`\Gamma`$. It lies between $`jp\mathbb Z^{d+1+r}`$ and $`(jp)^{-1}\mathbb Z^{d+1+r}`$, and is read at a fixed level. It has every integral layer, since in the original variables the condition involves only divisibility of the original vertical integer. More explicitly one may solve the finitely many congruences at each prime dividing $`jp`$ in the linear coordinates, keeping the layer fixed, by invertibility of the linear orientation there. An adapted rational basis $`C`$ of this module has determinant $`p/j`$ with positive orientation, by the index of the imposed local vertical conditions. Its layer block can be taken to be the identity and its bottom left block zero. Thus the target frame and orientation are $`D_\rho M C,D_\rho\Gamma C`$. Every fixed precision uses only fixed finer precision at the source. Using $`1/\rho`$ for the inverse proves bijectivity.

This is exact in the finite model in original coordinates. The target time is uniform on an interval of length $`jN!/p`$, eventually a multiple of each fixed period. Consequently the limiting ordinary law is preserved, also for the countable inverse limit. Equation (3) applies to fixed rational columns on local charts in a common sufficiently fine finite system. All horizontal decisions pull back to the same rational columns in the source. We test vertical integrality separately at the target.

## 2. The prime choices

Use one prime for every assignment

```math
a=(\mathbf h,r),\qquad 1\le r\le M_0,
```

where $`M_0`$ is a fixed number of repetitions of each tuple. Fix $`J`$ finite and nonempty. Choose a separate finite pool $`\mathscr P_a`$ of primes for each assignment, with all pools disjoint and avoiding the prime divisors of $`J`$. The primes can be required arbitrarily large, in particular

```math
p>\max J\cdot\max(1,\max_i V_i)/\delta.
```

The harmonic sums $`S_a=\sum_{p\in\mathscr P_a}1/p`$ may all exceed any fixed constant by divergence of the prime reciprocal sum. Choose $`p_a`$ independently from each pool with probabilities $`1/(p S_a)`$.

For the chosen primes impose in every represented class and every assignment

```math
l(c_{i,h_i})\equiv0\bmod p_a, \tag{4}
```

using the dummy marker where applicable. In a fixed class this is conditioning by the product of the weights $`U_{a,p_a}`$ where

```math
U_{a,p}=\frac{1_{p\mid l(c_{i,h_i})}}{\pi_p},
\qquad
\pi_p=
\begin{cases}
  1/p,&d\ge2,\\
  1/(p+1),&d=1.
\end{cases}
```

For fixed prime choices this product has mean one under the candidate sampling law, and the different classes still have product law on the ordinary data and candidate indices.

For $`d\ge2`$, even given the real linear lattice, all finite horizontal coordinates and the choices of columns, these divisibility tests at distinct primes are independent with the stated probabilities. To see this change the last row of the finite linear orientation by any linear combination of the horizontal rows at a chosen prime. The sampling rule is unchanged and Haar measure is invariant. The horizontal vector of the tested column is primitive, so these changes run through all residues of the last entry modulo that prime. The actions at different primes are independent. This argument works for one test per prime, even with the same column used repeatedly. For $`d=1`$ the finite orientation at the marked primitive vector is uniform on primitive finite pairs, with unit horizontal restriction only at the primes of $`J`$. At any other prime the probability of vertical divisibility is $`(p-1)/(p^2-1)`$ and the different primes are independent.

Denote the resulting expectation, including the prime choices, by $`\mathbb E_\circ`$. It uses no information from the actual bits. The conditional statements of [Candidates §4](candidates.md#4-averaging-the-bits) therefore continue to hold given all these ordinary variables.

## 3. Forgetting other prime tests in one class

Consider a bounded test of absolute value at most one using the ordinary data and candidates of a **single** represented class. It may also depend on the primes in a specified set of assignments $`I`$, but must be independent of the remaining prime choices as a function of its arguments. For its expectation under $`\mathbb E_\circ`$ we can omit all conditions (4) outside $`I`$ at a cost at most

```math
\left(\prod_a(1+2/S_a)-1\right)^{1/2}. \tag{5}
```

In fact the other classes integrate to one for every prime choice. For $`a\notin I`$, averaging the weight over its pool gives

```math
V_a=\sum_{p\in\mathscr P_a} U_{a,p}/(p S_a).
```

These variables are independent of one another and of the retained divisibility tests, with mean one and variance at most $`2/S_a`$, by §2 and disjointness of the pools. Thus under the remaining conditions the mean square of $`\prod_{a\notin I}V_a-1`$ is bounded by the square of (5). This proves the assertion. We will retain either one assignment, or two repetitions with the same tuple. No simultaneous replacement in several classes is asserted. The error in (5) can be made as small as desired at fixed $`L,M_0`$.

## 4. Law at a target time

Fix such an assignment $`a=(\mathbf h,r)`$ and $`j\in J`$. Suppose only its condition (4) is kept in the class, or also that of another repetition of the same tuple. For a test using just the ordinary data and the corresponding single candidate, the law is dominated by four times the normalized primitive incidence on the window of [Candidates §3](candidates.md#3-sampling-candidates) with the retained conditions. Indeed the same domination held before imposing them. Their probabilities in that incidence law are exactly the products of the same $`\pi_p`$, by the primitive finite orientation law. In dimension one the normalized incidence was used directly.

At time

```math
t_{a,j}=j\theta/p_a \tag{6}
```

this candidate is integral and primitive. Indeed division of the vertical coordinate is allowed by (4). At primes of $`j`$ the original horizontal coordinate has a unit component, and at all other primes where the vertical coordinate changes valuation it is being divided. Its real horizontal norm and absolute error at (6) are both below $`\delta`$. Equation (3) maps the indicated primitive incidence to an ordinary target primitive incidence restricted by the position and full finite vector of the candidate alone, with normalization. In detail, the transformation preserves the underlying ordinary law, permutes the rational columns, and on the retained candidates it is bijective onto the primitive target columns satisfying the transported window, residue and reverse primitivity tests. All these tests use only the one column. Thus given that column's position and finite vector, the unweighted reference law on the other variables is unchanged. This holds also with a second prime condition on the same column.

In dimension at least two this gives the full product intensity of independent rational columns by [Central rays, formula (5)](../central-rays/profile.md#2-independent-columns-at-a-marked-primitive-vector). At a nonzero layer the same intensity follows in every dimension by uniform translation of a free offset, with its finite-coordinate lift, as in [Horizontal §2](../progressions/horizontal.md#2-independent-extra-offsets-and-dimension-one). Neither intensity depends on the marker's position and residues. In unrepresented classes the ordinary law is unchanged. These conclusions will only be used after the bounded comparison (5), keeping track of the constant four from sampling.
