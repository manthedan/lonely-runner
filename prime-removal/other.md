# A primitive vector away from the aligned direction

[Overview](README.md) · [Probability weights](vectors.md)

An ordered complement pair with positive gap has at most one aligned direction across the lattice factors. Call the pair **selected** if it has such a direction and its primitive vector with positive physical coordinate equals the chosen $`w_i`$ there. The choice refers to the vector in (2) of [the probability weights](vectors.md#2-the-probability-weights). This chapter bounds all the other pairs.

## 1. A conditional count

In a single rank $`r`$ prescribe one primitive vector $`v\ne0`$ and its full marking $`z`$. Use the [prescribed-vector Haar law](../prime-joinings/level.md#2-a-marked-vector). Let $`A=A_i(\beta)`$ and $`n`$ be as in [the weights](vectors.md#2-the-probability-weights). Let $`N`$ be the expected number of primitive $`w\in A`$ outside $`\mathbb R v`$ whose first finite coordinate is in $`nK`$. Write $`M=|A|d_r(n)/\zeta(r)`$.

We claim

```math
\begin{array}{ll}
  N=M & (r\ge3),\\
  N/M\le 2\zeta(2)\displaystyle\prod_{\ell\mid n}
  (1+1/\ell) & (r=2),
\end{array} \tag{7}
```

with products over primes. For $`r=2`$ and fixed $`v`$, the count is zero for all sufficiently small $`\epsilon`$ when $`\beta\le\epsilon`$, uniformly in $`n`$.

Use [the perpendicular lattice and shift](../prime-joinings/palm.md). Choose an oriented basis of the projected lattice $`L`$ of covolume $`1/\|v\|_2`$ in $`v^\perp`$, using $`v`$ first for orientation. Lift the basis vectors $`y_j`$ to $`y_j+\sigma_j v`$, with independent uniform $`\sigma_j\in[0,1)`$. The matrix $`Z`$ of finite markings in the resulting basis with first vector $`v`$ is uniform in $`SL_r(K)`$ with first row $`z`$, independently of the lifts and projected lattice. Write $`\lambda(w)`$ for the first finite coordinate of $`w`$.
## 2. Three or more dimensions

A vector off the line has projected coordinates $`m b`$, with $`m\ge1`$ an integer and $`b`$ a primitive integral row of length $`r-1`$. Let $`y`$ be the projected lattice vector with coordinates $`b`$. The lifts of $`m y`$ have coordinates $`(k,m b)`$ in the full basis and real position

```math
m y+(k+m b\cdot\sigma)v,\qquad k\in\mathbb Z.
```

For each $`k`$ the probability over $`Z`$ that $`(k,m b)Z`$ is primitive with first coordinate in $`nK`$ depends only on $`m,k\bmod m`$ in the sense that $`m`$ is fixed and $`k`$ is taken modulo $`m`$. Indeed $`b`$ can be carried to the first coordinate row in the last block by a determinant-one integral matrix since $`r-1\ge2`$. Adding multiples of the first row of $`Z`$ to that row then absorbs any multiple of $`m`$ in $`k`$. The same argument works for primitive $`b\in K^{r-1}`$ and any $`k\in K`$, since a primitive row can be completed at every prime and the choices combined.

Let $`a_m`$ be this probability averaged over $`k\bmod m`$. Since $`m b\cdot\sigma`$ is uniform modulo $`m`$ by the uniform shifts, summing over the lifts gives conditional mean

```math
a_m\int_{\mathbb R}1_A(m y+t v)\,dt.
```

Indeed the lifts for each residue of $`k`$ form a translate of $`m\mathbb Z`$ and their average contributes $`1/m`$ times the integral. Apply the primitive Siegel formula to $`y`$ in the projected lattice. Using the volume element $`\|v\|_2\,dy\,dt`$ gives

```math
\frac{N}{|A|}=
  \sum_{m\ge1}\frac{a_m}{m^{r-1}\zeta(r-1)}.
```

The weights in the last sum are the distribution of the common divisor $`m`$ of a Haar row in $`K^{r-1}`$, taking the minimum valuation at each prime. This product is finite almost surely by summability of $`\ell^{1-r}`$. Adjoin an independent Haar first coordinate $`k\in K`$ to that row. Conditional on $`m`$ the resulting row has the form $`(k,m b)`$ with $`b`$ primitive. Thus the sum is exactly the probability that a Haar row of $`K^r`$ multiplied by $`Z`$ is primitive and has first coordinate in $`nK`$. This equals $`d_r(n)/\zeta(r)`$ by invertibility. This proves (7) for $`r\ge3`$.

## 3. The plane

For $`r=2`$, ignore the primitivity test on $`w`$. The single generator $`y`$ of $`L`$ has length $`1/\|v\|_2`$. Write $`d`$ for the positive divisor of $`n`$ generated modulo $`n`$ by the first entry $`z_1`$ of $`z`$, so $`\gcd(z_1,n)=d`$. A uniform completion has second row obtained from a fixed second row by adding a Haar multiple of $`z`$. For coordinates $`(k,m)`$, $`m\ne0`$, the finite test thus requires $`d\mid m`$ since the fixed second row has first entry a unit at every prime of $`d`$.

For fixed $`m`$, averaging over $`k`$ modulo $`|m|`$ gives the same probability as averaging over $`k\in K`$, by the row addition just used. The latter probability is $`d/n`$ if $`d\mid m`$, and zero otherwise, since $`k z_1\bmod n`$ is uniform on the multiples of $`d`$. Averaging the lifts over the shift as in §2, we conclude

```math
N\le\frac d n
\sum_{m\in d\mathbb Z\setminus\{0\}}
\int_{\mathbb R}1_A(m y+t v)\,dt.
```

Enlarge $`A`$ to its centered double $`(-\beta,\beta)\times(-\epsilon,\epsilon)`$. Its chord lengths parallel to $`v`$ are even and nonincreasing with distance from the center, by convexity and symmetry. Comparing the sum to the integral on both half-lines using spacing $`d/\|v\|_2`$ gives $`N\le2|A|/n`$, as required. Moreover the projection misses every nonzero point of $`L`$ as soon as $`\sqrt2\epsilon<1/\|v\|_2`$.

## 4. Pair domination

For fixed preliminary data and any fixed finite list of positive integers $`D`$, take $`n=pD`$ for arbitrary primes $`p`$ outside their support. Under the laws $`P_{\beta,n}`$ the expected number of **other** pairs per unit root time, tested by any measurable function with values in $`[0,1]`$ of both speeds, both finite marks and their positive gap $`s\le T`$, is at most its integral against the original product pair law plus

```math
o_{\epsilon\downarrow0}(1), \tag{8}
```

uniformly over the tests, $`0<\beta\le\epsilon`$ and those choices of $`D,p`$. Here $`T<\infty`$ is fixed.

First use just speeds and displacement. Given those and the possible aligned row in [the pair law](vectors.md#1-working-at-fixed-class-intensities), the expected number of tuples of vectors divided by $`M(\beta,n)`$ for other pairs is exactly one in the absence of alignment. In the presence of alignment the affected factor gives the ratio $`N/M`$ from §1, while the others give one. Indeed off the prescribed line every eligible vector gives an other pair, and on the line the only possible vector is the prescribed primitive vector itself. In dimensions at least three this changes nothing. In dimension two the ratio is bounded in terms of the fixed list by (7) and is zero for small $`\epsilon`$ at each fixed prescribed vector. Integrate by dominated convergence on the original finite pair measure up to $`T`$. This proves (8) for these tests.
Finally the joint unweighted law is invariant under translating all finite marks of points by the same element of $`K`$, fixing the lattice data. For a finite flag observation obtained from a top index $`M`$ in [the joint construction](../prime-contact/lattice.md#2-a-joint-law-on-flags-and-samples), use translation by $`M`$ times that element at the top. It preserves the branch projecting to the ordinary observation and leaves all displacement data unchanged. This proves the assertion by exhaustion, also for the equivariant completions. The vector tests and the other-pair condition use only differences of point marks. Averaging by the common translation therefore permits tests on both individual finite marks, proving (8).
