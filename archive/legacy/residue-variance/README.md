# Projecting intervals marked by primitive numerator residues

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

At each hit one can observe the reduced numerator modulo a fixed integer M, as well as the gcd. The [projection theorem](../projection-cuts/README.md#1-the-projection-theorem) still holds for these observations on the circle of circumference M. In particular a gap in one prime valuation gives concentration in mean square after conditioning, with arbitrary heights. The bound depends on the total weight at a center. A construction in §4 explains why such control matters even for convergence in mean.

## 1. Conditional first moments

Let $`M,G,N`$ be positive integers. Take a list V of at most N distinct positive integer speeds and use uniform time $`t\in\mathbb R/M\mathbb Z`$. For $`v\in V`$, $`n\in\mathbb Z`$ take $`|c_v(n)|\le1`$ and intervals $`I_{v,n}\subseteq[-R,R]`$, where R is fixed. Each may depend arbitrarily on v and on

```math
g=(n,v),\qquad n/g\bmod M.
```

Here $`(n,v)`$ is the positive gcd. In particular the data at speed v are periodic in n with period $`Mv`$. Define

```math
\begin{aligned}
  X(t)&=\sum_{v\in V}\sum_{n\in\mathbb Z}
    c_v(n)\mathbf1_{\{N(vt-n)\in I_{v,n}\}},\\
  \overline X(x)&=\frac1G\sum_{j=0}^{G-1}X((x+Mj)/G),\\
  \mu&=\mathbb E X=\frac1{MN}\sum_{v\in V}\frac1v
    \sum_{n\bmod Mv} c_v(n)|I_{v,n}|.
\end{aligned}
```

Then $`\overline X(Gt)`$ is the conditional expectation given $`Gt\bmod M`$. For real z and $`A>0`$ put

```math
w=\sup_{z,A}\frac1G\sum_{j=0}^{G-1}\,
\sum_{\substack{v\in V,\ A<v\le2A\\
v(z+Mj)/G\in\mathbb Z}} |c_v(v(z+Mj)/G)|.
```

**Theorem.** For $`0<\epsilon<1/2`$,

```math
\|\overline X-\mu\|_2
  \ll_{R,\epsilon} M^3\big(w^{1/2}+w^{1/2-\epsilon}\big).
\tag{1}
```

The implied constant is independent of the heights, projection modulus G and number of scales. We have made no attempt to optimize the dependence on M.

Suppose the total weight at a center is at most K,

```math
\sum_{v\in V:\,vt\in\mathbb Z}|c_v(vt)|\le K
  \qquad(t\in\mathbb R).
```

For instance one may retain only winners in an election in any containing list, with $`K=1`$. Write $`d_v=G/(G,Mv)`$. Then

```math
w\le K\sup_{A>0}\Pr_{j\bmod G}
\big(\exists v\in V\cap(A,2A]: d_v\mid j\big). \tag{2}
```

In particular if $`D\mid d_v`$ for every v then $`w\le K/D`$.

**Prime gaps.** Suppose $`p^a\mid G`$ for a prime p, and $`\nu_p(v)\le a-b`$ on V with $`0\le b\le a`$. We may take $`D=p^{(b-\nu_p(M))_+}`$. For M and K bounded and $`p^b\to\infty`$, (1) gives

```math
\mathbb E[X(t)\mid Gt\bmod M]=\mu+o_{L^2}(1).
```

This is uniform over the indicated data, even when p varies. Thus pairing the left side or $`X(t)`$ with any function of $`Gt\bmod M`$ of bounded second moment gives the product of the means up to $`o(1)`$.

## 2. A variance estimate with numerator residues

Use probability measure on $`\mathbb R/\mathbb Z`$. Consider a finite sum of rows

```math
Y_i(y)=\sum_{\substack{u\in\mathbb Z\\(u,q_i)=1}}
C_i(u)\mathbf1_{\{y-u/q_i\in r_i J_i(u)\}},
  \qquad Y=\sum_i Y_i,
```

where $`q_i`$ is a positive integer, $`r_i>0`$, and both the complex coefficient and the interval $`J_i(u)\subseteq[-R,R]`$ depend only on $`u\bmod(q_i,M)`$. Count multiplicities in all periodizations. Write $`U_q=(\mathbb Z/q\mathbb Z)^\times`$, with one element for $`q=1`$. Put

```math
\begin{aligned}
  L&=\sum_i r_i\sum_{u\in U_{q_i}}|C_i(u)|,\\
  w_*&=\sup_{q,\ u\in U_q,\ s>0}
    \sum_{\substack{i:q_i=q\\s\le r_i<2s}}|C_i(u)|.
\end{aligned}
```

For $`0<\delta<1`$ and $`w_*>0`$ we claim

```math
\operatorname{Var}Y
  \ll_{R,\delta} M^6\, w_* L(1+L/w_*)^\delta. \tag{3}
```

Variance means the squared norm after subtracting the mean. The zero-weight case is immediate.

First split each row by its allowed residue classes. Each resulting row has a fixed interval and a coefficient of magnitude $`w_i`$ multiplied by an indicator of one unit class modulo $`(q_i,M)`$. Reuse the row indices and put

```math
L_0=\sum_i w_i\varphi(q_i) r_i,\qquad
W=\sup_{q,s>0}\sum_{i:q_i=q,\ s\le r_i<2s} w_i.
```

For a fixed q all rows there use the same class modulus. Thus $`W\le M w_*`$, and $`L_0\le M L`$ since each unit class has relative size at least $`1/M`$. For ordinary rows with no indicators and constant coefficients of magnitudes $`\le w_i`$, [the scale variance theorem](../projection-cuts/scales.md) gives variance

```math
\ll_{R,\delta} W L_0(1+L_0/W)^\delta. \tag{4}
```

For complex coefficients split real and imaginary parts by sign. The bound is increasing in both parameters.

Factor each indicator over $`p\mid M`$. In each factor split into the mean over units and the difference from the mean. This expands Y into at most M sums indexed by the subset S of primes using differences. All local factors have magnitude at most one. The empty subset is covered by (4). For a nonempty S, group the rows by the vector $`e_p=\nu_p(q_i)`$, $`p\in S`$. Put $`f_p=\nu_p(M)`$, $`u_p=\min(e_p,f_p)`$. A row vanishes if any such $`e_p=0`$.

For a fixed vector the Fourier support of the group is restricted to nonzero frequencies k satisfying

```math
e_p-u_p\le\nu_p(k)<e_p\qquad(p\in S). \tag{5}
```

Indeed the integral of the translated interval contributes a common multiplier within each row. The remaining sum over unit numerators factors by the Chinese remainder theorem. At p the difference factor, extended by zero to nonunits, is periodic modulo $`p^{u_p}`$ and has sum zero. Repetitions over residues modulo $`p^{e_p}`$ require $`p^{e_p-u_p}\mid k`$, and $`p^{e_p}\mid k`$ gives zero by the sum condition. The unit multipliers of k in the Chinese remainder theorem preserve these divisibilities. At a fixed nonzero frequency at most $`\prod_{p\in S} f_p\le M`$ exponent vectors satisfy (5). Thus by Parseval the variance for S is at most M times the sum of the group variances.

In a fixed group set

```math
B=\prod_{p\in S}p^{e_p},\qquad B_0=\prod_{p\in S}p^{u_p},
  \qquad T=B/B_0,\qquad q_i=B q'_i.
```

Here $`(B,q'_i)=1`$. Decompose the centers as

```math
u/q_i=h/B+j/q'_i \pmod1,\qquad h\in U_B,\quad j\in U_{q'_i}.
```

The active factors depend on $`h q'_i\bmod B_0`$ alone. Separate the $`\varphi(B_0)`$ choices $`h\equiv h_0\bmod B_0`$. For each choice the sum over these h and all j gives ordinary rows evaluated at

```math
T y-h_0/B_0
```

with denominators $`q'_i`$ and scales $`T r_i`$. In fact all $`h_0+B_0 l`$ for $`0\le l<T`$ are units, and multiplication by T permutes the units modulo $`q'_i`$. The l sum accounts for all T preimages, including repetitions from periodization. The new variable is uniform on the circle.

Let $`L_g`$ be the group's contribution to $`L_0`$. For each choice of $`h_0`$ the dyadic parameter is at most W since B and T are fixed. The mass parameter is at most $`L_g/\varphi(B_0)`$ by $`T\varphi(q'_i)=\varphi(q_i)/\varphi(B_0)`$. Apply (4) and add the centered norms. The group variance is at most

```math
O_{R,\delta}\big(M W L_g(1+L_0/W)^\delta\big).
```

Summing the variances with the overlap factor in (5) costs at most $`M^2`$ times (4) for each S. Adding the centered norms over S costs another factor at most $`M^2`$ in variance. Finally $`W\le M w_*`$ and $`L_0\le M L`$ give (3).

## 3. Projecting the marked rows

Use $`y=t/M`$ on the unit circle. Fix v and write

```math
g=(n,v),\quad q=v/g,\quad b=n/g,\quad s=(b,M),\quad
d=M q/s,\quad u=b/s.
```

Then $`(s,q)=1`$, $`(u,d)=1`$, and $`n/(Mv)=u/d`$. Conversely for fixed $`g\mid v`$, $`s\mid M`$ with $`(s,q)=1`$, the units u modulo d give precisely these centers. The marking data for a row are constant on each class of u modulo $`M/s`$, which divides $`(M,d)`$. Its scale is $`1/(MNv)`$.

Project now by $`y\mapsto Gy`$. For a row of denominator d and a single marked class split off as above, put $`h=(G,d)`$ and $`d'=d/h`$. The projected centers have denominator $`d'`$, and the projected scale is $`G/(MNv)`$. At a unit numerator $`u'\bmod d'`$ the new coefficient is the old one times

```math
\frac1G\#\{u\in U_d:\ u\text{ in the class},\
(G/h)u\equiv u'\pmod {d'}\}. \tag{6}
```

This follows by summing over the G preimages, with multiplicities if the enlarged intervals wrap. There is a single original interval for this class and we keep it unchanged after the scale adjustment.

The count in (6) depends only on $`u'\bmod(M,d')`$. Indeed $`G/h`$ is a unit modulo $`d'`$. The congruence after inversion and the original unit class modulo $`M/s`$ need only agree modulo $`(M/s,d')`$. When compatible they give a single unit class modulo $`\operatorname{lcm}(M/s,d')\mid d`$, with equally many lifts in $`U_d`$. Thus §2 applies to $`\overline X(My)`$.

The mass parameter L is at most one, as a speed v gives $`Mv`$ original centers and the projected scale increase cancels the factor $`1/G`$. At any projected center its dyadic sum of absolute weights is the sum in the definition of w with $`A=G/(2MNs_0)`$ when the scales lie in $`[s_0,2s_0)`$. Thus $`w_*=w`$. Apply (3) with $`\delta=2\epsilon`$ to obtain (1).

To see (2), a projected center $`z/M=b_0/q_0`$ in lowest terms can receive a contribution from v only when $`q_0\mid Mv/(G,Mv)`$, so $`(q_0,d_v)=1`$. The lifts at this speed then require $`q_0 j+b_0\equiv0\bmod d_v`$. The least common multiple of the relevant $`d_v`$ divides G and is coprime to $`q_0`$. The expression $`q_0 j+b_0`$ is therefore uniform modulo it. The bound K at any original center now proves (2).

## 4. Raw multiplicities can prevent concentration

Even for $`M=1`$, raw counts need not concentrate in mean under the prime gap of §1. Let $`\ell\to\infty`$, $`G=2^\ell`$ and $`m=G^2`$. Choose a finite union $`\mathcal P`$ of whole dyadic blocks of odd primes, each block containing at least $`4m`$ primes, with

```math
\ell\le\sum_{p\in\mathcal P}1/p\le\ell+1.
```

Indeed the prime reciprocal sum diverges and the blocks of fewer than $`4m`$ primes have finite reciprocal sum for fixed m by geometric summation. Each block contributes at most one.

Write $`D=\prod_{p\in\mathcal P}p`$. Use the speeds

```math
v=(1+2Dj)\prod_{p\in S}p,
  \qquad 1\le j\le D^\ell,\qquad S\subseteq\mathcal P.
```

They are distinct by coprimality. With $`N=2^{|\mathcal P|}D^\ell`$ there are N speeds, all odd and at most $`3D^{\ell+2}\le N^{1+o(1)}`$. Use every center with coefficient one and interval $`[-1,1]`$.

For uniform v and then uniform $`n\bmod v`$, with probability $`1-o(1)`$ there is a $`p\in S`$ dividing n with at least m primes outside S in the same block. Indeed the events $`p\in S,\ p\mid n`$ are independent with probabilities $`1/(2p)`$, so with probability at least $`1-\exp(-\ell/2)`$ one occurs. Conditional on one such event, membership in S of every other prime remains independent and fair. The number outside S in the same block has mean at least $`(4m-1)/2`$ and variance half its mean. By Chebyshev the chance it is less than m is $`O(1/m)`$. Summing these failures with weights $`1/(2p)`$ costs $`O(\ell/m)`$.

Call such a center good. For each of the m alternatives q replace p by q in the speed, and n by $`nq/p`$. The center is unchanged and $`q/p\le2`$. Thus a good hit gives at least m hits in the raw count Y at twice the radius. If any lift of a projected time has a good hit then $`\overline Y\ge m/G`$. This event has probability at most $`4G/m`$ by the mean. The remaining centers have total mean $`o(1)`$ before and after projection. Consequently $`\overline X\to0`$ in probability although $`\mathbb E\overline X=2`$, excluding convergence to the mean in $`L^1`$. This construction concerns arbitrary raw counts.

## 5. Finite checks

Run the [checker](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The finite checks cover 6,156 centers, 67,985 projected classes and 840 interval comparisons. They also test 2,432 local Fourier cancellations, 9,010 periodized systems in §2, 23,040 lift events in (2), and 4,992 center substitutions in §4. They use integer and rational arithmetic. The asymptotic estimates are proved above.
