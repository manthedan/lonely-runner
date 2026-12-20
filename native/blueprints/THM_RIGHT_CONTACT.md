# [THM_RIGHT_CONTACT](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [finite statement]. Let $`V\subset[1,3n]`$ consist of positive integers. Fix $`q=2n+D\notin V`$ odd with $`0<D<n/4`$. Write

```math
E(L)=\#\{2\mid v:0<v\le L,\ v\in V\},\qquad
M_q(L)=\#\{2\mid v:0<v\le L,\ q-v\notin V\},
```

```math
T(D)=\#\{n-D\le h<n:h,2h\notin V,\ 3h\in V\}.
```

Let $`J_q`$ count coprime $`1\le h<q/2`$ for which some $`|t|\le1`$ gives strict clearance (all distances $`>1/n`$) at time $`h^{-1}/q+t/(nq)`$, the inverse taken modulo $`q`$. Then for every $`D\le L\le2D`$,

```math
E(L)\le M_q(L)+T(D)+J_q+\frac{q-1-\varphi(q)}2+|V|-n+1. \tag{1}
```

Step 2 [signed residues]. Put $`z(u)=\#\{w\in\pm V:w\equiv u\bmod q\}`$, $`a=1_{\{z=0\}}`$, and

```math
R(u)=z(u)-1+a(u)-a(u/2)\qquad(u\in\mathbb Z/q).
```

This is even, with $`R(0)=-1`$ since $`q`$ is free. Hence

```math
\sum_{0<u<q/2}R(u)=|V|-n-(D-1)/2. \tag{2}
```

Every negative term equals $`-1`$ and takes the form $`R(2h)`$ up to reflection for a unique $`0<h<q/2`$ with $`z(h)=0,\ z(2h)\le1`$. Discard at most $`J_q+(q-1-\varphi(q))/2`$ such terms. On the rest there is a hit at every shift, i.e. a signed $`w\in\pm V`$ and $`1\le e\le5`$ with

```math
w\equiv eh\bmod q,\qquad |en+tw|\le q.
```

The absolute lift index is at most five since $`q+3n<6n`$, and zero is excluded.

Step 3 [outward shift]. At $`t=0`$ this forces $`z(2h)=1`$. Let $`v`$ be that unique signed representative. If $`|v|>D`$, take $`t`$ just beyond $`D/v`$ in the same direction. A fixed further blocker along a subsequence has

```math
3\le e\le5,\qquad wv<0,\qquad (en-q)|v|\le D|w|. \tag{3}
```

In particular $`|v|\le3nD/(n-D)<n`$. Also $`|v|\le D`$ is already below $`n`$, so in all cases $`v=2h`$ or $`v=2h-q`$.

Step 4 [uses 3]. For $`v=2h`$, either $`h\le D`$ or (3) requires $`e=3`$ since $`2(2n-D)>3n`$. The negative candidates $`3h-q`$ and $`3h-2q`$ require respectively $`h\le D`$ and $`h\le2D`$. The latter would give $`2q-3h\ge4n-4D>3n`$, impossible. Further negative candidates are outside height. Thus $`h\le D`$ and $`2h\in V`$.

Step 5 [uses 3]. For $`v=2h-q=-b`$ with $`b>D`$, (3) gives $`b\le3nD/((e-2)n-D)`$. If $`e=4,5`$, then $`eh>3n`$ by $`h=(q-b)/2`$ and $`D<n/4`$. Even $`eh-q`$ can meet (3) only for $`b\le D`$, by substitution. If $`e=3`$, $`3h+q>3n`$ since $`b<n`$, and $`3h-q`$ also requires $`b\le D`$. Thus $`w=3h`$, forcing $`b\le3D`$, i.e. $`n-D\le h<n`$. Both $`h`$ and $`2h`$ are absent by $`z(h)=0`$ and uniqueness at $`2h`$. These terms cost at most $`T(D)`$. The remaining case $`0<b\le D`$ requires the odd speed $`b\in V`$.

Step 6 [telescope]. Sum first over the positive even $`u\le L`$. Since $`z(u)\ge1_{u\in V}+1_{q-u\in V}`$, this part of (2) contributes at least

```math
E(L)-M_q(L)
  -\sum_{\substack{h\le L/2\\h\ {\mathrm{odd}}}}a(h)
  +\sum_{\substack{L/2<h\le L\\h\ {\mathrm{even}}}}a(h).
```

Of the Step 4 costs still outside this sum, $`h>L/2`$ is necessary since $`2D<q/2`$. Even $`h`$ there are paid by the last positive sum. The odd costs together with the negative sum use only absent odd $`h\le D`$. Step 5's remaining odd charges use distinct present odd $`b\le D`$. This combined budget is $`(D+1)/2`$. Substitution in (2) proves (1).

Step 7 [asymptotic application]. Take actual almost-covers as in OBJ_ACTUAL_COVER of height $`C\le3`$. Along a subsequence suppose free odd $`q`$ tend in scale to $`2+d`$, $`0<d<1/4`$, with $`\varphi(q)/q\to1`$ and $`J_q=o(n)`$. Then (1) gives

```math
\liminf \frac{M_q(L)+T(D)}n\ge\lambda/18 \qquad (L/n\to\lambda\in[d,2d]).
```

Indeed except for $`o(n)`$ inputs $`m\le L/3`$, some $`m,2m,3m`$ belongs to $`V`$. This is the pure test of THM_SCALAR_THREE Step 4 (before any scalar averaging), using THM_ALL_RAYS Steps 8–9 with the single fused ray. Equivalently cut off $`m/n`$ near zero and use the open denominator interval $`(3+3m/n,4)`$. Count even $`m`$ and at most three preimages per selected even term. Also $`\sum_{q\ {\mathrm{free}}} J_q=o(n^2)`$ by the strict shifted test. Indeed on the compact real input box only finitely many coefficient pairs can hit. For each subset the maximum clearance margin over $`|t|\le1`$ is continuous semialgebraic by linear interval comparison. Points where it is positive but below $`\epsilon`$ have vanishing area as $`\epsilon\downarrow0`$ and for fixed $`\epsilon`$ their boundaries have area zero. All other positive margins give missed intervals of length $`\gg_\epsilon n^{-2}`$ and bounded overlap by reduced-fraction spacing.

Step 8 [first departure]. Suppose additionally Case 1 and the limiting positional density on odd labels $`A(x)`$ is unchanged by conditioning on avoidance of any finite set of odd primes, on $`2<x<9/4`$. Here density is relative to the conditioned labels. Then $`A=1`$ initially to the right of 2 by THM_TWO_SIDED_NEAR_UNIT_SAT. Indeed conditioning away primes through $`P`$ makes the average reciprocal-prime loss $`\le1/P`$ in the limit. If $`A`$ first departs from one at $`2+d<9/4`$ in essential support, Step 7 applies there. Every fixed right neighborhood has a positive fraction of free odd denominators after the same conditioning. Take $`P`$ sufficiently large relative to the conditional missing fraction, discard high reciprocal loss by Markov and use the bound on $`\sum J_q`$, then diagonalize. We have $`M_q(D)=o(n)`$ and hence

```math
\liminf T(D)/n\ge d/18
```

on this diagonal. In particular $`d>1-C/3`$. Thus a first departure requires a positive density of missing inputs with their doubles missing and their triples present. No condition at even labels is imposed.

Step 9 [sharp local obstruction, checks]. The cutoff $`D<n/4`$ in Step 4 is sharp for this comparison. With $`n=8,D=3`$, $`q=19`$, $`h=5`$, the signed representatives $`v=10`$ and $`w=-23`$ already cover $`[-1,1]`$ in the shift parameter, with the latter equal to $`3h-2q`$. For odd $`D`$ growing with $`n=4D-1`$, take $`h=2D`$ coprime to $`q=9D-2`$. The representatives $`2h`$ and $`3h-2q`$ have magnitude at most $`3n`$ and their two shift intervals touch at $`t=1/4`$. The contact_cases oracle checks 6,996 primary, 96,008 escape and 4,477 terminal configurations in 429,032 comparisons. contact_telescope checks 356 sets, 2,000 prefixes with 540 equalities, and 2,195 negative terms.
