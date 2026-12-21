# A discarded hit against a union of grids

[Statement and notation](README.md) · [Sparse cubic](cubic.md)

Use (4) of the statement on a polynomially bounded sparse list $`W=A\sqcup R`$, with

```math
\#\{(u,v)\in W^2:H(u,v)\le JN\}=o_J(N^2)
  \qquad(J>0\text{ fixed}).\tag{5}
```

Throughout this chapter the election is internal to $`W`$. A hit has $`|N(vt-n)|\le1`$ with center $`n/v`$. At each center elect the smallest speed. Let $`X,Z`$ count winning hits from $`R,A`$, respectively. Use limiting means

```math
x=\lim\mathbb E X,\quad a=\lim\mathbb E Z,\quad
w=\lim 2|R|/N=x+r,\quad u=\lim 2|A|/N=a+s.
```

Let $`Y`$ count discarded hits in $`R`$ with the winner at the same center also in $`R`$, and $`V_0`$ discarded hits in $`A`$ with winner in $`A`$. All these masks depend only on the numerator gcd, since all speeds admitted at a given center are determined by its reduced denominator.

## 1. Separating the two lists at shared centers

We may enlarge $`A`$ within $`W`$ and remove $`o(N)`$ labels before the election, preserving (4) and (5), so that

```math
\min_{v\in R,\ u'\in A}H(v,u')>D,
  \qquad D=N^{o(1)},\qquad \max_{v\in W}\tau(v)=D^{o(1)},\quad D\to\infty. \tag{6}
```

Indeed choose such a subpower $`D`$ by the divisor bound. For the initial list $`A_0=A`$, let $`A_j`$ be all speeds in $`W`$ within height $`D^j`$ of some member of $`A_0`$. Take $`J_N\to\infty`$ so slowly that $`D^{J_N}=N^{o(1)}`$. Some difference $`A_{j+1}\setminus A_j`$ with $`0\le j<J_N`$ has size $`o(N)`$. Delete it and take $`A=A_j`$, $`R=W\setminus A_{j+1}`$ with $`W`$ here the list before deletion. Height is submultiplicative along paths by multiplying reduced fractions. Also the images of a grid under multiplication by $`p/q`$ in lowest terms, restricted to integers, are on a grid of step $`gp/\gcd(g,q)`$ if the old step is $`g`$, with indices no larger than the old ones. There are only subpower many possible fractions. The second line of (4) is hereditary under shrinking $`R`$ and $`W`$.

After this change we prove

```math
\mathbb E Y=r+o(1),\qquad \mathbb E V_0=s+o(1),\qquad
\mathbb E[Y(Z-1)_+]\le r a^2/2+o(1). \tag{7}
```

All estimates hold also after arbitrary restrictions of the two lists, taking fresh elections and the corresponding means. Indeed (6) suffices for the first two claims. A label $`v`$ that loses its center to a smaller speed $`u'`$ of the other list has numerator divisible by $`v/\gcd(u',v)>D`$. The fraction of such numerators is at most $`\tau(v)/D=o(1)`$. This also shows that the means on either list change by $`o(1)`$ under separate election.

## 2. Good groups and a first moment

Partition $`A`$ into $`N^{o(1)}`$ assigned groups $`A_i\subset B_i[N^{1+o(1)}]`$, splitting further so $`\max_i |A_i|=o(N)`$. The steps are polynomially bounded, and may repeat. Say that $`i`$ is good for $`v\in R`$ when

```math
L_i(v)=\frac{\max(v,NB_i)}{\gcd(v,B_i)}>N^{2.6}.
```

For $`z=B_i n\in A_i`$ we have

```math
L_i(v)N^{-1-o(1)}\le H(v,z)\le L_i(v)N^{o(1)} \tag{8}
```

by $`\gcd(v,z)\le n\gcd(v,B_i)`$ and $`z=B_i n`$. In particular the number of pairs $`(v,z)`$ with bad group is $`o(N^2)`$ by (4), and on good pairs $`H(v,z)\ge N^{1.6-o(1)}`$.

Write $`Y_v`$ for the summand of $`Y`$, $`E_i`$ for the presence of a winner in $`A_i`$, and $`a_i`$ for the winning mean in that group. For two groups let $`E_{ij}`$ require both, necessarily at different centers. Relax the winning masks of all $`A`$ labels as in [the axis calculation](../axis-pairs/restoration.md#2-a-discarded-hit-against-the-presence-of-an-axis-hit), replacing $`\gcd(n,z)`$ by $`\gcd(n,z,M_0)`$ with the integer $`M_0=N^{o(1)}`$ there. Write $`E_i^+,E_{ij}^+`$ for the enlarged events, still requiring different centers for the second. The added hit mean in the whole list is $`o(1)`$. We have

```math
\begin{aligned}
  &\sum_i\sum_{v:\ i\ \mathrm{good}}\mathbb E[Y_v1_{E_i}]\ge ra-o(1), \\
  &\sum_{i<j}\Pr(E_{ij}^+)\le a^2/2+o(1).
\end{aligned}\tag{9}
```

Here and below all good-group restrictions on $`v`$ are deterministic. For the second line count relaxed ordered pairs at distinct centers, using (5) and [the marked pair formula](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers). Its total absolute error is $`o(1)`$ also for restrictions on pairs by [the inside-pair estimate](../step-separation/products.md#3-summing-the-inside-pairs). In particular the sum of the probabilities over **any** subfamily of unordered group pairs is at most the sum of $`a_i a_j`$ there plus $`o(1)`$, since the total added mean is $`o(1)`$.

Here is the factorization used in (9) and later. For one or two groups take $`B`$ the larger step and $`Q`$ the gcd of the steps, or $`B=Q=B_i`$ for one. Let $`E^+`$ be the corresponding relaxed event. For any sublist $`R'`$ of labels obeying either

```math
v>B N^{1.1}\qquad\text{or}\qquad Q/(Q,v)>N^{.2}
\tag{10}
```

one has, for some fixed $`c_1>0`$,

```math
\sum_{v\in R'}\mathbb E[Y_v1_{E^+}]
  =\Pr(E^+)\sum_{v\in R'}\mathbb E Y_v+O(N^{-c_1}). \tag{11}
```

Split according to (10). Apply the proof of (8) in [the axis calculation](../axis-pairs/restoration.md#2-a-discarded-hit-against-the-presence-of-an-axis-hit) with $`\lambda=.1`$. For clarity, the speed case uses only the $`O(B N^{2+o(1)})`$ boundary points of the event and the fact that every contributing interval of $`Y`$ has radius at most $`1/(B N^{2.1})`$. For the projection case the event is invariant under translation by $`1/(Q/\gcd(Q,M_0))`$, since the center numerators shift by multiples of the relaxed gcd moduli. The relative denominator remains greater than $`N^{.2-o(1)}`$. In both arguments numerator gcds above $`N^{.001}`$ in $`Y`$ cost $`N^{-.001+o(1)}`$ in mean, leaving at most $`N^{.001}`$ hits per center as required in that proof. These power errors allow summation over all group pairs.

If $`i`$ is good with $`B_i=B`$ and the first alternative in (10) fails, then $`B/\gcd(B,v)>N^{1.5}`$. Thus (11) applies to single good groups. We can undo their relaxations at cost $`o(1)`$ summed over $`i`$. For distinct centers pair $`Y`$ against all added hits by the marked pair formula. At identical centers for a good pair write $`v/z=p/q`$ in lowest terms. If $`p>N^{.5}`$ its divisibility into the numerator of $`v`$ has probability at most $`N^{-.5+o(1)}`$ conditional on a raw hit, taking the union over divisors of $`v`$. Otherwise $`q\ge N^{1.6-o(1)}`$ and the scaled error at $`v`$ must be at most $`p/q`$. Both savings survive the subpower group count.

Finally $`\sum_i\Pr(E_i)=a+o(1)`$, since excess counts in one group have expectation $`O((|A_i|/N)^2)`$ by the distinct-center pair bound. Omitting the bad incidences from the product sum costs $`o(1)`$ by (8) and $`\Pr(E_i)\le 2|A_i|/N`$. This proves (9).

## 3. Two groups against the discarded hit

We claim

```math
\sum_{i<j}\ \sum_{v:\ i,j\ \mathrm{good}}\mathbb E[Y_v1_{E_{ij}}]
  \le r a^2/2+o(1). \tag{12}
```

Write $`B\ge C`$ for the two steps. When $`B/\gcd(B,C)\le N^{1.2}`$, use (11) with $`E_{ij}^+`$. Indeed if $`v\le BN^{1.1}`$, then $`B/\gcd(B,v)>N^{1.5}`$ as before, hence $`Q/\gcd(Q,v)>N^{.3}`$ for $`Q=\gcd(B,C)`$. The contribution is at most $`r\sum a_i a_j+o(1)`$ over these pairs by the restricted second line of (9).

It remains to bound the sum over $`B/\gcd(B,C)>N^{1.2}`$. At each time choose the first winning hit, if any, in each group in an arbitrary fixed ordering. For each pair of groups under consideration take these two hits and each eligible discarded hit in $`Y`$. The three centers are distinct because the latter center is won by $`R`$. Use the actual marks in this argument.

Reduce first to subpower pointwise loads at every fixed pair of labels. Choose $`T=N^{o(1)}`$ tending to infinity so rapidly that the number of groups and all divisor counts are $`T^{o(1)}`$. Trim $`Y`$ to numerator gcds at most $`T`$, at mean cost $`T^{-1+o(1)}`$. The remaining $`Y'`$ has at most $`T`$ labels at each center, and $`\mathbb E (Y')^2\ll 1+T`$ by the distinct-center bound. Omit the contributions where $`Y'>T^2`$, also at mean cost $`O(1/T)`$. Both costs are negligible even multiplied by the number of group pairs. The load at a pair of winning labels is now at most $`T^2`$, and the load at a pair involving the discarded label is at most the number of groups.

Orient each such triple as $`(x,v,z)`$ with $`x=Cn`$, $`z=B m`$ and the discarded hit at $`v`$. Omit $`\gcd(B,n)>N^{.02}`$ at negligible cost. For each group pair there are at most $`N^{.98+o(1)}`$ such indices by the divisor bound on $`B`$, and the pair load and distinct-center probability suffice. Then

```math
\frac B{\gcd(B,x,v)}\ge\frac B{\gcd(B,x)}
  \ge N^{1.18},\quad H(x,z)\ge N^{1.18}.
```

The other pair heights exceed $`N^{1.5}`$ by (8). Apply [the marked estimate with one large divisor](../one-high-step/README.md#3-marked-intervals), case 2, with $`B`$ the specified divisor of the third label and $`x`$ on the indicated grids. The extension to the subpower loads here follows directly from [its proof](../one-high-step/marked.md). Sections 1–2 there allow such loads, and the last paragraph removes the exceptional case by counting pairs $`(x,v)`$ with a fixed power saving, which also absorbs these loads. There is just one application over the entire family of triples. The first-hit choices and the truncation only decrease the scores, and the discarded mask is allowed because that estimate needs no monotonicity. This gives at most $`\mathbb E Y\sum a_i a_j+o(1)`$ on this complementary family. Together the bounds give (12).

## 4. Subtracting the excess

For each $`v`$ use the first two terms of inclusion-exclusion on the good groups alone to lower bound $`1_{\{Z\ge1\}}`$. Equations (9) and (12) give

```math
\mathbb E[Y1_{\{Z\ge1\}}]\ge r(a-a^2/2)-o(1).
```

The counts $`Y,Z`$ use distinct centers. Thus $`\mathbb E[YZ]=ra+o(1)`$ by (5) and the marked pair formula. Subtracting proves (7).
