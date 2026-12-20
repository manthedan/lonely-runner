# Returning to the rows

[Main results and proof index](README.md)

## 1. An approximation at many endpoints

Keep the systems and paths of [Four steps §2](paths.md#2-selected-middle-edges). Put $`g=10/3-k`$. At one pair of endpoints use the centered body

```math
|A|,|B|\le C_0 P^2,\qquad
|A u_1-B u_2-C|\le C_0 P^2/T
```

with a common subpower factor $`C_0`$ retaining all actual records. Its volume is $`\lesssim P^6/T\lesssim P^g`$.

Discard endpoint pairs with at least one thousandth of their distinct records in some real linear plane. Their paths cannot contribute the full exponent by [the exclusion of a plane](paths.md#2-selected-middle-edges), since path multiplicity at fixed endpoints and record is subpower. On remaining nonempty pairs the record set spans. Thus there are at most $`\lesssim P^g`$ records per pair by triangulating. Comparing with the total path count and the upper bound $`\lesssim P^{2r}`$ on the number of pairs gives

```math
g\ge G=2(l+\theta)-s\ge 10/3-k=g.
```

Consequently $`s=k`$ and $`l+\theta=5/3`$, in particular

```math
l\le2/3<g.
```

In each system there are $`\gtrsim P^{2r}`$ endpoint pairs each carrying $`\gtrsim P^g`$ distinct records, by cutting at a sufficiently small subpower fraction of the average.

For each such pair take the labels $`p_1`$ at its first endpoint in $`U`$. There are $`\lesssim P^{2/3}`$ choices, and the first coordinate $`A=q_2 p_1`$ of each record is divisible by one of them. Apply [Lemma 3](kernel.md#1-statement) with $`\lambda=2/3`$ and this coordinate as the primitive linear form. There is a nonzero integral triple $`(0,B,C)`$ satisfying

```math
|B|\lesssim P^{2-(g-2/3)},\qquad
|B u_2+C|\lesssim P^{2-(g-2/3)}/T.
```

Here $`B\ne0`$, since otherwise the integer $`C`$ has absolute value less than one. This is uniform over pairs and systems by applying the lemma to any sequence with worst loss.

The second endpoint $`u_2`$ therefore admits a reduced fraction $`a/b`$ with

```math
b\max(1,T|u_2-a/b|)\lesssim P^{k-2/3}. \tag{15}
```

There are $`\gtrsim P^r`$ distinct such endpoints in each system, since the number of first endpoints is $`\lesssim P^r`$.

## 2. Counting across systems

All these second endpoints have degree $`\asymp_*P^l`$ in $`U`$. For each of their edges take the first original row $`x_*`$ as in [Graph reductions §2](ranges.md#2-graphs-with-two-kinds-of-edges). Multiply (15) by the second system prime $`r_2`$ in the coordinate $`u_2`$ and reduce the resulting fraction modulo one. Since $`r_2\asymp_*P`$, $`r_2u_2=x_*+O(P^{o(1)}/X)`$ modulo one, and $`T=PX`$, this gives a reduced fraction $`a'/b'`$ with

```math
b'\max(1,X|x_*-a'/b'|)\lesssim P^{k-2/3}.
```

We count the edges producing this estimate, including the choices of system. By (11) the number is at least

```math
\gtrsim P^{2-e+r+l}=P^{k+2-t-\sigma+c+o(1)}.
```

We have $`\sigma=0`$. Indeed $`l+\theta=5/3`$ forces $`E=1/3-t`$ by (11). If $`\sigma>0`$, both entries in the maximum in (9) are strictly smaller than $`1/3-t`$ since $`c'\le1+\sigma`$ and $`\sigma\le1/3-t`$.

For each $`x_*`$ there are $`\lesssim P^{1-t}`$ choices of the original label $`p`$, and $`\lesssim P`$ choices of $`r_1`$. These specify the bins $`b_1,y_*`$ and the coarse bin $`z`$ up to subpowers by the original construction. There are $`\lesssim P^c`$ choices of the second item $`(r_2,b_2)`$ at $`z`$ adjacent to $`(p,y_*)`$ by (9) and the band there. Together these data determine the edge up to subpowers by the subpower multiplicity per adjacency. Thus there are $`\gtrsim P^k`$ distinct rows with the approximation.

Use [Lemma 2](rational.md#1-two-directions-of-the-same-count) on the original graph. Take $`W=P^{k-2/3+o(1)}`$ large enough to include the bounds. We have $`W\le P^2`$ since $`k<8/3`$, and

```math
W^2/K\lesssim P^{k-4/3}\le P^{4/3},\qquad
W/Y\lesssim P^{-4/3}.
```

The degree hypotheses hold and $`t+\beta\le2/3`$. This is the contradiction of Lemma 2, proving [Theorem 1](README.md#1-a-graph-estimate).
