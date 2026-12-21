# A point of reference in the missed set

[Main results and proof index](README.md)

## 1. The clipping kernel

Use the [span hypotheses](spans.md#1-the-comparison), with retained numerators $`E_v`$ for $`v\in W`$. Write $`F`$ for the indicator of missing $`S`$ and $`P_N=\int F\to P`$. The set $`D`$ where $`F=1`$ and all retained intervals miss has measure $`o(1)`$. In particular the retained count at radius $`1/N`$ must be at least one almost everywhere on $`\{F=1\}`$ up to this error. By [the outside first moment](../grid-remainder/moment.md), using finite grid approximation as in [the span comparison](spans.md#2-charging-spans), the limiting retained mass $`m`$ is at least one when $`P>0`$.

For $`0<b\le m`$, fix common clipping lengths $`L=L_N>0`$ so that

```math
\ell_v=\frac{2}{Nv},\qquad a_v=\min(\ell_v,L),\qquad
z_v=\frac{\ell_v-a_v}{2},\qquad
b_N=\sum_v |E_v|a_v\to b,\qquad m_N=\sum_v|E_v|\ell_v\to m.
```

Define a nonnegative kernel on the real line by

```math
K(h)=\sum_{v\in W}|E_v|\,1_{\{|h|\le a_v/2\}}.
```

It has mass $`b_N`$ and is supported on $`[-L/2,L/2]`$. Work modulo one with real lifts, and integrate in time using normalized length.

**Proposition.** If $`P>0`$, then

```math
m-1\ \ge\ bP-b^2/2. \tag{1}
```

## 2. Testing at nearby times

The idea is to charge a point $`t`$ using a nearby time $`u`$ at which the grids miss. Sample $`k`$ independent real displacements $`h_1,\ldots,h_k`$ with density $`K/b_N`$, for a fixed positive integer $`k`$. Given $`t`$, consider just those displacements for which $`F(t+h_j)=1`$. If there are none, do not test $`t`$. Otherwise use the one of least absolute value, breaking ties by index. Denote the event of choosing $`j`$ by its indicator $`A_j(t)`$. Write

```math
H(t)=\sum_j A_j(t),\qquad
\mu_N=\int H,\qquad
u=t+h_j,\quad d=|h_j|\quad\text{on }\{A_j=1\}.
```

Every $`A_j`$ is a Boolean combination of $`k`$ translated tests of $`F`$. First fix the displacements arbitrarily in the support. The following estimates are uniform for such choices.

Expand the retained intervals at their original centers $`c=n/v`$ to lengths $`s\ell_v`$, $`1<s<T\le2`$. We integrate in $`s`$ with weight $`ds/s^3`$ and use

```math
I_T=(1-T^{-2})/2,\qquad J_T=1-1/T.
```

For a tested $`t`$ split the labels into slow ones $`a_v\ge2d`$ and fast ones $`a_v<2d`$. In particular every fast label has $`a_v=\ell_v`$ and $`z_v=0`$, since $`2d\le L`$. The split is fixed on each event $`A_j=1`$. The election of centers never changes.

We can discard $`u\in D`$ at cost at most $`k|D|`$ in time. If any fast interval covers $`u`$ at its original length, charge to that hit. We can also charge to any slow center $`c=n/v`$ with $`|t-c|\le s z_v`$. The combined integrated cost of these two rules is at most

```math
J_T(m_N-b_N)\mu_N+
  I_T\sum_j\int A_j(t)\sum_{a_v<2|h_j|}|E_v|a_v\,dt+o(1). \tag{2}
```

Indeed use [the shifted first moment](../grid-remainder/shifts.md) on the near-center count at $`t`$ and the fast count at $`u`$, translating the tests accordingly. The result extends to the actual $`F`$ by finite approximation and the second moment bound. The interval tests can vary with $`s`$, and every row with $`z_v>0`$ is slow. The first term integrates $`s`$ and the second integrates one.

## 3. The two ways to charge a remaining point

For any remaining $`t`$ some slow retained interval covers $`u`$ at its original length. In the slow list alone remove contained expanded intervals, and use the ordered spans of [the span comparison](spans.md#2-charging-spans). This construction may depend on $`j`$. There are finitely many lists for fixed $`N`$, and we ignore the finitely many exceptional expansion factors. Let $`t`$ lie between two consecutive surviving centers $`c=n/v`$ and $`c'=n'/w`$ on the lift. It is outside their respective near-center portions of radii $`s z_v,s z_w`$. Write the facing ends as

```math
x=c+s\ell_v/2,\qquad y=c'-s\ell_w/2.
```

**Overlapping pair.** If $`x\ge y`$, charge $`t`$ to the pair $`(c,c')`$. In general the allowed charge to two centers in increasing order with labels $`v,w`$ requires that their expanded intervals overlap without containment and that

```math
c+s z_v\le t\le c'-s z_w.
```

Thus for each pair the set of allowed points has length at most $`(c'-c-s(z_v+z_w))_+`$. We will also use this rule for pairs with a fast member.

**Gap.** If $`x<y`$ no slow expanded interval meets $`(x,y)`$. Hence $`u\le x`$ or $`u\ge y`$. Take the first case. Since $`t`$ is outside the near-center portion at $`c`$,

```math
-s a_v/2\le t-x\le -h_j\le d\le a_v/2. \tag{3}
```

If $`|t-x|\le d`$ or $`F(x)=0`$, charge to this end subject to (3). The analogous rule for $`u\ge y`$ uses

```math
-a_w/2\le-d\le -h_j\le t-y\le s a_w/2 \tag{4}
```

and requires $`|t-y|\le d`$ or $`F(y)=0`$.

If instead $`|t-x|>d`$ and $`F(x)=1`$ in (3), then $`t<x-d`$. Except when $`x\in D`$, an **original fast interval** covers $`x`$. Indeed $`x`$ is exposed in the expanded slow union and $`s>1`$, so no original slow interval can contain $`x`$. Write $`c''`$ for this fast center and $`v'`$ for its label. We have

```math
c''\ge x-\ell_{v'}/2>x-d>t,\qquad z_{v'}=0.
```

The fast expanded interval contains $`x`$ in its interior and is shorter than the slow one. Thus the two expanded intervals overlap without containment and the pair $`(c,c'')`$ may be charged. In (4) the same reasoning gives a fast center less than $`y+d<t`$ and a charge to its pair with $`c'`$.

The exceptional cases $`x\in D`$ or $`y\in D`$ cost $`o(1)`$ after integration. Indeed (3) and (4) give width at most $`s a_v`$ at an end of label $`v`$. Sum over all retained ends with that end in $`D`$ and change variables from $`s`$ to the end, exactly as in [the exposed end estimate](spans.md#3-the-exposed-ends). The resulting weight $`Nv a_v/s^2`$ is at most two. Apply the uniform second moment bound.

All pair charges, across all $`j`$ and both rules, have combined integrated cost at most

```math
\tfrac12 b_N^2\log T+o(1). \tag{5}
```

To see this, assign each $`t`$ only once at any given $`s`$. Every allowed pair charge lies inside the same fixed remaining interval for that pair at that $`s`$, independent of which list led to it. Thus we can sum over the full list of retained pairs once, applying [the overlapping span calculation](spans.md#4-the-overlapping-spans). Neither adjacency nor survival in the full list is needed for its upper bound.

## 4. The ends and the cancellation

For (3) sum over every slow right end $`x=n/v+s/(Nv)`$, and likewise for (4) over every slow left end, using all retained centers. Write $`e`$ for the end in the relevant orientation and $`r=t-e`$. With $`d_j=|h_j|`$ and $`a_v\ge2d_j`$, the charge at this end for index $`j`$ is bounded by

```math
\int_{R^\pm_v(s)} A_j(e+r)
\big(1-F(e)1_{\{|r|>d_j\}}\big)\,dr, \tag{6}
```

where $`R^+_v(s)=[-s a_v/2,-h_j]`$ for a right end and $`R^-_v(s)=[-h_j,s a_v/2]`$ for a left end.

Apply [averaging at moving ends](averages.md) to each term, splitting intervals at $`\pm d_j`$ as needed. This replaces $`e`$ in the tests by a uniform circle variable after summing and integrating, with error $`o(1)`$. For each label the two orientations now combine to one interval $`[-s a_v/2,s a_v/2]`$. In the subtracted term change the time variable to $`t=e+r`$ and use only $`d_j<|r|\le a_v/2`$. Fast rows have no contribution on this range. Thus the integrated cost in (6), summed over all ends and choices, is at most

```math
\sum_j\int A_j(t)\left(
  J_T \sum_{a_v\ge 2d_j}|E_v|a_v
  - I_T\int_{|r|>d_j}K(r)F(t+r)\,dr
\right)\,dt+o(1), \tag{7}
```

using symmetry to replace $`t-r`$ by $`t+r`$.

Combining (2), (5) and (7), using $`I_T\le J_T`$ in the fast-row cost, gives

```math
I_T\mu_N \le J_T m_N\mu_N+\tfrac12 b_N^2\log T
  -I_T\sum_j\int A_j(t)\int_{|r|>d_j}K(r)F(t+r)\,dr\,dt+o(1).
```

All errors are uniform at fixed $`k,T`$. Now average over the sampled displacements. For each $`t`$ the expected subtracted quantity inside the time integral, prior to multiplication by $`I_T`$, is at least

```math
\int K(r)F(t+r)\,dr-\frac{b_N}{k+1}.
```

Indeed draw one more displacement $`r`$ with density $`K/b_N`$. A success of that displacement, $`F(t+r)=1`$, is counted unless it is the closest successful displacement among all $`k+1`$ samples, an event of probability at most $`1/(k+1)`$ by exchangeability. Ties have probability zero. Integrating in $`t`$ gives the lower bound $`b_N P_N-b_N/(k+1)`$.

Since $`0\le\mu_N\le1`$, $`m\ge1`$ and $`J_T\ge I_T`$, passing to the limit yields

```math
I_T\big(bP-b/(k+1)\big)
  \le J_T m-I_T+\tfrac12 b^2\log T.
```

Divide by $`I_T`$ and send $`T\downarrow1`$, then $`k\to\infty`$. This proves (1).

**Consequence.** Take $`b=P`$. Then $`m\ge1+P^2/2`$. With $`\sigma`$ as in [the extraction](decomposition.md#2-the-mass-of-the-grid-union) and $`q=1-P`$, we have $`\sigma\ge q/2`$ and therefore

```math
\sigma+m/2\ \ge\ \frac34+\frac{q^2}{4}.
```
