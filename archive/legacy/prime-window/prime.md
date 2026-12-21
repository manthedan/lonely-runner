# A path count for many prime divisors

[Main results and proof index](README.md)

Fix a role as in [Two passes](../below-four/paths.md#1-statement). Here

```math
P\to\infty,\qquad N\ge P^{2.98},\qquad P^{\sigma_0}\le H\le P,
  \qquad H/P\le h\le H,\qquad 1\le Q\le H
```

with fixed $`\sigma_0>0`$. Write $`Y=Nh,\ M=H/Q,\ Z=YM`$. We use the same divisor bound on the labels as there and at most $`\mu N`$ labels, $`P^{-5}\le\mu\le1`$. Use any subset $`\mathcal D`$ of the primes in $`[D,2D]`$ and the multiplier sum

```math
\begin{aligned}
  F(t)&=N^{-1}\sum_{Y/2<v\le Y} f(v)\,\mathrm e(vt),\\
  B(\theta)&=\frac1H\sum_{m\ge1}
    \psi(m/M) F(m\theta)\sum_{d\in\mathcal D}\mathbf 1_{d\mid m}
    =\frac1D\sum_{d\in\mathcal D} A_{d/D}(d\theta),\\
  A_s(t)&=\frac D H\sum_{n\ge1}\psi(s nD/M)F(nt).
\end{aligned} \tag{1}
```

Here $`\mathrm e(x)=\exp(2\pi i x)`$, the weights $`f`$ are subpower bounded, and $`\psi`$ is a smooth test in a bounded family supported in a fixed compact subinterval of $`(0,\infty)`$. Either sign in the exponent is allowed. We write $`\lesssim`$ for upper bounds up to $`H^{o(1)}`$, $`\gtrsim`$ for lower bounds with the same convention, and pass to subsequences for limits of logarithms to base $`H`$.

## 1. Extraction at the small amplitude end

Suppose

```math
\log_H(D,Q,H/h,\mu,\delta)\to(\gamma,z,\rho,-y,-p),\qquad
0<\gamma\le1/20,\qquad 0\le1-p\le\gamma/100.
```

Consider a measurable set $`E`$ of angles where $`|B|\asymp\delta`$ and

```math
N H^2 |E|\delta^3\gtrsim\mu. \tag{2}
```

Let $`j=\lceil 7/(4\gamma)\rceil`$. We have the following alternative, keeping a subset of $`E`$ satisfying (2) in either case.

1. At each retained angle there is a prime $`d\in\mathcal D`$ with

```math
|A_{d/D}(d\theta)|\gtrsim D\delta. \tag{3}
```

2. To each retained angle we can assign a reduced fraction $`a/q`$ with $`\max(1,Z\|\theta-a/q\|)`$ in a common dyadic band of size $`U`$. The denominators used satisfy

```math
\sum_q q U\lesssim H^{3p-y-z-\rho+j(1-p-z)}
  \le H^{3-y-z-\rho+0.018}. \tag{4}
```

The assignment can be constant on the retained part of each cell in a partition into intervals of length comparable to $`1/Z`$ and at most $`1/(10Z)`$.

The proof works with the prime labels themselves. In particular we never divide the weight of a path by a power to enforce equality of two independently chosen primes. When two paths share a sufficiently long segment, the assignments on that segment agree by divisibility.

## 2. The shorter multiplier sums

By Parseval and divisor counting,

```math
NH^2\int |B|^2\lesssim\mu M.
```

Indeed the multiplicity at a given product $`mv`$ is subpower since $`m\ll H`$ splits over the divisors of one fixed representative. Thus $`p\le1-z`$, and $`|B|\lesssim\mu/Q`$ also gives $`p\ge y+z`$. By (1) choose a dyadic level $`\lambda`$ with

```math
|A_{d/D}(d\theta)|\asymp\lambda
  \quad\text{for at least }R\text{ primes at each }\theta,
  \qquad R\lambda\gtrsim D\delta \tag{5}
```

on a subset still satisfying (2). We may discard amplitudes below $`H^{-4}`$ before pigeonholing the level and the number of primes. Put $`c=\lim\log_H R`$. If $`c=0`$ this gives (3), so suppose $`c>0`$.

Partition the angles in cells as in §1, retain cells with comparable measures of the chosen level in (5), and take one representative angle per cell. We may restrict to separated cells by a bounded coloring. For their number $`K`$ write

```math
k=\lim\log_H K,\qquad
k_0=3p-y-z-\rho,\qquad k\ge k_0.
```

Indeed the sum of the relative measures in these cells is $`\gtrsim H^{k_0}`$ by (2) and $`Z/(NH^2)=h/(QH)`$. The total number of occupied cells before thinning is polynomial in $`H`$ by separated square sampling of $`B`$ at degree $`O(Z)`$, as in [Sparse §1](../sparse-paths/paths.md#1-keeping-a-positive-share-of-the-level). Thus we can discard cells of sufficiently small fixed inverse-power relative measure before pigeonholing. Keeping $`K H^{-o(1)}`$ of the current cells at any step will suffice.

Use these representatives as left vertices. Put right bins on the circle at spacing comparable to $`D/Z`$. For $`R`$ of the primes in (5) draw an edge from $`\theta`$ to the bin containing $`d\theta`$, with label $`d`$. There is at most one incidence of any given label at a left vertex. Write $`L`$ for the number of occupied right bins. We have

```math
L\lambda^2\lesssim\mu h/Q^2. \tag{6}
```

To see this, choose a witness $`t,s`$ in each bin from (5). Bound $`|A_s(t)|^2`$ at a witness by a constant times

```math
\int_1^2 ( |A_u(t)|^2+|\partial_u A_u(t)|^2 )\,du
```

by the fundamental theorem of calculus and Cauchy. Each test in this integral has degree $`O(Z/D)`$ in $`t`$, and its squared integral in $`t`$ is $`\lesssim \mu D/(NHQ)`$ by the same divisor bound. Apply separated square sampling on the witnesses, using boundedly many colors, and then integrate in $`u`$. This proves (6).

## 3. Degree product and primes along a walk

There are $`KR`$ edges. Keep a dyadic level $`T`$ of right degrees and a dyadic level $`T_0`$ of the multiplicity of the given prime at the right end of an edge, retaining $`\gtrsim KR`$ edges. Both quantities refer to the original graph. At fixed incident right bin, $`d\theta`$ lies in an interval of width $`O(D/Z)`$, so for a given prime label $`d`$ its multiplicity is $`O(D)`$ by left separation and the $`d`$ branches. In particular these levels are polynomially bounded. By (5)–(6),

```math
RT\gtrsim K R^2/L\gtrsim K D^2\delta^2 Q^2/(\mu h).
```

Write

```math
b=\lim\log_H(RT)\ge2\gamma-(1-p-z)+(k-k_0),\qquad
d_* = k+j(2\gamma-b).
```

Then

```math
d_*\le k_0+j(1-p-z)\le 3-y-z-\rho+0.018. \tag{7}
```

In particular $`T\gtrsim H^{\gamma-(1-p-z)}`$ since $`R\le2D`$. With $`X=D^j`$ the following power gaps will be used:

```math
\begin{gathered}
j\gamma\in[1.75,1.8],\qquad jb-k=2j\gamma-d_*>0,\\
X^2/Z\to0,\qquad X^3/Z=o(H^{jb-k}),\qquad
H^{2d_*}/Z=o(D^{j-1}).
\end{gathered} \tag{8}
```

Indeed $`Z\ge H^{4.98-\rho-z-o(1)}`$ and also $`Z\ge H^{3.98-z-o(1)}`$ since $`h\ge H/P`$. For the second ratio involving $`Z`$ use $`j\gamma+d_*\le4.818-z-\rho`$. For the last one use $`2d_*-4.98+\rho+z\le1.056`$ and $`(j-1)\gamma\ge1.7`$.

We first exclude $`\lim\log_H(T_0/T)=0`$. Suppose this holds. Split each right bin into one vertex per prime contributing to it. Before any further pruning, these right vertices have degrees comparable to $`T_0`$. Run the following walk from the left side with initial probability proportional to degree. At each step choose an incident edge uniformly, visiting alternately the two sides. The distribution on either side is always proportional to degree, and at each step the traversed edge is uniform. This follows by direct summation, also for a multigraph.

Take $`j`$ pairs of steps, each pair going from left to right to left. With probability tending to one all visited left vertices have degree $`\gtrsim R`$. In fact there are at most $`K`$ left vertices and the total left degree is $`\gtrsim KR`$, so take the subpower factor in the threshold sufficiently small. At a left vertex of this degree the next prime avoids all previously used primes with probability tending to one, since $`c>0`$. As both edges of pair $`i`$ use the same prime $`d_i`$, its left endpoints satisfy

```math
\theta_{i-1}-\theta_i=n_i/d_i+O(1/Z)
```

for an integer $`n_i`$. With probability tending to one $`n_i`$ is nonzero modulo $`d_i`$, as only boundedly many possible next left vertices are within $`O(1/Z)`$ of the previous one on the circle, and $`T_0`$ grows by a power. Thus the endpoint difference modulo one is within $`O_j(1/Z)`$ of a reduced fraction of denominator $`\prod_i d_i`$. It is unique by $`X^2/Z=o(1)`$. This gives only $`O_j(1)`$ possible walks per pair of left endpoints. Indeed factor this denominator and choose the prime order. Reduction after clearing denominators recovers $`n_i\bmod d_i`$. Separation bounds the choices for every intermediate left vertex, and a left vertex with a prescribed prime determines the right incidence.

Every such walk satisfying the degree thresholds has probability $`\lesssim1/(K(RT)^j)`$ by the initial edge distribution and successive uniform choices. Therefore all these walks together have probability $`\lesssim H^{k-jb}=o(1)`$, a contradiction.

Henceforth the multiplicity $`T_0`$ saves a fixed power against $`T`$. Use the walk on the retained graph **without** splitting the right bins. For any fixed number of steps, with probability tending to one we have both degree thresholds $`\gtrsim R`$ on the left and $`\gtrsim T`$ on the right. For the latter use the upper bound $`O(KR/T)`$ on the number of right vertices in the degree band.
At any left vertex of sufficient degree, a prescribed bounded list of primes costs a vanishing probability in the next choice. This now holds also on the right by the multiplicity bound. In particular we may require all primes distinct with probability tending to one, and may avoid all prime factors of any fixed polynomial-sized positive integer specified at the start. Indeed it has only a bounded number of prime factors in $`[D,2D]`$. All assertions hold also on reversing a walk since a walk started with degree probabilities is reversible, with the sides interchanged when the number of steps is odd.

## 4. Assignments on one window of a walk

Fix representatives in $`[0,1)`$ for the left angles. Take $`j`$ pairs of steps in the last graph satisfying the degree thresholds and using distinct primes. Put $`a_i,b_i`$ for the primes on pair $`i`$ in order, and use the unique nearest integer $`n_i`$ so that

```math
a_i\theta_{i-1}-b_i\theta_i=n_i+O(D/Z).
```

Hence

```math
A\theta_0-V\theta_j=n+O_j(X/Z),\qquad
A=\prod_i a_i,\quad V=\prod_i b_i,\quad (A,V)=1 \tag{9}
```

with $`n`$ the integer obtained by composing the displayed equations. At prescribed endpoints each triple $`(A,V,n)`$ allows boundedly many walks. Indeed factor $`A,V`$ and fix the orders. Follow exact inverse branches starting at $`\theta_0`$, using the same $`n_i`$ as the walk. These exact values differ from the actual ones by $`O_j(1/Z)`$ and the last is determined by (9) with zero error. At any intermediate time $`i`$ the exact value $`s_i`$ satisfies

```math
(\prod_{k\le i} b_k)s_i\equiv(\prod_{k\le i} a_k)\theta_0\bmod1,\qquad
(\prod_{k>i} a_k)s_i\equiv(\prod_{k>i} b_k)s_j\bmod1.
```

Since the two coefficients on the left are coprime, this determines the value modulo one. Separation and uniqueness of the prime label at a left vertex finish the count. Also each slope $`A/V`$ determines the triple by coprimality and (9).

For an ordered endpoint pair let $`J`$ count these triples. The probability of using this pair in a walk satisfying our conditions is

```math
\lesssim J/(K(RT)^j). \tag{10}
```

Indeed each walk costs $`\lesssim 1/(K(RT)^j)`$ as before. If the triples have rank three then $`J\ll_j X^3/Z`$, by the parallelepiped bound in [Sparse §3](../sparse-paths/paths.md#3-the-rank-and-the-length). By (8), even after summing (10) over all $`K^2`$ endpoint pairs, these have probability tending to zero. Likewise we may insist, with probability tending to one, on $`J\gtrsim H^{jb-k}`$, taking the subpower factor in the threshold sufficiently small. Thus rank two holds with this probability, as different slopes exclude rank one.

At such a pair use the rank-two solution in [Sparse §4](../sparse-paths/paths.md#4-the-two-rational-endpoints). Solving two of the equations of (9) exactly gives unique rational endpoints $`s_0,s_j`$ solving them all. For some positive integer $`\Delta`$,

```math
\Delta s_0,\Delta s_j\in\mathbb Z,\qquad
\Delta\ll_j X^2/J,\qquad
|s_i-\theta_i|\ll_j X^2/(J\Delta Z)\quad(i=0,j). \tag{11}
```

Indeed $`\Delta`$ is the absolute determinant of two coefficient pairs selected by ordering the collinear points of slope and normalized error in that proof. Propagate along this walk using the exact equations

```math
a_i s_{i-1}-b_i s_i=n_i.
```

All the resulting $`s_i`$ have denominator dividing $`\Delta`$, by the same coprime coefficients used to recover the intermediate values above, now with rational endpoints. The error in (11) holds also at these intermediate times by the bounded ratios $`a_i/b_i`$ and the step errors. In particular

```math
\Delta\lesssim H^{d_*},\qquad
\Delta |s_i-\theta_i|\lesssim H^{d_*}/Z. \tag{12}
```

We call any such walk a good window. Its rational assignments are unchanged by reversal, since all the equations and degree restrictions reverse.

## 5. Agreement on overlapping windows

Take a stationary walk of $`2j`$ pairs of steps. With probability tending to one, **all** consecutive windows of $`j`$ pairs are good by the preceding probability bounds and a union bound. Consider two successive windows. For the left vertices of their overlap let $`s_i,\widetilde s_i`$ denote the two sets of assignments, with common denominators $`\Delta,\widetilde\Delta`$ respectively. Number the shared pairs from 1 through $`j-1`$. The integers in their step equations are identical, so

```math
\left(\prod_{i=1}^{j-1}a_i\right)\Delta\widetilde\Delta
(s_0-\widetilde s_0)
  =\left(\prod_{i=1}^{j-1}b_i\right)\Delta\widetilde\Delta
(s_{j-1}-\widetilde s_{j-1}).
```

Thus the integer $`\Delta\widetilde\Delta(s_0-\widetilde s_0)`$ is a multiple of $`\prod_{i=1}^{j-1}b_i`$. Its size is $`\lesssim H^{2d_*}/Z`$ by (12), so it vanishes by (8). Both assignments agree on the entire overlap by the step equations.

Conditional on the middle left vertex, the reversed first half and the forward second half are independent walks from it with identical laws. The two assignments there agree with probability tending to one, counting any bad window as failure. If $`\pi_i`$ is the degree probability of vertex $`i`$ and $`p_i(r)`$ is the probability that a walk of $`j`$ pairs from it is good and assigns $`r`$ at its start, this says

```math
1-o(1)=\sum_i\pi_i\sum_r p_i(r)^2
  \le\sum_i\pi_i\max_r p_i(r).
```

Fix a maximizing assignment at each vertex. Thus with probability tending to one a good window uses the fixed assignments at **both** endpoints, by reversal and the union bound. At vertices where all probabilities vanish assign zero provisionally.

## 6. Summing the denominators

Keep windows using these assignments. Write $`q_i`$ for the reduced denominator at an endpoint. We may require $`(A,q_0)=1`$ and $`(V,q_j)=1`$ with probability tending to one, by the prime avoidance of §3 from each end and the polynomial bound (12). Since $`A s_0-Vs_j=n`$, this gives $`q_0=q_j`$.

Take starting vertices whose conditional probability for the retained windows is at least $`1/2`$. Each vertex has degree at most $`R`$ and there are $`\gtrsim KR`$ edges. Thus there are $`\gtrsim K`$ such vertices, and each has unconditional starting probability $`\gtrsim1/K`$ by its degree threshold. Keep $`\gtrsim K`$ of them with a common dyadic band $`U`$ for $`\max(1,Z|s_0-\theta_0|)`$. This quantity varies by at most a bounded factor within the original cell by (12) and its width. A final dyadic refinement on the original angles costs only a bounded factor of measure.

For each distinct denominator $`q`$ used, take one such starting vertex. Every retained terminal pair there satisfies $`q U\ll_j X^2/J`$ by (11), since $`q\mid\Delta`$. The total probability for this start is $`\gtrsim1/K`$, while the probability per endpoint pair is $`\lesssim X^2/(q U K(RT)^j)`$ by (10). Hence there are $`\gtrsim q U(RT)^j/X^2`$ distinct terminal vertices. These sets are disjoint across the distinct denominators. Summing gives

```math
\sum_q q U\lesssim K X^2/(RT)^j
  \lesssim H^{d_*}.
```

By (7) this proves (4) and the extraction.
