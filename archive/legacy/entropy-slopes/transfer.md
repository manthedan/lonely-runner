# From finite Fourier data to a GCD sum

[Main results and proof index](README.md)

Use [the model lemma](model.md) and let

```math
T=\log(e/\zeta),\qquad L=\log\log N,\qquad \log G\asymp T^2.
```

Suppose $`L/2\le T\le 2L`$ and $`N\to\infty`$. Let $`\delta>0`$ be fixed and put

```math
\eta=\zeta^{1+\delta},\qquad
R=(3+\delta)T+L.
```

With $`\beta(z)=\sqrt{z\log\log z/\log z}`$, we claim

```math
\sum_{\substack{d,e>0\\h(d,e)\le G}}
  \frac{r(d)r(e)}{h(d,e)}
  \le E\exp((2\sqrt2+o(1))\beta(R)),\quad
h(d,e)=\max(d,e)/\gcd(d,e). \tag{10}
```

## 1. Retained differences

Take the edge family $`\mathcal H`$ of Lemma 2 and write $`r_*`$ for its multiplicity and $`f=r-r_*`$. Contributions with at least one omitted edge are $`o(E)`$. Indeed [the local GCD estimate](../pair-concentration/local.md) gives the upper bound

```math
\ll_m N^3(\zeta\eta)^{(1-1/m)/2}(1+\log G)^{2m+1}
```

for these contributions, by (8). Choose the fixed integer $`m`$ large enough that $`(2+\delta)(1-1/m)>2`$. This proves the assertion since $`\log G=O(T^2)`$.

The contribution at height one is at most $`E`$. Use dyadic upper endpoints $`U=2,4,8,\ldots`$ through the first power of two at least $`G`$ for the other heights. We may assume $`G`$ is itself a power of two by increasing it before applying Lemma 2. The number of ranges is $`O(T^2)`$.

## 2. Fourier estimate at a single height

Fix a range $`U/2<h\le U`$. Choose the prime $`q`$ and the assignment $`\omega`$ by Lemma 2 for this $`U`$. They may change with the range. Put

```math
V(v)=\sum_{x\in W}\exp(2\pi i\,v\omega(x)/q)
  \qquad(v\in\mathbb F_q).
```

We have $`N\le q`$, $`\log q=\log N+O_\delta(L^2)`$ and $`U\ll \exp(O(L^2))`$. In particular $`U<q`$. For coprime positive $`a,b`$ with $`U/2<\max(a,b)\le U`$, orthogonality and the preserved equations imply

```math
\sum_{k\ge1}r_*(ak)r_*(bk)
  \le\frac1q\sum_{v\in\mathbb F_q}|V(av)|^2 |V(bv)|^2.
```

The right side counts all pairs of differences of $`\omega`$, with multiplicities, whose products by $`a,b`$ respectively are equal. This includes each indicated original pair once, by swapping its order if needed. Weight the estimate by $`2/U`$ and sum. Terms $`v=0`$ cost at most

```math
2U N^4/q\ll E \tag{11}
```

by the dependence on $`U`$ in (9).

For $`v\ne0`$ put $`u_v=|V(v)|^2/\sqrt{qE}`$. By (9) and orthogonality

```math
\|u\|_2\ll1,\qquad
\|u\|_1^2\ll qN^2/E\ll \zeta^{-2}\max(U,P)\le U e^{R+o(R)}. \tag{12}
```

Indeed $`\log P=(1+\delta)T+L+O_\delta(\log L)`$ from the definition of $`P`$. The nonzero terms cost at most $`2E\langle Ku,u\rangle`$ for the symmetric matrix

```math
K(v,w)=\frac1U
\sum_{\substack{(a,b)=1\\U/2<\max(a,b)\le U}}
\mathbf1_{aw=bv\bmod q}
  \qquad(v,w\in\mathbb F_q^\times).
```

In fact $`av_0=v,\ bv_0=w`$ has one solution $`v_0`$ for each recorded incidence. All multipliers in this sum are positive.

## 3. Lifting along paths

Consider a set $`S`$ of $`m`$ nonzero frequencies with $`\log(2m)=O_\delta(L^2)`$. Suppose also $`m\le U e^D`$, where $`L\le D=O_\delta(L^2)`$. The corresponding principal submatrix satisfies

```math
\|K_S\|\le \exp((2\sqrt2+o(1))\beta(D)). \tag{13}
```

Here and below the norm is the operator norm on $`\ell^2`$.

Indeed join $`v,w\in S`$ when $`K(v,w)>0`$. Take $`t=\lceil\log(2m)\rceil`$. In any ball of radius $`t`$ in this graph, fix a root $`v_0`$ and a path to each vertex of length at most $`t`$. Multiply the ratios $`b/a`$ along the directed steps $`v\to w`$ of the path, using one pair of multipliers per step. The resulting rational label $`s_v`$ has numerator and denominator at most $`U^t`$ and satisfies $`v=s_v v_0\bmod q`$. In particular the labels are distinct.

For any edge inside the ball and any contributing $`a,b`$,

```math
a s_w=b s_v
```

as rational numbers. This is because the equality holds modulo $`q`$ and clearing the two denominators gives positive integers at most $`U^{2t+1}<q`$. The last inequality follows from $`(2t+1)\log U=O_\delta(L^4)=o(\log N)`$. Therefore each edge has only one contributing primitive ratio, and the ball matrix is bounded entrywise by the rational matrix in [Lemma 1](height.md).
That lemma applies with parameter $`D`$ since $`\log U\ll L^2\le D^2`$. Finally every closed walk of length $`2t`$ lies inside the ball of radius $`t`$ about its starting point. Thus

```math
\|K_S\|^{2t}\le \operatorname{tr}(K_S^{2t})
  \le m \max_{v\in S}\|K_{B_t(v)}\|^{2t}.
```

The factor $`m^{1/(2t)}`$ is bounded. This proves (13).

## 4. Level sets

Choose $`D_0=R+O_\delta(\log L)`$ with $`\|u\|_1\le\sqrt{U e^{D_0}}`$ using (12). For each integer $`j\ge0`$ let

```math
S_j=\{v:u_v\ge 2^{-j}/\sqrt{U e^{D_0}}\}.
```

We have $`|S_j|\le U e^{D_j}`$ for $`D_j=D_0+j\log2`$, and $`\|u\,\mathbf1_{S_j^c}\|_2\le2^{-j/2}`$. Take $`J=\lceil10\log(2U)\rceil`$. Since $`\|K\|\le U`$ by the row bound, terms in $`\langle Ku,u\rangle`$ with either entry outside $`S_J`$ cost $`O(1)`$.

Group the rest by the first $`j`$ with both endpoints in $`S_j`$. When $`j\ge1`$ at least one belongs to $`S_j\setminus S_{j-1}`$. Since $`D_j=O_\delta(L^2)`$ for $`j\le J`$, (13) gives

```math
\langle Ku,u\rangle
  \ll 1+\sum_{j=0}^J 2^{-j/2}\exp((2\sqrt2+o(1))\beta(D_j))
  \le \exp((2\sqrt2+o(1))\beta(R)).
```

Indeed $`\beta(D_0)\sim\beta(R)`$ and $`\beta'(z)\to0`$, so the exponential increase with $`j`$ costs at most $`2^{j/4}`$ for large $`N`$, using a common $`o(1)`$ upper error. This proves (10) by §2 and $`\log(T^2)=o(\beta(R))`$.

## 5. When the integers have bounded height

If $`W`$ lies in an arithmetic progression of length at most $`\exp((\log N)^{1+o(1)})`$, after translation and division by its common difference the preceding proof gives (10) with

```math
R=2T+L. \tag{14}
```

These normalizations preserve the ratios of differences. Indeed keep every edge, take $`P=(\log N)^{1+o(1)}`$ large enough to exceed the logarithm of twice the normalized diameter plus two, and choose $`q`$ at random as in §3 of [the modeling argument](model.md#3-preserving-equations). Simply reduce the labels modulo $`q`$. Each unwanted pair or quadruple equality costs probability $`O(P/q)`$ on average, as its defining nonzero integer has logarithm at most $`P`$. This gives (9) and the effective size estimate (12) with $`R=2T+L`$ from $`\log P=(1+o(1))L`$. Use $`D_0=R+o(L)`$ in §4.
