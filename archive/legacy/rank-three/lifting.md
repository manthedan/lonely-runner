# Lifting bounded modular discrepancies

[Main results and proof index](README.md)

For positions with given values use $`y(I)=\sum_{i\in I} y_i`$ and the same convention for all other labels. We show that sufficiently small simultaneous discrepancies lift to exact equations over the rationals. The ratio required for this depends only on the size of the list divided by $`p`$.

In $`C_e=\mathbb Z/e`$ or $`\mathbb R/e\mathbb Z`$, let $`\|\cdot\|_e`$ denote distance to zero. An $`O(M)`$ error in either group means a discrepancy of this size in that distance. A subscript on a constant indicates allowed dependence.

**Lemma.** Let $`p`$ be a prime, let $`A\ge1`$ be fixed and $`M>0`$. Let $`y_i\in V\setminus\{0\}`$ for $`V=\mathbb F_p^d`$, $`d=1`$ or $`2`$, and let $`c_i\in C_e`$, $`1\le i\le n\le Ap`$. Assume $`n\ge p`$ and in dimension two assume at least $`p`$ positions outside each line through zero. Suppose

```math
\|c(I)-c(J)\|_e\le M\quad
(I\cap J=\varnothing,\ |I|+|J|\le p,\ y(I)=y(J)). \tag{1}
```

Consider any family of signed equations, with $`I,J`$ disjoint and no bound on their combined size, such that

```math
y(I)=y(J),\qquad c(I)-c(J)\equiv s_{IJ}\pmod e,\qquad
s_{IJ}\in\mathbb Z,\quad |s_{IJ}|\le M.
```

For $`e\ge C_A M`$, with an effective constant depending only on $`A`$, there are rational $`x_i`$ satisfying all $`x(I)-x(J)=s_{IJ}`$ and $`|x(U)|\ll_A M`$ for every subset $`U`$.

**Proof.** For $`p<64`$ the number of variables is bounded. An inconsistency over the rationals gives a nonzero augmented minor with one more row than the coefficient rank. Its absolute value is at most $`(n+1)! M`$, but modular consistency makes it divisible by $`e`$. In the consistent case choose independent pivot columns and solve with the other variables zero. The claimed bound follows from Cramer's rule. Below $`p\ge64`$.

## 1. Approximate additivity on a dense progression

We spell out the construction. Take $`b=\lfloor p/32\rfloor`$ and choose twelve disjoint blocks $`B_j`$ of $`db`$ positions each, each block consisting of $`b`$ disjoint bases of $`V`$. The total used is below $`p`$, so this is possible greedily by the spanning assumptions.

The subset sums of each block have density at least $`\delta=1/8192`$ in $`V`$. In the group algebra $`\mathbb F_p[V]`$ write $`[v]`$ for the element at $`v`$. Use the identification with $`\mathbb F_p[X_1,\dots,X_d]/(X_1^p,\ldots,X_d^p)`$ via $`[e_i]=1+X_i`$ on a standard basis. This gives an isomorphism since $`(1+X_i)^p=1`$, the map is surjective and the dimensions agree. For $`0\le l\le b`$ take one term from each of the first $`l`$ bases in the block and multiply their $`[y]-1`$. These products are supported on the subset sums. Their degree-$`l`$ parts span all homogeneous polynomials of degree $`l`$ because the degree-one parts from each basis span the linear forms. All lower parts vanish. Thus the subset sums support at least $`\binom{b+d}{d}`$ independent elements, proving the density bound.

By averaging translates of the twelve subset-sum sets, there is a common set $`E`$ of density $`\beta\ge\delta^{12}`$ and offsets $`t_j`$ such that $`E+t_j`$ lies in the subset sums of $`B_j`$. Translate so that $`0\in E`$. For each $`a\in E`$ choose $`U_j(a)\subseteq B_j`$ with sum $`a+t_j`$. Set

```math
H_j(a)=c(U_j(a))-c(U_j(0)),\qquad H=H_1.
```

Then $`H_j(a)=H(a)+O(M)`$ by (1), cancelling positions with opposite signs. More generally any signed relation of at most twelve elements of $`E`$ is respected by $`H`$ up to $`O(M)`$. Assign each occurrence its own block, use $`H_j`$ for that occurrence, cancel within each block and apply (1).

Put $`D=2E-2E`$. For each $`v\in D`$ use one representation $`v=a_1+a_2-a_3-a_4`$ to set $`F(v)=H(a_1)+H(a_2)-H(a_3)-H(a_4)`$, with $`F(0)=0`$. Thus

```math
F(v)+F(w)=F(v+w)+O(M)\qquad(v,w,v+w\in D). \tag{2}
```

A second consequence is important. If $`I,J`$ are disjoint with $`|I|+|J|\le p/2`$, their union avoids at least four of the twelve blocks, and $`y(I)-y(J)\in D`$, then

```math
c(I)-c(J)=F(y(I)-y(J))+O(M). \tag{3}
```

Indeed use four fresh blocks for the representation. At most $`p/2+4db\le p`$ positions enter (1).

There is a progression

```math
P=\left\{\sum_{l=1}^s n_l v_l: |n_l|\le m_l,\quad n_l\in\mathbb Z\right\},
  \qquad 1\le m_l\le p,\quad s=O(1)
```

with $`|P|\gg |V|`$, $`P-P\subseteq D`$ and injective parametrization. We include the proof. Use normalized Fourier coefficients $`\widehat f(\xi)=\mathbb E_x f(x)\exp(-2\pi i\xi\cdot x/p)`$ for $`f=1_E`$. Put $`S=\{\xi:|\widehat f(\xi)|\ge\beta^{3/2}/2\}`$. Parseval gives $`|S|\le4/\beta^2`$ and $`\sum_{\xi\notin S}|\widehat f(\xi)|^4\le\beta^4/4`$. The normalized count of representations of $`x`$ in $`D`$ equals

```math
\sum_{\xi\in V}|\widehat f(\xi)|^4\exp(2\pi i\xi\cdot x/p).
```

It is positive whenever $`\|\xi\cdot x/p\|_{\mathbb R/\mathbb Z}\le1/8`$ for all $`\xi\in S`$, by taking real parts and retaining the zero frequency.

For $`k=d+|S|`$ consider the lattice

```math
\Lambda=\mathbb Z^k+
  \left\{(u/p,(\xi\cdot u/p)_{\xi\in S}):u\in\mathbb Z^d\right\}
```

using integer lifts of the frequencies. Its quotient by $`\mathbb Z^k`$ is $`V`$, and its covolume is $`p^{-d}`$. Choose $`k`$ independent lattice vectors successively of least Euclidean norm outside the previous real span. Their norms $`\lambda_1\le\cdots\le\lambda_k`$ are at least $`1/p`$, and $`\prod_l\lambda_l\le k^{k/2}p^{-d}`$. Indeed, in orthonormal coordinates adapted to these successive spans, a box with side lengths $`\lambda_l/\sqrt k`$ has interior injective modulo the lattice. A nonzero lattice difference between interior points with highest nonzero coordinate $`l`$ would lie outside the span of the first $`l-1`$ vectors and have norm below $`\lambda_l`$. Compare volumes with a fundamental domain.

Use the images of these vectors in $`V`$ as generators, with widths $`m_l=\lfloor1/(16k\lambda_l)\rfloor`$, dropping zero widths. All these sums lift to lattice points of norm at most $`1/16`$, so distinct coefficient tuples give distinct images and the differences satisfy the frequency bounds. The size is at least

```math
(16k)^{-k}\left(\prod_l\lambda_l\right)^{-1}
  \ge (16k)^{-k}k^{-k/2}|V|,
```

as required.

## 2. Uniform approximation in real coordinates

There are rational $`\theta_l`$ such that on the doubled box

```math
F\left(\sum_l n_l v_l\right)=\sum_l n_l\theta_l+O(M)\quad\bmod e,
  \qquad |n_l|\le2m_l. \tag{4}
```

The constant is independent of the widths. To see this, fix a generator $`v_l`$ and write $`N=2m_l`$. Take real lifts $`f(n)`$ of $`F(nv_l)`$ for $`0\le n\le N`$, with $`f(0)=0`$. Choose $`f(1)`$ integral and each next lift so that $`|f(n+1)-f(n)-f(1)|\le C M`$ by (2). Then for every $`a,b\ge0`$ with $`a+b\le N`$,

```math
|f(a+b)-f(a)-f(b)|\le CM
```

as a real inequality after enlarging the initial absolute constant if needed. Indeed this defect lies within $`CM`$ of $`e\mathbb Z`$, starts at zero for $`a=0`$, and changes by at most $`2CM`$ with each step of $`a`$. The gaps between intervals cannot be crossed since $`e>4CM`$. For $`g(n)=f(n)-nf(N)/N`$ and $`B=\max |g|`$, doubling gives $`|g(n)|\le(B+CM)/2`$ when $`n\le N/2`$. For $`n>N/2`$ use $`g(N)=0`$ and $`N-n`$ to bound $`|g(n)|\le(B+3CM)/2`$. Hence $`B\le3CM`$. Set $`\theta_l=f(N)/N`$. Use (2) with negation and then to add the bounded number of coordinate contributions, all partial sums lying in $`P-P`$. This proves (4).

Choose a maximal family of disjoint translates $`a_b+P`$ in $`V`$, including $`a_0=0`$. There are $`O(1)`$ centers and their translates of $`P-P`$ cover $`V`$. Fix for every $`g\in V`$ one choice

```math
g=a_{b(g)}+\sum_l n_l(g)v_l,\qquad |n_l(g)|\le2m_l,
```

with $`b(0)=0`$ and $`n(0)=0`$. For the next argument we need differences within a fixed center to be in the doubled box. Refine each center's box by splitting each integer interval $`[-2m_l,2m_l]`$ into two subintervals of diameter at most $`2m_l`$. Use the resulting bounded list of parts as the **states** $`b(g)`$, keeping the same original center $`a_{b(g)}`$ and $`n(g)`$. Thus $`g,g'`$ in the same state have $`|n_l(g)-n_l(g')|\le2m_l`$ for all $`l`$.

For each state occupied by some $`y_i`$ choose one representative position $`j_b`$. Introduce one parameter $`\theta_b^*=c_{j_b}`$, using an integer representative, and one generator $`y_{j_b}`$ for that state. Collect these after the $`s`$ progression parameters to make a vector $`\theta\in\mathbb Q^m`$, $`m=O(1)`$. Define $`\Phi:\mathbb Z^m\to V`$ using the corresponding generator list. Write $`n(g)`$ also for its extension by zero in the new coordinates. Denoting a unit vector in a state coordinate by $`e_b`$, put

```math
w_i=e_b+n(y_i)-n(y_{j_b}),\qquad b=b(y_i).
```

Then $`\Phi(w_i)=y_i`$, and by (3)–(4) there are rational $`u_i`$ with

```math
c_i\equiv w_i\cdot\theta+u_i\pmod e,\qquad |u_i|\ll M. \tag{5}
```

Put $`m_l=1`$ on the extra coordinates, and $`|v|_*=\max_l |v_l|/m_l`$ for coordinate vectors. Thus $`|w_i|_*\le2`$ and $`|n(g)|_*\le2`$.

## 3. Short closed walks

Partition the positions into $`O_A(1)`$ groups, each of size at most $`p/2`$ and avoiding at least four whole blocks. For example take the twelve blocks separately and split the unused positions into pieces of size at most $`\lfloor p/2\rfloor`$.

In any one group, take a list of distinct positions $`i_t`$ with arbitrary signs $`\epsilon_t\in\{1,-1\}`$. Let $`g_t`$ be the signed prefix sum of their $`y`$ labels, $`g_0=0`$. This gives a walk through the bounded set of states $`b(g_t)`$. Give its edge at step $`t`$ the integer vector

```math
d_t=\epsilon_t w_{i_t}-n(g_t)+n(g_{t-1}),\qquad |d_t|_*\le6.
```

Its image under $`\Phi`$ is the difference of the two corresponding centers. Put $`u_t'=\epsilon_t u_{i_t}`$. The adjusted prefix values

```math
R_t=\sum_{j\le t}(d_j\cdot\theta+u'_j)\pmod e
```

at any two visits to the same state differ by $`O(M)`$ in circle distance. Indeed the segment difference is its signed label sum minus $`(n(g_t)-n(g_{t'}))\cdot\theta`$, and (3)–(4) apply because the two visits have coordinate differences in the doubled box. Assign to each visited state the value $`R`$ at its first visit. Each edge value $`d_t\cdot\theta+u'_t`$ then differs modulo $`e`$ from the difference of the assigned endpoint values by $`O(M)`$.

In the directed graph formed by the walk edges, every directed simple cycle therefore has vector sum $`z`$ satisfying

```math
\Phi(z)=0,\qquad |z|_*\ll 1,\qquad \|z\cdot\theta\|_e\ll M. \tag{6}
```

Indeed it has bounded length, the state values telescope, and $`u'_t=O(M)`$. This applies even when the cycle edges are not consecutive. A simple path from the initial state to the final state, obtained by deleting cycles from the walk, has bounded length. Its sum of $`d_t\cdot\theta+u'_t`$ differs modulo $`e`$ from the final $`R_t`$ by $`O(M)`$, by the same endpoint calculation.

For each of the given signed equations take one such walk in each group using its positive and negative positions. Delete cycles and let $`z`$ be the sum, over those groups, of the remaining simple path vectors plus $`n(g_{\mathrm{end}})`$ for each walk. This vector satisfies (6) with constants depending on $`A`$. Its image is zero since the equation has total $`y`$-sum zero. Its norm is bounded because each remaining path is short. Its pairing with $`\theta`$ agrees up to $`O_A(M)`$ modulo $`e`$ with the signed label sum in the equation, by the preceding path estimate and (5). That sum has a representative of size at most $`M`$.

## 4. Bounded relations and a correction

We justify the following elementary linear algebra step. Fix $`B\ge1`$. Any family $`\mathcal Z\subseteq\ker\Phi`$ with $`|z|_*\le B`$ has rational coordinates with bounded numerators and denominators, depending only on $`B,m`$, relative to any maximal independent subfamily $`z_1,\dots,z_k`$ in its real span. Moreover for given real targets $`a_j`$ of magnitude at most $`M'`$ there is a vector $`\lambda`$ satisfying

```math
z_j\cdot\lambda=a_j,\qquad
|\lambda_l|\ll_{B,m} M'/m_l.
```

It is rational for rational targets. Indeed scale each coordinate by $`1/m_l`$. Distinct points of the scaled kernel are separated by Euclidean distance at least one. Otherwise their difference would vanish in the extra coordinates and give a nonzero vector of the original progression box mapping to zero, contrary to injectivity. In the span of the scaled $`z_j`$, the scaled kernel is a lattice of rank $`k`$, with covolume at least the volume of a radius-$`1/2`$ ball there by disjointness of the open ball translates. The scaled $`z_j`$ span a parallelepiped of volume at most $`(B\sqrt m)^k`$. Thus they generate a sublattice of bounded index, which bounds denominators. Their least singular value is bounded below by a positive constant depending only on $`B,m`$, since the product of singular values is their volume and each is bounded above. This bounds the coordinates and supplies a bounded solution for the scaled system, for example the least Euclidean norm solution, which is rational by the Gram matrix formula when the data are rational. Dividing its coordinates by $`m_l`$ gives the asserted solution. The case $`k=0`$ is immediate.

Apply this to the simple cycle vectors from every signed walk of distinct positions in every group, including walks not used by the given equations, and to all the shortened vectors of equations, with $`B=O_A(1)`$ as in (6). For each $`z`$ let $`a(z)`$ be the small signed representative of $`z\cdot\theta`$ modulo $`e`$. The bounded rational relations among the vectors hold exactly among the $`a(z)`$. Indeed, express one $`z`$ in the chosen subfamily and clear the bounded denominators. The same integer relation on the $`a(z)`$ is zero modulo $`e`$ and has absolute value $`O_A(M)<e`$. Choose the rational $`\lambda`$ above with $`z_j\cdot\lambda=a(z_j)`$. We have proved

```math
z\cdot(\theta-\lambda)\equiv0\pmod e\quad(z\in\mathcal Z),\qquad
|\lambda_l|\ll_A M/m_l. \tag{7}
```

Set $`x_i=w_i\cdot\lambda+u_i`$. On each original signed equation, the total vector $`\sum_i\epsilon_i w_i`$ is a sum of deleted simple cycle vectors and the shortened vector. Therefore (5) and (7) show that the new signed sum is congruent to $`s_{IJ}`$ modulo $`e`$.

For completeness we verify that no large real discrepancies accumulated. On any group walk form the real prefix values

```math
R'_t=\sum_{j\le t}(d_j\cdot\lambda+u'_j).
```

Each edge increment is $`O_A(M)`$ by (7). At two visits to the same state, the difference of $`R'_t`$ is $`O_A(M)`$ **modulo** $`e`$, since the intervening closed walk decomposes into simple cycles, and (7) lets us compare to $`R_t`$. These facts bound all $`R'_t`$ by $`O_A(M)`$ as real numbers. In fact the residues visited lie in the union of boundedly many arcs of radius $`O_A(M)`$ centered at first visits. Enlarge the arcs by the maximum step size. The piecewise linear real path through the $`R'_t`$ lies in their inverse image under reduction modulo $`e`$. The total arc length is $`O_A(M)<e`$, so the connected component of this inverse image containing zero has length $`O_A(M)`$. Adding $`n(g_{\mathrm{end}})\cdot\lambda`$ shows every group sum is $`O_A(M)`$, and summing over the bounded number of groups gives the bound for every signed sum. For the original equations the congruences are therefore equalities for sufficiently large $`C_A`$. This proves the lemma. $`\square`$
