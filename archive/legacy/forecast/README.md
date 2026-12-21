# Predicting ordinary returns from a small part of the speed list

**AI-assisted preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For speeds at a common start, suppose the bad intervals of radius $`1/N`$ in phase cover almost the entire circle. Either many speeds lie on a short grid, or a small sublist can predict a return of the other speeds with arbitrarily high confidence. The rule uses observations strictly before its decision and receives no candidate time or prospective mark. The frequency of prediction stays bounded below as the observation fraction and the allowed error both decrease.

## 1. Finite theorem

Let $`V`$ be a set of at most $`N`$ distinct positive integers and put

```math
p_N(V)=\big|\{t\in\mathbb R/\mathbb Z:\|vt\|>1/N
\text{ for all }v\in V\}\big|
```

with normalized length. Fix an observation fraction $`0<t_0\le1`$, a failure tolerance $`0<\epsilon<1`$, an accuracy $`\delta>0`$ and a scale threshold $`H_0>0`$.

**Theorem.** There is $`K\ge2`$ such that for $`N\ge K`$ and $`p_N(V)<1/K`$ at least one of the following holds.

* Some $`g\{1,\ldots,KN\}`$, with $`g`$ a positive integer, contains at least $`N/K`$ speeds of $`V`$.
* At a scale $`B\ge H_0N`$ there is a deterministic sublist $`U\subset V`$ of size at most $`t_0 N`$ and a finite rule of complexity at most $`K`$, using only earlier observations of $`U`$, with

```math
\Pr(\text{issue})>1/2000,\qquad
\Pr(\text{success}\mid\text{issue})>1-\epsilon.
```

Here is the rule's experiment, given in detail in [the finite construction](forecast.md#1-the-experiment) and [the sublist theorem](strict-sparse.md#6-a-finite-forecast-using-only-a-sparse-sublist). Choose a positive integer $`d`$ and a compact interval $`J\subset(0,\infty)`$ with rational endpoints. Draw $`T`$ uniformly on $`[0,d)`$. At each rational center $`u`$ of at least one observation record a point at

```math
s=NB(T-u)
```

with one entry $`(x,-dvu\bmod d^2)`$ for each $`v\in U`$ such that $`x=v/B\in J`$ and $`dvu\in\mathbb Z`$. Combine all entries at that center, bin speeds at rational cuts, keep residues separate and cap multiplicities.

At finitely many increasing rational offsets $`q`$, a Boolean function can use capped counts of each resulting mark on finitely many bounded rational intervals ending strictly below $`q`$. It may issue once or abstain. Success at $`q`$ requires some $`v\in V\setminus U`$ and $`u\in\mathbb Q`$ satisfying

```math
vu\in\mathbb Z,\qquad x=v/B\in J,\qquad |s|\le 1/x,\qquad 0<s-q<\delta/x.
```

Thus a successful prediction identifies a later ordinary center whose bad interval contains the sampled time, to within $`\delta`$ times that interval's radius. The orientation of the $`s`$ coordinate agrees with [Return history](../return-history/README.md). With independent sampling of the scoring list the conditional success probability is at most $`\delta`$ by the first moment bound.

The bound $`K`$ controls the modulus, count caps, numbers of speed bins, time intervals and offsets, and all absolute rational numerators and positive denominators. It can depend on all four parameters, and the proof gives no effective size estimate.

This is a necessary condition for almost coverage. It leaves open whether such predictions imply a dense short grid, and does not establish the lonely runner conjecture.

## 2. Probability statements behind the forecast

The arithmetic input comes from the [limit of all simultaneous returns](../return-history/README.md#3-a-limit-with-all-the-simultaneous-returns) and the [exact pair measure](../cluster-pairs/README.md#1-the-theorems). In the limit, a point records one time and the multiset of its roots. Several roots may occur at the same time. The process $`X`$ is stationary and carries a rational dilation action. Its second factorial moment measure is exactly the product of its intensity with itself. Full assumptions are in [the model](splitting.md#1-the-process-and-the-result) and [the pair hypothesis](predictable.md#1-statement).

The predictable compensator $`A`$ records expected counts given the preceding observations, in the sense of integration against predictable tests. We obtain three conclusions.

1. [Orthogonality](predictable.md) shows that any deterministic window's compensator mass is uncorrelated with every square integrable compensated integral. The proof uses a one-sided exponential inequality against the actual point counts, a prime-ratio average and the simultaneous dilation of any possible covariance.
2. [Suppression](suppress.md) and [certain hits](forced.md) use this identity to remove all hits of predictable probability less than one up to a cumulative cutoff. A window covered on a shift-invariant event must then have a predictable atom of probability one with positive probability. For the ordinary window the conditional expected number of these atoms is at least one.
3. [Mixed compensation](mixed.md) and [sampling the strict past](strict-sparse.md) recover the entire compensator predictably after independently keeping any fixed positive fraction of the individual roots. Announcing one such atom gives the finite forecast. [The finite construction](forecast.md) explains the passage to bounded observations and [the sublist proof](strict-sparse.md#6-a-finite-forecast-using-only-a-sparse-sublist) fixes the speed sublist deterministically.

## 3. Further conclusions

[Partial disclosure](disclosure.md) reveals roots in a separate independent random order. Conditional on the spatial tail of $`X`$ the process then has independent increments in real time. Its conditional law is a Poisson process off its time atoms and independent marked Bernoulli choices at the atoms. Every positive-rate sample recovers this tail. [Two-sided observations](tail-forecast.md) give a corresponding forecast with issue probability greater than $`1/20`$ and a target outside every observed time interval. The spatial tail uses complements of bounded time and finite mark windows. The proof does not identify it with the remote past.

[The full reduced configuration](splitting.md) also gives a decomposition into a conditionally Poisson part and a part distinguishable from an independent configuration, without the exact pair assumption. The proof of the finite theorem uses only the setup, change of variables and prime calculation in its first three sections.

## 4. External probability inputs and finite checks

The proofs use the existence and uniqueness of the predictable compensator as in [Cohen, Theorem 1](https://people.maths.ox.ac.uk/cohens/papers/jumpMRT.pdf#page=3) and announcement of predictable stopping times as in [Siorpaes, Corollary 2.1](https://emis.de/ft/42109#page=3). The relevant integral bounds and change of density are proved in the chapters above.

Run the following finite checks with Python 3.10 or later and assertions enabled.

```sh
for f in check_*.py
do
    echo "$f"
    python3 -IB "$f" || exit 1
done
```

These computations test finite identities, including repeated roots, the binomial mark transform, predictable jump weights and the finite experiment. They do not certify the limiting arguments.
