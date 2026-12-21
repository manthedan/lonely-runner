# Uniformity for weights chosen after the maps

[Statement](README.md) · [Four columns](cycles.md) · [Application](application.md)

## 1. Truncation

Continue with [the finite box and maps](forms.md#1-measures-and-maps). Set

```math
a=1/(1000D),\qquad b=1/10.
```

Delete every digit class of either individual map of size above $`P^{1+a}`$ and every simultaneous class of size above $`P^b`$. Use sizes on the original box before any deletions. From [(9)](forms.md#1-measures-and-maps), the number deleted, averaged over $`p,q`$ and the maps, is

```math
O(P^{2-a+20\eta}). \tag{14}
```

Indeed bound each large class size by its square divided by the threshold on individual classes, or its cube divided by the squared threshold on simultaneous classes.

Denote the truncated matrix by $`M^*`$, always using a superscript $`\top`$ for transpose. With $`F`$ as in [the fourth moment](cycles.md#1-the-estimate), for fixed $`f`$ satisfying (10) we have

```math
\operatorname{Av}_p\operatorname{Av}_q\,\mathbb E F(M^*)
  \ll P^{4-1/(5D)}. \tag{15}
```

Deleting whole rows or columns contracts the singular values. The matrix $`V`$ of entries then removed by the simultaneous size cutoff has squared sum of entries at most $`\sum_{u,v}n_{p,q}(u,v)^3/P^b`$. Also $`\|V\|_{\mathrm{op}}\le P^{1+a}`$ by the absolute row and column sums. Hence

```math
\operatorname{Av}_p\operatorname{Av}_q\,\mathbb E F(V)
  \ll P^{4+2a-b+20\eta}
```

by (9). This and (11) give (15), using the triangle inequality for the fourth root of $`F`$. Equivalently one can expand the fourth power and use Cauchy–Schwarz on the matrix products.

## 2. Replacing one family of maps

With probability $`1-O_A(P^{-A})`$ for every fixed $`A>0`$ in the independent finite levels, the following holds **simultaneously** for all real $`f`$ satisfying (10):

```math
\operatorname{Av}_p\operatorname{Av}_q F(M^*)
  \ll P^{4-1/(5D)}. \tag{16}
```

In particular $`f`$ can depend on all the realized maps. Only the given choices of denominator type are fixed in advance.

Fix any allowed map at $`q`$. On ordered pairs of indices $`i,j`$ having a common defined $`q`$-digit in a retained individual class, put $`h(i,j)=f(i)f(j)`$. The number of these coordinates, and hence $`\|h\|^2`$, is $`O(P^{3+a+\eta})`$. Regard the trace for these two maps as

```math
F(M^*)=\langle h,T_{p\mid q}h\rangle. \tag{17}
```

The matrix entry from $`(i,j)`$ to $`(i',j')`$ is one when $`i\sim_p i'`$ and $`j\sim_p j'`$ and all four indices survive all deletions, and zero otherwise. Indeed grouping the two factors of the same $`q`$-digit in (12) before taking expectations gives (17).

The matrix is symmetric, with

```math
\|T_{p\mid q}\|_{\mathrm{op}}\le P^{1+a+b}.
```

In one row there are at most $`P^{1+a}`$ choices of $`i'`$ by the $`p`$-class test. Then both digits at $`j'`$ are specified, allowing at most $`P^b`$ choices. For the fixed $`q`$ map the matrices are independent over $`p`$. Write $`\mathbb E_p`$ for fresh sampling of the map at $`p`$. With failure probability $`O_A(P^{-A})`$,

```math
\left\|\operatorname{Av}_p(T_{p\mid q}-\mathbb E_p T_{p\mid q})
\right\|_{\mathrm{op}}
  \le P^{1+a+b-1/4}. \tag{18}
```

To prove this divide each centered matrix by $`2P^{1+a+b}`$. Expand the trace of the $`2k`$-th power of their average, with $`k`$ a fixed positive integer. Any tuple with a singleton index has expectation zero by integrating that one matrix, and there are $`O_k(P^k)`$ remaining tuples. Their absolute traces are at most the number of coordinates. The resulting expectation is $`O_k(P^{3+a+\eta-k})`$, bounding the $`2k`$-th moment of the norm. Apply Markov with $`k`$ sufficiently large. The estimate extends simultaneously to every $`q`$ and every allowed choice of its map, since there are only polynomially many choices. Use also the reversed estimate with the roles exchanged.

On this event replace first the maps at $`p`$ by their expectations in the sense of (17), namely average the entire trace over a fresh map, holding $`f`$ fixed. The error in the prime averages is at most

```math
O(P^{4+2a+b+\eta-1/4}),
```

by (18). With the fresh map fixed, use the reversed estimate and then integrate out the fresh map. Thus the original prime averages differ from the averages with **both** maps sampled afresh by at most twice this error. Apply (15) to get (16).

## 3. All ordered pairs

We will use (16) without the disjoint list condition, still excluding $`p=q`$. Give each integer in $`[P,2P)`$ its binary expansion with a common number of bits. Assign each ordered pair of different primes to their first differing bit and its orientation. For each bit and orientation take the two disjoint prime lists at that bit and use (16). There are $`O(\log P)`$ choices. The trace is nonnegative so extra pairs in the lists cause no problem. Thus outside an event of probability $`O_A(P^{-A})`$ the sum divided by $`P^2`$ over all ordered pairs is

```math
O(P^{4-1/(6D)}) \tag{19}
```

uniformly for the same functions. The average deletion bound (14) likewise holds with an extra logarithm allowed.
