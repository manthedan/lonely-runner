# Two ratios of limiting exponents

[Main results and proof index](README.md)

We record the precise part of the earlier determinant bounds needed in [the prime estimates](spectrum.md#3-prime-factors-and-limiting-heights). Write

```math
\begin{array}{lll}
  c_6=611844975235/205569990094,&
  c_7=56309911777265/19901404710906,&
    c_8=296633/108417,\\
  f_6=2.973012,& f_7=2.820075,& f_8=2.71739.
\end{array}
```

Use the [weighted hypotheses](../three-omissions/README.md#1-weighted-triples) and total weight $`N^{2-o(1)}`$ with uniform limiting exponents $`\mu=\lim\log_N D`$ and $`\alpha=\lim\log_N M`$. We claim

```math
\begin{aligned}
  \mu\ge b_1=2.6987   &\ \Longrightarrow\ \mu/\alpha\le c_8,\\
  \mu\ge b_2=2.69898  &\ \Longrightarrow\ \mu/\alpha\le f_8.
\end{aligned} \tag{13}
```

In both cases the [comparison and preparations](../three-omissions/recovery.md#1-the-comparison-and-preparations) apply since $`\mu>5/2`$. Set

```math
t=1-\alpha,\qquad L=1+2\alpha-\mu.
```

Thus $`0\le t`$ and $`L\ge0`$.

## 1. The first ratio

Suppose $`\mu/\alpha>c_8`$. Apply the last three rows in [Larger ratios](../three-omissions/recovery.md#5-larger-ratios-of-exponents), keeping their comparisons before the numerical substitution of a lower bound on $`\mu`$.

More explicitly, the first two of these rows start at the second or third step of the [old four-stage proof](../fourth-stage/recovery.md#3-the-four-stages), with initial modulus one. At each step the local determinant exponent is strictly above its threshold by the lower endpoint of the ratio range or by the preceding cumulative exponent with a small margin. Where needed it is strictly below $`3\alpha`$ since $`c_6<3`$. The last row uses only $`c_6>374/127`$ for the six-label test. Thus these ranges impose no extra requirement on the floor $`b_1`$. The applicable expression in the middle column must be at least one.

```math
\begin{array}{c|c|c}
  \mu/\alpha &\text{comparison}&\text{upper bound}\\ \hline
  (c_8,c_7]&9t+2L+(c_6+c_7)\alpha-2\mu&
    6+c_6+c_7-4\mu+(5-c_6-c_7)(1-\mu/c_8)\\
  (c_7,c_6]&8t+2L+c_6\alpha-\mu&
    6+c_6-3\mu+(4-c_6)(1-\mu/c_6)\\
  (c_6,\infty)&6t+3L&9-3\mu
\end{array}
```

In the first row we used $`5-c_6-c_7<0`$ and $`t>1-\mu/c_8`$, as in the [short schedules on eleven or fewer labels](../simultaneous-roots/lift.md#3-one-fewer-label-at-every-step). In the second row the coefficient of $`t`$ is positive and $`t\le1-\mu/c_6`$. All three upper bounds decrease in $`\mu`$ and are below one at $`b_1`$.

## 2. The second ratio

For $`f_8<\mu/\alpha\le c_8`$, the [shortened schedule](../simultaneous-roots/lift.md#3-one-fewer-label-at-every-step) starts with ten labels. Use the [unequal-width local assertion](../ordered-slots/widths.md#2-the-local-assertion) with packing exponent $`\alpha`$, as in [the first comparison](../ordered-slots/sparse.md#1-the-initial-schedule-and-the-fixed-graph). The combined exponents in units of $`\alpha`$ start in $`(f_8,c_8]`$, followed by values just above $`f_7,f_6`$, all below three. Indeed use cumulative prime exponents $`f_7\alpha-\mu,f_6\alpha-\mu,L`$ with small increasing margins and residue costs $`4,3,2`$. The inequalities $`c_8<f_7<f_6<3`$ and $`\mu+L=1+2\alpha\ge3\alpha`$ ensure room for the steps. There is no preliminary nine-position test at this ratio. The same comparison therefore gives

```math
1\le10t+2L+(f_6+f_7)\alpha-2\mu
  \le6+f_6+f_7-4\mu+(6-f_6-f_7)(1-\mu/c_8).
```

Here $`6-f_6-f_7>0`$. This upper bound decreases in $`\mu`$ and is below one at $`b_2`$. Thus this use of the earlier proof does not require the lower bound $`2.70`$ in its final statement. This proves (13).

The [rational check](check_spectrum.py) verifies all four endpoint comparisons. It also checks

```math
\log(c_8/b_1)<0.0138,\qquad \log(f_8/b_2)<0.00685 \tag{14}
```

using $`\log(1+x)\le x-x^2/2+x^3/3`$ for $`x>0`$.
