# Noncentral escape over a translated progression

[Main results and proof index](README.md)

We prove an uncapped estimate over any fixed number of translated progressions with a common step. It includes linear progressions. There is no restriction on the sizes of the shifts or the step other than a polynomial bound.

## 1. Statement

Let $`K\ge1`$ be fixed. Take two lists of $`O(N)`$ distinct positive integers of polynomial size. Use ordered pairs $`x,y`$ from these lists satisfying

```math
H(x,y)=\frac{\max(x,y)}{\gcd(x,y)}\ge N^{2.70}. \tag{1}
```

Take $`U`$ from a bounded number of layers of labels

```math
u=\Gamma+jP,\qquad |j|\le K N,
```

where the shifts $`\Gamma`$ and common step $`P\ne0`$ are integers of polynomial size. Omit zero speeds. Signs and repetitions with bounded multiplicity are allowed.

For each $`x,y,u`$ take a shortest nonzero integer relation $`\mathbf a`$ in sup norm, allowing zero coordinates. At uniform time $`t`$ modulo one let $`R_{xyu}(t)`$ denote the indicator of

```math
\mathbf e=N((x,y,u)t-\mathbf n)\in[-K,K]^3,\quad
\mathbf n\in\mathbb Z^3,\quad \mathbf a\cdot\mathbf n\ne0.
```

Set

```math
\lambda(t)=\min_{(j,m)\in\mathbb Z^2\setminus\{0\}}
\max(|j|/N,|N(jPt-m)|).
```

**Proposition.**

```math
\lim_{\delta\downarrow0}\limsup_{N\to\infty}
\sum_{x,y,u}\int R_{xyu}(t)1_{\{\lambda(t)<\delta\}}\,dt=0. \tag{2}
```

The sum need not be truncated by the number of active pairs or labels. No sparsity or center restrictions beyond (1) are required. By compactness of the affine fibers this is escape from compact subsets of the lattice observation space with any fixed number of shifts and fixed levels. The statement remains true if the zero level is also kept on triples of shortest height at least $`N^{1+\xi}`$, for any fixed $`\xi>0`$, by the zero-level estimate below.

## 2. A congruence on two numerators

We need the following consequence of [the slice calculation](transfer.md#1-a-measure-for-one-triple). With $`u`$ now any integer, let

```math
\mathbf v=(x,y,u),\quad G=\gcd(x,y,u),\quad
D=\|\mathbf v\|_\infty/G,\quad \mathbf v_0=\mathbf v/G,
  \quad L=|\mathbf a|_2/N.
```

Here $`D\ge H(x,y)`$ and $`L\ll\sqrt D/N`$ by the elementary relation bound. Indeed the values of $`\mathbf v_0\cdot q`$ on an integer cube of side $`C\sqrt D`$ collide for a sufficiently large constant $`C`$ by counting.

For any closed convex symmetric body $`E\subset[-K,K]^3`$ centered at the origin, and integers $`a,b,c`$ with $`c>0`$, $`\gcd(a,b,c)=1`$, $`c\mid ax+by`$, we have

```math
N^3\Pr\left(\mathbf e\in E,\ \mathbf a\cdot\mathbf n\ne0,\
  c\mid a n_x+b n_y\right)
  \le \frac{\operatorname{vol}(E)}{c}+O_K(N^{-.35}). \tag{3}
```

Also,

```math
N^3\Pr(\mathbf e\in E,\ \mathbf a\cdot\mathbf n=0)
  \ll_K 1/L+N^2/D. \tag{4}
```

To prove these bounds choose $`q`$ so that $`(\mathbf v_0,q)`$ is an integral basis of $`\ker_{\mathbb Z}\mathbf a`$ and take $`\mathbf a\cdot p=1`$. At level $`\ell`$ write $`\mathbf n=\ell p+jq+s\mathbf v_0`$ with $`s`$ modulo $`G`$. Let $`B_1,B_2,B_3`$ be the values of the row $`(a,b,0)`$ on this ordered basis $`(p,q,\mathbf v_0)`$ and $`d=\gcd(B_2,B_3,c)`$. The congruence is soluble only for $`d\mid\ell`$, since $`\gcd(B_1,d)=1`$ by unimodularity. On such levels its density is $`d/c`$. Indeed $`c\mid G B_3`$, and averaging over $`s`$ then $`j`$ gives the same density as on two independent residues modulo $`c`$. The acceptance fraction over $`s`$ is constant on one residue class of $`j`$ and zero elsewhere.

In scaled error space the lines indexed by $`j`$ in the level plane are separated by $`N|\mathbf a|_2/|\mathbf v_0|_2`$. The length in $`E`$ on a line parallel to $`\mathbf v_0`$ is unimodal in the transverse coordinate on this plane, of variation $`O_K(1)`$ by convexity and the diameter bound. Summing on the indicated residue class gives a mesh error $`O_K(N^2/D)`$ in the normalization $`N^3`$ for the probability on that level, since the line lengths carry factor $`N^2/|\mathbf v_0|_2`$ after summing over the $`G`$ lifts. The main term is

```math
\frac{d}{cL} F(-\ell/L),
```

where $`F(s)`$ is the section area of $`E`$ at signed distance $`s`$ along the normal $`\mathbf a/|\mathbf a|_2`$. This calculation with $`c=1`$ immediately gives (4). The section profile is even and nonincreasing on the positive axis by the planar Brunn–Minkowski inequality. Its sum over **nonzero** multiples of $`d`$ is bounded by the corresponding integral times $`L/d`$. The mesh errors cost

```math
O_K((1+L)N^2/D)=O_K(N^{-.35})
```

in total by (1). This proves (3). In particular (3) with $`c=1`$ and the additional constraint $`|e_u|\le\eta`$ in the cube costs $`O_K(\eta+N^{-.35})`$ in the same normalization, uniformly in the third speed.

## 3. Short simultaneous relations at the small lattice vector

Work where $`\lambda<\delta<1/4`$. Choose a primitive shortest lattice vector, changing its sign if necessary, with

```math
1\le j\le\delta N,\qquad |N(jPt-m)|\le\delta,\qquad
\gcd(j,m)=1.
```

Pairs with $`x n_y-y n_x=0`$ can first be dropped from (2) at a cost tending to zero. Indeed this equality implies divisibility of $`n_x`$ by $`x/\gcd(x,y)`$, so use (3) with $`a=1,b=0,c=x/\gcd(x,y)`$ if $`x\ge y`$, and interchange the roles otherwise.

Write $`w=jP`$. Take the unique primitive integral simultaneous relation with $`c>0`$,

```math
ax+by+cw=0,\qquad a n_x+b n_y+c m=0,
  \qquad h=\max(|a|,|b|,c). \tag{5}
```

It exists by the nonzero pair determinant. For this section suppose $`h\le N^{1.01}`$. The speed relation gives the point

```math
(a,b,r)=(a,b,cj)\in\mathcal L_{xy}:=
  \{(s,t',r)\in\mathbb Z^3:sx+t'y+rP=0\}.
```

This point is primitive. A prime dividing $`a,b,r`$ could not divide $`c`$, so would divide both $`j`$ and $`m`$. For each candidate $`(a,b,r)`$ and $`c\mid r`$, $`j=r/c`$, (5) imposes

```math
c\mid a n_x+b n_y,\qquad |a e_x+b e_y|\le c\delta.
```

Hence by (3) the normalized probability at each fixed $`u`$ is at most

```math
O_K(1/h+N^{-.35}). \tag{6}
```

Indeed the slab in the cube has volume $`O_K(\min(1,c\delta/\max(|a|,|b|)))`$. At least one of $`a,b`$ is nonzero.

For a dyadic band $`H\le h<2H`$, $`H\le N^{1.01}`$, consider the lattice points of $`\mathcal L_{xy}`$ in the box

```math
|a|,|b|\le2H,\qquad |r|\le2H\delta N.
```

If these span rank two, their number is

```math
O(H^2N/H(x,y))=O(H^2 N^{-1.70}).
```

To verify this, scale the box to a unit cube. The cross product of a basis of the original saturated lattice is the primitive normal up to sign. Under scaling the first two entries divide by $`4H^2\delta N`$, so the scaled covolume is at least $`H(x,y)/(4H^2\delta N)`$. In rank two the scaled lattice has two bounded independent vectors. Thus its covering radius in its plane is bounded and counting by translates of a bounded fundamental region gives the asserted upper bound. If the points span rank at most one there is at most one primitive vector with $`r>0`$.

In both cases the number of choices of $`c`$ given $`r`$ is $`N^{o(1)}`$. Thus in (6) the mesh errors sum to $`o(1)`$ uniformly for fixed $`x,y,u`$, since $`2(1.01)-1.70=.32<.35`$. The rank-two terms $`1/h`$ likewise sum to $`o(1)`$ by $`H N^{-1.70+o(1)}`$ per band.

For the rank-one term let $`r_{xy}`$ be the unique positive last coordinate when the primitive point exists and omit other pairs. With $`\theta=1/8`$ define

```math
U_\theta(r)=\sum_{c\mid r} c^{-\theta}.
```

The number of $`c\le 2H`$ dividing $`r`$ is at most $`(2H)^\theta U_\theta(r)`$. For real $`M\ge0`$,

```math
\sum_{1\le r\le M} U_\theta(r)^8\ll M.
```

Indeed expand and count multiples of the least common multiple. Each prime contributes $`1+O(p^{-1-\theta})`$ to the resulting Euler product, by summing eight geometric series and using $`p^{-1}`$ whenever a valuation is positive.

For fixed $`r`$, at most $`O(H^2N)`$ pairs $`x,y`$ have $`r_{xy}=r`$. Choose the nonzero row $`(a,b)`$ and one label, then solve for the other label with a nonzero coefficient. Consequently

```math
\frac1{N^2}\sum_{x,y} U_\theta(r_{xy})^8\ll H^3\delta.
```

By Hölder the contribution of the rank-one terms $`1/h`$ averaged over the pairs on the scale $`N^2`$ is at most

```math
O_K(H^{-1+\theta+3/8}\delta^{1/8}).
```

Summing the dyadic series and using that there are $`O(N)`$ choices for $`u`$ proves that the short simultaneous relations cost $`O_K(\delta^{1/8})+o(1)`$ in (2).

## 4. Longer simultaneous relations

Fix $`0<\eta<1`$ and subsequently take $`\delta<\eta/2`$ sufficiently small in terms of $`K`$. At a time with $`\lambda<\delta`$ each affine layer contributes at most $`O_K(1/\lambda)`$ hits in the stated window. In fact differences of these points are bounded linear lattice vectors, each necessarily parallel to the shortest vector, since an independent pair in the unimodular lattice has determinant of absolute value at least one.

If $`h>N^{1.01}`$ in (5), consider the multiples $`1\le l\le\eta/\lambda`$ of the shortest vector. Each gives a linear hit at $`w'=ljP`$ with $`lj\le\eta N`$ and scaled error of size at most $`\eta`$. The simultaneous relation with $`x,y`$ reduces from $`(la,lb,c)`$ by division by $`\gcd(l,c)`$. Its height is at least $`h/\gcd(l,c)`$. The integer $`c`$ is polynomially bounded, since the simultaneous relation is a primitive cross product in (5) with $`t`$ lifted into $`[0,1]`$. Thus a proportion $`1-o(1)`$ of these multiples have simultaneous height above $`N^{1.005}`$. Indeed, the exceptional proportion is at most

```math
\sum_{\substack{d\mid c\\ d>N^{.005}}}\frac1d
  \le N^{-.005}\tau(c)=o(1).
```

It follows pointwise for fixed $`x,y`$ that the number of contributing $`u`$ in this case is at most $`O_K(1/\eta)`$ times the count of the linear hits just described at simultaneous height above $`N^{1.005}`$. For each such possible speed $`w'`$ use (3) with $`c=1`$ at the shortest **speed** relation on $`x,y,w'`$ and the error cube narrowed to $`|e_{w'}|\le\eta`$. If this speed relation has zero numerator level, it is the primitive simultaneous relation up to sign, so (4) gives an additional normalized cost $`O_K(N^{-.005})`$. Thus the total in (2) from these pairs is at most

```math
O_K\left(\frac1\eta\cdot \frac{N^2(\eta N)}{N^3}
(\eta+N^{-.005})\right).
```

Take $`N\to\infty`$ and then $`\delta\downarrow0`$, followed by $`\eta\downarrow0`$. Together with §3 this proves (2).
