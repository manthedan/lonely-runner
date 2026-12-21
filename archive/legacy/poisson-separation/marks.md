# Prime divisibility of the candidate mark

[Main results and proof index](README.md)

Use a finite mark window $`U`$ for $`Z`$, consisting of clusters meeting

```math
A=\mathcal L_j\times d^{-1}\widehat{\mathbb Z}
```

for some $`j,d`$. Denote the red mark intensity by $`\tau_r=\alpha\tau`$ and write $`t_0=\tau_r(U)`$. Assume $`t_0>0`$. For each prime $`q`$, $`qU\subseteq U`$, and dilation invariance gives

```math
\tau_r(qE)=q^{-1}\tau_r(E)
```

for every measurable set of marks $`E`$.

## 1. One selected root

For $`C\in U`$, select measurably a single root $`(\ell,a)`$ in $`A`$, for instance by ordering its finite set of possibilities by a Borel injection into the real line. Set $`a_0(C)=da\in\widehat{\mathbb Z}`$ using multiplication by the integer $`d`$. Under $`\tau_r|_U`$ the law of $`a_0`$ is bounded by a constant times Haar probability by the raw intensity bound. Put

```math
B_q(C)=\mathbf1_{\{a_0(C)\in q\widehat{\mathbb Z}\}},\qquad
A_q(C)=\mathbf1_{\{C\in qU\}},\qquad B_q\le A_q.
```

Write $`\mathcal P_L`$ for the primes $`q\le\exp(L)`$ excluding any fixed finite set, including $`p`$. Put $`T=\sum_{q\in\mathcal P_L}1/q=\log L+O(1)`$, by the usual Mertens estimate for primes.

Under Haar probability the events of divisibility by $`q`$ are independent of means $`1/q`$. Hence for every $`\mathcal Q\subseteq\mathcal P_L`$,

```math
\int_U\left|\sum_{q\in\mathcal Q}(B_q-1/q)\right|^2d\tau_r\ll_U T.
```

On the other hand $`\int_U A_q\,d\tau_r=t_0/q`$. Since $`A_q\ge B_q`$, it follows that

```math
\begin{aligned}
  &\sum_{q\in\mathcal P_L}\int_U(A_q-B_q)\,d\tau_r=o(T),\\
  &\left\|\sum_{q\in\mathcal Q}(A_q-1/q)\right\|_{L^1(\tau_r|_U)}
    =o(T)
    \qquad(\mathcal Q\subseteq\mathcal P_L).
\end{aligned}\tag{6}
```

All estimates are uniform over the subsets in (6).

## 2. Reading the divided mark

Partition $`U`$ into finitely many cells using the counts of roots capped at a fixed integer in finitely many label bins and residue classes in

```math
A'=\mathcal L_{j'}\times (d')^{-1}\widehat{\mathbb Z}\supseteq A.
```

Use residues $`d'a\bmod M`$ for a fixed integer $`M`$ and $`d\mid d'`$. A refining system of such tests generates all mark information on $`U`$. Include all cells of a common finite partition of $`A'`$ into label bins times residue classes, with the same cap. Write $`k(C)`$ for the vector of capped counts and allow impossible vectors as cell names, with mass zero.

Exclude primes dividing $`M`$. Multiplication by $`q^{-1}`$ permutes the residues and hence gives a permutation $`\pi_q`$ of the vectors, with only finitely many permutations possible. We claim

```math
\sum_{q\in\mathcal P_L}
\int_{qU}\mathbf1_{\{k(C/q)\ne\pi_q k(C)\}}\,d\tau_r(C)=o(T).
\tag{7}
```

Indeed every root of $`C/q`$ counted in $`A'`$ comes from a root of $`C`$ in $`qA'\subseteq A'`$. Thus $`k(C/q)\le\pi_q k(C)`$ coordinatewise. Put $`H(C)`$ equal to the sum of the capped counts. The indicator in (7) is at most $`H(C)-H(C/q)`$. The sum of the first integrals is $`T\int_U H\,d\tau_r+o(T)`$ by (6) and boundedness. The sum for $`H(C/q)`$ equals $`T\int_U H\,d\tau_r`$ by dilation. This proves (7).

Write $`\tau_k`$ for the red intensity on cell $`k`$ inside $`U`$. For any bounded function $`b`$ of the vector,

```math
\sum_{q\in\mathcal P_L}\frac1q\sum_k\tau_k b(\pi_q k)
  = T\sum_k\tau_k b(k)+o(T). \tag{8}
```

In fact group the primes by the finite permutation $`\pi_q`$. By (6) the left side differs from $`\sum_q\int_{qU} b(\pi_q k(C))\,d\tau_r(C)`$ by $`o(T)`$. Apply (7), then dilation. This uses no assumption that scaling individual marks by compact units preserves their law.
