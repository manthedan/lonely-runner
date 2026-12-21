# Counting the retained congruences

[Results and notation](README.md) · [Finite places](finite.md) · [Real coordinates](real.md)

## 1. The estimates

Set

```math
F_i=V+3\log d_i+2R_i-b_i,\quad
S=\sum_i\mathbb E F_i,\quad
A=\sum_i\mathbb E|F_i|.
```

For every small $`\epsilon>0`$ and $`0<\eta<\epsilon/4`$,

```math
\begin{split}
\sum_i\mathbb E(F_i)^-&\ll\log(2+\mathcal J+A),\\
(1-\epsilon)W_\eta&\le S+O_\epsilon(\log(2+\mathcal J+A)),\\
\tfrac1{10}W_{3/4}&\le S+O(\log(2+\mathcal J+A)).
\end{split} \tag{16}
```

Here $`(F_i)^-=\max(0,-F_i)`$. The key point is to avoid a loss depending on the total number of possible scales.

Restrict in role $`i`$ to $`|R_i|,b_i\le \sigma\log N`$. Discarding the complement costs $`o(1)`$ in the first moments in (16), by (15), $`|F_i|\ll\log N`$ and the crude bound $`O(N^\xi\log N)`$ for each individual finite score summed over primes with log weights.

Partition the retained region into unit bins in $`(\log d_i,R_i,b_i)`$ with representatives $`(d',R',b')`$. A bin has marginal mass at most

```math
C(2+|b'-t|)^2\exp(V+3d'+2R'-b'). \tag{17}
```

In addition, specify retained levels $`e,c,j`$ in the three finite tests at a set of primes, with direction prescribed at level $`j`$. Allow zero levels, denoting no test. If

```math
\prod p^{e+2c+j}\le N^{4\sigma},
```

the bin mass subject to these tests gains the factor $`\prod p^{-e-2c-j}`$ in (17).

Indeed $`d_i`$ is divisible by $`\prod p^e`$, leaving $`O(\exp(d')\prod p^{-e})`$ choices. The direction bin has $`O((2+|b'-t|)^2)`$ cells by (13). For fixed such choices, $`u_i=d_i x_i`$ lies in a centered parallelogram of ordinary area comparable to $`V_0\exp(2d'+2R'-b')`$, using the radial and transverse directions in normalized coordinates. The finite tests on $`u_i`$ imply membership in a sublattice of $`\Gamma`$ of index $`\prod p^{2c+j}`$. Indeed in a basis of $`\Gamma`$ we have $`p^c\mid u_i`$ and $`p^{-c}u_i`$ lies on the prescribed line modulo $`p^j`$ even if $`c_i>c`$. This adds a single primitive linear congruence. Combine the requirements by CRT.

The area divided by this covolume is at least $`N^{1-7\sigma-o(1)}`$. If the lattice points span the plane, the area estimate applies directly. If they lie on one line, at most $`N^{1/2+o(1)}`$ rows are possible by [Lattice §2](lattice.md#2-thin-regions-and-common-factors), which is smaller. Multiply by the upper bound $`O(1/N)`$ per row to get (17) with its stated gain. There is a single constant factor in this bound, independent of the number of primes.

## 2. Exponential weights

In the strong test take $`\theta=1-\epsilon/2`$, and in the weak test $`\theta=1/5`$. Denote the threshold parameter by $`b`$ as in [Finite §2](finite.md#2-retained-congruences), so $`1-\theta>b`$. Take any pool of primes in the tests, and let

```math
w_i=\sum_{p\text{ in pool}}U_i\log p,\qquad W=\sum_i\mathbb E w_i.
```

On each bin the integral of
$`\exp(\theta\min(w_i,2\sigma\log N))`$
is at most (17) times

```math
C_\beta\exp(\beta W) \tag{18}
```

for any fixed $`\beta>0`$. To prove this, sum the indicators of all choices of retained levels and directions in the pool with $`\prod p^{e+2c+j}\le N^{4\sigma}`$, giving each the weight $`\prod p^{\theta(e+2c+j)}`$. This majorizes the integrand. For $`w_i\le 2\sigma\log N`$ use the actual maxima. Otherwise take their contributions from successive primes up to first crossing this threshold, since each prime costs at most $`4\xi\log N`$.

Apply the gain in (17), then drop the product cutoff and factor the sums. At each prime the three local factors are $`1+O(\mathbb E U_i)`$, and they are also bounded by constants. For example at a retained level $`e>0`$ the weight $`p^{-(1-\theta)e}`$ is at most $`\Pr(E_i\ge e)`$. For directions at level $`j`$, the number of retained lines times $`p^{-(1-\theta)j}`$ is at most $`\Pr(B_i\ge j)`$ by summing the disjoint marginal probabilities at that depth. For the content test the exponent $`2c`$ gives the same bound. The uniform constants follow by geometric summation since at most $`p^{bj}`$ lines are retained at depth $`j`$. Thus at sufficiently large primes the product is bounded by $`\exp(\beta\mathbb E U_i\log p)`$, giving (18).

First restrict to pools with $`W\le \log N`$, and choose $`\beta`$ sufficiently small compared with $`\theta\sigma`$ and $`\epsilon`$. The right side of (17) is at most $`N^{o(1)}`$ because $`V,\log d_i=o(\log N)`$ and $`2R_i-b_i`$ is bounded above. There are $`O((\log N)^3)`$ bins.
Therefore $`w_i>2\sigma\log N`$ on the retained region has probability $`O(N^{-\theta\sigma})`$. Since $`w_i\ll N^\xi\log N`$, the truncation costs $`o(1)`$ in the first moment of $`w_i`$.

## 3. Summing without a scale loss

Set

```math
d_*=\frac{-V-2r+t}{3},\qquad
H_i=2+|\log d_i-d_*|+|R_i-r|+|b_i-t|.
```

On the retained region integrate

```math
H_i^{-10}\exp\big(\theta\min(w_i,2\sigma\log N)-F_i\big),
```

using the value one on the discarded region. By (17) and (18) the integral is $`O_\beta(\exp(\beta W))`$. The exponential involving $`F_i`$ cancels the bin factor up to constants, and the polynomial makes the sum over the three bin coordinates uniformly convergent. Jensen's inequality and the first moment bounds give

```math
\theta\mathbb E w_i
  \le \mathbb E F_i+\beta W+O_\beta(\log(2+\mathcal J+A)),
```

since $`\sum_i\mathbb E H_i\ll 1+\mathcal J+A`$ by (14) and the formula for $`F_i`$. To bound the negative part apply the same argument to $`H_i^{-10}\exp((F_i)^-)`$ using only (17), bounding the integrand by one where $`F_i\ge0`$.

Summing over the roles gives (16) for every indicated pool. As $`S`$ is bounded above by $`o(\log N)`$ and $`\mathcal J+A=O(\log N)`$, this yields $`W=o(\log N)`$ uniformly for these pools. Add one prime at a time. Each costs at most $`12\xi\log N`$, so no first crossing of $`\tfrac12\log N`$ is possible. Hence the estimates hold for the full set of primes.
