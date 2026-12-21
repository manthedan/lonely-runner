# THM_ADELIC_POSTERIOR

[THM_ADELIC_POSTERIOR](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses OBJ_CHART_POSTERIOR, LEM_CHART_JOININGS].** Let $`C`$ be a full marked chart of [Chart Joinings](LEM_CHART_JOININGS.md) and $`\bar A`$ its ordinary frame modulo the independent local signs. Couple it with any standard Borel observation $`Y`$ equivariantly under the countable group of clocks (1) there. Write

```math
Q_Y=\mathcal L(C\mid Y),\qquad P_Y=\mathcal L(\bar A\mid Y),\qquad
\rho=\mathbb E\sum_a P_Y(\{a\})^2.
```

These are equivariant conditional laws, and the sum ranges over atoms. All measurements may use countable atlases. We prove:
   * Where the part away from atoms of $`P_Y`$ has positive mass, the corresponding part of $`Q_Y`$ after normalization is the **original marked law**. In particular dependence on $`Y`$ requires $`\rho>0`$.
   * For all real $`f,h\in L^2`$ of the ordinary sign class,

```math
\operatorname{Cov}\big(P_Y f,P_Y h\big)
  =\rho\,\operatorname{Cov}\big(f(\bar A),h(\bar A)\big). \tag{1}
```

   * On an invariant positive event of $`Y`$ admitting at least $`m`$ distinct atoms, sample $`m`$ without replacement in order of decreasing mass with uniform random ordering within ties. Given $`Y`$ and these atoms sample the corresponding marked charts independently from their conditional laws at those atoms. The resulting $`m`$ marked charts have the **product of the original laws** on that event.

   Steps 5–9 give the application to almost covers, including finite-list recovery in the presence of independent observation errors.

2. **Step 2 [uses 1].** Atoms can be enumerated measurably, for example by nested finite generating partitions and their masses above each positive rational cutoff, followed by limits. Sort with ties randomized as stated. The selections are equivariant in law since the transformations on sign classes are bijections. On any invariant positive event of $`Y`$ the law of any sampled chart as in the third assertion is absolutely continuous with respect to its original marginal. Indeed for almost every $`Y`$ any one fixed original null event is null also on restriction to each of its countably many positive atoms. The new law is invariant under the rational shears, so equals the original marginal by ergodicity. The sign classes are pairwise different, hence independence follows from Chart Joinings Step 2.

3. **Step 3 [uses 2].** On the invariant event that there is positive mass off the atoms, sample two conditionally independent charts from the normalized restriction there. The same argument gives the original product, since the sign classes almost surely differ. The conditional variance argument applied to any indicator on a countable generator closed under intersections now gives the first assertion. If $`\rho=0`$, the entire conditional law is the original law.

4. **Step 4 [uses 2,3].** Take two conditionally independent samples from $`Q_Y`$ itself. The probability their sign classes agree is $`\rho`$. On each of agreement and disagreement of positive probability both marginals remain the original laws, by invariance and absolute continuity. On disagreement they are independent by Chart Joinings. On agreement the sign classes coincide. Integrating $`f,h`$ on the two samples gives (1), first for bounded functions and then by truncation.

5. **Step 5 [uses 1–4, THM_ADELIC_ATLAS]. Almost covers.** Suppose $`|V_N|\le N`$, $`p_N(V_N)\to0`$. Choose any one chart list $`U_N`$ of [Atlas](THM_ADELIC_ATLAS.md) with step $`g_N`$. Put $`W_N=V_N\setminus U_N`$. Along any joint extraction let

```math
p_N(U_N)\to p>0,\qquad p_N(W_N)\to\gamma>0.
```

Take $`Y`$ to consist **only** of the binary miss observations of $`W_N`$ at every clock (1) of Chart Joinings. The identity coordinate is denoted by $`D=1`$ on a miss. This defines an equivariant coupling in the limit by countable extraction. Indeed all fixed observations after any finite compositions have fixed integral periods in $`t`$, and the chart reads the clocks by reindexing. No continuity assumption on the limiting clock observations of $`W_N`$ is used. By Atlas Steps 4–5 the hit $`H`$ of $`U_N`$ passes to a measurable chart event of probability $`1-p`$. Truncate to compact apertures first, using null real-window boundaries and the expected raw tail. Thus $`D=1`$ implies $`H`$, up to null sets, with $`\Pr(D=1)=\gamma`$.

6. **Step 6 [uses 2,3,5].** On $`D=1`$, $`P_Y`$ is purely atomic by Step 3, since $`Q_Y(H)=1`$. On any invariant event of $`Y`$ with at least $`m`$ atoms, $`D=1`$ forces all the $`m`$ samples of Step 2 to hit. Consequently

```math
\Pr(D=1,\ \#\mathrm{atoms}\ge m)\le (1-p)^m\Pr(\#\mathrm{atoms}\ge m).
```

Thus $`P_Y`$ has finite support almost surely on $`D=1`$. The estimate holds also on each invariant event $`E_m`$ where $`P_Y`$ is purely atomic with exactly $`m`$ atoms. Since the squared masses there sum to at least $`1/m`$,

```math
\gamma\le \rho\sup_{m\ge1} m(1-p)^m. \tag{2}
```

In particular $`0<p<1`$. The support conclusion and tail bound use no speed bounds on the complement or the step.

7. **Step 7 [uses 1]. Zero entropy.** The law-valued process $`P_Y`$ is a zero-entropy factor under the integer real shear ($`s=1,q=1,b=0`$). Indeed sample countably many copies of the ordinary sign class independently given $`Y`$. Their empirical law converges to $`P_Y`$ almost surely by the conditional strong law on a countable determining class. This coupling is equivariant. A joining of zero-entropy systems has zero entropy by subadditivity for finite joins and approximation by finite-coordinate partitions.

   Here the ordinary action has zero entropy even before taking the sign quotient. At any fixed congruence level it is a real horocycle on $`SL_2(\mathbb R)/\Gamma(m)`$ with Haar probability. With a quotient of a right-invariant metric, the Lipschitz constants up to time $`n`$ are $`O(1+n^2)`$ by the adjoint action. Given a finite partition with $`k`$ cells, retain disjoint compact cores losing total mass $`<\eta`$. On their union a net of $`O_\eta((1+n)^6)`$ points suffices to track the iterates up to time $`n`$ within one third of the least separation of different cores, by dimension three. Record one net point or a failure at the start. Decoding by nearest cores then has error probability at most $`2\eta`$ at each site by stationarity. For small $`\eta`$ the entropy per site is bounded by $`o(1)+h_2(2\eta)+2\eta\log k`$, by encoding the errors and corrected symbols, where $`h_2`$ is binary entropy. Send $`\eta`$ to zero. Increasing levels generate the full ordinary law.

8. **Step 8 [uses 5,7]. Noise.** The entire $`P_Y`$ is measurable even from the noisy observations on any strict integer-shear past of the gap process. Partition the countable clocks into orbits under **right composition** by the integer shear, choosing one representative per orbit. Each orbit is a copy of $`\mathbb Z`$ since $`q>0`$. Independently flip each observed bit with any fixed probability $`0\le\theta<1/2`$, independently also of the original process. Erasing positive bits with any fixed probability below one works as well. Denote this observation by $`T`$. The past means the indices $`i<L`$ on all tracks, for arbitrary integer $`L`$.

   Here is the information argument. Use finitely many tracks at once, writing $`B_i`$ for their noisy vector at site $`i`$. Let $`\mathcal Z`$ be the invariant zero-entropy sigma field generated by $`P_Y`$ and its translates. For any finite partition $`C_0`$ in $`\mathcal Z`$, with translates $`C_i`$, the joint entropy rate of $`(B_i,C_i)`$ equals that of $`B_i`$. By the chain rule, for each fixed $`r`$, conditioning a block $`B_1,\ldots,B_n`$ on $`C_{1-r},\ldots,C_{n+r}`$ changes entropy by at most $`o(n)`$. Dividing by $`n`$ and using the past chain rule gives

```math
H(B_0\mid B_{i<0})\le H(B_0\mid B_{i<0}, C_{-r},\ldots,C_r).
```

Indeed each conditional summand with $`i-1`$ previous $`B`$'s is bounded above by conditioning on those previous symbols and just $`C_{i-r},\ldots,C_{i+r}`$. Equality follows. Increasing finite partitions and the chain rule give conditional independence of every finite future $`B`$-block from $`\mathcal Z`$ given the past of $`B`$ at any cutoff.

   The single-site channel matrix is invertible. Conditional on the original data, future channel noise is independent of past noise. Thus inverting the tensor channel on that block gives the same conditional independence for the original symbols on it. Approximate any bounded $`\mathcal Z`$-variable $`Z`$ in $`L^2`$ by a cylinder $`F`$ of original gap symbols. Choose the finite tracks and a cutoff $`\le L`$ before this cylinder. Conditional expectation of $`F`$ given $`\mathcal Z`$ and the noisy past on these tracks equals that given the noisy past alone. It approximates $`Z`$ with error at most $`\|F-Z\|_2`$. This proves the assertion. Equivalently $`\mathcal L(\bar A\mid T_{i<L})=P_Y`$, by independence of the noise.

9. **Step 9 [uses 6,8]. Finite tests.** Fix any $`\epsilon,\delta>0`$, using a bounded compatible metric on ordinary sign classes. Choose $`m`$ with $`(1-p)^{m+1}<\epsilon/3`$. On $`D=1`$, except on a set of unconditional probability below $`\epsilon/3`$, the actual sign class belongs to the first $`m`$ atoms, listed with any measurable tie ordering. Pad with fixed defaults if needed. By Step 8 the resulting list can be approximated to within $`\delta/2`$ outside a set of probability below $`\epsilon/3`$ by a finite-valued function of finitely many noisy past bits. Use simple approximation of the list in the separable quotient, then cylinder approximation on the bits. The open $`\delta`$ success test transfers to the original finite lists by joint convergence with the identity miss bit and the finitely many tested clocks. Thus for all sufficiently late indices on the extraction, the probability of a complement miss and failure to locate the frame within $`\delta`$ by this finite list is below $`\epsilon`$. Including the identity bit in this probability does not supply it to the decoder. This result leaves open whether such finite-list recovery can occur for a genuine residual list and does not exclude the case of no positive-mass chart.
