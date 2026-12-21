# A product cutoff by selecting frequent primes

[Main results and proof index](README.md)

Use the hypotheses of [the defect cutoff](../defect-cutoff/README.md). In particular $`V`$ is a set of at most $`N`$ positive integer speeds,

```math
p(U)=\Pr_t(\|vt\|>1/N\text{ for every }v\in U),\qquad
P=p(V),\qquad u(P)=1/\log(2+1/P),\qquad u(0)=0
```

for uniform $`t`$ on the circle, and $`D_v=Q/\gcd(Q,v)`$. We work initially with the direct hypothesis that at most $`(1-\delta)N/2`$ speeds fail divisibility by $`Q`$, with $`0<\delta<1`$ fixed.

Put $`T=\log R,\ A=\log T,\ B=\log A`$ for large $`R`$. We obtain

```math
p(\{v:D_v\le R\})
  \ll_\delta u(P)+\exp(-A^2/(2000B)). \tag{1}
```

In particular the exponent improves from order $`A\log A/\log\log A`$ to order $`A^2/\log A`$. The proof constructs a sublist satisfying the product bound. Every omitted label inside a preliminary cutoff has a large set of primes, each shared by few of the selected labels. We compare its hits to a polynomial majorant of a miss event on just those coordinates. The simultaneous sum of errors uses the two separate terms of [the weighted projection estimate](../wide-grids/projection.md).

## 1. Selection

Take $`Y=\exp(A^2)`$ and $`J=\lceil A^2\rceil`$, and put $`W=\operatorname{lcm}(1,\ldots,\lfloor Y^4\rfloor)`$. Write $`G`$ for the product of the full prime powers of $`Q`$ at primes $`p\ge Y`$. The list

```math
V^\circ=\{v\in V:G\mid v,\ D_v\mid W^J\}
```

has miss $`P_\infty\ll_\delta u(P)+e^{-A^2/5}`$ by the [rough bound](../defect-cutoff/projections.md) and [the power layers, (10)](../defect-cutoff/layers.md). For each of its labels the primes dividing $`D_v`$ are below $`Y`$ and each contributes at most $`4J A^2`$ to $`\log D_v`$.

Let $`\mathcal P`$ be the prime divisors of $`Q`$ below $`Y`$. Set

```math
k=\lceil T^{1/4}\rceil,\qquad \rho=T^{-1/2}.
```

Build $`U\subseteq V^\circ`$ starting empty. Call $`p\in\mathcal P`$ frequent if $`p\mid D_v`$ for at least $`\rho N`$ labels already in $`U`$. Add a label of $`V^\circ\setminus U`$ whenever its defect has fewer than $`k`$ distinct prime factors that are not yet frequent. Update after each addition and stop when no such label remains.

Each insertion charges fewer than $`k`$ incidences to primes that are not frequent just before the insertion. Every prime that becomes frequent receives at least $`\rho N`$ charges through its first such step. Consequently there are at most $`k/\rho`$ frequent primes in the end. All selected labels satisfy

```math
\log D_v\le 4JA^2(k+k/\rho)=o(T).
```

All multiples of $`Q`$ are selected.

For each label left outside $`U`$ in $`V^\circ`$ choose a set $`S\subseteq\mathcal P`$ of $`k`$ nonfrequent prime factors of its defect. Group these labels by the chosen set, writing $`W_S`$ for a nonempty group and $`m_S=2|W_S|/N`$. Thus

```math
\sum_Sm_S\le1-\delta.
```

For $`v\in U`$ let $`k_S(v)=\#\{p\in S:p\mid D_v\}`$. A key point of the choice is

```math
\frac{2}{N}\#\{v\in U:k_S(v)>0\}
  \le 2k\rho\le4T^{-1/4} \tag{2}
```

for every one of the groups.

## 2. Summing low degrees over the groups

For $`E\subseteq\mathcal P`$ put $`M_E=\prod_{p\in E}p^{\nu_p(Q)}`$. Work for each $`S`$ on the coordinates

```math
t=(x+j)/M_S,\qquad x\in[0,1),\quad j\bmod M_S,
```

independent and uniform. Expand functions at fixed $`x`$ in the orthogonal decomposition in prime-power coordinates of $`j`$ from [the degree argument](../defect-cutoff/width.md#1-degree-of-an-avoidance-event). A component indexed by $`I\subseteq S`$ depends just on the coordinates in $`I`$ and $`x`$ and has zero mean in each of those prime coordinates. Let $`\Pi_{\le d}`$ retain $`|I|\le d`$, allowing arbitrary dependence on $`x`$. Norms integrate over $`x`$ too unless specified.

For a list $`L`$ write $`X_L`$ for the count from keeping the widest interval at each original real center, with deterministic ties in a fixed speed order. Then $`\mathbb E X_L\le m=2|L|/N`$. If every $`v\in L`$ has $`p\mid D_v`$ for all $`p\in E`$, then

```math
\big\|\mathbb E[X_L\mid M_Et]-\mathbb E X_L\big\|_2
  \ll (m w_E)^{1/2}+m^{3/4}w_E^{1/4},\qquad
w_E=\prod_{p\in E}1/p. \tag{3}
```

Indeed $`M_E/\gcd(M_E,v)`$ is divisible by the product of these primes, so the support probability in [the projected bound, (2)–(3)](../wide-grids/projection.md) is at most $`w_E`$. Take $`\epsilon=1/2`$ there and the limit of all Fourier frequencies. The election depends only on the speed and numerator gcd, since center membership is divisibility by the reduced denominator. The total weight at any original center is at most one. Without requiring any shared primes (3) gives $`\|X_L-\mathbb E X_L\|_2\ll\sqrt m`$, as $`m\le2`$.

Let $`d=\lfloor T^{1/10}\rfloor`$. We claim

```math
\sum_S\|\Pi_{\le d}(X_{W_S}-\mathbb E X_{W_S})\|_2
  \ll e^{-c k A} \tag{4}
```

for some absolute $`c>0`$, with each projection in its own coordinates. Indeed conditioning on $`M_{S\setminus I}t`$ specifies precisely $`x`$ and $`j`$ modulo $`M_I`$. Thus the norm at $`I`$ is at most the norm on the left of (3) with $`E=S\setminus I`$.

For each fixed $`I\subseteq\mathcal P`$ of size at most $`d`$,

```math
\sum_{S\supseteq I} w_{S\setminus I}
  \le \frac{(1+A^2)^{k-|I|}}{(k-|I|)!}\le e^{-kA/8}
```

for sufficiently large $`T`$, since $`\sum_{p<Y}1/p\le1+\log Y`$. Apply Hölder separately to the two terms of (3) using $`\sum_S m_S\le1`$. The resulting sum of norms at this $`I`$ is $`O(e^{-kA/32})`$. The total number of $`I`$ used is at most $`(1+Y)^{d+1}=\exp(o(kA))`$. Summing by the triangle inequality proves (4). This step allows arbitrarily many nonempty groups.

## 3. Cutting the number of shared coordinates

Fix $`S`$. For $`v\in V^\circ`$ the hit at fixed $`x`$ is a union of cylinders, each specifying a residue condition on at most $`k_S(v)`$ coordinates, extending the notation $`k_S`$ to $`V^\circ`$. Indeed write $`v/M_S=a/b`$ in lowest terms. A hit has an integer $`h`$ with

```math
|ax-h|\le b/N,\qquad aj\equiv-h\pmod b.
```

At each $`p\mid b`$ the required prime power is precisely $`p^{\nu_p(D_v)}`$.

Write $`F_\ell`$ for the indicator of a miss on the labels in $`U`$ with $`k_S(v)\le\ell`$, and $`P_\ell=\mathbb E F_\ell`$. Let $`P_U=p(U)`$. We show that for a threshold $`\ell_*`$ independent of $`S`$, with $`\ell_*\le T^{.021}`$,

```math
P_{\ell_*}\le(1+O(T^{-1/4}))P_U+O(e^{-A^2/(1000B)}).
\tag{5}
```

First suppose $`\ell\ge A^4`$, $`L\ge A^4\ell`$ and $`X`$ is a merged count of any sublist with $`k_S(v)\ge L`$. We have

```math
\mathbb E[F_\ell X]
  =P_\ell\mathbb E X+O(e^{-c A^4}). \tag{6}
```

Here are details for uniformity. Write $`Z=X-\mathbb E X`$, with components $`Z_I`$. Choose a random subset $`E`$ of $`S`$ by independent fair coins. Averaging the projection identity gives

```math
\mathbb E_E\|\mathbb E[Z\mid M_Et]\|_2^2
  =\sum_{I\subseteq S}2^{-|I|}\|Z_I\|_2^2.
```

For each label the probability of retaining fewer than $`b_0=\lfloor L/8\rfloor`$ of its prime factors is at most $`2^{b_0}(3/4)^L\le e^{-L/5}`$. Split the original count into exceptional and remaining labels, keeping the election unchanged. The exceptional part contributes $`O(e^{-L/5})`$ in expectation to the squared norm by the final observation after (3), conditional Jensen and separate centering. That observation holds for inherited election masks as well, by the same projected bound. On the remaining part the support probability at $`M_E`$ is at most

```math
(1+A^2)^{b_0}/b_0!\le e^{-L}
```

for large $`T`$, by summing over all $`b_0`$-element subsets. The same projected bound with this probability in place of $`w_E`$ gives squared norm $`O(e^{-L/2})`$. The squared triangle inequality proves that the displayed average is $`O(e^{-L/5})`$. In particular the squared norm of $`Z`$ in degrees through $`\lfloor L/10\rfloor`$ is $`O(e^{-L/10})`$.

By [the switching bound, (2)](../defect-cutoff/width.md#1-degree-of-an-avoidance-event), the squared norm of $`F_\ell`$ in degrees above this cutoff is $`O(e^{-c L/\ell})`$. Apply Cauchy on the two degree ranges, using $`\|F_\ell\|_2\le1`$ and $`\|Z\|_2=O(1)`$, to obtain (6).

Take $`\ell_0=\lceil A^4\rceil`$, $`\ell_{i+1}=\lceil A^4\ell_i\rceil`$, $`n=\lfloor A/(200B)\rfloor`$, $`\ell_*=\ell_n`$. Then $`\log\ell_*=(.02+o(1))A`$. A miss through $`\ell_{i+1}`$ either persists on all of $`U`$ or involves a hit on $`k_S(v)>\ell_{i+1}`$ along with a miss through $`\ell_i`$. By (6) and (2),

```math
P_{\ell_{i+1}}\le P_U+4T^{-1/4}P_{\ell_i}
  +O(e^{-c A^4}).
```

Iteration from $`P_{\ell_0}\le1`$ proves (5), since $`(4T^{-1/4})^n=\exp(-(\tfrac1{800}+o(1))A^2/B)`$.

## 4. A one-sided approximation

The goal is to pair the low-degree bound (4) with different tests for different groups. An additive error after pairing against each count separately could be too costly. Instead we make a polynomial that dominates the miss pointwise, adapting the zero constraint of [Razborov, Theorem 7](https://people.cs.uchicago.edu/~razborov/files/bazzi.pdf#page=3) to the present product alphabet.

At fixed $`x`$ let $`A_1,\ldots,A_m`$ be the distinct cylinder indicators in the union defining $`1-F_{\ell_*}`$, in any fixed order. At each coordinate there are at most $`(1+4JA^2/\log 2)\exp(4JA^2)`$ possible residue restrictions since $`p^{\nu_p(D_v)}\le\exp(4JA^2)`$. With at most $`\ell_*`$ specifications on $`k`$ coordinates this gives

```math
\log(m+1)=O(\ell_* A^4)\le T^{.03}
```

for large $`T`$, independently of $`N`$ and the full exponents in $`Q`$.

Let $`R_i`$ indicate the union of the preceding cylinders. Put $`D=\lfloor T^{.08}\rfloor`$ and

```math
H=\sum_{i=1}^m A_i(1-\Pi_{\le D}R_i),\qquad
L_S=(1-H)^2.
```

At a miss every $`A_i`$ is zero, so $`L_S\ge F_{\ell_*}\ge 1_{\text{miss of }U}`$. Moreover

```math
1-F_{\ell_*}=\sum_{i=1}^m A_i(1-R_i).
```

The switching bound applies also to each $`R_i`$ by complementation. In the norm at fixed $`x`$ the triangle inequality gives

```math
\|H-(1-F_{\ell_*})\|_2
  \ll m\exp(-D/(600\ell_*))\le e^{-2A^2}.
```

Hence after integration $`\mathbb E L_S\le P_{\ell_*}+O(e^{-2A^2})`$.

Products add degrees at most, because a function on a subset of coordinates has degree at most its cardinality. Thus $`L_S`$ has degree at most $`2(\ell_*+D)\le d`$. In addition, the projection at $`I`$ is a product of coordinate averages and identity minus average, of supremum norm at most $`2^{|I|}`$ as an operator. Consequently

```math
\|L_S\|_\infty
  \le\left(1+m\left(1+\sum_{i=0}^D2^i\binom{k}{i}\right)\right)^2
  \le e^{o(k)}
```

uniformly in $`S,x`$, with $`m`$ replaced by its uniform upper bound. These constructions are measurable, since the cylinder lists can be ordered in advance and their activity is given by finitely many interval tests.

## 5. Conclusion

On the miss of $`U`$, a hit from $`V^\circ`$ must come from some $`W_S`$. By nonnegativity and (4),

```math
\begin{aligned}
  P_U &\le P_\infty+\sum_S\mathbb E[X_{W_S}L_S]\\
  &\le P_\infty+\sum_S m_S \mathbb E L_S
    +O(e^{-c' kA}) \\
  &\le P_\infty+(1-\delta)(1+O(T^{-1/4}))P_U
    +O(e^{-A^2/(1000B)})
\end{aligned}
```

using (5). Absorb the term in $`P_U`$ for large $`T`$, then use the product bound on the selected labels to obtain (1).

As in [the defect cutoff, §2](../defect-cutoff/README.md#2-proof), the same result holds, with absolute implied constant for large $`N`$, for the least common multiple of any finite family of conditions in Uniform turnover A. One reduces to the direct case by dividing $`Q`$ by a bounded factor and $`R`$ by a bounded constant. The remaining margin between $`1/1000`$ and $`1/2000`$ absorbs this change. The speed cutoff there still applies simultaneously because its error is smaller.
