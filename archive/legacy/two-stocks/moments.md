# Divergent moments and the two-stock theorem

[Main results and proof index](README.md)

**Theorem M.** There are absolute $`\epsilon>0`$ and $`p_0`$ such that for every prime $`p>p_0`$, a list of $`4p-2`$ terms in $`\mathbb F_p^3\oplus C_2`$ has a nonempty zero sum if two distinct odd terms each occur at least $`(1-\epsilon)p`$ times.

Assume otherwise. Taking $`\epsilon`$ tending to zero and primes tending to infinity gives a sequence of counterexamples with $`p-o(p)`$ copies of each of two odd terms $`(A,1),(B,1)`$, using the [line bound](../parity-planes/tools.md). By [Theorem K](odd-free.md) the scalar height admits a tight scaling, so the [compact model](odd-tight.md) applies. [Proposition L](layers.md) and the [short-interval argument](short.md) exclude the case of finite absolute first moments. We show that divergence lets us correct the height at negligible expense in both low coordinates, bringing the proof back to K.

## 1. Long rays in the projected lattices

Use rational residual columns $`v_i=(a_i,b_i,h_i)`$ of bounded common denominator, integral heights of gcd one, positive masses $`\lambda_i`$ summing to two, and full residual rank three. In each projected plane $`(h,a)`$ and $`(h,b)`$ the lattice includes the corresponding stock. No lattice point is represented by a finite selection of open residual fractions spanning the plane. The mass of nonzero heights is strictly above one.

Since $`\sum_i\lambda_i\|v_i\|`$ diverges, some unit direction $`v`$ has infinite weighted norm in every angular neighborhood. Otherwise a finite cover of the sphere by neighborhoods of finite weighted norm would bound the total. Even after removing any fixed finite list of columns, finite open selections can approximate any prescribed positive multiple of $`v`$. Indeed choose a sufficiently narrow neighborhood and finitely many columns there with combined weighted norm greater than the prescribed length. Scale their capacities by the common factor giving that length as the sum of the norms.

In either projected plane where $`v`$ has nonzero image, write $`w`$ for this image and $`\Delta`$ for the projected lattice. We claim the ray of $`w`$ is rational relative to $`\Delta`$. Otherwise the positive ray is dense modulo $`\Delta`$. In lattice coordinates this follows by fixing the first coordinate modulo one and using that nonnegative multiples of an irrational slope are dense modulo one. Take a fixed pair of independent projected columns at small open fractions. Moving a positive distance along $`w`$ brings their sum arbitrarily close to a lattice point. Approximate that displacement by an open selection on disjoint columns and correct the remaining small error to equality on the fixed pair. This contradicts the projected restriction.

For a rational ray choose a primitive linear form $`\ell`$ in the dual lattice with $`\ell(w)=0`$, so $`\ell(\Delta)=\mathbb Z`$. Write $`u_i`$ for the projected columns. The numbers $`\ell(u_i)`$ have only one strict sign, and

```math
\sum_i\lambda_i|\ell(u_i)|\le1.
```

Indeed if both signs occur then zero is interior to the transverse interval on a finite list. If one sign occurs with absolute total above one, then $`1`$ or $`-1`$ is interior on a finite list. In either case choose open fractions at that interior integer, including a fixed independent pair by adding small fractions and adjusting one nonzero transverse contribution. On the resulting line parallel to $`w`$ there are lattice points arbitrarily far in the positive direction, by primitivity and rationality. As before, approximate a displacement to such a point using disjoint columns and correct on the independent pair. This is impossible.

The height of $`v`$ must be nonzero. Otherwise at least one projection would be a nonzero ray in the kernel of $`h`$, with primitive transverse form $`h`$ since the heights have gcd one. Its transverse total would exceed one. Thus the line spanned by $`v`$ has direction $`(\alpha,\beta,1)`$ for rationals $`\alpha,\beta`$, by rationality of both projected rays. Replace the low coordinates by

```math
a_i-\alpha h_i,\qquad b_i-\beta h_i.
```

These are scalar multiples of the two transverse forms. Their weighted absolute first moments are finite and the height moment must still be infinite. The recentered low rows are independent by the original rank-three condition.

## 2. Exact height correction from a tail

On any fixed finite list of types prescribe open fractions and count residues modulo a fixed even multiple $`M`$ of the low denominators. We can realize the fractions up to $`o(1)`$, with the prescribed residues and any specified height sum in the field, by using auxiliary counts divisible by $`M`$ on other types. These counts total $`o(p)`$, with sum of absolute recentered low contributions $`o(p)`$. In particular they leave the mark unchanged. The construction also works after deletion of any $`o(p)`$ positions.

Round the prescribed fractions first. For a fixed tolerance, pass beyond these types to a tail with total mass and both low absolute moments below the tolerance. Choose a nonzero-height type there. Then add finitely many further nonzero-height types from the tail so that

```math
\frac1M\sum_{i\in I}\lambda_i|h_i|>3g,\qquad
g=\gcd_{i\in I}|h_i|,
```

where $`I`$ is this finite set. Divergence makes this possible because the first chosen height gives a fixed upper bound on $`g`$.

If the available count on type $`i`$ is $`n_i`$, use $`M k_i`$ auxiliary terms there with

```math
0\le k_i\le\lfloor n_i/M\rfloor.
```

The real interval of $`\sum_{i\in I} h_i k_i`$ has length greater than $`3gp`$ for large $`p`$ since $`n_i/p\to\lambda_i`$. Multiples of $`g`$ giving the desired residual field target after multiplication by $`M`$ form a progression of step $`gp`$ for primes coprime to $`Mg`$. Choose such a value at distance at least $`gp/2`$ from the ends. Interpolating proportionally between the two extreme real selections realizes this value with positive linear slack at every index of $`I`$, since $`I`$ is fixed and all its heights are nonzero. Round and correct the bounded error, a multiple of $`g`$, with a fixed Bézout combination on $`I`$. This supplies the required integer counts.

For each fixed tolerance the construction works uniformly for all targets. Take the tolerances tending to zero sufficiently slowly. The auxiliary counts and absolute low sums are then $`o(p)`$, by convergence on each chosen finite set. This diagonal choice is compatible with keeping any main truncation that retains the limiting masses on every fixed type, since a fixed tolerance uses only finitely many types.

## 3. Conclusion

Use [the rational-row criterion at the end of Theorem K](odd-free.md). Orient the second low row with the minus sign of that proof. Both recentered rows are rational and independent. The auxiliary counts above change each low sum by an even integer of size $`o(p)`$ and work for any height target, including the negative sum of an arbitrary exceptional subset.

Consequently the cut and center comparisons of §1 of K apply with these rows. The cyclic argument of §2 gives two rows of mass one, retaining their limiting low means by truncation. Every fixed type retains its limiting mass through the $`o(p)`$ deletions in that argument. Hence §2 above supplies the same height corrections within the retained rows for §3 of K. In §4 of K, if the second row has zero second low mean, the needed lack of concentration of its heights follows from [Theorem H](../parity-planes/three.md). The degree contradiction of K therefore applies. This proves M.

**Corollary for arbitrary marks.** For some absolute $`\epsilon>0`$ and all sufficiently large primes, a list of length $`4p-2`$ has a nonempty zero sum whenever two distinct projections each occur at least $`(1-\epsilon)p`$ times, with arbitrary marks. Indeed in a counterexample all positions over both projections would have to be odd by the [corollary to Theorem J](../parity-planes/mixed-pair.md#6-two-near-full-projections). Take the smaller of the two positive thresholds and apply M.
