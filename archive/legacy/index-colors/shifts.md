# A uniform upper bound for arbitrarily displaced pairs

[Results and proof index](README.md)

We adapt [Scale mass §§1 and 3](../scale-mass/README.md) to intervals of determinants far from zero. The displacement may be irrational and may depend on both labels. We need a one-sided estimate only.

Write $`v=ga,w=gb`$ with $`(a,b)=1`$, $`H(v,w)=\max(a,b)`$ and $`R=H(v,w)/N`$. Let the labels come from a list of at most $`N`$ distinct positive integers. On each side count hits with error in an interval $`I_v\subset[-K,K]`$ and any gcd-dependent numerator mask $`r_v(m)\in[0,1]`$ nonincreasing in the divisibility order on $`(m,v)`$. Denote this count by $`A_v(t)`$, its mean by $`\mu_v=|I_v|\alpha_v/N`$, where $`\alpha_v`$ is the mask mean. The two sides may have different intervals and masks. For all displacements $`s_{vw}`$,

```math
\lim_{L\to\infty}\limsup_N
\sum_{H(v,w)>LN}
  \left(\mathbb E_t[A_v(t)A_w(t+s_{vw})]-\mu_v\mu_w\right)_+=0. \tag{1}
```

Here $`x_+=\max(x,0)`$. No sparsity hypothesis is needed. A displacement can force simultaneous divisibility on many large-prime tests involving a reduced label, and monotonicity allows discarding those tests for upper bounds.

## 1. Displaced determinant intervals

For $`2^j\le R<2^{j+1}`$ take $`y=j^2`$. Exclude the pairs for which

```math
\sum_{p>y,\ p\mid ab}1/p>j^{-1/2}.
```

Their proportion in the full square of labels, measured relative to $`N^2`$, is bounded by a summable sequence in $`j`$ by [Observations §4](observations.md#4-the-arithmetic-inputs). For any displacement and $`R\ge1`$, each pair contributes $`O_K(1/N^2)`$ even without marks. Indeed the determinant $`D=an-bm`$ runs in a real interval of length $`O_K(R)`$ centered at $`gab s_{vw}`$, up to an error of order $`R`$ for nonsymmetric error intervals. Use $`0\le m<v`$, $`n\in\mathbb Z`$ after unfolding the first center modulo one. There are $`g`$ representatives of each integer $`D`$ and the overlap is $`O_K(1/(N g H))`$ per representative.

For a remaining pair let $`P_D`$ be the mean of $`r_v(m)r_w(n)`$ over its $`g`$ representatives. We show

```math
\sum_{D\in J\cap\mathbb Z} P_D
  \le |J|\alpha_v\alpha_w + o_K(R) \tag{2}
```

uniformly for **every** real interval $`J`$ of length $`\le C_K R`$. The interval need not contain zero. The overlap kernel of the two time intervals is a nonnegative trapezoid in $`D`$, so integration over its interval superlevel sets proves (1) directly from (2). Specifically the kernel integral in $`D`$ is $`gab|I_v||I_w|/(N^2 v w)`$. Multiply by $`g`$ and use its height $`O_K(1/(NgH))`$ for the error. The uniform pair error is $`o_K(N^{-2})`$ as $`j\to\infty`$.

At fixed $`D`$ choose integers $`u,z`$ with $`az-bu=1`$. The representatives can be taken as $`m=uD+a k,n=zD+b k`$ with $`k`$ uniform modulo $`g`$. Gcd data are unchanged by the simultaneous translation by $`(v,w)`$. Across primes the conditional kernels are independent, and the kernel at $`p`$ depends only on the valuation of $`D`$ there, by local unit scaling. A Haar integer is a random profinite integer with uniform residue modulo every positive integer. With $`D`$ and $`k`$ independent Haar integers the outputs are independent Haar integers and hence have independent gcd laws. This follows from the unimodular change of coordinates, and for fixed $`D`$ using Haar $`k`$ is equivalent to taking $`k\bmod g`$.

## 2. The small primes

Put $`d=\prod_{p\le y}p^{v_p(D)}`$, with $`d=\infty`$ if $`D=0`$. As $`j\to\infty`$, the count measure of $`d`$ on $`J`$ differs from $`|J|`$ times the Haar law by $`o_K(R)`$ in total absolute error. This is the translated version of the prefix calculation in Scale mass §3. We give the one change needed for very large translates.

The contribution of $`d>R^{1/4}`$ is $`o_K(R)`$ in either measure. For the empirical one cap each valuation at $`k_p=1+\lfloor(\log R)/(4\log p)\rfloor`$. If $`d>R^{1/4}`$ the capped sum of valuations weighted by $`\log p`$ is still at least $`(\log R)/4`$. The sum of the capped logarithms over $`J`$ is

```math
\le \sum_{p\le y}\sum_{k\le k_p}\log p\, (|J|/p^k+1)
  \ll_K R(\log y)^2+y\log R=o(R\log R).
```

For the Haar model omit the $`+1`$ terms. Apply Markov's inequality.

For each remaining $`d`$, sieve $`D/d`$ in the translated interval by all primes $`\le y`$. The count of multiples of a given modulus in any such interval differs from its expected count by at most one. Bonferroni at adjacent orders about $`J_0=\lfloor\sqrt{\log R}\rfloor`$ gives the main term $`|J|d^{-1}\prod_{p\le y}(1-1/p)`$ with error

```math
O\left((1+y)^{J_0+1}
  +\frac{|J|}{d}\sum_{k\ge J_0}
  \frac{(\sum_{p\le y}1/p)^k}{k!}\right).
```

Summing over $`d\le R^{1/4}`$ gives $`o_K(R)`$ since $`(1+y)^{J_0+1}=R^{o(1)}`$ and the tail is $`o(1/\log R)`$, even using the harmonic bound on the prime sum. This proves the small-prime assertion.

## 3. Averaging the large common primes

For $`p>y`$ dividing $`ab`$, replace the local valuations in both masks by zero. This can only increase the product, and in the independent Haar model its cost is at most $`2\sum_{p>y,p\mid ab}1/p=o(1)`$ on our nonexceptional pairs.

Monotonicity is used at this step only. The remaining active primes $`p>y`$ divide $`g`$ and are coprime to $`ab`$. Put $`e=v_p(g)`$. At fixed $`D`$ the two local valuations truncated at $`e`$ have the same marginal law $`\nu_p`$ as for a uniform residue modulo $`p^e`$, because both $`a,b`$ are units. Their conditional averaging operator on $`L^2(\nu_p)`$ preserves constants and the centered subspace. On the latter its norm is at most

```math
\rho_p(D)=\mathbf1_{p\mid D}
  +\mathbf1_{p\nmid D}/(p-1).
```

When $`p\mid D`$ use contraction. Otherwise the events $`p\mid m`$ and $`p\mid n`$ are disjoint and each has probability $`1/p`$. The joint valuation law then has at most one positive coordinate. In computing any covariance one may replace each function by its conditional expectation given its own divisibility indicator, since if one indicator is one the other valuation is zero. The two centered binary spaces are one-dimensional with absolute correlation $`1/(p-1)`$.

Fix $`d\le R^{1/4}`$ **before** summing over $`D`$. The small-prime kernel is the same for all $`D`$ with this $`d`$. Conditional on any of its outcomes the two remaining masks are fixed bounded functions on the product of the $`\nu_p`$ spaces. The conditional operator there is a tensor product. Split both its domain and range orthogonally according to subsets $`S`$ of primes, using centered directions exactly on $`S`$ and constants elsewhere. Every operator in the average preserves this splitting. On a nonempty $`S`$ its norm is at most $`\prod_{p\in S}\rho_p(D)`$. Consequently the norm of the **sum** over $`D\in J`$ with the given $`d`$, restricted to the complement of the constants, is bounded by

```math
\max_{p>y,\ p\mid g,\ p\nmid ab}
\sum_{D\in J:\ d(D)=d}\rho_p(D)
  \ll \frac{|J|}{d y}+1.
```

An empty prime set costs zero. The bound follows by counting multiples of $`dp`$ and of $`d`$ in $`J`$, using $`(d,p)=1`$. Multiplication by the two mask norms costs at most one. Average over the small-prime kernel and sum over all $`d\le R^{1/4}`$. The total error is

```math
O_K(R\log R/y+R^{1/4})=o_K(R).
```

Thus the large common primes may be made independent in the sum. This step uses a maximum over the primes irrespective of their number or size.

Apply §2 to the remaining small-prime expectation, which is a bounded function of $`d`$, and restore the omitted reduced-prime restrictions in the model with the indicated $`o(1)`$ loss per determinant on average. The independent Haar laws on the two outputs now give (2), proving (1).

## 4. What remains at small ratios

For an arbitrary probability $`\sigma_N`$ of shifts, put $`X=\sum_v A_v`$, $`M=\mathbb E X`$, and take $`s,s'`$ independently from $`\sigma_N`$. The variance of $`X*\sigma_N`$ is bounded above by

```math
\sum_{H(v,w)\le LN}\mathbb E_{s,s',t}
A_v(t)A_w(t+s-s')+o_{L\to\infty}(1)
```

in upper limit in $`N`$, by (1). The inequality allows any original masks as above. In particular if the original list has large-ratio deletion as in Scale mass and that deletion has been made, the terms $`\eta N\le H\le LN`$ for fixed $`\eta>0`$ cost $`o_{\eta,L}(1)`$ by counting determinants. For $`H\le\eta N`$, a necessary condition for a pair is

```math
\|\operatorname{lcm}(v,w)(s-s')\|\le 2K H/N.
```

On this event the pair costs $`O_K(1/(NH))`$. Thus to test colors preserved approximately by $`\sigma_N`$, it suffices to prove

```math
\lim_{\eta\downarrow0}\limsup_N
  \frac{1}{N}\sum_{H\le\eta N}\frac1H
\Pr_{s,s'}\left(\|\operatorname{lcm}(v,w)(s-s')\|
  \le 2K H/N\right)=0, \tag{3}
```

or a version retaining the original mask restrictions in the last sum. The diagonal $`v=w`$ is included. For shifts uniform on the inverse branches in [One step](period.md) the direct proof there uses the mask restrictions. Condition (3) without masks is only sufficient.
