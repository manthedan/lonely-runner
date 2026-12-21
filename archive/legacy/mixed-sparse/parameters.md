# A fixed graph for the sparse argument

[Main results and proof index](README.md)

We use the short paths and mixed determinants from [recovery and comparison](../mixed-orders/mixed-record.md) throughout. Suppose that

```math
D\ge N^{\mu-o(1)},\qquad \mu=2.702
```

on the positive scores, and the central conclusion fails. This proof only needs a limiting lower bound on the exponent, so all the weak exponent inequalities in that argument hold with $`d=\mu`$. As there, suppose that a large light family exists and fix the resulting weighted path matrix. The rest of the central proof will follow unchanged once we derive a contradiction.

## 1. Size losses

Use the notation $`r,s,t,p,q,A,m`$ of [the parameters](../mixed-orders/mixed-record.md#1-parameters). We have $`r\ge s`$. Write

```math
C=f_6+f_7+f_8=8.510477,\qquad F=f_6+f_7,\qquad
E=5+C-5\mu=.000477.
```

Run [the schedules](../mixed-orders/mixed-record.md#3-the-schedules) to base $`N^s`$. As there only the first row is possible, giving $`t/s\le E/(C-7)<.000316`$. In fact

```math
2\min\left(.01,(\mu-2)(1-s)/s\right)\le E.
```

Indeed the last prime need reach only the threshold $`4A-m-r+2t`$ to base $`N`$, and by the path bounds this is at most $`(3-\mu)-(1-s)-2t`$. Thus we may subtract the displayed minimum from the last cumulative exponent before margins. The last increment stays positive since it was at least $`3-f_6>.026`$. This proves the inequality by the two-residue cost. Hence $`1-s<.00034`$.

Now measure exponents to base $`X=N^r`$. Put

```math
\begin{aligned}
  \omega&=1-s/r,\qquad \tau=t/r,\quad \alpha=1-\tau,\qquad m_0=m/r,\\
  p_0&=p/r,\quad q_0=q/r,\quad A_0=(p_0+q_0)/2,\quad h_0=\alpha-A_0.
\end{aligned}
```

Then $`p_0,q_0\le\alpha`$, $`h_0\ge\omega/2`$ and

```math
m_0\ge\mu-2h_0.
```

For one step this follows from $`m\ge\mu-2+2t+2A`$ and $`r\le1`$. For two steps use $`2g\ge r+t`$ and $`A=R\le r-t`$ for the variables of the path alternatives, giving the same lower bound for $`m`$.

In particular at any preceding auxiliary exponent $`U`$, for $`f\ge2.2`$,

```math
\begin{aligned}
  m_0+U-.1|p_0-q_0|-f A_0
  &\ge \mu+U-f\alpha+(f-2.2)h_0,\\
  4A_0-m_0-1+2\tau
  &\le 3-\mu-2\tau-2h_0.
\end{aligned} \tag{1}
```

With $`h'=\min(h_0,.002)`$ run the first row again, to base $`X`$. Use eleven labels and the cumulative exponents

```math
\begin{gathered}
f_k\alpha-\mu-(f_k-2.2)h'\quad (k=8,7,6\text{ in order}),\\
3-\mu-2\tau-2h'.
\end{gathered}
```

Add the usual successive positive margins. The exponents are positive and strictly increasing by $`\tau<.000316`$. Both local thresholds and the final comparison are valid by (1), with the nine-position test at the start as before. The smaller side of the matrix now has exponent $`1-\omega`$. Hence

```math
1-\omega\le11\tau+2(3-\mu-2\tau)+C\alpha-3\mu-(C-2.6)h',
  \quad\text{or}\quad
(C-7)\tau+(C-2.6)h'-\omega\le E.
```

Since $`\omega\le1-s<.00034`$ this first implies $`h'=h_0<.00014`$, then

```math
(C-7)\tau+1.95\omega\le E. \tag{2}
```

Set $`T=\tau+\omega+.000001`$. The estimates of [the ordered sparse comparison](../ordered-slots/sparse.md#1-the-initial-schedule-and-the-fixed-graph) still apply with

```math
\begin{gathered}
0\le\tau<T<.000317,\qquad .9995<A_0\le\alpha,\qquad m_0>2.7017,\\
4\mu>5+F+56.36T-(F+8.26)\tau,\\
5\mu>5+2.708+F+35.52T-(F+8.26)\tau.
\end{gathered} \tag{3}
```

For each of the last two inequalities check the two nonzero vertices of the triangle (2), as well as the origin. The arithmetic here is [checked exactly](check_sparse.py).

## 2. A graph in both orientations

In the original matrix apply [the denominator load bound](../central-unbounded/matrix.md#2-controlling-denominator-loads) in both orientations, transposing and inverting slopes for the second application. The opposite divisor estimates hold at either endpoint by [the local bounds](../central-unbounded/shorter.md#3-local-and-individual-entry-bounds). Each deletion costs at most $`NZ^{-6}`$, harmless against the total $`NZ^{-5}`$. In either orientation the load exponent $`l`$ of that proof satisfies

```math
l/r\ge 1-\omega-2\tau-(3\alpha-m_0)_+>.69.
```

The error in the load estimate may be taken small enough to preserve $`.69`$.

Multiply all retained weights by a common factor $`N^{-1+r+s-t+o(1)}`$ so the maximum is at most one. Their total has exponent $`2-\omega-\tau`$ to base $`X`$, on at most $`X^{2-\omega+o(1)}`$ entries. Discard the weights below $`X^{-\tau-10^{-7}}`$, keeping at least $`X^{2-T}`$ entries for all sufficiently large $`N`$. From now on use these as **unweighted** edges. In either orientation the sides have size at most $`X^{1+o(1)}`$. In every column the following bounds hold with the slope in lowest terms $`a/b`$.

```math
\begin{array}{ll}
  \#\{i:d\mid a\}\le X^{1+T+o(1)}/d
  & (d\ge1),\\
  \#\{i:b=b_*\}\le X^{.311}
  &(b_*\ge1).
\end{array} \tag{4}
```

Indeed the scaled total column bound is $`X^{1-\tau+o(1)}`$ or less before division by $`d`$ or the saving from the load estimate. To convert either bound to a count multiply by at most $`X^{\tau+10^{-7}}`$. We retain the [block and key conditions](../central-unbounded/matrix.md#1-statement) with combined modulus $`ML\ge X^{m_0-o(1)}`$. Padding with isolated rows or columns and subpower factors in the side sizes make no change to any exponent below.
