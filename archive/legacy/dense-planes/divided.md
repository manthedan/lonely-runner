# A progression with divisors at unrestricted height

[Main results and proof index](README.md)

## 1. Statement

Use the hypotheses of [Theorem 1](README.md#1-statement), allowing arbitrary positive integer speeds, without a height bound. Continue to require the coefficient bound in (1).

**Theorem 3.** On a family of $`N^{3-o(1)}`$ of the original triples there are positive integers $`a,b,I,J`$, a parameter $`0\le\lambda\le1`$ and, for each label $`v`$ in use in each mode, integers $`i_v,j_v,L_v`$ such that

```math
\begin{aligned}
  & |i_v|\le I,\quad |j_v|\le J,\quad
    L_v=N^{\lambda+o(1)},\qquad L_v v=a i_v+b j_v,\\
  & IJ=N^{1-\lambda+o(1)},\qquad
    L_x\mid A,\quad L_y\mid B,\quad L_z\mid C.
\end{aligned}
```

The map $`(i,j)\mapsto ai+bj`$ is injective for $`|i|\le N^{1-\lambda+\epsilon/2}I`$, $`|j|\le N^{1-\lambda+\epsilon/2}J`$. All three coefficient magnitudes are $`N^{1+o(1)}`$. The parameter may depend on $`N`$, or one can pass to further subsequences throughout with fixed limiting parameter.

If within **each** list every two distinct labels $`v,w`$ satisfy

```math
\frac{\max(v,w)}{\gcd(v,w)}> \max_{\text{edges}} h,
```

then we may take $`\lambda=0`$ and all $`L_v=1`$. In this case we recover the progression and additive energy conclusions of Theorem 1 at arbitrary heights.

## 2. The integral lift

Use the two rational coordinates of [the reduction](unbounded.md#2-normalizing-rational-speeds). The first coordinate is $`R=X/m_X`$ at a first-mode label $`x`$. The second one $`S`$ is a rational of polynomial height too. By the selection in [the lattice argument](lattice.md#1-integral-points) multiply all the second coordinates by a common positive integer of polynomial size to make their denominators pairwise coprime on edges. As before, each such denominator divides the corresponding coefficient of the original relation. Write $`L_x`$ for the lcm of the two denominators at $`x`$, and likewise in both other modes. We have $`L_x\mid A`$ and

```math
u_x=L_x(R,S)\in\mathbb Z^2.
```

The gcd of the two coordinates of $`u_x`$ divides $`X`$. Indeed at a prime where $`L_x`$ has larger valuation than $`m_X`$, the second coordinate of $`u_x`$ is a unit. At every other prime the claim follows from the first coordinate.

Thus across a pair on an edge the gcd of all four entries is one, since $`X,Y,Z`$ are pairwise coprime. The rational directions are distinct at each such pair. The [cyclic quotient proof](lattice.md#2-the-lattice-generated-by-an-edge) applies, counting original labels throughout. It requires polynomial bounds only on the coordinates of $`u_x,u_y,u_z`$. Fix the resulting lattice on a family of full exponent. In its basis write $`v_x,v_y,v_z`$ for these points. The primitive signed minors are exactly

```math
\big(\det(v_y,v_z),\det(v_z,v_x),\det(v_x,v_y)\big)
  =\pm(A/L_x,B/L_y,C/L_z). \tag{10}
```

For this identity the coefficients divided by the respective $`L`$ form a primitive integral vector because $`(A,B,C)`$ was primitive.

## 3. Matching the three denominator exponents

Take dyadic ranges with $`[L_x]=\lambda_1`$, $`[L_y]=\lambda_2`$, $`[L_z]=\lambda_3`$ and write $`\lambda=\max\lambda_i`$. Within the first mode the multiplicity of one vector is at most $`N^{\lambda_1+o(1)}`$. In fact the first ordinary coordinate of $`u_x`$ is the positive polynomially bounded integer $`L_x X/m_X`$, so $`X`$ has only subpower many choices by the divisor bound and $`m_X\le L_x`$. The first coordinate $`R`$ distinguishes the labels of the mode. The same reasoning works in the other two modes.

For the pair of modes 1 and 2 the [strip bound](box.md#1-the-lower-bound-on-minors) gives at most

```math
N^{1+\max(\lambda_1,\lambda_2)+o(1)} T
```

pairs of labels with nonzero determinant of magnitude at most $`T`$. Indeed first choose the label of the longer vector, and use the multiplicity bound only on the shorter one. Applying this to all pairs yields, on a family of full exponent,

```math
N^{1-\max(\lambda_1,\lambda_2)-o(1)}
  \le|\det(v_x,v_y)|\le N^{1-\lambda_3+o(1)}
```

and the two permutations, with the upper bound from (10). If the lower exponent is zero use integrality. In particular the largest $`\lambda_i`$ occurs at least twice. Take $`\lambda_1=\lambda_2=\lambda`$.

Fix two labels $`x,y`$ with $`N^{1-o(1)}`$ common completions $`z`$. Their determinant has magnitude at least $`N^{1-\lambda-o(1)}`$. Every point $`v_z`$ in these completions satisfies

```math
|\det(v_x,v_z)|,|\det(v_y,v_z)|\le T=N^{1-\lambda+o(1)}.
```

The resulting parallelogram has area $`4T^2/|\det(v_x,v_y)|\le N^{1-\lambda+o(1)}`$. It contains at most $`N^{1-\lambda+o(1)}`$ distinct points in use. Indeed add the origin and if the points span the plane, triangulate their hull using every point. Each triangle has area at least $`1/2`$ and there are at least the number of points minus two triangles. Otherwise the points are integer multiples of one primitive vector, and their determinants against $`v_x`$ are distinct nonzero integers of magnitude at most $`T`$.

Comparing with the multiplicity bound forces $`\lambda_3\ge\lambda`$. This proves equality. In particular all three determinants have magnitude $`N^{1-\lambda+o(1)}`$, proving the assertion on coefficients by (10).

## 4. The progression

Now use [the common parallelogram](box.md#2-a-common-parallelogram) on the lattice points $`v_x,v_y,v_z`$ with all three determinants of magnitude $`N^{1-\lambda+o(1)}`$. The complete box extraction and Cramer's rule give a single parallelogram of area at most $`N^{1-\lambda+o(1)}`$ containing the points used on a family of full exponent. By construction the common linear form in these coordinates sends the vectors to $`L_x x,L_y y,L_z z`$, so it is integral on the lattice they generate. The [basis proof](box.md#3-a-box-in-a-basis) gives positive side bounds with $`IJ\le N^{1-\lambda+o(1)}`$ and integral steps. The opposite size bound follows from the multiplicities in §3.

If there is a collision on expansion by $`R_*=N^{1-\lambda+\epsilon/2}`$, then with $`g`$ the gcd of the two steps the same kernel calculation bounds every projected value divided by $`g`$ by $`4R_* IJ`$. Thus on any edge

```math
D\le 4R_* IJ \max(L_y L_z,L_z L_x,L_x L_y)
  \le N^{2+\epsilon/2+o(1)}.
```

Indeed multiply the three values $`x/g,y/g,z/g`$ by $`L_x L_y L_z`$ to get an integral vector on the original ray. This contradicts the reduced height assumption, proving the injectivity and allowing positive steps.

Under the extra hypothesis of §1 a repeated vector in a mode is impossible. It would give two different labels with $`L_v v=L_w w`$ and hence reduced pair height at most $`\max(L_v,L_w)\le\max_{\text{edges}}h`$. Thus $`IJ\ge N^{1-o(1)}`$ and $`\lambda=0`$. Fix all three denominators on a full-exponent restriction. Multiply each vector by the product of the other two denominators and divide the linear form by the product of all three. This is a subpower enlargement of the parallelogram. Apply the same basis argument on the lattice generated by these new vectors. The form is now integral there with actual label values, giving the result with divisors one.

## 5. Why the divisors can be necessary

For each fixed $`0<\lambda\le1`$ there are lists of at most $`N`$ distinct positive integers with $`\gg N^3`$ triples as in the theorem but with additive energy at most $`N^{3-\lambda+o(1)}`$. In particular the conclusion of Theorem 1 with actual speeds fails in general at unrestricted height.

Take $`I\ge3`$, $`J\ge1`$ with $`I\asymp N^{1-\lambda}`$, $`J\asymp N^\lambda`$, $`IJ\le N`$, and put

```math
Q=\operatorname{lcm}(1,\ldots,J),\qquad M=N^{10+\lceil\epsilon\rceil},\qquad
V=\{Q(M+i)/j:1\le i\le I,\ 1\le j\le J\}.
```

The labels are distinct by the size of $`M`$. Use three copies of $`V`$ and the triples with distinct $`i`$ coordinates. For two different $`i,i'`$ the gcd of $`(M+i)j'`$ and $`(M+i')j`$ is at most $`I J^2`$. Their reduced pair height is therefore larger than $`N^{2+\epsilon}`$, as is $`D`$. The three coefficients

```math
j_1(i_2-i_3),\quad j_2(i_3-i_1),\quad j_3(i_1-i_2)
```

give a nonzero relation with all magnitudes at most $`N`$. Divide by their gcd.

Every additive quadruple must satisfy

```math
1/j_1+1/j_2=1/j_3+1/j_4.
```

Otherwise clearing the four denominators gives a nonzero multiple of $`M`$ canceled by an integer of size at most $`4I J^3`$. For fixed $`j_1,j_2`$ write the left side as $`A/B`$ in lowest terms. Then

```math
(Aj_3-B)(Aj_4-B)=B^2,
```

so there are only subpower many choices of $`j_3,j_4`$. Finally the first three indices $`i`$ determine the fourth. The energy is at most $`J^2 I^3 N^{o(1)}=N^{3-\lambda+o(1)}`$.

This construction concerns the arithmetic family of triples. It makes no claim about almost coverage.
