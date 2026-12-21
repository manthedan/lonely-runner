# Progressions after deleting almost a quarter of the speeds

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Consider the Lonely Runner problem at radius $`1/N`$ with at most $`N`$ positive integer speeds. Suppose that the intervals around rational returns almost cover the time circle. Unless many pairs have low reduced height, a bounded collection of generalized arithmetic progressions of bounded rank and volume $`O(N)`$ must account for more than $`19N/80`$ speeds. Even after deleting **any** $`19N/80`$ speeds, many long arithmetic progressions remain.

## 1. The result

For a set $`V`$ of distinct positive integers define

```math
\begin{aligned}
  p_N(V)&=\Pr_t(\|vt\|>1/N\text{ for all }v\in V),\\
  H(v,w)&=\max(v,w)/\gcd(v,w),\\
  E(V)&=\#\{(v,w,x,y)\in V^4:v+w=x+y\}.
\end{aligned}
```

Time is uniform modulo one and $`\|\cdot\|`$ denotes distance to the nearest integer. Let $`b_*=2.709974204\ldots`$ be the [fourth-stage exponent](../fourth-stage/README.md#1-weighted-triples).

**Theorem.** Fix $`\mu>b_*`$ and an integer $`k\ge3`$. There are constants $`0<\delta<1/100`$, $`C<\infty`$ and $`N_0`$ with the following property. If $`N\ge N_0`$, $`|V|\le N`$ and $`p_N(V)<\delta`$, at least one of the following holds.

1. There are at least $`\delta N^2`$ ordered pairs from $`V`$ of height at most $`N^{\mu-\delta}`$, and some positive integer $`g`$ satisfies

```math
|V\cap g[1,N^{\mu-\delta}]|
  \ge N\exp(-C\log N/\log\log N).
```

Here $`g[1,L]`$ denotes the positive multiples of $`g`$ up to $`gL`$.
2. Every $`W\subseteq V`$ with $`|V\setminus W|\le(19/80+\delta)N`$ satisfies

```math
E(W)\ge\delta N^3.
```

Each such $`W`$ contains at least $`\delta N^2`$ increasing $`k`$-term arithmetic progressions, with every pair of entries on each progression of height greater than $`N^{\mu-\delta}`$.

One may take $`\mu=2.71`$. There is also an absolute $`b'<b_*`$ for which the same theorem holds with $`\mu>b'`$ by [the improved inputs](../dense-endpoint/README.md#3-consequences-and-proof-map). We continue with the displayed $`b_*`$ for clarity.

In outcome 2 a bounded union as in the introduction follows by repeated use of [the energy criterion](../progressions/README.md#1-separating-the-speeds). As long as at most $`19N/80`$ labels have been taken, the remainder has a further positive fraction in one bounded-rank progression of volume $`O(N)`$. The size of this fraction is uniform since the energy bound is fixed. Here a generalized arithmetic progression is a translate of the image of an integral box under an integer linear map, with rank the number of sides and volume the number of index vectors.

The constants are ineffective. A grid in the first outcome can still be far longer than linear. Neither outcome settles the conjecture.

## 2. The mass bound

Work first at polynomial height. Take $`V=W\sqcup S\subset[1,N^A]`$ for fixed $`A`$, $`|V|\le N`$, $`p_N(V)\to0`$ and

```math
\#\{(v,w)\in V^2:H(v,w)<N^{\mu-\eta_N}\}=o(N^2)
  \quad\text{for some }\eta_N\to0. \tag{1}
```

Assume $`E(W)=o(N^3)`$. For every fixed $`\epsilon>0`$ suppose all but $`\epsilon N`$ labels of $`S`$ lie in a bounded number of bounded-rank generalized progressions of volume $`O(N)`$, with bounds allowed to depend on $`\epsilon`$. It suffices to have such descriptions on a further subsequence of every subsequence.

At each rational center keep the longest interval in $`W`$ and, separately, the longest in $`S`$. At a uniform time let $`X,T`$ be the two counts of these winning hits. Then

```math
\boxed{\liminf \mathbb E T>19/40.} \tag{2}
```

In particular $`\liminf |S|/N>19/80`$. This uses no restriction on the selections inside the progressions.

Combining with [the strict lower bound on the sparse mass](../dilation-mean/README.md#1-the-theorem) puts the structural proportion in the range

```math
19/80<\liminf |S|/N\le\limsup |S|/N<1/2.
```

Indeed (1) excludes a positive proportion in any grid of length $`O(N)`$, and the sparse winning mass is bounded above by $`2|W|/N`$.

Take an extraction with converging means and joint law. In the rest of the proof $`X,T`$ denote the limiting counts, $`m,t`$ their means and $`M=m+t`$. We also take $`w=\lim 2|W|/N`$. The [mixed moment theorem](../level-pairs/README.md#2-the-centered-counts-and-growing-unions) gives, with $`(x)_j=x(x-1)\cdots(x-j+1)`$,

```math
\begin{aligned}
  \mathbb E(X)_2&=m^2,&\quad \mathbb E[XT]&=mt,&\quad\mathbb E(T)_2&=t^2,\\
  \mathbb E[(X)_2 T]&=m^2t,& \mathbb E[X(T)_2]&=mt^2.
\end{aligned} \tag{3}
```

For its presentation hypothesis, partition the approximating part into disjoint pieces, one from each progression. Discard pieces of limiting density zero, beginning with half the desired tolerance. Use [the basis reduction and merging of comparable parts](../progressions/bases.md#1-presentations). After merging, pass to converging layer densities and discard any zero-density layers within the reserved tolerance. All bounded windows can be taken polynomial in height. Indeed for every surviving layer with positive density, the bound $`|aBj+h^Tk|\le N^A`$ on its labels forces $`\|a\|=O(N^A)`$ in physical coordinates, since a slab of vanishing width in a fixed ball contains $`o(N)`$ indices by the shrinking mesh. Hence $`h^Tk=O(N^A)`$ there too. Retain only the offset subgroup generated by the finitely many surviving layers, using a fixed integral basis.

Write $`Z=X+T`$. The full winning count in $`V`$ has this same limiting law. Indeed a coincidence between the two lists can be omitted at a cost tending to zero in probability by [the sparse coincidence estimate](../progressions/coincidence.md) on each approximating progression, followed by the union bound on the omitted labels. The set $`W`$ meets any bounded-rank progression of volume $`O(N)`$ in $`o(N)`$ labels by Cauchy–Schwarz on sums. All winning counts here have bounded second moments by the elementary distinct-center estimate. Thus the full winning mean tends to $`M`$. Almost coverage gives $`Z\ge1`$ almost surely. By [the scale-mass bound](../scale-mass/README.md), since (1) excludes positive density in $`g[1,CN]`$ for each fixed $`C`$, we have

```math
3/2\le M\le2,\qquad m\le w\le2-t. \tag{4}
```

The [sparse cubic bound](../conditional-gap/README.md#2-winners-holes-and-a-cubic-upper-bound) with [the improved threshold](../fourth-stage/applications.md) gives

```math
\mathbb E(X)_3\le w^3-6(m-1)(w-m)
  \le (2-t)^3-6(m-1)(2-M)=:U. \tag{5}
```

Use each fixed cap in the cited bound, pass to the law and then increase the cap by monotone convergence. Its proof uses only the sparse list and the pair bounds, independently of the conditional estimates for avoiding $`S`$. The second inequality follows from $`3w^2-6(m-1)>0`$ at $`w\ge m`$. In the range needed for contradiction, $`t\le19/40`$, (4) gives $`m>1`$.

By [the count inequalities](counts.md), (3)–(5) are impossible for $`0\le t\le19/40`$. Those inequalities use three further bounds on the total count law coming from two times in the original almost cover. These bounds hold here because the full count converges to $`Z`$, with uniformly integrable squares for the full count by that same convergence and (3). Indeed its second falling factorial moment converges to $`M^2`$ by the pair estimate under (1), and (3) gives exactly this value for $`Z`$. This proves (2).

## 3. Arbitrary heights and arbitrary deletions

If the theorem failed, choose counterexamples along increasing $`N`$ with $`\delta=1/j`$ and $`C=j`$, taking $`j\to\infty`$. In each list choose a deletion set $`D`$ of size at most $`(19/80+1/j)N`$ witnessing failure of outcome 2. By [fixed height](../fixed-height/README.md) take a sublist still almost covering and divide it by its gcd to obtain $`V'\subseteq[1,N^A]`$ with $`A`$ absolute. Transport the surviving part of $`D`$ to $`D'\subseteq V'`$.

Condition (1) holds in $`V'`$ with $`\eta_N=1/j`$. Otherwise on a further subsequence some label has $`\gg N`$ partners with pair height at most $`N^{\mu-1/j}`$. There are at most $`\exp(O_A(\log N/\log\log N))`$ possible gcds with this label. Grouping partners by gcd gives the grid in outcome 1, as in [the same height reduction for boxes](../planar-remainder/README.md#4-restoring-arbitrary-heights). Restoring the common factor gives both claims there, a contradiction.

The complementary list $`V'\setminus D'`$ has energy $`o(N^3)`$. Otherwise pass to a subsequence of energy $`\gg N^3`$. The [progression counting argument](../planar-remainder/README.md#3-counting-progressions) gives $`\gg_k N^2`$ increasing progressions. Discard those containing any pair of height **at most** $`N^{\mu-1/j}`$, of which there are $`o(N^2)`$ by the same gcd argument, since two positions determine the whole progression. Both counts persist after scaling and reinserting any other undeleted labels, contradicting the choice of $`D`$.

Finally apply [the decomposition by progressions](../progressions/README.md#1-separating-the-speeds) to $`D'`$ alone. It splits into $`S`$ with the approximation property of §2 and a list of energy $`o(N^3)`$, on further extraction. To recall the construction, maximize the limiting proportion captured by a bounded number of bounded-rank progressions of volume $`O(N)`$, taking the supremum over all fixed bounds. By successive subsequence selection one may take the limiting maximal proportions for each common integral bound, and a diagonal sequence of maximizing unions with bounds increasing sufficiently slowly. To ensure finite approximation, use nested unions by keeping the earlier choices as the bound increases. Any positive-density intersection of the remainder with one more bounded progression would contradict the supremum by adjoining it to a sufficiently good fixed prefix. This gives the energy assertion by the energy criterion. Merge that sparse remainder with $`V'\setminus D'`$. The result still has energy $`o(N^3)`$, for example by the triangle inequality in $`L^4`$ for the exponential sums. Now §2 applied to $`V'`$ forces $`\liminf |S|/N>19/80`$, impossible since $`S\subseteq D'`$. This proves the theorem.

## 4. Exact checks

Run the [rational check](check_mass.py) using Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_mass.py
```

It verifies the integer comparisons, the signs of the coefficients controlling their infinite tails, and the minima on all the parameter rectangles in [the count argument](counts.md). The reduction of the asymptotic problem to these comparisons is mathematical.
