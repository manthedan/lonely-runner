# Equality and enlargement

[Main results and proof index](README.md)

Assume the equality case in [the main proof, §3](README.md). Work inside one fixed higher-dimensional class of positive unsigned density $`\rho_*`$. By (E) and (F) there, every presentation has signed conditional count $`F_*\ge 2\rho_*`$ almost surely, and the horizontal test has limiting upper mean excess at most twice the density outside the integral prefix. We show that this forces horizontal dimension two and zero offset layer for every positive-density part.

## 1. The horizontal law of one finite integral family

Use dimension $`d\ge2`$ and $`r`$ offsets. For any of the signed limiting index densities $`f_k`$ of a fixed finite family in **integral coordinates**, put

```math
H_f=\sum_{(j,k)\in(\mathbb Z^d\times\mathbb Z^r)\setminus\{0\}}
f_k(Aj+Yk,Uj+Vk).
\tag{1}
```

Here $`A`$ is a Haar unimodular lattice basis in $`d`$ real dimensions, the lifts in $`Y`$ are independent uniform in a fundamental parallelepiped given $`A`$, $`U`$ is uniform in $`\mathrm{GL}_d(\widehat{\mathbb Z})`$, and $`V`$ consists of independent uniform integral finite columns. The finite data are independent of the real ones.

This is precisely the limiting contribution of this subfamily under the absolutely continuous test of [Horizontal §§3–5](horizontal.md) when the entire finite prefix containing it is integral. More explicitly first let $`P\to\infty`$, then $`\delta\downarrow0`$ with the allowed shear width chosen for the prefix. Since the finite input columns and vertical coordinates are integral, in [Incidence (2)](incidence.md) only integer summation columns can occur. The height test forces $`n=0`$ by [Horizontal (7)](horizontal.md) and includes every $`n=0`$ term on the support. The horizontal matrix is then $`h^{-1/d}`$ times the indicated $`A`$ and the real offsets scale likewise. At each prime $`p\le P`$ the top left block $`U`$ of the original orientation is invertible and uniform in $`\mathrm{GL}_d(\mathbb Z_p)`$ since the condition (8) there is exactly invertibility, and left multiplication by $`\operatorname{diag}(S,(\det S)^{-1})`$ for an arbitrary integral invertible $`S`$ preserves it. The finite offset columns $`V`$ are independent uniform. Thus finite-coordinate tests see the claimed limiting data.

For measurable $`f_k`$ the passage in distribution follows by approximating in $`L^1(dx\,du)`$ by bounded continuous real tests with compact support and locally constant finite dependence, within a fixed enlarged prefix window. Indeed [Horizontal (9)–(13)](horizontal.md) applied to their absolute errors at $`n=0`$ give an upper limiting first-moment cost bounded by a fixed constant times that $`L^1`$ error, since $`b_P`$ has vanishing moments. The limiting law (1) has intensity $`dx\,du`$ on integral $`u`$, by (9) there and invertibility of $`U`$. For the approximants use the finite sums on each lattice and compact real support, or truncate first to a compact lattice set. This proves the assertion.

## 2. Enlarging the ambient integral family preserves the subfamily's law

Start with any fixed integral prefix as the old family. When merging a finite prefix of comparable parts containing it, the actual inclusion of its indices in the new system has the form

```math
j'=R_N j+P_N k,\qquad k'=K k.
```

The matrix $`R_N`$ is integral of positive bounded determinant $`l`$, fixed after extraction, and $`K`$ is integral of full column rank over $`\mathbb Q`$. Indeed every step of the merging construction transports the old horizontal lattice by a bounded isomorphism to a sublattice of bounded index. Choose oriented bases with the transports preserving orientation, by a harmless coordinate reflection in one presentation if needed. The old offsets are integral combinations of new ones plus bounded horizontal shifts. A rational kernel vector of $`K`$ would yield a bounded relation in the old presentation by clearing the bounded index, impossible. In particular the old data need not have any offsets at all.

Writing $`B`$ and $`B'`$ for the respective horizontal bases, take subsequences so

```math
B'R_N B^{-1}\to T,\qquad B'P_N\to P_0,\qquad
R_N\to R,\quad P_N\to P_1\quad\text{at all finite primes},
```

where $`\det T=\det R=l`$. The real isomorphisms and their inverses have bounded norms. The limiting densities of the subfamily in the enlarged system are the transports

```math
f'_{Kk}(T x+P_0 k,\ R u+P_1 k)=f_k(x,u)
```

on $`u\in\widehat{\mathbb Z}^d`$, zero off the image. This follows by pushing forward [Incidence (1)](incidence.md) because the real Jacobian $`l`$ cancels the finite-prime Jacobian $`1/l`$.

Let $`A',Y',U',V'`$ be the horizontal random data of the enlarged system. The condition $`U' j'+V'K k\in R\widehat{\mathbb Z}^d+P_1 k`$ means

```math
j'=C i+Q k,\qquad i\in\mathbb Z^d,
```

where $`C`$ is an oriented basis of the index-$`l`$ sublattice $`\{j':U' j'\in R\widehat{\mathbb Z}^d\}`$ and $`Q`$ is an integral choice of the shifts, possible by surjectivity onto the finite quotient. Thus the sum (1) on the subfamily is exactly the old sum with

```math
A=T^{-1}A'C,\quad U=R^{-1}U'C,\quad
Y=T^{-1}(A'Q+Y'K-P_0),\quad
V=R^{-1}(U'Q+V'K-P_1).
\tag{2}
```

These operations are well defined modulo simultaneous basis changes and changes of lifts. Here $`\det A=1`$ and $`U`$ is invertible integral at every finite prime.

We check the law. The pair $`(A,U)`$ is naturally taken modulo simultaneous right action by $`\mathrm{SL}_d(\mathbb Z)`$. The input pair has the invariant probability under left real special linear transformations and left finite integral general linear transformations. The map of linear pairs in (2) is equivariant for the real action twisted by $`T^{-1}`$-conjugation. Therefore the output is invariant under the whole real special linear group. Moreover $`\det U=\det U'`$ is uniform on the finite integral units. To see why these facts determine the law, observe that the real action is transitive at every finite level and each fixed determinant because the integral special linear matrices lift all special linear residue matrices. This gives the desired uniform conditional orientation and Haar base, then pass to all levels. Changes in the choice of $`C`$ are simultaneous right integral basis changes.

Given these linear data, each offset pair is viewed in the compact group

```math
(\mathbb R^d\times\mathbb A_f^d)/
\{(Aj,Uj):j\in\mathbb Q^d\}.
```

As in [Horizontal §2](horizontal.md) this is exactly the space with real parallelepiped and integral finite representatives, with its uniform law. In (2) the columns involving $`Q`$ disappear in this quotient. The linear map $`(T^{-1},R^{-1})`$ identifies the new and old compact groups, since $`C`$ is rational invertible. The full-column-rank rational matrix $`K`$ maps independent uniform columns onto the required number of independent uniform columns because a rational left inverse gives surjectivity, as multiplication by every nonzero rational is invertible on the compact group. The fixed translation from $`P_0,P_1`$ has no effect. This proves (1) has the **same distribution** for the old part in every enlarged prefix. The argument is for each fixed enlargement, so its index may grow without bound across prefixes.

## 3. Unbounded horizontal contributions

Every nonzero affine layer $`k`$ of positive density makes (1) unbounded in essential supremum. Write $`g`$ for the positive gcd of its coefficients. Some residue class of the finite column $`u`$ modulo $`g`$ has a positive integral of $`f_k`$ over that class and real space. Take $`A`$ in a small open neighborhood of $`\operatorname{diag}(s,s^{-1},1,\ldots,1)`$, with $`s>0`$ very small, so the first column has norm at most $`2s`$. We may sample a real lift of $`Yk`$ uniformly on a fixed large cube, using an absolutely continuous law for $`Y`$ and then projecting to the tori. This changes the joint law only absolutely continuously since we may choose a full real density for the other independent linear combinations of the lifts, and their re-reduction merely translates the independent finite uniform columns. For $`j=(a,0,\ldots,0)`$, $`1\le a\le1/s`$, the shifts $`Aj`$ have norm at most two. Among these $`a`$ a fixed positive fraction have gcd with $`g`$ matching the gcd of the chosen residue vector and $`g`$. For such $`a`$, $`Uj`$ hits that residue modulo $`g`$ with a fixed positive probability by transitivity of the general linear group on columns of given content. The shift $`Vk`$ is independent uniform on $`g\widehat{\mathbb Z}^d`$. Averaging the corresponding term over these finite data and the real cube therefore gives a fixed positive lower bound. The expectation under the absolutely continuous law grows arbitrarily large as $`s\downarrow0`$.

If $`d\ge3`$ the same unboundedness holds on the homogeneous layer of positive density. Some integral content $`c\ge1`$ of $`u`$ and some real annulus $`R<|x|<1.1R`$ have positive integral of $`f_0`$ there, by the full-measure content decomposition in [Horizontal (9)](horizontal.md). Choose $`A_0`$ on a small open neighborhood of

```math
\operatorname{diag}(s,s,s^{-2},1,\ldots,1)
```

and multiply on the right by $`\operatorname{diag}(t,t,t^{-2},1,\ldots,1)`$ for $`t`$ uniform in $`[1,2]`$, then on the left by an independent uniform rotation. The resulting matrix has a law absolutely continuous on the real group. Use columns $`j=c(a,b,0,\ldots,0)`$ with $`a,b`$ coprime and $`0.7R<sc\sqrt{a^2+b^2}<0.8R`$. Their number tends to infinity as $`s\downarrow0`$ by the elementary primitive planar count (or the usual Möbius inversion). The neighborhood can be chosen so $`0.65R<|A_0 j|<0.85R`$ for all these columns. Thus each final $`Aj`$ has density bounded below on the selected annulus by rotation and the uniform $`t`$. Independently $`Uj`$ is uniform on the specified content orbit. Each term has a positive lower bound in expectation, proving unboundedness.

In using these absolutely continuous changes one can always work on full real bases first and then project to the lattice space. Right changes in the integral basis act on $`U`$ by measure-preserving permutations, as do the lift adjustments on the offset labels.

## 4. Consequence of equality

For **every fixed integral subfamily** of this class in its own reduced presentation,

```math
H_f\le 2\rho_*\quad\text{almost surely}. \tag{3}
```

Indeed suppose $`H_f>2\rho_*+c`$ with probability $`b>0`$, $`c>0`$. Enlarge the fixed family to an integral prefix leaving density $`\kappa<bc/2`$ outside. We can merge starting with that family and take further subsequences, preserving all of its limiting densities. By §2 the new horizontal law restricted to it is the same. By §1 and the open-set inequality, under the larger prefix test the probability that its contribution exceeds $`2\rho_*+c`$ has iterated lower limit at least $`b`$. The whole class dominates that contribution and has the almost sure lower bound $`2\rho_*`$. This forces iterated lower mean excess at least $`bc`$, contrary to (F).

By §3 this eliminates every positive-density nonzero layer and also all homogeneous layers in dimension at least three. In dimension two we therefore keep just the homogeneous presentation of each part, dropping terms of limiting density zero. Only finitely many bounded layers occur in each such part before dropping them. We use this conclusion in [Removing a line](plane.md).
