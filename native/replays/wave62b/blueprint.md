# Wave 62B · Reflected holes and the zero residue

**Step 1 [scope].** Take $`k`$ distinct integers $`S\subset[1,M]`$, $`M\le2k^2`$. For $`0\le b<M`$ integral, lift $`S-b`$ modulo $`M`$ to $`V_b\subset[1,M]`$, representing zero by $`M`$. Put $`L(V)=\max_t\min_{v\in V}\|vt\|`$ with nearest-integer distance.
Ordinary Sidon means uniqueness of nonzero directed integer differences in $`S`$. No such condition on the wrapped $`V_b`$ is required. The cyclic version takes differences modulo $`M`$.

**Step 2 [exact obstruction first].** Use primes $`P\in[6k/5,19k/10]`$ and write $`n`$ for their number. Let $`G_b(P)`$ count $`1\le a<P`$ with clearance strictly above $`1/k`$ at $`a/P`$. If $`P`$ divides a speed then $`G_b(P)=0`$. Otherwise

```math
G_b(P)=\#\{u\in\mathbb F_P^\times:\{u,-u\}\cap(V_b\bmod P)=\varnothing\}.
```

Indeed $`1<P/k<2`$ leaves just $`0,\pm1`$ forbidden after multiplication, and $`u=a^{-1}`$. Each success actually gives at least $`2/P`$. Call a prime **free** at $`b`$ when it divides no speed, and count by $`D_b`$ the free primes with $`G_b(P)<k/100`$.

## THM_W62B_REFLECTION

**Step 3 [statement].** For all sufficiently large $`k`$ and $`1\le r\le n`$ set

```math
A=\begin{cases}
  n &\text{for a cyclic Sidon set with }M=k^2-k+1,\\
  k\sqrt n &\text{for any ordinary Sidon set}.
\end{cases}
```

There is an absolute $`K`$ such that if $`r^2\ge K A`$ then $`\#\{b:D_b\ge r\}\le K A/r`$, with either applicable row. In particular for fixed $`0<\epsilon<1`$, outside $`O_\epsilon(1)`$ and $`O_\epsilon(\sqrt{k\log k})`$ cuts respectively, every free prime except fewer than $`\epsilon n`$ supplies at least $`k/100`$ numerators.
Thus any cut with at least $`2\epsilon n`$ free primes outside this exception has $`\gg_\epsilon k^2/\log k`$ successful pairs. Here $`n\asymp k/\log k`$ by the prime number theorem.

**Step 4 [uses 2, common lists].** Partition the cuts into constantly many consecutive blocks. Write $`Y`$ for the union of $`V_b+b`$ in one block. Use a fixed weight $`0\le w\le1`$ supported on their intersection. Require

```math
|Y|\le(1+10^{-3})k,\qquad \sum_{y\in Y}(1-w(y))\le k/200.
```

For the ordinary row group by $`\lfloor |S\cap[1,b]|/\lceil k/1000\rceil\rfloor`$. At most $`\lceil k/1000\rceil-1`$ entries move by $`M`$ within each group. The indicator of the intersection works. Steps 8–9 give a smoother choice for the cyclic row.

**Step 5 [uses 2,4, reflection].** Put $`T=\mathbb F_P\setminus(Y\bmod P)`$, $`W(z)=\sum_{y\equiv z\bmod P}w(y)`$ and $`F=W*1_T`$ with counting convolution. If $`P`$ contributes to $`D_b`$ then

```math
|T\cap(2b-T)|\le1+G_b(P),\qquad
F(2b)\ge |T|-1-G_b(P)-k/200.
```

Each reflected hole pair away from $`b`$ gives an allowed step. Every remaining reflection lands in $`Y\bmod P`$, with distinct images, so choosing one preimage per image loses at most the weight deficit. Since $`|T|\ge k/6`$ and $`1-k/P\ge1/6`$, this forces $`F(2b)-\overline F\ge k/100`$ for large $`k`$, where $`\overline F=|T|\sum_y w(y)/P`$.

**Step 6 [uses 5, exceptional residues].** Write $`e(x)=\exp(2\pi i x)`$, $`f(t)=\sum_y w(y)e(yt)`$ and $`U_P=\max_{1\le j<P}|f(j/P)|`$. Count by $`h_P`$ the residues of cuts contributing at $`P`$ within this block. Doubling is injective. By Parseval for unnormalized transforms,

```math
h_P(k/100)^2\le\sum_z |F(z)-\overline F|^2
  =\frac1P\sum_{j=1}^{P-1}|f(j/P)|^2|\widehat{1_T}(j)|^2
  \le U_P^2 |T|.
```

**Step 7 [uses 4,6, fourth moment].** For the ordinary row every nonzero difference of the common entries has at most two representations. Its original difference lies in $`(-M,M)`$ and is determined modulo $`M`$, with at most two possible integer values, each unique. Thus $`\int_0^1|f|^4\le3k^2`$ by difference counting.
Sample $`g=f^2`$ at the reduced fractions $`j/P`$. Their circular spacing is at least $`1/(4k^2)`$. On the centered interval of that length, each sampled square modulus is at most its local average plus the integral of $`2|gg'|`$. Disjoint interiors, Cauchy–Schwarz and Parseval with frequencies through $`4M`$ give

```math
\sum_P U_P^4\le (4k^2+16\pi M)\int_0^1|g|^2=O(k^4).
```

Consequently $`\sum_P h_P\ll k^{-1}\sqrt{n\sum_P U_P^4}\ll k\sqrt n`$.

**Step 8 [cyclic row, smoothing].** Here every nonzero cyclic difference occurs once by counting, so the nonprincipal Fourier magnitudes of the set are $`\sqrt{k-1}`$ by squaring. Put $`H=\lfloor M/10^8\rfloor`$ and partition cuts into consecutive blocks of $`H`$ integers (possibly shorter at the end). At the first cut $`c`$ of a block define the taper on all integers by

```math
\phi(x)=H^{-1}(1_{[H+1,M-H]}*1_{[0,H-1]})(x)
```

using integer convolution. Put $`w(c+x)=1_{V_c}(x)\phi(x)`$ for all integers $`x`$. Only $`x\le H`$ can move, where the weight vanishes. The taper equals one from $`2H`$ through $`M-H`$. An interval of $`l`$ integers contains at most $`1+\sqrt{2l}`$ entries by counting distinct positive differences. Applied to both discarded ends and the moving interval, this gives both bounds in Step 4 for large $`k`$.

**Step 9 [uses 6,8, interpolation].** On $`1\le x\le M`$ expand $`\phi(x)e(tx)`$ into cyclic characters. Its coefficients are products of the two interval sums in Step 8 evaluated at $`t-j/M`$, divided by $`MH`$. By Cauchy–Schwarz and discrete Parseval their absolute sum is at most $`\sqrt{(M-2H)/H}=O(1)`$.
At $`t=i/P`$ with $`1\le i<P`$ the constant coefficient is $`O(P/M)`$ by geometric summation on the longer interval. Pairing with $`1_{V_c}`$ and restoring the phase $`e(ct)`$ gives $`U_P\ll\sqrt k+kP/M\ll\sqrt k`$. Hence $`\sum_P h_P\ll n`$.
This row includes every unit dilation of a Singer line of any prime-power order $`q`$. Indeed the cyclic quotient $`\mathbb F_{q^3}^\times/\mathbb F_q^\times`$ has order $`q^2+q+1`$. A trace plane gives $`q+1`$ projective points, and each nonscalar multiple is a distinct plane by nondegenerate trace duality, intersecting it in exactly one projective point.

**Step 10 [uses 4–9, packing].** In one block take the $`t`$ cuts with $`D_b\ge r`$. Put one incidence per contributing prime into the slot indexed by that prime and the cut residue. There are at most $`C A`$ slots by Steps 7 and 9 for an absolute $`C`$. Two different cuts share at most two slots since three band primes have product greater than $`M`$.
For $`E\ge rt`$ total incidences, Cauchy–Schwarz on slot loads gives $`E^2\le CA(E+2t^2)`$. For $`r^2\ge4CA`$ this gives $`E\le2CA`$. Sum over constantly many blocks and enlarge $`K`$. This proves Step 3.

**Step 11 [uses 3, scope of collapse].** Taking $`r=\lceil n^{7/8}\rceil`$ gives at most $`O(n^{1/8})`$ exceptional cyclic cuts and $`O(k n^{-3/8})`$ ordinary ones, with $`o(n)`$ losses among free primes. The number of successful primes lies between the number of free primes minus $`D_b`$ and the number of free primes.
Thus outside those exceptions a completely blocked cut must have a divisible speed for almost every band prime. This gives no sublinear bound on cuts with that divisibility property. Uniform clearance for large prime and cube orders and the general Sidon conjecture remain open.

## BARRIER_W62B_CUTOFF

**Step 12 [independent finite theorem].** For an ordinary Sidon set $`V\subset[1,k^2]`$ of size $`k`$ let $`p_*(V)`$ be the first prime with some numerator giving strict clearance above $`1/k`$, or infinity if none. The cyclic subfamily uses modulus $`k^2`$. The following counts concern the sets themselves, equivalently cut zero.
For $`k=7`$ there are $`2685848`$ sets. The largest $`p_*`$ is $`53`$, attained only by $`\{2,7,13,23,25,38,42\}`$, with witness $`6/53`$. Even at strict threshold $`1/8`$ this set first succeeds at $`6/29`$, beyond $`4k`$. Among $`4802`$ cyclic sets the maximum is $`37`$, attained four times.
For $`k=5`$ there are $`14126`$ sets. Among the $`1500`$ cyclic sets the maximum is $`79`$, attained only by $`\{1,3,4,14,22\}`$ with witness $`35/79`$. The same is the largest finite value among ordinary sets. Exactly three ordinary sets have $`p_*=\infty`$,

```math
\{1,3,4,12,16\},\quad\{1,3,4,12,18\},\quad\{1,3,9,12,19\}.
```

All three have $`L=1/5`$. The middle set is even cyclic Sidon modulo $`27`$. These are finite obstructions to universal cutoffs, with no asymptotic lower bound claimed.

**Step 13 [uses 12, exhaustive certificate].** In verify.py grow sorted prefixes with a bit mask $`d`$ of used positive differences. For each earlier $`y`$ exclude next entries in $`d`$ shifted left by $`y`$. The new differences are mutually distinct, so this excludes exactly the collisions. Reserve enough space for remaining entries. Cyclic uniqueness holds exactly when the mask is disjoint from its reflection $`j\mapsto k^2-j`$.
Intersect bit masks of successful pairs ordered by prime then numerator, up to the claimed maximum and $`1\le a\le\lfloor P/2\rfloor`$ by sign symmetry. A bit survives a speed $`v`$ exactly when $`k\min(av\bmod P,-av\bmod P)>P`$. The least surviving bit identifies the first prime.
For the three empty masks the closed intervals $`[(5j-1)/(5v),(5j+1)/(5v)]`$ over all speeds and $`0\le j\le v`$ cover $`[0,1]`$ by exact endpoint merging, with equality at $`1/5`$. The replay separately checks the reflection inequalities, convolution moments and slot packing on two small sets, plus the common support of the cyclic taper at small widths. Finite checks do not establish the asymptotic estimates.
