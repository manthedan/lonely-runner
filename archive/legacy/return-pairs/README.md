# Reduced pair heights in every Lonely Runner almost cover

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose at almost every time some runner is within $`1/N`$ of the starting point. We prove that a positive fraction of all pairs of speeds have numerator and denominator below $`N^{2.702}`$ after reducing their ratio. There is no upper bound on the speeds and no additive energy hypothesis.

A consequence is a lower bound by a fixed power of $`N`$ for the fourth moment of the number of runners near the start. The proof combines a decomposition by arithmetic progressions, estimates for returns at several times and a finite certificate checked with integer arithmetic.

## 1. Statement

Let $`V`$ be a set of at most $`N`$ distinct positive integers. Use a uniform time $`\theta`$ modulo one, and write

```math
X_N(\theta)=\#\{v\in V:\|v\theta\|\le1/N\},\qquad
p_N(V)=\Pr(X_N=0),\qquad H(v,w)=\frac{\max(v,w)}{\gcd(v,w)}.
```

Here $`\|\cdot\|`$ denotes distance to the nearest integer. The count $`X_N`$ includes all speeds that hit, even when they give the same rational center.

**Theorem.** There exist constants $`c,\eta,C>0`$ such that for all sufficiently large $`N`$, if $`p_N(V)<c`$ then

```math
\boxed{\displaystyle
  \#\{(v,w)\in V^2:v\ne w,\ H(v,w)\le N^{2.702-\eta}\}\ge cN^2.} \tag{1}
```

Also, for some positive integer $`g`$,

```math
\#\{v\in V:g\mid v,\ v/g\le N^{2.702-\eta}\}
  \ge N\exp\left(-C\frac{\log N}{\log\log N}\right). \tag{2}
```

**Consequences.** Put $`L=\lfloor N^{2.702-\eta}\rfloor`$, decreasing $`\eta`$ if necessary so that $`L\ge N`$. Whenever $`\|g\theta\|\le1/(NL)`$ every speed in (2) hits at once. This event has probability $`2/(NL)`$. For each fixed real $`q>0`$ it follows that

```math
\mathbb E X_N^q\ge N^{q-3.702+\eta-o(1)},\qquad
\mathbb E X_N^4\ge N^{0.298+\eta/2}
```

for all sufficiently large $`N`$.

For every fixed integer $`k\ge4`$, each $`k`$-tuple of speeds in (2) has a nonzero integer relation with coefficients of magnitude at most $`\lceil(2kL)^{1/(k-1)}\rceil`$. Indeed put $`B`$ equal to this bound and form the $`(B+1)^k`$ sums of the quotients $`v/g`$ with coefficients in $`\{0,\ldots,B\}`$. There are at most $`kBL+1`$ possible values. Subtract two representations of the same sum. In particular at least $`N^{k-o(1)}`$ ordered tuples of distinct speeds have such a relation. Zero coefficients are allowed.

The [grid inverse theorem](../grid-inverse/README.md#the-equivalence) identifies the stronger target of $`N^{1-o(1)}`$ speeds on a grid of length $`N^{1+o(1)}`$ with a third moment of order $`N^{1-o(1)}`$. This target remains open. The argument gives no positive lower bound on the fraction of speeds in (2) independent of $`N`$. The Lonely Runner Conjecture remains open.

## 2. Reduction

Write $`B_0=2.702`$. We will rule out sequences with

```math
V\subset[1,N^A],\qquad p_N(V)\to0,\qquad
\#\{(v,w)\in V^2:H(v,w)<N^{B_0-\epsilon_N}\}=o(N^2) \tag{3}
```

for fixed $`A`$ and some $`\epsilon_N\to0`$. The [threshold calculation](threshold.md) gives the earlier moment estimates used below at this exponent.

To see sufficiency, suppose the theorem fails. For increasing integers $`j`$ take arbitrarily large counterexamples with $`c=\eta=1/j`$ and $`C=j`$, choosing $`N`$ strictly increasing. By [fixed height](../fixed-height/README.md) some sublists still have avoidance tending to zero and, after dividing by their own gcd, have speeds at most $`N^A`$ for one absolute $`A`$. This normalization preserves avoidance by invariance of uniform measure and preserves pair heights.

If the last bound of (3) with $`\epsilon_N=1/j`$ fails on the normalized sublists, pass to a subsequence where at least $`\delta N^2`$ ordered pairs have height below the cutoff for some fixed $`\delta>0`$. After removing the diagonal, this gives (1) in the original list for large $`j`$. Some normalized speed $`v`$ has at least $`\delta N/2`$ partners. Group them by $`\gcd(v,w)`$, a divisor of $`v`$. There are at most $`\exp(O_A(\log N/\log\log N))`$ groups by the divisor bound. For an elementary proof, factors at primes up to $`\sqrt{\log N}`$ contribute at most $`(1+A\log N/\log 2)^{\sqrt{\log N}}`$ to the divisor count. Above this threshold the sum of prime exponents is at most $`2A\log N/\log\log N`$. Their contribution is bounded by two to that power. Taking the largest group and restoring the common factor of the sublist gives (2) as well for large $`j`$, a contradiction. Thus we have (3).

Under (3) keep a minimal almost covering prefix in order of increasing speed, using the original $`N`$. As in [the prefix argument](../coupled-mass/shift.md#1-choosing-a-prefix) minimize the limiting prefix size divided by $`N`$ over further subsequences, by diagonal selection. This preserves (3).

## 3. The covering argument

Use [the progression decomposition and mergers](../rank-cutoff/README.md#2-reduction-and-progression-classes) on this prefix. There is a sparse list $`W`$ of additive energy $`o(N^3)`$. The rest is a union of progression parts grouped into structural classes, with finite approximations omitting arbitrarily small limiting proportions. The selected speeds within a progression may be arbitrary.

At each rational center $`n/v`$ retain the interval of the least speed giving the center, electing within $`W`$ and within each structural class separately. This preserves the union. At uniform time let $`X`$ count the sparse winning hits and $`T`$ the sum of the structural winning counts. Use joint limiting laws as in [the two-time setting](barrier.md#1-variables). Write $`m=\mathbb E X`$, $`t=\mathbb E T`$, $`\Delta=2-m-t`$. We have

```math
X+T\ge1,\qquad m\ge1,\qquad t\ge5/9,\qquad \Delta\ge0,\qquad
\mathbb E[X(X-1)(X-2)]\le (2-t)^3-6(m-1)\Delta. \tag{4}
```

These are the [prefix bounds](../fiber-mean/README.md#3-proof), used before the additional conditional identities in that proof. For instance, the right side of the cubic is

```math
m^3+\Delta\big(3+3(m-1)^2+3m\Delta+\Delta^2\big).
```

The mean $`t`$ is at least the mean from a single election across the structural union.

The [line probability law](../line-probabilities/README.md#2-the-law) gives a random decreasing sequence $`Z=(p_i)`$ of conditional hit probabilities on lines. Given $`Z`$, the count $`T`$ is the sum of indicators of these probabilities, with independence on any three distinct lines. Observing any two indicators leaves the conditional first moment of $`X`$ equal to $`m`$. We also have

```math
\mathbb E[(X)_2\mid Z]=m^2,\qquad \mathbb E[(X)_2T]=m^2t,
  \qquad (x)_j=x(x-1)\cdots(x-j+1).
```

The second identity here is unconditional. We do not need to condition the second moment of $`X`$ on any line indicator.

For intuition, look at a time covered by just one interval. If we move beyond its endpoint, a replacement has to arrive. Testing only at the final displacement allows a replacement arriving quite late. Instead insert a partition and test at the **first partition point by which all original intervals have left**. Almost coverage is enough since we pass to the limit at each fixed partition size.

More precisely choose [one displacement at finite size](global.md#1-choosing-one-displacement) for which the limiting sparse and structural departure means $`b,u`$ satisfy

```math
s=b+u=1/5-b,\qquad 0\le b\le1/10.
```

Write $`H,B,C`$ for sparse intervals containing both times, just the original time and just the displaced time, respectively. Use $`D,E,F`$ for the analogous structural counts. By [the six-count law](barrier.md#1-variables), all factorial moments up to degree two and the mixed ones of degree three are products of the corresponding means. Here a mixed moment involves both lists. We use two more restrictions on these counts.

* The [last departure of the full list](mesh.md) gives $`\Pr(H+D=0)\le s^2/2`$. Indeed, a departure on the last step must coincide with an arrival by that time. With steps of equal departure mean the resulting pair bounds sum to a Riemann sum for $`\int_0^s x\,dx`$.
* On $`T=0`$ use the [last sparse departure](last.md) in both directions. The [opposite shifts](barrier.md#3-opposite-shifts-and-a-local-estimate) restrict how a replacement can arrive on the line of highest probability. A structural arrival that leaves again before the final displacement still requires [coverage at that second endpoint](end.md). Together these give (12) in the pricing argument, with sparse coefficients $`1,2/3,1/2`$ for caps $`1,2,\infty`$ and structural coefficients $`1/2,17/25`$ for multipliers $`7/5,11/5`$.

We finish by [taking linear combinations of the inequalities](price.md). A score on $`(X,T)`$ has its mean bounded below by the two-time inequality (13). Subtract this score from $`(X)_3`$, add a multiple of $`(X)_2T`$ and add a cost $`J(T)`$ whose expectation is bounded above by [counting occupied lines and independent triples](../projective-tail/README.md). Inequalities (16) and (17) bound the conditional expectation of this expression from below, up to the structural costs just described. Taking expectations, using the line probability identities (10), gives a lower bound on $`\mathbb E(X)_3`$ equal to the left side of (18) with $`\delta=0`$.

The [certificate](certificate.txt) supplies these inequalities throughout the parameter range in (4), with the two additional parameters $`b\in[0,1/10]`$ and $`d=\mathbb E\sum_i p_i^2\in[0,t]`$. The lower bound is strictly greater than the upper bound in (4). This contradiction rules out (3) and proves the theorem.

## 4. Exact checks

Use a C++17 compiler supporting signed 128-bit integers, such as GCC on x86-64, and Python 3.10 or later with assertions enabled. Run all three commands and their compilation steps from this directory.

```sh
g++ -O3 -std=c++17 check_integer.cpp -o check_integer
./check_integer
g++ -O3 -std=c++17 check_profiles.cpp -o check_profiles
./check_profiles
python3 -IB check_global.py
```

The [integer format](schema.md) specifies one common certificate. Its SHA-256 digest is `2495407a400ca331b8bbe8a9c474f8207483fbd953f3a7302aab36f376b84575`. No optimization software is needed to check it.

1. The [integer argument](integer.md) and [its checker](check_integer.cpp) verify (13), (15) and (16) by finite differences. There are 11,242,517 differences at the two endpoints and 34,268,827 in the local inequalities.
2. The [profile argument](profiles.md) and [its checker](check_profiles.cpp) verify (17) over all decreasing probability sequences with finite sum. There are 16,741 local selectors across 319 boxes. Our run used 83,928 profile rectangles. Floating-point calculations can guide the search. All acceptance tests use rigorous bounds.
3. The [global argument](global.md) and [its checker](check_global.py) verify (18) on the boxes and check their coverage. The smallest certified lower bound on the margin, rounded down to a multiple of $`10^{-10}`$, was $`0.0000899851`$.

The margin concerns the moment inequality. It does not give numerical values for $`c,\eta`$ in the theorem.
