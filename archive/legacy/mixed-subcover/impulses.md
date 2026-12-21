# Last sparse departures in the presence of a grid hit

[Statement and proof index](README.md)

## 1. Required deficit bound

Use [the displacement in (15)](edges.md#3-choosing-the-times) and the notation there. In the one-time law let $`Z`$ be the pair of the sorted probability sequence of $`T`$ and the indicator $`e`$ from [Setup](setup.md#2-counts-and-conditioning). Append $`e`$ as a new probability to this sequence and sort, placing it first if it equals one. Thus in [the pricing inequality (12)](../return-pairs/price.md#1-moments) the structural count is $`T+e`$. Write $`p`$ for the largest probability after appending, $`r_*`$ for the sum of all the others, and

```math
A=(1-p)(1-r_*)_+,\qquad H_h(p)=\min\left(h,\frac{2-p}{2(1-p)}\right).
```

Take $`H_h(1)=h`$. In this chapter $`h`$ is $`7/5`$ or $`11/5`$. For caps $`\ell=1,2,\infty`$ use

```math
c_\ell=\frac12+\frac{1}{4\ell-2},\qquad
L_\ell=\mathbb E\left[\min\{(X-1)_+,\ell\}1_{\{T+e=0\}}\mid Z\right],
  \qquad c_\infty=1/2.
```

Take

```math
W_h=\max_\ell\left(H_h(p)(bA-c_\ell b^2)_+-hL_\ell\right)_+.
```

This gives all the pointwise inequalities in (12) there, including when $`e=1`$ since then $`W_h=0`$.

Put

```math
a_0=1-g-k,\qquad Q=1-r/2+\big(f+(r-1/2)^2\big)/12,
```

where $`a_0`$ is the probability that neither endpoint is hit by $`G`$, $`r=\mathbb E T`$ and $`f`$ is the expected sum of squares of the probabilities **before** appending $`e`$. We will prove

```math
\begin{aligned}
  \mathbb E W_h\le I_h:=b\big[&
    k(1-b/2)Q+g(hb/2+u_0)\\
  &+u_0\max\{a_0/2,\ (2h-1)(b+a_0u_0)\}\big].
\end{aligned}
\tag{19}
```

This only uses the unconditional mixed product in (5) of [Setup](setup.md#2-counts-and-conditioning) for the terms with two sparse and one higher-dimensional position.

## 2. A partition and two charges

Use a fixed finite merger in $`P`$, with freshly elected intervals within each class. For now use the corresponding $`T,r,f,u_0`$. Keep the full $`G`$ observations, the full sparse list and the original displacement $`\tau`$. Condition on $`\mathcal H`$ in [Setup §2](setup.md#2-counts-and-conditioning), using the same formulas for $`L_\ell`$ with this larger conditioning. Work on $`e=0`$, where $`p,r_*`$ apply to $`T`$ alone. For sign choices below evaluate those two parameters from $`T`$ alone also off this event. For one sign at a time, write $`e_j`$ for the $`G`$-hit indicator after shifting in that direction by $`\tau_j`$.

As in [the last sparse departure proof](../return-pairs/last.md#1-a-partition-by-departure-means), choose

```math
0=\tau_0\le\tau_1\le\cdots\le\tau_J=\tau
```

at equal increments of the mean sparse departure count, using the first attainment at intermediate steps and uniform time spacing if the mean is zero.

The choice is made at finite $`N`$. In a joint limiting law write $`B`$ for all sparse departures by the terminal time, $`D_j`$ for their increment at step $`j`$, $`C_j`$ for sparse arrivals at that time and $`F_j`$ for arrivals in $`P`$. As usual an arrival is a winning interval present at the indicated time and absent at the origin. These sparse means are $`b,d=b/J,b_j=jd`$, respectively. Split $`F_j=O_j+R_j`$, where $`O_j`$ counts the arriving intervals that cover also the terminal point. Write $`u_j=\mathbb E F_j`$, $`o_j=\mathbb E O_j`$ at steps $`1,\ldots,J`$. Thus the terminal mean is $`u_J=u_0`$, where the subscript zero in $`u_0`$ indicates the residual list.

Set

```math
I=\sum_{j=1}^J d\,u_j,\qquad O=\sum_{j=1}^J d\,o_j.
```

These are independent of the sign. By [the persistent and transient arrival calculation](../return-pairs/end.md#1-persistent-and-transient-arrivals),

```math
0\le O\le I,\qquad I+O\le(1+1/J)b u_0.
\tag{20}
```

Indeed the mean of arrivals at time $`x`$ is a concave sum $`U(x)`$ of $`\min(x,\text{interval length})`$. The overlap mean at step $`j`$ is $`U(\tau)-U(\tau-\tau_j)`$ at finite size. Concavity of the sparse departure mean gives $`\tau_j\le j\tau/J`$, hence $`\tau-\tau_j\ge\tau_{J-j}`$. Summing the resulting bounds gives (20).

Suppose first $`e=e_J=0`$. For $`j=1,\ldots,J`$ let $`v(j)`$ be the first index at or after $`j`$ with $`e_{v(j)}=0`$, and let $`m_j`$ indicate a miss of $`W`$, the finite $`P`$ merger and $`G`$ together at step $`j`$.

The deterministic last-departure inequality now reads

```math
\begin{aligned}
  B\,1_{\{T=0\}}\le{}&
    \min\{(X-1)_+,\ell\}1_{\{T=0\}}+(B)_2/(4\ell-2)
    +\sum_{j=1}^J m_j+\sum_{j=1}^J D_j C_{v(j)}\\
  &+\sum_{j:e_j=1}D_j F_{v(j)}1_{\{T=0\}}\\
  &+\sum_{j:e_j=0}\left(D_j O_j1_{\{T=0\}}+
    D_j R_j(C_J+F_J)\right).
\end{aligned}
\tag{21}
```

Omit the factorial term at infinite cap. In fact $`(B-\ell)_+\le (B)_2/(4\ell-2)`$ for integral $`B`$ by $`(B-2\ell)(B-2\ell+1)\ge0`$. Since $`B\le X`$, it remains to pay at most one unit when $`T=0`$, $`B=X>0`$. Take the first step $`j`$ by which all $`X`$ original sparse intervals have departed. Then $`D_j\ge1`$. At $`v(j)`$ a miss or a sparse arrival pays. Otherwise $`F_{v(j)}\ge1`$, which pays if $`e_j=1`$. If $`e_j=0`$, then $`v(j)=j`$. Either $`O_j\ge1`$ or $`R_j\ge1`$. In the latter case the terminal miss or a terminal arrival in $`W,P`$ supplies the other factor needed. All original sparse hits remain absent and $`e_J=0`$. This proves (21).

## 3. Conditioning and choice of sign

Use the auxiliary quantity

```math
V=1_{\{e=0\}}\max_\ell
  \left(bA-(c_\ell+1/(2J))b^2-L_\ell\right)_+.
```

The sign is chosen from the $`P`$ data in $`\mathcal H`$. As in [the same-sign argument](../return-pairs/last.md#3-one-sign-for-all-steps), one sign forbids arrivals on the first line at all steps. Namely choose the increment of error to have the same weak sign as the original error of its representative. This persists for every multiple and every earlier displacement. When $`p=0`$ either sign suffices. Weight this sign by $`H_h(p)-1/2`$, and the other by $`1/2`$, so the total is $`H_h(p)`$. Both the choice and these weights are functions of the remaining factors' ordinary and structured data alone, independent of the $`G`$ observations.

On $`e=e_J=0`$ use (21) as follows.

* The conditional expectation of the left side is at least $`bA`$. Keep the first line absent, subtract the costs of each other line present while the first is absent, and use the sparse first moment given any two lines. By conditional pair independence this gives $`b(1-p)(1-r_*)`$, and we may take the positive part. The conditional factorial cost on $`B`$ uses mean $`b^2`$.
* For the sparse arrival terms, the conditional expectation of $`D_j C_{v(j)}`$ is $`d b_{v(j)}`$ by the disjoint sparse pair rule, since $`v(j)`$ is known. The part $`\sum d b_j=b^2(1+1/J)/2`$ and the factorial cost on $`B`$ give exactly $`(c_\ell+1/(2J))b^2`$. Thus the remaining terms, including the extra sparse cost $`\sum d(b_{v(j)}-b_j)`$, bound $`V`$.

* For $`O_j`$ or $`F_{v(j)}`$ in the terms with $`1_{\{T=0\}}`$, on the chosen sign replace that indicator by absence of the first line. By the sparse first moment on two lines and the two-line conditional product, the conditional cost is at most $`d(1-p)`$ times the conditional arrival mean. On the other sign drop the indicator, at cost at most $`d`$ times that mean. Since $`(H_h(p)-1/2)(1-p)\le1/2`$, both weighted costs are bounded by half the respective $`d`$ times conditional mean. This uses [the shifted line rules](setup.md#3-displacements-and-mixed-products), which permit $`v(j)`$ since all its choices are given by the distinguished factors.
* For the remaining terms use the bound $`h-1/2`$ on either sign weight.

If $`e=0`$ but $`e_J=1`$ we use the elementary bound $`V\le(bA-b^2/2)_+`$ instead of (21). The terminal indicators can differ on the two signs. In each realization apply the appropriate bound separately before taking the weighted sum. The sum on the left is $`H_h(p)V`$.

## 4. Integrating the charges

All probabilities and expectations below refer to the finite merger's limiting law. Each sign has probability $`a_0=1-g-k`$ of $`e=e_J=0`$ and probability $`k`$ of $`e=0,e_J=1`$.

**Sparse arrivals.** On $`e=e_J=0`$ the extra sparse cost for a run of $`l`$ consecutive active steps is $`d^2l(l+1)/2`$. This is at most $`b^2(1+1/J)l/(2J)`$. The expected number of active steps is $`gJ`$ for either sign. Since the weights are independent of the $`G`$ decisions, their combined extra cost is at most $`h b^2(1+1/J)g/2`$.

**Structural arrivals with $`1_{\{T=0\}}`$.** The $`O_j`$ terms cost at most $`a_0 O`$ after both signs by the half weights, dropping the restriction $`e_j=0`$. For $`e_j=1`$ skip to $`v(j)`$ and use the corresponding arrival mean $`u_{v(j)}\le u_0`$. After the first-line bound we may integrate each of these arrival means independently of the $`G`$ events choosing the index, by [Setup §2](setup.md#2-counts-and-conditioning). Thus the total additional charge is at most $`g b u_0`$.

**Transient arrivals.** The products $`D_jR_jF_J`$ use one sparse and two distinct structural positions. Drop the condition $`e_j=0`$ but retain $`e=e_J=0`$ and use the conditional product given the $`G`$ events. The products $`D_jR_j C_J`$ use two sparse and one structural position. For them drop **all** $`G`$ restrictions and use only the unconditional product formula. Indeed $`R_j`$ requires absence at the terminal displacement whereas $`F_J`$ requires a terminal hit. Also the sparse arrival $`C_J`$ is disjoint from the departure test. The combined cost from these products is therefore at most

```math
(2h-1)(b+a_0u_0)(I-O).
```

Together with $`a_0 O`$ this is bounded by

```math
(1+1/J)b u_0\max\{a_0/2,(2h-1)(b+a_0u_0)\}
```

by (20). The cost of the miss indicators in (21) tends to zero on increasing the merger for fixed $`J`$, by the union bound on the omitted labels and almost coverage.

**Active terminal point.** The observations assigning the weights and the value $`A`$ are independent of the $`G`$ decisions when computed on $`T`$ alone. Thus across the two signs the cost is at most

```math
k\,\mathbb E\left[H_h(p)(bA-b^2/2)_+\right]
  \le k b(1-b/2)\,\mathbb E(1-\lambda_0/2)_+,
```

where $`\lambda_0=p+r_*`$ is the sum of probabilities for $`T`$ alone. Indeed $`0\le A\le1`$ gives $`(A-b/2)_+\le(1-b/2)A`$, and

```math
H_h(p)A\le (1-p/2)(1-r_*)_+
  \le (1-\lambda_0/2)_+.
```

Use

```math
(1-v/2)_+\le1-v/2+(v-1/2)^2/12.
```

For $`v\ge2`$ the right-hand side is $`(v-7/2)^2/12`$. The mean and variance of $`\lambda_0`$ are $`r,f`$ by [the line probability law](setup.md#2-counts-and-conditioning), giving exactly the factor $`Q`$ in (19).

## 5. Passing to the full law

Add the four bounds to control $`\mathbb E[H_h(p)V]`$. The maximum over caps was permitted since all charges were independent of the cap. The inequality also bounds the expected maximum of the deficits defining $`W_h`$ with $`c_\ell`$ replaced by $`c_\ell+1/(2J)`$. Indeed $`H_h(p)\le h`$ and $`L_\ell\ge0`$.

Projecting the conditional expectations back to $`Z`$ preserves this upper bound by convexity of the positive maximum. More explicitly, for fixed $`J`$ test the unconditioned deficits against continuous nonnegative weights with sum at most one depending on finitely many sorted probabilities of $`T`$ and on $`e`$. Inside the expectations replace each $`L_\ell`$ by the corresponding random variable. Increase the finite merger as in [the sorted exhaustion](../line-probabilities/limit.md), retaining $`e`$. The expected tails of the probability sums go to zero uniformly. The capped tests are bounded, and the infinite-cap test is dominated by $`X`$, of finite second moment. Also $`u_0`$ converges by the interval comparison at the two endpoints, and $`f`$ converges by the expected tail bound. This gives the inequality in the full limiting law against all such weights. Approximate measurable simplex-valued weights in the same simplex and maximize, as in [the original exhaustion](../return-pairs/end.md#4-exhaustion-and-constants). Finally send $`J`$ to infinity, keeping the original one-time limiting law fixed. This proves (19).
