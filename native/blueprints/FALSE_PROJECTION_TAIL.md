# [FALSE_PROJECTION_TAIL](../claims.jsonl) — simultaneous high conditional moments

AI-assisted proof for independent review.

**Step 1 [uses OBJ_PROJECTION_TAIL].** For $`x\ge0`$ of mean one on a finite uniform product let $`P_i`$ denote averaging in the $`i`$th coordinate. Even with rational values and $`P_iP_jx=1`$ for all $`i\ne j`$, there is no uniform $`1+o(1)`$ upper bound as $`A\to\infty`$ on

```math
\frac{\sum_i \mathbb E[(P_i x)^3\mathbf1_{P_i x\ge A}]}{\mathbb E x^3}.
```

We construct a sequence with lower limit at least $`1+\rho/2-O(\rho^2)`$ for any sufficiently small fixed $`\rho>0`$. All coordinates will have a common prime alphabet.

**Step 2 [two elementary obstructions].** Even at three fair bits the sum of $`\mathbb E(P_i x-1)_+^3`$ can exceed $`\mathbb E(x-1)_+^3`$. Take $`x=0`$ when all bits agree and $`4/3`$ otherwise. Each double projection equals one, and the two moments are $`1/18`$ and $`1/36`$. For a raw ratio exceeding one, choose $`3\le d<p`$ with $`p`$ prime. Map independent $`z_i\in\mathbb F_p`$, $`0\le i<d`$, to $`(s,t)=\sum_i(1,i)z_i`$. On the union of $`t=is+i^2`$ set $`x=A=p^2/(pd-\binom d2)`$ and elsewhere zero. Any pair of coordinates sweeps the plane. Each family of parallel lines contains exactly one complete line in the union, so the ratio at $`A`$ is $`pd/(pd-\binom d2)`$. This example alone permits $`1+O(1/A)`$.

**Step 3 [uses EX_QUADRIC_PROJECTION].** Let $`p`$ be an odd prime tending to infinity. Work in the three-dimensional space $`V`$ of traceless two by two matrices over $`\mathbb F_p`$. For each $`i\in I=\mathbb P^1(\mathbb F_p)`$ choose $`N_i`$ nonzero with kernel and image $`i`$. For $`i\ne j`$ let $`L_{ij}(X)`$ denote the first diagonal entry in a basis in directions $`i,j`$. Thus $`L_{ji}=-L_{ij}`$, and $`L_{ij}`$ annihilates exactly $`N_i,N_j`$ among these directions. Indeed for $`k\ne i`$, $`N_k i=k`$. Hence any three $`N_i`$ are independent, and forms indexed by distinct unordered pairs are nonproportional.

**Step 4 [3].** Each $`X`$ on $`T=\{X\in V:\det X=-1\}`$ is uniquely $`Y_{ab}`$ with eigenlines $`a,b`$ for eigenvalues $`1,-1`$ respectively. Conversely every ordered distinct pair works. Choose $`S\subset I`$ of size $`m\ge3`$ and let $`f`$ indicate points $`Y_{ab}`$ with $`a`$ or $`b`$ in $`S`$. Its support size is $`F=m(2p+1-m)`$. Write $`M_{ij}`$ for averaging over a fiber of $`L_{ij}`$. Put $`B=\binom m2`$ and

```math
g=f-F/p^3-\sum_{\{i,j\}\subset S}(M_{ij}f-F/p^3).
```

Then $`g`$ has mean zero and $`M_{ij}g=0`$ for each selected pair by Step 3. Substitution of $`X=\sum_{i\in S}z_iN_i`$ transports these statements to the uniform product, since $`N_i,N_j`$ span $`\ker L_{ij}`$.

**Step 5 [3–4].** For fixed $`X`$, write $`E_S=\#\{(i,j)\in S^2:i\ne j,L_{ij}(X)=1\}`$ and

```math
H_S=\sum_{\substack{i,j,a,b\in S\\\text{all distinct}}}
  \left(\mathbf1_{L_{ij}(X)=L_{ij}(Y_{ab})}-1/p\right).
```

On the fiber with diagonal entry 1 the points of $`T`$ have $`a=i`$ or $`b=j`$, since the off-diagonal entries have product zero. Thus when $`i,j\in S`$ this fiber has $`2p-1`$ hits, and likewise at $`-1`$. On any other fiber the off-diagonal product is fixed nonzero. There are $`p-1`$ points of $`T`$, each of $`a,b`$ separately sweeping $`I\setminus\{i,j\}`$ once. The hit count there is $`2(m-2)`$ minus the number with both $`a,b`$ selected. Consequently, with $`(m)_4=m(m-1)(m-2)(m-3)`$,

```math
p^2(f-g)=B(2B/p-4)+E_S(2p+3-2m)-\tfrac12\big(H_S+(m)_4/p\big)+F/p. \tag{1}
```

Taking all four indices in $`I`$ gives $`H_I=2(p-1)(p+1-E_I)`$ by counting the $`p-1`$ points on each ordinary fiber.

**Step 6 [5].** Choose the indicators $`s_i=\mathbf1_{i\in S}`$ independently with fixed probability $`0<\rho<1/4`$. We estimate (1) through centered expansions in $`\epsilon_i=s_i-\rho`$. All constants below are absolute except that the threshold for large $`p`$ may depend on $`\rho`$. Error bounds apply simultaneously to all $`X`$. We detail the variance estimates since uniformity at small sets of matrices matters for nonnegativity.

**Step 7 [6].** For any centered multilinear polynomial of degree at most four in these independent centered bits, its $`L^{40}`$ norm is at most an absolute constant times the Euclidean norm of its coefficients. For a linear sum expand the fortieth power. Every surviving index occurs at least twice, so each multiplicity pattern contributes at most a constant times the fortieth power of the coefficient norm, using $`|\epsilon_i|\le1`$ and $`\ell^r\le\ell^2`$ in norm for $`r\ge2`$. For a homogeneous part of degree $`d`$, randomly assign variables to $`d`$ groups and keep only monomials meeting all groups. Each survives with probability $`d!/d^d`$. It suffices by averaging to bound each grouped sum. Condition on all but one group, apply the linear bound and use the triangle inequality in $`L^{20}`$ to bound the norm of a sum of squared coefficients. Iteration gives the assertion. Thus if the coefficient norm is $`O(p^\alpha)`$ the polynomial is $`O(p^{\alpha+1/10})`$ simultaneously for $`O(p^3)`$ tests with probability tending to one, by Markov's inequality.

**Step 8 [5–7].** Write

```math
H_S=\rho^4 H_I+\sum_{1\le|D|\le4}\rho^{4-|D|} c_D\prod_{i\in D}\epsilon_i.
```

Here $`c_D`$ sums the signed summands of $`H_I`$ on ordered tuples containing $`D`$. If $`X=Y_{uv}`$, call the nonempty subsets of $`\{u,v\}`$ exceptional. Otherwise there are no exceptions. We prove

```math
|c_D|\ll p^2\ \text{on exceptions},\qquad
\sum_{\text{nonexceptional } D}|c_D|^2\ll p^3. \tag{2}
```

We may sum squares for each assignment of the prescribed vertices to positions separately, since there are only boundedly many assignments.

**Step 9 [8, one or two positions].** With $`(i,j)`$ fixed the signed sum is $`O(1)`$ except when $`L_{ij}(X)=\pm1`$, where it is $`O(p)`$. There are $`O(p)`$ such exceptional ordered pairs, and at most two partners for any nonspecial vertex, meaning a vertex not among $`u,v`$ when $`X\in T`$. Indeed $`L_{ij}(X)=\pm1`$ requires $`(X\mp I_2)i\subseteq j`$. The matrix is invertible or has rank one with eigenlines $`u,v`$. This proves the corresponding single-vertex bounds too. With $`i,a`$ fixed, vary $`j`$. Every ordinary fiber supplies exactly one $`b`$ by Step 5, so the signed sum is $`O(1)`$ unless $`i`$ is special, and $`O(p)`$ always. The same holds for other mixed pairs.

**Step 10 [8, reversed roles].** For fixed $`a,b`$ write $`Z=X-Y_{ab}`$. The equation is $`Z i\subseteq j`$. For invertible $`Z`$ this has $`p+O(1)`$ ordered solutions after exclusions, since $`Z`$ is nonscalar with at most two invariant lines. The signed sum is $`O(1)`$. For nonzero singular $`Z`$ there are $`O(p)`$ solutions by rank one. For $`Z=0`$ the $`O(p^2)`$ estimate suffices, since $`\{a,b\}`$ is exceptional. For fixed $`a`$, singularity occurs for at most one $`b`$ unless $`a`$ is the positive eigenline of $`X`$ at eigenvalue 1. Indeed in a basis starting with $`a`$ the second matrix is $`\left(\begin{smallmatrix}1&w\\0&-1\end{smallmatrix}\right)`$ as $`w`$ runs over the field. The determinant difference test $`\det(X-Y_{ab})=0`$ is linear in $`w`$, identically zero only in the indicated case. The same argument works with $`b`$ fixed. This proves the remaining bounds for one and two positions.

**Step 11 [8–10, three and four positions].** Fixing $`i,j`$ and one of $`a,b`$ gives $`O(1)`$ by Step 5. Fixing $`i,a,b`$ gives at most one $`j`$ unless $`Z i=0`$. There are only $`O(p)`$ triples of this latter kind, by Step 10 for nonzero singular $`Z`$ and by uniqueness of $`a,b`$ for zero $`Z`$. Each costs $`O(p)`$, and similarly when $`j,a,b`$ are fixed. For all four positions, just $`O(p^3)`$ tuples have indicator one. The $`1/p`$ term contributes $`O(p^2)`$ to the sum of squares. This completes (2).

**Step 12 [7–11].** Fix a realization satisfying all the following bounds, possible by Step 7. We have $`m=\rho p+O(p^{3/5})`$. For $`X\notin T,\ X\ne0`$, $`E_I=p+O(1)`$ since $`X-I_2`$ is invertible and nonscalar. Thus $`E_S=\rho^2 p+O(p^{3/5})`$, since the graph of that projective permutation has bounded degree. By (2) and Step 5, $`H_S=O(p^{8/5})`$ there. For $`X=0`$ we have $`E_S=0`$ and $`H_S=2\rho^4(p^2-1)+O(p^{8/5})`$. At $`X=Y_{uv}\in T`$ put $`r=s_u+s_v`$. Then

```math
E_S=r(m-1)-s_u s_v,\qquad H_S/p^2=O\big(\rho^3+\rho^2 s_u s_v+p^{-2/5}\big).
```

Indeed $`H_I=O(p^2)`$, each exceptional singleton carries coefficient factor $`\rho^3`$, and $`|\epsilon_u\epsilon_v|\le s_u s_v+2\rho`$.

**Step 13 [1,5,12].** In (1) the contribution

```math
p^{-2}\left(B(2B/p-4)-(m)_4/(2p)+F/p\right)
  =2\rho^3-2\rho^2+O(p^{-2/5})
```

uses $`(m)_2^2-(m)_4=4m^3+O(m^2)`$ with $`(m)_2=m(m-1)`$. Outside $`T\cup\{0\}`$ this cancels the main term of the $`E_S`$ contribution, giving $`g=O(p^{-2/5})`$. At zero, $`g=2\rho^2-2\rho^3+\rho^4+O(p^{-2/5})`$. On $`T`$, the three cases $`r=0,1,2`$ give respectively

```math
g=2\rho^2+O(\rho^3),\qquad
g=1-2\rho+O(\rho^2),\qquad
g=1-4\rho+O(\rho^2),
```

for $`p`$ sufficiently large depending on $`\rho`$. Thus $`x=1+Dg`$ with $`D=\lfloor p^{3/8}\rfloor`$ is nonnegative for small fixed $`\rho`$ and large $`p`$. Use the product substitution in Step 4 and $`A=D/2`$.

**Step 14 [13].** Uniformly over the $`m`$ selected indices $`i`$, each of the two lines on $`T`$ with eigenline $`i`$ is parallel to $`N_i`$. Exactly $`m-1`$ of its $`p`$ points have $`r=2`$ and the rest have $`r=1`$. Thus $`P_i x`$ there is $`D(1-2\rho+O(\rho^2))`$, exceeding $`A`$. Each such pair of lines has probability $`2/p^2`$ under the uniform substitution.
After division by $`D^3/p`$, the numerator of Step 1 is at least $`2\rho(1-2\rho)^3+O(\rho^3)`$ for sufficiently large $`p`$. The denominator on the same scale is

```math
(2\rho-\rho^2)(1-2\rho)^3+O(\rho^3).
```

Indeed $`F/p^2=2\rho-\rho^2+O(p^{-2/5})`$, and only $`m(m-1)`$ support points have $`r=2`$. The $`r=0`$ contribution is $`O(\rho^6)`$. The single point zero contributes $`O(p^{-2})`$ and the bounded values elsewhere contribute $`O(p/D^3)=o(1)`$ as $`p\to\infty`$. Division proves Step 1. This falsifies a purely probabilistic projection estimate. It does not establish that these products arise from runner hit events.

**Step 15 [finite checks].** The [oracle](../oracle.py) checks the three-bit example, the planar count and the three-dimensional projection algebra for $`p=3,5,7`$ and all selections of at least two directions. It verifies 315 selections, 92,143 point identities, 2,056 plane tests and 495 signed counts. Steps 7–14 give the asymptotic argument.
