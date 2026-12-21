# One large divisor in the restricted family

[Results](README.md) · [Reduction](reduction.md) · [Grids](grids.md)

Use the scores $`S'`$ and the positive excess $`e`$ of the reduction. Fix $`\gamma>0`$ and a family $`\mathcal C`$ of $`N^{o(1)}`$ positive integers. Write the labels as $`x,y,z`$. Then

```math
\sum_{\substack{\exists c\in\mathcal C:\ c\mid z\\
c/(c,x,y)\ge N^{1+\gamma}}} e(x,y,z)=o(1). \tag{10}
```

The quantifier in (10) applies to both conditions. The bound also holds with any permutation. We detail the changes to [One Large Divisor](../one-high-step/centered.md), since the original labels need not have subpower divisor counts.

## 1. Scaling at a fixed triple gcd

There are only $`N^{o(1)}`$ choices of the triple gcd $`G`$. Fix one, require $`G\mid x,y,z`$, and write

```math
X=x/G,\quad Y=y/G,\quad Z=z/G,\quad c'=c/(c,G).
```

On the support we have $`X,Y,Z\le N^{C_0}`$. Since $`c\mid z`$, $`(c,G)=(c,x,y)`$, so $`c'\mid Z`$ and $`c'\ge N^{1+\gamma}`$ for a witness to (10). The triples with $`D_0<N^{2+\gamma/2}`$ then allow at most $`N^{1-\gamma/2}`$ choices for $`Z`$ per $`c,G`$. By the pair bound, even summed over $`c,G`$ and every $`x`$, their score is $`o(1)`$.

Use (7) and (8) at fixed tolerance on the rest. Consider the remaining central scores with a single prescribed shortest relation

```math
aX+dY+fZ=0,\quad a n_x+d n_y+f n_z=0,\quad
h=\max(|a|,|d|,|f|)\le L_\rho N.
```

We have $`adf\ne0`$. Each triple contributes $`O_R(1/(N^2 h))`$ by [the cross product count](../one-high-step/centered.md#1-central-levels). This single-triple upper bound uses only the normalized speeds and the unchanged numerators on the lift at $`Gt`$. The restricted score need not itself be measurable in $`Gt\bmod1`$.

## 2. Congruence and line

At fixed $`G,c,x,y`$ the projected vectors $`(a,d)`$ lie in the lattice

```math
aX+dY\equiv0\bmod c',\qquad
\det\Lambda=c'/(c',X,Y)=c'.
```

Indeed $`c'\mid Z`$ and $`(X,Y,Z)=1`$ on a contributing triple. At a dyadic scale $`T/2<h\le T`$, if lattice vectors in the closed square of radius $`T`$ span the plane, they number $`O(T^2/c')`$ by triangulation. Each vector gives at most $`N^{o(1)}`$ possibilities for $`f,Z`$ by factoring the nonzero polynomially bounded integer $`-aX-dY`$. Summing the single-triple bound over all $`x,y`$ costs $`O_R(T/c')N^{o(1)}`$. This sums to $`o(1)`$ including the scales $`T\le 2L_\rho N`$ and all choices of $`G,c`$.

Otherwise all the vectors on the nonspanning scales for these data lie on one line by nesting. Write

```math
(a,d)=r(a_0,d_0),\quad r>0,\quad (a_0,d_0)=1.
```

There are at most two choices for the signed primitive direction. Since $`(r,f)=1`$, we have $`r\mid Z`$ and $`r\mid n_z`$. A given $`r`$ costs $`O_R(1/(rN^2))`$ at fixed $`x,z`$ by testing the speed $`z/r`$ with radius $`r_z/r`$ against $`x`$ at distinct centers and using the completion cap. For fixed $`G,z`$, only $`N^{o(1)}`$ divisors of $`Z`$ are available. Thus after dropping $`o(1)`$ score we have $`r=N^{o(1)}`$ uniformly, taking a subpower threshold dominating the number of gcds times these divisor counts.

Factoring $`-aX-dY`$ again leaves only $`N^{2+o(1)}`$ possible triples overall. The per-triple bound allows us to keep only $`h=N^{o(1)}`$ at a further cost $`o(1)`$, taking a subpower threshold dominating the count divided by $`N^2`$. Recombine the families and use [the small relation bound](reduction.md#1-one-reference) on the original lists. This proves (10) on sending $`\rho`$ to zero.
