# The incidence and active primes

[Statement](README.md) · [Earlier reduction](../prime-moving/fixed.md) · [Scores](scores.md)

## 1. Starting with a discrepancy

Use fixed intervals in the three positions and a bit selection on one layer. Suppose the discrepancy in (2) is nonzero. Apply [the normalization and division](../prime-moving/fixed.md#1-normalizing-a-discrepancy), with $`b(t)=e^{\epsilon t}`$ in place of the earlier bound. The steps there through (9) use only the almost sure estimate to impose the deterministic count after a deletion. The restrictions to two smaller sublists keep the election in the larger sparse list. Thus, keeping the notation for the divided lists, we can assume the following.

* Outside primes of finite reciprocal sum the common exponent in the progression is eventually fixed at each prime, say $`k_p\ge0`$. Let $`\mathcal P`$ be this set of remaining primes.
* The limiting mass per $`N`$ in either tested sublist below $`k_p`$ is $`O(1/p)`$ at $`p\in\mathcal P`$.
* With $`t(p)=\log\log p`$, on the entire list $`W`$ we have

```math
\#\{p\in\mathcal P:t(p)\le i,\ \nu_p(w)>k_p\}
  \le K e^{\epsilon i} \tag{3}
```

at every sufficiently large fixed integer $`i`$ and all sufficiently large $`N`$ depending on $`i`$. Here $`K\ge1`$ is fixed.

The discrepancy remains nonzero. Use [the height-free inputs](../prime-moving/height.md) throughout. In particular take the joint observations $`\mathcal Z`$ of the ordinary frame and the [plane law](../plane-colors/README.md#1-the-law), the conditional first and second sparse moments given $`\mathcal Z`$ and the single conditional mean even given all the colors in one plane. We include all fixed residue tests needed below.

Use the contraction $`C`$ given by half the [incidence form (14)](../marked-annuli/incidence.md#3-removing-the-diagonal). It pairs the two centered sparse counts with their common centers subtracted, against the centered column bit. The horizontal and vertical variables of the column are $`x,u,z,\ell`$, with $`v=s_*u+h_*`$ its profinite speed. The sparse variables $`y,a`$ are represented on sequences with measure $`dy\,da/N`$. The contraction commutes with all base multipliers and the affine pullbacks

```math
(y,a,z,\ell)\longmapsto(qy,qa+b,qz,q\ell+vb),
  \quad q\in\mathbb Q_{>0},\ b\in\mathbb A_f.
```

Use the sign of $`z`$ fixed and the variables $`\omega=y/z`$, $`s=\log|z|`$. After multiplying by $`|z|`$, use the Fourier transform with positive exponent in $`s`$. As in [the real frequency reduction](../marked-annuli/profiles.md#3-the-real-tests), the target is

```math
\langle C f,g\rangle=0 \tag{4}
```

for disjoint compact frequency intervals $`I_R,I_L`$ of positive lengths. Use tests $`f,g`$ supported on these bands respectively, of the form

```math
\widehat b_0(\tau)1_{m\widehat{\mathbb Z}}(\ell)F(\omega,a),
  \qquad F(\omega,a)=\sum_w\phi(w\omega)
1_{\{wa\in\widehat{\mathbb Z}\}}R_w(wa). \tag{5}
```

Here $`w`$ runs over the corresponding sublist, $`R_w`$ is its mask from the election, $`\phi`$ is smooth and compactly supported and $`|b_0(s)|\ll e^{-c\sqrt{|s|}}`$ as in [the setup for the prime scores](../prime-telescope/incidence.md#1-lists-and-tests). The normalized simultaneous real dilation $`D_{1/d}`$ acts by $`e^{i\tau\log d}`$. Take inner products linear in the first entry.

## 2. Local spaces

Take large integers $`B,L`$ with $`L>2B`$ and write $`R=\exp(\exp B)`$. Use $`R`$ above the divisors of $`m`$. All prime sets are fixed for the limit in $`N`$ defining the Gram space. We take $`L\to\infty`$ at fixed $`B`$, then $`B\to\infty`$. Take the countably many extractions jointly, extending from a countable family by continuity as needed.

Recall [the projections and pieces](../prime-moving/fixed.md#2-the-operator-and-its-projections). For
$`\mathcal Q=\{p\in\mathcal P:B<t(p)\le L\}`$ use

```math
a'_p=p^{k_p}a_p,\qquad v'_p=v_p/p^{k_p},\qquad
E_p:\text{average }(a'_p,\ell_p)\mapsto(a'_p+c,\ell_p+v'_pc)
  \quad(c\in\mathbb Z_p).
```

For each horizontal partition element put $`U=\{p\in\mathcal Q:v'_p\in\mathbb Z_p^\times\}`$. Use also the orthogonal projections and the active sets

```math
\Pi_A=\prod_{p\in A}(1-E_p)\prod_{p\in\mathcal Q\setminus A}E_p,
  \qquad G=U\setminus A.
```

The horizontal condition is understood in mentioning a piece. The projections commute with $`C`$, real dilations and frequency multipliers. Keep pieces with $`\sum_{p\in\mathcal Q\setminus G}1/p\le1`$. The sum of kept projections $`P_{B,L}`$ decreases to $`P_{B,\infty}`$ at fixed $`B`$, with

```math
\|(1-P_{B,\infty}) f\|^2+\|(1-P_{B,\infty})g\|^2\ll 1/R. \tag{6}
```

Indeed each $`1-E_p`$ costs $`O(1/p)`$ in squared norm by [the projection estimate](../prime-moving/fixed.md#2-the-operator-and-its-projections), and $`p\notin U`$ has horizontal probability at most $`1/p`$. The proof uses just the second bullet of §1. On kept pieces the reciprocal sum on any interval $`j<t(p)\le i`$ of active primes is $`i-j+O(1)`$, for $`B\le j\le i\le L`$.

At active primes conjugate by adding $`\ell_p/v'_p`$ to $`a'_p`$. The transformed $`C`$ acts independently of these vertical coordinates. Drop them, restoring the integral indicators when returning to original coordinates. In particular there are commuting unitaries $`U_p`$ commuting with $`C`$ and frequency multipliers, acting at frequency $`\tau`$ as

```math
e^{-i\tau\log p} Z_p,\qquad
Z_p F(a'_p)=r_p F(pa'_p),\qquad r_p=p^{-1/2}, \tag{7}
```

up to rotations by units at the other finite coordinates. These rotations preserve (5), commute with the projections and preserve the radial operations used on (5). See [the conjugation argument](../prime-moving/fixed.md#3-pieces). The same conjugations for the active primes of any fixed subset can also be used separately.

## 3. First-shell lowering

At $`p\in G`$ use the normalized indicators $`h_0`$ of $`\mathbb Z_p`$ and $`h_j`$ of $`\nu_p(a'_p)=-j`$ for $`j\ge1`$, always normalized in the original measure $`da_p`$. Use $`V_p`$ for their closed span and $`L_p`$ for the operator taking $`h_1`$ to $`h_0`$ and zero on its orthogonal complement. We recall the [sequence facts and realizations](../prime-moving/fixed.md#4-local-functions-and-estimates-on-the-original-sequences).

* On each piece the input tests use $`V_p`$ at the active primes. At most $`K e^{\epsilon i}`$ indices at these primes can be positive through stage $`i`$, by (3). Before the projections the same bound holds for the number of nonintegral $`a'_p`$. Projecting by $`E_p`$ averages on the integral ball there and preserves the shells. On the initial sequences, with their integral vertical indicators,

```math
E_p L_p=L_p E_p=L_p. \tag{8}
```

* Use $`g^{(i)}`$ for $`g`$ with the additional restrictions $`p\nmid n`$ on the sparse numerator whenever $`\nu_p(w)>k_p`$, for $`p\in\mathcal Q`$ through stage $`i`$. Then

```math
\|g^{(i)}-g\|\ll_K R^{-1/3}, \tag{9}
```

by the [elected norm bound](../marked-annuli/incidence.md#2-an-abstract-hilbert-space), since $`\sum_{j>B}K e^{\epsilon j}\exp(-e^{j-1})\ll_K R^{-2/3}`$.
For any subset $`D`$ through $`i`$, put $`d_D=\prod_{p\in D}p`$, $`L_D=\prod_{p\in D}L_p`$. On the original sequence

```math
d_D^{-1/2} L_D g^{(i)} \tag{10}
```

uses precisely the labels $`\nu_p(w)=k_p+1`$ at all $`p\in D`$, with speed $`w/d_D`$, the real test evaluated at $`d_D`$ times the new error, scalar $`\prod_{p\in D}\sqrt{1-1/p}`$ and election on the reduced list from all $`w\in W`$ with $`\nu_p(w)\ge k_p+1`$ there. Retain the other numerator conditions. Include these tests and their affine copies in the extraction.
* Exponential or continuous functions of finitely many commuting bounded self-adjoint scores from (7) on these inputs have the sequence Gram identities, by polynomial approximation. We only use lowerings on sequences and on vectors realized as in (10) with piece projections. No commutation of $`L_p`$ with $`C`$ is required.
* Before projection, $`F`$ in (5) has uniformly bounded $`L^1,L^\infty`$ norms in $`d\omega\,da/N`$ by uniqueness of the winner and cancellation of the speed between the real and finite volumes. This and the bound on nonintegral coordinates beyond a fixed prime segment hold also for each fixed comparison test among the affine copies, reduced tests, cylinder restrictions and finite linear combinations needed for weak limits. For affine copies, beyond that segment the finite multipliers are units and the shifts integral. We use the count bound with constants depending on the test there.
