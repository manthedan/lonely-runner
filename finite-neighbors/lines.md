# Sampling short vectors by lines

[Results](README.md) · [Frame data](frames.md) · [Transfer](transfer.md)

## 1. Two estimates for one factor

Use (3) in rank $`r`$ and suppress the index. Fix $`p,\Lambda,L_p`$. At a fresh prime $`q\ne p`$ take the line $`\mathcal L_q`$ uniformly at random. Let $`B'_\delta`$ denote the event that the target lattice has a nonzero vector of length $`<\delta`$, with $`0<\delta<1/4`$. The shortest length of $`L_p`$ is denoted by $`l_1`$.

**Upper bound.** If $`1\le t=q/p\le2`$ and $`l_1\ge\delta`$, then

```math
\Pr(B'_\delta)\ll_r\delta^r+1/p. \tag{5}
```

Indeed a successful nonzero $`w`$ in (3) has $`|w|<q\delta`$ and nonzero residue at $`q`$. A multiple $`w=qv`$ in $`L_p`$ would have $`v\in L_p`$ since $`p\ne q`$. If vectors in this ball span less than full rank, their reductions span a proper subspace since each full integral determinant vanishes. A uniform line lies there with probability $`O_r(1/q)`$. In full rank the number of vectors is $`O_r((q\delta)^r/p)`$. For instance triangulate their convex hull with all points as vertices. Each full simplex has volume at least $`p/r!`$ and every vertex belongs to one. A given nonzero residue lies on the line with probability $`(q-1)/(q^r-1)\le q^{1-r}`$, proving (5).

**Lower bound.** For $`\gamma\le t\le2\gamma`$, if $`p`$ and $`l_1`$ are sufficiently large depending on $`\gamma,\delta,r`$, then

```math
\Pr(B'_\delta)\gg_{\gamma,r}\delta^r. \tag{6}
```

Though the prerequisites depend on $`\delta`$, the implied constant does not.

Write $`l_1\le\cdots\le l_r`$ for the successive minima. By Minkowski's second theorem their product is comparable to $`p`$ with constants depending only on $`r`$. Choose linearly independent $`v_i\in L_p`$ with $`|v_i|=l_i`$. They have bounded index in $`L_p`$ by the determinant bound and hence form a basis modulo $`q`$ in $`\Lambda`$ for all sufficiently large $`q\ne p`$. Write

```math
R_i=\left\lfloor\frac{\delta q}{2r l_i}\right\rfloor,
  \qquad V=\prod_{i=1}^r R_i\asymp_{r,\gamma}\delta^r q^{r-1}.
```

Here $`l_r\ll_r p/l_1^{r-1}`$ ensures the floors lose at most a constant factor once $`l_1`$ is large. All $`R_i`$ lie between $`1`$ and $`q-1`$ then.

Use coefficient tuples $`x`$ with $`1\le x_i\le R_i`$ and $`\gcd(x_{r-1},x_r)=1`$. There are $`\gg V`$ choices by the union bound over common divisors, as $`\sum_{n\ge2}n^{-2}<1`$. Each $`w=\sum_i x_i v_i`$ is short enough in (3) and has nonzero residue. We show these residues meet $`\gg_{r,\gamma} V`$ lines.

Two tuples $`x,y`$ on one line satisfy $`y_i\equiv d x_i\pmod q`$ for every $`i`$ and one nonzero residue $`d`$. If $`d=1`$ the tuples agree. Otherwise the last two pairs $`(x_i,y_i)`$ are linearly independent in the plane, since proportionality would force the positive primitive last two coordinates of $`x,y`$ to be equal. Put

```math
\Gamma_d=\{(u,v)\in\mathbb Z^2:v\equiv du\pmod q\},
  \qquad \sigma_d=\min_{0\ne w\in\Gamma_d}\|w\|_\infty.
```

At least one of the last two pairs is independent of a shortest vector. Their determinant is divisible by $`q`$, so

```math
2R_{r-1}\sigma_d\ge q,\qquad \sigma_d\le R_r. \tag{7}
```

For $`R\ge\sigma_d`$ the count in the closed sup ball of radius $`R`$ is $`O(R/\sigma_d+R^2/q)`$ by the same triangulation bound in full rank and spacing in rank one. For $`i\le r-1`$, (7) thus gives $`O(R_i^2/q)`$ choices. The last pair costs $`O(R_r/\sigma_d+R_r^2/q)`$. Since

```math
\#\{d:\sigma_d\le s\}\ll s^2 \qquad(1\le s<q)
```

by reading $`d`$ from the short pair, dyadic summation bounds the sum of the last costs by $`O(R_r^2)`$.

There are in total $`O_r(V+V^2/q^{r-1})`$ ordered coincidences. Cauchy gives the claimed number of lines, proving (6).

## 2. Estimates on the actual frame sample

Fix the thresholds and $`0<\epsilon<\gamma`$. Call factor $`i`$ **old** at $`p`$ if $`L_{i,p}`$ already has a nonzero vector of length $`<\delta_i`$. In the other factors a new short vector may have to be acquired via (3). Use the following two choices of a uniform prime $`q`$, always omitting $`p`$.

```math
p\le q\le(1+\epsilon)p,\qquad
\gamma p\le q\le2\gamma p. \tag{8}
```

Let $`B'`$ mean that (3) gives all the target short vectors. With $`J`$ the indices that are not old, write $`\nu_J=\prod_{j\in J}\delta_j^{r_j}`$, including $`\nu_\varnothing=1`$.

For almost every $`h`$ and almost every sample on $`E`$, simultaneously for all sufficiently large primes $`p`$, we have the following estimates. Averages here are empirical fractions of the choices in (8) on the given sample.

* The first fraction giving $`B'`$ is at most $`C_1\nu_J`$.
* If there is an old factor, it is unique. In this case the second fraction giving $`B'`$ is at least $`c_1\nu_J`$. Every old vector of length below its threshold remains below it and lies in the target hyperplane at $`q`$.

The constants $`C_1,c_1>0`$ depend only on the ranks and $`\gamma`$.

Indeed given the lattices, for any fixed integer $`L`$ only finitely many $`p`$ allow vectors of length at most $`L`$ in two of the $`L_{i,p}`$ simultaneously, almost surely. For each pair of ordinary vectors in different factors the nonzero reductions at large primes lie in the corresponding hyperplanes with probability $`O(p^{-2})`$ together. Use summability and intersect over $`L`$. Thus along primes with any old factor the shortest lengths in all the remaining factors exceed every fixed cutoff eventually.

For fixed $`p`$ condition on the ordinary lattices and the splittings at $`p`$ only. In the first experiment the success probability is at most $`O(\nu_J)`$ for large $`p`$ by independence and (5), ignoring old indices. In the second experiment, when the current shortest lengths in $`J`$ meet the cutoffs in (6), success has probability at least a constant times $`\nu_J`$ by independence. The assertion about the old vectors follows directly from (3) because $`2\gamma<1`$. The trials over distinct $`q`$ are independent under this conditioning. Hoeffding's inequality and the prime number theorem in fixed relative intervals make the probability of an absolute discrepancy above $`p^{-1/8}`$ summable in $`p`$, for both choices in (8). The almost sure estimates follow, with the starting prime allowed to depend on all the thresholds and $`\epsilon`$. No conditioning on actual point pairs was used in deriving them.
