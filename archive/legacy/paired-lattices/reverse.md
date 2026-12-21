# Traversing the graph from the coarser side

[Projection](projection.md) · [Result](README.md)

## 1. Path records

Use the pruned graph $`Q`$ from [Projection §3](projection.md#3-the-finer-graph). Write $`y`$ afresh for a vertex on the side of $`u_*`$ and count paths

```math
y_1,\ w_1,\ y,\ w_2,\ y_2
```

through a middle vertex $`y`$. Write the labels and branches on the two legs as

```math
q_i w_i-y=I_i+O(P^{o(1)}/T),\qquad
p_i w_i-y_i=J_i+O(P^{o(1)}/T).
```

Here $`p_i`$ too is a label of $`Q`$. Require the four primes distinct. At $`y`$ a given label costs a power against its degree, and at $`w_i`$ a given label has subpower multiplicity, negligible since $`a>0`$. Thus with

```math
r=2.30,\qquad L=P^{a+1.70}
```

there are $`\asymp_*P^r L^2`$ paths. After division by the squared count of endpoints the exponent is

```math
g'=2(a+1.70)-r=1.10+2a. \tag{5}
```

Eliminating $`w_i`$ gives

```math
p_i y=q_i y_i+C_i+O(P^{1+o(1)}/T),\qquad
C_i=q_i J_i-p_i I_i.
```

At fixed $`y_1,y_2`$ use the record

```math
A=p_2 q_1,\qquad B=p_1 q_2,\qquad C=p_1 C_2-p_2 C_1,\qquad
|A y_1-B y_2-C|\lesssim P^2/T. \tag{6}
```

It leaves subpower choices of path. Factor $`A,B`$ to recover the labels up to bounded choices. The two conditions on $`p_i y`$ modulo one determine $`y`$ to within $`\lesssim1/T`$ up to subpowers. Indeed for two solutions the approximating integers at their difference are exactly proportional since $`P^2/T`$ saves a power, and $`p_1,p_2`$ are coprime. Apply the local count at $`T`$. With $`y`$ fixed the conditions on $`q_i w_i,p_i w_i`$ give $`w_i`$ up to subpowers in the same way, using the finer resolution $`T'`$. This recovers the edges up to subpowers.


Use [the endpoint rank calculation](../double-angles/paths.md#1-endpoint-ranks) on (6). Take all integer records with the size bounds $`|A|,|B|\lesssim P^2`$ and error as in (6), with common slack including all actual records. Rank three gives $`\lesssim P^6/T\lesssim P^{.30}`$ possibilities by triangulation. Endpoint pairs without two independent actual records give $`\lesssim1`$ paths by $`(A,B)=1`$. Both costs save powers by (5). Keep rank two and a dyadic count $`P^4/W'`$ of all records retaining $`\gtrsim P^r L^2`$ paths. Then $`W'\lesssim P^{4-g'}`$. Since $`T\asymp_* P^{5.70}`$, the records of each such pair lie in a plane

```math
A y_1^\circ-B y_2^\circ=C
```

with unique rational $`y_i^\circ`$. Writing $`m`$ for the least common multiple of their reduced denominators, [the rank-two estimate](../double-angles/paths.md#2-rank-two) gives

```math
m\lesssim W',\qquad |y_i-y_i^\circ|\lesssim W'/(mT),\qquad
(W')^2/T\lesssim P^{.10-4a}. \tag{7}
```

The last bound follows from $`8-2g'-5.70=.10-4a`$.

## 2. A rational at an old endpoint

On each retained path take

```math
y^\circ=(q_i y_i^\circ+C_i)/p_i=n_0/b_0
```

in lowest terms. This is independent of $`i`$ by the plane equation. Then $`b_0\mid m`$ by coprimality of $`p_1,p_2`$, and $`|y^\circ-y|\lesssim W'/(m T)`$ by (7). If $`q_i\nmid m/b_0`$ then $`q_i\nmid m`$. Otherwise the denominator of $`p_i y^\circ`$ has the full positive exponent of $`q_i`$ in $`m`$, whereas $`q_i y_i^\circ+C_i`$ has lost at least one factor. For these legs we get

```math
y^\circ\equiv -I_i \bmod q_i. \tag{8}
```

If either $`q_i`$ divides $`m/b_0`$, the candidate is unique among such paths at $`y`$. Indeed $`b_0\lesssim W'/P`$, $`|n_0-b_0 y|\lesssim W'/(PT)`$ and the cross determinant between two such candidates is $`o(1)`$ by (7).


Paths with both $`q_i`$ dividing $`m/b_0`$ are negligible. To check this let $`b_i`$ be the reduced denominator of $`y_i^\circ`$. At $`q_i`$ the other denominator $`b_{3-i}`$ has exponent at most that of $`b_0`$ by its own leg equation. Thus $`b_i`$ supplies the full exponent of $`q_i`$ in $`m`$, and $`b_i\mid m/q_{3-i}`$. This gives

```math
b_i\lesssim W'/P,\qquad
b_i|y_i-y_i^\circ|\lesssim W'/(PT).
```

Hence the approximant at $`y_i`$ is unique in this case too. From $`y_1`$ choose the incident edge to $`w_1`$ in $`\lesssim P^{1.70}`$ ways. Then $`q_1`$ has only subpower choices by $`q_1\mid b_1`$, leaving subpower choices at $`w_1`$ for that label. There are $`\lesssim P^r P^{1.70} L`$ such paths, negligible by $`a>0`$.

If $`\gtrsim P^r L^2`$ paths have one exceptional leg, fix $`y`$ with $`\gtrsim L^2`$ such paths. The unique candidate there matches $`\gtrsim L`$ legs by (8), since each matching leg accounts for $`\lesssim L`$ paths up to orientation. Otherwise take $`y`$ with $`\gtrsim L^2`$ paths matching on both legs. Fix a first leg with $`\gtrsim L`$ such continuations. Any two candidates from these paths are equal. Their cross determinant is divisible by $`q_1`$ by (8), and is bounded by $`\lesssim(W')^2/T=o(q_1)`$ by (7), using $`b_0\lesssim W'`$ and $`|n_0-b_0 y|\lesssim W'/T`$. Thus again one candidate matches $`\gtrsim L`$ legs.

Each incident edge at $`y`$ allows $`\lesssim P^a`$ continuations in its leg. In either case $`\gtrsim P^{1.70}`$ edges at this $`y=u_*`$ satisfy $`u_*^\circ\equiv-I'\bmod q`$ in the notation of [Projection (2)](projection.md#2-selection-across-systems), with one rational $`u_*^\circ`$ of height at most $`P^7`$.

## 3. Returning to the original exclusion

These edges arise from different original legs through this endpoint. Fix one of its $`\lesssim P^{.70}`$ old unrestricted edges, retaining $`\gtrsim P`$ legs. This fixes $`v,p,J_p`$. By Projection (2) we have on each

```math
p u_*^\circ-J_p\equiv -p I'-J_p\equiv -I
\pmod q.
```

Each leg here uses its own old selected edge up to subpowers. At $`v`$ a fixed selected label gives at most $`\lesssim P^\sigma`$ such edges, where $`\sigma=0`$. Thus $`\gtrsim P`$ different labels give [Finer Rows (13)](../finer-rows/graphs.md#3-one-system-of-two-primes) with the same rational $`p u_*^\circ-J_p`$ of height below $`P^{900}`$. This contradicts the uniform exclusion in [Ranges §1](ranges.md#1-the-first-reductions) and proves the theorem.
