# Equality in the short-slope count

[Main results and proof index](README.md)

Use the [short-slope graph](../prime-pairs/short-slopes.md) with $`0<h\le1`$ and the [exclusion lemma](no-own.md). Count each tuple $`(x,G,y,z)`$ only once. There is no assumption on divisor loads. Use fixed chosen witnesses $`B,C`$ on these records and limiting exponent notation. A specification means a list of $`N^{o(1)}`$ choices. The hypotheses include

```math
(X,Y),(X,Z),(BC,X),(B,C)=N^{o(1)},\qquad
|B|,|C|=N^{h+o(1)},\qquad [M/G]=\mu>5/2,
```

```math
BY\equiv CZ\pmod{X/d},\quad d\mid X,\quad d=N^{o(1)},
  \qquad |BY-CZ|\le N^{h+o(1)}X.
```

The speed conventions of the short-slope graph apply. In particular no gcd hypothesis on $`Y,Z`$ is needed. We call $`B`$ the own coefficient at the left label $`y`$, $`C`$ its opposite coefficient, with the roles interchanged at $`z`$.

**Slope theorem.** Suppose the number of records is $`N^{2+a+o(1)}`$ with $`a\ge h`$. On a further family of this same exponent one of the following holds.

1. $`a=h`$, and $`C`$ is specified by $`x,y`$ while $`B`$ is specified by $`x,z`$.
2. Put $`A=(\mu-1)/2`$. We have $`h\ge A`$, $`a\le 2h-A`$, and the product of any prescribed pair of divisors of $`B,C`$ at $`x,y`$ has exponent at most $`2h-A-a`$. The same bound holds at $`x,z`$. This branch can equivalently be taken on a family with no further restriction of the first type and of the same size exponent.

Here in the second branch the divisors may be prescribed on any further family of the same size exponent. Thus when $`h<A`$ the upper bound $`N^{2+h+o(1)}`$ from the short-slope lemma can be met only by the first type. On the first branch no own factor of fixed positive exponent can be prescribed, so in all cases the exponent of any factor of $`B`$ specified by $`x,y`$ is at most $`\max(0,2h-A-a)`$, and likewise for $`C`$ at $`x,z`$.

## 1. The alternative from frequent factors

Work on a subsequence and fix all signs, dyadic speed bands and the subpower divisor $`d`$ after extracting a family of the same size exponent. The latter choice is possible since $`d`$ has only subpower many integer values. In [the short-slope argument](../prime-pairs/short-slopes.md), §§1–3, write

```math
|B|=F_lF_r b,\qquad |C|=E_lE_r c,\qquad
f_l=[F_lE_l],\quad f_r=[F_rE_r].
```

The left factors are specified by $`x,y`$, and the right factors by $`x,z`$. The extra parameter $`G`$ costs subpowers since $`G\mid x`$. The selection keeps a family of the same size exponent. It yields either

```math
2a+2\max(f_l,f_r)+\min(f_l,f_r)\le1+4h-\mu
```

or $`a=h=f_l=f_r`$ and $`[b]=[c]=0`$. Since $`\min(f_l,f_r)\ge0`$, the displayed inequality gives $`\max(f_l,f_r)\le2h-A-a`$, the desired bound for the two selected factor products.

Suppose first that there is no further family of the first type, including on subsequences. To prove the bound on any prescribed pair of divisors at $`x,y`$, fix their values per $`x,y`$ on a further family of the same size exponent and perform the selection with the left as the first side. At that side no shortening occurs. The two prescribed divisors are eligible jointly at every threshold since all edges at a retained vertex have them and the initial low-degree discard removes vertices below the first threshold. Hence $`f_l`$ is at least the exponent of their product. The displayed inequality then suffices. One interchanges the side order for a prescription at $`x,z`$. Thus it remains only to show that the exceptional factorization with $`a=h=f_l=f_r`$ always yields the first type.

## 2. Eliminating a positive own factor in the exceptional case

In that factorization absorb the subpower residuals by fixing them globally at subpower cost and multiplying them into the left factors. Fix each prescribed factor pair at each endpoint on a further family of the same exponent. With signs $`\epsilon_1,\epsilon_2`$ this gives

```math
B=\epsilon_1 B_y D_z,\qquad
C=\epsilon_2 E_y C_z,\qquad
[B_y]=[C_z]=v,\quad [D_z]=[E_y]=u,\quad u+v=h,
```

where a subscript denotes the relevant endpoint together with $`x,G`$. The exponent identities follow by solving the four sums from $`[B]=[C]=f_l=f_r=h`$. If $`v=0`$ the first alternative follows. Suppose $`v>0`$.

Every vertex $`x,G,y`$ now has degree at most $`N^{h+o(1)}`$. Indeed given $`C_z,D_z`$ the congruence determines $`Z`$ up to subpower many residue classes modulo $`X`$ using $`(C,X)=N^{o(1)}`$. The real range for $`Z`$ has length at most $`N^{o(1)}X`$ by the size of $`C`$. There are only $`N^{h+o(1)}`$ choices of $`C_z,D_z`$. The reverse bound follows likewise.

At each $`x,G,z,E_y`$ form all ordered pairs of incident edges, with $`y_1,y_2`$ the two left labels. There are at most $`N^{2+u+o(1)}`$ such settings, so Cauchy gives at least $`N^{2+2h-u-o(1)}`$ pairs. A fixed $`x,G,y_1,y_2`$ has at most $`N^{h+o(1)}`$ witnesses $`z`$ by the degree bound. Thus we have at least $`N^{2+v-o(1)}`$ distinct records $`x,G,y_1,y_2`$. Choose one witness for each.

Subtract the two congruences and real estimates, using the common $`E_y`$. Set $`d'=d(D_z,X/d)`$, a subpower divisor of $`X`$. We obtain

```math
B_{y_1}Y_1\equiv B_{y_2}Y_2\pmod{X/d'},\qquad
|B_{y_1}Y_1-B_{y_2}Y_2|\le N^{v+o(1)} X.
```

Fix $`d'`$ globally at subpower cost. Multiplying through by $`d'`$ gives a relation of the form

```math
kX+d' B_{y_1}Y_1-d' B_{y_2}Y_2=0,\qquad |k|\le N^{v+o(1)}.
```

The assumptions on the speeds persist, since both $`y_i`$ are fast if $`x`$ is slow. Both own coefficients are specified by their own endpoint and $`x`$.

Assign each distinct record weight $`N^{-v}`$. At fixed $`x,G,y_1`$ and a given integer value of $`d' B_{y_2}`$ there are subpower many possible $`y_2`$ by the congruence and real bound, using the subpower gcd of $`d' B_{y_2}`$ with $`X`$. For each $`n\ge1`$ there are at most $`N^{v+o(1)}/n`$ positive multiples of $`n`$ in the allowed coefficient range. This proves the opposite cap even after summing over $`G\mid x`$. Symmetry gives the other cap. The total weight is therefore $`N^{2+o(1)}`$ and large. These caps permit deleting large values of

```math
(d' B_{y_1},d' B_{y_2}),\qquad
(d' B_{y_1},Y_2),\qquad (d' B_{y_2},Y_1)
```

by listing divisors at the opposite endpoint, using the own specifications. The remaining gcds are inherited. This gives a large two-cap graph with a complete own specification, contrary to [the exclusion lemma](no-own.md) at divisor one. Hence $`v=0`$.

## 3. The two branches

If the first type occurs, then fixing $`x,G,y`$ specifies $`C`$. A further specified divisor of $`B`$ of exponent $`s>0`$ would leave only $`N^{h-s+o(1)}`$ choices for $`B`$, each allowing subpower many $`z`$ by the same recovery. This contradicts the size exponent $`2+h`$. Interchange the sides for the other assertion. If any positive-exponent excess above the universal own-factor bound occurred on a family of size exponent $`2+a`$, start with that family. Both alternatives reached above give contradictions. This proves the theorem.

For a family of triples with the same three chosen coefficient witnesses meeting the single-anchor slope hypotheses in all three orientations, the first type in any orientation implies simultaneous opposite specification for all three coefficients on a further family of the same exponent. Indeed an entire prescribed opposite coefficient has exponent $`h>2h-A-a`$ and therefore also forces the first type when viewed at the other anchor of its pair. The second type in such a family without this prescription bounds the product of specified factors for each pair of coefficients visible at a common anchor by the same exponent $`2h-A-a`$.
