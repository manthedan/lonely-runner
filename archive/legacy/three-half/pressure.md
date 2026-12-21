# A polynomial inequality for three groups

[Main results and proof index](README.md)

## 1. Statement

For $`i=1,2,3`$ take nonnegative numbers $`u_i,h_i`$ satisfying

```math
\sum_i u_i=1,\qquad H=\sum_i h_i\le 1/2,\qquad
P=u_1+h_1\ge Q=u_2+h_2\ge u_3+h_3,\qquad P+2Q/3\le1.
\tag{1}
```

Take $`0\le z_i\le\mu_i\le u_i`$, $`2z_i\le u_i^2`$, and $`0\le d_i\le h_i`$.
Put

```math
b_i=1-\mu_i+z_i,\quad q_i=1-\mu_i-h_i,\quad
c_i=1-\mu_j-\mu_k,\quad \beta=1-H,
```

where $`i,j,k`$ are distinct. In a sum indexed by $`i`$ we take the three cyclic orders of $`(1,2,3)`$. For $`S\subseteq\{1,2,3\}`$ write

```math
R_S=\sum_{i\in S}d_i c_i-
  \sum_{\substack{i<j\\i,j\in S}}\min(d_i h_j,d_j h_i).
```

**Lemma.** For some $`S`$ one has

```math
\begin{aligned}
  &H\Big(\prod_i b_i-\prod_i z_i\Big)
    -\sum_i h_i b_j b_k +\sum_i h_i h_j b_k-\prod_i h_i\\
  &\hspace{20mm}+\sum_i(h_i-d_i)q_j q_k+\beta R_S
    \ \ge\ \frac{H u_1u_2u_3}{1000}.
\end{aligned} \tag{2}
```

It is enough to use the full set and the two pairs containing $`1`$. The choice can be made from $`u,h`$ alone. The [exact calculation](check_pressure.py) below proves the inequality.

## 2. Reducing the parameters

For $`i`$ outside $`S`$ we may discard the nonnegative $`(h_i-d_i)q_j q_k`$. For each $`i\in S`$ replace $`d_i`$ by $`h_i\mathbf1_{\{w\le d_i/h_i\}}`$ with the same uniform $`w\in(0,1)`$ for all three positions. Use zero if $`h_i=0`$. The expectation gives exactly the original expression, since

```math
\Pr(w\le d_i/h_i,\ w\le d_j/h_j)\,h_i h_j
  =\min(d_i h_j,d_j h_i)
```

when both denominators are positive. It therefore suffices to check the expression with the second line on the left of (2) replaced by

```math
\sum_{i\in S\setminus K} h_i q_j q_k
  +\beta\sum_{i\in K}h_i c_i
  -\beta\sum_{\substack{i<j\\i,j\in K}}h_i h_j \tag{3}
```

for every $`K\subseteq S`$.

With $`K,S`$ fixed, the result is affine in each pair $`(\mu_i,z_i)`$ separately. Their polygon has the following vertices, allowing coincidences.

```math
(0,0),\quad (u_i,0),\quad (u_i,u_i^2/2),\quad
(u_i^2/2,u_i^2/2).
```

The first can be omitted. Moving from it to the last leaves $`b_i`$ fixed, increases $`z_i`$, and decreases $`q_i`$ and the two other $`c`$ values. All $`q`$ values stay nonnegative. This can only decrease the expression being bounded below. We use the last three vertices in order, numbered $`0,1,2`$, giving $`27`$ choices.

## 3. The exact coefficient test

Homogenize in $`u,h`$ by replacing them by $`u/L,h/L`$, where $`L=\sum_i u_i`$. Multiply the difference between the left side of (2), using (3), and the right side by

```math
1000 L(2L^2)^3.
```

This gives degree seven. The function $`\mathtt{parts}`$ computes the polynomial as a base term and nine terms from (3). In these calculations put $`s=2L`$ and $`t=2L^2`$. The numerator of each chosen $`\mu_i,z_i`$ with denominator $`t`$ is drawn from $`0,su_i,u_i^2`$. Thus the numerators for $`b_i,q_i`$ are $`t-\mu_i^{\mathrm{num}}+z_i^{\mathrm{num}}`$ and $`t-\mu_i^{\mathrm{num}}-s h_i`$. The numerator of $`\beta`$ with denominator $`L`$ is $`L-H`$. In particular the subtracted right side contributes $`-H u_1u_2u_3 s^3`$.

The ten forms in $`\mathtt{cones}`$ are precisely nonnegativity of the six variables and the four homogeneous inequalities from (1). Their cone has a compact section at $`L=1`$ since $`2H\le L`$. It is full dimensional, for instance at $`u=(.42,.33,.25)`$ and $`h=(.04,.03,.02)`$. Each extreme ray annihilates five independent forms. The script takes the vector of signed minors from each such choice and keeps the primitive vectors of the feasible sign. On the compact section, cone from the first vertex to every facet not containing that vertex and recurse on those facets. At each face the facets used are the maximal nonempty intersections with defining hyperplanes omitting the chosen vertex. This covers the face by following a segment from the chosen vertex until some such inequality becomes tight. The resulting $`26`$ cones on six rays cover the full cone.

On each cone substitute the nonnegative linear combination of its six rays with coefficients $`x_1,\ldots,x_6`$. For a homogeneous polynomial $`F`$ of degree $`n`$ and a multi-index $`m`$ with $`|m|=n`$,

```math
\sum_{0\le a\le m}(-1)^{n-|a|}
\prod_i\binom{m_i}{a_i} F(a)
  = \Big(\prod_i m_i!\Big)[x^m] F. \tag{4}
```

Indeed the differences kill any monomial having too small an exponent in any position. The sole remaining monomial of that total degree has exactly the required exponents. Use (4) for all $`792`$ indices of degree seven on each cone. Keep a subset $`S`$ only if every coefficient is nonnegative for every one of the $`27`$ corners and every $`K\subseteq S`$. The calculation always retains a subset, proving (2).

## 4. A bound used to obtain the domain

For $`1/5\le x\le2/3`$ and $`0\le y\le3/4`$ put $`p=1-xy`$. We also use

```math
16(1-x)^2 x(1-y)\big(p^2(1-y)+xy(1-y+y^2)\big)
  > \big(1-(1-x)y\big)^2p^3. \tag{5}
```

To check this substitute $`x=(3a+10b)/(15(a+b))`$ and $`y=3d/(4(c+d))`$ in the difference. Multiply by $`(a+b)^5(c+d)^5`$ to give a polynomial homogeneous of degree five in each of the variable pairs. Apply (4) to both pairs. All $`36`$ results are positive. At any point with nonnegative coordinates and both sums positive, at least one monomial has positive value. This proves (5).
