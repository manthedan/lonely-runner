# Divisor restrictions when the labels are large

[Main statements](README.md)

Fix $`C>1`$, $`A>1`$ and keep the convention $`P\to\infty`$, $`\log N/\log P\to\infty`$. A loss of $`P^{o(1)}`$ will be called subpower. Our integer lists lie in $`[1,NP^C]`$, with distinct labels in each list, and may be restricted before any estimate.

## 1. Effective marks

At a label $`v`$ let the mark at numerator $`m`$ be $`p_v((v,m))\in[0,1]`$, where $`p_v`$ is nonincreasing under divisibility on the divisors of $`v`$. Let $`\alpha_v`$ be its mean over $`m\bmod v`$. This includes the usual winner mask, even when the election contains additional labels. Put

```math
D=\exp((\log\log P)^2).
```

Outside $`O_{C,A}(N P^{-A})`$ exceptional integers $`v`$, independently of the marks, every such function has a nonnegative majorant

```math
M_v(m)=\sum_{\substack{a\mid v\\a\le D^2}} c_v(a)\,\mathbf 1_{a\mid m},\qquad
\sum_a |c_v(a)|\le D^4,\qquad
\sum_a c_v(a)/a=\alpha_v+o(1), \tag{1}
```

with uniform error. The coefficients may have either sign. No bound on the full divisor count of $`v`$ is used.

To prove (1), put $`T=(C+A+1)\log P`$ and $`\sigma=1/\log\log P`$. By [grid election, upper bound §2](../grid-election/upper.md#2-a-small-moment-of-the-numerator-gcd), the moment
$`\mathbb E_{m\bmod v}(v,m)^\sigma`$ is bounded outside $`O(NP^C e^{-2T})`$ integers $`v`$, since $`T^\sigma`$ and $`\sigma\log T`$ stay bounded. Thus the exceptional event $`(v,m)>D`$ has probability $`O(1/\log P)`$.

Every $`p_v`$ is an average of its zero-one level sets, all closed downwards under divisibility. For a level set $`p`$ use the square in [prime-window transfer §1](../prime-window/transfer.md#1-a-divisibility-majorant),

```math
M_{v,p}(m)=
  \left(\sum_{\substack{d\mid(v,m)\\d\le D}}(\mu*p)(d)\right)^2
```

with $`\mu`$ the arithmetic Möbius function. This equals one when $`p((v,m))=1`$ since then every divisor has value one. It is nonnegative otherwise and equals the mark for $`(v,m)\le D`$. Its expansion has the stated support and absolute coefficient bound by $`\sum_{d\le D}\tau(d)\le D^2`$. Put $`T_D(x)=\#\{d\le D:d\mid x\}`$. Since $`\tau(d)\le T_D((v,m))`$ for every contributing $`d`$, the square is at most $`T_D((v,m))^4`$. For each fixed $`k`$,

```math
\mathbb E_{m\bmod v} T_D((v,m))^k
  \le\sum_{d_1,\ldots,d_k\le D}\frac1{\operatorname{lcm}(d_1,\ldots,d_k)}
  \le(\log(2D))^{O_k(1)}
```

by expanding and using the elementary Euler product in [speed energy §1](../speed-energy/README.md#1-a-harmless-deletion). Cauchy–Schwarz with $`k=8`$ bounds the mean excess by
$`O((\log(2D))^{O(1)}(\log P)^{-1/2})=o(1)`$.
Average over the levels to prove (1).

## 2. Bounded primes and large gcds

For any fixed $`B`$, discard also $`O(NP^{-A})`$ integers from $`[1,NP^C]`$ so each remaining $`v`$ has $`P^{o(1)}`$ divisors through $`P^B`$ and $`o(\log P)`$ distinct prime factors through $`P^B`$. The proof of [speed energy §1](../speed-energy/README.md#1-a-harmless-deletion) applies with arbitrary fixed $`C,A`$ by increasing the fixed moment at each tolerance before diagonalizing. Division by a divisor preserves both conclusions, and multiplication by a positive integer $`\le P^{O(1)}`$ does too, by the elementary divisor bound. We may arrange the properties simultaneously for all fixed $`B`$.

Suppose a bounded number of exact positive pair or triple gcd tests is needed on a Cartesian product of three lists, which may already have been divided by fixed role-specific divisors. For an indicated gcd $`e`$ first require individual divisibility by $`e`$. On the quotients use the separated [bit weights](../prime-window/transfer.md#3-linear-restrictions) independently at all primes $`\le P^B`$. At a pair choose a uniform vector from $`\{(0,1),(1,0)\}`$. At a triple choose a uniform vector of three bits of even parity. Multiply the corresponding role weight by twice its bit when the prime divides the quotient. These operations have subpower cost and the expected product of their weights is precisely the indicator that the gcd conditions hold at every tested prime. Each nonzero realization has this support.

For any two lists the number of pairs sharing any divisor larger than $`P^B`$ is at most

```math
\sum_{d>P^B}\left\lfloor NP^C/d\right\rfloor^2
  \ll N^2 P^{2C-B}. \tag{2}
```

The same bound holds in fixed divided coordinates. In particular any untreated failure of a bit test lies above a pair of this kind.

The following observation explains the use of (2) before and after separated estimates. For each of at most $`P^{D_0}`$ data choices with fixed $`D_0`$, let all label weights be bounded by $`P^{D_0}`$ and suppose the count is a sum over

```math
\sum_i w_i A_i=0,\qquad 1\le |A_i|\le P^{D_0},
```

with distinct labels $`w_i`$ in each list and normalization at most $`P^{D_0}/N^2`$. At a fixed bad pair and fixed coefficients the third label is determined, so the total error from (2) is $`O(P^{2C-B+8D_0})`$. Likewise a sum over all label triples with kernel bounded by $`P^{D_0}/N^3`$ has error $`O(P^{3C-B+5D_0})`$ including the data and weights. One can therefore start with exact gcd restrictions on nonzero coefficient counts, use the finite bits on those counts, and restore exact gcds on the resulting continuous main terms and other uniformly bounded kernels. Choose $`B`$ larger than all the fixed powers needed for these operations and the desired saving. This argument also applies if the weights are realized bit products, increasing $`D_0`$ by one for subpower factors.
