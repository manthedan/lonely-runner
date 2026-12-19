# A fixed structural step

[Main results and proof index](README.md)

## 1. A fixed integer right-hand side

Let $`s`$ be a fixed positive integer of polynomial magnitude, allowed to depend on $`N`$. Take two lists of $`O(N)`$ distinct positive integers $`v,w=N^{\mu+o(1)}`$, each having gcd at most $`N^{o(1)}`$ with $`s`$. Suppose exponents $`0\le A\le C<1`$ satisfy

```math
2A+2C-\mu<1.
```

There cannot be $`N^{2-o(1)}`$ distinct pairs with integers $`U,V,L`$ satisfying

```math
Uv+Vw=Ls,\qquad 1\le |U|,|V|\le N^{A+o(1)},\qquad
|L|\le N^{C+o(1)}. \tag{1}
```

Assume otherwise. Choose one primitive triple per edge. The divisor $`g=(U,V)`$ divides $`s`$, so we can fix it at subpower cost. Divide $`U,V,s`$ by $`g`$, retaining their names, with $`(U,V)=1`$. Pass to dyadic ranges on a subsequence so $`|U|=N^{u+o(1)}`$, $`|V|=N^{h+o(1)}`$, with $`u,h\le A`$. For fixed $`v,U,V`$, the congruence $`Ls\equiv Uv\bmod |V|`$ gives at most $`N^{C-h+o(1)}`$ choices for $`L`$ and hence $`w`$, because $`(V,s)\mid v`$ and $`(V,s)\le N^{o(1)}`$. With $`w,U,V`$ fixed the reverse bound is $`N^{C-u+o(1)}`$.

By Cauchy there is a vertex $`v_0`$ starting at least $`N^{2-o(1)}`$ paths $`v_0,w,v_1`$. For any one such path write subscripts $`0,1`$ on the coefficients of its two edges. Set $`m=U_0 V_1`$, $`n=U_1 V_0`$. For fixed $`v_1`$ these lie in the lattice and strip

```math
\begin{split}
m v_0-n v_1&\equiv0\pmod{s},\\
|m|,|n|&\le N^{u+h+o(1)},\qquad
|m v_0-n v_1|\le sN^{C+h+o(1)}.
\end{split} \tag{2}
```

The lattice index is $`s/(s,v_0,v_1)\ge sN^{-o(1)}`$. If the occurring pairs span two dimensions their number is at most

```math
N^{u+2h+C-\mu+o(1)}.
```

Indeed shear coordinates by $`(m,n)\mapsto(m,n-mv_0/v_1)`$ to bound the area in (2) and divide by the lattice index. The area bound up to a constant follows by triangulating the symmetric hull with all the occurring lattice points as vertices, since every nondegenerate triangle has area at least half the index. Each nonzero $`m,n`$ admits only subpower many signed factorizations, then $`w`$ costs at most $`N^{C-h+o(1)}`$. The total number of paths per such $`v_1`$ is at most $`N^{u+h+2C-\mu+o(1)}`$, saving a fixed power over $`N`$.

Consequently $`N^{2-o(1)}`$ paths remain for which at each $`v_1`$ all $`m/n`$ agree. Assign this rational key $`r_{v_1}=m/n`$ to $`v_1`$, and the key $`r_w=U_0/V_0`$ to $`w`$. On the retained edges $`r_w/r_{v_1}=U_1/V_1`$. All keys have polynomial height. Write $`M(r),T(r')`$ for multiplicities in the $`w,v_1`$ lists respectively. A fixed pair of keys determines $`U_1,V_1`$ up to sign by coprimality. Thus the number of edges for these keys is bounded by both $`M(r)N^{C-u+o(1)}`$ and $`T(r')N^{C-h+o(1)}`$.

For any nonzero rational keys of polynomial height, let the sum below run over the pairs with reduced numerator and denominator of $`r/r'`$ bounded in absolute value by $`N^{u+o(1)},N^{h+o(1)}`$ respectively. Then

```math
\sum_{r,r'}\sqrt{M(r)T(r')}
  \le N^{(u+h)/2+o(1)}
  \left(\sum_r M(r)\sum_{r'}T(r')\right)^{1/2}. \tag{3}
```

To see this write the reduced keys in absolute value as $`d_1a/(d_2b)`$ and $`d_1a'/(d_2b')`$, where $`d_1,d_2`$ are the respective gcds of their positive numerators and denominators. The reduced absolute quotient is $`ab'/(a'b)`$. Partition by dyadic sizes of $`a,b,a',b'`$ in subpower many ways. At fixed $`r`$ the choices for the $`d_i`$ cost a divisor bound, and the degree is at most $`a'b'N^{o(1)}`$ within each part. At fixed $`r'`$ it is at most $`abN^{o(1)}`$. Apply Cauchy on the edges of the part and use $`aba'b'\le N^{u+h+o(1)}`$. This proves (3). Taking the geometric mean of the two edge bounds and applying (3) leaves at most $`N^{1+C+o(1)}`$ paths, a contradiction.

## 2. A short interval in a progression

Use the assumptions of [Repeated sums](repeat.md) and suppose

```math
\frac{17}7<\mu<3,\qquad
  \frac{3-\mu}2<\sigma<1.
```

Suppose for each fixed positive integer $`k`$ that the sums of $`k`$ structural labels are covered by at most $`N^{1-\sigma+o(1)}`$ progressions of lengths at most $`N^{\sigma+o(1)}`$ and the same positive polynomial-size step $`s`$, which may depend on $`k`$. On the pairs in use assume $`(v,s),(w,s)\le N^{o(1)}`$ for the step at $`k=\lfloor 1/\alpha\rfloor`$. We show that such scores are impossible.

Take this last $`k`$ and set $`\beta=k\alpha`$. By [the bound for $`k+1`$ summands](repeat.md#2-spacing-above-each-sum),

```math
1\ge\beta\ge\frac{k(\mu-1)}{k+1}
  \ge\frac{\mu-1}2.
```

There are $`N^{2-o(1)}`$ pairs $`v,w`$ with total weight at least $`N^{-o(1)}`$. Fix such a pair. From the tuples of [the denominator argument](repeat.md#1-entropy-of-the-slopes), after clearing denominators and dividing by the joint gcd, we obtain relations

```math
av+bw=cz,\qquad
|a|,|b|\le N^{\beta+o(1)},\qquad
c=N^{\beta+o(1)},\qquad (c,w)=N^{o(1)} \tag{4}
```

on sums $`z`$ of $`k`$ labels, with $`N^{\beta-o(1)}`$ distinct $`c`$. Indeed in the notation there the reduced denominator of $`A`$ already has exponent $`\beta`$, the product $`C`$ has gcd $`N^{o(1)}`$ with $`w`$, and each resulting $`c`$ determines $`C`$ up to subpower many choices. Each $`C`$ has probability at most $`N^{-\beta+o(1)}`$ by the same factor count.

Keep one relation for each such $`c`$. The sums $`z`$ are distinct. Indeed for two tuples at the same sum, $`CC'(A-A')`$ is a multiple of $`w/(v,w)`$, so it vanishes since $`2\beta\le2<\mu`$. Then $`B'`$ in the denominator argument also agrees. The two rational coordinates determine the primitive triple with $`c>0`$.

Use degree $`d_0=2`$ if $`\beta\le6/7`$, and $`d_0=3`$ otherwise. We have

```math
\left(2+\frac1{d_0}\right)\beta+d_0(1-\beta)
  =\min(2+\beta/2,\ 3-2\beta/3)\le17/7<\mu.
```

Choose $`t_1`$ strictly between $`(3-\mu)/2`$ and $`\min(\sigma,1/3)`$, then $`1-\beta<t_0<t_1`$ so close to $`1-\beta`$ that

```math
(2d_0+1)\beta+d_0^2 t_0<d_0\mu. \tag{5}
```

Subdivide $`[t_0,t_1]`$ by a fixed mesh of gaps at most $`1/16`$. At a mesh value $`t`$ put $`\rho(t)=\beta+t-1>0`$.

Divide the covering progressions for $`z`$ into intervals of length at most $`\lceil N^{t_1}\rceil`$, meaning consecutive positions on each progression. These give at most $`N^{1-t_1+o(1)}`$ intervals in all. Some interval contains at least $`N^{\rho(t_1)-o(1)}`$ chosen edges. We now have $`z=z_0+sx`$, with $`0\le x\le N^{t_1}`$ integral. Subdivide successively at smaller mesh values, at each step keeping one subinterval containing at least $`N^{\rho(t)-o(1)}`$ chosen edges. The same $`x`$ coordinate works throughout this nested family.

On the smallest interval, form the columns

```math
(c x^j)_{0\le j\le d_0},\qquad (a x^j)_{0\le j<d_0}.
```

Any square minor of order $`2d_0+1`$ gains the divisor $`(w/(v,w))^{d_0}`$ by multiplying the second block by $`v`$ and subtracting linear combinations of the first block from (4). Its magnitude is at most $`N^{(2d_0+1)\beta+d_0^2t_0+o(1)}`$ by translating $`x`$ to the start of the interval, an operation of determinant one. Thus the matrix has deficient rank by (5).

Hence $`a/c=P(x)/Q(x)`$ on this interval off at most $`d_0-1`$ zeros of $`Q`$. Indeed the first block is independent. Take coefficients by fixed-order minors and cancel common factors to get coprime polynomials of degrees at most $`d_0,d_0-1`$ with integral coefficients of polynomial magnitude, as in [the factor bound](../polynomial-lifts/digits.md#3-application-by-rows). A constant denominator is impossible, since every reduced denominator would divide one polynomial-size integer while $`(a,c)\mid w`$ by primitivity and $`(c,w)=N^{o(1)}`$. Define $`R`$ by

```math
vP+wR=(z_0+sx)Q
```

as an identity, scaling all three polynomials by $`w`$ if needed for integrality. All coefficients stay polynomially bounded and $`\deg R\le d_0`$. At every chosen argument where the representation holds, $`(P(x),R(x),Q(x))=d_x(a,b,c)`$ for a nonzero integer $`d_x`$ by primitivity. Since $`P,Q`$ are coprime over the rationals, $`d_x`$ divides a fixed nonzero polynomial-size integer by the resultant identity.

## 3. Extending the interpolation

Suppose the rational identity holds on at least $`N^{\rho(t)-o(1)}`$ chosen edges in the interval at a mesh value $`t`$. Write $`\rho=\rho(t)`$ and fix a signed value $`d`$ of $`d_x`$ at subpower cost on that set. Put $`F=P/d,\ G=R/d,\ H=Q/d`$. Let

```math
D=\max(\deg F,\deg G).
```

By the identity, $`d_0\ge D\ge\deg H+1\ge2`$. Let $`M_0`$ be the least common positive denominator of the coefficients. At each prime power $`p^e\Vert M_0`$, one of $`M_0F,M_0G,M_0H`$ has a coefficient which is a unit modulo $`p`$. Its values at the retained arguments vanish modulo $`p^e`$. These arguments occupy at most $`D`$ residue classes modulo $`p^{\lceil e/D\rceil}`$. Otherwise interpolate on $`D+1`$ representatives in distinct classes. Each Lagrange denominator has valuation at most $`D(\lceil e/D\rceil-1)<e`$, forcing all coefficients divisible by $`p`$.

Take $`n=\prod_{p^e\Vert M_0}p^{\lceil e/D\rceil}`$. We may keep one residue class modulo $`n`$ retaining $`N^{\rho-o(1)}`$ arguments, since $`M_0`$ is polynomially bounded and $`D^{\omega(M_0)}=N^{o(1)}`$. Thus $`n\le N^{t-\rho+o(1)}`$. Choose $`D+1`$ arguments with pairwise distances at least $`nN^{\rho-o(1)}`$ by taking equally spaced ranks. All three polynomial values at each of them have magnitude at most $`N^{\beta+o(1)}`$.

If $`t<t_1`$, write $`t'`$ for the next mesh value. On its larger interval Lagrange interpolation gives

```math
n^D\max(|F(x)|,|G(x)|,|H(x)|)
  \le N^{\beta+D(t'-\rho)+o(1)}.
```

For every chosen edge there the identity $`vF+wG=(z_0+sx)H`$ and (4) give

```math
\frac{w}{(v,w)}\ \Big|\ n^D(H(x)a-F(x)c).
```

The right side is integral since $`M_0\mid n^D`$. Its absolute value has upper exponent at most

```math
2\beta+D(1-\beta+t'-t)
  \le\max(2,\ 3-6/7)+3/16<17/7,
```

using $`\beta>6/7`$ if $`D=3`$. It therefore vanishes. Omitting zeros of $`Q`$ proves the representation on at least $`N^{\rho(t')-o(1)}`$ edges at the next scale. Repeat the entire argument, including the choices of $`d,n`$, to reach the largest interval.

Take $`t=t_1`$ and again make those choices. With subscripts for coefficients, interpolation gives

```math
|n^D F_D|,|n^D G_D|\le N^{\beta-D\rho+o(1)},\qquad
|n^D H_{D-1}|\le n N^{\beta-(D-1)\rho+o(1)}.
```

Comparing top coefficients gives (1) with these three signed integers $`U,V,L`$ and with

```math
A=\beta-2\rho=2-\beta-2t_1,\qquad C=A+t_1.
```

Indeed $`D\ge2`$ and $`n\le N^{t_1-\rho+o(1)}`$. Here $`A>0`$, $`C<1`$, and

```math
2A+2C-\mu<1
```

since $`6t_1>9-3\mu\ge7-4\beta-\mu`$.

At least one of $`U,V`$ is nonzero by definition of $`D`$. If $`L=0`$ then $`(v,w)=N^{o(1)}`$ and $`\mu>A`$ make this impossible. If $`U=0`$ then $`w/(w,s)\mid L`$, impossible since $`\mu>C`$. Similarly $`V\ne0`$. This contradicts §1.

## 4. Lattice windows

Use the structural labels $`|b_*j|`$ from [Repeated sums](repeat.md). Suppose there is a primitive nonzero column $`e`$ with $`\|Be\|=N^{-\sigma+o(1)}`$, $`\sigma>(3-\mu)/2`$, and $`s=|b_*e|>0`$. If necessary subdivide longer stacks to use a smaller $`\sigma`$ above the threshold. For each fixed positive integer $`k`$, sums of $`k`$ labels use the enlarged radius $`kR`$ by choosing signs. Each line of points parallel to $`e`$ there is an interval of length $`O_{k,R}(1/\|Be\|)`$. Each such nonempty line contributes $`\gg1/\|Be\|`$ points to the radius-$`(kR+2)`$ ball. There are therefore at most $`N^{1-\sigma+o(1)}`$ such lines, giving the common-step hypothesis.

For divided speeds from [the residual selection](../slope-standard/residual.md#4-the-common-divisor), $`s`$ is polynomially bounded by the norm of the divided velocity times $`\|Be\|`$. We may impose $`(v,s),(w,s)\le N^{o(1)}`$ after excluding $`o(N)`$ labels by the uniform divisor estimate. Such exclusions cost a negligible fraction of any positive limiting normalized score with the pair completion cap as in [Repeated sums §3](repeat.md#3-application-to-central-scores).

In particular a shortest column has $`\|Be\|\ll_d N^{-1/d}`$ by Minkowski, with nonzero step by absence of bounded horizontal relations. This covers $`d=2,3`$ for $`\mu>17/7`$, $`d=4`$ for $`\mu>5/2`$, $`d=5`$ for $`\mu>13/5`$ and $`d=6`$ for $`\mu>8/3`$. This calculation concerns positive coefficient exponents $`\alpha`$ in the central contribution.
