# Choosing a table

[Main results](README.md) · [Color assertion](transfer.md#3-one-color-on-each-primitive-form)

We continue with [the joint law](colors.md#5-limiting-probabilities). For a forbidden word its product integral with the system restrictions and unit weight is zero. We convert this statement into exact avoidance.

## 1. Finite levels and positive supports

In the one-slot space write $`\mu`$ for the product of Lebesgue measure on $`[0,C]`$, the uniform profinite law and the inverse limit group law. At a finite level retain

```math
Z^{(n)}=(x,r\bmod Q_n,\xi_n)\in B_n
  =[0,C]\times\mathbb Z/Q_n\times X_n.
```

Take $`Q_n`$ increasing by divisibility, eventually divisible by every fixed integer, including all fixed system moduli. Denote the projection by $`\pi_n`$ and the projected measure by $`\mu_n`$. Use $`\mathbb E_n`$ for the one-slot conditional expectation onto these data.

Fix $`\epsilon_0>0`$ with $`s\epsilon_0<1/4`$ for the number $`s`$ of slots of each system. Define measurable sets in $`B_n`$ by

```math
S_{a,n}=\left\{ \mathbb E_n 1_{\{g_a>0\}}>1-\epsilon_0\right\}.
```

We use the support of each $`g_a`$. We have

```math
\sum_a\int g_a\,1_{\{\pi_n Z\notin S_{a,n}\}}\,d\mu\longrightarrow0.
\tag{1}
```

Indeed the increasing data generate the one-slot sigma field, so the conditional expectations of the indicators converge in $`L^1`$ to the indicators. Also $`\mathbb E_n g_a\to g_a`$ in $`L^1`$.

Choose $`n`$ large so these errors are arbitrarily small, all required moduli divide $`Q_n`$ and the conditional cost of unsieved primes is below $`1/4`$ by [the prime estimate](fibers.md#3-residues-and-prime-restrictions). For each color other than the spare color take a compact set $`K_a`$ of density points of $`S_{a,n}`$ in its interior real range $`0<x<C`$, losing arbitrarily little measure. Use the Lebesgue density theorem in smooth coordinate charts for $`X_n`$ at each residue. The invariant probability has a smooth positive density in those charts, as follows from its local Haar measure description.

## 2. Excluding closed configurations

For any forbidden word $`(a_j)_{1\le j\le s}`$ there is **no** choice of

* $`x\in\overline D`$,
* an allowed residue vector $`r`$ modulo $`Q_n`$, passing the required prime tests there,
* a joint point $`(\xi_j)_j\in Y_n`$

for which

```math
(u_j(x),u_j(r),\xi_j)\in K_{a_j}\quad\text{for all }j. \tag{2}
```

Here $`D`$ denotes the current reduced domain. Suppose such a choice exists. Keep the residues fixed. Vary the real input and the joint group point in coordinate boxes of radius $`h`$ around the choice. The fraction with real input inside $`D`$ is bounded below for small $`h`$, even at a boundary point. Indeed a segment to a fixed interior ball supplies a ball of radius comparable to $`h`$ inside the box.

In each slot the projection from these boxes to its real and group coordinates is a smooth submersion by [the integral sections](fibers.md#1-the-joint-group) and the nonzero row. The fraction projecting outside $`S_{a_j,n}`$ tends to zero. In submersion charts the projected box is contained in a ball of radius $`O(h)`$ and its normalized measure has density $`O(h^{-k})`$ there, with $`k=1+\dim X_n`$. This follows by a bounded change of coordinates and integrating over the remaining variables, each of range $`O(h)`$. Now use the density point property.

Thus a set of positive measure has real input inside the open domain and every slot in its prescribed $`S_{a_j,n}`$. Given this joint finite data, the [conditional law](fibers.md#3-residues-and-prime-restrictions) gives each slot probability greater than $`1-\epsilon_0`$ of $`g_{a_j}>0`$, for almost all the data. By a union bound the chance of all these events and passage of all remaining primes is positive. Hence the product integral is positive, a contradiction. No independence between the slot fibers is required.

The set of compatible tuples of finite slot data in (2), before restricting to $`K_{a_j}`$, is compact. There are only finitely many systems and forbidden words. We may therefore take open neighborhoods $`U_a`$ of the compact cores in $`B_n`$ so that (2) is still impossible with their **closures** in place of the cores. Use empty neighborhoods for empty cores. The spare color is allowed everywhere since it occurs in no forbidden word.

## 3. Continuous probabilities

Choose continuous nonnegative functions $`w_a`$ on $`B_n`$ summing to one, with $`\operatorname{supp} w_a\subset U_a`$ for each nonspare color and

```math
\sum_a\|g_a-w_a\circ\pi_n\|_{L^1(\mu)}
```

as small as desired. In detail, use the conditional means $`\mathbb E_n g_a`$, setting them to zero off their cores for the nonspare colors and transferring this mass to the spare color. The change is small in $`L^1`$ by (1), the choice of the compact cores and convergence of the conditional means. Approximate these nonspare functions by continuous $`[0,1]`$-valued functions in $`L^1(\mu_n)`$, multiplying by continuous cutoffs equal to one on the cores with supports inside their respective open neighborhoods. Divide by the larger of one and their sum and assign the remainder to the spare color. This preserves the support condition and costs at most a constant times the approximation error.

Replacing all the $`g_a`$ by these finite-level probabilities changes the prescribed test integrals arbitrarily little. Telescope the products and use the bounded projected densities in [the joint law](colors.md#5-limiting-probabilities). For primitivity the arithmetic restrictions are still imposed on the whole profinite input.

## 4. Realizing the group coordinates

Take real numbers $`\beta_i`$ for the finitely many generators such that $`1,\beta_1,\ldots,\beta_k`$ are linearly independent over the rationals. For large positive integer $`L`$ use the continuous curve

```math
\gamma_L(t)=\exp\left(\sum_{i=1}^k\beta_i(Lt)^{b_i}E_i\right)\Lambda_n
  \quad(0\le t\le C).
```

There are two features.

1. At **every** real input $`x`$ the tuple $`(\gamma_L(u_j(x)))_j`$ lies in $`Y_n`$ whenever all the arguments lie in the indicated interval. This follows from the generators $`W_{i,I}`$ by expanding the logarithm.
2. As $`L\to\infty`$ this tuple is distributed according to the invariant probability on $`Y_n`$, independently in the limit of the real input under Lebesgue measure on the domain.

For the second assertion it suffices as before to use any box inside the domain. Write $`Lx=m+t`$ with $`m\in\mathbb Z^d`$ and $`t\in[0,1)^d`$. At fixed $`t`$ the polynomial in $`m`$ now has the shifts $`u_j(t)`$. Apply the [long-line proof](colors.md#4-the-joint-law-on-the-forms) with scale $`L`$. For each horizontal character in the finite obstruction list the leading coefficient in the chosen direction is independent of both $`t`$ and the starting point. It is a nonzero rational linear combination of the $`\beta_i`$, hence irrational. Thus the same proof is uniform in $`t`$. The boundary boxes contribute $`O(1/L)`$ for a fixed box. Integration in $`t`$ proves the assertion.

Consequently we may replace the finite-level points $`\xi_j`$ in the required integrals by $`\gamma_L(u_j(x))`$ for one sufficiently large fixed $`L`$, with arbitrarily small cost. The residue probabilities and the sieve are independent of the real variable, and the $`w_a`$ use only finitely many residue classes.

## 5. Rounding while retaining exact avoidance

For each residue $`r\bmod Q_n`$ on the one-slot space, subdivide $`(0,C]`$ into short intervals with rational internal breakpoints, taking the same subdivision for all residues. Give a cell the probabilities

```math
w_a(t_*,r,\gamma_L(t_*))
```

at a sample position $`t_*`$ in its interval. For sufficiently fine mesh, whenever a nonspare probability is positive, the points $`(t,r,\gamma_L(t))`$ for the **whole closed interval** are in $`U_a`$. This follows from uniform continuity and compact containment of the supports in the open sets.

Choose one color independently per cell with these probabilities. Every resulting choice using positive probabilities avoids all forbidden words, even if either incident cell can be used at a subdivision point. In fact a forbidden word would give a point of (2) with the neighborhoods in place of the cores by the first property of the curve. This includes every compatible residue input satisfying the finite prime tests, regardless of further primes.

For a fixed choice of colors the limiting counts are its real and profinite integrals by [the table limit formula](transfer.md#1-statement). As the mesh tends to zero the expectation of each integral tends to the one using the continuous probabilities on the curve. Distinct slot forms give distinct real arguments for almost every input since they are nonproportional. Thus eventually their cells are distinct, so the expectations factor, and we can use bounded convergence. For the variance use two independent copies of the integration variables. Almost surely all the real arguments across both copies are distinct as well since each individual form is nonzero. The same argument shows that the variance tends to zero. This gives a deterministic coloring meeting all finitely many requested accuracies. It proves the [color assertion](transfer.md#3-one-color-on-each-primitive-form).
