# Almost-covering sublists on one grid of multiples

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

## 1. The result

Let $`V=V_N`$ be sets of at most $`N`$ distinct positive integers with

```math
\max V/\gcd(V)\le N^{4/3+o(1)},\qquad
p_N(V)=\Pr_t(\|vt\|>1/N\ \text{for every }v\in V)\longrightarrow0,
```

using uniform time modulo one and distance to the nearest integer. Keep the same $`N`$ on all sublists. Write $`g[L]`$ for the positive multiples of $`g`$ through $`gL`$, and $`E_+(W)`$ for the number of solutions of $`a+b=c+d`$ in $`W^4`$.

Suppose $`V=W\sqcup S`$, with

```math
E_+(W)=o(N^3)
\tag{1}
```

and with the following approximation property on $`S`$. For each fixed $`\epsilon>0`$ one can cover all but at most $`\epsilon N`$ of its labels by at most $`C`$ grids $`g[CN]`$, where $`C=C(\epsilon)`$ is fixed and the positive integer steps may vary with $`N`$. It suffices to have this decomposition and these approximations on a further subsequence of every subsequence.

**Theorem 1.** For every $`T_N\to\infty`$, for all sufficiently large $`N`$ there are nonempty sublists $`V'\subseteq V`$ satisfying

```math
p_N(V')\longrightarrow0,\qquad
\max V'/\gcd(V')\le NT_N.
\tag{2}
```

In fact a sublist of $`S`$ suffices when the decomposition is fixed along the starting sequence. There is no restriction on the limiting proportions of $`W`$ and $`S`$.

For example, a sufficient hypothesis in place of the decomposition is that every $`\epsilon>0`$ admits a fixed integer $`C`$ for which

```math
E_+\left(V\setminus \bigcup_{i=1}^C g_i[CN]\right)\le \epsilon N^3
```

eventually for some positive integer steps $`g_i`$. To see this, pass to a subsequence with limiting densities of the successive unions of grids for the choices $`\epsilon=1/j`$. Increase the number of choices retained sufficiently slowly to obtain a union capturing the supremum of the limiting densities. Its intersection with $`V`$ is $`S`$. The complement has (1) since every fixed choice of grids is eventually used.

This differs from requiring only a positive fraction of all labels on such grids as in [the fixed linear grid theorem](../relative-grid/README.md). A remainder of positive normalized energy could persist. The proof here uses the sparse moment estimates of that theorem. An additional key observation is that the factorial pair identity extends to conditioning on arbitrary selections in the grids. A two-time inequality then covers the full speed budget. The theorem leaves the general reduction and the Lonely Runner conjecture open.

## 2. Proof

Work on any starting subsequence and normalize by the gcd of $`V`$. Uniform time dilation preserves avoidance, energy is preserved, and each grid restricts after division to a grid no longer than the original one. Indeed $`d\mid g j`$ implies $`d/(d,g)\mid j`$. The conclusion also scales back.

The grid exclusion

```math
\sup_g|W\cap g[CN]|=o_C(N)
```

for every fixed $`C`$ follows from (1) by Cauchy on sums in that grid. Apply [Scale mass §2](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) to $`W`$ alone. This allows deletion of labels of total winning length $`o(1)`$ in $`W`$ so that for every fixed $`J>0`$

```math
\#\{(v,w)\in W^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2).
\tag{3}
```

Here the least speed at each rational center $`n/v`$ modulo one wins its interval of length $`2/(Nv)`$. Losing hits are contained in winning intervals at the same center, so almost coverage persists.

Keep a minimal almost-covering prefix in increasing speed order by the [prefix selection](../coupled-mass/shift.md#1-choosing-a-prefix). This minimizes the limiting number of labels divided by $`N`$ over all such prefixes along further subsequences. All the conditions persist, including the approximations to $`S`$. Elect afresh internally on $`W`$. Continue to denote the resulting lists by $`W,S`$.

By extraction, the labels of $`S`$ can be grouped at finitely or countably many pairwise separated steps $`g_i`$ as in [Grid remainder §1](../grid-remainder/README.md#1-the-grid-alternative), up to $`o(N)`$ deletions. We supply details to keep track of the step sizes. Collect the grids in a fixed choice of approximation at each $`\epsilon=1/j`$, enumerate the countably many slots, and assign each label of $`S`$ to its first slot. Take convergent fractions of labels divided by $`N`$ in each slot and in $`S`$. The limiting slot fractions sum to that for $`S`$ by the approximations. Slots of zero limiting density can be omitted with total error $`o(N)`$ after using an increasingly long finite prefix chosen sufficiently slowly. Any remaining fixed slot has step $`\le N^{1/3+o(1)}`$ by the positive fraction and the normalized speed bound.

After further extraction any two fixed steps have either constant ratio or ratio of reduced height tending to infinity. Choose a representative $`g_i`$ from each class of constant ratios. Then each fixed slot of its class eventually lies in

```math
D_{g_i}(C)=\{v:v\le CNg_i,\quad g_i/\gcd(g_i,v)\le C\}
```

for some fixed $`C`$.

For any fixed representatives and slots, all the corresponding hit events and their translates by any finite number of time displacements can be read by marked grid tests. Indeed a label in a slot has form $`v=(a/b)g_i j`$ with $`a,b`$ fixed positive integers and $`j\le C'N`$. At time $`t+h`$ it suffices to test

```math
|N(a j(g_i t+g_i h)-n)|\le b,\qquad b\mid n,
```

using the arbitrary horizontal mark on the indices $`a j`$ and a fixed congruence on the vertical integer. Here $`h`$ may depend on $`N`$. Thus [conditional moments on marked grids](grids.md) give the hypotheses of [the two-time criterion](prices.md) with $`S`$ as the extra list. For the whole of $`S`$, the cost in probability of omissions at any one time is at most twice their fraction of $`N`$. Uniform integrability in the marked result passes the identities to the full tests, first keeping a fixed number of slots and then sending that number to infinity. In particular, at the conditioning time we can test whether any slot hits. No joint conditioning on different times is needed in the criterion.

The criterion gives $`p_N(S)\to0`$. Return now to the original $`S`$ before prefix restriction, or retain only the approximating slots in the prefix. In the latter case group the slots by step class and delete the $`o(N)`$ unassigned labels. These disjoint groups satisfy both tightness assumptions of [Grid remainder Theorem A](../grid-remainder/README.md#1-the-grid-alternative) after extraction of each group density. This follows by approximating the whole list by a fixed finite prefix of slots. The remainder is empty, so one group alone almost covers. For any fixed $`C`$, taking its intersection with $`D_{g_i}(C)`$ costs at most twice the omitted relative size in avoidance, with vanishing limiting upper bound as $`C\to\infty`$. This intersection lies in

```math
\frac{g_i}{(g_i,C!)}[C\,C!\,N].
```

Choose integers $`C\to\infty`$ with $`C\,C!\le T_N`$. This proves (2) on a further subsequence. At each $`N`$ minimize avoidance among all eligible sublists, assigning value one when none exists. The result on every starting subsequence implies the theorem.

## 3. Proof index

* [Conditional moments](grids.md) combines the narrow-window estimates for sparse winners with arbitrary horizontal data on separated grids. It includes phases, repeated steps and any finite collection of translates of chosen hit tests.
* [The two-time criterion](prices.md) isolates the role of the hypotheses on the extra list. Conditional first and second factorial moments at one time restrict the sparse winning mean. At two times, a quadratic inequality for the count of common intervals, departures and arrivals suffices, with one improvement from a partition of the displacement.
* [Arithmetic tests](check.py) verify the endpoint estimates using exact fractions and test the integer inequalities on finite ranges. The arguments for the entire ranges are in the proof.

Run the tests with Python 3.10 or later.

~~~sh
python3 -IB check.py
~~~
