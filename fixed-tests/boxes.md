# Averaged box norms with changing rational steps

[Main results and proof index](README.md)

## 1. Setting

Fix $`D>0`$ and take primes $`P\in[N^A,2N^A]`$ for fixed $`A>2D+2`$. All functions here are on $`G=\mathbb Z/P\mathbb Z`$, with uniform probability. Write $`e_P(x)=\exp(2\pi i x/P)`$ and $`|x|_P`$ for the distance of an integral representative from $`P\mathbb Z`$.

An index $`v`$ is uniform on a finite nonempty set which may vary with $`N`$. Fix a number $`s\ge2`$ of directions and $`\delta>0`$, and put $`L=\lfloor\delta P/N^D\rfloor`$, $`[L]=\{1,\ldots,L\}`$. For each position $`1\le j\le s`$ take either $`H_j(v)=G`$ throughout or $`H_j(v)=d_j(v)[L]`$ with $`d_j(v)\ne0`$ in $`G`$. In the latter case assume, for fixed $`\xi>0`$ and uniformly in nonzero $`b\in G`$,

```math
\Pr_v\big(|b d_j(v)|_P\le N^{D+1}\big)\le N^{-\xi}. \tag{1}
```

Steps for a given index may be dependent.

For multisets $`H_1,\ldots,H_s`$ in $`G`$ use the box quantity

```math
{\mathcal{B}}(f;H_1,\ldots,H_s)
  =\mathbb E_{x\in G}\mathbb E_{h_j^0,h_j^1\in H_j}
\prod_{\omega\in\{0,1\}^s}
{\mathcal{C}}^{|\omega|} f\!\left(x+\sum_{j=1}^s h_j^{\omega_j}\right),
```

where $`\mathcal C`$ is complex conjugation and all draws are independent, counting multiplicity. This is nonnegative by the last pair of averages. Its $`2^s`$-th root is a seminorm by repeated Cauchy–Schwarz, or the ordinary box inequality on the independent multiset variables at fixed $`x`$ followed by the triangle inequality in $`L^{2^s}(dx)`$. Taking all $`H_j=G`$ gives $`\|f\|_{U^s}^{2^s}`$.

**Lemma.** There is a fixed $`l=l(s,A,\xi)\ge2`$ with the following property. For any $`\epsilon>0`$ there exists $`\sigma>0`$ such that for all sufficiently large $`N`$ and $`|f|\le1`$,

```math
\|f\|_{U^l}\le\sigma
  \quad\Longrightarrow\quad
\mathbb E_v {\mathcal{B}}(f;H_1(v),\ldots,H_s(v))\le\epsilon. \tag{2}
```

## 2. Concatenation

We use [Kravitz, Kuca and Leng, Corollary 6.3](https://arxiv.org/pdf/2407.08636#page=45). Here is the qualitative implication needed on the cyclic group. Given $`s`$ fixed and any finite multisets $`H_j(v)`$, if the averaged box quantity is bounded below by a fixed positive constant for $`|f|\le1`$, there is also a fixed positive lower bound for

```math
\mathbb E_{v_1,\ldots,v_t}
{\mathcal{B}}\!\left(f;\big(H_j(v_a)-H_j(v_b)\big)_{
1\le j\le s,\ 1\le a<b\le t}\right),
  \qquad t=2^s, \tag{3}
```

with independent indices. A multiset difference always uses all pairs of entries.

To deduce this from the integer version, take representatives of the steps in $`[0,P)`$ and repeat $`f`$ periodically on $`[MP]`$, extending by zero elsewhere. The normalized box quantities on the integers, dividing the sum in the base point by $`MP`$, differ from their cyclic versions by $`O_s(1/M)`$ both before and after (3). Indeed all shifts of the base point have size $`O_s(P)`$, so only $`O_s(P)`$ boundary terms may differ, each bounded by one. The size parameter called $`A`$ in that corollary can be taken to be one. Thus the resulting positive lower bound in the integer version is independent of $`M`$ once $`M`$ is sufficiently large. Sending $`M`$ to infinity gives (3).

For each initial multiset $`H_j(v)`$, the average over $`v`$ of the squared modulus of any nonconstant Fourier coefficient of its probability measure is at most

```math
N^{-\xi}+O_\delta(N^{-2})
```

by (1) and the geometric sum, or trivially for a full group. On applying (3) repeatedly, every individual new multiset after $`m`$ iterations is a sum with signs of $`2^m`$ independent copies of one initial multiset. This holds for each single direction because each step of (3) uses two independently sampled tuples to form that direction. Its Fourier coefficient is a product, with possible conjugations, so the corresponding bound is raised to the power $`2^m`$.

Fix $`m`$ so large that

```math
2^m\min(\xi,2)>A+1.
```

Summing the resulting squared Fourier coefficients over all $`P-1`$ nonconstant characters gives $`o(1)`$ on average for each final direction. Its probability measure has density relative to uniform measure differing from one by $`o(1)`$ in mean $`L^2`$ norm, by Parseval and Cauchy. Replacing each step draw by uniform changes the final average by $`o(1)`$ by the $`L^1`$ bound and telescoping, since there are a fixed number of draws.

Let $`l`$ be the number of final directions, starting with the given $`s`$ and replacing $`s`$ by $`s\binom{2^s}{2}`$ in each iteration. It follows that for any $`\epsilon>0`$ a sufficiently small bound on $`\|f\|_{U^l}`$ forces the average in (2) to be at most $`\epsilon`$ for all sufficiently large $`N`$. Otherwise (3) repeatedly gives a positive lower bound for $`\|f\|_{U^l}`$ even on a sequence where this tends to zero.
