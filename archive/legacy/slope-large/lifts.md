# Averaging over lifts of the first numerator

[Main results and proof index](README.md)

We use the notation of [composite anchors](../slope-palm/composite.md#2-the-lift-of-a-congruence). The second label is free to vary. The aim is a squared bound with cost $`1/p`$ whenever that label forces at least one extra digit of freedom in the inverse first numerator at a prime $`p`$.

## 1. A dual ray estimate

Let $`\mathcal L`$ be a full-rank lattice in $`\mathbb R^d`$ of covolume $`\nu`$, with $`d\ge2`$. Take any hyperplane $`E`$ through zero containing $`d-1`$ independent vectors realizing its first $`d-1`$ minima. For $`D,Z>0`$ we have

```math
\#\{(u,u',\xi,\xi'):\
1\le |u|,|u'|\le D,\ \xi,\xi'\in\mathcal L\setminus E,\
|\xi|,|\xi'|\le Z,\ u\xi=u'\xi'\}
  \ll_d DZ^d/\nu, \tag{1}
```

where $`u,u'`$ are integers.

Indeed all vectors outside $`E`$ have length at least the last minimum $`\lambda_d`$. For lengths $`Y\ge\lambda_d`$ the count in a ball is $`O_d(Y^d/\nu)`$ by the fundamental-domain bound using independent vectors of length at most $`Y`$. Group the primitive lines outside $`E`$ by the dyadic maximum multiplier $`K`$ fitting in the ball of radius $`Z`$. Each such line has a primitive vector of length at most $`Z/K`$ and there are $`O_d((Z/K)^d/\nu)`$ choices. At one line the number of collisions $`u i=u'j`$ with $`1\le i,j\le2K`$ is $`O(D K\log(2K))`$. In fact fixing the reduced pair $`i':j'`$ costs at most $`O(DK/\max(i',j')^2)`$, counting both the common factor and the remaining multiplier. Signs cost a constant. Summing the dyadic ranges proves (1).

## 2. The signed count

Use a fixed anchor $`v`$, a fixed prescribed $`J=(m,v)`$ and

```math
V=v/J,\quad b=aB,\quad \gamma=\gcd(V,b_1,\ldots,b_d),\quad
C_0=V/\gamma,\quad Q=C_0/N,\quad R_0=M/N.
```

Write $`\Lambda=\{Bj:b j\equiv0\bmod V\}`$ with $`\det\Lambda=Q`$. Assume $`\lambda_1(\Lambda)\to\infty`$, $`R_0^{4+\epsilon}\|B\|\ll1`$, $`v\asymp M`$ and $`\|a\|\ll M`$. These are the retained anchors of [the composite argument](../slope-palm/composite.md#2-the-lift-of-a-congruence). We have $`Q\to\infty`$, $`Q\ll R_0`$. As before, each $`\xi\in\Lambda^*`$ induces an index $`\eta_\xi\bmod C_0`$ with

```math
\xi\cdot B j=\eta_\xi(b j/\gamma)/C_0\bmod1.
```

This is a surjective homomorphism to the cyclic group and its kernel is $`B^{-\top}\mathbb Z^d`$, by duality of the lattice inclusion of index $`C_0`$.

Take a prime power $`P=p^k`$ with $`k\ge1`$ dividing $`C_0`$. Put

```math
P_* =p^{k+\nu_p(\gamma)},\qquad A=V/P_*.
```

We assume $`P_*\ll R_0`$. Write $`P_1=p^{\lceil k/2\rceil}`$. Apply §1 to these two lattices,

```math
\Lambda^*,\qquad
\mathcal L_2=\{\xi\in\Lambda^*:P_1\mid\eta_\xi\}.
```

They have covolumes $`1/Q`$ and $`P_1/Q`$. Let $`e_1,e_2`$ be unit normals to their respective hyperplanes in (1).

Use the same smooth nonnegative $`\phi,\psi`$ with nonnegative transforms and support of radius $`A_0`$ as in [the prime case](../slope-palm/anchor.md#2-a-signed-sum). For $`L>2A_0`$ put

```math
T_i f(x)=\tfrac12(f(x+Le_i)+f(x-Le_i)),\qquad
F=(1-T_1)(1-T_2)\phi.
```

Form $`S_v`$ at $`t_0=m/v`$ by summing $`F(x)\psi(z_0)`$ over the nonzero points of the centered lattice. By Poisson summation

```math
S_v\ge-2\phi(0)\psi(0)
```

as the transform of $`F`$ is nonnegative and $`|\phi|\le\phi(0)`$. Only the two individual translations can contribute negatively. The term $`T_1T_2\phi`$ is nonnegative. The transform vanishes on both selected hyperplanes, and decays rapidly uniformly in their choice and in $`L`$.

Write $`r=(m/J)^{-1}\bmod V`$ and view $`S_v`$ as a function of $`r`$. Define

```math
\mathcal S_P(y)=\frac1{P_*}\!
\sum_{\substack{r\bmod V,\ (r,V)=1\\r\equiv y\bmod A}}
S_v(r).
```

For each fixed narrowing prime $`q`$ and $`L`$, all sufficiently large parameters satisfy

```math
\frac1A\sum_{y\bmod A}|\mathcal S_P(y)|^2
  \ll \frac1{qP_1}. \tag{2}
```

The constant is uniform also in $`P,q,L`$ and the good anchors. In particular the saving is the full factor $`1/p`$ for a prime $`P=p`$.

## 3. Proof of the lift bound

By [the Fourier expansion for composite anchors](../slope-palm/composite.md#3-averaging-the-lifted-sum), for unit $`r`$ we have

```math
S_v(r)=\frac1Q\sum_{1\le|u|\le A_0 Q/q}\psi(q u/Q)
\sum_{\xi\in\Lambda^*}\widehat F(\xi)
e(\eta_\xi u r/C_0).
```

Extend the formula on the right to all $`r`$ when averaging. The exclusion of $`u=0`$ here uses the growing shortest length of $`\Lambda`$ for each fixed $`L`$. As in the cited argument we can truncate at $`|\xi|\le R_0^{\epsilon/2}`$ with uniform error $`O(R_0^{-3})`$, enough for (2) since $`P\ll R_0`$.

First average the formula over all lifts of $`y\bmod A`$ with no unit condition. A term survives only if $`P\mid\eta_\xi u`$, since $`C_0\mid A\eta_\xi u`$ is precisely that requirement. The remaining character has value $`e(\eta_\xi u y/C_0)`$ on the quotient. Orthogonality of two such characters in the squared norm forces

```math
u\xi-u'\xi'\in B^{-\top}\mathbb Z^d.
```

Indeed their values on a generator coincide. The truncated left side has size $`O(R_0^{1+\epsilon/2})`$, forcing exact equality to zero.

Split the surviving terms according to $`P_1\mid u`$ or, for the remainder, $`P_1\mid\eta_\xi`$. The latter follows because $`\nu_p(u)\le\lceil k/2\rceil-1`$. Group frequencies into dyadic norms $`Z`$ starting with the unit ball. In the first piece apply (1) on $`\Lambda^*`$ after dividing the two multipliers by $`P_1`$. In the second piece use (1) on $`\mathcal L_2`$ directly. In either case the squared norm on that range is at most

```math
O_H\left(\frac{Z^{-2H}}{Q^2}\frac{Q^2 Z^d}{qP_1}\right)
```

for any fixed decay exponent $`H`$. Sum the norms over these ranges.

Only unit $`y`$ contribute to (2), and if $`p\mid A`$ all their lifts are units. If $`p\nmid A`$, subtract the terms $`r=p r'`$ before restricting to unit $`y`$. The subtracted sum is $`1/p`$ times the average over $`r'\bmod V/p`$ lifting $`y/p\bmod A`$. This changes the character to $`e(p\eta_\xi u r'/C_0)`$ and the survival condition to $`P/p\mid\eta_\xi u`$. Equality of two surviving characters forces

```math
p(u\xi-u'\xi')\in B^{-\top}\mathbb Z^d.
```

The left side is now $`O(R_0^{2+\epsilon/2})`$, again forcing zero. Split into $`(P_1/p)\mid u`$ and the remainder, on which $`P_1\mid\eta_\xi`$ still holds. Applying (1) on the same two lattices costs at most an additional factor $`p`$ in the squared bound, absorbed by $`1/p^2`$ from the prefactor. This proves (2).
