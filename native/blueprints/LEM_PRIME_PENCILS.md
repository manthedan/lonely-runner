# [LEM_PRIME_PENCILS](../claims.jsonl)

AI-assisted proof for independent review.

Step 1 [scope]. Let $`k\ge3`$ and let $`L_i`$ be nonzero pairwise nonparallel linear forms in two variables over $`\mathbb F_p`$. If the $`k`$ sets $`\{L_i\in S_i\}`$ cover the plane and $`S_i\ne\mathbb F_p`$ for each $`i`$, then

```math
\sum_i|S_i|\ \ge\ 2p-k+2. \tag{1}
```

Moreover for $`\tau>0`$ there is $`c=c(k,\tau)>0`$ such that for all sufficiently large primes and functions $`0\le f_i\le1`$,

```math
\min_i \mathbb E f_i\ge\tau,\quad \sum_i(1-\mathbb E f_i)\le2-\tau
  \quad\Longrightarrow\quad
\mathbb E_{x,y}\prod_i f_i(L_i(x,y))\ge c. \tag{2}
```

Step 2 [uses 1 setup]. Choose the first two forms as axes. Write $`A,B`$ for their nonempty missing sets and $`a,b`$ for the sizes. The product of all remaining line equations vanishes on $`A\times B`$. Its leading homogeneous part, up to a scalar, is $`Y^m P(X/Y)`$ with

```math
P(T)=\prod_{i=1}^h(1+c_iT)^{e_i},\quad h=k-2,\quad m=\sum e_i,\quad e_i=|S_{i+2}|<p,
```

where the $`c_i`$ are nonzero and distinct. Its coefficient $`P_j`$ must vanish whenever $`0\le j<a`$ and $`0\le m-j<b`$. Indeed, reduce separately modulo the two monic polynomials with roots $`A,B`$. The remainder vanishes identically by interpolation, and reduction does not affect these top coefficients.

Step 3 [uses 2]. Failure of (1) gives $`a+b\ge m+h+1`$, hence $`m\le2p-h-1`$. If $`a>m`$ or $`b>m`$ an endpoint coefficient is already impossible. Otherwise at least $`h`$ consecutive coefficients vanish inside $`[\max(0,m-p+1),\min(m,p-1)]`$. Put $`Q=\prod(1+c_iT)`$. Then $`QP'=RP`$ with $`\deg R\le h-1`$ and $`R_{h-1}=mQ_h`$. At $`T^{j-1}`$ this gives a recurrence with extreme coefficients $`j`$ on $`P_j`$ and $`(j-h-m)Q_h`$ on $`P_{j-h}`$. The zeros propagate across the displayed interval since a new index $`j`$ going forward has $`0<j<p`$ and a new index $`i`$ going back has $`0<m-i<p`$. This contradicts $`P_0=1`$ if $`m<p`$.

Step 4 [uses 3]. For $`m\ge p`$ write $`P=G+T^p U`$, with degrees at most $`m-p<p`$. At each root $`\alpha=-1/c_i`$ of multiplicity $`e_i>0`$, $`G+\alpha U`$ vanishes to order at least $`e_i`$. Thus $`G'U-GU'`$ has at least $`m-h`$ zeros counted with multiplicity, strictly more than $`2(m-p)-1`$. Hence $`G/U`$ is constant since both degrees are below $`p`$ (cancel the gcd before differentiating). This forces a root of multiplicity at least $`p`$, impossible. This proves (1).

Step 5 [uses 1–4]. To prove (2), replace $`f_i`$ by the indicators $`B_i`$ of $`f_i\ge\tau/(4k)`$. A vanishing sequence of joint averages would give $`o(p^2)`$ simultaneous incidences $`L_i\in B_i`$. Use $`k`$ vertex classes $`\mathbb F_p`$, with variables $`t_j`$ and $`v_j`$ a nonzero vector in $`\ker L_j`$. Put the edge missing class $`i`$ when $`L_i(\sum t_jv_j)\in B_i`$. There are $`o(p^k)`$ complete tuples since each plane point has exactly $`p^{k-2}`$ preimages.

Step 6 [uses 5]. By [hypergraph removal, Theorem 8.1](https://arxiv.org/pdf/math/0602037#page=25) delete $`o(p^{k-1})`$ edges to remove all complete tuples. This is the complete $`(k-1)`$-uniform hypergraph on $`k`$ vertices, so all its embeddings are transversal. From each $`B_i`$ remove residues with at least $`p^{k-2}/k`$ deleted edges. This costs $`o(p)`$ residues. Any remaining simultaneous point has $`p^{k-2}`$ preimages, each deleted edge accounting for at most one since the absent variable is determined by the point. Hence no simultaneous point remains. All $`B_i`$ still have positive size and their complements have total size $`\le(2-\tau+\tau/4+o(1))p`$, contradicting (1).

Step 7 [checks]. The oracle finite_pencils verifies 21,207 leading polynomials (12,501 crossing degree $`p`$), 90,005 admissible critical boxes and 31,602 small partial-line covers, with 3,694 equality cases. cyclic_joining checks 17,459 preimages, 83 plane fibers and 86,616 edge identities.
