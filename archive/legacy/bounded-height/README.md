# Residue weights and bounded-height Lonely Runner

**AI-assisted preprints for independent review, 16 December 2026.** These arguments have been checked in writing and in part by exact computation. None of the results in this directory has a Lean proof here. The general Lonely Runner Conjecture remains open in this work.

Let $`N`$ include the stationary observer. For a list $`V`$ of $`N-1`$ distinct positive integer speeds the goal is a common time $`t`$ at which every $`\|vt\|\ge1/N`$, where the double bars denote distance to the nearest integer.

## Results

* [Stability at height 2.001 times the runner count](height-mill/). An almost cover of at most $`N`$ speeds through this height with $`o(N)`$ arbitrary outliers differs by $`o(N)`$ terms from one of the two standard progressions. For all sufficiently large $`N`$ the usual clearance bound follows, also for translated and dilated progressions with a sufficiently small fraction of exceptions.
* [An explicit height above twice the runner count](height-gap/). At $`(2+10^{-10})N`$, every almost cover of at most $`N`$ speeds with $`o(N)`$ arbitrary exceptions differs in $`o(N)`$ terms from the first $`N-1`$ integers or their doubles. This also gives ordinary clearance for sufficiently large $`N`$ with a translated, dilated progression and a positive fraction of exceptions.
* [A count of multiples of five](../count-five/). At height $`7N/3`$ with $`o(N)`$ outliers, an almost cover with at least $`N/5-o(N)`$ multiples of five is close to one of the two standard progressions. This gives eventual clearance for $`N-1`$ speeds. A second test counts multiples of five and of seven together.
* [Speed counts forced by gaps below twice the runner count](below-two/). At height $`7N/3`$ an almost cover must contain more than $`14N/15`$ speeds remaining after deletion of all speeds above $`2N`$ that are prime to six. A second count within $`(5N/3,2N)`$ gives further cases of eventual clearance. Both statements allow arbitrary residue digits.
* [Replacements and translated progressions](replacement.md). For some absolute $`\eta>0`$ and all sufficiently large $`N`$, the target holds if all but $`\eta N`$ speeds lie in $`h+g\{0,\ldots,\lfloor(2+\eta)N\rfloor\}`$ for any integers $`h\ge0`$, $`g\ge1`$. The outliers are unrestricted. In the case of equality there is a rigid matching of missing speeds with their multiples. The proof uses the stability theorem of [Dumitru and Nacu](https://hexagonmath.org/pdf/2612.01658v1#page=2) and develops the inverse-residue method of [Alvarez](https://github.com/Gusanidas/lonely-runner-classification).
* [Free denominators](branching.md). At any fixed height $`CN`$, one integer $`q`$ dividing no speed is enough if $`\varphi(q)/q`$ is sufficiently close to one and $`q`$ is sufficiently close to $`2N`$ on either side or to $`N`$ from above. The tolerances depend only on $`C`$.
* [Counting the entire upper interval](rows.md). At height $`7N/3`$, if the measure of times when every runner clears $`1/N`$ strictly tends to zero, a missing denominator above $`2N`$ costs at least the mass of **all** the appropriate speeds above $`2N`$, with an additional contribution from just below $`2N`$. See Theorem A for the quantifiers and the precise inequality.
* [From residues to runners](application.md). We prove stability at height $`7N/3`$ under a hypothesis about the limiting speed density, and hence the target for $`N-1`$ speeds. At primes from five up, the density can use the entire residue **modulo 25** or the entire residue **modulo 35**, and divisibility by each remaining prime. These are two separate cases. Full dependence on the real position, the $`2`$-adic and $`3`$-adic labels and the extra Fourier coordinates is allowed, as are $`o(N)`$ unrestricted outliers.
* [Modulo 25](order25/) and [modulo 35](order35/). Two finite theorems supply the weights for that application. The first handles carries between digits. The second handles the interaction of two distinct primes. Each proof includes a CPU checker using integer arithmetic.
* [Every modulus prime to 210](large-primes/). The two balancing estimates hold for **all** products of arbitrary powers of primes from eleven up. In the runner application this allows unrestricted joint dependence on all the corresponding prime coordinates. The coordinates at five and seven may enter via divisibility. This is a separate case from the results modulo 25 and 35.
* [Counting on both sides of twice the runner count](reflection/). At height $`7N/3`$ the stability and eventual clearance conclusions hold when the limiting speed density depends on the coordinate at five only through divisibility by five. All other labels may enter jointly without restriction, including all digits at seven. The proof combines a count below $`2N`$ with reflection in the count above it. It bypasses the finite question for powers of seven.
* [Counting three intervals](three-intervals/). At height $`7N/3`$ both the stability and eventual clearance conclusions hold if primes from eleven up enter the limiting density only through divisibility. This allows arbitrary joint dependence on the full coordinates at two, three, five and seven. The proof uses a column count near $`N`$, a saving on the other side of $`2N`$ and the [sharp weight above four fifths](five-matches/).
* [Powers of seven](seven-powers/). The two finite estimates hold for every $`7^j`$ by a sharp progression bound and an integer certificate. This result concerns a single prime. The reflection argument above handles simultaneous dependence across primes for the runner application.
* [Including one factor of seven](with-seven/). Both estimates also hold for every modulus $`7m`$ with $`\gcd(m,210)=1`$. This allows the density to use its entire residue modulo seven in addition to the data above. The proof allocates different ranges of the missing fraction to different primes. Run `python3 -IB check.py` in that directory to check the allocation and potentials.

The [verification workflow](../../../.github/workflows/verify.yml) checks the 183 large-prime tables, the 66 tables and 21 laws for the extension at seven, the progression certificate for powers of seven, all 1,020 reflection tables, the 49 count tables at five, the match certificate and the progression arguments in parallel. A manual run of the same workflow also replays the longer computations modulo 25 and 35 and the longer count and coupled rounding tests, including those for the averaging theorem at five. These programs check finite parts of the arguments. They do not certify the mathematical reductions.

The last step of the [application](application.md) gives a sufficient condition to drop the hypothesis on limiting densities. It is the finite question below, along a sequence of moduli. The known cases do not give such a sequence. Even a proof of that condition would leave the problem above height $`7N/3`$.

**The [uniform average on powers of five](five-tiers/#averaging) now holds for arbitrary choices at all ranks**, with $`b_\delta=2\delta/3`$. The proof uses [dyadic windows](five-tiers/), [balanced omissions](five-balanced/) and the [sharp mass above seven tenths](five-tenths/). The new integer certificates check ten families of local inequalities. The exact integral of the gain exceeds the worst possible deficit by $`48926/27857878125`$. An analogous averaging theorem holds on [all powers of seven](seven-powers/). These two families separately do not give the simultaneous divisibility in Conjecture F.

On every power of five, [progressions and cyclotomic descent](five-progressions/) give mass $`4/15`$ on the multiples of five for density above $`78/125`$ if all five classes occur. The proof uses [nested residue grids](five-progressions/cells/). [Rounding residue counts](five-counts/) gives the same conclusion above $`17/25`$ with no class condition. [Tracking matches across steps](five-matches/) gives the best possible guarantee above $`18/25`$, including the jump from $`3/11`$ to $`1/3`$ immediately above $`4/5`$. [Coupled rounding](five-paired/) gives mass $`7/27`$ above $`16/25`$ without any class condition. The combined estimates give [uniform averaging for a class of families](five-paired/#8-uniform-averaging). [Four unit sums](five-four/) give a second [averaging criterion](five-four/#averaging) using support only in the middle range of ranks. With a missing nonzero class, [seven-point windows](five-quarter/windows/) complete a [sharp threshold at three fifths](five-quarter/), and [tracking a matching through right steps](five-ring/) gives mass $`4/15`$ above $`33/50`$. Together they give [uniform averaging](five-quarter/#averaging) if at most $`73489/371250`$ of the ranks have no unit, or under a condition on just two intervals of ranks.

## A finite question

Take $`m`$ coprime to six and write $`G=\mathbb Z/m`$. For each nonempty $`E\subseteq G`$ consider laws $`w`$ on $`G`$ invariant under multiplication by 2 and 3. For $`A,B\subseteq G`$ use the pairs

```math
a\in A,\quad b\in B,\quad a+b\in E,\quad \gcd(a,b,m)=1.
```

Write $`D`$ for their differences $`b-a`$ and $`U`$ for their doubles $`2a`$. Use fourteen indices $`i=0,\ldots,13`$. In indices below 4 or at least 11 enlarge $`U`$ to $`2A`$. Put $`L(A,B)=w(A)+w(B)-1`$.

Call $`w`$ feasible at $`E`$ if there is a nonnegative table $`P_i(A,B)\ge L(A,B)`$ with the following inequalities.

* At $`i\ge12`$, $`P_i(A,B)\le w(D)`$.
* At $`i<7`$ let $`j=2i`$ or $`2i+1`$ and take $`A'\subseteq U^c,B'\subseteq D^c`$.
* At $`i\ge7`$ let $`j=26-2i`$ or $`27-2i`$ and take $`A'\subseteq D^c,B'\subseteq U^c`$.

In both transition rules require

```math
P_i(A,B)\le P_j(A',B')-L(A',B').
```

Including extra transitions from terminal indices makes the test stronger. Feasibility is a rational linear system. Increasing $`E`$ preserves feasibility. For fixed $`w`$, the least possible values come from the maximum of zero and sums of $`L`$ along paths ending at each state. A positive cycle obstructs feasibility. Without one it suffices to take paths without repeated states, then check the terminal bounds.

**Conjecture F.** Along some sequence $`m\to\infty`$ eventually divisible by every fixed integer prime to six, the following holds. Choose arbitrary $`E_1,\ldots,E_m`$ of cardinalities $`1,\ldots,m`$ respectively. There exist laws $`w_k`$ feasible at $`E_k`$ such that

1. $`m^{-1}\sum_k w_k`$ is uniform on $`G`$.
2. For each fixed $`0<\delta<1`$, there is a constant $`b_\delta>0`$ independent of the family and of large $`m`$ with

```math
\frac1m\sum_{k>(1-\delta)m}
w_k\{r:1-\prod_{p\mid (r,m)}(1-1/p)<\delta\}\ \ge\ b_\delta.
```

The sets at different ranks can be chosen independently. This matters since gaps can move to different labels as their total number increases. For the first clause alone an equivalent form by convex separation is

```math
\frac1m\sum_{k=1}^m\ \min_{|E|=k}\ \max_{w\ \mathrm{feasible\ at}\ E}
\mathbb E_w f \ \ge\ \mathbb E_{\mathrm{uniform}} f
```

for every real $`f`$ on $`G`$, provided each system is nonempty. Indeed a finite Minkowski sum of the projected polytopes is compact and convex. Any failure gives a separating price vector. The variables $`w`$ are bounded and feasibility is the projection of a polyhedron.

## Finite theorems and checks

At each of $`m=25,35`$ the uniform average exists for every family. Moreover every law in the construction gives mass at least $`2/3`$ to units for $`m=25`$ and at least $`12/25`$ for $`m=35`$. Thus the second inequality holds at these moduli with $`b_\delta=12\delta/25`$.

For the two full replays, start in this directory and run

```sh
(cd order25 && python3 -IB check.py --workers 3)
(cd order35 && bash check.sh)
```

The first check covers 186 tables. The second covers six large projections, 200 laws on lines, and the separation argument for all prices. Run [the row tests](check_rows.py), [the replacement tests](check_dense.py) and [the branching tests](check_bounded_height.py) with Python 3 and assertions enabled. They test finite estimates and examples. The limiting arguments require mathematical review.

Code in this directory is covered by the [repository's code license](../../../LICENSE). The written mathematics is excluded from that license.
