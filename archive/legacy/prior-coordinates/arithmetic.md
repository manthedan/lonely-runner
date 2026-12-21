# A forecast of arbitrarily many residue digits at a fixed lead

[Statement and proof index](README.md)

## 1. The finite experiment

Take sets $`V=V_N`$ of at most $`N`$ distinct positive integer speeds as $`N\to\infty`$. Let $`B=B_N\ge1`$, and for each prime $`p`$ let $`m_{p,N}`$ be an integer. Put

```math
x_v=v/B,\qquad u_{v,p}=p^{-m_{p,N}}v.
```

Assume the following.

* The values $`x_v`$ are tight in $`(0,\infty)`$ and, separately for each fixed $`p`$, the differences $`\nu_p(v)-m_{p,N}`$ are tight in $`\mathbb Z`$. Tightness means that for each $`\epsilon>0`$ a fixed compact subset contains the indicated values with at most $`\epsilon N`$ exceptions for all sufficiently large $`N`$.
* Reduced pair heights satisfy

```math
\#\{(v,w)\in V^2:\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
  \qquad\text{for every fixed }J>0. \tag{1}
```

* At uniform $`t`$ in $`[0,1)`$ the original speeds almost cover,

```math
\Pr\{\|vt\|>1/N\text{ for every }v\in V\}\longrightarrow0. \tag{2}
```

Use in addition $`\beta`$ independently Haar in $`\widehat{\mathbb Z}`$. For $`v\in V,z\in\mathbb Q`$ put

```math
s=NB(t-z),\qquad a=v(\beta-z).
```

An ordinary hit has $`a\in\widehat{\mathbb Z}`$ and $`|s|x_v\le1`$, equivalently $`vz\in\mathbb Z`$ and $`|t-z|\le1/(Nv)`$. Its target coordinates are

```math
\lambda_p=a_p/u_{v,p}=p^{m_{p,N}}(\beta_p-z).
```

They depend only on the center $`z`$ and the sample, even if many speeds use it.

**Corollary 2.** On some subsequence there is a fixed $`T>0`$ with the following property. For each fixed lead $`H>0`$ there is a finite $`L=L(H)`$ such that for **each** positive integer $`M\ge2`$ one can make a list of at most $`L`$ elements of

```math
\prod_{p\mid M}\mathbb Q_p/M\mathbb Z_p
```

using only bounded observations in $`s<-T-H`$. With probability greater than $`1/7`$ for all sufficiently large indices on the subsequence, the list contains the residue tuple of an ordinary hit with $`|s|\le T`$. The list length is independent of the number of target primes and digits.

For each $`H,M`$ one rule on the subsequence suffices. Its input consists of finitely many capped counts of roots in bounded intervals at the indicated earlier times, compact speed ranges and finite bins of the speed labels, with $`a\in d^{-1}\widehat{\mathbb Z}`$ and $`d\cdot a`$ read modulo a fixed integer, for a fixed $`d\ge1`$. The label bins may use intervals of $`x_v`$ and compact open tests and their complements on finitely many of the tags $`u_{v,p}`$. The output menu is finite. All bounds on the observations and menu can depend on the subsequence, $`H`$ and $`M`$. Thus although the experiment uses a quotient sample $`(t,\beta)`$, only finite residue tests are needed on the recorded coordinates. The orientation of $`s`$ agrees with [the earlier forecast](../forecast/README.md).

## 2. The limit

Use the [return process](../cluster-pairs/process.md#1-roots-and-clusters) at scale $`B`$, keeping every tag $`u_{v,p}`$ as an additional label in $`\mathbb Q_p\cup\{\infty\}`$ with the one-point compactification. The countable product of these spaces is compact metrizable. Write $`b_v`$ for the full label including $`x_v`$. Pass to a subsequence with a joint limit of the raw counting measures and a vague limit $`\rho`$ of $`N^{-1}\sum_v x_v\delta_{b_v}`$ on compact speed ranges. The cited construction gives the [raw bound](README.md#1-the-process), stationarity and rational dilations. It also gives joint convergence for bounded window counts with null boundaries and for grouping roots at equal times. By (1) and [the cluster pair theorem](../cluster-pairs/README.md#1-the-theorems), the limit has the required exact factorial pair measure.

For each fixed $`p`$ the limiting label measure has no mass on zero or infinite tags. Indeed on a compact speed interval the empirical weights are bounded by a constant times $`1/N`$, and outside a sufficiently large compact annulus of $`\mathbb Q_p^\times`$ the count is arbitrarily small in units of $`N`$. Such annuli and their complements are open and closed in the compactified space. Exhaust the speed ranges and use the raw bound. At every finite center the displayed formula for $`\lambda_p`$ holds. It passes to grouped clusters on the compact tag annuli by continuity, and by countable exhaustion it holds for all the roots of a cluster simultaneously.

For a shear by $`c\in\mathbb Q_p`$, translate the finite coordinate of the original compact quotient sample by $`p^{-m_{p,N}}c`$ at $`p`$ alone. This preserves the law and adds $`c u_{v,p}`$ to $`a_p`$. On a compact open tag annulus the transformation is continuous with compact inverse images on compact observation windows. Pass to the limit on these restricted tests, then exhaust the finite nonzero tags. This proves shear invariance. Thus all the hypotheses of [Theorem 1](README.md#2-main-result) hold.

An ordinary hit in any compact speed interval bounded away from zero with continuity boundaries is a finite-window event with null boundaries by the raw intensity bound. Outside such intervals the probability of a hit at finite $`N`$ is at most twice the number of omitted labels divided by $`N`$, hence arbitrarily small by tightness. Thus (2) gives an ordinary hit almost surely in the limit. Also $`\int x^{-1}\,\rho(db)\le1`$, so the expected number of distinct hitting clusters is at most two. The [certain hit theorem](../forecast/forced.md#2-certain-hits), with the entire probability space as its invariant event, gives probability at least $`1/6`$ of an actual ordinary hit occurring at a time atom of the natural compensator. Here $`R(C)`$ in that theorem is the supremum of $`1/x`$ over integral roots of the mark, or zero for none. Replacing a supremum at its boundary by an actual witnessing root does not affect the claim, since $`\eta`$ has Lebesgue time factor.

## 3. Transfer of the list

Fix $`T`$ sufficiently large that this last probability with the added restriction $`|s|\le T`$ is greater than $`1/7`$. At cutoff $`u=-T-H-1`$ take the list of tuple atoms from [Theorem 1](README.md#2-main-result), in any measurable enumeration. Every such hit lies on the list almost surely. Increase the length $`L`$ of an initial part until the probability of a hit in $`|s|\le T`$ using a tuple in this part is greater than $`1/7`$. This choice precedes $`M`$.

Now fix $`M`$. Reducing the list to the stated quotient gives the same lower bound, since every equality still holds. This new list has countably many possible values. It can be replaced with arbitrarily small probability of error by a finite-menu rule on counts of the form in §1. Indeed discard all but a finite menu of sufficiently high total probability and approximate its level sets in probability by a finite algebra of past cylinder observations. The usual augmentation at $`u`$ is contained in the completion of the natural observations up through $`u+1/2`$, strictly earlier than $`-T-H`$. The stated counts with continuity boundaries generate these observations up to completion, by finite-coordinate exhaustion, label refinement and absence of roots at any fixed boundary time. One can use disjoint cells of the approximating algebra for a rule. Choose the approximation to keep a strict margin above $`1/7`$.

In testing success now further restrict the witnessing root to a compact speed range with continuity boundaries and compact open annuli of the tags for $`p\mid M`$, large enough to retain a strict margin. This is possible by exhaustion. The success event for the resulting rule is a continuity event in the raw counting measures. On the restricted annuli each test of membership of $`a_p/u_{v,p}`$ in one of the finitely many output classes is open and closed, and the time and hit boundaries have zero mass. Hence the success probability at finite $`N`$ on the chosen subsequence eventually exceeds $`1/7`$. Removing the extra restrictions on scoring can only increase it. This proves the corollary.

For comparison, with a list independent of the scored sample and $`M=2^k`$, success at bounded length tends to zero in the iterated limit $`N\to\infty`$ then $`k\to\infty`$. For a fixed $`v`$, conditional on its hit, the numerator $`vz`$ modulo $`v`$ is uniform. Indeed each residue has interval length $`2/(Nv)`$ after combining the two endpoint lifts at zero. Conditional on that residue, $`a_2=v\beta_2-vz`$ is uniform on its corresponding coset of $`v\mathbb Z_2`$, independent of which lift was used. Averaging the residues gives the Haar law on $`\mathbb Z_2`$. For $`|\nu_2(v)-m_{2,N}|\le R`$ the probability of matching a single output class is therefore at most $`2^{R-k}`$. Summing the interval probabilities gives at most $`2L\,2^{R-k}`$ from these labels. The others cost at most twice their fraction in units of $`N`$, so tightness proves the claim.

The tight list $`[1,N-1]`$ fails (1). Multiplying it by an arbitrary common integer does not change its reduced pair heights. The proof uses a common start throughout. Arbitrary independent phase offsets on the speeds need not give the stated scaling of the root coordinates or shared coordinates at common centers.
