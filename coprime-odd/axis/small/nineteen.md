# A simple factor nineteen

[Main results and proof index](../../README.md)

Take $`p=19=3k+1`$, $`k=6`$, and $`p\nmid |H|`$. Use the standard coordinates with the common progression direction as step one. We show the same angular conclusion as [for the larger primes](../angles.md), using [the small-prime geometry](geometry.md).

## 1. The character

For the harmonic argument use a narrower set of increments. Keep $`x`$ in $`S`$ if its original row has at least five entries and

```math
\gamma'_x\le
\begin{cases}
  .096 & 7\nmid x,\\
  .04 & 7\mid x.
\end{cases}
```

The prime sum $`\gamma'_x`$ omits seven. These arithmetic conditions alone exclude a fraction less than $`.019`$, by [the checker](arithmetic.py) taking $`F`$ with nineteen omitted. By the geometry result each retained row has span $`w_x\le6`$ and $`h_x\le2`$ holes in that arc. By (3) there,

```math
\delta=\mu(H\setminus S)<.019+.221/2<.13.
```

Apply [the center argument](../center.md#1-triangle-errors) with these rows. On a regular triangle the representative of the sum of centered errors has absolute value at most $`4.5`$. Indeed the same two-row central interval argument there works here. With $`r_i\ge5`$, $`w_i=r_i+h_i-1`$ and $`h_i\le2`$, its length is at least

```math
r_1+r_2-3-h_1-h_2\ge3,
```

and the third set's gaps have step at most three. Also $`w_i\ge4+h_i`$, so the full pair counts in that central interval are sufficient. Sorting holes in increasing order, we get

```math
|D(x,y,z)|\le19/2-(w_1+w_2+w_3)/2+h_1+h_2
  \le3.5+(h_1+h_2-h_3)/2\le4.5.
```

Thus the four face terms have total absolute value at most $`18<19`$, sufficient for the coboundary identity. On a regular face the sum of $`\gamma`$ on the three increments is below $`2\cdot.096+.04+1/7<.375`$, as at most one increment is divisible by seven. Hence [the harmonic minimization](../center.md#2-a-real-function-on-increments) works since $`18\delta+4\cdot.375<4`$.

For [the character extension](../center.md#3-an-actual-character) use the following connectivity argument to compare decompositions. Fix $`t\in H`$. On

```math
B=\{u\in S:t-u\in S\}
```

join $`u,w`$ when $`u-w\in S`$, $`u,w`$ are partners, and $`t-u,t-w`$ are partners. Then $`\mu B\ge1-2\delta>.74`$ and the neighbors of any $`u`$ have density greater than

```math
1-3\delta-1/7-2\cdot .096>.275.
```

Indeed the two partner tests together can exclude only one residue of $`w`$ at seven, since if $`u,t-u`$ are divisible by seven then also $`t`$ is.

If disconnected, let $`U`$ be a component of density at most $`\mu B/2`$ and $`V=B\setminus U`$. The pairs in $`U\times V`$ with difference in $`S`$ have density at least

```math
\mu U(\mu V-\delta)>.275(.37-.13)=.066.
```

Every pair must fail one of the two partner conditions. The total density of such failures on all pairs is at most $`2\sum_{r\mid |H|}r^{-2}<.062`$ over primes, verified by [the checker](arithmetic.py) by summing to $`10^4`$ and adding a tail of $`10^{-4}`$ before doubling. In the sequential case extra primes two modulo three contribute $`o(1)`$. This proves connectivity.

Hence all decompositions give the same value in the extension argument. The comparisons hold for arbitrary lifts of adjacent vertices, so the result is also independent of the lift of either summand, using any neighbor. The remaining requirements $`2\delta+.183<1`$ and $`3\delta<1`$ hold. We obtain a homomorphism $`\phi:G\to\mathbf R/19\mathbf Z`$ and the real lifts $`L_x+U_x`$ of [the center argument](../center.md#3-an-actual-character), where $`U_x`$ denotes the occupied offsets from the initial endpoint.

## 2. Pair inequality

Write $`R_y`$ for the whole row (as residues, not offsets) if $`\gamma_y<.295`$, and the empty set otherwise. By [the geometry proof](geometry.md) all these sets lie in arcs of span at most six. The lost mean is below $`19\cdot10^{-6}`$.

For any such set $`R`$, define its score

```math
f(R)=83(6-|R|)+23\big(1_{\{0\in R\}}+3\cdot1_{\{|R|=7\}}-1_{\{R\text{ is a corner}\}}\big).
```

By (2)–(3) of [the geometry proof](geometry.md#1-difference-ranks), we have

```math
\mathbb E f(R_y)\le -83\cdot.333+23(.507+1.154). \tag{1}
```

Here discarding rows does not increase the second term, since even the contribution of a corner is positive.

Fix $`x\in H`$ with $`\gamma_x\le.23`$ and one point $`g=(j,x)\in A`$. Choose a real lift $`s`$ of $`\phi(g)`$. Sample $`y`$ uniformly in $`H`$ with $`z=-x-y`$. Call the sample bad when $`x,y`$ are not partners. Otherwise call each of the positions $`y,z`$ active if in $`S`$, masked if outside $`S`$ but with the corresponding row $`R`$ of at least five entries. Let $`P_2,Q`$ be the probabilities of good samples with two and one active endpoints. Thus $`P_2-Q\ge1-.23-4\delta>0`$.

With both active, assume for now that

```math
m=19-s-L_y-L_z\le h_y+h_z. \tag{2}
```

Write $`i,i'`$ for the initial positions of $`R_y,R_z`$ in the common coordinates. As in [the larger-prime proof](../angles.md#1-charging-holes-to-the-two-ends), $`m`$ is an integer. In fact

```math
m\equiv -j-i-i'\pmod{19},
```

since the horizontal labels sum to zero and $`\phi`$ increases by one in the vertical direction. Write $`T=19/4`$. Give the sample the value

```math
W=\begin{cases}
  (w_y+w_z)/2-m-T &\text{both active},\\
  w_u/2-T &\text{only position }u\text{ active},\\
  0 &\text{otherwise, including bad samples}.
\end{cases}
```

Let $`b`$ be the indicator of a bad sample and $`l`$ the number of masked endpoints, zero on bad samples. For active $`u`$ use the following antisymmetric score $`a_u`$ on its row, set to zero otherwise. If $`i`$ is its initial label, write

```math
A(R_u)=
  1_{\{i=0\}}-13\cdot1_{\{i=0,\,|R_u|=7\}}
  -4\cdot1_{\{i=-1\}}-7\cdot1_{\{i=-2\}}
  -22\cdot1_{\{1\notin U_u\}}-19\cdot1_{\{2\notin U_u\}},
  \qquad a_u=A(R_u)-A(-R_u).
```

On bad samples use zero for both $`a`$ scores. We have

```math
48W+84b+180l+f(R_y)+f(R_z)-a_y-a_z\ge56. \tag{3}
```

Run [lift19.py](lift19.py) for the integer verification. It enumerates the 418 shapes in their actual positions with at least five entries. For each ordered pair and integers $`m`$ downwards from $`h_y+h_z`$ the displayed congruence specifies a marker. If (3) fails, the checker requires an actual zero-sum with that marker and those two rows, other than the triple of zero entries. That is impossible by primitivity of the horizontal labels. At $`m=-1`$ or earlier the inequality holds directly, and all smaller values are easier. For one or zero active endpoints, use the least inactive score including any mask charge. Rows of size below five have score at least $`166`$. On a bad sample use the least row score twice together with $`84`$.

Both marginals on good samples are negation-invariant, so the two $`a`$ terms vanish in expectation. Also $`\mathbb E b\le.23`$ and $`\mathbb E l<2\cdot.019`$. Thus (1) and (3) give

```math
48\mathbb E W\ge
  56-84\cdot.23-360\cdot.019+166\cdot.333-46(.507+1.154)>0.
```

Let $`L_*=\min_{u\in S}L_u`$. We conclude

```math
P_2(s-T)-Q(L_*-T)\ge\mathbb E W>0. \tag{4}
```

Indeed on the two-active samples use $`s+L_y+L_z=19-m`$. When summing $`L`$ over all active endpoints its mean contribution is unchanged by replacing each $`L_u`$ with $`(19-w_u)/2`$, by negation. The one-active samples contribute at least $`Q L_*`$ before this replacement. Subtraction gives (4).

## 3. Verifying the input to the pair bound

For two active endpoints, there is at most one representation of $`m`$ as an ordinary sum of an offset from each of $`U_y,U_z`$. Otherwise the marker and those two rows give an impermissible zero-sum. The argument proving (2) of [the endpoint estimates](../angles.md#1-charging-holes-to-the-two-ends) shows that (2) here holds whenever

```math
m<|R_y|+|R_z|-2.
```

Indeed $`w_i\ge4+h_i`$ and both hole counts are at most two.

First take $`x\in S`$ with $`L_x=L_*`$, choosing the initial point and $`s=L_x`$. The triangle bound in §1 gives $`m\le-19/2+9+4.5=4`$, which suffices. Thus (4) gives $`L_*>19/4`$.

Now take any $`g=(j,x)\in A`$ with $`\gamma_x\le.23`$, negating to take $`s\in[0,19/2]`$. If $`s<1.5`$, choose a partner $`y\in Y`$ with $`y,z\in S`$ and $`|R_z|\ge6`$. Indeed $`\mu Y-D>.333`$ and the exclusions beyond $`D`$ cost at most $`.23+2\cdot.019`$. On these rows

```math
19/4<L_i<3\cdot19/4-w_i.
```

Thus

```math
h_y+h_z\le w_y+w_z-19/2-1.5<m<19/2<|R_y|+|R_z|-2,
```

a contradiction. We used $`|R_y|+|R_z|\ge13`$ in the first inequality. Hence $`s\ge1.5`$. For every two-active sample we now have $`m<19/2-1.5=8\le|R_y|+|R_z|-2`$. By (4), $`s>19/4`$. This includes all admissible labels as defined in [the main proof](../orientation.md#3-arcs-at-a-typical-label).
