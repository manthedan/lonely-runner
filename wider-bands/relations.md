# Relations and divisibility

[Theorems](README.md) · [Inverse matrix](matrix.md) · [Assembly](assembly.md)

## 1. Geometry and repeated centers

Split each list into finitely many single bands, assigning any overlaps, and the score into the corresponding products. Their product bounds add. Clear the denominators of the three band centers by rescaling $`M`$, then divide out a fixed common factor of the three resulting integers and rescale again. On this product write

```math
v=(x,y,z),\qquad v_i=M u_i+O(MR/N),\qquad
u\in\mathbb Z_{>0}^3,\quad\gcd(u_1,u_2,u_3)=1. \tag{3}
```

All constants may depend on $`u`$ and the fixed size, width and score bounds. Here and throughout $`R=N^{o(1)}`$ and $`R\ge1`$. Put

```math
G=\gcd(x,y,z),\quad D=\max(x,y,z)/G,\quad
w_x=\gcd(y,z)/G
```

with $`w_y,w_z`$ defined cyclically. Let $`n`$ denote the vector of hit numerators.

At a pair $`y,z`$ put $`d=\gcd(y,z)`$ and $`r=(z n_y-y n_z)/d`$. Different centers require $`r\ne0`$. We use the [pair estimates (3)–(4)](../narrow-spread/geometry.md#1-a-pair-at-different-centers),

```math
\begin{gathered}
|r|\le K(y+z)/(Nd),\quad
\Pr(\text{pair at a prescribed }r)\le 2Kd/(N\max(y,z)),\\
\Pr(\text{pair at different centers})\le 4K^2/N^2.
\end{gathered} \tag{4}
```

In a single band with $`O(N)`$ labels,

```math
\frac1N\sum_{v\ne w}\frac1{H(v,w)}=o(1),\qquad
H(v,w)=\max(v,w)/\gcd(v,w). \tag{5}
```

Indeed in [the common neighbor calculation](../narrow-spread/projection.md#1-common-neighbors) on edges of height at most $`JN`$, for $`J`$ fixed, the nonzero numerator differences $`k,l`$ are now $`O_J(R)`$. There are $`N^{o(1)}`$ choices and the integer on the right of the factorization (7) there still has polynomial size. Hence there are $`N^{3/2+o(1)}`$ ordered edges. Distinct labels have $`H\gg N/R`$ and the part above $`JN`$ costs $`O(1/J)`$, giving (5).

We may impose a separate least-speed election within each position, losing $`o(1)`$ of the score. In fact a hit at $`v`$ that loses to $`w<v`$ has $`l=v/\gcd(v,w)`$ dividing its numerator. For any label $`y`$ in another position, the probability of the pair $`v,y`$ at different centers with this restriction is $`O_K(1/(l N^2))`$. To see this, put $`b=\gcd(v,y)`$ and $`e=\gcd(l,v/b)`$. In (4) applied to $`v,y`$ the displacement must be a nonzero multiple of $`e`$, giving at most $`2K(v+y)/(Nbe)`$ values. At each value the numerator at $`v`$ runs through a translate of $`(v/b)j`$ for $`j\bmod b`$. At most $`be/l`$ of the $`b`$ lifts qualify, each of length at most $`2K/(N\max(v,y))`$. This proves the bound. Sum over $`y,v,w`$, using the cap through $`v,y`$ and (5).

At remaining positive scores write

```math
a=\frac{v\times n}{\gcd(v\times n)},\qquad
\lambda=a\cdot u.
```

The gcd denotes the positive gcd of the components. Different centers ensure all three components are nonzero. Delete the scores with $`\lambda=0`$ at cost $`o(1)`$ by [the affine triple estimate](../affine-triples/README.md#2-three-simultaneous-returns) and the [fixed-height count for bounded normals](../narrow-cover/bands.md#1-the-raw-estimate). These need just one sparse list and use a fixed $`u`$.

If $`b`$ is a shortest nonzero integral relation $`b\cdot v=0`$, let $`h=\|b\|_\infty`$. Whenever any positive score remains for this triple,

```math
N^{1-o(1)}\le h\le\|a\|_\infty\le 2KD/N.
\tag{6}
```

For if $`h<cN/R`$ with $`c`$ sufficiently small, $`|b\cdot n|\le3Kh/N<1`$ and $`|b\cdot u|\ll hR/N<1`$. Both are integers so $`b=\pm a`$ and $`\lambda=0`$. The last bound follows from $`(v/G)\times n=(v/G)\times(n-vt)`$. In particular $`M/G\ge N^{2-o(1)}`$.

## 2. Triples above the quadratic range

Write $`\mu`$ for the expected scores after the deletions, viewed as a measure on triples. Give the product measure $`\pi`$ the mass $`8r_{1,x}r_{2,y}r_{3,z}/N^3`$ at each triple. Fix

```math
\delta=1/100,\qquad
\mathcal H=\{M/G>N^{2+\delta}\}.
```

For $`\epsilon>0`$ put

```math
\mathcal E_\epsilon=
  \{D\le N^4,\ \max(w_x,w_y,w_z)>N^\epsilon\}.
```

We claim that for every $`\rho>0`$, all sufficiently small fixed $`\epsilon>0`$ and all sufficiently large $`N`$, uniformly over **any** set $`E`$ of triples,

```math
\mu(E\cap\mathcal H)
  \le\pi(E\cap\mathcal H)+\rho+\mu(E\cap\mathcal E_\epsilon).
\tag{7}
```

On $`D>N^4`$ use [the raw estimate, Theorem 2](../central-unbounded/README.md#2-a-raw-estimate), allowing an arbitrary family. On the rest of $`\mathcal H`$ we have $`D\gg N^{2+\delta}`$. Charge at most the individual product plus an arbitrarily small total error for all triples with $`h>LN`$ and for the noncentral scores $`b\cdot n\ne0`$ on the others. Use [the two individual charges](../central-unbounded/charge.md#1-two-charges-on-individual-triples) with $`L`$ sufficiently large and fixed. In the second charge the slice proof there gives an error $`O_{K,L}(1/(ND))`$ whenever $`h\le LN`$, hence a vanishing total error at our lower bound for $`D`$. Both charges are upper bounds on any subfamily.

It remains to bound scores on $`h\le LN`$, $`b\cdot n=0`$, so $`b=\pm a`$. Assume $`D\le N^4`$ and $`w_x\le N^\epsilon`$. For the fixed pair $`y,z`$ put

```math
F=\frac M{N^2d},\qquad
N^{\delta-\epsilon}< F\ll N^2.
```

These bounds follow from $`d=G w_x`$ and the range of $`M/G`$. By (4), $`|r|\le C_1 NF`$ with a fixed $`C_1>0`$, and each value costs $`O(1/(N^3F))`$ in probability. Values $`|r|\le\zeta NF`$ for any fixed $`\zeta>0`$ cost $`O(\zeta/N^2)`$ per pair by the cap.

For all other displacements let $`m=\gcd(v\times n)`$. Since $`|a_1|\le LN`$ and $`\lambda\ne0`$,

```math
\frac{\zeta Fd}{L}\le\frac{d|r|}{LN}\le m
  \le|u\cdot(v\times n)|
  =|u\cdot((v-Mu)\times(n-vt))|\ll R Fd.
```

Now $`m\mid dr`$ and $`G\mid\gcd(m,d)`$. Therefore $`|r|`$ has a divisor

```math
l=\frac{m}{\gcd(m,d)},\qquad
\zeta F/L\le l\ll R F w_x\le R F N^\epsilon. \tag{8}
```

For $`\epsilon<\delta/2`$ this lies in $`[F^{1-4\epsilon/\delta},F^{1+4\epsilon/\delta}]`$ eventually at fixed $`\epsilon,\zeta,L`$. Also $`\lfloor C_1 NF\rfloor\ge F^{1+1/4}`$ eventually. By [the finite divisor window estimate (13)](../narrow-spread/divisors.md#3-divisors-of-the-displacement) the upper limiting fraction of eligible nonzero $`r`$ tends to zero with $`\epsilon`$, uniformly for the pairs. This uses that $`F`$ depends on the pair alone. By (4) and the cap the sum over all these pairs is arbitrarily small. Choosing the individual charge errors and $`\zeta`$ small, then $`\epsilon`$ small, proves (7).
