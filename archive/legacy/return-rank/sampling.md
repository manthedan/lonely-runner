# Sampling at all heights

[Main results and proof index](README.md)

## 1. Small boxes in a cyclic group

Use [the common cutoff](lattice.md#1-a-common-cutoff). Fix a speed $`b\in W`$ with $`b\ge c_0B`$, and write $`m_b=b/q`$. For any $`S\subseteq W`$ and $`R>0`$ put

```math
P_S(R)=\{j\bmod m_b:\ \|j u_v/m_b\|\le R\quad(v\in S)\}.
```

There is a constant integer $`d`$ such that for all large $`N`$, all $`S`$, and all $`0<r\le R\le N^{-1/3}`$,

```math
|P_S(R)|\le(1+2R/r)^d |P_S(r)|. \tag{4}
```

To see this, represent each $`j\in P_S(R)`$ by the vector of its signed residuals in $`[-R,R]^S`$. They span a space of bounded dimension. Indeed any square minor of size $`d`$ has determinant of magnitude at most $`d!R^d`$ and denominator dividing $`m_b`$. Expand the determinant using that each vector equals an integer vector plus a scalar multiple of the same vector $`u/m_b`$ by an integer scalar. Terms with two such multiples vanish. Since $`m_b\le D^2 N^{C_0}`$, take any fixed $`d>3C_0`$ to force all these determinants to vanish.

In that real span choose a maximal subset of the vectors at pairwise distance greater than $`r`$ in the maximum norm. Its size is at most $`(1+2R/r)^d`$, by disjoint balls of radius $`r/2`$ in the norm of the span. Every $`j`$ belongs to a translate of $`P_S(r)`$ at one of the chosen representatives, by maximality. This proves (4), also when different residues have identical vectors or the dimension is zero.

## 2. A large decrease from one further test

Use

```math
Q=\left\lfloor\frac{\log N}{(\log\log N)^2}\right\rfloor,
  \qquad L=Q!,\qquad a=\frac{\rho_*}{2L}.
```

Thus $`\log L=O(\log N/\log\log N)`$. Given $`S`$, call a speed $`w\in W`$ effective if

```math
|P_{S\cup\{w\}}(a)|\le\frac{5^d}{Q+1}|P_S(a)|.
```

We claim that whenever

```math
|P_S(a)|>(1+2Q)^d L_0 L, \tag{5}
```

more than $`(\beta-\epsilon/2)N`$ speeds in $`W`$ are effective.

Indeed take $`j\in P_S(a/Q)`$. For any ineffective $`w`$, the $`Q+1`$ translates

```math
P_{S\cup\{w\}}(a)+h j,\qquad 0\le h\le Q
```

are contained in $`P_S(2a)`$. The latter has size at most $`5^d|P_S(a)|`$ by (4). Two translates intersect, so $`\|h' j u_w/m_b\|\le2a`$ for some $`1\le h'\le Q`$. As $`h'\mid L`$, we have

```math
\|L j u_w/m_b\|\le \rho_*.
```

If the claim failed, [the fine grid bound (1)](lattice.md#1-a-common-cutoff) applied to $`x=Lj/m_b`$ would yield

```math
\operatorname{dist}(Lj/m_b,L_0^{-1}\mathbb Z)\le Kq\rho_*/B.
```

Multiplication by $`m_bL_0`$ gives an integer within $`KD L_0\rho_*<1`$ of zero, so $`m_b\mid L_0 L j`$. This leaves at most $`L_0 L`$ possible residues $`j`$. Now (4) with $`r=a/Q`$ and $`R=a`$ contradicts (5).

## 3. Counting separated angles

Take a maximal family $`\mathcal T\subseteq\mathcal R_\rho`$ at pairwise distance greater than $`3\rho/(c_0 B)`$, with $`0<\rho\le N^{-1/2}`$. The corresponding arcs about these angles cover $`\mathcal R_\rho`$. By [the large speeds (2)](lattice.md#1-a-common-cutoff), some choice of $`b`$ as above belongs to $`U_\theta`$ on at least a $`\delta`$ fraction of this family. Restrict to those angles.

Start with $`S`$ empty. While (5) holds, each remaining angle has more than $`\epsilon N/2`$ effective speeds in its set $`U_\theta`$, since at most $`(\beta-\epsilon)N`$ speeds of $`W`$ fail its return test. By averaging, some effective speed belongs to $`U_\theta`$ for at least an $`\epsilon/2`$ fraction of the remaining angles. Add it to $`S`$ and retain that fraction. After at most $`O(\log N/\log\log N)`$ steps (5) must fail, since $`|P_S(a)|`$ starts at $`m_b\le D^2 N^{C_0}`$, stays positive and decreases by a factor at least $`(Q+1)/5^d`$ per step.

For each remaining angle take $`j=\operatorname{round}(b\theta)\bmod m_b`$. It belongs to

```math
P_S((1+D/c_0)\rho)
```

by the triangle inequality, since $`b`$ and all speeds in $`S`$ return. A given $`j`$ leaves at most $`q`$ possible values of $`\operatorname{round}(b\theta)`$ modulo $`b`$. Each value gives an arc of radius $`\rho/b`$, so occurs at most once by separation.

By (4) with the larger of $`a,(1+D/c_0)\rho`$ as outer radius, and the failure of (5), the remaining family has size at most

```math
q(1+2Q)^d L_0 L \big(3+2(1+D/c_0)\rho/a\big)^d.
```

Restoring the original family costs at most $`\exp(O(\log N/\log\log N))`$. Use $`q\le G`$ and the estimates on $`L,a`$ to get

```math
|\mathcal T|\le G (1+\rho/\rho_*)^d
\exp(O(\log N/\log\log N)).
```

Summing the arc lengths gives the first upper bound of [Theorem 1](README.md#1-results).
