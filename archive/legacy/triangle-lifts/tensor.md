# A prime-filtered tensor equation

## 1. Three narrow grids

Use $`N^\delta\le H\le N^{1-\delta}`$ and $`P=N^{p+o(1)}`$ with fixed $`0<\delta<.1`$, $`0<p<\delta/10^4`$. Write $`\lesssim`$ for subpower losses. For $`i=1,2,3`$ take at most $`N`$ labels each of the form

```math
v_i=a_i u_i,\qquad u_i\in (Nh_i/2,Nh_i],\qquad
h_i,h_i^{-1}\lesssim1.
```

The labels are positive integers, distinct within each list, with positive integer steps $`a_i\lesssim H`$ and integer $`u_i`$. Assume $`a_2,a_3\gtrsim H`$ and $`(a_i,a_j)\lesssim1`$ whenever $`i\ne j`$. Give them arbitrary weights $`f_i(v_i)`$ of subpower size. Assume every triple on the support of these weights is primitive, so $`(v_1,v_2,v_3)=1`$.

Use primes $`\pi\in[P,2P]`$ with $`(\pi,a_1a_2a_3)=1`$ and arbitrary complex weights $`|b_\pi|\lesssim1`$. Write $`\mathbf x=\mathbf v/(NH)`$. For smooth compactly supported functions $`\psi_i`$ on the line, with common compact support and subpower bounds at every fixed derivative order, there exists $`c>0`$ such that

```math
\begin{aligned}
  &\frac1{N^2 H}
    \sum_{\mathbf v,\mathbf m:\mathbf v\cdot\mathbf m=0,\ m_1m_2m_3\ne0}
    \left(\sum_{\pi\mid m_1}b_\pi\right)
    \prod_i f_i(v_i)\psi_i(m_i/H)\\
  &\quad=\left(\sum_\pi b_\pi/\pi\right)
    \frac1{N^3}\sum_{\mathbf v}\frac{\prod_i f_i(v_i)}{|\mathbf x|}
    \int_{\mathbf x^\perp}\prod_i\psi_i(y_i)\, d\mathcal H^2(\mathbf y)
    +O(N^{-c}).
\end{aligned} \tag{1}
```

The inner sum on the left is over integer vectors. The measures on the right are Euclidean area measures on the planes through zero. The power saving is uniform over any fixed compact subinterval of the specified range of $`p`$, by subsequence contradiction.

A single common subpower factor in each test lets us assume a bounded smooth family throughout. Indeed take successively more orders in the maximum defining this factor, sufficiently slowly, and undo it after the proof.

Split the multiplier tests into smooth pieces $`\phi_i(Q_i|y_i|)`$ with specified signs $`\sigma_i=\pm1`$, $`1\le Q_i\le H`$, and a common compact support of the $`\phi_i`$ in $`(0,\infty)`$. Use dyadic scales with a last cutoff below $`1/H`$. This loses only strips $`|y_i|\ll1/H`$ on the right, of area $`\lesssim H^{-1}`$ in the support since we can solve for a different coordinate with $`x_j\gtrsim1`$. For each piece keep only scales with the two largest values $`a_i h_i/Q_i`$ comparable within a sufficiently large fixed factor. Otherwise both terms vanish by the equation and the support.

On one piece put

```math
\begin{aligned}
  F_i(\beta)&=\frac1N\sum_{v_i=a_i u_i}f_i(v_i)e(u_i\beta),\\
  B_1(\theta)&=\frac1H\sum_\pi b_\pi
    \sum_{n\ge1}\phi_1(Q_1\pi n/H)
    F_1(\sigma_1\pi n a_1\theta).
\end{aligned}
```

For $`i=2,3`$ use a single choice of prime replaced by 1, of weight one. Write $`\mathcal I=NH^2\int_{\mathbb R/\mathbb Z}`$ on the circle. We need the corresponding plane main term for $`\mathcal I(B_1 B_2 B_3)`$. All tests are in bounded smooth families of compact support in $`(0,\infty)`$ after dividing out common subpowers if needed.

## 2. Scalar arcs

The arcs in the **scalar** variable $`\beta=a_i\theta`$ are separate for the three roles. Suppress $`i`$ and write $`\pi`$ also for the possible trivial choice in that position. Take small fixed $`\eta>0`$. On

```math
\beta=b/D+\epsilon_0,\quad (b,D)=1,\qquad
D Q\le H^{1+\eta},\qquad
  \left|\frac{N h H}{Q}\epsilon_0\right|\le H^\eta,
```

define $`Z`$ by keeping in $`B`$ the labels with $`D\mid\pi u`$ for each prime term. Put $`Z=0`$ elsewhere and $`R=B-Z`$. These scalar arcs are disjoint at fixed $`Q`$, since the product of the maximal squared denominator and the maximal width is $`\lesssim H^{1+3\eta}/N`$.

The basic estimates are

```math
\begin{aligned}
  |Z|&\lesssim1/(D Q),\qquad
    \mathcal I(|B|^2)\lesssim H/Q,\qquad
    \mathcal I(|Z|^2+|R|^2)\lesssim H^{1+\eta}/Q,\\
  &\sup |R_1|\lesssim P/H,\qquad
    \sup |R_i|\lesssim1/H\quad(i=2,3).
\end{aligned} \tag{2}
```

Indeed the count of multiples at $`\pi`$ gives $`|Z|\lesssim\sum_\pi(\pi,D)/(\pi D Q)`$, proving the first bound by the divisor estimate. Summing its square over the arcs proves the asserted square bound for $`Z`$.

For $`B`$ use Parseval with subpower multiplicity of each product $`\pi n u`$. For the pointwise bound on $`R`$ treat one prime term, possibly the trivial one. Put $`\alpha=\pi\beta`$, $`M=H/(Q\pi)`$. We may assume $`M`$ bounded below by a fixed positive constant, since otherwise the test is empty. The multiplier sum at label $`u`$ before the factor $`1/H`$ is bounded by

```math
O_A(M(1+M\|u\alpha\|)^{-A})
```

for each large decay order $`A`$ by Poisson summation. Fix arbitrarily small $`\zeta>0`$. If at most $`N H^\zeta/M`$ integers in the band satisfy $`M\|u\alpha\|\le H^{\zeta/10}`$, then this term of $`R`$ is $`\lesssim H^{-1+\zeta}`$ regardless of any central deletion.

Otherwise $`M\gtrsim H^\zeta`$ and the lattice points in $`|u|\le Nh,\ |u\alpha-r|\le H^{\zeta/10}/M`$ are collinear. Indeed if they spanned the plane their number would be bounded by a constant times the area, as is seen by mapping the box to a unit square and taking a shortest vector followed by a reduced second basis vector. Explicitly, reduce the parallel component of the second vector to at most half the first length, so its perpendicular component is at least $`\sqrt3/2`$ times that length. Both lengths are bounded by spanning. The product of the two coefficient counts is then bounded by a constant over the covolume, proving the area bound.

Write $`(r_0,b_0)`$ for a primitive generator of the line with $`r_0>0`$. Counting multiples gives $`r_0\lesssim M H^{-\zeta}`$. Unless the kernel already decays by arbitrary powers on every such label,

```math
N h M|\pi\beta-b_0/r_0|\le H^\eta
```

after adjusting representatives. The corresponding fraction for $`\beta`$ has reduced denominator $`D\le\pi r_0\le H/Q`$ and lies in the required strip. The condition $`D\mid\pi u`$ is exactly $`r_0\mid u`$. Thus every such label was deleted. Letting $`\zeta`$ decrease gives the pointwise claim after summing the primes.

The following bound controls overlap without assuming disjointness of the original arcs across roles. For a scalar central factor $`Z(\beta)`$ and $`d=H N^{o(1)}`$,

```math
NH^2\int (\mathcal L_d Z)^2
  \lesssim H^{4\eta}(1+H^2/N). \tag{3}
```

Indeed work on $`D\asymp D_0`$, $`(d,D)=g`$ with fixed $`g\mid d`$. The projected fractions at $`d\beta`$ have denominator $`D/g`$. At a fixed projected fraction there are at most $`g`$ choices of original fraction, and each admits at most one lift at a given point of projection. The projected intervals have radius $`\lesssim H^\eta Q/N`$.

By separation of the projected fractions, the supremum of the lift mean of this piece is

```math
\lesssim \frac{g}{H D_0 Q}
  \left(1+\frac{D_0^2}{g^2}
  \frac{H^\eta Q}{N}\right).
```

Its integral in the normalization of (3) is $`\lesssim H^{1+\eta} D_0/g`$ by counting original arcs. Multiply these two bounds, use $`D_0\le H^{1+\eta}/Q`$ and sum over subpower many choices by the triangle inequality. This gives (3).

For positions $`i,j`$ with $`a_j\gtrsim H`$, let $`A_j`$ be any of $`B_j,R_j,Z_j`$. Conditional on $`\operatorname{lcm}(a_i,a_j)\theta`$, the scalar phases at $`i,j`$ are independent uniform lifts by the Chinese remainder theorem. The multiplicity at $`i`$ is $`d=a_j/(a_i,a_j)=H N^{o(1)}`$. Hence by (2)–(3),

```math
\mathcal I(|Z_i A_j|)
  \lesssim H^{1/2+3\eta}(1+H^2/N)^{1/2}. \tag{4}
```

For distinct $`i,j,k`$ with $`a_j\gtrsim H`$ this gives

```math
\mathcal I(|Z_i R_j R_k|)
  \lesssim P H^{3\eta}\left(H^{-1/2}+\sqrt{H/N}\right).
```

This saves a power, for any $`i`$ by taking a large step among the others.

## 3. Three residuals by conditional cut norm

We prove a power saving in the **signed** integral $`\mathcal I(R_1R_2R_3)`$ for all sufficiently small fixed $`\eta>0`$. Suppose otherwise. Take $`\eta\to0`$ sufficiently slowly and a sequence on which the absolute value of the integral is $`\gtrsim1`$, retaining estimates (2)–(4). Explicitly take successively smaller fixed exponents with failure of successively smaller fixed savings, choosing indices large enough at each exponent for the bounds to hold with subpower losses along the diagonal. Then $`Q_i\lesssim1`$ for all $`i`$ by taking a supremum of a residual other than $`R_i`$ in one of the last two roles and applying (2) and Cauchy. By the one-center bound we must have

```math
|\mathcal I(B_1 R_2 R_3)|\gtrsim1.
```

Condition on $`x=L\theta\bmod1`$, $`L=\operatorname{lcm}(a_1,a_2,a_3)`$. Given $`x`$, take $`\theta=(x+k)/L`$ with uniform $`k\bmod L`$. For each full prime power $`q\parallel L`$ assign $`q`$ to a role $`i`$ with $`q\mid a_i`$, breaking ties arbitrarily. Write $`L_i`$ for the product of powers assigned to $`i`$. Then $`L_i\mid a_i`$ and $`a_i/L_i\lesssim1`$ since every unassigned prime part of $`a_i`$ divides one of its pair gcds. Use the three independent coordinates $`k_i=k\bmod L_i`$ from the Chinese remainder theorem, allowing trivial coordinates.

Each of $`\mathcal W_1=H B_1,\mathcal W_2=H R_2,\mathcal W_3=H R_3`$ depends given $`x`$ only on the two coordinates **other** than its index. Indeed it is a scalar test at $`a_i\theta`$ and $`L/a_i`$ divides $`L/L_i`$. More precisely, $`\mathcal W_1`$ uses the uniform lift

```math
a_1\theta=(x+k)/d\bmod1,\qquad
d=L/a_1=A_0 B_0,\qquad A_0=(d,L_2),\quad B_0=(d,L_3).
```

Here $`(A_0,B_0)=1`$ and $`A_0,B_0=H N^{o(1)}`$, since $`a_2,a_3`$ are large and the removed factor $`a_1/L_1`$ is subpower.

Fix $`x,k_1`$. The factors $`\mathcal W_2,\mathcal W_3`$ are bounded up to subpowers by (2) and depend separately on $`k_3,k_2`$. Average each over its fibers to $`k_3\bmod B_0,k_2\bmod A_0`$ respectively. Their conditional product therefore tests exactly the cut norm of [Primes §1](primes.md#1-statement) for $`\mathcal W_1`$. That theorem applies with multiplier length $`H/Q_1`$ and margin $`\delta/2`$ because $`Q_1\lesssim1`$. The sign reversal, if present, permutes both lift coordinates separately with a common change of base point. All primes used are units modulo $`d`$. Thus uniformly in $`x`$,

```math
|\mathbb E(\mathcal W_1\mathcal W_2\mathcal W_3\mid x)|\ll N^{-c_0}
```

for some $`c_0>0`$.

There is a second bound

```math
|\mathbb E(\mathcal W_1\mathcal W_2\mathcal W_3\mid x)|
  \le\prod_i\mathbb E(|\mathcal W_i|^2\mid x)^{1/2}.
```

Indeed use Cauchy in $`k_1`$ on the two factors using it and then in $`k_2,k_3`$ together. Take the geometric mean of the two bounds with weights $`1/3`$ and $`2/3`$ and integrate by Hölder. Since $`\int |\mathcal W_i|^2\lesssim H/N`$ by (2), we obtain

```math
|\mathcal I(B_1 R_2 R_3)|
  \lesssim\frac N H N^{-c_0/3}\prod_i
  \left(\int |\mathcal W_i|^2\right)^{1/3}
  \lesssim N^{-c_0/3},
```

a contradiction. This proves the saving.

## 4. Unequal preimages

On the scalar arcs write the centers as $`b_i/D_i`$ reduced and the actual preimages near $`\theta`$ as $`c_i/q_i`$. Thus

```math
D_i Q_i\le H^{1+\eta},\qquad
\|\theta-c_i/q_i\|\le H^\eta Q_i/(N h_i H a_i),\qquad
|Z_i|\lesssim1/(D_i Q_i).
```

Work on dyadic bands $`D_i\asymp A_i`$.

For any pair $`i,j`$ we claim

```math
\mathcal I\big(|Z_i Z_j|\mathbf1_{c_i/q_i\ne c_j/q_j}\big)
  \lesssim H^{2\eta} A_i A_j/N. \tag{5}
```

All fractions are taken modulo one. Write $`l=\operatorname{lcm}(a_i,a_j)`$, $`d_i=l/a_i`$, $`d_j=l/a_j`$. Conditional on $`x=l\theta`$, the scalar angles $`\beta_i,\beta_j`$ are independent uniform lifts of $`x`$ under $`d_i,d_j`$, respectively. Project the centers to

```math
l c_i/q_i=d_i b_i/D_i,\qquad l c_j/q_j=d_j b_j/D_j.
```

Each is within $`W_i=d_i H^\eta Q_i/(N h_i H)`$ or the corresponding $`W_j`$ of $`x`$. Both widths tend to zero by a power. Unequal original preimages give distinct projected centers, since equal projections would require their distance to be at least $`1/l`$, but the two errors total at most $`(W_i+W_j)/l`$.

Fix $`g_i=(D_i,d_i)`$ and $`g_j=(D_j,d_j)`$ at subpower cost. For given denominators the projected fractions have denominators $`r_i=D_i/g_i`$ and $`r_j=D_j/g_j`$. Each reduced projected fraction has at most $`g_i`$ original scalar fractions in its role, each allowing at most one lift above $`x`$. The conditional mean contribution per projected fraction in that role is thus bounded up to subpowers by

```math
\frac{g_i}{d_i D_i Q_i}=\frac1{d_i r_i Q_i}.
```

The number of distinct pairs of projected centers at distance at most $`W_i+W_j`$ is $`O(r_i r_j(W_i+W_j))`$. Indeed the nonzero scaled difference is divisible by $`(r_i,r_j)`$ and each value allows at most that many pairs. Their intervals intersect for length at most $`2\min(W_i,W_j)`$. Multiplying by both conditional bounds and integrating gives at most

```math
\lesssim NH^2\frac{W_i W_j}{d_i d_j Q_i Q_j}
  \lesssim H^{2\eta}/N
```

for each $`r_i,r_j`$. There are $`O(A_i A_j)`$ choices, proving (5).

## 5. The surviving centers

It remains to compute the integral of

```math
\sum_{\{i,j\}} Z_i Z_j B_k-2 Z_1 Z_2 Z_3.
```

All terms where the displayed central factors have unequal preimages give power savings. To see this split $`B_k=R_k+Z_k`$ on those terms. With two unlike centers and one residual, (5) and $`\sup |R_k|\lesssim P/H`$ give

```math
\lesssim P H^{1+4\eta}/N.
```

With three centers that do not all agree, some index $`v`$ differs from both others $`i,j`$. Choose the order with $`A_i\le A_j`$. Bound the unequal pair $`v,i`$ by (5) and the remaining factor by its supremum on this band. The resulting cost is

```math
\lesssim H^{2\eta}\frac{A_v A_i}{N A_j Q_j}
  \le H^{1+3\eta}/N
```

up to fixed factors. Both estimates save powers uniformly, and there are only subpower many bands.

We have therefore reduced each integral to terms where its displayed centers share a preimage, retaining the unrestricted $`B_k`$ in the two-center terms.

## 6. Calculation at fixed labels

Use $`T_i=Q_i H/(a_i h_i)`$, $`T_*=\min T_i`$ and $`\Lambda=T_*/\prod Q_i`$. By dyadic selection each pair of $`T_i`$ has minimum comparable to $`T_*`$ and $`\Lambda\lesssim1/Q_i`$ for every $`i`$ by taking a large step distinct from $`i`$. Fix labels on the primitive support. Leave aside $`N^{-3}\prod f_i(v_i)`$ and the prime weight $`b_\pi`$. Write

```math
W_1=\pi v_1,\quad W_2=v_2,\quad W_3=v_3,\qquad
G_\pi=(W_1,W_2,W_3).
```

At the common preimage $`c/q`$ each required central divisibility is $`q\mid W_i`$. The scalar denominator in that test equals $`q/(q,a_i)`$.

The integrated absolute bound after summing the numerators, at fixed labels and prime, is

```math
\lesssim H^\eta\Lambda G_\pi/\pi. \tag{6}
```

Indeed the integration variable $`z=NH^2(\theta-c/q)`$ has duration $`O(H^\eta T_*)`$ from the two required strips. Each such strip is determined by $`q`$ and $`z`$, independently of $`c`$. The three multiplier counts before their factors $`1/H`$ are $`O(H/Q_i)`$ with an extra $`1/\pi`$ in the first position. For three centers the sum over $`q\mid G_\pi`$ and reduced numerators costs $`G_\pi`$. For two centers at $`i,j`$, $`q\mid(W_i,W_j)`$ and the sum over all reduced numerators is a Ramanujan sum at $`n_k W_k`$. Its absolute value is $`\lesssim(q,n_k W_k)`$. Averaging over the full initial interval of positive $`n_k`$ of the indicated length gives a bound of $`\lesssim(q,W_k)\le G_\pi`$ by expanding the remaining gcd in divisors. There are subpower many $`q`$. This proves (6).

The continuum expression at the same labels and piece before its factor $`1/\pi`$ is, by Fourier inversion,

```math
\Xi=\frac1{\prod_i Q_i}\int_{\mathbb R}
\prod_i \left(\int_0^\infty
  \phi_i(y)e(\sigma_i z x_i y/Q_i)\,dy\right) dz.
```

It is $`O(\Lambda)`$ by rapid decay.

By primitivity, $`G_\pi=1`$ unless both $`v_2,v_3`$ are divisible by $`\pi`$, when it equals $`\pi`$. The exceptional-prime triples where $`\pi`$ divides **either** $`v_2`$ or $`v_3`$ cost in total $`\lesssim H^\eta/P`$ after summing (6) and restoring the weights. Indeed each position separately has at most $`\lesssim N/\pi`$ such labels because the steps are coprime to $`\pi`$, and the simultaneous condition costs both fractions. The continuum terms for these exceptions have the same negligible bound, on taking $`\eta`$ sufficiently small after $`p`$.

For other triples the pair gcds are unchanged. Discard $`\Lambda<H^{-.1}`$ and all triples with an original pair gcd above $`H^{.1}`$, now with the factors $`1/\pi`$ in (6). The sum of these factors is subpower. For each $`j,k`$ and fixed $`v_j`$, the large gcd $`D\mid v_j`$ requires $`D/(D,a_k)\mid u_k`$. If this quotient exceeds $`H^{.04}`$ it gives $`\lesssim NH^{-.04}`$ possibilities per divisor. Otherwise $`(D,a_k)>H^{.06}`$, forcing a divisor $`D'`$ of $`a_k`$ larger than $`H^{.06}`$ to divide $`a_j u_j`$. Since $`(a_j,a_k)\lesssim1`$, this allows $`\lesssim NH^{-.06}`$ choices of $`u_j`$ per $`D'`$. Both lists of divisors have subpower size. The integrated bounds just proved make the resulting cost negligible.

Thus $`Q_i\lesssim H^{.1}`$, and for each opposite gcd $`d_k=(W_i,W_j)\le H^{.1}`$ every $`q\mid d_k`$ passes the scalar denominator cutoffs at the required centers.

Three centers have $`q=1`$. With two centers, summing all the reduced numerators at all $`q\mid d_k`$ gives $`d_k\mathbf1_{d_k\mid n_k}`$ since $`(W_k,d_k)=1`$. Each resulting effective multiplier length is at least $`H^{.7}`$ and the real frequencies on the common strips are $`O(H^\eta)`$. Replacing the smooth sums by integrals by Poisson summation and extending $`z`$ by rapid decay gives the continuum expression $`\Xi`$ divided by $`\pi`$, up to arbitrary power accuracy. The extra $`1/\pi`$ comes from the first multiplier length. The four coefficients sum to one. Restoring all weights and summing the pieces proves the formula.
