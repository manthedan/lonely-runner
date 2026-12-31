# Minimum strict length after freely placed changes

## Step 1 [problem and result]

Start with the integer speeds $`Q,2Q,\ldots,(N-1)Q`$, $`Q\ge1`$ an integer. Remove any m of them and insert m distinct positive integers outside this entire list. The new speeds may be arbitrarily large. Let $`p_N(V)`$ be the length of times modulo one when every moving speed has distance strictly greater than $`1/N`$ from an integer. Put $`P=N^2p_N`$.
For $`m\to\infty,\ m=o(N),\ \log^*N=o(m)`$, where the natural logarithm is iterated until the argument is at most one, the proposed conclusion is

```math
\inf_V P(V)/m^2\to\Gamma_2,\qquad
0<\Gamma_2\le\frac{27(\log2-1/2)}{7\pi^2}<\frac{4(\log2-1/2)}{\pi^2}.
```

Convergence is uniform in Q. Pure doubling attains this value asymptotically. At common $`N,m,Q`$, two lists within $`o(1)`$ of the normalized infimum agree up to $`o(m)`$ omissions and $`o(m)`$ insertions. Each of them inserts the doubles of all but $`o(m)`$ of its omitted speeds. These are necessary conditions.

## Step 2 [THM_REPLICATION_CALIBRATION]

Write $`q_d=N-d`$, calling d the depth of the omission $`Qq_d`$. For bounded choices $`d\le Cm`$ with one assigned replacement $`Qt_dq_d,\ 2\le t_d\le T`$ integral, use [the bounded comparison](bounded/blueprint.md) and its [arithmetic proof](bounded/certificate.md). They define the constant by a unit-mass minimum in the limit over finite prime sets. The variable x there is a rescaled depth. Each prime flag records divisibility of the omitted index. A cost involving two depths charges a missing smaller partner when doubling would otherwise have blocked the time in question.

For every sufficiently large fixed R let $`W_d,\rho_d,M`$ be the weights, heights and mean height from the bounded comparison. Set $`a_d=dM/(m\rho_d)`$ and $`H_R^*=\{1\le d<N:a_d<1\}`$. For H the set of omitted depths, the comparison gives

```math
P/m^2 \ge \gamma_R+\frac{10^{-4}}{Mm}
  \left(\sum_{d\in H,\ t_d>2} W_d+
  \sum_{d\in H_R^*\setminus H}(1-a_d)\right)
  -O_{C,T}(1/R)-o_{C,T,R}(1).
```

Here $`\gamma_R\downarrow\Gamma_2`$, and for any prescribed accuracy some fixed C permits pure doubles with upper limit within that accuracy of $`\Gamma_2`$. The construction may require larger C at higher accuracy.

## Step 3 [projection P1–7]

Take any sequence with $`P=O(m^2)`$. For fixed $`\delta>0`$ the [reduction](projection.md) produces fixed C,T and a bounded list at the same $`N,m,Q`$, changing at most $`\delta m`$ sites and $`\delta m`$ insertions, with

```math
P_{\mathrm{bounded}}/m^2\le P/m^2+18\delta+o_{C,T}(1).
```

The error multiplying $`\delta`$ is absolute. An [independent route](reduction/blueprint.md) Steps 5–15 gives the same comparison via changes of designated partners, with $`O(\delta m)+o(m)`$ edits. Both routes allow the cost to increase.

## Step 4 [2–3]

The bounded construction in Step 2 gives the upper limit for the unrestricted infimum and the pure doubling infimum. For the lower limit, choose a list within $`1/m`$ of each normalized unrestricted infimum. The upper limit makes its cost $`O(m^2)`$. Apply Step 3, then Step 2 for its fixed C,T. Send the sizes to infinity, then R to infinity, then $`\delta`$ to zero. This proves the limit for every sequence of $`N,m,Q`$ in Step 1, including arbitrary growth of Q.

## Step 5 [2–4, near-minimum lists]

For two near minimizers at common sizes use common C,T. Choose R fixed so the sieve error for each is below $`\delta`$. Since $`M\le1.324`$ and $`\gamma_R\ge\Gamma_2`$, both penalty sums divided by m have upper limit $`O(\delta)`$ with absolute constant. Count full residue classes modulo the product of the primes through R. They have exactly the independent flag distribution, for every N. Hence $`\#\{d:a_d<s\}=sm+O_R(1)`$ uniformly on $`0\le s\le1`$.
Missing sites below $`1-\sqrt\delta`$ cost at least $`\sqrt\delta`$ each. The remaining rank band contains at most $`\sqrt\delta m+O_R(1)`$ sites. Thus at most $`O(\sqrt\delta m)+o(m)`$ sites are missing, and by cardinality the extra count differs from the missing count by $`O_R(1)`$. Also

```math
\sum_{d\in H_R^*} W_d^{-1}
  \le (51/50)m\,\mathbf E(W^{-2})/M+O_R(1)=O(m)+O_R(1)
```

by the height bound and A1. Cauchy–Schwarz with the first penalty bounds non-doubles there by $`O(\sqrt\delta m)+o(m)`$. Both projected lists therefore approach the same omissions and their doubles. Reverse the changes in Step 3 and send $`\delta\downarrow0`$ after the size limit. Injectivity of doubling gives the assertion for the original insertions.

## Step 6 [price in Step 2]

With $`b=\log 2-1/2`$, positivity follows from $`\gamma_R=b/(2M)`$. For the upper bound fill $`x<6/7`$ and extend to $`9/7`$ on the flag for divisibility by 3. This has mass one. Each smaller partner $`0<e<x/2`$ is present since $`9/14<6/7`$. With W now over all odd primes, Euler's product gives $`\mathbf EW=8/\pi^2`$ and $`\mathbf E Wr_3=\mathbf EW/4`$. The linear cost is $`b(36+45/4)\mathbf EW/98=27b/(7\pi^2)`$.

## Step 7 [scope and objections]

At $`N=13,\ Q=1,\ m=2`$, remove 10 and 12 and insert 20 and 36. The strict intervals are $`(1/13,19/234)`$ and $`(215/234,12/13)`$. Their combined length $`1/117`$ beats $`3/286`$, the minimum among all 15 legal all-double choices. Every doubled index must be in $`[7,12]`$. The [exact check](small/verify.py) partitions at all $`(13a\pm1)/(13v)`$ in the unit interval and tests midpoints, alongside the native oracle. It also distinguishes optimizing the sites from optimizing the choices on prescribed sites.

[Review Steps 20–21](reduction/blueprint.md) show that one bad substitution or one poorly placed double can make the normalized cost diverge. [Step 28 of the bounded review](price/blueprint.md) disproves a simultaneous version of the finite-prime penalty. The order of limits in Step 5 matters. The argument gives no result for comparable $`\log^* N`$ and m or unrestricted Lonely Runner.

## Step 8 [evidence]

The [guide](../../blueprints/replication_limit.md) identifies the previous results, the independent reviews and their scope. Run [reproduce.sh](reproduce.sh) to compare all eleven [outputs](results.txt) with fresh computations. The [candidate cards](delta_claims.jsonl), [definitions](delta_objects.yaml) and [input snapshot](inputs.jsonl) record the proposed interface at assembly. See the current [claim graph](../../claims.jsonl) for status.
