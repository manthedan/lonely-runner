# Affine offsets over arbitrary grids

[Main results and proof index](README.md)

We extend [Theorem 2](README.md#2-conditional-second-moments) to include arbitrary finite offset columns in each factor. We use the [linear conclusion](conditional.md) and the affine part of the [witness argument for sparse pairs](../cusp-pairs/finish.md). We give the details of the dimension change. In particular we will never need a homogeneous incidence with a free offset in dimension two.

## 1. The prime input

An offset vector $`h`$ at step $`g`$ gives speeds $`g j+h^\top k`$ with $`j`$ and the layer $`k`$ integral. There must be no zero except at $`(j,k)=0`$ for bounded $`j/N,k`$, eventually on every such bounded range. We first give the ingredients of [the prime averages](../cusp-pairs/lift.md) for systems of these observations, still assuming sparsity only in ordinary progressions.

* With offsets the conditional first moment uses [the plane extension](../polynomial-marks/plane.md). Its uses of sparsity, including the shifted tests in the zero shear mode, are for [coincidences](../progressions/coincidence.md) with finitely many rank-one progressions. The proof there has only the first denominator range when there is one varying index, and the final sparsity test uses bounded rational dilates of the progression. Thus (1) of Theorem 1 suffices. Use the same varying-interval argument as in [the linear case](conditional.md#1-first-and-unconditional-moments).
* In [the lift through the centered remainder step](conditional.md#2-prime-averages) take centered linear tests or nonconstant offset modes in compact base charts. Reduce the latter by a unimodular change and omission of offset columns so the frequency matrix has full column rank. This uses the saturation of its row span, as in [the proof with arbitrary offsets](../joint-moments/prime.md). Keep only the reduced offset columns in what follows. The shift bound now uses the minimum valuation of all coefficients, including the offsets, in the factors present. The [shift estimate](../joint-moments/prime.md#1-pairs-with-greater-common-divisibility) includes this case, with uniform integrability as in the linear argument. The prime lift, its narrow tail bound and the centered remainder estimate are unchanged.
* At a fixed prime, the limiting density of the capped pair count conditional on the observations has integral $`O_K(p^{-2})`$ and is bounded by $`O_K(B/p)`$ by the conditional first moment when the enclosing count is at most $`B`$. Thus its $`L^2`$ norm is $`O_{K,B}(p^{-3/2})`$. This is [the density estimate (4)](../cusp-pairs/lift.md#4-the-prime-means). Consequently in the prime average the region **without** any nonzero extended point $`(x,z,k)`$ with $`|k|\le R,\ |(x,pz)|\le R`$ costs arbitrarily little as $`R\to\infty`$. Indeed use [the prime-mean estimate for the plane](../joint-moments/escape.md) with this $`L^2`$ bound, multiplying by $`p^2`$, and remove the cap by (4) of [the linear prime argument](conditional.md#2-prime-averages). The error allowed in the prime-mean estimate contributes at most a constant times that error by the integral bound.
* Any such bounded point on layer zero is negligible by [Theorem 1](README.md#1-a-grid-witness) exactly as for the linear observations. This holds even in the presence of any bounded test, since the bound applies to the probability before imposing the other restrictions. It holds also for all real narrowing parameters tending to infinity with the $`N`$ limit taken first.

## 2. A single offset

Work with one offset $`h`$ at level one and write $`L,U`$ for the limiting linear lattice and offset modulo $`L`$. Use the prime selection and limiting construction of [the witness measure](../cusp-pairs/witness.md#1-choice-of-blocks) with centered nonconstant offset modes at this factor. In particular use primes eventually one modulo each fixed positive integer, through successive blocks. For the single offset the pruning threshold is $`\min(\nu_p(g),\nu_p(h))`$ for every such mode. We describe the construction with the needed modifications.

In a block with reciprocal weights normalized to sum to one, give the surviving ordered winning pairs weight $`p^2`$ at errors

```math
s=p N(vt-n_v),\qquad s'=p N(wt-n_w).
```

Use the primitive witness of smallest $`\max(|(x,pz)|,|k|)`$, with sign chosen so $`k>0`$ on nonzero layers. Primitive means that the two linear coefficient entries together with $`k`$ have gcd one. Record the witness $`(y,k)`$ with $`y=(x,pz)`$, and the mark

```math
\xi=M^{-1}(v,w,gN,hk),\qquad M=\max(v,w,gN,|hk|).
```

Choose limits in the order of [the block construction](../cusp-pairs/witness.md#1-choice-of-blocks) over a countable determining set of tests and error intervals. The measures have bounded mass on compact error ranges by the unconditional pair estimate, even with unrestricted witness, and give a vague limit $`\mathcal K`$.

There is negligible weight from **two different** primitive witnesses in any fixed bounded window. A linear witness already has negligible weight by §1. For two witnesses on nonzero layers, subtract the first multiplied by the second layer from the second multiplied by the first layer. This gives a bounded linear witness unless the columns are proportional, in which case primitivity and sign give the same witness. Thus the argument works without a second intensity for independent linear points. The same conclusion holds at real parameters by the last part of §1, the cap estimate and the comparison between nearby parameters in [the witness construction](../cusp-pairs/witness.md#3-two-symmetries).

At each fixed $`k\ge1`$ the witness marginal is absolutely continuous in $`y`$ on bounded error windows. Indeed, in the limiting Haar observation the intensity in a region $`dy`$ for primitive points on this layer is

```math
c_k\,dy/p,\qquad c_k=\prod_{l\mid k,\ l\ {\mathrm{prime}}}(1-l^{-2}).
```

This follows from uniform translation in the torus and inclusion-exclusion on the two coordinates, or [the nonzero-layer incidence](../progressions/incidence.md#2-a-primitive-incidence-and-its-congruence-orbit). The conditional first-moment bound of §1 therefore gives bounded densities with the cap fixed. Removing the cap costs arbitrarily little in the block average. This is [the absolute continuity step](../cusp-pairs/witness.md#2-construction-and-absolute-continuity). The error marginal is bounded by Lebesgue measure by the unconditional pair estimate on rectangles.

Use [the two symmetries and integrated weights](../cusp-pairs/witness.md#3-two-symmetries). Explicitly, $`\mathcal K`$ is homogeneous of degree two under $`(s,s',x,y_2)\mapsto (r s,r s',x,r y_2)`$ and invariant under translation of $`(s,s',y_2)`$ in direction $`(\xi_1,\xi_2,\xi_3 x+\xi_4)`$. The proofs use the block averages on the logarithmic scale and a time shift by $`u/(NpM)`$ at fixed pair and layer. For the latter all fixed layers move by bounded amounts since $`k\ge1`$. The only use of a dimension bound in constructing these symmetries was to dispose of competing witnesses, which we have done above. On $`\xi_1=\xi_2=0`$ finiteness in $`y_2`$ at bounded errors forces $`\xi_3 x+\xi_4=0`$. After a subsequence the last two entries of this mark there are fixed for each $`k`$, by normalizing $`(gN,hk)`$ alone. This is a null condition in $`x`$ since one of their norms is one. Otherwise the error marginal in each fiber of $`(x,k,\xi)`$ is constant times Lebesgue measure on each of the two half-planes separated by the translation line, by translation invariance and homogeneity. In particular for even $`f`$ continuous with compact support in $`(-1,1)`$ and $`\int f=0`$,

```math
\int f(s)f(s')\,d\mathcal K=0 \tag{1}
```

at every fixed $`k`$, by [the integrated-weight argument](../cusp-pairs/witness.md#4-integrated-weights).

## 3. Identifying the affine part

For even continuous $`f_1,f_2`$ supported on compact subsets of $`(-1,1)`$, write $`A(f_i)`$ for the limiting sum over elected hits weighted by $`f_i`$ at their scaled errors. At $`k\ge1`$ define

```math
c_k h_k[f_1,f_2]\,(y)\,dy
  =\int \tfrac12\big(f_1(s)f_2(s')+f_2(s)f_1(s')\big)\,d\mathcal K
```

retaining the witness position at that layer. These densities have summable $`L^1`$ norms since the $`c_k`$ are bounded below. For a family $`H=(h_k)`$ define

```math
S(H)=\sum_{k\ge1}\sum_{\substack{v\in L\\ (v,k)\ {\mathrm{primitive}}}}h_k(v+kU).
```

By torus integration this converges absolutely almost surely.

We obtain the identity of [the affine calculation](../cusp-pairs/finish.md#1-conditional-laws-of-the-pairs),

```math
\mathbb E[A(f_1)A(f_2)\mid L,U]
  =\mathbb E[A(f_1)A(f_2)]+S(H)-\mathbb E S(H),
  \qquad H=(h_k[f_1,f_2]). \tag{2}
```

Here the offset-independent conditional expectation given $`L`$ is the constant by [the linear conclusion](conditional.md), first on intervals then by uniform approximation. The mean of $`S(H)`$ given $`L`$ is constant by torus integration. To verify the nonconstant offset modes apply the prime averages of §1. The diagonal term uses the conditional first moment. For the pair term it is enough to work at a single primitive witness in a fixed bounded window on a **nonzero** layer. At that point the transformed test converges in source-fiber $`L^2`$ to the mean in the incidence at fixed target position $`y`$ and layer $`k`$. This follows directly from the [nonzero-layer part of incidence mixing](../progressions/incidence.md#3-mixing-a-prime-step-on-the-incidence-fiber), which allows horizontal dimension one. In particular it uses ordinary prime mixing of linear lattices in dimension two with the level enlarged by $`k`$. There are no free offsets left in the stabilizer.

Integrating this squared error on the bounded incidence gives $`o_R(1/p)`$ from the Jacobian $`1/p`$. Designating the single witness only reduces that bound. Thus the capped density bound of §1 permits replacement by the incidence mean at cost $`o_{R,B}(1)`$ after multiplication by $`p^2`$. As in [the affine calculation](../cusp-pairs/finish.md#1-conditional-laws-of-the-pairs), pass to the limit at fixed $`R`$, remove the cap and exhaust the witness windows. The part with no bounded witness was covered in §1. Unfolding the incidences gives $`S(H)`$ in (2), and the nonconstant modes together with the offset-independent marginal determine the conditional expectation.

## 4. Positivity on short affine rows

For $`f_1=f_2=f`$, (2) gives a constant lower bound on $`S(H)`$ almost surely. Use only the affine part of [the positivity lemma](../cusp-pairs/cusp.md#3-affine-setting). Here is the dimension-two version. Take a unit vector $`u`$ uniform on the circle, its positive perpendicular $`u^\perp`$, and a basis

```math
u/T,\qquad T u^\perp+\beta u/T,
  \qquad U=z u^\perp+\gamma u/T\bmod L.
```

Take $`T`$ uniform on $`[T_0,2T_0]`$, $`\beta,\gamma`$ uniform on $`[0,1]`$, and $`z`$ uniform on a fixed finite annulus $`a<|z|<b`$, all choices independent. At each $`T_0`$ the law is absolutely continuous in the lattice and offset by these basis coordinates.

Divide $`S(H)`$ by $`T`$. For fixed $`k`$ the terms of second index zero tend in $`L^1`$ to

```math
\frac{\varphi(k)}k\int_{\mathbb R} h_k(tu+k z u^\perp)\,dt.
```

Indeed the first index runs over integers coprime to $`k`$. Apply Riemann sums to continuous compact approximations, then average absolute errors over $`\gamma,z`$ by unfolding the first coordinate and changing variables $`z\mapsto kz`$. For the other second indices $`n\ne0`$ the perpendicular coordinate is $`n T+kz`$. For a compactly supported function these terms vanish for large $`T_0`$ at fixed $`k`$. Dropping primitivity and averaging in $`\gamma,z`$ bounds the absolute contribution from all indices by $`O_{a,b}((1/k+1/T)\|h_k\|_1)`$ at every $`k`$, since at most $`1+2bk/T`$ translated intervals of length $`2bk`$ overlap. This gives the same conclusion by approximation for $`L^1`$ functions and controls the tail in $`k`$. The limiting sum over $`k`$ of the displayed line integrals is therefore nonnegative almost everywhere in $`u,z`$.

By (1), each integral of $`h_k[f,f]`$ over the plane is zero if $`\int f=0`$. Consequently, as in [the bilinear consequence](../cusp-pairs/cusp.md#4-a-bilinear-consequence), the function

```math
G[f_1,f_2]\,(y)=\sum_{k\ge1}\varphi(k) h_k[f_1,f_2]\,(k y)
```

vanishes if either test has integral zero. Indeed the line integrals above for $`f,f`$ then vanish by integrating in $`z`$ and using nonnegativity. Positivity for rational linear combinations gives vanishing for the mixed line integrals. The series for $`G`$ converges absolutely in $`L^1`$, and these are precisely its line integrals. Their vanishing in almost all directions gives $`G=0`$ by the Fourier slice identity and continuity of the Fourier transform.

Thus $`G[f_1,f_2]=(\int f_1)(\int f_2)G_*`$ for a single integrable function. Replace a nonnegative test of integral one by $`f(s/r)`$ with $`r=1/2`$ in both slots. This gives $`r^2 G_*`$, whereas homogeneity gives $`r^2`$ times the image of $`G_*\,dy`$ by $`(x,y_2)\mapsto(x,r y_2)`$. The only absolutely continuous finite measure invariant under this contraction is zero. Hence $`G_*=0`$. Every summand for nonnegative tests is nonnegative. By exhausting the errors and applying homogeneity this eliminates the entire witness measure on positive layers, as in [the homogeneity argument](../cusp-pairs/finish.md#3-homogeneity-eliminates-all-masses).

## 5. All factors and levels

Apply [the common pruning for products](../cusp-pairs/finish.md#4-products-levels-and-arbitrary-intervals) to the present system. To make explicit why these estimates imply the result, at each nonzero layer $`k`$ in any one factor take the single offset $`h^\top k`$ at that base. The absence of bounded relations passes to this presentation. The given layer is its layer one, and the witness is then primitive. By §§2–4 on the individual pruned lists the contribution of sparse pairs with that witness in a bounded window vanishes in the prime average. For the zero layer use Theorem 1 directly.

At a finite stage include only finitely many layers and finitely many tests, increasing the finite systems along the witness construction. Carry out the individual prunings, and intersect the retained pair restrictions with the pruning for the full product test. Every additional removed set belongs to a common-divisibility class for the product since the valuation of any integral combination of its reduced coefficients is at least their common minimum. Therefore the shift estimate of §1 for the product test makes the total removal cost arbitrarily small by selecting the lower prime cutoff sufficiently large for the finite number of removal steps. Individual estimates at bounded witnesses apply to the intersection by nonnegativity. The product's own pruning still gives the prime identity there, since removing further rectangles only reduces the sizes of its remaining exceptional classes. Use a common block with all the required congruence conditions. This is precisely the pruning order in the cited proof.

Finally apply the prime estimate off bounded points in §1 and the cap removal to the product. Every centered product has zero limiting integral against the pair count, including for the varying intervals by domination at the enclosing radius. Together with §1 and [the argument without offsets](conditional.md#3-the-bounded-witness), this proves Theorem 2 with all the indicated offsets and levels.
