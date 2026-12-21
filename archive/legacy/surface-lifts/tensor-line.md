# A rational-line threshold via integral matrices of order two

[Main results and proof index](README.md)

In the setting of [Asymmetric line](asymmetric-line.md), the conclusion holds under the weaker condition

```math
7\rho+4\xi>3. \tag{1}
```

In particular it holds for $`\rho\ge3/7`$ and every fixed $`\xi>0`$. This argument uses Sections 1–5 of that proof. The elementary version alone suffices for the surface theorem.

## 1. Fixing the matrix residues

Assume failure as in the first note. Use its final restriction and notation, so $`f_j,g_j`$ are integral binary coefficient vectors and

```math
y_i m_i f_j(u_i)\equiv z_j n_i g_j(u_i)\pmod M.
```

Here $`M=N^{\mu+o(1)}`$ with $`2+\xi\le\mu\le5`$, and the row size exponent is $`\rho`$. In particular

```math
\begin{gathered}
D_j=[f_j,g_j]\ne0,\qquad
d=\gcd(M',D_j),\qquad M'\mid M,\quad M/M'=N^{o(1)},\\
G_0=M'/d=N^{\lambda+o(1)},\qquad
\rho+\xi\le\lambda\le1-\rho,\\
G_0\mid[f_j,f_k],\qquad G_0\mid[g_j,g_k].
\end{gathered} \tag{2}
```

The two projective directions determine one another throughout this restriction. Write $`\Delta=N^{\delta+o(1)}`$ for the maximal pair determinant of the row parameters and put $`v=2-a-b-\delta`$. Thus

```math
|D_j|\le N^{v+o(1)},\qquad v\le 2-\rho.
```

Choose two rows with $`N^{1-o(1)}`$ common original columns and pair determinant having gcd $`N^{o(1)}`$ with $`M`$. This follows by the power mean on degrees and the power-saving exception bound in Section 3 of the first note, choosing the error to tend slowly to zero. Renumber the rows as $`1,2`$ and keep the common columns. For

```math
Y_1=y_1m_1n_2,\qquad Y_2=y_2m_2n_1
```

we get

```math
(Y_1-Y_2) f_j(u_1)g_j(u_2)
\equiv -Y_2 [u_1,u_2]D_j \pmod M. \tag{3}
```

Consequently $`\gcd(Y_1-Y_2,M)\le d N^{o(1)}`$, since $`Y_2,[u_1,u_2]`$ have subpower gcd with $`M`$.

Partition the columns according to their signed determinant $`D_j=D`$. There are at most $`N^{v-\mu+\lambda+o(1)}`$ choices by (2). In each part put $`X_j=f_j g_j^\top`$. All these matrices agree modulo an integer $`G\mid G_0`$ of size $`N^{\lambda+o(1)}`$. Indeed (3) first gives equality of $`f_j(u_1)g_j(u_2)`$ modulo $`M/\gcd(M,Y_1-Y_2)`$, whose gcd with $`G_0`$ is at least $`G_0/N^{o(1)}`$ by (3) and (2), including prime powers. Fix one column in the part, denoted by subscript 0. By the last two divisibilities of (2),

```math
f_0(u_1)g_0(u_2) X_j
\equiv f_j(u_1)g_j(u_2)X_0\pmod{G_0}.
```

This gives the assertion on removing one subpower gcd, since both anchor edges at column 0 were original edges.

Within a part the number of labels giving any fixed paired projective direction is subpower. The two positive coefficient gcds have product dividing $`|D|`$ and in fact their product is fixed by $`D`$ and the primitive directions. There are subpower many choices by the divisor bound. Once the two coefficient vectors are specified, an anchor congruence leaves at most a subpower number of labels. It therefore suffices to count paired directions, taking one representative of each. Throughout, all sizes and constants implicit in exponents are uniform over the parts.

## 2. A small extra linear test

After a common unimodular change of the two coefficient systems we may suppose

```math
|f_i|\le F_i,\qquad |g_i|\le H_i,\qquad
F_i=N^{1-a+o(1)}b_i,\qquad H_i=N^{1-b+o(1)}b_i\qquad(i=1,2),
```

where the subscripts in these bounds are coordinates rather than label indices. The common widths $`b_i`$ satisfy $`b_1 b_2\asymp1/\Delta`$ and $`b_i\gg1/\Delta`$. Here is the construction. Take a pair of row parameters attaining $`\Delta`$ and let $`U`$ have those rows. Under the map $`f\mapsto Uf`$ the integral lattice has covolume $`\Delta`$ and the two families have sup-norm bounds $`N^{1-a+o(1)}`$, $`N^{1-b+o(1)}`$. Choose a shortest nonzero lattice vector of length $`s`$ and reduce a completing basis vector to parallel component of length at most $`s/2`$. Its transverse component has size $`\Delta/s`$, so $`1\le s\ll\sqrt\Delta`$. In that basis a vector of norm at most $`R`$ has coordinates of size $`O(R/s),O(Rs/\Delta)`$. This gives the asserted bounds, and the basis change and its inverse have polynomial height. Take orientation preserving changes for definiteness. Enlarge the common constants so that the two width lists are proportional.

Let

```math
V=(F_1 F_2 H_1 H_2)^{1/2}=N^{v+o(1)}.
```

The integral matrices $`Y=(X-X_0)/G`$ are symmetric, since $`X_{12}-X_{21}=D`$ in each part. The rank-one identities $`\det X=\det X_0=0`$ give

```math
\mathcal L(Y):=(X_0)_{22}Y_{11}
  -((X_0)_{12}+(X_0)_{21})Y_{12}+(X_0)_{11}Y_{22}
\equiv0\pmod G. \tag{4}
```

The gcd of the three coefficients with $`G`$ is subpower. Indeed the coefficient content and the entry content of $`X_0`$ have the same prime valuations. If the diagonal entries and the sum of the off-diagonal entries are divisible by $`p^j`$, an off-diagonal entry of smaller valuation would force both to have that smaller valuation, contradicting equality of their product with the product of the diagonal entries. The entry content is the product of the two coefficient gcds, each with subpower gcd against $`M`$.

Take the lattice of linear forms in $`Y_{11},Y_{12},Y_{22}`$ generated by the three integral coordinate forms and $`\mathcal L/G`$. Its covolume is $`G^{-1}N^{o(1)}`$ by this gcd bound, and every such form has integral values on the matrices $`Y`$. Scale its coordinates by

```math
F_1 H_1/G,\qquad V/G,\qquad F_2 H_2/G.
```

Since the product of these scales is $`(V/G)^3`$, there is a nonzero lattice form whose value on the specified $`Y`$ is bounded in absolute value by $`N^{o(1)} V/G^{4/3}`$. This follows by the elementary lattice short-vector bound in dimension three, or by putting a cube of volume twice the scaled covolume into a fundamental domain and subtracting two points. The form's coefficients are rational of polynomial height since the widths are bounded above and below by fixed powers of $`N`$ and denominators divide $`G`$.

In terms of $`X`$ this supplies a nonzero **symmetric integral** matrix $`S`$ of polynomial height such that

```math
f^\top Sg\quad\text{takes at most}\quad
N^{o(1)}(1+V/G^{4/3})\quad\text{values}. \tag{5}
```

Indeed assign half the middle coefficient to each off-diagonal, since $`Y`$ is symmetric, and then clear the denominators. Translation by $`X_0`$ and the common scaling do not change the number of values.

## 3. The nonsingular quadratic

Write $`J=\bigl(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\bigr)`$, so $`f^\top Jg=D`$. Suppose first $`\det S\ne0`$. Fix a value $`f^\top Sg=t`$ from (5). There are only subpower many paired directions.

To prove it, the quadratic

```math
Q(f)=\det(J^\top f,S^\top f)=-f^\top S f
```

is nonsingular. Its zero locus has at most two projective directions, which settle those pairs by the separate injectivity. If $`\det(D S-tJ)=0`$, the matrix $`DS-tJ`$ is nonzero of rank one, and $`f^\top(DS-tJ)g=0`$ forces one of at most two fixed directions on one of the sides. Otherwise solve for $`g`$ by Cramer's rule. Up to a fixed signed permutation, $`Q(f)g`$ is $`(D S-tJ)^\top f`$. Applying the adjugate gives

```math
Q(f)\mid \det(D S-tJ)\gcd(f_1,f_2).
```

The last gcd divides $`D`$, so only subpower many nonzero values of $`Q(f)`$ occur.

For clarity, a nonsingular integral binary quadratic with coefficients of polynomial size takes any prescribed nonzero value of polynomial size at only $`N^{o(1)}`$ integer pairs of polynomial size, uniformly. By a bounded invertible change arrange for the leading coefficient to be nonzero and complete the square. One obtains an injective map into solutions

```math
x^2-d_1 y^2=n_1
```

with $`d_1`$ a nonzero squarefree integer, after absorbing a square factor into $`y`$, and $`n_1`$ nonzero. All sizes remain polynomial. The case $`d_1=1`$ follows by factoring. Otherwise remove the coordinate gcd at a divisor cost to obtain primitive solutions, renaming the right side $`n_1`$. Then $`y`$ is invertible modulo $`|n_1|`$ and $`x/y`$ is a square root of $`d_1`$ there. The number of such roots is at most $`4\cdot 2^{\omega(|n_1|)}`$ by squarefreeness and the elementary prime-power square-root count. For two solutions giving the same residue, the quotient of the corresponding $`x+y\sqrt{d_1}`$ belongs to $`\mathbb Z[\sqrt{d_1}]`$ and has norm one, as seen by multiplying by the conjugate. There are boundedly many such quotients for negative $`d_1`$. For positive $`d_1`$ their absolute values and inverses are polynomially bounded and any absolute value greater than one is at least two, by taking the trace. Ratios again have integral coefficients and norm one. Thus there are $`O(\log N)`$ possibilities up to signs. This proves the asserted bound and the claim in the nonsingular case.

## 4. Parallel shifts in the singular case

Suppose $`S`$ has rank one. Then it is a nonzero rational multiple of $`\ell\ell^\top`$ for a primitive integer vector $`\ell`$ of polynomial height. Use coordinates

```math
f=(x,z),\qquad g=(y,w)
```

in which $`x=\ell^\top f`$ and $`y=\ell^\top g`$, by completing $`\ell^\top`$ to a unimodular matrix of polynomial size. The determinant $`D=xw-yz`$, the congruence of all $`X=fg^\top`$ modulo $`G`$ and (4) persist in these new coordinates. In particular the numbers $`xy`$ are still bounded in count by (5). Discard the at most two directions with $`xy=0`$. Put

```math
U=\max_i |\ell_i|F_i,\qquad W=\max_i|\ell_i|H_i.
```

Thus $`|x|\le2U,\ |y|\le2W`$, and $`U W\gg V/\Delta`$. For a fixed $`x`$, the possible $`z`$ lie in an interval of length $`O(F_1 F_2/U)`$ since increasing $`z`$ by one moves the original two-vector in the direction $`(-\ell_2,\ell_1)`$ up to sign. Similarly the $`w`$ interval at fixed $`y`$ has length $`O(H_1 H_2/W)`$.

There is a second bound for the number of products. Write

```math
H=\gcd(G,xy,xw+yz).
```

This is independent of the column because $`X`$ is fixed modulo $`G`$. In (4) the last two coefficients are divisible by $`H`$ and the first coefficient has gcd $`N^{o(1)}`$ with $`H`$ by the content observation there. Thus $`Y_{11}`$ is a multiple of $`H`$ up to a common subpower factor. It follows that the number of possible $`xy`$ is at most

```math
K=N^{o(1)}
  \left(1+\min\left\{V/G^{4/3},\,UW/(GH)\right\}\right). \tag{6}
```

Fix $`x,y`$ and write $`r=\gcd(x,y)`$, $`x=r x'`$, $`y=r y'`$. Thus $`r\mid D`$. Starting at one solution to the determinant equation with the required congruences, every other solution has

```math
(z,w)\longmapsto(z+x'k,w+y'k)
```

for an integer $`k`$. The congruence of $`X`$ modulo $`G`$ requires

```math
G\mid r x'y'k,\qquad
G\mid (x'w+y'z)k+x'y'k^2. \tag{7}
```

Within an interval of length $`L`$, these conditions admit at most

```math
N^{o(1)}(1+L\sqrt H/G) \tag{8}
```

integer $`k`$.

To verify (8), work modulo $`p^n\Vert G`$ with $`v_p(0)=+\infty`$, and put

```math
\alpha=v_p(r),\qquad \beta=v_p(x'y'),\qquad
\gamma=v_p(x'w+y'z),\qquad c=\min(n,\beta,\gamma).
```

The local valuation of $`H`$ is $`h=\min(n,2\alpha+\beta,\alpha+\gamma)`$. The product of $`p^c`$ over the primes in question is subpower. Indeed if $`p`$ divides $`x'`$ then $`y'`$ is a unit and $`p^c\mid z`$, so $`p^c`$ divides both coordinates of $`f`$. Use $`g`$ in the other case. These gcds with $`G`$ are subpower by the original anchor edges.

When $`c=n`$ no restriction is needed. If $`\gamma<\beta`$ with $`c<n`$, the second condition forces $`p^{n-c}\mid k`$. In the remaining case $`c=\beta<n`$, divide both congruences by $`p^c`$ and work modulo $`p^m`$ with $`m=n-c`$. The first condition puts $`k`$ in one residue class modulo $`p^{(m-\alpha)_+}`$. The second becomes

```math
k(k+A)\equiv0\pmod {p^m},\qquad v_p(A)=\gamma-c
```

where this valuation can be truncated at $`m`$. Of $`k,k+A`$, one must have valuation at least $`m/2`$ and the smaller valuation is at most $`v_p(A)`$. Thus there are at most two residue classes modulo $`p^{m-\min(\lfloor m/2\rfloor,\gamma-c)}`$. Combining with the first gives at most two classes with exponent of the modulus at least

```math
m-\min\{\alpha,\lfloor m/2\rfloor,\gamma-c\}
\ \ge\ n-c-h/2.
```

The Chinese remainder theorem now gives (8), since $`2^{\omega(G)}=N^{o(1)}`$.

## 5. Summation

Dyadically take $`|x|\asymp X_1,\ |y|\asymp X_2`$ and fix $`r\mid D`$. The number of ordered pairs $`(x,y)`$ is at most

```math
N^{o(1)}\min(K,X_1 X_2/r^2)
```

by (6), the divisor bound and divisibility by $`r`$. For each pair the interval of the shift parameter has length at most a constant times

```math
\min\left\{\frac{F_1 F_2 r}{U X_1},
  \frac{H_1 H_2 r}{W X_2}\right\}
  \le\frac{V r}{\sqrt{UW X_1 X_2}}.
```

Using (8), and taking the geometric mean of the two pair-count bounds for the term involving interval length, gives at most

```math
\begin{aligned}
  N^{o(1)}\left(K+\frac{\sqrt H}{G}
    \frac{V\sqrt K}{\sqrt{UW}}\right)
  &\le N^{o(1)}
    \left(1+\frac{V}{G^{4/3}}+
    \sqrt{\frac{V\Delta}{G}}+
    \frac{V}{G^{3/2}}\right).
\end{aligned}
```

Here use $`K\le N^{o(1)}(1+UW/(GH))`$ in the square root and $`UW\gg V/\Delta`$. The number of bands and choices for $`r`$ is subpower.

Combining the two cases and restoring the possible signed determinants $`D`$, the requirement of $`N^{1-o(1)}`$ labels gives

```math
1\le v-\mu+\lambda+
  \max\left\{0,v-\frac43\lambda,
  \frac{v+\delta-\lambda}2\right\}.
```

The three terms after addition are at most, respectively,

```math
1-2\rho-\xi,\qquad
2-\frac73\rho-\frac43\xi,\qquad
  \frac32-\frac32\rho-\xi.
```

Indeed $`v\le2-\rho,\ v+\delta\le2`$ and $`\rho+\xi\le\lambda\le1-\rho`$. Each expression is strictly below one by (1). This proves the claim.
