# Lonely Runner and normal coverings

## Lonely Runner bounds

| Result | Statement | Status |
| --- | --- | --- |
| [Lonely Runner, 2% gain](#a-two-percent-gain-in-the-lonely-runner-problem) | A two-percent gain over the elementary distance bound for integer velocities | [Verified in Lean 4](docs/verification.md) |
| [Lonely Runner, 5.5% gain](gain55-preprint/) · [PDF](gain55-preprint/gain55.pdf) | For $`n\ge2`$ distinct positive integer speeds, simultaneous clearance from a stationary observer exceeds $`0.5275/n`$ for more than $`10^{-14}`$ of a unit period. | Computational preprint for independent review. [Lean](gain55-preprint/lean/) covers $`2\le n\le 8`$ and selected steps of the general argument. |
| [A majority at one speed scale](scale-mass/) | If the intervals of radius $`1/N`$ in phase almost cover the circle, then a positive fraction of the speeds lie on a short grid $`g\{1,\ldots,\lfloor CN\rfloor\}`$ or more than $`53N/100`$ lie in one range $`[B,CB]`$. The second conclusion counts only the longest interval at each center. | Preprint for independent review with [finite checks](scale-mass/check.py) |
| [Recognizing returns from a finite history](return-history/) | For almost covers outside the short-grid case, a test given a candidate return and a finite history recognizes over half the expected interval weight in a context of probability at least $`1/12`$. It accepts arbitrarily little expected weight with an independent history. | Preprint for independent review with a [conditional Poisson decomposition](return-history/clusters.md) |
| [Short relations on three speeds](short-relations/) | In an almost cover, a positive fraction of the speeds $`x`$ each admit linearly many disjoint pairs $`(y,z)`$ with $`ax+by+cz=0`$ for nonzero integer coefficients of size $`O(N)`$. | Preprint with [overlap estimates](short-relations/moments.md), [phase comparison](short-relations/phases.md) and [finite checks](short-relations/check.py) |
| [A bounded set of speeds controls many others](short-span/) | In an almost cover, at least $`cN`$ speeds are rational combinations of a bounded number of speeds from the list. The coefficients have polynomial height even if the speeds are arbitrarily large. | Preprint with a [weighted inverse theorem](short-span/#1-an-inverse-theorem-for-weighted-relations) using two pair bounds |
| [Translated progressions](bounded-height/replacement.md) | With $`N`$ runners including the observer, the conjectured $`1/N`$ holds for all large $`N`$ if all but $`\eta N`$ positive speeds lie in $`h+g\{0,\dots,L\}`$ with $`h\ge0`$, $`g\ge1`$ and $`L\le(2+\eta)N`$, for an absolute $`\eta>0`$. The outliers can be arbitrarily large. | Preprint using [Dumitru and Nacu's stability theorem](https://hexagonmath.org/pdf/2612.01658v1#page=2) |
| [Free denominators](bounded-height/branching.md) | At fixed height $`CN`$, one denominator near $`2N`$ or just above $`N`$ can certify the target if it divides no speed and its totient ratio is sufficiently close to one. | Written proof for independent review |
| [Residue weights](bounded-height/) | Stability at height $`7N/3`$ under a hypothesis on the limiting speed density. The finite proofs allow full dependence modulo 25 or 35, respectively. The extension to unrestricted densities is open. | [Modulo 25](bounded-height/order25/) · [Modulo 35](bounded-height/order35/) · [Reduction](bounded-height/application.md) |
| [All prime factors at least eleven](bounded-height/large-primes/) | The finite weighting argument works for every modulus coprime to $`210`$. At height $`7N/3`$ this removes all residue restrictions except at five and seven, where the limiting density may use divisibility. | Computational preprint with [183 checked tables](bounded-height/large-primes/check.py) and a [second verification](bounded-height/large-primes/reverse.py) |
| [Counting on both sides of twice the runner count](bounded-height/reflection/) | At height $`7N/3`$, only the restriction at five remains. The limiting speed density may depend on divisibility by five and on every other coordinate without restriction. This gives eventual $`1/N`$ clearance for $`N-1`$ speeds under that hypothesis. | Computational preprint with [1,020 exact table checks](bounded-height/reflection/check.py) |
| [All digits at five and seven](bounded-height/three-intervals/) | At height $`7N/3`$, simultaneous unrestricted dependence at two, three, five and seven suffices if the limiting density uses only divisibility at larger primes. | [Three intervals](bounded-height/three-intervals/#3-lower-and-positive-tests) · [78 rational systems](bounded-height/three-intervals/check.py) |
| [Uniform averaging on every power of five](bounded-height/five-tiers/#averaging) | In the finite weighting question both conclusions hold for every $`5^j`$, even with independent sets of sums at each rank. Every law in the construction gives at least $`2/3`$ of its mass to units. The case of several primes together remains open. | [Dyadic windows](bounded-height/five-tiers/) · [Balanced omissions](bounded-height/five-balanced/) · [Sharp bound above seven tenths](bounded-height/five-tenths/) |
| [Progressions on powers of five](bounded-height/five-progressions/) | When all five residue classes occur and the allowed sums have density above $`78/125`$, the mass $`4/15`$ on multiples of five is feasible. | [Grid rigidity](bounded-height/five-progressions/cells/) · [Six-term test](bounded-height/five-progressions/six/) · [Cyclotomic descent](bounded-height/five-progressions/descent/) |
| [Counting on powers of five](bounded-height/five-counts/) | Without any class assumption the same mass works above density $`17/25`$. | [Rounding and transfer](bounded-height/five-counts/#2-two-rounding-rules) · [38 integer tables](bounded-height/five-counts/check.py) |
| [Coupled rounding at five](bounded-height/five-paired/) | A mass of $`7/27`$ works above density $`16/25`$. The laws can average to uniform if at most $`1393/7425`$ of the ranks contain only multiples of five. | [Averaging](bounded-height/five-paired/#8-uniform-averaging) · [Exact replay](bounded-height/five-paired/check.py) |
| [Four unit sums](bounded-height/five-four/) | Two four-term patterns give mass $`1/4`$ above $`50.2\%`$ of the units when all four nonzero classes occur. Uniform averaging follows if that class condition holds for $`376/625<x\le17/25`$. | [Order 125](bounded-height/five-four/order125.md) · [Moments and spectrum](bounded-height/five-four/moments/) · [Lower example](bounded-height/five-four/#near-the-half-density-threshold) |
| [A sharp threshold with a missing class](bounded-height/five-quarter/) | With a missing nonzero class, mass $`1/4`$ works above density $`3/5`$ and mass $`4/15`$ above $`33/50`$. Uniform averaging follows for $`r\le73489/371250`$, where $`r`$ is the fraction of ranks with no unit. | [Seven-point windows](bounded-height/five-quarter/windows/) · [Matching on right steps](bounded-height/five-ring/) · [Endpoint and averaging](bounded-height/five-quarter/#sharpness-at-three-fifths) |
| [Sharp jump at four fifths](bounded-height/five-matches/) | On every power of five the best guaranteed mass is $`3/11`$ for $`18/25<x\le4/5`$ and $`1/3`$ for $`x>4/5`$. | [Averaging bound](bounded-height/five-matches/#6-what-this-buys-across-ranks) · [Integer certificate](bounded-height/five-matches/check.py) |
| [Five sums in progression](bounded-height/seven-powers/) | More than two thirds of the units modulo $`7^j`$ force five terms in arithmetic progression with unit step. This sharp threshold gives a solution of the finite weighting question for every power of seven. | Computational preprint with [integer certificate](bounded-height/seven-powers/check.py) |
| [Adding a factor of seven](bounded-height/with-seven/) | At height $`7N/3`$ the residue argument permits the full residue modulo seven together with all digits at larger primes. At five it still requires dependence only on divisibility. | Preprint with [exact allocation and table checks](bounded-height/with-seven/check.py) |

## Gaps under Poisson correlations

| Result | Statement | Status |
| --- | --- | --- |
| [How small can the largest gaps be?](poisson-gaps/) | With mean gap one the least limsup gap for Poisson pairs lies between $`1.51004`$ and $`19/12`$. For pairs and triples together it lies strictly between $`50/23`$ and $`14/5`$. The optimum is computable and attained at every finite order. | [Computational preprint](poisson-gaps/#results) · [Finite checks](poisson-gaps/#replay) · [Applications to difference sets and runners](poisson-gaps/applications.md) |

## Normal covering numbers

The normal covering number $`\gamma(G)`$ is the minimum number of proper subgroups whose conjugates cover $`G`$. These papers are written arguments for independent review. The accompanying programs check specific finite steps.

| Result | Statement | Status |
| --- | --- | --- |
| [All sufficiently large odd degrees](coprime-odd/alternating.md) | Exact formula for $`\gamma(A_n)`$ with one absolute threshold. In particular $`\liminf_{n\text{ odd}}\gamma(A_n)/n=4/15`$. | [Six cases](coprime-odd/alternating.md#1-formula) · [Additive input](coprime-odd/) |
| [Degrees divisible by seven](seven-degrees/) | The formula below extends to sufficiently large degrees coprime to six with at most three distinct prime divisors below an absolute threshold. In particular $`\gamma(A_{7^k})=(7^k-1)/3`$ for all sufficiently large $`k`$. | [Proof from concentration](seven-degrees/#1-results) · [Joint moment and interval checks](seven-degrees/check.py) |
| [A necessary condition at seven](coprime-pairs/robust.md#12-consequences) | In sufficiently large degrees $`n=7h`$ prime to six, any minimum cover beating the proposed formula must omit fewer than two subset sizes in each of a positive proportion of the classes modulo $`h`$. | [Stability argument](coprime-pairs/robust.md#1-statement-and-notation) |
| [Every degree coprime to forty-two](coprime-degrees/) | For all sufficiently large $`n`$ coprime to $`42`$, if $`\ell`$ is the least prime divisor two modulo three then $`\gamma(A_n)=(2\ell-1)n/(6\ell)+1/2`$. If no such prime divides $`n`$, the answer is $`(n-1)/3`$. The threshold is uniform in $`\ell`$. | [Case with all primes one modulo three](coprime-degrees/type-iii.md) · [Exact arithmetic](coprime-degrees/check.py) |
| [All prime degrees](prime-normal-coverings/) | For every prime $`p\ge5`$, $`\gamma(A_p)=\lfloor(p+1)/3\rfloor`$ except at $`p=17`$, where it is five. The proof includes the projective degrees. | Written proof, [classification for large primes](prime-normal-coverings/minimum.md) and [example checks](prime-normal-coverings/check.py) |
| [Every fixed comparison prime from twenty-nine on](coprime-rough/alternating.md) | When all prime divisors of $`n`$ are at least 29 and the least one congruent to two modulo three is a fixed $`\ell`$, every sufficiently large degree in the family has $`\gamma(A_n)=(2\ell-1)n/(6\ell)+1/2`$. | Preprint with [stability and minimum patterns](coprime-rough/alternating.md#1-results) |
| [Multiples of twenty-three](coprime-twentythree/alternating.md) | For all sufficiently large $`n`$ divisible by twenty-three and prime to 5610, $`\gamma(A_n)=(15n+23)/46`$. The sharp factor for two exceptions to the minimum pattern is $`135903/136850`$. | Preprint with [18,165 graph classes](coprime-twentythree/penalties.py) |
| [Multiples of seventeen](coprime-seventeen/alternating.md) | For all sufficiently large $`n`$ divisible by seventeen and prime to 330, $`\gamma(A_n)=(11n+17)/34`$. Minimum covers have one transitive member and omit a dilated interval modulo seventeen. | Preprint with [sharp costs at five, eleven and seventeen](coprime-seventeen/alternating.md#1-statements) |
| [Changing a minimum cover](coprime-seventeen/graphs.md) | In the families at eleven and seventeen, a finite graph calculation gives the sharp leading cost of any fixed number of misplaced omissions. At two omissions the factors are $`226/231`$ and $`4707/4760`$ relative to the unbounded-count scale. | [585,156 graph checks](coprime-seventeen/penalties.py) and [20 example covers](coprime-seventeen/examples.py) |
| [Multiples of eleven](coprime-eleven/alternating.md) | For every sufficiently large $`n`$ prime to 30 and divisible by eleven, $`\gamma(A_n)=(7n+11)/22`$. The first omission outside the optimal pattern costs at least $`(27e^{-\gamma_E}/176-o(1))n/\log\log n`$ extra subgroups. This is sharp along a sequence. | Preprint with [two sharp constructions](coprime-eleven/alternating.md#5-sharp-examples) and [example checks](coprime-eleven/examples.py) |
| [All large odd degrees divisible by three](primitive-differences/alternating.md#1-result) | A four-case formula for $`\gamma(A_n)`$. For every prime $`q>3`$, $`\gamma(A_{3q})=q-1`$. For large odd $`n=3m`$ with $`m`$ composite and prime to three, $`\gamma(A_n)=m-m/q+2`$ where $`q`$ is the least prime divisor of $`m`$. | Preprint, with a [finite check](primitive-differences/small.py) in degrees 15, 21 and 33 |
| [Alternating groups of odd degree](odd-normal-coverings/) | $`\liminf_{n\to\infty,\ n\ \mathrm{odd}}\gamma(A_n)/n=4/15`$ | Preprint with [1,265 checked inequalities](odd-normal-coverings/check.py) |
| [Exact values for alternating groups](odd-normal-coverings-exact/) | $`\gamma(A_n)=4n/15+2`$ for all sufficiently large odd multiples of 15, with a classification of minimum covers by maximal subgroups | Preprint building on the odd-degree bound |
| [Coprime sums and alternating groups](coprime-six/) | If $`\gcd(n,6)=1`$, a subset of $`\mathbb Z/n\mathbb Z`$ avoiding $`x,y,x+y`$ with $`\gcd(x,y,n)=1`$ has density at most $`2/5`$. For all sufficiently large $`n`$ with least prime divisor 5, $`\gamma(A_n)=(3n+5)/10`$. | Computational preprint with an [integer checker](coprime-six/check.py) and an [independent replay](coprime-six/replay.py) |
| [Two more families of alternating groups](coprime-thirds/#1-statements) | For large odd $`n`$ with $`9\mid n,\ 5\nmid n`$, $`\gamma(A_n)=(5n+9)/18`$. For fixed least prime divisor $`q>3`$ other than three and large odd $`n`$ with $`3\parallel n`$, $`\gamma(A_n)=n(1-1/q)/3+2`$. | Preprint with classification of minimum covers by maximal subgroups |
| [Symmetric groups of even degree](even-normal-coverings/) | $`\gamma(S_n)=n(1-1/q)/4+2`$ for all sufficiently large even $`n`$ with least odd prime factor $`q`$ and $`n\ne 2q`$ | Proposed theorem with [checked prime estimates](even-normal-coverings/primes.py) |

## Additive combinatorics

| Result | Statement | Status |
| --- | --- | --- |
| [Weighted sum-free sets](weighted-sum-free/) | The exact fraction of any nonnegative weighting on nonzero elements captured by a sum-free set in every finite abelian group. On cyclic groups it is at least one third, with equality exactly when a prime divisor is $`1\bmod 3`$. | Written proof and [exact checks](weighted-sum-free/check.py) on 51 groups |
| [Minimum carries in every base](minimum-carries/) | Among all representatives modulo $`m`$ in $`\mathbb Z/m^2`$, the least number of carries in $`m^2`$ ordered additions is $`\lfloor m^2/4\rfloor`$. Includes the equality cases, three independent digit systems and all cyclic extensions. | Written proof and [exhaustive finite checks](minimum-carries/check.cpp) |
| [Universal sampling and Pollard's inequality](universal-sampling/) | For sums in any cyclic group with all but one summand a universal sampling set, intervals maximize every sum of the largest representation counts. Includes prime-power digit sets at prime-power order. | Written proof and [finite checks](universal-sampling/check.py) |
| [Errors in partial addition tables](prime-power-tables/) | For any prime $`p`$ and $`N=p^j`$, three sections of total size $`2N+s`$ with $`s\ge0`$ incur at least $`\lfloor s^2/4\rfloor`$ errors modulo $`pN`$ on prescribed sums. This is sharp for every triple of sizes. | Written proof and [small cases](prime-power-tables/check.cpp) · [Earlier computational proof at five](partial-tables/) |
| [Possible last digits of a sum](lifts/) | In $`\mathbb Z/(pN)`$ for $`N`$ a power of $`p`$, if one residue modulo $`N`$ has exactly $`k`$ lifts in a sumset, $`0<k<p`$, then the summands' projected sizes minus one sum to at most $`(k+1)N-2`$. Includes all equality cases. | [Proof](lifts/#1-the-result) · [Addition tables](lifts/check.py) · [Any number of summands](lifts/families.cpp) |
| [Counting representations of sums](pollard/) | For two sets of given sizes, the exact minimum of the sum of representation counts capped at $`t`$ per output on every cyclic group of prime-power order. The same lower bound holds for every finite abelian group of that order. | Written proof with [checks](pollard/check.py) and [bounds for several projections](pollard/projections.md). A [search](pollard/noncyclic.cpp) finds a strict difference between the two groups of order 25. |

## Sum-free sets and additive triples

| Result | Statement | Status |
| --- | --- | --- |
| [Almost sum-free sets](sum-free-stability/) | In any finite abelian group, sets near the comparison density with few Schur triples lie within an explicit distance of a sum-free interval in a cyclic quotient. The error is linear in the density deficit and the square root of the triple density. Both orders are sharp. | Preprint with [rational estimates](sum-free-stability/check.py) |
| [Three sets above the threshold](sum-free-stability/supersaturation.md) | For type I groups of order $`n`$ where $`p`$ is the least prime divisor congruent to two modulo three, the exact minimum number of zero-sum triples from three sets of size $`(p+1)n/(3p)+h`$ for $`0\le h\le n/(10p)`$ is $`3nh/p+\mathbf 1_{p\ne 2}h^2`$. Includes all extremizers and the Schur triple case. | Written proof and [independent finite checks](sum-free-stability/small.cpp) |
| [An exceptional subgroup](sum-free-stability/collisions.md) | A bound on triple density that allows one exceptional subgroup of prime index. For cyclic orders prime to 30 it gives an explicit criterion for the coprime-sum-free maximum and classification. | Written proof for independent review |

## Coprime sums and matchings

| Result | Statement | Status |
| --- | --- | --- |
| [Symmetric coprime-sum-free sets](coprime-odd/) | Proposed answer to [Eberhard and Mellon, Problem 1.2](https://arxiv.org/pdf/2410.06999#page=2) at every order. For $`\gcd(n,6)=1`$ the maximum equals the ordinary sum-free maximum. | [Proof index](coprime-odd/#3-proof-index) · [Finite checks](coprime-odd/#4-checking-the-finite-parts) |
| [Prime directions](coprime-odd/axis/) | The proof reconstructs a cyclic interval from Fourier information on one prime. | [Thirteen and nineteen](coprime-odd/axis/small/) · [Hidden prime powers](coprime-odd/axis/hidden/) · [Powers of seven](coprime-odd/seven/) |
| [Additional primes](coprime-odd/all-primes/) | Stability with no restriction on the number of small prime factors, including seven. | [Primes two modulo three](coprime-odd/second/) · [Common vacancy bound](coprime-odd/all-primes/vacancy.md) |
| [Primitive differences](primitive-differences/) | For composite order $`m`$ with least prime factor $`q\to\infty`$, write $`k=m/q`$. When $`s/k\to\infty`$ and $`s/m`$ stays below one half by a fixed amount, an $`s`$-element set gives at least $`2s-k-o(k)`$ distinct primitive differences. | Preprint with a matching example and an inverse theorem |
| [Orders divisible by two or three](coprime-thirds/) | Exact maximum sizes and all maximizers among sets avoiding $`x,y,x+y`$ with $`\gcd(x,y,n)=1`$. At order 63 the largest have 28 elements and come from four classes modulo nine. | Preprint with [averaging lemma](coprime-thirds/rank.md) and [exhaustive checks](coprime-thirds/extrema.cpp) through order 127 |
| [Every cyclic order coprime to forty-two](coprime-42/) | The largest coprime-sum-free sets are precisely the ordinary largest sum-free sets. With a vanishing deficit and a vanishing density of primitive triples they approach the middle third of a cyclic quotient, even if the comparison prime varies. | [Stability and application](coprime-42/stability.md) · [Seven exact iterations](coprime-42/check.py) |
| [Seven-element fibers](coprime-pairs/) | Suppose $`n=7h`$ has no other prime factor below thirteen. Symmetric coprime-sum-free sets meeting all but a small absolute fraction of the fibers at least twice have sharp maximum $`\lfloor n(1+1/d)/3\rfloor`$, with $`d`$ the full power of seven times the least prime factor two modulo three, or infinity if absent. Includes equality cases. | [Deficient fibers and stability](coprime-pairs/robust.md) · [Repeated factors](coprime-pairs/repeated.md) · [Checks](coprime-pairs/verify.py) |
| [Sparse rows at a single factor seven](coprime-sparse-seven/) | For $`n=7h`$ with $`7\nmid h`$ and every prime divisor one modulo three, the sharp symmetric bound is $`(n-1)/3`$ when fewer than $`h/13`$ cosets of the order-seven subgroup have six or more entries. The paper also gives stability as the comparison prime grows. | Computational preprint with [27,808 path checks](coprime-sparse-seven/orbits.cpp) |
| [All prime factors at least twenty-nine](coprime-rough/) | The maximum size of a coprime-sum-free set in every such cyclic group equals the ordinary sum-free maximum. Every largest set is ordinary sum-free. Any number of prime factors and arbitrary powers are allowed. | Preprint with [two rational tables](coprime-rough/weights.md) and [exact checks](coprime-rough/check.py) |
| [Four elevenths](coprime-eleven/) | For all orders prime to 30 the sharp universal upper bound for coprime-sum-free density is $`4/11`$. Equality holds exactly for lifts of dilates of $`\{4,5,6,7\}`$ modulo eleven. Within $`1/300000`$ of the bound, distance from such a lift is at most six times the deficit. | Computational preprint with [2,417 weights](coprime-eleven/covers.dat) and [795 assignment checks](coprime-eleven/check.py) |
| [Eight twenty-thirds](coprime-twentythree/) | For all orders prime to 5610, coprime-sum-free density is at most $`8/23`$. Equality holds exactly on inverse images of dilates of $`\{8,\ldots,15\}`$ modulo twenty-three. At deficit up to $`10^{-8}`$ the distance to such a set is at most eighteen times the deficit. | Computational preprint with [22,689 weights](coprime-twentythree/covers.dat) and [1,357 assignments](coprime-twentythree/check.py) |
| [Six seventeenths](coprime-seventeen/) | For all orders prime to 330, coprime-sum-free density is at most $`6/17`$. Equality holds exactly for lifts of dilates of $`\{6,7,8,9,10,11\}`$ modulo seventeen. Within $`1/20000000`$ of the bound, distance from such a lift is at most fourteen times the deficit. | Computational preprint with [5,134 weights](coprime-seventeen/covers.dat) and [2,186 assignments](coprime-seventeen/check.py) |
| [Three tested primes](coprime-three/) | For orders coprime to six with at most three distinct prime factors, the largest coprime-sum-free sets have exactly the ordinary sum-free maximum. The same holds when testing any three prime divisors of a larger order coprime to six. | Preprint with an [exact checker](coprime-three/check.py) for the finite cases |
| [Four tested primes](coprime-four/) | For orders coprime to six with at most four distinct prime factors, the ordinary maximum still holds when the least prime factor congruent to two modulo three is 11, 17, 23 or 29. The proof also applies when testing four prime factors in a larger order under the same restriction. | Computational preprint with [three weighted covers](coprime-four/triangles.md) and an [exact checker](coprime-four/check.py) |
| [Five and six tested primes](coprime-five-plus/) | For orders coprime to six, let the least prime factor congruent to two modulo three be 11, 17, 23 or 29. The ordinary maximum holds for up to six tested primes in the first two cases and up to five in the last two. | Computational preprint with [2,817 weights](coprime-five-plus/covers.dat) and [14,368 exact comparisons](coprime-five-plus/check.py) |
| [Finitely many primes suffice](coprime-finite-primes/) | Over all orders prime to 30 the supremum of the coprime-sum-free density is unchanged on restricting to a fixed finite set of primes. For squarefree orders it is attained at a finite order. | [Geometric convergence](coprime-finite-primes/prime-powers.md) · [Unit bound](coprime-finite-primes/units/) and [certificate checker](coprime-finite-primes/units/check.py) |
| [Prescribed prime lists](coprime-finite-primes/fixed-primes.md) | Fix primes above five including $`\ell\equiv2\bmod3`$. If deleting at most two primes leaves a reciprocal sum below $`1/\ell`$, the supremum is attained at a finite order. Every sufficiently near maximizer lies inside a maximizing lift. | [Compactness proof](coprime-finite-primes/fixed-primes.md#2-a-compact-limit) and [exact containment](coprime-finite-primes/fixed-primes.md#4-exact-containment) |
| [Near the middle third](coprime-middle/) | For orders coprime to six, the ordinary maximum still holds with arbitrarily many prime factors if the fourth smallest distinct one is sufficiently large. There is also an explicit local result with no restriction on that prime. | [Classification](coprime-middle/#2-the-examples) · [Local theorem](coprime-middle/local.md) · [Optional search](coprime-middle/small.py) |
| [A sharp matching bound](primitive-matching/) | Match two copies of the residues modulo $`n`$ with differences in a set of density $`\alpha`$, requiring $`\gcd(x,y,n)=1`$. At most a fraction $`(1-\alpha)^{\log P/\log(P/(P-1))}`$ need go unmatched, where $`P`$ is the smallest prime divisor. | Preprint with [rational checks](primitive-matching/check_matching.py) |
| [Sharp stability](primitive-matching/matching-stability.md) | Near the maximum density $`2/3`$, the fraction of a coprime-sum-free set outside the multiples of two or three is doubly exponentially small in the reciprocal of the deficit. | Written proof |
| [Tests on integers](primitive-matching/matching-local.md) · [Many linear forms](primitive-matching/matching-many.md) | Extensions to local densities in arithmetic progressions and to simultaneous constraints on several translates. | Written proofs with [checked example exponents](primitive-matching/check_matching_many.py) |

## A two-percent gain in the Lonely Runner problem

[Read the paper (PDF)](paper/two-percent.pdf) · [View the source](paper/two-percent.md) · [Check the theorem statements](Verify.lean) · [Reproduce the proof](docs/verification.md)

Take $`n+1`$ runners with distinct integer velocities on a circle of circumference one. They start together. Pick any runner. For every $`n\ge 2`$, that runner is farther than $`0.51/n`$ from every other runner for **more than one millionth of a unit period** in total.

The elementary bound is $`0.5/n`$, so this is a relative gain of two percent. The conjecture asks for $`1/(n+1)`$. This is a partial result.

### The theorem

Write $`V`$ for a set of $`n\ge 2`$ distinct positive integer speeds relative to a stationary observer. Let $`\|x\|`$ denote distance to the nearest integer. With Lebesgue measure on $`[0,1]`$, the Lean proof gives

```math
\left|\left\{t\in[0,1]: \min_{v\in V}\|vt\|>\frac{51}{100n}\right\}\right|>\frac{1}{10^6}.
```

In particular $`\max_t\min_{v\in V}\|vt\|>51/(100n)`$. There is no restriction on the largest speed. The count $`n`$ excludes the observer.

| Statement | Lean declaration |
| --- | --- |
| Measure of good times | [`LonelyRunner.uncovered_gap_double`](DoubleGap.lean#L96) |
| Existence of a good time | [`LonelyRunner.universal_gap_double`](DoubleGap.lean#L116) |
| Any chosen runner with signed integer velocities | [`IntegerRace.goodTimes`](IntegerRace.lean#L36) |
| At one time, more than $`(n+1)/10^6`$ runners have this clearance | [`IntegerRace.simultaneous`](IntegerRace.lean#L74) |

### Check it locally

Install [Elan](https://github.com/leanprover/elan) and run the following from the repository root with Bash.

```sh
bash scripts/verify.sh --replay
```

The script fetches the needed Mathlib cache, builds the project, checks the four statements and their transitive axioms, and replays the 68 local modules through Lean's kernel. Lean and Mathlib are pinned to v4.34.0. The [verification guide](docs/verification.md) explains the individual commands, resource use, and which modules prove each part of the paper.

### Guide for reviewers

* [Proof outline and formalization map](docs/verification.md#proof-map)
* [Rebuild the PDF from its source](docs/verification.md#rebuilding-the-paper)
* [Prior results, attribution and suggested citation](docs/provenance.md)

## Credit and license

AI systems generated the argument, formalization and exposition under human direction. The two-percent proof builds on [Hu and Jing](https://arxiv.org/abs/2610.23790) and uses [Ali Uyar's Lean modules](LonelyRunner/) under their [original MIT license](LonelyRunner/LICENSE). We welcome independent review of the paper and its correspondence with the formal statements.

The [MIT license](LICENSE) covers the project’s code only. The manuscripts, PDFs, READMEs and prose documentation are outside that grant. The 5.5% preprint includes its own [code license](gain55-preprint/LICENSE) and [credits](gain55-preprint/docs/provenance.md).
