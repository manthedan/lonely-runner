# The main term on each family of gcds

[Theorem](README.md#1-the-estimate) · [Displacements](normals.md#2-three-scales)

## 1. A positive majorant

Fix a remaining block, using its dyadic upper sizes $`Y_i`$, its rounded intervals $`I_i`$, and the notation of [Displacements](normals.md#2-three-scales). In particular the three coordinates of $`\mathbf x=y/(NH)`$ are at most one, with one at least $`1/2`$. For a box test $`\Phi`$ on $`\mathbb R^3`$ and $`A\cdot\mathbf x=0`$ put

```math
K_{\Phi}(\mathbf x,A)=
  \int_{\mathbb R}\Phi\left(\frac{\mathbf x\times A}{|\mathbf x|^2}
  +u\mathbf x\right)du.
```

Write $`\Phi_0`$ for the product of the interval indicators. Group numerator vectors modulo $`\mathbb Z y`$. In a class the error vector $`N(y s-n)`$ has cross product $`-A`$ with $`\mathbf x`$ on the left. It moves along this line with $`u`$ increasing at rate $`N^2 H`$. The normalized hit integral of this class at uniform $`s`$, before marks, is

```math
K_{\Phi_0}(\mathbf x,A)/(N^2H).
```

Indeed summing the shifts of the numerator by $`y`$ unfolds one time period to the real line.

For $`z\in\mathbb R^3`$ write $`rz=(r_1 z_1,r_2 z_2,r_3 z_3)`$ and put $`A=rz`$. Choose smooth upper bounds on the interval indicators with values in $`[0,1]`$ supported within distance $`\eta`$ of the respective intervals, writing $`\Phi`$ for their product. Here $`0<\eta<1`$ is fixed as in (8).
On the plane, whenever $`K_\Phi`$ is nonzero, we have $`|z_i|\le 2(R+2)`$ since $`A=-\mathbf x\times\xi`$ for some $`\xi`$ in that enlarged box and $`x_j,x_k\le r_i`$ at the two other indices.

There is a finite sum $`T(\mathbf x,z)`$ of products of smooth functions of the individual $`x_i,z_i`$ with each $`z_i`$ test supported on $`\eta/2\le |z_i|\le 2(R+2)+1`$, satisfying on the plane

```math
\begin{aligned}
  1_{\{\min |z_i|\ge\eta\}}K_{\Phi_0}(\mathbf x,rz)
    \ \le\ T(\mathbf x,z)\
    \le K_\Phi(\mathbf x,rz)
    +\eta\,1_{\{\max|z_i|\le 2(R+2)+1\}}.
\end{aligned} \tag{10}
```

The number and bounds on the functions, including each fixed derivative, can depend on $`\eta,\Delta,R`$ but need no lower bounds on $`r_i`$. To see this, extend $`K_\Phi(\mathbf x,rz)`$ by the defining integral off the plane. This is continuous on the entire indicated compact range including $`0\le r_i\le1`$, since $`|u|`$ is bounded on its integrand support by a constant depending only on $`R`$. Use a finite smooth product partition of unity in $`\mathbf x,z`$ on this compact range, sufficiently fine for uniform approximation within $`\eta/2`$ for every $`r`$. Use sample values at the current $`r`$ increased by $`\eta/2`$. Multiply by smooth cutoffs in $`z_i`$ between zero and one, equal to one on $`\eta\le |z_i|\le2(R+2)`$ with support as stated. This proves (10).

At fixed $`\mathbf x`$, define

```math
{\mathcal L}_{\mathbf x}(T)=
  \int_{A\cdot\mathbf x=0}
T(\mathbf x,A/r)\,\frac{dS(A)}{|\mathbf x|}
```

using coordinatewise division and ordinary plane area. The integral of $`K_\Phi`$ against this measure is $`\int\Phi`$, by the linear change of variables in the definition. Indeed in orthonormal coordinates the map from $`A`$ on the plane scales area by $`1/|\mathbf x|^2`$, while the direction of $`u`$ has length $`|\mathbf x|`$. The error term of (10) has integral $`O_R(\eta)`$ since $`r_i\le1`$ and $`|\mathbf x|\ge1/2`$. Thus

```math
0\le {\mathcal L}_{\mathbf x}(T)\le
  \prod_i |I_i|+O_R(\eta). \tag{11}
```

## 2. Numerator divisors

Use $`T`$ in place of the kernel with cutoff (8) and retain (9). This is an upper bound by (10), since the modified marks are nonnegative. Expand each mark exactly by Möbius inversion,

```math
p'_{v_i}(n_i)=\sum_{q_i\mid d_{v_i}}\theta_{i,q_i}(v_i)
1_{\{q_i\mid n_i\}},
  \qquad |\theta_{i,q_i}|\lesssim1.
```

For fixed $`q_i`$ use only labels for which $`q_i\mid d_{v_i}`$. Put

```math
y'_i=y_i/q_i,\quad n_i'=n_i/q_i,\quad
g'=(y'_1,y'_2,y'_3),\quad Q=q_1q_2q_3,\quad B_i=Q/q_i.
```

Then classes are $`n'\bmod\mathbb Z y'`$. Each integral vector $`m'\perp y'`$ arises from exactly $`g'`$ such classes under $`m'=(y'/g')\times n'`$ by [the primitive cross product identity](../wiener-cubics/transfer.md#1-the-speed-scales-and-the-gcd). We have

```math
\begin{aligned}
  m_i&=(g'/g) B_i m'_i,\qquad
    z_i=A_i/r_i=m'_i/U_i,\qquad U_i=H_i/(g' B_i),\\
  &(B_1m'_1,B_2m'_2,B_3m'_3)\le H^{1/10}g/g'
\end{aligned} \tag{12}
```

where the last condition is (9).

Fix also the three pair gcds of $`y'_i`$. They are subpower on the block as each divides the corresponding gcd of $`y_i`$, and their values determine $`g'\mid g`$. These data and the $`q_i\mid D_N`$ thus have only subpower many choices. Each fixed choice gives listwise divisibility restrictions and exact pair gcds of the $`v_i`$ and of the $`y'_i`$. Impose all the pair gcds by averaging products of separate weights as in [Pair gcds (5)](divisors.md#2-a-large-pair-gcd), using independent signs for each condition. This works even if some original gcds have positive exponent.

## 3. The comparison

Use one tensor in $`T`$, with $`z`$ factors $`\psi_i`$. The weights $`c(y')`$ include the exact gcd conditions by the preceding averages and the separate $`\theta_{i,q_i}`$ and label factors of the tensor. The resulting expression is

```math
\frac{g'}{N^2 H}\sum_{y'} c(y')
\sum_{\substack{m'\cdot y'=0\\\text{cutoff in (12)}}}
\prod_i \psi_i(m'_i/U_i). \tag{13}
```

Apply [Wide Harmonics Theorem 1](../wide-harmonics/README.md#1-the-result) to (13). We detail the size and geometry checks.

* The upper sizes of $`y'_i`$ are $`Y_i/q_i\gtrsim N`$ and $`\lesssim NH`$, with two $`\asymp_*NH`$ by (7). If necessary choose an integer $`N'\le N`$ of size $`\asymp_*N`$ at most all $`Y_i/q_i`$, and split the lists into subpower many sets of at most $`N'`$ labels. Use $`H'=NH/N'`$ in the cited theorem. With a fixed slightly larger exponent than $`\alpha_0`$ and still below $`\alpha`$, we have $`H'\le (N')^{\alpha'_0}`$ by (7). The lower power bound also follows from (7). In (12), $`U_i\asymp_*H'`$ and the cutoff has size $`\asymp_*(H')^{1/10}`$.
* The lists inherit both geometric exclusions at a smaller fixed exponent. A grid in $`y'_i`$ gives one in $`v_i`$ by multiplication by $`g_0 q_i`$, without length change. A common centered progression in $`y'`$ gives one in the original speeds by multiplying both steps by $`g_0`$ and increasing the lengths by at most the subpower $`\max_i q_i`$. Permute the lists as in the hypothesis. Every pair gcd of the $`y'_i`$ is subpower on the support of $`c`$.
* The formula obtained at $`N',H'`$ holds at $`N,H`$ with the same tests. In the identity (1) there, the prefactor on the harmonic side increases by $`N/N'`$ under this replacement of $`N,H`$ by $`N',H'`$. On the real side the outer factor is unchanged and the integral increases by $`N/N'`$ by a change of variable. Divide back by this common factor.

Thus up to a uniform power saving the term per $`y'`$ in (13) is

```math
\frac{c(y')}{N^3}
(g')^2\frac{\prod_i U_i}{H^3}
\int_{\mathbb R}\prod_i
\widehat\psi_i\left(-\frac{U_i y'_i}{NH^2}s\right)ds.
```

The factor following $`c(y')/N^3`$ equals

```math
\begin{aligned}
  \frac{\prod_i r_i}{Q}
    \int_{\mathbb R}\prod_i \widehat\psi_i(-r_i x_i s)\,ds
    =\frac1Q
    \int_{A\cdot\mathbf x=0}\prod_i\psi_i(A_i/r_i)
    \frac{dS(A)}{|\mathbf x|}.
\end{aligned}
```

Indeed $`\prod_i B_i=Q^2`$, $`U_i y'_i/(NH^2)=r_i x_i/(g'Q)`$, and the last equality is Fourier inversion at zero for the coordinate $`A\cdot\mathbf x`$.

Sum the tensors, the pair restrictions and the divisor choices. The power errors are uniform by the fixed parameters and common subpower bounds, so even after summing all blocks they are $`o(1)`$. Each original label triple in a block now contributes

```math
\frac{{\mathcal L}_{\mathbf x}(T)}{N^3}
\prod_i\left(\sum_{q_i\mid d_{v_i}}
  \frac{\theta_{i,q_i}(v_i)}{q_i}\right)
  =\frac{{\mathcal L}_{\mathbf x}(T)}{N^3}
\prod_i\mathbb E_{n\bmod v_i} p'_{v_i}(n).
```

Only now use (11). By disjointness this costs at most $`O_R(\eta)`$ in total above the corresponding products of modified single masses.

Add the bounds for the other blocks and the separated products from [Pair gcds](divisors.md). Replace the modified masses by the original ones there for rounded intervals, and include all omitted triples on the right by nonnegativity. Finally send $`\eta`$ and the mesh width $`\Delta`$ to zero after $`N\to\infty`$, using the costs in [Displacements §2](normals.md#2-three-scales) and [the initial rounding](divisors.md#1-basic-restrictions). This proves Theorem 1.
