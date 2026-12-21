# A tensor equation tested with product rectangles

## 1. Hypotheses

Take $`N,D\to\infty`$ with $`D=N^{o(1)}`$ and $`\max_{a\le N^{10}}\tau(a)\le D^{o(1)}`$, where $`a`$ ranges over positive integers. In this chapter $`\lesssim`$ permits only $`D^{o(1)}`$ losses. Use the same convention in $`\gtrsim`$ and $`\asymp_*`$, the latter for two-sided comparisons. All these estimates are uniform on the indicated families.

Use three lists of positive integers with $`\lesssim N`$ distinct labels each, of the forms

```math
v_1=z\lesssim N^2,\qquad
v_2=b u,\qquad v_3=c v,\qquad
b,c,u,v\asymp_* N,\quad
(b,c)\lesssim1,\quad (z,bc)\lesssim1. \tag{1}
```

Here $`b,c`$ are positive integer steps common to the respective lists. For a fixed $`\epsilon>0`$ suppose

```math
\#\{z\in g[1,N^{1+\epsilon}]\}\le N^{1-\epsilon}
  \quad\text{for every integer }g\ge1. \tag{2}
```

As usual $`g[1,L]`$ uses integer indices from $`1`$ to $`\lfloor L\rfloor`$.

Give the labels complex weights $`|f_i(v_i)|\lesssim1`$ such that every triple in the support is primitive, meaning $`\gcd(v_1,v_2,v_3)=1`$. Take primes $`\pi\in[D,2D]`$ coprime to $`bc`$ with arbitrary weights $`|a_\pi|\lesssim1`$. Let $`\psi_i`$ be smooth functions on the line supported on $`[-S,S]`$ with $`S\lesssim1`$, with derivative bounds $`\lesssim1`$ at each fixed order.

**Proposition.** With $`\mathbf y=\mathbf v/N^2`$, one has, for some $`\gamma>0`$,

```math
\begin{aligned}
  &\frac1{N^3}\sum_{\mathbf v,\mathbf m:\,\mathbf m\cdot\mathbf v=0,\ m_1m_2m_3\ne0}
    \left(\sum_{\pi\mid m_1}a_\pi\right)
    \prod_i f_i(v_i)\psi_i(m_i/N)\\
  &\quad=\left(\sum_\pi\frac{a_\pi}{\pi}\right)
    \frac1{N^3}\sum_{\mathbf v}\frac{\prod_i f_i(v_i)}{|\mathbf y|}
    \int_{\mathbf y^\perp}\prod_i\psi_i(t_i)\,d\mathcal H^2(\mathbf t)
    +O(D^{-\gamma}).
\end{aligned} \tag{3}
```

The vectors $`\mathbf m`$ are integral and the planes use Euclidean area. The power saving is uniform along all the choices satisfying the hypotheses with fixed $`\epsilon`$, in the sense of subsequence contradiction.

Suppose otherwise and take a sequence with absolute discrepancy $`\gtrsim1`$. Choose $`T\to\infty`$ with $`T=D^{o(1)}`$ so large that all losses in (1), in the data and divisor bounds and in this lower bound are $`T^{o(1)}`$. The choice may include all fixed derivative orders by a diagonal selection. In particular $`b,c,u,v`$ are now within factors $`T^{o(1)}`$ of $`N`$.

Set $`e(t)=\exp(2\pi i t)`$ and

```math
G_1(\theta)=\frac1N\sum_{z,\pi} f_1(z)a_\pi
\sum_{n\in\mathbb Z\setminus\{0\}}\psi_1(\pi n/N)e(\pi n z\theta).
```

Define $`G_2,G_3`$ similarly with $`z`$ replaced by $`v_i`$, $`\psi_1,f_1`$ by $`\psi_i,f_i`$ and the prime replaced by a single multiplier $`1`$ of weight one. The first term of (3) equals $`\int G_1G_2G_3`$ on the circle. Each $`\int |G_i|^2\le T^{o(1)}`$ by Parseval, since there are at most $`N^2 T^{o(1)}`$ summands and each nonzero frequency has multiplicity $`T^{o(1)}`$ by the divisor bound.

## 2. Conditioning and the scalar arcs

Write

```math
g=(b,c),\qquad B=b/g,\quad C=c/g,\qquad L=g B C.
```

Condition on $`x=L\theta\bmod1`$. Thus $`\theta=(x+j)/L`$ with $`j`$ uniform modulo $`L`$. The two scalar variables

```math
\beta_2=b\theta=(x+j)/C,\qquad
\beta_3=c\theta=(x+j)/B
```

are independent conditionally on $`x`$, each uniform over its lifts modulo one. They use independent coordinates $`j\bmod C`$, $`j\bmod B`$.

We describe one of these last two positions, suppressing its index. Write $`\beta`$ for the corresponding scalar variable, $`q_0=C`$ or $`B`$ for its lift denominator, and $`u\asymp_* N`$ for the inner indices. The scalar expression is

```math
F(\beta)=\frac1N\sum_u f_u\sum_{n\ne0}\psi(n/N)e(nu\beta).
```

Use arcs at reduced fractions

```math
\|\beta-r/t\|\le W_t/N^2,\quad W_t=T\big(N(t,q_0)/t^2\big)^{1/8},\quad
t^2/(t,q_0)\le N/T^{10}. \tag{4}
```

They are disjoint since $`t\le N/T^{10}`$ and $`W_t\le T(N/t)^{1/8}`$.

On such an arc let $`Z`$ keep the labels $`t\mid u`$ **including** their $`n=0`$ terms, and let it vanish elsewhere. Put $`U=F-Z`$. We claim

```math
\begin{aligned}
  |Z|&\le T^{o(1)}N/t\quad\text{on its arc},\\
  \int |Z|^2&\le T^{10+o(1)},\qquad
    \sup_x\mathbb E_{j\bmod q_0}|U((x+j)/q_0)|^2
    \le T^{10+o(1)}.
\end{aligned} \tag{5}
```

The amplitude follows by counting multiples of $`t`$. The integrated bound follows from the last assertion by the triangle inequality and the integrated square bound on $`F`$ in §1.

For the last assertion, the subtraction of all $`n=0`$ terms costs $`T^{o(1)}`$ pointwise. Poisson summation bounds the remaining full sum at each $`u`$ after the factor $`1/N`$ by

```math
T^{o(1)}(1+N\|u\beta\|)^{-10}.
```

The number of indices with $`N\|u\beta\|\le R`$, for $`1\le R\le N`$, is $`O(R T^{o(1)})`$ if the points

```math
(u,h)\in\mathbb Z^2,\qquad |u|\le\max u,\qquad
|u\beta-h|\le R/N
```

span the plane, by triangulation. Otherwise the relevant points lie on a line of primitive integer direction $`(t,r)`$ with $`t>0`$ whenever any label is present.

Use dyadic $`R`$ with $`R/2<N\|u\beta\|\le R`$, including the full range through $`1`$ at $`R=1`$. The spanning cases cost at most $`T^{o(1)}`$ pointwise after summing. In a collinear case take $`e_0=(t,q_0)`$. Then the line direction gives

```math
\|\beta-r/t\|\le R T^{o(1)}/N^2,\qquad
\text{amplitude}\ \le T^{o(1)}R^{-10} N/t,
```

by $`u=N T^{o(1)}`$ and $`t\mid u`$. Unless

```math
N e_0/t^2\le T^{10}+R^8, \tag{6}
```

the line contribution is absent, since the reduced fraction then satisfies (4) and all its multiples were deleted.

Fix $`e_0\mid q_0`$ and $`t\asymp J`$ dyadic. The projected fractions $`q_0 r/t`$ modulo one have reduced denominators $`t/e_0`$ and must be within $`R T^{o(1)}/N`$ of $`x`$. By separation there are at most

```math
T^{o(1)}\left(1+\frac{R J^2}{N e_0^2}\right)
```

possible projected fractions. For each, the denominator $`t`$ is fixed and at most $`e_0`$ original fractions are possible. Each gives $`T^{o(1)}`$ lifts since $`R\le N`$ and $`q_0\le N T^{o(1)}`$. Thus this part of the conditional mean square is at most

```math
T^{o(1)} R^{-20}\left(\frac{N e_0}{J^2}+\frac R{e_0}\right)
  \ll T^{o(1)}R^{-20}(T^{10}+R^8)
```

by (6). This proves (5) by the triangle inequality. The divisor and dyadic counts are $`T^{o(1)}`$, since even $`\log N`$ is bounded by the maximum divisor count up to $`N^{10}`$.

## 3. The rectangle estimate

With the subscripts restored, expand $`G_i=Z_i+U_i`$ for $`i=2,3`$. We treat any term with at least one residual factor $`U_i`$. Write $`A_i(x)`$ for the conditional square root of the mean square of the selected factor at position $`i`$. Then (5) implies

```math
\int A_2^2 A_3^2\le T^{20+o(1)} \tag{7}
```

since one factor has the uniform bound and the other the integrated one.

In this term we may omit from $`G_1`$ all $`n`$ with $`(n,bc)>T^{100}`$. In fact at fixed $`\pi`$ there are at most $`N T^{-100+o(1)}/D`$ such $`n`$ in the support, by summing over divisors of $`bc`$. The omitted part has integrated square at most $`T^{-100+o(1)}`$ as in §1. The product of the other two factors has integrated square given by (7), by conditional independence, proving negligibility by Cauchy.

Separate positive and negative $`n`$ and treat one sign $`\sigma`$ at a time. Given $`x`$ and $`j\bmod BC`$, average over the remaining $`g`$ lifts. The two scalar factors are unchanged. In $`G_1`$ only frequencies with $`g\mid\pi n z`$ survive. Split by $`g_1=(z,g)`$ at subpower cost. Since $`(\pi,g)=1`$, the remaining expression at one such choice is

```math
\mathcal K_x(j)=\frac1N\sum_{w\in W} \alpha_w
e\left(\frac{\sigma w(x+j)}{BC}\right),
  \qquad
w=\pi \frac{|n|}{g/g_1}\frac z{g_1}.
```

The frequencies $`w`$ are positive integers, and $`|\alpha_w|\le T^{o(1)}`$ by the divisor bound. Also $`(w,BC)\lesssim1`$ by (1) and the cutoff. The list $`z/g_1`$ satisfies (2) and has $`\lesssim N`$ distinct labels, and the two other factors in $`w`$ have sizes $`\lesssim D`$ and $`\lesssim N/D`$.

View $`\mathcal K_x`$ as a matrix on $`(j\bmod B,j\bmod C)`$ acting by normalized summation in the second coordinate and use normalized Hilbert norms. With $`\|\cdot\|_{\mathrm{op}}`$ the resulting operator norm, we have

```math
\begin{aligned}
  \int_0^1\|\mathcal K_x\|_{\mathrm{op}}^4\,dx
  &\le\int_0^1\operatorname{tr}\big((\mathcal K_x\mathcal K_x^*)^2\big)\,dx\\
  &\le \frac{T^{o(1)}}{N^4}
    \#\big\{(w,l,m)\in\mathbb Z^3:
    w,w+B l,w+C m,w+B l+C m\in W\big\}.
\end{aligned} \tag{8}
```

Indeed the trace is the average over the four corners of a rectangle of two entries and two conjugate entries in alternating order. In the expansion, each repeated coordinate enforces agreement of the frequencies modulo its modulus by the Chinese remainder theorem. Thus their alternating sum is a multiple of $`BC`$. Integration in $`x`$ now forces that sum to be **zero**, giving exactly the rectangle condition on the right. This uses no assumption on the uniqueness of $`w`$ in a given residue class.

By the [rectangle inverse theorem](../rectangle-inverse/README.md#1-statement), the right side of (8) is $`O(D^{-\gamma_0})`$ for some $`\gamma_0>0`$. Otherwise there is a sequence with $`\gtrsim N^4`$ rectangles and hence $`N^{1-o(1)}`$ labels $`z/g_1`$ on a grid of length $`N^{1+o(1)}`$, contradicting (2).

The absolute conditional average of the product is bounded by $`\|\mathcal K_x\|_{\mathrm{op}} A_2(x)A_3(x)`$. Integrate by Cauchy and use (7)–(8). All these terms are negligible at the required precision, even after summing the $`T^{o(1)}`$ choices. Thus only

```math
\int G_1 Z_2 Z_3 \tag{9}
```

remains. In (9) keep the entire original $`G_1`$.

## 4. Distinct preimages

On (4) let the actual preimage of the central fraction be the unique point near $`\theta`$ mapped to $`r/t`$ by the relevant step. Use reduced representatives modulo one. Projecting these preimages by $`L`$ gives the fractions $`q_0 r/t`$ modulo one. Each is within

```math
\Delta_t=q_0 W_t/N^2
```

of $`x`$, with the appropriate $`q_0`$. Different preimages must give different projected fractions. Indeed equal projections would put distinct preimages at least $`1/L`$ apart, whereas the sum of their errors is at most $`(\Delta_{t_2}+\Delta_{t_3})/L=o(1/L)`$.

For fixed $`t_2,t_3`$, write $`q_2=C,q_3=B`$ and $`s_i=t_i/(t_i,q_i)`$. The projected denominators are $`s_i`$ and the conditional mean absolute contribution of either scalar factor per projected fraction is at most

```math
T^{o(1)} \frac{N (t_i,q_i)}{q_i t_i}
  = T^{o(1)}\frac{N}{q_i s_i}
```

by (5), the choice count of original fractions and the uniform lifts.

The number of distinct projected fraction pairs at distance at most $`\Delta_{t_2}+\Delta_{t_3}`$ is

```math
O(s_2 s_3(\Delta_{t_2}+\Delta_{t_3})).
```

The nonzero difference multiplied by $`s_2s_3`$ is divisible by $`(s_2,s_3)`$, and each value admits at most that many pairs. The intersection in $`x`$ has length at most $`2\min(\Delta_{t_2},\Delta_{t_3})`$. Conditional independence therefore gives for this denominator pair

```math
\int |Z_2 Z_3|\mathbf1_{\mathrm{different}}
  \le T^{o(1)} W_{t_2} W_{t_3}/N^2.
```

In either position sum $`W_t`$ over (4). Writing $`t=e_0 s`$, $`e_0=(t,q_0)`$, gives

```math
\sum_t W_t
  \le T\sum_{e_0\mid q_0}
(N/e_0)^{1/8}
\sum_{s\le\sqrt{N/e_0}/T^5}s^{-1/4}
  \le T^{-11/4+o(1)}\sqrt N.
```

Using $`|G_1|\le N T^{o(1)}`$ by direct summation, the portion of (9) on different preimages is $`O(T^{-11/2+o(1)})`$.

## 5. Matching preimages

Fix a triple on the primitive support and a prime $`\pi`$, temporarily removing the weights and $`N^{-3}`$. Put

```math
M=(v_2,v_3),\qquad M_\pi=(\pi z,M).
```

At a common preimage $`r/q`$ in lowest terms, the scalar denominators are $`q/(q,b)`$ and $`q/(q,c)`$. The central label restrictions therefore say exactly $`q\mid M`$.

Use $`s=N^3(\theta-r/q)`$. The two central strips require

```math
|s|\le \min(N W_{t_2}/b,N W_{t_3}/c),
```

an upper endpoint independent of the reduced numerator and lying between $`T^{1-o(1)}`$ and $`N^{1/4}`$ for large $`N`$. The differential in this coordinate supplies a factor $`1/N`$ for each multiplier sum. The last two normalized sums at this preimage are exactly

```math
\frac1N\sum_{m\in\mathbb Z}
\psi_i(m/N)e(s y_i m/N),\qquad i=2,3.
```

By Poisson summation, throughout the strips they equal

```math
J_i(s)=\int_{\mathbb R}\psi_i(t)e(s y_i t)\,dt
```

up to $`O(N^{-10})`$, and are bounded by $`T^{o(1)}(1+|s|)^{-5}`$, using $`y_i=T^{o(1)}`$ and $`y_i^{-1}=T^{o(1)}`$. Use the same definition of $`J_1`$ in the first position. We need only $`|J_1|\le T^{o(1)}`$.

At the first multiplier $`n\ne0`$ the sum over reduced numerators at any eligible $`q`$ gives a Ramanujan sum of magnitude at most $`(q,\pi z n)`$. Its average on $`1\le |n|\ll N/\pi`$ is at most $`T^{o(1)}(q,\pi z)`$ by summing over divisors and counting multiples. Summing the $`T^{o(1)}`$ possible $`q`$, integrating the decaying bound on the other factors and taking the first normalized multiplier sum costs at most

```math
T^{o(1)}M_\pi/\pi. \tag{10}
```

By primitivity, $`M_\pi=1`$ unless $`\pi\mid v_2,v_3`$, in which case $`M_\pi=\pi`$. At most $`N T^{o(1)}/\pi`$ labels at each of these positions are multiples of $`\pi`$. Thus these exceptions cost $`D^{-1+o(1)}`$ overall by (10), after restoring all weights, normalization and the sum over primes. On the continuum side

```math
\frac1{|\mathbf y|}\int_{\mathbf y^\perp}\prod_i\psi_i(t_i)\,
d\mathcal H^2(\mathbf t)
  =\int_{\mathbb R}\prod_i J_i(s)\,ds
```

by Fourier inversion in a coordinate with $`y_i^{-1}\le T^{o(1)}`$. This is $`O(T^{o(1)})`$, so the same exceptions are negligible there too.

Discard $`M>D^{1/4}`$ for the rest using (10). Indeed for each $`v_2`$, a divisor $`M`$ with $`M/(M,c)>D^{1/8}`$ allows at most $`N T^{o(1)}/D^{1/8}`$ choices of the inner $`v`$ at position three. Otherwise a divisor of $`c`$ larger than $`D^{1/8}`$ divides $`b u`$, giving at most $`N T^{o(1)}/D^{1/8}`$ choices of $`u`$ per such divisor since $`(b,c)=T^{o(1)}`$. This also suffices on the continuum side.

Now every $`q\mid M`$ satisfies both cutoffs (4). Restrict first to $`|s|\le T^{1/2}`$, common to all the strips. The tails cost $`O(T^{-3+o(1)}/\pi)`$ before weights and normalization, by the same argument as in (10).

In the first position sum over all reduced numerators at all $`q\mid M`$. This gives

```math
\sum_{l\bmod M} e(\pi z n l/M)=M\mathbf1_{M\mid n}
```

using $`M_\pi=1`$. Thus the first normalized multiplier sum becomes

```math
\frac M N\sum_{n'\ne0}
\psi_1(\pi M n'/N)e(s y_1 \pi M n'/N)
  =\frac{J_1(s)}{\pi}+O(N^{-1+o(1)}).
```

Indeed the effective length $`N/(\pi M)`$ is $`N^{1-o(1)}`$, so Poisson summation gives arbitrary power accuracy for the sum including zero. The stated error covers the omission. Integrating the three factors and restoring the tails in $`s`$ by rapid decay gives exactly the continuum expression divided by $`\pi`$ up to the errors just bounded.

Since $`\sum_\pi1/\pi\ll1`$, summing and restoring all weights and normalization leaves an error smaller than the supposed discrepancy, which was at least $`T^{-o(1)}`$. This proves (3).
