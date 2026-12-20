# THM_FINITE_FORCING

[THM_FINITE_FORCING](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses LEM_VERTICAL_TILT, THM_SOLENOID_REALIZATION].** Let a Solenoid Realization table have zero miss at radius one. Fix any compact frame patch with a chosen basis. Use any of the [vertical tilts](LEM_VERTICAL_TILT.md), including the original law. Then almost surely, on some primitive line $`v`$ with $`X_v>0`$ there is a **finite certificate**: finitely many pairs $`(\ell,b)`$ with

```math
b\mid W_v,\qquad |\ell Y_v|<b
```

such that the array law at $`(X_v,J_v,R_v z)`$ gives probability one to at least one of these bits being set. This assertion is conditional on the ordinary data and the joint coefficients. Moreover, for each fixed $`r`$ of Vertical Tilt and every $`\epsilon>0`$ a common cutoff $`D`$ suffices on a set of probability at least $`1-\epsilon`$ for each tilt: one may require $`|v|,\ell,b\le D`$. Use normalized positive-mass patches for this probability statement.

2. **Step 2 [uses 1].** Zero miss persists under every tilt. For finite tilts this follows by absolute continuity. For an infinite tilt the distribution of **all** tests using $`b\le B`$ agrees exactly with that under the tilt through primes $`\le B`$. Indeed the horizontal row, real frame and joint coefficients retain their full laws, the array sampling does not read the vertical row, and $`W_v`$ is queried only modulo $`b`$. Under the finite tilt the probability of missing these tests is at most

```math
C_r\sum_{b>B}\sigma_b
```

by Vertical Tilt (1), with patch dependence allowed. The tail tends to zero.

3. **Step 3 [uses 2].** Condition on the frame and joint coefficients. The sum of the line hit probabilities is finite almost surely by (1) of Vertical Tilt. Since line samples are conditionally independent and the miss probability is zero, some line has hit probability one. Call all such lines forced. There are finitely many and each $`Y_v`$ is nonzero almost surely. These conclusions hold under each tilt separately.

4. **Step 4 [uses 3].** Suppose on a set of positive probability there is no finite certificate. By countability choose a fixed finite nonempty set $`T`$ of directions (up to sign), a number $`\delta>0`$ and a subset of probability $`\eta>0`$ where the forced lines are precisely $`T`$ and every other line has hit probability at most $`1-2\delta`$. Such a gap exists pointwise by summability. At all primes $`p>B`$, enlarge the forbidden directions by the reductions of $`T`$. For all sufficiently large $`B`$ this is allowed by Vertical Tilt with the constant $`r+|T|`$, including when some forbidden directions repeat.

5. **Step 5 [uses 4].** Keep only the following requirements of the original positive-measure set:
   * At each line outside $`T`$ the hit probability using $`b\le B`$ is at most $`1-2\delta`$.
   * No line in $`T`$ has a finite certificate using just denominators with prime factors at most $`B`$.

   These requirements still have joint probability at least $`\eta`$ under the enlarged tilt. They are measurable using the real frame, $`I,z`$ and only the $`W`$ coordinates at primes $`\le B`$, all of which retain their joint law. Under the new tilt, on every line in $`T`$ only these denominators can occur. They are almost surely finite in number since each $`W_{v,p}`$ is nonzero almost surely (at any fixed prime we have absolute continuity), and then so are the active multipliers since $`Y_v\ne0`$. Thus no such line is forced on this event. Some other line must be forced, by Step 3. It needs hit probability at least $`2\delta`$ using $`b>B`$. This contradicts the upper bound $`C_{r+|T|}\sum_{b>B}\sigma_b\to0`$ for the expected total raw hits with these denominators. This proves the certificate assertion.

6. **Step 6 [uses 5].** The possible prescriptions at fixed $`r`$ form a compact product of finite spaces. The probability of a certificate within cutoff $`D`$ depends only on the factors through $`D`$, so is continuous. It increases pointwise to one and hence uniformly by compactness. This does not give one uniform finite window of full coverage.

7. **Step 7 [uses 1–6].** For example, enumerate all primitive directions. At each sufficiently large prime forbid the reductions of the first $`\lfloor\sqrt{\log\log p}\rfloor`$ directions. Now almost surely every ordinary direction $`v`$ simultaneously has $`W_v`$ with only finitely many positive integer divisors. The vertical row law is singular relative to the original one: for even one fixed primitive direction, original divisibility events at distinct primes are independent of probabilities $`1/(p+1)`$ and occur infinitely often. The table still covers under this law. In the original sampling, a finite forced hit need not mean a single bit has probability one. The assertion concerns the union under one conditional array.
