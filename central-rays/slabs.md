# Thin slabs in one centered progression

[Main results and proof index](README.md)

Use the [speed prefix and the class selected by the profile argument](profile.md#1-a-required-structural-probability). We write $`B`$ for the speed scale, $`B_N'`$ for the horizontal basis matrix of determinant $`1/N`$ and $`\Phi_N(j)`$ for the integral linear speed at $`j\in\mathbb Z^d`$. There are fixed $`r_0,c>0`$ with the following properties on that subsequence.

## 1. Symmetric windows

For every fixed integer $`h\ge1`$ consider a bounded Borel set $`E\subseteq\{x:|x|<r_0\}`$ of null boundary, symmetric about zero and star-shaped with respect to zero. Thus $`sE\subseteq E`$ when $`|s|\le1`$. Then

```math
\liminf_N\frac1N\#\{j\in h\mathbb Z^d:
B_N'j\in E,\ \Phi_N(j)\in V\}
\ \ge\ c\,h^{-d}\operatorname{vol}(E). \tag{10}
```

In particular the coefficient condition forces $`h\mid\Phi_N(j)`$.

Indeed take $`r_0=\alpha/2`$ with $`\alpha`$ as in [the profile inequality (3)](profile.md#1-a-required-structural-probability). Integrate that inequality over $`T^{-1}E\times h\widehat{\mathbb Z}^{\,d}`$. For every $`1\le|n|\le T`$ the simultaneous images $`(nx,nu)`$ lie in $`E\times h\widehat{\mathbb Z}^{\,d}`$. The simultaneous Jacobian is one. Hence

```math
\int_{E\times h\widehat{\mathbb Z}^{\,d}} f_0(y,w)\,dy\,dw
\ \ge\ \frac{\kappa}{2T^{d+1}}\,
h^{-d}\operatorname{vol}(E).
```

As in [the index calculation (9)](patterns.md#1-returning-to-actual-speeds), the integral is a lower bound for the left side of (10). This proves the claim.

Every label used in (10) is drawn from the single bounded window $`|B_N'j|<r_0`$. By [shrinking basis reduction](../level-pairs/collapse.md#1-statement), this window fits inside a proper centered generalized progression with all side lengths tending to infinity and volume $`O(N)`$. Its fixed enlargements are still proper for all sufficiently large $`N`$.

## 2. Slabs and small speeds

For every fixed positive integer $`h`$ and every fixed $`0<t<r_0/4`$ one has

```math
\liminf_N\ \inf_{|e|=1}
  \frac1N\#\{j\in h\mathbb Z^d:
|B_N'j|<r_0,\quad |e\cdot B_N'j|<t,\quad
\Phi_N(j)\in V\}
\ \ge\ c_1 t/h^d \tag{11}
```

for some $`c_1>0`$ independent of $`t,h`$. Apply (10) to the intersection of the ball of radius $`r_0`$ with the slab of width parameter $`t/2`$. Its volume is bounded below by a constant times $`t`$ by slicing in direction $`e`$. To take the infimum inside the limit, use a finite net of unit directions of mesh less than $`t/(2r_0)`$, applying (10) to each net direction. Every requested slab contains one of these narrower slabs inside the ball.

In particular write $`U`$ for all the retained labels in this fixed ball, with $`h=1`$. There are $`c_2,t_0>0`$ such that for each fixed integer $`h\ge1`$ and $`0<t<t_0`$,

```math
\liminf_N \frac1N\#\{v\in U:h\mid v,\ v<tB\}
\ \ge\ c_2 t/h^d.
```

Indeed $`\Phi_N(j)/B=\lambda_N(B_N'j)`$ with $`\|\lambda_N\|\le M`$ for a fixed $`M\ge1`$ by the velocity bound. Use (11) in the direction of this form with parameter $`t/M`$. Different indices in the window give different speeds. When a common gcd has been removed in the height reduction, multiply the labels and $`B`$ by that gcd, preserving the lower bound and the divisibility condition.

The [independent shear calculation](../central-tails/README.md#2-a-stronger-bound-in-every-direction) obtains a linear slab bound for a weighted sum over the full class. Here (10) and (11) use integral indices in one bounded window.
