# THM_ATLAS_EXTENSION

[THM_ATLAS_EXTENSION](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_TWO_ROW_KERNEL].** Write $`A=\mathbb R\times\mathbb A_f`$, $`K=\widehat{\mathbb Z}`$ with volume one. Let $`P_{y,z}`$ be a measurable probability kernel of arrays $`T`$ indexed by $`\mathbb Q^2`$, in a compact metric alphabet with fixed null symbol at the origin. Assume only covariance

```math
P_{U(y,z)^\top}
  =\operatorname{law}_{P_{y,z}}(T_{rU})_{r\in\mathbb Q^2}
  \qquad(U\in{\mathrm{GL}}_2(\mathbb Q)), \tag{1}
```

almost everywhere for product Haar measure. Vectors $`r`$ are rows. A line array keeps all rational multiples of one row. An optional extra hypothesis is that the two coordinate line arrays have conditional law $`m_y\otimes m_z`$, for a measurable one-input kernel $`m`$.

2. **Step 2 [uses 1]. Theorem.** For countably many independent inputs $`Y_i`$ on $`A`$ of common probability law equivalent to Haar, there exists a jointly sampled array $`S`$ indexed by finitely supported rational rows, exchangeable under coordinate permutations together with the inputs. For every two linearly independent rows $`v,w`$,

```math
\operatorname{law}\big((S_{av+bw})_{a,b\in\mathbb Q}\mid (Y_i)_i\big)
  =P_{vY,wY}. \tag{2}
```

Under the extra hypothesis, conditional on *all* inputs, a line array at $`v`$ has law $`m_{vY}`$ independently of the entire array on any rational subspace not containing $`v`$. We do not assert invariance of all the higher correlations under arbitrary rational basis changes or independence between two disjoint higher-dimensional subspaces.

3. **Step 3 [uses 1,2, THM_ATLAS_CLOSURE]. Application and scope.** Every [Atlas Closure](THM_ATLAS_CLOSURE.md) law has a kernel as in Step 1, including the extra hypothesis. Indeed first take the masks on the whole base, by weak extraction on successively larger boxes. Fixed integrable base weights pass as in Closure Step 4, so (1) passes by rational change of variables. The line conclusion passes since on the two independent inputs a mask gives a product law, and products converge to products. Values at almost all other inputs are determined by the unit box. In fact almost every finite $`J`$ has $`DJ\in K`$ for some integer $`D`$ with $`DJ`$ divisible by arbitrarily large primes, by the vanishing Euler product and countable exhaustion. Thus any real component can simultaneously be sent into $`[0,1]`$ by a signed scaling $`D/p`$ keeping the finite one integral. Use (1) piecewise on the two inputs.

   In particular any almost sure coverage constraint in Closure (3) holds on every restricted Farey pair of the extension by (2), with the indicated completion there. More generally, demanding simultaneous extensions with precisely (2) and the single-line independence above cannot strengthen the test on a proposed covariant pair law. This result does not identify all such laws with mask limits.

4. **Step 4 [uses 1]. Sampling on one plane.** Fix positive integers $`D,R,L,n`$. First choose $`y=(x,J)`$ and $`z=(x',H)`$ uniformly in $`[1/2,1]\times K`$, conditioned on $`(J,H)=1`$. Sample $`T`$ by $`P_{y,z}`$. Use $`n`$ product copies of the following finite *measure* on integer pairs $`(a,b)`$, for positive integers $`M`$ tending to infinity:

```math
|b|\le LM,\qquad |ax+bx'|\le RD,\qquad
\text{weight }\frac{x}{2RD(2LM+1)}.
```

Write the resulting integer matrix as $`B=[a\ b]`$ and take

```math
Y_i=(a_i y+b_i z)/D,\quad t_i=b_i/M,\quad S_r=T_{rB/D}.
```

Each row measure has uniformly bounded mass. The output array need only be observed at finitely many indices at a time.

5. **Step 5 [uses 4].** For almost every initial input, the single-row law of $`(Y_i,t_i)`$ converges to uniform probability on

```math
[-R,R]\times D^{-1}K\times[-L,L].
```

Indeed $`x'/x`$ is irrational. Fixing $`a,b`$ modulo $`h`$, the shifts of the real $`a`$-grid of step $`hx`$ are uniformly distributed modulo $`hx`$ as $`b`$ varies in its progression in any fixed subinterval of the scaled range. This follows by summing each nonconstant exponential as a geometric series. The weight then gives uniform real positions and residue pairs, jointly with the last coordinate. Since $`(J,H)`$ is primitive the finite linear combination is uniform modulo $`h`$. Taking products proves convergence of all $`n`$ base rows to independent copies, also after integrating over the initial input.

6. **Step 6 [uses 4,5].** Fix independent $`v,w\in\mathbb Q^n`$, and write $`A`$ for the matrix with those rows multiplied by an integer $`c>0`$ clearing denominators. Set $`B'=AB`$, $`h=\det B'`$. Entries are $`O(M)`$. Since

```math
h x / M = \det[D\,A\,\Re Y\ \ A t],
```

we have $`|h|\ll M`$. The upper limiting mass with $`|h|<\delta M`$ tends to zero as $`\delta\downarrow0`$ by Step 5, since this last polynomial determinant is nonzero almost everywhere. On $`h\ne0`$, conditional on the initial points and sampled rows, (1) gives (2) exactly. To pass this merely measurable kernel to a limit, a uniform absolute continuity bound is necessary.

7. **Step 7 [uses 6]. Determinant count.** Let $`u=(u_1,u_2)\in K^2`$ be the finite row of $`cD(vY,wY)^\top`$. If $`|h|\ge\delta M`$ then the two columns of $`B'`$ belong to

```math
\Gamma_h=\{e\in\mathbb Z^2:\det[e\ u]\equiv0\bmod |h|\},
  \qquad [\mathbb Z^2:\Gamma_h]=|h|/g,\quad g=(|h|,u_1,u_2).
```

The index follows from the image ideal modulo $`|h|`$. Necessity follows by applying the adjugate to $`B'(J,H)^\top=u`$. For this fixed $`h`$ the number of possible matrices is

```math
\ll M^2\,\frac{g\,\tau(g)}{|h|}, \tag{3}
```

where $`\tau`$ counts divisors. Indeed in the lattice the first column is $`e d`$ with $`e`$ primitive and $`d>0`$ dividing $`g`$ by the determinant. The second column, if possible, lies in one progression of step $`e`$ and has $`O(M/\|e\|)`$ choices.

8. **Step 8 [uses 7].** Put $`I=|h|/g`$. There are $`O(1+T^2/I)`$ primitive lattice points in a disk of radius $`T`$. In rank one there are at most two. Otherwise triangulate the convex hull of these points with all points as vertices. It has area $`O(T^2)`$ and every triangle has area at least $`I/2`$. Sum the second-column count in dyadic shells $`1\le\|e\|\ll M`$. The result for each divisor $`d`$ is $`O(M+M^2/I)`$, giving (3) since $`I\ll M`$.

9. **Step 9 [uses 4,6–8].** On $`|h|\ge\delta M`$ the law of $`(vY,wY)`$ has density bounded by

```math
C_\delta\sum_{g\mid u_1,u_2}\tau(g) \tag{4}
```

on a fixed compact set. In fact, with $`B'`$ fixed there are $`O(M^{n-2})`$ completions to $`B`$ *at given initial points*. Choose the rows outside two pivots of $`A`$, with $`O(M)`$ choices each by Step 4, and solve for the pivot rows. Every weight is $`O(M^{-n})`$. The map $`(y,z)^\top\mapsto B'(y,z)^\top/(cD)`$ preserves product adelic Haar measure by the product formula. Its source law has bounded density. Thus pay $`O(M^{-2})`$ per possible $`B'`$ at each output. Sum (3) over $`h`$ grouped by $`g`$, with $`O(M/g)`$ choices, obtaining (4). The majorant is integrable because divisibility of both coordinates costs $`O(g^{-2})`$ and $`\sum_g\tau(g)/g^2<\infty`$.

10. **Step 10 [uses 5,6,9].** Consequently each continuous finite array test of (2) may be integrated jointly with any continuous function of all $`Y_i,t_i`$, and converges to the indicated integral against independent uniform inputs. Approximate the bounded measurable kernel average by bounded continuous functions in $`L^1`$ against (4) and the limiting pair marginal, which is also absolutely continuous. First take $`\delta`$ small, then the approximation error small at that $`\delta`$. This reasoning also permits bounded measurable factors depending on the output pair itself. The base weight can have discontinuities on null boundaries, by Step 5. Every weak subsequential limit therefore has (2), even given $`t`$.

11. **Step 11 [uses 4,10]. Isolating one line.** Assume the extra hypothesis. Let $`v`$ be outside the span of rows $`w_1,\ldots,w_s`$. Test a bounded continuous function of finitely many marks along $`v`$, centered by subtracting its $`m_{vY}`$ mean. Multiply by a bounded continuous test of marks along the $`w_i`$ and a bounded continuous weight of the base variables. We claim that the integral tends to zero. For this argument a single row can always be padded to $`n\ge2`$ or tested directly with the one-row version of the following square. To pass the measurable centering term to weak limits at $`n\ge2`$, adjoin a second independent row and use Step 10.

12. **Step 12 [uses 11].** Take an integral unimodular $`U`$ with first column annihilated by all $`w_i`$ but not by $`v`$, by extending a primitive integer vector. Substitute $`B=U B_0`$. All $`B_0`$ rows can be sampled as in Step 4, with $`R,L`$ enlarged by fixed integer factors since their real and last components transform linearly. Restore the original cuts and weights by a bounded multiplier depending on these enlarged base rows only. Indeed the ratio of the per-row normalizations tends to a constant, and all cut boundaries are null hyperplanes. The $`w_i`$ mark test is independent of the *choice* of first row of $`B_0`$ given the initial points, $`T`$ and other rows, by construction.

13. **Step 13 [uses 12].** Average first over this row, including the restored cuts and the base weight in that average. Cauchy–Schwarz against the other bounded factors reduces the squared integral to a constant times the integrated square modulus of this average. Expand by two independent copies of the first row. The two occurrences of $`vU`$ are now linearly independent rational rows on $`n+1`$ inputs, since each uses its own first coordinate with nonzero coefficient. By Step 10 on the enlarged product, their joint line law in the integral tends to the two-line law at the indicated inputs. The extra hypothesis makes the centered product average zero there, even with all restored weights. Thus Step 11 follows. Finite tests and countable generation give the independence claimed, simultaneously for all finite lists of rows.

14. **Step 14 [uses 10,13].** For $`n\ge2`$ take a weak limit at fixed box using compactness. It is exchangeable in the $`n`$ rows by sampling symmetry. Drop the last coordinates $`t_i`$. Change the input law to the required product probability conditioned separately to this box by its density, preserving all conditional assertions. Take $`R=n`$, $`D=n!`$ and send $`n\to\infty`$. Finite base marginals converge in total variation. By tightness and diagonal extraction obtain a joint law on countably many coordinates. All conditional identities tested on cylinders survive: approximate the bounded conditional functions in $`L^1`$ of the fixed limiting finite base law, using total variation for the approximations. The identities against arbitrary base events follow by cylinder approximation. This proves Step 2.
