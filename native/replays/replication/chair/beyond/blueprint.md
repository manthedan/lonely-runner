# A uniform optimum with no restriction on the replacement speeds

Research draft, 31 December 2026. The proof has three parts. This page removes the height and divisibility assumptions, [the contact argument](contacts.md) treats every fixed finite set of multipliers at once, and [the rational certificate](certificate.md) verifies the inequalities used in that argument. [Scope, comparison and replays](sources.md).

## A1. Main claim

Fix an even integer $`N=2n`$, $`m\to\infty,\ m=o(N)`$, and any positive integer Q, all varying together. Start with $`Q,2Q,\ldots,(N-1)Q`$. Delete **precisely** $`Q q_i`$, where $`q_i=N-2i,\ 1\le i\le m`$. Insert any m distinct positive integer speeds outside the original progression. This gives $`N-1`$ speeds V. Outside the progression means that no deleted speed may be put back. There is no height bound and no requirement of divisibility by Q. Let

```math
p_N(V)=|\{t\bmod1:\ \|vt\|>1/N\ \forall v\in V\}|,\qquad
P(V)=N^2 p_N(V)/(2m^2).
```

Here and below $`\|\cdot\|`$ is distance to an integer. Write $`V_2`$ for inserting $`2Qq_i`$ at every i. Then

```math
P(V_2)\longrightarrow 4(\log 2-1/2)/\pi^2,\qquad
  \frac{\inf_V P(V)}{P(V_2)}\longrightarrow 1-\sigma,\quad
0.114030<\sigma<0.114031.
```

In particular **every race in this family has a strict time for large parameters**, even on sequences where m grows arbitrarily slowly. No reduction of unrestricted Lonely Runner to this family is known.

## A2. Sharp description of all near minimizers

Write $`c_i=0`$ if $`3\mid n-i`$, 1 otherwise. Use the two roots $`\theta_0=0.243576\ldots,\ \theta_1=0.220847\ldots`$ and the exact $`\sigma`$ in [(8) and (10) of Y](../switch/even.md). The predicted insertion at i is $`3Q q_i`$ if $`i/m<\theta_{c_i}`$, and $`2Qq_i`$ otherwise. Call $`V_*`$ this choice and E the set of i at which the predicted speed is absent from V.

For near minimality $`P(V)=\inf P+o(1)`$ it is **necessary and sufficient** that

```math
|E|=o(m),\qquad \sum_{i\in E} C_{q_i}=o(m^2/N^2). \tag{1}
```

Here $`C_{q_i}`$ is the individual central term below, computed from V. This second condition matters even for one exceptional position. If **each hole has its own assigned partner** $`t_i Qq_i`$ with $`2\le t_i\le T`$ for a fixed T, the second condition follows from the first since every $`C_{q_i}=O_T(m/N^2)`$. Merely choosing m distinct speeds from the union of the menus is insufficient, as shown by [the even review §2](../../r4/even/blueprint.md). The infimum includes all choices of m new speeds for the given Q. The answer is uniform in Q.

## A3. Isolated intervals for the holes

Normalize each insertion by Q, in lowest terms $`a/b`$, so $`b\mid Q`$, and $`a\ge N`$ for integral rows. For independent uniform Z modulo Q define

```math
D_i(Z)=\max\big(\{b q_i/a:q_i\mid a,\ b\mid Z\}\cup\{0\}\big),\quad
C_{q_i}=\frac2{N q_i}
\sum_{\substack{2i\le F<N\\(F,q_i)=1}}
\mathbb E\, (2i/F-D_i(Z))_+.
```

We use [U3 and U4](../scattered/blueprint.md) and repeat the needed proof. Except at finitely many endpoints, on the base $`x=Qt\bmod1`$ clearing the retained speeds, some omitted q fails by spacing. Its closest fraction is reduced since every proper divisor is retained. Reflect and write $`x=(h+z/N)/q`$, h a unit, $`0<z<1`$. Take $`F\in[N-q,N)`$ with $`hF=-1\bmod q`$. An original noncentral failure has residual $`-1`$, so can occur only at the largest representative F or a smaller representative with $`vz\ge N-q`$. The smaller ones are below $`N-q`$. F is odd and retained. Thus $`0<z<(N-q)/F`$ exactly, and there is just one failing original speed. Reflection doubles the weight $`1/(Nq)`$.

On lifts $`t=(j+x)/Q`$, any hit by a row needs $`|a x-j'|\le b/N,\ b\mid a j+j'`$. A zero residual $`f=ah-qj'=0`$ occurs exactly when $`q\mid a,\ b\mid qj+h,\ z\le bq/a`$. The b of all such rows are coprime to q. Their joint divisibility tests have the stated Z law. For $`f\ne0`$, $`g=(a,q)`$ divides f, $`|f|\le(bq+a)/N`$, and each f gives at most g choices of h, determining $`j'`$. Each pair costs at most $`\min(1/(Nqb),2/(Na))`$ on this sign, already averaged over lifts. Multiplying and summing the two signs costs at most $`12/N^2`$ **per row per hole**. In particular the true length on any j holes lies between their sum of C's minus $`12mj/N^2`$ and that sum.

## A4. Bounded normalized price forces almost all holes to have bounded integral partners

Suppose $`P(V)=O(1)`$. For a fixed integer $`T\ge3`$, mark a hole if it has an integral row $`t_i q_i`$ in Q units with $`2\le t_i\le T`$, choosing the smallest. These marked rows are distinct for large N since $`2Tm<N`$. Let $`u_T`$ be the number unmarked and k the number of nonintegral rows. We claim

```math
\lim_{T\to\infty}\limsup_{N\to\infty} u_T/m=0,
  \qquad k=o(m). \tag{2}
```

For unmarked i and $`z>1/T`$, no integral central hit can occur. Put
$`h_i=\sum 1/b`$ over the nonintegral rows with $`q_i\mid a,\ a/q_i\le Tb`$.
For a fixed row the number of possible integers $`a/q_i`$ is at most $`1+2m Tb/(N-2m)`$ if the set is nonempty, by the range of $`q_i`$. Thus $`\sum h_i\le m(1/2+2m T/(N-2m))`$. The probability of avoiding the relevant divisibilities is at least $`\prod(1-1/b)\ge\exp(-2h_i)`$ by positive association of decreasing functions of the independent prime valuations of Z truncated at Q. For completeness, two decreasing functions of one coordinate have nonnegative covariance by multiplying their differences on two independent draws. Condition on one coordinate and use induction, then apply repeatedly to products of indicators.

Write $`y_i=i/m,\ W_i=\prod_{3\le p\le6m,\ p\mid n-i}(1-1/p)`$ over primes. The central sum with threshold $`1/T`$ satisfies

```math
\frac1m\sum_{\substack{2i\le F<2Ti\\(F,q_i)=1}}(2i/F-1/T)
  =y_i W_i(\log T+1/T-1)+e_{i,T},\quad
\sum_i |e_{i,T}|=o_T(m). \tag{3}
```

The subscript means for T fixed. This is [Y3](../switch/even.md), integrating $`1/r-1/T`$ on $`1<r<T`$. At fixed prime cutoff D the count by residues gives the factor $`W_i^{(\le D)}/2`$ in the F variable. The omitted prime tests through $`2Tm`$ discard in total $`O_T(m^2/D+m\log(2m))`$ pairs, bounding each prime's contribution by $`(1+m/p)(1+2Tm/p)`$. Also the average difference of W and its truncation is $`O(1/D+\log(2m)/m)`$.

If $`u_T\ge\epsilon m`$ then, for large N depending on T, at least $`\epsilon m/2`$ unmarked i have $`y_i,W_i,e^{-2h_i}`$ all bounded below by positive constants depending only on $`\epsilon`$. Use the mean bound on $`h_i`$, discard a short prefix and use $`\sum -\log W_i=O(m)`$ from $`-\log(1-1/p)\le2/p`$ and counting multiples. By (3), on those sites the total normalized price is at least $`c_\epsilon(\log T+1/T-1)-6-o_T(1)`$, the 6 paying for all noncentral hits by A3. This is impossible for sufficiently large **fixed** T. Then $`k\le u_T`$ gives (2).

## A5. A comparison independent of the cutoff in its leading error

Make $`V^{(T)}`$ by retaining the chosen integral rows at marked sites and putting $`2Qq_i`$ at every unmarked one. At fixed T and large N this is an admissible list. At the marked sites, dropping the $`u_T`$ other rows costs at most $`12mu_T/N^2`$ from nonzero residuals. An integral central hit there is already included in the chosen central hit by minimality of $`t_i`$. For a nonintegral contact to matter we must have $`a/q_i\le Tb`$ and $`F<2Ti`$. The count of sites per row from A4, a lift fraction $`1/b`$, and at most $`2Tm`$ possible F therefore give total cost $`O_T(mk/N^2)=o_T(m^2/N^2)`$. Adding the new doubles can only shorten length. At unmarked sites the new doubles bound the whole cost by $`O(mu_T/N^2)`$, since only $`F<4i`$ can survive. Consequently

```math
P(V)\ \ge\ P(V^{(T)})-C u_T/m-o_T(1) \tag{4}
```

with C **absolute**. Taking T fixed before taking limits is essential.

## A6. Finish the lower bound and stability

By [B1–B8](contacts.md), for fixed T the truncated price is at least $`P(V_*)-o_T(1)`$. Moreover, for each $`\delta>0`$, a fraction $`\delta`$ of disagreements of its assigned multipliers with the prediction costs an additional $`c(\delta)>0`$ independent of T, up to the fixed-T errors. Any absent prescribed row must give an assignment disagreement, except possibly at the $`u_T`$ unmarked sites. Near minimizers have bounded price since $`V_*`$ is available. Apply (4), then (2), to prove the claimed infimum and $`|E|=o(m)`$ for near minimizers. [Y1–6](../switch/even.md) evaluates $`P(V_*)`$.

## A7. Keep the actual price of the exceptional sites

If $`e=|E|=o(m)`$, compare V with $`V_*`$ on all sites outside E. The common rows contain the prescribed partner there. Each of the e rows on either side can alter the noncentral cost by $`O(m/N^2)`$ by A3. For a central change we need $`a/q_i\le 3b,\ F<6m`$, so its cost over all these sites is also $`O(m/N^2)`$ by A4 with T equal to 3, including integral rows. On E the cost for $`V_*`$ is $`O(me/N^2)`$, and for V it is the sum of C's with that error by A3. Hence

```math
P(V)-P(V_*)=\frac{N^2}{2m^2}\sum_{i\in E} C_{q_i}+O(e/m).
```

This proves (1). [Boundary examples](boundary.md) show that neither the exceptional sum nor the asymptotic tolerance in the statement may simply be suppressed.
