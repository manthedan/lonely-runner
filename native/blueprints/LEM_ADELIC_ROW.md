# LEM_ADELIC_ROW

[LEM_ADELIC_ROW](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses THM_ADELIC_ATLAS].** In one chart write $`f`$ for its horizontal density, $`\pi`$ for its array law and $`P`$ for its probability of missing $`[-1,1]\times K`$. Unfold along an ordinary primitive column with entries

```math
(s,a)\in(0,\infty)^2,\qquad(\alpha,\gamma)\in K^2.
```

The expected sum over such columns has base measure $`ds\,da/\zeta(2)`$ times Haar probability on primitive pairs $`(\alpha,\gamma)`$, i.e. Haar on $`K^2`$ conditioned on $`\min(E_p,D_p)=0`$ at every prime, with $`E_p=\nu_p(\alpha)`$ and $`D_p=\nu_p(\gamma)`$. Conditional on these data the second column is

```math
(u,(1+a u)/s),\qquad(\beta,\delta)+h(\alpha,\gamma),\quad \alpha\delta-\beta\gamma=1,
```

for any fixed integral completion, with $`(u/s,h)`$ uniform in $`[0,1)\times K`$. Indeed a unique real completion lies in this strip modulo adding integral first columns. [Grid Lines (3)](../../archive/legacy/grid-lines/pairs.md#2-a-frame-calculation) gives $`ds\,da\,du/s`$ on unfolded frames times the coprime density $`\prod_p(1-p^{-2})`$ at level one, with uniform determinant-one completions at every finite level. First work on compact patches and sum with multiplicity.
2. **Step 2 [uses 1, OBJ_ADELIC_ROW].** Given $`s,a,\alpha,(D_p)`$ let

```math
L=\pi_{(s,\alpha)}\{b_q=0\ \forall q\in\mathbb Q,\ 0<qa\le1,\ q\gamma\in K\}.
```

Here $`b_q`$ is membership at rational multiple $`q`$. The test of $`q\gamma`$ uses only $`(D_p)`$. Define $`M`$ as the mean number of hit letters on all other lines given these data. Pairwise conditional line independence gives conditional chart miss probability at least $`L(1-M)_+`$ by the union bound, also for countable tests. Thus for any Borel region $`B\subset(0,\infty)^2`$ with $`|\det(v,w)|<1`$ for all $`v,w\in B`$,

```math
P\ \ge\ \frac1{\zeta(2)}\int_B\mathbb E_{\alpha,\gamma}[L(1-M)_+]\,ds\,da.
```

At most one primitive column is there by integrality and positivity. In particular $`P=0`$ implies $`L>0\Rightarrow M\ge1`$ almost everywhere, by countably many small boxes.
3. **Step 3 [uses 1–2].** For $`J\in\mathbb A_f`$ put $`t_p=D_p+\nu_p(J)`$ and

```math
\Delta=\prod_p p^{\min(E_p,t_p)},\qquad U=\{p:E_p>t_p\},\qquad \xi_U=\prod_{p\in U}(1-1/p).
```

Almost surely in the columns for Haar-a.e. $`J`$, $`\Delta`$ is positive rational and $`\xi_U>0`$. Outside finitely many denominator primes, positive exponents require both $`\alpha,J`$ divisible by $`p`$, and $`\sum_{p\mid\alpha}1/p<\infty`$ almost surely. The row formula is

```math
M=\frac1s\int_{A_+} f(x,J)\frac{\Delta}{\xi_U}
\sum_{\substack{k\in\mathbb Z\setminus\{0\}\\p\nmid k\ (p\in U)}}1_{\{|ax-\Delta k|\le s\}}\,dx\,dJ.
```

4. **Step 4 [uses 1,3].** Take $`m`$ times the first column minus $`q`$ times the second, $`m\in\mathbb Q`$, $`q\in\mathbb Q^\times`$. For fixed $`q`$ average the sum over $`m`$. The image of $`(u/s,h)`$ is Haar on $`\mathcal A/\mathbb Q`$ since $`[0,1)\times K`$ is a fundamental region. Multiplication by $`-q`$ is an automorphism. Adding $`m`$ and summing unfolds to Haar on $`\mathcal A`$. Writing the resulting variables as $`(x/s,t)`$ gives $`dx\,dt/s`$ with vertical constraints

```math
|ax-q|\le s,\qquad t\gamma-q\delta\in K,\qquad J=t\alpha-q\beta.
```

Here $`x>0`$, and the membership mean at $`(x,J)`$ is $`f(x,J)`$ by the array law.
5. **Step 5 [uses 4].** At $`p`$ the change to $`J`$ gives density $`p^{E_p}1_{\gamma J-q\in p^{E_p}\mathbb Z_p}`$. Average over the unit part of $`\gamma`$ holding $`D_p`$ fixed. For $`E_p\le t_p`$ the result is $`p^{E_p}1_{\nu_p(q)\ge E_p}`$. Otherwise it is $`p^{t_p}(1-1/p)^{-1}1_{\nu_p(q)=t_p}`$ by counting units. This product calculation is valid on each gate $`J\in d^{-1}K`$. Outside primes dividing $`d`$ or the numerator or denominator of $`q`$, integrality of the two output coordinates is equivalent to $`t\in\mathbb Z_p`$ by unimodularity. The averaged local density there is one unless $`p\mid\alpha`$, in which case it is normalized restriction to units. The product converges in total variation by the reciprocal-sum bound in Step 3. Hence the surviving $`q`$ are exactly $`\Delta k`$ in Step 3 with common density $`\Delta/\xi_U`$. Exhaust gates and sum by Tonelli. When $`f`$ is supported on $`J\in K`$ this recovers [Diagonal Frames (1)](../../archive/legacy/diagonal-frames/transversal.md#1-setup).
6. **Step 6 [uses 2, THM_ADELIC_ATLAS].** The full limiting miss probability is at least

```math
(1-\kappa_0\{\text{meeting }[-1,1]\times K\})_+
  \prod_i\max\{1-2\sigma_i,\ \sup_{B}\zeta(2)^{-1}\!\int_B\mathbb E[L_i(1-M_i)_+]\,ds\,da\}.
```

Use the conditional first moment of the remainder on simultaneous chart misses, independence between charts and the bare chart mean $`2\sigma_i`$. Since $`\sum_i\sigma_i\le1`$, the product is positive if each chart bound is positive.
