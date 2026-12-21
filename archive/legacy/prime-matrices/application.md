# Application to the structural lattice

[Statement](README.md) · [The two tests](transfer.md) · [Finite levels](levels.md)

## 1. Coordinates on the box

We prove (2) using (7) in [Two tests](transfer.md#3-a-matrix-on-the-two-sets-of-residues). All matrices use the same ordinary lattice and residual bits in the target law. The frame observations and colors used for all terms can be taken in one joint extraction, since the primes and the auxiliary tests are fixed before the initial limit.

Use $`D=d+1\ge3`$, $`\eta,L`$ from [the finite box](forms.md#1-measures-and-maps), and $`a,b`$ from [Truncation](levels.md#1-truncation). Write $`\xi=\eta/(4D^3)`$. Enclose the vertical windows $`pqJ`$ in $`[-C P^2,C P^2]`$. Rescale the linear lattice by the determinant-one map

```math
P^{2/D}\operatorname{diag}(1,\ldots,1,P^{-2}).
```

The structural columns lie in a ball of radius $`O(P^{2/D})`$ on the chosen layer. The rescaled linear lattice has Haar law. Remove frames with shortest length less than $`P^{-\xi}`$. The expected enclosing column count on this event is $`O(P^{2-\xi})`$, by [the short-vector estimate](../marked-profiles/broad.md#2-removing-short-vectors), whose calculation applies at any positive cutoff exponent. This costs $`O(P^{-\xi})`$ in (7).

On a remaining frame choose a measurable basis using only the real lattice, with vectors of length $`O_D(P^{(D-1)\xi})`$. Here is a justification. A ball of radius $`R_0=C_D P^{(D-1)\xi}`$ has a translate containing $`\gg_D R_0^D`$ lattice points by integration over a fundamental domain. If their differences have rank at most $`D-1`$, packing gives at most $`O_D((R_0 P^\xi)^{D-1})`$ points, impossible for sufficiently large $`C_D`$. A lattice with $`D`$ independent vectors of length at most $`2R_0`$ has a basis bounded by $`O_D(R_0)`$. Indeed take a shortest vector, project to its perpendicular and apply induction in the projected lattice, lifting its basis vectors with bounded parallel coordinates. A shortest vector is primitive, so this constructs a basis. Choose positive orientation. All choices can be made measurably by enumeration in charts.

The inverse matrix has norm $`O_D(P^{(D-1)^2\xi})`$ by minors. For a nonzero layer choose its translation representative in the fundamental parallelepiped, using the real data. Its offset in basis coordinates is therefore bounded. All indices lie in $`\mathcal I`$, since $`(D-1)^2\xi<\eta/D`$. Omit the zero index on the zero layer.

## 2. The maps at the primes

In this basis the [principal levels](../progressions/bases.md#observations) are independent across primes conditional on the real frame. In particular the linear part of the change to original coordinates modulo $`p`$ is uniform in $`\mathrm{SL}_D(\mathbb F_p)`$, with independent uniform translation columns for the offsets. This concerns the marginal **ordinary** law. We make no independence assumption after observing the horizontal bits or coefficient groups.

The numerator $`\ell'`$ is, up to sign, the original vertical integer. The normalized speed $`v'_p`$ modulo $`p`$ is a fixed linear form in the original horizontal indices plus a constant. Indeed we may assume stabilization of all the normalized coefficients modulo each fixed prime. Both readings therefore have the law of $`A,B`$ in [§1 of Two residue maps](forms.md#1-measures-and-maps).

* On the zero layer the speed has nonzero linear part after normalization. The two defining rows are linearly independent. Since $`D\ge3`$, a determinant-one matrix acts transitively on ordered pairs of such rows by completing to bases with prescribed determinant.
* On a nonzero layer the offset supplies a uniform independent translation vector, for all sufficiently large primes, since the layer index vector is fixed and nonzero. Changing the offset representative in the real frame does not affect uniformity. If the speed has a nonzero linear part, the two constant terms are then independent and uniform. If the speed is constant modulo $`p`$, that constant is nonzero and the numerator has nonzero linear part.

In particular (9), (14) and (19) apply to these maps on the whole box. For each pair truncate the matrix using the ordinary size tests from [Truncation](levels.md#1-truncation). The cost averaged as in (2) is $`O(P^{-a+20\eta}\log P)`$ by (14) and the deletion rule after (7). Remove also the exceptional level event in (19), at arbitrarily small polynomial cost by the same rule and the bound on box size.

## 3. A Fourier estimate from line independence

Approximate $`pq/P^2`$ in the vertical window by a mesh value $`s\in[1,4]`$ with error at most $`P^{-a}`$, using $`O(P^a)`$ choices. The cost in (7) is $`O(P^{-a})`$ by the conditional bound for $`X_uY_v`$ and ordinary intensity on the endpoint strips. There is no need to approximate the two sparse windows.

For each mesh value, on the box put

```math
f_s(i)=\widetilde r_i 1_{\{\text{horizontal box},
\ m\mid\ell'_i,\ z_i\in sP^2 J\}},
  \qquad z_i=N(v_N(j_i)t'-\ell'_i)
```

with the vertical notation read in the limiting frame. These functions have no further dependence on the choice of $`p,q`$. The undefined digits are handled by the maps and the size cuts separately. Each multiplier of a residual bit is $`\mathcal Z`$-measurable.

Outside probability $`O_A(P^{-A})`$ for every fixed $`A>0`$, all these functions on the remaining frames satisfy the Fourier condition (10). Indeed take the lines parallel to the first basis vector. There are $`O_D(L^{D-1})`$ such lines and $`O(L)`$ indices on each. Except for one possible line through zero in the zero layer, the indices on any line are pairwise nonproportional in a rational plane of the extended basis. By [independence on planes](../plane-colors/limits.md#2-passing-to-the-conditional-law), also on affine layers, the conditional $`2k`$-th norm of the Fourier sum at a fixed frequency on one line is $`O_k(\sqrt L)`$ for any fixed integer $`k\ge1`$. This follows by expanding the moment, since every surviving index is repeated. Sum the norms and use the trivial bound on the exceptional line to obtain

```math
O_{k,D}(L^{D-1/2}+L)
  \ll_{k,D} P^{2-1/D+\eta}.
```

The gradient in the torus frequency has norm $`O_D(L^{D+1})`$. Use a net of mesh $`P^{-5}`$, the moment bound with $`k`$ sufficiently large and a union bound including the choices of $`s`$. This proves the claim. The event here may depend on the colors. Its contribution can be removed by Hölder using (8) and a deterministic polynomial bound on the matrix norm.

## 4. The average

On what remains let $`M`$ stand for the truncated matrix with the appropriate $`f_s`$ for each pair. By (19), summing over all choices of $`s`$ and using nonnegativity,

```math
P^{-2}\sum_{p\ne q}\|M\|_{\mathrm{op}}^4
  \ll P^{4-1/(6D)+a}.
```

The absolute row and column sums are at most $`P^{1+a}`$. Consequently

```math
P^{-2}\sum_{p\ne q}(\|M\|_{\mathrm{op}}/P)^5
  \ll P^{-1/(6D)+2a}. \tag{20}
```

These bounds are pointwise, with no independence of the sparse counts required.

Apply Hölder to the average over pairs and the expectation in (7), with exponents $`5,5/2,5/2`$. Use (20) for the first factor and (8) for the other two, since

```math
|X^\top M Y|/(pq)\le
  \frac{\|M\|_{\mathrm{op}}}P
  \frac{\|X\|_2}{\sqrt p}
  \frac{\|Y\|_2}{\sqrt q}.
```

This and the preceding errors prove (2) with, for example, $`c=\xi/2`$. All arguments use the joint limiting laws at fixed parameters. No rate of convergence in $`N`$ enters the saving.
