# A planar sieve at the middle vertex

[Main results](README.md#2-a-graph-lemma) · [Endpoint ranks](paths.md#4-the-remaining-case)

## 1. Nonnegative tests on residue lines

We continue the case $`w>.2`$, so that $`\zeta=0`$. Write $`\mathcal P_d`$ for the projective line on primitive pairs modulo $`d`$ up to units. We only need squarefree moduli with primes $`>H^\theta`$, so $`\mathcal P_d`$ is the product of the projective lines at those primes. Use counting measure for all finite norms.

We deduce a consequence of the [squarefree projective estimate in dimension two](../rough-planes/README.md#1-results). Use $`d\asymp_*D`$ as above with $`D`$ of positive limiting exponent. For each $`d`$ take a nonnegative function $`F_d`$ on $`\mathcal P_d`$ with $`\|F_d\|_1\lesssim1`$. Consider an origin-centered ellipse $`\mathcal B`$ of area $`V`$ with $`V/D^2`$ saving a fixed power. Then for some fixed $`\sigma>0`$,

```math
\sum_{x\in\mathcal B\cap\mathbb Z^2_{\mathrm{prim}}}
  \left(\frac1D\sum_d F_d(x)\right)^2
  \lesssim \frac1D\sum_d\|F_d\|_2^2 + H^{-\sigma}. \tag{23}
```

Here the primitive points are integer pairs of gcd one, and $`F_d`$ is evaluated by reduction.

For the proof expand each function by the product over $`p\mid d`$ of the decompositions into its mean in the $`p`$ coordinate and the complementary mean-zero part. The term indexed by $`r\mid d`$ uses the mean-zero projection exactly at primes dividing $`r`$. It is therefore a primitive function on $`\mathcal P_r`$ in the sense of the cited theorem. Its counting $`1`$-norm there is $`\lesssim r/d`$ by averaging and the triangle inequality at each projection. The number of primes is bounded.

For $`r=d`$ the projection is a contraction in the $`2`$-norm. Apply Theorem 2 of the cited paper on dyadic intervals. It is available with arbitrary fixed exponent loss since $`H^\theta`$ exceeds every fixed power of $`\log H`$. Thus the normalized squared sum costs $`\lesssim D^{-1}\sum_d\|F_d\|_2^2`$. For $`r<d`$, add the contributions from all multiples $`d`$ at fixed $`r`$ first. The combined primitive function has $`1`$-norm $`\lesssim1`$. At $`r\asymp R`$ the same theorem therefore gives a normalized cost

```math
\lesssim (R^2+V)/D^2.
```

The formula also holds at $`r=1`$ by the bound $`O(1+V)`$ on primitive points, using area when the points span a plane and at most two when they lie on a line. Since $`R\lesssim D H^{-\theta}`$ for proper divisors, these costs save powers. Combining by Cauchy over dyadic intervals proves (23).

## 2. Congruences from the middle vertex

Use the paths retained through [Paths §2](paths.md#2-rank-two) with their notation $`u,p_i,v_i,r_i,I_i,J_i`$. We have $`\gtrsim K'(J Z)^2`$ paths. Set $`L=H^\tau`$, so $`Z=P L`$ and the number of edges at each right vertex and label is $`\lesssim L`$. For each path put

```math
u^\circ=\frac{r_1 u_1^\circ+I_1-J_1}{p_1}
  =\frac{r_2 u_2^\circ+I_2-J_2}{p_2} =s_0/e
```

in reduced form with $`e>0`$. The equality follows from (18)–(19) and the exact plane relation. With $`e_i`$ the endpoint denominators, $`m=[e_1,e_2]`$ their least common multiple, write

```math
M_0=m(p_1,p_2).
```

Here $`(p_1,p_2)`$ denotes the gcd. Since $`e\mid m p_i`$ for both indices,

```math
e\mid M_0,\qquad M_0\lesssim W,\qquad
|u-u^\circ|\lesssim W/(M_0 T).
```

The last assertion follows by (19) and the original edge equations. Set

```math
B_i=(M_0/e,r_i^\sharp),\qquad d_i=r_i^\sharp/B_i.
```

The rough parts are squarefree and pairwise coprime. Thus $`B_1 B_2\mid M_0/e`$ and $`d_i`$ is coprime to $`M_0/e`$. Multiplying the equation for $`u^\circ`$ by $`p_i M_0`$ and reducing modulo $`d_i`$ gives

```math
p_i s_0\equiv (I_i-J_i)e\bmod d_i.
```

In particular $`(e,d_i)=1`$ by reduction of $`s_0/e`$ and $`(p_i,d_i)=1`$. Hence

```math
s_0/e\equiv (I_i-J_i)/p_i\bmod d_i. \tag{24}
```

Retain fixed dyadic sizes $`B_i\asymp B_i^*`$ keeping $`\gtrsim K'(J Z)^2`$ paths. Write $`D_i=P/B_i^*`$, so $`d_i\asymp_*D_i`$. At a fixed $`u`$, all primitive vectors $`(s_0,e)`$ used here satisfy

```math
|e|\lesssim W/(B_1^* B_2^*),\qquad
|s_0-e u|\lesssim W/(B_1^* B_2^* T).
```

They lie in an origin-centered ellipse of area

```math
V\lesssim W^2/((B_1^*B_2^*)^2 T).
```

By (22), both $`V/D_i^2`$ save powers.

At least one $`D_i`$ grows by a fixed power after selecting limiting exponents. Suppose instead both are subpower. From $`e_i\mid e r_i`$ and the definition of $`B_{3-i}`$ we have $`e_i\mid M_0/B_{3-i}`$. Also $`B_i\mid e_i`$. Indeed every prime dividing $`B_i`$ occurs to higher order in $`M_0`$ than in $`e`$, with the same order in $`M_0`$ and $`m`$ by coprimality to $`p_1 p_2`$. Its order in $`e_{3-i}`$ is at most that in $`e`$, so its full order in $`m`$ occurs in $`e_i`$.

By (19),

```math
e_i\lesssim W/P,\qquad
e_i|u_i-u_i^\circ|\lesssim W/(P T).
```

These inequalities determine $`u_i^\circ`$ uniquely from its vertex since cross multiplication gives an integer difference $`\lesssim W^2/(P^2 T)`$, which is zero by (22). Now $`r_i^\sharp`$ is the product of a divisor of $`e_i`$ and the subpower $`d_i`$. This leaves subpower choices of the full label $`r_i`$ at each endpoint. This is impossible, since starting at $`u_1`$ we then count at most $`\lesssim K' Z J Z`$ paths and $`J`$ grows by a fixed power.

## 3. Finding the residues

For any modulus $`d\asymp_*D_i`$ as in §1 and each right vertex $`v`$ put

```math
M_{v,d}(h)=\#\{\text{edges at } v\text{ of label }r
\text{ and branch } J_r:\ d\mid r,\ J_r\equiv h\bmod d\}.
```

Uniformly,

```math
\sum_{h\bmod d} M_{v,d}(h)\lesssim L P/D_i
```

by counting multiples and using the bound on multiplicity. For left vertex $`u`$ set, with the label $`p`$ and branch $`I`$ on each indicated edge,

```math
F^{(i)}_{u,d}(c)=\frac{D_i}{J Z}
\sum_{\substack{u\to v\\ (p,d)=1}}
M_{v,d}(I-p c),
  \qquad c\bmod d.
```

Use this as a function on $`\mathcal P_d`$, at the class $`(c,1)`$, zero elsewhere. Its $`1`$-norm is $`\lesssim1`$ by the preceding bound, $`Z=P L`$ and the bound $`\lesssim J`$ on the left degrees. At a primitive vector $`x`$ write

```math
G^{(i)}_u(x)=\frac1{D_i}\sum_d F^{(i)}_{u,d}(x).
```

By (24), each path in the selection of §2 contributes to both of these sums, one leg to each. The product overcounts by ignoring restrictions such as the gcd between the two legs. Consequently, summing over the corresponding ellipses $`\mathcal B_u`$,

```math
K'\lesssim
\sum_u\sum_{x\in\mathcal B_u\cap\mathbb Z^2_{\mathrm{prim}}}
G^{(1)}_u(x)G^{(2)}_u(x).
```

By (23) the inner sum of squares for either factor separately is $`\lesssim1`$. When $`D_i`$ is subpower this follows instead by the point count, since $`V`$ then saves a power. Thus by Cauchy–Schwarz and (23), for an index $`i`$ with $`D_i`$ growing by a power,

```math
\sum_{u,d}\|F^{(i)}_{u,d}\|_2^2\gtrsim K'D_i.
```

Write $`D=D_i`$. For $`\gtrsim K'D`$ pairs $`(u,d)`$ we can choose a residue $`c_u(d)`$ with $`F^{(i)}_{u,d}(c_u(d))\gtrsim1`$, using the $`1`$-norm bound. Thus on $`\gtrsim K' D J`$ incidences of an edge and a modulus,

```math
(p,d)=1,\qquad
M_{v,d}(I-p c_u(d))\gtrsim Z/D.
```

At each $`(v,d)`$ there are subpower choices for the residue argument satisfying this inequality. Keep a most frequent one in these incidences, writing it as $`-c_v(d)`$. Complete both assignments arbitrarily on missing vertex-modulus pairs. We retain $`\gtrsim K'DJ`$ incidences satisfying

```math
(p,d)=1,\qquad p c_u(d)-c_v(d)\equiv I\bmod d. \tag{25}
```

These incidences provide the labels for [the path argument giving exact rational values](digits.md).
