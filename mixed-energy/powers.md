# Factoring the multipliers

[Main results and proof index](README.md)

Let $`p`$ be a prime, $`1\le H<p`$, and $`\mathcal M\subseteq\mathbb F_p^*`$ of size $`M\ge1`$. Write $`J(H,\mathcal M)`$ for the number of solutions

```math
au\equiv bv\pmod p,\qquad 1\le a,b\le H,\qquad u,v\in\mathcal M.
```

A positive integer is $`y`$-smooth if every prime divisor is at most $`y`$. This includes 1. Let $`J_y(H,\mathcal M)`$ be the count with both $`a,b`$ restricted to $`y`$-smooth integers.

We maximize the number of coincidences with coprime multipliers divided by $`T M`$ over scales $`T\le\sqrt p`$. Their ratios give the first bound on the maximum. To get a second bound we split those multipliers into factors, choosing a different moment order for each size of factor. The use of larger multiplier ranges after taking powers is related to the squaring step in [Banks and Shparlinski, §4.1](https://arxiv.org/pdf/1907.03943#page=7).

## 1. Exponents and statements

Write $`m=\log_p M`$, $`h=\log_p H`$, $`L=1-m`$, $`w_+=\max(w,0)`$ and

```math
D_j=D_j(m)=\frac12\left(\frac mj-\frac{L}{j+1}\right)
  \qquad (j=1,2,\ldots).
```

For $`h>0`$ put

```math
n=\max(1,\lfloor 1/(2h)\rfloor),\qquad
\Delta(m,h)=\max\left(0,D_{n+1},\min\left(D_n,h-\frac L{n+1}\right)\right).
```

Set $`\Delta(m,0)=0`$.

**Theorem 1.** Uniformly in $`H`$ and $`\mathcal M`$,

```math
J(H,\mathcal M)\le p^{o(1)}\left(\frac{H^2M^2}{p}+HM p^{\Delta(m,h)}\right). \tag{1}
```

For fixed positive integer $`K`$ and $`1\le y\le p^{L/K}`$, uniformly for the full range $`1\le H<p`$,

```math
J_y(H,\mathcal M)\le p^{o(1)}\left(\frac{H^2M^2}{p}+HM p^{(K D_K)_+}\right). \tag{2}
```

Here a factor $`p^{o(1)}`$ allows a loss at most $`p^\epsilon`$ for each fixed $`\epsilon>0`$ and all sufficiently large $`p`$. In particular $`K D_K\le0`$ if $`M\le p^{K/(2K+1)}`$. In this case $`HM\le p`$ gives the bound $`HM p^{o(1)}`$ in (2), and the interval is unrestricted if $`H^K M\le p`$.

### Properties of the exponent

For $`h>0`$ the function $`\Delta(m,h)`$ also equals

```math
\sup_{0<r\le\min(h,1/2)}
  \left(\inf_{j\ge1}\big(m/j-r+(2r-1/j)_+\big)\right)_+. \tag{3}
```

Indeed on $`[1/(2i+2),1/(2i)]`$ the minimum over $`j\le i`$ occurs at $`i`$ and that over $`j\ge i+1`$ occurs at $`i+1`$. Their minimum is

```math
\min(m/i-r,\ r-L/(i+1)).
```

Its peak is $`D_i`$ at $`r=(i+m)/(2i(i+1))`$. The positive parts of $`D_i`$ are nonincreasing. To see this, $`D_i>0`$ implies $`m>i/(2i+1)>i/(2i+2)`$ and thus $`D_i>D_{i+1}`$, while $`D_i\le0`$ implies $`D_{i+1}\le0`$. The interval with $`i=n`$ may be cut short at $`h`$, giving the truncated peak in the formula for $`\Delta`$. All remaining intervals contribute at most $`(D_{n+1})_+`$.

The function $`\Delta`$ is nondecreasing and $`1`$-Lipschitz in each variable separately on $`[0,1]^2`$. This follows from (3), since the individual expressions have those properties in $`m`$, are $`1`$-Lipschitz in $`r`$, and the running supremum starts at zero. At $`r\to0`$ the positive part of the infimum tends to zero by taking $`j`$ large and then $`r`$ small. We also have

```math
0\le\Delta(m,h)\le (D_1)_+=\frac{(3m-1)_+}{4},\qquad
\Delta(m,h)\ge h-L\quad(0\le h\le1/2). \tag{4}
```

The last assertion follows by taking $`r=h>0`$ in (3), since the expression at $`j`$ is at least $`h-L/j`$. For $`h\ge1/2`$ we have $`\Delta(m,h)=(D_1)_+`$.

If $`K h\le L`$ and $`m\le K/(2K+1)`$, then $`\Delta(m,h)=0`$. For any $`r`$ in (3), find $`j`$ with $`m\le jr\le L`$. For $`r\le m/K`$ use $`j=\lceil m/r\rceil`$, since $`2m+r\le1`$. Otherwise use $`j=K`$. Either choice makes the infimum nonpositive.

## 2. A sums-of-squares bound for products

All norms use counting measure. For a finite set $`A`$ of positive integers prime to $`p`$, define

```math
(T_A f)(z)=\sum_{a\in A} f(z/a),\qquad z\in\mathbb F_p^*.
```

These operators and their adjoints commute, since all are sums of translations on an abelian group. For $`f=1_{\mathcal M}`$, $`\|T_A f\|_2^2`$ counts the coincidences with both multipliers in $`A`$. Products of operators count ordered products of multipliers, including multiplicity.

Let $`B_i`$ be positive scalar multiples of $`T_{A_i}^* T_{A_i}`$. Every monomial in the $`B_i`$ is a Gram matrix, obtained from the corresponding product of the $`T_{A_i}`$ after scaling. If $`k_i`$ are positive integers with $`\sum_i 1/k_i\le1`$, then

```math
\left\langle f,\left(\prod_i B_i\right) f\right\rangle
  \le\|f\|_2^2+\sum_i\langle f,B_i^{k_i}f\rangle. \tag{5}
```

Indeed put $`C=I+\sum_i B_i^{k_i}`$, $`D=\prod_i B_i`$ and let $`N`$ be a common multiple of the $`k_i`$. The expansion of $`C^N`$ contains $`D^N`$ by choosing $`N/k_i`$ copies of $`B_i^{k_i}`$ and filling any remaining slots with $`I`$. Thus $`C^N-D^N`$ has nonnegative polynomial coefficients. The same holds for

```math
S=\sum_{r=0}^{N-1} C^rD^{N-1-r}.
```

The last summand contains $`I`$, so $`S`$ is positive definite. Write $`f=Sg`$. Then

```math
\langle f,(C-D)f\rangle=\langle g,(C^N-D^N)Sg\rangle\ge0
```

by expanding into Gram matrices. This proves (5).

## 3. The primitive maximum

We use limiting exponents. Given any sequence with $`p\to\infty`$, pass to subsequences on which the bounded exponents in use converge. Write $`[z]=\lim\log_p z`$ and keep $`m,h,L`$ for their limits during the proof. Upper bounds on exponents also hold with a limit superior. Continuity of the final exponents allows us to argue this way. Any fixed power violation would persist after passage to a subsequence.

Let $`P_y(U)`$ count the solutions in $`J_y(U,\mathcal M)`$ with $`\gcd(a,b)=1`$. Define

```math
p^{\delta_p}=\max_{1\le U\le\sqrt p}\frac{P_y(U)}{UM},\qquad
\delta=\lim\delta_p.
```

Within this argument $`p`$, $`\mathcal M`$ and $`y`$ stay fixed while the integer $`U`$ varies. At $`U=1`$ the ratio is one. For fixed $`u,v`$, two distinct reduced fractions $`a/b`$ in this box giving $`au=bv`$ would have nonzero determinant divisible by $`p`$ with absolute value less than $`p`$. Thus, taking a maximizing $`T`$ of limiting exponent $`t`$,

```math
0\le\delta\le m-t. \tag{6}
```

For an integer $`X=p^{x+o(1)}`$, allow $`X\ge p`$ with only multipliers prime to $`p`$ included in $`J_y(X,\mathcal M)`$. We claim

```math
\frac{J_y(X,\mathcal M)}{X M}\le p^{\max(\delta,x-L)+o(1)}. \tag{7}
```

If $`X<p`$, divide both multipliers by their gcd and group by dyadic size $`U/2<\max(a,b)\le U`$ of the reduced pair. Split at $`\lfloor\sqrt p\rfloor`$, truncating bands there and at $`X`$. Each reduced pair has at most $`2X/U`$ preimages. Up to $`\sqrt p`$ the primitive maximum gives a bound $`2XM p^{\delta_p}`$ per band. For $`U>\sqrt p`$, fix $`u,v`$. On $`a\le b`$ use $`a/b`$ and on $`a>b`$ use $`b/a`$. Each part has its ratios in $`[0,1]`$ with spacing at least $`p/U^2`$ by the determinant. Thus there are $`O(U^2/p)`$ primitive pairs per $`u,v`$. The corresponding band costs $`O(X^2M^2/p)`$ after counting preimages. The number of bands is $`O(\log p)`$. If $`X\ge p`$, each unit has $`O(X/p)`$ representatives among the multipliers. Counting residues at fixed $`u,v`$ gives $`O(X^2/p)`$ pairs directly. This proves (7).

Let $`A`$ be any set of $`y`$-smooth units up to $`X`$ and normalize $`B=X^{-1}T_A^*T_A`$. For any fixed positive integer $`k`$, products of $`k`$ members of $`A`$ are $`y`$-smooth integers up to $`X^k`$ with multiplicity $`p^{o(1)}`$. Indeed every factor divides the product, and integers of size $`p^{O(1)}`$ have $`p^{o(1)}`$ divisors. For the latter bound, for any $`\epsilon>0`$ the number of divisors of $`n`$ is at most $`C_\epsilon n^\epsilon`$. Each prime power $`q^e`$ contributes $`e+1\le q^{e\epsilon}`$ for $`q\ge2^{1/\epsilon}`$, and for the finitely many smaller primes the ratios $`(e+1)/q^{e\epsilon}`$ are bounded. Apply (7) at $`X^k`$ to obtain

```math
\frac{\langle f,B^k f\rangle}{M}
  =\frac{\|T_A^k f\|_2^2}{X^k M}
  \le p^{\max(\delta,kx-L)+o(1)},\qquad f=1_{\mathcal M}. \tag{8}
```

## 4. Splitting the maximizing range

Suppose $`\delta>0`$ and $`[y]\le b`$ for a fixed $`b>0`$. We will prove for each fixed positive integer $`j`$ that

```math
jb\le L+\delta\quad\Longrightarrow\quad
\delta\le jD_j=\frac12\left(m-\frac{jL}{j+1}\right). \tag{9}
```

Split every $`y`$-smooth integer up to $`T`$ deterministically into a bounded number of factors of size at most $`p^{b+o(1)}`$. Take each prime above $`p^{b/2}`$ separately, with multiplicity. Multiply the remaining primes in increasing order, ending each factor as soon as it first reaches $`p^{b/2}`$. Allow a final smaller factor. This gives $`O_b(1)`$ factors because $`T\le\sqrt p`$.

Group the integers by their number of factors and the dyadic ranges of those factors. There are $`p^{o(1)}`$ classes. The whole smooth interval has energy at least $`P_y(T)`$, so by the triangle inequality one class has energy at least $`T M p^{\delta-o(1)}`$. For that class take factor upper bounds $`X_i=p^{s_i+o(1)}`$. Their product is $`O_b(T)`$ by the dyadic restrictions, so

```math
0\le s_i\le b,\qquad \sum_i s_i\le t.
```

Let $`A_i`$ consist of all $`y`$-smooth units up to $`X_i`$. For the nonnegative function $`f=1_{\mathcal M}`$ the product of the $`T_{A_i}`$ applied to $`f`$ dominates the contribution of the class pointwise. When $`s_i=0`$, the norm of $`T_{A_i}`$ is bounded by $`|A_i|\le p^{o(1)}`$, by the triangle inequality. Omit such factors and put $`B_i=X_i^{-1}T_{A_i}^*T_{A_i}`$ for the others. Then

```math
\frac{\left\langle f,\left(\prod_i B_i\right)f\right\rangle}{M}
  \ge p^{\delta-o(1)}. \tag{10}
```

If there are no remaining factors, this is already a contradiction.

For $`s>0`$ put

```math
c(s)=\min_{k\ge1}\max(\delta/k,s-L/k).
```

When $`s\le L+\delta`$ the two terms switch order as $`k`$ passes $`(L+\delta)/s`$. Thus for $`k=\lfloor(L+\delta)/s\rfloor`$ we have

```math
c(s)=\min(\delta/k,s-L/(k+1)). \tag{11}
```

When $`s>L+\delta`$ the minimum in the definition is attained at 1.

We claim that

```math
\delta\le\sum_i c(s_i). \tag{12}
```

Otherwise, for minimizing orders $`k_i`$ the inequality $`c(s_i)\ge\delta/k_i`$ gives $`\sum_i1/k_i<1`$. Use (5) with $`p^{-c(s_i)} B_i`$ in place of $`B_i`$. By (8) each moment on the right divided by $`M`$ is at most $`p^{o(1)}`$. This would bound the left side of (10) by $`p^{\sum_i c(s_i)+o(1)}`$, impossible. Each $`k_i`$ is fixed after passage to the limiting exponents.

When $`s\le b`$ and $`jb\le L+\delta`$, the integer $`k`$ in (11) is at least $`j`$. Dividing (11) by $`s`$ and comparing the decreasing and increasing terms at $`s=\delta/k+L/(k+1)`$ gives

```math
\frac{c(s)}s
  \le\frac{\delta}{\delta+kL/(k+1)}
  \le\frac{\delta}{\delta+jL/(j+1)}.
```

By (6) and (12),

```math
\delta\le \sum_i c(s_i)
  \le\frac{(m-\delta)\delta}{\delta+jL/(j+1)}.
```

Since $`\delta>0`$, this proves (9).

## 5. Concluding the two bounds

For (2) take $`b=L/K`$ and $`j=K`$ in (9) if $`L,\delta>0`$, and apply (7). If $`\delta=0`$ then (7) suffices directly. If $`L=0`$, the trivial bound $`H^2 M`$ has the required exponent.

For (1) take $`y=H`$ and $`b=h`$. When $`h=0`$ use $`J(H,\mathcal M)\le H^2 M`$. When $`\delta=0`$ or $`h\ge L+\delta`$ use (7). Otherwise put

```math
j=\left\lfloor\frac{L+\delta}{h}\right\rfloor\ge1.
```

Use (5) with one operator $`B=H^{-1}T_{[1,H]}^*T_{[1,H]}`$ scaled by $`p^{-c(h)}`$, taking a minimizing moment order for $`c(h)`$. As in (12), the moment is bounded by (8), giving

```math
\frac{J(H,\mathcal M)}{HM}
  \le p^{c(h)+o(1)},\qquad
c(h)=\min\left(\frac{\delta}{j},h-\frac{L}{j+1}\right).
```

By (9), $`\delta/j\le D_j`$. For $`j=n`$ this gives exactly the needed bound. For $`j>n`$ use $`D_j\le (D_{n+1})_+`$. If $`j<n`$, then $`h\le1/(2n)`$, so

```math
c(h)\le h-\frac Ln\le\min\left(\frac mn-h,h-\frac L{n+1}\right).
```

The last minimum is at most the average $`D_n`$, and also at most $`h-L/(n+1)`$, as required. This proves Theorem 1.

## 6. Nonuniform weights

For any complex function $`\alpha`$ supported on at most $`M`$ units, (1) implies

```math
\|T_{[1,H]}\alpha\|_2^2
  \le p^{o(1)}\left(\frac{H^2M}p+H p^{\Delta(m,h)}\right)\|\alpha\|_2^2. \tag{13}
```

To see this, bound the absolute value pointwise by $`T_{[1,H]}|\alpha|`$. Write $`|\alpha|`$ as the integral over $`w>0`$ of the indicators of $`A_w=\{u:|\alpha(u)|>w\}`$. For each nonempty level set, (1), monotonicity in $`m`$ and $`|A_w|\le M`$ bound the squared norm by

```math
p^{o(1)}\left(\frac{H^2M}p+H p^{\Delta(m,h)}\right)|A_w|.
```

The norm triangle inequality proves (13), since arranging the absolute values in decreasing order $`a_1,\ldots,a_M`$ and applying Cauchy–Schwarz gives

```math
\int_0^\infty\sqrt{|A_w|}\,dw
  =\sum_{i=1}^M a_i(\sqrt{i}-\sqrt{i-1})
  \le \sqrt{1+\log M}\,\|\alpha\|_2.
```

In particular for $`H\le\sqrt p`$, (4) gives

```math
\|T_{[1,H]}\alpha\|_2^2\le H p^{\Delta(m,h)+o(1)}\|\alpha\|_2^2. \tag{14}
```
