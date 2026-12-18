# A distribution on missed times

[Main results and proof index](README.md)

Use the [contradiction setup](README.md#2-organization). Put $`\delta=\epsilon/16`$. Adjoin all labels in $`[1,\delta N]`$ and $`[(1-\delta)N,N]`$ to the truncated selection. More than $`\epsilon N/2`$ additions are still required for large $`N`$. Call a time missed if the enlarged list gives no strict hit, meaning a norm less than $`1/N`$.

## 1. Controlling individual labels

Choose a [Farey gap](../primitive-removal/repair.md#1-finding-many-disjoint-sets-of-absences) of order $`N`$ containing a missed time, with denominators $`q,r`$ and relative position $`s\in[0,1]`$. Use the coordinates there with second column reversed to get determinant one. With $`X=q/N`$, $`Y=r/N`$ we have

```math
B=\begin{pmatrix}X&-Y\\s/Y&(1-s)/X\end{pmatrix},
  \qquad \delta<X,Y\le1.
```

For an integer column $`c`$ write $`Bc=(x_c,y_c)`$ and call it active when $`x_c>0`$ and $`|y_c|<1`$. It corresponds to a strict hit by the label $`Nx_c`$, selected or not. For $`N>2`$ there is exactly one active column per strictly hitting label by unimodularity and uniqueness of the numerator. On this compact family of bases, including the closure,

```math
c\ne0,\quad |y_c|<1\quad\Longrightarrow\quad |x_c|\ge\delta.
\tag{1}
```

Indeed two strictly positive entries of $`c`$ give $`y_c\ge1`$ and similarly for both negative. All remaining signs give the bound on $`|x_c|`$.

Every unit square contains boundedly many points by uniform separation. There are $`O_\delta(H)`$ active points through $`x_c\le H`$ for $`H\ge1`$. Dyadic summation using $`\sum_{j\ge1}j^{-1-\gamma/2}<\infty`$ gives a fixed bound $`\sum_{c\ {\mathrm{active}}}1/w(x_c)\le A`$.

There is a probability on missed times such that for every positive integer $`v\le NT_N`$,

```math
\Pr(\|vt\|<1/N)\le K w(v/N)/N \tag{2}
```

with $`K>2A/\epsilon`$ fixed. Otherwise the convex hull of the finitely many incidence vectors at missed times is disjoint from the closed box of vectors bounded above coordinatewise by the proposed bounds. Separation gives nonnegative prices $`a_v`$ with $`\sum_v K w(v/N)a_v/N=1`$ and total hit price greater than one at every missed time. Nonnegativity follows from unboundedness of the box downwards. Take every label with $`w(v/N)a_v\ge1/A`$. They hit every missed time by the sum bound yet cost at most $`AN/K<\epsilon N/2`$ labels. This proves (2). We may use a finitely supported probability.

## 2. The marking input

Use the [horizontal transport notation](../shifted-diagonal/transport.md#1-reading-a-horizontal-index). Write $`dJ`$ for Haar probability on $`\widehat{\mathbb Z}`$, $`\mathcal U,\mathcal V`$ for the two-variable and one-variable coefficient spaces, $`R_c:\mathcal U\to\mathcal V`$ for restriction along $`c`$, and $`\nu`$ for the compatible Haar probability on $`\mathcal V`$. On $`(0,\infty)\times\widehat{\mathbb Z}\times\mathcal V`$ use $`\sigma=dx\,dJ\,d\nu`$.

For each finite set $`D`$ of positive multipliers put

```math
B_{D,N}(j)=\prod_{a\in D}(1-1_{V_N}(aj)).
```

Here $`V_N`$ is the truncated selection before additions. Along further subsequences the horizontal limits for the one-variable marks $`V_N^{\mathrm{mark}}(j)`$ are

```math
\frac1N\sum_{j>0} B_{D,N}(j)\,
\delta_{(j/N,j,V_N^{\mathrm{mark}}(j))}\ \longrightarrow\ H_D\,d\sigma
\tag{3}
```

locally, simultaneously for all $`D`$. In particular $`H_\varnothing=1`$. These are [consistent void probabilities](../scalar-frames/staircase.md#1-line-functions) for a binary sequence. Write $`G=1-H_{\{1\}}`$. Then

```math
\int G(x,J,z)\,dJ\,d\nu(z)=F(x),\qquad
1-H_{\{a\}}(x,J,z)=G(ax,aJ,T_a z), \tag{4}
```

where $`T_a`$ substitutes $`a`$ times the one variable and preserves $`\nu`$. All these relations hold up to $`\sigma`$-null sets. Define $`H_{\mathbb N}`$ by decreasing limits on initial segments.

Under the ordinary limiting lattice law, in basis coordinates the real frame has Haar measure locally, the profinite first row is Haar conditioned on being primitive at every prime, and the coefficient point in $`\mathcal U`$ has its compatible Haar law, independently. The remaining ordinary levels can be sampled by their usual conditional law. Given these marks, the selections on distinct rational lines are independent. The probability of missing all multiples in $`D`$ of a primitive column $`c`$ with $`x_c>0`$ is $`H_D(x_c,J_c,R_c z)`$, using $`J_c`$ for the profinite first row applied to $`c`$ and $`z`$ for the coefficient point.

In this ordinary law there is almost surely some selected active point. Indeed the marked lattice statement passes to the limit on each compact horizontal window since the boundary is Haar null. Labels outside $`[\eta N,CN]`$ cost at most $`2\eta`$ plus twice the tail count divided by $`N`$, up to $`o(1)`$. Apply (1) of the main statement and exhaust the positive axis. The conditional assertion therefore applies under every absolutely continuous change of the real, profinite and coefficient data, using countably many local basis charts.

## 3. A singular input law

Under (2) record $`B`$, the first row $`(q,-r)`$ in $`\widehat{\mathbb Z}^2`$, and the two-variable coefficient point $`z_N`$ obtained by inserting $`qX_1-rX_2`$ for the horizontal index in the [polynomial observation](../shifted-diagonal/transport.md#2-the-shifted-array). Thus $`R_c z_N=V_N^{\mathrm{mark}}(Nx_c)`$ at each recorded finite stage. Extract a joint limit on these compact spaces. The profinite pair remains primitive at every prime. Use $`(B,\alpha,z)`$ for the resulting random variables, $`J_c=\alpha c`$, $`Z_c=R_c z`$, and keep the word active for the open condition above. This law may be singular.

The key bound as measures is

```math
\mathbb E\sum_{c\ {\mathrm{active,\ primitive}}}
\delta_{(x_c,J_c,Z_c)}\ \le\ K w(x)\,d\sigma. \tag{5}
```

Indeed for a nonnegative continuous test compactly supported in the horizontal variable, only finitely many columns can contribute. The strict window is open, so the limiting integral is bounded by the lower limit of the prelimit integrals. Every contributing label lies below $`NT_N`$ eventually on this support. Using the unique numerator, (2) and (3) for $`D=\varnothing`$ gives (5). Tests on finite coefficient stages suffice by approximation.

More precisely, restricting the sum in (5) to primitive active $`c`$ with $`a c`$ active for every $`a\in D`$ gives domination by

```math
K w(x)H_D\,d\sigma. \tag{6}
```

Every indicated multiple is absent in the truncated selection at a missed time, so (3) with that $`D`$ applies. This uses only strict conditions on the vectors. Consequently, almost surely for every primitive active $`c`$,

```math
H_{D_c}(x_c,J_c,Z_c)>0,\qquad
D_c=\{a\ge1:|a y_c|<1\}. \tag{7}
```

For a finite $`D_c`$ use (6) and the countably many choices. For $`y_c=0`$ use (6) for each initial segment, then pass to the limit on compact windows. The same domination proves the assertion even when the law charges horizontal lines.
