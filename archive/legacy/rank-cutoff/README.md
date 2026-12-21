# Eighteen progression shapes of rank at most 127

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We give an explicit rank bound for the progression alternative in the [structural mass theorem](../coupled-mass/README.md). The argument uses a distinction between two sources of third moments. Hits from three different bases behave independently up to degree three. In one base there can be extra triples on a plane, but their intensity decays exponentially with the dimension. The same counting certificate can therefore be used repeatedly, each time forcing another substantial family of progressions of low rank.

## 1. The result

For a set $`V`$ of distinct positive integer speeds let

```math
\begin{aligned}
  p_N(V)&=\Pr_\theta(\|v\theta\|>1/N\text{ for every }v\in V),\\
  H(v,w)&=\max(v,w)/\gcd(v,w).
\end{aligned}
```

Time is uniform modulo one and the norm is distance to an integer. A shape is a symmetric proper generalized arithmetic progression

```math
P=\left\{\sum_{j=1}^d a_j n_j:n_j\in\mathbb Z,\ |n_j|\le L_j\right\},
```

with integral data and distinct sums for all the indicated index vectors. The rank is $`d`$, the volume $`\prod_j(2L_j+1)`$. All translates of $`P`$ use the same generators and side lengths.

**Theorem.** Fix $`\mu>b=2.702762943\ldots`$ from [the four-omission bound](../four-omissions/README.md#1-weighted-triples) and a positive integer $`L`$. There are constants $`0<\delta<1/100`$, $`C<\infty`$, $`N_0`$ such that if $`N\ge N_0`$, $`|V|\le N`$ and $`p_N(V)<\delta`$, at least one of the following holds.

1. There are at least $`\delta N^2`$ ordered pairs from $`V`$ of height at most $`N^{\mu-\delta}`$. For some positive integer $`g`$,

```math
|V\cap g[1,N^{\mu-\delta}]|
  \ge N\exp(-C\log N/\log\log N),
```

where $`g[1,X]`$ denotes the multiples $`gj`$ for positive integers $`j\le X`$.
2. More than $`(5/18+\delta)N`$ speeds belong to a union of at most $`C`$ translates of at most **18 shapes**, each of rank at most **127**, volume at most $`CN`$ and with every $`L_j\ge L`$. Each translate contains at least $`\delta N`$ speeds, and the translates of a single shape already capture more than $`(1/37+\delta)N`$ speeds.

For example take $`\mu=2.7028`$. There is no height assumption on $`V`$. The constants controlling the number of translates and the volumes are ineffective. The conclusion concerns almost coverage at radius $`1/N`$ and leaves the Lonely Runner problem open.

## 2. Reduction and progression classes

If the theorem fails take counterexamples with $`\delta=1/j`$, $`C=j`$ for arbitrarily large integers $`j`$, and $`N`$ increasing to infinity. As in [the arbitrary height reduction](../structured-mass/README.md#3-arbitrary-heights-and-arbitrary-deletions), use [fixed height](../fixed-height/README.md) to pass to an almost covering sublist and divide by its gcd. Write $`V`$ again for the new list. This gives

```math
\begin{gathered}
V\subset[1,N^A],\qquad p_N(V)\to0,\qquad
\#\{(v,w)\in V^2:H(v,w)\le N^{\mu-1/j}\}=o(N^2)
\end{gathered} \tag{1}
```

for an absolute $`A`$. Indeed, if the pair bound fails we can take a subsequence with a label having $`\gg N`$ partners. Grouping those by gcd with the chosen label uses at most $`\exp(O_A(\log N/\log\log N))`$ groups. The largest group gives the grid. Restoring the original gcd then gives outcome 1, a contradiction. In particular (1) precludes a positive proportion in any grid of length $`O(N)`$.

As in [the prefix argument](../coupled-mass/shift.md#1-choosing-a-prefix), among subsequences and almost covering prefixes in increasing speed order, minimize the limiting size divided by $`N`$, using diagonal selection. Keep $`N`$ unchanged. All conditions in (1) persist. From now on use this prefix as $`V`$.

Apply the [decomposition by progressions](../progressions/README.md#1-separating-the-speeds) to $`V`$, keeping the successive fixed parts. It gives a splitting into $`W`$ with additive energy $`o(N^3)`$ and $`S`$ given by a growing union of disjoint parts of positive limiting proportions. Each fixed part lies in a generalized progression of fixed rank and volume $`O(N)`$, and finite initial segments omit arbitrarily small limiting proportions of $`S`$. More explicitly, take subsequences with converging maximal proportions for each integral bound on the number, ranks and volume factors of the progressions. Keep the successive maximizing unions up to that bound, assigning each label only on its first appearance. Their limiting proportions increase to the supremum over the bounds. Let the bound grow sufficiently slowly to attain this limit, discarding fixed parts of zero limiting proportion at total cost $`o(N)`$. A further positive proportion of the remainder in a bounded progression on any subsequence would raise the supremum by adjoining this progression to a sufficiently large fixed union. The energy criterion therefore applies.

Use [basis reduction](../progressions/bases.md#1-presentations) on each fixed part. On further subsequences form the countably many equivalence classes for comparability of the horizontal bases. Take diagonal subsequences for all fixed parts, pairs of bases and finite mergers. Group $`S`$ accordingly into lists $`S_i`$, with

```math
\sigma_i=\lim |S_i|/N,\qquad
\sum_i\sigma_i=\lim |S|/N.
```

The last equality follows by approximation by fixed parts. Write $`d_i\ge1`$ for the common horizontal dimension in class $`i`$. Each fixed finite collection in this class can be put into **one** presentation without changing that dimension or comparability class. Thus within a finite collection we have, omitting $`i`$ from the notation,

```math
v=aBj+h^T k,\quad
j\in\mathbb Z^d,\quad k\in\mathbb Z^r,\qquad \det B=1/N.
```

Here $`(Bj,k)`$ is bounded, the basis columns shrink, $`aB,h`$ are integral and no nonzero relation persists in any fixed bounded enlargement. Omit layers of zero limiting proportion in a fixed merger, passing to subsequences. In particular the zero layer at $`d=1`$ is absent by (1). All bounded windows have polynomial speeds by the [slab argument](../structured-mass/README.md#2-the-mass-bound), using the subgroup generated by the surviving layers.

## 3. Forcing successive shapes

In each list $`W,S_1,S_2,\ldots`$ separately, at each rational center $`n/v`$ keep the interval belonging to the least speed there. Let $`m_0,t_1,t_2,\ldots`$ be the respective limits of the mean counts at a uniform time. Use further extractions as necessary. We have $`0\le t_i\le2\sigma_i`$. Put

```math
w_0=\lim 2|W|/N,\qquad
M=m_0+\sum_i t_i.
```

The [sparse strictness theorem](../dilation-mean/README.md#1-the-theorem) and the [global winning mass bound](../scale-mass/README.md) imply

```math
1<m_0\le w_0\le2-2\sum_i\sigma_i,\qquad 3/2\le M\le2.
```

Indeed global winners win in their own list and the omitted mean in any tail is bounded by twice the omitted proportion. Throughout we use [the improved pair threshold](../four-omissions/README.md#1-weighted-triples) for sparse moment results.

Select any finite set of classes with $`d_i\le127`$. Let $`t`$ be the sum of their $`t_i`$, and $`z`$ the largest remaining $`t_i`$ among classes with $`d_i\le127`$, or zero if none remain. A positive supremum is attained by summability. We will prove that whenever $`t\le5/9`$,

```math
z>\frac{G(t)}{k(1-t)}. \tag{2}
```

Use any applicable row in the following table. The four entries in the middle give the cubic Bernstein coefficients of $`10^4G`$ on that row's $`t`$ interval, in order. Thus with $`v`$ varying affinely from 0 to 1 on the interval, use the basis $`\binom{3}{j} v^j(1-v)^{3-j}`$, $`j=0,1,2,3`$.

```math
\begin{array}{c|c|c}
  t &10^4 G\text{ coefficients}& k\\ \hline
  [0,4/25]&4898,\ 4230,\ 3426,\ 2530&9\\
  [4/25,19/40]&3436,\ 3342,\ 2830,\ 1129&8\\
  [19/40,5/9]&1245,\ 892,\ 484,\ 12&8
\end{array}
```

Starting with no classes, add a largest remaining class of rank at most 127 at each step while $`t\le5/9`$. The first one contributes more than $`2/37`$. The [iteration check](certificates.md#3-counting-the-steps) shows that at most $`18`$ steps suffice to exceed $`5/9`$.

Since $`2\sigma_i\ge t_i`$, keep enough fixed parts of the chosen classes to retain strictly more than $`5/18`$ of $`N`$ in total and more than $`1/37`$ of $`N`$ from the first class. Merge the finite parts of each class. For a reduced shrinking basis with columns $`b_j`$ we have $`\prod |b_j|\asymp 1/N`$ and any bounded horizontal index has integer coefficients $`O(1/|b_j|)`$ by Cramer's rule. This is [the box construction](../level-pairs/collapse.md#1-statement). Thus a single symmetric box with $`L_j\asymp1/|b_j|`$ contains the indices in all these layers. With generators $`a b_j`$ it gives a proper shape by absence of bounded relations. Use translates by the individual offsets and retain only layers of positive limiting proportion. Restoring the original common factor preserves the dimensions, lengths, properness and captured speeds. Since all lengths tend to infinity and all constants are fixed along the subsequence, this gives outcome 2, a contradiction.

## 4. Proof map and checks

* [Group counts and triples](counts.md) computes mixed moments for the chosen classes and their complement. A capped cubic on the complement has a controlled loss when the remaining low-rank classes are small.
* [Certificates and iteration](certificates.md) proves (2) and gives the bound on the number of shapes. It also records a consequence about exceptional triples before any class is selected.

Run the [original certificates](../coupled-mass/check_coupled.py) and [the new check](check_rank.py) from this directory with assertions enabled, using Python 3.10 or later.

```sh
python3 -IB ../coupled-mass/check_coupled.py
python3 -IB check_rank.py
```
