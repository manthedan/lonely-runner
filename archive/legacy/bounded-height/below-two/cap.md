# Using all the missing denominators at the upper endpoint

[Main results and proof index](README.md)

Use the hypotheses of the [main theorem](README.md) and the notation of [the global count](averaging.md). We derive

```math
\bar D\le \frac5{24},\qquad
G_N\le\frac5{72}N+o(N).
```

Two small endpoint tables on the fields of order five and seven are used in addition to the [upper rates](../reflection/tail.md). The additional finite checks appear in [the endpoint checker](check_endpoint.py).

## 1. Prices and widths

Set $`W=24/35,\ c=1/3,\ \gamma=7/13`$. For a tail mask $`T`$ let $`a_T`$ be the initial full width immediately below two on $`U=U_{210}`$,

```math
a_T=\sup\{s\in[0,c]: B_0(T,s)=s\}.
```

By $`0\le F\le1`$ the original profile is full on this initial interval, almost everywhere in all remaining coordinates. Write $`K_T`$ for the speed law on tail masks avoiding $`T`$. Put $`x=\bar D`$. We may assume $`x>0`$, and $`x\le c`$ by the ordinary endpoint test. Define

```math
g(S)=\min(x,a_S),\quad t_S=x-g(S),\quad
w=\mathbb E t_S,\quad w_T=K_T t.
```

Subscripts on $`w`$ refer to averaging, unlike those on $`t`$.

Consider three denominator classes indexed by $`i=0,5,7`$. They have units at two and three, and among five and seven their divisors are none, five only, and seven only respectively. Let $`D_{i,T}`$ be the price $`3(1-M)+H(c)`$ for speed law $`K_T`$ further conditioned to avoid $`i`$ when $`i\ne0`$. Put

```math
r_0=r=\frac8{35},\qquad r_5=\frac27,\qquad r_7=\frac4{15},
  \qquad P_{i,T}=D_{i,T}+r_i K_Tg,\qquad P_i=P_{i,\varnothing}.
```

These are averages of the same speed function. Indeed the second term on the speed side is $`g(S)/3`$ times the indicator of being prime to 35. In particular $`P_0=(1+r)x-rw`$. Let $`h_{i,T}(a)`$ be the ordinary upper occupied length through depth $`a`$ at denominator class $`i,T`$, namely the integral from $`0`$ to $`a`$ of the conditional mean of $`F`$ at $`2+d`$ in that class.

Apply [the reflection argument](../reflection/rows.md#3-above-two) to this price at each class with $`\phi_i(d)=d+r_i(x-d)_+`$. At five and seven keep the full denominator label fixed and use uniform speed labels, restricted to units precisely at the divisors in $`i`$. The fixed-sum pairings and fold preserve these marginals. Use the upper rates as in [the endpoint proof](averaging.md#2-the-endpoint-comes-from-above-two). At a gap with $`0<d<c`$ the allowed sums at the active prime need only be the units at which the denominator density is below one. The same cylinder argument applies by including this set of sums among the sets of relative density above $`3/4`$. With four such sets the total failure probability is still strictly below one.

Retain only the reflected savings on $`U`$. The positive even valuations of the reflected difference have measure $`1/6`$ at two and imply an odd speed. The unit condition at three contributes $`2/3`$. Multiplying by three and by the conditional probability of being prime to $`35`$ gives $`r_i`$. The available real interval on each speed mask $`S`$ has length at least $`\min(d,g(S))`$, since the profile is full there. This remains true after restricting to the indicated compact labels, by absolute continuity. Replacing this length by $`g(S)`$ costs at most $`(x-d)_+`$. The active prime and any tag are above seven and independent of these early-prime conditions.

Thus the same [tail allocation](../reflection/tail.md) with the infinite-tail justification in [the global count, §3](averaging.md) gives

```math
\begin{aligned}
  J_i&=\mathbb E(P_i-P_{i,T})_+,\\
  \mathbb E[h_{i,T}(c)+r_i(x-h_{i,T}(x))]&\ge P_i+\gamma J_i.
\end{aligned} \tag{1}
```

Indeed $`\phi_i(d)\ge P_{i,T}`$ at every ordinary upper gap. At every active tail level the same inequality holds for its own speed law. All these tests include the endpoint approached from above. Therefore $`x-h_{i,T}(x)\le(x-P_{i,T})_+/(1-r_i)`$. With $`h_i=\mathbb E h_{i,T}(c)`$, (1) gives

```math
h_i\ge P_i-\frac{r_i}{1-r_i}(x-P_i)_+
  +\left(\gamma-\frac{r_i}{1-r_i}\right)J_i. \tag{2}
```

All three coefficients of $`J_i`$ are positive.

## 2. Controlling the shortfall below two

For nonnegative functions of the speed masks we have

```math
K_T f\le R_T\mathbb E f,\qquad
R_T=\prod_{p\in T}\frac p{p-1},\qquad
\mathbb E R_T\le 1+\epsilon,\qquad \epsilon=1/30.
```

At $`a_T<x`$ take lower gaps approaching $`a_T`$, using the ordinary coefficient $`1/2`$ of the global count. The lower integral of the speed law through $`a_T`$ conditional on $`U`$ is at least $`K_T\min(a_T,g)\ge a_T-w_T`$. Hence

```math
a_T\ge D_{0,T}-w_T/2,\qquad
t_T\le (P_0-P_{0,T})_+ +rw+(1/2-r)w_T.
```

The latter also holds for $`a_T\ge x`$. Taking expectations gives

```math
J_0\ge k w,\qquad k=\tfrac12-(\tfrac12-r)\epsilon. \tag{3}
```

There is an upper bound on this same shortfall. Let $`\lambda_p`$ be the maximum ordinary rate for $`p`$ in [the reflection table](../reflection/ordinary.txt). At the upper endpoint all active sums among the units are available. Thus the largest rate always applies. For every $`p\notin T`$ above seven this gives

```math
P_{0,T}+(p-1)\lambda_p(P_{0,T}-P_{0,T\cup\{p\}})\le c.
```

Equivalently,

```math
c-P_{0,T\cup\{p\}}
  \le \left(1+\frac1{(p-1)\lambda_p}\right)(c-P_{0,T}).
```

Iterate from the part of $`T`$ above a finite cutoff, then send the cutoff to infinity. All finite changes of a mask preserve almost-everywhere validity by positive probabilities of the individual bits. The price on the remaining tail tends to $`P_0`$ by total variation. Each factor is at least one and $`P_0\le c`$. The product is integrable by the computation below. Subtracting $`c-P_0`$ and taking positive parts therefore gives

```math
\begin{aligned}
  J_0&\le \sigma(c-P_0),\\
  \prod_{p\ge11}\left(1+\frac1{p(p-1)\lambda_p}\right)&\le1+\sigma,\qquad \sigma=18/125.
\end{aligned} \tag{4}
```

The product comes from taking expectations of the factors for primes in $`T`$. The checker multiplies through $`10^4`$ and uses $`\lambda_p>29/100`$ above this point. Summing $`1/(j(j-1))`$ over all remaining integers gives $`1/10^4`$. The remaining product is therefore at most $`1/(1-1/2900)`$. The same argument with $`\lambda_p`$ replaced by one verifies the estimate on $`\mathbb E R_T`$.

## 3. Endpoint laws at five and seven

We claim

```math
c\ge P_0+\frac{p-3}{3}(P_0-P_p),\qquad p=5,7. \tag{5}
```

Use all active denominator labels at $`p`$, with the other early prime on a unit denominator. All sums are available since we are beyond the upper cap. Use the speed law giving one third to multiples of $`p`$ and the remaining two thirds to units, uniform within each part. Since the price is linear in the law, its value on multiples alone at the empty tail mask is $`pP_0-(p-1)P_p`$. The new price there is therefore the right hand side of (5). As usual we can approach that law via ordinary denominator masks in the full-measure set with $`\sum_{p\in T}1/p`$ tending to zero.

Here is the small finite verification for this speed law. Use the upper signed table of [the application](../application.md) on $`\mathbb F_p`$, taking all allowed sums. Compatibility just excludes the pair $`(0,0)`$ by primitivity. Use the bin $`\lfloor28h/Q\rfloor`$ at real positions $`d<h<Q/2`$, $`Q=2+d`$, $`d>c`$ approaching $`c`$. Thus only bins 4 through 13 occur. Bins 12 and 13 are terminal since $`h\ge3Q/7>1`$. Discard the interval $`1<h<3Q/7`$, which has length tending to zero. The remaining nonterminal bins 4 to 11 use their original children. Bin 11 has the pure enlargement $`2A`$, since $`h>7/9`$ there. The discarded interval and any incoming charge to it cost only $`O(d-c)`$ by boundedness and measure preservation. All other endpoint trimming is exactly as in the upper proof.

The weights in integer units are $`(p-1)/2`$ on zero and one on each nonzero label. For hole sets $`A,B`$, let $`D`$ denote compatible differences and $`U'`$ the compatible doubles with the indicated pure enlargement. The checker supplies a table between zero and the total weight, at least the loss in each state, at most the weight of $`D`$ on terminal bins, and at most child potential less child loss for every child in each allowed bin. It uses minima over all subsets of the ordered complement corner of $`(U',D)`$, reversing the order on a right step. All conditions are verified again on the final table.

The [second endpoint checker](check_reverse.cpp) starts at zero, increases the potential to cover every incoming transfer and the row loss, and checks the terminal ceilings. It then visits each allowed edge separately, enumerating the subsets of each corner. In detail a parent in bin $`i`$ has children at the two bins $`2i,2i+1`$ when $`i<7`$, and $`26-2i,27-2i`$ in reversed order of the pair when $`i\ge7`$. The two runs inspect $`1{,}459{,}996`$ and $`91{,}760{,}764`$ possible edges.

For lifting this verification to the $`p`$-adics use a common independent uniform number $`0<R<1`$. In each first residue class select its bit if its conditional hole mass exceeds $`R`$, and in each second class select if its conditional hole mass exceeds $`1-R`$. The expected weights equal the true weights. For any selected compatible pair, the two conditional masses sum to more than one. Since every sum is allowed, the positive-fiber difference projection fills the corresponding residue class by inclusion-exclusion on each fiber. On a nonterminal row the double projection also contains the doubles of almost every first-input hole in the selected class, because the second mass is positive. For the pure enlargement this last assertion needs no second input.

For each edge use complementary rounding on the child position avoiding the doubles, and the opposite choice on its other position. Indeed the conditional mass of a child hole set avoiding the doubled holes in a selected class is at most one minus the conditional mass of the first parent holes in that class. Thus the rounded child avoids each required residue, including in the reversed order, and has its prescribed rounding law. The terminal difference ceiling is valid since the projected difference classes are full. Averaging the resulting inequalities yields the upper row transfers at this active speed law, independent of any higher digits of the profile. This proves (5).

## 4. Comparison

Suppose $`c\le(8/5)x`$. By (3)–(4),

```math
\frac wx\le t=\frac{\sigma(8/5-1-r)}{k-\sigma r},\qquad
P_0/x\ge P=1+r-rt>1.
```

Set $`z=\gamma-r/(1-r)`$. Since $`0<zk<r`$, (2)–(3) imply $`h_0/x\ge P+zk t`$. For $`p=5,7`$ put $`q_p=P-3(8/5-P)/(p-3)`$. Then $`P_p/x\ge q_p`$ by (5), and $`q_p<1`$. By monotonicity in (2) we have $`h_p/x\ge(q_p-r_p)/(1-r_p)`$.

But $`x\ge\bar H(c)\ge W(h_0+h_5/4+h_7/6)`$. The preceding estimates give

```math
\frac{\bar H(c)}{x}\ge
  W\left(P+zk t+\sum_{p=5,7}\frac{q_p-r_p}{(p-1)(1-r_p)}\right)
  =\frac{1635457844}{1620166625}>1.
```

This is impossible. Consequently $`\bar D<5/24`$ at every limiting profile, implying the stated bound by the subsequence argument of the global count.

Run the calculation from this directory with standard Python.

```sh
python3 -IB check_endpoint.py ../reflection/ordinary.txt
```
