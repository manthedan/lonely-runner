# Eliminating the witness

[Main results and proof index](README.md)

## 1. Conditional laws of the pairs

Use the single factor of [the witness calculation](witness.md), at level one. Let $`f,g`$ be continuous even functions of compact support on $`(-1,1)`$. In the ordinary radius count $`A=A_1`$ let $`A(f)`$ sum $`f`$ on the scaled errors at the winners. Use the same notation in the weak limit. The means of all these variables are independent of the ordinary observation by [the conditional first moment](../progressions/external.md). The product $`A(f)A(g)`$ counts the off-diagonal pairs plus $`A(fg)`$. All these expectations and their products with bounded continuous observation tests pass to limits by [uniform integrability](../cluster-pairs/README.md).

Apply [the prime average](lift.md#4-the-prime-means) and the restrictions and limits chosen in [the witness calculation](witness.md#1-choice-of-blocks). In the linear case test the lattice $`L`$ by $`F`$ of mean zero. In the affine case test $`(L,U)`$ by $`F`$ of zero mean in the offset at fixed $`L`$, initially a single nonconstant chart mode. The result is

```math
\mathbb E[A(f)A(g)F]=
  \int f(s)g(s')\,\mathcal I_{k,y}(F)\,dK, \tag{1}
```

where $`\mathcal I_{k,y}`$ denotes [the Haar incidence law](../progressions/incidence.md) given a primitive column on layer $`k`$ at position $`y`$. Use $`k=0`$ only in the linear case and all $`k\ge0`$ in the affine case. At $`k=0`$ the affine incidence still has uniform offset, so its mean of $`F`$ is zero.

To check (1), the diagonal contributes zero. For the off-diagonal first use interval tests and the instances of the lift included along the diagonal, then uniform approximation. Outside the bounded witness window, the transformed mean costs arbitrarily little in the limit by (5) of [the lift](lift.md). On that window take a fixed cap as in (2) there. At a prescribed witness, the mean $`T_pF`$ converges to $`\mathcal I_{k,y}(F)`$ in source-fiber $`L^2`$ by [the incidence argument at bounded points](../sparse-pairs/escape.md#where-a-bounded-point-is-present). Explicitly the source point has real position $`(x,z/p)`$ when $`y=(x,z)`$, so the prime step takes it to the desired position. Integrating the squared error over the bounded incidence costs $`o_R(1/p)`$ by that argument, including the $`1/p`$ Jacobian. Using a designated witness can only reduce this squared error compared with summing over all witnesses. The second bound of (4) in the lift now gives $`o_{B,R}(1)`$ after multiplying by $`p^2`$. At fixed primes these statements apply after the $`N`$ limit. One may ignore competing witnesses at cost $`o_{B,R}(1)`$, and use continuity of the incidence means away from the linear origin, whose small neighborhoods have arbitrarily small cost by [the witness marginal bound](witness.md#2-construction-and-absolute-continuity). The other cutoff boundaries can be taken null. Thus we can read off the integral on the right on bounded windows. Remove the cap by (2) of the lift, and use the error-marginal bound on $`K`$ to exhaust the windows. This proves (1).

Use the real densities from [the absolute continuity assertion](witness.md#2-construction-and-absolute-continuity),

```math
c_k h_k[f,g]\,(y)\,dy =
  \int \tfrac12(f(s)g(s')+g(s)f(s'))\,dK(s,s',y,k,\xi), \tag{2}
```

where the right side retains $`y`$ and uses the prescribed layer. These are symmetric bilinear in $`f,g`$, have summable $`L^1`$ norms in $`k`$, and $`h_0`$ is even in $`y`$. In the linear case use $`h=h_0/2`$, counting both signs in $`S(h)`$. In the affine case take just $`h=(h_k)_{k\ge1}`$. Unfolding the ordinary incidence means in (1) gives the two formulas

```math
\begin{aligned}
  \mathbb E[A(f)A(g)\mid L]
  &=\mathbb E[A(f)A(g)]+S(h)-\mathbb E S(h)
  &&\text{(linear)},\\
  \mathbb E[A(f)A(g)\mid L,U]
  &=\mathbb E[A(f)A(g)\mid L]+S(h)-\mathbb E S(h)
  &&\text{(affine)}.
\end{aligned} \tag{3}
```

Here $`S`$ denotes the applicable transform of [the positivity test](cusp.md#1-two-transforms). In the second formula the mean of $`S(h)`$ in $`U`$ is constant in $`L`$, by the same torus integration computing $`c_k`$. The stated tests determine the corresponding signed measures. In particular for the second formula we use the offset-independent marginal and all nonconstant Fourier modes locally, with chart localization. These arguments require only integrable densities.

## 2. The linear case

Take $`f=g`$. Then (3) gives a constant lower bound on $`S(h)`$. We verify the extra hypothesis at the origin in [the linear positivity test](cusp.md#1-two-transforms). Write $`K_0(y)`$ for the density obtained from (2) with both tests the full indicator of $`[-1,1]`$ and $`k=0`$. It is nonnegative. Formula (3) applies to this indicator by bounded approximation in the error variables. Endpoints have zero first and second factorial mass. In particular

```math
0\le S(K_0/2)\le \mathbb E[A^2\mid L]+C
```

for a constant $`C`$, and $`|h|\le\|f\|_\infty^2 K_0/2`$.

Let $`E_T`$ be the event that the shortest linear vector has length at most $`1/T`$. By Siegel, $`\Pr(E_T)\ll T^{-D}`$. For any $`B>0`$,

```math
\begin{aligned}
  c_0\int_{|y|\le1/T} K_0(y)\,dy
  &\le \mathbb E[1_{E_T}S(K_0/2)]\\
  &\ll (1+B)T^{-D}+\mathbb E[A^2 1_{\{A>B\}}].
\end{aligned} \tag{4}
```

Indeed $`A^2\le BA`$ on $`A\le B`$, and the conditional mean of $`A`$ is constant. Under [the tail hypothesis](README.md#1-statement) for this dimension, choose $`B\to\infty`$ with $`B^{D-1}\mathbb E[A^2 1_{\{A>B\}}]\to0`$. Taking $`T/B\to\infty`$ sufficiently slowly, the right side of (4) is $`o(T^{1-D})`$. This proves the required origin bound.

## 3. Homogeneity eliminates all masses

In the linear case [the zero-integral calculation](witness.md#4-integrated-weights) gives $`\int h[f,f]=0`$ whenever $`\int f=0`$. Thus the hypotheses of [the bilinear consequence](cusp.md#4-a-bilinear-consequence) hold. In particular $`h[f,g]=0`$ for every such $`f`$ and every even $`g`$. It follows that the linear density is zero for **all** tests, as we detail below. In particular our linear conditional formula (3) becomes constant. The proof uses any allowed choice of blocks, constraints and restrictions in the witness chapter.

Next use the one-offset calculation after the linear conclusion. Its conditional mean term at fixed $`L`$ in (3) is now constant. Thus $`S(h[f,f])`$ is again bounded below almost surely. Apply the same bilinear consequence in its affine version using (4) of the witness chapter at each layer. In both cases write

```math
G[f,g]\,(y)=
\begin{cases}
  h[f,g]\,(y) &\text{in the linear case},\\
  \sum_{k\ge1}\varphi(k)\,h_k[f,g]\,(k y)&\text{in the affine case}.
\end{cases}
```

These are finite signed densities in $`L^1`$, symmetric bilinear, and vanish if either input has integral zero. Consequently $`G[f,g]=(\int f)(\int g)G_*`$ for a single integrable function $`G_*`$. This function is nonnegative by using nonnegative inputs.

Take the same nonnegative even $`f`$ of integral one in both slots and take $`f_r(s)=f(s/r)`$ for $`r=1/2`$. Then

```math
G[f_r,f_r]=r^2 G[f,f]=r^2 G_*.
```

On the other hand, [homogeneity (2)](witness.md#3-two-symmetries) makes the measure with this density equal to $`r^2`$ times the pushforward of $`G_*\,dy`$ by $`(x,z)\mapsto(x,rz)`$. These maps commute with the layer scalings in $`G`$. Hence a finite absolutely continuous measure is invariant by a strict vertical contraction. It is supported on $`z=0`$ by iteration, and therefore zero. This proves the asserted vanishing in the linear case and the affine case in the stated order.

In the affine case each summand for nonnegative inputs is nonnegative. Thus the conclusion separately kills every positive layer. By exhaustion in the errors and (2), in either case we have proved that the measure $`K`$ itself has zero restriction to the indicated layers for errors in $`(-1,1)^2`$. Homogeneity extends this to all errors. In particular the weighted mass of sparse pairs accompanied by a bounded primitive witness on those layers tends to zero on the pruned lists in the bracket average. Indeed this is a compact-window statement of vague convergence, and [the witness argument](witness.md#2-construction-and-absolute-continuity) permits reading any bounded witness there. In the affine application we may also read a **nonprimitive** witness at a fixed nonzero layer, by dividing its content to one of finitely many positive layers.

## 4. Products, levels and arbitrary intervals

It remains to establish the assertion for a product of centered tests of arbitrary fixed factors and level, with offset frequencies reduced as in [the lift](lift.md#3-a-common-restriction-for-one-product-of-tests). For each factor use the just proved linear witness bound on its zero layer. For every fixed nonzero layer $`k`$ of that factor apply the one-offset witness bound using as single offset the column for the fixed combination $`h^Tk`$. This is an admissible presentation by the no-bounded-relation hypothesis. The witness in question is a witness in this presentation at layer one, including its scaled error, with no requirement about the old level.

Here is the order of pruning. At a stage with $`\delta`$ small, include the first finitely many layers in an exhaustion and the tests at level one for each of their single-factor arguments. Take increasing finite lists exhausting their determining tests and error intervals. Prune independently for each single-factor argument using its own threshold $`e_i(p)`$ on the original pair list, and for the product using the common minimum $`e(p)`$. Each removal in a single-factor calculation is contained in a removal class $`J_p`$ for the product because $`e_i(p)\ge e(p)`$. Thus by [the shift estimate](lift.md#3-a-common-restriction-for-one-product-of-tests) we may take the intersection of all retained restrictions in the product argument at cost $`o(1)`$ on the original product test. The total number of deletion steps at the stage has a known finite upper bound, so the prime cutoff is chosen sufficiently large for this bound before any pruning. Each pruned calculation retains the property needed for (3) of the lift. Use the same prime blocks for all these arguments, imposing the product's old level as an additional modulus. For every fixed layer the conclusions of §3 hold on these blocks for its own pruned restriction, hence also for the smaller intersection by nonnegativity.

Now apply [the lift](lift.md#4-the-prime-means) to the product. On $`E_{R,p}`$ only finitely many layers can occur for each fixed $`R`$. The preceding vanishing estimates dispose of these terms even with a bounded test. Outside this event use (5) of that chapter and send $`R`$ to infinity. The original centered product integral must be zero in the limit.

This argument applies to any prescribed sublists and bounded varying intervals in the pair. Indeed their source counts are dominated by the common centered counts at enlarged fixed radii. In summation by parts each pair has membership on an interval of primes, also for intervals varying with the labels. The same shift bounds hold by the containing radius, and each fixed-prime pair estimate holds by [the lift, §1](lift.md#1-setting). The constant test is exactly that pair estimate. Products and constants suffice by localization, Fourier expansion in base charts, and uniform integrability as in [the ordinary prime argument](../joint-moments/prime.md). This proves the conditional formula, including the passage to all fixed levels or countably many admissible observations by increasing finite systems.
