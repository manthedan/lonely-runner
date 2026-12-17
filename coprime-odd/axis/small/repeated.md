# The two smaller repeated primes

[Main results and proof index](../../README.md)

Suppose $`p=13`$ or $`19`$ and $`p\mid |H|`$. In particular $`p\mid n/p`$. We show the angular conclusion of [the main argument](../angles.md#1-charging-holes-to-the-two-ends) at these primes. The [profile estimate](../profile.md), [tail bound](../marker.md) and [orientation estimates](../orientation.md) through §2 still apply.

Since $`p`$ is repeated, $`Y`$ itself has no primitive additive triple in $`H`$, by the bound $`p+1`$ on the size sum of three nonempty rows. Hence $`\mu Y\le8/23`$ by the [eight twenty-thirds theorem](../../../coprime-twentythree/). Thus

```math
D=\mathbb E(k-r)_+<.015.
```

Take $`S`$ to consist of the admissible labels of [the main proof](../orientation.md#3-arcs-at-a-typical-label) with row size at least $`k`$. Its missing fraction $`\delta`$ is below $`.019`$.

For $`x\in S`$ choose a partner $`y\in J`$ giving $`r(x+y)\ge k`$, where $`J`$ is the common family of progressions of length $`k+1`$. To see this, $`D<.015`$ gives $`P_0>.330+D`$ in [the orientation proof](../orientation.md#2-most-large-rows-have-a-common-difference), and the other directions cost less than $`.001`$. These two bounds together give $`\mu J-D>.329>\gamma_x`$. Since $`p`$ is repeated we have

```math
|B_x+[0,k]|\le p-k=2k+1
```

even allowing a carry. The gap argument gives $`w_x\le k`$ as two gaps of at least $`k`$ would give size at least $`3k`$. Thus $`h_x=w_x+1-r(x)\le1`$.

The [center argument](../center.md) applies with $`|D(x,y,z)|\le1.5`$. Indeed no triple of vertical entries is allowed at all on a regular triangle, so in §1 there we need single representation throughout the central interval. Sort the three holes counts in increasing order. The first two offset sets have sum covering the interval from $`h_1+h_2`$ through $`w_1+w_2-h_1-h_2`$. Its length is at least $`2k-3\ge5`$ using $`w_i\ge k-1+h_i`$. Adding the last set therefore covers the corresponding interval through $`W-h_1-h_2`$ for $`W=\sum w_i`$. Avoidance gives

```math
|D(x,y,z)|\le p/2-W/2+h_1+h_2-1\le1+(h_1+h_2-h_3)/2\le1.5.
```

The harmonic and extension bounds in the center argument are valid as stated with this smaller $`\delta`$. Write $`\phi`$ for the resulting character and $`L_x`$ for its initial endpoint lifts.

In [the endpoint argument](../angles.md) we can use $`J_y=h_y^-`$ alone and the stronger pair inequality

```math
m<r(y)+r(z)-1\quad\Longrightarrow\quad
s+L_y+L_z\ge p+1-J_y-J_z,\qquad m=p-s-L_y-L_z.
```

Indeed the pair cannot represent $`m`$ even once. Thus $`m\le h_y+h_z-1\le1`$ by the full interval count. If $`m\ge0`$ the initial holes through $`m`$ on the two rows must total at least $`m+1`$, and these positions precede the midpoint since both widths are at least three.

With the notation of (3) in [the endpoint proof](../angles.md#2-averages), this gives

```math
P_2s-Q L_0^\ast\ge(P_2-Q)k+P_2-Q/2-2/3-T_1.
```

The increment over $`(P_2-Q)k`$ is positive since $`P_2\ge1-.23-2\delta`$, $`Q\le2\delta`$ and $`T_1<10^{-5}`$.

First use a row attaining $`L_0^\ast`$ and its initial label, so $`s=L_0^\ast`$. The triangle lift formula gives $`m\le-p/2+3k/2+1.5=1`$, sufficient for the pair inequality, and hence $`L_0^\ast>k`$. For any point above an admissible label, negate to take $`s\in[0,p/2]`$. Then $`m<p-2k=k+1<2k-1`$ on every two-active sample. This again suffices, and gives $`s>k>p/4`$ as required.
