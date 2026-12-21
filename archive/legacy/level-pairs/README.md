# Mixed third moments for arbitrary selections from progressions

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

At a random time, how often do three speeds return close to the origin together? We give two product formulas involving a sparse list and arbitrary subsets of bounded-rank progressions. The selected indices can carry completely arbitrary bits. We need no lower bound of order $`N`$ on the scaled lengths of relations between the generators of the progressions.

The first formula counts two sparse winners and one selected return. The second counts a sparse winner and two selected returns, which may come from the same progression. It preserves the possible dependence between the last two returns.

## 1. Statements

Let $`N\to\infty`$. For a list $`W`$ of at most $`N`$ distinct positive integer speeds of polynomial size assume

```math
E_+(W)=\#\{(a,b,c,d)\in W^4:a+b=c+d\}=o(N^3).
```

Use $`H(v,w)=\max(v,w)/\gcd(v,w)`$. For a set $`V`$ write the pair condition as

```math
\#\{(v,w)\in V^2:H(v,w)<N^{\mu-\eta_N}\}=o(N^2) \tag{H}
```

with $`\eta_N\to0`$ and some fixed $`\mu>b_*=2.709974204\ldots`$, the [fourth-stage exponent](../fourth-stage/README.md#1-weighted-triples). One may use $`\mu=2.71`$.

Take time $`t`$ uniform modulo one. The hits at speed $`v`$ have scaled error $`N(vt-n)`$ in a prescribed interval $`I_v\subset[-K,K]`$ for a fixed $`K`$. The interval can depend arbitrarily on $`v,N`$ and may be empty. At each rational center $`n/v`$ the least speed giving that center wins. Elect in $`W`$ or in a prescribed containing list, keeping the same masks at all uses. If $`\omega_v`$ is the fraction of numerators modulo $`v`$ won by $`v`$, write $`X_I`$ for the number of sparse winning hits and

```math
m_I=\lim\frac1N\sum_{v\in W}\omega_v|I_v|.
```

Write $`Y_{I,J}`$ for the ordered pairs of distinct winning hits counted using the two interval families in order.

Use the [lattice presentations of the pair theorem](../joint-moments/README.md#1-statement). In one presentation the speeds are

```math
v_{j,k}=aBj+h^T k,\qquad
(j,k)\in\mathbb Z^d\times\mathbb Z^r.
```

Here $`d\ge1,r\ge0`$ are fixed, $`\det B=1/N`$, the columns shrink, and $`aB,h`$ are integral. In every fixed bounded window of $`(Bj,k)`$ the nonzero indices must eventually give nonzero speeds of polynomially bounded absolute value. We select arbitrary subsets of the positive speeds in bounded windows at fixed layers $`k`$. A raw count uses every numerator without election.

The expectations below are in **any joint weak limit** on which the single means converge. One may retain all the ordinary lattice data in taking this limit, using time modulo $`N!`$ as in the pair theorem. This does not change the law of the counts.

**Theorem 1.** Impose (H) on $`W`$. If $`T`$ is a raw count on one selection, with arbitrary bounded error intervals $`L_v`$ and limiting mean $`\tau=\lim N^{-1}\sum_{v\text{ selected}}|L_v|`$, then

```math
\mathbb E[Y_{I,J} T]=m_I m_J\tau. \tag{1}
```

The same holds by addition for a fixed finite sum of such counts, even with different presentations. There is no height test on pairs involving a selected label.

**Theorem 2.** Let $`S`$ be selected on finitely many layers of finitely many presentations, with pairwise noncomparable bases as in the pair theorem. Assume (H) on $`W\cup S`$. For any two raw counts $`C,D`$ on sublists of $`S`$ with arbitrary bounded intervals,

```math
\mathbb E[X_I C D]=m_I\mathbb E[C D]. \tag{2}
```

This holds also for counts with winners elected in $`S`$. In this setting (1) also allows $`T`$ to use this election. We may allow a fixed common denominator in the structural indices as in [the proof of Theorem 2](two.md#1-statement). For (1) alone such denominators are cleared in the same way by multiplying all speeds by a fixed integer.

These are identities for the limiting law. We do not assert convergence of uncapped finite third moments. The identities determine expectations involving up to two structural counts as displayed. They leave open what happens on conditioning on the absence of all the selected hits.

## 2. The centered counts and growing unions

Use the hypotheses of Theorem 2, with the following relaxation on $`S`$. For every $`\epsilon>0`$ we need only a sublist $`S_\epsilon`$ omitting at most $`\epsilon N`$ labels which has the indicated description on a further subsequence of every subsequence. All parameters and presentations may depend on this choice. Keep $`|S|=O(N)`$ and polynomial speeds. Take the common interval $`[-1,1]`$ at each speed and elect separately in $`W`$ and $`S`$. Write $`X,T`$ for the two winning counts with limiting means $`m,t_0`$. In the joint limiting law,

```math
\begin{aligned}
  \mathbb E X&=m,& \mathbb E T&=t_0,\\
  \mathbb E(X)_2&=m^2,& \mathbb E(T)_2&=t_0^2,& \mathbb E[XT]&=m t_0,\\
  \mathbb E[(X)_2 T]&=m^2 t_0,& \mathbb E[X(T)_2]&=m t_0^2.
\end{aligned} \tag{3}
```

Here $`(z)_2=z(z-1)`$.

For a finite description, the sparse identities are from [conditional second moments](../joint-moments/README.md#1-statement) with [the improved threshold](../fourth-stage/applications.md). For the structural count, distinct winning hits have different centers. Their count is uniformly integrable by domination by the finitely many raw pairs at different centers in [the pair calculation](two.md#3-independent-structural-pairs). The finite second factorial expectation tends to the square of the mean by the following version of [the high pair estimate](cuts.md#1-setup-and-a-nonnegative-sieve). In the proof of (2) there use the full divisor expansion of each mask without squaring, with total absolute coefficient sum $`N^{o(1)}`$. For a term with $`d\mid v,e\mid w`$ use speeds $`v/d,w/e`$ and error intervals divided by $`d,e`$ respectively. The time lengths stay unchanged, so the mesh error is

```math
O\left(\frac{\gcd(v/d,w/e)}{N\max(v,w)}\right)
  = O(1/(NH(v,w))).
```

The errors are summable over the high pairs even with the divisor loss. For the exceptional pairs use the elementary distinct-center upper bound $`4/N^2`$ per pair, and for all other pairs a coincidence would in any case cost $`O(1/(NH(v,w)))`$. The mixed first identity follows from [the one-point calculation and elections](two.md#7-structural-elections). The two mixed third identities follow from (1) and (2), using $`I=J`$ in (1) and $`C=D=T`$ in (2). For the election in (1) apply the same finite-ratio expansion as in [the proof for two structural positions](two.md#7-structural-elections). Its compact-exhaustion error is dominated by the full unmarked count times $`Y_{I,J}`$, integrable in the limiting law by the conditional pair theorem.

For the relaxation take $`\epsilon=2^{-j}`$ successively and extract diagonally. Within each $`S_\epsilon`$ elect afresh and denote the centered count by $`T_j`$. Adding labels can only enlarge the union at each center, so

```math
0\le T-T_j\le T(S\setminus S_\epsilon),\qquad
0\le \mathbb E(T-T_j)\le2^{1-j}
```

at finite $`N`$. The right side of the count bound is the centered count elected on the omitted labels. The ordinary second-moment bound for a winning count on $`O(N)`$ speeds follows from the distinct-center estimate. Thus the means converge and the inequalities hold also in a common joint limit, where $`T_j\to T`$ almost surely by summability. The lists themselves do not have to be nested.

For each nonnegative monomial in (3), or the indicated falling factorial, its value with $`T_j`$ is bounded by the corresponding value with $`T`$ and converges to it. The expectations with $`T_j`$ have the stated limit as $`j\to\infty`$ by the finite result. Fatou's lemma and the reverse inequality by domination give (3). All extractions can be made inside any subsequence specifying the original joint law.

## 3. Proof map

* [One selection](application.md) proves (1). It separates early classes detected by speed and gcd tests, removes the central levels and identifies the remaining density by widening the selected interval.
* [Fast speeds and unequal gcds](cuts.md) gives the required upper bounds with variable intervals. [Contraction along numerator levels](transfer.md) compares different levels by changing one prime divisor at a time, taking the winning conditions into account.
* [A rank-two representation](collapse.md) shows that frequent short relations force all generators into a common rational plane at the pair in question. [Separating the pairs](separation.md) turns this into a partition of the sparse labels, so the unmarked identity is usable on both classes of pairs.
* [The cutoff on levels](cutoff.md) makes the prime comparison work on compact exhaustion. It includes a short nondivergence proof for both real and congruence constraints. [The estimate for affine progressions](affine.md) gives the underlying congruence bound and a stronger uncapped escape result in horizontal dimension one.
* [Two selections](two.md) proves (2). It treats the part on independent lattice columns separately from the part on one rational line.

## 4. Exact checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_collapse.py
python3 -IB check_cutoff.py
python3 -IB check_prime.py
python3 -IB check_two.py
```

The [collapse check](check_collapse.py) enumerates rational lifts, modular reductions and lattice indices. The [cutoff check](check_cutoff.py) tests level characters, divisor intersections and 25,932 changes of prime, including 23,194 with unequal kernels. The [prime check](check_prime.py) verifies finite level counts and 1,219,968 mask comparisons. The [two-selection check](check_two.py) covers layer transformations, residues, overlap sums, elections and thinning. These computations supplement the mathematical arguments.
