# Rank two from integer multiples in a large spectrum

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We study the large values of an exponential sum on at most $`N`$ integers, evaluated at integer multiples of many angles. When these multiples are sufficiently spread out and each angle gives many large values, a translated generalized arithmetic progression of rank at most two and volume $`N^{1+o(1)}`$ contains $`N^{1-o(1)}`$ integers of the list. For near-returns in place of large Fourier magnitudes the progression can be centered at zero. The examples in §7 explain both qualifications.

The proof uses the elementary interval filling lemma in [paired peaks §5](../paired-peaks/README.md#5-comparable-steps-and-near-rational-centers), successive projections of lattices and a comparison of the sizes of progressions at two scales. [Alignment](alignment.md) shows that two simultaneous families of multiples with large reduced ratio force an ordinary arithmetic progression. [Centering](kernel.md) gives a further criterion for centering based on sums with prime divisibility tests. These are inverse estimates independent of any coverage hypothesis.

## 1. Statement

Fix $`C>1`$ and $`\tau>0`$. Let $`N\to\infty`$, $`N\le Y\le N^C`$, $`N^\tau\le L\le N^C`$, with $`L`$ an integer. Take a finite set $`S\subset\mathbb R/\mathbb Z`$, and for each $`s\in S`$ a set $`E_s\subset\{1,\ldots,L\}`$. Assume

```math
|S|\ge \frac{Y}{NL}N^{-o(1)},\qquad
|E_s|\ge L N^{-o(1)}. \tag{1}
```

Assume every arc of length $`1/Y`$ contains $`ns`$ for at most $`N^{o(1)}`$ pairs $`s\in S,n\in E_s`$, counting pairs even when their values coincide. All subpower estimates are uniform.

Take weights $`0\le w(x)\le1`$ on integers in $`[-Y,Y]`$ with $`\sum w(x)\le N`$. Suppose there is a common $`D=N^{o(1)}`$, $`D\ge1`$, with

```math
\sum_{x:\ \|s x\|\le D/L} w(x)\ge N^{1-o(1)}
  \qquad(s\in S). \tag{2}
```

**Theorem.** A symmetric integer generalized arithmetic progression centered at zero, of rank at most two and volume $`N^{1+o(1)}`$, has weight at least $`N^{1-o(1)}`$. Here a symmetric progression is $`\sum_i [-M_i,M_i]u_i`$ with integer coefficients and steps, and volume $`\prod_i(2M_i+1)`$. Repeated representations are permitted.

**Fourier corollary.** Let $`V\subset[1,Y]`$ have at most $`N`$ integer labels with coefficients $`|f(v)|\le N^{o(1)}`$. Suppose (1) and the multiplicity condition hold, with

```math
\left|\frac1N\sum_{v\in V} f(v)e(nsv)\right|\ge N^{-o(1)}
  \qquad(s\in S,\ n\in E_s),\quad e(t)=e^{2\pi i t}. \tag{3}
```

Then a translate of such a progression contains $`N^{1-o(1)}`$ labels.

To see this divide by the coefficient bound first. Put $`w(x)=N^{-1}\#\{(v,v')\in V^2:v-v'=x\}`$. Use the kernel

```math
K_T(t)=\frac1T\left|\sum_{a=1}^T e(at)\right|^2
  =\sum_{|n|<T}(1-|n|/T)e(nt)
  \ll\min(T,1/(T\|t\|^2)).
```

Summing squared magnitudes with the displayed triangular weights for $`T=2L`$ gives at least $`L N^{-o(1)}`$ by (3). Expanding and bounding coefficients by one gives an upper bound $`N^{-1}\sum_x w(x) K_T(sx)`$ by positivity. The portion with $`\|sx\|>D/L`$ is $`O(L/D^2)`$, so (2) holds for suitable subpower $`D`$. Apply the theorem and fix a suitable $`v'`$.

## 2. A lattice fact

In any fixed dimension $`r`$, a full lattice in its Euclidean span has a basis $`b_1,\ldots,b_r`$ with orthogonalized lengths $`\ell_i`$ such that

```math
\ell_{i+1}\ge(\sqrt 3/2)\ell_i,\qquad
|b_i|\ll_r\ell_i,\qquad
  \left|\sum_i a_i b_i\right|\le T
\ \Longrightarrow\ |a_i|\ll_r T/\ell_i. \tag{4}
```

Choose a shortest nonzero vector in each successive projection to the complement of the previous choices. A shortest vector is primitive and extends to an integral basis by integer row operations, so each projected lattice is discrete and the resulting lifts form a basis. In lifting, subtract integral multiples of earlier vectors in reverse order to leave components at most $`\ell_j/2`$ along their respective orthogonalized directions $`j<i`$. The bound on consecutive lengths follows since a lift of the shortest next vector into the current projection has length at most $`(\ell_{i+1}^2+\ell_i^2/4)^{1/2}`$ and at least $`\ell_i`$. These reductions give the second bound in (4), and solving the triangular system backwards gives the last.

It follows that the number of lattice points of norm at most $`T`$ is comparable, with constants depending only on $`r`$, to

```math
\prod_i\max(1,T/\ell_i). \tag{5}
```

The lower bound uses all integer coefficients $`|a_i|\le c_r T/\ell_i`$ for sufficiently small $`c_r>0`$. Balls can be replaced by coordinate cubes of comparable size.

## 3. Choosing boundedly many directions

We prove the theorem to any fixed exponent tolerance $`0<\eta<\min(1,\tau)`$ and then let $`\eta`$ tend to zero sufficiently slowly. Write $`B_s=\{x:\|sx\|\le D/L\}`$ on the integers $`|x|\le Y`$.

Initially retain a set $`D_0`$ of integers of weight at least $`N^{1-o(1)}`$ such that every retained integer belongs to at least $`|S|N^{-o(1)}`$ of the $`B_s`$. This follows by summing (2), choosing the latter threshold sufficiently small. Set $`A_0=[-Y,Y]\cap\mathbb Z`$. After $`j`$ choices write $`A_j`$ for the intersection of $`A_0`$ with the selected $`B_s`$, and $`D_j=D_0\cap A_j`$. As long as $`D_j`$ has weight $`N^{1-o(1)}`$ we have a family of at least $`|S|N^{-o(1)}`$ candidates $`s`$ for which $`D_j\cap B_s`$ has weight at least $`N^{1-o(1)}`$. Indeed sum the degrees over $`D_j`$, using weight at most $`N`$ in any one set. For any fixed number of steps the lower bounds on the weight and the candidate counts remain valid, possibly with changed subpower factors.

Set

```math
\epsilon_j=\frac{\eta}{1000(j+1)}.
```

Choose a candidate with $`|A_j\cap B_s|<N^{-\epsilon_j}|A_j|`$ if possible. Otherwise stop. Since the harmonic series diverges, by a fixed number of steps depending only on $`C,\eta`$ this must stop, as $`|A_j|\ge w(D_j)\ge N^{1-o(1)}`$ and $`|A_0|\le 3N^C`$. Here and below $`w(B)=\sum_{x\in B}w(x)`$. Pass to a subsequence with fixed stopping index $`j`$, let $`r=j+1`$, $`\epsilon=\epsilon_j`$, $`A=A_j`$, and let $`S_1`$ be the final family of candidates. Thus

```math
|S_1|\ge |S|N^{-o(1)},\quad |A\cap B_s|\ge N^{-\epsilon}|A|,
  \quad w(D_j\cap B_s)\ge N^{1-o(1)} \quad(s\in S_1). \tag{6}
```

For the selected $`s_1,\ldots,s_j`$ take the lattice

```math
\left\{\left(x/Y,(L/D)(s_1 x-z_1),\ldots,(L/D)(s_j x-z_j)\right):
x,z_i\in\mathbb Z\right\}.
```

Its points in the cube $`[-1,1]^r`$ project bijectively to $`A`$ by taking $`x`$, since $`D/L<1/2`$. Apply (4)–(5) with $`T=\sqrt r`$. Recording the integer $`x`$ on each basis vector gives steps $`u_i`$. There are nonnegative integers $`M_i`$ with

```math
A\subseteq\sum_{i=1}^r[-M_i,M_i]u_i,\qquad
\prod_i(2M_i+1)\ll_r |A|,\qquad M_i|u_i|\ll_r Y. \tag{7}
```

Indeed take $`M_i=\lfloor C_r/\ell_i\rfloor`$ with $`C_r`$ large enough. The last inequality uses the length bound on the basis vectors. Any active step is nonzero for large $`N`$ since a nonzero vector with $`x=0`$ has length at least $`L/D`$.

## 4. A common small denominator at each candidate

For $`s\in S_1`$ at least a proportion $`\gg_r N^{-\epsilon}`$ of the coefficient box in (7) gives $`\|\sum_i a_i u_i s\|\le D/L`$, by (6). Set $`T_0=\lfloor L/(4D)\rfloor`$. The kernel $`K_{T_0}`$ is at least a constant times $`T_0`$ on this last interval, by the finite geometric sum formula. Average it over the box and expand in frequencies. Each factor from one axis at frequency $`n`$ has absolute value bounded by

```math
\min\left(1,\frac1{(2M_i+1)\,2\|n u_i s\|}\right).
```

The zero frequency contributes one. Since $`T_0 N^{-\epsilon}\to\infty`$, there must be at least $`L N^{-\epsilon-o(1)}`$ positive $`n\le T_0`$ for which all factors are at least $`N^{-\epsilon-o(1)}`$ in absolute value. Therefore for all these $`n`$ and every active axis,

```math
\|n u_i s\|\le N^{\epsilon+o(1)}/M_i.
```

The filling lemma of [paired peaks §5](../paired-peaks/README.md#5-comparable-steps-and-near-rational-centers) gives one integer $`1\le q_s\le N^{\epsilon+o(1)}`$ such that

```math
\|k q_s u_i s\|\le N^{2\epsilon+o(1)}/M_i
  \qquad (1\le k\le T_0).
```

Call an axis long when $`M_i>N^{3\epsilon}`$. For a long axis the right side tends to zero. As in the same reference, consecutive nearest integers to these multiples have constant difference. Thus

```math
\|q_s u_i s\|\le \frac{N^{2\epsilon+o(1)}}{L M_i}
  \qquad (i\ \text{long}). \tag{8}
```

Assign each $`x\in D_j`$ one representation from (7). There are at most $`N^{3r\epsilon+o(1)}`$ choices of the short coordinates. By summing the last part of (6) and pigeonholing, one choice leaves at least $`|S|N^{1-3r\epsilon-o(1)}`$ weighted incidences between $`D_j`$ and $`S_1`$. Its contribution to a represented integer is a fixed $`h`$. Let $`S_2`$ be the candidates in these incidences. Then $`|S_2|\ge |S|N^{-3r\epsilon-o(1)}`$ and the participating integers have weight at least $`N^{1-3r\epsilon-o(1)}`$. At each such $`s`$ use one participating integer and (8) to obtain $`\|q_s h s\|\le N^{2\epsilon+o(1)}/L`$.

Retain the long axes and, when $`h\ne0`$, adjoin the axis $`u_i=h,M_i=1`$. Renumber this new family from 1 through $`t\le r`$. It is nonempty by the weight bound and all steps are nonzero. Define

```math
P_B=\sum_{i=1}^t [-B M_i,B M_i]u_i,\qquad
U=\max_i M_i |u_i|\ll_r Y.
```

The coefficient intervals are integral. We have now obtained

```math
w(P_1)\ge N^{1-3r\epsilon-o(1)},\qquad
\|q_s u_i s\|\le \frac{N^{2\epsilon+o(1)}}{L M_i}
  \qquad(s\in S_2,\ 1\le i\le t). \tag{9}
```

## 5. Growth through the multiplier scale

Take $`B=L N^{-3\epsilon}`$. The assumptions on $`E_s`$ imply that every arc of length $`1/(YL)`$ contains at most $`N^{o(1)}`$ members of $`S`$. Indeed for any fixed $`n`$ their $`n`$-fold multiples lie in an arc of length $`1/Y`$, so at most $`N^{o(1)}`$ of them have $`n\in E_s`$. Sum this bound over $`1\le n\le L`$ and use (1).

Select a common $`q=q_s`$ on $`S_3\subseteq S_2`$ of size at least $`|S|N^{-(3r+1)\epsilon-o(1)}`$. By (9), for $`s\in S_3`$ and $`x\in P_B`$,

```math
\|q s x\|\le N^{-\epsilon+o(1)}.
```

The same estimate with a small fixed additive error holds if $`s`$ is perturbed within $`c_r/(qYL)`$, since $`|x|\le tBU\ll_r LY`$. Throughout these neighborhoods the polynomial $`\sum_{x\in P_B}e(q s x)`$ has magnitude at least $`|P_B|/2`$, taking each distinct $`x`$ once. Their union has measure at least $`|S_3|N^{-o(1)}/(qYL)`$ by the preceding overlap bound. Parseval and (1) imply

```math
|P_B|\le N L^2 N^{(3r+2)\epsilon+o(1)}
  =N B^2 N^{(3r+8)\epsilon+o(1)}. \tag{10}
```

Put $`M=\operatorname{diag}(M_1,\ldots,M_t)`$, $`u=(u_1,\ldots,u_t)`$, $`v=Mu`$, and

```math
\Lambda=M^{-1}\mathbb Z^t,\qquad
\Lambda_0=\Lambda\cap v^\perp.
```

The latter has rank $`t-1`$. Use (4) for $`\Lambda_0`$ with lengths $`\ell_1,\ldots,\ell_{t-1}`$. For any real $`b\ge1`$ we have

```math
\begin{aligned}
  |P_b|&\asymp_r\frac{b^t\prod_i M_i}
    {\prod_{i=1}^{t-1}\max(1,b/\ell_i)},\\
  |P_b|/|P_1|&\asymp_r b\prod_{i=1}^{t-1}
    \min(b,\max(1,\ell_i)).
\end{aligned} \tag{11}
```

Indeed the points of $`\Lambda`$ in the cube of radius $`b`$ map onto $`P_b`$ under $`z\mapsto v\cdot z`$. A fiber has size bounded by the number of $`\Lambda_0`$ points in the cube of radius $`2b`$, by subtracting one point. Conversely choose one representative per value and add all $`\Lambda_0`$ points in the cube of radius $`b`$. The translates are disjoint in the doubled cube. Apply (5) to the two counts and divide by the formula at $`b=1`$.

## 6. The two possible ranks

First suppose every $`\ell_i\le B`$, including the vacuous case $`t=1`$. Put $`g=\gcd(u_1,\ldots,u_t)>0`$. For each $`s\in S_3`$ choose integers $`z_i`$ nearest $`qsu_i`$. By (9),

```math
|qsv-Mz|\le N^{2\epsilon+o(1)}/L.
```

The inner product of $`Mz`$ with any of the basis vectors of $`\Lambda_0`$ is integral. Its absolute value is $`O_r(B N^{2\epsilon+o(1)}/L)=o(1)`$, by orthogonality to $`v`$ and (4). Hence $`z`$ is parallel to $`u`$, so $`z=(j'/g)u`$ for some integer $`j'`$. It follows that

```math
\|qg n s\|\le g N^{2\epsilon+o(1)}/U
  \qquad(1\le n\le L).
```

The set of angles $`z'`$ with $`\|qg z'\|\le gN^{2\epsilon+o(1)}/U`$ is covered by
$`O(qg+Yg N^{2\epsilon+o(1)}/U)`$ arcs of length $`1/Y`$. By (1) and the multiplicity hypothesis that many arcs, up to a subpower factor, must accommodate at least

```math
|S_3|L N^{-o(1)}
  \ge (Y/N)N^{-(3r+1)\epsilon-o(1)}
```

different pairs. Since $`U\ll_r Y`$ and $`q\le N^{\epsilon+o(1)}`$, we deduce

```math
U/g\le N^{1+(3r+3)\epsilon+o(1)}.
```

Then $`P_1`$ belongs to the centered progression of step $`g`$ with coefficient bound $`tU/g`$. This proves the required conclusion in this case by (9).

Otherwise one length exceeds $`B`$. From (9)–(11) the product in the second line of (11) at $`b=B`$ is at most

```math
B N^{(6r+8)\epsilon+o(1)}.
```

Write $`\Delta=(6r+8)\epsilon`$, so $`N^{2\Delta}=o(B)`$. Thus only one length can exceed $`B`$, and the product of $`\max(1,\ell_i)`$ over the others is at most $`N^{\Delta+o(1)}`$. The exceptional length must be the last one by (4).

Let $`U_0`$ be the span of the first $`t-2`$ basis vectors of $`\Lambda_0`$ and let $`\pi`$ be orthogonal projection onto $`U_0^\perp`$. The projected lattice $`\Lambda'=\pi\Lambda`$ is discrete of rank two since $`U_0`$ is rational. Every element of $`\Lambda'`$ of norm at most $`\sqrt t`$ has a lift to $`\Lambda`$ of norm at most $`N^{2\Delta}`$ by subtracting integer combinations of these first basis vectors, rounding the coordinates in $`U_0`$. Two such lifts with the same image under $`z\mapsto v\cdot z`$ differ by an element of $`\Lambda_0`$ of norm at most $`2N^{2\Delta}`$. This element must be in $`U_0`$ because any nonzero last coefficient gives orthogonalized component exceeding $`B`$. Hence distinct projections here give distinct values. We conclude by (11) that

```math
\begin{aligned}
  |\Lambda'\cap\{|z|\le\sqrt t\}|
  &\le |P_{N^{2\Delta}}|
    \ll_r |P_1| N^{5\Delta+o(1)},\\
  |P_1|&\ll_r |P_B|/B^2
    \le N^{1+(3r+8)\epsilon+o(1)}.
\end{aligned}
```

Use a basis as in (4) for $`\Lambda'`$ and apply (5) again. Its points of norm at most $`\sqrt t`$ lie in a symmetric coefficient box of volume $`O_r(|P_{N^{2\Delta}}|)`$. The map $`z\mapsto v\cdot z`$ takes integer values on this lattice, since it agrees with its composition with $`\pi`$ on $`\Lambda`$. Thus the box maps to a centered rank-two progression containing $`P_1`$. Its volume is at most $`N^{1+(33r+48)\epsilon+o(1)}`$.

In both cases the volume is at most $`N^{1+\eta}`$ for sufficiently large $`N`$ and the weight at least $`N^{1-\eta}`$. As this holds for each fixed tolerance, a diagonal choice proves the theorem.

## 7. Examples at rank two

Let $`k\to\infty`$, $`N=k^6`$, $`A=k^3`$, $`L=k^2`$, $`Q=10 A L`$, $`Y=2 A Q`$, and

```math
V_0=\{a+bQ:1\le a,b\le A\}.
```

Take $`S=\{1/Q\}`$ and $`E_{1/Q}=\{1,\ldots,L\}`$. These satisfy (1) since $`Y/(NL)=20`$, and the multiples are separated by $`1/Q`$. We have $`\|v/Q\|\le1/(10L)`$ for $`v\in V_0`$, giving (2) with unit weights. With coefficients one, (3) also holds since the summands have real part at least $`\cos(2\pi/10)`$.

No translated arithmetic progression of length $`N^{1+o(1)}`$ contains $`N^{1-o(1)}`$ elements of $`V_0`$. Moreover the Fourier hypotheses alone, which are invariant under translation, need the translation in the corollary. To see both claims put

```math
u=Ak,\qquad V_1=u+V_0,\qquad T=\lfloor k/2\rfloor.
```

Both lists lie in $`[1,Y]`$. For any subset of size $`N^{1-o(1)}`$ in either list, its set of pairs $`(a,b)`$ is noncollinear since a line contains at most $`A`$ pairs. The $`j`$-fold sumset of those pairs has size at least

```math
\binom{j-1}{2}(N^{1-o(1)}-2)
  \qquad (T/2\le j\le T).
```

Indeed triangulate their convex hull with every point a vertex. Starting from a triangulated boundary polygon and then inserting any remaining boundary or interior points gives at least the number of vertices minus two triangles. Each triangle contributes $`\binom{j-1}{2}`$ sums in its dilated interior using positive coefficients summing to $`j`$.

For each fixed $`j\le T`$ the map to sums of labels is injective on distinct sum pairs, since $`jA<Q`$. The lower bound at $`j=T`$ excludes a translated progression of rank one, whose sumset has size at most $`T N^{1+o(1)}`$. For $`V_1`$ the sums for different $`j`$ are disjoint as well, since their residues modulo $`Q`$ lie in the disjoint intervals $`[ju,ju+TA]`$ below $`Q`$. A centered symmetric progression of rank two and volume $`N^{1+o(1)}`$ containing the subset would have its $`T`$-fold sumset contain all these sums by padding with zeros. That sumset has size at most $`T^2 N^{1+o(1)}`$, contradicting the lower bound of order $`T^3 N^{1-o(1)}`$.

## 8. Finite checks

Run the [checker](check.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check.py
```

The checks use exact arithmetic for lattice fibers and projection, the determinant and inverse branches in the alignment argument, the prime-logarithm and divisor identities in the centering argument, and small sumset examples. The proofs above and in the companion notes give the asymptotic conclusions.
