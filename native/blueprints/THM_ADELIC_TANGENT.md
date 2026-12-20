# THM_ADELIC_TANGENT

[THM_ADELIC_TANGENT](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses THM_ADELIC_ATLAS].** For every zero-miss chart at $`[-1,1]\times K`$, every $`A,\eta>0`$ and all sufficiently small $`X>0`$,

```math
\inf_{b\in\mathbb N,\ b\le X^{-A}}
  \frac bX\int_{(0,X]\times bK} f(x,J)\,dx\,dJ\ \ge\ X^\eta.
```

The cutoff is uniform over any family of these charts with uniformly tight measures $`f\,dx\,dJ`$ on $`A_+`$. This asserts thickness simultaneously in polynomially shrinking real and divisibility windows. It allows arbitrarily many primes in $`b`$.
2. **Step 2 [uses LEM_ADELIC_SIEVE].** Let $`T\to\infty`$, $`0<\lambda\le1`$, $`0<\ell<h`$ fixed, and $`s`$ uniform in log on $`[e^{-hT},e^{-\ell T}]`$. For any $`x>0`$, $`1\le d_0\le e^{AT}`$ and $`R=(s+2s^\lambda x)/d_0`$, the sieve strengthens to

```math
\mathbb E_{s,G}\left[\frac{G}{R\varphi(m)}C_m(mR/G)\right]\ll_{\ell,h,A,\lambda}1
```

uniformly in $`m`$ and every sieve gcd law independent of $`s`$. If $`\log m>4(h+A)T`$ then $`R\ge m^{-1/4}`$ and Sieve Step 3 still applies since $`1\le mR/G<\tau(m)^2`$ implies $`G\ge\sqrt m`$ for large $`m`$. Otherwise at fixed $`G`$ this exceptional range of $`\log s`$ has length $`\le2\log\tau(m)/\lambda`$, since $`d\log R/d\log s\ge\lambda`$. Its trivial cost $`m/\varphi(m)`$ times this length is $`O(\log(2m)/\lambda)`$ as in Sieve Step 3. Divide by $`(h-\ell)T`$.
3. **Step 3 [uses LEM_ADELIC_ROW].** Under this log sampling, take $`a`$ uniform on $`[s^\lambda,2s^\lambda]`$. In the primitive finite first column condition on $`\alpha\in bK`$ and on $`\gamma`$ a unit through $`P>b`$, leaving $`P`$ free to grow. Let $`z=\alpha/b`$. Given the valuations $`D_p`$ of $`\gamma`$, the coordinates of $`z`$ are independent Haar on $`\mathbb Z_p`$ if $`D_p=0`$ and uniform units otherwise. Use a cutoff $`\mathcal G=\{\sum_{p\mid z}1/p\le C\}`$, losing probability $`O(1/C)`$.
4. **Step 4 [uses 2–3].** The row mean satisfies $`\mathbb E[1_{\mathcal G}M]=o_C(1)`$ uniformly in $`b\le e^{AT}`$ and $`P>b`$. To see this, fix $`x,J`$ and $`(D_p)`$. With $`t_p`$ as in Row, let

```math
m_0=\prod_p p^{(-t_p)_+},\qquad d=\prod_p p^{\min(\nu_p(b),(t_p)_+)},\qquad
m=m_0\!\!\prod_{0\le t_p<\nu_p(b)}p,\qquad d_0=d\,m/m_0.
```

Then $`d_0\mid b`$ and $`\Delta=d_0G/m`$, where $`G`$ has the sieve gcd law for $`z`$ with exponents $`(t_p-\nu_p(b))_+`$ at $`D_p=0`$, zero elsewhere. Finiteness holds for Haar-a.e. $`J`$ as in Row. Every prime dividing $`m`$ is in $`U`$ and every other prime of $`U`$ divides $`z`$. Thus on $`\mathcal G`$, $`\xi_U^{-1}\ll_C m/\varphi(m)`$. All admissible $`k`$ are coprime to $`m`$, with $`0<|k|\le mR/G`$. Each window has probability in $`a`$ at most $`\min(1,2s^{1-\lambda}/x)`$. Since

```math
\frac{d_0R}s\min(1,2s^{1-\lambda}/x)\le5,
```

Step 2 bounds the expected row kernel on $`\mathcal G`$ by $`O_C(1)`$. On every compact horizontal aperture it is identically zero for large $`T`$, because $`\Delta\ge1/\operatorname{den}(J)`$ and $`s+2s^\lambda x\to0`$ uniformly there. Use tightness.
5. **Step 5 [uses 3–4, THM_ADELIC_FAREY Step 3].** At fixed $`T,b`$ send $`P\to\infty`$. As in Farey Step 3 the probability of a nonintegral central hit tends to zero. Explicitly $`q=j/r`$ reduced, $`r>1`$ requires $`r>P`$, $`\gamma\in rK`$ and $`\operatorname{den}(q\alpha)=r`$. The measure of $`\alpha`$ with this eligibility is at most $`O(b/r)`$ times Haar since $`\alpha\in bK`$, and the log-$`s`$ density is bounded at fixed $`T`$. Sum the horizontal integrals by $`j\le e^{h\lambda T}r`$. Also $`z`$ tends to Haar in total variation since primitivity beyond $`P`$ costs $`O(\sum_{p>P}p^{-2})`$. By coverage and Step 4, then letting $`C`$ grow after $`T`$,

```math
\mathbb E_{s,z}\pi_{(s,bz)}
\{\exists j\in\mathbb N,\ j\le s^{-\lambda},\ b_j=1\}=1-o(1),
```

where $`z`$ is Haar and $`b_j`$ denotes the membership bit. Uniformity holds as in Step 4 since the cutoff $`P`$ has been removed at fixed $`T`$.
6. **Step 6 [uses 5].** Put $`X=e^{-T}`$, $`h=1+\eta/2`$, $`\ell=1+\eta/4`$ and $`\lambda=\eta/(8h)`$. Every eligible $`j`$ is at most $`X^{-\eta/8}`$ and $`js\le X`$. By the membership means, for each such index its integrated contribution before division by $`(h-\ell)T`$ is at most

```math
\int_{X^h}^{X^\ell}\int_K f(js,jbz)\,dz\,\frac{ds}{s}
\ \le\ bX^{-h}\int_{(0,X]\times bK} f(x,J)\,dx\,dJ
```

by the change $`x=js,J=jbz`$, since $`x\ge jX^h`$. Sum over $`j`$ and use $`h+\eta/8<1+\eta`$, proving Step 1.
