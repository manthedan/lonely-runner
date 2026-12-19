# Prime factors of the long coefficients

[Main results and proof index](README.md)

Work toward [Theorem 2](README.md#2-the-remaining-scale). We use the [multiplier construction of the dual sieve](../slope-dual/geometry.md#3-displacements-and-common-lifts) with the new [small-relation cut](central.md#1-the-cut). The coefficients of a reduced dual basis can now be very large compared with $`X`$. We prove that the gcd on the long axes has few prime factors **through $`X`$**, which will suffice.

## 1. Setup and assertion

Use $`s=d+1`$ and choose $`0<\alpha<\kappa/(20s)`$ with $`\kappa=1/(100d)`$. At a pair $`v>w`$ write

```math
v=r a,\quad w=r c,\quad (a,c)=1,\quad
H=a/(qN),\qquad D=c m_v-a m_w.
```

Here $`r=(v,w)\le X^{o(1)}`$ off the exceptional pairs of [the central cut](central.md). Use sign reversal and the displacement cut to assume $`\varepsilon H\le D\le2H`$ with fixed small $`\varepsilon>0`$. Factor $`D=P E`$, where $`P`$ is the part on primes of $`r`$. We may take $`P\le X^{o(1)}`$ as in the cited multiplier construction. Write

```math
\theta=s_0/v,\quad c s_0=P+a t_0,\qquad
m_v=E s_0,\quad m_w=E t_0
```

with the common real lift of time there.

Use the lattice

```math
\Gamma=\{(B J,U(z\theta-n)):J\in\mathbb Z^d,\ n\in\mathbb Z,
\ z=b J\},\qquad U=a/P.
```

The [bounded map $`D_t`$](../slope-dual/geometry.md#4-a-lattice-for-all-the-multipliers) into $`\mathcal L(t)`$ preserves the horizontal component and sends the last coordinate to $`qN(zt-E n)`$. Choose the reduced basis $`f_i`$ of $`\Gamma^*`$ of lengths $`1/T_i`$ in increasing order and write $`g_i`$ for the paired basis of $`\Gamma`$, with $`\|g_i\|\ll_s T_i`$. Denote the vertical integer of $`f_i`$ by $`c_i`$, so its last coordinate is $`c_i/U`$. Then

```math
(0,U)=\sum_{i=1}^s c_i g_i. \tag{1}
```

Call $`i`$ long when $`T_i\ge X^\alpha`$ and short otherwise. There is at least one long axis since $`\prod T_i\asymp U/N=X^{1+o(1)}`$ at fixed $`q`$. Each long $`c_i`$ is nonzero because a nonzero dual vector of zero vertical coordinate has length tending to infinity by the shrinking basis $`B`$. Put

```math
C_*=\gcd_{i\ \mathrm{long}} c_i>0.
```

**Claim.** At each fixed $`q`$ we may impose, with vanishing loss in the capped pair mass,

```math
\omega_X(C_*)=\#\{p\le X:p\mid C_*\}\le(\log X)^2. \tag{2}
```

The proof is at uniform time before summing over any pairs or lifts. All powers $`X^{O(1)}`$ below have fixed exponents. We use $`X^A=o(N)`$ for every fixed $`A>0`$.

## 2. Reducing the rank to at most two

If there are no short axes then $`C_*=1`$ by (1) since the vertical vector is primitive. On the short axes write

```math
g_i=(B J_i,U(z_i\theta-n_i)),\qquad z_i=b J_i.
```

Each $`p\mid C_*`$ gives, by (1),

```math
\sum_{i\ \mathrm{short}}c_i J_i=0,\qquad
\sum_{i\ \mathrm{short}}c_i n_i=-1
  \quad\bmod p. \tag{3}
```

The short span projects injectively to horizontal space over the reals since (1) has a nonzero long coefficient. By [the two-coefficient identities](../slope-flags/quotient.md#1-two-integer-coefficients) at $`e=1`$ put

```math
A_i=r c n_i-t_0 z_i,\qquad B_i'=s_0 z_i-r a n_i.
```

Then

```math
rP z_i=A_i v+B'_i w,\qquad
|A_i|+|B'_i|\ll rP X^\alpha\le X^{O(1)}.
```

These bounds follow also from $`|B_i'|=|v(z_i\theta-n_i)|`$ and $`|z_i|\ll M X^\alpha`$. The map from $`(z_i,n_i)`$ to these pairs is invertible over the rationals since $`c s_0-a t_0=P\ne0`$.

Let $`h_0\in\{0,1,2\}`$ be the rank of the pairs $`(A_i,B'_i)`$. If zero then all $`n_i=0`$ and $`C_*=1`$ by (3). Otherwise select $`h_0`$ rows with a nonzero minor $`\Delta`$, of size at most $`X^{O(1)}`$. By Cramer's rule replace each remaining row of short basis vectors by an integer combination killing both its coefficients, multiplying the row by $`\Delta`$ before subtracting the combination of selected rows. The new vectors have length $`X^{O(1)}`$ and the row change is invertible modulo every prime outside $`\Delta`$. All replaced vectors have speed and $`\Gamma`$ numerator zero. Each selected vector has nonzero speed since zero speed would force $`n_i=0`$ by $`U\gg N X^{1-o(1)}`$. In the case of two selected vectors, their actual centers $`E n_i/z_i`$ are distinct by independence of the pairs. They also differ modulo one since each lies within $`O(X^{O(1)}/N)`$ of the common real lift of time.

Let $`K_0`$ be the real span of the horizontal projections of the replaced vectors, allowing the zero space. Its lattice in $`B\mathbb Z^d`$ lies in the horizontal kernel and has a spanning set of length $`X^{O(1)}`$. Let $`\pi`$ project orthogonally to $`K_0^\perp`$. As in [the quotient bound](../slope-flags/quotient.md#3-the-horizontal-quotient),

```math
\Lambda=\pi B\mathbb Z^d,\qquad
\det\Lambda\ge (N X^{O(1)})^{-1}.
```

There are only $`X^{O(1)}`$ possible $`K_0`$ since the kernel lattice has shortest length at least one eventually. The same packing gives $`X^{O(1)}`$ lifts per projected point in the size range in use.

The projections of the selected horizontal vectors are independent over the reals, by the injectivity of the short projection and the invertible row change in characteristic zero. For each $`p\mid C_*`$ with $`p\nmid\Delta`$ they are dependent modulo $`p\Lambda`$. Indeed express the combination (3) in the changed basis modulo $`p`$. The selected coefficients cannot all be zero due to the nonzero numerator in (3), and projecting kills all replaced vectors. In particular, for any nonzero $`h_0`$-row minor $`D_0`$ of the selected projected coordinates in a lattice basis,

```math
\omega_X(C_*)\le \omega_X(\Delta)
  +\omega_X(D_0). \tag{4}
```

The first term is $`O(\log X)`$.

## 3. A box estimate for small prime factors of minors

In a reduced basis of $`\Lambda`$ of lengths $`\rho_j`$, all selected coordinates in position $`j`$ are in $`[-L_j,L_j]`$ with $`L_j=X^{O(1)}/\rho_j\ge1`$ and $`\prod_j L_j\le N X^{O(1)}`$. Indeed the selected vectors have length at most a fixed power of $`X`$, the determinant has the lower bound above, and the projected original basis spans with lengths tending to zero. Use one such enlarged box for each $`K_0`$.

In a box of $`h_0`$ columns with these bounds on row $`j`$, the fraction of tuples for which a specified nonzero minor $`D_0`$ of order $`h_0`$ satisfies

```math
\omega_X(D_0)>(\log X)^2/2
```

is at most $`\exp(-c_1(\log X)^2)`$ for some absolute $`c_1>0`$ and large $`X`$. For order one use the estimate $`\mathbb E 2^{\omega_X(n)}\ll1+\log X`$ for a uniform integer in any initial interval, as in [the projection test](projection.md#2-a-divisibility-test). For order two write the rows as $`(a',b')`$ and $`(c',d')`$ with coordinate bounds $`A\ge B'\ge1`$ respectively, taking integer parts. The second row is nonzero. Let $`g=(c',d')>0`$, $`u=d'/g`$, $`v'=c'/g`$ and $`W=\max(|u|,|v'|)`$. The minor is

```math
g(a'u-b'v').
```

The factor $`g`$ divides a nonzero entry of the second row and pays the scalar exceptional fraction for $`\omega_X(g)>(\log X)^2/4`$. Given the second row, each nonzero value of $`a'u-b'v'`$ lies in $`[-2AW,2AW]`$ with multiplicity $`O(A/W)`$ since the solution lines have primitive step $`(v',u)`$ of maximum entry $`W\le A`$. The same scalar bound thus gives the asserted fraction for $`\omega_X(a'u-b'v')>(\log X)^2/4`$, by summing over values. Combining proves the box estimate.

## 4. Cost at uniform time

Sum over $`K_0`$ and over the bounded number of choices of coordinate minor. If (2) fails, (4) and §3 bound the number of possible projected tuples, including the choices of lifts, by

```math
N^{h_0} X^{O(1)}
\exp(-c_1(\log X)^2).
```

Each lifted tuple requires one actual structural hit or two at distinct centers with phase errors at most $`X^{O(1)}/N`$. This has probability $`O(X^{O(1)}/N^{h_0})`$ by the elementary single-hit or [distinct-center bound](../progressions/coincidence.md), taking absolute speeds. Thus the probability of the necessary event at uniform time tends to zero. Multiplying by the fixed factor $`q^2K^2`$ gives vanishing capped mass. There is no sum over the sparse pair, displacement, basis or particular $`\Delta`$. This proves the claim.
