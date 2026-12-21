# Conditioning and restoring the symmetries

[Main results and proof index](README.md)

## 1. A finite event

Fix finitely many transformations in a set $`T`$, each $`g=D_q L_c`$ as in [the transport argument](shifts.md#3-transport-of-the-residual-mark). Use $`S`$ containing their active primes and choose $`L`$ as in (9) there. At the finite stage let $`E_T`$ be the event that $`L`$ misses in **every** transformed sample. We show

```math
\Pr(E_T)\ge e^{-2C|T|}-o(1). \tag{10}
```

First restrict $`L`$ by $`r_p(h)\le K`$ for $`p\in S`$ with $`K`$ fixed, in the notation of that argument. Choose a fixed integer $`d`$ sufficiently divisible that for each $`g\in T`$ and each restricted $`h`$,

```math
m=dqh\in\mathbb Z_{>0},\qquad
\gamma_{g,h}=(dqh\,p^{-b_{p,N}}c_p)_{p\in S}
\in\widehat{\mathbb Z}.
```

The other components of $`\gamma_{g,h}`$ are zero. Such a choice uses the denominators of the finitely many $`q,c_p`$ and $`p^K`$ at each active prime. A hit at the transformed sample occurs exactly when for some $`z\in\mathbb Q`$

```math
m(\beta-z)+\gamma_{g,h}\in d\widehat{\mathbb Z},
  \qquad |Nm(t-z)|\le d.
```

In particular $`mz\in\mathbb Z`$.

Use any fixed period $`D`$ divisible by $`d`$. Subtract the integer $`b`$ representing $`\beta\bmod D`$ in $`[0,D)`$ simultaneously from $`t,\beta,z`$. Then $`t'=t-b`$ is uniform modulo $`D`$ and the hit test is

```math
n=m(z-b)\in\mathbb Z,\qquad
n\equiv\gamma_{g,h}\pmod d,\qquad |N(mt'-n)|\le d.
```

Thus the joint miss is an event as in [Lemma 2](residues.md#1-the-comparison), with slow labels $`m=dqh`$ and radii $`d`$ on the permitted residues and zero elsewhere. Merge repetitions by taking the union of the residues. This slow list is in the required class since each multiplier $`dq`$ is a fixed positive integer. A single pair $`g,h`$ contributes at most $`2/N`$ to the mean, because one residue modulo $`d`$ is allowed and $`d\mid D`$. Hence the total mean is at most $`2C|T|`$, independent of $`K`$. Equation (5) proves (10) for the restricted list. Each omitted label changes the event in probability by at most $`2|T|/N`$ by uniformity of each transformed sample. Increase $`K`$ using (9) to obtain (10).

## 2. First and second moments

Take a joint limit of the bit $`E_T`$, the original $`X_{\mathrm{all}}`$ and all the transformed samples' processes, writing $`E`$ for the limiting event. In particular $`\Pr(E)>0`$. Let $`\mu`$ be the law of $`X`$ conditional on $`E`$. It is absolutely continuous with respect to the law of $`X`$.

We claim that under $`\mu`$ the cluster intensity is $`\eta`$ and the factorial measure is at most $`\eta\otimes\eta`$. It suffices to prove the corresponding statements for the joint cluster process on $`H^0\cup Y`$ with its own intensity, before selecting $`Y`$ and assigning the bit.

Use bounded real intervals and cluster patterns specified by finitely many label bins and capped root counts in a compact speed range, with $`a\in e^{-1}\widehat{\mathbb Z}`$ and $`ea`$ read modulo a fixed integer. The patterns must vanish on the empty root window. As usual use continuity boundaries and take $`e`$ and the modulus large enough by divisibility for all tests in a given finite family. For the restriction of $`L`$ at fixed $`K`$ take the period $`D`$ in §1 to be a multiple both of $`d`$ and the required modulus. The same change of sample there puts the observed roots at

```math
n=ev(z-b)\in\mathbb Z,\qquad ea\equiv -n\pmod D,\qquad
N(ev t'-n)=e x_v s.
```

Here we use $`b`$ as in §1, so $`ev(\beta-b)\equiv0\bmod D`$.

For these tests elect one representative at each center of the observed labels $`ev`$. Its reduced denominator and reduced numerator modulo $`D`$ specify all other eligible labels and numerator residues there. The pattern is therefore a permitted retention rule as in [the compact-window calculation](../poisson-observers/process.md#2-reading-compact-windows). The error intervals depend on the representative but stay bounded. The observed list satisfies (1) by [the scale calculation](scale.md#1-three-parts-of-the-other-list). Multiplication by $`e`$ does not change reduced ratios. It remains faster than the conditioning list by a factor tending to infinity since $`e,d,T`$ are fixed before $`N\to\infty`$.

Lemma 2 gives factorization with the restricted event for first moments and an upper comparison for ordered pairs at distinct centers. For these fixed observed tests their counts are bounded by distinct-center counts for the labels $`ev`$ on the **original** circle, using a fixed enclosing error box independent of $`D,d,K`$. Thus their squares are uniformly integrable by [the distinct-center theorem](../cluster-pairs/README.md#1-the-theorems), with the constant enlargement of $`N`$ if necessary. We may restore $`L`$ by letting $`K`$ increase, using the probability estimate of §1. The counts converge in law with the event by compact grouping, and the products converge in mean in a common realization by uniform integrability. The unconditional pair measure is the product by [the last paragraph of the shift argument](shifts.md#3-transport-of-the-residual-mark).

This proves the two conditional assertions for the indicated count patterns. Countably many such tests generate the cluster mark field on exhausting finite windows. The first moments agree on a generating algebra after refinement. For the second moments use products of two such patterns, refining and adding disjoint cells and exhausting off-diagonal pairs. The monotone class argument gives the comparison of measures. Selecting the cluster marks as claimed proves the assertions under $`\mu`$.

## 3. Stationarity and hits

The law $`\mu`$ is invariant under real translations. Indeed a real displacement of the original sample by $`\Delta/(NA)`$ affects a transformed slow hit at $`h`$ only on a set of probability at most $`2|q\Delta|h/(NA)`$. Summing over $`h\in L,\ g\in T`$ costs $`o(1)`$ by $`\max H^-=o(A)`$. This gives the joint invariance with $`E`$ at the level of the full limit, and the marked projection commutes with translations.

For each $`g\in T`$, on $`E`$ the process $`gX`$ has an ordinary residual hit almost surely. In fact the transformed sample is uniform and $`E_T`$ requires its slow miss. Thus (9) gives a successful finite-window test $`B_W`$ on that sample, up to probability $`o(1)`$, for each fixed $`W`$. This passes to the limit. First restrict the $`Y`$ witnesses to compact speed ranges, with a probability loss at most twice the normalized number outside. Use grouping and null boundaries for these bounded-window tests and then exhaust the speed ranges by tightness.

Now increase $`W`$ through a countable exhaustion of all $`H^0`$ root marks, taking $`d`$ in the definition of $`W`$ along divisibility. Almost surely only finitely many ordinary $`Y`$ hits occur since their expected number is bounded by $`2C`$. A witness avoiding every window must therefore exist whenever each of these decreasing tests succeeds. Its time carries no $`H`$ root at all, as $`H^\pm`$ have disappeared from the scale limit. By [transport of the residual mark](shifts.md#3-transport-of-the-residual-mark), this proves the claim for $`gX`$.

## 4. The invariant law

For each fixed finite support of transformations use this **same conditional law** $`\mu`$ for all its elements. Average the laws of $`gX`$ under $`\mu`$ with the [approximately invariant probability weights](../joint-occupancy/averages.md#2-averaging-over-the-symmetries) on successive finite supports. The couplings and the conditional laws may vary from one support to the next. Each average is supported on the closed support of the law of $`X`$ by absolute continuity and invariance of the unconditional marginal. Each has cluster intensity $`\eta`$, pair upper bound $`\eta\otimes\eta`$, real stationarity and almost sure ordinary residual coverage at zero.

Take a weak limit as in [the passage to a covering law](../joint-occupancy/limits.md). To specify why the weaker pair comparison suffices, on each compact mark window of cluster intensity $`u`$ and an interval of length $`t`$ the cluster count $`C_t`$ in each average satisfies

```math
\mathbb E C_t=tu,\qquad
\mathbb E[C_t(C_t-1)]\le t^2u^2.
```

These bounds give both uniform integrability of the counts and a bound $`O(\delta)`$ on the probability of two different times within $`\delta`$ of each other on a bounded window. Thus the finite-window grouping argument there preserves the first intensity. Truncating products before passage to the limit gives the same upper comparison for pairs. The raw reference bound for the new marks can simply use counting measure on the two bit values times the original raw reference. In particular compact counts give tightness, infinite tags of $`Y`$ remain absent, and every cluster still has a single bit by its unchanged intensity.

As in that passage, the limiting law is invariant under translations, rational dilations and the available prime shears, first for rational parameters and then by continuity on compact tag cuts. [Cluster rigidity](../cluster-rigidity/README.md#1-statement) now forces equality in the pair comparison. Ordinary residual coverage at zero persists by the unchanged first measure and compact-window convergence, since the mean cost outside increasing speed ranges tends to zero. Applying the symmetries gives (3). Fubini and countability give the simultaneous almost-everywhere statement. In a fixed compact speed range each transformed process has only finitely many relevant intervals meeting any bounded time interval almost surely, giving the everywhere statement by closedness.

The intensity gives $`m^\circ\ge1`$ by coverage. Its upper bound was proved in [the scale reduction](scale.md#3-a-bound-using-the-original-winner). This finishes Theorem 1.
