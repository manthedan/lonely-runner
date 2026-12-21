# The price of forbidding a range

[Main results and proof index](README.md)

We prove [Theorem 1](README.md#1-deleting-prime-ranges). If it fails, take a subsequence with $`B=B_N\to\infty`$ of subpower size, choices satisfying (2), and deletions of total weight $`o(1)`$ leaving sum $`o(1)`$ in (3). This is possible by taking $`B=1,2,\ldots`$ and $`c=1/B`$ sufficiently far out. Symmetrize the deletions in the harmonic sign.

## 1. Passing frequencies

For the calculation at a single speed take $`R=N^{1+o(1)}\le N`$. On each fixed compact interval the measures

```math
\nu_R=\frac1R\sum_{k\ \mathrm{passing}}\delta_{k/R}
```

differ weakly by $`o(1)`$ from $`s_v\,du`$. At every real $`\gamma=\gamma_N`$ with $`R\|\gamma\|\to\infty`$, the measures $`e^{2\pi i R\gamma u}\nu_R(du)`$ tend weakly to zero there.

Indeed the omitted primes lie above or at $`N^\alpha`$, and each omitted harmonic on the compact scale has just one such prime. Counting multiples on any interval gives the first assertion by the prime number theorem and Mertens' estimate, with $`O(1/\log R)`$ total normalized error from floors. The reciprocal sum over the selected primes through $`C R`$ for any fixed $`C>0`$ is $`e_v+o(1)`$, uniformly over the bounded number of ranges and all choices of endpoints. This uses $`\log_N(C R)=1+o(1)`$ also for the capped endpoint $`1`$. For the second assertion use [the geometric sum proof](../smooth-cert/restriction.md#1-a-scaled-character-sum) with $`\alpha`$ as lower threshold. All upper estimates there sum nonnegative bounds and hold for any subset of the primes, including a possible boundary prime.

Consequently [the restriction and local approximation formulas (6)](../smooth-cert/restriction.md#2-separated-sets-of-arcs) apply at each label with $`s=s_v`$. The proof needs precisely these weak limits, uniform interval bounds and the $`O(1/|k|)`$ Fourier coefficient estimate. For the uniformity one can always take a subsequence on which $`s_v`$ converges.

## 2. The modified moments

Use [the shifted cells](../smooth-cert/moments.md#1-the-cells). Namely take a common shift of $`t`$ for which the departure and arrival masses are $`0.31`$ each. Let $`X_i`$ count departures, retained hits and arrivals for $`i=1,2,3`$, respectively. Write $`f_{i,v}`$ for the corresponding circle indicators of masses $`d_{i,v}`$. Thus for some $`0\le b_v\le m_v`$,

```math
(d_{1,v},d_{2,v},d_{3,v})=(b_v,m_v-b_v,b_v),\qquad
\sum_v b_v=0.31.
```

For $`Z_i`$ sum over $`v`$ the Fourier truncations of $`f_{i,v}(vt)`$ to passing, undeleted nonzero harmonics of absolute value at most $`B_N N`$, dividing **each summand** by $`s_v`$.

Use [the moment computation](../smooth-cert/moments.md#2-the-restricted-sums) with (3). The same-label contributions to $`\mathbb E X_i Z_j`$ and $`\mathbb E (X_k-\mathbb E X_k) Z_i Z_j`$ are unchanged up to $`o(1)`$, by §1 with $`R_v=1/\max(m_v,1/N)`$. The distinct-label cost in the third moment is $`o(1)`$ by the assumed bound on (3), since $`1/s_v`$ is uniformly bounded. The two-label terms vanish by (1). Deletion errors in the same-label terms are $`o(1)`$ by Parseval and Cauchy–Schwarz as there.

Put $`d=(0.31,1.69,0.31)`$. Add an independent Poisson variable of mean $`2-m`$ to $`X_2`$, and its centered version to $`Z_2`$, using [the completion calculation](../smooth-cert/moments.md#3-completing-the-mean) without any extra sign. The two cover constraints $`X_1+X_2\ge1`$ and $`X_2+X_3\ge1`$ still each fail with probability at most $`10^{-9}+o(1)`$. We now have $`\mathbb E X_i=d_i`$, $`\mathbb E Z_i=0`$ and

```math
\begin{aligned}
  \operatorname{Cov}(X_i,X_j)&=\operatorname{Cov}(X_i,Z_j)+o(1)
    =\delta_{ij}d_i+o(1),\\
  \mathbb E (X_k-d_k) Z_i Z_j&=\mathbf1_{i=j=k}\,d_i+o(1),\\
  \mathbb E Z_i Z_j&=\delta_{ij}(d_i+q_i)+o(1),\qquad
    q_i=\sum_v d_{i,v}(1/s_v-1).
\end{aligned} \tag{4}
```

The last equality is the only variance change, since the squared normalization at speed $`v`$ leaves the factor $`1/s_v`$ at that speed and the independent increment has variance $`2-m`$.

## 3. The numerical margin

Use the matrices and the polynomial $`Q`$ in [the shifted-count inequality](../smooth-cert/pencil.md#1-the-conditions). Its pointwise bound gives $`\liminf\mathbb E Q\ge-100`$ exactly as there. With $`w=(100,31,169,31)`$ put

```math
T_j=\sum_{i=0}^3 w_i(M_i)_{jj}\quad(1\le j\le3),\qquad
(T_1,T_2,T_3)=(22708941,50849609,22708941).
```

In the expectation calculation use (4), thus baseline variance $`d_j`$ instead of $`d_j/s`$, plus variance excess $`q_j`$. This gives

```math
10^4\mathbb E Q
  =-11039581612+10001538263+100\sum_{j=1}^3 T_j q_j+o(1).
```

Since $`T_1+T_3\le T_2`$, each speed costs at most $`T_2 m_v(1/s_v-1)`$ in the sum. Thus by (2)

```math
\limsup 10^4\mathbb E Q
  \le-11039581612+10001538263+100T_2(0.2039)<-10^6.
```

This contradicts the preceding lower bound and proves the theorem.
