# Quasirandomness, Sidon and $`B_h`$ Sets, and Short Relations in the Lonely Runner Conjecture
**Daniel Dubats**

**Abstract.** We compare three ways of measuring additive structure in sets of integer speeds. Small relative cyclic Fourier coefficients force the largest simultaneous distance from the integers to tend to zero, even for lifts of perfect difference sets. At the other extreme, uniqueness of sums of length at least $`k^{1-10^{-90}}`$ gives a set of times of measure greater than $`1/25`$ with clearance above $`1/k`$ for sufficiently large $`k`$. The proof counts rational spans of relations on at most five speeds. A separate argument comparing two times needs only triples and gives an explicit linear coefficient cutoff. We also obtain a finite time bound for real speeds and explain the limitations of single-time moment tests.

*Transparency note.* This research and draft are AI-assisted under human direction. The finite calculations are reproducible with verify_paper.py. The repository label AUDITED denotes an AI cross-audit. The asymptotic arguments await independent human refereeing.

## 1. Introduction and main theorems

A runner moving at speed $`v`$ on a circle of circumference one passes the origin whenever $`vt`$ is integral. For a set $`V`$ of $`k\ge2`$ distinct positive integers, write $`\|x\|=\min_{n\in\mathbb Z}|x-n|`$ and put

```math
D_V(t)=\min_{v\in V}\|vt\|,\qquad L(V)=\max_{t\in\mathbb R}D_V(t),\qquad
p_N(V)=|\{t\in\mathbb T:D_V(t)>1/N\}|.
```

Here $`\mathbb T=\mathbb R/\mathbb Z`$ has probability length and $`N`$ may be real and positive. Compactness gives the maximum, and continuity gives $`p_N>0`$ exactly when $`L>1/N`$. Throughout, integer intervals in speed sets include both endpoints unless marked otherwise. The stationary observer is excluded from $`k`$. The lonely runner conjecture (LRC) asks for $`L\ge1/(k+1)`$. We call the strict inequality strict LRC. Clearance above $`1/k`$ is a further gain.

Perarnau and Serra [PS, Section 11, Problem 10] ask whether their Theorem 24 extends to quasirandom sets in the sense of Chung and Graham [CG], in particular to Sidon sets. They specify no Fourier normalization. Theorem 24, due to Czerwiński [C], fixes the number $`n=k`$ of speeds and lets $`N`$ tend to infinity. A uniform $`k`$-subset of $`[1,N]`$ then has $`L`$ tending to $`1/2`$ in probability. The same holds conditional on being Sidon, since each nontrivial pair-sum equality has probability $`O_k(1/N)`$ by exposing all but one participating speed, and there are only $`O_k(1)`$ possible equalities. A universal fixed-size assertion already fails for the Sidon set $`\{1,2\}`$ with $`L=1/3`$.

For growing $`k`$ the sampling range matters. Alon [A, Theorem 3.7] gives $`L\ge1/3`$ with probability tending to one for $`k\le(1-\varepsilon)\log_3 N`$ with fixed $`0<\varepsilon<1`$ [PS, Theorem 25]. See also Kravitz [K, Section 12] on sampling from arbitrary populations. In contrast, for $`k\le M=k^{O(1)}`$ a uniform $`k`$-subset of $`[1,M]`$ has $`L=O(\log k/k)`$ with high probability by Section 3.1. Thus even random sets lose the near-half conclusion in this range.

Write $`e(x)=\exp(2\pi i x)`$. For positive representatives $`V\subset[1,M]`$ with integral $`M`$, put

```math
\widetilde{1}_V(a)=k^{-1}\sum_{v\in V}e(av/M),\qquad
\eta=\max_{1\le a<M}|\widetilde{1}_V(a)|.
```

Dividing by $`M`$ instead would automatically give a small number whenever $`k=o(M)`$. The choice of representatives also matters, since adding $`M`$ to a speed changes its phase away from the grid.

A $`B_h`$ set has distinct sums for all distinct multisets of length $`h`$, repetitions allowed. The order $`h`$ is a positive integer. Adding copies of a fixed element shows that the same holds at every smaller positive order. In particular a nonzero integral relation whose coefficients sum to zero and whose positive coefficients sum to at most $`h`$ is impossible. Sidon means $`B_2`$. Equivalently, the ordered differences between distinct elements are distinct, by moving one summand across an equality of pair sums. We use the difference condition modulo $`M`$ for cyclic Sidon sets.

**Theorem 1.1 (Quasirandomness forces vanishing loneliness).** For $`V\subset[1,M]`$ as above,

```math
L(V)\le\min\{1/2,16\eta^{2/3}+10/M\}.
```

For each fixed $`h\ge2`$ there exist $`B_h`$ sets of every sufficiently large size with $`L=O(h\log k/k)`$.

**Corollary 1.1.** Let $`M\to\infty`$ and $`V=V_M\subset[1,M]`$. For Chung–Graham quasirandom sets of density at least a fixed $`c>0`$, we have $`L=o(1)`$, since the largest nonprincipal character sum is $`o(M)`$, equivalently $`\eta=o(1)`$ at this density. All positive lifts in the indicated interval of Singer, Bose–Chowla and Ruzsa sets, including translates and unit dilates, have $`L=O(k^{-1/3})`$. Every sequence of integer Sidon sets in $`[1,M]`$ with $`k\sim\sqrt M`$ has $`L=o(1)`$. This last scale is extremal by the Erdős–Turán bound $`k\le(1+o(1))\sqrt M`$ [ET].

Theorem 1.1 refutes the growing-$`k`$ formalization of Problem 10 that asks for near-half clearance under $`\eta\to0`$. Indeed Parseval gives $`\eta^2\ge(M-k)/(k(M-1))`$, so this hypothesis forces $`k\to\infty`$. For sparse sets the normalization by $`k`$ is an additional choice. The cyclic upper bound is weaker than the random estimate above. The fixed-order construction is existential. Powers of a sufficiently large odd integer form a $`B_h`$ set of any prescribed size by positional notation and have clearance $`1/2`$ at time $`1/2`$.

**Theorem 1.2 (Strict LRC below order $`k`$).** If $`V`$ is $`B_h`$ with $`h\ge k`$, then

```math
L(V)\ge\sqrt{\frac{2}{7\pi^2 k}},
```

which gives strict LRC for $`k\ge33`$. For all sufficiently large $`k`$, already $`h\ge k^{1-10^{-90}}`$ implies $`p_k(V)>1/25`$ and hence $`L(V)>1/k`$.

The second part saves a fixed power in the order. Section 5 gives the sufficient threshold $`\log k\ge3\cdot10^{92}`$. The argument exploits a restriction on how many speeds can be expressed in terms of the same few others after clearing small denominators.

**Theorem 1.3 (Cyclic translates and obstructions).** At least $`\lfloor k^2/4\rfloor/2`$ of the $`M`$ translations of a cyclic Sidon set satisfy strict LRC in positive representatives. Thus the proportion $`P_M`$ of successful translations satisfies $`\liminf P_M\ge1/8`$ when $`M\sim k^2`$. Yet the Singer translate $`\{6,8,9,14,26,30\}`$ modulo $`31`$ has no avoiding grid point $`t=r/31`$ ($`r`$ integral) at radius $`1/7`$, despite $`L=3/10`$. For any family of height $`O(k^2)`$ the fourth falling factorial moment of the hit count at radius $`1/(k+1)`$ diverges.

Beck and Everett [BE, Theorems 1(a) and 2] show that $`L\le1/(k+1)`$ forces an integer relation with odd coordinate sum and $`\ell^1`$ norm at most $`2k+3`$. Excluding such relations gives strict LRC. Yi, Gill, Kim and Bu [YGKB] use a corrected Riesz product and obtain an odd signed relation for $`n\ge11`$ when $`L\le1/n`$, the stronger clearance threshold considered here with $`n=k`$. They also show that for $`n\ge5`$ a Fourier certificate in their class supported on $`\{-1,0,1\}^n`$ cannot force a three-term relation. Section 4.2 likewise uses a product, but controls its mass through uniqueness of balanced sums. Neither odd-relation criterion alone gives Theorem 1.2. Even $`\{1,4,5\}`$ is Sidon and admits $`1+4=5`$. More generally, $`\{1,b,b+1\}`$ is $`B_h`$ for $`b>h+1`$ despite the same type of odd relation. Indeed, after subtracting one from each speed, a collision requires at least $`b`$ copies of $`b-1`$ on one side by coprimality. One can extend the set to any size by adjoining successive speeds larger than $`h`$ times the current maximum. Theorem 1.4 counts relations on few labels with possibly large coefficients. A failed count test need not imply any equation $`a+b=c`$.

For $`1\le j\le k`$, let $`R_j(H)`$ be the average over unordered $`j`$-subsets $`S`$ of

```math
\#\{c\in\mathbb Z^S:0<\|c\|_\infty\le H,\ \sum_{v\in S}c_vv=0\}.
```

Count both signs and permit zero coordinates. Thus the same pair relation can occur on many triples. For normalized real speeds of minimum one let $`R_j^*(H)`$ use $`|\sum c_vv|<1`$ in place of equality to zero.

**Theorem 1.4 (Short relations).** For the integer cutoffs $`400N`$ below, if $`R_3(400N)\le1/30`$, then $`p_N>1/300`$ for $`N=k+1,\ k\ge4`$, or $`N=k,\ k\ge64`$. In particular an upper bound of $`\binom{k}{3}/30`$ on the sum of the counts over unordered triples at cutoff $`400(k+1)`$ gives both conclusions for $`k\ge64`$.

For distinct normalized positive real speeds with integer cutoff $`H=k^{18}`$, $`k\ge8`$ and $`R_3^*(k^{18})\le1/(1000k)`$, clearance above $`1/k`$ occurs within $`100\lceil\log_2 k\rceil`$ laps of the slowest runner, even with arbitrary initial phases.

For real $`\lambda=2\alpha\ge2`$ let $`m`$ be the least odd integer at least $`12\lambda`$, $`\rho=(100\cdot32^{\lceil\lambda\rceil})^{-1}`$ and $`H=\lceil k/\rho\rceil`$. If $`k\ge m`$ and $`R_m(H)\le\rho`$, the measure with clearance above $`\alpha/k`$ is at least $`e^{-2\lambda}/2`$.

Section 6 also proves sharpness of the single-count cubic bound $`(k-4)/(3k^2)`$ for binomial moments and computes the order $`\Theta(k^2/M)`$ of a weighted triple count. These estimates explain why the proof uses two times and why the height of a sample enters the problem.

## 2. From cyclic characters to all real times

### 2.1. A count on the full interval

For $`0<g\le1/2`$ put $`T_g(x)=(1-\|x\|/g)_+`$, where $`y_+=\max(y,0)`$. Overlap of an interval of length $`g`$ with its translate, divided by $`g`$, gives this tent. Integrating the interval exponential and squaring its modulus gives

```math
\widehat T_g(n)=g\,\mathrm{sinc}^2(gn),\qquad
\mathrm{sinc}(y)=\frac{\sin(\pi y)}{\pi y},\quad \mathrm{sinc}(0)=1.
```

We take negative signs in Fourier transforms. The coefficients are nonnegative and summable by quadratic decay. The Fourier series represents the continuous tent by uniqueness, and evaluation at zero gives coefficient sum one.

Fix any real $`t`$. Summing over all differences of the first $`M+1`$ multiples, we obtain

```math
\sum_{i,j=0}^M T_g((i-j)t)
  =\sum_n\widehat T_g(n)\left|\sum_{j=0}^M e(njt)\right|^2
  \ge g(M+1)^2.
```

The diagonal contributes $`M+1`$. Each positive index difference $`v`$ has multiplicity $`2(M+1-v)`$ after merging signs and contributes nothing unless $`\|vt\|<g`$. Consequently the number of such $`v`$ in $`[1,M]`$ is at least $`((M+1)g-1)/2`$. Indeed when the numerator is positive division by $`2M`$ gives an extra factor $`(M+1)/M`$, and otherwise the claim is automatic. Applying this count at $`g/2`$, where the original tent is at least half on every hit, gives

```math
\frac1M\sum_{v=1}^M T_g(vt)\ge g/8-1/(4M).
```

### 2.2. Modulation before taking residues

The function $`v\mapsto e(uv)`$ need not be periodic modulo $`M`$. We arrange the convolution on the integers first. For $`1\le H\le M/2`$ integral set

```math
w=H^{-1}1_{[1,M-H]}*1_{[0,H-1]}.
```

Every contributing sum belongs to $`[1,M-1]`$. Each argument has at most $`H`$ representations, so $`0\le w\le1`$, and the total mass is $`M-H`$. In particular no pair crosses the cut between $`M`$ and $`1`$.

Let $`A,B`$ be the two indicators multiplied separately by $`e(ux)`$ at their integer arguments. Regard them now as cyclic functions. The cyclic convolution divided by $`H`$ agrees exactly with $`w(v)e(uv)`$ on positive representatives, including the zero residue where both sides vanish. This follows from $`e(ux)e(uy)=e(u(x+y))`$ before taking residues. For unnormalized cyclic transforms $`A^\wedge,B^\wedge`$ the sum of absolute values of the normalized coefficients of this convolution is bounded by

```math
\frac1{MH}\sum_{a\bmod M}|A^\wedge(a)B^\wedge(a)|
  \le\frac{\sqrt{M(M-H)}\sqrt{MH}}{MH}
  =\sqrt{(M-H)/H}.
```

The two squared norms follow by summing the characters over all residues. No restriction on $`u`$ has entered.

The empirical average on $`V`$ and the uniform interval average agree on constants. Their difference on any other cyclic character has modulus at most $`\eta`$. Apply the preceding estimate at $`u=nt`$ and sum with the tent coefficients. Absolute convergence justifies the exchange and the coefficient sum one bounds the difference for $`w(v)T_g(vt)`$ by $`\eta\sqrt{M/H}`$. This includes $`t=r/M`$ for composite $`M`$ with $`\gcd(r,M)>1`$. No frequency substitution needs to permute the residues.

If $`D_V(t)\ge g`$, the empirical average vanishes. Removing the weight costs at most $`H/M`$ in the uniform average. We obtain

```math
g/8\le 1/(4M)+H/M+\eta\sqrt{M/H}.
```

Take $`H=\max(1,\lceil M\eta^{2/3}\rceil)`$. If $`H>M/2`$, then $`\eta^{2/3}+1/M>1/2`$ and the trivial bound suffices. Otherwise $`H/M\le\eta^{2/3}+1/M`$ and the last term is at most $`\eta^{2/3}`$, also when $`\eta=0`$. Thus $`16\eta^{2/3}+10/M`$ suffices in this case. Taking $`g=D_V(t)`$ when positive proves the asserted bound.

### 2.3. Cyclic and integer differences

For a cyclic Sidon set let $`E`$ be the nonzero residues omitted by the directed differences. At each nontrivial character,

```math
k^2|\widetilde{1}_V(a)|^2=k-1-\sum_{d\in E}e(ad/M)\le k-1+M-1-k(k-1).
```

Indeed the diagonal gives $`k`$ and the full nonzero residue sum is $`-1`$. The parameters $`(M,k)`$ for Singer, Bose–Chowla and Ruzsa are respectively $`(q^2+q+1,q+1)`$, $`(q^2-1,q)`$ and $`(p(p-1),p-1)`$ for prime powers $`q`$ and odd primes $`p`$. Their missing counts are $`0,q-2,2p-3`$. Thus $`\eta=O(k^{-1/2})`$ and Section 2.2 gives the rate claimed. Translation preserves differences and multiplication by a unit permutes them.

For an ordinary Sidon set assume $`k\sim\sqrt M`$. Opposite signs of integer differences can coincide modulo $`M`$, so the preceding identity need not apply. Put $`H=\lfloor M^{3/4}\rfloor`$, $`B=M+H`$ and count $`r(x)=\#\{(v,j):v+j=x,\ 1\le j\le H\}`$ for $`1\le x\le B`$. For $`d\ne0`$ let $`n_d`$ count ordered speed differences equal to $`d`$. Then $`n_d\le1`$ and

```math
\sum_x r(x)^2=kH+\sum_{0<|d|<H}n_d(H-|d|)
  =kH+H(H-1)-D,
```

where $`D\ge0`$ is the missing weight. This follows by choosing two representations of $`x`$ and counting the pairs of shifts with the prescribed difference. Since $`\sum r=kH`$, Cauchy–Schwarz gives

```math
0\le D/H^2\le k/H+1-1/H-k^2/B=o(1).
```

Write $`p=r/(kH)`$ and $`u=1/B`$ on this interval. A second application gives

```math
\|p-u\|_1^2\le B\sum_x(p(x)-u)^2
  =B\sum_xp(x)^2-1\le B/(kH)+B/k^2-1=o(1).
```

Fix $`a\not\equiv0\pmod M`$, put $`S=H^{-1}\sum_{j=1}^He(aj/M)`$ and $`F=\widetilde{1}_V(a)`$. The transform of $`p`$ at this frequency equals $`FS`$. The first $`M`$ terms of the uniform sum cancel, giving $`|FS|\le\|p-u\|_1+H/M`$. To handle small $`S`$, replace each summand of $`r(x)`$ by $`e(av/M)`$, obtaining $`s(x)`$. Its sum is $`kHF`$. In the square norm the off-diagonal terms acquire the phase $`e(ad/M)`$. Inserting all missing differences gives the full shift square minus its diagonal, with error at most $`D`$. Hence

```math
\sum_x|s(x)|^2\le kH+H^2|S|^2-H+D,\qquad
|F|^2\le B/(kH)+(B/k^2)(|S|^2+D/H^2).
```

For a common error parameter take

```math
\varepsilon=\max\{B/(kH)+2D/H^2,\ \|p-u\|_1,\ H/M\}=o(1).
```

Eventually $`B/k^2\le2`$. When $`|S|\le\varepsilon^{1/4}`$ the square estimate gives at most $`\varepsilon+2\sqrt\varepsilon`$. Otherwise divide the product estimate by $`|S|`$. Uniformly in the nontrivial character,

```math
|F|^2\le\max\{2\varepsilon^{1/2}+2\varepsilon,4\varepsilon^{3/2}\}.
```

Thus Section 2.2 applies even without modular uniqueness. The parameter absorbs both additive errors in the square estimate.

## 3. Coverings and the limits of grid tests

### 3.1. A finite construction for fixed order

Fix $`h\ge2`$, let $`n=\lceil\log_2 k\rceil`$, $`M=k^{2h+1}`$ and $`g=32hn/k`$. Assume $`k`$ is large enough for $`g\le1/2`$. Choose $`k`$ indexed integers independently and uniformly from $`[1,M]`$. For two distinct length-$`h`$ index multisets, cancel common indices. Conditional on all variables except one with nonzero coefficient, equality determines at most one integer value for the last variable. The union bound over at most $`k^{2h}`$ pairs gives failure probability at most $`1/k`$. This includes repeated speeds since one may repeat a single index $`h`$ times.

At each point $`j/M^2`$ of the time grid, Section 2.1 gives a single-draw hit probability at least $`((M+1)g-1)/(2M)\ge g/4`$, since $`Mg\ge2`$. Independence gives miss probability at most $`\exp(-kg/4)\le2^{-kg/4}`$. The probability of any failure is bounded by

```math
k^{2h}/M+M^2 2^{-kg/4}\le k^{-1}+k^{4h+2-8h}<1.
```

Choose the lexicographically first increasing successful tuple if a deterministic rule is desired. Every time lies within $`1/(2M^2)`$ of a grid time. The speed witnessing a hit there changes its distance by at most $`1/(2M)`$. This proves $`L\le g+1/(2M)`$ and completes Theorem 1.1. For comparison, the union of $`k`$ hit events at radius $`x<1/(2k)`$ has measure at most $`2kx<1`$, so always $`L\ge1/(2k)`$ by passage to the limit. Tao [T] improved this elementary bound by an additive term of order $`\log k/(k^2(\log\log k)^2)`$ for large $`k`$. Hu and Jing [HJ] obtain $`L>(1+c)/(2k)`$ for an absolute $`c>0`$.

For uniform sampling without replacement from $`[1,M]`$ with $`k\le M=k^{O(1)}`$, use $`g=16\log M/k`$. At any grid time the conditional hit probability after successive misses can only increase. The union bound for missing some grid time is therefore at most $`M^2\exp(-kg/4)=M^{-2}`$. The same interpolation gives the random estimate in Section 1.

### 3.2. The cyclic examples

We recall the constructions [S, BC, R] to specify exactly which representatives enter the calculations. Use a generator $`\theta`$ of the multiplicative group of $`\mathbb F_{q^d}`$ and logarithms to this base. For the field and its cyclic multiplicative group see [LN].

For $`d=2`$ take logs of $`\theta+x`$, $`x\in\mathbb F_q`$, modulo $`q^2-1`$. Equality of log pair sums implies equality of the products. After cancellation of $`\theta^2`$ the independence of $`1,\theta`$ gives equality of the two sums and of the two products of the parameters. The root multisets of the corresponding monic quadratics agree.

For $`d=3`$ use the projective classes of $`1`$ and $`\theta+x`$ modulo scalar multiplication by $`\mathbb F_q^\times`$. These are exactly the lines in the span of $`1,\theta`$, and logs are taken modulo $`(q^3-1)/(q-1)`$. Pair equality now gives proportional products of monic polynomials chosen from $`1,X+x`$ evaluated at $`\theta`$. Their degrees are at most two, so proportionality holds as polynomials. Monicity removes the scalar, and unique factorization recovers the two factors, padding with ones. This proves the difference property in both cases.

For an odd prime $`p`$ and primitive root $`g`$, take residues $`x`$ modulo $`p(p-1)`$ satisfying $`x\equiv g^x\pmod p`$. Each exponent modulo $`p-1`$ gives one residue by the Chinese remainder theorem. From a difference $`d=x-y`$ of distinct residues we know $`g^d\ne1`$ modulo $`p`$ and

```math
d\equiv g^y(g^d-1)\pmod p.
```

This determines $`g^y`$, hence the exponent of $`y`$ and then both residues. The logged constructions below add one to every log before lifting.

### 3.3. A grid obstruction with perfect differences

Let $`f`$ indicate $`\|j/M\|<g`$ on residues, $`0<g\le1/2`$, and let $`c_a=M^{-1}\sum_j f(j)e(-aj/M)`$. Write $`S(a)=\sum_v e(av/M)`$ and $`Z(r)=\sum_v f(rv)`$. Counting integer points strictly inside the symmetric interval gives $`c_0=(2\lceil Mg\rceil-1)/M`$. Fourier inversion and orthogonality give

```math
Z(r)=\sum_a c_a S(ar),
```

```math
\frac1M\sum_r|Z(r)-kc_0|^2
  =\sum_{a,b\ne0}c_a\overline{c_b}\,
\#\{(v,w)\in V^2:av\equiv bw\pmod M\}.
```

Indeed the average of $`e(r(av-bw)/M)`$ is the indicated congruence test. The sums over $`a,b`$ here run over nonzero residue classes. The centering need not be the actual mean. Even nonzero factors may multiply to zero modulo a composite integer. The off-diagonal terms depend on multiplicative coincidences.

For units $`r`$ and $`g\le1/4`$, the bound $`f(j)\le2T_{2g}(j/M)`$ gives $`Z(r)\le2k(2g+1/M+\eta)`$. To see this, group the nonnegative tent coefficients by residues. They sum to one and the zero class has mass equal to the grid average of the tent. On each mesh interval the error of trapezoidal integration is bounded by half the mesh times the variation there, by comparison with both endpoint values. The total variation is two. Every other class meets a nontrivial character after multiplication by $`r`$. This upper bound alone need not give an empty window. Even $`\eta=0`$ need not give strict LRC. Take the full interval $`V=[1,k]`$ with $`M=k`$. Two of $`0,t,\ldots,kt`$ on the circle have circular separation at most $`1/(k+1)`$ by the sum of successive gaps, so their index difference witnesses $`D_V(t)\le1/(k+1)`$. Equality holds at $`t=1/(k+1)`$.

Consider $`V=\{6,8,9,14,26,30\}`$ modulo $`31`$. The fifteen smaller circular distances between pairs are precisely $`1,\ldots,15`$, proving perfection. At radius $`1/7`$ the accepted hit residues are $`0,\pm1,\ldots,\pm4`$. For $`r=1,\ldots,15`$ the counts, obtained by reducing the six products, are

```math
1,2,2,2,1,1,2,1,1,2,2,2,2,1,2.
```

Reflection doubles this list, giving twelve units with one hit and eighteen with two. The zero time also fails. Subtracting seven from the speeds modulo $`31`$ gives the Singer sample at $`q=5`$ and six empty unit windows. Translation changes each character sum by a factor of modulus one, so even the full magnitude data cannot distinguish the two histograms. The original set has $`L=3/10`$ at $`1/20`$ and $`p_7=425/3822`$ by the finite procedure below.

### 3.4. Exact finite diagnostics

For positive integer speeds the minimum of the distance functions is piecewise linear and has a positive maximum. At a maximum the active pieces must supply a rising slope on the left and a falling slope on the right. Their residues are $`L`$ and $`1-L`$. Thus $`(v+w)t`$ is integral for two speeds, allowing $`v=w`$ at a cusp. Symmetry reduces enumeration to $`t=j/(v+w)\le1/2`$ with $`j>0`$. For the measure, merge the intervals

```math
[(i-1/N)/v,(i+1/N)/v]\cap[0,1],\qquad 0\le i\le v,
```

and subtract their union length from one. All comparisons use rational numbers.

The following array gives $`q`$ and the exact clearances for Singer, Bose–Chowla and, for odd primes, Ruzsa. A dash denotes an omitted construction. To fix the generator in characteristic $`p`$ for $`q=p^f`$, enumerate monic polynomials of degree $`fd`$ in lexicographic order of coefficients starting with the constant term in $`0,\ldots,p-1`$. Use the first quotient in which $`X`$ runs through all nonzero vectors by powers. Such a quotient is a field because every nonzero element is invertible. The optional filter on the signed constant term follows from the norm of a generator, the product of its Frobenius conjugates, which has order $`p-1`$. Use the least positive primitive root for Ruzsa.

```math
\begin{array}{rccc|rccc}
  q&S&B&R&q&S&B&R\\ \hline
  2 & 2/7 & 2/5 & - & 16 & 17/93 & 2/11 & -\\
  3 & 2/7 & 2/5 & 4/9 & 17 & 84/473 & 5/33 & 15/97\\
  4 & 5/16 & 1/3 & - & 19 & 53/344 & 6/37 & 10/59\\
  5 & 1/4 & 3/11 & 3/10 & 23 & 149/1032 & 89/629 & 82/585\\
  7 & 1/4 & 13/59 & 9/32 & 25 & 149/1145 & 3/23 & -\\
  8 & 4/19 & 1/4 & - & 27 & 51/386 & 89/779 & -\\
  9 & 23/107 & 18/77 & - & 29 & 7/61 & 87/767 & 171/1177\\
  11 & 31/123 & 1/5 & 33/167 & 31 & 42/379 & 8/53 & 11/86\\
  13 & 51/283 & 3/16 & 8/41 & 32 & 82/599 & 73/606 & -
\end{array}
```

These are finite clearance calculations. For Singer sets $`M=k^2-k+1`$ and $`\eta=\sqrt{k-1}/k`$, so the bound in Theorem 1.1 improves on $`1/2`$ for $`k>32^3=32768`$ (use $`16k^{-1/3}+10/M`$). None of the displayed sizes reaches this sufficient range.

The greedy Mian–Chowla construction [MC] starts at one and appends the least larger integer whose new positive differences avoid all previous differences. These new differences are mutually distinct, so the test is sufficient and necessary. The six-term prefix $`\{1,2,4,8,13,21\}`$ gives $`7/29`$ at $`10/29`$. At size $`25`$ it gives $`26/193`$. These are individual examples and give no limiting law.

### 3.5. A common interval and large moments

Let $`X`$ count closed hits at radius $`1/(k+1)`$, and write $`(x)_j=x(x-1)\cdots(x-j+1)`$. If all speeds are at most $`M`$, then throughout $`\|t\|\le1/((k+1)M)`$ every label hits. Thus

```math
\mathbb E(X)_j\ge\frac{2(k)_j}{(k+1)M}.
```

For $`M\sim k^2`$ the right side tends to two at order three and grows like $`2k`$ at order four. The fourth diverges even for $`M=O(k^2)`$. At radius $`1/k`$ and height at most $`2M`$, the same reasoning gives $`\mathbb E\binom Xj\ge\binom kj/(kM)`$ for $`k\ge2`$, since $`kM\ge1`$. Thus bounded moments at fixed order $`j`$ require $`M=\Omega(k^{j-1})`$. This obstruction applies to raw counts and leaves open what can be gained by removing short intervals.

## 4. Translates and a product bound

### 4.1. Counting cuts

Put the residues in circular order and let $`g_1,\ldots,g_k`$ be their positive successive gaps, including the wraparound gap. Translating to $`[1,M]`$ is equivalent to choosing a cut residue, with a point on the cut represented by $`M`$. In the gap from a point up to but excluding the next point, the possible distances to that next point are exactly $`g_i,g_i-1,\ldots,1`$. Hence the number of translations of minimum greater than an integer $`D\ge0`$ equals

```math
C(D)=\sum_i(g_i-D)_+.
```

At time $`1/(M+D+1)`$ the represented phases then lie between $`(D+1)/(M+D+1)`$ and its complement. For $`D=\lfloor M/k\rfloor`$ the former exceeds $`1/(k+1)`$ because $`k(D+1)>M`$.

The gaps are distinct directed differences. Also $`2C(D)=\sum_i|g_i-D|+M-kD`$. Among distinct integers there is room for one at distance zero and at most two at each positive distance from $`D`$. Filling the nearest places gives distance sum at least $`l^2`$ for $`k=2l`$ and $`l(l+1)`$ for $`k=2l+1`$. This proves Theorem 1.3 together with Section 3. Increasing the cutoff by $`u`$ nonnegative integer steps loses at most $`ku`$ cuts by the positive-part formula.

### 4.2. Unbalanced relations in the Riesz product

Suppose $`h\ge k`$. For every subset $`S\subset V`$ define

```math
I(S)=\int_{\mathbb T}\prod_{v\in S}(1-\cos(2\pi vt))\,dt.
```

Writing each cosine as half the sum of two exponentials shows that the integral is the sum of $`(-1/2)^s`$ over zero relations $`c\in\{-1,0,1\}^S`$ of support size $`s`$, including the empty relation. Unbalanced relations really occur. In the $`B_3`$ set $`\{1,4,5\}`$ we have $`1+4=5`$, and in the $`B_4`$ set $`\{1,5,12,18\}`$ we have $`1+5+12=18`$. Direct multiset enumeration gives the sum properties and the respective integrals $`3/4,9/8`$.

Two distinct relations of equal coefficient total would have a nonzero balanced difference. Its absolute coefficient sum is at most $`2|S|`$, so its positive mass is at most $`k`$. Padding both sides contradicts the $`B_h`$ property. Thus each total occurs at most once, and total zero belongs to the empty relation alone.

Pair the remaining relations by sign reversal. For total $`d>0`$ at least one negative coefficient must occur by positivity of speeds. Thus $`s=d+2l`$ with $`l\ge1`$. Odd totals contribute losses bounded in sum by $`2\sum_{i\ge0}2^{-3-2i}=1/3`$. Even positive totals give gains at most $`2\sum_{i\ge0}2^{-4-2i}=1/6`$. We have proved $`2/3\le I(S)\le7/6`$ uniformly, including every one-element deletion.

At each time choose a speed attaining the minimum. Its factor is at most $`2\pi^2L^2`$ by $`|\sin x|\le|x|`$. All other factors are nonnegative, so after removal we may enlarge the remaining product to the sum over all single removals. Integration gives

```math
2/3\le I(V)\le2\pi^2 L^2\sum_{v\in V} I(V\setminus\{v\})
  \le2\pi^2 L^2 k\cdot7/6.
```

Rearranging gives the first bound of Theorem 1.2. Since $`\pi^2<10`$ and $`(k+1)^2/k=k+2+1/k>35`$ for $`k\ge33`$, the comparison is strict.

## 5. A power saving in the order of unique sums

Set $`\delta=10^{-90}`$ and assume $`h\ge k^{1-\delta}`$. In this section all limiting statements are as $`k\to\infty`$ with $`\delta`$ fixed, uniformly in the speeds. Logarithms without a base are natural. We need joint hit estimates only through order five. Indeed the fifth odd truncation of inclusion-exclusion at mean two is $`1/15`$, already above $`1/25`$. The challenge is to control frequencies of size a large constant times $`k`$, which eventually exceed the available sum order.

### 5.1. Deleting disjoint small relations

Set $`T_0=k^{1-2\delta}`$ and $`H=10^{10}k`$. While a nonzero integer relation on at most five remaining labels with coefficient magnitudes at most $`T_0`$ exists, record it and delete its support. Negate the relation if necessary to make its coefficient total nonnegative. These totals are integers between zero and $`5T_0`$.

Suppose the process reaches $`m=\lceil10\log k\rceil`$ relations. Their $`2^m`$ subset totals lie among at most $`5mT_0+1`$ integers. Since $`5m/k^\delta\to0`$, we eventually have $`5mT_0\le h`$. Moreover $`2^m\ge k^{10\log 2}>5mT_0+1`$ eventually. Take two distinct subsets with equal total and subtract their vector sums. The difference is nonzero because the supports are disjoint and at least one relation occurs in just one subset. It is balanced, and its entire absolute mass is at most $`5mT_0`$. Padding contradicts uniqueness of sums. Consequently the remaining set $`A`$ has size $`K=k-O(\log k)`$ and has no such small relation.

### 5.2. A reciprocal determinant for each tuple

Fix $`1\le s\le5`$ and an ordered tuple $`v`$ of distinct members of $`A`$. Let $`W`$ be the real span of the integral vectors $`x`$ with $`x\cdot v=0`$ and $`\|x\|_\infty\le H`$. Rank zero costs nothing. Otherwise

```math
1\le r=\dim W\le s-1\le4,
```

since $`W`$ lies in a proper hyperplane. In particular $`s=1`$ never contributes. Let the rows of $`B`$ be an integer basis of $`W\cap\mathbb Z^s`$. Such a basis exists by induction on the coordinates. The first coordinate image is a subgroup of $`\mathbb Z`$. If nonzero choose a row realizing its least positive generator and subtract multiples of that row to reduce to the kernel. If zero start directly with the kernel. Repetition gives independent rows spanning the subgroup, and their real span is $`W`$ because the original box vectors are included.

Choose a set $`P`$ of $`r`$ columns maximizing $`n=|\det B_P|`$, breaking ties lexicographically, and put $`Q=P^c`$. The projection to $`P`$ is injective on $`W`$. Its image on the integer lattice is the row lattice $`\Lambda`$ of $`B_P`$, of index $`n`$ in $`\mathbb Z^r`$. We use the elementary index formula here and below. The half-open parallelepiped of a basis tiles by its lattice by taking integer parts of basis coordinates. Its volume is the absolute determinant. For a full rank sublattice the union of translates of a fundamental region of the larger lattice by coset representatives is a fundamental region of the smaller. The index is finite since the bounded smaller-lattice parallelepiped contains representatives of the larger lattice. Fundamental regions have equal volume for a fixed lattice by partitioning one against translates of the other and translating pieces back. This proves the ratio formula.

For a row $`x\in W`$ one has $`x_Q=x_P B_P^{-1}B_Q`$. By Cramer's rule every entry of $`B_P^{-1}B_Q`$ is a ratio of a replaced-column minor to the chosen determinant, hence has modulus at most one and denominator dividing $`n`$. On the other hand $`Bv=0`$ for the column of speeds. Solving for its pivot entries gives

```math
n v_i=\sum_{j\in Q}c_{ij}v_j,\qquad c_{ij}\in\mathbb Z,\quad |c_{ij}|\le n\quad(i\in P).
```

The same minor controls both the size of a lifted relation and the denominators of the speed equations.

Choose $`r`$ independent original box vectors. Their projected determinant is a nonzero multiple of $`n`$, since the projected rows are integral combinations of the basis of $`\Lambda`$. Expanding by permutations bounds it by $`X=r!H^r`$. Conversely, any two distinct integer points of $`[0,T_0/r]^r`$ in the same coset modulo $`\Lambda`$ would give a nonzero difference lifting to an integral relation. The lift has pivot coordinates bounded by $`T_0/r`$ and other coordinates bounded by $`r(T_0/r)=T_0`$. This contradicts deletion. Counting cosets gives, eventually,

```math
X\ge n\ge(\lfloor T_0/r\rfloor+1)^r\ge(T_0/r)^r\ge Y=k^{r(1-3\delta)},
```

where the last step uses $`k^\delta\ge r`$.

Let $`\Lambda'`$ be the lattice generated by the independent projected box rows and let its covolume be $`\mathcal V`$. Its half-open parallelepiped lies in $`[-rH,rH]^r`$. Within any one coset of $`\Lambda'`$ in $`\Lambda`$, translate that parallelepiped to each projected box point in the coset. The translates are disjoint and lie inside $`[-(r+1)H,(r+1)H]^r`$. There are at most $`(2(r+1)H)^r/\mathcal V`$ points per coset and $`\mathcal V/n`$ cosets. Injectivity and $`2(r+1)\le10<11`$ therefore bound the tuple's relation count by

```math
(11H)^r/n.
```

This estimate counts the whole span once, even when many different choices of generating relations are possible.

### 5.3. Multiplicity after removing small factors

Fix $`s,r,P`$ and the ordered speeds in $`Q`$. Consider all completions whose chosen determinant has the form $`n=bd`$ for a fixed positive integer $`b`$ and some integer $`1\le d\le k^{1/50}`$. We claim that fewer than $`100`$ distinct speeds can appear anywhere in the pivot positions of these completions.

Otherwise take $`100`$ distinct such speeds $`w_t`$ and one equation for each, using its own $`d_t`$ and coefficients $`c_{tj}`$. Let $`\Delta=\prod_{t=1}^{100}d_t\le k^2`$. Division by $`d_t`$ and multiplication by $`\Delta`$ give

```math
b\Delta w_t=\sum_{j\in Q}(\Delta/d_t)c_{tj}v_j.
```

The coefficients are integral and bounded by $`\Delta b`$. Since $`b\le X=r!(10^{10}k)^r\le k^5`$ eventually for all $`r\le4`$, we have $`k^2b\le k^7\le k^8`$. The common multiplier on the left is independent of $`t`$.

Take all multisets with each $`w_t`$ occurring from zero through $`\lfloor\sqrt k\rfloor`$ times. There are $`(1+\lfloor\sqrt k\rfloor)^{100}>k^{50}`$ choices. Each resulting coefficient on the right has modulus at most $`100\sqrt k\,k^8\le k^9`$ eventually, giving at most $`(3k^9)^5`$ possible vectors. Record also the length, with at most $`1+100\sqrt k\le k^2`$ choices. Since $`3^5k^{47}<k^{50}`$ eventually, two different multisets agree on both records. Their sums agree after canceling $`b\Delta`$, and their common length is at most $`100\sqrt k\le h`$. This is impossible. It follows that for fixed $`b`$ there are at most $`100^r`$ ordered lists of pivot speeds, even allowing $`d`$ to vary.

### 5.4. Summing over determinants

For each completion select a single factorization as follows. Starting with $`d=1`$, repeatedly strip the smallest prime factor at most $`z=k^{1/100}`$ from the remaining part of $`n`$ into $`d`$ until $`d\ge z`$ or no such prime remains. Then $`d\le z^2=k^{1/50}`$, as required above. Set $`b=n/d`$. We bound the sum of $`1/n`$ over completions with the fixed data of Section 5.3.

If $`d\ge z`$, then $`b\le X/z`$, and this part costs at most

```math
100^r X/(zY)=100^r r!10^{10r} k^{3r\delta-1/100}=o(1).
```

Otherwise $`b`$ has no prime divisor at most $`z`$. Call such integers rough, including unity. Those with $`b<Y/k^\delta`$ cost at most $`100^r k^{-\delta}`$ since $`n\ge Y`$. For the others use $`1/n\le1/b`$. The advantage is that the surviving integers occupy a sparse subset of a short logarithmic interval.

Here are the needed elementary estimates. For a large real $`u`$ the prime count is at most $`10u/\log u`$. Indeed every prime in $`(a,2a]`$ for integral $`a\ge2`$ divides $`\binom{2a}a\le4^a`$, so their number is at most $`a\log4/\log a`$. Split $`(\sqrt u,u]`$ into dyadic intervals with lower endpoints $`x=u/2^{i+1}`$ down to the first $`x\le\sqrt u`$. Each has $`x>\sqrt u/2`$ and replacing $`x`$ by $`a=\lceil x\rceil`$ misses at most one prime. For large $`u`$, $`\log a\ge(\log u)/3`$, the sum of the $`a`$ is at most $`u+O(\log u)`$ and there are $`O(\log u)`$ rounding errors. Adding at most $`\sqrt u`$ smaller primes proves the estimate.

For $`x\le X`$ the products $`ml`$ with $`m\le x`$ rough and $`1\le l\le z`$ integral are all distinct, since the prime factors at most $`z`$ recover $`l`$ including multiplicities. Comparing harmonic sums by integration gives

```math
\sum_{\substack{m\le x\\m\ \mathrm{rough}}}\frac1m
  \le\frac{1+\log(xz)}{\log z}<800
```

for $`1\le x\le X`$ eventually, using $`X\le k^5`$. For $`Y/k^\delta\le x\le X`$, remove a largest prime from each rough integer exceeding one. The remaining rough number $`m`$ is at most $`x/z`$. There are at most $`10x/(m\log z)`$ choices of the prime since $`x/m\ge z`$. Thus the rough counting function satisfies

```math
\Psi(x)\le1+\frac{10x}{\log z}\,800\le10^6 x/\log k.
```

The last inequality absorbs unity since the lower endpoint grows at least as $`k^{1-4\delta}`$.

Put $`U=Y/k^\delta`$. Summing $`1/b=1/X+\int_b^X t^{-2}\,dt`$ over rough $`b\in[U,X]`$ gives

```math
\sum_{\substack{U\le b\le X\\ b\ \mathrm{rough}}}\frac1b
  \le \Psi(X)/X+\int_U^X \Psi(t)t^{-2}\,dt
  \le10^6\frac{1+\log(X/U)}{\log k}<2\cdot10^7\delta.
```

Indeed $`\log(X/U)=(3r+1)\delta\log k+\log(r!10^{10r})`$ and $`3r+1\le13`$. Since $`\delta`$ is fixed, the two vanishing contributions above can eventually be absorbed into the margin. The total reciprocal sum is bounded by $`100^r\cdot3\cdot10^7\delta`$.

### 5.5. Averaging and returning to the circle

For given $`P`$ there are at most $`k^{s-r}`$ nonpivot lists. There are at most $`2^s\le32`$ pivot sets in total, including all possible ranks. The number $`(K)_s`$ of tuples is at least $`k^s/2`$ eventually because $`K=k-O(\log k)`$. Multiplying the reciprocal estimate by the packing bound and dividing by the tuple count cancels the power $`k^r`$ in $`H^r`$. The average nonzero relation count is less than

```math
2\cdot32\cdot100^5(11\cdot10^{10})^5\cdot3\cdot10^7\delta<10^{-10}.
```

The use of fifth powers here only enlarges the constants.

For ordered tuples let $`F_s(c,R)`$ denote the tuple average of the probability at uniform time that $`\|v_it-c_i\|\le R`$ for all $`i`$. We need a bound uniform in the vector of centers $`c`$. Independently shift its coordinates by random variables with circle density

```math
\Phi_H(x)=\frac1H\left|\sum_{j=0}^{H-1}e(jx)\right|^2.
```

Expansion gives integral one and degree $`H-1`$. Since $`|\sin\pi x|\ge2\|x\|`$, integration of $`1/(4H\|x\|^2)`$ outside $`\|x\|\le a`$ gives tail at most $`1/(2Ha)`$. Take $`a=10^{-5}/k`$, so the probability of any bad shift is at most $`\beta=25\cdot10^{-6}`$.

Denote shift averaging by a bar. Each shifted indicator averages to a polynomial of mean $`2R`$, with coefficients bounded by $`2R`$ by nonnegativity. Independence gives a product. The time integral of a frequency vector vanishes unless it is a relation, and the zero vector contributes $`(2R)^s`$. Therefore

```math
|\overline F_s(c,R)-(2R)^s|\le10^{-10}(2R)^s
```

for both $`R=1/k\pm a`$. Only finitely many frequencies are present.

Write $`q=2/k`$. On good shifts every original hit remains a hit in the enlarged arcs, whence

```math
F_s(c,1/k)\le q^s\frac{(1+10^{-5})^5(1+10^{-10})}{1-\beta}<1.0001q^s.
```

Conversely a hit in each shrunken shifted arc implies an original hit on good shifts. For every fixed bad shift the shrunken joint probability averaged over tuples is bounded by the estimate just proved at the shifted centers. This uniformity avoids an absolute error of order $`\beta`$ when the main term is only of order $`k^{-s}`$. Thus

```math
F_s(c,1/k)\ge q^s\big((1-10^{-5})^5(1-10^{-10})-\beta\cdot1.0001\big)>0.9999q^s.
```

For a nonnegative integral count $`J`$, the sum $`\sum_{j=0}^m(-1)^j\binom Jj`$ equals one at zero and $`(-1)^m\binom{J-1}m`$ otherwise by Pascal cancellation. Odd truncations minorize avoidance and even ones majorize it. For the hits on $`A`$ at zero centers the expected $`j`$th binomial coefficient is $`\binom Kj F_j(0,1/k)`$ by symmetry. Truncating at five, then restoring the deleted speeds at cost at most $`2(k-K)/k`$, gives

```math
\liminf p_k(V)\ge\sum_{j=0}^5\frac{(-2)^j}{j!}-10^{-4}\exp(2)
  >1/25.
```

Here $`\binom Kj q^j\to2^j/j!`$ and the error sum is bounded by the exponential series. This proves Theorem 1.2.

To make the threshold explicit, fix $`\delta`$ first and put $`y=\log k\ge3\cdot10^{92}`$. The only requirements on $`h`$ are $`h\ge5mT_0`$ and $`h\ge100\sqrt k`$. Both follow since $`e^{\delta y}/(10y+1)`$ increases here and $`e^{300}>5(30\cdot10^{92}+1)`$. At $`y=10^{92}`$ the bound $`5m\le k^\delta`$ would fail. All polynomial comparisons in Sections 5.1–5.3 now follow from $`k^\delta\ge e^{300}`$ and $`r\le4`$. In the prime estimate $`u\ge z`$ gives $`\log u\ge100`$, so at most $`2\log u`$ rounding errors and the same excess in the sum of ceilings suffice. In Section 5.4, $`\log(r!10^{10r})<96`$, so the rough sum costs at most $`10^6(13\delta+97/y)`$. The other two terms after division by $`100^r`$ are bounded by $`24\cdot10^{40}e^{-y/200}`$ and $`e^{-\delta y}`$, each below $`5\cdot10^6\delta`$. The resulting average relation bound is below $`3.1\cdot10^{-16}`$, leaving over five orders of magnitude of slack against $`10^{-10}`$.

Finally $`1-(K)_j/k^j\le5(5m+4)/k`$ for $`1\le j\le5`$ by the product inequality, giving also the required tuple count. Replacing the limiting binomial factors by their finite values and restoring deleted labels costs at most $`5(5m+4)e^2/k+10m/k<10^{-3}`$. This is smaller than the margin above $`1/25`$, uniformly in the speeds.

## 6. Deterministic tests on short relations

### 6.1. Interval polynomials and support weights

We give an interpolation proof of the Vaaler–Selberg interval bounds [V]. For an arc $`I`$ of length $`0<q<1`$ and integer $`H\ge1`$ there are real trigonometric polynomials of degree at most $`H`$ satisfying

```math
W\le1_I\le U\quad\text{almost everywhere},\qquad
\int U=q+\frac1{H+1},\qquad\int W=q-\frac1{H+1}.
```

To prove this, put $`n=H+1`$ and consider $`f(x)=x-1/2`$ on $`(0,1)`$ extended periodically off the integers. Interpolate a polynomial $`P`$ with $`P(0)=1/2`$ and

```math
P(j/n)=j/n-1/2,\qquad P'(j/n)=1\quad(1\le j<n).
```

There are $`2H+1`$ real conditions on a space of that dimension. The homogeneous system forces at least $`2H+1`$ zeros with multiplicity in one period, impossible for a nonzero polynomial of degree $`H`$ since multiplication by $`e(Hx)`$ converts it into an ordinary polynomial in $`e(x)`$ of degree at most $`2H`$. Thus interpolation is possible and unique.

On $`[0,1]`$ take $`G(x)=P(x)-x+1/2`$. It starts at one, vanishes at the $`H`$ interior nodes and at one, and has derivative zero at each interior node. Rolle's theorem adds a zero of $`G'`$ between every consecutive pair of these $`H+1`$ zeros. This exhausts the $`2H`$ zeros of the trigonometric polynomial $`P'-1`$, which has mean $`-1`$. They are simple. Thus $`G`$ decreases to its first node, then alternately increases and decreases between successive nodes, returning to zero at each. In particular $`P\ge f`$ and $`-P(-x)\le f`$. The integral of $`P`$ equals its mean on the $`n`$ grid points by orthogonality and is $`1/(2n)`$.

For an oriented interval from $`a`$ to $`b=a+q`$, off its endpoints the indicator equals $`q+f(a-x)+f(x-b)`$, as follows by taking fractional parts. Substituting the two upper or two lower approximants gives the asserted polynomials. All applications integrate against continuous phase distributions so endpoints do not matter. Both $`U`$ and $`U-W`$ are nonnegative everywhere by continuity. Their Fourier coefficients are bounded in modulus by their respective means. We do not assume $`W`$ nonnegative.

For later averaging, view relations as vectors indexed by all $`k`$ labels, extended by zeros. A vector supported on $`l`$ labels contributes to the average over $`j`$-subsets with weight zero for $`j<l`$ and otherwise with weight

```math
\frac{\binom{k-l}{j-l}}{\binom kj}=\frac{(j)_l}{(k)_l}.
```

This increases with $`j`$, proving $`R_j(H)\le R_m(H)`$ for $`j\le m`$ by summation. The same proof applies to approximate relations. Both signs are counted as distinct vectors.

### 6.2. A cubic at two times

Let $`q=2/N`$ with $`N`$ as in Theorem 1.4. Write $`X`$ for the number of labels hitting the closed arc of length $`q`$ centered at zero at time $`t`$, and $`Y`$ for the count at $`t+\tau`$. Let $`A,B`$ count labels leaving and entering respectively. Their expectations agree because $`X,Y`$ have the same law. This common mean $`u`$ depends continuously on $`\tau`$ by continuity of arc overlap. It starts at zero, and averaging also over $`\tau`$ gives $`kq(1-q)`$ since for each label the two phases are then independent uniforms. This exceeds $`1/3`$ in both ranges, so fix a shift giving $`u=1/3`$. For each label the departing and arriving phase sets are arcs up to endpoints, possibly empty. Indeed two arcs of equal length below half either are disjoint or overlap in one terminal segment of each, except for coincidence.

Put $`J(j)=1_{\{j\notin\{1,4\}\}}`$ and $`d=|X-Y|=|A-B|`$. Pointwise,

```math
2(J(X)+J(Y))\ge d(3-d)\ge2(A+B)-(A)_2-(B)_2-4AB.
```

The middle expression is positive only for gaps one and two, when it equals two and the counts cannot both lie in $`\{1,4\}`$. For the second inequality use $`\min(A,B)\le AB`$, hence $`d\ge A+B-2AB`$, in the linear term and expand $`d^2=(A-B)^2`$ exactly. Now

```math
P(j)=(j-1)(j-4)(3j-13)=3(j)_3-19(j)_2+52j-52
```

satisfies $`P(j)\ge8J(j)-60\,1_{\{j=0\}}`$. Its values through five are $`-52,0,14,8,0,8`$, after which all factors increase. Taking expectations of the two inequalities and using stationarity gives

```math
60p_N\ge8u-2\mathbb E[(A)_2+(B)_2+4AB]-\mathbb E P(X).
```

In particular one needs a lower bound on the pair moment of $`X`$ and an upper bound on the triple moment.

### 6.3. Paying for pairs and triples

For $`v<w`$ write $`b=w/\gcd(v,w)`$. Conditional on the phase of $`w`$ the time lies uniformly on its $`w`$ inverse branches, so the phase of $`v`$ runs over a rotated grid of size $`b`$ with equal multiplicities. An arc of length $`l`$ contains either $`\lfloor bl\rfloor`$ or $`\lceil bl\rceil`$ points apart from endpoint coincidences on a null set. Integrating over the faster runner's arc of length $`l'`$ gives absolute joint error at most $`l'/b\le q/b`$ for any two arcs of lengths at most $`q`$.

Take $`H=400N`$. The pair has exactly $`2\lfloor H/b\rfloor`$ nonzero relations at this cutoff by taking multiples of the primitive vector $`(w,-v)/\gcd(v,w)`$. Inside any triple the three pair supports are disjoint as classes of vectors. Averaging their counts gives six times the pair average of the floor because each pair belongs to $`k-2`$ triples. Thus the pair average of the floor is at most $`1/180`$. Using $`1/b\le(1+\lfloor H/b\rfloor)/H`$, the sum of absolute joint errors over ordered distinct pairs is at most

```math
(k)_2 q(181/180)/H\le E=\frac{2}{400}\frac{181}{180}.
```

In particular $`\mathbb E(X)_2\ge(k)_2q^2-E`$. For departures the sum of products of marginal lengths over distinct labels is at most the square of their sum $`u^2`$. The same holds for arrivals and for mixed products, since same-label departure and arrival are incompatible. Thus each of $`\mathbb E(A)_2,\mathbb E(B)_2,\mathbb E AB`$ is at most $`u^2+E`$.

For a triple majorize all indicators by $`U`$. The integral of the product equals the constant contribution plus the sum over nonzero relations, because each exponential integrates to zero at nonzero integer frequency. Each term has modulus at most $`(q+1/(H+1))^3`$. Averaging and counting ordered triples yields

```math
\mathbb E(X)_3\le(k)_3 q^3 C,\qquad C=(801/800)^3(31/30).
```

With $`T=3(k)_3q^3-19(k)_2q^2+52kq-52`$, we obtain

```math
60p_N\ge4/3-31E-24(C-1)-T.
```

Indeed $`8u-12u^2=4/3`$, the pair errors cost $`12E+19E`$, and $`3(k)_3q^3\le24`$. At $`N=k`$ expansion gives $`T=4/k+48/k^2\le4/64+48/64^2`$. At $`N=k+1`$ it gives $`T=s(-20+112s-144s^2)`$ for $`s=1/N\le1/5`$. The bracket is increasing there and negative at $`1/5`$. Substitution of the larger bound gives

```math
4/3-31E-24(C-1)-4/64-48/64^2>1/5.
```

This proves the triple assertion. The stronger test $`R_3(2000N)\le1/30`$ used in Section 6.4 implies the same conclusion by monotonicity.

### 6.4. Families at quadratic height

For a uniform $`k`$-subset of $`[M,2M)`$, $`k\ge4`$, $`N=k+1`$, $`M\ge10^{11}N^2`$, more than half the samples pass even the $`2000N`$ test. To prove this, randomly order a uniform triple of the sample. By symmetry this is an ordered draw without replacement from the population. The following counting argument works equally for $`[1,M]`$.

Fix a primitive signed coefficient vector of maximum magnitude $`d\le M`$, and solve for a label with coefficient of magnitude $`d`$. Modulo $`d`$ the other two coefficients give a surjective map from $`(\mathbb Z/d\mathbb Z)^2`$ to $`\mathbb Z/d\mathbb Z`$ by Bézout's identity. Its kernel has size $`d`$. Each residue has at most $`2M/d`$ representatives in the population and each allowed pair determines at most one third speed. Dividing by $`(M)_3\ge M^3/2`$ for $`M\ge6`$ bounds the probability by $`8/(Md)`$. The argument permits zero coefficients.

At height $`d`$ there are at most $`(2d+1)^3-(2d-1)^3=24d^2+2`$ primitive vectors. Each admits at most $`H/d`$ positive multiples up to $`H=2000N`$, negative signs already being counted. The expected count is at most

```math
\sum_{d=1}^H26d^2(H/d)\,8/(Md)=208H^2/M<1/60.
```

Markov's inequality proves the claim. At $`M=10^{11}N^2`$ the $`\binom{k+4}5`$ five-term multisets eventually exceed the number of possible sums, at most $`5M`$, so these examples cannot be $`B_5`$. Conversely powers of two are Sidon by uniqueness of binary expansion including the carry in a doubled summand, but every consecutive triple satisfies $`2v-3w+z=0`$. Their clearance is $`1/3`$ since the first two powers bound it above by $`1/3`$ and time $`1/3`$ attains it.

### 6.5. The bounded-order sieve

Use $`\lambda,m,\rho,H`$ of Theorem 1.4 and put $`q=\lambda/k\le1/12`$. Let $`P_j`$ denote the average joint hit probability on $`j`$ labels. For $`j\le m`$, write $`I_i`$ for their indicators and $`U_i,W_i`$ for the interval polynomials evaluated at their phases. Put $`a=q+1/(H+1)\le q(1+\rho)`$. The integral of the upper product differs from $`a^j`$ in either direction by at most $`a^j`$ times the relation count, by the same Fourier expansion as before. This gives average absolute error at most $`\rho a^j`$.

To compare with the true product, telescope by replacing one upper factor at a time with the indicator. Every term contains one difference $`U_i-I_i`$, previous indicators and remaining upper factors. They are all nonnegative almost everywhere. Enlarging each indicator to its upper bound and the difference to $`U_i-W_i`$ gives

```math
0\le\prod_i U_i-\prod_i I_i\le\sum_i(U_i-W_i)\prod_{l\ne i}U_l.
```

The lower polynomial enters only in the nonnegative difference, of mean $`2/(H+1)\le2q\rho`$. Bounding its coefficients by that mean and allowing the zero relation gives

```math
|P_j-q^j|\le a^j-q^j+\rho a^j+2jq\rho a^{j-1}(1+\rho)
  \le5(j+1)\rho q^j.
```

For the last step put $`n=\lceil\lambda\rceil\ge2`$. Then $`m+1\le12n+3`$ and $`(12n+3)/(100\cdot32^n)\le1/4`$ by decrease from $`n=2`$. Hence $`(1+\rho)^{m+1}\le1/(1-(m+1)\rho)\le4/3`$ by binomial expansion. The first difference is at most $`j\rho(1+\rho)^{j-1}q^j`$, proving the estimate.

Odd Bonferroni through $`m`$ now loses at most

```math
5\rho\sum_{j=0}^m(j+1)\lambda^j/j!\le5\rho(1+\lambda)e^\lambda\le e^{-2\lambda}/4
```

relative to independent hits. For the last inequality multiply by $`4e^{2\lambda}`$ and use $`e^3<21`$ to bound the result by $`(n+1)(21/32)^n/5`$. This is below one at two and decreases since the ratio of successive terms is at most $`(4/3)(21/32)<1`$. The ceiling here accommodates nonintegral $`\lambda`$.

The independent truncation is at least $`(1-q)^k-\lambda^{m+1}/(m+1)!`$ by the next even truncation, with no loss when $`m=k`$. Since $`\log(1-q)\ge-2q`$ by integrating $`1/(1-x)`$, the first term is at least $`e^{-2\lambda}`$. Integrating $`\log x`$ up to an integer $`l`$ gives $`l!\ge(l/e)^l`$, so the loss is at most $`(e/12)^{m+1}\le4^{-12\lambda}\le e^{-2\lambda}/4`$. Subtraction gives the asserted measure.

Powers of $`H+1`$ pass with zero relations by reducing modulo the base after dividing out the smallest participating power. Conversely $`R_m(H)<1`$ forces at least one relation-free subset of size $`m`$. All $`(H+1)^m`$ sums using digits zero through $`H`$ on it must be distinct, by subtraction. Thus $`mH\max V+1\ge(H+1)^m`$. In particular this test for growing $`\lambda`$ demands more than polynomial height. Tao [T] reduces the general LRC to bounded speeds for each fixed dimension. Here the height constraint comes from passing a particular sufficient test.

### 6.6. The optimal single-count cubic

At mean two the distribution with probabilities $`2/3,1/3`$ at one and four has factorial moments $`2,4,8`$, as does a Poisson variable of mean two. Any polynomial of degree at most three minorizing the zero indicator on nonnegative integers therefore has nonpositive Poisson expectation. This explains why the shifted count in Section 6.2 carries useful information.

For binomial moments with parameters $`k\ge4`$ and $`2/k`$, put $`s=1/k`$. Assign probabilities at $`0,1,3,4`$, in that order, by dividing the following vector by three.

```math
(s-4s^2,\ 2-4s+8s^2,\ 8s-8s^2,\ 1-5s+4s^2).
```

They sum to one and are nonnegative since $`s\le1/4`$ and the last entry factors as $`(1-s)(1-4s)`$. Writing the masses as $`b_i`$, direct substitution gives

```math
b_1+3b_3+4b_4=2,\quad6b_3+12b_4=4(1-s),\quad
6b_3+24b_4=8(1-s)(1-2s).
```

These are the first three binomial factorial moments. Since the falling factorials span cubics, the mass $`b_0`$ bounds every cubic minorant expectation above. Equality holds for

```math
Q(j)=\frac{(1-j)(3-j)(4-j)}{12}
  =1-j+\frac5{12}(j)_2-\frac1{12}(j)_3.
```

It agrees with the indicator on the four support points and is negative at two and above four. The optimal value is therefore $`(k-4)/(3k^2)`$.

### 6.7. Localizing to a logarithmic number of laps

Normalize real speeds by their minimum, so a unit of time is one lap of the slowest. For fixed phases $`\theta_v`$ count hits $`\|vt+\theta_v\|\le1/k`$. Set $`H=k^{18}`$, $`r=k^{-9}`$, $`m=100\lceil\log_2 k\rceil`$ and take $`t`$ to be the sum of $`m`$ independent uniforms on $`[0,1]`$. This law is supported on $`[0,m]`$. At real frequency $`\xi`$ its Fourier modulus is $`|\mathrm{sinc}(\xi)|^m`$, at most $`2^{-m}`$ when $`|\xi|\ge1`$ since $`1/\pi<1/2`$.

Conditioning on all but one uniform, each phase is a translated uniform interval of length $`v\ge1`$ reduced modulo one. Its density is at most $`\lceil v\rceil/v\le2`$ almost everywhere. Convolve the phase indicator with $`\Phi_H`$ from Section 5.5. Outside the two boundary neighborhoods of radius $`r`$, the pointwise error is at most the tail $`1/(2Hr)`$. Inside them the error is at most one and their total probability at most $`8r`$. Since $`1/(2Hr)=r/2`$, telescoping products of at most three factors in $`[0,1]`$ costs less than $`27r`$ in expectation.

Put $`p=2/k`$. Every coefficient of a smoothed indicator has modulus at most $`p`$, including after phase translation. In a joint expansion on $`j\le3`$ labels the zero vector contributes $`p^j`$. The other vectors of scalar product smaller than one in modulus cost at most $`p^j`$ each. All remaining terms together cost at most $`(2H+1)^3 2^{-m}`$. For $`k\ge8`$,

```math
27r+(2H+1)^3 2^{-m}\le27k^{-9}+27k^{54-100}\le2/k^7.
```

The average approximate count for pairs is bounded by the triple average by Section 6.1, and for singles it vanishes because $`v\ge1`$.

Apply $`Q`$ to the hit count. Its independent value is $`(k-4)/(3k^2)\ge1/(6k)`$. Multiplying the joint errors by the falling factorial multiplicities and absolute coefficients gives a total at most

```math
\begin{aligned}
  &\frac{2}{k^7}\left(k+\frac5{12}(k)_2+\frac1{12}(k)_3\right)
    +\frac{5(k)_2p^2+(k)_3p^3}{12000k}\\
  &\qquad\le\frac{3k^3}{k^7}+\frac{28}{12000k}<\frac1{6k}.
\end{aligned}
```

Indeed the first parenthesis is at most $`3k^3/2`$ and $`3/k^3+28/12000<1/6`$ already at eight and decreases. Thus the avoidance probability is positive, proving the finite time conclusion and completing Theorem 1.4.

### 6.8. The size of triangular triple energy

For a uniform $`k`$-subset of either $`[1,M]`$ or $`[M,2M)`$, $`M\ge k^2`$, set $`w(a)=k^{-1}\mathrm{sinc}^2(a/k)`$. Sum over unordered sample triples $`(v_1,v_2,v_3)`$ and, on each, over all relations $`c\cdot v=0`$ with all three coordinates nonzero, giving each weight $`\prod_i w(c_i)`$. The expected sum is $`\Theta(k^2/M)`$ as $`k\to\infty`$, uniformly in $`M`$. These are the Fourier weights of the tent at radius $`1/k`$. Excluding zero coordinates separates this quantity from pair terms.

By permutation symmetry and nonnegativity it suffices to compute the expectation for an ordered distinct draw and multiply by $`\binom{k}{3}`$. Write $`c=na`$ with $`n\ge1`$, $`a`$ primitive and $`d=\|a\|_\infty`$. For $`d\le M`$ the probability bound of Section 6.4 is $`8/(Md)`$. For $`d\le k/n`$ there are at most $`26d^2`$ vectors per shell with product weight at most $`k^{-3}`$. Their contribution for fixed $`n`$ is bounded by a constant times

```math
\frac1{Mk^3}\sum_{d\le k/n}d=O(1/(Mkn^2)).
```

For larger $`d`$ use $`w(nd)\le k/(nd)^2`$. Also

```math
\sum_{b\ne0} w(nb)=O(\min\{1/n,k/n^2\}).
```

Indeed if $`n\le k`$ the terms through $`k/n`$ cost $`O(1/n)`$ and the inverse-square tail costs $`O((k/n^2)(n/k))`$. If $`n>k`$ use the inverse-square bound throughout. Choosing a maximal coordinate and sign in at most six ways and summing freely over the other two gives shell contribution $`O(k/(Mn^4d^3))`$. For $`n\le k`$ the sum over $`d>k/n`$ of $`d^{-3}`$ is $`O(n^2/k^2)`$ by integration. For $`n>k`$ use the full convergent sum, giving $`O(k/(Mn^4))`$ per $`n`$ and $`O(1/(Mk^2))`$ in total.

When $`d>M`$ solve directly for one speed, giving probability at most $`1/(M-2)`$. The weight of a coordinate with magnitude before scaling above $`M`$ is $`O(k/(n^2M))`$ after summing the inverse-square tail. The other two together cost $`O(n^{-2})`$. Summation over $`n`$ and the choice of coordinate gives contribution $`O(k/M^2)=O(1/(Mk))`$. Combining all ranges and summing $`n^{-2}`$ proves the upper bound after multiplication by the triple count.

For the reverse inequality take $`k/4\le d\le k/2`$ and $`49d/100\le a,b\le51d/100`$ integral, with relation $`av+bw=dz`$. Let $`L_0=1`$ or $`M`$ be the population minimum and take

```math
v-L_0\in[M/5,3M/10],\qquad w-L_0\in[7M/10,4M/5].
```

Direct substitution gives

```math
0.98L_0+0.441M\le z\le1.02L_0+0.561M.
```

Since $`L_0\le M`$, the lower endpoint exceeds $`L_0+0.3M`$ by at least $`0.121M`$ and the upper endpoint is below $`L_0+0.7M`$ by at least $`0.119M`$. Thus every integral solution has $`v<z<w`$ and lies in the population. The kernel of $`(v,w)\mapsto av+bw`$ modulo $`d`$ has size $`d\gcd(a,b,d)\ge d`$, as its image consists of the multiples of the gcd. Each band supplies at least $`\lfloor M/(10d)\rfloor\gg M/d`$ representatives per residue. There are therefore $`\gg M^2/d`$ ordered solutions and probability $`\gg1/(Md)`$. All three weights are at least $`4/(\pi^2 k)`$ by the sine chord. There are $`\gg k^3`$ coefficient triples, since the $`d`$ range has length $`k/4`$ and each other interval length $`d/50`$. They count separately even for proportional vectors. This gives $`\gg1/(Mk)`$ per draw and the asserted lower bound.

## 7. Open problems

Does every integer Sidon set satisfy LRC? Even for Singer sets, can one prove strict LRC for every sufficiently large positive lift under translation and unit dilation? The cut argument certifies many translations, while a prescribed cut may have a speed very close to the origin. The example modulo $`31`$ shows why restricting time to the defining grid can lose all witnesses.

Can one prove Theorem 1.2 for $`h\ge k^\theta`$ with a substantially smaller fixed exponent $`\theta<1-10^{-90}`$, for instance $`3/4`$? Can one then cross the square-root barrier of the multiplicity step? The multiplicity argument uses multisets of length $`100\lfloor\sqrt k\rfloor`$, and the deletion step uses a threshold close to linear. Both estimates would need reconsideration to reach that range. A different quantitative question is whether the logarithm in the fixed-order construction can be removed.

Finally, can one remove the common interval obstruction to higher moments while keeping an effective relation test at quadratic height? The triangular energy computation gives the size of a positive weighted contribution. It leaves room for cancellation in tests using signed coefficients.

## Appendix. Verification and repository map

Run reproduce.sh with Python 3.11 or later. It runs verify_paper.py with optimization and bytecode suppression. The program prints the family, size, exact maximum, a witnessing time and the strict measure at the conjectured radius. For Singer sets it also prints unit histograms before and after subtracting one. The finite checks illustrate the estimates and verify the reported examples. They do not establish any asymptotic quantifier. The lattice audit adapts the independent referee verifier and tests ranks one through four. For Markdown linting install mathjax-full@3 with npm, set NODE_PATH to its containing node_modules directory and run python3 scripts/lint_math.py --check --mathjax paper.md.

The map uses the claim names at commit 72ef57a65352ff03ba0a305393aad002138e5320 under native/replays. The paired audit directories are wave43a, wave44b, wave40a, wave42a and wave45a respectively for wave42b, wave43d, wave37a_p2, wave41b and wave44c.

Theorem 1.1 corresponds to THM_W42B_UNIFORM, THM_W42B_DENSE and THM_W42B_COVER. The checks are verify_section2_lemmas, verify_dense_identities and verify_section3_cover, with family and test for cyclic differences.

Theorem 1.2 corresponds to THM_W42B_PRODUCT and THM_W43D_POWER. The checks are verify_section4_product, audit_lattice and audit_power_saving_arithmetic.

Theorem 1.3 and Section 3 correspond to THM_W43D_CUTS, THM_W43D_SAMPLE, BARRIER_W42B_GRID, BARRIER_W43D_PRIME, BARRIER_W43D_FOURTH and EX_W42B_GREEDY. The checks are test, exact_p_N, verify_section3_barrier and barrier_checks.

Theorem 1.4 uses OBJ_W41B_RELATIONS, THM_W37A_CUBIC, THM_W37A_SHORT_TRIPLES, THM_W41B_TRIPLES, THM_W41B_SIEVE and THM_W44C_TRIPLE. The checks are audit_triples, audit_sieve and audit_triple. Sections 6.4, 6.6 and 6.8 correspond to THM_W37A_QUADRATIC_FAMILY, BARRIER_W41B_MOMENTS and THM_W41B_ENERGY, checked by the final height inequality, audit_moments and audit_energy. Section 7 includes OPEN_W43D_SIDON.

## References

[A] N. Alon, The chromatic number of random Cayley graphs, European Journal of Combinatorics 34 (2013), 1232–1243.

[BE] M. Beck and S. Everett, Lonely Runner Relations, arXiv:2609.06259v3 (2026).

[BC] R. C. Bose and S. Chowla, Theorems in the additive theory of numbers, Commentarii Mathematici Helvetici 37 (1962/63), 141–147.

[C] S. Czerwiński, Random runners are very lonely, Journal of Combinatorial Theory, Series A 119 (2012), 1194–1199.

[CG] F. R. K. Chung and R. L. Graham, Quasi-random subsets of $`\mathbb Z_n`$, Journal of Combinatorial Theory, Series A 61 (1992), 64–86.

[ET] P. Erdős and P. Turán, On a problem of Sidon in additive number theory, and on some related problems, Journal of the London Mathematical Society 16 (1941), 212–215.

[HJ] X. Hu and Y. Jing, Near optimal gap in the Lonely Runner Conjecture, arXiv:2610.23790 (2026).

[K] N. Kravitz, Barely lonely runners and very lonely runners: a refined approach to the Lonely Runner Problem, arXiv:1912.06034.

[LN] R. Lidl and H. Niederreiter, Finite Fields, second edition, Cambridge University Press (1997).

[MC] A. M. Mian and S. Chowla, On the $`B_2`$-sequences of Sidon, Proceedings of the National Academy of Sciences, India, Section A 14 (1944), 3–4.

[PS] G. Perarnau and O. Serra, The Lonely Runner Conjecture turns 60, Computer Science Review 58 (2025), 100798. Numbering follows arXiv:2409.20160v3.

[R] I. Z. Ruzsa, Solving a linear equation in a set of integers I, Acta Arithmetica 65 (1993), 259–282.

[S] J. Singer, A theorem in finite projective geometry and some applications to number theory, Transactions of the American Mathematical Society 43 (1938), 377–385.

[T] T. Tao, Some remarks on the lonely runner conjecture, Contributions to Discrete Mathematics 13 (2018), no. 2.

[V] J. D. Vaaler, Some extremal functions in Fourier analysis, Bulletin of the American Mathematical Society 12 (1985), 183–216.

[YGKB] H. Yi, K. Gill, R. Kim and B. Bu, Barely lonely runners: four to seven speeds and short odd relations, arXiv:2610.40694v3 (2026).
