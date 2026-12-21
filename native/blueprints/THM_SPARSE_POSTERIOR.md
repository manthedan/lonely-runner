# THM_SPARSE_POSTERIOR

[THM_SPARSE_POSTERIOR](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_SEPARATED_OBSERVERS, THM_ADELIC_POSTERIOR].** Keep the notation of [Posterior](THM_ADELIC_POSTERIOR.md) Step 5, in particular a chart list $`U_N`$ on step $`g_N=g`$, its complement $`W_N`$, individual miss limits $`p,\gamma>0`$ and joint miss $`o(1)`$. Fix any number $`d`$ of observers, any $`\alpha,\epsilon,\delta>0`$, any lead $`H>0`$, and a positive list length $`m`$. On a further extraction there are deterministic mutually disjoint sublists of $`W_N`$ of total size at most $`\alpha N`$. Each observer uses only its own sublist and puts out at most $`m`$ possible values for the ordinary frame sign class $`\bar A`$ of $`U_N`$. With probability at least

```math
\gamma-(1-p)^{m+1}-\epsilon \tag{1}
```

the complement misses and every observer puts a value within $`\delta`$ of the actual $`\bar A`$. The metric is as in Posterior Step 9. No shared randomness or indication of the miss is supplied to the observers.

   All observed labels have $`x_v=v/(gN)\ge c`$ for a fixed $`c>0`$. There is one finite set of probes, fixed on the extraction. A probe tests the ordinary hit of a speed $`v`$ at

```math
q\left(t-\frac{h}{gN^2}\right)+\frac{b}{g},
  \qquad q\in\mathbb Q_{>0},\quad b\in\mathbb Q,
  \quad h>H. \tag{2}
```

The offsets $`h`$ are real. The rule uses the numbers of labels in its sublist having specified nonempty hit patterns on finite groups of probes. Counts can be capped at a fixed integer. A finite test and finite output set suffice. Time is sampled uniformly modulo $`N!`$.

2. **Step 2 [uses 1].** Split $`W_N`$ after extraction into slow labels $`S_N`$ with $`\sup x_v=o(1)`$ and the remaining list $`R_N`$, with

```math
\lim_{a\downarrow0}\limsup_N N^{-1}|\{v\in R_N:x_v<a\}|=0.
```

This uses the empirical measure normalized by $`N`$ on $`[0,\infty]`$, diagonalizing near zero. Similarly separate $`R_N`$ into escaping labels $`x_v\to\infty`$ uniformly and a part tight in $`(0,\infty)`$. Empty parts are allowed.

   Enlarge the clocks of [Chart Joinings](LEM_CHART_JOININGS.md) (1) by allowing $`s\in\mathbb Q+\tau\mathbb Q`$ for an irrational $`\tau\in[1,2]`$, chosen in Step 3. The same reindexing and period argument gives invariance. Write $`Y`$ for the array of miss bits of $`R_N`$ at these clocks, and $`S`$ for the single miss bit of $`S_N`$ at the identity. Take joint limits with the full chart and all shifted copies of both arrays. The bit $`S`$ is invariant under the subgroup of real shears, since any fixed shift $`s/(gN^2)`$ changes it with probability at most $`2|s|\sum_{v\in S_N}x_v/N=o(1)`$.

3. **Step 3 [uses 2]. Escaping labels.** Choose $`\tau`$ so for any two fixed clocks with distinct coefficients of $`\tau`$ in $`s/q`$, the probability that an escaping label hits at both tends to zero. To see this, write the two arguments as $`q_i t+b_i/g+s_i/(gN^2)`$. Clear denominators in the linear combination eliminating $`t`$. Two hits require

```math
\left\|\frac{vB}{g}+\frac{x_v}{N}(A+D\tau)\right\|
  \le C/N, \tag{3}
```

where $`B,A,D`$ are rational, $`D\ne0`$, and $`C`$ fixed. Indeed take relatively prime integers $`l_i>0`$ with $`l_1 q_1=l_2q_2`$, subtract with these multipliers and use $`C=l_1+l_2`$. The measure of parameters admitting (3) is $`O(1/N+1/x_v)`$ by counting crossings. For each parameter the first hit has probability $`2/N`$. Thus the integral of simultaneous-hit probabilities summed over the escaping labels tends to zero. A summable diagonal extraction gives the assertion simultaneously for all formal clock pairs for almost every $`\tau`$. Fix one and perform the extractions of Step 2.

4. **Step 4 [uses 2,3]. Separated blocks.** Given a finite clock cylinder $`J`$ and any $`\eta>0`$, trim $`R_N`$ by at most $`\eta N`$ labels to a list $`R'_N`$. Keep the escaping labels and restrict the rest to $`a\le x_v\le A_0`$ for suitable positive constants. For the finitely many rational $`B`$ required for pairs in $`J`$, extract the joint empirical law on this bounded part of

```math
N\|vB/g\|\in[0,\infty].
```

Remove the high but finite part at an additional arbitrarily small cost within the $`\eta N`$ budget. More explicitly, fix a large continuity cutoff $`C_0`$ for which the limiting total mass in $`(C_0,\infty)`$ is small over these $`B`$, excluding the atom at infinity. Delete entries with any value in $`(C_0,C_N]`$ for a sufficiently slowly increasing $`C_N\to\infty`$.

   Write $`J_i`$ for $`J`$ composed on the right by the shear of amount $`iL\tau`$. Take the integer $`L`$ sufficiently large. For any fixed distinct integers $`i,j`$, the probability that any one label in $`R'_N`$ hits at clocks of both $`J_i`$ and $`J_j`$ tends to zero. Indeed $`D`$ in (3) changes by $`l_1q_1(i-j)L`$ and is nonzero. Step 3 handles the escaping labels. For the others, unbounded values above $`C_N`$ violate (3) eventually, and bounded values $`\le C_0`$ violate it since

```math
a|A+D\tau|>C+C_0
```

uniformly over these distinct pairs and the perturbation is $`o(1)`$ for each fixed pair before multiplying by $`N`$. Increase $`L`$ further so all probes in $`J_i`$, $`i<0`$, have the form (2).

5. **Step 5 [uses LEM_CHART_JOININGS].** A product of independent marked chart laws is ergodic also under the simultaneous rational real shears. In [Chart Joinings](LEM_CHART_JOININGS.md) Step 6, invariance under simultaneous lower shears gives invariance under simultaneous diagonals. Their conjugation contracts each individual upper or lower shear in one of the two directions. Hence on every finite product of coefficient systems one obtains invariance under the full product of the special linear groups, then constancy by the same central torus argument on each. Step 7 now applies with all conditional lines independent across charts as well.

6. **Step 6 [uses 2,5, THM_ADELIC_POSTERIOR]. Removing the slow observations.** Consider the subprobability

```math
M_Y(E)=\Pr(\bar A\in E,\ S=1\mid Y).
```

It is equivariant under real shears. Draw $`k`$ copies of the chart and $`S`$ independently given $`Y`$. On the event that the $`k`$ sign classes differ pairwise, whenever of positive probability, the chart tuple has the original product law by Chart Joinings. Indeed its marginal joining before imposing distinction is invariant under all rational clocks, as only $`Y`$ is used to sample the charts. The distinction is itself invariant. Each resulting chart marginal is absolutely continuous with respect to its original law and thus the same by shear ergodicity.

   One can further reweight these distinct copies by any integrable nonnegative real-shear invariant weight of positive mean. The marked tuple still has product law by Step 5 and absolute continuity. This allows the weight to require $`S=1`$ in every copy even though $`S`$ need not be invariant under the other clocks.

7. **Step 7 [uses 6].** Write $`D_R`$ for the identity miss of $`R_N`$ in the limit. On $`D_R=1`$ the subprobability $`M_Y`$ is purely atomic. In fact, on the invariant event where the diffuse mass is positive, sample two copies conditional on $`Y`$ from the normalized restriction to $`S=1`$ off the atoms. The new law is of the form allowed in Step 6 by weighting with the inverse squared mass on that event. It yields the original chart product. Conditional independence gives the original hit probability $`1-p`$ under the normalized restriction, almost surely, contradicting the forced hit on $`D_R=1`$ if this overlap has positive probability. Here forced hitting follows from joint miss $`o(1)`$ as in Posterior Step 5.

   On the invariant event where $`M_Y`$ has at least $`k`$ atoms, sample $`k`$ copies at the top distinct atoms, randomizing ties, using $`S=1`$ for each. Again this is absolutely continuous reweighting of distinct copies, equivariant for rational real shears, since each selected atom has positive joint mass with $`S=1`$. Hence

```math
\Pr(D_R=1,\ \#\mathrm{atoms}(M_Y)\ge k)\le (1-p)^k.
```

Thus the top $`m`$ atoms of $`M_Y`$ locate $`\bar A`$ exactly on $`D_R=S=1`$ outside probability $`(1-p)^{m+1}`$. Use measurable tie ordering and pad with defaults.

8. **Step 8 [uses 2,7].** The field generated by $`M_Y`$ has entropy zero for every fixed shift $`L\tau`$, by [Posterior](THM_ADELIC_POSTERIOR.md) Step 7. Add a fixed cemetery symbol to fill out the mass and use the conditional law of the sign class on $`S=1`$, cemetery otherwise. Its marginal away from the cemetery is dominated by the original ordinary law. The polynomial covering bound is unchanged at this step size. In particular the finite-valued quantizations of the list in Step 7 are zero-entropy variables, with all their translates.

9. **Step 9 [uses 4,8].** Approximate the list in the separable metric by a finite-valued function of $`M_Y`$ within $`\delta/3`$ except on an arbitrarily small exceptional set. Call its value $`Z`$. Approximate $`Z`$ in probability by a function of a finite cylinder $`J`$ of $`Y`$. Apply Step 4, choosing $`\eta`$ small *after* $`J`$. The approximation works with the original gap bits replaced by those for $`R'_N`$, since the change costs at most $`2|J|\eta`$ in probability. Use a further extraction for all the data below.

   Assign each retained speed independently to observer $`j`$ with probability $`\theta>0`$ for each $`1\le j\le d`$, and to none otherwise. Take $`d\theta<\min(1,\alpha)`$. Write $`X_i`$ for the vector of counts of distinct retained labels by nonempty hit pattern on $`J_i`$, and $`T_i`$ for the vector using only one observer's labels. These vectors admit a joint stationary limit under block shift by extraction, also jointly with the fields in Step 2. Indeed they have bounded expected total, and all fixed block experiments are periodic as in Step 2. Adjoin $`M_Y`$ on the limit as a function of $`Y`$. The approximation to $`Z`$ is a function of $`X_0`$ since the retained gaps are read from that vector.

10. **Step 10 [uses 4,9].** Given the unthinned limit, the channel $`X_i\mapsto T_i`$ for one observer is independent binomial thinning in every coordinate and block. For any fixed finite number of blocks this follows from Step 4 outside a vanishing event before passage to the limit, since the underlying speed sets of hits are then disjoint. Bounded cylinder testing and then measurable approximation give the conditional law.

   The alphabet of $`T_i`$ has finite entropy since each count has finite mean, by comparison to a geometric law. By Posterior Step 8, $`T_0`$ is conditionally independent of $`Z`$ given $`(T_i)_{i<0}`$, applying its entropy argument to this one vector track. The same chain-rule proof works for a countable finite-entropy alphabet by truncation and monotone convergence of entropy. The channel is injective on probability laws. Indeed the joint probability generating function of the thinned vector is that of the original evaluated at $`1-\theta+\theta z_j`$ in each variable, determining the latter uniquely by analyticity inside the unit polydisc. Apply this to the conditional laws given the past with and without $`Z`$, first on a countable set of arguments. It follows that $`X_0`$ too is conditionally independent of $`Z`$ given that noisy past.

11. **Step 11 [uses 7,9,10].** Therefore the past alone predicts $`Z`$ with error at most that of the approximation using $`X_0`$. Indeed given the past, no randomized decision independent of $`Z`$ beats the most probable value. Finite past cylinders with finite count caps then suffice up to arbitrarily small further error. Do this for each of the fixed number of observers and use a union bound. The common top-list failure in Step 7 is charged just once. Joint convergence transfers the resulting open success condition, with distance $`<\delta`$, together with the complement miss, to the finite experiments. The probability of total sample size exceeding $`\alpha N`$ tends to zero by independence. Choose one deterministic allocation for each sufficiently late index by averaging, leaving room for all approximations within $`\epsilon`$. This proves (1).
