# Independent packets on the projected roots

[THM_PROJECTED_ROOTS](../claims.jsonl) · AI-assisted proof for independent review.

**Step 1 [uses OBJ_PROJECTED_ROOTS].** Take $`N\to\infty`$, $`|V|\le N`$ distinct positive integer speeds. Let $`G=\prod_i B_i`$ for pairwise coprime positive integers $`B_i>1`$, depending on $`N`$. Write

```math
L_i=\{v\in V:B_i\nmid v\},\qquad \tau=\sum_i(|L_i|/N)^2.
```

Use a fixed gate as in [Assigned Primes Step 2](THM_ASSIGNED_PRIMES.md), with $`d,M`$ fixed positive integers and $`R>0`$. Given $`x=Gt\bmod M\in[0,M)`$ the time is $`t=(x+Mj)/G`$, $`j`$ uniform modulo $`G`$. Put each observed letter $`(v,n\bmod M,N(dvt-n))`$ at its **projected root**

```math
r=Gn/(dv)-Mj.
```

The root is a real number, with no reduction modulo $`M`$. It labels the entire packet since distinct centers at one lift give distinct roots. Only finitely many potential roots need consideration as $`0\le j<G`$, $`0\le x<M`$ and $`|x-r|\le RG/(Ndv)`$. The count of occupied roots is $`C`$.

**Step 2 [uses 1]. Theorems.** Given $`x`$, the law of the entire array of words, including empty words, differs from the product of its individual root laws by

```math
\mathbb E_x\,d_{\mathrm{TV}}\ll R^2\tau. \tag{1}
```

This bound is finite, with an absolute constant. It permits any labels divisible by $`G`$.

Suppose now $`G\nmid v`$ for all $`v\in V`$ and $`\tau\to0`$. Set $`u_r=\Pr(r\text{ occupied}\mid x)`$. Then

```math
\operatorname{Var}(\mathbb E[C\mid x])=\mathbb E_x\sum_r u_r^2+o(1). \tag{2}
```

The following are equivalent.

* Either side of (2) tends to zero.
* Given $`x`$, $`C`$ has asymptotically Poisson law of its unconditional mean in expected total variation.
* [Assigned Primes (1)](THM_ASSIGNED_PRIMES.md) holds for every fixed finite classification of the words on this gate into packet types. Use the finite alphabet there, with a uniformly bounded number of error intervals per label and residue. The classes depend on those letter words alone.

There is no assumption on $`p_*`$, the heights or the size of $`G`$. A partition of the labels into groups of $`o(N)`$ labels with coprime denominator supports between groups suffices for $`\tau\to0`$: take the corresponding prime powers together as a single block per group. A connected pattern is also permitted.

**Step 3 [uses 1].** For fixed $`x,r`$, the proposed numerator is $`n=d v(r+Mj)/G`$. Thus membership and every letter at this root depend on $`j`$ only modulo $`G/(G,v)`$, even for the residue test. Letter order and error are determined before reading $`j`$. Write the lift using independent uniform CRT coordinates modulo the $`B_i`$. In any order replace one coordinate at a time by independent copies across the different roots. At the end we have the asserted product law.

**Step 4 [uses 3].** Fix a block $`i`$, conditioning on $`x`$ and every random coordinate except this block. Outside $`L_i`$ the observations are fixed. For each root record just the word of active labels $`v\in L_i`$ there. Before and after the replacement the marginal at every root is the same. Consequently total variation is bounded by twice the sum, in both laws, of the expected numbers of ordered pairs of different roots with nonempty active words. Indeed in testing a function $`|f|\le1`$ subtract its value on the empty array and the sum of the single-root increments from that value. The remainder vanishes on zero or one nonempty word, and has absolute value at most $`2+2k\le4k(k-1)`$ on $`k\ge2`$ such words. Use the factor $`1/2`$ in the distance. For the joint probability of any two given root events the same argument, or just the event itself, bounds its change by the same two-root charges when both active words can affect the test. More precisely subtract the two single-root terms for this pair, bounding the remainder by four times their joint active indicator.

**Step 5 [uses 3–4].** In either intermediate law for two distinct roots $`r,s`$, before conditioning, the two lifts are distributed as $`j,j+h`$ modulo $`G`$ with $`j`$ uniform and $`h`$ independently uniform in the subgroup carried by the already replaced blocks. This is the same law for every $`r\ne s`$. Hence, summing the bound of Step 4 over roots and integrating, we can use **one pair of lifts** for the whole sum. Taking an integral lift of $`h`$ does not change the root or any mark because adding $`G`$ to a lift adds $`Mdv`$ to its numerator.

For fixed $`v,w\in L_i`$ the resulting sum counts hits at $`t`$ and $`t+Mh/G`$, requiring

```math
n/(dv)\ne n'/(dw)-Mh/G.
```

Its mean is at most $`4R^2/N^2`$. Indeed $`dMh/G`$ is uniform on a subgroup of the circle independent of the uniform phase $`dt`$ modulo one. If its order as a subgroup is $`D`$, the nonzero-difference calculation of [Assigned Primes Step 5](THM_ASSIGNED_PRIMES.md) applies with mesh denominator $`\mathrm{lcm}(v,w,D)`$, including $`D=1`$. Equivalently use [Digit Avoidance (6)](../../archive/legacy/digit-avoidance/README.md#3-projected-centers). Summation over $`v,w`$ and then $`i`$ proves (1). For any mark property, write $`A_r`$ for its indicator at an occupied root, zero on the empty word. The pairwise version of Step 4 gives in addition

```math
\mathbb E_x\sum_{r\ne s}|\operatorname{Cov}(A_r,A_s\mid x)|\ll R^2\tau. \tag{3}
```

**Step 6 [uses 2, THM_PACKET_PAIRS].** Under the extra hypotheses the list is sparse in translated progressions of length $`O(N)`$. If $`cN`$ labels lie in a progression of length $`\le C_0N`$, every maximal prime power of $`G`$ divides all but at most $`N\sqrt\tau`$ of those labels. Thus every maximal power of a prime $`p>2C_0/c`$ divides the step by counting progression indices, and then divides every term. The bounded set of smaller primes accounts for at most $`O_{C_0,c}(N\sqrt\tau)`$ nonmultiples in total. This contradicts the absence of multiples of $`G`$.

Write $`C_A=\sum_r A_r`$ and $`u_{r,A}=\mathbb E[A_r\mid x]`$. For a fixed word type as in Step 2, [Packet Pairs](THM_PACKET_PAIRS.md) gives $`\operatorname{Var}(C_A)=\mathbb E C_A+o(1)`$, with the same approximation as in [Assigned Primes Step 4](THM_ASSIGNED_PRIMES.md). Conditioning and applying (3) yield

```math
\operatorname{Var}(\mathbb E[C_A\mid x])
  =\mathbb E_x\sum_r u_{r,A}^2+o(1).
```

This includes (2) by taking all occupied words.

**Step 7 [uses 2,6].** If the right side of (2) vanishes then all type means concentrate since $`u_{r,A}\le u_r`$. After the product replacement, approximate each root's Bernoulli occupancy by a Poisson variable of mean $`u_r`$ with independent types of the original conditional proportions. This costs $`O(u_r^2)`$ in total variation per root, by comparing the probabilities at zero and one and bounding the remaining tail. The sums are independent Poisson by type. Replacing the conditional means by their unconditional means costs at most the sum of the mean absolute changes, by independent Poisson addition. All errors vanish in mean. Conversely for the unmarked count, the squares of $`C`$ are uniformly integrable by [Prefix Step 2](LEM_ADELIC_PREFIX.md). Thus conditional total variation convergence gives convergence of the conditional means to the unconditional ones in mean square by truncating both counts at a fixed cap first. This proves the equivalences.

**Step 8 [uses 6–7]. A transition with height.** In the ordinary gate $`M=d=R=1`$, conditional Poisson therefore follows from any of the concentration criteria of [Projection Cuts](../../archive/legacy/projection-cuts/README.md#1-the-projection-theorem), together with the hypotheses for (2). In particular with $`D_0=\min_v G/(G,v)\to\infty`$ one may take

```math
\max v\le NG\exp(D_0^{o(1)}).
```

For any fixed $`\eta>0`$ there are examples with $`\max v\le NG\exp(D_0^\eta)`$ where the conditional conclusion fails, even though the active denominator supports of the groups are disjoint and every denominator is a single large prime.

Indeed take [Projection Cuts, Heights §§2–5](../../archive/legacy/projection-cuts/heights.md#2-choosing-the-divisors). In its dyadic class $`\mathcal R`$ of $`r=nd`$, keep only $`n`$ for which $`[T/n,2T/n)`$ lies wholly inside $`[D,D^2]`$. This keeps every good product and every switched interval in the proof of (10), since $`d`$ is central there and the switching ratio belongs to $`[D^{-0.04},D^{0.04}]`$. Thus a positive proportion is retained and that proof applies unchanged using the new size of $`\mathcal R`$. Each remaining $`n`$ has at least $`\gg D/\log D`$ different prime choices of $`d`$, so each denominator group has relative size $`O((\log D)/D)`$. Hence $`\tau\to0`$ by summing the group sizes, while the cited variance lower bound still applies. This proves failure by (2). The use of projection variance here is essential: independence across distinct projected roots alone allows non-negligible probabilities at individual roots.
