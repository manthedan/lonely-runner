# Lattices with one very short direction

[Main results and proof index](README.md)

We give the estimates used in [the family selection](family.md). Allow $`P^{o(1)}`$ factors in $`\lesssim,\gtrsim,\asymp_*`$. Here

```math
J\ge1,\quad 0\le\eta\le\rho,\quad J/2-\eta\le a\le\Omega=\omega-2\rho,\quad \omega<2/3,\qquad
\nu=J-\Omega,\qquad d=\det\Lambda\asymp_*P^{-1-\Omega}.
```

Take $`\asymp_*P^J`$ distinct lattices $`L\subset\Lambda`$ of prime index $`p\asymp_*P`$. For a set $`X`$ of $`\lesssim P^{2a+\eta}`$ primitive vectors of $`\Lambda`$, no two proportional, with $`1/2\le\|y\|_\infty\le1`$, assume each lattice contains $`\gtrsim P^a`$ of them. Assume also that each $`L`$ has shortest vector of length $`\asymp_*P^{-s}`$ with $`s>\Omega/2`$. There is only one such direction in each lattice, by taking determinants, and $`s\le\Omega`$ by taking a determinant with a nonparallel member of $`X\cap L`$.

Use a consistent sign and group lattices by their shortest vector. Each group has size $`\asymp_*P^\sigma`$. A shortest vector is either primitive in $`\Lambda`$ or $`p`$ times a primitive vector. Indeed division by any prime other than $`p`$ preserves membership in $`L`$, and $`p\Lambda\subseteq L`$. Work in one of these two cases throughout. Each group lies wholly in one case since its common vector has fixed content in $`\Lambda`$.

At a fixed nonnegative Schwartz function $`\Phi`$ on $`\mathbb R^2`$ with Fourier support in $`[-1,1]^2`$ put

```math
m_L(\xi)=\sum_{z\in L^*\setminus\Lambda^*}\Phi(\xi-z),\qquad
m=\sum_L m_L,\qquad G=\mathbb R^2/\Lambda^*,
```

using the dot product and Haar probability on $`G`$. Use the bounds

```math
\|m\|_\infty\lesssim P^{a+2\eta},\qquad
\sum_{L,L'\ \mathrm{in\ different\ groups}}\int_G m_L m_{L'}
  \lesssim P^{2\nu}. \tag{S1}
```

These are supplied by [smoothing](smoothing.md) and [the family selection](family.md). We prove

```math
\int_G m^2\lesssim P^{2\nu+\delta},\qquad
\int_G m^4\lesssim P^{2\nu+2a+4\eta},\qquad
\delta< J+2a-3\Omega-5\eta/2 \tag{S2}
```

for $`\delta=\max(0,\sigma+s-J)`$. Note that $`a\ge J/2-\eta`$ implies $`J+2a-3\Omega-5\eta/2\ge 2J-3\omega+6\rho-9\eta/2>0`$.

## 1. Incidences and directions

Two different lattices contain at most one common point of $`X`$ since their intersection has determinant $`\gtrsim P^{1-\Omega}`$. In each group the sets $`X\cap L`$ are disjoint. A common point would be proportional to the shared shortest vector by the determinant bound, whereas the primitive vector on that line has norm tending to zero. Hence

```math
\sigma\le a+\eta. \tag{S3}
```

If $`\sigma+s\le J`$, (S2) follows directly. For any two lattices in a group, expand by Fourier series on $`G`$. Their integral of the product is

```math
\ll P^{-2\Omega+o(1)}\#(L\cap L'\cap[-1,1]^2)+O(P^{o(1)}d)
```

for $`L\ne L'`$, since each Fourier coefficient at $`x\in\Lambda`$ is bounded by $`O(d)(p1_{x\in L}+1)`$ in the support square. Here $`L`$ and $`\Lambda`$ have respectively $`\lesssim P^\Omega`$ and $`\lesssim P^{1+\Omega}`$ points in the square by triangulation, as each spans dimension two there. Every vector in this intersection is parallel to the shared short vector by the determinant bound. Thus the count is $`O(P^{s+o(1)})`$. The diagonal integrals are $`\lesssim P^{-\Omega}`$ by the lattice spacing and mean. Summing over the $`\lesssim P^{J+\sigma}`$ pairs and using (S1) gives $`\int m^2\lesssim P^{2\nu}`$. The fourth moment follows from (S1).

Now suppose $`\sigma+s>J`$ and the shortest vectors are primitive in $`\Lambda`$. In a group with vector $`v`$ the primes are distinct, since $`v`$ specifies the line modulo $`p`$. Every $`x\in X\cap L`$ satisfies

```math
\det(v,x)/d=p n,\qquad
0<|n|\lesssim P^{\Omega-s}.
```

These affine lines for different primes in the same group are different, since a nonzero right side has size $`\lesssim P^{1+\Omega-s}`$ and cannot contain two such primes. Different groups have different directions. Thus $`\lesssim P^{J+\Omega-s}`$ lines have $`\gtrsim P^{J+a}`$ incidences with $`X`$. The [real point-line bound](../dual-triples/dual.md#4-incidences-for-the-third-frequency) gives

```math
2s\le a+2\eta+2\Omega-J. \tag{S4}
```

Indeed the two linear terms save powers by $`J>a+\eta`$ and $`a\ge1/2-\eta>\Omega-s`$, so $`3(J+a)\le2(J+\Omega-s+2a+\eta)`$. In particular

```math
s+\sigma-J<J+2a-3\Omega-5\eta/2,
```

since the difference is at least $`5J/2+a/2-4\Omega-9\eta/2\ge11J/4-4\omega+8\rho-5\eta>0`$.

## 2. One group of distinct primes

Continue in the first case. Put $`m_v=\sum_{L\text{ with shortest vector }v}m_L`$. For each fixed small $`\epsilon>0`$, when estimating $`m_v`$ we can discard the tails of $`\Phi`$ beyond Euclidean radius $`P^\epsilon`$ at uniform cost $`O_\epsilon(P^{-20})`$. Indeed every $`L^*`$ has minimum spacing bounded below since it pairs integrally with two independent bounded vectors in $`X\cap L`$. Thus each remaining lattice contributes $`O(1)`$.

Write $`Q`$ for rotation by $`90`$ degrees and take $`e=v/|v|^2`$, with Euclidean lengths. Representatives of $`G`$ can be taken as

```math
\xi=\theta e+t Qv/d,\qquad -1/2\le\theta<1/2,\qquad 0\le t<1.
```

Indeed $`v`$ is primitive, so the evaluations of $`\Lambda^*`$ on $`v`$ are the integers, and the kernel on $`\Lambda^*`$ is generated by $`Qv/d`$. Thus the parameters above are independent uniform under Haar measure. The same kernel on $`L^*`$ is generated by $`Qv/(pd)`$ since $`v`$ is still primitive in $`L`$.

If $`z\in L^*`$ has $`|\xi-z|\le P^\epsilon`$, then $`|\theta-z\cdot v|\le P^\epsilon |v|`$. Thus $`z\cdot v=0`$ and $`|\theta|\le P^\epsilon |v|`$. Testing the other component gives

```math
\|p t\|\le P^\epsilon p d/|v|.
```

Use a common bound $`W\asymp_*P^{s-\Omega+\epsilon}`$ on the right, tending to zero for sufficiently small $`\epsilon`$ by (S4). Thus

```math
m_v(\xi)\ll 1_{\{|\theta|\le P^\epsilon|v|\}}F(t)
  +O_\epsilon(P^{-20}),\qquad
F(t)=\sum_{p\ \mathrm{in\ group}}1_{\{\|p t\|\le W\}}.
```

The variance of $`F`$ is $`\lesssim P^\sigma W`$. The diagonal terms have this bound. Two different primes $`p,q`$ cost $`O(1/(pq))`$ each, by expanding the interval indicators in Fourier series in $`L^2`$. At nonzero common frequencies the two indices are $`j q,j p`$ with $`j\ne0`$, and the product of coefficients is $`O(1/(j^2 p q))`$. Their sum over pairs is negligible by (S3).

Using the mean $`\lesssim P^\sigma W`$, bounding the fourth centered moment by $`O(P^{2\sigma+o(1)})`$ times the variance, and letting $`\epsilon\downarrow0`$, we obtain

```math
\begin{aligned}
  \int_G m_v^2&\lesssim P^{2\sigma+s-2\Omega}+P^{\sigma-\Omega},\\
  \int_G m_v^4&\lesssim P^{4\sigma+3s-4\Omega}+P^{3\sigma-\Omega}.
\end{aligned}
```

There are $`\lesssim P^{J-\sigma}`$ groups. Thus (S1) gives the second moment in (S2). For the fourth moment, all mixed products are bounded in total by a constant times

```math
\|m\|_\infty^2\sum_{v\ne w}\int_G m_v m_w
  \lesssim P^{2a+4\eta+2\nu}.
```

Indeed every mixed tuple has two positions in different groups. For the unmixed terms,

```math
J+2\sigma-\Omega\le 2a+4\eta+2\nu,\qquad
J+3\sigma+3s-4\Omega\le 2a+4\eta+2\nu.
```

The latter uses (S3), (S4) and $`5a+2\Omega+4\eta<5J`$. This proves (S2) in the first case.

## 3. Averaging ratios in a prime field

Let $`p\asymp_*P`$ be prime and $`1\le D<p`$ an integer. For $`t\in\mathbb F_p^\times`$ put

```math
N_t=\#\{1\le a,b\le D:a\equiv t b\bmod p\}.
```

We need

```math
\sum_t\left(N_t-\frac{D^2}{p-1}\right)^2\lesssim D^2. \tag{S5}
```

For $`D\le\sqrt p`$, use the uncentered sum. Two ratios equal modulo $`p`$ have equal cross products as integers. Each of the $`D^2`$ choices of factors of one cross product leaves subpower choices for the other by the divisor bound.

Suppose $`D\ge\sqrt p`$. In the index-$`p`$ lattice of the congruence choose a shortest nonzero vector of length $`\lambda_t`$. It is part of a basis with lengths $`\lambda_t,\asymp p/\lambda_t`$ and angle of sine at least $`\sqrt3/2`$ by the [reduced basis argument](../paired-lattices/lattices.md#1-choosing-the-two-basis-directions). In particular $`\lambda_t\ll\sqrt p`$. We have

```math
N_t=D^2/p+O(1+D/\lambda_t).
```

Indeed for $`D\ge p/\lambda_t`$ compare translates of a fundamental parallelogram at the points with the square $`(0,D]^2`$. The difference in area is $`O(D p/\lambda_t)`$ by the boundary strip of width $`O(p/\lambda_t)`$. For $`D<p/\lambda_t`$ the square meets only boundedly many lines of lattice points parallel to the first vector. Both the count and the area term divided by $`p`$ are $`O(1+D/\lambda_t)`$.

There are $`O(R^2)`$ choices of $`t`$ with $`\lambda_t\le R`$ for $`R\ll\sqrt p`$, since a nonzero vector this short in the congruence determines $`t`$. Hence $`\sum_t\lambda_t^{-2}\ll\log p`$ by dyadic summation. Replacing $`D^2/p`$ by the exact mean minimizes the squared error, proving (S5).

Let $`A`$ be the uniform probability on $`[1,D]`$ and $`R`$ any probability on $`\mathbb F_p^\times`$ with $`\max R\lesssim1/M`$. The distribution $`U`$ of $`a/r`$ for independent $`a\sim A`$, $`r\sim R`$ satisfies

```math
\|U-U_0\|_2\lesssim D^{-1/2} M^{-1/4}, \tag{S6}
```

where $`U_0`$ is uniform on the group and this norm uses counting measure. Indeed denote multiplicative Fourier transforms by sums against characters. By Parseval and (S5),

```math
\frac1{p-1}\sum_{\chi\ne1}|\widehat A(\chi)|^4\lesssim D^{-2}.
```

For $`R`$ the same fourth moment is $`\lesssim M^{-1}`$ by the second moment and the bound by one. Since $`\widehat U=\widehat A\,\overline{\widehat R}`$, Cauchy on the nontrivial characters and Parseval give (S6).

## 4. Many lattices at each prime

Suppose now that $`\sigma+s>J`$ and the shortest vectors are $`p v`$ with $`v`$ primitive in $`\Lambda`$. Then $`v`$ is common to all the lattices. Indeed each such $`v`$ has length $`\asymp_*P^{-1-s}`$ and the determinant of two is smaller in absolute value than $`d`$. Use the sign convention. In this case each group uses one prime and the number of distinct primes is $`M\asymp_*P^{J-\sigma}`$. Complete $`v`$ to a basis $`v,w`$ of $`\Lambda`$, reducing the component of $`w`$ along $`v`$. Its perpendicular length is $`d/|v|\asymp_*P^{s-\Omega}`$. Thus any $`x=A v+b w`$ in $`X`$ satisfies

```math
|A|\lesssim P^{1+s},\qquad
0<|b|\lesssim P^{\Omega-s}.
```

Indeed $`b=0`$ would force $`x=\pm v`$ by primitivity. At index $`p`$, the line specified by $`v`$ is unavailable since $`v`$ itself is too short to belong to the lattice. Thus the group specifies a set of distinct residues $`S_p`$ of size $`\asymp_*P^\sigma`$ in the form

```math
A\equiv r b\bmod p,\qquad r\in S_p.
```

We have $`\gtrsim P^{2J-\eta}`$ ordered pairs of distinct lattices sharing a point of $`X`$. Indeed, if $`d_y`$ counts incident lattices, then $`\sum_y d_y(d_y-1)\ge(\sum_y d_y)^2/|X|-\sum_y d_y\gtrsim P^{2J-\eta}`$ by the total incidence lower bound, $`J>a+\eta`$ and the intersection property of §1. Each such pair has different primes $`p,q`$.

For its residues $`r,r'`$ there must be an integer $`1\le b\le H`$, with $`H\asymp_*P^{\Omega-s}`$, such that

```math
\left\| b\left(\frac{r\overline q}{p}
  +\frac{r'\overline p}{q}\right)\right\|\le W,
  \qquad W\asymp_*P^{s-1}. \tag{S7}
```

Use bars for the inverse modulo the respective denominator. This follows by the Chinese remainder theorem and $`|A|/(pq)\lesssim P^{s-1}`$, changing the sign of $`b`$ if needed. Use common bounds $`H,W`$ over the pairs.

Put $`K=\lfloor 1/(4W)\rfloor`$ and $`D=K H`$, taking $`H`$ integral. Thus $`D\asymp_*P^{1+\Omega-2s}<p`$ for all large $`P`$. Define

```math
F_p(j)=|S_p|^{-1}\sum_{r\in S_p}e^{2\pi i j r/p},
  \qquad f_p(j)=|F_p(j)|^2.
```

Averaging uniformly over ordered distinct primes of the list, we claim

```math
P^{-\eta}\lesssim HW+
  H\,\mathbb E_{p,q}\frac1D\sum_{j=1}^D f_p(j\overline q).
\tag{S8}
```

Indeed the probability of (S7) is at least the left side up to subpowers under uniform choices of the two primes and then of the two available residues. Majorize the test at each $`b`$ by a constant times

```math
K^{-2}\left|\sum_{n=1}^K e^{2\pi i n t}\right|^2
```

at the tested phase $`t`$, since on $`\|t\|\le W`$ the terms lie in an arc of angular length at most $`\pi/2`$. The constant terms cost $`O(HW)`$. At positive frequency $`n<K`$ the averaged character gives the product $`F_p(n b\overline q) F_q(n b\overline p)`$. Use the arithmetic mean of the two squared magnitudes to bound it, and use symmetry in $`p,q`$. Negative frequencies give conjugates. The coefficient is $`O(1/K)`$ and $`j=n b\le D`$ has subpower multiplicity by the divisor bound. This proves (S8).

For fixed $`p`$ take the distribution $`R`$ of $`q\bmod p`$ over the other primes of the list. Each residue has probability $`\lesssim1/M`$ since the primes have size $`\asymp_*P`$. Apply (S6), using $`\sum_{j\bmod p} f_p(j)=p/|S_p|`$ by additive Parseval and $`0\le f_p\le1`$. The average on the right of (S8) is at most

```math
\lesssim P^{-\sigma}+P^{(1-\sigma)/2} D^{-1/2}M^{-1/4}.
```

Hence

```math
P^{-\eta}\lesssim
P^{\Omega-1}+P^{\Omega-s-\sigma}
  +P^{(2\Omega-J-\sigma)/4}.
```

All terms save powers. Indeed $`\eta\le\rho`$, $`\Omega=\omega-2\rho`$, $`s+\sigma>J`$ and $`s\le\Omega`$ give

```math
1-\Omega>\eta,\qquad s+\sigma-\Omega>\eta,\qquad
J+\sigma-2\Omega>2J-3\Omega\ge2-3\omega+6\rho>4\eta.
```

This is the required contradiction.
