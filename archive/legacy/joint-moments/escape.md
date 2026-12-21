# Prime means away from bounded points

[Main results and proof index](README.md)

Let the inputs be a fixed finite system of [lattice observations](../progressions/bases.md#observations) with horizontal dimensions $`d\ge1`$. Allow any fixed finite numbers of offsets. Fix an old principal level $`m`$, and use primes $`p\equiv1\bmod m`$. For a single factor write $`D=d+1`$, $`J=\operatorname{diag}(I_d,p)`$, $`L`$ for the old linear lattice and $`Y`$ for the matrix of offsets with columns in $`\mathbb R^D`$ modulo $`mL`$. Write $`\mu`$ for joint product Haar probability. The operator $`T_p`$ averages over independent prime lines as in [Bases §3](../progressions/bases.md#3-qualitative-mixing-of-one-prime-step). In each factor it takes the uniform index-$`p`$ superlattice $`L'`$ of $`\Lambda=JL`$, with induced level, and offsets $`JY`$ modulo $`mL'`$.

Let $`E_R`$ be the event that in some factor there is an extended point

```math
(v+Y k,k),\qquad v\in L,\quad k\in\mathbb Z^r,
```

with $`(v,k)\ne(0,0)`$, $`|k|\le R`$ and $`|J(v+Yk)|\le R`$. Here $`r`$ is that factor's number of offset columns. This event depends on $`p`$.

**Lemma.** For a finite sum $`F`$ of products of constants and continuous compact chart tests with finite offset Fourier expansions, and any $`\varepsilon>0`$,

```math
\lim_{R\to\infty}\limsup_{p\to\infty}\sqrt p\,
  \left\|1_{E_R^c}
  \left(\left|T_pF-\int F\,d\mu\right|-\varepsilon\right)_+\right\|_2
  =0. \tag{1}
```

For linear tests this follows immediately from [the varying superlattice lemma](../sparse-pairs/escape.md#1-linear-lattices). Indeed a sequence with $`R,p\to\infty`$ on $`E_R^c`$ has $`\lambda_1(\Lambda)\to\infty`$, so that the prime means converge to the ordinary ones uniformly there in this order of limits. For offset tests in $`D\ge3`$, the [estimate off bounded points](../sparse-pairs/escape.md#where-the-old-lattices-have-no-bounded-point) gives (1). In that proof the rank at least two terms have $`L^2`$ norm $`O(p^{-1})`$ on $`\lambda_1(\Lambda)>R`$. The rank one terms there are, to any fixed accuracy $`\delta/\sqrt p+o(p^{-1/2})`$ in $`L^2`$, a fixed finite combination of translated Poisson sums tending uniformly to zero on $`E_R^c`$ in the displayed limits. The use of a single centered factor in a product suffices since the other prime means are bounded. The corresponding triangle inequality with the slack $`\varepsilon`$ divided among finitely many terms gives the result.

It remains to prove (1) for offset modes when $`D=2`$. We extend [Affine offsets over a one-dimensional progression](../polynomial-marks/plane.md) to inputs for which the normalized shape of $`\Lambda`$ can be unbounded.

## 1. Dual coordinates

Choose an oriented basis of $`\Lambda`$ of bounded orthogonality defect with column lengths

```math
A\le B,\qquad AB\asymp p.
```

Use the construction in [the superlattice lemma](../sparse-pairs/escape.md#compactness-and-invariance). We may work on sequences $`A,p\to\infty`$ for uniform estimates. This basis need not represent the level. There are finitely many possible changes of level modulo $`m`$, which we track as fixed residue data. Let $`C`$ be the corresponding dual basis matrix. Its column lengths are $`O(1/A),O(1/B)`$ respectively.

For a random prime line, the target dual is $`C\mathcal L`$ for the annihilator lattice $`\mathcal L\subset\mathbb Z^2`$ of index $`p`$. A target frequency in a fixed compact physical range has the form

```math
C v,\qquad v=(a,b)^T,\quad |a|\ll A,\quad |b|\ll B.
```

The offset characters are the ordinary characters with integral frequencies $`v`$ on the torus coordinates of $`JY/m`$ in our basis of $`\Lambda`$. Conditionally on the old linear lattice these torus coordinates are Haar. Since $`B=O(p/A)`$, a nonzero such $`v`$ cannot vanish modulo $`p`$ for $`A`$ large. It determines its index-$`p`$ lattice uniquely.

## 2. Rank two

In a fixed target chart, two independent offset frequencies determine the physical dual frame, since their indices in the chart are fixed. Thus the conditional average is a trigonometric polynomial with at most $`p+1`$ terms of size $`O(1/p)`$, and equality of two sums of frequency tuples implies equality of the corresponding sums of physical dual frames. Each frame occurs at most once, since it determines the target lattice.

The additive energy of this set of frames in the fixed compact chart is $`o(p^3)`$ uniformly as $`A,p\to\infty`$. Indeed the measures giving mass $`1/(p+1)`$ to each oriented frame of each target dual converge vaguely to Haar measure on $`\mathrm{SL}_2(\mathbb R)`$ by the varying superlattice lemma, duality and periodization of compact continuous tests on the group. One can ignore levels for this upper estimate. Thus each affine hyperplane of matrix space contains $`o(p)`$ frames of our set, uniformly by passing to a convergent subsequence of normalized hyperplanes meeting the compact set. Each limiting section is Haar null by analyticity and the fact that the determinant-one variety is contained in no affine hyperplane.

For nonzero matrix $`S`$, a representation $`S=B_1+B_2`$ as a sum of two such frames requires

```math
\operatorname{tr}((\operatorname{adj} S)B_1)=\det S,
```

a proper affine hyperplane condition even for singular $`S`$. Thus nonzero sums contribute $`o(p)\,O(p^2)`$ to the energy, and the zero sum contributes $`O(p^2)`$. As in [the compact case](../polynomial-marks/plane.md#2-two-independent-target-frequencies), orthogonality gives a fourth moment $`o(1/p)`$ over the source offsets. On $`E_R^c`$ this implies (1) since $`(|t|-\varepsilon)_+^2\le |t|^4/\varepsilon^2`$ and $`E_R^c\subset\{A>R\}`$.

## 3. Rank one

Use [the primitive dual coordinate expansion](../polynomial-marks/plane.md#3-one-direction-of-target-frequencies). For a fixed nonzero integral column $`k`$ of offset multipliers this gives the sum over primitive $`\nu'\in (L')^*`$ of

```math
f(L',\nu')\, \mathrm e(\langle\nu', JYk\rangle/m),
  \qquad \mathrm e(t)=\exp(2\pi i t),
```

where $`f`$ has compact support on the primitive incidence space, with positions bounded away from zero. For $`A`$ large, a vector $`\nu'=C v`$ in this support is primitive in the target dual precisely when $`v`$ is primitive in $`\mathbb Z^2`$. The only possible extra content is $`p`$, already excluded. Conversely each such primitive $`v`$ is in exactly one of the index-$`p`$ lattices.

Fix the residue $`r`$ of $`v`$ modulo $`m`$. Choose a residue $`s=(s_1,s_2)^T`$ with $`\det(r,s)=1\bmod m`$. Take a complement $`w=(\alpha,\gamma)^T`$ satisfying

```math
a\gamma-b\alpha=1,\qquad w\equiv s\bmod m.
```

This is possible by adjusting any complement by multiples of $`v`$. The new dual frame is $`[C v,p C w]`$, with prescribed residue data since $`p\equiv1\bmod m`$. Write

```math
z=C v,\qquad p C w=z^\perp/|z|^2+u z,\qquad z^\perp=(-z_2,z_1).
```

The shear $`u`$ is taken modulo $`m`$. Approximate $`f`$ uniformly by finite sums of smooth compactly supported functions of $`z`$ away from zero times $`\mathrm e(nu/m)`$ for integral $`n`$. Preserve the shear average by first separating it. The uniform approximation cost in the prime average is bounded by a constant times the approximation error, since the enlarged position range has $`O(AB)=O(p)`$ possible vectors $`v`$. We may take this cost smaller than any prescribed part of $`\varepsilon`$.

### The constant shear mode

For the zero mode the formula in [the compact case](../polynomial-marks/plane.md#zero-shear-mode) is still exact on $`A>R`$ for sufficiently large fixed $`R`$. It uses only the exclusion of content $`p`$. Approximate its coefficient smoothly and apply Möbius truncation at a fixed $`M`$ there. The error for the latter on $`A>R`$ has squared Haar norm bounded by

```math
\frac{C_f}p\sum_{j>M}\tau(j)^2/j^2.
```

Indeed the squared Fourier error can be integrated over all offsets on $`A>R`$, then the restriction on the linear lattice dropped after summing squares. The same full Siegel integral from the cited proof applies. The smooth approximation likewise has arbitrarily small $`L^2`$ cost in units of $`1/\sqrt p`$. Each of the finitely many resulting Poisson sums tends uniformly to zero on $`E_R^c`$ as $`R\to\infty`$, by the [translated argument and packing estimate](../sparse-pairs/escape.md#where-the-old-lattices-have-no-bounded-point). That last bound uses only escape of the translated positions and of the shortest vector, in any dimension. This proves (1) for the zero mode.

### The nonconstant shear modes

We keep the two original basis directions to exploit $`A\le B`$. Fix $`n\ne0`$. The contribution of $`|a|<\delta A`$ is $`O(\delta+1/A)`$ by counting the choices of $`a,b`$ and dividing by $`p+1`$. Elsewhere,

```math
p C w=(p\alpha/a)z+(p/a)C e_2,\qquad
u-p\alpha/a=\frac p a\frac{\langle C e_2,z\rangle}{|z|^2}.
```

The second term is bounded on the support for fixed $`\delta`$, since $`|C e_2|\ll1/B`$. For a fixed $`a`$ it has derivative $`O_\delta(1/B)`$ in $`b`$ on the support, as does the smooth position factor. Thus the smooth part of the summand has total variation $`O_{\delta,f,n}(1)`$ over $`|b|\ll B`$, leaving the offset phase, which is an arbitrary additive character of $`b`$, and the phase $`\mathrm e(n p\alpha/(m a))`$.

Put $`q=|a|=q_0 q_1`$ where $`q_0`$ is the full part supported on primes of $`m`$. Discard $`a`$ for which the squarefull part of $`q`$, the product of the full prime powers of exponent at least two, exceeds a fixed $`L`$. The normalized cost is

```math
O\left(\sum_{d>L,\ d\ {\mathrm{squarefull}}}\frac1d\right),
```

by counting multiples among $`|a|\ll A`$ and allowing $`O(B)`$ choices of $`b`$. This tends to zero as $`L\to\infty`$ since each squarefull number has the form $`x^2 y^3`$. In particular $`q_0\le mL`$ for the remaining terms.

To account for the arbitrary residue data, write $`\alpha=s_1+m l`$ using fixed integer representatives. The complement equation is equivalent to

```math
b l\equiv(a s_2-b s_1-1)/m\pmod q.
```

The right hand side is integral on the prescribed residues. The admissible $`b`$ satisfy $`\gcd(b,q)=1`$. Modulo $`q_1`$ this gives $`l\equiv-\overline m(s_1+\overline b)`$. Modulo $`q_0`$ the value of $`l`$ is fixed by the residue of $`b`$ modulo $`m q_0`$. Split into these boundedly many residue classes, enforcing the unit condition at $`q_0`$. By the Chinese remainder theorem the remaining phase in $`b`$ from $`\mathrm e(n p\alpha/(m a))`$ is

```math
\mathrm e(c\,\overline b/q_1),\qquad
\gcd(c,q_1)\le |n|.
```

Here $`c`$ is $`-\operatorname{sgn}(a)n p\,\overline{q_0}\overline m`$ modulo $`q_1`$, and $`q<p`$ for large $`p`$. The class restrictions on $`b`$ can be inserted by additive characters.

Break the interval for $`b`$ into $`O(1+B/q_1)`$ pieces of length at most $`q_1`$. By [completion and the elementary prime fourth moment](../polynomial-marks/plane.md#nonconstant-shear-modes), each such sum over units modulo $`q_1`$, with any extra additive phase and our smooth weight, has size

```math
O_{\delta,f,n,m,L}\big(\log(2q_1)q_1^{3/4+o(1)}\big).
```

The estimate uses the trivial bounds on the bounded squarefull part and on primes dividing $`n`$. Since $`q_1\asymp_{\delta,m,L} A`$, summing over $`O(A)`$ values of $`a`$ and dividing by $`p+1`$ gives $`O_{\delta,f,n,m,L}(A^{-1/4+o(1)})`$. Let $`A`$ tend to infinity, then $`L`$ to infinity and $`\delta`$ to zero. This proves uniform vanishing in the nonconstant shear modes and completes the lemma.
