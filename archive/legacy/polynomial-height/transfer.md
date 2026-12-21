# From the product law back to runner time

[Main results and proof index](README.md)

## 8. Transfer of the moments, including external weights

We specify a weighted version so the proof can be used with additional rows. We will use both the constant weight one and the external products from [the remainder](remainder.md). Use a nonnegative finite measure on the runner sample, of reference mass $`0\le a_*\le O(1)`$. On the base and modulus coordinates suppose that after the box replacement of §1 its measure has a kernel $`\nu_x`$ relative to $`dx`$ satisfying

```math
\nu_x\{y\bmod q=z\}=(a_*+O(N^{-K'}))q^{-r}
  \quad(z\bmod q,\ q\le N^K). \tag{23}
```

Here $`K'`$ may be prescribed arbitrarily large at each fixed cutoff $`K`$. The formula is also used with a sandwich of this kind. Specifically one may use a nonnegative measure bounded above by a measure satisfying (23) and bounded below by that upper measure minus a sum of a bounded number of nonnegative measures satisfying (23), of total reference mass $`o(1)`$. The reference mass of the upper measure should be $`a_*+o(1)`$.

The estimates can be imposed on sufficiently fine base cubes, with the mass then spread uniformly in each as in §1. In particular the extra draw of a uniform point inside the cube can be shared by all weights. The optional equalization of the cube probabilities in the unweighted law changes all the densities by a factor within an arbitrarily prescribed inverse-polynomial error of one. The regular sets on the new base coordinates can be made common for a list of weights with uniform bounds. We will impose regularity conditions on this enlarged sample space. Only the hit and center predicates need the small boundary cost of §1 when returning to the original law.

We first justify a local use of (23), at fixed $`x`$. Prescribe the residues modulo a product $`Q`$ of at most three of the $`d_i`$, allowing the empty product, and fix the corresponding basic hit centers $`(u,k/a)`$ when they occur. These are determined by the prescribed data. The integer $`\ell`$ itself need not yet be known. In addition consider any bounded number $`J`$ of centers and arbitrary decisions depending on nested tests (17) at them, also allowing the nested heavy equations in §5. At any prime, after the digits of $`Q`$ are fixed, each center has at most one necessary scalar equation at the next digit, and the probability of agreement at the next two digits is at most $`p^{-2}`$ in the ideal law. This follows from primitivity of the normal. All required primes exceed $`j`$ and are at most $`N^A`$. The total error of ignoring information beyond the first fresh digit is $`O(J\sum_{p>j}p^{-2})`$, in units of $`Q^{-r}`$ under (23) and in conditional probability under the ideal law. Indeed the union bound uses only the individual modulus $`Qp^2`$. Decisions can be evaluated by setting those more stringent agreements to false.

For the remaining tests mark a prime active if any of its at most $`J`$ equations holds. The ideal probability of activity is at most $`J/p`$. We give a sandwich argument which also transfers arbitrary joint decisions on the activity records and the first fresh digit at each active prime. Use bands

```math
N^{A 2^{-l-1}}<p\le N^{A 2^{-l}}, \qquad l=0,1,\ldots,
```

ending when there are no relevant primes. The sum of reciprocals in each band is bounded absolutely by the dyadic estimate used in (16). For a band let $`X`$ be its number of active primes, of ideal mean $`\lambda_0\le C' J`$. Use an even integer $`k_l`$ between $`K_1+l`$ and $`K_1+l+2`$. For each pattern with at most $`k_l`$ active entries require the prescribed active records and majorize inactivity of all other primes by the Bonferroni sum through order $`k_l`$ on their active count. This is nonnegative with error bounded by the next binomial coefficient. For the overflow pattern $`X>k_l`$ use $`\binom X{k_l+1}`$. Summing the mean excesses of the pattern majorants in this band costs at most

```math
(\exp(\lambda_0)+1)\lambda_0^{k_l+1}/(k_l+1)!.
```

Indeed after prescribing the active records, the rest are independent, and summing the probabilities of the prescriptions alone costs at most $`\exp(\lambda_0)`$. The overflow majorant itself has mean at most $`\lambda_0^{k_l+1}/(k_l+1)!`$. Thus one can declare any overflow accepting for an upper bound on the desired decision. Multiply the band majorants and sum over the accepted patterns. The total mean excess tends to zero as $`K_1`$ tends to infinity for fixed $`J`$. It is bounded by the product of one plus the displayed errors minus one, plus the probability of any overflow, also bounded by the sum of those errors. The same upper bound construction for the complementary decision gives the lower estimate.

Each expanded term uses at most $`2k_l+1`$ primes in the indicated band, so the extra modulus is at most $`N^{A\sum_{l\ge0}(2k_l+1)2^{-l}}\le N^{A(4K_1+14)}`$. The number of terms is polynomial in $`N`$ as well. Indeed the product bound gives polynomially many choices of the support by unique factorization, and the assignments modulo its product also number at most a polynomial since $`r`$ is fixed. The choices within a support, including whether each entry is a prescribed or a Bonferroni entry, are bounded by a fixed exponential in its cardinality, also polynomial. Empty bands introduce no extra choice. Thus for $`K>\max(5A,3A+A(4K_1+14))`$ and sufficiently large $`K'`$ we can integrate the whole sandwich by (23) with negligible additional error. This gives transfer of the desired decision with error $`o(1)Q^{-r}`$, multiplying the ideal conditional probability by the mass factor $`a_*Q^{-r}`$. For the version with upper and error measures, apply this argument separately to the expectation of the **nonnegative decision** in each such measure. The number of centers $`J`$ may increase sufficiently slowly, in particular through $`3+C/\delta_0`$, by choosing the thresholds in (14) sufficiently slowly.

**Scale of the errors.** The arbitrarily accurate power saving in (23) is used for the polynomial number of signed terms. By contrast the remaining error $`o(1)Q^{-r}`$ is summed only over residues realizing the basic tuple. It is therefore $`o(1)`$ times the ideal probability of that tuple. The latter probabilities have bounded sums on the regular bases by §7. There is no factor of $`N^3`$ on the remaining error.

### Coupling the large primes

We now work in the ideal law, conditional on the basic labels and the residues modulo $`Q=\prod_i d_i`$ for a tuple of at most three rows at **distinct nonheavy centers**, with $`\Lambda(x)\le C`$. The conditional decisions are their full masks and $`B`$. We claim that in the integrated first and second moments they may be replaced by the product of the $`U_i`$ weights and the factor $`b(x)`$, with total error $`o(1)`$. In the independent third moment the same replacement is an **upper** bound up to $`o(1)`$. The product of the $`U_i`$ is evaluated with its actual common small-prime digits and then averaged, as in §7.

First make the competitor omissions of §6 with the costs proved there. At primes outside $`U_0`$ dividing $`Q`$, ignore all additional digit requests and all heavy tests using one of these primes, by declaring any such further agreement false. This increases avoidance. In the individually averaged masks and in $`b(x)`$ this costs $`o(1)`$ uniformly by (16), since there are at most $`3+C/\delta_0`$ centers. Comparing to the original joint decisions requires additional care for the lower estimate, since some digits are forced by the other rows.

For a mask at $`i`$, the extra condition at any such $`p`$ requires $`p\mid\ell_i`$. For $`p`$ in its own $`d_i`$ the summed integrated single and distinct-pair costs are $`o(1)`$ by the subgrid bound and (16). For primes supplied by a second row $`v`$, sum the same distinct-pair bound over $`p\mid d_v`$, again using (16).

For a heavy center $`z`$ requiring a given congruence modulo $`p`$ its occurrence as a heavy center is majorized by

```math
\delta_0^{-1}\sum_{w\text{ short at }z} 1/d_w.
```

Here $`w`$ runs over the active $`m=1`$ basic labels at that center. The congruence implies $`a_w(u_w\cdot y+z)\equiv0\bmod p`$, since $`z`$ is $`p`$-integral whenever the congruence is used. This implication holds even for $`p\mid a_w`$. As $`z=k_w/a_w`$ runs through the centers of $`w`$, the resulting condition $`a_wu_w\cdot y+k_w\equiv0\bmod p`$ gives a grid with spacing $`p/a_w`$ in the lifted variable $`u_w\cdot(x+y)`$, radii $`cd_w/(Na_w)`$ and weights $`1/d_w`$. Its overlap with the row $`i`$ supplying $`p\mid d_i`$ is at most $`(2c/N)^2/p`$ on distinct centers. Sum by (16) and the choice of $`\delta_0`$. This gives $`o(1)`$ for the first moment. For the second moment we will use a separate bound for the cost of deleting heavy tests, below.

At each remaining prime $`p\notin U_0`$, the unknown probes for the distinct centers are individual linear equations modulo $`p`$, with deeper conditions nested in them. Except when two equations define the same hyperplane, the probability of simultaneous activation of any pair is at most $`1/p^2`$. For coincident equations use $`1/p`$. For nonparallel normals coincidence requires divisibility by a nonzero two-row minor. On one direction it requires divisibility of the numerator of the nonzero difference of the reduced centers. All these integers have polynomial size on the base cube.

For clarity let $`\mu`$ be a joint record law at one such prime and $`\pi`$ the product of its marginals. Each single record has one null value. With $`A_i`$ denoting a non-null record, one has

```math
\lVert\mu-\pi\rVert_{\mathrm{TV}}
  \ll\sum_{i<k}\big(\mu(A_i\cap A_k)+\pi(A_i\cap A_k)\big).
```

Indeed the mass of configurations with two or more activations is bounded by the indicated pair sums. On singleton configurations the equal marginal laws give discrepancies bounded by the corresponding marginal masses from multiple activations. Their total costs at most twice the pair sums. The null configuration follows by conservation of mass. This treats the deeper records without presuming conditional independence when one equation holds. Sum over primes using (16), and compare both the desired law and the law retaining the heavy group together with the product of all center marginals. The total cost is bounded by $`O(J^2)`$ times the sum of $`\sum_{p\ge P}p^{-2}`$ and the uniform bound in (16). This is $`o(1)`$ with $`\delta_0`$ chosen sufficiently slowly. Coupling each prime separately is legitimate by product structure. This proves the claimed replacement apart from the second-moment loss discussed next.

### The second-moment loss

Flag a nonheavy basic hit of row $`i`$ when the first congruence for some heavy center holds modulo a prime outside $`U_0`$ dividing $`d_i`$. This flag is decided on the basic hit **before** asking for extra digits. It depends only on $`x`$ and $`y\bmod d_i`$. We just proved that the integrated expected count of flagged basic hits is $`o(1)`$. On the regular bases under consideration write $`X`$ for the count of nonheavy fully masked hits and $`X_f`$ for its flagged part. In the ideal law

```math
\int X^2=O_c(1),\qquad \int X_f^2=o(1).
```

The first estimate uses the distinct-center grid bound. For the second, graph edges cost $`o(1)`$ by the same bound, and for independent pairs we can bound both full masks by basic hits. Condition on $`x`$ and the earlier $`d_i`$ and keep just its flag. The sum of conditional probabilities of all possible later independent basic hits is $`O_C(1)`$ by (22) and the nonnegative extension, including $`m=1`$ later hits by $`\Lambda(x)\le C`$. The earlier flagged hits have total mass $`o(1)`$ as asserted. This proves both estimates, so $`\int X X_f=o(1)`$. To restore the omitted heavy tests in a pair lower bound, first restore the masks themselves, at the distinct-pair costs just proved and with the heavy condition bounded by one. The remaining difference requires a flag on at least one fully masked hit. Its cost is at most $`2\int X X_f=o(1)`$. This completes the coupling proof.

All $`o(1)`$ errors in the comparison of decisions, conditional on a prescribed basic tuple, multiply its basic probability. The sums of those basic probabilities on independent tuples are bounded on our regular bases by §7. At first and second order, the omitted restrictions that only had integrated bounds cost $`o(1)`$ even on an arbitrary subset of those bases. These facts justify summing the conditional comparisons. The CRT argument preceding the coupling transfers the exact decisions first, so the distinct-center and flagged-hit estimates in the coupling proof need only hold in the ideal law.

### The interface

Let $`G`$ be any subset of the regular bases with $`\Lambda(x)\le C`$ and define

```math
F=\{x\in G\}\cap B,\qquad p=\int_G b(x)\,dx.
```

For the moment estimates (24) we may also omit $`B`$ and take $`b=1`$. Write $`I_3`$ for the number of ordered independent triples of active indices in the nonheavy fully masked residual count $`X`$. Combining (20) and §8 gives, in the runner law or with any of the weights (23), including the sandwich version,

```math
\begin{aligned}
  \mathbb E_\nu \mathbf1_F &= a_*p+o(1),\\
  \mathbb E_\nu \mathbf1_F X &= a_*p\lambda+o(1),\\
  \mathbb E_\nu \mathbf1_F (X)_2 &= a_*p\lambda^2+o(1),\\
  \mathbb E_\nu \mathbf1_F I_3 &\le a_*p\lambda^3+o(1),
\end{aligned} \tag{24}
```

where $`(X)_2=X(X-1)`$. For the second moment the extra graph pairs cost $`o(1)`$ by §3. All assertions hold uniformly for $`G`$ as stated. The zeroth moment follows just by the local sieve on the heavy centers. Basic hits at heavy centers from the classes $`m>1`$ have total probability $`o(1)`$ on $`\Lambda\le C`$, by (12) at $`h=1`$ and the number of heavy centers. Retain the heavy avoidance condition $`B`$ for the following implication. If $`G`$ is also a core avoidance set, $`X=0`$ on $`F`$ implies avoidance of the whole rational family outside an exceptional set of measure $`o(1)`$ in the runner law. This uses the fact that full masks retain the union at each center separately.

The choice of slowly varying parameters can be made as follows. At a fixed large $`j`$ the graph and large-prime reciprocal errors have upper limits $`O(\gamma_0)`$ and $`O(e)`$ respectively. All genuine powers of $`L`$ or $`N`$ in error denominators can be made arbitrarily large in comparison with constants depending on $`j`$. The long-period reciprocal sum in §5 tends to zero already at fixed $`j`$. For fixed $`C`$ choose $`l_0`$ in (14) growing sufficiently slowly with $`j`$, for instance with $`2^{2l_0}\le j^{1/10}`$, and let the concentration tolerances tend to zero slowly after (14). The sieve accuracy and polynomial cutoffs are then fixed for this $`j`$ and fit the original available exponents eventually. To allow $`C\to\infty`$ one can take limits for each fixed $`C`$ first, then increase it sufficiently slowly. For instance, the uniform bound in (16) is $`O(e+1/\log L)+O_j(L^{-e}/\log L)`$, with an absolute constant for the first term. The above choices allow $`J^2 e\to0`$ and $`J/j\to0`$ at fixed $`C`$. The graph cost is $`O(\gamma_0)+o_j(1)`$ after division by $`N^2`$. The term $`o_j(1)`$ here tends to zero at fixed $`j`$. The choices used in (14) cost $`O(1/l_0)`$ and the errors from long rows, even multiplied by the required powers of $`1/\delta_0`$, vanish at the fixed stage. None of the estimates divides by $`b(x)`$ on the large regular set. Thus even when $`r,A`$ are allowed to increase in the [outer selection](remainder.md), one can first choose $`C`$, then $`j`$ and the inner accuracies sufficiently large for each fixed outer stage. All remaining size restrictions are imposed before choosing $`N`$ at that stage.

## 9. The mass available on the conditioning event

Use $`c=1`$. The set $`G`$ consists of all regular bases avoiding the core with $`\Lambda\le C`$, where $`C`$ tends to infinity sufficiently slowly. The base avoidance measure is at least $`\eta-o(1)`$ by §1. Write $`r_0=|V|/N`$ for the retained rational family, including its core. We have

```math
\liminf p>0,\qquad p\ge 1-2r_0+\lambda-o(1). \tag{25}
```

Indeed the part with $`\Lambda\le C_0`$ for fixed $`C_0>8/\eta`$ has base measure at least $`\eta/2`$ eventually, and (15) applies there. For the other bound use a union bound for the core hits and the basic $`m=1`$ hits at heavy centers. The total of their means plus $`\lambda`$ is at most $`2r_0`$, by the definitions of the masks and the means in §§6–7. The further losses in base measure are $`o(1)`$ and $`2/C`$.

Here $`p`$ is a reference probability in the ideal law. The zeroth estimate of (24) with unit weight gives $`\Pr(F)=p+o(1)`$ in runner time with the cube randomization. Continue to [the conditioning argument](conditioning.md).
