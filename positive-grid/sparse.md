# Three different centers under a grid hypothesis

[Main results and proof index](README.md)

Throughout let $`2.70<b<2.702`$ be as in [the main theorem](README.md#1-statement), with a strict margin over the weighted threshold $`b'`$ there. Take any $`B>b+1`$. Say a list $`V`$ satisfies the grid hypothesis when

```math
\sup_{g\ge1}\#\{v\in V:g\mid v,\ v/g\le N^B\}=o(N). \tag{1}
```

## 1. A triple estimate

Let $`V_1,V_2,V_3`$ be lists of $`O(N)`$ distinct positive integers each, all at most $`N^C`$. Require at least one list to satisfy (1) and at least one to have additive energy $`o(N^3)`$. They can be the same list. At speed $`v`$ in role $`i`$ use centered hits

```math
|vt-n|\le r_i(v)/N,\qquad 0\le r_i(v)\le R
```

for fixed $`R>0`$. At each center keep only the smallest speed giving it in that list, determined before testing the radii. Further deletions are allowed.

Use uniform $`t`$ modulo one. A score $`0\le S(x,y,z;t)\le1`$ on triples of labels from the three roles must be supported on three kept hits with distinct centers. At any fixed $`t`$ and labels in two positions require the sum of scores over completions to be at most a fixed constant. Also require each score to be at most $`K_0/U(t)`$ for fixed $`K_0`$, where $`U`$ counts all distinct active centers on the three lists at the **full** radius $`R/N`$ before any deletions. Use zero score when $`U=0`$.

**Proposition.** We have

```math
\sum_{x,y,z}\mathbb E S(x,y,z;t)
\ \le\ \prod_{i=1}^3\left(\frac2N\sum_{v\in V_i}r_i(v)\right)+o(1).
\tag{2}
```

In particular this gives the [third-moment estimate](../joint-moments/triples.md#1-an-upper-bound-at-three-different-centers) for $`r_i=1/L`$ without imposing any lower bound on individual pair heights.

**Proof.** We invoke the [coefficient congruence reduction](volume.md#1-the-stronger-reduction). Use the measures on triples with masses

```math
\mu(x,y,z)=\mathbb E S(x,y,z;t),\qquad
\pi(x,y,z)=8r_1(x)r_2(y)r_3(z)/N^3.
```

Both have bounded total mass. In fact the completion cap gives each pair projection of $`\mu`$ mass $`O_R(N^{-2})`$ per pair, allowing dependence on the cap. For two speeds $`v,w`$ and two centered radii $`r/N,r'/N`$, the hit probability at **distinct** centers is at most $`4rr'/N^2`$. This follows by summing the even decreasing overlap on nonzero differences of grid points, as in [the distinct-center calculation](../polynomial-height/denominators.md). The bound holds also if the lists overlap.

The reduction deals with the high triples using [the variable-width estimate](widths.md). Within any rectangle it bounds the score on the [unreserved triples](volume.md#2-which-triples-need-to-be-counted) by the full product on that rectangle, plus a vanishing error. In restricting to sublists we may keep the original scores. Winners remain winners, the full count can only decrease and the energy bound is inherited.

It remains to treat the rectangles distinguished by divisibility. Use $`M_N=D_N`$ from [the simultaneous cut](../projected-hits/cuts.md) with $`P=\log N\exp(-\sqrt{\log\log N})/(\log\log N)^3`$. Then $`(\log\log N)\log M_N=o(\log N)`$. Fix $`G\le N^{2C}`$. After permuting roles take sublists $`A_1,A_2,A_3`$ with

```math
G/\gcd(G,M_N)\nmid x\quad(x\in A_1),\qquad
G\mid y,\ G\mid z\quad(y\in A_2,\ z\in A_3).
```

Elect afresh within each sublist, using the same rules and radii, without further deletions. Write $`X,Y,Z`$ for the resulting counts and $`P_{23}`$ for the count of pairs of hits from $`Y,Z`$ at distinct centers. Hits supporting the restricted score survive these elections.

The counts $`Y,Z`$ and the pair decision defining $`P_{23}`$ are measurable in $`Gt`$ modulo one. Indeed the shift by $`1/G`$ carries the centers of each of the two lists to centers of the same labels, preserving the election, the errors and all coincidences. The second moments of $`Y,Z`$ are bounded by the first moments and the distinct-center bound.

The sum $`S_*`$ of scores on this rectangle is bounded by $`XP_{23}`$ and by a fixed constant times $`X(Y+Z)`$, using the completion cap. The [projected product bound](../projected-hits/README.md#2-consequences-for-products) with the simultaneous cut gives the following estimate. In its truncation to $`Y+Z\le L`$ use the bounded test $`P_{23}1_{\{Y+Z\le L\}}`$. We get

```math
\mathbb E S_*\le (\mathbb E X)\mathbb E P_{23}+o(1)
  \le \pi(A_1\times A_2\times A_3)+o(1).
```

If needed split $`A_1`$ into boundedly many pieces of size at most $`N`$, keeping its full election masks to apply that result. The last inequality uses the raw single means in $`A_1`$ and the distinct-center bound on pairs from $`A_2,A_3`$.

This proves the private rectangle bound required by the reduction. The [proposition on coefficients](volume.md#1-the-stronger-reduction) now gives (2), since one role satisfies (1).

## 2. Applications to sparse lists

Suppose $`W`$ has $`O(N)`$ distinct polynomially bounded positive speeds, energy $`o(N^3)`$ and satisfies (1). Use a single internal election and permit further deletions. In particular one may keep the winners from an election on any larger list. Let $`A`$ count kept hits with centered radii $`r_v/N`$ bounded as before and put $`w=\frac2N\sum_{v\in W}r_v`$.

**Cubic bound.** In any limiting count law, still denoting the count by $`A`$, we have

```math
\mathbb E (A)_3\le (\lim w)^3 \tag{3}
```

along a subsequence where $`w`$ converges. Here $`(x)_i=x(x-1)\cdots(x-i+1)`$. To see this, take three copies of $`W`$ and count every ordered triple of distinct kept hits on the event $`U\le L`$ for a fixed integer $`L`$. The score satisfies all the assumptions of §1, with completion cap $`L`$ and $`K_0=L`$. Pass to a joint limiting law with the full-radius $`U`$, which is tight by its bounded mean. The truncated function is bounded since $`A\le U`$. Send $`L`$ to infinity by monotone convergence.

**Uniform integrability.** Take the full internal winners with constant radius $`1/(qN)`$, $`q>0`$ fixed, and write $`A_q`$ for this count. Now $`U=A_q`$. On three distinct winners give each triple weight $`\min(1,k/(A_q-2))`$ for an integer $`k\ge1`$. This has completion cap $`k`$ and $`K_0=3k`$. By (2),

```math
\mathbb E\big[(A_q)_2\min(k,(A_q-2)_+)\big]
  \le \left(\frac{2|W|}{qN}\right)^3+o(1). \tag{4}
```

In particular the limiting upper bound on $`\mathbb E[(A_q)_2 1_{\{A_q\ge k+2\}}]`$ is $`O(1/(k q^3))`$. Thus squares are uniformly integrable, also with any deletions or tests inside such a window.

**Another list.** We retain the [additional lattice window bound](../joint-moments/triples.md#3-an-additional-lattice-window) for $`A_q`$ with every presentation there. In its notation,

```math
\limsup_N\mathbb E\big[(A_q)_2 1_{\mathcal B_{q,R}}\big]
  \ll_{d,r,R}q^{-3}\qquad(q\ge R\ge1). \tag{5}
```

The constant also allows the fixed bound on $`|W|/N`$. Indeed the [coincidence estimate](../progressions/coincidence.md) with the lattice window uses sparsity, and (4) makes its effect on this expectation negligible. Use the least witness in $`\mathcal P_R`$ with two distinct retained hits in $`W`$ and impose a fixed cap $`U\le L`$ at common enlarged radius $`R/(qN)`$. Every contributing triple has three distinct centers after the coincidence removal. Apply (2) to $`W,W,\mathcal P_R`$, using the grid and energy hypotheses only on $`W`$. Here $`|\mathcal P_R|=O_{d,r,R}(N)`$ and the witness is eligible under the election rule. As in the cited proof, let $`L`$ tend to infinity after taking limits. The loss tends to zero by (4) and the bounded mean of $`U`$ for fixed $`q,R`$.
