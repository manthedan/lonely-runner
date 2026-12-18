# Disjoint tests at the holes

[Main results and proof index](README.md)

## 1. Setup

If [the theorem](README.md#1-theorem) fails, take a sequence violating it with $`\alpha\downarrow0`$ and $`C\to\infty`$. We have

```math
n\to\infty,\qquad r=o(n),\qquad
h=r-\ell(n)\to\infty,\qquad n^2p_n(V)=o(h^2). \tag{2}
```

We work only along this sequence. In template units divide every speed by $`g`$. Each insertion is a positive rational $`w=a/b`$ in lowest terms with $`b\mid g`$. Each integer insertion is at least $`n`$. Write $`q`$ for a missing integer in $`[1,n)`$ and $`d=n-q`$.

Following [the replacement argument, §§1–3](../bounded-height/replacement.md#1-setting-up-a-contradiction), pair $`q`$ with the insertion $`kq`$ of least integer multiplier $`k\ge2`$ satisfying $`kd<n/2`$, if there is one. The pairing is injective since $`kq\in(kn-n/2,kn)`$ identifies $`k`$. Put

```math
Y_q=\begin{cases}
  kd&\text{if paired},\\
  \max(n/2,2d)&\text{otherwise}.
\end{cases}
```

For noninteger insertions put

```math
H(q)=\sum_{\substack{w=a/b,\ b>1,\ q\mid a\\
(a/q)d<bY_q}}1/b.
```

If $`u`$ holes are unpaired there are at most $`u+1`$ insertions not used by the pairing, so

```math
\sum_q H(q)\le2(u+1). \tag{3}
```

Indeed each noninteger insertion is counted at most $`2b`$ times since $`0<(a/q)n-a<2bn`$.

Choose $`2d\le Y\le Y_q`$, put $`C_Y=2d/Y`$, and use the tests

```math
d\le F<n,\qquad F\le3Y/4,\qquad (F,q)=1,\qquad
C_Y/2<x<2C_Y/3.
```

Let $`M(q,Y)`$ count these integers $`F`$. Each determines $`0\le p<q`$ by $`pF\equiv-1\bmod q`$, allowing $`p=0`$ if $`q=1`$. Test all lifts

```math
U=p+jq,\quad 0\le j<g,\qquad
t=\frac1g\left(\frac Uq+\frac{x}{qn}\right). \tag{4}
```

All retained template speeds miss. For $`q\nmid m`$ write $`mp\equiv-a_0\bmod q`$, $`1\le a_0<q`$. Since $`m\equiv a_0F\bmod q`$ and $`a_0F\ge d`$, we have $`m\le a_0F`$. Thus $`xF<d`$ gives $`a_0-mx/n>q/n`$ and $`q-a_0+mx/n>q/n`$. For $`q\mid m`$ we have $`m\ge2q`$, $`Y=2d`$ and $`1/2<x<1`$, hence $`1/n<mx/(qn)<1-1/n`$.

Different $`(q,F)`$ give disjoint windows even when $`x`$ ranges through $`(0,1)`$. Indeed $`[d,n)`$ has length $`q`$, and distinct reduced fractions have spacing at least $`1/(qq')`$ against a denominator $`q'<n`$. All windows stay in the unit interval before lifting.

## 2. The local inequality

An obstruction by $`w=a/b`$ requires

```math
aU\equiv-e\bmod bq,\qquad |wx-ne/b|\le q
```

for some integer $`e`$. With $`e=0`$ we need $`q\mid a,\ b\mid U`$ and $`(a/q)x\le b`$. For integer insertions this is impossible by $`x>d/Y_q`$ and the choice of $`Y_q`$. For the other insertions every possible zero obstruction is counted by $`H(q)`$. For each $`F`$ a fraction at least $`e^{-2H(q)}`$ of the lifts avoid all these zero obstructions. In fact $`b\mid U`$ is impossible if $`(b,q)>1`$, and otherwise has probability $`1/b`$ over $`j`$. For primes dividing $`g`$ but not $`q`$ the truncated valuations of $`U`$ are independent, so the decreasing events $`b\nmid U`$ are positively associated and $`1-1/b\ge\exp(-2/b)`$. See [the elementary association argument](../bounded-height/replacement.md#3-zero-residues-and-the-uniformity-in-the-dilation).

For any one insertion the nonzero obstructions in $`0<x<C_Y`$ cost at most $`6qC_Y/n`$ in total $`x`$ length over all $`F`$ and lifts, divided by $`g`$. Indeed $`z=(a,bq)`$ divides $`e`$, giving at most $`2b(q+wC_Y)/(nz)`$ choices of $`e\ne0`$, at most $`zg/b`$ lifts and residues per choice and length at most $`\min(C_Y,2q/w)`$.

If only $`L`$ insertions can give nonzero obstructions, the contribution to $`n^2p_n(V)`$ from this hole is therefore at least

```math
C_Y\left(\frac{n}{6q}e^{-2H(q)} M(q,Y)-6L\right)_+. \tag{5}
```

We can add these lower bounds for disjoint windows, including at different $`Y`$ for the same $`q`$ if the $`F`$ ranges are disjoint.

The following restriction controls $`L`$. Suppose an insertion paired at $`d'`$ is $`w=k'(n-d')`$. For an obstruction

```math
w\equiv eF\bmod q,\qquad 1\le e\le k'
```

since $`w<k'n`$, $`0<x<1`$ and zero is excluded. If $`d'\ge d`$ this would require

```math
0<k'(d'-d)+eF\equiv0\bmod q.
```

For a paired test hole with $`Y=2d`$ the left side is at most $`k'd'+k'd/2<3n/4<q`$. Also whenever $`d,F=o(n)`$, the bound $`eF\le k'xF+F<k'd+F`$ gives a left side at most $`k'd'+F<q`$ eventually. Thus in either situation **only insertions paired at smaller $`d'`$**, together with the at most $`u+1`$ unused insertions, need be counted in $`L`$. This also holds for other tests with $`xF<d`$, $`x>d/Y_q`$ and $`0<x<1`$ in the second situation.

## 3. Few unpaired holes

Write $`f(q)=q/\varphi(q)`$ with $`f(1)=1`$. We use

```math
f(q)\ll \log(2n),\qquad
\sum_{q\in I\cap\mathbb Z} f(q)^2\ll |I|+\log^2(2n)
  \quad(I\subseteq[1,n]\text{ an interval}). \tag{6}
```

Indeed for $`f_Z(q)=\prod_{p\mid q,\ p\le Z}(1-1/p)^{-1}`$ the same estimates hold with $`\log(2Z)`$ by the Mertens product bound. For the second expand the square into divisor indicators with prime coefficients $`(1-1/p)^{-2}-1\ll1/p`$. The mean contribution has bounded Euler product and the rounding errors sum to at most $`\prod_{p\le Z}(1-1/p)^{-2}`$. Take $`Z=n`$.

For every unpaired hole,

```math
M(q,Y_q)\gg q/f(q). \tag{7}
```

If $`q\le n/3`$ the full interval $`[d,n)`$ is available. Otherwise $`[d,3Y_q/4)`$ lies below $`n`$ and has length at least $`n/8`$. We use inclusion-exclusion with error $`O(2^{\omega(q)})=O_\epsilon(n^\epsilon)`$ where $`\omega`$ counts distinct prime factors. The error bound follows by using $`2\le p^\epsilon`$ outside finitely many primes.

We claim $`u=o(h)`$. First count only unpaired holes with $`H(q)\le10`$. If $`r\ge n^{1/4}`$ then $`h\sim r`$. By (6), all but $`O(r^2/n)=o(r)`$ have $`n/f(q)`$ larger than any fixed large multiple of $`r`$. Thus (5) with $`L=r+1`$, (7) and $`C_{Y_q}\ge d/n`$ give a contribution $`\gg d/f(q)`$ from each of these. For any fixed $`\eta>0`$ there are at most $`\eta r`$ holes with $`d<\eta r`$. Among $`d\ge\eta r`$ those with $`d/f(q)<\delta r`$ number $`O(\delta^2 r/\eta)`$ by (6) on the dyadic bands $`D\le d<2D`$ starting at $`D=\eta r`$. All others number $`o_{\eta,\delta}(r)`$ by (2). Send $`\delta`$ and then $`\eta`$ to zero.

If $`r<n^{1/4}`$ then (5) and (7) similarly give $`\gg d/f(q)`$ for every such hole. This suffices when $`d\ge\sqrt n`$ since $`\sqrt n/\log(2n)\gg h`$. When $`d<\sqrt n`$, take also the disjoint tests at dyadic $`Y`$ from $`n^{2/3}`$ through $`n/2`$ using only $`Y/2<F<3Y/4`$. Use these instead of the original test for this hole. Each supplies $`\gg Y/f(q)`$ integers by inclusion-exclusion, so (5) gives $`\gg d/f(q)`$ for each of $`\gg\log n`$ choices. This is $`\gg d`$ in total. By distinctness of $`d`$ and (2) there are only $`o(h)`$ such holes.

In both ranges (3) leaves at most $`(u+1)/5`$ unpaired holes with $`H(q)>10`$, proving the claim. Hence

```math
u=o(h),\qquad \#\{q:H(q)>1\}=o(h). \tag{8}
```
