# Localizing the excess in reduced height

[Results](README.md) · [Product selection](products.md)

Write $`D=\max_i x_i/G`$ for $`G=\gcd(x_1,x_2,x_3)`$, $`D_i=\gcd(x_j,x_k)`$ and $`u_i=D_i/G`$ for $`\{i,j,k\}=\{1,2,3\}`$. Put $`\lambda(x)=\min\{\|a\|_\infty:0\ne a\in\mathbb Z^3,\ a\cdot x=0\}`$.

Choose absolute constants

```math
15/11<a<A<1+\alpha,\qquad
2.70<B<b<2.702,
```

where $`\alpha>4/11`$ is as in [Exterior Scores](../exterior-scores/README.md#1-the-estimate) and $`B`$ is strictly above the threshold in [the central estimate](../central-unbounded/anchored.md#2-application-to-central-scores). We keep the notation $`\mu,\pi,L,\mathcal U`$ from [the product selection](products.md). In particular

```math
\mu(\mathcal U\cap L)>\pi(\mathcal U)+\eta \tag{3}
```

for some fixed $`\eta>0`$. The measure $`\pi`$ uses raw masses at the stated radii.

## 1. Blocks with exact pair gcds

Follow [the first two cuts of Exterior Scores](../exterior-scores/divisors.md). All three input lists can be the full sparse $`W`$. We have polynomial height, fixed pair cap, distinct centers and a bounded total score, with the required pair gap on $`L`$. At this stage the exponent of the polynomial can be arbitrary.

First round the radii up on a fixed mesh of width $`\Delta`$. Use the resulting intervals in all product upper bounds, keeping the original scored measure. The new product measure $`\pi'`$ dominates $`\pi`$ with total difference $`O(\Delta)`$. The mesh adds only a fixed factor to the product count. Work with the dyadic bands $`T_i/2<x_i\le T_i`$ of that proof.

* Its fast comparison removes entire products with upper bound by their $`\pi'`$-mass plus $`o(1)`$ in aggregate. The remaining largest two bands have ratio $`N^{o(1)}`$.
* In the remaining products omit pairs whose gcd occurs as a divisor of too few labels. This costs $`o(1)`$ in score and leaves only $`N^{o(1)}`$ gcd values. A block specifies its product, bands and all three exact pair gcds. Its triple gcd is then fixed.
* [The projection calculation](../exterior-scores/divisors.md#2-a-large-pair-gcd) bounds the total score on blocks with a power gap between a pair gcd and the triple gcd by their $`\pi'`$-mass up to $`o(1)`$. To be precise, the comparison uses the product of modified winning masses on exactly those label triples, hence at most the raw product for the rounded intervals there. The power cutoff can decrease sufficiently slowly as in the cited argument.

Both comparisons use polynomial height only for divisor bounds, band counts and the small prime cutoff on the numerator masks. No upper exponent near $`4/11`$ is required for this step. The remaining disjoint blocks satisfy

```math
u_i=N^{o(1)},\qquad
D_*=\max_i T_i/G,\qquad
D_*/2<D\le D_*,\qquad
H(x_j,x_k)=D_*N^{o(1)}. \tag{4}
```

Blocks without any score on $`L`$ may be discarded.

## 2. The lower cutoff

We claim that the blocks with $`D_*\le N^A`$ together have the upper bound by their $`\pi'`$-mass plus $`o(1)`$. This uses [the normal calculation](../exterior-scores/normals.md) and [the integral comparison](../exterior-scores/integrals.md) with a change in where the height assumption is made. Here we may discard all winning marks when taking upper bounds, so take the small numerator modulus in the normal calculation equal to one. We give details of the change.

Use $`y_i=x_i/G`$ and $`Y_i=T_i/G`$ within each block. The integer labels $`y_i`$ are distinct within a role. For the calculation denote the parameter of (7) there by $`H_*`$. We have

```math
H_*=D_*/N,\qquad N^\beta\le H_*\le N^{A-1},\qquad
\max_{j\ne i} Y_j/N=H_*N^{o(1)}. \tag{5}
```

Here the first inequality uses some scored triple in the block. Thus the required upper exponent in that calculation holds with $`A-1<\alpha`$. The removal of blocks with $`Y_i`$ power-smaller than $`N`$ uses the pair cap and their subpower count, just as there.

The displacement cuts (8)–(9) of the normal calculation are made on the original scores and summed over all these blocks at once. For (8) the cost is $`O(\epsilon)`$ at a small fixed lower threshold $`\epsilon`$ on the normalized displacements. For (9), the primitive relation at a discarded occurrence has height $`h\ll H_*^{9/10}`$ and nonzero entries of size $`hN^{o(1)}`$. [Harmonic Projections, Theorem 2](../harmonic-projections/README.md#2-hits-and-the-single-grid-question) uses the actual polynomial labels, their sparsity and the original cap. It eliminates the subpower range. In the positive-power range [Active Lifts, Corollary 3](../active-lifts/README.md#1-results) uses the exponent of $`D`$, which is at most $`A`$ by (4). The opposite divisor bound there comes from the original pair cap and $`u_i=N^{o(1)}`$, as in [the normal cutoff](../exterior-scores/normals.md#3-the-normal-cutoff). Hence the cost of (9) is $`o(1)`$.

Only now drop the masks and the remaining score restrictions other than the two normal cuts and the rounded intervals. Uniform time $`Gt\bmod 1`$ gives the integral comparison at $`y_i`$. Every role is restricted to the corresponding multiples of $`G`$ before division. A grid or common progression at the new labels lifts by multiplying its steps by $`G`$, so both geometric exclusions hold. Also the pair gcds of the divided labels are subpower on the block. Enforce them by the independent signs of [the gcd calculation (5)](../exterior-scores/divisors.md#2-a-large-pair-gcd), charging the main term only on the exact restrictions. Now [the harmonic comparison](../exterior-scores/integrals.md#3-the-comparison) applies with $`q_i=g'=1`$ in its notation, by (5). There is room to increase the exponent $`A-1`$ slightly below $`\alpha`$ for the subpower size adjustments there. Its power errors sum to $`o(1)`$. Each label triple in these blocks is charged at most the product of its rounded raw masses plus $`O(\epsilon/N^3)`$. Disjointness and then $`\epsilon\downarrow0`$ prove the claim.

## 3. The upper cutoff

For any fixed $`\delta>0`$ choose a sufficiently large fixed $`C_\delta`$. On triples with $`\lambda(x)>C_\delta N`$ the expected score is bounded pointwise in the labels by $`\pi(x)+O(\delta/N^3)`$. Indeed the [Fejér majorization](../critical-triples/finish.md#1-a-relation-at-the-fourier-scale) in the pure case uses the three intervals without any masks and frequency cutoffs $`O_\delta(N)`$. Only the constant term then contributes. The total additive error is $`O(\delta)`$.

We claim that on the blocks with $`D_*>N^B`$ and $`\lambda(x)\le C_\delta N`$ the total score on $`L`$ is $`o(1)`$. If a positive mass persists for $`\lambda(x)\le N^{1-\gamma}`$ with some fixed $`\gamma>0`$, each participating triple has a central primitive relation. A shortest relation has no zero entries by the pair gap on $`L`$. Its value on the numerator vector is integral and bounded in absolute value by $`3N^{-\gamma}`$, thus zero. Distinct centers imply uniqueness up to sign. Use [the central estimate](../central-unbounded/anchored.md#2-application-to-central-scores) with $`D\ge N^{B-o(1)}`$, (4), the top two speed comparison, the pair cap and sparsity. This gives a contradiction.

Otherwise, if the claim fails, pass to positive mass with $`\lambda(x)=N^{1+o(1)}`$ by diagonalization. The score has mass at most $`N^{-3+o(1)}`$ per triple by [the short and long relation bounds](../critical-triples/finish.md#4-quadratic-height). Multiplication by a small fixed constant times $`N^2`$ yields weights of total $`\gg N^2`$, bounded by $`N^{-1+o(1)}`$ each and by one on each pair. Since $`B>2`$, [the inverse theorem, case 1](../critical-triples/inverse.md#1-statement) puts positive mass in a single rational plane.

This contradicts the common progression exclusion. To see this, fix one of the subpower many products and then one row denominator per role, at subpower cost. The remaining mass is $`N^{-o(1)}`$ in the original units, so each role supplies $`N^{1-o(1)}`$ labels by the pair cap. With $`d=N^{o(1)}`$ the lcm of the three denominators, the labels have the form

```math
(a_0 i+b_0 j)/d,\qquad |i|\le d I,\quad |j|\le d J,\qquad
1\le I\le J,\quad IJ=N^{1+o(1)}
```

with integers $`a_0,b_0,i,j`$. The lattice giving integral values contains $`d\mathbb Z^2`$. It has a basis $`(r,f),(0,l)`$ with $`1\le r,l\le d`$ and $`0\le f<l`$, by taking the first projection and its kernel. Thus the coordinates on this basis are bounded by $`d I`$ and $`d J+d I`$ respectively. The images of the basis give common integer steps and a box of volume $`N^{1+o(1)}`$, as desired.

## 4. What remains

Choose the fixed mesh width $`\Delta`$ small compared with the excess in (3). On the blocks

```math
N^A<D_*\le N^B \tag{6}
```

there remains a positive excess of score on $`L`$ over the raw product on those entire blocks. Indeed the charges of §§1–3 use disjoint label triples in $`\mathcal U`$, with the rounding costing $`O(\Delta)`$ in total, and $`\delta`$ may be taken sufficiently small. We may omit whole blocks without score.

Within (6) we can also restrict the excess to the set of triples satisfying

```math
x\in L,\qquad N^\nu\le\lambda(x)\le C_\delta N \tag{7}
```

for some fixed $`\nu>0`$. Use the pointwise upper bound of §3 for the upper restriction, taking $`\delta`$ sufficiently small for all uses. The lower restriction can cost arbitrarily little score for sufficiently small fixed $`\nu`$. Otherwise there is positive mass at $`\lambda(x)=N^{o(1)}`$ on a subsequence. Again the shortest relation has all entries nonzero and vanishes on the numerator vector. This contradicts [Harmonic Projections, Theorem 2](../harmonic-projections/README.md#2-hits-and-the-single-grid-question) with the original cap and sparse labels. Take $`\nu<1/2`$.

Consequently some set of ordered triples satisfying (4), (6) and (7) carries mass bounded below and even has $`\mu-\pi`$ bounded below there. On every such triple all three pair heights are between $`N^a`$ and $`N^b`$ for large $`N`$ and have mutual ratios $`N^{o(1)}`$. Each triple costs $`O(N^{-2-\nu})`$ by [the individual estimates](../critical-triples/finish.md#2-consequences-of-actual-hits) for $`\lambda\le N/4`$ and the Fejér bound $`O(N^{-3})`$ for $`\lambda>N/4`$. In particular $`\gg N^{2+\nu}`$ distinct ordered triples have positive score. We can restrict to triples with $`\mu(x)>\pi(x)`$ while preserving the positive excess.
