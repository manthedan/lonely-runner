# A convex potential for a test revealed with the digits

[Main results and proof index](README.md)

We strengthen the [finite comparison](README.md). The test of whether the retained multiples miss a time changes as we expose the prime coordinates of the lift. Using the perspective of the exponential lets us account for those changes only on the digit at which a nonmultiple first becomes decided.

## 1. A moving test

Use the setup in [the finite digit estimate, Theorem 2 and §4](../digit-avoidance/README.md#2-weighted-intervals-and-finite-torus-quotients). The following argument also works in the general torus setting there. We specify all the quantities used.

Order the primes of the projection group as $`p_1,\ldots,p_k`$. Each nonconstant row $`w`$ on its translates has image of order $`q_w>1`$. Assign it to the least $`j`$ with $`p_j\mid q_w`$. Denote its hit event by $`A_w`$, and let $`G_j`$ consist of the rows assigned to $`j`$. Reveal first the quotient by the group, then the prime coordinates in reverse order. Write $`\mathcal F_j`$ for the information with coordinates $`p_1,\ldots,p_j`$ still hidden, and $`\mathbb E_j`$ for conditional expectation given $`\mathcal F_j`$. Thus after step $`j`$ the information is $`\mathcal F_{j-1}`$ and all hits in $`G_j`$ have been decided.

Let $`F`$ be any event measurable with the final information $`\mathcal F_0`$, and put

```math
f_j=\mathbb E_j 1_F,\qquad
P_w^{(j)}=\mathbb E_j 1_{A_w}.
```

Let $`c_w`$ be as in the cited theorem. At step $`j`$ write

```math
\begin{aligned}
  B_j&=\bigcup_{w\in G_j}A_w,\qquad r=\mathbb E_j1_{B_j},\\
  C&=\sum_{w\in G_j} c_w P_w^{(j)},\qquad
    S=\sum_{i<j}\sum_{w\in G_i} c_w P_w^{(j)},\qquad
    S'=\sum_{i<j}\sum_{w\in G_i} c_w P_w^{(j-1)}.
\end{aligned}
```

Here $`S`$ temporarily denotes a nonnegative number. Use $`f=f_j`$, $`f'=f_{j-1}`$. Define the conditional error

```math
u_j=\big(\mathbb E_j[1_{B_j} f']-rf\big)_+.
```

For $`0<f\le1`$, $`x\ge0`$ set $`\Phi(f,x)=f\exp(-x/f)`$, extended by zero at $`f=0`$. This function is convex in both variables jointly, since it is the perspective of $`e^{-x}`$. Explicitly at a point $`(f,S)`$ with $`f>0`$ the tangent inequality reads

```math
\Phi(f',S')\ge e^{-S/f}\big((1+S/f)f'-S'\big).
```

For $`f'>0`$ this is the tangent bound for the exponential at $`-S/f`$, multiplied by $`f'`$. For $`f'=0`$ the right side is nonpositive.

From the [noncoincident-product bounds (8) and (9)](../digit-avoidance/README.md#4-exposing-one-prime-at-a-time) there are nonnegative $`\mathcal F_j`$-measurable errors $`a_j,h_j`$ such that

```math
e^{-C}\le1-r+a_j,\qquad
Sr-\mathbb E_j[1_{B_j}S']\le h_j,\qquad
\sum_j\mathbb E(a_j+h_j)\le\mathcal E,
```

where $`\mathcal E`$ is precisely the error (2) there. The first bound uses the product estimate within $`G_j`$. The second sums the noncoincident bounds against rows assigned to earlier indices, with their coefficients $`c_w`$.

As $`\mathbb E_j f'=f`$ and $`\mathbb E_j S'=S`$, the tangent gives

```math
\begin{aligned}
  \mathbb E_j[1_{B_j^c}\Phi(f',S')]
  &\ge e^{-S/f}\big((1+S/f)(f(1-r)-u_j)-S(1-r)-h_j\big)\\
  &\ge (1-r)\Phi(f,S)-u_j-h_j\\
  &\ge \Phi(f,S+C)-u_j-h_j-a_j.
\end{aligned}
```

Here $`(1+x)e^{-x}\le1`$ for $`x\ge0`$ and $`e^{-C/f}\le e^{-C}`$ for $`0<f\le1`$. The final inequality between the first and last lines also holds at $`f=0`$.

Multiply by the $`\mathcal F_j`$-measurable indicator $`1_{D_{>j}}`$ of no hit in the previously decided groups $`G_i`$, $`i>j`$. Take expectations and sum over $`j`$ to telescope. At the final step $`\Phi(f_0,0)=1_F`$. At the initial step apply joint convexity and take expectations. Thus

```math
\Pr\left(F\cap\bigcap_w A_w^c\right)
  \ge \Phi\left(\Pr(F),\sum_w c_w\Pr(A_w)\right)
  -\mathcal E-\sum_j\mathbb E[1_{D_{>j}}u_j]. \tag{14}
```

## 2. The missed set of the multiples

Return to the scalar notation, so $`S`$ again denotes the multiples of $`Q`$. Use the subgroup of order $`Q`$ and the ordinary hit events $`A_w`$ on $`w\in R`$. Let $`F`$ be the event that no retained interval on $`S`$ covers. Then the left side of (14) is at most $`d(V)`$, since $`R`$ uses all its intervals on that side. On the right we have $`\Pr(F)=s`$, $`\sum_w c_w\Pr(A_w)\le 4(\log2)b`$ and $`\mathcal E\le 8(\log2)b\delta`$.

Mark the values of the lift digits as in [the elementary comparison](comparison.md#1-coordinates-influencing-two-kinds-of-hit), using (4) there. All marks at $`p_j`$ depend only on $`x=Qt\bmod1`$ and the single digit at $`p_j`$. Let $`T_j`$ be the event that this digit is marked. When the masks on $`S`$ are nonincreasing under divisibility, we have

```math
f'-f\le 1_{T_j}.
```

Indeed at every unmarked value, $`1_F`$ takes its common minimum as the digit varies with all other digits fixed. The same holds for $`f'`$ after averaging the other hidden digits, so there $`f'\le f`$. Consequently $`u_j\le\mathbb E_j[1_{B_j}1_{T_j}]`$.

The events $`D_{>j}\cap B_j`$ are disjoint. Thus their contributions with $`T_j`$ charge at most the probability of **some** ordinary hit of a row $`w`$ using a marked value at its assigned prime $`p(w)`$. This disjointness is essential when several rows from different groups share a center. The [distinct-center and equal-center calculation](comparison.md#3-unclean-hits) applies with just one prime per row, giving

```math
\sum_j\mathbb E[1_{D_{>j}}u_j]\le C(S,R)+4\tau_1,
  \qquad \tau_1=\frac1N\sum_{w\in R}1/p(w). \tag{15}
```

## 3. Arbitrary functions of the gcd

Even when the masks on $`S`$ need not be monotone, every unmarked digit value gives the same $`1_F`$ with the other digits fixed. Write $`K(x)`$ for the number of ordinary hits in $`S`$ at the given $`x`$, counting all labels separately. We have $`\mathbb E K\le2`$ and

```math
\mathbb E_j 1_{T_j}\le\min(1,K(x)/p_j)
```

because each ordinary hit requests at most one residue modulo $`p_j`$ in (4). Therefore

```math
f'-f\le1_{T_j}+\min(1,K(x)/p_j).
```

We may use (15) with an added cost at most

```math
\begin{aligned}
  \sum_j\mathbb E[1_{D_{>j}}1_{B_j}\sqrt{K(x)/p_j}]
  &\le (\mathbb E K)^{1/2}\left(\sum_j \Pr(B_j)/p_j\right)^{1/2}\\
  &\le 2\sqrt{\tau_1}.
\end{aligned}
```

This uses Cauchy, disjointness and $`\Pr(B_j)\le2|G_j|/N`$. Neither argument needs a restriction on the number of chosen intervals per center, and no mask condition on the nonmultiples is needed.

One may order primes decreasingly to take $`p(w)`$ equal to the largest prime factor of $`q_w`$. With any ordering and $`0<\delta\le1`$,

```math
\tau_1\le \delta\sum_{p\le1/\delta}1/p+b\delta
  \ll\delta\log\log(e^e/\delta). \tag{16}
```

In particular $`\tau_1\to0`$ whenever $`\delta\to0`$. This proves the strengthened form of (1).

## 4. Averaging the individual exception counts

For $`p\mid Q`$ let $`\delta_p=N^{-1}\#\{w\in R:p\mid q_w\}`$. In every version of (1) using $`\tau_1`$, we can replace $`b\delta`$ by

```math
\Delta=\frac1N\sum_{w\in R}\delta_{p(w)}.
```

Indeed in (2) of the [finite digit estimate](../digit-avoidance/README.md#2-weighted-intervals-and-finite-torus-quotients) the partners of one assigned row $`w`$ at its step are at most $`N\delta_{p(w)}`$ in number. Moreover

```math
\tau_1^2\le\Delta\sum_{j:G_j\ne\varnothing}
  \frac{|G_j|}{N p_j^2\delta_{p_j}}
  \le\Delta\sum_p p^{-2}
```

by Cauchy. Order primes by increasing exception count if desired, so $`\Delta=N^{-1}\sum_{w\in R}\min_{p\mid q_w}\delta_p`$. Thus $`\Delta\to0`$ suffices for the consequence in Theorem 1, with the other vanishing requirements only on $`d(V)`$ and $`C(S,R)`$.
