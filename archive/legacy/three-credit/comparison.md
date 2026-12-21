# The original election in the three-direction comparison

[Main results and proof index](README.md)

## 1. The groups

Suppose (1) of [Mixed estimates](mixed.md#1-statement) holds. Use the setting and notation of [the three-direction comparison](../three-half/comparison.md), with $`k=2`$ or $`3`$ nonempty cores $`U_i`$, and the complement $`E`$ in the original list $`V`$. Distinguish the bound $`J`$ on the denominators $`e_v`$ in (1) from the length of the integer shift average, denoted here by $`H`$.

Use [the same preparation](../three-half/comparison.md#1-preparation), replacing its $`J`$ by $`H`$. Take $`\theta\in[0,1)`$ after a common integer translation. The assignment by orders $`\le N^{1/10}`$ and errors $`\le N^{-9/10}`$, the two gaps and separation

```math
\operatorname{lcm}(s_i,s_j)\ge NP_0 H\min(B_i^*,B_j^*)/2
```

use only the assignment inequalities and integrality. We do not need the polynomial bound on $`s_i`$. Choose $`R=N^\eta,\ Q_0=N^{\eta^2}`$ with $`\eta`$ tending to zero slowly enough as in that preparation and [the mixed estimates](mixed.md#1-statement). This is possible by taking arbitrarily many disjoint exponent bands with endpoints related by squaring, all above any prescribed lower bound tending to zero slowly enough for the rate conditions. Keep the same groups $`W_i\supset U_i`$ and exterior $`V_0`$ after the $`o(N)`$ deletions. Thus on $`W_i`$ both $`v/B_i^*`$ and $`\operatorname{den}(v r_i)`$ are at most $`Q_0`$, while outside $`W_i`$ at least one is greater than $`R`$. Core speeds are never deleted.

## 2. The winning lengths

Write $`C_i,R_i,Z`$ for the separate counts on $`U_i,W_i,V_0`$, retaining the widest interval at every center within the specified list. The factorial bounds and [mixed identities (6)](../three-half/groups.md#1-a-probabilistic-lemma) follow from [the mixed estimates](mixed.md). We have

```math
\int Z+\sum_i\int(R_i-C_i)
  \le \sum_i M_{W_i}(W_i\setminus U_i)+M(V_0)
  \le M_V(E)+o(1). \tag{7}
```

Here $`M_F(S)`$ uses the winning mass of $`S`$ in $`F`$, as defined in [the statement](README.md#1-one-winning-direction). The first inequality follows since every winner of $`W_i`$ lying in $`U_i`$ is also elected in $`U_i`$. For the second, first remove the deleted speeds from $`V`$. The new winning lengths over all centers where the winner changes sum to at most $`2/N`$ times the number deleted, by comparison with the original winning lengths there. Upon splitting this reduced list into the $`W_i`$ and $`V_0`$, charge each further new win against the overlap with the common winner at the same center. These overlaps total $`o(1)`$ by [the shared-center estimate](mixed.md#2-shared-centers). This proves (7), including the bound on the separate elections themselves.

## 3. The cyclic input

The [cyclic approximation (3)](../period-two/cyclic.md) holds with the height representation (1) in place of its polynomial bound. We detail the checks since $`X`$ can tend to infinity arbitrarily slowly. The comparison for a single projected center, in particular [cyclic averaging (4)](../period-two/cyclic.md#1-a-projected-center), uses no height bound. It uses $`\tau(b)/\varphi(b)=o(1)`$ as the individual order $`b`$ grows.

In [the global comparison §2](../translated/combine.md#2-omitting-aligned-overlaps) used to obtain (5) of the cyclic argument, the large-height contribution already works for all speeds. For the [short-height contribution](../translated/short.md) use the two replacements in [the reduced divisor counts](../weighted-returns/far.md#2-two-divisor-counts). Explicitly, in [the small pair argument](../common-periods/returns.md#2-small-pair-height) the possibilities for $`v/\gcd(v,w)`$ are at most $`N^{o(1)}`$ by (1). On the rectangle in [Short §2](../translated/short.md#2-a-single-full-box), with scale $`z`$ on one side, fix an endpoint $`v=z r/s`$ with $`r,s\le N^3`$. The reduced numerator of $`z/S=a_v s/(e_v r)`$ is bounded by $`N^{C+3}`$. The denominator of any $`v'/z`$ divides that numerator times $`e_{v'}`$, giving at most $`N^{o(1)}`$ choices, as required in the endpoint count there. The preceding sums over dyadic ranges use Cauchy for each fixed difference of indices, independent of the number of ranges.

The [comparison with a projected label](../period-two/cyclic.md#2-unshifted-products-with-a-projected-label) uses only reduced products of the speeds and the projection order in the determinant estimate. Indeed $`vw/\gcd(v,w)^2\le a_v a_w e_v e_w`$ is polynomially bounded. The common-prime estimate is uniform over the common factors. The small-height bound by scale mass, the dense extraction in the remaining bounded ranges and the variance bound on low-mass endpoints all allow arbitrary speeds. This gives (6) of the cyclic argument and [the same conclusion by expanding the square](../period-two/cyclic.md#3-the-full-approximation). In particular the only divisor counts involving (1) above are used where subpower losses in $`N`$ are allowed.

## 4. Core events

Let $`F`$ indicate the miss of every $`U_i`$ and set $`F_u(t)=F(t)F(t+u)`$. Use $`Z_u`$ for the retained exterior intervals containing both times with a common real center. Uniformly in $`u\ge0`$ we have

```math
\int F_u Z_u=\int F_u\int Z_u+o(1). \tag{8}
```

The pairwise core misses are independent up to $`o(1)`$. These statements include [both required identities (7)](../three-half/groups.md#1-a-probabilistic-lemma) on the core events.

Apply [the proof at a displacement](../three-half/comparison.md#3-a-comparison-on-the-joint-core-miss). Its rounding to a finite mesh of narrowed radii $`1/N_b`$ costs $`O(1/L)+O_L(1/N)`$ for mesh denominator $`L`$, and (1) persists for $`N_b\asymp_L N`$, $`N_b\ge N`$. At the midpoint $`t'+(x+m)\theta`$ take independent uniforms $`t',x\in[0,1)`$ and $`m`$ in the integers in $`[0,H)`$. Replacing the core phases there by $`v(t'+xr_i)`$ costs $`O(H/X)`$ in probability for both times together. This gives the pairwise core assertion by independence of distinct forms, and for the joint test we now have a product of bounded functions of $`s_i t'+s_i r_i x`$. These functions can have arbitrarily large variation.

Use §3 with the same splitting at $`P_0`$ as in the cited proof to replace the exterior average by a constant plus the full cyclic projections, up to $`o(1)`$ in $`L^1`$. In particular $`P_0`$ can grow slowly enough to absorb the cyclic averaging error, and the remaining use of the cyclic approximation has $`Y=\sqrt{P_0}`$. This does not require any comparison between $`X`$ and the denominator bound in (1).

For exterior speeds $`v`$ grouped on $`r_i`$ in the cyclic step we have $`v\le B_i^*`$, so $`q=\operatorname{den}(v r_i)>R`$. Fix one $`v_i\in U_i`$. Since $`s_i\mid v_i`$,

```math
q\mid v_i/\gcd(v_i,v)\mid a_{v_i}e_v.
```

Thus there are only $`R^{o(1)}`$ possible orders, and the probability of divisibility by any such order is $`O(R^{-1+o(1)})`$. The [height-free projection theorem](../projection-cuts/README.md#1-the-projection-theorem) replaces this projection by its mean.

Each other projected term has [the masked strip formula](../fixed-tests/application.md#3-projected-counts-on-the-distinguished-lines), with $`w_v=(q_v v,q_v v r(v))`$, $`q_v=\operatorname{den}(v r(v))\le N_b^{1/20}`$ and strip length $`2q_v/N_b`$. The formula uses just the cyclic congruence, so each such term is $`2/N_b`$ times the corresponding $`Y_v`$ of [the translated strip comparison](strips.md). All its angle and length conditions hold at fixed $`L`$, using for example $`D=2`$. Thus their sum against the product test can also be replaced by the sum of the means. Sending $`L`$ to infinity proves (8).

Finally the endpoint argument of [the three-direction comparison §4](../three-half/comparison.md#4-the-upper-endpoint) works unchanged. If the cores have total size at most $`N/2`$, the limits $`\int Z\to1`$ and $`\sum_i\int(R_i-C_i)\to0`$ are impossible by (8), the shared-center bound and [the two-time comparison](../projection-cuts/turnover.md#1-a-comparison).
