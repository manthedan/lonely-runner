# Requiring a second covered endpoint

[Main results and proof index](README.md)

Use the [two-time setting](barrier.md#1-variables) and the [last-departure estimate](last.md). This chapter reduces the structural arrival cost by requiring coverage both at the last departure and at the terminal displacement.

Recall the sorted probabilities $`Z`$, the first probability $`p=p_1`$, the residual sum $`r=\sum_{i>1}p_i`$ and $`A=(1-p)(1-r)_+`$. Use the terminal sparse and structural departure means $`b,u`$, with $`s=b+u`$. For $`h\ge1`$ and $`k=1,2,\ldots,\infty`$ put

```math
\begin{aligned}
  H_h(p)&=\min\left\{h,\frac{2-p}{2(1-p)}\right\},&
  \widehat c_k&=\frac12+\frac1{4k-2},\\
  L_k&=\mathbb E[\min\{(X-1)_+,k\}\,1_{\{T=0\}}\mid Z],&
  W_h&=\sup_k\left(H_h(p)(bA-\widehat c_k b^2)_+-h L_k\right)_+.
\end{aligned}
```

Use $`H_h(1)=h`$ and $`\widehat c_\infty=1/2`$.

**Proposition.** We have

```math
\mathbb E W_h\le
  \min\{1,\max(1/2,(2h-1)s)\}\,bu. \tag{1}
```

In particular $`\mathbb E W_h\le bu/2`$ when $`(2h-1)s\le1/2`$.

## 1. Persistent and transient arrivals

Work first at a fixed finite structural merger. Use both signs and the same deterministic mesh $`\tau_0,\ldots,\tau_M`$ of [last departure §1](last.md#1-a-partition-by-departure-means). Write $`d=b/M`$, use $`\mathcal Z`$ for the enlarged ordinary observations, and for now evaluate $`p,A,L_k`$ in this merger, with conditioning on $`\mathcal Z`$.

For one sign write $`D_j`$ for the increment of sparse departures in step $`j`$, $`B`$ for all terminal sparse departures, and $`C_j,F_j`$ for the sparse and structural arrivals at the $`j`$th displacement. Partition the structural arrivals counted by $`F_j`$ into two counts.

* $`O_j`$ counts the arriving intervals also covering the terminal time.
* $`R_j=F_j-O_j`$ counts the rest.

These are tests of the **same elected interval** at each center. At a fixed merger and list size take the least speed elected within its class, at its center, throughout. In particular an arriving interval is absent originally. Let $`u_j=\mathbb E F_j`$, $`o_j=\mathbb E O_j`$ in the limiting law at this merger, with $`u_0=0`$. These means are independent of the sign.

We claim

```math
0\le o_j\le u_j,\qquad
o_j\le u_M-u_{M-j}. \tag{2}
```

Indeed at finite size let $`U(t)=\sum_I\min(t,|I|)`$ over the elected structural intervals of this merger. It is the expected arrival count at either displacement of magnitude $`t\in[0,\tau]`$, $`\tau=\tau_M`$. A particular interval of length $`\ell`$ contributes to the overlap expectation by

```math
(\ell-\tau+\tau_j)_+-(\ell-\tau)_+
  =\min(\ell,\tau)-\min(\ell,\tau-\tau_j).
```

The first term on the left measures covering both shifted times. The second removes those covering the original time too. A single real lift of each interval suffices in these intersections since the lengths and shifts are at most $`2/N`$ and $`N`$ is large. Thus the sum is $`U(\tau)-U(\tau-\tau_j)`$.

Choose each intermediate $`\tau_j`$ as the first attainment of $`jb_N(\tau)/M`$ by the sparse departure mean $`b_N`$, using equal time spacing if $`b_N(\tau)=0`$. Concavity of $`b_N`$ gives $`\tau_j\le j\tau/M`$. Thus $`\tau_{M-j}\le\tau-\tau_j`$, proving (2) before passage to limits. Each count is bounded by a structural endpoint count. At this fixed merger those counts have bounded second moments, so all these means pass to the limit.

## 2. The two products

In the limiting law at this merger,

```math
\mathbb E[D_j R_j C_M]=d(u_j-o_j)b,\qquad
\mathbb E[D_j R_j F_M]=d(u_j-o_j)u_M. \tag{3}
```

Here the first uses two sparse positions and the second two structural positions. We check the applications of the [mixed moment argument](barrier.md#1-variables).

First cut the sparse labels to $`N\tau v\le K`$ with the original masks. All participating interval tests then have bounded scaled errors. On structural labels at the fixed merger this follows from the bounded affine velocity forms in [the shifted observation argument](barrier.md#3-opposite-shifts-and-a-local-estimate). At a fixed numerator, $`D_j`$ requires an original hit still present at the previous step and absent at step $`j`$, whereas $`C_M`$ requires an original miss and a terminal hit. These tests are disjoint, hence have no shared-center contribution under sparse election. Likewise $`R_j`$ and $`F_M`$ are disjoint at every structural winner. The tests are intervals or fixed finite disjoint unions of intervals with label-dependent endpoints. For example $`R_j`$ requires a hit at step $`j`$ and misses at both the original and terminal times.

For the first identity use the two sparse positions and one selection formula with election in one structural class at a time, then add. For the second, at a fixed class the usual election identifies occupied lines on compact charts. The enlarged bounded window covers all three structural tests. Independent columns with a common center still have zero limiting probability. On a line the winning interval contains all the others at that center at every time, so the tests for $`R_j`$ and $`F_M`$ use different lines. Thus the conditional sparse first moment with the two lines observed applies. The structural distinct-line product has expectation equal to the product of the means, by the same pair calculation as in the [two-time setting](barrier.md#1-variables). Within one class this uses disjointness of the tests on each winner. Across different classes the two observations have the product intensity, with separate elections. These are precisely the mixed factorial calculations there, using the indicated new disjoint categories.

For clarity, the removal of $`K`$ needs no uncapped third moment at finite list size. In the joint limiting law at a fixed merger the error from a sparse omission has probability tending to zero by terminal tightness. Each of the two uncut products is integrable by Fatou, using a subsequence of cutoffs with summable omission probabilities and the bounded products of means just proved. Each cut product is bounded by its uncut counterpart since sparse masks did not change. Dominated convergence along these cutoffs gives (3). The same argument for first and second moments uses just the endpoint squares.

## 3. Charging both times

Write $`m_j`$ for the indicator of a miss of the combined lists at step $`j`$. We have

```math
\begin{aligned}
  B 1_{\{T=0\}}
  \le{}&\min\{(X-1)_+,k\}1_{\{T=0\}}+\frac{(B)_2}{4k-2}
    +m_M\\
  &+\sum_{j=1}^M\big(D_j C_j+D_j O_j1_{\{T=0\}}
    +D_j R_j(C_M+F_M)+m_j\big).
\end{aligned} \tag{4}
```

As usual omit the factorial term for $`k=\infty`$. By the [last-departure proof](last.md#2-the-last-departure) it suffices to pay one unit when $`T=0`$ and $`X=B>0`$. Take the first $`j`$ at which all $`X`$ original sparse intervals have left. Then $`D_j\ge1`$. If the step misses, or if $`C_j+O_j>0`$, this pays the unit. Otherwise $`R_j\ge1`$. All original sparse hits remain absent at the terminal displacement, so either $`C_M+F_M\ge1`$ or the terminal miss indicator pays. This proves (4).

Define

```math
\begin{aligned}
  V_M&=\sup_k\left(bA-(\widehat c_k+1/(2M))b^2-L_k\right)_+,\\
  f^\pm&=\frac1M\sum_j\mathbb E[O_j^\pm\mid\mathcal Z],\\
  e^\pm&=\mathbb E\!\left[
    m_M^\pm+\sum_j\big(D_j^\pm R_j^\pm(C_M^\pm+F_M^\pm)+m_j^\pm\big)
    \,\middle|\,\mathcal Z\right].
\end{aligned}
```

The [conditional sparse products](last.md#2-the-last-departure) cost $`(M+1)b^2/(2M)`$ for $`\sum_j D_j C_j`$. The remaining same-line terms admit the [same choice of sign at every step](last.md#3-one-sign-for-all-steps). Indeed an arrival on the first line is impossible on that sign and $`O_j`$ is a subcount of arrivals, using only the decisions of each contributing line at the three times. Its product with $`1-I_1`$ therefore uses just two lines. It follows that $`V_M\le bf^\pm+e^\pm`$ on both sides, and $`V_M\le b(1-p)f^\pm+e^\pm`$ on the chosen side.

Give weight $`H_h(p)-1/2`$ to the chosen sign and $`1/2`$ to the other. Since $`(H_h(p)-1/2)(1-p)\le1/2`$ this yields

```math
H_h(p)V_M\le\frac b2(f^++f^-)+(h-1/2)(e^++e^-). \tag{5}
```

At $`p=1`$ the left side vanishes. Importantly, the sign choice depends on $`\mathcal Z`$. The products in (3) have only unconditional estimates, so we allowed the larger coefficient on **both** errors.

Put $`I=\sum_{j=1}^M d u_j`$ and $`O=\sum_{j=1}^M d o_j`$. We have $`0\le O\le I`$ and

```math
I+O\le d\sum_{j=1}^M(u_j+u_M-u_{M-j})=bu_M+d u_M.
```

The extra $`d u_M`$ comes from the surviving boundary terms $`u_M-u_0`$. For either sign $`b\mathbb E f^\pm=O`$. By (3), $`\mathbb E e^\pm`$ equals $`(b+u_M)(I-O)`$ plus the expected misses shown, counting the terminal miss twice. Thus (5) gives

```math
\begin{aligned}
  \mathbb E[H_h(p)V_M]
  &\le O+(2h-1)(b+u_M)(I-O)+\mathcal E_M\\
  &\le\max\{1/2,(2h-1)(b+u_M)\}(bu_M+d u_M)+\mathcal E_M,
\end{aligned}
```

where $`\mathcal E_M=(h-1/2)\sum_\pm\mathbb E[m_M^\pm+\sum_{j=1}^M m_j^\pm]`$. We used $`2O+(I-O)=I+O`$.

## 4. Exhaustion and constants

Keep $`M,h`$ fixed and increase the structural merger with fresh elections. The truncated miss probability at each endpoint is bounded by the omitted raw means plus the limiting full miss probability, which is zero by stationarity and almost coverage. Thus $`\mathcal E_M\to0`$ even with the repeated terminal terms. We have $`u_M\to u`$ by comparing elected occupancies at the two endpoints, as in [last departure §4](last.md#4-exhaustion).

The left side passes by the same clipped exhaustion as there. For finitely many finite caps, use continuous nonnegative weights summing to at most one, depending on finitely many sorted probabilities. Replace $`L_k`$ in the linear combination by its defining random variable and pass to the joint law. The factor $`H_h`$ is continuous, the count tests are bounded and discrete and $`r`$ may be truncated by the uniform expected tail bound. Restore conditioning on $`Z`$, approximate bounded measurable choices of the weights with values in the same simplex, and maximize. Increase the set of caps, including the infinite cap by conditional monotone convergence of $`L_k`$. This gives the estimate with the full law for each $`M`$.

Now $`d u\to0`$ and $`V_M`$ increases to $`\sup_k(bA-\widehat c_k b^2-L_k)_+`$ in this law as $`M\to\infty`$. Multiplying the latter by $`H_h(p)`$ dominates $`W_h`$ since $`H_h(p)\le h`$. Combining with [the original bound](last.md) proves (1).

For $`s\le1/5`$ the factors given by (1) at $`h=7/5,11/5`$ are at most $`1/2,17/25`$, respectively. Both are at most $`1/2`$ if $`s\le5/34`$. One may also use $`W_h\le (h/h_0) W_{h_0}`$ pointwise whenever $`1\le h_0\le h`$, since $`H_h(p)/h`$ is nonincreasing. Thus at $`s\le1/5`$ take $`h_0=7/4`$ to reduce $`17/25`$ to $`22/35`$.
