# THM_COPRIME_PROFILE

[THM_COPRIME_PROFILE](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [OBJ_RESIDUE_PROFILE].** Fix $`n\ge2`$, $`\lambda=a/b\in(0,1/2]`$ reduced, and $`G\ge1`$. Consider distinct positive integer speeds $`V=(v_1,\dots,v_n)`$ with all pairwise gcds $`\le G`$. In particular $`G=1`$ is the pairwise coprime case. Then each comparison of $`L(V)`$ with $`\lambda`$ is determined by a finite computable list of homogeneous linear equalities and $`V\bmod Q`$, with

```math
Q=b\operatorname{lcm}(1,\dots,G).
```

The weak sublevel $`L\le\lambda`$ needs only the equalities, even for unbounded gcd. We give exact algorithms for existence, finite versus infinite realization, growth exponent in a height cutoff, the least clearance at each $`n,G`$, and membership in the set of genuine accumulation points. No smaller-size clearance conjecture is used.

**Step 2 [THM_PROFILE_HEIGHT, Steps 1–6].** For a rational linear subspace $`W\subset\mathbb R^n`$ let $`L(W)`$ be clearance on its image modulo one. This is computable by maximizing the common clearance on a bounded fundamental parallelepiped cut by the finitely many unit coordinate strips. Put

```math
B_j=(2^n b)^{2^j-1}.
```

List all positive-dimensional rational subspaces $`W`$ of codimension $`j`$ with $`A(W)\le B_j`$, using the sum of absolute maximal minors of a basis of the integral annihilator. This is finite by the Hermite bound in [Profile Height](THM_PROFILE_HEIGHT.md), including zero columns and the full ambient space. Then

```math
\{V:L(V)\le\lambda\}
  =\bigcup_{\substack{W\ {\mathrm{listed}}\\L(W)\le\lambda}}\{V:V\in W\}.
```

Indeed start at the full space. While $`L(W)>\lambda\ge L(V)`$ for $`V\in W`$, the gap is at least $`1/(2bA(W))`$ by the denominator bound. Relative flatness applied to the line of $`V`$ gives a codimension-one cut $`W'\subset W`$ containing that line with $`A(W')\le2^n b A(W)^2`$. This terminates by dimension. The converse is monotonicity.

**Step 3 [2].** If $`L(V)=\lambda<1/2`$, every maximizing time has two different active labels $`i,j`$. Otherwise locally the minimum would have a single nonzero slope. If $`\lambda=1/2`$, all labels are active. Thus at any maximizing time $`t`$, both $`bv_i t,bv_j t`$ are integral, so $`Qt`$ is integral. In fact $`\operatorname{den}t=b`$ at $`G=1`$, since already one active label forces $`b\mid\operatorname{den}t`$. On the weak sublevel, equality is exactly the finite test

```math
\exists m\in\{0,\dots,Q-1\}\quad \min_i\|m v_i/Q\|\ge\lambda.
```

**Step 4 [2–3].** For a desired comparison take all truth assignments of the finitely many homogeneous tests and residues modulo $`Q`$ giving that comparison. Signed vectors with nonzero distinct absolute values suffice, since clearance and gcd bounds ignore signs. Retain linear disequalities including exclusion of zero labels and coincidences up to sign. Each system of equalities and congruences gives an affine lattice, effectively by integer elimination. Use independent integer parameters $`x\in\mathbb Z^s`$ and write the vector as $`F(x)`$ with integral affine coordinate forms. Discard empty systems or identically violated disequalities. Branch on the exact pair gcds $`g_{ij}\in[1,G]`$.

**Step 5 [4].** Constant pairs are checked directly. If two nonconstant affine forms are proportional as polynomials over $`\mathbb Q`$, write them as $`c f,d f`$ with $`f`$ primitive integral affine. Necessarily $`|f|=g_{ij}/\gcd(c,d)`$, a positive integer. Impose both sign alternatives separately, decreasing dimension, then repeat Step 4 in the resulting lattice. At dimension zero check the candidate directly.

**Step 6 [5].** For a remaining branch of dimension $`s>0`$ require

```math
\min\{\nu_p(F_i(x)),\nu_p(F_j(x))\}=\nu_p(g_{ij})
```

at every pair, taking $`\nu_p(0)=+\infty`$. Test simultaneous solvability modulo $`p^{1+\max_{ij}\nu_p(g_{ij})}`$ for the following finite set of primes.

* Include $`p\le n^2`$, all primes dividing the prescribed gcds, and all prime divisors of nonzero constant forms.
* For each pair with independent gradients include the prime divisors of one nonzero two-column determinant of these gradients.
* For proportional nonzero gradients, a fixed integral combination of the two forms is a nonzero constant by Step 5. Include its prime divisors.

Outside this set, only pairs with independent gradients can vanish together modulo $`p`$, each on a fraction $`1/p^2`$. Hence all local conditions there are soluble.

**Step 7 [6].** For soluble branches the local densities have positive product. This is the density of admissible parameter vectors in $`[-R,R]^s`$. Indeed for any finite prime cutoff this follows by the Chinese remainder theorem. Outside finitely many excluded hyperplanes every bad prime above that cutoff is $`O_F(R)`$, by nonvanishing and the size of the labels. For any relevant pair fix all but the two parameters at its chosen determinant. The remaining two have prescribed residues, hence $`O_F((R/p)^2)`$ choices. The upper density of loss from primes $`p>P`$ is therefore $`O_F(\sum_{p>P}p^{-2})`$. Hyperplanes cost density zero. This proves existence as well as the possibility to avoid any further finite list of proper affine hyperplanes in parameter space.

**Step 8 [4–7].** These tests decide all three comparisons, including whether any strict counterexample exists at $`\lambda=1/(n+1)`$ with these $`n,G`$. In a nonempty class the count through height $`R`$ is $`\Theta(R^s)`$ for the largest surviving dimension $`s`$. Indeed the parameterization has full column rank, so boxes compare up to constant factors. Signs and permutations have bounded multiplicity. All realizations can be listed in the finite case $`s=0`$.

**Step 9 [7–8].** In a soluble positive-dimensional branch let $`W_*`$ be the real linear span of its affine lattice, computed from the constant and linear columns of $`F`$. The supremum of $`L`$ on the branch is $`L(W_*)`$. To see this, choose a sequence of admissible vectors avoiding successively every rational hyperplane proper in $`W_*`$, using Step 7. Their orbit measures converge to Haar on the image of $`W_*`$ since every integer character nonconstant there eventually integrates to zero. Every relative neighborhood of a maximizing point is then visited. The reverse bound holds by inclusion. The same supremum formula is immediate for a zero-dimensional branch.

**Step 10 [8–9].** A rational $`\lambda`$ is a genuine accumulation point precisely when some surviving strict-below branch has $`L(W_*)=\lambda`$. Its supremum is then approached by infinitely many distinct values. Otherwise the maximum of the strict-branch suprema supplies an explicit gap below $`\lambda`$, or that class is empty. Isolation from above follows already from Step 2: a line with $`L(V)>\lambda`$ cannot keep being cut when its clearance lies within $`1/(4b B_{n-1})`$ above $`\lambda`$. More explicitly, at each step with $`A(W)\le B_j`$, one has $`L(W)>\lambda`$, and the gap to the line exceeds $`1/(4bA(W))`$. The cut bound in [Profile Height](THM_PROFILE_HEIGHT.md) uses $`2^d-1`$ for dimension difference $`d\le n-1`$, still giving $`A(W')\le2^n b A(W)^2`$, impossible at the last line.

**Step 11 [8].** All limit values are rational and the minimum is attained. For any convergent sequence of clearances pass to a subsequence along which every integral linear relation eventually holds or eventually fails. The eventual relations have a finite basis, so late vectors lie in the corresponding rational subspace. As in Step 9 their orbit measures converge to Haar there. Thus the limit is the rational clearance on that subspace, bounding the late values from above. Applied to an infimizing sequence, this proves attainment. Enumerating rational thresholds until equality is soluble and strict-below empty computes the minimum. These are finiteness algorithms without a practical complexity assertion.

**Step 12 [example].** The list $`(1,3,4,7)`$ has clearance $`1/5`$. After appending any speed $`z>1`$ prime to $`84`$, equality holds exactly when $`5\nmid z`$, by testing denominator five. Both cases have positive density. The strict branch approaches $`1/5`$ by Step 9 on the span of $`(1,3,4,7,0),(0,0,0,0,1)`$. The [oracle](../oracle.py) checks the residue test, peak denominators and two local systems.

**Step 13 [barrier].** The strict comparison has no such description on all primitive lists, even with one even label and even allowing arbitrary finitely many affine inequalities, equalities and congruences. Fix $`\lambda=1/3`$ and any finite tests of that kind. Take $`D`$ a common modulus and $`d=1+6D`$. For arbitrarily large $`x\equiv1\bmod3`$ put $`y=x^2+3`$, $`z=3(dxy(x+y)+1)`$. Compare

```math
(x,y,x+y,z),\qquad (dx,dy,d(x+y),z).
```

The first is pairwise coprime since $`\gcd(x,y)=1`$ and $`3\nmid xy(x+y)`$. Both are primitive, increasing and have one even label. Every congruence agrees. Every fixed affine test has eventually the same sign on the two: first compare its coefficient at $`z`$, then those at $`y`$ and $`x`$ after combining the third coordinate, then the constant.

**Step 14 [13].**  The triple $`(x,y,x+y)`$ has maximum $`1/3`$, requiring the first two phases both $`1/3`$ or both $`2/3`$. Indeed three points $`0,xt,(x+y)t`$ must be equally spaced to reach that minimum pairwise distance. These contacts occur only at $`t=1/3,2/3`$ by coprimality, where $`z`$ vanishes. Thus the first list has $`L<1/3`$. In the second list the $`d`$ lifts of $`dt=1/3`$ place $`zt`$ on a translated full $`d`$-grid by $`\gcd(d,z)=1`$. One lift clears $`1/3`$, so $`L=1/3`$. This shows precisely why using only primitive normalization in Step 3 fails.
