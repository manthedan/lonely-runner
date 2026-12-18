# Long intervals at reduced fractions

[Main results and proof index](README.md)

We finish the [variance theorem (3)](scales.md) in the normalization $`M=1`$. We now use just the rows with $`q_i r_i>1/4`$. All subfamilies have mass at most one. On this page equation numbers are local.

## 1. The same denominator

We first establish

```math
\sum_q\operatorname{Var}\Big(\sum_{q_i=q}Y_i\Big)
  \ll_R wM. \tag{3}
```

For a single unweighted row of denominator $`q`$ and physical interval of any length $`t/q`$, its variance is at most its mean $`\mu=t\varphi(q)/q`$. This includes periodized intervals with multiplicity. For $`t>0`$ the second moment equals

```math
\mu\left(1+2\sum_{1\le k<t}(1-k/t)
\prod_{p\mid q}\frac{p-2+1_{\{p\mid k\}}}{p-1}\right).
```

Indeed intersect the interval with its shifts by $`k/q`$ and count the pairs of reduced numerators in the relative displacement class, allowing all integer $`k`$. Given the first numerator is a unit the product is the fraction for which the other numerator is also a unit.
Expand the product as $`\sum_{d\mid k}c_d`$ with nonnegative coefficients, supported on divisors of $`q`$. Its average over $`k`$ modulo $`q`$ is $`\sum_d c_d/d=\varphi(q)/q`$. Summing $`1-k/t`$ over positive multiples of $`d`$ below $`t`$ gives at most $`t/(2d)`$ by integration. The second moment is therefore at most $`\mu+\mu^2`$.

For each $`q`$ write $`W_s`$ for the sum of the weights of its rows with $`s\le r_i<2s`$, for dyadic $`s`$. The triangle inequality and the one-row bound give

```math
\left\|\sum_{q_i=q}(Y_i-\mathbb E Y_i)\right\|_2
  \ll_R \sqrt{\varphi(q)}\sum_s W_s\sqrt s
  \ll_R \sqrt{\varphi(q)\,w\sum_s s W_s}.
```

For the last estimate split at $`s_*=(\sum s W_s)/w`$, bounding the part below by $`O(w\sqrt{s_*})`$ geometrically and the part above by $`(\sum s W_s)/\sqrt{s_*}`$. Omit empty denominators. Squaring and summing proves (3), also for every subfamily with its own mass in place of $`M`$.

## 2. Different denominators

Consider two rows $`i,j`$ at distinct denominators $`q=g a,q'=g b`$, where $`g`$ is the gcd. Write $`\ell=gab`$ and $`D_*=\ell\max(r_i,r_j)`$. Under the current assumption $`D_*\ge\max(a,b)/4`$. We show the one-sided estimate

```math
\operatorname{Cov}(Y_i,Y_j)
  \le C_{R,\eta} m_i m_j D_*^{-1+\eta} \tag{4}
```

for every $`0<\eta<1`$.

Use the physical intervals $`B_i=r_i I_i,B_j=r_j I_j`$ and put $`\Phi(u)=|B_i\cap (B_j+u)|`$. Then

```math
\mathbb E(Y_iY_j)=\frac{w_i w_j\varphi(q)\varphi(q')}{\ell}
\sum_{k\in\mathbb Z}\Phi(k/\ell)\frac{ab}{\varphi(ab)}
1_{\{(k,ab)=1\}}\sum_{d\mid k}c_d. \tag{5}
```

Here the coefficients $`c_d\ge0`$ are given by

```math
\sum_{d\mid k}c_d=
  \prod_{\substack{p\mid g\\p\nmid ab}}
  \left(1-\frac{1}{(p-1)^2}
  +\frac{p}{(p-1)^2}1_{\{p\mid k\}}\right).
```

Indeed the pairs of numerators $`u,u'`$ with $`a u'-b u=k`$ have $`g`$ representatives modulo simultaneous integer translation of the two centers, from adding $`(a,b)`$ repeatedly. At $`p\mid a`$ the first numerator is a unit exactly when $`p\nmid k`$, and if $`p\mid g`$ the second numerator is uniform there. The case $`p\mid b`$ is symmetric. At each $`p\mid g`$ outside $`ab`$ there are two forbidden residues for the translation parameter, merging into one if $`p\mid k`$. Dividing by the independent unit densities gives precisely the factors in (5) by the Chinese remainder theorem.

The support in $`k`$ is $`|k|\le 2R D_*`$. Zero never contributes since $`ab>1`$. Therefore only $`d\le 2R D_*`$ are needed. We have

```math
\sum_d c_d/d=1,\qquad
\sum_d c_d/d^\xi\le \prod_p(1+4p^{-1-\xi})\ll_\xi 1
  \qquad(\xi>0). \tag{6}
```

For positive integers $`d,e`$,

```math
\sum_{de\mid k}\Phi(k/\ell)
  =\frac{\ell}{de}|B_i|\,|B_j|+O_R(\min(r_i,r_j)),
```

by the bounded variation of the overlap trapezoid. Expand the coprimality indicator by Möbius inversion over $`e\mid ab`$. Every such $`e`$ is coprime to $`d`$ on the support of $`c_d`$. The main term in (5) is at most $`\mathbb E Y_i\,\mathbb E Y_j`$ by the first identity in (6), even after cutting off $`d`$. The error is at most

```math
\ll_R \frac{m_i m_j}{D_*}
  \frac{ab}{\varphi(ab)}\,\tau(ab)
\sum_{d\le2RD_*}c_d.
```

As $`ab\le16 D_*^2`$, the divisor bound and (6) with sufficiently small $`\xi`$ prove (4). Here and below a one-sided covariance bound is all that is required.

## 3. Summing the error

We use an elementary bound for reduced ratios. If $`0\le b_q\le B\le1`$ with $`\sum_q b_q\le1`$, and $`0<\eta<1/4`$, then

```math
\sum_{q\ne q'} b_q b_{q'} h(q,q')^{-1+\eta}
  \ll_\eta B^{1-2\eta},\qquad
h(q,q')=\frac{\max(q,q')}{\gcd(q,q')}. \tag{7}
```

Zero weights may be omitted and only finite sums are needed.

It suffices to treat $`0<B<1/2`$. The contribution of heights above $`1/B`$ is at most $`B^{1-\eta}`$. At dyadic heights $`U/2<h\le U\le 2/B`$, consider the symmetric matrix with entries $`1/U`$ on these pairs, zero elsewhere. On any set of at most $`2\lceil 1/B\rceil`$ denominators its operator norm is $`O_\eta(B^{-\eta})`$. Indeed for a fixed positive integer $`k`$ the trace of its $`2k`$th power counts closed walks with weights $`U^{-2k}`$. Each step has a unique reduced ratio $`a_i/b_i`$ with numerator and denominator at most $`U`$. Starting point and ordered ratios specify the walk. Given the $`2k`$ numerators, their product must equal the product of the denominators, leaving $`O_{k,\eta}(U^{k\eta})`$ possibilities by the elementary divisor bound. Thus the trace is $`O_{k,\eta}(B^{-1}U^{k\eta})`$, and taking $`k\ge1/\eta`$ proves the norm estimate.

Sort the weights in decreasing order and split into blocks of $`\lceil1/B\rceil`$ entries. The sum of their $`\ell^2`$ norms is $`O(\sqrt B)`$ since the first term has this bound, and every later term is bounded by $`\sqrt B`$ times the preceding block's $`\ell^1`$ norm. Applying the operator estimate on each union of two blocks gives a total of $`O_\eta(B^{1-\eta} U^\eta)`$ for this height range. Summing geometrically proves (7).

First treat together all rows with $`q_i r_i\ge1/w`$ and $`q_i r_i>1/4`$. Their variance is $`O_{R,\eta}(w+w^{1-\eta})`$ by (3) at equal denominators and (4) at distinct ones since $`D_*\ge1/w`$. For the remaining rows with $`q_i r_i>1/4`$ use dyadic ranges

```math
D\le q_i r_i<2D,\qquad 1/4\le D<1/w.
```

At one range put $`b_q=\sum_{q_i=q}m_i`$ over its rows. Here $`b_q\le\min(1,2Dw)`$ by the scale condition on the weights. Also $`D_*\ge D h(q,q')`$. Applying (3), (4) and (7), the variance of this range is at most

```math
\ll_{R,\eta} w+D^{-1+\eta}(2Dw)^{1-2\eta}
  \ll_{R,\eta} w+w^{1-2\eta}.
```

Adding the centered norms over $`O(\log(2+1/w))`$ ranges and taking $`0<\eta<\epsilon/4`$ proves the variance bound on these rows. Adding the centered norms from the two parts proves the theorem.
