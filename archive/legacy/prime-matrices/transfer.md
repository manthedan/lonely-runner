# Two tests after multiplying time by two primes

[Statement](README.md) · [Application](application.md)

## 1. Which labels need testing

Use Theorem 2 with notation $`x,y`$ at the first and second sparse positions. At either prime call valuation $`k`$ at its threshold **equal**, larger valuation **high** and smaller valuation **low**. Write $`I_1,I_2`$ for the intervals at $`x,y`$.

Uniformly per term, up to errors $`O(P^{-1/(32D^2)})`$, $`D=d+1`$, we need only the case

```math
x\ \text{equal at }p,\ \text{high at }q,\qquad
y\ \text{high at }p,\ \text{equal at }q. \tag{4}
```

Indeed if both labels are high at one prime, use [the two-high comparison](../marked-profiles/shifts.md#2-two-high-labels-and-a-unit-after-normalization) there. The progression labels with extra divisibility cost $`O(P^{-1})`$ by conditional pair moments and the horizontal law modulo that prime. For one low and one high use [the high-low comparison](../marked-profiles/shifts.md#3-one-high-label-and-one-low-label) at exponent $`k`$, which must be positive in this case. Both arguments allow moving exponents. For arbitrary heights apply [the height substitution](../prime-moving/height.md), also throughout the rest of this proof.

For $`r=p,q`$ set $`v'_r=v_N(j)/r^{k_r}`$. Keep only structural columns for which $`r\nmid v'_r`$ at both primes. The loss is again $`O(P^{-1})`$. These restrictions depend only on original horizontal residues modulo $`p,q`$ on passing to a subsequence. Put

```math
b=p^{k_p}q^{k_q}.
```

Use in the first position the election within $`\{w\in W:bq\mid w\}`$ and in the second within $`\{w\in W:bp\mid w\}`$. A change from the old election requires a numerator divisible by $`p`$ or $`q`$. Indeed an old competitor removed from a given election has strictly smaller valuation than the tested label at one of these primes. A competitor $`w'`$ requires $`w/\gcd(w,w')`$ to divide the numerator at $`w`$. The changes thus cost $`O(P^{-1})`$ for single means, by the uniform raw numerator bound. The same estimate holds for the distinct-center product against the marker, by subtracting unmarked conditional pair formulas with the full ordinary marker in place of the selected one. Here and below we use [conditional sparse pair and single moments](../slope-colors/affine.md#1-statement), including with separate elections and with all fixed numerator restrictions.

## 2. A change of variable

Write $`v=v_N(j)`$ and $`v^\circ=v/b`$. For each of $`pq`$ integer representatives $`t_0`$ modulo $`pq`$, chosen zero modulo $`m`$, make the change

```math
\begin{split}
t'&=pqt-(pq-1)t_0/b,\qquad
\ell'=pq\ell-(pq-1)v^\circ t_0,\\
n'&=p n-(pq-1)(x/(bq))t_0,\qquad
k'=q k-(pq-1)(y/(bp))t_0.
\end{split} \tag{5}
```

Here $`n,k`$ are the old sparse numerators. The new structural label is unchanged, with error interval $`pqJ`$ and condition $`m\mid\ell'`$. The new sparse labels are $`x/q,y/p`$ with intervals $`pI_1,qI_2`$. Use the elections just described divided by $`q,p`$ respectively, meaning that every speed in each election is divided by the indicated prime. The tests are unchanged. In fact the first mask has period $`x/(bq)`$ also before division, and multiplication by $`p`$ preserves it since $`p\nmid x/(bq)`$. The same holds in reverse order for the other mask. The map on every center is the same affine map as that on time, so distinctness is preserved.

For fixed $`t_0`$ the target requires

```math
\ell'\equiv v^\circ t_0\bmod pq,\qquad
n'\equiv(x/(bq))t_0\bmod p,\qquad k'\equiv(y/(bp))t_0\bmod q.
```

These are exactly the integrality conditions on the inverse. Every retained target column determines one representative. Thus in terms of

```math
c_r(i)=\ell'_i/v'_r(i)\bmod r\quad (r=p,q)
```

on a column $`i`$, the other matches are

```math
n'\equiv (x/(qp^{k_p})) c_p(i)\bmod p,\qquad
k'\equiv (y/(pq^{k_q})) c_q(i)\bmod q. \tag{6}
```

The old integral equals $`1/(pq)`$ times the new one with these matches. Indeed the left count occurs once per representative. In each new integral use the uniform time law on the image interval, of length $`pq N!`$. The periods for the counts divide $`mpq`$ even when $`b`$ varies. In particular (5) uses no assumption that $`b`$ divides $`N!`$. To pass to joint limiting laws first cap the full ordinary column count on the left. For each representative this corresponds on the right to capping its own ordinary count with the prescribed congruence. At fixed primes the sparse products are uniformly integrable by the affine moment formula. After taking limits the caps can be removed by domination with the unmarked ordinary columns and the same conditional moments. All residues in (6) can be recorded by sublists since the primes are fixed.

## 3. A matrix on the two sets of residues

Work on the target side in the limit. Call the two new sparse counts with digits $`u,v`$ prescribed in (6) $`X_u,Y_v`$. Include the observations $`\mathcal Z`$ of [the plane law](../plane-colors/README.md#1-the-law) for the structural bit, also using the unmarked conditional moment statements given these observations. Write $`r_i`$ for the bit and $`\widetilde r_i=r_i-\mathbb E[r_i\mid\mathcal Z]`$. Use the same bits and observations in all terms.

The conditional mean of $`X_u`$ is the first modified single mean at the source, for every $`u`$. Indeed for each tested label its new mask has period prime to $`p`$, so widening by $`p`$ and specifying a residue cancel exactly. The second count has the corresponding identity at $`q`$. Conditionally on $`\mathcal Z`$ the mean of their distinct-center product is the product of these constants. The new marker mean divided by $`pq`$ equals its old mean, either by (5) or single intensity. Thus we can replace the bit in the distinct-center count by $`\widetilde r_i`$ to compute the modified discrepancy.

We can now use the full product at a further cost $`O(P^{-1})`$. For a common center at the source the second numerator must be divisible by $`p`$ and it has at most one first partner. Thus the extra cost is bounded by using the full ordinary source marker and the second sparse single mean with this divisibility. This applies to the absolute bound on the right after (5), since the residual bit has modulus at most one. One can also see the bound directly in the limiting law. At a fixed target column the conditional mean of a common center is given by the shared sparse measure at digits $`u,v`$. Summed over these digits it is $`O(P)`$ by uniqueness and the full first single mean. The digits on the unweighted column are uniform independent by [ordinary single intensity](../pair-incidence/positions.md#2-the-two-numerators), using the full horizontal box and the unit restrictions. This gives the same bound.

Let $`M_{p,q}(u,v)`$ be the sum of the $`\widetilde r_i`$ over the indicated structural columns with digits $`(u,v)`$. We have proved

```math
\Delta_{p,q}
  =\frac1{pq}\mathbb E[X^\top M_{p,q}Y]
  +O(P^{-1/(32D^2)}). \tag{7}
```

Here and in the rest of the proof $`X,Y`$ in matrix expressions denote the two vectors of counts. For every $`u,v`$,

```math
\mathbb E[X_uY_v\mid\mathcal Z]\ll1.
```

Indeed the distinct-center mean is bounded, and a common center costs at most one first hit. Any ordinary or $`\mathcal Z`$-measurable deletion of columns in (7) therefore costs at most a constant times the expected deleted count divided by $`P^2`$.

## 4. A uniform moment

For each $`u`$, $`X_u`$ has uniformly bounded $`L^{5/2}`$ norm. To check this use the first congruence in (6) and write $`x_0=x/(q p^{k_p})`$. Its new error is

```math
pN\left(x_0\frac{p^{k_p} t'-u}{p}
  -\frac{n'-x_0u}{p}\right).
```

The last quotient is integral. Thus we can dominate by a full count of distinct centers on the distinct positive labels $`x_0`$ in a fixed enclosing window, with integer period and uniform time. In fact equality of centers after this change is equivalent to their old equality at $`x/q`$, and the election gives uniqueness. Use [the tail estimate for arbitrary heights](../ratio-root/unequal.md#1-statement) with its parameter $`1/4`$ and sum on dyadic levels. The same argument applies to every $`Y_v`$. The triangle inequality for the squared norms now gives

```math
\left\|\frac{\|X\|_2}{\sqrt p}\right\|_{5/2}
  +\left\|\frac{\|Y\|_2}{\sqrt q}\right\|_{5/2}\ll1. \tag{8}
```
