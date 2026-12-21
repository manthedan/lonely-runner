# An example with many digit positions

[Main results](README.md) · [Fourier estimates](frequencies.md)

## 1. Statement

Fix $`0<a<\alpha`$, where $`\alpha`$ is as in the main results, and take

```math
H=M=h=N^a,\qquad Y=Nh,\qquad X=YM,\quad K=hM^2.
```

Choose $`C>\max(3,1/a)`$ and $`\gamma,\eta`$ as in those results. Take coefficients one. Use a fixed smooth $`\psi`$ supported in $`(1,3/2)`$ and equal to one on $`[11/10,14/10]`$. Write $`F,G,Z,R`$ as for one sum there. A progression of rank $`r`$ and volume $`\prod_j l_j`$ here means any

```math
P=\left\{ x_0+\sum_{j=1}^r n_j x_j:
n_j=0,\ldots,l_j-1\right\}
```

with positive integer lengths $`l_j`$. Even real coefficients and repeated representations are allowed.

**Example 4.** For a sequence of $`N`$ tending to infinity, there exist $`V\subset[Y/2,Y]`$ of exactly $`N`$ integer labels and integers $`k\to\infty`$ with the following properties.

* The diameter of $`V`$ is asymptotic to $`Y/3`$. Its additive energy is $`o(N^3)`$ and also $`N^{3-o(1)}`$.
* Put $`\kappa=a/30`$. For any collection of at most $`N^\kappa`$ progressions, each of rank at most $`k/2`$ and volume at most $`N^{1+\kappa}`$,

```math
\#\left(V\cap\bigcup_{P}\ \bigcup_{1\le d\le N^\kappa} d^{-1}P\right)
  <N^{1-\kappa}. \tag{11}
```

* For some fixed $`\xi>0`$ there is a set $`S`$ of measure $`\gtrsim M/N`$ with

```math
1/2\le |R(t)|\le 2
```

and a unique positive $`m`$ with $`m/M\in\operatorname{supp}\psi`$ and $`|F(mt)|>H^{-\xi}`$ for each $`t\in S`$. This multiplier satisfies $`|F(mt)|\ge 9/10`$.
* The set $`S`$ admits $`\asymp_*K`$ rows with spacing $`\gtrsim1/X`$ satisfying the [assignment bound](../active-lifts/README.md#1-results) there with a fixed exponent. Their images $`mt\bmod1`$ occupy $`\asymp_* h`$ bins of an equal partition of width comparable to $`1/Y`$.

In particular, a power saving in the absolute cubic at this scale cannot follow from $`E(V)=o(N^3)`$ alone. Also, at bounded levels with a single large individual term, even the assignment bound does not force a subpower union of near-linear volume progressions of bounded rank carrying $`N^{1-o(1)}`$ labels.

## 2. Construction

Take $`k\to\infty`$, $`I=\lceil e^k\rceil`$, $`N=I^k`$. Define

```math
b=\left\lfloor(Y/(3I))^{1/(k-1)}\right\rfloor,
  \qquad V=\left\{\left\lceil Y/2\right\rceil+
  \sum_{i=0}^{k-1}x_i b^i:
x_i=0,\ldots,I-1\right\}.
```

Then $`b/I^{1+a}\to e^a`$, so $`b^{k-1}\sim Y/(3I)`$ by $`k/b\to0`$. This gives diameter $`(I-1)(b^k-1)/(b-1)\sim Y/3`$, placing all $`N`$ distinct elements in the claimed band eventually. Adding two digit vectors creates no carries. Thus

```math
E(V)=\left((2 I^3+I)/3\right)^k
```

by squaring and summing the triangular multiplicities at each digit. This has the two asserted sizes.

Let $`L=\lfloor I^a\rfloor`$. Since $`(L+1)(I-1)<b`$ eventually, there are also no carries for digit sums $`x_i+L y_i`$.
A prescribed value of such a sum fixes $`x_i`$ modulo $`L`$ and then $`y_i`$ once $`x_i`$ is chosen. Thus for any $`B\subset V`$,

```math
|B+L\cdot B|\ge |B|^2/\lceil I/L\rceil^k
  \ge |B|^2 N^{a-1-o(1)},
```

where $`L\cdot B=\{Lv:v\in B\}`$.

If (11) fails, some $`B\subset V`$ of size at least $`N^{1-3\kappa}`$ lies in one $`d^{-1}P`$. Counting the range of each new digit gives

```math
N^{1+a-6\kappa-o(1)}\le |B+L\cdot B|
  \le (L+1)^{k/2} N^{1+\kappa}
  =N^{1+a/2+\kappa+o(1)},
```

a contradiction. In particular (1) holds.

## 3. Large values and sampled images

There is a set of $`s\bmod1`$ of measure $`\gtrsim1/N`$ with $`|F(s)|\ge9/10`$. Indeed take independent uniform $`s_1,s_2`$ and partition the $`k`$-dimensional torus into $`Q^k`$ equal boxes with $`Q=\lceil100k I\rceil`$. The vectors $`(b^i s_j\bmod1)_{0\le i<k}`$ for $`j=1,2`$ belong to the same box with probability at least $`Q^{-k}`$ by Cauchy–Schwarz. Thus the uniform difference $`s=s_1-s_2`$ satisfies

```math
\|b^i s\|\le1/Q\quad(0\le i<k)
```

with probability at least $`Q^{-k}\gtrsim1/N`$. Here $`\|\cdot\|`$ denotes distance to the nearest integer. This implies the desired bound for $`F`$ by removing its common translation phase and using $`kI/Q\le1/100`$.

Choose $`d/M\in[11/10,14/10]`$ by [Lemma 3](sieve.md), with $`\theta,\tau`$ as in
[Fourier estimates §3](frequencies.md#3-a-sufficient-test-at-one-shorter-scale). The only multiple of $`d`$ in the multiplier support is $`d`$ itself, so $`J_{1,d}=F`$. Start the pruning there with all incidences $`(t,d)`$ with $`|F(dt)|\ge9/10`$. They have total measure $`\gtrsim M/N`$ by the preceding paragraph. The pruning leaves $`\gtrsim M/N`$ measure of $`t`$ with one such $`d`$, every other multiplier on the support having $`|F(mt)|\le H^{-\xi}`$. On the retained set $`S`$, $`R(t)=F(dt)+o(1)`$ uniformly. This gives the claimed bounded levels.

The set $`S`$ has a power saving in the continuous assignment ratio by [Assigned Peaks Theorem 2](../assigned-peaks/README.md#2-large-fourier-values) and (11). Thus [the sampling lemma](../assigned-peaks/sampling.md) gives the claimed rows. Each image bin can receive at most $`\lesssim M^2`$ rows, since for each multiplier the preimage is a union of $`O(M)`$ arcs of length $`O(1/X)`$. Hence at least $`\gtrsim h`$ bins are occupied. There are at most $`O(h)`$ such bins by Parseval and $`|F'|\ll Y`$ since the image values have magnitude at least $`9/10`$. This completes the example.
