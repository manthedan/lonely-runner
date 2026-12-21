# Averaging a single unmarked row

[Main results and proof index](README.md)

Fix $`d\ge2`$, $`D=d+1`$, balanced sides $`L_i\asymp L=N^{1/d}`$ and one primitive prescribed horizontal relation $`z`$. Put

```math
\delta=\frac1{100d^2},\qquad
N^{1-1/d-\delta}\le M=|Bz|,\qquad M=o(N) \tag{1}
```

and use the auxiliary uniform law on $`\theta z=0\bmod m`$ with arbitrary fixed principal level and independent offsets as in [the lattice tail estimate](tail.md). In the horizontal index matrix $`(J,H)`$ choose a row to omit. Use notation

```math
J=\binom Rj,\qquad H=\binom Kh
```

with the omitted row written last for convenience. We may always restore the original row order in determinant formulas. Write $`z=(z_*,z_d)`$ in the same order.

**Proposition.** On a fixed compact chart, multiply a continuous compactly supported frame weight $`f`$ by

```math
a_N(R,K)\, e(\xi_N\cdot j+\xi'_N\cdot h), \tag{2}
```

where $`|a_N|\le1`$, $`e(t)=\exp(2\pi i t)`$ and the real frequencies are arbitrary and independent of the indices. The integrals under the auxiliary and independent phase laws differ by $`o(1)`$.

We first prove the result with zero frequencies by integrating the last row and then the relation column. This order is important since the other rows of the index matrix can carry arbitrary data.

## 1. Regular relation columns

In [the unfolding](../single-kernel/frames.md#2-the-unfolding) the column $`W\in\mathbb Z^D`$ obeys $`JW=z`$. The exact prefactor of the sum is

```math
m^{1-d-r} N^{1-D-r}/M, \tag{3}
```

where $`r`$ is the number of offsets. The integrand $`\Psi_f(BJ,BH,W/M)`$ has a continuous compactly supported extension, with $`|W|\asymp M`$ wherever it contributes. The column is primitive and the rows of $`J`$ generate a primitive sublattice, hence so do the rows of $`R`$. Here primitivity means saturation at full stated rank.

By [the weighted tail estimate](tail.md#1-weighted-lattice-tails), at cost $`O_f(\eta)`$ in upper limit we may work only with regular primitive $`W`$, namely those whose orthogonal integer lattice has a basis with all singular values comparable to

```math
S=M^{1/d}.
```

The comparison constants may depend on $`\eta`$. In particular the affine parameter scale $`L/S`$ diverges. By [the fixed prime estimate](tail.md#2-fixed-prime-cutoffs), in this regular part one may impose full rank of $`J`$ only through a fixed prime cutoff, with error bounded by $`O_f(\eta)`$ plus a term tending to zero with the cutoff, in upper limit as $`N\to\infty`$. The ordinary independent sum admits the corresponding fixed-prime sieve by [the independent estimate](../ray-colors/frames.md#3-the-primitivity-condition).

## 2. Upper bound with one free row

Take $`f\ge0`$, $`0\le a_N\le1`$ and zero frequencies. Keep just regular $`W`$ as above. Retain primitivity of $`R`$ and impose full rank of $`J`$ only at primes through $`P_0`$ away from $`m`$. This increases the sum. Let

```math
l=m\prod_{\substack{p\le P_0\\p\nmid m}}p.
```

At fixed $`R,K,W`$ sum first over the omitted row, imposing $`j W=z_d`$ and all prescribed residues. For each compatible residue class of $`(j,h)\bmod l`$ the integral approximation to this row sum equals

```math
l^{-d-r}\frac{L^{d+r}}M
\int \Psi_f\big(BJ,BH,\Omega\big)
\delta(u\Omega-z_d/(LM))\,du\,dv, \tag{4}
```

where $`\Omega=W/M`$ and the real last rows in the integrand are $`j=L u,\ h=L v`$. Compatibility at this point means that all fixed congruences and sieve tests hold, including $`jW=z_d\bmod l`$. Since $`W`$ is primitive every such residue class lifts to exact solutions. The covolume of its orthogonal integer lattice is $`|W|`$, giving the stated delta normalization. The uniform error is $`o(L^{d+r}/M)`$ for each class by §1.

The total error after summing is $`o(1)`$ at fixed $`l,\eta`$. Indeed at each regular $`W`$ each preceding row has $`O(L^{d+r}/M)`$ choices by the same lattice bound. There are $`O(M^D)`$ choices of $`W`$, and (3) cancels these scales. We may now enlarge the sum of nonnegative integral approximations to **all** $`W`$ with

```math
RW=z_*,\qquad W\equiv(z,0)^T\bmod m,
```

using every compatible row residue in (4), including the rank tests. On these contributions $`\Omega`$ stays in a fixed compact annulus. The expression in the integral in (4), after integration in $`u,v`$, has bounded size and a common modulus of continuity as a function of $`\Omega`$ on this annulus and the compact ranges of $`R/L,K/L`$. This follows by solving in a coordinate with $`|\Omega_i|`$ bounded below and using a finite partition. It may be cut off smoothly to the annulus. We may also restrict $`R`$ to have all its singular values comparable to $`L`$, since $`BJ`$ has full row rank with singular values bounded below on the original compact frame support.

## 3. Integrating the relation column

For fixed primitive $`R`$, its orthogonal integer lattice has rank two and covolume

```math
\sqrt{\det RR^T}\asymp L^{d-1}.
```

Call $`R`$ exceptional if that lattice has a nonzero vector of length below $`U=N^{2\delta}`$. The proportion of exceptional $`R`$ relative to the full row box is $`O(U^D/L^{d-1})`$. Indeed for each of $`O(U^D)`$ possible vectors each row must satisfy one nontrivial equation, permitting only $`O(L^{D-1})`$ choices. At every $`R`$ the number of $`W`$ in the box with $`RW=z_*`$ is

```math
O\left(M^2/L^{d-1}+M+1\right).
```

For instance take a shortest orthogonal vector and project onto the perpendicular line within the kernel. The two spacings have product the covolume, and both are bounded below by an absolute positive constant by shortestness. The same count works for each translate.

The expected scale $`M^2/L^{d-1}`$ in this bound, times the full count $`O(L^{(D+r)(d-1)})`$ of $`R,K`$, the prefactor (3) and the scale of (4), gives $`O(1)`$. Since $`L^{d-1}/M\le N^\delta`$, the exceptional contribution is bounded by

```math
O\big(U^D N^\delta/L^{d-1}\big)=o(1).
```

For a nonexceptional $`R`$ the covering radius in the kernel is $`O(L^{d-1}/U)=o(M)`$ by the rank-two basis bound. For each fixed residue of $`W\bmod l`$ compatible with $`RW=z_*\bmod l`$, primitivity of $`R`$ gives exact lifts. Thus its sum has an integral approximation with uniform error $`o(M^2/L^{d-1})`$ for the bounded continuous integral in (4). The additional prefactor and constraint in that approximation are

```math
l^{-2}\frac{M^2}{L^{d-1}}
\delta((R/L)\Omega-z_* /(LM))\,d\Omega. \tag{5}
```

Again the delta uses exactly the covolume normalization of the affine lattice.

We record the combined factors at fixed $`R,K`$. At level $`m`$ there is one prescribed residue of $`W`$ and one of the last row, compatible by the original level conditions on $`R,K`$. The resulting factor from (4) and (5) is $`m^{-d-r-2}`$. At each prime $`p\le P_0`$ away from $`m`$, when the first $`d-1`$ rows are independent, the proportion of all $`j\bmod p`$ making $`J`$ full rank is $`1-p^{-2}`$. Each such $`j`$ permits exactly $`p`$ choices of $`W`$ solving $`JW=z\bmod p`$. This gives the combined local factor

```math
p^{-d-r-2} \,p^r\,p^D(1-p^{-2})\,p
  =1-p^{-2}.
```

The powers of $`L,M`$ in (4)–(5) give $`L^{r+1} M`$. Multiplying by (3) and the level factor gives

```math
m^{-d-r} N^{-D-r}\,m^{-D-r} L^{D+r},
```

which is precisely the independent prefactor followed by the independent last-row integral at level $`m`$.

For the integrals themselves, substitute the definition of $`\Psi_f`$ with vertical linear row $`y`$. The determinant condition says $`\det[BJ;y]=1`$. Since $`\det(LB)=1`$, also $`\det[J/L;y]=1`$. The $`D`$ constraints on $`\Omega`$ are now

```math
(J/L)\Omega=z/(LM),\qquad y\Omega=0.
```

Their integral in $`\Omega`$ is one. These linear changes of variables are regular on the compact support. Equivalently the combined deltas can be evaluated by solving locally for the constrained coordinates in either order. Thus the remaining integral is the independent vertical integral averaged over the last row.

For each retained $`R,K`$, the independent last row with the same fixed-prime tests admits this Riemann approximation with a uniform vanishing error after normalization. Removing the restrictions on $`R`$ in the independent sum can only increase it. The ordinary sieve error tends to zero as $`P_0\to\infty`$. We have proved that the auxiliary integral is at most the independent one up to $`O_f(\eta)`$ in upper limit. Take $`\eta\to0`$. Apply the same inequality to $`1-a_N`$ and use equality of the unmarked Haar limits to get the reverse inequality. Splitting real and imaginary parts proves the assertion for bounded multipliers and continuous compact weights at zero frequencies.

## 4. Linear phases on the omitted row

We include the argument permitting the extra phase in (2). First let $`\alpha_N\in\mathbb R^D`$ satisfy

```math
L\|q\alpha_N\|_{\mathbb T^D}\to\infty
  \quad\text{for each fixed integer }q\ge1. \tag{6}
```

Use the sup distance on the torus. For every fixed $`C`$ the proportion of $`W`$ in the full integer box $`|W|\ll M`$ for which

```math
\|tW-\alpha_N\|_{\mathbb T^D}\le C/L
  \quad\text{for some real }t \tag{7}
```

tends to zero. Here the coordinates of $`W`$ in the box may be sampled independently.

Indeed each such $`W`$ satisfies the same bound with an enlarged constant on an interval of length $`\gg1/(LM)`$ modulo one. Thus it suffices to integrate the joint point probability over $`t`$ and multiply by $`LM`$. Use Dirichlet approximation with reduced fraction $`a/q`$, $`q\le M`$ and $`|t-a/q|\le 2/(Mq)`$. When $`q\ge L`$, for each coordinate there are $`O(1+q/L)`$ possible residues of that coordinate of $`W`$ modulo $`q`$, each with probability $`O(1/q)`$. The contribution after integration and multiplication is $`O(M/L^d)=o(1)`$.

When $`q<L`$, set $`u=LM|t-a/q|`$. There are only boundedly many possible residues modulo $`q`$ in each coordinate. Within one residue progression, counting in the real interval after subtracting the rational part gives the single-coordinate probability bound

```math
O\left(\frac1M+\frac1{q(1+u)}\right).
```

In detail, besides the bound $`O(M/q)`$ on the number of choices, the progression with nonzero step $`q(t-a/q)`$ gives $`O(1+M/(qu))`$ choices, since the total variation of its real values is bounded. With independent coordinates, the term $`O(M^{-D})`$ after taking the $`D`$-th power contributes $`O(L/M^d)=o(1)`$ by (1), counting the union of intervals only once. Integrating the other term per rational center and multiplying by $`LM`$ costs $`O(q^{-D})`$. The sum over $`q`$ converges because $`D\ge3`$. At each fixed $`q`$ a contributing interval must have $`u\to\infty`$ uniformly, by (6) and

```math
L\|q\alpha_N\|_{\mathbb T^D}\ll q(1+u).
```

The integral tail then vanishes. This proves the assertion.

Return to the phase in (2). By subsequence extraction, either there is a fixed positive integer $`q`$ such that $`L\|q(\xi_N,\xi_N')\|`$ stays bounded, or this quantity tends to infinity for every such $`q`$. In the first case split into fixed residues at a finer principal level divisible by $`mq`$. The rational phase is then constant on each refined chart, and the remaining phase has coefficients $`O(1/L)`$ modulo integers. It can be absorbed into the compact frame weight with a common modulus of continuity, since $`(LB)^{-1}`$ is bounded. Equivalently pass to a subsequence of uniformly converging weights there. The finer auxiliary law projects to the original one by primitivity of $`z`$, as in [transfer](../single-kernel/transfer.md). Recharting on the right by fixed integral matrices keeps the other row data functions of $`R,K`$ alone. This settles the first case by §3.

In the second case both the independent and auxiliary sums vanish. Work at fixed sieve modulus $`l`$ and fixed regularity parameters. For the independent sum one has ordinary full row boxes at fixed residues and can sum the exponential in a coordinate where $`L\|l(\xi_N,\xi'_N)\|`$ is attained. The same applies in the auxiliary sum if $`L\|l\xi'_N\|\to\infty`$ on the offsets, after further extraction. These estimates use only bounded continuous weights with a uniform modulus in the scaled coordinates, by approximation on small fixed boxes and the geometric progression formula.

Otherwise pass to a subsequence where $`L\|l\xi'_N\|`$ stays bounded. The vector $`\alpha_N=l\xi_N`$ then satisfies (6). For a regular primitive $`W`$ write $`A`$ for a matrix with columns giving the orthogonal lattice basis in §1. At any fixed residue, $`j`$ ranges over a translate of $`l A\mathbb Z^d`$ in column notation. The natural parameter scale is $`L/S\to\infty`$. The last-row sum is negligible at this scale when

```math
(L/S)\|A^T\alpha_N\|_{\mathbb T^d}\to\infty,
```

by the same box and geometric progression estimate in those parameters. The parameter boxes needed are bounded multiples of $`L/S`$ by the singular value bounds, and the weights have a uniform modulus in the rescaled parameters.

For each fixed bound on this last display the exceptional $`W`$ have vanishing proportion. Indeed $`A^T`$ is onto on integer vectors by saturation of its column lattice. Thus we may subtract an integral vector from $`\alpha_N`$ so its projection onto the span of $`A`$ has size $`O(1/L)`$, using the least singular value bound. This is exactly (7) with an enlarged constant. The row bounds in §2 give a bounded total cost per unit proportion of regular $`W`$. First fix the exceptional threshold, then let it tend to infinity in the geometric progression estimates. Finally use the sieve and mass limits from §1. This proves the proposition.
