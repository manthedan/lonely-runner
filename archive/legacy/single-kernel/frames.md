# Sampling frames with prescribed horizontal relations

[Main results and proof index](README.md)

We treat one factor from the [setup](README.md#1-setup). Write $`d`$ for the horizontal dimension, $`D=d+1`$, $`r`$ for the number of offsets and $`k=D+r`$. The prescribed horizontal relations form a primitive $`d`$ by $`s`$ integer matrix $`Z`$, with $`1\le s\le d-2`$. Put

```math
R=\operatorname{diag}(M_1,\ldots,M_s),\qquad
P=\det R,\qquad Z_*=BZ R^{-1}.
```

The columns of $`Z_*`$ have bounded lengths and their $`s`$-dimensional volume is bounded below. Write $`L_i`$ for the horizontal side parameters. Assume $`M_1\le\cdots\le M_s`$, $`M_1\to\infty`$ and

```math
P=o((\min_i L_i)^{D-s-2}).
```

At a fixed principal level $`m`$ consider the uniform law of phases $`(\theta,\phi)`$ on the compact subgroup

```math
\theta\in(\mathbb R/m\mathbb Z)^d,\quad
\phi\in(\mathbb R/m\mathbb Z)^r,\qquad
\theta Z=0\bmod m. \tag{1}
```

This chapter concerns this auxiliary law. In particular the $`\phi`$ entries are independent and uniform. We use ordinary frame charts for

```math
M(\theta,\phi)=
  \begin{pmatrix}B&0&0\\N\theta&N&N\phi\\0&0&I_r\end{pmatrix}
```

modulo the principal frame group of level $`m`$.

## 1. Uncolored limit and comparison law

The ordinary uncolored limit of (1) is Haar, at every fixed level. One way to see it is to choose temporary integral steps and offsets having precisely the prescribed short relations, with every other relation outside $`|z_i|\le N^2 L_i`$ in horizontal coordinates and $`|z_j|\le N^2`$ in offsets. Indeed in the rational annihilator of the columns of $`(Z^T,0)^T`$ one can avoid the finitely many proper hyperplanes given by the other vectors in this box, since $`Z`$ is primitive. Clear denominators. There are no bounded relations in scaled coordinates, by the lower volume bound on $`Z_*`$ and $`M_1\to\infty`$. Thus the ordinary [Haar theorem](../progressions/bases.md#2-joint-haar-law) applies to these temporary speeds. The [phase approximation](../ray-colors/frames.md#1-the-phase-variables) with Fejér kernels at orders $`\lceil C N L_i\rceil`$ and $`\lceil C N\rceil`$ shows agreement with (1) in the limit. Indeed on these frequencies both laws keep exactly the characters from the prescribed subgroup of relations. The small phase perturbation and kernel tail estimates there are unchanged.

We shall compare masses with the fully independent phase law, which has the same Haar limit by the same argument using no prescribed relations. Henceforth the chart test is a compactly supported continuous weight $`f`$ in a single chart, multiplied by an arbitrary bounded function $`b_N(T)`$ of the horizontal index matrix $`T=(J,H)`$ of its representative as in [the independent frame formula](../ray-colors/frames.md#2-unfolding-a-chart). Thus $`J`$ is the $`d`$ by $`D`$ block from the linear columns and $`H`$ the $`d`$ by $`r`$ block from the offsets. In the support $`|T_{ij}|\ll L_i`$.

## 2. The unfolding

Write $`X=BJ`$, $`X'=BH`$, and let $`c(X)`$ be the column of signed cofactors of the last row in a square matrix with first rows $`X`$. For a real $`D`$ by $`s`$ matrix $`\Omega`$ use the function

```math
\Psi_f(X,X',\Omega)=
  \int f\begin{pmatrix}X&X'\\ y&u\\0&I_r\end{pmatrix}
\delta(y c(X)-1)\,\delta(y\Omega)\,dy\,du. \tag{2}
```

Here and below a delta on a full-rank affine linear constraint means Euclidean integration on that affine subspace divided by the product of the nonzero singular values of its linear part. The rows $`y,u`$ have lengths $`D,r`$. We use (2) only when $`X\Omega=Z_*`$. On its support,

```math
\begin{pmatrix}X\\ y\end{pmatrix}\Omega
  =\begin{pmatrix} Z_* \\ 0\end{pmatrix}.
```

Thus $`\Omega`$ stays bounded with column volume bounded below. Also $`(c(X),\Omega)`$ has independent columns since $`Xc(X)=0`$ and $`X\Omega=Z_*`$. On the compact support their volume is uniformly bounded below. Consequently (2) has a continuous compactly supported extension to the full space of arguments, uniformly for all the $`Z_*`$ under consideration. To obtain one, insert smooth cutoffs to these bounded ranges and positive volume lower bounds, equal to one on the possible contributing set, and integrate in local linear coordinates for the constraints.

The expectation of the chart test under (1) is exactly

```math
\frac{m^{s-d-r} N^{s-k}}{P}
\sum_{W,T} b_N(T)\Psi_f(BJ,BH,W R^{-1}), \tag{3}
```

over integral $`D`$ by $`s`$ matrices $`W`$ and the indicated $`T`$ with

```math
\begin{gathered}
T\equiv(I_d,0,0)\bmod m,\qquad
W\equiv\begin{pmatrix}Z\\0\end{pmatrix}\bmod m,\qquad
JW=Z,\\
J\text{ has coprime maximal minors}.
\end{gathered} \tag{4}
```

In particular $`W`$ is primitive, since $`JW=Z`$ with $`Z`$ primitive.

To verify (3), start from the independent unfolding with the additional factor $`m^s\sum_{a\in m\mathbb Z^s}\delta(\theta Z-a)`$. This restriction is normalized precisely as in (1) by extending the columns of $`Z`$ to a unimodular matrix. It is invariant under $`\theta\mapsto\theta+m z`$ with integral $`z`$. Take an integral completing row $`n_0`$ for $`J`$ so that the square matrix $`\gamma=(J^T,n_0^T)^T`$ is unimodular and the identity modulo $`m`$. At each $`a`$ the integral matrix

```math
W=\gamma^{-1}\begin{pmatrix} Z\\-a\end{pmatrix}
```

satisfies (4), and this parametrizes exactly the permitted $`W`$ at the given $`J`$. For $`y=N(\theta J+n_0)`$ we have $`y W=N(\theta Z-a)`$. Thus the restriction contributes $`m^s N^s/P`$ times the sum of $`\delta(yW R^{-1})`$. All other factors are those of the independent unfolding, giving (3). The identities with deltas can equivalently be read by linear changes of variables in the affine fibers. Only a finite number of $`T,W`$ can meet the fixed chart for each $`N`$. In particular the formula applies directly to arbitrary $`b_N`$.

## 3. Sieving the matrices

Fix any finite choices of column tests from [the transverse estimates](geometry.md#1-a-typical-transverse-lattice). In the box $`|w_a|\ll M_a`$ of (3), restrict $`W`$ to the conclusions of those estimates, with exceptional proportion at most $`\epsilon`$ in the full box. Call these matrices good. The constants may depend on $`\epsilon`$. First take $`W`$ good, primitive and satisfying the level condition in (4). Write

```math
R_0=D-s,\qquad S=P^{1/R_0}.
```

The kernel $`H_W`$ has a basis $`A`$ of lengths $`O(S)`$ with least singular value $`\gg S`$. Thus the integral rows $`j`$ solving $`jW=z_i`$, with $`z_i`$ the $`i`$-th row of $`Z`$, have the form

```math
j=j_i^0+t A^T,\qquad t\in\mathbb Z^{R_0}.
```

Solutions exist since $`W`$ is primitive. Choose $`j_i^0`$ of size $`O(L_i)`$ whenever there is a solution in the row box, or disregard this $`W`$ for counting purposes. The parameter $`t`$ ranges inside a box $`|t|\ll T_i=L_i/S`$, where

```math
T_i\ge L_i^{2/R_0}
```

eventually by the hypothesis on $`P`$. These boxes have product cardinality $`O(N^{R_0}/P^d)`$ using $`\prod_i L_i\asymp N`$.

**Sieve bound.** For good primitive $`W`$ we may test the maximal minors of $`J`$ only at primes $`\le A_0`$, at a total error in (3) tending to zero as $`N\to\infty`$ and then $`A_0\to\infty`$, with the goodness constants fixed. This is uniform for bounded $`b_N`$.

To see this, draw $`t`$ in the full parameter boxes, independently by row and coordinate. Ignore the level restrictions for an upper count. Expose rows in order of increasing $`L_i`$. At a prime $`p`$ consider the first row $`i`$ dependent modulo $`p`$ on its predecessors. Then $`z_i`$ is also dependent on the preceding rows of $`Z`$ modulo $`p`$. The latter have rank $`q`$ say. The rank deficiency of this prefix including $`z_i`$ is at most $`d-s`$, since $`Z`$ has rank $`s`$ at every prime. Hence

```math
i-1-q\le d-s-1=R_0-2.
```

The span of the previous rows of $`J`$ intersects the kernel of multiplication by $`W`$ in dimension $`i-1-q`$. The columns of $`A`$ form a basis of this kernel modulo $`p`$ by saturation and primitivity. Thus at least two independent constraints on the new $`t`$ are necessary. For $`A_0<p\le T_i`$ the conditional probability is $`O(p^{-2})`$ by solving for two coordinates over the field.

For $`p>T_i`$, some two columns of $`A`$ transposed extend the previous rows by rank two modulo $`p`$. Fix such a choice and an $`(i+1)`$-minor $`\Delta`$ of the enlarged matrix that is nonzero modulo $`p`$. There are boundedly many choices. Condition on all but these two coordinates $`t_1,t_2`$ of the new row parameter. In turn replace each of the two extra rows in this minor by the new row. Dependence requires

```math
\Delta t_1+b_1=\Delta t_2+b_2=0\bmod p
```

with fixed integral $`b_1,b_2`$. The quantities on the left are $`O(L_i^{i+1})`$ since the preceding rows have size $`O(L_i)`$ and the new row has this bound throughout the box. If $`\Delta=0`$ there is no such prime for this choice of minor. Otherwise the first integer is zero with probability $`O(1/T_i)`$. A nonzero first integer has only $`O(1)`$ prime factors exceeding $`T_i`$ since $`T_i\ge L_i^{2/R_0}`$. Each with $`p\nmid\Delta`$ costs $`O(1/T_i)`$ in the second coordinate. This gives a vanishing tail.

The offset matrix $`H`$ has $`O(N^r)`$ choices. Summing over $`O(P^D)`$ matrices $`W`$ with the prefactor of (3) shows the stated sieve bound. For $`W`$ itself the analogous claim in its whole box follows directly from [the independent sieve](../ray-colors/frames.md#3-the-primitivity-condition), using the $`s`$ rows of $`W^T`$ and $`D\ge s+1`$. In that proof at least two independent constraints remain at each possible first failure, which is the only dimension requirement.

## 4. The mass of the exceptional matrices

We now show that for $`b_N=1`$ and $`f\ge0`$ the contribution of matrices $`W`$ outside the good set of §3 is $`O_f(\epsilon)`$ in upper limit. The implied constant is independent of the goodness constants. This will permit restriction to the good set in all bounded tests.

Fix a prime cutoff $`A_0`$. In this calculation first keep $`W`$ good and primitive and use only the primes through $`A_0`$ in testing $`J`$. In the sum over $`J,H`$ the continuous approximation, before all residue factors, is

```math
\frac{N^{k-s}}{P^d}
\int \Psi_f(X,X',\Omega)\,\delta(X\Omega-Z_*)\,dX\,dX',
  \qquad \Omega=W R^{-1}. \tag{5}
```

The error is $`o(N^{k-s}/P^d)`$ uniformly for these $`W`$, with the cutoff and the goodness constants fixed.

Indeed the integral kernel lattice for each row has covolume $`\sqrt{\det(W^TW)}`$ by (1) of [the transverse estimates](geometry.md), so continuous integration on that affine row divided by this covolume is exactly integration with the constraint $`\delta(jW-z_i)`$. This contributes $`1/P`$ per row on replacing $`W`$ by $`\Omega`$. The change of variables $`X=BJ`$, $`X'=BH`$ multiplies the volume in the original variables by $`N^k`$ relative to the new variables, and changing the row constraints gives a factor $`(\det B)^s=N^{-s}`$. In each fixed residue class modulo a fixed integer the scaled fundamental cells have diameter $`O(S/\min L_i)=o(1)`$, up to fixed factors. All the affine section volumes in (5) are uniformly bounded on the compact support since $`\Omega`$ there has volume bounded below. Thus uniform continuity gives the stated Riemann estimate, also on each such residue class times its relative density. If some row has no integral point in a chosen box, the same reasoning works using the full affine lattice and the compactly supported weight.

The level restriction on $`T`$ has density $`m^{-d(R_0+r)}`$, since $`W`$ is primitive and $`W\equiv(Z^T,0)^T\bmod m`$. For each $`p\le A_0`$ not dividing $`m`$, conditional on $`JW=Z`$ modulo $`p`$, the proportion giving $`J`$ full row rank is

```math
\prod_{j=2}^{D-s}(1-p^{-j}).
```

Indeed after choosing bases at source and target to put $`W,Z`$ in the standard inclusions, one needs $`d-s`$ independent rows in $`D-s`$ free coordinates. The row parameterization of §3 is surjective onto the solutions modulo every fixed modulus, so these factors multiply by CRT.

In (5) the integral is a uniformly bounded continuous weight in $`\Omega`$, for all the allowed $`Z_*`$. It has compact support with $`\Omega`$ bounded away from lower rank, by the cutoff in (2). Remove the goodness restriction in this continuous approximation at cost $`O_f(\epsilon)`$ after normalization. Indeed the exceptional box contains $`O(\epsilon P^D)`$ integer matrices and the normalized weight per term is $`O_f(P^{-D})`$. The latter bound follows from (3), (5) and $`D=d+1`$, independently of the goodness constants. The remaining restrictions on $`W`$ give another Riemann sum with level density $`m^{-Ds}`$ and factors

```math
\prod_{j=D-s+1}^{D}(1-p^{-j})
```

at primes $`p\nmid m`$ for full column rank. For this last step first use a fixed prime cutoff, then increase it by the final sieve bound of §3. The volume factor in the $`W`$ sum is $`P^D`$.

Together, after both cutoffs tend to infinity, the mass from good matrices is within $`O_f(\epsilon)`$ of

```math
m^{-d-r-dk}\prod_{p\nmid m}\prod_{j=2}^{D}(1-p^{-j})
\int \Psi_f(X,X',\Omega)\,\delta(X\Omega-Z_*)\,d\Omega\,dX\,dX'.
\tag{6}
```

The integral in (6) is independent of $`Z_*`$. Expand (2) and integrate first over $`\Omega`$. Every column is now determined by its image under the determinant-one matrix with rows $`X,y`$. The constraints prescribe top block $`Z_*`$ and bottom row zero. The Jacobian is one. Hence (6) is exactly the independent phase limit, by [the frame formula and sieve](../ray-colors/frames.md#2-unfolding-a-chart) with the ordinary level and full-rank densities. This calculation of sections is also justified by local changes of variables on the indicated full-rank supports. By §1 the total under (1) has that same limit. Positivity proves the claim on the omitted mass.

For signed or complex bounded tests take the corresponding absolute chart majorant. In particular, with arbitrarily small total error one can use good primitive $`W`$, and at each such $`W`$ keep just the linear conditions $`JW=Z`$, fixed residues and a continuous frame weight. The constants in the estimates with these restrictions may depend on the chosen accuracy. The prime cutoff in the sieve of $`J`$ is fixed after this accuracy and the goodness constants.
