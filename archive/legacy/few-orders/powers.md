# Two estimates for greatest common divisors and least common multiples

[Main results and proof index](README.md)

## 1. Notation

Let $`N\to\infty`$ and let $`H`$ tend to infinity with

```math
H=N^{o(1)},\qquad h=\log H,\qquad
  \frac h{(\log\log N)^2}\longrightarrow\infty.
```

Take a fixed $`\kappa\ge100`$ and put

```math
W=\exp(\sqrt h),\qquad
\theta=\frac{\kappa}{\log h},\qquad
\alpha=1-\theta,\qquad \gamma=1/2-\theta.
```

In particular $`\log N\le W`$ for large $`N`$. We will use two positive kernels. The first controls pairs having a ratio of small height. The second controls how many different divisors occur frequently in a set of integers. Costs of the form $`W^{O(1)}`$ may depend on $`\kappa`$ and any fixed polynomial size exponents.

We record the product argument used for both. For $`k=2`$ or $`4`$, at each prime $`p`$ let $`K_p(i_1,\ldots,i_k)`$ be a nonnegative kernel on nonnegative integer exponents. Suppose for every finite nonnegative sequence $`a`$, extended by zero, that

```math
\sum_{i_1,\ldots,i_k} K_p(i_1,\ldots,i_k)a_{i_1}\cdots a_{i_k}
  \le C_p\left(\sum_i w_{p,i} a_i^q\right)^{k/q}.
```

Suppose also that $`K_p`$ is an average of products $`f(i_1)\cdots f(i_k)`$ of nonnegative functions, with the same function in every slot. Hölder in the average then gives the same bound with different input sequences in the $`k`$ slots, using the product of their weighted $`q`$-norms. Applying this one coordinate at a time gives

```math
\sum_{n_1,\ldots,n_k} \prod_p K_p(v_p(n_1),\ldots,v_p(n_k))
a(n_1)\cdots a(n_k)
  \le \prod_p C_p
  \left(\sum_n a(n)^q\prod_p w_{p,v_p(n)}\right)^{k/q}. \tag{1}
```

Here $`a`$ is any nonnegative function of finite support on the positive integers and the product may use all primes through the largest support point. Indeed at each step fix the other coordinates, apply the bound to the current prime exponents, and replace each input by its weighted $`q`$-norm in this coordinate. Iterating these norms gives the norm on the right.

## 2. A pair estimate

For $`f`$ nonnegative supported on positive integers up to $`N^{O(1)}`$, put

```math
q=\frac2{2-\alpha},\qquad q'=\frac2\alpha.
```

Then

```math
\sum_{n,m} f(n)f(m)
  \left(\frac{\gcd(n,m)}{\sqrt{nm}}\right)^\alpha
  \le W^{O(1)}\|f\|_q^2. \tag{2}
```

Take $`K_p(i,j)=r^{|i-j|}`$ with $`r=p^{-\alpha/2}`$ and weights one. This kernel has the required product form. Indeed for a geometric random variable $`J`$ with $`\Pr(J\ge j)=r^{2j}`$, take $`f_J(i)=r^{-i}\mathbf1_{i\le J}`$. The product of the local kernels gives the kernel in (2).

Normalize $`\sum a_i^q=1`$. For large $`N`$ we have $`\alpha\ge.9`$. By Cauchy on each displacement, the local quadratic form is bounded by

```math
\sum_i a_i^2+O(r)\|a\|_2^2\ll 1
```

uniformly in the prime. We claim for $`p>\exp(8/\theta)`$ that the form is at most $`1+O(1/p)`$ with absolute constants.

Let $`1-t=\max_i a_i^q`$. If $`t\ge e^{-1/\theta}`$, the diagonal is at most

```math
(1-t)^\theta\le1-\theta e^{-1/\theta}.
```

The $`O(r)`$ cost is smaller than this saving for all large $`N`$, since $`r\le e^{-3.6/\theta}`$. Otherwise remove a maximal atom. Its own diagonal and the terms avoiding it contribute at most

```math
(1-t)^{1+\theta}+(1+O(r)) t^{1+\theta}\le 1-t/2
```

since $`t^\theta\le e^{-1}`$. The remaining terms cost $`O(r t^{1/q})`$ by Cauchy, since the row away from the diagonal has Euclidean norm $`O(r)`$. Maximizing $`C r t^{1/q}-t/2`$ gives $`O(r^{q'})=O(1/p)`$ uniformly, as $`q`$ remains in a compact subinterval of $`(1,\infty)`$.

Thus the small primes contribute $`O(\exp(8/\theta))=O(h^{8/\kappa})`$ to the logarithm of the product in (1). For the others the cost is $`O(\log\log N)`$, using $`\sum_{p\le X}1/p\ll\log\log(4X)`$ by the [elementary prime estimate](../grid-orders/slow-harmonic.md#2-counting-just-the-shortest-vectors). This proves (2).

## 3. A fourth moment

Take any set $`\mathcal D`$ of positive integers in $`[D,2D)`$, with $`1\le D\le H^{O(1)}`$. We claim

```math
\sum_{d_1,d_2,d_3,d_4\in\mathcal D}
  \frac1{\operatorname{lcm}(d_1,d_2,d_3,d_4)}
  \le W^{O(1)}\frac{|\mathcal D|^{4-1/\gamma}}D. \tag{3}
```

Here set $`q'=4\gamma`$ and take its conjugate $`q`$, so $`4/q=4-1/\gamma`$ and $`2\le q\le5/2`$ for large $`N`$.

The prime kernel now is

```math
K_p(i_1,i_2,i_3,i_4)=p^{(i_1+i_2+i_3+i_4)/4-\max i_j}.
```

It is an average of products using $`f_J(i)=p^{i/4}\mathbf1_{i\le J}`$ with $`\Pr(J\ge j)=p^{-j}`$. At all sufficiently large primes its quartic form satisfies the estimate of Section 1 with

```math
C_p=1+C p^{-6/5},\qquad w_{p,0}=1,\qquad
w_{p,i}=1+C p^{-\gamma}\quad(i>0) \tag{4}
```

for an absolute constant $`C`$. At the bounded remaining primes we allow any sufficiently large absolute constant in place of $`C_p`$.

To prove this, normalize $`\sum_i a_i^q=1`$. At the diagonal the contribution is $`\sum a_i^4`$. In other terms write $`r_j=\max i_\ell-i_j`$. Then the kernel is $`p^{-\sum r_j/4}`$. For fixed $`r_1,\ldots,r_4`$ the sum of the products of entries over the common maximum is at most $`\sum_i a_i^4`$ by Hölder. Summing the geometric series away from the diagonal costs $`O(p^{-1/4})\sum_i a_i^4`$. This gives the bounded-prime assertion.

For large primes put $`1-t=\max_i a_i^q`$. If $`t\ge1/4`$, the diagonal is at most $`(3/4)^{4/q-1}`$, bounded away from one. Thus the full form is at most one. Otherwise fix an index $`i_*`$ of a largest entry. Its own diagonal and all terms avoiding this index contribute at most

```math
(1-t)^{4/q}+(1+O(p^{-1/4})) t^{4/q}
  \le 1-t/3
```

since $`4/q\ge8/5`$.

In mixed terms with exactly $`r=1,2,3`$ entries away from $`i_*`$ the product of the entries is at most $`t^{r/q}`$. A fixed displacement tuple and one slot at $`i_*`$ determine all four indices. Summing the geometric series gives a total $`O(p^{-1/4}t^{1/q})`$ for the mixed terms. If $`i_*>0`$, maximizing this bound minus $`t/3`$ gives $`O(p^{-q'/4})=O(p^{-\gamma})`$. This is absorbed by the weight at $`i_*`$ in (4) because $`a_{i_*}^q>3/4`$.

When $`i_*=0`$, the sum of displacements is at least $`4-r`$. The mixed terms thus cost

```math
O\left(p^{-3/4}t^{1/q}
  +p^{-1/2}t^{2/q}
  +p^{-1/4}t^{3/q}\right).
```

The last term is at most $`t/9`$ for sufficiently large $`p`$. Subtract $`t/9`$ from each of the first two bounds and maximize. They give $`O(p^{-3q'/4})`$ and $`O(p^{-2})`$ respectively, using $`2/q\ge3/4`$ in the second. Since $`3q'/4\ge5/4`$ for $`\theta\le1/12`$, this proves (4).

Use (1) with $`a(d)=d^{-1/4}\mathbf1_{d\in\mathcal D}`$. The product of $`C_p`$ is bounded and, for any $`d\in\mathcal D`$,

```math
\sum_{p\mid d} p^{-\gamma}
  \le\sum_{j\le O(h)} j^{-\gamma}
  \ll h^{1-\gamma}=e^\kappa\sqrt h
```

since $`d`$ has $`O(h)`$ prime factors. Thus all weight products cost $`W^{O(1)}`$. The quartic form on the left is exactly the one in (3), proving the claim.

## 4. Frequent divisors

Let $`\mathcal Q`$ be a set of $`n\ge1`$ distinct integers in $`[Q,2Q)`$ with $`1\le Q\le H^{O(1)}`$. Put $`n_d=\#\{q\in\mathcal Q:d\mid q\}`$. For $`P\ge1`$ take $`\mathcal D`$ to consist of $`D\le d<2D`$ with $`P\le n_d<2P`$. Then

```math
\sum_{d\in\mathcal D}(n_d/n)^{3\gamma}
  \le W^{O(1)}\left(\frac{Q}{DP}\right)^\gamma. \tag{5}
```

Indeed Hölder and counting multiples through $`2Q`$ give

```math
(P|\mathcal D|)^4
  \le n^3\sum_{1\le t\le2Q}
  \left(\sum_{d\in\mathcal D}\mathbf1_{d\mid t}\right)^4
  \le W^{O(1)} n^3 (Q/D)|\mathcal D|^{4-1/\gamma}
```

by (3). Rearranging gives (5).
