# A polynomial cutoff on the least permitted prime

[Main results and proof index](README.md)

Let $`V`$ be a set of at most $`N`$ positive integers. Write $`p(S)`$ for the probability that $`\|vt\|>1/N`$ for every $`v\in S`$, with uniform $`t`$ on the circle. Set $`P=p(V)`$, and write

```math
D_v=Q/(Q,v),\qquad u(P)=1/\log(2+1/P)
```

with $`u(0)=0`$.

The main result of this chapter is (3). The coupling lemma and the projection estimate apply without restrictions on the heights or number of scales.

## 1. A coupling for avoiding tests

On a finite product of finite uniform probability spaces let $`B`$ be avoidance of a list of cylinders. Each cylinder specifies membership in given subsets at its tested coordinates. Suppose the union of these subsets in coordinate $`p`$ has mass at most $`\eta_p<1`$. For any event $`U`$ suppose that at each point of $`U`$ there is a certificate, a set $`T`$ of coordinates whose values there guarantee $`U`$, satisfying $`\sum_{p\in T}\eta_p\le\eta<1`$. Then

```math
\Pr(U\mid B)\le \Pr(U)/(1-\eta). \tag{2}
```

Indeed expose $`w`$ sampled conditional on $`B`$ one coordinate at a time in any fixed order. At any feasible history the conditional law $`D_p`$ at the current coordinate is dominated pointwise by the original law $`\nu_p`$ divided by $`1-\eta_p`$. To see this, first impose avoidance of the cylinders not using this coordinate, which does not affect it. The remaining restrictions are guaranteed when its value is outside the designated union. Thus imposing them costs a factor at most $`1/(1-\eta_p)`$.

Generate a second point $`w'`$ alongside $`w`$. In coordinate $`p`$ use an independent coin to copy $`w_p`$ with probability $`1-\eta_p`$, and otherwise draw independently from the residual law
$`(\nu_p-(1-\eta_p)D_p)/\eta_p`$. If $`\eta_p=0`$ simply copy. Given the past of both points the marginal of $`w'_p`$ is $`\nu_p`$, so $`w'`$ has the original product law. Conditional on all of $`w`$ the coins are independent with their original probabilities. If $`w\in U`$, use a certificate chosen from $`w`$ alone. With probability at least $`1-\eta`$ all its coordinates were copied, so $`w'\in U`$. This proves (2), including for unions with different witnessing coordinate sets.

## 2. A rough modulus and its projected counts

Suppose $`G`$ is a positive integer all of whose primes are at least $`Y`$, with $`Y`$ sufficiently large in terms of $`\delta`$. Let at most $`(1-\delta)N/2`$ speeds fail divisibility by $`G`$. Write $`V_0=V\cap G\mathbb Z`$ and call the remaining speeds outsiders. We show

```math
p(V_0)\ll_\delta u(P)+Y^{-1/5}. \tag{3}
```

For $`t=(x+j)/G`$ use $`x`$ uniform on $`[0,1)`$ and $`j`$ independently uniform modulo $`G`$. Put $`d=G/(G,v)`$ for an outsider, so that $`d>1`$. More generally if $`U\mid G`$, write $`t=(u+w)/U`$ and $`v/U=a/b`$ in lowest terms. For fixed $`u`$ the hit is a union of tests

```math
|au-h|\le b/N,\qquad aw\equiv-h\pmod b
  \quad (h\in\mathbb Z).
```

For a real projected center $`z=h/a=c/q`$ in lowest terms this congruence is $`qw+c\equiv0\pmod b`$. Thus all tests at one such center use at most one residue modulo any prime they involve.

For a group of $`n`$ speeds in these coordinates write $`M=2n/N`$. Consider the events at real projected centers $`z`$ that some test there hits. For fixed $`u`$, write $`p_z(u)`$ for their unconditional probabilities over $`w`$. We have

```math
Y_U(u)=\sum_z p_z(u)
  =\mathbb E[X(t)\mid Ut=u],\qquad
\int Y_U\le M, \tag{4}
```

where $`X`$ counts the group's distinct occupied centers. Indeed for fixed $`u,w`$ the successful centers lift to $`(z+w)/U`$ within the original hit radii of $`t`$, and distinct such centers are distinct also modulo one. One may elect the widest original interval at each center within the group. This gives the gcd weights required by [the projection bound](../center-frequency/support.md).

Set

```math
\sigma=Y^{-3/4},\quad \lambda=Y^{-1/2},
  \quad s_Z(d)=\sum_{\substack{p\mid d\\p\ge Z}}1/p.
```

Call an outsider good if $`s_Y(d)\le\sigma`$. Take $`U=G`$ for the good outsiders.
With $`M_0`$ their total mass, put

```math
Z_0(x)=\sum_z\min(\lambda,p_z(x)).
```

Then $`\int Z_0\le M_0`$ and

```math
\operatorname{Var}(Z_0)\ll\lambda^{2/5}.
\tag{5}
```

Here is the projection argument, valid even for denominators $`b>N/2`$. Start with the election of the widest good interval at each original center. Fix $`z=c/q`$ reduced. At the lift $`(z+j)/G`$ a speed with $`v/G=a/b`$ and $`(a,b)=1`$ supplies that exact center if and only if

```math
q\mid a,\qquad qj+c\equiv0\pmod b.
```

For each speed let $`\gamma_v(z)`$ be the proportion of lifts where this happens and it wins. These proportions depend only on $`q`$. Indeed $`qj+c`$ is uniform modulo the lcm of all $`b`$ with $`q\mid a`$, since those $`b`$ are coprime to $`q`$. Moreover

```math
p_z(x)=\sum_v\gamma_v(z)
1_{|x-z|\le G/(Nv)}.
```

The elected width is maximal among all the speeds present at the lift. Thus any active test at that center ensures activity of the elected one.

In order of decreasing radius retain these weights up to total $`\lambda`$, allowing one fractional retention. The resulting contribution at each $`x`$ is precisely $`\min(\lambda,p_z(x))`$. This is again a projection of a weighted election on the original circle. At each original center $`n/v`$ won by $`v`$, multiply its weight by the retention fraction for the reduced denominator of $`Gn/v`$. That denominator is $`a/(a,n)`$, so the new weight still depends only on $`(v,n)`$. This procedure leaves projected weight at most $`\lambda`$ at every real projected center, also on each individual dyadic speed band. Thus (5) follows from [the support estimate with a projected weight bound](../center-frequency/support.md), taking exponent $`2/5`$.

## 3. Avoidance at the good centers

Let $`C\ge1`$, $`C\le Y^{1/5}`$. Let $`F`$ be the event in $`x`$ that all multiples of $`G`$ in the list miss. Restrict $`F`$ to points where the conditional expected **raw** number of good hits is at most $`C`$. Denote this restricted event by $`F'`$ and its measure by $`s`$. Since the raw mean is at most one, we have

```math
p(V_0)\le s+1/C.
```

For $`x\in F'`$ call the good centers with $`p_z(x)>\lambda`$ heavy. There are at most $`K=C/\lambda`$ of them. In the fiber over $`x`$ let $`B`$ require avoiding all active good tests at heavy centers. This forbids cylinders on the prime-power coordinates of $`j`$. At a given prime the union of all coordinate requirements has mass at most $`K/p`$ because each heavy center prescribes at most one residue modulo $`p`$. Thus the hypothesis of (2) holds with $`\eta_p=K/p`$.

At every stage of imposing these tests, the next test has conditional probability at most $`2/d`$ by (2), since $`K s_Y(d)\le K\sigma=o(1)`$. The sum of $`1/d`$ over all active tests here is at most $`C`$. As $`d\ge Y`$, this gives $`\Pr(B\mid x)\ge e^{-4C}`$. Give time $`t`$ the density, with respect to uniform measure,

```math
Z(t)=1_{F'}(x)\,\frac{1_B}{\Pr(B\mid x)}
```

with value zero outside $`F'`$. Its mass is $`s`$, its supremum is at most $`e^{4C}`$, and $`\|Z\|_2\le e^{2C}\sqrt s`$.

Given $`x\in F'`$, the probability under this conditioning of any good outsider hit is at most

```math
R_0 Z_0(x),\qquad R_0=(1-3K\sigma)^{-1}.
```

Heavy centers are excluded. At a light center apply (2) to the union of the active tests, since a single successful test gives a certificate. By (5) the total mass in $`Z`$ of good outsider hits is at most

```math
R_0 M_0 s + O(\sqrt s\,\lambda^{1/5}). \tag{6}
```

The normalization in each fiber is why there is no factor $`e^{2C}`$ on this error.

## 4. Remaining outsiders

Use the prime blocks of [divisor tightness](../tight-divisor/proof.md#4-choosing-coordinates-for-the-other-speeds). Start at $`Y_0=Y`$. Given $`Y_i`$, let $`Y_{i+1}`$ be the first integer above $`Y_i`$ such that

```math
\sigma\le\sum_{Y_i\le p<Y_{i+1}}1/p\le\sigma+1/Y_i.
```

This exists by divergence of the prime reciprocal sum. Also $`Y_{i+1}\ge (1+\sigma/2)Y_i`$ for large $`Y`$, since any interval starting at $`Y_i`$ of length less than $`\sigma Y_i/2`$ has fewer than $`\sigma Y_i`$ integers. Assign each remaining outsider to the last $`i`$ with $`s_{Y_i}(d)>\sigma`$.

For group $`i`$ with $`n_i`$ labels put

```math
S_i=\prod_{p<Y_i}p^{\nu_p(G)},\qquad U_i=G/S_i.
```

At $`U_i`$ every denominator $`b`$ in this group has primes at least $`Y_i`$ and

```math
\sigma< s_{Y_i}(b)=s_Y(b)\le 2\sigma+1/Y_i<3\sigma.
```

For a uniform $`w\bmod U_i`$, if some such $`b\mid w`$ then $`\sum_{p\mid(w,U_i)}1/p>\sigma`$.
The exponential moment satisfies

```math
\mathbb E\exp\left(Y_i\sum_{p\mid(w,U_i)}1/p\right)
  =\prod_{p\mid U_i}\left(1+\frac{e^{Y_i/p}-1}p\right)
  \le\exp\left(2Y_i\sum_{n\ge Y_i}n^{-2}\right)\ll1.
```

Thus the probability of divisibility by any such $`b`$ is $`\ll\exp(-\sigma Y_i)`$. The [support estimate](../center-frequency/support.md) with exponent $`2/5`$ gives

```math
\|Y_{U_i}-\mathbb E Y_{U_i}\|_2
  \ll \sqrt{n_i/N}\,e^{-\sigma Y_i/5},\qquad
\mathbb E Y_{U_i}\le 2n_i/N. \tag{7}
```

At fixed $`u=U_i t\bmod1`$, the quantities $`x`$ and $`j_0=j\bmod S_i`$ are known, with

```math
u=(x+j_0)/S_i,\qquad j=j_0+S_i w.
```

The avoidance event in $`Z`$ imposes remaining tests on $`w`$ with their original bound $`K/p`$ on the union of requirements at every unexposed prime. This follows by discarding inconsistent tests, since the change of variables is a common invertible affine map at each remaining prime. Where the conditional mass of $`Z`$ is positive, its normalized conditional law is precisely product measure conditioned on that remaining avoidance. Apply (2) to the union event at each real projected center of group $`i`$. Equation (4) thus gives the upper bound $`R_0 Y_{U_i}(u)`$ on the conditional hit probability in this group. With $`W_i(u)=\mathbb E[Z\mid U_i t=u]`$, the mass of its hits in $`Z`$ is bounded by

```math
R_0\int W_i Y_{U_i}
  \le R_0 s\,2n_i/N
  +O\left(e^{2C}\sqrt{s n_i/N}\,e^{-\sigma Y_i/5}\right).
```

Since $`Y_i\ge(1+i\sigma/2)Y`$, the sum of $`e^{-2\sigma Y_i/5}`$ is $`O((1+1/(\sigma^2 Y)) e^{-2\sigma Y/5})`$. Thus summing the errors by Cauchy gives $`O(\sqrt{s}\,Y^{1/4}e^{2C-\sigma Y/5})\ll\sqrt s Y^{-1}`$.

On the support of $`Z`$ all tests from $`V_0`$ miss. The final miss has mass at most $`e^{4C}P`$ in $`Z`$. Adding (6) and the last bounds, using $`R_0=1+o(1)`$ and the bound $`1-\delta`$ on total outsider mass, gives

```math
s\le e^{4C}P+(1-\delta/2)s
  + O_\delta\big(\sqrt{s\,Y^{-1/5}}\big).
```

Consequently

```math
p(V_0)\le s+1/C\ll_\delta
e^{4C}P+Y^{-1/5}+1/C.
```

Take $`C=\min(Y^{1/5},\frac18\log(1/P))`$, with the second entry infinite for $`P=0`$. For $`C<1`$ the desired conclusion is trivial. Otherwise $`e^{4C}P\le\sqrt P`$. This proves (3).
