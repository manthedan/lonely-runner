# Combining powers of seven with all primes from thirteen up

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

## 1. Result

**Theorem.** Let $`m`$ be a positive integer coprime to $`330`$. For every family $`E_k\subseteq\mathbb Z/m`$, $`|E_k|=k`$, $`1\le k\le m`$, there are probability laws $`w_k`$ invariant under all units and [feasible](../bounded-height/README.md#a-finite-question) at $`E_k`$ such that

```math
\sum_{k=1}^m w_k(x)=1\qquad(x\in\mathbb Z/m).
```

For each $`\delta>0`$ the laws also satisfy

```math
\min_k w_k\left\{x:1-\prod_{p\mid(x,m)}(1-1/p)<\delta\right\}
  \ge b_\delta>0,
```

where $`b_\delta`$ is independent of the family and the modulus.

This allows every power of seven together with every power of every prime at least thirteen. The [one-factor theorem](../bounded-height/with-seven/README.md) allowed eleven with at most one factor of seven. The question for all moduli prime to $`30`$ remains open in this argument.

**Consequence.** In [the bounded-height application, Theorem B](../bounded-height/application.md#1-statements), one may allow every finite residue modulus coprime to $`330`$, along with the other data there. Under the same hypotheses one can also allow all finite digits at these primes jointly in the limit, retaining just the divisibility indicators at five and eleven among primes at least five omitted from the modulus sequence. The stability conclusion and the eventual clearance bound for lists of size $`N-1`$ follow. We detail this passage in §5.

We combine three tests for powers of seven with the ordinary tests in [Reflection, Tail §2](../bounded-height/reflection/tail.md#2-local-integer-tests), abbreviated *Tail*. A change to the test depending on an earlier prime allows using seven itself as that prime. It requires a new table of rates. The final exact price check has more than two percent slack.

## 2. Local tests

Write $`\mathcal P`$ for the prime divisors of $`m`$. We can assume they are all primes from seven to a finite cutoff at least 263, except eleven. Indeed enlarge the modulus to $`mD`$ by adjoining omitted primes, pull each $`E_k`$ back, and use each pullback $`D`$ times. For this family the fraction of sets of size at most $`s`$ is at most $`s/(mD)`$, the only size condition used below. Once feasibility and the two conclusions are proved there, average each batch of $`D`$ laws and project. The potentials on lifted inputs provide potentials for the projected laws. A primitive pair projects to a primitive pair, so both projections of the lifted matches are contained in the lifts of the original projections. In pure bins the enlarged doubled projection also has this property. Terminal bounds and child inequalities therefore pass down. Unit invariance passes by lifting units, and deleting prime factors can only decrease the quantity tested in the tail bound. This also handles $`m=1`$.

For a set $`T\subseteq\mathcal P`$ let $`\nu_T`$ be the uniform law conditioned to avoid divisibility by all primes of $`T`$. For a denominator residue $`e`$ put $`T(e)=\{p\in\mathcal P:p\mid e\}`$. We use the following offers at a set $`E`$.

* For each $`e\in E`$ offer $`\nu_{T(e)}`$. This is the [fixed sum test](../bounded-height/large-primes/README.md#4-combining-primes) with potential $`\nu_{T(e)}(A\cap(e-B))`$.
* At a prime $`p`$ fix all coordinates of $`e`$ away from $`p`$, say at $`e'`$, and let $`T`$ be the set of prime divisors there. The offer starts at $`\nu_T`$. The test uses the fraction missing from $`E`$ in this slice **among the units at $`p`$**. At threshold $`u`$ it applies when this fraction is strictly less than $`u`$. In the ordinary test replace the uniform distribution $`\mu`$ at $`p`$ by

```math
(1-\lambda)\mu+\lambda\mu_0,
```

where $`\mu_0`$ is uniform on the multiples of $`p`$. In the tagged test do this with rate $`\eta`$ only when the speed label is divisible by a specified earlier prime $`\ell<p`$ outside $`T`$. In both cases the law on the other coordinates is unchanged.

At seven the ordinary thresholds and the corresponding **total masses** $`w`$ on the multiples of seven are

```math
(u,w)=\left(\tfrac16,\tfrac{24954}{100000}\right),\quad
  \left(\tfrac13,\tfrac{13}{59}\right),\quad
  \left(\tfrac{10}{21},\tfrac2{11}\right).
```

The rate is $`\lambda=(7w-1)/6`$. These follow respectively from [six sums](../seven-quarter/README.md#1-result), [five sums](../bounded-height/seven-powers/README.md) and [four sums](../seven-quarter/four.md). For the first threshold we round the mass down, which is permitted by mixing with the uniform law at a unit sum. There is no tagged test at seven.

For $`p\ge13`$ use the largest base $`P\le p`$ from

```math
13,17,19,23,29,31,37,41,43,47,53,59,61,67,97,131,263.
```

The ordinary thresholds and rates are the rows of [the ordinary table](../bounded-height/reflection/ordinary.txt) for $`P`$, with their proof and integer verification in Tail §§1–2. Thus a row $`P,h,k,t`$ means threshold $`(k-h)/((P-1)h)`$ and rate $`t/(Ph+t)`$. For a tagged test use [the new rows](tag-rates.txt) in the format $`P,h,s,t_1,t_2,\ldots`$. Their thresholds are $`js/((P-1)h)`$ and rates $`t_j/10000`$ starting at $`j=1`$. As in Tail, the missing mass among all residues at the active prime after restricting to unit sums is below $`k/(Ph)`$, taking $`k=h+js`$ in the tagged case. This follows from

```math
1/p+(1-1/p)u\le 1/P+(1-1/P)u.
```

## 3. The tag at seven

The ordinary slice test lifts by averaging over fixed-sum pairs away from $`p`$, as in [the one-factor theorem, §3](../bounded-height/with-seven/README.md#3-dividing-the-missing-fractions). In detail, the first away-coordinate $`x'`$ is sampled uniformly avoiding $`T`$ and the second is $`e'-x'`$. They give a primitive pair away from $`p`$. At a transition their roles become $`2x',e'-2x'`$ in the prescribed order. These maps preserve the sampling law, and projections of matches in each slice are contained in the corresponding slices of the full projections. The pure-bin condition and the actual child bins are the same as in the original problem. Thus the averaged potentials pay the correct child and terminal prices.

For a tagged test track $`r=x'/e'\bmod\ell`$. The first input is tagged at $`r=0`$, the second at $`1`$, and the difference at $`1/2`$. Under doubling before the possible swap one has $`r\mapsto 2r`$, and under swap $`r\mapsto 1-r`$. Use the following modes.

| Mode | Values of $`r`$ | Child before a swap |
| --- | --- | --- |
| $`A`$ | $`0`$ | $`A`$ |
| $`B`$ | $`1`$ | $`C`$ |
| $`F`$ | $`r\notin\{0,1\}`$ | $`B`$ if $`2r=1`$, otherwise $`F`$ |
| $`C`$ | $`2,-1`$ | $`F`$ |

These transitions hold for all $`\ell\ge7`$. In particular $`2,-1`$ avoid $`0,1,1/2`$, and $`4,-2`$ avoid $`0,1`$. At seven the value $`4`$ equals $`1/2`$, which prevents the extra untagged step in Tail §3. Here mode $`F`$ allows a tagged difference. Use the maximum over applicable potentials. The allowed modes respect swaps with $`A\leftrightarrow B`$, and every alternative has an applicable child. The maximum preserves all the needed inequalities.

The [tag verifier](tag.cpp) uses the same rounding, bounds, flags, coefficient tests and scale $`S=10000`$ as [Tail §3](../bounded-height/reflection/tail.md#3-a-weight-depending-on-an-earlier-prime). We give the correspondence to the new transitions. At rounded input counts $`a,b`$, with total $`n=Ph`$, a first tagged input has price $`(S-t)a+tn f`$ for its binary flag $`f`$. The untagged price is $`Sa`$, with the analogous convention for the second input. The total is $`Sn`$. Modes $`A`$ with flag zero and one occupy tables zero and one. Mode $`B`$ uses these transposed. Tables two and three are $`F,C`$. They are symmetric. For lower estimates $`u_1,d_1`$ on doubles and differences from Tail the child corner before a swap is $`(n-u_1,n-d_1)`$. A persisting tag at $`A`$ has child flag at most $`1-f`$ if $`b>k`$. A fresh tag at $`B`$ coming from $`F`$ has flag zero if $`a+b>n+k`$. Otherwise a child flag can be arbitrary.

The final verification in the program checks every potential against zero, loss, each individual price and the ordinary difference ceiling $`Sd_1`$. Mode $`F`$ also has ceiling $`(S-t)d_1+tn\mathbf1_{a+b>n+k}`$. For each transition it checks the source against the minimum of potential minus loss over the entire child box, swapping the arguments for mode $`B`$. The two symmetric tables allow either orientation. Starting from the integer inequalities, complementary offsets and the complementary persistent-flag coupling of Tail §3 give the corresponding inequalities at the actual input densities. This proves feasibility after the same slice averaging as above. All offers are invariant under every unit.

## 4. Assigning shares to the offers

Fix any real price $`f`$ on the residue group. Let $`A_T`$ be its mean under $`\nu_T`$, put $`\Delta_p(T)=A_T-A_{T\cup\{p\}}`$ for $`p\notin T`$, and let $`h(E)`$ be the highest price of the offers at $`E`$. The increments over $`A_T`$ of an ordinary and a tagged offer are respectively

```math
(p-1)\lambda\Delta_p(T),\qquad
(p-1)\eta\big[\Delta_p(T)-(1-1/\ell)\Delta_p(T\cup\{\ell\})\big].
```

These follow by conditioning first on divisibility by $`p`$, and for the second offer subtracting the part not divisible by $`\ell`$.

At each real $`z`$ choose a largest $`E`$ of the input family for which $`h(E)\le z`$, using the empty set if necessary. Let $`u_T(z)`$ be the missing fraction of this $`E`$ on the class $`T(e)=T`$. Let $`T`$ be random with the law of $`T(e)`$ for uniform $`e`$. Its prime memberships are independent with probabilities $`1/p`$. By the cardinality condition in §2, the proportion with $`h(E_k)>z`$ is at least $`\mathbb E_T u_T(z)`$. For $`z<A_T`$ we have $`u_T(z)=1`$ by the fixed sum offer. For $`z\ge A_T`$, if an incremental price above would give total price greater than $`z`$, then $`u_T(z)`$ is at least the threshold of that test. Otherwise some slice would have a smaller missing fraction and give the offer in question. Integrating in $`z`$ between the extrema of $`f`$, we obtain

```math
\frac1m\sum_k h(E_k)\ge
  \mathbb E_T\left[A_T+\int_{A_T}^{\max f}u_T(z)\,dz\right]. \tag{1}
```

Here are the allocation details, following [Tail §4](../bounded-height/reflection/tail.md#4-allocation). For each $`p`$ fix a set $`T_0`$ of primes above $`p`$, and work on sets $`T=T_0\cup U`$ where $`U`$ is a list of length at most two of increasing primes in $`\mathcal P`$ below $`p`$ and at most 41. A child appends one larger eligible prime $`\ell`$. At level $`u\in(0,1]`$ assign nonnegative shares $`a_{p,U}(u),c_{p,U}(u)`$ to the ordinary and tagged rates of §2, using for each rate the largest one available at threshold at least $`u`$, and zero if none. Write these rates as $`\lambda_p(u),\eta_p(u)`$. Require the total share at every fixed $`T,u`$ to be at most one. Put

```math
\begin{aligned}
  L_{p,U}&=\int_0^1 a_{p,U}(u)\lambda_p(u)\,du,\qquad
    C_{p,U}=\int_0^1 c_{p,U}(u)\eta_p(u)\,du,\\
  V_{p,U}&= L_{p,U}+\min\left(C_{p,U},
    \sum_{\ell:\ U\ell\ \mathrm{child}}
    \frac{\ell}{(\ell-1)^2}V_{p,U\ell}\right).
\end{aligned}
```

The integral in (1) may be treated as an integral over $`0<u\le u_T(z)`$. The ordinary shares at $`U`$ contribute at least $`(p-1)L_{p,U}\Delta_p(T)_+`$ before weighting by the probability of $`T`$. This uses the full length of the positive increment since each prospective offer price lies between the extrema of $`f`$. The tagged shares can be split among the children in proportion to the summands in the minimum, discarding any excess. The child with $`\ell`$ has probability $`1/(\ell-1)`$ times the probability of its parent. Thus the available child contribution covers the assigned tagged rate times $`(p-1)(1-1/\ell)\Delta_p(T\cup\{\ell\})_+`$, in units of parent probability. The positive part of the bracket in the tagged price formula plus $`(1-1/\ell)\Delta_p(T\cup\{\ell\})_+`$ dominates $`\Delta_p(T)_+`$. Induction from the leaves therefore gives a contribution at the root of at least

```math
(p-1)V_{p,\varnothing}\Delta_p(T_0)_+
```

in units of root probability.

For each $`p`$ the allocation certifies

```math
V_{p,\varnothing}\ge W_p:=
  \frac1{(p-1)^2}\prod_{\substack{r\in\mathcal P\\r<p}}\frac r{r-1}.
\tag{2}
```

Indeed (2) is the correct target since the probability of avoiding all primes through $`p`$ is $`\prod_{r\le p,\ r\in\mathcal P}(1-1/r)`$. Multiplying by this probability and averaging over $`T_0`$ gives at least $`\mathbb E_{T_0}\Delta_p(T_0)_+/p`$. Adding over $`p`$ covers $`A_\varnothing-\mathbb E_T A_T`$ by telescoping $`A_T`$ as the primes in $`T`$ are inserted in decreasing order. Thus (1) is at least the uniform price $`A_\varnothing`$. Convex separation in the finite vector space of residue laws gives one convex combination of offers at each set whose average is uniform. Feasibility is preserved by taking the corresponding mixtures of potentials.

## 5. Uniformity and the limiting application

Each offer dominates $`\nu_T/4`$ for its corresponding $`T`$ since every rate is at most $`3/4`$. Choose $`R`$ with $`\sum_{p>R}p^{-2}<\delta/2`$. Under $`\nu_T`$ avoidance of all primes in $`\mathcal P`$ through $`R`$ has probability at least $`\prod_{p\le R}(1-1/p)`$. Conditional on this event the expected loss in the theorem is at most the indicated sum, by independence and the union bound for the product loss. Markov's inequality gives the required bound with $`b_\delta=\frac18\prod_{p\le R}(1-1/p)`$. This persists under mixtures and projection. For each fixed modulus it also ensures positive mass on units by taking $`\delta`$ sufficiently small.

The simultaneous application in §1 follows by [the large-prime application, §6](../bounded-height/large-primes/README.md#6-application-to-the-height-problem) with the two sampled primes now five and eleven. Indeed sample four disjoint sets at these two primes only. The patterns still have positive probability under primitive lifts and the profile marginals are correct. Let $`m`$ run through $`j!`$ with all powers of two, three, five and eleven removed. The conditional expectations on these moduli converge in mean at each sampled profile by the stated dependence assumption. In [the enlarged-cell argument](../bounded-height/application.md#5-passing-to-unbounded-moduli), the probability of any omitted common prime is bounded by $`\sum_{p\ge7}p^{-2}<1/4`$, and the expected loss from omitted primes other than the two sampled ones tends to zero. The four mass inequalities from the cited application therefore hold for every sampled tuple. If stability fails, use the tuple where neither five nor eleven is assigned, of probability $`(1-4/5)(1-4/11)>0`$. There all profiles have unit labels at both primes, and the uniform savings argument applies with rank-average lower bound $`\delta b_\delta`$ for $`0<\delta<1`$. Averaging over the tuples, sending $`m`$ to infinity and then the enlargement parameter to zero gives the same contradiction with the original mass bound as there. The eventual clearance assertion uses the [replacement theorem](../bounded-height/replacement.md).

## 6. Exact check

The [allocation](allocation.txt) uses 84 equal level cells and shares in units of $`10^{-10}`$. Each row gives the channel ($`a`$ or $`c`$), the prime base itself, the bitmask of $`U`$ with prime bases in increasing order starting at bit zero for seven, the zero-based cell index, and the share. At each cell the checker uses the rates at its right endpoint. The first two eligible primes in any $`T`$, or the entire eligible part if shorter, give one of 46 lists. Any node charged there must be a prefix of this list with the active prime strictly below the next member if present. Checking these necessary conditions bounds usage from above.

For the grouped primes from 67 on, shares are split proportionally to $`W_p`$, using a common upper bound for their sum in place of the divisor of proportionality. Discard the unused shares. The recursion is homogeneous in all the shares at a given prime. The upper bounds for the demands are those of [Tail §4](../bounded-height/reflection/tail.md#4-allocation), multiplied by $`(7/6)(10/11)`$ for the insertion of seven and removal of eleven. The demand at seven itself is $`1/36`$. The script imports the ordinary rates and upward-rounded demand calculation from [that checker](../bounded-height/reflection/check.py). The ordinary certificates and the three seven-power results are inputs.

With Python 3 and a C++17 compiler run

```sh
python3 -IB check_tail.py
```

This checks 529 rows, 3864 capacity cells and 586 tagged rates. The maximum charged share is $`99/100`$ and every group delivers more than $`51/50`$ of its upward-rounded demand. The [repository license](../../../LICENSE) applies to code and excludes the written mathematics.
