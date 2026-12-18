# Weighted comparison on a restricted graph

[Main results and proof index](README.md)

We use the [weighted hypotheses](../three-omissions/README.md#1-weighted-triples) and assume a family of weight $`N^{2-o(1)}`$ with limits

```math
\mu=[D],\qquad \alpha=[h],\qquad t=1-\alpha,
```

where brackets denote limiting logarithms to base $`N`$. As in [four omissions](../four-omissions/README.md), take subsequences and simultaneous dyadic bands when needed. Write

```math
f_7=\frac{2481544970831731}{879752233213599},\qquad
f_6=\frac{1843278661}{619634649},\qquad F=f_6+f_7.
```

Suppose we have

```math
\begin{aligned}
  2.7007<\mu<2.702763,\qquad &0\le t<T<0.0002251,\\
  4\mu&>5+F+82.66T-(F+8.26)t,\\
  5\mu&>5+2.708+F+54.52T-(F+8.26)t.
\end{aligned}\tag{1}
```

We will show that such a family is impossible.

## 1. One graph and both orientations

Use the [weighted reduction](../height-frontier/frontier.md#1-varying-the-number-of-rows) in both orientations. Label $`x`$ as a largest speed, and write

```math
G=\gcd(x,y,z),\quad X=x/G,\quad Y=y/G,\quad Z=z/G,\qquad AX+BY=CZ.
```

Thus $`[X]=\mu`$. The [scaled weights](../branches/main.md#1-weighted-reduction) $`g\le1`$ have total at least $`N^{2+\alpha-o(1)}`$. Discard entries below $`N^{-T}`$, which cost at most $`N^{3-T}`$. Fix $`x,G`$ with at least $`N^{2-T}`$ remaining entries, possible since $`G\mid x`$ allows only subpower many choices.

Use their unweighted graph on at most $`N`$ rows and $`N`$ columns, with slopes $`R=B/C`$. Fix the subpower values $`(Y,X),(Z,X),(B,X),(C,X)`$ on this graph at a further subpower cost if needed for [the unit reduction](../conditional-lifts/applications.md#1-dense-weighted-triples). The graph size can still be taken at least $`N^{2-T}`$ by the strict inequality in (1). We can exchange $`y,z`$ and invert the slopes, changing the sign of $`A`$.

At every fixed column a value of the signed product $`BC/(B,C)`$ occurs on at most $`N^{T+o(1)}`$ rows. Indeed its original scaled weight is subpower by the opposite divisor bound, as $`|B|`$ is a divisor and $`[B]=\alpha`$. The same holds after transposition.

We record the losses in [the prime estimates](../height-cap/main.md#1-reduction-to-a-large-family). Write $`|B|=p_b s_b`$, $`|C|=p_c s_c`$ with distinct primes of exponent above $`1/2`$ and cofactor exponents $`\gamma_b,\gamma_c<1/4`$. Use the corresponding notation for $`A`$. The only orientation-sensitive estimate there counts simultaneous repeats of $`p_b,p_c`$ at a fixed row. Without requiring $`\gamma_c`$ minimal their original scaled weight is at most $`N^{T+o(1)}`$. Indeed for $`\gamma_c=0`$ the opposite divisor bound suffices. Otherwise [cofactor prediction and comparison](../prime-cells/iteration.md) give subpower choices of $`s_a,s_b`$ and $`|\gamma_a-\gamma_c|\le1-\alpha`$. Thus $`B`$ has subpower choices, and $`A/s_a`$ is prescribed modulo $`p_c`$ for each fixed choice, since $`p_c\nmid X s_a`$. There are at most $`N^{T+o(1)}`$ possibilities. Each gives only subpower many choices of $`Z`$ by divisibility. Consequently simultaneous repeats in our graph number at most $`N^{2T+o(1)}`$ at a row. All the required [small gcd](../high-primes/main.md#2-restrictions-and-two-counting-rules) and prime load bounds hold simultaneously.

## 2. A comparison with a growing list

Work on any subgraph with at most $`N^{1-u+o(1)}`$ rows, $`N^{1-v+o(1)}`$ columns, and uniform column degrees $`N^{1-u-r+o(1)}`$. Here and below this means the column count has the stated exponent. Take $`u,v,r\ge0`$ with $`u+v+r<0.01`$. If given only a lower bound on the edge count, one can first retain a dyadic band of column degrees and pass to the exponents of the surviving graph.

An incidence on $`m`$ positions consists of ordered rows and a common column. Its weight is now one. Suppose on $`N^{1-v+m(1-u-r)-o(1)}`$ incidences one missing row can be recovered projectively as follows.

* A product of distinct auxiliary primes has exponent $`U`$. The anchor $`X`$ and all slope numerators and denominators used are units at these primes.
* Given the other $`m-1`$ ordered rows, a record at each common column has at most $`N^{S+o(1)}`$ possibilities and is independent of the missing label. Given this record and all $`m`$ labels, the missing slope divided by the slope of a reference row is restricted modulo the product to a list of at most $`N^{\eta+o(1)}`$ values, with $`0\le\eta<0.01`$.

Then

```math
U>4\alpha-1+u+2r+\eta+T-\mu
  \quad\Longrightarrow\quad
1\le v+mr+S+\eta+2T. \tag{2}
```

Indeed [group by the nonmissing rows and the record](../height-frontier/frontier.md#2-proof-of-1). Within a group let $`A_0`$ count the common columns of the base rows giving this record, and let $`D_0`$ count extensions to the full retained incidences. The group count is at most $`N^{(m-1)(1-u)+S+o(1)}`$, and the sum of $`A_0`$ is at most $`N^{1-v+(m-1)(1-u-r)+o(1)}`$. Thus some group satisfies both

```math
D_0\ge N^{2-v-u-mr-S-o(1)},\qquad D_0\ge A_0 N^{1-u-r-o(1)}.
```

On failure of the conclusion in (2), Cauchy over rows and recovered residues gives at least $`D_0^2 N^{-1+u-\eta-o(1)}`$ ordered column pairs with a missing row in common and the same normalized residue. Deleting the simultaneous repeats just bounded costs at most $`D_0 N^{2T+o(1)}`$, negligible by the first lower bound.

For each remaining column pair the ratio of the two slopes on the missing row is now prescribed modulo the auxiliary product. The [spacing and load estimate](../height-frontier/frontier.md#2-proof-of-1), counting rows by a single edge weight in each case, gives at most

```math
N^{T+\max(4\alpha-\mu-U,\gamma_b,\alpha-R_c+\gamma_c)+o(1)}
```

such rows. Here $`R_c\ge\mu-2`$ is the [coefficient load exponent](../prime-cells/cells.md). Each exponent including $`T`$ is strictly below $`1-u-2r-\eta`$ by the hypotheses. Multiplication by $`A_0^2`$ contradicts the second lower bound and proves (2).

## 3. Determinants on the restricted graph

Put

```math
a=1-u-r-T,\qquad
d_7=f_7\alpha+0.11(\alpha-a),\qquad d_6=f_6\alpha+0.15(\alpha-a). \tag{3}
```

We recall the [two final steps of recovery on twelve labels](../four-branches/recovery.md#2-the-schedule). Once the earlier projective class is available on ten positions at a cumulative exponent just above $`d_7-\mu`$, one can continue with three recorded residues up to cumulative exponent just above $`d_6-\mu`$ and two more up to $`U`$ in (2), using a new prime at each step. This leaves a bounded list for a missing normalized slope among the ten. Take $`U`$ sufficiently close to the indicated lower endpoint. The missing position and reference are selected by the supports. Any positions recovered at earlier steps outside these ten can be forgotten, except for their use as labels in the earlier lists.

Here are the changes needed to justify this assertion. On any fixed number of independent neighboring rows at one column the weights of the product labels may be scaled uniformly by $`N^{-T}`$, giving total $`N^{a+o(1)}`$ and atoms at most $`N^{o(1)}`$. Thus the [packing exclusions](../branches/packing.md) apply with exponent $`a`$, and so do the [radial exclusions](../nine-rows/tangent.md#1-a-restriction-on-the-row-labels). The original coefficient exponent in the real determinant bound remains $`\alpha`$.

In [the local estimates](../four-branches/local.md) use cutoff just below $`a/3`$ instead of just below $`\alpha/3`$. The transformed gradient, support and compatibility arguments are unchanged. For $`k=7,8`$, write $`W_k=(k-1/b_k)/2`$ with $`b_k`$ the central density of a sum of $`k`$ independent uniforms on $`[0,1]`$. With the [same section bounds](../four-branches/local.md#4-order-bounds) $`M_k`$, the new threshold for $`x_*=\mu+[P]`$, with $`P`$ the earlier modulus, is at most

```math
\frac{k\alpha-(2\alpha+a/3)M_k}{W_k-M_k}
  =f_{k-1}\alpha+\frac{M_k}{3(W_k-M_k)}(\alpha-a)\le d_{k-1}.
```

Here $`a\le\alpha`$ by $`T>t`$. In the [preliminary rank calculation](../three-omissions/branches.md#1-a-preliminary-rank-calculation) one can still choose $`x_*-2\alpha<\delta_0<a`$, since the values of $`x_*`$ used there are just above $`d_7,d_6`$ respectively and $`a>0.989`$. The threshold comparisons with $`\rho_7,\rho_6`$ remain strict. Hence all support choices, including short supports and the three-pivot case with exterior labels, give the asserted continuation.

Throughout, take the cumulative exponents with successive small increasing margins, then let the margins tend to zero. Use the [usual incidence preparations](../four-branches/recovery.md). On a sufficiently large fixed tuple of independent neighbors at a common column impose the packing and radial exclusions on each required subtuple. Choose primes in sequence, including all bounded lists with actual earlier classes, and impose the required unit tests by averaging. The additional polynomial tests of growing degree below will have their own prime estimate. Use Ramsey on the bounded colors, then fix all retained positions and patterns at bounded cost. In forgetting positions down to $`m`$ divide the incidence count by at most the column degree per forgotten slot, keeping the full count required in Section 2. No corresponding loss is needed in the exponent for the initial tuple length.
