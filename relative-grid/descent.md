# Descent in the size of a rational grid

[Main results and proof index](README.md)

## 1. Three excesses

Fix all constants in one of the following three problems. Use a sparse list W of $`O(N)`$ distinct labels with $`E_+(W)=o(N^3)`$, where $`E_+`$ counts ordered equal sums of two labels. Assume

```math
\#\{(v,w)\in W^2:\ H(v,w)\le JN\}=o_J(N^2)
  \quad(J>0\text{ fixed}), \tag{1}
```

using the reduced height of the ratio. Elect winners internally in W. All tested labels are at most $`N^{4/3+o(1)}`$. All lists may be empty.

* For fixed $`k\ge1`$, $`q>0`$, use the winner count $`X_q`$ at radius $`1/(qN)`$ and $`F_k(x)=(x)_2\min((x-2)_+,k)`$. Put $`w=2|W|/N`$, $`m=\mathbb E X_1`$. The first excess is $`\mathbb E F_k(X_q)-w^3/q^3`$.
* For $`|W|\le N`$, $`q=1`$, $`k\ge8`$ the second excess is

```math
\mathbb E F_k(X_1)-B(m,w),\qquad
B(m,w)=w^3-6(m-1)_+(w-m).
```

* For the third excess take two sublists of W using that election, and one raw selection P from an observed box as in [Uniform grid §2](../uniform-grid/README.md#2-a-finite-version-of-the-triple-estimates). Use a fixed rank, fixed bounds for the volume divided by N, all lengths tending to infinity, absence of relations in each fixed enlargement and the height bound above for the scaled coefficients. P is any subset of the positive labels of the box. Use the varying label intervals, fixed bounds, and ordered triple scores Z with a fixed cap at any pair as in [Lifts](lifts.md). The excess is $`\mathbb E Z-\mu_1\mu_2\mu_3`$ for the three single means.

Use the same hypotheses on **every restriction** by retaining some of W and, in the third problem, some of P. Keep the full presentation, restrict the tested sublists and scores and elect again within the retained W. Scores originally assigned only to surviving hits are still admissible with the enlarged winner masks. We count sizes with multiplicity across lists, putting $`s=(|W|+|P|)/N`$ with P empty in the centered problems. Retain each occurrence of a label when a restriction is given by a condition on its value. Denote the excess in use by E.

The following is the only estimate on one rational grid needed for this descent. Write $`D(H)=\exp((\log\log H)^2)`$ for $`H\ge e^e`$.

**Local hypothesis.** Suppose $`H\to\infty`$, $`H\le N^{1/3+o(1)}`$, and for some integer G all listed labels have

```math
v/G\le NH^{1+o(1)},\qquad G/(G,v)\le D(H)^{1/2}. \tag{2}
```

Then on further subsequences and at any fixed tolerance $`\delta>0`$, one can take finitely many disjoint restrictions, with each label in each restriction obeying for its own common step $`G_i`$

```math
v/G_i\le NH^{o(1)},\qquad G_i/(G_i,v)\le D(H)^{1/2} \tag{3}
```

such that

```math
\limsup E\le \delta+\sum_i\max(0,\limsup E_i). \tag{4}
```

Here $`E_i`$ is the excess on that restriction. The assertion is required on a further subsequence of **every** subsequence.

**Proposition.** Under the local hypothesis for the problem at hand, its upper limiting excess is at most zero without any rational-grid assumption.

## 2. Splitting off a small outside portion

The function

```math
F(m,r)=B(m,m+r)-m^3
  =3(m^2-2(m-1)_+)r+3mr^2+r^3
```

has nonnegative coefficients nondecreasing in m for $`m,r\ge0`$. Thus if the expected scores away from a restriction are bounded by the corresponding products of winning means plus an error, and its original winning means agree with its internal ones up to $`o(1)`$, the total excess is bounded by that restriction's excess plus the error and $`o(1)`$. Indeed the original centered scores at count x can be given weight $`\min(1,k/(x-2))`$ per ordered distinct triple when $`x\ge3`$. On a restriction the total such score is at most its own capped expression. To see this, use the number of surviving winners among the original ones, which is bounded by both the full and the new count. The score at surviving triples can only increase on using that smaller surviving count, and the capped expression is nondecreasing. For the correction use $`F(m_0,r_0)\le F(m,r)+o(1)`$ on the restriction since its winner and discarded means use sublists with negligible election changes. The uncorrected cubic uses the corresponding raw means as upper bounds on the winner means in the products. In the mixed problem the same conclusion follows by expansion of the three means and their continuity under the $`o(1)`$ changes.

Consider an inside set I on a rational grid, meaning all labels in I satisfy

```math
v/G\le NH,\qquad d_v=G/(G,v)\le D(H). \tag{5}
```

Assume $`H\to\infty`$, $`H\le N^{1/3+o(1)}`$. Suppose the total number of labels outside I is at most $`(\eta+o(1))N`$. The two uses below have one of the following additional properties.

1. **Separated size.** Every grid of the form (5) at parameter $`H^3`$, with arbitrary integer step, has size at most $`|I|+o(N)`$ within the original support.
2. **No separation.** There is no further hypothesis.

In the first case we claim there is a restriction A inside I with

```math
E\le E_A+O(\eta^2)+o(1). \tag{6}
```

In the second case there is a restriction A inside I satisfying (2), with

```math
E\le E_A+O(\eta)+o(1). \tag{7}
```

The constants depend only on the original fixed bounds. Subsequences are permitted throughout.

For (7) simply discard the outside labels first. Triples meeting them cost $`O(\eta)+o(1)`$ by the pair cap, the products of means change by $`O(\eta)+o(1)`$, and re-election changes the remaining means by the same bound. For (6) split off the outside labels of [Outer (2)](outer.md#1-statement), calling them distant. Thus $`v/G>NH^2`$ or $`\log d_v>(\log\log H)^{10}`$. Products with a distant role and any other outside role cost $`O(\eta^2)+o(1)`$ directly by the pair cap. Products with one distant and two inside roles cost at most their products of original means plus $`O(\eta^2)+o(1)`$ by [Outer §4](outer.md#4-elections-and-scored-triples). In using that estimate the receiving W list consists of all the W labels of I. This treats every placement of the distant labels.

In both cases the remaining labels satisfy [Lifts (1)](lifts.md#1-normalization). Make the indicated common change to $`G_0`$ and use the new $`d_v`$. In case 1 all but $`o(N)`$ remaining outside labels have $`d_v>D(H^3)`$. Indeed all of I lies in the grid of (5) at parameter $`H^3`$ and step $`G_0`$, and every remaining speed obeys $`v/G_0\le NH^{2+o(1)}`$. Omit these $`o(N)`$ exceptions by the cap.

Pass to a limit of the empirical distribution of $`\log d_v/\log D(H)`$ on the compactified half-line. Choose a continuity point $`\gamma\in(1/4,1/2)`$ and put in A all remaining labels with $`d_v\le D(H)^\gamma`$. Thus A lies inside I and satisfies (2) at $`G_0`$. Every product without a distant label and with a position in the remaining list outside A has the product upper bound with original means by [Lifts §4](lifts.md#4-a-large-denominator-in-a-scored-triple). The changes of winning means on re-election in A are $`o(1)`$. Indeed losses to the other remaining labels have this cost by [Lifts §5](lifts.md#5-election-losses-between-denominator-ranges) after leaving an arbitrarily small fixed gap about $`\gamma`$. The gap costs arbitrarily little on decreasing its size, by the choice of $`\gamma`$ and the bound for removing competitors. For losses to distant competitors in case 1 apply [Outer §4](outer.md#4-elections-and-scored-triples) directly with A as inside list at the original G since $`A\subset I`$. This proves both (6) and (7) by the opening calculation.

## 3. The extremal sequence

Assume there is a positive upper limiting excess. With the fixed constants and problem unchanged, maximize

```math
\frac{\lim E}{(\lim s)^{3/2}}
```

among sequences on which both limits exist and $`\lim s>0`$, allowing further subsequences. The supremum M is finite. Indeed $`E\le C s^2`$ by the pair cap, and the main terms are nonnegative. It is attained on a sequence with limiting size $`s_*>0`$ by diagonal selection. In detail the sizes of near maximizers are bounded below, and after a subsequence their limits and limiting excesses converge. Select one sufficiently far entry from each sequence to give the desired limits and preserve all asymptotic conditions, using the first j fixed tests at stage j for (1) and the full presentation. The same diagonal argument applies if the projection of the data to fixed bounded size parameters is used in taking subsequences. In the mixed problem each tested position has positive lower limiting size relative to N, since the cap at a pair involving that position bounds the expected score by a constant times its relative size. In all cases $`|W|\gg N`$ eventually.

For a real $`t<s_*`$ sufficiently close to $`s_*`$ define $`H_t`$ at each N as the least $`h\ge e^e`$ such that at least $`tN`$ labels satisfy (5) with parameter h and some positive integer step. The minimum exists, since a finite upper bound at step one bounds the possible steps by $`G\le (\max v)D(h)`$ for a nonempty selection. Each fixed $`H_t\to\infty`$. Otherwise a positive fraction of W has bounded denominators and length $`O(N)`$ at one step, hence pairwise height $`O(N)`$, violating (1). This uses the choice of a fixed left endpoint $`t_0<s_*`$ close enough to $`s_*`$ that the W proportion retained stays positive for every $`t\in(t_0,s_*)`$. Also $`H_t\le N^{1/3+o(1)}`$ uniformly by step one.

Pass to a subsequence so that for all rationals $`t<t'`$ in this open interval the ratio $`\log H_t/\log H_{t'}`$ converges in $`[0,1]`$. Call the rationals equivalent if this limit is positive, including equality and using the smaller parameter first. These are ordered convex equivalence classes by monotonicity and multiplication of ratios.

Suppose first that a class reaches the top, in the sense that it contains every rational parameter sufficiently near $`s_*`$. Fix one rational b in this class. For any larger rational t there use a grid at $`H=H_t`$ as I, taking all the listed points on it. Apply (7), then the local hypothesis on A at the same H. Each restricted problem in (4) has upper limiting relative size at most b. Indeed (3) puts its labels in a grid as in (5) with some parameter $`H'=H^{o(1)}`$. Enlarge the length factor in (3) if necessary to have $`H'\ge\exp((\log H)^{4/5})`$. Then $`D(H')\ge D(H)^{1/2}`$ for large H. A size at least $`bN`$ would imply $`H_b\le H'`$, contrary to equivalence. Take limits of the finitely many sizes and excesses in (4), with $`s_i`$ the limiting sizes. By maximality of M and the small-size bound,

```math
M s_*^{3/2}\le O(s_*-t)+\delta+M\sum_i s_i^{3/2}
  \le O(s_*-t)+\delta+M \sqrt b\,s_*.
```

Taking t to $`s_*`$ and $`\delta`$ to zero gives a contradiction.

If no such class exists, there are upper endpoints $`b<s_*`$ of classes with b arbitrarily near $`s_*`$. This includes singleton classes. Fix such a class and choose rational parameters in it tending to b from below or equal to b. Every fixed rational $`t>b`$ in the interval belongs to a later class. By taking the parameters sufficiently slowly with N, we obtain $`H=H_{t_N}\to\infty`$ and

```math
\log H=o(\log H_t)\qquad
(b<t<s_*,\ t\text{ rational, fixed}).
```

Take all listed points on a maximizing grid at H as I. Then $`|I|/N\to b`$, and the maximum relative size in any grid at $`H^3`$ is at most $`b+o(1)`$ by the displayed separation and the definition of $`H_t`$. Apply (6) with $`\eta=s_*-b`$. On taking further limits and using maximality on A we get

```math
M s_*^{3/2}\le M b^{3/2}+O((s_*-b)^2).
```

This is impossible as these endpoints tend to $`s_*`$. This proves the proposition.
