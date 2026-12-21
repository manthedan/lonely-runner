# A prime-filtered tensor equation at linear steps

## 1. Three narrow grids

Use $`H=N^{1+o(1)}`$ and $`P=N^{p+o(1)}`$ with fixed $`0<p<.001`$. Write $`\lesssim`$ for subpower losses. For $`i=1,2,3`$ take at most $`N`$ labels each of the form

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

## 2. Scalar bounds

Write $`G_i=H B_i`$, so the integral in §1 is $`(N/H)\int G_1G_2G_3`$. The square estimates are

```math
\int |G_i|^2\lesssim 1/Q_i,\qquad
  \sup_x\frac1d\sum_{j\bmod d}|G_1^*((x+j)/d)|^2
  \lesssim 1/Q_1 \tag{2}
```

for each $`d=N^{2+o(1)}`$. The star denotes the scalar function, so $`G_1(\theta)=G_1^*(a_1\theta)`$. Indeed Parseval in the first estimate groups products $`\pi n u_i`$, and the second uses their residues modulo $`d`$. The multiplicities are subpower in both cases since the products are bounded by $`N^{2+o(1)}`$. Their total number with multiplicity is $`\lesssim N H/Q_i`$.

Condition on $`x=L\theta\bmod1`$ with $`L=\operatorname{lcm}(a_1,a_2,a_3)`$. Given $`x`$, take $`\theta=(x+k)/L`$ for uniform $`k\bmod L`$. Assign each full prime power dividing $`L`$ to a role in which the step has that full prime power, breaking ties arbitrarily. Write $`L_i`$ for the product of powers assigned to $`i`$. Then $`L_i\mid a_i`$ and $`a_i/L_i\lesssim1`$ since every unassigned prime part of $`a_i`$ divides a pair gcd. The coordinates $`k_i=k\bmod L_i`$ are independent. Each $`G_i`$ misses the coordinate $`k_i`$ since it is a scalar test at $`a_i\theta`$.

More precisely $`a_1\theta=(x+k)/d\bmod1`$ with

```math
d=L/a_1=A_0 B_0,\qquad A_0=(d,L_2),\quad B_0=(d,L_3).
```

Here $`A_0,B_0=N^{1+o(1)}`$ and are coprime, by the two large steps. They allow trivial fibers in the projections from $`k_2,k_3`$.

For any scalar factors $`U_i`$ in the last two positions, still evaluated at $`a_i\theta`$, write

```math
R_2(x,k_1)^2=\mathbb E_{k_3}|U_2|^2,\qquad
R_3(x,k_1)^2=\mathbb E_{k_2}|U_3|^2.
```

By Cauchy and (2),

```math
|\mathbb E_{k_2,k_3}G_1 U_2 U_3|
  \lesssim Q_1^{-1/2}R_2(x,k_1)R_3(x,k_1). \tag{3}
```

Take $`U_i=G_i`$ in (3) and integrate by Cauchy. We get an absolute integral bound $`\lesssim1/\sqrt{Q_1Q_2Q_3}`$. The corresponding continuum piece is $`\lesssim 1/Q_i`$ for every $`i`$, by solving the plane equation for a different coordinate whose step is large. Hence it suffices to prove the formula on pieces with $`Q_i\lesssim1`$ throughout. Indeed in a failure of power saving, take a sequence with discrepancy $`\gtrsim1`$ and retain such a discrepancy on one sign and dyadic piece. The bounds just given force $`Q_i\lesssim1`$ there. All estimates below are on this sequence.

## 3. Small denominator arcs

Fix $`0<\eta<p/10`$, sufficiently small after the cut estimate of [Cut §1](cut.md#1-statement). In scalar position $`i`$ use the reduced fractions

```math
\beta_i=a_i\theta=b_i/D_i+\epsilon_i,\qquad
D_i\le N^{\rho_i},\qquad
|\epsilon_i|\le N^\eta Q_i/(N h_i H),
  \qquad    \rho_1=.28,\quad\rho_2=\rho_3=.58.
```

These arcs are disjoint within each role by fraction separation. Define $`Z_i`$ on each by retaining in $`G_i`$ the labels with $`D_i\mid\pi u_i`$ for each prime term, again taking $`\pi=1`$ in the last two roles. Use $`Z_i=0`$ elsewhere and put $`U_i^0=G_i-Z_i`$. We claim

```math
\begin{gathered}
|Z_i|\lesssim N/D_i,\qquad
\int(|Z_i|^2+|U_i^0|^2)\lesssim N^\eta,\\
  \sup|U_1^0|\lesssim N^{.73},\qquad
  \sup|U_i^0|\lesssim N^{.43}\quad(i=2,3).
\end{gathered} \tag{4}
```

Indeed at denominator $`D`$ the label count per prime is $`\lesssim N(\pi,D)/D`$, and $`\sum_\pi(\pi,D)/\pi\lesssim1`$. The length of the multiplier sum is $`O(H/(Q_i\pi))`$. This gives the first bound. Sum its square over the arcs and apply (2) for the second.

For the pointwise estimates take one prime term of a given role, suppressing its index. At $`\alpha=\pi\beta`$ with multiplier length $`M=H/(Q\pi)`$, Poisson summation bounds the inner sum per label before the factor $`1/N`$ by

```math
O_C\left(M(1+M\|u\alpha\|)^{-C}\right)
```

for each large fixed $`C`$. If the number of labels in the band with $`M\|u\alpha\|\le N^{\eta/10}`$ is at most $`N^{1+\eta}/M`$, the resulting contribution is $`\lesssim N^\eta`$, with any deletion.

Otherwise the lattice points in $`|u|\le Nh`$, $`|u\alpha-r|\le N^{\eta/10}/M`$ are collinear. Indeed if they span the plane the count is bounded by a constant times the area as in [Cut §5](cut.md#5-two-shifted-characters). Take the primitive generator $`(r_0,b_0)`$ with $`r_0>0`$. Counting multiples gives $`r_0\lesssim M N^{-\eta}`$.

Unless the Poisson kernel already has arbitrary power decay on this line in the band,

```math
Nh M|\pi\beta-b_0/r_0|\le N^\eta
```

after adjusting representatives. The corresponding fraction at $`\beta`$ with reduced denominator $`D`$ satisfies $`D\le\pi r_0`$, and $`D\mid\pi u`$ exactly when $`r_0\mid u`$. Its real offset is within the stated strip. If $`D\le N^\rho`$ all contributing labels were thus deleted. Otherwise the total magnitude at this prime is at most

```math
\lesssim M/r_0\le M\pi/D\lesssim N^{1-\rho}.
```

Summing these bounds over at most $`O(P)`$ primes, with $`p<.001`$, proves the remaining estimates of (4).

## 4. Removing terms with one bounded test

Keep $`G_1`$ unexpanded and split each other role as $`G_i=U_i^0+Z_i`$. Suppose at least one of the two chosen factors is $`U_i^0`$. With the notation of (3), if $`R_i<N^{-.01}`$ for such a role, the integral restricted to these $`x,k_1`$ saves a power by (3), Cauchy and the other factor's square bound in (4). We may thus assume $`R_i\ge N^{-.01}`$ for one such factor.

Normalize the two test vectors by their own $`R_2,R_3`$, omitting zero vectors. They have normalized square norm one and the specified one has sup norm at most $`N^{.45}`$ for all large $`N`$, by (4). Average the two normalized vectors separately over the fibers of $`k_3\bmod B_0`$ and $`k_2\bmod A_0`$. The upper bounds on both norms are preserved. We can now apply [Cut (1)](cut.md#1-statement) to $`G_1^*`$ at multiplier length $`H/Q_1=N^{1+o(1)}`$, since the primes used are units modulo $`d`$. A sign reversal merely changes the base point and permutes the two coordinates separately.

This bounds the left side of (3) by

```math
\ll N^{-c} R_2 R_3.
```

The cut estimate is uniform over all these normalized tests, with $`c`$ independent of $`\eta`$. Integrating by Cauchy and (4) gives a power saving for $`\eta<c/2`$. Thus only

```math
\frac N H\int G_1 Z_2 Z_3 \tag{5}
```

remains. No absolute-value reduction of the prime-filtered factor was used in the cut estimate.

## 5. Unequal preimages

On the scalar arcs write the centers as $`b_i/D_i`$ reduced and the actual preimages near $`\theta`$ as $`c_i/q_i`$, with $`q_i\le a_i D_i`$. Thus

```math
D_i\le N^{\rho_i},\qquad
\|\theta-c_i/q_i\|\le N^\eta Q_i/(N h_i H a_i),\qquad
|Z_i|\lesssim N/D_i.
```

Work on dyadic bands $`D_i\asymp A_i`$.

For any pair $`i,j`$ we claim

```math
\int\big(|Z_i Z_j|\mathbf1_{c_i/q_i\ne c_j/q_j}\big)
  \lesssim N^{2\eta} A_i A_j/N^2. \tag{6}
```

All fractions are taken modulo one. Write $`l=\operatorname{lcm}(a_i,a_j)`$, $`d_i=l/a_i`$, $`d_j=l/a_j`$. Conditional on $`x=l\theta`$, the scalar angles $`\beta_i,\beta_j`$ are independent uniform lifts of $`x`$ under $`d_i,d_j`$, respectively. Project the centers to

```math
l c_i/q_i=d_i b_i/D_i,\qquad l c_j/q_j=d_j b_j/D_j.
```

Each is within $`W_i=d_i N^\eta Q_i/(N h_i H)`$ or the corresponding $`W_j`$ of $`x`$. Both widths tend to zero by a power. Unequal original preimages give distinct projected centers, since equal projections would require their distance to be at least $`1/l`$, but the two errors total at most $`(W_i+W_j)/l`$.

Fix $`g_i=(D_i,d_i)`$ and $`g_j=(D_j,d_j)`$ at subpower cost. For given denominators the projected fractions have denominators $`r_i=D_i/g_i`$ and $`r_j=D_j/g_j`$. Each reduced projected fraction has at most $`g_i`$ original scalar fractions in its role, each allowing at most one lift above $`x`$. The conditional mean contribution per projected fraction in that role is thus bounded up to subpowers by

```math
\frac{N g_i}{d_i D_i}=\frac{N}{d_i r_i}.
```

The number of distinct pairs of projected centers at distance at most $`W_i+W_j`$ is $`O(r_i r_j(W_i+W_j))`$. Indeed the nonzero scaled difference is divisible by $`(r_i,r_j)`$ and each value allows at most that many pairs. Their intervals intersect for length at most $`2\min(W_i,W_j)`$. Multiplying by both conditional bounds and integrating gives at most

```math
\lesssim N^2\frac{W_i W_j}{d_i d_j}
  \lesssim N^{2\eta}/N^2
```

for each $`r_i,r_j`$. There are $`O(A_i A_j)`$ choices, proving (6).

In (5) suppose that the two displayed preimages are different. Expand $`G_1=Z_1+U_1^0`$ just on this region. For $`U_1^0`$ use (4) and (6) on the pair $`2,3`$. The cost is

```math
\lesssim N^{.73+2\eta+.58+.58-2}.
```

When $`Z_1`$ occurs its preimage differs from at least one other preimage. Use (6) for this unequal pair and bound the remaining factor by $`\lesssim N`$. The cost is

```math
\lesssim N^{1+2\eta+.28+.58-2}.
```

Both bounds save powers uniformly. Thus in (5) we need only the terms for which the preimages at positions $`2,3`$ are equal. The factor $`G_1`$ remains unrestricted there.

## 6. Equal preimages

Fix labels on the primitive support, leaving aside $`N^{-3}\prod_i f_i(v_i)`$ and the prime weight $`b_\pi`$. Put

```math
W_1=\pi v_1,\qquad W_2=v_2,\qquad W_3=v_3,
  \quad D=(v_2,v_3),\quad G_\pi=(W_1,D).
```

At a common preimage $`c/q`$ in lowest terms the scalar denominator in each required role $`i=2,3`$ is $`q/(q,a_i)`$, and the central label divisibility there is precisely $`q\mid v_i`$. Thus $`q\mid D`$. Write

```math
z=NH^2(\theta-c/q),\qquad
T_i=Q_i H/(a_i h_i),\qquad T_*=\min_i T_i.
```

The two strips require $`|z|\le N^\eta\min(T_2,T_3)`$, independently of the numerator $`c`$. Here $`\min(T_2,T_3)`$ is comparable to $`T_*`$ by dyadic selection and all these minima are of subpower size. From the normalization in (5) and $`d\theta=dz/(NH^2)`$ each of the three multiplier sums now carries $`1/H`$.

For each $`q\mid D`$ passing the denominator tests the sum over $`c`$ at the first multiplier $`n`$ gives a Ramanujan sum of magnitude at most $`(q,nW_1)`$. Its average over the full initial positive interval of length $`O(H/(Q_1\pi))`$ is $`\lesssim(q,W_1)\le G_\pi`$, by summing multiples of divisors. There are subpower many choices of $`q`$. Bounding the other two multiplier counts by $`O(H/Q_i)`$ gives the integrated absolute bound

```math
\lesssim N^\eta G_\pi/\pi. \tag{7}
```

By primitivity $`G_\pi=1`$ unless both $`v_2,v_3`$ are divisible by $`\pi`$, when it equals $`\pi`$. Each of the two positions has $`\lesssim N/\pi`$ such labels since its step is coprime to $`\pi`$. Therefore all exceptions cost $`\lesssim N^\eta/P`$ after restoring the weights and summing (7). The continuum expression at these labels, before the factor $`1/\pi`$, is

```math
\Xi=\frac1{\prod_i Q_i}\int_{\mathbb R}
\prod_i \left(\int_0^\infty
  \phi_i(y)e(\sigma_i z x_i y/Q_i)\,dy\right) dz
```

by Fourier inversion on the plane. It is $`\lesssim1`$ by rapid decay, so the corresponding exceptions there also cost a negative power.

For the rest we may discard $`D>N^{.1}`$ in both terms by (7) with $`G_\pi=1`$ and the following count. For each $`v_2`$ the divisor $`D`$ requires $`D/(D,a_3)\mid u_3`$. If this quotient exceeds $`N^{.04}`$ it allows $`\lesssim N^{.96}`$ choices per divisor. Otherwise a divisor of $`a_3`$ larger than $`N^{.06}`$ divides $`a_2u_2`$, giving $`\lesssim N^{.94}`$ choices of $`u_2`$ per such divisor since $`(a_2,a_3)\lesssim1`$. Both divisor counts are subpower.

Now every $`q\mid D`$ passes the two scalar denominator cutoffs. At each $`z`$ in the common strips, summing over all reduced numerators at all these divisors gives

```math
\sum_{l\bmod D} e(\sigma_1 n W_1 l/D)
  =D\mathbf1_{D\mid n}
```

since $`G_\pi=1`$. Thus the effective lengths are $`H/(Q_1\pi D)`$ and $`H/Q_i`$ for $`i=2,3`$, all at least $`N^{.8}`$ eventually. The real frequencies $`z x_i/Q_i`$ are $`O(N^\eta)`$ throughout these strips. Poisson summation replaces each normalized multiplier sum by its real integral with arbitrary power accuracy. Extend the $`z`$ integral to the line by rapid decay at a position attaining $`T_*`$. The result is exactly $`\Xi/\pi`$ up to arbitrary power errors, as the numerator sum compensates the factor $`D`$ in the length and only the factor $`1/\pi`$ remains. Restoring the weights proves (1) on the selected piece, the required contradiction.
