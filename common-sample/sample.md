# One sample for a whole ball of sums

[Main results and proof index](README.md)

For a finite nonempty set $`U`$ of positive integers put

```math
\mathcal B_N(U)=\left\{\sum_{u\in U}n_u u:
n_u\in\mathbb Z,\quad\sum |n_u|\le N\right\}.
```

Here $`N`$ tends to infinity through integers. All inclusions are in $`\mathbb Z`$.

**Theorem.** If $`\max U/\gcd U\le N^A`$ for fixed $`A\ge1`$, there are $`S\subset U`$ and positive integers $`H_s`$ with

```math
|S|\ll_A\log N,\qquad \sum_{s\in S}H_s\ll_A N,\qquad
\mathcal B_N(U)\subseteq
  \left\{\sum_{s\in S} c_s s:c_s\in\mathbb Z,\ |c_s|\le H_s\right\}. \tag{1}
```

In particular translating by $`\sum H_s s`$ gives representations by nonnegative sums with common support and caps $`2H_s`$. No bound on $`|U|`$ beyond finiteness is required.

We give a more general proof. Divide the integers by their common gcd, or by any common factor giving $`M=\max U\le N^A`$. Work first modulo $`M`$. For $`S\subset U`$ put

```math
P_S(a)=\{x\in\mathbb Z/M:\ \|xs/M\|\le a\ (s\in S)\}.
```

Suppose $`1\le J\le(\log_2 N)/4`$ and we are given an initial $`S_*\subset U`$ with

```math
|S_*|\le C J,\qquad
|P_{S_*}(2^J/(100N))|\le\exp(CJ). \tag{2}
```

Then (1) holds with $`|S|\ll_{A,C} J`$ and $`\sum H_s\ll_{A,C}N`$. Indeed the ordinary theorem follows by taking $`S_*=\varnothing`$, $`J=\lfloor(\log_2 N)/4\rfloor`$ and sufficiently large $`C`$ depending only on $`A`$. The [return application](applications.md) uses $`J=O(\sqrt{\log N})`$.

## 1. Weighted tests

In a finite list of tests assign a speed $`s_i\in U`$ and tolerance $`0<a_i\le N^{-1/2}`$ to each entry. Repetitions are allowed. Write

```math
R(x)^2=\sum_i \|xs_i/M\|^2/a_i^2,\qquad
P(r)=\{x:R(x)\le r\},\qquad Z=\sum_{x\bmod M}e^{-R(x)^2}.
```

The empty list gives $`R=0`$. Fix an integer $`d>8(A+1)`$. Uniformly for $`0<r\le R_0\le N^{1/8}`$,

```math
|P(R_0)|\le (1+2R_0/r)^d |P(r)|. \tag{3}
```

The same estimate holds for a maximum of the normalized errors instead of their Euclidean norm. Indeed take signed residual vectors $`(xs_i/M-\operatorname{round}(xs_i/M))_i`$ for $`x\in P(R_0)`$. Every $`d`$-rowed minor of the array is a multiple of $`1/M`$, by multilinearity and rank one of the noninteger part. Its magnitude is at most $`d!N^{-3d/8}<1/M`$, so the vectors span a space of dimension below $`d`$. After scaling each coordinate by $`1/a_i`$, take a maximal $`r`$-separated family in the given norm. Packing radius $`r/2`$ balls in that space bounds its size by $`(1+2R_0/r)^d`$. Assign every point to a family member within $`r`$. Subtracting the corresponding group element puts all assigned points in $`P(r)`$ by the circle distance bound, proving (3), even when the residual map has a kernel.

It follows that

```math
e^{-1}|P(1)|\le Z\ll_A |P(1)|. \tag{4}
```

Use (3) on dyadic shells to $`N^{1/8}`$, and bound the larger tail by $`N^A e^{-N^{1/4}}`$.

Fix $`L\ge1`$ depending only on $`A`$, chosen in §3. At a scale $`a`$ add a new test $`w\in U`$ with tolerance $`a`$ whenever some $`x\in P(L)`$ has $`\|wx/M\|>4a`$. Each addition decreases $`Z`$ by at least a fixed positive fraction depending only on $`A,L`$. Indeed for every $`y\in P(1)`$ at least one of $`y,y+x`$ fails the added test by more than a factor two. Both have old norm at most $`L+1`$, and each group element occurs at most twice in all these pairs. Thus the decrease is at least

```math
\tfrac12(1-e^{-4})e^{-(L+1)^2}|P(1)|
```

and (4) applies. This procedure terminates since $`Z\ge1`$. At termination $`P(L)\subseteq P_U(4a)`$.

## 2. The total cost

Take $`a_j=2^j/(100N)`$ for $`0\le j\le J`$. Start with the given tests in $`S_*`$ at tolerance $`a_J`$. Perform §1 at $`a_J,a_{J-1},\ldots,a_0`$, keeping all tests with their original tolerances. Let $`k_j`$ count tests assigned tolerance $`a_j`$, counting the initial tests in $`k_J`$. Initially $`Z\ll_A\exp(CJ)`$ by (2), (4), since $`P(1)\subseteq P_{S_*}(a_J)`$. Hence $`k_J=O_{A,C,L}(J)`$.

Put $`A_j=|P_U(a_j)|`$ and $`h_j=\sum_{i=j}^J4^{j-i}k_i`$. For the potential $`Z_j`$ at the end of stage $`j`$ we have

```math
A_j(1+\sqrt{h_j})^{-d}\ll_A Z_j\ll_A A_j. \tag{5}
```

For the upper bound use $`P(1)\subseteq P_U(4a_j)`$ and (3) for the maximum norm on all labels, then (4). For the lower bound every point of $`P_U(a_j/\max(1,\sqrt{h_j}))`$ has weighted Euclidean norm at most one. Apply the same comparisons. Moreover $`A_{j+1}\le5^d A_j`$ by (3). Therefore the geometric decreases of §1 and (5) give, for $`j<J`$,

```math
k_j\le C_1+C_1\log(1+h_j)\le C_2+h_j/2,
  \qquad h_j=k_j+h_{j+1}/4.
```

Thus $`h_j\le 2C_2+h_{j+1}/2`$, giving $`k_j\le h_j\ll1+J2^{j-J}`$. In particular

```math
\sum_j k_j\ll J,\qquad
\sum_j k_j2^{-j}\ll 1+J(J+1)2^{-J}\ll1. \tag{6}
```

## 3. Representing the target

For each test with tolerance $`a_i`$ in §1's notation set $`B_i=\lceil 1/a_i\rceil`$. Use independent integer coefficients formed by summing $`d+1`$ independent differences of two independent uniforms on $`0,\ldots,B_i-1`$. For the sum of these coefficients times their respective speeds, the characteristic function on the cyclic group is

```math
\Phi(x)=\prod_i
  \left| B_i^{-1}\sum_{\ell=0}^{B_i-1}e^{2\pi i\ell s_i x/M}\right|^{2(d+1)}.
```

There is a small $`c=c(d)>0`$ such that

```math
\Phi(x)\ge1/2\ \text{if }R(x)\le c,\qquad
0\le\Phi(x)\le(1+c R(x)^2)^{-(d+1)}. \tag{7}
```

Indeed for $`B\ge8`$ and $`\theta=\|t\|`$, use the squared normalized sum $`F_B(t)`$. Averaging $`1-\cos(2\pi(\ell-\ell')t)`$ over two uniforms gives $`1-F_B(t)\ll B^2\theta^2`$. If $`B\theta\le1`$ the reverse estimate follows by using just differences of magnitude in $`[B/4,B/2]`$. For $`B\theta\ge1`$, the geometric sum gives $`F_B(t)\le1/(4B^2\theta^2)`$. Thus $`F_B(t)\le(1+c'B^2\theta^2)^{-1}`$ for an absolute $`c'>0`$. Use $`1/a_i\le B_i\le 2/a_i`$, the product bound by the sum of the individual losses near zero, and $`\prod(1+u_i)\ge1+\sum u_i`$ for $`u_i\ge0`$.

Now $`\sum_{P(c)}\Phi\gg_A |P(1)|`$ by (3). The tail $`\sum_{R(x)>L}\Phi`$ is at most a quarter of this sum for a sufficiently large fixed $`L=L(A)`$. Use (3), (7) on dyadic shells up to $`N^{1/8}`$, with cost $`O_A(L^{-d-2})|P(1)|`$, and bound the remaining tail by $`O_A(N^{A-(d+1)/4})=o(1)`$. These estimates are uniform in the list built with that $`L`$.

For any $`n\in\mathcal B_N(U)`$ and $`x\in P(L)`$, termination gives

```math
\|nx/M\|\le 4N a_0=1/25.
```

Thus $`\sum_x\Phi(x)\cos(2\pi nx/M)>0`$. Fourier inversion gives a representation of $`n`$ modulo $`M`$ with absolute coefficients at test $`i`$ bounded by $`(d+1)B_i`$. These bounds sum to $`O_{A,C}(N)`$ by (6). Combine repetitions by adding their bounds. Since $`|n|\le NM`$ and all speeds are at most $`M`$, the remaining multiple of $`M`$ is corrected with a common bound $`N+\sum_i(d+1)B_i`$ on the extra coefficient at $`M`$. Include $`M`$ in the sample. This proves (1), after restoring any common factor.
