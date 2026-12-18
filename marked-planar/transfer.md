# Transferring all ordinary linear observations

[Main results and proof index](README.md)

We prove the [conditional identity](README.md#2-result) in scalar time. The torus version was proved in [the preceding chapter](fiber.md). For $`H>N^{10}`$ the two models have the same limiting count and marked lattice laws by [large generator coupling](reference.md#1-the-model) with $`n`$ itself. Indeed the norm of $`n`$ is at least $`N^{10-o(1)}`$, and independent-row competitors affect the masks with probability $`o(1)`$ by [the large generator estimate](../planar-moments/mixed.md#2-large-generators). We may thus take $`N^\epsilon\le H\le N^{10}`$ below. Use sign changes of the two axes as necessary to have positive generators.

## 1. Reductions

Fix a common principal level $`m_0`$ and nonnegative compactly supported continuous incidence test $`F`$ at this level. We may take products of chart tests, with one prescribed primary primitive column in the local chart. More explicitly we take compactly supported nonnegative Lipschitz tests on the frame matrices of the factors in local sections, prescribing a primitive index $`b`$ for the marked point in that chart. These tests determine inequalities of Radon measures, by local approximation. We may extend each function to a nonnegative bounded Lipschitz function supported in a fixed bounded neighborhood of the corresponding compact set in matrix space, retaining the original values on determinant-one matrices.

At a fixed time the test is summed over the primary incidences with marks $`r_N(j)`$ and multiplied by the two sparse winner counts with their diagonal omitted. The chart supports bound the number of such incidences uniformly. The sparse pair counts are uniformly integrable in the scalar model by [the unmarked theorem](../planar-moments/mixed.md#3-unmarked-conditional-second-moments). Thus the expectation converges along the chosen subsequence to the desired integral in the joint limiting law.

We use [the planar transfer lemma](../planar-moments/torus.md#2-admissible-tests-and-cuts). Its proof permits tests invariant under numerator changes by evaluations of $`m_0\mathbb Z^2`$. Indeed take each modulus there divisible by $`m_0`$, and compute each separated term at that enlarged period. The numerator residue, section and line quadrature formulas there already use such periods. The original test at period $`m_0`$ has unchanged mean. All periods here may also divide $`N!`$ before taking limits.

In both models we use triples of hits, at rows $`b_1,b_2`$ of the sparse labels and $`b_3=C_0 j`$ of the primary marker. Use the notation $`n_i,\xi_i`$ for their numerators and errors from [the raw estimates](reference.md#3-nonzero-numerator-levels). The third row uses a bounded horizontal window, and any negative speeds there may be treated by a separate sublist, reflecting the whole third row, numerator and error for the transfer lemma and undoing that sign inside the tests. In each sign the speeds are distinct for large $`N`$ by the fixed-window hypotheses and the diverging minimum scaled kernel length $`H/K`$.

Exactly as in [the marked triple comparison](../planar-moments/mixed.md#4-a-marked-triple-comparison), restrict first to three distinct centers, and impose a large fixed bound on all active raw counts at a fixed larger window. The shared-center probability tends to zero and the other deletion costs arbitrarily little by first moments and uniform integrability. The resulting scores have bounded sums over completions of any pair. Apply [the preliminary cuts and central-level deletion](../planar-moments/torus.md#4-using-the-upper-bound), using the shifted sparse inputs. This restricts to the prescribed cells and arithmetic cuts, with $`D|\ell|>0`$ where $`D`$ is the positive gcd of the three planar minors and $`\ell`$ the numerator level.

Use upper bounds by retaining only same-ray exclusions on the sparse labels and dropping the raw truncation. The two sparse masks have admissible expansions by splitting on the content of each label and the corresponding residue of its numerator, since content is at most $`Q^3`$ after the cuts there. Use smooth majorants bounded by one on arbitrarily small fixed enlargements of the two sparse intervals. The third error can have a fixed smooth cutoff equal to one over the range needed by the test. All error windows can be rescaled by a fixed constant as in the cited comparison.

## 2. A chart from three augmented rows

Put

```math
U=\begin{pmatrix}
b_1&b_2&b_3\\
n_1&n_2&n_3
\end{pmatrix}.
```

On the indicated triples $`|\det U|=D|\ell|`$ is a positive integer of size $`O(K)`$. Indeed subtract the evaluation at the time parameter of the first two rows of $`U`$ from its last row, leaving the row $`-\xi^T/N`$. This argument works identically in scalar and torus time.

Fix any observed factor, with data $`P,C`$, and suppress the factor subscript. For every column of any candidate chart frame, we need an index $`k\in\mathbb Z^d`$ and a numerator $`l`$ with bounded physical column $`(P k,z)`$ where $`z`$ is its scaled error. By Cramer's rule,

```math
\binom{C k}{l}=U r,\qquad
z=r^T\xi,\qquad r\in\mathbb Q^3. \tag{1}
```

Each Cramer numerator is also $`O(K)`$ by the same row subtraction on the matrix with one column replaced. Enumerate all $`r`$ with reduced numerators and denominators of these bounded sizes. Only subpower many choices are needed, at most one per actual column. For any fixed $`r`$, the upper two equations in (1) have at most one solution $`k`$ in a fixed bounded horizontal window for large $`N`$, by the exclusion of bounded kernel vectors.

For each candidate tuple of columns require $`l=r^T(n_1,n_2,n_3)^T`$ integral. Prescribe the residues of the index columns $`(k,-l)`$ modulo $`m_0`$ to make their matrix the identity there. The physical column matrix $`M`$ has integral determinant since the original frame is unimodular. Thus we can impose determinant one by a Lipschitz cutoff on the determinant equal to one at one and supported in $`(1/2,3/2)`$. Sum the prescribed chart test on all such frames. This is exactly testing the observation at the old principal level.

At the primary frame require

```math
M b=(P_0 j,\xi_3).
```

Both sides are points of the same lattice. On the compact support distinct points are separated by a fixed positive distance, so this equality too may be imposed by a fixed Lipschitz cutoff on the difference. Primitivity of the designated point follows from primitivity of $`b`$. The sign in the display and in (1) uses the actual unreflected row and error. The construction with these bounds gives an exact nonnegative test on the indicated triples before any approximation.

## 3. Admissible expansion

Use a reduced horizontal basis as in [the compact calculation](../planar-moments/compact.md#1-the-horizontal-character). Thus write $`k=V u`$ by a unimodular integral change of coordinates with

```math
|P V u|\asymp \max_i |u_i|/L_i,\qquad
\prod_i L_i\asymp N,\qquad \min_i L_i\to\infty.
```

Work in a fixed rectangular enlargement $`|u_i|\le C_* L_i`$ containing all possible chart columns. Split each $`u_i/L_i`$ into intervals of length at most $`N^{-\gamma}`$, of that length away from the boundary. Split the primary marker position $`P_0 j`$ on a mesh of the same width. Its mesh cell and its mark are individual third-label tests. The constant $`\gamma>0`$ will be sufficiently small.

At fixed choices of $`r`$ the integrality and prescribed congruence for each $`l`$ are tests on the three numerators modulo subpower moduli by (1). The residue for each $`k`$ fixes $`u`$ modulo $`m_0`$. Evaluate the bounded chart functions and determinant and point cutoffs at the mesh representatives for the horizontal arguments and at exact vertical arguments $`r^T\xi`$. This gives bounded functions with subpower Lipschitz constants in the errors on the fixed error box. The horizontal approximation error is $`O(N^{-\gamma+o(1)})`$ uniformly after summation, since there are subpower many tuples of $`r`$ and at most one tuple of possible indices per choice. No lattice-compactness assumption is needed for this latter bound.

It remains to test the two integral equations in (1) for $`C k`$. Writing $`r=(a_1,a_2,a_3)^T/g`$, the number of choices in a mesh box with the given residue is

```math
\int_{\mathbb T^2} \prod_{i=1}^3 e(-a_i b_i^T\theta)
\sum_{u\ {\mathrm{in\ box,\ residue}}}
e(g (C V u)^T\theta)\,d\theta,
  \qquad e(t)=\exp(2\pi i t).
```

The three outer factors separate in the three labels. The inner sum has $`L^1`$ norm $`N^{o(1)}`$ by [the product kernel bound](../planar-moments/compact.md#3-testing-a-basis). Indeed the residue conditions give interval kernels with frequencies from the columns of $`g m_0 C V`$. The dyadic Fejér majorants for these kernels have product integral one at each choice of scales, since $`g m_0 C V u=0`$ with $`|u_i|\ll L_i`$ forces $`u=0`$. Hence the total cost is at most a constant times $`(1+\log N)^d`$.

Combining all frames gives at most $`N^{C\gamma+o(1)}`$ total coefficient mass with $`C`$ depending on the fixed dimensions. Take $`C\gamma`$ less than the exponent allowed in the transfer lemma. The uniform approximation cost is negligible in the integrals as well, since the total raw mass on the selected cells of nonzero levels is bounded by that lemma applied to a smooth majorant and by the torus area bound.

## 4. Conclusion

Transfer the expanded test and return to the exact nonnegative test on the torus. Drop the cell and nonzero-level restrictions there, and restore the full enlarged sparse intervals for an upper bound. The same-ray masks are precisely the torus winners. The resulting mixed expectation passes to the joint torus limit by uniform integrability of the pair count and the compact chart bound. As the enlargements shrink, [the torus identity](fiber.md#4-identification) bounds the original integral above by

```math
\mu_1\mu_2\,\mathbb E\sum_{\mathrm{prim}} r F.
```

Indeed the marked ordinary law on the right is the same for scalar and torus time by the [marked incidence formula](../progressions/incidence.md#4-prime-averaging-at-a-marked-incidence), using identical horizontal indices, marks and physical positions. Equivalently the two first-moment laws agree by that formula and its position-residue identification applied to the starred and original forms separately. The same upper bound applies to $`1-r`$. The sum of the two bounds is attained by the [unmarked conditional pair identity](../planar-moments/mixed.md#3-unmarked-conditional-second-moments). Thus both are equalities. Exhaustion in the charts and principal levels proves [the theorem](README.md#2-result).
