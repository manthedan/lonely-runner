# Small amplitudes

[Statements](README.md) · [On the arcs](ordinary.md)

## 1. The two parameters

Apply the [random coloring of Product Residuals](../product-residuals/reduction.md#1-randomly-selected-lists) for the variant in Theorem 1. It suffices to prove (2) for fixed lists with the coprimality condition.

The proof for large amplitudes in [Product Residuals](../product-residuals/branches.md) does not use dispersion. Here are the exact requirements. Assume a sequence at fixed prime exponents with $`u\le .001`$ and a failure of (2), meaning a lower bound $`\gtrsim P/N`$ for the left side. Take a dyadic band

```math
|R_3(t;P_3)|\asymp A_3,\qquad
\int_{\mathrm{band}} |R_3(t;P_3)|\,|\mathcal S(t)|\,dt\gtrsim P/N.
\tag{3}
```

Such a band exists by the polynomial bounds and
$`\int|\mathcal S|\lesssim P/N`$. We have $`A_3\gtrsim1`$ by the latter bound. Suppose we can prove

```math
[A_3]\ge\delta u
\tag{4}
```

for some fixed $`\delta>0`$ whenever $`u`$ is sufficiently small, for arbitrary choices of the number and the exponents of the prime positions. Both constants should depend only on $`\kappa,\tau`$.

Then take [Product Branches, Theorem 2](../product-branches/README.md#2-simultaneous-bounds) at $`\delta_0=\delta/2`$. In (3) we may select a band in $`B_d`$ as in [Reduction §4](../product-residuals/reduction.md#4-comparable-levels), with $`[A_2]\ge[A_3]/2`$. The contradiction is now exactly [Projection](../product-residuals/projection.md) and [Comparing all subsets](../product-residuals/branches.md). In the latter proof use (4) for its only use of the transverse test there, the lower bound on $`a`$.

Using $`P_i`$ in these arguments makes no change of limiting exponents. In the one-row estimates use $`P_i`$ in that row, so the square and cube costs change by at most subpowers. In sampling rows at the common mesh, derivative costs relative to that mesh and the enlargements of hit widths are at most subpowers. In the application to simultaneous counts use one common subpower enlargement, permitted in the joint exclusion. The progression-free character estimate used below also works at each individual length. These conventions will continue on the diagonal.

Suppose now that (4) fails in the indicated uniform sense. We can take such sequences with $`u\to0`$ and $`[A_3]/u\to0`$. Take a sufficiently late diagonal, with

```math
D=N^u=N^{o(1)},\qquad D\to\infty.
```

Write $`\lesssim_D,\gtrsim_D,\asymp_D`$ for factors $`D^{o(1)}`$, a stronger convention. Every subpower bound on the individual sequences in [Reduction §§1–4](../product-residuals/reduction.md) can be taken to satisfy this stronger convention on the diagonal. Indeed each individual sequence uses a fixed positive $`u`$. Include the bounds on all data, all fixed derivative bounds in turn, $`d\asymp_D D`$, $`P_i\asymp_D P`$, $`A_3\asymp_D1`$, the divisor function up to $`N^{10}`$, $`\log N`$ and factors depending only on the number of positions.
 Retain (3) with $`\gtrsim_D`$.

## 2. An event for the combined sum

There is a set $`E`$ on the band with

```math
|E|\asymp_D P/N,\qquad
|\mathcal S|\gtrsim_D1,\quad
\sum_d |H_d|\lesssim_D1,\quad \max_d|B_d|\lesssim_D1.
\tag{5}
```

Indeed in the measure normalized by $`N/P`$ the band has mass $`\lesssim_D1`$ and the first factor of the pointwise bound

```math
|\mathcal S|\le (\max_d|\zeta_d|)\left(\sum_d |H_d|\right)\max_d|B_d|
```

after the weight has bounded square integral up to $`D^{o(1)}`$, by (7) of Reduction. The second has bounded cube integral in the same sense, by (5) there and $`\sum_b1/b\lesssim_D1`$ over distinct subproducts. Hölder thus allows truncation of both at suitable $`D^{o(1)}`$ heights retaining half the lower bound. Discard values of $`|\mathcal S|`$ too small to account for a quarter. This proves (5). At each such point $`\sum |H_d|\gtrsim_D1`$ even when restricted to $`|B_d|\gtrsim_D1`$, by decreasing the threshold sufficiently.

We claim that a subset of $`E`$ of measure $`\gtrsim_D P/N`$ has a rational assignment of cost $`\lesssim P/N`$. Here a finite family of radii $`W_q`$ at denominators $`q`$ gives all arcs of distance at most $`W_q`$ from $`a/q\bmod1`$. The cost is $`\sum q W_q`$. Importantly, the cost only uses the weaker convention relative to $`N`$.

Otherwise after passing to subsequences we can retain half of $`E`$ with an assignment saving

```math
\left|E'\cap\bigcup_{q,a}\{t:\|t-a/q\|\le W_q\}\right|
  \lesssim N^{-c}\left(P/N+\sum qW_q\right)
\tag{6}
```

for some fixed $`c>0`$ and every such family.
 Indeed greedily delete the part covered by any violating family at constant one. If this deletes half the mass, the union of all families has cost at most $`N^c |E|`$. The process takes finitely many steps since each deletion is at least $`N^{-c}P/N`$. Taking $`c\downarrow0`$ would give the claimed assignment on a subsequence. Thus if there is no such subsequence we can use (6).

Apply now [Product Residuals, Transverse §§2–5](../product-residuals/transverse.md#2-simultaneous-upper-bounds-on-the-second-list). The input there is precisely (5) restricted to $`E'`$, using $`|B_d|\gtrsim_D1`$ in the last observation after (5), and (6), with $`W_q=U/X`$ for its assignments. All calls there are after the use of dispersion to produce the assignment saving. For clarity, before taking the diagonal also include the uniform losses from the projection square, the raw tail level in (15) and the moments (19) and §5 there among the $`D^{o(1)}`$ losses. The sum of subtractions in $`B_d`$ is negligible by (6) as in §2 there. Dyadic selection in §3 uses the lower bound on the restricted sum in (5) and the upper square bound from Reduction. Branches at $`dt`$ in §4 use width $`O(D/X)`$ with $`D^{o(1)}`$ changes and the exact factor $`P_2`$ instead of $`P`$ in its Poisson formula. The Fourier separation applies with the ratios of lengths bounded by $`D^{o(1)}`$. Thus the contradiction in §5 proves the existence of our assignment.

## 3. A denominator band

Retain on a subset of $`E`$ of measure $`\gtrsim_D P/N`$ assignments

```math
t=a/q+\theta\bmod1,\qquad
(a,q)=1,\quad q\in\mathcal Q\subset[Q,2Q],\quad
|\theta|\asymp W,\qquad (\#\mathcal Q)QW\asymp_*P/N.
\tag{7}
```

This is [Common Steps, Overlaps §1](../common-steps/overlap.md#1-natural-widths-of-the-residuals) applied to the third residual. In detail $`Y_3\gtrsim N`$ and the natural cells of length comparable to $`1/(Y_3P_3)`$ meeting this level number $`\lesssim (Y_3P_3) P/N`$ by the square bound there. These estimates hold at the present scales by the same Parseval and central envelope estimates. Denominators $`\ge Y_3 P_3`$ in the family contribute at most $`\lesssim (P/N)^2`$ measure by spacing in the cells. Reduce the other fractions, placing all divisors in the family at a cost increase bounded by the divisor function, merge equal denominators and choose one representation per point. Offsets below $`N^{-10}`$ have negligible measure by summing over the $`O((Y_3 P_3)^2)`$ fractions. Now the number of dyadic choices of $`Q,W`$ costs only $`D^{o(1)}`$. This proves (7), with a cost comparison relative to $`N`$ only.

We henceforth denote the retained set by $`E`$.
