# One extra speed against polynomially selected grid indices

<!-- Sprint 10 (29 December 2026) source file chair/marked/REPORT.md, copied on import. Links to files outside this package were reduced to their text and replay commands removed. Where it disagrees with blueprint.md, the blueprint is the packaged statement. -->

29 December 2026. Chair proof for independent review. [Frames](frames.md) and [Polynomial estimates](polynomial.md) contain the main analytic proof. Exact controls are reproducible from verify.py. The proposed result is pointwise in the extra speed and even in its primitive sampling denominator. It does not produce a prefix in a general failure of Lonely Runner.

## 1. Two tests that an extension must pass

Take $`N\to\infty`$, compare a grid $`1,\ldots,m`$, $`m/N\to\theta\in(0,1)`$, against samples

```math
s=\frac{j+\beta u/N}{D},\qquad
j\ {\mathrm{uniform\ on\ units\ modulo}}\ D,\quad
u\ {\mathrm{independent\ uniform\ on}}\ [-1,1].
```

At $`D=1`$ take $`j=0`$. Set $`\beta=1`$ for the next two tests. Let $`T\to\infty,\ h=\lfloor\log\log T\rfloor`$, take $`D`$ the product of primes between $`T^2`$ and $`T^h`$ and $`N=\lceil D/T\rceil`$. The elementary estimates of Deletions §§3,5,9 give $`\sum_{p\mid D}1/p\to\infty`$ and $`\log D\gg T^h`$.

* **An arbitrary deletion set can fool primitive sampling.** Keep exactly those $`q\le m`$ with $`(q,D)>1`$. This discards only $`o(N)`$ indices, by inversion with main term $`m\varphi(D)/D`$ and error $`O(\tau(D))`$. But every sampled time clears every kept index. Otherwise $`|qj-Da|\le D/N+q/N<T^2`$ for some integer $`a`$. The difference is divisible by a prime larger than this bound, hence zero, which would require $`D\mid q`$. The ordinary survivor fraction tends to $`p_\theta`$ strictly between zero and one by Grid §2.
* **Even a one-residue shift can matter.** Use the full grid and replace $`j`$ by $`j+1`$ with the original unit law. With probability tending to one, some $`p\mid D`$ divides $`j+1`$, by CRT and $`\prod_{p\mid D}(1-1/(p-1))\to0`$. Then $`q=D/p\le m`$ hits throughout the sample. The shift in actual time is $`1/D=o(1/N)`$, but the shifted survivor probability tends to zero.

These are real centered grid tests. They explain the distinction between conditioning on one primitive denominator and sampling all original hit numerators. For all numerators the shift by one is a permutation.

## 2. Primitive sampling theorem

Allow $`D`$ arbitrary, $`\beta>0`$ real, $`H=D/N+\beta\to\infty`$. Fix $`C\ge1`$. Select indices $`M_N\subset[1,CN]\cap\mathbb N`$ by a bounded number of Boolean operations on conditions

```math
q/N\in J_N,\qquad \{P_N(q)\}\in I_N,
```

where $`J_N`$ and $`I_N`$ are intervals, the latter in $`[0,1)`$, and the real polynomials have bounded degree. Coefficients, intervals, choices of endpoints and even congruence moduli may vary with $`N`$. Write $`U(M_N)=\{t:\|qt\|>1/N\ \forall q\in M_N\}`$, $`p_M=|U(M_N)|`$. Then for any interval $`I\subset[-1,1]`$

```math
\Pr(u\in I,\ s\in U(M_N))=(|I|/2)p_M+o(1). \tag{P}
```

The convergence is uniform for fixed complexity and $`C`$. More generally the test can be a fixed Boolean combination of existence of vectors with horizontal and vertical coordinates in specified bounded intervals, testing the same types of horizontal marks. The vector is $`(q/N,N(qt+a))`$ with $`q,a`$ integers and the origin excluded.

**Proof.** Apply [Frames §§1–8](frames.md). The two constraints on a contributing vector are in a compact rectangle. In a compact chart it has one of finitely many fixed coefficient pairs in the local basis. Thus its horizontal index is a fixed integer linear form in the top row indices. The phase on that linear form remains a polynomial in them. Frames §8 handles all boundary cases of the interval tests. In particular this does not require random or generic coefficients. In [Polynomial §1](polynomial.md) the cube norm with $`s`$ directions is taken with $`s`$ larger than the degree. The constants are not uniform as the degree grows. The first test in §1 shows that a hypothesis on the selections is essential here.

## 3. The full circle hit of a speed, including arbitrary sparse edits

Allow $`M_N\subset[1,CN]`$ to be approximable as follows. For every fixed $`\eta>0`$ there is a selection of the type in §2, with complexity bounded in terms of $`\eta`$, differing in at most $`(\eta+o(1))N`$ indices. This includes arbitrary $`o(N)`$ changes.

Take $`r/g=A/B`$ reduced with $`S=A/N+B\to\infty`$, $`g,r`$ positive integers. Let $`t`$ be uniform modulo one. Given $`\|rt\|\le1/N`$ let $`n`$ be the nearest integer, $`e=(n,r)`$, $`z=N(rt-n)`$ and $`d=(e,A)`$. For every $`d\mid A`$ put

```math
k_d=\min\{k\ge1:kA/d\in M_N\},
```

taking infinity for an empty set. Then for arbitrary individual intervals $`I_e\subset[-1,1]`$, possibly empty,

```math
\Pr(gt\in U(M_N),\,z\in I_e\mid\|rt\|\le1/N)
=\sum_{e\mid r}\frac{\varphi(r/e)}r\cdot
\begin{cases}
  p_M\,|I_e|/2,&d\le S,\\
  \tfrac12|\{z\in I_e:|z|>d/(Bk_d)\}|,&d>S
\end{cases}
+o(1). \tag{R}
```

Here $`d=(e,A)`$ inside the sum and division by infinity gives zero. For full intervals this becomes

```math
p_M\Pr(d\le S)+\sum_{d\mid A,\ d>S}
  \frac{\varphi(A/d)}A(1-d/(Bk_d))_+ + o(1).
```

One may use the mask of winning centers in an arbitrary containing race because the event of losing a center to a smaller speed $`v`$ is $`r/(r,v)\mid n`$, determined by $`e`$.

## 4. Proof of the full circle statement

For an exact selection as in §2, write $`i=Bn\bmod A`$. Given $`e`$, $`i/d`$ is uniform on units modulo $`D=A/d`$, since $`A/d\mid r/e`$, $`B(e/d)`$ is a unit there and reduction of units is onto by CRT. The offset $`z`$ is independent and uniform. This is §2 at $`\beta=B/d`$, $`H=S/d`$. On $`d\le S/K`$ apply (P), with error tending to zero as $`K\to\infty`$ after the upper limit in $`N`$. Otherwise a diagonal sequence would contradict (P). For fixed $`K`$ the band $`S/K<d\le(C+1)S`$ has weight $`o(1)`$ by Deletions §3. For $`d>(C+1)S`$ only zero differences $`qi-Aa`$ can hit, since any nonzero one has magnitude at least $`d`$, while a hit needs $`|qi-Aa|\le(A+qB)/N`$. The zero difference requires $`A/d\mid q`$. The first retained multiple determines the entire surviving offset interval condition in (R).

On changing at most $`(\eta+o(1))N`$ indices, the $`d>(C+1)S`$ part stays exact with the new $`k_d`$. For $`d\le S`$, contributions of changed noncentral hits are bounded in all by $`2\eta+o(1)`$ by Deletions §4, without conditioning on a particular numerator. The aggregate central contribution there is at most

```math
\sum_{d\mid A,\ A/(CN)\le d\le S}
  \frac{\varphi(A/d)}A\min(1,d/B)=o(1)
```

by the same dyadic estimate as Deletions §4. The unconditional $`p_M`$ changes by at most $`2\eta+o(1)`$. Send $`\eta`$ to zero. This proof depends on averaging the original numerator law, so it avoids the false extrapolation of (P) exposed by §1.

## 5. Positive and negative consequences

If some fixed $`K`$ guarantees that every $`D\le N/K`$ has a multiple $`kD\in M_N`$ with $`k\le K`$, the large-$`d`$ term in (R) is $`o(1)`$. For $`d>KS`$, $`D=A/d<N/K`$ and $`d/B>K`$, so the term vanishes, and the remaining band is negligible. In particular a grid containing any fixed positive initial segment works. Another example is a grid containing all $`q\le cN`$ with $`\max_{i\le b}\|\xi_i q\|\le c`$ for fixed $`c>0,b`$ and arbitrary frequencies, by pigeonholing the first $`1+\lceil 2/c\rceil^b`$ multiples of the vector $`(\xi_i D)`$.

Conversely, a single congruence removal suffices for the full hit probability in (R) to tend to one even as $`S\to\infty`$. Use $`D`$ of §1, choose a prime $`p>D^T`$, put $`A=pD,\ B=g=1,\ r=A,\ N=\lceil A/T\rceil`$ and $`m=\lfloor\theta N\rfloor`$. Keep $`1\le q\le m`$ with $`p\nmid q`$, a single interval test on $`\{q/p\}`$. Only $`N^{o(1)}`$ indices are removed. For uniform $`n\bmod A`$, with probability tending to one $`p\nmid n`$ and $`(n,D)>1`$. Thus $`d=(n,A)>T^2`$ and $`p\mid A/d`$, giving $`k_d=\infty`$. All offsets except endpoints clear. On the full grid $`A/d\le m`$ on the same event so every offset is blocked. The two unconditional survivor fractions both tend to $`p_\theta`$. The second term of (R) cannot be discarded even for one linear mark.

## 6. Scope and audit map

The older aggregate theorem (project file archive/legacy/grid-remainder/moment.md at c87e930c) permits much richer selections and several grids after averaging over many elected labels. It does not furnish this absolute comparison at a **single** primitive denominator. The earlier methods proof concerns an unmarked initial segment. Grid supplies the unmarked antecedent and normalizations, Election the splitting by retained numerators. This argument independently supplies the needed estimates, with the elementary exact gcd bound and finite noncentral bound from Deletions. The extra point of (P) is preservation of arbitrary bounded-degree horizontal polynomial phases. The extra point of (R) is the explicit correction under actual edits. Neither implies a law for two simultaneous extra hits.

Highest risks for independent review are the sieved inverse theorem in Polynomial §2, summation over the short lines in Frames §§3–5, the finite residue factor and moving chart boundaries in §§6–8, and the two different orders of averaging in (P) and (R). No assumptions on external L-functions or unverified statements from gln.



The finite checks count exact cube cancellations and residue symmetries, compare line and basis coordinates, and compare primitive decompositions to the project oracle. They do not test convergence. An early version of the last diagnostic passed a range to list concatenation. The corrected code converts it explicitly and the extended tests replayed twice.
