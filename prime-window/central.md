# The two-center calculation

[Main results and proof index](README.md)

Use the three roles with $`H=h_1\ge h_2\ge h_3`$, in the original range of [Decomposition](decomposition.md), with $`N\le P^4`$. Let $`v_i`$ be the labels, $`f_i`$ their coefficients, $`\psi_i`$ the smooth tests supported inside fixed compact subintervals of $`(0,\infty)`$. As in [Mixed](mixed.md), each prime through $`P^{110}`$ is excluded from at least one support. In particular every contributing triple is primitive. Write

```math
\begin{gathered}
x_i=v_i/(NH),\qquad T_i=Q_iH/h_i,\qquad
T_*=\min_i T_i,\qquad \Lambda=T_* /(Q_1Q_2Q_3),\\
Y_i=\max(h_j,h_k),\qquad
d_i=(v_j,v_k)\qquad(\{i,j,k\}=\{1,2,3\}).
\end{gathered}
```

We restrict to pieces with $`Q_1\gg H/h_2`$ and the two largest values of $`h_i/Q_i`$ comparable, with fixed constants determined by the supports. Choose these comparison constants wide enough that excluded pieces have no solution to the full signed relation on the supports. Thus both the discrete sum and the corresponding continuous expression vanish on them. Thus $`\min(T_i,T_j)\asymp T_*`$ at every pair. We have

```math
\Lambda\ll\min\left(1, H/(Y_i Q_i)\right)
  \qquad\text{for every }i. \tag{1}
```

Indeed $`T_*\le Q_1`$, and we can also bound $`T_*`$ by the scale at a position of height $`Y_i`$.

## 1. Tests and conclusion

An ordinary window $`\mathcal D_i`$ here consists of primes of exponent between fixed positive $`\omega`$ and $`.001`$, with reciprocal sum $`\ll1`$. The ordinary windows are disjoint, and for each of their primes $`\pi`$ every support has fewer than $`N\pi^{-1/3}`$ labels divisible by $`\pi`$. Use either of the following settings.

* All positions use ordinary tests. We also allow the signed second product of [Diagonal](diagonal.md), averaged over all the signs.
* One position $`a`$ uses a fixed divisor test as in [Short](short.md) and the others use ordinary tests. Write $`D=d_a`$ on the whole product of supports, and assume

```math
D\le Y_a H^{-\rho} \tag{2}
```

for some fixed $`0<\rho<.01`$.

Call a label triple exceptional if

```math
Y_i/d_i < H^{.005}\quad\text{at some ordinary position }i. \tag{3}
```

Use $`\eta`$ in Decomposition smaller than $`\min(\rho,\omega)/100`$. Write

```math
F_i(u)=\int_0^\infty\psi_i(y)e(\pm y u x_i/Q_i)\,dy,
  \qquad
\Xi(\mathbf v)=\int_{\mathbb R}\prod_i F_i(u)\,du/(Q_1Q_2Q_3)
```

with the same signs as the multiplier sums. Thus $`|\Xi|\ll\Lambda`$ by smooth decay.

Consider separately each of the four integrals

```math
\mathcal I(Z_i Z_j B_k),\qquad
\mathcal I(Z_1 Z_2 Z_3). \tag{4}
```

They each equal

```math
\frac{\prod_{i\ {\mathrm{ordinary}}}\ \sum_{\pi\in\mathcal D_i}\pi^{-1}}
{N^3}
\sum_{\mathbf v}\Xi(\mathbf v)\prod_i f_i(v_i) \tag{5}
```

up to an error bounded by

```math
O(\mu H^{-c})+
  O\left(\frac{\Lambda}{N^3}\sum_{\mathbf v\ {\mathrm{exceptional}}}
  \prod_i |f_i(v_i)|\right). \tag{6}
```

Here $`c>0`$ may depend on the displayed positive margins. In the averaged signed product all four terms are $`O(\mu H^{-c})`$. The assertion uses no inverse estimate on the number of exceptional triples.

## 2. A summand at fixed labels and primes

In the unsigned case fix one prime $`\pi_i`$ in each ordinary test. Write $`P_i=\pi_i`$ at these positions and $`P_a=D`$ if there is a fixed test. In the signed case taking the expectation in each integral of (4) first forces the same auxiliary prime $`\pi`$ at all three positions. With $`a`$ now the distinguished light position, put $`P_a=\pi`$ and $`P_i=\pi\pi_i`$ at the other two positions. Thus always the multiplier in position $`i`$ is a multiple of $`P_i`$.

At fixed labels use

```math
W_i=P_iv_i,\qquad G=(W_1,W_2,W_3),\qquad G_{ij}=(W_i,W_j).
```

Let $`D_*`$ be one for three ordinary tests, $`D`$ for a fixed divisor, and $`\pi`$ in the averaged signed product. It divides every $`W_i`$. Put

```math
A_i=H/(Q_iP_i),\qquad
S_i(u)=\frac1{A_i}\sum_{n\ge1}
\psi_i(n/A_i)e(\pm (n/A_i)u x_i/Q_i).
```

The normalized sum is zero if $`A_i`$ is sufficiently small, and bounded uniformly for every $`A_i`$. With the label weights $`\prod f_i(v_i)/N^3`$ set aside, a center at $`i`$ brings $`S_i(u)/(Q_iP_i)`$ on $`|u|\le H^\eta T_i`$ when $`q\mid W_i`$.

The summand at these fixed labels and primes of any integral in (4) is bounded in absolute value by

```math
\lesssim H^\eta\Lambda\,G/(P_1P_2P_3). \tag{7}
```

For three centers sum over $`q\mid G`$. For a central pair, sum over $`q\mid G_{ij}`$ and use the full sum over reduced numerators at each allowed offset. In the remaining role this inserts the Ramanujan sum at $`n W_k`$, of absolute value $`\lesssim (nW_k,q)`$. Since $`(W_k,q)\mid G`$,

```math
\frac1{A_k}\sum_{1\le n\ll A_k} (nW_k,q)
  \lesssim G
```

by expanding a gcd in divisors. The interval of integration has length $`O(H^\eta T_*)`$. This proves (7), since all gcds in use are polynomially bounded and have subpower divisor counts.

## 3. Exceptional prime coincidences

For each ordinary prime $`\pi_i`$ that occurs at just one position, an extra factor $`\pi_i`$ in $`G/D_*`$ requires both other labels divisible by $`\pi_i`$. To verify this, divide all $`W_i`$ by $`D_*`$. Before inserting the remaining single-position prime factors, the resulting triple is primitive, including in the fixed case where the two labels at positions other than $`a`$ are divided by $`D`$. The only possible extra primes are the indicated ones, and no extra exponent can exceed one by primitivity.

Consequently when summing (7) the cost per label triple from all prime choices is $`\lesssim H^\eta\Lambda`$, and in the signed product $`\lesssim H^{\eta-\omega}\Lambda`$. Indeed the factor from $`\pi_i`$ sums with $`1/\pi_i`$ except for extra primes, in which case the number of possible choices is subpower by divisor counting on the other labels. In the signed product $`\sum_\pi 1/\pi^2\lesssim H^{-\omega}`$ remains. This proves the signed assertion after summing labels.

In the unsigned product the extra-prime cases cost $`O(\mu H^{-c})`$ in total. Fix one extra prime $`\pi_i`$, summing all others by the preceding bound. With $`\mu_{j,\pi_i},\mu_{k,\pi_i}`$ the corresponding normalized counts in the other roles, use

```math
\sum_{\pi_i}\mu_{j,\pi_i}\mu_{k,\pi_i}
  \lesssim \mu H^{-\omega/3}.
```

This follows from the prime mass hypothesis and divisor counting. On the remaining choices $`G=D_*`$. Exclude also any $`\pi_i`$ dividing **any** label; the reciprocal mass of these primes is $`\lesssim H^{-\omega}`$ for each fixed triple. The same exclusion in the main expression (5) costs just a power saving. We now have

```math
G=D_*,\qquad
G_{ij}/G=
\begin{cases}
  d_k,& k\ \text{ordinary},\\
  1,& k\ \text{fixed}.
\end{cases} \tag{8}
```

For the fixed case use $`(v_a,D)=1`$ by primitivity, and $`D=(v_j,v_k)`$ on the two remaining labels.

We can restore the central strips at every $`q`$ dividing $`G_{ij}`$ or $`G`$ without the common arc cutoff, using a power error. Indeed to violate that cutoff we need $`G_{ij}>H^{1.03}`$ since $`T_*\le Q_1\le H`$. Such incidences already cost $`O(\mu H^{-c})`$ by (7). To see this choose one index of the pair carrying just an ordinary prime, fix the opposite label and list all divisors $`q>H^{1.03}`$ of its $`W`$. The first label must be divisible by $`q/(q,P_i)`$, giving normalized count $`\lesssim H^{-.029}`$. The opposite label count is $`\le\mu`$, and all reciprocal factors sum at subpower cost by (8). This argument bounds both the original and the enlarged integrals, as well as the associated main terms.

## 4. Exact summation and real inversion

Put $`J=G_{ij}/G`$. The sum of the rational phases of the remaining role over all reduced numerators of orders $`q\mid G_{ij}`$ is

```math
\sum_{\ell\bmod G_{ij}}
e(\pm \ell n W_k/G_{ij})
  = G_{ij}\mathbf1_{J\mid n}.
```

The strip is common to these terms. Hence the exact two-center summand on the enlarged domains is

```math
\frac{G}{\prod_i Q_i P_i}
\int_{|u|\le H^\eta \min(T_i,T_j)}
S_i(u) S_j(u) S_{k,J}(u)\,du, \tag{9}
```

where $`S_{k,J}`$ uses $`A_k/J`$ in place of $`A_k`$ everywhere in $`S_k`$. For three centers the formula has $`J=1`$ and duration parameter $`T_*`$. All the $`S`$ functions remain bounded.

Choose $`0<\tau<\min(\rho,.004)/4`$ with $`10\eta<\tau`$. If $`\Lambda<H^{-\tau}`$, (7) and the bounds on (5) suffice. Otherwise (1) gives

```math
Q_i\ll H^{1+\tau}/Y_i.
```

Thus at each fixed-test position the effective interval length in (9) is $`\gg H^{\rho-\tau}`$ by (2), (8). At an ordinary position with $`Y_i/d_i\ge H^{.005}`$ it is $`\gg H^{.004-\tau}`$, even if that position uses $`J=d_i`$. The same lower bound holds at an ordinary central position if just $`Y_i\ge H^{.005}`$.

For a nonexceptional triple every position meets the corresponding lower bound. By Poisson summation on the strip, a function with such a length is $`F_i(u)`$ up to an arbitrary power saving. Indeed $`|u|x_i/Q_i\ll H^\eta`$ there, and $`\eta`$ is strictly below the length exponent. Extend the integral of the product of the three $`F_i`$ to the real line by rapid decay at the index attaining $`T_*`$. This gives $`\Xi(\mathbf v)G/\prod_i P_i`$ with a negligible error. Summing over primes gives precisely (5) on these labels, up to the power errors above.

For an exceptional triple with $`Y_1\ge H^{.005}`$, both central positions still meet length bounds, and the faster of those two supplies decay at scale $`\asymp T_*`$. This bounds (9) by $`O(\Lambda G/\prod_i P_i)`$, sufficient after summation. The same argument applies to three centers.

Finally suppose $`Y_1=h_2<H^{.005}`$. We can discard triples with either $`d_2`$ or $`d_3`$ at least $`H^{.2}`$ at power cost using (7). Indeed for a fixed fastest label, listing its divisors above this threshold gives at most $`N H^{-.195+o(1)}`$ possibilities for the other label in such a pair. Now positions two and three meet the length bounds in (9), even after the possible $`J`$ modification. Since two $`T_i`$ are comparable to $`T_*`$, one of those two long sums supplies the same decay. This completes (6).

The error using $`\Lambda`$ admits summation without a logarithmic factor in the multiplier parameters. Indeed

```math
\Lambda\le\frac{\min(1,H Q_2/(Q_1 h_2))}{Q_2Q_3}.
```

Summing dyadic $`Q_1\gg H/h_2`$ gives $`O((1+\log Q_2)/(Q_2Q_3))`$, followed by an absolutely bounded sum over the other two dyadic parameters.
