# Bounding the arithmetic loss

[Main results and proof index](README.md)

Use the notation of [the main argument](README.md). Fix a closed thousandth strip $`J_0\le J\le J_1`$. Define

```math
A=\max(.151,\min(.190,.13+1.8J_1)),\quad
P=10^{12},\quad H=10^{13},\quad Q_0=10^6,\quad T=10^{10}.
```

## 1. Divisibility

At prime $`p`$ and positive level $`j`$ put $`q_{pj}=N^{-1}\#\{u\in R:p^j\mid u\}`$. Use $`q_p=q_{p1}`$. We have the uniform bounds, for sufficiently large $`N`$,

```math
\begin{array}{rl}
  q_2,q_3,q_5,q_7 &\le .299,.260,.225,.206\quad\text{respectively},\\
  q_p &\le a(p),\quad p\ge11,\\
  q_{pj}&\le .149,\quad j\ge10^5.
\end{array}
```

Apply all prime bounds on the full list before the deletion in §1 of the main argument. In the first line use [the weighted shifts](../gain70/shifts/README.md) of the 7 percent proof with $`\tau=0`$, $`b=.086`$, $`\eta=.071`$, the whole interval $`0\le J\le\eta`$ and with $`\sigma=1`$ in the exceptional-pair cost throughout. Its scalar test yields the asserted bounds for the mass of all speeds divisible by $`p^{e_p+1}`$. The verified pair kernels and correction inequalities there are independent of $`\eta,b`$, and the error bounds hold here with $`\mu<1.08`$ and missed measure eventually below $`10^{-16}`$. The call `_joint(p, 0, eta, eta, b, False, 0)` in [the earlier scalar implementation](../gain70/shifts/lifts.py) checks all remaining vertex inequalities with the new rational parameters. The bounds in millionths are $`298157,259767,224935,205792`$ in order. In particular each nonmultiple mass before deletion is at least $`\mu-.299`$ for the first prime, and the weaker lower bound $`.414`$ used below follows for every prime from the same concavity dichotomy as in (10) of the 5.5 percent proof.

For $`a(p)`$ apply (10) of gain55 at the next prime power. Use $`q`$ for the mass of all multiples and $`a=\mu-q`$. Thus $`q\le\eta+b+1/p`$ and

```math
a-\frac p{p-1}a^2 \le\eta+o(1).
```

Also use the argument giving (P2) in [the prime chapter](../gain70/caps.md) of the 7 percent proof with the same substitution for $`\eta`$ but the direct upper bound in (10). Write $`T_0=C-D`$ there and $`b_p=p/(p-1)`$.
Then $`T_0\le\eta-J+o(1)`$, and

```math
q-(q-\eta)^2-\frac{a^2}{p-1}+D-2T_0+R_0\le2J+o(1).
```

If $`q>0`$ then $`R_0\ge b_pM_0^2/q-M_0/(p-1)`$ and $`M_0\ge T_0-D`$ by (12). Hence

```math
D+R_0\ge T_0+b_p(M_0^2/q-M_0)\ge T_0-b_pq/4.
```

We obtain the additional bound

```math
(1-b_p/4)q-(q-\eta)^2-\frac{a^2}{p-1}\le\eta+J_1+o(1).
```

The function `roots` in [the check](check_bounds.py) first takes an upper approximation $`q_*`$ of the smaller root for the first constraint. It tests strict failure at $`q_*`$ and the upper end of the interval. Then if $`q_*`$ violates the second constraint it applies the same smaller-root calculation there, giving $`a(p)`$, otherwise use $`a(p)=q_*`$. Each bound beyond a root is justified by concavity on the indicated subinterval. The strict tests hold simultaneously at all relevant primes through $`Q_0`$. At larger primes the same upper bound $`a(Q_0)`$ works since both left sides are nondecreasing in $`p`$ for fixed $`q`$. Strict failures absorb the uniform errors. The check gives $`a(p)<.99 A`$ for $`p\ge101`$, and $`a(Q_0)<.8A`$.

For the last line average (8) and (10) of gain55 over levels $`e_p+1,\ldots,e_p+j`$. For each fixed pair of speeds in that shifted overlap, the exponent $`i`$ above both valuations increases by one at each participating level. In the notation of (8) the normalized overlap is zero for $`p^i(x+y)/2\le1`$ and otherwise has excess above one at most $`8/(p^i(x+y))`$.
Indeed in the layer integral the number of units differs by at most two from its main term, and the integration length is $`\min(x,y)`$. The excess summed over all levels costs at most eight. Writing $`a_i`$ for the nonmultiple masses gives

```math
\frac1j\sum_{i=1}^j a_i(1-a_i)\le\eta+o(1)+8\mu^2/j.
```

Since $`.414\le a_i\le a_j`$, concavity requires $`a_j\ge\mu-.149`$ when $`j\ge10^5`$.

## 2. An entropy estimate

Truncate at $`p^j\le D_N`$ as in the main argument. Set $`L_u=\log_+(u/(NT))`$. For $`t\ge H`$ restrict the regular speeds to $`L_u\le t`$, with masses $`q_{pj}(t)`$ defined by the same restriction. We claim

```math
\sum_{p,j}q_{pj}(t)^2\log p
  \le (1.0001)A\,\frac1N\sum_{u:L_u\le t}L_u +10^8. \tag{8}
```

All sums over labels in this chapter are on $`R`$ or subsets thereof.

Let $`m>0`$ be the restricted mass. Write $`D_p`$ for relative entropy of the induced probability distribution of the truncated valuation against the corresponding truncation of the geometric law $`\nu_p(k)=(1-1/p)p^{-k}`$. Then

```math
m\sum_p D_p\le \frac1N\sum_{u:L_u\le t}\left(\log\frac{T\,10^4}{m}+1.0001 L_u\right)+1.
```

Indeed lift each label to its residue modulo $`M`$ with mass spread uniformly over $`[u/N,(u+M)/N]`$. Its density before normalizing is at most one relative to uniform residues times Lebesgue measure. Compare to the product probability using real density $`10^{-4}T^{-1}(1+x/T)^{-1.0001}`$. The real contribution uses $`\log(1+x/T)\le L_u+\log2+o(1)`$ on the interval for each label, with $`1.0001\mu\log 2<1`$. Relative entropy against the product measure dominates the sum of the marginal relative entropies of the truncated valuations by nonnegative mutual information. The reference valuations are independent by the Chinese remainder theorem.

Put $`\Gamma=1/A`$. At $`p\le10^8`$ use the Gibbs bound $`E f-D\le\log E_{\nu_p}\exp f`$ for probability expectations at the prime. For $`p\ge101`$ use $`q_{pj}(t)^2\le.99 A q_{pj}(t)`$ and take $`f(k)=.99 k\log p`$ on the truncated variable. For $`p<101`$ first discard the levels below $`10^5`$ at their trivial cost and use the same bound for the rest since $`.149<.99 A`$. The local exponential moment is at most $`(1-p^{-.01})^{-1}`$, with logarithm below five.

For $`p>10^8`$ put $`q=q_{p}(t)`$. Splitting the relative entropy at positive valuation and using Gibbs on the conditional geometric tail with coefficient $`\Gamma q\log p`$ gives

```math
\Gamma\log p\sum_jq_{pj}(t)^2-mD_p
  \le \Gamma q^2\log p+q\log\frac{1-1/p}{1-p^{\Gamma q-1}}-
  \left(q\log\frac{pq}m+(m-q)\log\frac{m-q}{m(1-1/p)}\right).
```

The parenthesis is nonnegative and at least $`q(\log(pq/m)-1)`$. If $`q\le p^{-2/3}`$ use the former to bound the right side by $`30p^{-4/3}\log p`$ using $`p^{\Gamma q}\le2`$ and $`\Gamma<7`$. Otherwise the bound is nonpositive by convexity of $`\Gamma q\log p-\log q`$ on $`[p^{-2/3},.8A]`$. At either endpoint the expression is at most $`\log p-1-\log\mu-.03`$, and the log ratio is below $`.03`$.

Summing gives (8). Indeed at most $`5.1\cdot10^7`$ primes occur through $`10^8`$ by parity, each costing at most $`5\mu A`$. The discarded levels at the 25 primes through 100 cost at most $`25\cdot10^5\mu^2\log 100`$, and the large-prime tail is below 1000 by an integral.

## 3. Paying for close pairs

Call a pair near if $`\max(u,v)\le NTg`$, $`g=(u,v)`$. A pair with $`g>D_N`$ has zero actual kernel since the reduced arguments are at most $`W/D_N=o(1)`$, so we may also charge such pairs as far. In applying the main argument take this convention for $`E`$. Set $`L=\max(L_u,L_v)`$ and write $`g_*`$ for the common divisor on the truncated valuations. Put $`\alpha=.165`$. The contribution to $`E`$ before normalization is at most

```math
\sum_{\substack{2<p\le P\\p\mid g}}\frac1p+
  (1+\alpha)\frac{\log g_*}{\max(H,L)}
  -\alpha\frac{L}{\max(H,L)}.
```

Indeed for a near pair $`\log g_*=\log g\ge L`$. The contribution of primes above $`P`$ is at most $`\min(1,\log g/(P\log P))`$, dominated by the ratio involving $`\log g_*`$ since $`P\log P>H`$. The far value is $`-\alpha`$.

Sum over ordered pairs, dividing by $`N^2`$. For the middle term use (8) integrated against $`dt/t^2`$ on $`[H,\infty)`$. For the final term bound $`\min(1,L/H)`$ below by $`\min(1,L_u/H)`$. Consequently

```math
E_*(J,r)=U+r\big((1+\alpha)1.0001 A-\alpha r\big)_+
```

works with

```math
U=\frac{.260^2}3+\frac{.225^2}5+\frac{.206^2}7+
  \sum_{11\le p\le Q_0}\frac{a(p)^2}p+1.08a(Q_0)^2+.0001.
```

Here $`\sum_{Q_0<p\le P}1/p\le1.4(\log 2+1/\log Q_0)<1.08`$ by partial summation from $`\theta(t)=\sum_{p\le t}\log p\le1.4t`$ on this range. To see the latter use $`\theta(t)-\theta(t/2)\le(t+2)\log2+\log t`$ by the central binomial coefficient at $`\lceil t/2\rceil`$. Sum dyadic intervals down to two and use $`\log t\le28`$ and $`t\ge10^6`$.

The [final check](check_bounds.py) rounds up the finite sum. It substitutes the lower endpoint of the strip in the negative $`J`$ term and maximizes the two resulting concave quadratics over $`0\le z\le .172`$.
