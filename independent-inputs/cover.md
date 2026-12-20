# Testing nineteen times

[Statements](README.md) · [Directional factors](directions.md)

## 1. A general estimate

Consider two sublists $`A,D`$ of an interval process as in [the application](README.md#3-application-to-two-recurrence-tests) that together cover, with total weight at most two. Here and below weight means the expected number of intervals covering one time. Assume that each list is stationary and has product factorial pairs including its marks, that the first intensity of $`D`$ is unchanged on observing $`A`$ and that $`A`$ misses zero with positive probability $`r`$. These assumptions can be imposed in a conditional law. We prove

```math
r\ge1/8,\qquad z\ge1+1/1000, \tag{18}
```

where $`z`$ is the weight of $`D`$.

On a miss the conditional mean from $`D`$ is $`z`$, so $`z\ge1`$ and $`A`$ has weight at most one. Recall [the two-time estimate](../mark-queries/application.md#2-consequence-for-a-cover). For a single list of intensity on marks $`\alpha`$ let

```math
d(t)=\int\min(t,\ell)\,d\alpha
  \qquad(t\ge0).
```

Let $`L,R`$ count the intervals covering only zero or only $`t`$ among these two times, respectively. Let $`X_0,X_t`$ be the two full counts for the list. Then

```math
\mathbb E L=\mathbb E R=d(t),\quad
\mathbb E LR=d(t)^2,\quad
L\le LR+(X_0-1)_+ +1_{\{X_t=0\}}.
```

Indeed if $`R=0`$ and $`X_t>0`$ at least one interval covers both times. For $`A`$ of weight at most one the last two expectations on the right are each at most $`r`$. At $`d(t)=1/2`$ this gives $`r\ge1/8`$. If the weight of $`A`$ is below $`1/2`$, the bound is immediate.

Use $`d,L,R,X_0,X_t`$ now for $`D`$. On a joint miss $`E`$ by $`A`$ the inequality reads $`L\le LR+X_0-1`$. Take the expectation against $`1_E`$ using the conditional mean for the linear terms and bounding the product by its full mean. Then

```math
(d(t)-z+1)\Pr(E)\le d(t)^2. \tag{19}
```

## 2. Counting all the pairs

Suppose $`z-1<\delta=1/1000`$. Choose $`s>0`$ with $`d(s)=u\delta`$, $`u=8/7`$, by continuity and $`z\ge1`$. At the nineteen times $`0,s,\ldots,18s`$ the number $`N`$ of misses by $`A`$ satisfies

```math
\mathbb E\binom N2\ge 2\mathbb E N-3
  \ge 19/4-3=7/4.
```

But with $`x_j=d(js)/\delta`$ and $`f(x)=x^2/(x-1)`$, (19) gives

```math
\mathbb E\binom N2\le
  \delta\sum_{j=1}^{18}(19-j)f(x_j). \tag{20}
```

The increments $`v_j=x_j-x_{j-1}`$ are nonnegative and nonincreasing, starting at $`u`$. Thus $`(x_j)`$ is a convex combination of the eighteen vectors $`(u\min(j,k))_{j=1}^{18}`$ with weights $`(v_k-v_{k+1})/u`$, setting $`v_{19}=0`$. The sum in (20) is convex in this vector. On these eighteen choices the maximum is at $`k=1`$ or $`k=18`$, since stepping from $`k`$ to $`k+1`$ changes the sum by a positive multiple of $`f(u(k+1))-f(uk)`$, whose sign can only go from negative to positive.

At $`k=1`$ the sum is $`10944/7`$. At $`k=18`$ it is at most

```math
18 f(u)+\sum_{j=2}^{18}(19-j)(uj+1+7/9)=12032/7
```

by $`f(x)=x+1+1/(x-1)`$. Both bounds are less than $`1750`$, contradicting (20). This proves (18).
## 3. Applying the estimate

First take $`A=Y_R`$ and $`D=X-Y_R`$, and then $`A=Y_F`$ and $`D=X-Y_F`$. In each case the hypotheses in §1 hold given the separate rate measures. These are exactly the inputs in [the real argument](../mark-queries/application.md#2-consequence-for-a-cover) and [the finite argument](../finite-blocks/cover.md#3-all-blocks), including positivity of the miss probability. The conditional identities hold as measure identities, so times can be chosen after fixing the rates. Each remaining list contributes mean at least $`1+1/1000`$ by (18). Adding and subtracting the whole weight proves the general lower bound on $`Z`$.

Now assume $`G`$-ergodicity and use $`A=Y_R\cup Y_F`$ and $`D=Z`$. The separate product pair laws follow from [Location §2](location.md#2-the-atoms) since all the rates are constant. The conditional intensity requirement is [Theorem 3](directions.md#3-independence). We must still verify a positive probability of missing by $`A`$.

The disjointness in Theorem 3 implies $`Y_F\subset X-Y_R`$. So the intensity of $`Y_F`$ given $`\mathcal B_R`$ is bounded by a constant times Haar measure, by property 1 in [Directional factors](directions.md#1-smaller-factors) and the diffuse bound. Its variance estimate is (16) with constant rate, by ergodicity. The white covariance proof in Location §2 therefore gives constant conditional intensity, also for every mark test. Apply the carrier theorem exactly as in [Location §3](location.md#3-revealing-the-located-points), with observation $`\mathcal B_R`$ and additional states revealing $`Y_R`$. Thus $`Y_F`$ has the same conditional first intensity even given all of $`Y_R`$.

The weight of $`Y_F`$ is at most $`1-1/1000`$ by the first paragraph. The probability of missing zero by $`Y_R`$ is at least $`1/8`$. Given any such miss, the probability of a miss also by $`Y_F`$ is at least $`1/1000`$ almost surely by its conditional mean. This proves the required positivity. Apply (18) to the union and its complement to conclude.
