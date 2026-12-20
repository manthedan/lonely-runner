# Graph reductions

[Main results and proof index](README.md)

## 1. Passing to the mixed range

Suppose [Theorem 1](README.md#1-a-graph-estimate) fails for some $`\epsilon>0`$. Take one counterexample sequence for each of a succession of positive $`\delta`$ tending to zero. For each sequence separately fix $`[h]`$, an assignment exponent and a positive lower bound for $`[\ell]`$. Minimize $`[P]`$ and then $`[P/\ell]`$ as in [Finer Rows, Ranges §1](../finer-rows/ranges.md#1-normalization). This diagonal minimization retains the given bounds on the exponents. Necessarily $`[P]\ge3/8`$, since [Parallel Classes, Theorem 2](../parallel-classes/README.md#2-applications) excludes any smaller exponent by using an intermediate exponent below $`3/8`$.

Use exponents to base $`P`$ and retain the conventions for subpower factors, equivalent here to $`P^{o(1)}`$. Write

```math
\nu=1/[P],\qquad \beta=3-\nu,\qquad k=2+\nu[h],\qquad t=\nu[P/\ell].
```

For sufficiently small $`\delta`$ we have

```math
\nu>2.6,\qquad 1/3\le\beta\le .34,\qquad
2\le k\le 8/3-8\epsilon/3.
```

The last inequality uses $`\nu\le8/3`$ and we can assume $`0<\epsilon\le1/4`$. As in Finer Rows we have

```math
K\asymp_*P^k,\quad R=K(\ell/P)^2,\quad Y\asymp_*P^{k+1-\beta},
  \qquad X=PY,\quad T=PX.
```

Apply the first steps in [Active Lifts, Normalization §§1–2](../active-lifts/normalize.md#1-fixed-hypotheses-first), before the four-edge comparison. Their strict scale comparisons still hold since $`\nu>2.6`$ gives a power saving both in $`K/Y`$ and in $`P^{1.2}K/X`$. The small-factor argument at exponent up to $`.6`$ still uses a positive exponent of $`K/D^2`$ at that factor $`D`$. Consequently $`t\le\beta`$, and we can use $`\asymp_*K`$ original rows with $`\asymp_*\ell`$ prime labels per row and $`\lesssim R`$ chosen bins, at most $`\lesssim P^t`$ edges per bin and label, and hence $`\lesssim P^{1+t}`$ per bin. The assignment bound is preserved with a power saving. Use the selected pairs of labels $`\Omega`$ there.

For $`t\le\beta/2`$ these are the normalized graph data of [Path Sections, Theorem 2](../path-sections/README.md#2-the-high-degree-case). Its conclusion $`k\ge6-10\beta`$ is impossible for all sufficiently small $`\delta`$, by $`\beta\to1/3`$ and the fixed gap for $`k`$. Thus we may take $`t>\beta/2`$.

For reference we check the numerical changes in the proof of [Finer Rows, Ranges](../finer-rows/ranges.md). With $`t>\beta/2`$ its $`\zeta`$ is zero. The projected coarse bin exponent $`\sigma`$ is nonnegative and the four-edge parameters in [Active Lifts (4)](../active-lifts/normalize.md#3-the-comparison-for-four-edges) have $`\delta=\theta=\rho_0=\sigma`$ there, including when all are zero. We have $`\sigma\le t\le .34`$.

The same two margins in (4) cannot both be positive. In the [path count](../branch-parity/paths.md#2-counts-at-fixed-endpoints) for $`n=4`$, requiring distinct labels uses a power gap between the total degree and that at one label on each side. This holds since $`t<1`$, the left degree exponent is $`1-t`$ with one occurrence per label, and the right degree exponent is $`1+\sigma`$ with multiplicity exponent at most $`\sigma`$. The [determinant comparison](../branch-parity/margins.md#1-inequalities-at-the-two-ends) uses the two strict margins themselves. For the [list bound](../branch-parity/assign.md#1-lists) only coarse bins occur at the two ends. Thus $`g=1+2\sigma`$ and $`z_0=\sigma`$ in that proof. The needed inequality $`\eta>t+z_0`$ follows from $`\eta>g/2=1/2+\sigma`$, even for $`t\ge1/3`$. This verifies the uses of the old cutoff $`1/3`$.

The margins are bounded below by $`1-4t+2\sigma`$ and $`4-k-2t`$, respectively. The second is positive. As in [the completion comparison](../finer-rows/ranges.md#2-a-last-restriction-from-completion) we obtain

```math
1/4\le t\le\beta,\qquad
0\le\sigma\le\min(2t-1/2,\beta-t). \tag{8}
```

Indeed the comparison if $`\sigma>\beta-t`$ uses $`RP/Y\lesssim1`$ and the strict inequality $`\sigma\le2t-1/2<t`$. It is applied inside each sequence where minimality is available.

## 2. Graphs with two kinds of edges

From here on, use one diagonal sequence with limiting exponents

```math
\beta=1/3,\qquad 2\le k<8/3
```

and (8). More precisely, take subsequences where the exponents through (8) converge, and take one sufficiently late instance per sequence. The data required are only the row, bin, spacing and degree bounds just obtained, the selected pair family and its coarse band as in [Finer Rows, Ranges §1](../finer-rows/ranges.md#1-normalization). This includes that the counts $`m_{r,z}`$ on the band are $`\lesssim P^\sigma`$ on both sides at the selected pairs. The power exclusion (FR 3), using the formula numbers of Finer Rows, has a fixed $`\xi=10^{-5}`$ by [Active Lifts §2](../active-lifts/normalize.md#2-pairs-and-classes) since $`t\ge1/4`$ and $`k<3.1`$. Thus all subpower factors can be taken along the diagonal, and no later step needs the original assignment exponent or the two minimality properties.

Use [Finer Rows, Graphs §§1–3](../finer-rows/graphs.md) on this sequence. Its two centered projections use $`K/Y`$ saving a power and $`RP/Y\lesssim1`$. Its degree comparisons use (8), allowing the endpoint $`\beta=1/3`$. We record the outputs and one multiplicity from that construction. Letters used locally in Lemmas 2 and 3 are free again.

* At a coarse bin $`z`$ for the image by a pair of labels, a vertex $`(r_1,b_1)`$ consists of a label and an original bin. It has selected neighbors $`(q,y)`$ involving a selected pair $`(q,r_1)`$ at an original row, and unrestricted neighbors $`(p,y_*)`$ from a row $`x_*`$ with $`p`$ selected there, without requiring $`r_1`$ to be selected. Thus $`p x_*`$ hits $`b_1`$ and $`r_1 x_*`$ hits $`y_*`$, with $`y_*`$ allowed anywhere in the original partition.
* On the unrestricted band each $`(p,y_*)`$ used at $`z`$ has $`\lesssim P^c`$ adjacent items $`(r_1,b_1)`$ by the band in (FR 8). At each $`y_*`$ the multiplicity of $`(x_*,r_1)`$ has exponent $`c'`$. We have

```math
t+\sigma\le c\le c'\le 1+\sigma,\qquad
E=c'-c\le\max(1/3-t-\sigma,(c'-1)/2)\le1/3-t. \tag{9}
```

  In particular the original rows used here obey (FR 9). For $`b,V\ge1`$, at most $`\lesssim b V P^{c'+\sigma-1}`$ are within $`V/X`$ of a reduced fraction with denominator $`b`$.
* Pair two vertices $`(r_i,b_i)`$ with distinct primes $`r_i`$ at the same $`z`$. In the system $`(r_1,r_2)`$ this gives a right vertex $`v`$. The two kinds of common neighbors give edges from left vertices $`u,u_*`$ of graphs $`A,U`$ with equations

```math
q u-v=I+O(P^{o(1)}/X),\qquad
p u_*-v=J_p+O(P^{o(1)}/X). \tag{10}
```

  In particular $`r_2 u_*=x_*+O(P^{o(1)}/X)`$ modulo one for the first original row. In one system there are subpower local counts on the two sides at scales $`T`$ and $`X`$, respectively. Fixed labels on the left, or fixed labels and branches on the right, have subpower multiplicity. At any right vertex and label the bounds in $`A,U`$ are $`\lesssim P^\sigma,\lesssim P^t`$, respectively. No rational of height $`\le P^{900}`$ can reduce to $`-I\bmod q`$ on $`\gtrsim P`$ distinct selected labels at one right vertex, by (FR 13).

## 3. Retaining a family of systems

Use the bands in (FR 11)–(FR 14). Keep $`\asymp_*P^{2-e}`$ systems of common scales, with $`D,e\ge0`$ and $`d=D-e\ge-\sigma`$. In each system we have $`\asymp_*P^{k-2t-d}`$ right vertices, with degrees of exponents

```math
\theta=1+\sigma,\qquad \rho=t-\sigma+c+D
```

in $`A,U`$, respectively. Prune $`U`$ to left count and degree exponents $`r,l`$ and retain all selected edges at the remaining right vertices, as there. Thus

```math
r+l=k-2t-d+\rho=k-t-\sigma+c+e,\qquad
1-t-\sigma-E\le l\le 1-t. \tag{11}
```

The total count of left vertices in $`A`$ per system is $`\lesssim P^k`$.

For this simultaneous choice, the argument at the end of Graphs can first keep at least half the systems by using twice the average bound for the $`U`$ left count. The degree band retaining a subpower fraction of edges can be taken common by pigeonholing over logarithmically many choices. The same convention applies to subsequent degree bands. All prunings use the original degree or count upper bounds. One may choose sufficiently small subpower factors simultaneously, and pass to subsequences for limiting exponents.
