# A short-interval conclusion at the two smaller primes

[Main results and proof index](../../README.md)

This supplement uses [the profile](../profile.md), [the progression estimate](../marker.md) and [the choice of signs and step](../orientation.md) through §2 there. All apply already at $`p=13,19`$. We take $`p`$ simple unless otherwise indicated, so $`G=\mathbf F_p\times H`$ and the label of a row in $`H`$ leaves a standard $`\mathbf F_p`$ coordinate. Use the common progression direction from that argument as step one.

## 1. Difference ranks

The following strengthens the rank calculation for choosing signs. Let $`X,Y\subseteq H`$, $`Y=-Y`$, with no primitive difference of two elements of $`X`$ lying in $`Y`$. Suppose $`\mu X\ge1/5`$ and $`\mu Y\ge1/5`$. Then

```math
2\mu X+\mu Y\le15/13. \tag{1}
```

As in [the orientation proof](../orientation.md#1-choosing-signs) the conditional densities modulo seven satisfy

```math
L_{13}(x_i)+L_{13}(x_j)+L_{13}(y_{i-j})\le1\qquad ((i,j)\ne(0,0)),\quad y_i=y_{-i}.
```

Use the same eleven variables $`z=L_{13}(f)`$ and substitutions $`13f=1+dz`$ for each sign pattern, with $`d=12`$ at a nonnegative entry and $`d=1`$ at a nonpositive one. Enumerate all seven signs on $`X`$ up to multiplication by units, and all four folded signs on $`Y`$. For each case [rank2.dat](rank2.dat) gives nonnegative multipliers proving (1). Subtract the weighted left minus right sides from $`13\sum_i(2x_i+y_i)`$, using the lower bounds on both densities and the displayed rank inequalities. The [checker](rank2.py) verifies using only the remaining signed boxes that the result is at most $`91\cdot15/13`$. There are 448 checks.

Retain $`Y=\{x:|B_x|\ge k+1\}`$ from earlier, and call a row a corner if its size is exactly $`k+1`$ and it is a progression starting from zero, in any direction. Write $`C`$ for the density of these rows and $`Z`$ for the density of rows containing zero. The two signs of each corner type occur equally by symmetry of $`A`$.

We have

```math
3\mu Y-C\le15/13,\qquad
Z\le \frac{(p-1)15/13-2p/3}{p-3}. \tag{2}
```

For the first, choose signs as before, giving $`X`$ of density $`\mu Y-C/2`$. If this is less than $`1/5`$ then $`\mu Y\le2\mu X<2/5`$, making the result immediate. Otherwise apply (1). For the second take the zero column as symmetric target, assuming $`Z\ge1/4`$. The largest nonzero column has density at least $`(p/3-Z)/(p-1)>1/5`$. No primitive difference of two labels in it can have a label in the target, since its two inputs have the same nonzero coordinate at $`p`$. Applying (1) gives the bound. In particular at $`p=19`$,

```math
Z<.507,\qquad D=\mathbb E(k-|B_x|)_+<.221, \tag{3}
```

using $`\mu Y\ge1/3+D-10^{-5}`$ and $`C\le Z`$. These estimates hold with strict margins in the sequential setting. In that setting (1) can be used on limits, as its hypotheses on the conditional densities are closed.

## 2. Geometry

**Claim.** For either simple prime $`13,19`$, whenever $`\gamma_x<.295`$, the entire row $`B_x`$ lies in $`k+1`$ consecutive positions in the common direction. Here $`\gamma_x`$ is the sum of reciprocals of primes dividing $`\gcd(x,|H|)`$, including seven.

Write $`R(t)`$ for the tail bound on $`\Pr(\gamma_x\ge t)`$ as in [the orientation argument](../orientation.md#2-most-large-rows-have-a-common-difference), now omitting $`p`$, which is absent from $`|H|`$. By [the arithmetic check](arithmetic.py),

```math
R(.27)<.00004,\qquad R(.295)<.000001,\qquad R(.33)<.00000001.
```

We use the cycle bounds in the next table, checked by [geometry.cpp](geometry.cpp). For a marker $`M\subseteq B_x`$, the rows at partners of $`x`$ follow cycles with transitions

```math
U\to V\qquad\text{if}\qquad
V\cap\{m+u:m\in M,\ u\in U,\ (m,u)\ne(0,0)\}=\varnothing.
```

Each state is a subset of $`\mathbf F_p`$ of size at most $`k+1`$. The span of a state is the minimum number of steps in a consecutive arc containing it, zero for a singleton or the empty set. Write $`U^\ast=U\setminus\{0\}`$. The upper bound on the mean size on a cycle is $`k+a/100`$.

| Stage | Marker | Additional conditions on each state $`U`$ | $`a`$ |
| --- | --- | --- | --- |
| 1 | Size $`k+1`$, containing zero, not a progression. At nineteen it is contained in a progression of length $`k+2`$ | None | 5 |
| 2 | Size three, containing zero, span above $`k`$ with nonzero part of span at most $`k`$ | Span of $`U^\ast`$ at most $`k`$, and of $`U`$ itself at most $`k`$ if size $`k+1`$ | 8 |
| 3 | Zero and one other entry at distance above $`k`$ | As in stage 2, and span of $`U`$ at most $`k`$ whenever its size is at least three | 5 |

The checker enumerates the first family up to dilations and the last two up to negation. There are respectively $`40,14,2`$ choices at thirteen and $`21,30,3`$ at nineteen. For each marker it constructs an integer potential $`0\le P\le400`$ verifying

```math
P(U)\ge100(|U|-k)-a+P(V)
```

on every transition. Use potential zero on states of size at most $`k-4`$, where the inequality follows from the cap. On the other states start at zero and raise any value too small for one of its outgoing edges. The final check tests the bounds, the inequalities on all remaining edges and the inequalities with successor potential zero. Sum over each cycle.

**Stage 1.** Trim the rows to size $`k+1`$ as necessary, at mean cost $`T_1<10^{-5}`$. If a marker from the first family occurs then

```math
1/3-10^{-5}\le .05(1-\gamma_x)+\gamma_x
```

by the partner bound and the cap elsewhere. Hence $`\gamma_x>.295`$. In particular all size-$`k+1`$ rows at $`\gamma_x<.295`$ are progressions. Indeed choose $`y\in Y`$ a partner with $`|B_{x+y}|\ge k`$, possible since $`\mu Y-D>.333`$. With $`k+1`$ elements of $`B_y`$ the sum with $`B_x`$ has size at most $`2k+2`$. In the case of size $`2k+1`$, Vosper gives a progression. In the remaining case zero must occur in both sets, and at nineteen the [Hamidoune–Rødseth theorem](https://matwbn.icm.edu.pl/ksiazki/aa/aa92/aa9235.pdf#page=2) used in [the progression proof](../marker.md#5-finding-a-progression) places $`B_x`$ in a progression of length $`k+2`$.

Moreover every such progression at $`\gamma_x<.295`$ has the common direction. The mass of progression rows of size $`k+1`$ is now at least $`1/3+D-2\cdot10^{-5}-.000001`$. The proof of [the common step](../orientation.md#2-most-large-rows-have-a-common-difference) gave mass below $`.001`$ for all other directions. Thus the common family $`J`$ has density above $`.332+D`$. Any row of another progression direction, of size $`k+1`$, would require $`\gamma_x\ge\mu J-D/(k-1)>.332`$, by the same sumset argument.

**Nonzero entries.** A pair of nonzero entries in $`B_x`$ at distance above $`k`$ gives disjoint translates of any row in $`J`$. For such partners the output size is at most $`p-2(k+1)=k-1`$, with no zero exception. Hence $`\gamma_x\ge\mu J-D>.332`$. Thus if $`\gamma_x<.33`$ all the nonzero entries lie in an arc of span at most $`k`$. To see this take any one as origin, represent all others in $`[-k,k]`$, and note that two representatives more than $`k`$ apart differ by at most $`2k`$ and so their cyclic distance is still above $`k`$.

**Stage 2.** Empty all rows larger than $`k+1`$ and all rows over $`\gamma_x\ge.295`$. The mean loss is at most

```math
T_1+(k+1)(T_1+.000001)<.0001.
```

The states now meet the second-stage conditions. At any original marker in that stage,

```math
1/3-.0001\le .08(1-\gamma_x)+\gamma_x.
```

Hence $`\gamma_x>.27`$. Any row with at least three elements at $`\gamma_x<.27`$ must lie in the desired arc. Otherwise two entries are too far apart by the preceding distance argument, so one is zero, and including a third gives a forbidden marker.

**Stage 3.** Further empty rows above $`\gamma_x\ge.27`$, bringing total loss below $`.0004`$. This gives the final state conditions. Thus any original marker in that stage forces

```math
1/3-.0004\le .05(1-\gamma_x)+\gamma_x,
```

so $`\gamma_x>.295`$. Together with the nonzero pair test this proves the claim. All numerical implications have slack and apply also to the sequential setup.
