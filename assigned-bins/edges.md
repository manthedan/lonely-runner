# Keeping the assigned incidences

[Main results and proof index](README.md)

Throughout the proof assume (1), so $`\rho>2/3`$ by [Agreement (4)](../coherent-labels/agreement.md#1-the-supplied-values). We retain the **incidences** used to supply the assignments, in addition to the edges at the original rows. At any step, retaining a count means retaining its exponent.

## 1. Two graphs and one value

Use [Agreement §§1–3](../coherent-labels/agreement.md#1-the-supplied-values) through its proof that pairs with different values cannot account for $`\gtrsim KP\ell^2`$ at the links. Keep $`\gtrsim KP\ell`$ incidences $`(x,r,y,p)`$ with one value $`f_x`$ at each $`x`$. For each $`x`$ let $`m_x`$ be the maximum multiplicity of a single value among **all** incidences there. The equal-value pairs at $`x`$ number at most $`\lesssim\ell m_x`$ as follows. Write $`M_{x,i}`$ for the incidence count for value $`i`$, $`L_{x,i}`$ for the number of distinct associated labels $`p`$. The bound is

```math
\sum_i M_{x,i}L_{x,i}\lesssim m_x\ell
```

since $`x,p`$ fixes the value. Thus $`\sum_x m_x\gtrsim KP\ell`$. Keep a maximizing value at each $`x`$.

An incidence retains the original edge $`(x,p,b)`$ with its rational $`f`$ and the auxiliary bin $`y`$ with its rational $`v_{y,p}`$. With representatives in $`[0,1)`$ we have

```math
\begin{aligned}
  p x-b&= I+O(P^{o(1)}/Y),& p f_x-f&=I,\\
  r x-y&= J+O(P^{o(1)}/Y),& r f_x-v_{y,p}&=J
\end{aligned} \tag{3}
```

for integers $`I,J`$, by (7) and (9) there. At a fixed $`b`$ there are at most $`\lesssim P^{1+t-\rho}`$ different $`f`$. At fixed $`b,f,p`$ the congruence $`f\equiv-I\bmod p`$ fixes the branch up to subpowers and hence $`x`$ up to subpowers. At fixed $`x,p`$ there are $`\lesssim P`$ incidences, with subpower multiplicity at one $`r`$. At fixed $`y,p`$ there is subpower multiplicity at one $`r`$ as well. The total number of vertices $`(y,p)`$ is $`\lesssim KP\ell P^{-c}`$ by the choice of the groups in [Agreement §2](../coherent-labels/agreement.md#2-one-value-at-each-auxiliary-bin-and-label), since each chosen key had $`\gtrsim P^c`$ witnesses before choosing the common value.

## 2. The scale of the fractions

Write $`d`$ for the reduced denominator of $`f_x`$, the same as that of $`f`$ since $`p`$ is a unit modulo $`d`$. Drop the boundedly many $`r`$ per row dividing $`d`$, which costs $`\lesssim K\ell`$ incidences. Now $`v_{y,p}`$ also has denominator $`d`$.

We will use

```math
d\max(1,X|x-f_x|)\lesssim W_0,\qquad
W_0=P^{k+2-3t-c-2D+e}. \tag{4}
```

In fact [Rational Assignments, Branches §1](../rational-tags/branches.md#1-the-unrestricted-graph-twice) gives candidate scale $`\lesssim P^{4-g}\le W_0`$, since $`g=3l+3t+c+2D-e-k`$ with $`l\ge2/3`$.

The rational at the lifted right vertex $`v`$ is supplied by a candidate $`a/d_0`$ at a lifted left vertex $`u`$ with

```math
d_0\lesssim W_0,\qquad |d_0u-a|\lesssim W_0/T.
```

By [Active Lifts, Candidates §4](../active-lifts/candidates.md#4-corresponding-right-values) it is $`v^\circ=q a/d_0-I_0`$ where $`q u-v=I_0+O(P^{o(1)}/X)`$. Thus $`d_0|v-v^\circ|\lesssim W_0/X`$. At either original bin, [Branches (5)–(6)](../rational-tags/branches.md#3-the-assignments) gives $`f=r'v^\circ-L'`$ with $`r'v-b=L'+O(P^{o(1)}/Y)`$ and $`r'\asymp_*P`$. Hence $`d\mid d_0`$ and $`d|b-f|\lesssim W_0/Y`$. This holds for **all** matching edges at that vertex. Use (3) to get (4).

By (1), $`W_0/Y`$ saves a power. In particular $`b,d`$ determine $`f`$ uniquely, since two numerators would differ by $`o(1)`$.

## 3. Regularizing

Use dyadic bands and limits of exponents on subsequences. Every count involving a degree or size on a retained band allows uniform subpower losses. The number of bands is subpower since all quantities are polynomial. First take common bands

```math
d\asymp D_0,\qquad \max(1,X|x-f_x|)\asymp V,\qquad W=D_0 V
```

preserving the incidence count. In particular $`W\lesssim W_0`$. We use $`D_0`$ only as a denominator scale, separate from the system parameter $`D`$.

Group the remaining rows by denominator, then take a dyadic size band $`P^s`$ for these groups retaining the incidence count. There are $`\asymp_*P^{k-s}`$ denominators in use, by the cap $`\lesssim P\ell`$ per row. For fixed $`d`$, count rows at each $`(d,p)`$ supporting an incidence. Keep one common dyadic band $`P^{s-\gamma}`$ for these counts retaining the incidence count. Thus

```math
\#\{p\text{ in use for }d\}\lesssim P^{1-t+\gamma},
  \qquad 0\le\gamma\le t. \tag{5}
```

Here the upper bound counts the $`\lesssim P^{s+1-t}`$ original edges at $`d`$. The last inequality follows by using at most $`\lesssim P`$ labels overall and comparing with the retained count.

Finally keep a common band $`P^u`$ for the number of original edges with a given $`(b,f)`$ retaining the incidence count. By the bound on the number of original classes, and the subpower multiplicity per prime in a class,

```math
\rho\le u\le1,\qquad H=1+t-u,\qquad
\#\{(b,f)\text{ in use}\}\lesssim RP^H. \tag{6}
```

Indeed each original edge supports at most $`\lesssim P`$ incidences and $`RP^{1+t}=K\ell`$. The same count gives $`\lesssim P^{s+1-t-u}`$ classes for each denominator. The number of *all* retained original edges is $`\gtrsim K\ell`$. Consequently $`\asymp_*R`$ bins each support $`\gtrsim P^{1+t}`$ such edges since the original degree cap at a bin is $`\lesssim P^{1+t}`$. Each such bin supports $`\gtrsim P^H`$ classes, all of distinct denominators. Thus

```math
s\le k-H. \tag{7}
```

We use these bands only for upper bounds and these aggregate lower bounds. Subsequent restrictions to obtain minimum degrees in different graphs can be made separately.
