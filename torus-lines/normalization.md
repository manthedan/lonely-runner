# Reduction to a plane and dispersion of angles

[Main results and proof index](README.md)

## 2. Plane reduction and estimates along one direction

Suppose $`|D|\to0`$ along a sequence. The volume bound of Appendix A under a width cap of $`\rho`$ per dimension gives a uniform positive lower bound whenever $`\rho<1`$ is fixed. Line widths are $`o(1)`$ by (1). Subspaces of dimension at least three have width per dimension at most $`2/3`$. Consequently there are planes containing $`(1-o(1))N`$ rows, by maximizing the width per dimension. Discard the other $`o(N)`$ rows at cost $`o(1)`$ in avoidance. Pass to the quotient by the connected subtorus annihilated by the plane spanned by the remaining rows. This gives a two-dimensional torus with exactly their original joint law. Condition (1) is preserved under deletion and the identification of covectors.

In that plane, first merge the forbidden intervals on each primitive phase into their union, of length $`c_L`$. This is still a finite union of arcs up to endpoints. Use one copy of the primitive covector for each component arc in Appendix A. That result permits repetitions, and the component widths sum to $`c_L`$. The same volume bound shows that

```math
n/N\to1,\qquad
\sum_L c_L\to2,\qquad
\sum_L(2m_L/N-c_L)=o(1). \tag{2}
```

Indeed if the total merged width stayed below two with a fixed margin then a fixed $`\rho<1`$ would suffice on the plane as well as on each line.

Use balanced Euclidean coordinates by Appendix A, changing the lattice along with the covectors. Rescale further so $`l_i=N|u_i|`$ has $`\lceil N/4\rceil`$-th largest value one. Then

```math
b_i=u_i/|u_i|,\qquad w_i=1/l_i,\qquad
\sum_i b_i b_i^T=(n/2) I.
```

Here $`w_i`$ is the spatial half-width. Let $`\mathbb E`$ denote expectation over the base point modulo the lattice. Positions on the universal cover are always counted with all their lifts.

### Coincident centers

Choose a partition into $`k_L`$ aligned groups on each direction. Within each group keep only the widest band at each coincident center, breaking ties by the first row index, consistently over the lifts of the primitive phase. Denote the retained indicators by $`Y_i^*`$. The union is unchanged and

```math
\sum_i\mathbb E(Y_i-Y_i^*)=o(1) \tag{3}
```

by (2), since the deletion costs at most the saving from merging. For two distinct rows in the same aligned group write $`g=\gcd(r_i,r_j)`$ and $`P=r_i r_j/g`$. Center differences in the primitive phase, including lifts, are multiples of $`1/P`$ with at most $`g`$ copies per period per difference. To compute the periodic integral of a product, take one period of first centers and all lifts of second centers. Summing translates of the integration interval then gives real-line overlaps, even for movement through many periods. The equation $`r_i k'-r_j k=hg`$ has exactly $`g`$ solutions for $`k`$ in a complete residue system modulo $`r_i`$ and $`k'\in\mathbb Z`$. The common phase translation cancels. Deletion can only lower the multiplicities, and retained centers of different rows never coincide. This includes $`r_i=r_j`$ by the tie rule. If $`H`$ is the overlap length of two centered intervals as a function of their displacement, it is even and nonincreasing on the positive ray. Thus

```math
g\sum_{h\in\mathbb Z\setminus\{0\}} H(h/P)
  \le gP\int_{\mathbb R}H.
```

This bound gives precisely the product of the two raw means. It works for windows of other lengths around the retained centers, including a common shift in the spatial normal coordinate. It also works after averaging the two indicators independently along the same straight segment. In that case $`H`$ is convolved with the distribution of a difference of two independent uniform parameters, after linear scaling. Convolution preserves the required symmetry and monotonicity, as is seen by decomposing both functions into centered intervals.

Different exact directions give independent phases in pairs since the corresponding homomorphism onto the two-torus is surjective. No independence of three directions is used.

### Local concentration

For a subfamily $`F`$ write

```math
M_F=\frac2N\sum_{i\in F}b_i b_i^T,\qquad
C_{x,F}(z)=\sum_{i\in F}(b_i\cdot z)^2
\int_0^1(1-t)Y_i(x+tz)\,dt.
```

Each summand is a convex second primitive in the normal coordinate, normalized by zero value and derivative at the origin. For every $`\nu>0`$, the estimate

```math
C_{x,F}(z)\le z^T M_F z/2+\nu R^2\qquad (|z|\le R) \tag{4}
```

holds with probability tending to one in either of the following situations, in any coordinates.

* $`R=1`$ and $`\max_{i\in F} w_i\to0`$.
* The upper tails of the widths are tight in mass $`1/N`$ per row. Here take first $`N\to\infty`$, then $`R\to\infty`$.

For a fixed $`|z|\le 2R`$ the mean is the displayed quadratic term. Restrict first to directions with $`k_L\le M`$ for fixed $`M`$, and replace by retained indicators. The expected omitted normalized cost, divided by $`R^2`$, is $`o(1)`$ plus a constant times the mass of the removed directions. Every normalized retained term is at most

```math
C\big(1/N+\min(1,w_i/R)\big).
```

Indeed on a normal segment of length $`h>0`$ the fraction occupied is at most $`2/N+4w_i/h`$ by counting complete periods and end pieces. A factor $`h^2/R^2`$ occurs in the cost. Inside each aligned group the contribution of all ordered distinct pairs to the second moment is $`O(m_L^2/N^2)`$ by the overlap bound, dropping the factors $`1-t`$ for an upper bound. To sum group costs within a single direction, the square of the sum is at most $`M`$ times the sum of their squares. Independence in pairs across directions therefore bounds the variance by

```math
C M\left(\frac1N+\frac1N\sum_{i\in F}\min(1,w_i/R)
  +\sum_L m_L^2/N^2\right).
```

This tends to zero in the indicated limits. By (1), (3) and Markov's inequality the $`\limsup_{R\to\infty}\limsup_{N\to\infty}`$ of the failure probability for the original family is bounded by a quantity tending to zero with $`M\to\infty`$. The event for the original family is independent of $`M`$. A fixed finite grid of mesh $`\eta R`$ covering $`[-R,R]^2`$, with small $`\eta`$ chosen in terms of $`\nu`$, now gives (4) by convex interpolation of the raw costs. The interpolation error for the quadratic is $`O(\eta^2 R^2)`$ since $`\|M_F\|\le2`$.

We will use the following local volume observation. Replace any collection of strips by one whose union contains the original union inside the disk $`|z|\le R`$. Compute $`C^*(z)`$ for the new strips, with their new unit normals. If for some linear $`l`$ and $`d>0`$,

```math
|z|^2/2-C^*(z)-l(z)\ge d R^2\qquad (|z|=R), \tag{5}
```

then at least a fraction $`d^2/4`$ of the disk avoids the original strips. Indeed subtract any further linear function with slope in $`|y|<dR/2`$. The minimum is interior since the value at zero is zero. The gradient before that subtraction therefore attains the entire disk of slopes at minima. Strip boundaries have null image under the Lipschitz gradient. In the open cells the Hessian at a minimum is positive semidefinite, and singular whenever a strip is active since that strip subtracts a unit projection from the identity. Only cells avoiding the enlarged union contribute image area, and the Hessian is the identity there. This proves (5)'s consequence by the affine change of variables on each cell.

## 3. Tightness of the widths

### A family becoming parallel

Suppose $`|F|/N\to a\le1/2`$, the widths on $`F`$ are tight away from zero and infinity, and after sign choices its normals tend uniformly to $`e`$. Consider the segment $`x+te`$, $`-R\le t\le R`$, and the fraction $`g_F(x)`$ avoiding $`F`$. After passage to a subsequence, for each $`p>0`$ there is $`d>0`$ such that

```math
\Pr\{g_F(x)<d\}<p \tag{6}
```

for all sufficiently large fixed $`R`$ and then all sufficiently large $`N`$.

Here it is important to treat a direction as a single event. Write $`U_L`$ for the indicator of the union on direction $`L`$ in $`F`$, and $`X=\sum_L U_L`$. If an overbar denotes the average along the segment, then

```math
\lim_{R\to\infty}\limsup_{N\to\infty}
\sum_L\mathbb E[(\overline U_L)^2]=0. \tag{7}
```

To check (7), **repeat the deletion locally for this estimate**. In each aligned group retain the widest bands at coincident centers among just the rows in $`F`$, using the same tie rule. A row outside $`F`$ could have won the global comparison, so the global retained indicators restricted to $`F`$ need not dominate $`U_L`$. The local choice preserves $`U_L`$ and has at most $`k_L`$ groups. For $`k_L\le M`$ bound $`\overline U_L`$ by the sum of the unweighted segment averages of these locally retained tests. Since $`|b_i\cdot e|\ge1/2`$ eventually, each average is at most $`C(1/N+\min(1,w_i/R))`$. The within-group distinct pairs satisfy the overlap estimate of §2, also with this deletion. As in (4), Cauchy–Schwarz over the groups gives

```math
\sum_{L:k_L\le M}\mathbb E(\overline U_L)^2
  \le CM\left(\frac1N+\frac1N\sum_{i\in F}\min(1,w_i/R)
  +\sum_L m_L^2/N^2\right).
```

For $`k_L>M`$ the square is bounded by $`\overline U_L`$ itself. The sum of those means is at most $`(2/N)\sum_{L:k_L>M}m_L`$. Send $`N\to\infty`$, then $`R\to\infty`$, then $`M\to\infty`$, using tightness and (1). This proves (7). All future uses of $`Y_i^*`$ refer to the global choice in §2.

Consequently $`\overline X`$ concentrates at $`2a`$ in the successive limits, by independence in pairs and (2). If $`a<1/2`$ this proves (6).

For $`a=1/2`$ put $`q_N(s)=\sum_L\Pr\{U_L(x)=1,\ U_L(x+se)=0\}`$. These functions vanish at zero and are asymptotically equicontinuous on fixed bounded intervals. Indeed their changes over distance $`h`$ are bounded by

```math
\frac2N\sum_{i\in F}\min(2,|h|/w_i),
```

which is small with $`h`$ by tightness. Pass to a continuous limit $`q(s)`$ locally uniformly. It is not identically zero. The average of $`q_N(t-t')`$ for two independent uniform parameters on $`[-R,R]`$ is $`\mathbb E X-\sum_L\mathbb E[(\overline U_L)^2]`$, tending to one by (7) in the successive limits. Fix $`s>0`$ with $`0<q(s)<p/20`$ by continuity and symmetry.

Let $`A`$ count departures at $`s`$, and $`Z`$ ordered transitions between two different directions, one departing and the other arriving. The average $`\overline A`$ concentrates at $`q(s)`$ by (7), since its summands are averages bounded by $`\overline U_L`$ and independent across directions in pairs. Also $`\mathbb E\overline Z\le q_N(s)^2`$ by the same independence and equality of arrival and departure probabilities. Pointwise

```math
A(x)\le Z(x)+2(X(x)-1)_++\mathbf1_{\{X(x+se)=0\}}.
```

If $`|\overline X-1|<d`$ and $`g_F(x)<d`$, the averaged excess is at most $`2d`$ and the shifted hole fraction is at most $`d+s/(2R)`$. Thus $`\overline A\le\overline Z+5d+s/(2R)`$. Choose $`d<q(s)/100`$ and $`R`$ large. Apart from probabilities tending to zero in the successive limits, $`\overline A>3q(s)/4`$ and $`|\overline X-1|<d`$. Then $`g_F(x)<d`$ implies $`\overline Z>q(s)/2`$, whose probability is at most $`2q(s)+o(1)`$ by Markov's inequality. This proves (6).

On a fixed square aligned with $`e`$ and its perpendicular $`f`$, the strips may be replaced by parallel tests constant along $`f`$ and equal to the original tests on the central $`e`$ segment. The expected changed area fraction is $`o(1)`$. On a compact width range this follows by summing the individual probabilities of a phase change, bounded by $`C R\max_{i\in F}|b_i-e|/(N\min w_i)`$ on that range. Outside it the cost is at most $`4/N`$ per row and the tail mass is arbitrarily small. For two groups converging respectively to $`e,f`$ under the hypotheses of (6), their joint avoidance on a sufficiently large fixed square is therefore bounded below with probability as close to one as desired. Use the Cartesian product of the two central segment sets and Markov's inequality on the errors.

### Separating two scales

Take a subsequential weak limit of the direction, length and group data

```math
\mu_N=\frac1N\sum_i\delta_{([b_i],l_i,k_{L_i})},
```

compactifying the length interval to $`[0,\infty]`$ and the positive integers by one endpoint. Here $`L_i`$ is the direction of row $`i`$. The limit $`\mu`$ is a probability measure with no mass at the group endpoint by (1).

If there is mass $`a>0`$ at length $`\infty`$, then $`a\le1/4`$ by the normalization. Split the rows into fast $`F`$ and slow $`S`$ with $`|F|/N\to a`$ and $`\min_{i\in F}l_i/\max_{j\in S}l_j\to\infty`$, after discarding $`o(N)`$ rows. Indeed use cutoffs $`B`$ and $`B^2`$ tending to infinity sufficiently slowly through continuity points, omitting the intervening mass. Rescale space so the fast half-widths tend uniformly to zero and the slow ones uniformly to infinity.

Since $`|S|/N\to1-a<1`$ and each direction has $`o(N)`$ rows, Appendix A gives $`|D(S)|\ge c_a>0`$. With probability at least $`c_a-o(1)`$ an entire unit disk at the uniform base point avoids $`S`$. Thickening the slow strips by one costs at most $`2N^{-1}\sum_{i\in S}1/w_i=o(1)`$. But $`\|M_F\|\le1/2+o(1)`$, so (4) and (5) give a positive fraction of this disk avoiding $`F`$ with probability tending to one. Averaging over the base point contradicts $`|D|\to0`$.

If instead there is positive mass at length zero, extract these slow rows $`S`$ by a cutoff decreasing sufficiently slowly to zero. The remaining $`F`$ have widths tight away from zero and infinity, and $`\min_{i\in S} w_i\to\infty`$ at the original scale. Write $`a=\lim |F|/N`$, so $`1/4\le a<1`$. Again any fixed disk or square avoids $`S`$ with probability at least $`c_a-o(1)`$.

The limit $`M`$ of $`M_F`$ has $`M\preceq I`$ by balance and $`\operatorname{tr} M=2a<2`$. If $`\|M\|<1`$, (4) and (5) give positive local avoidance for $`F`$ with probability greater than $`1-c_a/2`$ on a sufficiently large fixed disk. If $`\|M\|=1`$, write $`e,f`$ for its eigenaxes, $`e`$ having eigenvalue one. If positive limiting mass of $`F`$ lies off both axes, stretch covectors along $`f`$ by $`1+\tau`$ for fixed small $`\tau>0`$. A direction $`(x,y)`$ contributes $`x^2/(1+(2\tau+\tau^2)y^2)`$ to the first diagonal entry before weighting. The total decrease is at least a positive constant times $`\tau`$, the transverse diagonal remains strictly below one and the off-diagonal is $`O(\tau)`$. Thus the new limiting norm is strictly below one. The width conditions persist, and the preceding argument applies.

In the remaining case $`F`$ limits to directions $`e,f`$ with masses $`1/2`$ and $`a-1/2`$. Here $`2a=\operatorname{tr}M\ge\|M\|=1`$. If $`a=1/2`$ the second group can be discarded at cost $`o(1)`$ in avoidance and (6) applies with just one group. Split into those two groups with uniform convergence of directions by shrinking angular windows sufficiently slowly and discarding $`o(N)`$ exceptions. Apply (6) and its square consequence. In all cases averaging contradicts $`|D|\to0`$, proving the length assertion.

## 4. Counting centers and excluding angular atoms

### Center counts

Orient all normals on a direction consistently. For a family $`J`$ in a fixed compact length range with $`k_L\le M`$ fixed, and bounded interval $`I`$, let $`W_{J,I}`$ count retained centers with signed offset in $`I`$ from the random base point. Before deletion row $`i`$ has spacing $`Nw_i`$, so contributes at most one center for large $`N`$. We have

```math
\mathbb E W_{J,I}=\frac{|I|}{N}\sum_{i\in J}l_i+o(1),\qquad
\operatorname{Var}W_{J,I}\le \frac{M|I|}{N}\sum_{i\in J}l_i+o(1). \tag{8}
```

The first assertion follows from (3) multiplied by bounded factors $`|I|l_i/2`$. For the second, distinct directions give independent counts in pairs, the square within a direction is at most $`M`$ times the sum of the group squares, and the sum over all same-group distinct pairs is $`o(1)`$ by the nonzero-difference estimate and $`\sum m_L^2=o(N^2)`$. That last pair estimate also applies to any two fixed bounded windows by enlarging to one common centered window.

### A saving in an almost parallel group

Suppose the limiting direction law has an atom at $`e`$. If supported on $`e`$ and its perpendicular $`f`$, both masses are $`1/2`$ and (6) already gives the contradiction. Otherwise choose $`J`$ of size $`\gg N`$ converging uniformly in direction to $`e`$, with widths bounded above and below and with $`k_L`$ bounded by a fixed $`M`$. This is possible by the tightness just proved and (1). Keep the most numerous aligned group of $`J`$ on each direction, at cost at most a factor of $`M`$ in size. Use either the original metric or a stretch of covectors along $`e`$ by $`1+\tau`$, $`0<\tau<1/4`$, and one fixed overall rescaling so the widths in $`J`$ lie in $`[1,K_1]`$ in all these metrics. The limit law before these changes is used to determine the axes.

On a disk of fixed radius $`R`$ replace all strips of $`J`$ by parallel bands with normal $`e`$ and the same signed center offsets, widening their half-widths by $`R\max_{i\in J}|b_i-e|=o(1)`$. Merge overlaps. For the unwidened projected bands let $`X(t)`$ count the raw hits at coordinate $`t`$ and put $`U(t)=(X(t)-1)_+`$. The new cost on the disk is

```math
C_x^*(z)=C_{x,\mathrm{all}}(z)-H_x(e\cdot z)+o_{\Pr}(1),\qquad
H_x(s)=s^2\int_0^1(1-t)U(ts)\,dt. \tag{9}
```

The error tends to zero uniformly in probability on the disk for fixed $`R`$. Indeed the expected number of relevant bands is $`O_{K_1}(1+R)`$. For each, the change in normal argument is $`o(1)`$ and its first primitive is bounded by $`R`$ there. Moving each endpoint by $`o(1)`$ changes the integrated indicator by $`o(1)`$, also after merging by summing absolute errors. This proves (9). The saving $`H_x(s)`$ is nonnegative and nondecreasing for $`s\ge0`$.

There are $`c,p>0`$ independent of the permitted stretch such that, for any fixed $`s>0`$ and sufficiently large $`N`$,

```math
\Pr\{H_x(s)\ge c s^2\}\ge p. \tag{10}
```

Here are the details, using the adjoining-window idea of [the packing note](packing.md). For bounded $`t`$, the mean of $`U(t)`$ differs from that of $`U(0)`$ by $`o(1)`$ uniformly. Translation of the base point by $`te`$ shifts the projected positions by $`t b_i\cdot e`$, and the summed symmetric difference from a common shift by $`t`$ has probability cost $`o(1)`$.

Allow an arbitrary sequence of stretches $`\tau_N\in[0,1/4)`$ in this argument. The common bounds $`1\le w_i\le K_1`$, uniform convergence of the normals and (3) persist throughout this range. The translation error is uniform for $`t`$ in each bounded interval, and the errors in the fixed-window estimates (8) are uniform in these stretches. Suppose along such a subsequence that $`\mathbb E U(0)\to0`$. For any fixed integer $`m`$ count retained centers $`Y_j'`$ in the successive windows $`[j/2,(j+1)/2)`$ for $`0\le j<m`$. Write $`a_N=\sum_{i\in J}(2Nw_i)^{-1}`$, bounded below uniformly. Since only one group per exact direction was kept, (8) and its pair estimates give

```math
\mathbb E(Y_j')^2=a_N+a_N^2+o(1),\qquad
\mathbb E Y_i'Y_j'=a_N^2+o(1)\quad (i\ne j).
```

For the equalities, products from different directions factor, and the omitted products of means on the same direction total $`o(1)`$. Adjoining windows fit into an interval of length one. Every center there covers its midpoint in the projected picture. Thus $`\mathbb E(Y_i'+Y_{i+1}'-1)_+=o(1)`$. Write $`Z_i=\mathbf1_{\{Y_i'>0\}}`$, $`E_i=Y_i'-Z_i`$. Then $`\mathbb E E_i=o(1)`$ and $`\mathbb E Z_iZ_{i+1}=o(1)`$. Monotonicity of both summands as functions of $`Y_i'`$ gives

```math
\mathbb E(E_i-E_{i+1})^2
  \le\mathbb E(Y_i'-Y_{i+1}')^2-\mathbb E(Z_i-Z_{i+1})^2=o(1).
```

By the triangle inequality this holds for all pairs in these finitely many windows. As $`\mathbb E E_i^2=a_N^2+o(1)`$, it follows that $`\mathbb E E_iE_j=a_N^2+o(1)`$ and hence $`\mathbb E Z_iZ_j=o(1)`$ for $`i\ne j`$. The first two terms of inclusion-exclusion give $`1\ge m a_N-o(1)`$, impossible for large fixed $`m`$.

This proves the uniform positive lower bound for $`\mathbb E U(0)`$. The retained excess has the same mean up to $`o(1)`$ by (3), and its second moment is bounded by (8) and the pair estimate, using a common window of length $`2K_1`$ centered at the offset. Its second-moment bound is independent of the offset by translation invariance of the one-direction estimates and pairwise independence across directions. Applying Cauchy–Schwarz to the integral for the retained saving proves (10) for the raw saving which dominates it.

### Using the saving

Stretch along $`e`$ as above. With $`M_{\mathrm{all}}`$ computed after the change there are $`m_0,C_0>0`$ independent of small fixed $`\tau`$ such that eventually

```math
\tfrac12 z^T(I-M_{\mathrm{all}})z\ge
  \tau(m_0|z|^2-C_0(e\cdot z)^2).
```

Indeed the transverse diagonal decreases by at least a constant times $`\tau`$ since the limiting mean of the product of the squared coordinates is positive. The other entries change by $`O(\tau)`$ from the balanced matrix. Absorb the cross term into half the positive transverse term and a sufficiently large multiple of $`\tau(e\cdot z)^2`$.

Take $`A>C_0+1`$, choose $`0<\eta<1`$ with $`C_0\eta^2+A\eta<m_0/2`$, and then $`\tau`$ so small that $`(C_0+A)\tau<c\eta^2/2`$. Decrease $`m_0`$ if necessary so $`m_0<1`$. On the event of (10) at $`s=\eta R`$, for $`|z|=R`$ and $`u=e\cdot z`$ we have

```math
\tau(m_0R^2-C_0u^2)-A\tau R u+H_x(u)\ge \tfrac12 m_0\tau R^2.
```

For $`u\le0`$ the linear term offsets the negative quadratic. For $`0\le u\le\eta R`$ use the choice of $`\eta`$, and beyond use monotonicity of $`H_x`$. Choose $`R`$ large so the failure probability in (4) with $`\nu=m_0\tau/8`$ is below $`p/4`$. For that $`R`$ the error in (9) is at most $`\nu R^2`$ with probability tending to one. Thus (5) applies with $`l(z)=A\tau R(e\cdot z)`$ and $`d=m_0\tau/4`$ with probability at least $`p/2`$. Averaging contradicts $`|D|\to0`$.

We have proved that in the original balanced coordinates $`\mu`$ is a probability on the projective circle times $`(0,\infty)`$ times the positive integers, with nonatomic direction marginal.
