# Two times and separate elections

[Main results and proof index](README.md)

Use the hypotheses and notation of [the mass bound](README.md#2-the-mass-bound). In this argument $`X`$ counts the winners in $`W`$ and $`T`$ those in $`S`$, with **separate elections**. Suppose along a sequence that the limiting mean of $`T`$ is at most $`5/9`$. Keep the original parameter $`N`$ throughout.

## 1. Choosing a prefix

Among further subsequences and common prefixes $`V\cap[1,L_N]`$ still almost covering, take one minimizing the limiting number of labels divided by $`N`$. The minimum is attained by diagonal selection from sequences approaching the infimum, since each fixed accuracy can be reached with arbitrarily large indices and arbitrarily small uncovered measure. The energy and pair hypotheses pass to prefixes. The approximation by progression pieces does too, since the selections may be arbitrary. At a rational center the least label still present wins exactly when the original winner is still present. Thus the winning mass of the structured list cannot increase.

On that prefix, called $`V`$ again, no further subsequence admits deletion of a final segment of positive limiting proportion preserving almost coverage. Pass to subsequences with converging means and joint laws as needed. Write $`m,t`$ for the limiting means of $`X,T`$ respectively and $`M=m+t`$. We have

```math
3/2\le M\le2,\qquad 0\le t\le 5/9
```

by the mass argument on this prefix. In particular $`m\ge17/18`$.

## 2. Two shifts

For each label $`v`$ let $`\alpha_v`$ be the fraction of its centers won inside its own list. For $`0<s<1`$ fixed choose $`0<h_s\le2/N`$ satisfying

```math
\sum_{v\in V} v\alpha_v\min(h_s,2/(Nv))=s.
```

Such a shift exists by continuity since the sum at $`2/N`$ tends to $`M`$. The sum measures the expected number of intervals that cease to cover under this shift. We will need finitely many values of $`s`$, chosen deterministically.

As in [the displacement argument](../conditional-gap/README.md#5-tightness-at-both-displacements),

```math
\lim_{D\to\infty}\limsup_N\frac1N
\#\{v\in V:N v h_s>D\}=0. \tag{1}
```

Indeed if this fails, pass to a subsequence on which the empirical measures of $`Nvh_s`$ with mass $`1/N`$ per label converge on $`[0,\infty]`$ with positive mass at infinity. By a slow diagonal choice of continuity points take $`a_N,b_N\to\infty`$ with $`a_N/b_N\to0`$ so that the fast list $`Nvh_s>b_N`$ has positive limiting proportion and $`a_N<Nvh_s\le b_N`$ holds for only $`o(N)`$ labels.

Write $`J`$ for the event of avoiding all the slow labels $`Nvh_s\le a_N`$. Let $`Z_f`$ count the **globally** winning fast intervals in $`V`$. A global winner wins in its own list. For large $`N`$ every fast label contributes its full internal winning mass to the sum defining $`s`$, so $`\mathbb E Z_f\le s`$. The boundary of $`J`$ has size at most $`2a_N/h_s`$, whereas the largest fast interval length is at most $`2h_s/b_N`$. Apply [the averaging lemma](../scale-mass/README.md#4-averaging-inside-a-set-with-few-boundary-points) to the fast labels with global masks. Its pair hypothesis follows from the pair threshold. Thus

```math
\Pr(J)-o(1)\le\mathbb E[1_J Z_f]
  =\Pr(J)\mathbb E Z_f+o(1).
```

The first inequality uses almost coverage and the vanishing cost of the intermediate labels. Since $`s<1`$, this gives an almost-covering slow prefix contradicting minimality, proving (1).

## 3. The six counts

At times $`\theta`$ and $`\theta+h_s`$ count the winning intervals in $`W`$ that cover both times, just the first, and just the second, in that order. Call the counts $`A,B,C`$. Use $`D,E,F`$ in the same order for $`S`$. Membership at a common rational center refers to the same winning interval. The two endpoint pairs are

```math
(A+B,D+E),\qquad(A+C,D+F).
```

They have the same joint law as $`(X,T)`$ by stationarity. Pass to a joint limit. For the departure mean in $`S`$ write $`u`$, taking a further subsequence if needed. The two lists of means are

```math
(m-p,p,p),\qquad(t-u,u,u),\qquad
p=s-u,\qquad 0\le u\le\min(s,t). \tag{2}
```

The means follow from the lengths and the defining equation for $`s`$, with convergence of first moments by the second-moment bound.

**Moment claim.** In the limiting law the expectation of every product of falling factorials of the six counts of total degree at most two equals the product of the corresponding powers of their means. This holds also at total degree three if at least one factor is from each list.

First use a fixed cutoff $`Nvh_s\le R`$ on both lists and a finite presentation of the retained part of $`S`$, electing afresh within each list. For every label the three tests of the scaled error $`N(v\theta-n)`$ are the intersection and the two differences of

```math
[-1,1],\qquad [-1,1]-Nvh_s.
```

They are disjoint intervals up to endpoints and lie in $`[-1-R,1+R]`$. Since $`R`$ is fixed, a single label cannot contribute at two different numerators for large $`N`$. Thus the mixed identities of [the two selection theorems](../level-pairs/README.md#1-statements) apply. With two sparse factors use Theorem 1 with the stated election extension. With two structured factors use Theorem 2, subtracting the diagonal when the factors coincide. For the mixed first powers use [the single-count identity](../level-pairs/two.md#7-structural-elections) directly.

For the second moments inside each list, the [pair calculation with winner masks](../level-pairs/README.md#2-the-centered-counts-and-growing-unions) applies to each pair of interval families. In detail, high pairs have error $`O(N^{o(1)}/(N H(v,w)))`$ by divisor expansion and the variation bound for intersections. Exceptional pairs at distinct centers cost $`O_R(N^{-2})`$ each by embedding in centered intervals of radius $`(1+R)/N`$. This proves the formulas before taking a weak limit. The squares are uniformly integrable for both endpoint counts by the centered second moment identities in the same result, together with this finite pair calculation. The tested categories are bounded by the sum of the endpoint counts, so the second moments pass to the limiting law.

Finally take increasing fixed cutoffs $`R_j`$ making the upper limiting proportion of excluded labels at most $`2^{-j}`$, possible by (1). At stage $`j`$ also omit at most $`2^{-j}N`$ labels of $`S`$ to give the finite description, using further subsequences as needed. Make a joint extraction for this countable family and the full counts. The elections in the approximations can change, but at each center the surviving interval is contained in the full winning interval. Hence each endpoint count is bounded by its full counterpart. Any change in **any** category implies a hit by an omitted label at one of the endpoints. The upper limiting probability of this is $`O(2^{-j})`$. All these assertions persist in the joint weak limit on integer vectors. Thus the six approximating counts converge almost surely as $`j\to\infty`$ to the full six counts, and their means converge as well.

For clarity on the cubic terms, in each approximating limiting law write $`H_j=A_j+B_j+C_j`$, $`G_j=D_j+E_j+F_j`$. The identities just proved bound

```math
\mathbb E[H_j^2 G_j+H_j G_j^2]
```

uniformly, by expansion into mixed factorials and bounded means. Fatou gives the same finiteness in the full limiting law for $`H,G`$ defined analogously. By the two endpoint bounds $`H_j\le2H`$, $`G_j\le2G`$. This supplies an integrable majorant for every required mixed cubic. Dominated convergence proves the moment claim. This argument needs only identities in limiting laws, even if an uncapped finite third moment fails to converge.
