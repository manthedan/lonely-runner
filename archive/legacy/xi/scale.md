# Large prime factors of linear combinations at a fixed pair height

[Main results and proof index](README.md)

## 1. Large primes of a reduced linear form

Here is an arithmetic estimate for arbitrary distinct positive integer labels, with no limit on their sizes. Use at most $`N`$ labels. Write

```math
a=g A,\quad b=g B,\quad g=\gcd(a,b),\quad H=\max(A,B),
  \qquad \mathcal S_y(l)=\sum_{p>y,\,p\mid l}\frac1p
```

for nonzero integers $`l`$. Fix $`J>0`$. For all sufficiently large real $`R`$, outside at most $`O_J(N^2R^{-5})`$ ordered pairs with $`N/R\le H\le2NR`$, we have simultaneously

```math
\mathcal S_y(iA-jB)\le (\log R)^{-1/2},\qquad y=(\log R)^2, \tag{1}
```

for all integers $`|i|,|j|\le R^J`$ yielding a nonzero value.

If $`\log R\ge(\log N)^{3/4}`$ then (1) is immediate, since $`|iA-jB|\le4NR^{J+1}`$ and $`\mathcal S_y(l)\le\log|l|/(y\log y)`$. Otherwise $`R=N^{o(1)}`$.

Suppose the number of exceptions exceeds $`N^2R^{-5}`$ and fix the exceptional edges. Apply [the graph extraction for displaced pairs](../height-grid/large-prime.md#1-a-displaced-pair-with-a-large-prime), §1 only up to the displayed box, before any truncation on the denominators. This part uses only the range for $`H`$ and the number of edges. It does not use the shift, witnessing prime, speed bound or an upper power bound on $`R`$ beyond $`N^{o(1)}`$. Thus at least $`N^2R^{-510}`$ edges have the form

```math
a=z_1r/s,\quad b=z_2u/t,\quad
A=e rt,\quad B=fus,\qquad ef\le R^{400},
```

for fixed positive integers $`z_1,z_2,e,f`$ and positive integers in a box

```math
r\le L_1,\ s\le S_1,\ u\le L_2,\ t\le S_2,\qquad
L_1 S_1,L_2 S_2\le N R^{620}.
```

Here $`rs,ut\ge N R^{-600}`$ on the edges. In particular $`\max(L_1,S_1)\ge N^{2/5}`$ for large $`N`$.

Put $`\delta=(\log R)^{-1/2}`$ and fix the two integers $`i,j`$. If exactly one is zero, its nonzero companion times $`e`$ or $`f`$ costs $`o(\delta)`$ in $`\mathcal S_y`$ by the elementary bound. For each of the two remaining variables, over positive integers $`v\le V`$ we have

```math
\sum_{v\le V}\exp(y\mathcal S_y(v))
  \le V\prod_{p>y}\left(1+\frac{e^{y/p}-1}{p}\right)
  \ll V. \tag{2}
```

This is expansion over squarefree divisors, using $`e^{y/p}-1\le2y/p`$ and $`y\sum_{n>y}n^{-2}=O(1)`$. The exceptional fraction of the box is therefore $`O(\exp(-\delta y/3))`$.

Suppose both $`i,j`$ are nonzero. Put $`l=|iA-jB|`$. Omit primes dividing $`ij`$, at cost $`o(\delta)`$ in $`\mathcal S_y(l)`$. Any remaining prime of $`l`$ is coprime to $`AB`$ because $`\gcd(A,B)=1`$. We have $`1\le l\le N^2`$ for large $`N`$.

If the sum on the remaining primes exceeds $`\delta/2`$, some subset of them has product at most $`N^{1/4}`$ and sum of reciprocals exceeding $`\delta/40`$. Indeed take the longest initial segment in increasing prime order with product at most $`N^{1/4}`$. If this product is at least $`N^{1/8}`$, the segment has at least $`1/16`$ of all the primes by comparison of their average logarithms, and hence at least $`1/16`$ of the sum. Otherwise any remaining primes exceed $`N^{1/8}`$ and together contribute at most $`16N^{-1/8}`$.

Thus on each edge exceptional for these $`i,j`$

```math
\sum_{\substack{d\mid l,\ d\le N^{1/4}\\ d\ \mathrm{squarefree}\\
p\mid d\ \Rightarrow\ p>y,\ p\nmid ijAB}}
\prod_{p\mid d}(e^{y/p}-1) \ >\ \exp(\delta y/40).
```

For each fixed $`d`$ and all other variables fixed, use whichever of $`r,s`$ has range at least $`N^{2/5}`$. Its coefficient in $`i e r t-j f u s`$ is a unit modulo $`d`$ whenever the term can occur. Hence the relevant fraction of that interval is at most $`2/d`$ for large $`N`$. Summing as in (2), the entire left side summed over exceptional edges is $`O(L_1 S_1 L_2 S_2)`$. Each quadruple represents at most one pair.

Summing both cases over the $`O(R^{2J})`$ choices bounds the number of exceptional edges in the box by

```math
O_J(N^2 R^{1240+2J}e^{-\delta y/40}),
```

which is $`o(N^2 R^{-510})`$. This proves (1). The argument with $`N`$ replaced in the cardinality allowance by a fixed multiple is unchanged, using the same parameter $`N`$ in the definition of $`H/N`$.
