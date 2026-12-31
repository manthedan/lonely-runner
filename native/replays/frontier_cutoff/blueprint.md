# A test on the original list for failure of tight coverage

**1 [hypotheses].** Let $`V`$ contain between 1 and N distinct positive integer speeds of arbitrary height. The strict safe length $`p_N(V)`$ is the probability at uniform time modulo one that all their distances to an integer exceed $`1/N`$. Compute

```math
d(v)=N^{-2}\#\{(a,b,c)\in V^3:v+a=b+c\}
```

from one table of ordered pair-sum frequencies. Let $`d_*`$ have descending rank $`\lfloor N/2\rfloor+1`$, padding the degrees with zeros to N. Order the actual labels by **increasing** degree, then increasing speed. Let $`U_l`$ consist of the first l in this order. Use $`H_a=\{v:d(v)\ge a\}`$.

**2 [observable alternatives].** For a strict majority $`U\subseteq V`$ put $`A_K(U)=B_K(V,U)-r_U^3`$, with the [original winners and midpoint](proof/blueprint.md) of THM_CUTOFF_OR_TIGHT. There exist absolute integers $`J,K\ge4`$ and $`\eta>0`$ such that for every $`\tau>0`$ some $`a,\delta>0`$ give the following test for all sufficiently large N. If $`p_N(V)\le\delta`$, at least one of the following holds.

1. $`H_a`$ has more than $`0.51N`$ labels and $`p_N(H_a)\le\tau`$.
2. There is a real interval of length $`\eta`$ inside $`[1/2+\eta, |V|/N]`$ such that for every t in it, $`l=\lfloor tN\rfloor>N/2`$ satisfies

```math
\max_{v\in U_l}d(v)\le\tau,\qquad A_K(U_l)>1/100.
```

The interval contains a point $`j/J`$. The alternatives can overlap. Every tested prefix in the second alternative has additive energy at most $`\tau N^3`$. Failure of both tests gives a positive lower bound on the original strict safe length. The assertion still holds with $`B_K`$ replaced throughout the test by the untruncated third factorial moment, by monotonicity. Only the fixed K form reduces to the open question.

**3 [sequences].** If $`p_N(V)\to0`$ and $`d_*\to0`$, the second alternative holds eventually at each tolerance. In particular on a further subsequence one fixed j gives a prefix of density at least $`1/2+\eta/2`$, maximum degree tending to zero, and limiting lower excess **strictly greater** than $`1/100`$. Conversely the existence of strict-majority prefixes with maximum degree tending to zero implies $`d_*\to0`$. If $`p_N(V)\to0`$ and $`\liminf d_*>0`$, then for **every** $`a_N\downarrow0`$, $`p_N(H_{a_N})\to0`$. Thus a positive answer to OPEN_FIXED_CUTOFF_TRIPLES would force the latter conclusion for every almost cover. The fixed-cutoff upper bound and concentration on a single progression remain open here.

**4 [THM_PROGRESSION_PARTS_INPUT].** On any extraction take a further one with $`V=G\sqcup X`$, where G is tight in generalized progressions and $`E(X)=o(N^3)`$ for ordered additive energy. For every fixed $`a>0`$, $`|X\cap H_a|=o(N)`$. Indeed Fourier orthogonality and Hölder give $`N^2\sum_{v\in X}d(v)\le E(X)^{1/4}E(V)^{3/4}=o(N^3)`$. Conversely $`|G\setminus H_{a_N}|=o(N)`$ if $`a_N\to0`$. The excluded set has energy at most $`a_N N^3`$. Each fixed-rank progression of volume $`O(N)`$ has $`O(N)`$ pair sums. Cauchy excludes a positive proportion of the excluded set **measured in units of N** on each such progression. Use tightness at every fixed tolerance. The same argument excludes degrees $`\le a_N`$. In particular $`\lim_{a\downarrow0}\limsup |G\setminus H_a|/N=0`$, by diagonalization.

**5 [THM_GAIN55, THM_CUTOFF_OR_TIGHT].** Pass to limits of the masses and $`p_N(G)`$. For zero limiting miss, $`\lim |G|/N\ge211/400`$ by Gain55. Thus for every fixed tolerance some fixed small a suffices for the first alternative, and $`d_*`$ stays bounded below. The union bound gives the last claim on $`H_{a_N}`$ in this case. If the miss limit is positive, the [cutoff result, Step 3](proof/blueprint.md) gives $`\gamma=\lim |X|/N\ge(1+\xi)/2`$ and $`\liminf A_K(X)\ge3/200`$ with absolute $`\xi>0,K`$. Thus $`d_*\to0`$ by Step 4. These implications apply on every convergent extraction.

**6 [stability at the common midpoint].** For strict majorities U,W put $`e=|U\triangle W|`$. Extend the shortened widths by zero outside the respective lists. On the intersection, all width changes have the same sign because each list uses a single shortening parameter. The signed total width change is $`3(|U|-|W|)/5`$. Subtract the changes at the exceptional sites. Each contributes at most one to the absolute difference from its signed $`3/5`$ term, so the total absolute width change is at most $`2e`$. Integrating arc lengths gives an expected count difference in absolute value at most $`4e/N`$. The full V cutoff event is common. Successive differences of the falling cubic up to K are at most $`3K^2`$. The raw cube changes by at most $`3(8/5)^2(6/5)e/N`$. Consequently

```math
|A_K(U)-A_K(W)|\le M e/N,\qquad M=12K^2+10.
```

We use original winners by definition. One can also bound the count difference for internal elections by comparing unions at each center, provided the full V cutoff event stays common. Changing that cutoff requires a separate estimate.

**7 [interval of ranks].** Choose $`0<\eta<\min(\xi/16,1/(1000M))`$ and $`J>2/\eta`$. In the positive-miss case of Step 5 take $`t\in[\gamma-2\eta,\gamma-\eta]`$. Even at the highest rank the maximum degree tends to zero since at each fixed threshold all but $`o(N)`$ members of X lie below it. By Step 4 the prefix therefore meets G in $`o(N)`$ sites. Uniformly on this interval $`|U_l\triangle X|\le2\eta N+o(N)`$. Step 6 gives limiting lower excess at least $`3/200-2M\eta>13/1000`$. The interval is admissible for large N and contains a rational point from the fixed mesh. The energy bound follows immediately from the definition of d.

**8 [quantifiers].** Failure of Step 2 at a fixed tolerance gives a sequence failing at $`a=\delta=1/i`$ with N increasing to infinity. Steps 4–7 contradict both possible limits. For Step 3 use the same extraction on any contrary subsequence. The converse uses $`|U_l|>N/2`$ and $`|V|\le N`$. Finally $`B_K(V,U)\le T_K(U)`$ by restriction at the midpoint. Thus even an upper bound $`r_U^3+1/100+o(1)`$ on the stated low-energy prefixes at this K rules out $`d_*\to0`$ on any subsequence of an almost cover. The argument supplies no numerical K, J or uniform lower bound on $`d_*`$ across all sequences.

**9 [scope and credit].** The energy split reflects the earlier [Wave 81B, Step 46](../wave81b/blueprint.md). This argument combines the degree selector and sorted-prefix calculation with the fixed-cutoff alternative. The extra passage from a tight cover to one grid is unnecessary for this result. See [the review and control record](sources.md) for attribution and the distinction between the reviewed inputs and this formulation.
