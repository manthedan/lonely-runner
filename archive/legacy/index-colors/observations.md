# Colored lattice observations and the test reduction

[Results and proof index](README.md)

## 1. The observation space

Use the [presentations in Progressions](../progressions/bases.md#1-presentations). Suppress the factor number. Fix horizontal dimension $`d\ge1`$ and number of offsets $`r\ge0`$. Let $`B`$ be an oriented basis matrix of determinant $`1/N`$ whose columns tend to zero. Take a nonzero linear functional $`a`$ and offsets $`h`$ with $`aB`$ and $`h`$ integral. The matrix at time $`t`$ is

```math
M_N(t)=\begin{pmatrix}
B&0&0\\
Nt aB & N & Nt h^T\\
0&0&I_r
\end{pmatrix}.
```

The uncolored observation records the lattice points $`M_N(t)(j,n,k)^T`$, their layers and the principal congruence data. The row of coefficients is $`c=(aB,h^T)`$.

We use bases of bounded orthogonality defect, meaning that the product of column lengths is $`O_d(1/N)`$. Such a shrinking basis exists. As in [Sparse pairs, Escape §1](../sparse-pairs/escape.md#1-linear-lattices), take a shortest primitive vector of length $`b`$, project along it and use induction. The short spanning vectors project to short spanning vectors. Lift a projected basis with parallel components at most $`b/2`$. Each nonzero projected length is at least $`\sqrt3 b/2`$ by shortestness, so the length increase in each lift is bounded by a fixed factor. The projected covolume times $`b`$ is the original covolume. This proves both assertions. An integral basis change transports colors and level data along with it.

Let $`L_j`$ be the reciprocal length of column $`j`$ of $`B`$, or $`1`$ for an offset. The normalized columns have bounded inverse matrix by the determinant bound. Hence row $`j`$ of $`B^{-1}`$ has norm $`O(L_j)`$, and

```math
L_j\ge1\ \text{eventually},\qquad \prod_j L_j\asymp N.
```

Fix a compact metrizable alphabet $`E`$. In the original frame let the array on $`\mathbb Q^{d+1+r}`$ have values $`\kappa_N(j,k)\in E`$ at $`(j,n,k)`$ for all rational indices. If colors are specified only at some horizontal and layer indices, extend them to unused indices independently of $`n`$. Whether a rational column satisfies an integrality condition on its original vertical entry is read separately from the appropriate level, by clearing its denominator.

More explicitly, set $`D=d+1`$ and use the block upper triangular groups

```math
G=\mathrm{SL}_{D}(\mathbb R)\ltimes\mathbb R^{D\times r},
  \qquad \Gamma=\mathrm{SL}_{D}(\mathbb Z)\ltimes\mathbb Z^{D\times r}
```

with last block row $`(0,I_r)`$. At level $`m`$ use triples $`(M,\gamma,C)`$ where $`M\in G`$, $`\gamma`$ is in the finite image of $`\Gamma`$ modulo $`m`$ and $`C\in E^{\mathbb Q^{D+r}}`$. Identify

```math
(M,\gamma,C)\sim (M\Delta,\gamma\Delta,C\circ\Delta)
  \quad(\Delta\in\Gamma).
```

In the original frame the triple is $`(M_N(t),I,\kappa_N)`$ with the extension just specified. In another frame the array changes with the points. The action is free and proper on the first coordinate, hence on the product. Local charts over the lattice quotient have a finite level coordinate and a compact metrizable array. Take uniform time on $`[0,T_N)`$ where $`T_N`$ is an integer eventually divisible by every fixed positive integer, for example $`N!`$. At fixed level $`m`$ the colored data have period $`m`$, as proved below, and the count has period one.

## 2. Passing to a conditional first moment

With the notation of the [theorem](README.md), write

```math
H(v,w)=\frac{\max(v,w)}{\gcd(v,w)}.
```

For $`w<v`$ the center $`n/v`$ is also a center of $`w`$ precisely if $`H(v,w)\mid n`$. We call such a slower speed a blocker. Thus the retention mask $`r_v`$ is a function of $`\gcd(n,v)`$, nonincreasing in the divisibility order. Each center has at most one retained label.

The counts have bounded second moment. Enlarge all windows to $`[-K,K]`$. In one ordered pair $`v,w`$ the signed gaps of centers, unfolding the first modulo one and the second on the real line, have spacing $`1/\operatorname{lcm}(v,w)`$ and multiplicity $`(v,w)=\gcd(v,w)`$. The number of nonzero gaps permitting overlap is $`O_K(H(v,w)/N)`$ before multiplicity, since their absolute value is at most $`2K/(N\min(v,w))`$. Each overlap has length at most $`2K/(N\max(v,w))`$, giving $`O_K(N^{-2})`$ per pair. Zero gaps cost at most $`2K`$ in total by uniqueness.

It suffices to prove

```math
\mathbb E[(A_N-M_N)F]=o(1) \tag{1}
```

for products $`F`$ of fixed compactly supported continuous tests, one per factor at a common level $`m`$, each bounded by one. Indeed the second moment bound permits truncation of the count when passing to a joint weak limit. These product tests determine the finite measure weighted by $`A`$ on every finite collection of observations, by local charts and uniqueness of finite measures on products. Equation (1) identifies that measure with $`M`$ times the observation law. Finite projections determine the measure for countably many factors and levels. No independence of arrays is used.

## 3. Tests on the phase torus

The test in factor $`i`$ is the restriction of a function $`F_i(x)`$ on its torus to $`x_j=c_{ij}t/m\bmod1`$. In the matrix replace the horizontal and offset entries of the vertical row by $`Nm x_j`$, leaving $`B_i`$ and $`N`$ fixed. An integral change of $`x`$ acts on the right by an integral vertical shear equal to the identity modulo $`m`$. It preserves the original horizontal and layer indices of every rational column, hence the array. This proves periodicity.

A real increment $`u`$ acts on the left by a shear of row $`Nm u_{\mathrm{hor}} B_i^{-1}`$ and vertical offset translations $`Nm u_{\mathrm{off}}`$. Thus, uniformly for large $`N`$,

```math
\sup_{x,\ |u_j|\le \eta/(N L_{ij})}|F_i(x+u)-F_i(x)|
  \longrightarrow0\qquad(\eta\downarrow0). \tag{2}
```

The action transports the colors. To see uniformity, enlarge the compact support of each fixed test by a compact symmetric neighborhood of the identity in $`G`$. On that compact set use continuity of the action and the test. Outside it both values vanish for small increments.

For any fixed tolerance, convolution with products of Fejér kernels therefore gives trigonometric polynomials bounded by one approximating each $`F_i`$ uniformly, with support

```math
|z_{ij}|\le C N L_{ij}. \tag{3}
```

Indeed the order-$`n`$ kernel $`n^{-1}|\sum_{\ell=0}^{n-1}e(\ell x)|^2`$, where $`e(x)=\exp(2\pi i x)`$, has integral one and mass $`O(1/(n\epsilon))`$ outside $`\|x\|\le\epsilon`$ by the geometric sum. Choose $`\eta`$ in (2), then take $`n=\lfloor C N L_{ij}\rfloor`$ in each coordinate with $`C`$ sufficiently large. The cost of uniform approximation in (1) is controlled by $`M_N\le2K`$.

At level $`m`$ one can set $`t=mx`$ with $`x`$ uniform modulo one and replace every speed in $`W,V`$ by $`mv`$. Ownership persists since $`H(mv,mw)=H(v,w)`$. More generally $`\gcd(n,v)=\gcd(\gcd(n,mv),v)`$, so gcd dependence and monotonicity persist. The inverse image of a bounded-rank progression of volume $`O(N)`$ under multiplication by $`m`$ splits into boundedly many such progressions by taking coordinate residues modulo $`m`$. The inverse image of a grid $`g[CN]`$ lies in $`(g/(g,m))[CN]`$.

## 4. The arithmetic inputs

Write $`g[L]=\{gj:1\le j\le L,\ j\in\mathbb Z\}`$ for the grid of positive multiples of $`g\in\mathbb Z_{>0}`$. We use three estimates from [Scale mass](../scale-mass/README.md). None requires an almost cover.

**Deletion.** By [Sections 1–2, equation (1)](../scale-mass/README.md#2-reduction-to-large-reduced-ratios), if $`W`$ meets each grid $`g[CN]`$ in $`o_C(N)`$ labels uniformly, delete labels at total retained cost $`o(1)`$ to obtain

```math
\#\{(v,w)\in W^2:H(v,w)\le LN\}=o_L(N^2)
  \quad\text{for every fixed }L. \tag{4}
```

Apply this first to the internal winners of $`W`$. Each deleted label has at most as many winners in $`V`$, and our window enlarges the cost by at most $`K`$. Surviving labels keep their original masks. This step places no size bound on the containing list. This first-moment cost suffices against bounded tests.

**Exceptional pairs.** By [Section 1, equation (5)](../scale-mass/README.md#1-a-weighted-gcd-graph-estimate-with-structure), among at most $`N`$ speeds, pairs with $`H(v,w)<2^{j+1}N`$ and

```math
\sum_{\substack{p>j^2\\p\mid vw/(v,w)^2}}\frac1p>j^{-1/2}
```

number $`O(N^2(2^{2j+2}e^{-j^{3/2}})^{2/5})`$ for large $`j`$. Use $`y=j^2`$ and $`Z=e^{j^{3/2}}`$ there. The bound divided by $`N^2`$ has a summable tail independent of the speed sizes.

**Marked correlations.** [Section 3, equations (6)–(7)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers). The estimate for products of gcd masks at distinct centers under (4) is used in [Frequency lines §2](lines.md#2-restricting-to-the-main-frequency-range). [One step §1](period.md#1-the-bounded-scale-projection) explains the extended range of the determinant estimate for projected intervals. [Displaced pairs](shifts.md) proves a separate one-sided version at arbitrary displacements.
