# Full degree and a common denominator

[Returning to the bins](assign.md#4-the-two-original-bins) · [Graph lemma](README.md#2-graph-form)

## 1. One value at each row

We have $`T=0`$, so $`R\asymp_*K`$ and $`\ell\asymp_*P`$. Use the $`\gtrsim R P^2`$ pairs with assignments in [the preceding chapter](assign.md#4-the-two-original-bins). At each $`y,q`$ the number of possible $`f`$ is subpower. Remove pairs where $`C(y,f)`$ has fewer than $`P`$ times a sufficiently small subpower number of edges. The cost is at most one quarter of the pairs by summing over $`\lesssim RP`$ choices of $`y,q`$ and subpower many $`f`$ there. Use the same deletion for $`y',p,f'`$ in the other orientation.

Each bin has only subpower many classes this large. Indeed two classes have only subpower many common edges as seen in [Setup §2](setup.md#2-the-pairs-to-be-used). The same Cauchy–Schwarz argument gives the claim using bin degree $`\lesssim P\lambda\lesssim P`$.

For each row $`x`$ and rational value $`r`$, let $`d_x(r)`$ count labels $`p`$ there whose edge into its bin $`y`$ belongs to one of these large classes with value $`f=p r-I`$. We have $`\sum_r d_x(r)\lesssim P`$. Equation (24) gives

```math
K P^2\lesssim\sum_x\sum_r d_x(r)^2
  \lesssim P\sum_x\max_r d_x(r).
```

Choose one maximizing value $`r_x`$ for each row in use. Retain at every bin one most frequent class among the selected edges witnessing this maximum, losing only a subpower. Thus $`\gtrsim K P`$ edges satisfy

```math
p r_x=f_y+I,\qquad
p x=y+I+O(P^{o(1)}/Y) \tag{25}
```

with one assignment at each row and bin. For every $`p`$ at a bin there are now $`\lesssim1`$ edges by (4). All assignment heights are polynomial.

## 2. A path count without initial closeness

We recall the fixed-denominator path argument of [Double Angles Classes §4](../double-angles/classes.md#4-closing-the-graph), with a length chosen after the polynomial bounds. For an edge in (25) write $`r_x=n_x/d`$ reduced. The denominator $`d`$ is coprime to $`p^\sharp`$. Indeed if $`f_y=A/E`$ reduced, (4) makes $`E`$ a unit and $`A+EI`$ zero modulo $`p^\sharp`$. Thus $`(A+EI)/(p E)`$ has denominator prime to $`p^\sharp`$ in reduced form by (3). Put

```math
d_*=(p,d)\lesssim1,\qquad e=d/d_*.
```

Then $`f_y`$ has reduced denominator $`e`$. Select a common $`d_*`$ and dyadic scales

```math
e\asymp D,\qquad
U\le\max(1,X|x-r_x|)<2U
```

retaining $`\gtrsim KP`$ edges.

Every row or bin now belongs to a unique denominator group $`e`$ since the assignments and $`d_*`$ are fixed. By degree pruning we retain $`\gtrsim KP`$ edges and minimum degrees $`\gtrsim P`$ on both sides, using at most $`\lesssim K`$ vertices on each side. Each degree is $`\lesssim P`$. Thus if $`J_e`$ counts the remaining rows in the group, $`\sum_e J_e\asymp_*K`$.

Within a group write

```math
u_x=X(x-r_x),\qquad v_y=Y(y-f_y).
```

By (25) every retained edge satisfies

```math
(p/d_*) n_x\equiv e f_y\pmod e,\qquad
v_y=(p/P)u_x+O(P^{o(1)}).
```

Take a fixed positive integer $`j`$ large enough that $`D U\le P^j`$, possible by the polynomial bounds. From a fixed row $`x`$ take $`2j`$ steps ending at a row $`x'`$. For the products $`A,B`$ of $`p/d_*`$ at odd and even positions we have

```math
A n_x\equiv B n_{x'}\pmod e,\qquad
|A u_x-B u_{x'}|\lesssim P^j.
```

Indeed the real relations alternate using $`p/P\asymp_*1`$ with constant path length, and division by the common $`d_*^j`$ is harmless.

Both products are $`\asymp_*P^j`$. For fixed $`B,x'`$ there is one possible residue of $`A`$ modulo $`e`$, since $`(n_x,e)=1`$. The real constraint permits an interval of length $`\lesssim P^j/U`$, by $`|u_x|\ge U`$ if $`U>1`$ and the product upper bound otherwise. Thus there are $`\lesssim P^j/(eU)`$ possible integers $`A`$.

Given $`A,B`$ the number of label words is subpower by the divisor bound. Each word from the start has subpower many realizations by the fixed-label bound at the bins and uniqueness of an edge at each row and label. Counting $`\gtrsim P^{2j}`$ paths gives $`J_e\gtrsim eU`$ for each nonempty group.

Now use in [the assignment ratio (1)](README.md#2-graph-form) all pairs $`(e d_*,2U)`$ for these groups. The total cost is $`\lesssim\sum_e J_e\lesssim K`$, and they cover $`\gtrsim K`$ rows. This is impossible and completes the proof of Lemma 3.
