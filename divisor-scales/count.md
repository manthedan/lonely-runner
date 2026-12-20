# Counting products on one direction

[Main results and proof index](README.md)

## 1. Which factors must be active?

Use [the weighted pairing (5)](inputs.md#3-pairing) after the three exceptions, for repeated directions only. Write

```math
A_{ij}=\frac{u_j}{(u_i,u_j)}
  =\frac{G_i}{(G_i,G_j)},\qquad
A_{ji}=\frac{u_i}{(u_i,u_j)}.
```

By [Pivot Count (10)–(11)](../pivot-count/directions.md#1-counting-factors),

```math
\frac{A_{ij}}{A_{ji}}\asymp\frac{f_i}{f_j},\qquad
\Omega_b(A_{ij}),\ \Omega_b(A_{ji})\le b^\rho \tag{6}
```

simultaneously for all dyadic $`b\ge H_*`$, except on paired mass $`O(H_*^{-c'})`$ for a fixed $`c'>0`$. Here $`\Omega_b`$ counts with multiplicity through $`\exp(\exp b)`$. This part of the proof there uses the count at a center and the output bounds alone. Also the prime estimate used in the proof of [Pivot Count (12)](../pivot-count/directions.md#2-transport-of-the-digits) gives for each prime $`r\mid A_{ij}`$ other than $`p_j`$,

```math
v_r(n_{z_i})\ge v_r(z_i)-v_r(z_j)
  = v_r(z_i/G_i)+v_r(A_{ij}). \tag{7}
```

For a zero numerator take valuation $`+\infty`$. Indeed $`z_j`$ has the level of $`G_j`$ at this prime. The transport uses only the common residue and the equality of the two extension centers at the output.

If $`r\ge U`$ in (7), the square exclusion in [Inputs §2](inputs.md#2-the-orbit-restriction) forces $`v_r(z_i/G_i)=0`$ and $`v_r(A_{ij})=1`$. The $`x`$ numerator is a unit at $`r`$ by the exclusion of two divisible hits, since $`v_r(x)\ge v_r(z_i)\ge1`$. In particular $`r\nmid D_{x z_i}`$. Thus $`r`$ belongs to $`\mathcal R_0`$ for the input $`i`$ by (3), and its bit is active. This also gives $`r\notin\mathcal T`$, and both indices use the same $`\mathcal T`$ by equality of directions. Interchange $`i,j`$ for the other quotient.

Set

```math
h=\left\lceil\log\log\max\{p_i,p_j,\ P^+(A_{ij}A_{ji})\}\right\rceil,
  \qquad k=\lceil(2h)^\rho\rceil
```

with $`P^+`$ the largest prime factor and $`P^+(1)=1`$. By (6) each quotient has at most $`k`$ prime factors counted with multiplicity. Use the first dyadic $`b\ge h`$. Also $`H_*\le h`$ and $`h\le B/3`$ for large $`N`$ by (3). Orient the pair so that its maximum is either $`p_j`$ or a prime dividing $`A_{ij}`$. The remaining argument bounds each orientation separately.

## 2. The list before using any bits

Fix $`h`$ and the first input $`x,y,z_i`$ on a marked orbit, initially leaving all activation bits unused. The labels, normal, $`p_i,f_i,u_i`$ and signed displacement $`J_i`$ are fixed. We claim there is a union $`\mathcal I`$ of at most

```math
\exp((1-\epsilon)h+o(h)) \tag{8}
```

unit intervals prescribed by these data, such that every second choice gives

```math
\log M+(1+a)\log p_j\ \in\mathcal I,\qquad
A_{ij}=m_0 p_j^a M. \tag{9}
```

Here $`m_0`$ uses primes below $`U`$, $`0\le a\le k`$, and $`M`$ is squarefree, coprime to $`p_j`$ and supported on at most $`k`$ active primes of $`\mathcal R_0`$ of the first input.

In fact the form of $`M`$ was proved in §1. Likewise $`A_{ji}`$ is a product of a divisor tested in $`\mathcal D_h(u_i,\mathcal T)`$, a power of $`p_i`$ of exponent at most $`k`$, and factors below $`U`$. Both small parts have logarithm at most $`k\log U`$. Thus the possible logarithms of $`A_{ji}`$ are covered by the number in (8), allowing also the shifts by $`-\log m_0`$. Here $`k\log U\le k\log h`$.

The factor $`f_j/p_j`$ has at most $`\exp(o(h))`$ possibilities prescribed by $`|J_i|`$, without fixing the branch prime $`R_i`$. This is the same divisor count as in [Last Prime, Pairing §2](../last-prime/pairing.md#2-repeated-primes-and-coincident-directions). Explicitly, $`f_j/p_j\mid S\mid J_i`$. Factors above $`L^2`$ exceed $`N^{\kappa(1-\delta)}`$ and $`|J_i|\le2T N^A`$, giving boundedly many choices. The part below $`\exp(\exp h_0)`$ has at most $`\exp(\sqrt{H_*})`$ choices. From $`h_0`$ to log-log $`h`$ there are $`O(h)`$ possible primes in $`J_i`$ by the block tests, without square factors. Of these at most $`O(h^{9/10})`$ can occur in $`f_j`$, by subtracting the lower count for the common displacement at input $`j`$ from the upper count at that pair, summing the dyadic bounds and using the square exclusion there too. Those tests are available since $`h\le B/3`$. This proves the count.

Finally (6) gives

```math
\log M+(1+a)\log p_j
  =\log A_{ji}-\log m_0+\log f_i-\log(f_j/p_j)+O(1).
```

Combining the lists proves (8)–(9).

## 3. A reciprocal bound

At a fixed first input with its branch, (5) bounds the total weight of second indices at $`p_j=q`$ by $`O(1/q)`$. For each $`h`$ we may therefore bound the second choices by summing $`O(1/q)`$ over all $`q,a,M`$ satisfying (9), the restrictions of that formula, and

```math
h-1<\log\log\max(q,P^+(M))\le h. \tag{10}
```

The orientation and $`U\ll P_N`$ ensure (10). The bound no longer depends on the prime $`R_i`$ or other branch data, except through the specified orbit invariants and the actual activation bits. Thus in the integration over first inputs we can use domination by the $`\nu_s`$ selection, as in [Inputs §3](inputs.md#3-pairing), and then twice the full measure on good marked orbits from §2 there. For any specified eligible squarefree $`M`$ the bit probability is $`1/M`$. If one of its factors is ineligible the term can be dropped. Consequently it suffices at each marked orbit to bound

```math
\sum_{q,a,M}\frac1{qM}
```

with (9)–(10) but no activation requirement. Restrict here to orbits whose fixed data meet the cuts used in §2, since otherwise no selected input is present.

If $`q`$ is largest, fix $`a,M`$. Each interval of (8) puts $`\log q`$ in one interval of length at most one. The reciprocal prime sum on such an interval subject to (10) is $`O(e^{-h})`$ by the prime counting bound. If a prime of $`M`$ is largest, remove it, fix $`a,q`$ and the remaining factors and apply exactly the same estimate on its logarithm. In either case the other factors use at most $`k+1`$ primes through $`\exp(\exp h)`$, so their total reciprocal cost, even counting ordered choices and the choices of $`a`$, is

```math
\le(k+1)(1+O(h))^{k+1}=\exp(o(h)).
```

The sum is therefore $`\ll\exp(-\epsilon h+o(h))`$ by (8). Integrating over the orbits of bounded total measure and summing the geometric bound over $`h\ge H_*`$ proves the required deletion with (6). This completes both proofs.
