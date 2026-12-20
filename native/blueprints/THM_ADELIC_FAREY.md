# THM_ADELIC_FAREY

[THM_ADELIC_FAREY](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses LEM_ADELIC_ROW].** Suppose a positive-mass chart in the Atlas has zero miss probability at $`[-1,1]\times K`$. In the row formula one may prescribe **all** first-column valuations by any two coprime positive integers $`c,g`$:

```math
E_p=\nu_p(c),\qquad D_p=\nu_p(g)
  \quad\Longrightarrow\quad M(s,a;E,D)\ge1
  \quad\text{for a.e. }s>0,\ a>g.
```

Here $`M`$ depends only on the displayed valuations. For $`c=g=1`$, let $`f_d(x)=\int_{\operatorname{den}(J)=d}f(x,J)\,dJ`$ where $`\operatorname{den}(J)`$ is the least positive denominator with $`\operatorname{den}(J)J\in K`$. Then

```math
\sum_{d\ge1}\int_0^\infty \frac{f_d(x)}{\varphi(d)}
\sum_{\substack{k\ne0\$k,d)=1}}1_{\{|ax-k/d|\le s\}}\,dx\ \ge s.
```

All denominators contribute, with the exact reduced-fraction weights. No moment beyond $`\int f<\infty`$ is required.
2. **Step 2 [uses 1, LEM_ADELIC_ROW].** For $`cg<B<P`$ fix $`E_p=\nu_p(c)`$ through $`B`$ and $`D_p=\nu_p(g)`$ through $`P`$ in the primitive first column, leaving the other coordinates random. Restrict further to $`\sum_{p>B,p\mid\alpha}1/p\le1/4`$. This last restriction has conditional probability tending to one uniformly in $`P`$ by the tail of $`\sum_p p^{-2}`$. Use a fixed rectangle of $`s,a`$ compactly inside $`s>0,a>g`$.
3. **Step 3 [uses 2].** At fixed $`B`$ the probability of any central hit on this rectangle tends to zero in integral as $`P\to\infty`$. Indeed a central $`q=b/d`$ in reduced form requires $`0<q<1/g`$ and $`d\mid\gamma`$, so $`d`$ has a prime above $`P`$. Its horizontal index $`q\alpha`$ has exact denominator $`d`$ by primitivity. The conditional marginal measure of $`\alpha`$ with $`d\mid\gamma`$ is dominated by $`O_{B,c,g}(1/d)`$ times Haar on $`K`$. Through $`B`$ the density loss is bounded for fixed $`B`$. Between $`B`$ and $`P`$ the units of $`\gamma`$ leave $`\alpha`$ Haar before the last restriction. Beyond $`P`$ the primitive conditioning costs at most $`\zeta(2)`$, and $`d\mid\gamma`$ costs at most $`g/d`$ overall. Thus the integrated contribution of $`q`$ is at most

```math
\frac{O_{B,c,g}(1)}d\int_{\operatorname{den}(J)=d} f(x,J)\,dx\,dJ
```

by the modulus-one substitution $`(s,\alpha)\mapsto(qs,q\alpha)`$. Sum over at most $`d`$ numerators and use integrability. Let $`B\to\infty`$ and choose $`P(B)`$ so large that this cost tends to zero. The two cutoffs avoid assuming uniform densities for simultaneous unit restrictions on $`\alpha`$. Row Step 2 implies that the integrated expected $`M`$ is at least the rectangle area minus $`o(1)`$.
4. **Step 4 [uses 2, LEM_ADELIC_SIEVE].** Given $`(D_p)`$, put $`h_p=\nu_p(J)`$, $`t_p=D_p+h_p`$, $`m=\prod_p p^{(-t_p)_+}`$. The row spacing is $`\Delta=d_0G/m`$ with $`d_0=\prod_{p\le B}p^{\max(0,\min(E_p,t_p))}`$ dividing $`c`$. Before the last restriction, $`G`$ is the random gcd in Sieve Step 1 with exponents $`(t_p)_+`$ at $`p>B`$ with $`D_p=0`$, zero elsewhere. Indeed $`\alpha_p`$ is Haar when $`D_p=0`$, a unit otherwise. These products are almost surely finite for Haar-a.e. $`J`$. The last restriction costs at most two in conditional expectations also given $`(D_p)`$, by the same reciprocal-sum estimate. On it $`\xi_U^{-1}\ll_c m/\varphi(m)`$, since $`U`$ is contained in the union of primes dividing $`m`$ or $`\alpha`$ and contains all primes dividing $`m`$.
5. **Step 5 [uses 3–4].** Let $`a\le A`$ on the rectangle. In the row integral a contributing $`k`$ satisfies $`0<|k|\le (Ax+s)m/(d_0G)`$ and $`(k,m)=1`$. Its admissible $`a`$-interval has length at most $`\min(A,2s/x)`$. By Step 4 and the sieve with $`R=(Ax+s)/d_0`$ bounded below, the expected kernel integrated over $`a`$, including $`1/s`$, is at most

```math
O_{c,\mathrm{rectangle}}(1)\,s^{-1}(Ax+s)\min(A,2s/x)=O_{c,\mathrm{rectangle}}(1).
```

This dominates against $`f`$ even in the simultaneous horizontal and denominator tails.
6. **Step 6 [uses 4–5].** For fixed $`x`$ and Haar-typical $`J`$, $`m`$ eventually equals the prescribed value and $`d_0`$ stabilizes. We have $`\Pr(G>1)\ll\sum_{p>B,h_p>0}1/p\to0`$, and $`\xi_U`$ tends in probability to the prescribed value by the same first-moment estimate for tail divisors of $`\alpha`$ as in Step 2. The summed kernel at this $`x,J`$ is bounded independently of $`B,P`$ since $`\Delta\ge1/\operatorname{den}(J)`$, only $`\Delta\le Ax+s`$ contributes and $`\xi_U^{-1}\ll_c\operatorname{den}(J)`$. Thus the expected kernel converges to the prescribed one. Pass under the rectangle integral by Step 5. The lower bound in Step 3 on every such rectangle proves Step 1 by differentiation.
