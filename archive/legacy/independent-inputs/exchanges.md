# Comparing conditional operators

[Two frequencies](frequencies.md) · [A fourth moment](fourth.md)

## 1. Prime pairs

We will use arbitrarily large fixed numbers $`a>1`$ admitting a sequence of finitely supported probability laws on pairs of primes $`p,q\in S`$ with

```math
\min(p,q)\to\infty,\quad q/p\to a\quad\text{uniformly},
  \qquad
w_p\le \frac{C}{Hp},\qquad w'_q\le \frac{C}{Hq},\qquad H\to\infty, \tag{7}
```

where $`w,w'`$ are the marginals. The constant may depend on the sequence.

To obtain them, write $`u_j`$ for the sum of $`1/p`$ over $`S`$ in $`[2^j,2^{j+1})`$. By the prime upper bound $`u_j\ll1/j`$, and by [the first part of (6)](frequencies.md#2-a-restriction-to-a-factor), for some $`\delta>0`$ the set $`J=\{j:u_j\ge\delta/j\}`$ has positive upper logarithmic density among positive integers. For any large integer $`D`$ some fixed positive multiple $`m`$ of $`D`$ has

```math
\sum_{j:\ j,j+m\in J}1/j=\infty.
```

Indeed a fixed translation does not affect upper logarithmic density or the subsequence witnessing it. If all such sums were finite, taking the union of sufficiently many translates by distinct multiples of $`D`$ would give upper logarithmic density greater than one.

For each indicated $`j`$ use all pairs in the two corresponding bins, assigning them masses $`j/(pq)`$. The sum diverges, and the two marginals are bounded by $`O_m(1/p), O_m(1/q)`$. The ratios lie in $`[2^{m-1},2^{m+1}]`$. Some $`a`$ in this interval has infinite mass in every neighborhood by compactness. Take finite portions of arbitrarily large mass $`H`$ in successively smaller neighborhoods, discarding any fixed initial bins, and normalize. This proves (7).

For each experiment in (7) draw $`\eta`$ uniformly on $`pK`$ and put $`\tilde\eta=(q/p)\eta`$, uniform on $`qK`$ conditionally on the prime pair. The two unconditional marginals tend to Haar probability on $`K`$ in total variation. For the first, its density $`\sum_p w_p p\,1_{pK}`$ has mean one and variance $`\sum_p w_p^2(p-1)\ll H^{-1}`$ by independent prime digits. The calculation for the second uses $`w'_q`$.

## 2. Tracing over one factor

Fix a Schwartz function $`f`$ of unit $`L^2`$ norm with Fourier transform supported in a compact interval of the chosen half-line. Write

```math
Y_t=T(f_t\otimes1_K).
```

For the second factor use a spectral representation over its finite frequency $`\beta`$. The vector $`Y_t`$ gives a positive trace-class operator $`R_t(\beta)`$ on $`H_1`$ of trace one for $`\nu`$-almost every $`\beta`$. More explicitly use $`\nu`$ as base measure on the part carrying these vectors, as allowed by (3). Thus $`Y_t(\beta)\in H_1\otimes H_{2,\beta}`$ has norm one. Take its matrix times its adjoint, or equivalently sum the positive rank-one operators from its columns in any orthonormal basis of $`H_{2,\beta}`$. This gives $`R_t(\beta)`$. It is characterized by

```math
\int_L\operatorname{tr}(D R_t(\beta))\,d\nu(\beta)
  =\langle(D\otimes E_2(L))Y_t,Y_t\rangle \tag{8}
```

for bounded operators $`D`$ on $`H_1`$ and Borel sets $`L\subset F`$. Here $`E_i`$ denotes the finite spectral resolution on factor $`i`$. Inner products are linear in the first entry. One may start with a maximal scalar spectral measure, restricting to the set where the density of $`\nu`$ is positive, and change measure there.

For distinct primes $`p,q`$ put

```math
D_{pq}=\{v\in F:v_p\in p\mathbb Z_p,\ v_q\in\mathbb Z_q\},
  \qquad A_{pq}=E_1(D_{pq}).
```

These impose no conditions at other primes. By (3) and (8),

```math
1-\operatorname{tr}(A_{pq} R_t(\beta))
  =\Pr_\rho(\alpha\notin D_{pq}\mid\beta). \tag{9}
```

In particular this quantity is independent of $`t`$. Also for any $`s,t>0`$ we have the pointwise trace norm bound

```math
\|R_t(\beta)-R_s(\beta)\|_1\le 2\|f_t-f_s\|_2 \tag{10}
```

almost everywhere. Indeed (3) for $`f_t-f_s`$ gives $`\|Y_t(\beta)-Y_s(\beta)\|=\|f_t-f_s\|_2`$, and the trace norm of a product of Hilbert–Schmidt matrices is bounded by the product of their Hilbert–Schmidt norms. All uses with varying scales will need at most countably many versions.

Take any prime pair and $`r=q/p`$. There is an exact identity

```math
(V_{1,r}\otimes V_{2,r})(A_{pq}\otimes E_2(D_{pq}))Y_t
  =\sqrt r\, (A_{qp}\otimes E_2(D_{qp}))Y_{rt}. \tag{11}
```

Indeed on dilation the Fourier indicator $`1_K(\eta)`$ becomes $`1_{rK}(\eta)`$ and the real transform becomes $`\sqrt r\,\widehat f_{rt}`$, since the full dilation preserves Haar measure. Here $`r D_{pq}=D_{qp}`$. On the joint restriction both finite frequencies belong to $`D_{qp}`$. The indicators of $`K`$ and $`rK`$ agree on their sum, since the tests at $`p,q`$ pass for both indicators and the other tests coincide.

For a positive operator $`R`$ of trace one let

```math
R[p,q]=A_{pq} R A_{pq}/\operatorname{tr}(A_{pq} R)
```

when the denominator is positive. Applying (8) to (11) gives

```math
V_{1,r}\, R_t(\beta)[p,q]\,V_{1,r}^*
  = R_{rt}(r\beta)[q,p] \tag{12}
```

for almost every $`\beta`$ in the finite measure

```math
1_{D_{pq}}(\beta)
\operatorname{tr}(A_{pq}R_t(\beta))\,d\nu(\beta).
```

Indeed this measure, pushed by $`r`$, is $`r`$ times the analogous measure for $`rt,q,p`$, by taking the identity as test in (8). Testing on matrix entries gives the normalized identity. Both denominators are positive almost everywhere in the indicated comparison.

## 3. Removing the projections

In the experiment (7) take also $`\zeta\sim\sigma`$ independently. Write $`\beta=\zeta\eta`$ and $`\tilde\beta=r\beta=\zeta\tilde\eta`$. Their separate unconditional laws tend to $`\nu`$ in total variation by §1 and (3).

With probability tending to one we have $`\zeta_p\in\mathbb Z_p,\ \zeta_q\in\mathbb Z_q`$ because $`\zeta\in F`$ almost surely and both primes tend uniformly to infinity. For fixed $`p,q`$, on this event the distribution of $`\beta`$ is absolutely continuous with respect to the comparison measure after (12). In fact the experiment uses (3) conditioned on $`\eta\in pK`$, and integrality at $`p,q`$ implies both $`\beta\in D_{pq}`$ and $`\alpha=(1-\zeta)\eta\in D_{pq}`$. The indicated measure is precisely the $`\beta`$ marginal of $`\rho`$ restricted to these last two events by (9). Thus (12) applies with probability tending to one.

We must also know that the two normalizing traces tend to one in probability. For the source trace it suffices to prove that the experiment makes the right side of (9) small on average. The conditional law here uses the original $`\rho`$, even though the experiment has been biased at the selected prime. By (4) we may write this conditional law of $`\alpha`$ with density $`k(\alpha,\beta)`$ against $`\mu`$. For any $`M>0`$ bound (9) by

```math
M\mu(F\setminus D_{pq})+e_M(\beta),\qquad
e_M(\beta)=\int_{\{k(\alpha,\beta)>M\}} k(\alpha,\beta)\,d\mu(\alpha).
```

The second term lies in $`[0,1]`$ and its expectation tends to $`\int e_M\,d\nu`$ for fixed $`M`$. This integral tends to zero as $`M\to\infty`$. For the first term use

```math
\sum_p w_p\mu\{\alpha:p\nmid\alpha\}
  =\int\sum_{p:\, p\nmid\alpha} w_p\,d\mu(\alpha)
  \longrightarrow0
```

by (6), (7) and dominated convergence. The extra cost for $`\alpha_q\notin\mathbb Z_q`$ tends to zero uniformly since $`\mu`$ lives on $`F`$. Here we use both indices in $`S`$. The target trace follows by exactly the same bounds with $`w'_q,\tilde\beta`$, since (9) holds also at all the scales $`rt`$.

If $`\operatorname{tr}(A_{pq}R)=1-\epsilon>0`$, then $`\|R-R[p,q]\|_1\le2\sqrt\epsilon+\epsilon`$. Indeed write $`R=LL^*`$, with $`\|L\|_{\mathrm{HS}}=1`$. Projection replaces $`L`$ by $`A_{pq}L`$ at cost $`\sqrt\epsilon`$ in Hilbert–Schmidt norm, then normalization of the resulting positive operator costs $`\epsilon`$. Combining this estimate with (10), (12), (7) and norm continuity of $`t\mapsto f_t`$ yields

```math
\|V_{1,r}R_t(\beta)V_{1,r}^* -R_{at}(\tilde\beta)\|_1
  \longrightarrow0 \tag{13}
```

in mean for every fixed $`t>0`$. All errors in trace distance between normalized operators are bounded by two.
