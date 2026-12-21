# A three-quarter bound from the density of individual labels

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Let $`A_N`$ be a set of at most $`N`$ distinct positive integers. Multiplying every element by the same positive integer leaves the hit probability unchanged. Suppose that the sets are tight on the scale $`N`$ and almost cover the circle, in the sense that

```math
\lim_{C\to\infty}\limsup_N\frac{|A_N\setminus[1,CN]|}{N}=0,\qquad
\Pr_{\theta\in\mathbb R/\mathbb Z}
\big(\exists j\in A_N:\|j\theta\|\le1/N\big)\to1.
```

Here time is uniform and the norm denotes distance to the nearest integer.

**Theorem.** Suppose also that on every fixed interval of scaled positions the selections are evenly distributed among every fixed number of residue classes. That is, for $`0<a<b<\infty`$, $`d\ge1`$ and $`r\bmod d`$ fixed,

```math
\#\{j\in A_N:a<j/N<b,\ j\equiv r\bmod d\}
  =\frac1d\#\{j\in A_N:a<j/N<b\}+o(N). \tag{1}
```

Then

```math
\liminf_N\frac{|A_N|}{N}\ \ge\
  \frac{245513063}{324324000}>.7569. \tag{2}
```

Condition (1) concerns individual labels only. It allows arbitrary dependence between selections of multiples and imposes no regularity with respect to nilmanifold tests. In particular the proof does not require a model of the joint pattern on a line. For stronger conclusions under additional assumptions on whole patterns, see [Diagonal frames](../diagonal-frames/README.md). The result here leaves open the case of arbitrary residue biases.

## 1. Scale inequalities

Pass to a subsequence giving the lower limit $`\rho`$ in (2). Extract further so the measures $`N^{-1}\sum_{j\in A_N}\delta_{j/N}`$ converge on compact subintervals of the positive axis. Comparison with full Riemann sums gives a density $`0\le f\le1`$. By tightness and the trivial bound on small positions, $`\int_0^\infty f=\rho`$. Condition (1) says that the horizontal profile on the positive axis times $`\widehat{\mathbb Z}`$ is just $`f(x)`$ with Haar probability in the second coordinate.

Put $`S(s)=\sum_{m\ge1} f(ms)`$. This is finite for almost every $`s>0`$. Indeed integrating on $`[a,b]\subset(0,\infty)`$ gives the integral of $`f(x)`$ times the sum of $`1/m`$ for $`x/b\le m\le x/a`$, uniformly bounded in $`x`$.

We prove the following inequalities for almost every $`s`$ in the indicated ranges:

```math
\begin{array}{lll}
  S(s)\ge1 & & 0<s<1\ \text{or}\ \max(1,2\rho)<s<2,\\
  S(s)\ge2 & & 0<s<1/2,\\
  S(s)-f(js)\ge2 &\text{for every integer } j\ge1 &0<s<1/3.
\end{array} \tag{3}
```

For the first inequality, [the horizontal limit of the transversal test](../diagonal-frames/transversal.md#5-vanishing-vertical-coordinate) forces a hit on some positive multiple almost surely in the horizontal pattern law whenever $`2\lfloor s\rfloor\rho<s`$ for nonintegral $`s`$. Indeed each conditional population $`\rho_{q,\alpha}`$ in that test equals $`\rho`$ by (1). Each bit $`m`$ then has mean $`f(ms)`$ by (1), so the union bound gives the result.

The [diagonal argument](arcs.md) proves the two other inequalities. The possibility of deleting any one summand below $`1/3`$ is useful because a label at position $`x=js`$ otherwise receives credit at many scales. In the calculation below deleting just the sixth and seventh summands in some of the tests helps control the charge on labels near $`2N`$.

## 2. Eight tests

For $`a<b`$ in the table let $`I_{a,b}=(6/b,6/a)`$. Integrate the corresponding test from (3) in $`s`$ on $`I_{a,b}`$ with weight $`w`$. The column $`j`$ indicates the summand to be deleted, with zero meaning keep all. The right side is $`h`$.

| $`a`$ | $`b`$ | $`j`$ | $`w`$ | $`h`$ |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 4 | 0 | $`7/16`$ | 1 |
| 6 | 7 | 0 | $`1/16`$ | 1 |
| 8 | 9 | 0 | $`7/16`$ | 1 |
| 9 | 10 | 0 | $`1/8`$ | 1 |
| 12 | 18 | 0 | $`1`$ | 2 |
| 18 | 21 | 6 | $`1`$ | 2 |
| 21 | 24 | 6 | $`1/3`$ | 2 |
| 21 | 24 | 7 | $`2/3`$ | 2 |

On the first interval only $`s>2\rho`$ is guaranteed, so we deduct at most $`(7/8)(\rho-3/4)_+`$ from the total right side, retaining the whole nonnegative left side. By $`x=ms`$ the latter is $`\int f(x)W(x)\,dx`$ with

```math
W(x)=\sum_{\mathrm{rows}} w
\sum_{\substack{ax/6<m<bx/6\\m\ne j}}\frac1m.
```

As $`0\le f\le1`$,

```math
\rho+\frac78(\rho-3/4)_+
  \ \ge\ \sum_{\mathrm{rows}} wh\left(\frac6a-\frac6b\right)
  -\int_0^\infty(W(x)-1)_+\,dx
\ =\ \frac{131999663}{172972800}. \tag{4}
```

The right side exceeds $`3/4`$, so solving the linear inequality in this branch yields (2).

Here are details to check the equality. For $`x\ge128`$, comparison of the harmonic sum after its first term with the integral gives

```math
W(x)\le\sum_{\mathrm{rows}}w\left(\frac{6}{128a}+\log(b/a)\right)
  \le\sum_{\mathrm{rows}}w\left(\frac{6}{128a}+\frac{b^2-a^2}{2ab}\right)<1.
```

The logarithm bound is the trapezoid upper bound for the integral of $`1/t`$. Up to $`128`$ start the load at zero. For each row and each $`m\le128b/6`$ other than $`j`$, add $`w/m`$ at $`6m/b`$ and subtract it at $`6m/a`$. Between consecutive breakpoints use the resulting constant in the integral in (4). Changes at the endpoints do not affect the result.

The [rational computation](check_weights.py) performs the calculation with the Python standard library.

```sh
python3 -IB check_weights.py
```
