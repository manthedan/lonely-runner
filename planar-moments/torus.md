# Transfer of nonzero levels

[Main results and proof index](README.md)

Here we give a version of [the comparison with congruences](residues.md) that no longer involves either generator in the answer. In particular it gives an upper bound on one compact set by the same calculation at much larger, polynomial heights. We use a torus of two independent coordinates to describe the common upper bound.

## 1. The two laws

Keep the setup there, with positive speeds $`v_i=A x_i+B y_i`$. At uniform time $`t`$ use

```math
\xi_i=N(v_i t-m_i),\qquad m_i\in\mathbb Z.
```

For the second law take $`s`$ uniform in $`\mathbb R^2/\mathbb Z^2`$ and use

```math
\xi_i=N(b_i\cdot s-m_i).
```

At either law restrict to $`|\xi_i|\le1`$. More generally any fixed bounded window is allowed, by first changing the reference size by a fixed factor and scaling the windows. If necessary use the integer part of that changed size, which changes interval lengths by $`o(1)`$.

Put $`d=(x_i)_i\times(y_i)_i`$, $`D=\gcd(d_1,d_2,d_3)`$ and $`a=d/D`$ for a triple with all pairs independent. The latter is the primitive relation among the rows, and $`D`$ is the index in (1) of the comparison. We consider **nonzero levels**

```math
\ell=a\cdot m\ne0.
```

Their absolute values satisfy $`D|\ell|\le 6K`$. A level or numerator test invariant under $`m\mapsto m+\mathcal B^T j`$ for $`j\in\mathbb Z^2`$ can be evaluated on either law. We use this invariance for the resulting test, but individual terms of an expansion may be evaluated using integer periods enlarged to accommodate the congruences.

Take a modulus $`M=N^{o(1)}`$ and use both time and the two torus coordinates modulo $`M`$. At prescribed level $`\ell`$ in the second law, $`m\bmod M`$ is uniform among the $`M^2`$ solutions to $`a\cdot m\equiv\ell\bmod M`$. The measure in $`\xi`$ at the level, before the residue restriction, is

```math
\frac{1}{N^2 |a|}\ d\mathcal H^2(\xi)
  \quad\text{on }\quad a\cdot \xi=-N\ell, \tag{2}
```

where $`|a|`$ is Euclidean length. Indeed the area Jacobian is $`N^2 |d|`$ and $`\mathcal B^T\mathbb Z^2`$ has index $`D`$ in the integral plane of the homogeneous relation. At the enlarged period each residue on the level has $`D`$ classes of lifts modulo $`M\mathcal B^T\mathbb Z^2`$, by dividing differences by $`M`$. This proves both formulas. In particular the mass in a fixed ball on all nonzero levels is $`O(N^{-3})`$ per triple. There are $`O(|a|/N)`$ such levels since zero was omitted.

## 2. Admissible tests and cuts

We describe a class of tests useful below. We permit finite sums or integrals with total absolute coefficient mass $`N^{o(1)}`$ of products of
* one bounded weight in each row separately,
* one numerator residue class in each position with a common modulus $`M=N^{o(1)}`$,
* a bounded Lipschitz function of the normalized rows $`X_i`$ and the errors $`\xi`$ with Lipschitz constant $`N^{o(1)}`$, supported on $`|\xi_i|\le1`$.

The subpower estimates are uniform, including bounds on the factors. Moduli can vary from term to term. We can take a common multiple for the time periods without introducing any factors in the estimates. We can also allow the total mass and Lipschitz bounds to be $`O(N^\tau)`$ for sufficiently small fixed $`\tau>0`$.

In the first law write

```math
G=\gcd(v_1,v_2,v_3),\qquad h=(v/G)\times m,\qquad
u=v/(NH),\qquad h/(H/G)=-u\times\xi.
```

Use a regular half-open grid of side $`N^{-\eta}`$ on each of the six normalized scalar row coordinates and the three coordinates of $`-u\times\xi`$, with small fixed $`\eta>0`$. Restrict to a union of grid cells on which all three pair determinants and $`|u|`$ are bounded below in absolute value by $`N^{-o(1)}`$, and every multiplier coordinate is likewise separated from zero. In the first law impose also the cuts $`(*)`$ of the comparison where needed. In the second law impose the same grid restriction, using the same $`u`$ from the original speeds, with no arithmetic cuts.

**Transfer lemma.** For sufficiently small fixed $`\eta>0`$, the sums over the three lists on nonzero levels in these two calculations agree up to $`o(1)`$, uniformly on the indicated class of tests, also for sufficiently small $`\tau`$ depending on $`\eta`$. In particular for a nonnegative test one may drop all cell restrictions in the torus upper bound.

Here and below the uniformity is after the subsequence choice in the comparison. The same grid need only be used within this lemma.

## 3. Integer and real fibers

Since

```math
\mathcal B h=(d\cdot m/G)(B,-A)
```

and $`(A,B)=1`$, we have an integer target $`k=d\cdot m/G\ne0`$ and $`G|k|\le 6K`$ in product notation. Use $`g=G`$, $`R=H/g`$. For an allowed triple at this $`g,k`$ one has $`v\cdot h=0`$. Each such $`h`$ has a unique class of lifts $`m`$ modulo $`v/g`$, because $`v/g`$ is primitive. Indeed $`m=h\times z`$ works if $`z\cdot(v/g)=1`$.

For any residue specification $`m\equiv m_0\bmod M`$ it suffices to require

```math
h\equiv(v/g)\times m_0\bmod M
```

and multiply the contribution by $`1/M`$. This follows from the same lifting statement modulo $`M`$ by the vector identity with $`z`$. The $`Mg`$ translates of a lift modulo $`M v`$ sample the $`M`$ residues equally. For a Lipschitz test $`F(X,\xi)`$ the contribution at fixed $`h`$, apart from this factor, is

```math
\frac{\mathcal K(h/R)}{N^2 R},\qquad
\mathcal K(w)=\int_{\mathbb R}
F\left(X,\frac{u\times w}{|u|^2}+s u\right)\,ds. \tag{3}
```

Indeed over time on the real lift, the error travels on $`-u\times\xi=w`$ at parameter speed $`N^2H`$, giving (3) after counting the lifts. On the stated cells the integral and its Lipschitz constant in $`(X,w)`$ are both $`N^{o(1)}`$ for the initial class of tests, because one may restrict to $`|s|\le 2/|u|`$.

Separate the exact speed gcd at each $`g`$ by the [independent bits](../dense-boxes/transverse.md#4-determinant-formula-and-support-weights), using **all** primes up to the polynomial speed bound. Each weight is $`N^{o(1)}`$ by the usual divisor bound. Also split the row weights by the residues of $`v_i/g`$ modulo $`M`$ when $`g\mid v_i`$. Thus the multiplier residue in (3) is fixed, at a cost of subpower many terms. Replace $`\mathcal K`$ by a constant in each cell and apply [comparison (1)](residues.md#1-claim-and-notation).

For the arithmetic factor note that

```math
\mathcal G\cap\mathbb Z(B,-A)=(D/g)\mathbb Z(B,-A).
```

Indeed the primitive functional $`(A,B)`$ maps $`\mathbb Z^2`$ onto $`\mathbb Z`$ and $`\mathcal G`$ onto $`g\mathbb Z`$, giving the displayed index by taking kernels. Hence $`g\mid D`$, the possible $`k`$ are $`D\ell/g`$, and the feasibility test in (1) is just $`a\cdot m_0\equiv\ell\bmod M`$. The factor $`1/M`$ in that comparison together with the lift factor gives exactly $`1/M^2`$.

In the real integral put $`X=(x_i/I)_i`$, $`Y=(y_i/J)_i`$ temporarily, $`\alpha=(AI,BJ)/(NH)`$. Then $`u=\alpha_1 X+\alpha_2 Y`$, and

```math
((X\cdot w),(Y\cdot w))
  =-(\alpha_2,-\alpha_1)(X\times Y)\cdot\xi,
  \qquad w=-u\times\xi.
```

The value of $`(X\times Y)\cdot\xi`$ must therefore be $`-D\ell/K`$. Along this plane of errors, coordinates consisting of arclength in $`w`$ and the parameter $`s`$ in (3) have area Jacobian one. One direction has length factor $`1/|u|`$, the other $`|u|`$, and they are orthogonal. By the density definition in (1), after restoring $`\mathcal K`$, the resulting coefficient of area measure is

```math
\frac{D}{K N^3 |X\times Y|}
  =\frac1{N^2 |a|}.
```

Thus the arithmetic and real measures give (2) on the selected cells, including the residue specification.

For completeness the total unweighted sum of $`1/(N^2R)`$ in the selected cells before inserting kernel factors is $`N^{o(1)}`$. To see this apply (1) with constant row weights on each cell, retaining the speed gcd and using no residue test. After summing cells, the total length on the $`w`$-fiber inside the bounded multiplier box is $`O(1)`$, and the normalized minor length is at least $`N^{-o(1)}`$ on the contributing rows. Also $`D\mid gk`$ whenever feasible, hence $`D\le12K`$. These give the assertion with the comparison error included. The same bound applies to the real main terms by this proof.

Consequently the total cost of replacing and restoring $`\mathcal K`$ is $`N^{-\eta+o(1)}`$. The comparison errors are $`O(N^{9\eta-c+o(1)})`$. Extra growth of $`N^\tau`$ in the total coefficient mass, factor bounds and Lipschitz norms increases each error by at most $`N^{6\tau}`$. We may take $`\eta<c/20`$, then $`\tau<\eta/20`$. This proves the lemma.

## 4. Using the upper bound

At bounded error windows each pair at distinct centers has hit probability $`O(N^{-2})`$. Throughout take this term to refer to distinct rational centers $`m_i/v_i`$ at the same lift of time. For scores in $`[0,1]`$ on three distinct centers with bounded pointwise sum over completions of any specified pair, the cuts can retain all but $`o(1)`$ expected score, as follows.

Fix $`Q=\max(K,\log N)`$. Delete shifted rows with a zero second coordinate or content greater than $`Q^3`$. Both deletions cost $`o(N)`$ labels by the box count of [the critical case](../planar-boxes/critical.md#1-setup). No content bound is needed on the long axis. Any $`o(N)`$ deletion costs negligible score by the pair bound.

Outside $`o(N^2)`$ pairs in each pair of positions we may require

```math
|\det(X_i,X_j)|\ge Q^{-8},\qquad
\gcd(v_i,v_j)\le Q^{10},\qquad u_i\ge Q^{-8}
\ \text{at every shifted position}. \tag{4}
```

Use [the arbitrary-side determinant and gcd bounds](../no-kernel/geometry.md#2-common-factors-after-restriction-to-a-plane), reversing axes there. Every pair here contains a shifted member. The velocity bound follows from [the velocity strip](../dense-boxes/transverse.md#2-divisors-and-exceptional-pairs) at width $`Q^{-8}`$. Thus every pair contains one speed at least $`NH Q^{-8}`$, and on all surviving pairs one has

```math
H(v_i,v_j)\ge NH Q^{-18}.
```

Drop pair displacements $`|v_i m_j-v_jm_i|<H Q^{-20}`$ at cost $`O(Q^{-12}/N^2)`$ per pair by counting nonzero multiples of the speed gcd and using the faster speed for the overlap length. Keep all cells meeting the velocity, determinant and displacement cuts. Their lower bounds persist up to a factor two, by the mesh size. If $`(*)`$ is needed use [the multiplier cuts](../dense-boxes/transverse.md#3-the-multiplier-cuts). Indeed the common divisor of all $`h_i`$ divides $`k`$ by primitivity, the pair gcds in (4) are subpower, and the speed divisor counts are subpower as well. This verifies every cut on the first law.

If the third list has arbitrary shifted and unshifted positions, separate it accordingly. For an axis position and $`I\ge N^{\epsilon'}`$ with $`\epsilon'>0`$ fixed we may omit the entire position since $`J=o(N)`$. Thus the extra requirement $`I=N^{o(1)}`$ in the axis comparison causes no loss after subsequence extraction.

Suppose at least one of the three lists has additive energy $`o(N^3)`$. Then scores on the central level $`\ell=0`$ are negligible. Here are details to specify the hypotheses of the cited results. On this level $`a\cdot m=a\cdot v=0`$, all entries of $`a`$ are nonzero, and $`a`$ is fixed for each triple. By [the primitive relation bound](../no-kernel/geometry.md#4-consequence-for-central-scores) at any one distinguished pair, $`|a|_\infty\le Q^{30}`$ outside $`o(1)`$ score. The estimate there applies to separate lists since the three lists have $`O(N)`$ labels in the same box and the counts concern the fixed pair of roles. We may split lists into boundedly many pieces of size at most $`N`$ if needed.

Write $`h_0=|a|_\infty`$ and $`w`$ for $`N^2`$ times the integrated score at a triple, after rescaling by a sufficiently small fixed constant. Then $`w\le1/h_0`$ by [the central section bound](../dense-boxes/vector-recovery.md#4-section-estimate). We have the three constant pair bounds, and the opposite divisor bounds of [vector recovery](../dense-boxes/vector-recovery.md#3-bounded-equations-in-hit-scores) with constant load. Indeed the normalized displacement at a pair is a nonzero multiple of the opposite coefficient divided by the pair gcd over the triple gcd, since $`(v/G)\times m`$ is an integral multiple of $`a`$. Its probability at multiples of an integer $`d`$ is $`O(1/(dN^2))`$ by counting nonzero displacements. This argument needs no election.

For $`\log h_0\ge(\log N)^{1/2000}`$ use [exact vector recovery §1](../dense-boxes/vector-recovery.md#1-lemma) with the actual pairwise independent rows. For smaller unbounded $`h_0`$ use [small relations](../rescaled-triples/README.md#1-statement), with the height bound (4). For any fixed equation there are $`o(N^2)`$ triples by [Cauchy on scaled differences](../joint-moments/triples.md#1-an-upper-bound-at-three-different-centers). Thus bounded ranges are negligible as well and the lower cutoff of the unbounded range can be made to tend to infinity by diagonal selection. This proves the central assertion.

As a first consequence, writing $`n_i`$ for the list sizes, the total expected score is at most

```math
\frac{8n_1n_2n_3}{N^3}+o(1). \tag{5}
```

Apply the transfer lemma after the stated deletions to the raw unmasked hits on nonzero levels. For the error cube one can use a smooth majorant supported on a slightly larger cube, changing the reference size and grid as necessary. In (2) the parallel section area is even and nonincreasing in the absolute distance from the center for any centered cube, by convexity and symmetry. Summing all nonzero sections gives at most the cube volume times $`N^{-3}`$, by the spacing $`N/|a|`$. Shrinking the enlargement proves (5).

## 5. A high polynomial model

For the same integral rows put

```math
v_i^*=\lfloor N^{10}\rfloor x_i+
  (\lfloor N^{10}\rfloor+1)y_i.
```

Allow either sign, using the corresponding signed error. Absolute values and reflection of intervals can always be used instead. On fixed planar boxes two rows have equal $`v^*`$ only if identical, since the scaled kernel minimum is at least $`N^{9-o(1)}`$. The same statement holds for equality up to sign or bounded linear equations by the same argument. Independent rows have pair height at least $`N^{9-o(1)}`$ up to an absolute factor, by taking the kernel vector $`(v_j^* b_i-v_i^* b_j)/\gcd(v_i^*,v_j^*)`$.

For admissible tests with nonzero levels one may replace the torus calculation by uniform scalar time at these new labels with $`o(1)`$ total error. This remains true on **any** subfamily of triples having all normalized pair determinants at least $`N^{-o(1)}`$ in magnitude. Here no displacement or arithmetic cuts are used in either calculation. We give the direct estimate.

At each triple and level use (3) for the starred speeds, including the factor $`1/M`$ for any prescribed residue. Let $`H^*,u^*,g^*,R^*`$ denote the corresponding parameters. We have $`g^*\mid D\le6K`$ on nonzero levels in the cube and $`H^*\ge N^9/2`$ eventually. The normalized velocity vector has length at least $`N^{-o(1)}`$ by the determinant hypothesis. Thus the line kernel in (3) has bounded support and both its supremum and variation along a line are at most $`N^{o(1)}`$ for the initial class.

Replace the sum along the progression of step $`M a`$ in $`h`$ by the corresponding real integral at cost $`N^{o(1)}`$ before the prefactor $`1/(M N^2 R^*)`$. The main term gives exactly (2) by §3. Each triple has at most $`12K`$ nonzero levels in the cube. Hence the total discrepancy is $`O(N^{-8+o(1)})`$, still negligible with the small fixed power losses of §2.

In using this version we may also assume all three starred gcds at pairs are at most $`Q^{10}`$, after enlarging the absolute constant in $`Q`$ if necessary. Indeed only $`o(N^2)`$ independent pairs are omitted by the plane gcd estimate for the primitive starred form. On the initial side the score load permits this omission. Alternatively on the torus side a bounded nonnegative test costs only $`O(N^{-3})`$ per triple by (2), so any such omitted triples can be dropped there after transfer.

On the remaining nonzero levels all three rational centers in the starred law are distinct. Indeed a coincident pair at positions $`i,j`$ would give

```math
\ell=a_k(m_k-v_k^*m_i/v_i^*)
```

at the complementary position $`k`$. Here we use the real lift of the common center, valid for bounded errors. Thus with $`G_{ij}=\gcd(v_i^*,v_j^*)`$,

```math
1/G_{ij}\le |m_k-v_k^*m_i/v_i^*|
  \le \frac{1+|v_k^*|/\max(|v_i^*|,|v_j^*|)}N.
```

By the normalized minor bound the numerator on the right is $`N^{o(1)}`$, contradicting $`G_{ij}\le Q^{10}`$.
