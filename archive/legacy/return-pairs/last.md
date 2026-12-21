# Charging the last sparse departure

[Main results and proof index](README.md)

We sharpen the [local inequalities at opposite displacements](barrier.md#3-opposite-shifts-and-a-local-estimate). Use the setting and notation there. For $`k=1,2,\ldots,\infty`$ put

```math
\widehat c_k=\frac12+\frac1{4k-2},\qquad
\widehat c_\infty=\frac12,\qquad
H(p)=\frac{2-p}{2(1-p)}.
```

In particular the values at $`k=1,2,\infty`$ are $`1,2/3,1/2`$. As before, $`p=p_1`$ is the first sorted probability, $`r=\sum_{i>1}p_i`$, $`A=(1-p)(1-r)_+`$ and

```math
L_k=\mathbb E\big[\min\{(X-1)_+,k\}\,1_{\{T=0\}}\mid Z\big].
```

The sparse and structural departure means at the terminal displacement are $`b`$ and $`u`$.

**Proposition.** The following inequalities hold in the same limiting law, for every $`h\ge1`$.

```math
\begin{aligned}
  \mathbb E\left[H(p)\sup_k(bA-\widehat c_k b^2-L_k)_+\right]
  &\le bu,\\
  \mathbb E\sup_k\left(\min\{h,H(p)\}
    (bA-\widehat c_k b^2)_+-h L_k\right)_+
  &\le bu.
\end{aligned} \tag{1}
```

At $`p=1`$ use zero in the first integrand and $`h`$ for the clipped factor in the second.

## 1. A partition by departure means

Fix $`M\ge1`$. At list size $`N`$ let $`\tau`$ be the positive terminal displacement and $`b_N(t)`$ the expected number of original sparse winning intervals that have ceased to cover after displacement $`t\in[0,\tau]`$. In particular $`b_N(\tau)\to b`$. Each interval contributes the smaller of $`t`$ and its length. Here we use its own rational center, and $`\tau\le 2/N`$. Thus $`b_N`$ is continuous and nondecreasing and the mean is the same in either direction. Choose deterministic times

```math
0=\tau_0\le\tau_1\le\cdots\le\tau_M=\tau,\qquad
b_N(\tau_j)=j b_N(\tau)/M.
```

If $`b_N(\tau)=0`$ use any such partition. Use the same times for both signs.

Use one joint extraction for all fixed $`M`$, both signs and all finite structural mergers, retaining also the limits of the ratios $`\tau_j/\tau`$. This is a countable addition to the extraction of the original line and count variables. Tightness at the terminal displacement controls all these displacements. For a fixed merger write $`\mathcal Z`$ for the enlarged original ordinary observations, $`I_i`$ for the original line indicators, $`p_i`$ for their sorted conditional probabilities, and $`T=\sum_i I_i`$ for the freshly elected structural count on this merger. Use the full sparse list throughout.

For one sign write $`B_j`$ for the number of original sparse intervals that have left at $`\tau_j`$ and $`C_j,F_j`$ for the sparse and structural arrivals there. Let $`B=B_M`$ and $`D_j=B_j-B_{j-1}`$. The $`B_j`$ are nondecreasing since each original interval can cease to contain the shifted time only once in this range. Another center of the same label does not affect this argument. The nesting holds at finite size and hence in the joint limiting law.

## 2. The last departure

Write $`m_j`$ for the indicator that the two lists together miss at displacement $`\tau_j`$, allowing for the structural truncation. For every cap $`k`$ we have

```math
\begin{aligned}
  B 1_{\{T=0\}}
  \le{}&\min\{(X-1)_+,k\}\,1_{\{T=0\}}
    +\frac{(B)_2}{4k-2}\\
  &+\sum_{j=1}^M \left(D_j C_j+D_j F_j 1_{\{T=0\}}+m_j\right).
\end{aligned} \tag{2}
```

Omit the factorial term for $`k=\infty`$. Indeed it is enough to consider $`T=0`$. First pay $`(B-k)_+`$ by $`(B)_2/(4k-2)`$ using $`(B-2k)(B-2k+1)\ge0`$ when $`B>k`$. Since $`B\le X`$, at most one further unit beyond the first term is needed, and only when $`B=X>0`$. In this case take the first $`j`$ with $`B_j=X`$. At that time $`D_j\ge1`$, all original sparse intervals have left, and there was no original structural hit. Hence $`C_j+F_j\ge1`$ unless $`m_j=1`$. This proves (2). In particular a miss costs just its indicator.

Put $`b_j=jb/M`$ and $`d=b/M`$. The conditional moments on this merger include

```math
\mathbb E[(B)_2\mid\mathcal Z]=b^2,\qquad
\mathbb E[D_j C_j\mid\mathcal Z]=d\,b_j. \tag{3}
```

The conditional first moments of $`B`$ and $`D_j`$ remain $`b`$ and $`d`$ after observing the decisions at all the indicated times on any two fixed distinct lines.

To verify these uses of the [shifted observation argument](barrier.md#3-opposite-shifts-and-a-local-estimate), first cut the sparse labels to $`N\tau v\le R`$, keeping their original winner masks. At a given numerator the original error must be in $`[-1,1]`$ for $`D_j`$, still in its allowed interval after displacement $`\tau_{j-1}`$, and outside after $`\tau_j`$. This is one interval up to endpoints by nesting of the original survivors. For $`C_j`$ the error starts outside $`[-1,1]`$ and is inside after $`\tau_j`$. The two tests are disjoint and use intervals in $`[-1-R,1+R]`$. Thus the conditional unmarked pair theorem gives the product of the two means, with no common-center term. The conditional first moment with two lines applies to the new interval tests. On each structural layer the extra shifts use the same bounded affine velocity form as at the terminal time, multiplied by the limiting ratios from §1. They therefore use the same ordinary positions and horizontal marks on each line. Enlarging the bounded window once suffices for all earlier times on a fixed merger. This also identifies structural arrivals with lines occupied at the new time and absent originally.

The probability of any sparse change caused by omitting the fast labels is bounded by their total raw mean at the finitely many times involved, which vanishes as $`R\to\infty`$ by tightness. The sparse categories are bounded by the sum of the original and shifted sparse counts with integrable squares in the limiting law. Hence all the indicated first and second moments pass by truncation, with the same conditional laws by testing against bounded functions of the observations and line marks. This proves (3) and the required first moments. The cost of the sparse arrivals is consequently

```math
\sum_{j=1}^M d\,b_j=\frac{M+1}{2M}b^2. \tag{4}
```

## 3. One sign for all steps

As in the [opposite-shift estimate](barrier.md#3-opposite-shifts-and-a-local-estimate), the first moments on two lines and conditional pair independence give

```math
\mathbb E[B1_{\{T=0\}}\mid\mathcal Z]\ge bA.
```

Indeed keep the first line absent and subtract the cost of each other line being present, at most $`b(1-p)r`$ in total. Use nonnegativity as well.

Write $`F_j^\pm,m_j^\pm`$ for the two signs, and put

```math
f^\pm=\frac1M\sum_{j=1}^M\mathbb E[F_j^\pm\mid\mathcal Z],
  \qquad e^\pm=\sum_{j=1}^M\mathbb E[m_j^\pm\mid\mathcal Z].
```

For either sign the structural part of (2) costs at most $`bf^\pm`$ given $`\mathcal Z`$, by dropping $`1_{\{T=0\}}`$ and applying the first moment of $`D_j`$ to each arriving line.

One $`\mathcal Z`$-measurable sign forbids arrivals on the first line at **every** step. If the representative has original error $`z`$ and terminal increment $`v_*`$, choose the sign for which $`z`$ and $`\pm v_*`$ have the same weak sign. At step $`j`$ the error is $`z\pm(\tau_j/\tau)v_*`$ in the limiting coordinates, using the limiting ratio. Its absolute value is at least $`|z|`$, and the same comparison holds on every multiple of the representative. If $`p=0`$ no improvement is needed. For the chosen sign, bound $`1_{\{T=0\}}`$ by $`1-I_1`$. Conditional independence of the two lines' marks and the sparse first moment with both lines observed give

```math
\mathbb E[D_j F_j(1-I_1)\mid\mathcal Z]
  = d(1-p)\,\mathbb E[F_j\mid\mathcal Z].
```

Here the equality is used on the event selecting this sign. This reduces the structural cost to $`b(1-p)f^\pm`$ on that event.

At this merger use $`L_k`$ with conditioning $`\mathcal Z`$, and define

```math
W_M=\sup_k\left(bA-
  \left(\widehat c_k+\frac1{2M}\right)b^2-L_k\right)_+.
```

Equations (2)–(4) give $`W_M\le bf^\pm+e^\pm`$ on both sides and $`W_M\le b(1-p)f^\pm+e^\pm`$ on the chosen side. Subtract $`e^++e^-`$, take positive parts, divide by $`1-p`$ on the chosen side and average. At $`p=1`$ use $`W_M=0`$. For each fixed $`h\ge1`$ this yields

```math
\mathbb E[\min\{h,H(p)\}W_M]
  \le \frac b2\mathbb E[f^++f^-]+h\mathbb E[e^++e^-]. \tag{5}
```

In particular the errors have no unbounded factor as $`p`$ approaches one.

Write $`u_{\mathrm{tr}}`$ for the terminal departure mean on this structural truncation. At each step the mean number of structural arrivals equals the mean number of departures by stationarity. The latter is at most $`u_{\mathrm{tr}}`$ because the times increase and the elected intervals are fixed throughout. Hence the first term on the right of (5) is at most $`b u_{\mathrm{tr}}`$.

## 4. Exhaustion

Keep $`M,h`$ fixed while increasing the structural truncation. At each of the $`2M`$ displaced endpoints the truncated miss probability is bounded by the full miss probability plus the omitted raw means. The former is zero in the limiting law by stationarity and almost coverage. Thus $`\mathbb E[e^++e^-]\to0`$. As in the [two-time argument](barrier.md#1-variables), any change of terminal category at a given center requires a change of occupancy at an endpoint of the displacement. The expected number of additions at either endpoint tends to zero, so $`u_{\mathrm{tr}}\to u`$.

To pass the left side, first use a finite set of finite caps. For each cap take a continuous nonnegative coefficient of finitely many sorted probabilities, with the coefficients summing to at most one. The clipped factor times the sum of these coefficients times the expressions inside the positive parts is bounded in expectation by (5). By conditioning one may replace $`L_k`$ in each term by its defining random variable. The resulting tests pass to the joint sorted limit. Indeed the clipped factor extends continuously at one, the count tests are bounded and discrete, and the sum defining $`r`$ may be truncated by the uniform expected tail bound. Equivalently one can use the sorted-limit argument in [the opposite-shift proof](barrier.md#3-opposite-shifts-and-a-local-estimate).

In that limit restore $`L_k`$ by conditioning on $`Z`$. Bounded measurable choices of the coefficients now follow by approximation in the law of $`Z`$, preserving the simplex restriction, for example by projecting approximations onto that simplex. Maximizing gives the clipped inequality with the finite maximum. Increase the cap set to all positive integers. The infinite-cap term is their limit as $`k\to\infty`$ by conditional monotone convergence and integrability of $`X`$.

All meshes use the same original sorted law, and (5) has now given

```math
\mathbb E[\min\{h,H(p)\}W_M]\le bu
```

in that law, with $`L_k`$ conditional on $`Z`$. Let $`M\to\infty`$ by monotone convergence. Sending $`h\to\infty`$ gives the first inequality in (1). For the second keep $`h`$ fixed and use

```math
(c\,q_+-hL)_+\le c(q-L)_+
  \qquad(0\le c\le h,\ L\ge0)
```

with $`c=\min\{h,H(p)\}`$. This proves (1).
