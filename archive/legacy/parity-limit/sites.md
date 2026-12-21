# Lattice points of one parity

[Main results and proof index](README.md)

Let $`\Gamma`$ be a lattice in a real vector space of dimension at most three, and let $`\chi:\Gamma\to\mathbb Z/2`$ be a homomorphism. Call a lattice point odd if $`\chi`$ takes it to one. By a zonoid we mean a Hausdorff limit of finite Minkowski sums of closed line segments, allowing translations. Use relative interior in the affine hull.

**Theorem 1.** Suppose $`Z`$ is a zonoid and all the lattice points in $`\operatorname{relint} Z`$ are odd. They satisfy one equation $`w(x)=1`$ with $`w`$ linear, rational on $`\Gamma`$. Equivalently, their affine hull misses the origin. The same statement holds for a closed zonoid all of whose lattice points are odd.

The four-point step below uses no lattice. It is useful that the center of the body need not be a lattice point.

## 1. Four points in a zonoid

Put $`J=\mathbf 1\mathbf 1^{\mathsf T}`$ in size four and $`H=J/2-I_4`$.

**Lemma 2.** If $`x_1,\ldots,x_4\in Z`$ in dimension at most three, then at least one of

```math
y_i=\tfrac12(x_1+x_2+x_3+x_4)-x_i
```

also belongs to $`Z`$. If the four points are in the relative interior, at least one $`y_i`$ belongs to the relative interior.

**Proof.** For any $`a\in\mathbb R^4`$,

```math
\|Ha\|_1
  =\max\left(2\|a\|_\infty,\
  \max_{\epsilon\in\{\pm1\}^4,\ \prod\epsilon_i=1}\epsilon\cdot a\right).
```

Indeed $`H`$ permutes the sign vectors with an even number of minus signs, and maps the others to the signed doubled coordinate vectors. Thus if $`\sum_i\sigma_i a_i=0`$ for some signs $`\sigma_i`$, then $`\|Ha\|_1\le\|a\|_1`$ by the triangle inequality at a largest coordinate.

For four covectors $`f_i`$ obeying $`\sum_i\sigma_i f_i=0`$ with these signs, write $`h_Z(f)=\max_{z\in Z}f(z)`$. Then

```math
\sum_i h_Z((Hf)_i)\le \sum_i h_Z(f_i). \tag{1}
```

For a symmetric segment $`[-v,v]`$ this is the scalar inequality with $`a_i=f_i(v)`$. Translation leaves (1) invariant since each column of $`H`$ sums to one. Additivity of support functions and continuity under limits give (1).

If all $`y_i`$ are outside $`Z`$, take separating covectors $`g_i`$ with $`g_i(y_i)>h_Z(g_i)`$. Choose any nontrivial dependence $`\sum_i b_i g_i=0`$, possible by the dimension bound. Apply (1) with $`f_i=|b_i|g_i`$ and signs of the $`b_i`$, using arbitrary signs at zeros. This gives

```math
\sum_i h_Z(f_i)<\sum_i f_i(y_i)
  =\sum_i (Hf)_i(x_i)\le\sum_i h_Z((Hf)_i)
  \le\sum_i h_Z(f_i),
```

a contradiction. For interior points first shrink $`Z`$ slightly toward any relative interior point, keeping the four points in the smaller zonoid. The smaller body lies in the relative interior. $`\square`$

## 2. Reduction modulo two

Let $`S`$ be the indicated set of lattice points. Write $`V`$ for its real linear span, $`t=\dim V`$, and $`\Lambda=\Gamma\cap V`$. If $`S`$ is empty there is nothing to show. Otherwise $`\Lambda`$ has rank $`t`$ and $`\chi`$ restricts nontrivially. Suppose zero belongs to the affine hull of $`S`$. Then the lattice

```math
D=\langle x-x':x,x'\in S\rangle_{\mathbb Z}
```

has full rank $`t`$ in $`V`$. Fix $`x_0\in S`$ and choose $`x_1,\ldots,x_t`$ in $`S`$ so that $`x_i-x_0`$ give a basis of $`D/2D`$ over $`\mathbb F_2`$.

These $`t+1`$ sites are distinct modulo $`2\Lambda`$. Otherwise their midpoint for a coinciding pair is in $`\Lambda`$ and belongs to $`S`$ by convexity, so their difference belongs to $`2D`$. The odd coset in $`\Lambda/2\Lambda`$ has only $`2^{t-1}`$ elements. This excludes $`t=1,2`$.

When $`t=3`$, the four sites exhaust one affine plane in $`\Lambda/2\Lambda`$. Their sum is therefore in $`2\Lambda`$. By Lemma 2 some

```math
y=\tfrac12(x_0+x_1+x_2+x_3)-x_j
```

is in the body with the required interior convention. It is in $`\Lambda`$, so it belongs to $`S`$. But then

```math
(x_1-x_0)+(x_2-x_0)+(x_3-x_0)=2(y-x_0)+2(x_j-x_0)\in 2D,
```

contrary to independence. This proves the assertion on the affine hull. The equation for $`w`$ has integer coefficients in lattice coordinates, so it admits a rational solution. $`\square`$

## 3. The origin as an allowed exception

**Theorem 3.** Suppose a finite list of lattice vectors $`v_i`$ lies in a common open linear half-space. Give them capacities $`\lambda_i>0`$. If every nonzero lattice point in the half-open sum

```math
B=\sum_i [0,\lambda_i)v_i
```

is odd, then all those nonzero points satisfy one equation $`w(x)=1`$, rational on $`\Gamma`$.

**Proof.** Apply Section 2 to the set $`S`$ of nonzero lattice points of $`B`$. The midpoint argument is unchanged since no two such points have midpoint zero. In the four-point step, first shrink the capacities slightly to keep the four points in a closed zonotope $`Z'\subset B`$. They are distinct. If some $`y_i`$ in $`Z'`$ is nonzero the same proof works. Otherwise exactly one $`y_i`$ belongs to $`Z'`$ and it equals zero. Take a nonzero supporting covector there, for example the negative of the given positive functional. Separate all other $`y_j`$ strictly. In the dependence in Lemma 2 some strictly separating covector has nonzero coefficient, so the same strict contradiction holds. $`\square`$

**Corollary 4.** In dimension $`1\le r\le3`$, let finitely many $`v_i`$ with positive real capacities $`\lambda_i`$ generate a rank-$`r`$ lattice $`\Gamma`$ and $`\chi`$ be as above. If $`\sum_i\lambda_i>r+1`$ then some nonempty selection

```math
\sum_i t_i v_i\in\ker\chi,\qquad 0\le t_i<\lambda_i
```

exists, with real coefficients. Nonempty means some count is positive and the sum may be zero. In particular, the bound is sharp. For a basis take capacity two on the only odd basis element and capacity one on every other element.

**Proof.** If there is a nontrivial nonnegative dependence, rescale it to obtain zero. Otherwise zero is outside the convex hull of the vectors, so a strictly positive functional exists. Assume no such selection exists. By Theorem 3 write $`w=\ell/b`$ with $`\ell`$ integral on $`\Gamma`$ and $`b`$ a positive integer, so all nonzero lattice points of $`B`$ satisfy $`\ell(x)=b`$.

Take an arbitrarily large prime $`p`$ not dividing $`b`$. In $`\Gamma/p\Gamma`$ form a list from $`\lceil p\lambda_i\rceil-1`$ copies of $`v_i`$ for each $`i`$. Use one Boolean variable for each copy, and let $`u`$ be the sum of a subset in the original lattice. If the subset is nonempty and $`u\in p\Gamma`$, then $`u/p`$ is a nonzero point of $`B`$, hence $`\ell(u)=bp`$. Consequently in coordinates relative to a lattice basis the polynomial function over $`\mathbb F_p`$

```math
\prod_{j=1}^r(1-u_j^{p-1})\left(1-b^{-1}\binom{\ell(u)}p\right)
```

is supported at the empty selection with value one there. Indeed $`\binom{bp}p\equiv b\bmod p`$. For the generalized binomial, extract the coefficient of $`z^p`$ in

```math
\prod_{\text{copies }s}\left(1+X_s\left((1+z)^{\ell(v_s)}-1\right)\right).
```

This works for negative exponents in the formal series ring too. Every variable in a term costs at least one power of $`z`$, so the Boolean degree is at most $`p`$. Hence the entire degree is at most $`r(p-1)+p`$, less than the number of variables for large $`p`$. This contradicts the alternating sum over the Boolean cube. $`\square`$

The proof of Corollary 4 uses an auxiliary prime only to certify the real capacity inequality. It gives a lattice point in the global lattice. It does not assert that this lattice point belongs to the integer span of the columns with $`t_i>0`$.

## 4. One boundary point among three interior points

Let $`\Gamma`$ have full rank $`r`$ in the ambient space of dimension $`1\le r\le3`$. Suppose the relative interior lattice points are odd and their affine hull has dimension $`r-1`$. Then **every odd lattice point in the closed body belongs to the same affine hull**.

If the body has dimension below $`r`$, it already lies in the indicated affine hull. In the full-dimensional case use $`r`$ interior points affinely independent modulo two in their difference lattice as in Section 2. They have distinct classes modulo $`2\Gamma`$. An odd point $`b`$ congruent to any interior point lies in the same affine hull since the midpoint is an interior lattice point. This resolves $`r=1,2`$. For $`r=3`$ an unaccounted point would complete the four odd classes. Write $`x_4=b`$ with $`x_1,x_2,x_3`$ interior, so all $`y_i`$ are lattice points. We claim some $`y_i`$ belongs to the interior.

Suppose otherwise. For each $`y_i`$ choose a nonzero weakly separating covector. Use (1) as in Lemma 2. Equality is forced throughout, so $`(Hf)_i=0`$ at each of the first three positions by interiority. Thus $`Hf=(0,0,0,g)`$ for some nonzero $`g`$ and $`f=(g/2,g/2,g/2,-g/2)`$ since $`H^2=I`$. Equality would make $`g(y_1-y_4)`$ the full width of $`Z`$ in this direction. Yet $`y_1-y_4=x_4-x_1`$ and $`x_1`$ is interior. This proves the claim. Applying $`w`$ to that interior point $`y_i`$ gives $`w(b)=1`$, as required. Here one may work in the linear span of the body when it is full-dimensional there. If the whole body already lies in the stated affine hull there is nothing to prove.
