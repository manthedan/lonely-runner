# High levels of a smooth Fourier sum

## 1. The subtraction

Fix $`\epsilon>0`$ and $`C>2`$. Use scales

```math
H^\epsilon\le M\le H,\qquad 1\le h\le H,\qquad
H^{2+\epsilon}\le N\le H^C,\qquad Y=Nh,\quad X=YM.
```

Take any $`V\subset[Y/2,Y]`$ of at most $`N`$ integers. Let $`c_v`$ be complex coefficients of modulus at most one, and let $`\psi`$ be smooth with compact support away from zero. All bounds are uniform for families with common compact support away from zero and bounded derivatives of each fixed order. As in [the prime sum estimates](../assigned-angles/README.md#1-a-special-case), use

```math
G(t)=\frac1N\sum_{v\in V} c_v
\sum_{m\in\mathbb Z}\psi(m/M)e(mv t),
  \qquad e(x)=e^{2\pi i x}.
```

For any fixed $`0<\eta<\epsilon/4`$, take all arcs

```math
|t-a/q|\le H^\eta/X,\quad
1\le q\le h M H^\eta,\quad (a,q)=1.
```

Their centers have spacing at least $`1/(h M H^\eta)^2`$, so these arcs are disjoint for large $`H`$. On each arc let $`Z`$ be the part of $`G`$ with $`q\mid v`$. Elsewhere set $`Z=0`$. Write $`R=G-Z`$.

Use $`\lesssim`$ for a bound up to $`H^{o(1)}`$ and $`\asymp_*`$ for both bounds as $`H\to\infty`$.

**Theorem 3.** With $`\rho=|V|/N`$,

```math
\int|R|^2\lesssim \rho\, M/N,\qquad
\int|R|^3\lesssim \rho\, M/N. \tag{1}
```

For any fixed $`\alpha>0`$ and $`A\ge H^\alpha`$,

```math
|\{t:|R(t)|\ge A\}|
  \lesssim \rho^2 M/(N A^3). \tag{2}
```

These bounds require neither a spacing assumption on reduced ratios nor any exclusion of progressions.

**Proof.** By Parseval, $`\int |G|^2\lesssim \rho M/N`$, since each nonzero frequency has subpower multiplicity by the divisor bound. For an arc around $`a/q`$, put $`u=X(t-a/q)`$ and $`\mu_q=\#\{v\in V:q\mid v\}/N`$. Poisson summation on these labels and rapid decay of the Fourier transform give

```math
|Z|\ll M\mu_q (1+|u|)^{-2}.
```

Indeed the nearest dual integer is $`a v/q`$, with scaled distance $`|u|v/Y`$, and all others have distances at least $`M/2`$ after rescaling. Now $`q\mu_q\le h`$, and $`\sum_{q\ge1}\mu_q\lesssim\rho`$ by divisors again. Thus

```math
\int|Z|^2\ll (M^2/X)\sum_q q\mu_q^2
  \lesssim \rho M/N.
```

For (2), Poisson summation on the surviving labels gives at least

```math
c_0 N A/M
```

hits $`(v,n)`$ with $`|v t-n|\le H^\delta/M`$ for any fixed $`0<\delta<\eta/2`$ and a suitable $`c_0>0`$. Each label contributes $`O(M/N)`$, and the others together contribute a quantity decaying faster than any fixed power. All centers are within $`2H^\delta/X`$ of $`t`$. If one center carries at least half the hits then in reduced form its denominator is at most $`2h M/(c_0 A)`$, by counting multiples in $`[1,Y]`$. Its arc would remove those labels, a contradiction.

Apply [Theorem 1](tail.md#1-statement) to the full list. Its count after deleting a largest center is no smaller than the corresponding count on the surviving labels. Use $`K=c_0 N A/(2M)`$ and $`\mu=2 |V| H^\delta/M`$, with $`\delta<\alpha/2`$. The theorem applies for large $`H`$, since $`K/\mu`$ grows by a fixed power when $`V`$ is nonempty. It suffices to take $`A\ll M`$ by the trivial bound. We get

```math
|\{t:|R|\ge A\}|\lesssim
H^{2\delta} \frac{\rho^2 M}{N A^3}.
```

Let $`\delta`$ decrease to zero. This proves (2). Summing dyadically and using the square bound for $`|R|\le H^\alpha`$ gives the cubic bound in (1) by letting $`\alpha`$ decrease to zero as well.

## 2. Saturation at shorter multiplier length

Take finitely many tests as in §1, with common scales and their own $`V_i,c_{i,v},\psi_i,R_i`$. Suppose $`A\ge H^\alpha`$ for a fixed $`\alpha>0`$ and

```math
E=\bigcap_i\{t:|R_i(t)|\ge A\},\qquad
|E|\gtrsim M/(N A^3). \tag{3}
```

Here and below $`\gtrsim`$ allows a subpower loss.

**Theorem 4.** There are $`P\asymp_* A`$, $`L\asymp_* M/A`$ with $`L\to\infty`$ and a set $`S`$ of measure $`\gtrsim L/N`$ with the following properties. Every $`s\in S`$ equals $`p t\bmod1`$ for some $`t\in E`$ and prime $`p\in[P,2P]`$. Let $`X_i(s)`$ be the number of hits $`(v,n)`$ on $`V_i`$ with $`|vs-n|\le1/L`$ and $`T_i(s)`$ the count after removing a largest center. Then uniformly in $`s\in S`$ and for every role,

```math
\frac{L}{N} T_i(s)\to\infty,\qquad
X_i(s)\lesssim N/L.
```

In particular one may choose a real smooth compactly supported $`\phi`$ with $`\widehat\phi\ge0`$, independent of the sequence, such that uniformly on $`S`$ in each role

```math
\frac1N\sum_{v\in V_i}\sum_{m\ne0}
\phi(m/L)e(m v s)\longrightarrow+\infty. \tag{4}
```

**Proof.** In the proof of Theorem 3 choose a common positive $`c_0`$ for the finitely many roles and let $`\delta\to0`$ sufficiently slowly that the same hit count holds and $`B=H^\delta\to\infty`$. At scale one with $`r_v=B/M`$, all roles then have

```math
T_i(t)\ge K=c_0 N A/(2M)\quad(t\in E).
```

Choose $`P=A/B^2`$ and $`L=M/(2 P B)`$. Then $`P\asymp_* A`$, $`L\asymp_* M/A`$ and $`L\gg B\to\infty`$ by $`A\ll M`$. We have $`P\mu_i/K=O(1/B)`$ and $`1/(P^2 K)\asymp_* M/(N A^3)`$. Apply the second case of [Theorem 2](tail.md#4-a-large-target-set-at-saturation), using the optional lower bounds after removing a center for all roles. The image condition has $`e=0`$, and the counts at scale $`2P`$ now use radius $`1/L`$. This gives the assertions on $`S`$ since $`K\asymp B N/L`$.

To obtain (4), take $`\phi`$ a convolution of a nonzero nonnegative even smooth bump with itself, with the bump supported in $`[-1/10,1/10]`$. Then $`\widehat\phi`$ is nonnegative everywhere and bounded below by a positive constant on $`[-1,1]`$. Poisson summation including $`m=0`$ gives a lower bound $`\gg L K/N`$ on $`S`$. Removing $`m=0`$ costs $`O(1)`$.
