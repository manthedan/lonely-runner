# The lowest sixteenth of the grid

[Main results and proof index](README.md)

Use the [limiting hypotheses](README.md#2-limiting-form) for $`A\subseteq[1,4N]`$ with ordinary density $`F`$ and a primorial $`Q`$. Extend $`F`$ by zero off $`[0,4]`$. Write

```math
h=1/16,\qquad
M=\int_0^h(1-F(x))\,dx,\qquad T=\int_1^4 F(y)\,dy.
```

We will show $`M\le 11hT/5`$.

## 1. The transverse estimate

For almost every $`0<x<h`$ and for $`k=1,2,4`$ we have

```math
\sum_{m=1}^k F(mx)<1
  \quad\Longrightarrow\quad
\sum_{d\ge1}\int_{|zy-d|\le x} F(y)\,dy\ \ge x
  \qquad (1/(k+1)<z<1/k). \tag{1}
```

We give a direct count to allow the one-sided assumptions on rough indices.

Use a common Lebesgue point for the functions on the left and suppose that the right side fails at $`z`$. By continuity there is a small fixed interval $`I`$ about $`x`$, with closure inside $`(0,h)`$, and an open interval $`J`$ about $`z`$ in the stated range such that for $`s\in I`$, $`z'\in J`$ the sum on the right, using $`s,z'`$ in place of $`x,z`$, is at most $`s-3\eta`$ for some $`\eta>0`$. Only $`1\le d\le4`$ can occur. The count of labels $`w\in A`$ in these windows, with multiplicity and with $`y=w/N`$, is at most $`N(s-2\eta)`$ for all large $`N`$. Indeed convergence to an absolutely continuous measure on a compact interval gives uniform convergence of the counts divided by $`N`$ on intervals, by subdivision.

Shrink $`I`$ further so that $`\int_I\sum_{m=1}^k F(ms)\,ds<|I|`$. Write $`H_Q=\varphi(Q)/Q`$. Among the $`j/N\in I`$ with $`(j,Q)=1`$ the union bound and the limiting upper bounds give

```math
\limsup_N\frac1{N H_Q}
\#\{j:\ j/N\in I,\ (j,Q)=1,\ mj\in A\text{ for some }m\le k\}
  \le\sum_{m=1}^k\frac1m\int_{mI}F<|I|.
```

The full normalized count tends to $`|I|`$ by counting residue classes. Thus $`\gg N H_Q`$ such $`j`$ have no selected multiple through $`k`$.

For all but $`o(N H_Q)`$ of the rough indices $`j\le N`$ we have $`\varphi(j)/j=1-o(1)`$ in the sense of convergence in probability. Indeed $`1-\varphi(j)/j\le\sum_{p\mid j}1/p`$, and averaging the sum at $`p>P`$ over the unit classes modulo $`Q`$ costs at most

```math
\sum_{P<p\le N}\frac1{p^2}
  +\frac QN\sum_{p\le N}\frac1p=o(1)
```

after normalizing by $`NH_Q`$. We may keep $`\gg N H_Q`$ of our indices with $`\varphi(j)>j-\eta N`$.

For each such $`j`$ and each unit numerator $`n`$ modulo $`j`$ consider

```math
\theta=\frac{n+z'/N}{j},\qquad z'\in J.
```

A hit by $`w\in A`$ requires $`|z'w/N-d|\le s=j/N`$ for $`d`$ an integer congruent to $`-wn`$ modulo $`j`$. The case $`d=0`$ would give $`j\mid w`$ and $`w/j\le k`$, impossible. Negative $`d`$ cannot occur. For $`1\le d\le4`$ we have $`(d,j)=1`$ since $`(j,Q)=1`$. Thus for each $`w,d`$ there is at most one $`n`$. For each $`z'`$ at least $`\eta N`$ unit numerators are missed, by the bound $`N(s-2\eta)`$.

The intervals from the different reduced fractions are disjoint on the circle since $`j,j'<N/16`$ and distinct fractions have distance at least $`1/(jj')`$. Integrating with $`d\theta=dz'/(Nj)`$ now gives $`p_N(A)\gg H_Q`$, contrary to $`Q^2p_N(A)\to0`$. This proves (1).

## 2. A uniform cost above the template

Take $`x\in(0,h)`$ with $`F(x)<1`$ where (1) holds. Put $`L(x)=\log((1+x)/(1-x))`$. We shall use either just $`1/2<z<1-x`$, with weight $`1/z`$, or additionally

```math
(1+x)/3<z<1/2
```

with weight $`1/(2z)`$. The latter interval is used only when $`F(x)+F(2x)<1`$.

In either case, for every $`0<y\le4`$ the sum over $`d\ge1`$ of the integrals of these weights on $`|zy-d|\le x`$ is at most

```math
L(x)1_{\{y>1\}}. \tag{2}
```

For $`y\le3`$ this is exactly the upper bound from [the logarithmic weight at height three](../scalar-three/small.md#2-a-logarithmic-weight), with a possibly shorter range of $`z`$. For $`3<y\le4`$, $`d=1`$ is excluded by the lower limit and $`d\ge4`$ by the upper limit. The two remaining costs are at most $`L(x/2)+L(x/3)\le5L(x)/6`$ by convexity and $`L(0)=0`$.

## 3. The two ranges of integration

We may take $`M>0`$. Suppose first that $`F(x)+F(2x)\ge1`$ almost everywhere on $`(0,h/2)`$. Integration gives $`(3/2)\int_0^h F\ge h/2`$ and $`M\le2h/3`$. Take $`0<x<h`$ with $`F(x)<1`$ where (1) holds and integrate (1) on the first range only. By (2),

```math
T\ge\frac{x}{L(x)}\log(2(1-x))>\frac{10}{33}.
```

Thus $`M\le 11hT/5`$.

Otherwise choose $`0<x<h/2`$ with $`F(x)+F(2x)<1`$ where (1) holds. Integrate over both ranges to get

```math
T\ge\frac{x}{L(x)}
\log\left(\frac{\sqrt6(1-x)}{\sqrt{1+x}}\right)>\frac25.
```

For almost every $`0<s<h/4`$, (1) forces $`\sum_{m=1}^4 F(ms)\ge1`$ by choosing $`1/5<z<(1-s)/4`$. On integration this yields

```math
\frac{25}{12}\int_0^h F\ge h/4,
  \qquad M\le\frac{22}{25}h\le \frac{11h}{5}T.
```

For the constants use $`x/L(x)\ge(1-x^2)/2`$. For $`u>1`$ and $`t=(u-1)/(u+1)`$ we have $`\log u\ge 2(t+t^3/3)`$ by integrating $`2/(1-t^2)`$. In the first case $`u\ge2(1-h)`$ and the linear term suffices. In the second $`u\ge7/3`$. The [checker](check_prices.py) verifies the rational comparisons.
