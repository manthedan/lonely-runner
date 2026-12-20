# Rational values at the middle of four steps

[The common lift](systems.md) · [High degree](dense.md) · [Mixed count](counts.md)

## 1. The records

Use one system of [paired rows](systems.md). At one set of right vertices use two graphs $`A,U`$, possibly identical. A path has two legs from a middle left vertex $`u`$ in $`A`$ through $`v_i`$ to an endpoint $`u_i`$ in $`U`$, $`i=1,2`$. Its labels and branches, using a fresh subscript convention on this path, satisfy

```math
q_i u-v_i=I_i+O(P^{o(1)}/X),\qquad
h_i u_i-v_i=J_i+O(P^{o(1)}/X).
```

We use the following bounds on the graphs. There are $`\asymp_* P^s`$ middle vertices of degree $`\asymp_*P^j`$ in $`A`$, and the right degrees in $`U`$ are $`\asymp_*P^\rho`$. Here $`j,\rho>0`$. At one label the multiplicity in $`U`$ at a right vertex saves a power against $`P^\rho`$. A fixed label with a fixed branch has subpower multiplicity there. There are at most $`\lesssim P^r`$ endpoints in $`U`$. Use subpower multiplicity at left vertices for a fixed label in either graph. Denote the number of legs per middle vertex up to subpowers by

```math
L=P^{j+\rho}.
```

There are $`\asymp_* P^s L^2`$ paths with their four primes distinct. Indeed choose the two $`A`$ edges at the middle vertex and then the two $`U`$ edges, excluding the previous labels. An equality of primes between nonincident edges is excluded in the same way.

Let

```math
g=s+2(j+\rho)-2r.
```

In all uses $`g>0`$, $`P^4/T`$ and $`(P^6/T)P^{-g}`$ save fixed powers. We apply [Double Angles Paths §§1–2](../double-angles/paths.md#1-endpoint-ranks). Here are the details with the different roles. Each path gives a triple

```math
\begin{aligned}
  A_0&=q_2 h_1,\qquad B_0=q_1 h_2,\qquad
    C_0=q_1(I_2-J_2)-q_2(I_1-J_1),\\
  |A_0 u_1-B_0 u_2-C_0|&\lesssim P^2/T,\qquad
    (A_0,B_0)=1,\qquad |A_0|,|B_0|\lesssim P^2.
\end{aligned}
```

At given endpoints, this leaves subpower choices of path. Recover the labels by factoring. Two possible middle vertices have difference sent by both $`q_i`$ within $`\lesssim1/X`$ of integers, which are exactly proportional by $`P/X`$ saving a power. Use coprimality and the local count at resolution $`T`$, then the left multiplicity bounds.

Count all integral triples satisfying the same size and error bounds, allowing signs and removing coprimality. At rank at most one the actual triples number $`\lesssim1`$ by coprimality. This is also the cost at any pair without two independent actual triples. At rank three the count is $`\lesssim P^6/T`$ by triangulation in the three-dimensional region. Both costs save powers after summing over endpoint pairs by the conditions on $`g`$.

Keep rank two with two independent actual triples and a common dyadic count $`P^4/W`$ of all triples, retaining $`\gtrsim P^s L^2`$ paths. Thus

```math
W\lesssim P^{4-g},\qquad
\#\{\text{endpoint pairs}\}\gtrsim P^s L^2 W/P^4. \tag{11}
```

Proportionality in the first two coordinates implies proportionality in all three by $`P^4/T`$ saving a power. Hence there are unique rationals $`u_i^\circ`$ solving $`A_0 u_1^\circ-B_0 u_2^\circ=C_0`$ on the plane. By [the rank-two estimate](../double-angles/paths.md#2-rank-two), with $`m`$ the least common multiple of their reduced denominators,

```math
m\lesssim W,\qquad
|u_i^\circ-u_i|\lesssim W/(m T). \tag{12}
```

In particular this part applies also when the endpoints and middle vertices are all in the unrestricted graph.

## 2. A candidate on two legs

For the rest of this chapter assume the further bounds

```math
W^2/T\lesssim P^\gamma,\qquad 0\le\gamma\le1.30.
```

Suppose left degrees in $`U`$ are $`\lesssim P^l`$ for $`l>0`$, right degrees in $`A`$ are $`\lesssim P^\theta`$, and

```math
r+l+\theta=s+j+\rho. \tag{13}
```

Define the rational candidate on a retained path by

```math
u^\circ=\frac{h_i u_i^\circ+I_i-J_i}{q_i}
  =n/b
```

in lowest terms. This is independent of $`i`$ by the plane equation. It satisfies $`b\mid m`$ since $`(q_1,q_2)=1`$, and $`|u^\circ-u|\lesssim W/(m T)`$ by (12).

If $`h_i\nmid m/b`$, then $`h_i\nmid m`$. Otherwise $`h_i\mid b`$ with the same multiplicity as in $`m`$, whereas the reduced denominator at $`h_i`$ of $`h_i u_i^\circ+I_i-J_i`$ has lost at least one factor. Since $`q_i`$ is a unit there this is impossible. Thus such a leg matches the candidate in the sense

```math
h_i\nmid b,\qquad q_i u^\circ-I_i\equiv-J_i\bmod h_i. \tag{14}
```

If either $`h_i`$ divides $`m/b`$, the candidate is unique at $`u`$ among paths with this exception. Indeed

```math
b\lesssim W/P,\qquad |n-bu|\lesssim W/(P T)
```

and two possible candidates have a cross determinant $`\lesssim W^2/(P^2 T)=o(1)`$.

We may discard paths for which both $`h_i`$ divide $`m/b`$. To check this, write $`b_i`$ for the reduced denominator of $`u_i^\circ`$ in this paragraph. At $`h_i`$, the denominator exponent of $`q_{3-i} u^\circ`$ is at most that of $`b`$, and the equation with $`h_{3-i}`$ shows $`b_{3-i}`$ has this same upper bound at $`h_i`$. Thus only $`b_i`$ supplies the full exponent of $`m`$ there. Consequently $`h_i\mid b_i`$ and $`b_i\mid m/h_{3-i}`$. This gives

```math
b_i\lesssim W/P,\qquad
b_i|u_i-u_i^\circ|\lesssim W/(P T).
```

Hence this endpoint approximant too is unique at its vertex. In a path starting there $`h_1`$ has subpower choices by divisors, so these paths number $`\lesssim P^{r+\theta+j+\rho}`$. This saves a power against $`P^s L^2`$ by (13).

If a full count $`\gtrsim P^s L^2`$ remains with one exceptional leg, the unique candidate above matches $`\gtrsim L`$ legs at each of $`\gtrsim P^s`$ middle vertices after discarding those with too few. Indeed each matching leg accounts for $`\lesssim L`$ paths. Otherwise retain $`\gtrsim P^s L^2`$ paths with both legs matching.

## 3. Candidates at one vertex

Choose $`\gtrsim P^s`$ middle vertices $`u`$ each supporting $`\gtrsim L^2`$ of these paths. Count, for every reduced $`x=n/b`$ in

```math
1\le b\lesssim W,\qquad |n-bu|\lesssim W/T,
```

its number $`D_x`$ of matching legs from $`u`$, in the sense of (14). Use common subpower slack sufficient for all candidates just found. For each leg there are $`\lesssim P^\omega`$ matching candidates with $`\omega=\max(0,\gamma-1)`$. Indeed the vectors $`(b,n)`$ satisfying the linear congruence lie in a sublattice of index $`h_i`$ in $`\mathbb Z^2`$. Include negatives and the origin in the symmetric region. At rank two triangulation bounds their number by a constant times the area divided by $`h_i`$, and at rank one there is at most one reduced fraction with positive denominator. Hence

```math
\sum_x D_x^2\gtrsim L^2,\qquad
\sum_x D_x\lesssim L P^\omega. \tag{15}
```

Take a dyadic band of $`M`$ candidates each with $`D_x\asymp B`$, giving $`M B^2\gtrsim L^2`$. We may take a common band on $`\gtrsim P^s`$ vertices. If $`B\asymp_*L`$ this again gives one value matching $`\gtrsim L`$ legs at each such vertex. Otherwise we may assume a fixed power gap by passing to a subsequence.

Different candidates can match common legs at only subpower many primes by a nonzero cross determinant. At a fixed prime $`h`$ and residue of the candidate there are at most $`\lesssim P^j`$ matching legs. Indeed there are $`\lesssim P^j`$ choices for the middle edge through $`v_i`$ and then (14) fixes $`J_i\bmod h`$. Since $`|J_i|\lesssim P`$ and the endpoint is fixed up to subpowers at a given branch, the bound follows. Cauchy–Schwarz on the legs gives

```math
(MB)^2\lesssim L(MB+M^2 P^j).
```

Since $`MB^2\gtrsim L^2`$ and $`B`$ saves a power against $`L`$, the first term on the right can be absorbed. Using (15) again gives

```math
L P^{-\omega}\lesssim B\lesssim (L P^j)^{1/2}.
```

Thus

```math
\rho\le 2\omega. \tag{16}
```

In particular if $`\rho>2\omega`$ we can choose one rational $`u^\circ`$ of height $`\lesssim W`$ matching $`\gtrsim L`$ legs at each of $`\gtrsim P^s`$ middle vertices.

## 4. Corresponding right values

Whenever we have these single values, at $`\gtrsim P^{s+j}`$ edges of $`A`$ the rational $`q u^\circ-I`$ matches $`\gtrsim P^\rho`$ incident edges of $`U`$ at $`v`$. Matching means taking the value $`-J\bmod h`$ for the corresponding endpoint branch and prime. This follows by counting legs and using the upper bound $`\lesssim P^\rho`$ on the number of continuations from each middle edge.

At $`v`$ there are $`\lesssim1`$ such popular values. Indeed two distinct rationals in this polynomial height range have subpower many common matching edges, by a nonzero cross determinant and the bound at fixed label and branch. For $`M'`$ such values the count $`S`$ of matches therefore satisfies

```math
S^2\lesssim P^\rho(S+(M')^2),\qquad
S\gtrsim M' P^\rho,
```

giving the assertion since $`\rho>0`$. Choose one most frequent value $`v^\circ`$ at each $`v`$. This leaves $`\gtrsim P^{s+j}`$ edges satisfying (9). Discard primes $`q`$ dividing the denominator of the corresponding $`u^\circ`$, losing subpower many edges per middle vertex, negligible by $`j>0`$. Thus (8) holds on the remaining edges as well. The heights are at most $`P^7`$ since $`W\lesssim P^4`$.

This finishes the assignment argument for [high degree](dense.md). In [the mixed case](counts.md) we will also use the exact exponents at equality in (16).
