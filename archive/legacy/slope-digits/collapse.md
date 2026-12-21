# A rank-one restriction of the quadratic forms

[Main results and proof index](README.md)

Use [the eight directions](interpolate.md) and the [coefficient bounds](contents.md). In this chapter we also allow many patches at each pair, all with the same $`k=8`$ steps $`s_i`$ but varying $`z_0`$. Assume all the chosen labels are distinct at a given pair, also between different patches.

## 1. Homogeneous variables

Homogenize $`P,R`$ to degree two, and $`Q,Z`$ to degree one with coordinate $`X_0`$. Write $`X=(1,x)`$ at the original arguments. Let $`A,B`$ be the integral symmetric bilinear forms with $`A(X,X)=2P(X)`$ and $`B(X,X)=2R(X)`$. Thus

```math
vA+wB=Q\otimes Z+Z\otimes Q. \tag{1}
```

The index $`0`$ refers to the constant coordinate. Put $`t_0=0`$ and $`t_i=t=0.007`$ otherwise. The coefficient bounds apply with some $`0\le f\le 3\eta+o(1)`$, where $`|d_x|=N^{f+o(1)}`$ on the retained arguments. In particular for

```math
a_*=\alpha+f+2\eta,\qquad c_*=\alpha+f+\eta
```

we have

```math
|A_{ij}|,|B_{ij}|\le N^{a_*-t_i-t_j+o(1)},\qquad
|Q_i|\le N^{c_*-t_i+o(1)}.
```

Take $`D>0`$ the content of $`Q`$, write $`Q=Dq`$ and put $`m=w/(v,w)=N^{\mu+o(1)}`$. The linear form $`q`$ is primitive. On integral vectors in $`\ker q`$, the form $`A`$ takes values divisible by $`m`$ by (1).

## 2. Rank on the kernel

The restriction of $`A`$ to $`\ker q`$ has rank one over the rationals. Rank zero is impossible, since then the polynomial $`P`$ would vanish on that hyperplane and be divisible by $`Q`$, contradicting [coprimality](interpolate.md#3-lowering-the-degree-on-a-line) after dehomogenizing.

Choose an integral vector $`r`$ of size $`N^{o(1)}`$ with $`b=q(r)\ne0`$ and $`(b,m)=N^{o(1)}`$. For instance choose its coordinates independently in $`[1,\lceil\log N\rceil]`$. At each $`p^e\mid m`$ one coefficient of $`q`$ is a unit modulo $`p`$, so the probability $`p^e\mid b`$ is at most $`p^{-e}+1/\lceil\log N\rceil`$. Thus the expected log gcd is $`o(\log N)`$ by summing these bounds times $`\log p`$, first over prime powers through a large fixed cutoff and then bounding the rest by a small multiple of $`\log m`$. This gives the choice since $`m=N^{\mu+o(1)}`$.

The vectors $`Y_i=b e_i-q_i r`$ span $`\ker q`$. Every two-by-two minor of $`(A(Y_i,Y_j))`$ is divisible by $`m^2`$. It is also divisible by $`b^2`$ since

```math
Y_i\wedge Y_j=b\big(b e_i\wedge e_j-q_j e_i\wedge r-q_i r\wedge e_j\big)
```

and the minor evaluates the exterior square of $`A`$ on two such bivectors. After division by $`b^2`$, its magnitude is at most $`N^{2a_*+2c_*+o(1)}`$. But $`a_*+c_*\le2+7\eta+o(1)<\mu`$. Since $`(b,m)=N^{o(1)}`$, all these minors vanish, proving the rank assertion.

## 3. Short integral directions

For $`0\le i<j\le k`$ set $`Y_{ij}=q_i e_j-q_j e_i`$. These vectors span the kernel as well. The matrix

```math
\left(\frac{A(Y_{ij},Y_{ab})}{m}\right)_{ij,ab}
```

is integral symmetric of rank one. Hence it is $`h\,\ell\ell^\top`$ for a primitive integral vector $`\ell`$ and a nonzero integer $`h`$. Indeed take a primitive vector spanning its column space and use symmetry and the gcd of all coordinate products. Extend $`\ell`$ as a skew array by $`\ell_{ji}=-\ell_{ij}`$ and $`\ell_{ii}=0`$.

By the diagonal terms,

```math
|\ell_{ij}|\le D^{-1}N^{L-t_i-t_j+o(1)},\qquad
L=0.185,\quad (a_*+2c_*-\mu)/2\le L+o(1). \tag{2}
```

The final bound follows from $`3\alpha+3f+4\eta\le 3+10\eta+o(1)`$. Also $`\ell=q\wedge\lambda`$ for a rational covector $`\lambda`$. To see this, pair each $`Y_{ij}`$ against one fixed $`Y_{ab}`$ with $`\ell_{ab}\ne0`$ and divide by $`mh\ell_{ab}`$. For any three different indices $`a,i,j`$ the vector

```math
u=\ell_{ij}e_a-\ell_{aj}e_i+\ell_{ai}e_j
```

annihilates $`q,\lambda`$. Thus $`A(u,\cdot)`$ vanishes on $`\ker q`$ by the rank-one identity, and so does $`B(u,\cdot)`$ by (1). There are integers $`U,V`$ with

```math
A(u,\cdot)=Uq,\qquad B(u,\cdot)=Vq,\qquad
Uv+Vw=D Z(u). \tag{3}
```

Here integrality uses the primitivity of $`q`$.

## 4. Counting possible labels

Take any retained argument $`X=(1,x)`$ and $`1\le i<j\le k`$. Use $`X`$ in place of $`e_a`$ above, so

```math
u=\ell_{ij} X+r_i e_i+r_j e_j,\quad
r_i=-\ell(X,e_j),\qquad r_j=\ell(X,e_i).
```

This integral vector still annihilates $`q,\lambda`$. We have

```math
|\ell_{ij}|\le D^{-1}N^{L-2t+o(1)},\qquad
|r_i|,|r_j|\le D^{-1}N^{L-t+o(1)},\qquad
|u_b|\le D^{-1}N^{L-2t+t_b+o(1)}.
```

Consequently

```math
|A(u,X)|,\ |B(u,X)|\le D^{-1}N^{L-2t+a_*+o(1)}.
```

But $`|q(X)|=D^{-1}N^{\alpha+f+o(1)}`$, so $`|U|,|V|\le N^{L-2t+2\eta+o(1)}`$. Equation (3) takes the form

```math
Uv+Vw=D\big(\ell_{ij} Z(X)+r_i s_i+r_j s_j\big). \tag{4}
```

If $`\ell_{ij}\ne0`$, the total number of possible labels $`Z(X)`$ at a fixed pair $`v,w`$ over **all** patches is at most

```math
N^{5L-8t+4\eta+o(1)}\le N^{0.897+o(1)}.
```

Indeed sum over $`D\le N^{L-2t+o(1)}`$. The coefficients $`\ell_{ij},r_i,r_j`$ cost at most $`D^{-3}N^{3L-4t+o(1)}`$ on this range, and the remaining two coefficients give the stated exponent. Each choice fixes the label by (4). The $`k`$ steps are fixed throughout.

If $`\ell_{ij}=0`$ but $`r_i,r_j`$ are not both zero and $`(U,V)\ne(0,0)`$, equation (4) costs at most

```math
N^{1+4L-6t+4\eta+o(1)}
```

pairs $`v,w`$ over the entire system. Now $`D\le N^{L-t+o(1)}`$ and the cost in $`r_i,r_j`$ is at most $`D^{-2}N^{2L-2t+o(1)}`$. Each equation fixes one label of the pair from the other. The exponent is strictly below two.

## 5. The remaining dependence

Outside these exceptional pairs, consider a patch where $`\ell_{ij}=0`$ for all $`i,j>0`$. At least one of the $`\ell_{0i}`$ is nonzero. For every $`i,j>0`$ equation (3) with $`u=-\ell_{0j} e_i+\ell_{0i}e_j`$ has $`U=V=0`$, including when $`u=0`$, by §4. Thus $`Z`$ and $`Q`$ vanish on these vectors and $`A,B`$ annihilate them. Their span is a hyperplane in the last $`k`$ coordinates, necessarily the kernel of the nonzero row $`s`$.

Put $`s_*=\gcd(s_1,\ldots,s_k)>0`$ and $`y=(s/s_*)x`$. Consequently the dehomogenized $`P,R,Q`$ depend on $`x`$ only through $`y`$. This follows by writing any $`x`$ as a multiple of a fixed vector with $`y=1`$ plus an element of the kernel. The fixed vector may be chosen integral since $`s/s_*`$ is primitive, and with polynomial magnitude by the Euclidean algorithm in fixed dimension. We obtain integral univariate polynomials of polynomial magnitude of degrees at most two, two and one, respectively, with $`Q`$ still nonconstant. In the new coordinate the structural speed is $`z_0+s_* y`$. The coordinate $`y`$ need not run through an interval.
