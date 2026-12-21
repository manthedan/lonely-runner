# The contribution from primitive vectors

[Results](README.md) · [Empirical fractions](fractions.md)

## 1. The Haar normalization

Use $`\kappa_r`$ for the volume of the Euclidean unit ball. Count only primitive vectors and identify the two signs. Write $`N_r(\delta)`$ for the resulting count of vectors shorter than $`\delta`$ in a Haar lattice of covolume one. We have

```math
\mathbb E N_r(\delta)=c_r\delta^r,\quad
c_r=\frac{\kappa_r}{2\zeta(r)},\qquad
\mathbb E\big[N_r(\delta)-1_{\{N_r(\delta)>0\}}\big]
  =O_r(\delta^{2r}) \tag{5}
```

for $`0<\delta<1/4`$. Indeed [the primitive-vector calculation](../finite-neighbors/frames.md#2-counting-all-short-vectors) gives finite intensity proportional to volume and the bound on the mean contribution where the short vectors span a space of dimension at least two. Outside that event there is at most one primitive vector up to sign.

To see the proportionality constant, include both signs and all positive multiples. The intensity then increases by a factor $`2\zeta(r)`$. For a fixed lattice of covolume one the number of nonzero points in a ball of radius $`R`$ divided by its volume tends to one, by tiling with a fundamental cell. For $`R\ge1`$ the ratio is bounded by $`O_r(1)`$ times one plus the count in the unit ball. Cover the larger ball with $`O_r(R^r)`$ balls of radius less than $`1/2`$ and subtract one of the points in each occupied ball. This is integrable domination, so the intensity on all nonzero vectors is Lebesgue. This proves (5) and in particular

```math
b_r(\delta)=c_r\delta^r+O_r(\delta^{2r}).
```

## 2. The primitive count before projection

Use the lattices of [Theorem 1](README.md#1-a-uniform-random-line). By Minkowski's second theorem $`\prod_i l_i\asymp_r p`$. Take a basis $`v_i`$ of $`L_p`$ with $`|v_i|\ll_r l_i`$. For clarity, start with independent successive-minimum vectors $`u_i`$. In their increasing sequence of spans use the full intersected lattices. Each successive quotient is infinite cyclic. Lift a generator to a vector with orthogonal projection to the new direction of length at most $`|u_i|`$, and reduce its other component in the parallelepiped of the earlier basis vectors. This gives the claimed basis inductively. Its column-normalized matrix has determinant bounded away from zero and bounded entries. Thus

```math
w=\sum_i x_i v_i\quad\Longrightarrow\quad
|x_i|\ll_r |w|/l_i.
```

Suppose $`l_r/q\to0`$. Use the ball of radius $`R=\delta q/t^{1/r}`$, with $`\delta`$ fixed. Its volume divided by $`p`$ is precisely $`\kappa_r\delta^r q^{r-1}`$. For fixed $`n`$ the count in the ball from $`n L_p`$ is that expression times $`n^{-r}+o(1)`$, by tiling with cells of diameter $`O_r(n l_r)=o(R)`$. Here and below we omit zero. Sieve out common factors among the coefficients from a fixed finite set of primes, then take the set increasing to all primes. The number of primitive vectors up to sign is bounded above by

```math
\left(c_r\delta^r+o(1)\right) q^{r-1}. \tag{6}
```

Under the upper-bound hypotheses there are no nonzero multiples $`qv`$ of elements $`v\in L_p`$ in the ball. Reduction modulo $`q`$ identifies $`L_p/qL_p`$ with $`\Lambda/q\Lambda`$ since the index is $`p`$. Any successful $`w`$ therefore gives a primitive vector on the same residue line by division by its content in $`L_p`$. A particular line has probability $`(q-1)/(q^r-1)`$. Together with (5)–(6) this proves the upper bound.

For the lower bound take coefficients in the actual ball but exclude

```math
x_r=0,\qquad\text{or}\qquad
\gcd(x_{r-1},x_r)>M
```

with $`M\ge1`$ fixed. Write $`R_i=C_r R/l_i`$ with the constant sufficiently large to bound $`|x_i|`$, and $`V=\prod_i R_i\asymp_{r,J_0}\delta^r q^{r-1}`$. The least $`R_i`$ tends to infinity. The zero last coefficient costs $`O_r(V/R_r)`$ choices. For any integer $`M<n\le R_r`$ there are $`O_r(V/n^2)`$ choices with both last entries divisible by $`n`$. Summing bounds the rest of the exclusion by $`O_r(V/M)`$. Sieving out primes at most $`M`$ as above leaves a primitive set after these exclusions. Thus (6) also gives a lower bound for the surviving count, with additional loss at most $`O_r(V/M)`$ and an $`o(V)`$ error at fixed $`M,\delta`$.

## 3. Distinct lines

Assume now $`l_1\to\infty`$. Then $`l_r\ll_r p/l_1^{r-1}=o(q)`$, and $`R_1=o(q)`$. No nonzero multiple $`qv`$ as in §2 can occur for large $`p`$.

Consider two surviving tuples $`x,y`$ giving the same line. Thus $`y_i\equiv d x_i\bmod q`$ for all $`i`$, with $`d`$ a nonzero residue. If their last two coordinate pairs are proportional, write the ratio in lowest terms $`b/a`$. The two gcd bounds imply $`|a|,|b|\le M`$. Also $`ad\equiv b\bmod q`$ since the last entries are nonzero and less than $`q`$ in absolute value. Consequently $`a y_i-b x_i`$ is divisible by $`q`$ and bounded by $`2 M R_1=o(q)`$ for every coordinate. This forces the same primitive vector up to sign.

Thus at a genuine collision the two pairs $`(x_{r-1},y_{r-1})`$ and $`(x_r,y_r)`$ span the plane. We recall the argument of [Finite Neighbors (7)](../finite-neighbors/lines.md#1-two-estimates-for-one-factor), since here its off-diagonal bound is needed separately. In

```math
\Gamma_d=\{(u,v)\in\mathbb Z^2:v\equiv d u\bmod q\}
```

write $`\sigma_d`$ for shortest nonzero length in the sup norm. One of those two pairs is independent of a shortest vector. Since their determinant is then a nonzero multiple of $`q`$,

```math
q\le2 R_{r-1}\sigma_d,\qquad
\sigma_d\le R_r. \tag{7}
```

For $`R'\ge\sigma_d`$ the count in a centered sup ball of radius $`R'`$ is $`O(R'/\sigma_d+(R')^2/q)`$ by spacing on one line or triangulation in rank two. Thus for $`i<r`$ we can count the pairs $`(x_i,y_i)`$ at cost $`O(R_i^2/q)`$ by (7). For the final pair the sum of these costs in the original two-term bound over eligible $`d`$ is $`O(R_r^2)`$. Indeed the area terms give this directly. For the others sum in dyadic ranges using $`\#\{d:\sigma_d\le s\}\ll s^2`$ for $`1\le s<q`$, since a nonzero short pair determines $`d`$.

The total number of genuine collisions is at most

```math
O_r(V^2/q^{r-1})=O_{r,J_0}(\delta^{2r}q^{r-1}).
```

Subtract this from the count remaining in §2, then multiply by the probability of a given line. Taking the lower limit in $`p`$, then letting $`M\to\infty`$, gives the lower bound $`c_r\delta^r-O_{r,J_0}(\delta^{2r})`$. Combining with (5) proves (2).
