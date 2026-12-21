# Return estimates with a squared iterated logarithm

[Main results and proof index](README.md)

Use the assumptions and notation of [Returns at arbitrary height](../return-orders/README.md#1-results), in either setting. Write $`R=\log\log N`$.

**Theorem 1.** The conclusion of Theorem 1 there holds under the wider scale separation

```math
X\to\infty,\qquad X=N^{o(1)},\qquad
(\log(3Q)+R)R=o(\log X).
\tag{1}
```

Replace $`\exp(o(\sqrt{\log X}))`$ in the denominator bound by $`\exp(o((\log X)/R))`$. The bound $`\operatorname{den}(Gr)\ll Q^{1/\epsilon}`$ for at most $`(b-\epsilon)N`$ failures is unchanged.

**Theorem 2.** In Theorem 2 there the factor $`\exp(C\sqrt{\log N})`$ can be replaced by

```math
\exp(C(\log\log N)^2).
```

The same replacement holds in the number of covering arcs. In the [common sample theorem](../common-sample/README.md#1-the-common-samples), and its [version after preliminary deletions](../common-sample/applications.md), replace the sample size bound $`C\sqrt{\log N}`$ by $`C(\log\log N)^2`$ and the number of disjoint samples by $`\lfloor cN/(\log\log N)^2\rfloor`$.

## 1. Transfer to the full period

We detail the changes to the [return transfer proof](../return-orders/transfer.md). Use its fixed-height normalization, and the same additional pruning in the second setting. In §1 change the conditions on the cutoffs to

```math
\log A+R=o(\log Y),\qquad R\log Y=o(\log X).
```

Indeed with $`M_0=\log(3Q)+R`$, take $`J\to\infty`$ sufficiently slowly that $`RJ^{J+1}M_0=o(\log X)`$. The disjoint windows with $`\log A=J^iM_0,\ \log Y=J^{i+1}M_0`$, $`1\le i\le J`$, rounded as there, give the same denominator gap after discarding $`o(N)`$ labels. All denominators considered are $`N^{o(1)}`$. The choice of $`H`$ among $`\lfloor X^{1/2}Y^{4j}\rfloor\le X^{3/4}`$, $`j\ge1`$, still has arbitrarily many disjoint error windows because $`\log Y=o(\log X)`$. The core has denominators at most $`A`$, errors at most $`1/(NHY)`$ and contains all the remaining labels satisfying the initial near test. The far list $`W_0`$ has the same size and separation bounds (3) of that proof.

At the comparison stage take $`t,x`$ independent uniform on $`[0,1)`$ and $`m`$ independent uniform on $`0,\ldots,H-1`$. Use actual time

```math
T=t+(m+x)\psi.
```

Replace the core hit tests by $`\|vt+(m+x)a_v/d_v\|\le1/N`$. The entire replacement costs $`O(1/Y)`$ in probability at either time, since $`m+x\le H`$ and each phase changes by at most $`1/(NY)`$. Write $`F`$ for their avoidance and $`F_u`$ for avoidance at both $`t,t+u`$ with $`m,x`$ fixed.

For the far counts $`C`$ of §2 in that proof, including the enlarged radii $`1/N'`$ in each fixed bin, the [rational frequency estimate](../period-grid/far.md) remains applicable. Indeed $`N'\asymp N`$ at fixed bin parameters, $`Y\le H^{1/2}`$, $`R=o(\log Y)`$, $`H=N^{o(1)}`$ and the separation lower bound $`Y/(NH)`$ implies the one with $`N'\ge N`$. Use $`B_{\mathrm{freq}}=\exp(\sqrt{\log A\log Y})`$. Thus $`\log(2B_{\mathrm{freq}})=o(\log Y)`$.

Use (2) of [the comparison theorem](comparison.md) on the core with $`B_{\mathrm{freq}}`$ as projection cutoff. The hypotheses hold since $`R\log A=o(\log H)`$, $`\log A=o(\log B_{\mathrm{freq}})`$, and $`\log B_{\mathrm{freq}}=o(\log H)`$. This gives the weighted estimate

```math
\mathbb E[F_u C(T+u/2)]=
  \Pr(F_u)\int C+o(1).
```

In detail the projection error is $`o(1)`$ in integrated $`L^2`$ and $`C`$ has bounded second moment by the distinct-center bound. On subtracting the mean of $`C`$, the projected expression is $`o(1)`$ by Cauchy–Schwarz in the frequencies and continuous variables. The coefficients have sum of squares at most one at fixed $`t,x`$. The integrated sum of squared far correlations is $`o(1)`$ by the rational frequency estimate, since $`t\mapsto t+x\psi+u/2`$ is a translation at each $`x`$.

We therefore have exactly (4) of the transfer proof after summing the bins. The remainder of its §2 gives $`\Pr(F)\to0`$. The comparison arguments there use uniformity of $`T`$, invariance under translation in $`t`$, the common-interval bound and the equality up to $`o(1)`$ of $`\Pr(F)`$ with the ordinary missed probability of the core. All are unchanged by the extra independent $`x`$.

By (1) of [the comparison theorem](comparison.md) the core still almost covers under uniform $`m\bmod L`$ with $`L`$ the least common multiple of the denominators. Since $`y=(m+x)/L`$ is uniform modulo one and independent of $`t`$, these are precisely the integral forms $`vt+(La_v/d_v)y`$ of §3 of the transfer proof. Apply the same common-start theorem, undo the normalization and use the same divisibility count. Every selected denominator $`\operatorname{den}(vr)`$ is at most $`A`$, and the count gives $`\operatorname{den}(Gr)\ll A^{1/b}`$, with the stronger bound under the failure margin. This proves Theorem 1 since $`\log A=o((\log X)/R)`$.

## 2. Initial samples and arcs

Follow [Counting returns](../return-orders/sampling.md). Fix $`0<\epsilon<.009`$. Its §1 holds with some fixed positive $`\delta,\kappa`$ and the parameters

```math
\kappa R^2\le t\le\log N,\qquad
X=e^t,\qquad Q=\lfloor e^{\delta t/R}\rfloor. \tag{2}
```

In fact we may again require $`p_N(W)<\eta`$ for any fixed $`\eta>0`$ by the simultaneous restrictions on the same diagonal.

For clarity, if no such constants existed, take failures with

```math
D=i!,\qquad c_0=1/i,\qquad
\delta=1/i^2,\qquad\kappa=i^2
```

for arbitrarily large $`N`$ at each $`i\to\infty`$, so $`Q\ge D^2`$ over the whole range and $`R\to\infty`$. The first part of the cited proof still gives a common sublist $`W`$ with $`p_N(W)\to0`$, $`|W|\ge m_0`$ and more than $`(b-\epsilon/2)N`$ speeds above $`c_0 B`$. For a failure of its (7) apply Theorem 1 to this $`W`$ and $`\psi=j/v_1`$, using $`X'=\exp(t/i)`$ and $`Q`$ from (2). Indeed $`X'\to\infty`$, $`X'=N^{o(1)}`$ and

```math
\frac{(\log(3Q)+R)R}{\log X'}
  \ll\frac1i+\frac{iR^2}t\ll\frac1i.
```

Condition (6) there gives the approximations at the required margin $`\epsilon/2`$. The bound on $`\operatorname{den}(G_W r)`$ is still $`O(Q^{2/\epsilon})`$. The remainder of that argument gives $`\operatorname{den}(j/m_1)\le Q^{3/\epsilon}`$, since $`Q=N^{o(1)}`$ uniformly and $`D\le \sqrt Q`$. This contradiction proves the assertion.

Now its §2 gives exactly the same bound on the number of effective labels whenever

```math
|P_S(a)|>(1+2Q)^dQ^{7/\epsilon},\qquad
a=1/(2Ne^t).
```

Use the successive values $`t_j=2^{-j}\log N`$ ending with the last one at least $`\kappa R^2`$. At each stage the starting logarithm of the cardinality is $`O(t_j)`$ by the polynomial height bound initially, and then by the preceding threshold and packing (8) there. Each selected label decreases this logarithm by at least $`\log((Q+1)/5^d)\gg t_j/R`$ for all large $`N`$. Thus each stage uses $`O(R)`$ extra labels. There are $`O(R)`$ stages in total. The final $`t_j`$ is less than $`2\kappa R^2`$ and the final logarithm of the cardinality is $`O(R)`$.

For the arc statement use §3 there with precisely these parameters. The cost of restoring the discarded fractions of angles is $`\exp(O(R^2))`$ since each selection retains at least an $`\epsilon/2`$ fraction. The final factor from increasing the radius costs at most $`(1+N\rho)^{O(1)}\exp(O(R^2))`$. The lower bound from the sublist $`W`$ is unchanged.

For the common sample statement, choose effective labels in the remaining set $`U`$ as in [the original application](../common-sample/applications.md). There is always such a label since at most $`(b-\epsilon)N`$ have been removed. Take $`J=\lceil R^2\rceil`$ and increase the final radius to $`2^J/(100N)`$ by (8) of the counting proof at cost $`\exp(O(R^2))`$. There are $`O(R^2)`$ tests, so both initial requirements (2) of [the sampling lemma](../common-sample/sample.md) hold. The caps still sum to $`O(N)`$. The same disjoint sample argument now gives $`\lfloor cN/R^2\rfloor`$ samples, proving Theorem 2.
