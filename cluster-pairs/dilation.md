# Dilation and the pair intensity

[Main results and proof index](README.md)

## 1. Reducing to one finite coordinate

Use [the density and its invariances](translation.md#3-invariance-of-the-density). For each pair of labels and each prime, make a linear change by a matrix in $`\mathrm{GL}_2(\mathbb Z_p)`$ taking the primitive direction to the first basis vector. This can be done measurably by adjoining a basis vector to the direction to get a matrix of unit determinant and inverting. These transformations preserve Haar measure and every region $`(d^{-1}\widehat{\mathbb Z})^2`$, and commute with multiplication by rationals. Write $`b,c`$ for the transformed finite coordinates.

For almost all label pairs the density is independent of $`b`$ up to null sets, by invariance under translations at single primes. Indeed finite sums of the available translations are dense in $`\mathbb A_f`$, so invariance holds under all translations by continuity. Averaging over each $`d^{-1}\widehat{\mathbb Z}`$ gives the assertion by exhaustion. We therefore write the density as $`g_{\ell,\ell'}(y,c)`$, where $`y=s'-s`$. By (6),

```math
g_{\ell,\ell'}(qy,qc)=g_{\ell,\ell'}(y,c)
  \qquad(q\in\mathbb Q_{>0}). \tag{7}
```

Fix a compact speed range, taking all labels there, and integrate $`g_{\ell,\ell'}`$ against $`\sigma(d\ell)\sigma(d\ell')`$ over these labels to get a bounded nonnegative function $`g(y,c)`$. Fix a positive integer $`d`$ and write

```math
C_d=d^{-1}\widehat{\mathbb Z},\qquad
H(y)=\int_{C_d}g(y,c)\,dc.
```

We will show $`H=0`$ almost everywhere.

## 2. A bound at long distances

Write $`U`$ for the mark window of the chosen labels and finite coordinates in $`C_d`$. Put $`m=\mathbb E Y([0,1]\times U)`$ and $`m_M`$ equal to the mean after retaining at most $`M`$ roots at each individual time in this window. Then $`m_M\uparrow m`$. On $`[0,T]`$ the truncated count has first moment $`T m_M`$, hence second moment at least $`T^2m_M^2`$. Its same-time pairs including the diagonal contribute at most $`MTm_M`$. The integral of the full deficit on $`([0,T]\times U)^2`$ therefore satisfies

```math
d\int_{-T}^T(T-|y|)H(y)\,dy
  \le T^2(m^2-m_M^2)+MTm_M.
```

The factor $`d`$ is the volume of the discarded coordinate $`b`$. Taking $`T\to\infty`$ and then $`M\to\infty`$ gives

```math
\int_{-T}^T H(y)\,dy=o(T), \tag{8}
```

using the bound at twice the length.

## 3. A supply of prime pairs

Fix a real $`R\ge2`$. There is an absolute $`C`$ such that one can take pairs $`(p_j,q_j)`$ of primes, all prime entries distinct and above any specified cutoff, with

```math
R\le p_j/q_j\le CR,\qquad \sum_j1/q_j=\infty.
```

Here are elementary details. Put $`\vartheta(x)=\sum_{p\le x}\log p`$. The inequalities

```math
\frac{4^n}{2n+1}\le\binom{2n}{n}\le4^n
```

give $`\vartheta(2n)-\vartheta(n)\le2n\log 2`$ by the first powers of the primes in that interval. Summing at powers of two gives $`\vartheta(x)\le4x\log2`$. Conversely the exponent of each prime in the binomial is at most the number of powers of that prime up to $`2n`$, by the factorial formula.
The powers of exponent at least two contribute $`O(\sqrt n\log n)`$ to the logarithm, by counting their bases. Thus $`\vartheta(x)\ge x(\log 2)/2`$ for all sufficiently large $`x`$. In particular $`[x,16x]`$ contains $`\gg x/\log x`$ primes. Match primes in this interval with primes in $`[16Rx,256Rx]`$ to make $`\gg_R x/\log x`$ pairs. Use successive $`x`$ increasing geometrically with ratio $`512R`$. This proves the assertion with $`C=256`$.

## 4. Comparing two distance ranges

Take $`a>0`$ and use $`J=[-a,a]`$, $`J_R=[-CRa,CRa]`$. We claim

```math
\frac12\int_J H\le \frac1R\int_{J_R}H. \tag{9}
```

Choose the prime pairs in §3 avoiding all primes dividing $`d`$. At each pair inspect the two valuations of $`c\in C_d`$, in the order $`(p_j,q_j)`$. Stop at the first pair with values $`(0,1)`$ or $`(1,0)`$. The events at distinct pairs are independent under normalized Haar measure. The probabilities of the two alternatives at pair $`j`$ are

```math
\frac{(1-1/p_j)(1-1/q_j)}{q_j},
  \qquad
  \frac{(1-1/p_j)(1-1/q_j)}{p_j},
```

respectively. Thus the stopping index is finite almost surely. Let $`D_j,E_j`$ be the sets stopping at $`j`$ in the first and second alternatives. Write $`D=\bigcup_jD_j`$, $`E=\bigcup_jE_j`$. Then $`|D|/d\ge1/2`$ and $`|E|/d\le1/R`$.

Multiplication by $`r_j=p_j/q_j`$ maps $`D_j`$ bijectively onto $`E_j`$. By (7) and the product formula,

```math
\int_{J\times D_j}g(y,c)\,dy\,dc
  =\int_{r_jJ\times E_j}g(y,c)\,dy\,dc.
```

Indeed multiplication by $`r_j`$ scales the two Haar factors by $`r_j`$ and $`1/r_j`$. Sum over $`j`$ and enlarge each $`r_jJ`$ to $`J_R`$, giving

```math
\int_{J\times D}g\le\int_{J_R\times E}g.
```

For any $`\epsilon>0`$ approximate $`g`$ on $`J_R\times C_d`$ to within $`\epsilon`$ in $`L^1`$ by a function depending on only finitely many of the prime coordinates and on $`y`$. Such functions are dense by the product sigma field. Choose the prime pairs beyond all these primes. For the approximation, restriction in $`c`$ to $`D`$ or $`E`$ multiplies the integral by exactly $`|D|/d`$ or $`|E|/d`$. Consequently

```math
\frac{|D|}d\int_J H\le\frac{|E|}d\int_{J_R}H+4\epsilon.
```

Since the bounds on these fractions were uniform, this proves (9).

Now send $`R\to\infty`$ and apply (8). We obtain $`\int_J H=0`$. Exhausting the ranges of $`a,d`$ and the labels gives $`\Delta=0`$ by nonnegativity, and [the cluster implication](process.md#1-roots-and-clusters) proves Theorem 2.
