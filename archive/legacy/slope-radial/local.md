# Local arithmetic of a winning center

[Main results and proof index](README.md)

Take at most $`N`$ distinct positive speeds $`v\asymp M`$, $`R_0=M/N\to\infty`$. Suppose the list meets every progression of bounded rank and volume $`O(N)`$ in $`o(N)`$ terms, uniformly at fixed bounds. At a center $`m/v`$ the label $`v`$ wins if it is the smallest speed there, in this list or a containing one. This depends only on $`(m,v)`$.

Fix a linear factor of horizontal dimension $`d\ge2`$. Suppose

```math
\det B=1/N,\qquad \|B\|\ll R_0^{-4-\epsilon},\qquad
b=aB\in\mathbb Z^d,\qquad \|a\|\ll M
```

for fixed $`\epsilon>0`$, and suppose no nonzero $`j`$ with $`|Bj|`$ bounded has $`bj=0`$. Write

```math
b_0=\gcd(b_1,\ldots,b_d),\quad b'=b/b_0,\quad
\gamma_v=(v,b_0),\quad C_v=v/\gamma_v,\quad g_v=b_0/\gamma_v,\quad
U_v=C_v/N.
```

Here $`b_0>0`$ eventually and $`(C_v,g_v)=1`$. Define

```math
\Lambda_v=\{Bj:b'j\equiv0\bmod C_v\},\qquad
L_v=\min_{Bj\in\Lambda_v,\ b j\ne0} |Bj|.
```

The congruence equals $`v\mid b j`$ and the covolume is $`U_v`$.

## 1. Basic cuts

We can discard $`o(N)`$ labels and also sets of winning numerators of vanishing mass

```math
\frac1N\sum_v\Pr_{m\bmod v}(\text{discarded}).
```

For labels use the [elementary distinct-center bound](../short-relations/moments.md#1-two-nearby-times). For numerator cuts use [the marked pair estimate](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) after [sparse deletion](../cusp-pairs/lift.md#1-setting), keeping the original election. These estimates give a vanishing cost even for the raw second label in bounded windows at any fixed narrowing parameter $`q`$, in the $`q^2`$ normalization.

On eligible anchor labels $`v`$ we can assume $`L_v\to\infty`$ uniformly. For if $`L_v\le H`$ with $`H`$ fixed, then $`bj=i v`$ for bounded nonzero $`i`$ with $`|Bj|\le H`$. By [the progression counting argument](../slope-palm/ratio.md#3-fixed-heights) this occurs on $`o(N)`$ labels. Use a slowly increasing bound.

The actual shortest length, allowing $`bj=0`$, tends uniformly to infinity as well by the hypothesis on the kernel. A reduced basis of $`\Lambda_v`$ with lengths comparable to its successive minima contains at least one vector of length at least $`L_v`$ since the basis spans the space. Thus $`U_v\gg L_v`$ by the product bound of Minkowski's second theorem. A vector $`B j`$ realizing the indicated minimum gives

```math
b j=i v,\qquad 0<|i|\ll L_v,\qquad g_v\mid i,\qquad
b'j=(i/g_v)C_v. \tag{1}
```

Below, all constants may depend on the fixed bounds of the setting.

## 2. Divisors near this length

For $`2\le X\ll R_0`$ and $`r\le R_0^3`$,

```math
\#\{v:L_v\le X,\ r\mid C_v\}\ll N X^{d+2}/r. \tag{2}
```

Indeed (1) implies $`r\mid b'j`$. The primitive row $`b'`$ takes each residue equally often on $`(\mathbb Z/r)^d`$. In each residue class there are $`O(NX^d/r^d)`$ choices of $`j`$ since $`rB`$ has norm $`o(1)`$. Given $`j,i`$ the label $`v`$ is fixed. This proves (2) even with one power of $`X`$ to spare.

After discarding $`o(N)`$ labels we have, for every fixed $`a_1>0`$,

```math
\#\{r\mid C_v:r\le X^{a_1}\}= X^{o(1)}
  \quad\text{uniformly for }X\ge L_v. \tag{3}
```

It suffices to take dyadic $`X`$ and to bound the count by $`X^\nu`$ for each fixed $`\nu>0`$. For an integer $`k`$ with $`k\nu>d+5`$ and $`a_1k\ge3`$, first take $`X^{a_1k}\le R_0^3`$. The $`k`$th moment of the count over $`L_v\le X`$ is

```math
\ll N X^{d+2}\sum_{r\le X^{a_1k}}\tau(r)^k/r=N X^{d+2+o(1)}
```

by (2), grouping tuples of divisors by their least common multiple. Markov and the dyadic sum give the assertion here. For larger $`X`$ use the same argument over all $`v\ll M`$ with $`r\mid v`$, replacing $`N X^{d+2}`$ by $`O(M)`$. Use an arbitrarily large fixed moment in this last range, since $`R_0\le X^{a_1 k/3}`$. Diagonalize over the fixed choices.

Fix $`B_*=10(d+3)`$. Then we can also require

```math
\sum_{\substack{p\mid C_v\\p>L_v^{B_*}}}\frac1p=o(1).
\tag{4}
```

Through $`R_0^3`$ sum (2) with weight $`1/p`$ dyadically in $`L_v`$. Above that range use the ambient bound $`O(M/p)`$ from $`p\mid v`$. In both cases the total is $`o(N)`$ and we apply Markov.

For uniform $`m\bmod v`$ we may therefore discard vanishing numerator mass to ensure

```math
\prod_{p\mid C_v}p^{\nu_p((m,v))}\le L_v^{o(1)}. \tag{5}
```

Use (4) for the large primes. For the remaining ones the expected logarithm is at most
$`\sum_{p\mid C_v,\ p\le L_v^{B_*}}(\log p)/(p-1)=o(\log L_v)`$.
Indeed through $`L_v^\nu`$ the all-prime sum is $`O(\nu\log L_v)`$ by the elementary Chebyshev bound. Beyond this use (3) and then let $`\nu`$ decrease to zero. Apply Markov.

## 3. Pairs

Orient the pair so $`L_v\ge L_w`$, breaking ties by speed. Write

```math
\begin{aligned}
  L&=L_v,\quad C=C_v,\quad U=U_v,\quad\gamma=\gamma_v,\quad b_v=b/\gamma,\\
  G&=(v,w),\qquad A=v/G,\qquad W=w/G,\qquad \beta=(C_v,C_w),\\
  \delta&=\gamma_v/(\gamma_v,\gamma_w)=g_w/(g_v,g_w),\\
  G&=\gamma\beta/\delta,\qquad A=C\delta/\beta,\qquad
    W=(C_w/\beta)g_v/(g_v,g_w),\qquad z=\beta W.
\end{aligned} \tag{6}
```

These identities follow prime by prime, separating valuations up to and beyond that of $`b_0`$. In particular $`(A,W)=(\beta,\delta)=(z,\delta)=1`$ and $`\delta\ll L`$. Further, (3) applies to $`W`$ with $`X\ge L`$, since $`g_v\ll L`$ and its ordinary divisor bound is $`L^{o(1)}`$.

Take the [anchor region](../slope-palm/anchor.md#1-the-centered-lattice)

```math
|qN(vt-m)|\le1,\qquad 1\le |m w-v n|\le C_1 R_0/q \tag{7}
```

for a fixed sufficiently large $`C_1`$. Here and below the hit numerators are $`m,n`$, and $`q`$ is a fixed narrowing prime. The second-label error is bounded by a fixed constant on this region. In (7) we have $`\beta\le G\ll R_0`$. Apart from $`o(N^2)`$ label pairs we may assume

```math
\beta\le L^{B_*}. \tag{8}
```

Indeed for $`L`$ in one dyadic range with lower endpoint $`X`$, sum the square of (2) at $`2X`$ over $`r>X^{B_*}`$ through $`R_0^3`$. The dyadic sum is $`o(N^2)`$. The elementary bound permits this omission.

## 4. Dual coordinates

Each $`\xi\in\Lambda_v^*`$ has a character index $`\eta_\xi\bmod C`$ given by

```math
\xi\cdot B j=\eta_\xi b_v j/C\bmod1.
```

Indeed $`b_v`$ is primitive modulo $`C`$, and the map onto the indices is surjective with kernel $`B^{-\top}\mathbb Z^d`$. Choose a basis $`\xi_i`$ of this dual lattice with lengths comparable to its successive minima $`\rho_i`$ in increasing order. Such a basis follows by projecting away from a shortest vector, taking a basis there recursively and lifting with component along the first vector at most half its length. The projected minima are bounded by the next original ones, and the product bound gives comparability. Put $`T_i=1/\rho_i`$. Then

```math
T_1\ge\cdots\ge T_d\to\infty,\quad \prod_i T_i\asymp U,
  \qquad T_1\gg L.
```

Indeed the paired primal basis $`x_i=B j_i`$ has lengths $`O(T_i)`$ by cofactors, and this gives all assertions. In dual coordinates $`|\xi|\le Z`$ implies the $`i`$th coordinate has magnitude $`O(Z T_i)`$. Most importantly

```math
\{\eta_{\xi_i}:T_i\ge c_0 L\}\text{ generate }\mathbb Z/C \tag{9}
```

for a sufficiently small fixed $`c_0>0`$. Otherwise some prime $`p\mid C`$ divides all the indicated indices. A representative in $`B\mathbb Z^d`$ of an element of order $`p`$ in the cyclic quotient then pairs integrally with the corresponding $`\xi_i`$. Subtract multiples of the $`x_i`$ for these indices to put the representative in the span of the other $`x_i`$. Each other $`x_i`$ has length below $`L`$, thus belongs to $`\ker a`$. This would make the representative trivial in the quotient.

For $`D=(m,C)`$ write

```math
\Lambda_{v,D}=\{Bj:(C/D)\mid b_v j\},\qquad
\Lambda_{v,D}^*=\{\xi\in\Lambda_v^*:D\mid\eta_\xi\}.
```

The second identity follows by taking the annihilator of a subgroup of order $`D`$. When $`D\le L^{o(1)}`$ the shortest length of $`\Lambda_{v,D}`$ tends uniformly to infinity, by the kernel hypothesis and the lower bound $`L/D`$ for all its vectors with nonzero projection on $`a`$.
