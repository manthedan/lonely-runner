# Exact multiples at large additive orders

[Main results and proof index](README.md)

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integers with no upper bound, and assume

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}(\|vt\|>1/N\ \text{for every }v\in V)\longrightarrow0,
  \qquad
  \sup_{q\ge1}|V\cap q[AN]|=o_A(N)
```

for every fixed $`A>0`$, writing $`q[AN]=\{qj:1\le j\le AN,\ j\in\mathbb Z\}`$. Use the same $`N`$ on every sublist.

For $`g\ge1`$ let $`W=V\setminus g\mathbb Z`$, with

```math
d_v=g/\gcd(g,v),\qquad
r_v=\#\{w\in W:w\equiv v\pmod g\}.
```

For fixed $`\xi>0`$ the following statements hold with a sufficiently large constant $`A_\xi>0`$. Call an outside label admissible for $`g`$ if

```math
r_v\le N\exp\left(-A_\xi \frac{\log N}{\log\log N}\right),\qquad
d_v>N^\xi\max\{N^2,(N/r_v)^\beta\}\tag{1}
```

where $`\beta=2.7139795787\ldots`$ is the [lifting exponent](../modular-lifts/descent.md#1-statement-and-strategy).

**Transfer theorem.** Suppose $`\limsup |W|/N<55/98`$ and all but $`o(N)`$ outside labels are admissible. Then

```math
p_N(V\cap g\mathbb Z)\longrightarrow0.
```

**Simultaneous version.** Fix $`\epsilon>0`$. Let $`\mathcal G`$ be any family of positive integers $`g`$ each with at most $`(55/98-\epsilon)N`$ outside labels. Suppose all labels outside a common exceptional subset of $`o(N)`$ labels are admissible whenever they are outside $`g\mathbb Z`$ for $`g\in\mathcal G`$. Then the same conclusion holds for $`Q=\operatorname{lcm}(\mathcal G)`$, taking $`Q=1`$ for the empty family.

The new input is the [harmonic estimate](harmonics.md), including [its multiplicity extension](harmonics.md#5-allowing-larger-multiplicities). In particular any fixed bound $`r_v\le N^{1-\eta}`$ with $`\eta>0`$ meets the multiplicity condition for large $`N`$. There may be many short congruences. We control their sum over a set of projected times by separating the nonzero quotients in the congruences.

## 1. Reduction to polynomial size

It will be useful to prove transfer even for a sublist $`U\subseteq V`$ with $`p_N(U)\to0`$, testing admissibility and counting outside labels on the original list $`V`$. Suppose on a subsequence the multiples $`U\cap g\mathbb Z`$ leave a fixed positive measure uncovered.

By [polynomial normalization](../fixed-height/README.md) restrict to a sublist $`q V'\subseteq U`$ with $`V'\subseteq[1,N^C]`$ for an absolute $`C`$, still almost covering. The progression condition is inherited by normalization since multiplying a progression by $`q`$ gives another of the same length. Put $`l=\gcd(g,q)`$ and $`g'=g/l`$. Then

```math
g\mid qv'\ \Longleftrightarrow\ g'\mid v',
  \qquad
  \frac{g}{\gcd(g,qv')}=\frac{g'}{\gcd(g',v')},
  \qquad
g\mid q(v'-w')\ \Longleftrightarrow\ g'\mid v'-w'.
```

The multiples of $`g'`$ in $`V'`$ can cover no more time than the multiples of $`g`$ in $`U`$ by invariance of circle measure under multiplication by $`q`$. By [the retained mass bound](../scale-mass/README.md) the new list has at least $`(3/4-o(1))N`$ labels. At least one must be a multiple of $`g'`$, so $`g'\le N^C`$.

Use [the pruning lemma](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) to pass to a still almost covering sublist with

```math
\#\{(v,w):\max(v,w)/\gcd(v,w)\le KN\}=o_K(N^2)
  \quad\text{for every fixed } K>0 .\tag{2}
```

Remove the outside labels failing (1) on the original list. For each original outside class of size $`r_v`$ count the surviving normalized labels in that class, of size $`r_v'`$. Remove whole surviving classes with $`r_v'<r_v N^{-\xi/(2\beta)}`$. The latter operation removes at most $`N^{1-\xi/(2\beta)}`$ labels in all. The preceding congruence equivalences show that the remaining normalized outside classes have their true multiplicities $`r_v'`$ and obey the order condition of (1) with $`\xi/2`$. Their multiplicities still satisfy the original upper bound. Choose $`A_\xi`$ to be at least the constant in [the harmonic estimate (8)](harmonics.md#5-allowing-larger-multiplicities) for $`\xi/2`$ and the absolute height exponent $`C`$ above. All extra deletions together cost $`o(N)`$ labels and preserve almost coverage by the union bound. Use $`V,g,W`$ now for the resulting list, modulus and outside set.

## 2. Conditional products on two labels

Write $`t=(x+y)/g`$ with $`x`$ uniform on $`[0,1)`$ and $`y`$ independently uniform modulo $`g`$. For the current outside set choose integers $`K_N\to\infty`$ sufficiently slowly that the harmonic estimate holds with cutoff $`H=K_NN`$ and the number of pairs in (2) at $`K_N`$ is $`o(N^2)`$. Also ensure $`H<\min_{v\in W}d_v`$ if $`W`$ is nonempty. This is possible by the estimates at every fixed $`K`$. Discard from the pair count all pairs in (2) and all exceptional pairs of the harmonic estimate. Thus $`o(N^2)`$ ordered pairs are discarded.

Let $`I_v,J_w`$ be arcs of lengths at most $`2/N`$, and $`D\subseteq[0,1)`$ any measurable set. We claim, uniformly in these choices,

```math
\sum_{v,w\ \mathrm{kept}}
\Pr(x\in D,\ vt\in I_v,\ wt\in J_w)
  \le |D|\left(\sum_{v\in W}|I_v|\right)
  \left(\sum_{w\in W}|J_w|\right)+o(1).\tag{3}
```

Take [the Fejér majorants](../near-half/modular.md#1-the-conditional-pair-calculation) at frequency cutoff $`H`$. Each is a nonnegative trigonometric polynomial with constant term equal to the arc length plus $`o(1/N)`$ and every coefficient $`O(1/N)`$. Thus products of constant terms contribute at most the stated main term plus $`o(1)`$.

In the average over $`y`$, frequencies $`a,-b`$ in the two factors give zero unless $`av-bw=kg`$ for some integer $`k`$. If just one frequency is zero, the congruence is impossible since $`H<d_v,d_w`$. With both nonzero, $`k=0`$ is impossible on the kept pairs by (2). Every remaining frequency pair contributes with the character $`e^{2\pi i k x}`$. The magnitude of the total error is bounded by a constant times

```math
N^{-2}\sum_{k\ne0}F(k)|\widehat{\mathbf1_D}(-k)|
  \le N^{-2}\left(\sum_{k\ne0}F(k)^2\right)^{1/2}|D|^{1/2}=o(1)
```

by Parseval and the harmonic estimate. This proves (3).

## 3. Comparing nearby times

Use the argument for [sparse congruences](../near-half/modular.md#2-applying-the-estimates-to-departures-and-arrivals) with (3) in place of its pairwise estimate. We give the details of the passage to the same numerical threshold.

Let $`F_0`$ be the set of $`x`$ missed by all multiples of $`g`$. Pass to a subsequence on which

```math
|F_0|\to P>0,\qquad m_N=2|W|/N\to m.
```

On each fiber, an individual arc test in $`vt`$ differs in probability from its length by $`O(1/d_v)`$, since the values form a translated grid. The sum of these errors is $`o(1)`$ by (1). Thus $`m\ge1`$ by almost coverage on the holes. The core of multiples has total interval length at most $`2-m+o(1)`$, so [the uncovered length bound](../scale-mass/README.md#6-one-scale-must-carry-a-majority) gives

```math
P\ge \frac12-\log(3/2)+(m-1)\log(3/2)+\frac{(m-1)^2}2.\tag{4}
```

For $`0\le u\le4/N`$ put

```math
D_u=\{x\in F_0:x+gu\bmod1\in F_0\},\quad
J(u)=|D_u|,\quad
s_v(u)=\min(vu,2/N),\quad S(u)=\sum_{v\in W}s_v(u).
```

At $`t,t+u`$ count outside intervals covering only the first time as departures and those covering only the second as arrivals. Count an interval covering both only when the center has the same real lift. The departure and arrival tests for each label are arcs of length $`s_v(u)`$, and the test for covering both has length $`2/N-s_v(u)`$.

On $`x\in D_u`$, apart from probability $`o(1)`$ by almost coverage, either one outside interval covers both times or there is a departure and an arrival. The contribution of intervals covering both is at most $`J(u)(m_N-S(u))+o(1)`$ by the single-label estimate. By (3) the expected number of ordered departure-arrival pairs among the kept pairs on this event is at most $`J(u)S(u)^2+o(1)`$.

Average $`u`$ uniformly over $`[h,(1+\theta)h]`$ for $`0<h\le2/N`$, $`0<\theta<1`$ fixed. The discarded pairs cost $`o_\theta(1)`$ in total even after dropping $`x\in D_u`$. Indeed departures and arrivals cannot have the same center by nesting. At distinct centers each pair contributes $`O_\theta(N^{-2})`$ after averaging by [the two-time calculation](../near-half/modular.md#2-applying-the-estimates-to-departures-and-arrivals). Hence

```math
\mathbb E_u\big[(S(u)(1-S(u))-(m_N-1))J(u)\big]\le o_\theta(1).
```

This is exactly [the inequality giving the multi-time comparison](../near-half/modular.md#3-comparing-several-times). For any fixed integer $`j\ge2`$ it implies

```math
P>1/j\quad\Longrightarrow\quad m-1\ge(j-1)/j^2.
```

Indeed choose $`h`$ with $`S((j-1)h)=(j-1)/j`$. By concavity $`1/j\le S(ih)\le(j-1)/j`$ for $`1\le i<j`$. If $`m-1<(j-1)/j^2`$, take $`\theta`$ small enough that the coefficient of $`J(iu)`$ stays uniformly positive in the corresponding averages. Then $`\mathbb E_u J(iu)=o(1)`$ for every such $`i`$. The $`j`$ translates of $`F_0`$ by successive steps $`gu`$ have pairwise intersections of vanishing average, forcing $`jP\le1`$.

Apply the implication at $`j=11,8,7`$ successively, using (4) after each step. The same numerical bounds as in the linked proof give $`m-1\ge6/49`$. This contradicts $`m/2<55/98`$. Therefore $`p_N(U\cap g\mathbb Z)\to0`$, as asserted.

## 4. Simultaneous exact divisibility

The family $`\mathcal G`$ is finite for large $`N`$ since $`|V|\ge(3/4-o(1))N`$ and every such $`g`$ then divides some speed. First remove the common exceptional subset at cost $`o(1)`$ in measure. Take a polynomially normalized sublist $`U=qV'`$ still almost covering as in Section 1. We impose divisibility on the original labels in $`U`$. For a running least common multiple $`G`$ put $`G'=G/\gcd(G,q)`$, initially one. Its multiples in $`V'`$ correspond exactly to multiples of $`G`$ in $`U`$.

If some current label violates divisibility by some $`g\in\mathcal G`$, impose that condition on the current sublist. The transfer just proved applies, testing the number and admissibility of outside labels relative to the original $`V`$. Hence the current sublist still almost covers. On replacing $`G`$ by $`\operatorname{lcm}(G,g)`$, the normalized $`G'`$ becomes $`\operatorname{lcm}(G',g')`$ with $`g'=g/\gcd(g,q)`$ by prime valuations. For a violating current label $`qv'`$, $`G'\mid v'`$ and

```math
\frac{g'}{\gcd(g',G')}\ \ge\
  \frac{g'}{\gcd(g',v')}=d_{qv'}>N^2.
```

Thus at every active step $`G'`$ increases by a factor greater than $`N^2`$. After any fixed number of steps the current sublist is still almost covering, applying the single-condition result along the indices where a step is active. It is therefore nonempty for large $`N`$, so $`G'\le N^C`$. Fewer than $`\lfloor C/2\rfloor+1`$ active steps suffice. All surviving labels satisfy all conditions, proving the simultaneous assertion by inclusion.
