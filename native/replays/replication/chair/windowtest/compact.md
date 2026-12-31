# Recovering a bounded list when even the missing positions can vary

> **Open proposal.** These steps were outside the independent reviews. See the [scope of the evidence](../../blueprint.md).

New chair synthesis for hostile review. The input on unpaired holes is [U6](../scattered/blueprint.md) only. The deep tail uses two existing project lemmas, [prefix sieve](../../../../blueprints/LEM_PREFIX_SIEVE.md) and [shell tower](../../../../blueprints/LEM_SHELL_TOWER.md), with their stated limits. The argument follows the order of [quadratic isolation](../../../../blueprints/THM_QUADRATIC_ISOLATION.md) but needs a conclusion about sets and positions at bounded normalized length. None of these inputs is the special doubling or tripling result. All lengths below concern strict times modulo one.

## K1. A uniform floor on bounded ranges

In [W1–7](blueprint.md), for fixed C, $`\Pi\ge c(C)>0`$ eventually. Here is an independent argument for the floor. It suffices by (W) to give a positive lower bound independent of fixed T for bounded assignments. Fix a large prime cutoff P depending only on C. Use singles

```math
d<F<5d/4,\quad (F,q)=1,\quad p\nmid F\ (p\le P\ \text{prime}),\quad
2/3<z<3/4.
```

As in W6 the count for each d has main term $`(d/4)\prod_{p\le P}(1-1/p)\prod_{P<p\le L,\ p\mid q}(1-1/p)`$ with total absolute error $`o_{C,P}(m^2)`$. The sum of $`d w_q`$ on m sites is $`\gg m^2`$ by the score bound there. Thus the normalized test mass is $`\gg1/\log(2P)`$ for fixed P and large m. The own multiplier never hits. An interfering source at depth e with multiplier t has $`jF=t(d-e)`$ with $`0<d-e<F`$, by [X3](../switch/blueprint.md) at fixed T. This excludes $`t\le P`$.

For fixed F and one source with $`t>P`$, at most $`(F,t)`$ target depths are possible because $`F/(F,t)\mid d-e`$. For each, j is determined and the z length lost is at most $`3/t`$. Since

```math
\sum_{F\le 2L}(F,t)\le 2L\sum_{a\mid t}\varphi(a)/a\le 2L\tau(t),
```

the sum over the m sources costs $`O(C/\sqrt P)`$ in normalized units by $`\tau(t)\le2\sqrt t`$. This proves the floor by choosing P large and then passing through (W). See also the independent shorter-null-case argument in [the additive review §§11–12](../../r4/additive/blueprint.md).

## K2. Statement at arbitrary locations

Now m actual omissions from $`Q[1,N-1]`$ may be **anywhere**, the same number of arbitrary distinct outside speeds inserted. Put $`s=m-\log^* N`$, with natural logarithms iterated to at most one. Assume $`m=o(N),\ s\to\infty`$. For any fixed K and $`\epsilon>0`$ there exist finite C and T, independent of Q and the list V, such that

```math
|S(V)|\le K s^2/N^2
  \quad\Longrightarrow\quad
|S(V')\setminus S(V)|\le\epsilon s^2/N^2 \tag{7}
```

eventually, where $`V'`$ is another full list with **exactly s** actual omissions, all of depth at most Cs, and **one integral multiplier between 2 and T per omission** in Q units. When $`\log^* N=o(m)`$ we can require exactly m omissions instead. The direction of the difference is important. The approximation leaves room for extra success of V elsewhere.

## K3. Pairing

Call a hole $`q=N-d`$ paired if the list includes an integral multiple $`tQq,\ td<N/2`$. Choose the smallest such t. Then $`t\ge2`$, $`d<N/4`$, and the chosen rows are distinct by the ceiling test in W3. The count u of unpaired holes is $`o(s)`$. Indeed [U6](../scattered/blueprint.md) on the u unpaired holes, with at most u nonintegral rows, gives when $`u>0`$

```math
Ks^2+12mu \gg u^2\log(eN/u)\exp(-(\log\log\log N)/u).
```

If $`m\ge2\log^* N`$, then $`s\ge m/2`$. The factor after $`u^2`$ tends to infinity, by splitting at $`u=\sqrt N`$. For $`m<2\log^* N`$ it exceeds a constant times $`\log N/\log\log N`$, so even one unpaired hole is eventually impossible. This also shows why a count of nonintegral rows alone would be insufficient.

## K4. Later paired rows cannot hurt the retained prefix

Order paired holes by increasing d. On a positive single of q with $`F<N/2`$, an integral row $`t(N-e)`$ in Q units from a later paired position $`e>d`$ would require $`jF+t(e-d)\equiv0\bmod q`$ with $`0\le j\le t(N-e)z/N+q/N`$. But

```math
0<jF+t(e-d)<q(te+F)/N<q
```

using $`zF<d,\ te<N/2`$. For a pair use the orientation $`F>q,\ \Delta=F-q<d`$, then $`0<j\Delta+t(e-d)\le te<q`$ by $`j\le t`$. Reflection supplies the other sign. A single cleared by the site's own row always has $`F<td<N/2`$.

Given a prefix of j paired holes with $`j\ge s/2`$, all of depths at most $`D j`$ for a fixed D, restore all other original labels and keep just its own j paired replacements. Initially suppose there are no extra nonintegral rows. Every dropped paired row is harmless by the preceding argument. Of the u extra rows, an integral central test at any prefix q is redundant, since its multiplier is at least the chosen one. Each row's nonzero and off-assignment costs obey W3.

In general assign each extra nonintegral row to one divisible prefix q if possible. Change the partner to a double at each of these at most u sites. On their singles and pairs touching them, the entire new price costs $`O_D(uj/N^2)`$ by W2. At other sites the removed own rows cost at most W3 off their assignments. The same argument gives for the resulting j-hole list B

```math
|S(B)\setminus S(V)|=O_D(uj/N^2). \tag{8}
```

Here upper bounds apply also when some original, now restored, holes were very small indices. Only the new cleared set must admit the W2 description. In K4 the omission count is j, and j in the contact congruences denotes the residual index only.

## K5. A long prefix fits in a bounded range

Fix $`0<\delta<1/16`$. For each paired hole let $`h_q`$ sum $`1/b`$ over nonintegral rows $`a/b`$ with $`q\mid a,\ a/q<2b`$. Each such row occurs at fewer than $`2b`$ holes, so $`\sum h_q\le2u`$. Temporarily discard the at most $`4u=o(s)`$ holes with $`h_q>1/2`$. Also discard those whose positive singles contribute more than $`Ks/(\delta N^2)`$ to the original strict length. There are at most $`\delta s`$ of the latter since the intervals are disjoint. Use the remaining paired holes in order, writing $`d_i`$ for their depths.

For each remaining index $`i\ge s/2`$, the count of units $`d_i<F<5d_i/4,\ (F,N-d_i)=1`$ is $`O_{K,\delta}(i)`$. Indeed take $`2/3<z<3/4`$, with no integral central obstruction. These intervals clear all original labels except the missing one, by the residual computation in W2, even if some earlier original indices have also been removed. At least half of each interval's lifts remain before nonzero hits by the definition of $`h_q`$ and a union bound. By K4 only the first i selected rows, the discarded paired rows and u extras can contribute nonzero contacts, since $`d_i<N/4`$ gives $`F<N/2`$. Their total cost is $`O((i+\delta s+u)/N^2)`$ at this site by W3. Adding the allowed strict length gives the asserted unit bound. The same proof gives that bound with i on the right at every earlier retained site too.

## K6. Splitting at the last short prefix

Take the last index $`i\ge s/2`$ with $`d_i\le\exp((\log i)^4)`$. Such an index exists eventually. To see this, consecutive indices j and $`j+1`$ following it meet the [shell lemma](../../../../blueprints/LEM_SHELL_TOWER.md) by K5, since $`O(j+1)=O(j)`$. The lemma bounds the number of subsequent steps by $`\log^*N`$. If no such i exists, start at $`\lceil s/2\rceil`$ and get a contradiction to having $`m-\delta s-o(s)`$ or more retained indices. Thus $`i\ge(1-\delta)s-o(s)-1`$.

Apply the [prefix sieve](../../../../blueprints/LEM_PREFIX_SIEVE.md) to these i depths. For $`d_j\ge i/2`$, the shell interval of length $`d_j/4`$ meets its hypotheses. The same unit upper bound $`O_{K,\delta}(i)`$ holds throughout this prefix, including $`j<s/2`$, by the K5 counting proof using i rows. Consequently

```math
d_j\ll_{K,\delta}i\,b(N-d_j)
```

except on $`o(i)`$ sites, where $`b(q)=\prod_{p\le(\log i)^8,\ p\mid q}(1-1/p)^{-1}`$. For any fixed $`B\ge2`$, group the exceptional large values of b in $`2^aB<b\le2^{a+1}B`$. On the corresponding interval of depth $`O_{K,\delta}(i2^a B)`$, the sieve's second-moment bound gives a count $`O_{K,\delta}(i/(2^a B)+(\log\log i)^6/(2^aB)^2)`$. Summing and choosing B large leaves at least $`(1-\delta)i`$ sites of depth $`O_{K,\delta}(i)`$, including the shallow ones.

## K7. Applying the set comparison

First $`i=O_{K,\delta}(s)`$. Otherwise take the first $`\lfloor(1-\delta)i\rfloor`$ paired holes in the **original** order, all in the bounded range from K6. By (8) their j-hole list has price $`O(Ks^2+uj)=o(j^2)`$ after multiplying by $`N^2`$, contradicting K1. Next choose $`j=\lfloor(1-3\delta)s\rfloor`$, also in that bounded range, in the original order. Formula (8) gives error $`o_{K,\delta}(s^2/N^2)`$. Its j-hole list now has bounded normalized price. W4 and W7 approximate it from below in the sense of (7), to any fixed accuracy, by an assignment of bounded multipliers. In detail, (1) gives extra success of the projection at most $`100rL/N^2`$, and $`r/j`$ has arbitrarily small limsup for large fixed T.

Finally add omissions with doubles at previously unchanged depths at most $`2s`$, to reach s holes. For the version with m use $`2m`$. All assignments remain distinct. A newly gained time must lie on a single or pair meeting a new hole. The cost per new hole is $`O(s/N^2)`$ by W2, with an **absolute** constant, because its own depth is $`O(s)`$ and there are $`O(s)`$ sites. For the m version $`m-s=o(s)`$. Thus choose $`\delta`$ small first, then T large with $`K,\delta`$ fixed. This proves (7).

## K8. Consequences

1. If $`\log^*N=o(m)`$, the global infimum over **both** positions and inserted speeds on the $`m^2/N^2`$ scale is, to arbitrary prescribed additive accuracy, the finite minimum for some fixed C,T using W1. It is bounded above by consecutive doubling. For the lower bound take any near minimizer and apply (7). Moreover some such bounded list is close in symmetric difference at that accuracy, since the original list is nearly optimal. All these comparisons are uniform in Q, and the finite minimum is independent of Q. This does not compute the optimum over positions.
2. Even for $`s\ll m`$, every race under the **upper** length hypothesis of K2 supplies strict times in every arc of fixed positive length at any frequency as in [J1](local.md) with s in place of m. More precisely, at $`|J|\ge a>0`$ the intersection has length $`\gg_{K,a}(s/N)^2`$. For this use the j-hole list of K7 at one fixed $`\delta`$, before the last padding. Its C is fixed. K1 supplies a positive lower bound, and J1 applies to all its insertions. The prime condition is unchanged on replacing s by $`j\asymp s`$, by bounded reciprocal mass between constant multiples. Apply (8). This proof avoids any circular choice of the accuracy in (7) relative to $`c(C)`$.
3. The same argument with [translated tests](strips.md) survives any $`o(s)`$ additional tests of radius $`1/N`$, with arbitrary nonzero integral speeds and arbitrary centers. When $`\log^*N=o(m)`$, a globally near-minimal list over both choices also has the joint distribution in J1 in units $`m^2/N^2`$, by symmetric difference approximation and then (6). No assertion here removes the K2 upper hypothesis from the arbitrary-location result.
