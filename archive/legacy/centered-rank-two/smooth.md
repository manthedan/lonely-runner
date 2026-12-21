# The cubic estimate with no prime test and no hypothesis on the labels

[Main results and proof index](README.md)

This chapter gives an auxiliary cubic bound for an observed progression window. We use [Local](../filtered-winners/filter-local.md), [Decomposition](../prime-window/decomposition.md), [Projected](../prime-window/projected.md) and [Signed](../prime-window/signed.md). Throughout $`\lesssim`$ permits factors $`H^{o(1)}`$.

## 1. Modified hypotheses

Use Local §§1–2 with the following adjustments.

* There is no structural, energy or grid hypothesis on this role. There are $`O(N)`$ positive distinct labels, bounded in a dyadic band with upper endpoint $`Nh`$, and subpower coefficients.
* Use $`W=1`$ (no prime test), $`H^{-o(1)}\le h\le H`$ and $`3\le\nu=\lim\log_H N\le C_*`$ for fixed finite $`C_*`$. Use $`P=H`$ in the local estimates. Keep $`1\le Q\lesssim H`$. In the divisor set $`\mathcal E`$ use any $`0<u<.01`$.
* The common arc cutoff is the original $`H^{2.05}`$. Write $`\eta_0`$ for the central strip exponent of this role alone. Given any sufficiently small fixed $`a>0`$, choose $`\epsilon_0,\eta_0`$ positive sufficiently small after $`a`$, with $`\eta_0<\epsilon_0/20`$.

The claim is

```math
\mathcal I\left(\left(\sum_{E\in\mathcal E}|R_E|^2\right)^{3/2}\right)
  \ll H^a. \tag{1}
```

No small-value saving is asserted. This is only claimed with the original smooth test and the large-divisor restrictions. In particular the absence of the prime weight matters.

As in Local use any variable coefficients $`\vartheta_E`$ of squared norm at most subpower and let $`R,B,Z`$ denote the corresponding combinations. Taking the normalized conjugate of the residual vector then gives (1). We have the same bounds Local (4)–(5) with $`\eta_0`$. Indeed they use divisor counting, Parseval, and $`\mu_k\lesssim\min(1,h/k)`$, which remain valid with the enlarged list bound.

## 2. A level with spare amplitude

Suppose (1) fails. Pass to a subsequence and choose a dyadic level $`|R|\asymp\delta_{\mathrm{old}}`$ of normalized measure at least

```math
H^{a-o(1)}\delta_{\mathrm{old}}^{-3}.
```

This costs subpowers by the polynomial total volume and supremum. Use

```math
\lambda=a/3,\qquad
\delta=H^{-\lambda}\delta_{\mathrm{old}}=H^{-p_B+o(1)},\qquad
z=[Q],
```

where brackets denote limiting logarithms to base $`H`$ after passage to subsequences. The measure lower bound is $`\gtrsim\delta^{-3}`$. By the supremum and square estimates

```math
z+\lambda\le p_B\le 1-z-2\lambda+\eta_0\le1-z-\lambda.
\tag{2}
```

Consider the local assignments in Local §3, using sufficiently small fixed slack $`\delta_0`$ there and imposing its bound on $`qU`$. We first exclude any such assignment on samples of total measure $`\gtrsim\delta^{-3}`$ at local residual magnitude $`\gtrsim H^\lambda\delta`$. The exact gcd and all changes of the local center in Local are allowed. As there, use the sum of measures in $`du`$ with $`u=NH^2(\theta-c/q)`$, counting reduced numerators, and freeze the coefficients on each sample.

For the small-offset constant projection, Local (7) applies with $`\beta'=0`$ and $`\eta_0`$ in place of $`\eta`$. Its dyadic total cube costs at most $`H^{3\eta_0+o(1)}`$. Indeed the upper exponent there is

```math
1+\eta_0-z-j-t-2v_*-3b/2
  \le 3\eta_0-z-t-2v_*-b/2\le3\eta_0
```

using $`v_*\ge\max(0,-t)`$ and $`j\ge1-b-2\eta_0`$. This is impossible at the stated amplitude and measure by $`3\eta_0<3\lambda`$.

## 3. The other conductors

Keep the notation of Local §§4–6, with bounding mass one. Normalize the comparison to $`\delta`$, and use the equality of exponents of total measure with $`\delta^{-3}`$ by shrinking the sample set as there. In particular at an index $`(k,d,r)`$ the projected sample measure $`S`$ and first norm have exponents $`\sigma`$ and $`-v_*`$, and the operator length $`L`$ has exponent $`\ell`$. We have

```math
\begin{gathered}
z_0=[Z_0],\quad j=[Qd],\quad f=[a'],\quad C=[rU],\quad t=[h/k],\\
w=\min(z_0,j),\quad \xi_0=z_0-w,\quad e=j-w,\quad
l=1-w,\quad p=p_B-w,\quad \ell=l-e+f,\quad u_0=t-\xi_0,\\
\sigma=3p+u_0-l-e,\qquad p\ge e+v_*+\lambda.
\end{gathered}
```

Here $`Z_0`$ counts the indices, and $`a'`$ denotes the projector divisor written $`a`$ in Local. The last inequality uses the actual lower level $`H^\lambda Qd\delta`$ up to subpower factors. Thus $`p>0`$.

Use Local §§4–5 to select a shortened operator after the input estimates. Write $`b`$ now for the exponent of $`B_0=E/(E,d/a')`$, so the length becomes $`L/B_0`$. The stronger version of Local (11) is

```math
\int_{\mathrm{selected}}|G_{B_0}|^2\gtrsim
  \frac{T}{L/B_0} H^{p+f-\xi_0+2\lambda},\qquad T=h/k. \tag{3}
```

Indeed the extra $`H^{2\lambda}`$ comes from the squared level and nothing was changed in the measure exponents. One may retain a dyadic level of this fixed shortened operator by the same selection. Its measure exponent is $`\sigma'\le\sigma`$.

The simultaneous input bound $`\mathcal P\lesssim H^{-\xi_0}`$ is available. For $`E>1`$ the overlap alternative $`\omega_0\ge0`$ is already impossible by Local (12) since $`p-\omega\ge.49`$, $`j+b\ge1-u`$. For $`E=1`$ the operator is unchanged, and the overlap exclusion in Projected §§4–6 with Signed §4 applies at the weaker level $`Qd\delta`$ exactly as in Local §5. Indeed for $`E=1`$ this sole unshortened summand itself is large at every retained sample of that range, and there is no prime test to change. The overlap alternative only occurs for $`\nu<4.1`$. The small absolute choices of $`\epsilon_0,\eta_0`$ and $`\delta_0`$ can meet the compactness argument in Signed. In the no-loss alternatives larger $`\nu`$ only improves the simultaneous norm estimates.

Apply the two ordinary smooth bounds from [Rational §4](../energy-exponent/rational.md#4-two-sided-estimates-with-only-the-individual-bound-on-m) to the selected operator, with the shorter length and (3). The multiplicative unit permutation preserves the norms and exact conductor. The diagonal is insufficient by $`p>0`$. A nonpositive $`\sigma'`$ is already impossible by the one-point bound, since it would give $`p+f+2\lambda\le0`$. Thus

```math
\begin{aligned}
  p+f+2\lambda&\le(3\sigma-C)/4,\\
  p+f+2\lambda&\le C/2-3(u_0+2v_*)/4.
\end{aligned} \tag{4}
```

These are also Projected (6) without either prime error term. We stress that $`L/B_0`$ occurs both in the operator bound and the prefactor of (3), so $`b`$ cancels. Eliminating $`u_0`$ via the identity for $`\sigma`$ gives

```math
C\ge 3l-p+3e+6v_*+8f+16\lambda.
```

But even dropping $`2\lambda`$ from the gain in (3), the unsubtracted angular and physical paths in Signed (2), equivalently Local (14), give

```math
C\le 3l-4b-p-e-2v_*.
```

They use only the shorter length, the input bounds and $`\sigma'\le\sigma`$. These inequalities contradict each other. This excludes all local assignments on the indicated measure.

## 4. Ordinary assignment

Apply Local §8 outside the many-prime case, with the following details. If the central envelope $`b_q/Q`$ on its strip reaches a subpower fraction of $`\delta_{\mathrm{old}}`$ on measure $`\gtrsim\delta^{-3}`$, the same denominator count gives case 3 of Local §3 there. This contradicts §§2–3. Else take the remaining subset on which $`|B|\asymp\delta_{\mathrm{old}}`$, so no unmodified local center can reach this level on the retained portions up to subpowers, as in Local §8. More explicitly one may exclude the envelope above a sufficiently small fixed power fraction, losing a vanishing fraction of the measure, by subsequence contradiction. Use the low assignment of Decomposition §4 first for any eligible low fractions, which is case 1 of Local §3.

On the remaining angular cells use both incidence passes at their actual amplitude $`\delta_{\mathrm{old}}`$ and graph exponent $`p_{\mathrm{graph}}=p_B-\lambda`$, with zero fourth-moment gain, as in [ordinary rows §§1–4](../filtered-winners/ordinary-rows.md). The second pass again has actual level at least $`\delta_{\mathrm{old}}`$ up to subpowers on the chosen gcd portions. The comparable measure selection in [Single §2](../prime-window/single.md#2-local-arcs-and-graph-parameters) and (2) above give, in the notation of that chapter,

```math
k-k_0\ge 3\lambda,\qquad
k_0=3p_{\mathrm{graph}}-z-\rho,\qquad \rho=[H/h]\in[0,1].
```

Indeed a cell of width $`1/(NhM)`$ has normalized measure $`QH/h`$, and the retained measure is at least $`\delta^{-3}`$ up to subpowers, in both passes. The cell count is polynomial as in Local §7. Each positive residual step exponent uses the usual lengths in Single with height excess zero as in Decomposition §4. If the step exponent is zero take any sufficiently large fixed length $`j`$. Then the parameter $`S`$ in Single §2 is strictly positive because $`E_j\le b_{\mathrm{left}}\le1`$ for $`j\ge3`$ and $`(j-1)(k-k_0)\ge3(j-1)\lambda`$. This precludes the degenerate endpoint even if $`p_{\mathrm{graph}}=b_{\mathrm{left}}`$. The count of distinct slopes itself contradicts the required positive exponent in this case.

In applying Decomposition §4 the role of $`\sigma^2`$ there is only a positive lower bound for $`1-p_{\mathrm{graph}}`$, supplied here by $`\lambda`$. The comparisons use $`\nu\ge3`$ and $`\epsilon_0,\eta_0`$ sufficiently small relative to $`\lambda`$. Thus no prime is required. When $`\nu>4.1`$ the same inequalities improve. The two-pass conclusions Single (7) or (8) give case 3 or 2 of Local §3 respectively, since $`p_{\mathrm{graph}}\le p_B`$. All assigned fractions are eligible, so that changed local centers on the second pass are bounded by

```math
\lesssim \sqrt{h H^{4\epsilon_0+\eta_0}/N}
  =o(\delta_{\mathrm{old}})
```

on the nonlow region. At unmodified assigned fractions, a central term at the actual level would require $`q\lesssim hH^{p_{\mathrm{graph}}}/Q`$ and $`q|u|\lesssim H^{1+p_{\mathrm{graph}}+\eta_0}`$ for $`u=NH^2(\theta-c/q)`$. Hence it would use the excluded common-arc envelope. All the assignment alternatives contradict §§2–3. This proves (1).
