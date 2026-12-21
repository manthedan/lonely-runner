# A projection and its dilation

[Results](README.md) · [Averaging estimate](average.md) · [Support](support.md)

Take the setting of [Theorem 2](README.md#2-the-support-condition). The two sublists are denoted by $`W_1,W_2`$, retaining the election in $`W`$. On a set of primes $`\mathcal B\subseteq\mathcal P`$ suppose for some integers $`e_p`$ and uniformly in $`p`$ that

```math
\begin{split}
&0\le e_p<k_p,\qquad p\nmid m,\\
&\limsup_N\frac1N\#\{w\in W_i:\nu_p(w)\ne e_p\}
  \ll 1/p\qquad (i=1,2).
\end{split} \tag{9}
```

Call a label high at $`p`$ when $`\nu_p(w)>e_p`$. In this chapter the sublists need only satisfy (9). In particular no bound as in (9) is needed on the other labels of $`W`$.

## 1. Incidence form

Use [the incidence operator](../marked-annuli/incidence.md#3-removing-the-diagonal) on the fixed horizontal box of the layer. Denote the operator of (14) there by $`C`$, with norm at most two. Recall the base coordinates $`x,u,z,\ell`$ of a structural column, its horizontal position and profinite index, real scaled error and finite numerator. Write $`v=s_*u+h_*`$ for the profinite structural speed from subsequential coefficient limits. In the sparse coordinates $`y,a`$ use the sequences

```math
F_i(y,a)=\sum_{w\in W_i}1_{I_i}(w y)
1_{\{wa\in\widehat{\mathbb Z}\}}R_w(wa)
  \qquad (i=1,2), \tag{10}
```

in measure $`dy\,da/N`$ with additive Haar on the finite adèles. Here $`I_i`$ is the fixed interval of position $`i`$ and $`R_w`$ is the election in $`W`$. Include sublists, fixed residue restrictions, the reduced lists below and fixed affine copies in the Gram extraction. All operations are for fixed primes or finite blocks before taking the limit in $`N`$. The countably many extractions may be made together.

Denote by $`f_i`$ the vector given by (10) times the common vertical factor
$`1_J(z)1_{m\widehat{\mathbb Z}}(\ell)`$. Then

```math
\langle C f_1,f_2\rangle=\Delta, \tag{11}
```

the discrepancy for these two sublists. Indeed the form integrates the centered product of the sparse counts with their common-center count subtracted, against the sum of the centered structural bits in the designated window. The centering of the bits in its definition is by the one-column mean given the ordinary data. In this integral we may use the centering given $`\mathcal Z`$ as in [the averaging estimate](average.md#1-statement). In fact the conditional mean of the expression in the sparse counts is zero given $`\mathcal Z`$, by [the affine covariance theorem](../slope-colors/affine.md#1-statement). The same substitution works for any of the other integral tests used below. For (11), the terms with just one sparse factor give zero by [the one-line conditional mean](../free-colors/README.md#1-substitution-lemma), leaving exactly the discrepancy.

The operator $`C`$ commutes with the base multipliers and the unitary pullbacks

```math
(y,a,z,\ell)\longmapsto(qy,qa+b,qz,q\ell+v b),
  \qquad q\in\mathbb Q_{>0},\quad b\in\mathbb A_f. \tag{12}
```

For $`p\in\mathcal B`$ let $`E_p`$ be the orthogonal projection averaging the shifts with $`q=1`$ and $`b`$ uniform on $`p^{-e_p-1}\mathbb Z_p`$ at $`p`$, zero elsewhere. These preserve the vertical factor of $`f_i`$ by (9), since $`p^{k_p}\mid v`$. Let $`U_{1/p}`$ denote (12) with $`q=1/p,b=0`$. Consequently

```math
\langle C E_p f_1,f_2\rangle
  =\langle C U_{1/p}E_p f_1,\ U_{1/p}E_p f_2\rangle. \tag{13}
```

## 2. Two widths

On side $`i`$ put $`F_{i,p}`$ equal to (10) with interval $`p I_i`$. Define $`H_{i,p}`$ by using the high labels in $`W_i`$ divided by $`p`$, interval $`I_i`$ on these reduced speeds, and the election within

```math
W(p)=\{w/p:w\in W,\ \nu_p(w)\ge e_p+1\}.
```

The reduced lists are sparse by scaling and the tested mass on them is $`O(1/p)`$ by (9). Put $`V_p=1_{pJ}(z)1_{mp\widehat{\mathbb Z}}(\ell)`$. We claim

```math
U_{1/p}E_p f_i
  = V_p(p^{-1} F_{i,p}+H_{i,p})+O_{L^2}(1/p).
\tag{14}
```

Each term on the right has norm $`O(1/\sqrt p)`$ or less, since $`V_p`$ has bounded norm.

To verify (14) work on the sequences, writing $`a'_p=p^{e_p}a_p`$ for the local coordinate. Thus $`E_p`$ averages over translates by $`p^{-1}\mathbb Z_p`$ in $`a'_p`$ with the vertical indicator unchanged. We use the original Haar measure in $`a_p`$. Equivalently use Haar in $`a'_p`$ with the unitary multiplier $`p^{e_p/2}`$ on the functions. The averages on our generators use finitely many residues by the open stabilizers, so the computation passes through the limiting Gram identities. The unit rotations away from $`p`$ preserve all the local factors there. Under $`U_{1/p}`$ the vertical factor becomes $`V_p`$.

For $`\nu_p(w)\le e_p`$ the local support is in the integral ball of $`a'_p`$. Let $`P_{0,p}`$ project onto its constant indicator, with other variables fixed. Thus on this part $`F`$ of (10), the operation $`U_{1/p}E_p`$ gives

```math
p^{-1}V_p (P_{0,p} F)(y/p,a).
```

Indeed averaging a function on the integral ball over the larger ball gives its integral times $`p^{-1}`$ on the larger ball. The dilation restores the initial support. We have

```math
\|P_{0,p} F-F_i\|\ll 1/\sqrt p \tag{15}
```

in upper limit. Labels below or above $`e_p`$ cost this by (9) and the [elected norm bound](../marked-annuli/incidence.md#2-an-abstract-hilbert-space). At equality the test is constant on units of $`a'_p`$ by the denominator form of the election. If $`e_p>0`$, omit numerators divisible by $`p`$ at cost $`O(1/\sqrt p)`$. The constant unit indicator then has relative distance $`1/\sqrt p`$ from its projection to the integral ball. If $`e_p=0`$ this test is already constant there. This proves (15). Since enlarging the real error by $`p`$ multiplies the norm by $`\sqrt p`$, (15) gives the first term of (14) up to the indicated error.

For the high labels omit numerators divisible by $`p`$ at norm cost $`O(1/p)`$ by their mass $`O(1/p)`$. For a label with $`\nu_p(w)=e_p+j`$, $`j\ge1`$, the local test now uses the shell $`\nu_p(a'_p)=-j`$, constant there. The other factors include the competition only from labels of valuation at least $`e_p+j`$. For $`j=1`$ the projection averages the shell indicator to
$`(1-1/p)1_{p^{-1}\mathbb Z_p}(a'_p)`$. After dividing the argument by $`p`$ this gives exactly the test on the reduced speed with factor $`1-1/p`$. Indeed the reduced candidate has exponent $`e_p`$, the smallest exponent allowed in $`W(p)`$, so all local availability tests of competitors there are automatic. At other places the tests are unchanged. This is also the [reduced election calculation](../marked-annuli/realization.md#2-realizing-a-change-of-annulus).

For $`j>1`$ averaging fixes the shell, and the dilation gives the shell of index $`j-1`$. This is the reduced test on $`W(p)`$ with the additional unit numerator condition. The competitors at that center require exponent at least $`e_p+j-1`$ after reduction, the same original test. Restoring the omitted reduced numerators in this case costs $`O(1/p)`$ in norm, again by the mass bound. Removing the factor $`1-1/p`$ at $`j=1`$ costs even less. This proves (14).

## 3. The upper estimate

In (13) the total pairing error from (14) is $`O(p^{-3/2})`$. With both reduced lists the pairing costs $`O(1/p^2)`$ by [the physical bound (16)](../marked-annuli/incidence.md#4-a-size-bound-in-the-original-variables), using the bounded integral of $`V_p`$. In the other three pairings use the count interpretation of §1, denoting the sparse counts by the same letters as the tests. We can omit the common-center subtraction by [the common-center lemma](shared.md), since the centered bit has conditional mean zero given $`\mathcal Z`$. Thus the three terms are precisely of the forms

```math
p^{-2}\mathbb E[R_p B_{F_{1,p}}B_{F_{2,p}}],
  \qquad p^{-1}\mathbb E[R_p B_{H_{i,p}}B_{F_{j,p}}]
  \quad(i\ne j).
```

For clarity, all identities of count integrals here can first be taken with the ordinary structural count capped. The unmarked conditional means and second moments give integrability after exhaustion for each fixed window.

By (4) the absolute values sum to $`O(P^{-\gamma})`$ on any dyadic block $`[P,2P)`$ in use. Together with the summable errors this gives

```math
\sum_{p\in\mathcal B}
|\langle C E_p f_1,f_2\rangle|<\infty. \tag{16}
```
