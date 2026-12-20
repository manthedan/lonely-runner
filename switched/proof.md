# Proof of Theorem 1

[Main results and proof index](README.md)

Use [the assumptions and notation](README.md#1-statement). All constants may depend on the fixed parameters. Only sufficiently large $`N`$ are considered.

## 1. A bound on the grouped weight

At two hits $`v,w`$ let

```math
D_{vw}=\frac{v n_w-w n_v}{(v,w)},\qquad
W_{vw}=\frac{\max(v,w)}{N(v,w)}.
```

At distinct centers $`0<|D_{vw}|\le 2T W_{vw}`$. For each specified displacement the time measure at this pair is $`O(1/(N^2 W_{vw}))`$. Indeed the numerator vectors vary by multiples of the primitive vector $`(v,w)/\gcd(v,w)`$, with $`(v,w)`$ denoting the ordered vector here. There are $`\gcd(v,w)`$ choices modulo common lifts, each costing at most $`2T/(N\max(v,w))`$.

Primitivity gives a nonzero signed integer $`d`$ with

```math
D_{xy}=(c/u_c)d,\qquad D_{xz}=-(b/u_b)d. \tag{3}
```

In fact the cross product of $`(x,y,z)/G`$ and the numerator row is $`d(a,b,c)`$. The factors $`u_c,u_b`$ divide $`c,b`$, respectively, by the label relation after dividing out $`G`$. In particular, $`u_b\mid b_0`$ and $`u_c\mid c_0`$. Nonzero multiples of $`r`$ as displacements cost $`O(1/(N^2r))`$ at each pair. By the pair cap we obtain

```math
\sum_{i:\ x_i=x,\ y_i=y,\ r\mid M_i}w_i\ll 1/r,
  \qquad
\sum_{i:\ x_i=x,\ z_i=z,\ r\mid B_i}w_i\ll 1/r. \tag{4}
```

The number of integers in $`(1,U]`$ with all prime factors above $`N^\epsilon`$ is $`O(U/\log N)`$ for polynomially bounded $`U`$. To see this, choose one prime factor and count its possibilities given the complementary integer $`s`$. The upper bound is $`O(U/(s\log N))`$ by the prime number theorem and $`U/s>N^\epsilon`$. Sum using the bounded reciprocal sum of the possible $`s`$ by the Euler product and Mertens' estimate. In particular for given $`x,y,b`$ the possible $`M_i`$ are comparable to $`b`$ and number $`O(b/\log N)`$. Thus

```math
\lambda_{xyb}\ll 1/\log N \tag{5}
```

by (4). Any deletion of $`o(N^2)`$ weight costs $`o(N^2)`$ on the left of (2), and a sufficiently small constant times $`N^2`$ in deleted weight has a correspondingly small cost.

## 2. Removing small displacements

We first justify the application stated in the introduction. With $`u_b,u_c`$ bounded, $`W_{xz}\asymp W_{xy}`$ since $`x`$ is largest. Outside $`O(\eta N^2)`$ weight both displacements in (3) are at least $`\eta W_{xy}`$ in absolute value, by the bound at each nonzero displacement, the pair cap and summation at the two pairs. Thus $`b`$ and $`|c|`$ are comparable by (3), with constants allowed to depend on any fixed $`\eta>0`$. Apply the theorem at these fixed constants, then send $`\eta`$ to zero for the list conclusion.

Return to the theorem with (1) in force. Suppose to the contrary that the left side of (2) is $`\gg N^2`$ on a subsequence. We can assume

```math
(B_i,x_i z_i)=1 \tag{6}
```

by (4) applied to the bounded number of prime divisors of $`x_i z_i`$ above $`N^\epsilon`$ at the pair $`x_i,z_i`$. Also discard times with more than a sufficiently large fixed number $`K_1`$ of individual hits at radius $`T/N`$. This costs arbitrarily little normalized weight by the first moment and uniform integrability, so the lower bound still holds by (5). Thus each label in use is among the first $`K_1`$ labels in increasing order divisible by the reduced denominator of its center. Indeed all smaller such labels hit at that same center.

There are boundedly many choices of $`u_b,u_c,b_0,c_0`$. Take a common choice on a restriction still violating (2), by Cauchy. Keep writing $`w_i,\lambda_{xyb}`$ for the resulting weights and sums. For fixed $`x,y,b`$, every record now has the same $`G=(x,y)/u_c`$ and

```math
\gamma=(x,z_i)=G u_b,\qquad B=b/b_0.
```

## 3. Forcing a difference divisor

At each $`x,y,b`$ take ordered pairs of records $`i,j`$ weighted by

```math
(\log N)w_i w_j.
```

Their total is $`\gg N^2`$. We can retain this lower bound subject to

```math
(M_j,x z_i)=1,\quad \Delta=a_i-a_j\ne0,\quad
\exists\text{ prime }q\in[N^\rho,N^{2\rho}]
\text{ with }q\mid\Delta,\quad q\nmid z_i z_j, \tag{7}
```

where $`0<\rho<\min(\epsilon,\delta)/10`$ is fixed.

Indeed for each $`q`$ write $`\lambda(q)`$ for the part of $`\lambda=\lambda_{xyb}`$ with $`q\nmid z_i`$. Cauchy over the residues of $`a_i`$ gives a lower bound $`\lambda(q)^2/q`$ on the sum of $`w_i w_j`$ with $`q\mid\Delta`$ and $`q\nmid z_i z_j`$. Summing over the primes gives

```math
\sum_q\lambda(q)^2/q\ge(\log 2-o(1))\lambda^2
```

by Mertens' estimate and the uniform bound $`O(N^{-\rho})`$ for the reciprocal sum over these primes dividing one label.

At a fixed first record the second records with $`\Delta=0`$ have $`c_j z_j=c_i z_i`$ and hence subpower many possible $`M_j`$ by divisors. Their weight is $`O(N^{-\epsilon+o(1)})`$ by (4). The failure of the coprimality in (7) costs $`O(N^{-\epsilon})`$ by (4) as in (6). Thus the total cost including the number of primes is

```math
\ll N^2(\log N)N^{2\rho-\epsilon+o(1)}=o(N^2),
```

since the $`w_i`$ sum to $`O(N^2)`$ by the hypotheses. Every nonzero $`\Delta`$ has boundedly many such prime divisors by its polynomial size. This proves the lower bound with (7).

## 4. Switching the pair

Fix such a pair $`i,j`$ of records. Subtracting their relations gives

```math
\Delta x+c_i z_i-c_j z_j=0. \tag{8}
```

Use a time contributing to $`w_i`$, writing $`d`$ as in (3). We change the numerators at the pair $`x,z_i`$ and realize (8) at three hits. The displacement at $`x,z_i`$ is to change from

```math
J=-(b_0/u_b)B d\qquad\text{to}\qquad
J'=-(b_0/u_b)c_j d. \tag{9}
```

Put $`X=x/\gamma,\ Z_i=z_i/\gamma,\ Z_j=z_j/\gamma`$. Choose integers $`P,Q`$ with $`XQ-Z_i P=1`$. Write the input numerators as

```math
n_x=P J+X l,\qquad n_i=Q J+Z_i l,\qquad l\bmod\gamma.
```

Set $`l'\equiv c_j B^{-1}l\bmod\gamma`$ by (6), and use

```math
n'_x=P J'+X l',\qquad n'_i=Q J'+Z_i l',\qquad
n'_j=(\Delta n'_x+c_i n'_i)/c_j. \tag{10}
```

The last numerator is integral. Indeed, we may choose a representative $`l'`$ divisible by $`c_0`$ by first lifting $`B^{-1}l`$ and then multiplying by $`c_j`$. The first two new numerators are therefore divisible by $`c_0`$. Also

```math
X(\Delta n'_x+c_i n'_i)=c_j Z_j n'_x+c_i J'
```

by (8). Here $`(X,M_j)=1`$ by (7), so we have divisibility by $`M_j`$ as well. This proves integrality since $`(c_0,M_j)=1`$. Changing $`l'`$ by $`\gamma`$ changes all three numerators by their labels.

Keep the same error $`e=xt-n_x`$ and take the new time $`t'=(n'_x+e)/x`$ modulo one. The time element is unchanged. At $`z_i`$ the new error is $`(Z_i/X)e-J'/X`$, of size $`O(1/N)`$ by $`|J|\le2T X/N`$ and $`|c_j/B|\ll1`$. At $`z_j`$ the error is $`(\Delta e+c_i(z_i t'-n'_i))/c_j`$ in the corresponding lift, also $`O(1/N)`$. The three centers are distinct since

```math
X n'_j-Z_j n'_x=c_i J'/c_j,\qquad
Z_i n'_j-Z_j n'_i=-\Delta J'/c_j
```

and all three determinants are nonzero. Thus the labels are distinct as well for sufficiently large $`N`$.

## 5. The total score at the new time

For this transition transfer the input score of record $`i`$, multiplied by $`(\log N)w_j`$. Add the results at each new ordered triple, including every preimage. The maps are piecewise translations, and by (7) the integral of the resulting total score is $`\gg1`$.

We prove a pointwise upper bound $`O(Z(t')^2)`$ where $`Z`$ counts distinct centers at a fixed enlarged radius $`T'/N`$ containing all the new hits. First hold the two labels $`x,z_i`$ fixed at $`t'`$, so $`J'`$ and $`l'`$ are determined. By (9), $`M_j`$ divides $`|J'|`$. Since the latter integer is nonzero and polynomially bounded, there are boundedly many choices of $`M_j`$ by the restriction on its prime factors. This gives $`c_j`$ and $`d`$. The possible positive integers $`B`$ now satisfy $`B\asymp M_j`$, and there are $`O(M_j/\log N)`$ choices as in §1. For each such choice, (9) gives $`J`$ and there are at most $`|c_0|`$ preimages $`l`$ of $`l'`$ since $`(M_j,\gamma)=1`$. Hence there are boundedly many possibilities for the old time with the prescribed error.

At such an old time the input scores of $`i`$ sum to $`O(1)`$ by the pair cap at $`x,z_i`$. For each $`i`$, (4) at $`x,y`$ bounds the sum of $`w_j`$ by $`O(1/M_j)`$. Including the factor $`\log N`$ and summing over the possible $`B`$ proves an $`O(1)`$ bound for the output at this pair of labels.

Finally (9) and (10) give

```math
n'_x\equiv c_j B^{-1}n_x\bmod x,\qquad
n'_i\equiv c_j B^{-1}n_i\bmod z_i.
```

The factors $`M_j,B`$ are units in both congruences. Each input center therefore has reduced denominator equal to the corresponding output denominator times a divisor of $`|c_0|`$. Since the input label had rank at most $`K_1`$ among multiples of the input denominator, the output center has only boundedly many possible labels in either of the first two positions. This proves the claimed bound. It gives uniform integrability by [the distinct-center estimate](../distinct-tails/README.md#1-the-bound), which bounds the $`5/2`$ moment of $`Z`$.

## 6. Applying the divisor gap

Use [Pairing, Theorem 1](../pairing/README.md#1-the-divisor-gap) on the new scores with the distinguished pair $`z_i,z_j`$. Their primitive relation is (8) after dividing by the coefficient gcd $`r=(\Delta,c_i,c_j)`$ and choosing sign. Put $`U=(z_i,z_j)/\gamma`$, an integer since $`(x,z_i)=(x,z_j)=\gamma`$. Thus the reduced coefficient opposite this pair is

```math
c_*=\frac{|\Delta|}{r U}.
```

The prime $`q`$ of (7) divides $`c_*`$ since $`q\nmid z_i`$ and $`q\nmid c_i`$ by its range. Moreover

```math
\begin{aligned}
  q c_* &\ll N^{2\rho} b/U,\\
  W_{z_i z_j}
  &\ge \frac{x N^{-\delta/4}}{N\gamma U}
    \gg N^{3\delta/4} b/U
\end{aligned}
```

by (1) and $`\gamma/(x,y)=u_b/u_c`$. Since $`q\ge N^\rho`$ and $`3\rho<3\delta/4`$, the divisor gap with exponent $`\rho`$ shows that the total expected output score tends to zero. This contradicts §5 and proves (2).
