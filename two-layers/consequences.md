# Restrictions on the two step ratios

[Main results and proof index](README.md)

Keep the [hypotheses and conclusions on $`Y`$](projection.md#1-the-stronger-lower-range), with constants small enough for [the repeated test](matching.md#1-statement-and-limiting-setup). For a fixed group $`i`$ write $`j`$ for the other one and use

```math
M_i=L/s_i,\qquad V_i=B_i/B_1,\qquad
e_i(v)=\gcd(q_j(v),M_i),\qquad
u_1(v)=1,\quad u_2(v)=U(v).
```

Here $`V_i`$ is a number. In particular $`M_1=s_2/\gcd(s_1,s_2)`$ and $`M_2=s_1/\gcd(s_1,s_2)`$.

We can use one test on either group. Write $`r=2`$ when group $`i`$ qualifies for the repeated test and $`r=1`$ otherwise. The conclusions below with $`r=2`$ apply on any subsequence qualifying for it.

## 1. A single prime

For every prime $`p`$, eventually uniformly in $`p`$,

```math
\frac{M_i}{p^{\nu_p(M_i)}}\,V_i> R^{1/4}. \tag{1}
```

Thus $`s_2/\gcd(s_1,s_2)`$ cannot be a prime power times an integer at most $`R^{1/4}`$. This applies even if the heights of the two groups differ by a large factor.

To see this, uniformly on $`Y`$,

```math
q_j(v):e_i(v)\lesssim1,\qquad
u_i(v)\lesssim V_i,\qquad
e_i(v)u_i(v)\lesssim N^2/R. \tag{2}
```

Indeed $`q_j(v)`$ divides $`M_i g_0/\gcd(g_0,v)`$, where $`g_0=\gcd(s_1,s_2)`$, and $`g_0/\gcd(g_0,v)\lesssim1`$ by the product and numerator conditions of [the lower range](projection.md#1-the-stronger-lower-range). The second estimate uses $`v\lesssim B_2`$ and the last one uses both lower bounds in (1) there.

Suppose (1) fails. Use $`T=V_i`$ and $`a=(M_i/p^{\nu_p(M_i)})p^h`$ with $`h`$ the largest nonnegative integer satisfying $`p^h\le N^2 R^{-3/4}`$. Then $`aT\le N^2R^{-1/2}`$ and every $`e_i(v)`$ divides $`a`$ by (2). Hence on $`Y`$,

```math
\max(q_j(v):a,u_i(v)/T)\lesssim1.
```

This contradicts the test on group $`i`$ for $`\epsilon=1/2`$. Use any allowed parameters on the other group.

## 2. More than two factors

Suppose $`B_i/s_i\le N R^{1/10}`$. This includes groups on grids of length at most $`N R^{o(1)}`$ at the given step. For any set $`\mathcal P`$ of at most $`r`$ primes we have, uniformly for large $`N`$,

```math
\left(\frac{M_i}{\prod_{p\in\mathcal P} p^{\nu_p(M_i)}}\right)
V_i> R^{1/4}. \tag{3}
```

If $`i=2`$ and $`|\mathcal P|<r`$, (3) holds even with the factor $`V_i`$ deleted. In particular when $`i=1`$ qualifies for two tests, $`s_2/\gcd(s_1,s_2)`$ cannot be a product of two prime powers times an integer at most $`R^{1/4}`$.

In fact $`M_i V_i\lesssim N^2R^{1/10}`$ by $`L\asymp NB_1`$. We can suppose $`M_i V_i>N^2R^{-1/8}`$, since otherwise $`a=M_i,T=V_i`$ covers all of $`Y`$ as in §1. For $`v\in Y`$,

```math
\frac{M_i}{e_i(v)}\frac{V_i}{u_i(v)}
\gtrsim R^{7/8}
```

by (2). Select the factors $`p^{\nu_p(M_i/e_i(v))}`$ for $`p\in\mathcal P`$, and also $`V_i/u_i(v)`$ if deleting $`V_i`$ in (3). Each selected factor has a test with $`\epsilon=1/8`$ covering all labels where that factor is at least $`R^{1/4}`$. For a prime take $`a=M_i/p^h`$ with $`h`$ minimal for $`p^h\ge R^{1/4}`$ and put $`T=V_i`$, omitting the test if $`p^h\nmid M_i`$. For the real factor take $`a=M_i,T=V_i/R^{1/4}`$, omitting the test if $`T<1`$. Each test satisfies the size restriction since $`1/4-1/10>1/8`$. On the indicated labels $`e_i(v)\mid a`$ and $`u_i(v)\lesssim T`$, as required.

Thus on length at least $`\lambda`$ all the selected factors are below $`R^{1/4}`$. There are at most two of them. The remaining product is at least $`R^{3/8-o(1)}`$ and is bounded above by the proposed left side of (3), proving both claims.

## 3. Three different grids

There are three integer steps $`g_1,g_2,g_3`$ such that for each step a grid of length $`NR^{o(1)}`$ contains winning length at least $`R^{-o(1)}`$ from $`Y`$, with

```math
\frac{\max(g_a,g_b)}{\gcd(g_a,g_b)}
  \ge R^{c_0/3}\qquad (1\le a<b\le3). \tag{4}
```

Here $`c_0`$ is the constant in the repeated test.

Indeed write $`g(v)=\gcd(L,v)`$. A label $`w\in Y`$ defines the test $`a=q_j(w),T=u_i(w)`$ on either group $`i`$, since $`q_j(w)u_i(w)\lesssim N^2/R`$. Use $`\epsilon=1/2`$. If $`v`$ satisfies the strict inequality for this test then (4) holds for $`g(v),g(w)`$. In fact

```math
q_j(v):q_j(w)=
  \frac{\gcd(s_j,w)}{\gcd(s_j,w,v)}
\ \bigg|\ \frac{g(w)}{\gcd(g(w),g(v))},
  \qquad
  \frac{u_i(v)}{u_i(w)}
  \lesssim\max\left(1,\frac{g(v)}{g(w)}\right),
```

using $`v/g(v),w/g(w)\asymp N`$.

Choose three labels successively, using the repeated test on a qualifying group against all previously chosen labels and filling unused tests arbitrarily. At each step there is at least $`\lambda`$ winning length to choose from. There are only $`R^{o(1)}`$ values of $`g(v)`$. At each step fix a value with winning length at least $`R^{-o(1)}`$ among the available choices and choose a label with that value. Those labels of fixed $`g(v)`$ are in the desired grid by the numerator estimate.
