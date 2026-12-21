# Recognizing the compact cutoff in a planar box

[Main results and proof index](README.md)

We use [the transfer lemma](torus.md#2-admissible-tests-and-cuts). The third list belongs to one fixed layer of a lattice presentation, and the relevant cutoff concerns the linear part of that presentation. To transfer it we enumerate short bases of a sublattice defined by the first two hit numerators.

## 1. The horizontal character

Fix a horizontal dimension $`d\ge1`$, a lattice basis $`B_0`$ of determinant $`1/N`$ with columns tending to zero and a $`2`$ by $`d`$ integral matrix $`C`$. All are allowed to depend on $`N`$ except $`d`$. For each fixed $`R`$ the image rows $`Cj`$, $`\|B_0 j\|\le R`$, lie in a fixed multiple of the coefficient box $`[-I,I]\times[-J,J]`$. No nonzero integral $`j`$ in any such window has $`Cj=0`$ for large $`N`$. The third rows have the form

```math
b_3=b_0+Cj,
```

with $`\|B_0j\|`$ bounded, and $`b_0`$ also in a fixed multiple of the box. We use the notation of [the two laws](torus.md#1-the-two-laws), enlarging $`I,J`$ by fixed multiples if necessary.

Choose the horizontal basis to have lengths $`1/L_i`$ for positive real $`L_i\to\infty`$ with $`\prod L_i\asymp N`$, and

```math
\|B_0j\|\asymp\max_i |j_i|/L_i.
```

Such a basis is available by [successive minima and projection](../dense-boxes/argument.md#1-projection-of-short-kernel-vectors), changing $`C`$ with the basis. Applying the box condition to $`\lfloor L_i\rfloor e_i`$ shows that each column $`C_i`$ has scaled size $`O(1/L_i)`$. The scaled size of $`Cj`$ is thus $`O(\|B_0 j\|)`$ for real $`j`$.

Consider only triples of normalized pair determinants of magnitude at least $`N^{-o(1)}`$, with nonzero level in a fixed bounded error region. Write

```math
T=[b_1\ b_2],\qquad \Delta=\det T,\qquad
m'=(m_1,m_2)^T,\qquad \xi'=(\xi_1,\xi_2)^T.
```

On $`A=\mathbb Z^2/T\mathbb Z^2`$ use the character

```math
\chi(b)=(m')^T T^{-1} b\bmod1.
```

Let $`\Gamma=\{j\in\mathbb Z^d:\chi(Cj)=0\}`$, with index $`q=[\mathbb Z^d:\Gamma]`$. Define the central lattice vectors and their minimum by

```math
Y(j)=\big(B_0j,\ (\xi')^T T^{-1}Cj\big),\qquad
\lambda_C=\min_{j\in\Gamma\setminus\{0\}} |Y(j)|.
```

We always use Euclidean lengths. In scalar time, for $`j\in\Gamma`$ the numerator $`(m')^T T^{-1}Cj`$ is integral, so this vector belongs to the linear presentation lattice. The ordinary shortest length $`\lambda`$ therefore satisfies $`\lambda\le\lambda_C`$.

One has the uniform bounds

```math
|\ker\chi|\le D|\ell|\ll K,\qquad
q=N^{1+o(1)},\qquad
d_0:=|\Delta|/q=N^{o(1)}. \tag{1}
```

Indeed $`a_3=\Delta/D`$ up to the sign convention and $`\chi(b_3)=-\ell/a_3\bmod1`$, which has order $`|a_3|/\gcd(a_3,\ell)`$. The first claim follows from $`|A|=|\Delta|`$.

The columns of $`C`$ generate a subgroup in $`A`$ of size $`N^{1+o(1)}`$. In fact a fixed horizontal ball has $`\gg N`$ indices, all giving distinct rows in a fixed multiple of the box. Inside that box the two coordinates relative to $`T`$ are bounded by $`N^{o(1)}`$ by the determinant hypothesis, leaving at most $`N^{o(1)}`$ rows in each coset. Thus the image under $`\chi`$ has size at least $`N^{1-o(1)}`$. Its size is exactly $`q`$, and at most $`|\Delta|\le 2NK`$. This proves (1).

In particular the covolume in its span of $`Y(\Gamma)`$ is $`N^{o(1)}`$, with subpower reciprocal. Its horizontal projection has covolume $`q/N`$, and its last coordinate is linear in $`B_0j`$ with norm $`N^{o(1)}`$. Every $`j\in\Gamma`$ satisfies

```math
T^{-1}Cj\in \frac1{|\ker\chi|}\mathbb Z^2, \tag{2}
```

by the order of the class of $`Cj`$ in $`A`$. These are the two facts behind the construction.

## 2. A weight on bases

Fix $`\delta>0`$. We construct a nonnegative weight $`V_\delta`$ with

```math
\mathbf1_{\lambda_C\ge\delta}
  \le V_\delta\le\mathbf1_{\lambda_C>\delta/2}. \tag{3}
```

On the triples under consideration it has an approximation by admissible tests of [the transfer lemma](torus.md#2-admissible-tests-and-cuts), with uniform pointwise error $`O(N^{-c'})`$ for some fixed $`c'>0`$. As usual we multiply by a fixed smooth cutoff of the error window where required. The exponent $`\tau>0`$ in that lemma can be chosen arbitrarily small before this approximation, allowing $`c'`$ to depend on it.

Choose $`A_0=N^{o(1)}\to\infty`$ large enough that whenever $`\lambda_C\ge\delta`$, a basis matrix $`Y_*`$ of this lattice has operator norm at most $`A_0`$ and least singular value at least $`1/A_0`$. Indeed the successive minima and the covolume bound give a basis of subpower lengths, hence the inverse bound from the same covolume. On real $`(d+1)`$ by $`d`$ matrices use a cutoff $`f`$ between zero and one obtained as the product of three piecewise linear cutoffs on

```math
\|Y_*\|,\qquad s_{\min}(Y_*),\qquad
\min_{0<\|k\|\le A_0^2,\ k\in\mathbb Z^d}\|Y_* k\|.
```

Make it one when the three quantities are respectively at most $`A_0`$, at least $`1/A_0`$ and at least $`\delta`$. Make it zero if they are respectively at least $`2A_0`$, at most $`1/(2A_0)`$ or at most $`\delta/2`$. For large $`N`$ a basis with positive cutoff has $`\lambda_C>\delta/2`$ since all longer integer combinations are automatically large. Define

```math
W(Y_*)=
  \frac{f(Y_*)}
{\max\big(1,\sum_{U\in{\mathrm{GL}}_d(\mathbb Z),\ \|U\|\le4A_0^2}
f(Y_* U)\big)}.
```

When $`f(Y_*)>0`$, every change between it and another basis with positive cutoff has norm at most $`4A_0^2`$. Thus summing $`W`$ over all ordered bases gives a weight $`V_\delta`$ obeying (3). The formula for $`W`$ defines a Lipschitz function on all matrices with norm and Lipschitz constant at most $`N^{o(1)}`$, since there are only $`O_d((1+A_0)^{2d^2})`$ terms.

## 3. Testing a basis

For each of the $`d`$ basis indices $`j_l`$ with potential positive weight one has $`\|B_0 j_l\|\le 2A_0`$ and a rational pair

```math
r_l=T^{-1} Cj_l\in\mathbb Q^2
```

of subpower numerator and denominator by (2) and the scaled box bound. Enumerate all such pairs with a sufficiently large uniform subpower bound, using a unique reduced expression. At fixed choices require

```math
C j_l=T r_l,\qquad (m')^T r_l\in\mathbb Z. \tag{4}
```

These imply membership in $`\Gamma`$. The condition for the resulting ordered tuple to be a basis is

```math
|\det[B_0j_l]_l|=q/N=|\Delta|/(N d_0). \tag{5}
```

In fact the left side is already an integer multiple of $`q/N`$, including zero. For the correct $`d_0`$ one may replace equality by the condition that the ratio of the left side to the right belongs to $`(1/2,3/2)`$.

To test $`d_0`$ use the identity

```math
d_0=\gcd\big(|\Delta|,\ ((m')^T\operatorname{adj}(T) C)_i:1\le i\le d\big).
```

Indeed the image of the character on $`C\mathbb Z^d`$ is generated by these rational residues of denominator $`|\Delta|`$. By (1) this gcd is bounded by a known $`A_1=N^{o(1)}`$. For each prescribed $`a_0\le A_1`$ the indicator $`d_0=a_0`$ is given by summing $`\mu(k)`$ times simultaneous divisibility by $`a_0 k`$, for $`1\le k\le A_1/a_0`$. This imposes only subpower moduli on $`m'`$ and $`b_1,b_2`$. Any such tests, as well as the second condition of (4), can be imposed by splitting all individual residues.

For a small fixed $`\gamma>0`$ use a regular mesh of width $`N^{-\gamma}`$ in $`X_1,X_2`$ and each $`j_{l,i}/L_i`$ in fixed subpower bounding boxes. Take boxes large enough for all indices with $`\|B_0j_l\|\le 2A_0`$. At fixed $`a_0`$ evaluate (5) by the ratio test at cell representatives. This is exact for the correct $`d_0`$ by the integer multiple property, subpower variation after division by the mesh size, and the lower bound on $`|\Delta|/(N d_0)`$. Here one uses $`\Delta/N=K\det(X_1,X_2)`$. Evaluate $`W`$ on the columns with the same approximate horizontal coordinates and exact last coordinates $`r_l\cdot \xi'`$. Its error per tuple is $`N^{-\gamma+o(1)}`$. Even without a shortest-vector lower bound there are at most $`N^{o(1)}`$ tuples per choice of the $`r_l`$. Indeed all $`j`$ solving $`Cj=Tr_l`$ in this region have horizontal coordinates separated by at least one eventually, by the absence of bounded linear relations. Thus the weight after approximation has error $`N^{-\gamma+o(1)}`$ on the stated triples. In this argument the same representative choices are made in every divisibility term for a prescribed $`a_0`$, so that the Möbius sum still selects exactly $`d_0`$.

For the first test in (4), write $`r_l=(a,b)/m_0`$ and use Fourier inversion

```math
\sum_{j\ {\mathrm{in\ a\ cell}}}\mathbf1_{m_0 Cj=a b_1+b b_2}
  =\int_{\mathbb T^2} e(- (a b_1+b b_2)\cdot\theta)
\sum_{j\ {\mathrm{in\ the\ cell}}} e(m_0 Cj\cdot\theta)
\,d\theta.
```

The inner sum, a product of interval kernels, has $`L^1`$ norm $`N^{o(1)}`$ even when $`d>2`$. In detail each factor has magnitude at most a subpower multiple of

```math
\min(L_i,1/\|m_0 C_i\cdot\theta\|_{\mathbb T}).
```

Majorize this last expression by a fixed constant times the sum of Fejér kernels $`\Phi_s`$ of integral one at all powers of two $`1\le s\le L_i`$. Indeed $`\Phi_s(t)\gg s`$ on $`\|t\|_{\mathbb T}\le1/(2s)`$, and the dyadic scales include $`s=1`$. Each product of the chosen kernels has integral one. Any contributing frequency after expansion has $`m_0 Cj=0`$ with $`|j_i|\le L_i`$, hence $`j=0`$ by the fixed-window hypothesis. There are $`O_d((\log N)^d)`$ terms. This proves the bound. The outer phase is separated in the two rows, so a product of $`d`$ such integrals costs only a subpower factor.

There are at most $`N^{(4+d^2)\gamma+o(1)}`$ mesh choices, and all other splittings cost subpower factors. Thus taking $`(4+d^2)\gamma<\tau`$ gives the required expansion of (3). The same holds after multiplication by any further admissible factors of subpower cost. The uniform approximation error is negligible in both laws on the cells used for transfer. Indeed for the first law the total raw mass of the selected nonzero levels is bounded by [the transfer lemma](torus.md#3-integer-and-real-fibers) with a fixed smooth majorant, and for the torus or the starred law by (2) there and the high model comparison.

## 4. Returning to an ordinary compact set

Work in the high polynomial model of [the transfer calculation §5](torus.md#5-a-high-polynomial-model). We need the following form of [the two-cutoff argument](../level-pairs/cutoff.md#2-two-cutoffs) and give a proof specialized to this setting. At a fixed pair from the first two lists assume $`|\det(X_1,X_2)|\ge N^{-o(1)}`$. The horizontal indices of all third hits belong to a fixed bounded window at the one layer in §1. With $`\lambda`$ the ordinary shortest length of the high linear presentation and bounded errors in all three positions, one has

```math
\lim_{\delta\downarrow0}\limsup_N
\sum_{b_1,b_2,b_3}\Pr(\text{three hits},\
\lambda<\delta\le\lambda_C)=0. \tag{6}
```

This holds even for raw hits without any level restrictions.

First, for any one bounded **linear** third index $`j`$ (no offset), the probability of hits at the pair and a linear hit with $`|\xi_3|\le\eta`$ on a nonzero level is $`O(\eta/N^3)+o_\eta(N^{-3})`$ for each fixed $`0<\eta<1`$. For this estimate use only $`|\det(X_1,X_2)|\ge N^{-o(1)}`$ in the high-model comparison. This one normalized minor suffices to lower bound the normalized velocity length. The argument by line quadrature requires rank two only, and one majorizes the windows by fixed smooth functions supported on doubled windows for this fixed $`\eta`$. In (2) there put $`U=\sqrt{a_1^2+a_2^2}`$ and $`V=|a_3|`$. There are $`O((U+\eta V)/N)`$ nonzero levels. Each has mass

```math
O(N^{-2}\min(\eta/U,1/V))
```

by solving for a coordinate, with infinite terms omitted. Their product is $`O(\eta/N^3)`$.

For fixed small $`\eta`$ take $`\delta<\eta/4`$ sufficiently small. On the event in (6) a shortest vector has nonzero character. Indeed a bounded linear hit with zero character has the numerator in §1, since the resulting error has magnitude $`N^{o(1)}`$ and alternatives change it by $`N`$. If there are $`T_0`$ third hits at the given pair and time, subtract one of them from all to get $`T_0`$ distinct linear points in a fixed bounded ball. They span at most $`d`$ dimensions, since otherwise completing the shortest vector by $`d`$ bounded points would contradict unimodularity. Cover that ball in their span by $`O(\eta^{-d})`$ sets of diameter at most $`\eta/2`$. In a set with most points subtract one point from the others and itself. Keep each resulting vector or add the shortest vector to it, choosing nonzero character. This gives $`\gg\eta^d T_0`$ distinct linear points of length at most $`\eta`$, since multiplicity is at most two.

Every such linear hit has nonzero level, since level zero would give an integral numerator equal to $`(m')^T T^{-1} Cj`$. The number of possible indices is $`O(\eta^d N)`$ for fixed $`\eta`$ by the shrinking mesh. Summing the first bound over those indices and $`O(N^2)`$ pairs, and dividing by $`\eta^d`$, gives a total upper limit $`O(\eta)`$ for (6). This proves the claim on sending $`\eta`$ to zero.
