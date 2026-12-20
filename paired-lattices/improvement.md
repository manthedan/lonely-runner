# The equality case in candidate pairing

Use [the two graphs](../finer-rows/graphs.md#3-one-system-of-two-primes) and [the four-step count](../finer-rows/counts.md#2-mixed-four-step-paths), allowing limiting exponents with $`\beta_0=.30`$. Assume a uniform power gap in the exclusion at (13). We use (15)–(17), $`\theta\ge1`$, $`\rho\ge1/2`$, allowing $`\omega=1/2`$ and uniform subpower losses.

The following conditions are necessary.

```math
\begin{gathered}
\beta=.30,\quad k=s=3,\quad t=c=.25,\quad E=.05,\quad
\sigma=D=e=0,\\
\theta=1,\quad j=\rho=.5,\quad l=.70,\quad r=2.30.
\end{gathered} \tag{E1}
```

In addition the groups of legs $`(p,z)`$ of [High degree §3](../finer-rows/dense.md#3-the-common-residues) can be taken of size $`P^{a+o(1)}`$ at some $`0<a\le1/2`$, retaining the full exponent of the leg count at $`\gtrsim P^s`$ middle vertices.

## 1. An extra unrestricted edge

As in [the pairing lemma](../finer-rows/pairing.md), take $`\gtrsim P^s`$ middle vertices with $`\gtrsim P^{2J}`$ paths each, and at each such vertex a common band of $`P^m`$ candidates up to subpowers, each matching $`\asymp_*P^{J-\tau}`$ legs. Take the band according to the count of actual assigned paths as in [High degree §3](../finer-rows/dense.md#3-the-common-residues), choosing one matching candidate for each path before taking the bands. In particular

```math
0<\tau,\qquad 2\tau\le m\le\tau+1/2, \tag{E2}
```

since $`\tau=0`$ already gives the prohibited assignments. If $`W^2/T`$ saves a fixed power against $`P^{1.50}`$, we have the same contradiction by the pairing lemma with a smaller $`\omega`$, so we must have $`W^2/T\asymp_* P^{1.50}`$.

Suppose first that $`\rho>\tau`$. Count all the matches of the chosen candidates as in (A)–(C) of the pairing argument. Retain (C) by the same cancellation bound, and require the value $`y=qx-I`$ at each incidence to match $`\gtrsim P^{\rho-\tau}`$ unrestricted edges there. Indeed there are at most $`\lesssim P^{s+j+m}`$ choices of the selected edge and candidate, so a sufficiently small subpower fraction of that threshold loses little against (A).

Fix the first unrestricted edge with its label $`p`$. Each resulting value $`y`$ also matches $`\gtrsim P^{2(\rho-\tau)}`$ ordered pairs of further unrestricted edges with labels $`p',p''`$, requiring all three primes distinct. This uses the subpower multiplicity of matches at one label. Conversely the three edges allow at most one $`y`$. Two distinct rationals satisfying (B) at these three primes have cross determinant divisible by $`p p' p''`$, but of absolute size at most

```math
\lesssim W^2/X\lesssim P^{5/2}.
```

The number of values $`y`$ at this fixed unrestricted edge is therefore $`\lesssim P^{2\tau}`$.

The pairing calculation of §3 there now gives

```math
\theta+2(m-\tau)\le4\tau.
```

In view of (E2) and $`\theta\ge1`$ this forces $`\theta=1,\ \tau=1/2,\ m=1`$.

There are $`\lesssim P^{s+j-\theta+\rho}`$ unrestricted edges in all. By (A), some one of them, at a right vertex $`v`$ with label $`p`$ and branch $`J_p`$, occurs in $`\gtrsim P^{\theta+m-\tau}=P^{3/2}`$ retained incidences. Take the lattice and parallelogram

```math
\Lambda=\{(c,a)\in\mathbb Z^2:a+J_p c\equiv0\bmod p\},\qquad
B=\{(c,a): |c|\le C W,\ |a-cv|\le C W/X\}
```

for sufficiently large $`C\lesssim1`$. Thus $`|B|/\det\Lambda\lesssim W^2/(pX)\lesssim P^{3/2}`$. The reduced fractions $`y=a/c`$ give at most $`\lesssim P^{2\tau}=P`$ vectors there, primitive in $`\Lambda`$, one per direction. Each selected edge at $`v`$ with label $`q\ne p`$ gives the sublattice $`a+I c\equiv0\bmod q`$ of index $`q`$ in $`\Lambda`$. There are $`\lesssim P`$ of these, and each is used by only subpower many edges by the fixed-branch condition and the branch size. At fixed leg different candidates give different $`y`$. Hence we have (L2), impossible by [the prime-index lattice lemma](lattices.md).

## 2. Groups at the middle

It remains that $`\rho\le\tau`$. This requires $`\rho=\tau=1/2`$ and $`m=1`$ by (E2). Recall

```math
W^2/T\lesssim P^{8-2g-k-3+\beta},\qquad
g=2(l+\theta)-s\ge4-2\beta-k.
```

The resulting exponent bound $`k-3+5\beta\le1.50`$ can only be an equality at $`\beta=.30,\ k=s=3`$ and $`l+\theta=1.70`$, using $`k\le2+(3-\beta)/(3-.30)`$. Since $`\rho=t-\sigma+c+D\ge 2t\ge1/2`$, we have $`t=.25,\ c=t+\sigma,\ D=e=0`$, and $`\sigma=0`$ by (5). Now (8), (11), (14) and (15) give all of (E1).

At each retained middle vertex take $`\gtrsim P^J`$ first legs each participating in $`\gtrsim P^J`$ of the assigned paths in this band. This is possible by their full count and the upper bound per leg. Every such first leg matches $`\gtrsim P^{1/2}`$ candidates of the band, by the bound $`P^{J-\tau}`$ up to subpowers on the number of second legs per candidate. Group the retained first legs by $`(p,z)`$ with $`z=(I-J_p)/q\bmod p`$. Keep a common dyadic group size of exponent $`a`$, retaining $`\gtrsim P^J`$ legs per vertex at $`\gtrsim P^s`$ vertices. The fixed-branch condition gives $`a\le j=1/2`$ as in High degree §3.

If $`a=0`$, at one such vertex $`u`$ there are $`\gtrsim P^J=P`$ groups. Each gives a different prime-index sublattice $`n\equiv bz\bmod p`$ in $`\mathbb Z^2`$, supporting $`\gtrsim P^{1/2}`$ of the $`\lesssim P`$ primitive candidate vectors $`(b,n)`$ in the parallelogram

```math
|b|\le C W,\qquad |n-bu|\le C W/T.
```

Again $`C\lesssim1`$ and the area is $`\lesssim P^{3/2}`$, contradicting [the same lattice lemma](lattices.md). This proves $`a>0`$.
