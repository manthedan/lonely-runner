# From a four-circuit to a forbidden index

[Overview](README.md) · [Affine rows](rows.md) · [The argument at one half](../panel-spectrum/README.md)

We show that a limiting ordinary record with the homogeneous hypotheses of [the theorem](README.md#1-the-theorem) at $`a=1/q`$, $`q\ge2`$, has zero four-circuit intensity. We use the arithmetic and finite Fourier estimates proved for frequency one half, giving the precise changes below.

## 1. The arithmetic record

Suppose a four-circuit has positive probability. Use [Arithmetic windows](../panel-spectrum/windows.md), with the following changes.

* In §1 omit the binary sign assertion. The extension rule and the cut at a moving prime in that section apply for the present $`q`$. The [circuit representation](../panel-spectrum/profiles.md#1-hypotheses) also holds at this $`q`$. Thus some fixed prime $`b`$ has a valuation level of positive label proportion on which a whole four-circuit occurs with positive probability. Indeed a circuit with a unique minimum block is negligible as the prime increases, and pairs in common small blocks cost $`O_R(1/j)`$ at block parameter $`j`$. A circuit meeting a large singleton block gives positive intensity for four entries there by Hölder for the profile integrals. Restricting to that block and dividing by the common power of $`b`$ preserves the event with positive probability, testing the subset probabilities between successive powers of $`a`$.
* Use §§2–3 there with the same group $`\Gamma`$, offsets, mark space and common periods. Single and pair probabilities are now $`a,a^2`$. The arguments about distinct centers and shared centers use the same roughness and mean errors. The intensity on the ordinary window $`K=(0,1,R)`$ projected to label tags and numerator residues is still bounded by $`\lambda`$ in (3) there.
* Use §4 there with outside mean $`(1-a^s)\mu(h)`$ for $`s`$ panel draws. This is the only change to the projection calculation, and follows since a point survives all $`s`$ draws with mean tending to $`a^s`$. The covariance calculation uses the $`a^2`$ hypothesis. The [rank and extension theorem](../divisibility-panels/rank.md#2-the-rank-and-its-moments) gives the event law with parameter $`q`$ and the extension rule including the entire mark. Omit the closing binary sign observation.

Thus we have a countable marked process satisfying [Affine rows](rows.md). Take the countable list of tests there to include all cylinder indicators to be used and their translates. Hereafter $`b`$ denotes the fixed prime, so the $`b`$ of the row bounds is written $`\mu(K)`$. Assume $`\tau_K>0`$ and use the four-row measures $`\rho_n`$ there.

Choose $`\gamma=\gamma_q>0`$ sufficiently small that the primes

```math
\mathcal P=\{p\ne b: |p/\ell^d-1|>\gamma
\text{ for every prime }\ell\le q,\ d\ge0\}
```

have divergent reciprocal sum. This is proved in [the prime selection argument](../panel-completion/averages.md#1-a-deterministic-theorem). As before we may remove sets of finite reciprocal sum and use

```math
[u_p]_Y=H_Y^{-1}\sum_{p\in\mathcal P,\ p\le Y}u_p/p,\qquad
H_Y=\sum_{p\in\mathcal P,\ p\le Y}1/p.
```

## 2. Subspaces and transport

We use all affine subspaces over the **prime field** in each completed row, with common coordinates for the four rows available by [Affine rows §4](rows.md#4-a-common-addition-rule). Discard experiments with any $`m_i\le q`$ at $`o(1)`$ cost in $`\rho_n`$. The covering construction for a single row uses its separate coordinates, including in experiments outside this four-row restriction.

The [single-row covering and comparison](../panel-spectrum/latent.md#5-covering-by-affine-subspaces) hold in these affine spaces. In the proof of §5 there take the maximizing choices among subspaces of the completed row, using the old points of $`A`$ only for measuring coverage. The integrated monotone bounds still use $`P_n^K(1)=\mu(K)`$. For the index $`j(U,V)`$ take the logarithm to base $`\ell`$, so it is a nonnegative integer. When two adjacent spaces are merged, the size factor is at most $`q^{J+1}`$ including the translation. Thus $`D=s q^{s(J+1)}`$ suffices. Distinct components have direction intersection at most $`q^{2s(J+1)}s m\,2^{-J_n}`$ by the same index product bound, since $`\ell\ge2`$. The final comparison uses only the product formula for subgroup sizes and (1) of [Affine rows](rows.md#1-a-row-and-its-completion). These estimates are uniform over the possible characteristics.

Here is the resulting form of [the transport proposition](../panel-spectrum/transport.md#1-statement). In any of the four roles choose an affine subspace $`P`$ in the completed row with $`c_*m\le |P|\le C_*m`$ for fixed positive constants and $`m=|A|>0`$, $`A`$ the old points of $`K`$. As in that proposition we can restrict to any event with such a choice. Use normalized sizes $`|E|_P=|E|/|P|`$. At a large level $`e`$ in one fixed block position of a fixed partition parameter, use its offset $`B`$, omitting the finite-reciprocal-sum exceptions, and put

```math
D_{p,c}=\{x\in A\cap P:\nu_p(v)\ge e,\quad
n_0+c vB\equiv0\bmod p\},
  \qquad 0\le c<p,
```

where $`n_0/v`$ is the elected center. For any $`\epsilon>0`$, after a further subsequence one can choose affine subspaces $`L_{p,c}\subset P`$, possibly empty, with

```math
\limsup_{Y\to\infty}\left[
  \limsup_n\int\sum_{c=0}^{p-1}
|D_{p,c}\triangle(A\cap L_{p,c})|_P\,d\rho_n\right]_Y
  \le\epsilon. \tag{1}
```

For clarity, these are all the row inputs to that proof.

1. The transform $`x\mapsto(k/p)(x+cB)+l`$, where $`k`$ is the least power of $`b`$ larger than $`p`$, keeps the entire completed affine space fixed. By (3) of [Affine rows](rows.md#2-averaging-and-stationarity) the change of variables works for every terminal row test bounded by a constant times the count in a fixed window, with $`o(1)`$ error per fixed transform. In (6) of the transport proof the prefactor becomes $`[3]_q\mu(K)^2/c_*`$ by the marginal bound (4). The estimates can use maxima over all $`P`$ of the given size bounds.
2. Use the covering and comparison above in the terminal window $`K'=(0,1,bR)`$. The terminal exceptional set has integrated cardinality at most the chosen tolerance in upper limit. The union of selected subspaces has size bounded by a fixed multiple of the number of old points in $`K'`$. Only its **old points** are used in the preimage and denominator tests. The additional points of the completed space carry no marks. Intersect the selected subspace of largest intersection with $`P`$ as in the transport proof. This is affine in the common coordinates by [the coordinate comparison](rows.md#4-a-common-addition-rule).
3. Reverse uniqueness uses only that the speeds are $`b`$-units. It costs a factor at most $`p/k`$ after summing over $`c`$ and averaging over $`l`$. At levels below $`e`$ there is also uniqueness of $`c`$, costing just $`1/k`$ in place of $`p/k`$. The fixed-denominator exhaustion, changes of winner and harmonic loss bound in §§3–4 of [Transport](../panel-spectrum/transport.md#3-additional-points-in-the-selected-subspace) are unchanged, since they use only this size bound and (1) of Affine rows to integrate the old points with a mark test. Choosing the terminal tolerance small enough absorbs the fixed prefactor.

This proves (1) simultaneously for any fixed finite number of roles and indices, using zero tests at unavailable indices.

## 3. Fourier estimates in the common coordinates

Restrict $`\rho_n`$ to positive mass satisfying (5) of [Affine rows](rows.md#3-four-rows) with fixed sufficiently small $`c>0`$. Use $`Q`$ there for the solution count. By (7) of the same chapter it counts $`u_1+u_2+u_3=u_4`$ in one vector space $`U`$. The [four-space lemma](../panel-spectrum/alignment.md) applies to give four aligned affine spaces of common direction $`G`$, with sizes within fixed factors of all $`m_i`$ and with (1) of [the final Fourier argument](../panel-spectrum/conclusion.md#1-choosing-four-smaller-affine-spaces) at some fixed $`\eta>0`$. Indeed use $`E(S)=\#\{x+y=z+w\text{ in }S\}`$ throughout. The bound $`Q\le\prod_i E(A_i)^{1/4}`$ follows from the Fourier sum with the fourth coefficient conjugated and Hölder. The small subspace lemma used there is already stated over any fixed prime field, and the kernel size calculation uses the signed sum $`u_1+u_2+u_3-u_4`$. Take uniform constants over the finitely many $`\ell\le q`$.

The [affine discrepancy estimate](../panel-spectrum/discrepancy.md) holds with the present prime family and gap $`\gamma`$. Indeed the autocorrelations have nonnegative Fourier coefficients on any finite abelian group, also after restriction to a subgroup. Thus all bounds in (1) there are unchanged. The relative subspace size is an inverse power of $`\ell`$ and the absolute Fourier coefficients of its indicator sum to one. These give the two assertions about $`p|L|`$ used for (3) there, taking $`\gamma\le1/2`$. No signs of individual characters are required.

## 4. Applying the final argument

We specify the remaining substitutions in [Excluding the four-circuit](../panel-spectrum/conclusion.md), to verify in particular the order of parameter choices.

* In §1 the common kernel $`G_s`$ of the first $`s`$ characters has index at most $`q^s`$. Use $`2q^s/\sqrt t`$ in the estimates for coefficients grouped on a coset, including in §4. All sum equations have the form of (7) of Affine rows. The projections still have Fourier tail at most $`2/\sqrt s`$ on $`G`$, and the triple convolution at a fixed point has the same lower bound since conjugations do not affect the estimates by absolute values. Thus the density bound $`a_0=\eta/4`$ (called $`a`$ in that chapter) and mass bound $`\kappa>0`$ for the retained measures $`\omega_n`$ are independent of the later small $`\theta`$. The bound (2) of that chapter holds for each fixed $`t\ge s`$ by nested orthogonal projection.
* In §2 use (6) of Affine rows and the raw bound in §1 here. This gives the mark-pair estimate (4) there, with a finite constant depending also on $`q`$. The limiting empirical densities have finite integrated squared $`L^2(\lambda)`$ norm. The digit agreement bound (5) still has right side $`\tau_K`$ because the constant in (4) is used only after centering the digit sum, whose normalized variance tends to zero. Both estimates (6) there use just the orthogonality of the centered single-prime digit spaces.
* In §3 use $`a_0,\gamma`$ for the smaller-space density bound and prime gap. Solutions with exactly one entry below a threshold are actual four-circuits by (7) of Affine rows. To bound their integrated normalized count, $`Q/|G_s|^3`$ is bounded by a fixed constant at fixed $`s`$. Restore all positions in the rows and strip the anchors by [the mass identity](rows.md#3-four-rows). This gives the required bound by the original violation intensity, which tends to zero by the moving cut in §1. The small-block control uses the same raw mass bound $`2R/j`$ and finite integrated squared density. Thus the first crossing argument gives (7) of that chapter with the same exceptional mass estimates.
* Use (1) here in §4 there for the finitely many block choices, choosing $`\epsilon`$ after $`s`$ and the block parameter $`j`$. The digit tests on and above the selected level are unchanged. They yield (8) there, and the lower bound $`\kappa/2`$ for the averaged number of good indices divided by $`p`$ and integrated over the roles. At fixed $`Y`$ choose $`t=t(Y)`$ so large that $`2q^s/\sqrt t\le a_0\gamma u/(8Y)`$, with $`u`$ as in that proof. Applying the discrepancy estimate and taking the limits in $`n`$ then $`Y`$ gives

```math
\frac{a_0\gamma u^2\kappa}{16}
  \le\theta\sqrt{4\tau_K}.
```

The left side is positive and independent of $`\theta`$. This is the desired contradiction for sufficiently small $`\theta`$, proving the zero four-circuit assertion.
