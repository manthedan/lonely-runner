# Identifying the residual covariance

[Main results and proof index](README.md)

## 1. Removing the other frame variables

Use the [primitive incidence construction](../marked-fiber/incidence.md), with [the extended construction](../marked-fiber/extended.md) for arbitrary layers and polynomial data. We recall the precise inputs. A marked column has physical position $`(x,z)`$, with

```math
x=B j,\qquad z=N(vt-n),\qquad
v=s_N j+h_N^T k,
```

finite original coordinates $`(u,l)`$ recording $`j,n`$, and fixed layer $`k`$. In addition to the ordinary observations and column, denoted together by $`\omega`$, take a horizontal mark $`0\le r\le1`$. It suffices to use continuous functions of any prescribed compact-valued mark. Sum over primitive columns at this layer and integrate in the joint limiting law. We may use a common extraction with all columns marked in local charts and the countably many rational copies of the counts. The ordinary incidence has base measure

```math
dx\,dz\,du\,dl\ 1_{\{(u,l,k)\ {\mathrm{primitive}}\}},
```

where the finite factors are integral Haar. In particular $`x,z`$ are nonzero almost everywhere. The polynomial observations on the marked line, denoted by $`\xi`$, are included in $`\omega`$ and have their independent coefficient law at fixed positions.

Set $`v_*=su+h^Tk`$ and let $`P`$ be the primes where $`v_*`$ is a unit, omitting also the prime divisors of the content of $`k`$ when $`k\ne0`$. By (1) of [the statement](README.md#1-statement), the excluded primes have finite reciprocal sum almost surely. Set $`\tau_p=l_p/(v_*)_p`$ on $`P`$ and zero elsewhere. The recentered rational time action preserves the joint incidence with measure multiplied by $`1/|z|`$. At $`\rho\in G_P`$ it preserves $`r,x,u,\xi`$, scales $`z`$ by $`\rho`$, keeps $`l_p`$ on $`P`$ fixed and multiplies $`l_p`$ by $`\rho`$ off $`P`$.

Fix $`x,u,\xi`$, the coordinates $`l_p`$ on $`P`$ and the valuations of $`l_p`$ off $`P`$. The action on the remaining base is the shift on $`z`$ and rotation of off-$`P`$ units in [the spectral lemma](spectrum.md). The remaining ordinary variables constitute the frame fiber. On almost every such disintegration take

```math
\mathcal K=\overline{\operatorname{span}}\{U_q f^A:
q\in G_P,\ A=I,J,I\cap J\}
```

in [the group space](groups.md). This is reducing. By [the Gram calculation](groups.md#3-rational-copies), the conditional isometry $`f\mapsto B_f`$ given $`\omega`$ is defined by

```math
B_{U_q f^A}=X_A(q(t-\tau))-m_A.
```

The recentering uses an integer representative at the denominator of $`q`$. Thus, exactly as in [the covariance construction](../marked-fiber/proof.md#2-the-operator), there is a field of self-adjoint contractions

```math
\langle C_\omega f,g\rangle
  =\mathbb E[(r-\mathbb E[r\mid\omega]) B_f\overline{B_g}
\mid\omega].
```

The multiplication operator on square-integrable sections with values in $`\mathcal K`$ commutes with each $`F(\omega)\mapsto U_q F(\mathcal T_q\omega)`$, where $`\mathcal T_q`$ is the indicated recentered action.

The subspace of sections constant on the frame fiber has singular spectral type by [the spectral lemma](spectrum.md). For each of the dense centered frame tests in [the linear and shear estimate](../marked-fiber/hecke.md) and [the offset and polynomial estimates](../marked-fiber/extended.md#2-free-offsets), omit finitely many further primes for its level. On that subgroup the tensor test has absolutely continuous spectrum by [§3 of the spectral argument](spectrum.md#3-decay-for-the-tensor-test). This uses a compact log-error support on the marker and first the dense tensors in the ambient group space, then closure as in the cited covariance construction. The constant subspace remains singular on every such subgroup. Thus $`C`$ preserves it. Moreover on that subspace $`C`$ commutes with every off-$`P`$ unit rotation by the character assertion of the lemma. Testing on a countable dense set of constant vectors with compact log-error cutoffs shows that $`C_\omega`$ is independent of the frame fiber and off-$`P`$ units.

## 2. The vertical coordinates

By [the marked first moment](../pair-sparse/README.md#1-statement), with a dummy second column if necessary as in [its application](../marked-fiber/extended.md#4-applying-the-argument), we have

```math
\begin{aligned}
  a(\omega)&=\langle C_\omega f^I,f^J\rangle\\
  &=\mathbb E[r(Y_{I,J}-m_I m_J)\mid\omega].
\end{aligned} \tag{10}
```

Indeed the centered first moments and the diagonal from $`I\cap J`$ contribute zero to the covariance, and the unmarked conditional pair mean is $`m_I m_J`$. Thus $`a`$ is bounded by $`m_I m_J`$ and is a function of $`x,z,u,\xi`$, the $`l_p`$ on $`P`$, and the off-$`P`$ valuations.

Use also the integer time changes $`t\mapsto t+n_0`$, $`n_0\in\mathbb Z`$. They preserve $`Y_{I,J}`$ and the horizontal mark. They preserve the marked column position, horizontal data and line coefficients, and send $`l`$ to $`l+n_0v_*`$. These ordinary changes are invertible, preserving the primitive incidence. Indeed at each finite level they act by the corresponding integral shear on original indices, with the same horizontal polynomial and the same real positions.

By (10) the function is invariant under all these translations. At fixed $`x,z,u,\xi`$ this extends to translations by $`v_*\widehat{\mathbb Z}`$ in the vertical variable by CRT and strong continuity on integral Haar. One can extend by zero outside the primitive set, which is invariant since $`v_*`$ is divisible by every prime dividing all of $`u,k`$. In particular one can translate the coordinates on $`P`$ arbitrarily, leaving the other coordinates unchanged. Therefore $`a`$ is measurable just in

```math
x,z,u,\xi,\quad (1_{\{m\mid l\}})_{m\ge1}. \tag{11}
```

## 3. Testing the remaining variables

We show that (10) integrates to zero against every bounded local test of (11), now in the original incidence measure. We first allow all nonzero columns at the specified layer. Use bounded position boxes with null boundary, horizontal weights (including $`r`$) and one vertical condition $`m\mid n`$. Horizontal weights may include tests of original finite horizontal coordinates and continuous tests of the coefficient observation on this column's line. Indeed each line restriction at a fixed level is a function of the original horizontal index and layer alone, by substitution of the column in the polynomial ignoring the physical vertical coordinate. On an integral column this operation respects the level periods, including for nonprimitive columns.

For indicator horizontal weights this is exactly a mixed moment with one arbitrary selection. In fact put $`t=mt'`$. The sparse counts become the same winning counts on $`mW`$ at $`t'`$, since dilation of the whole list preserves the comparisons of centers at each numerator. The marked raw count at $`v`$ with $`m\mid n`$ becomes a raw count at $`v`$ with its error interval divided by $`m`$,

```math
N(vt-n)=mN(vt'-n/m).
```

The time $`t'`$ still projects to uniform measure modulo one. The energy and pair heights on $`mW`$ are unchanged. For negative marker speeds negate the indices and error interval on that part to use positive speeds. Split by sign, so within each part the selection is a list of distinct positive labels by absence of bounded relations. [The single-selection theorem](../level-pairs/README.md#1-statements) gives the claimed factorization in the joint limit, with [the threshold of the statement](README.md#1-statement).

Here are the passage details. Extend horizontal marks to all columns by the same functions of the original index, making any needed common extraction. The raw sums with vertical congruence tests converge on compact frame charts where only finitely many columns occur. Exhaustion identifies their joint limiting law with the counts used in the single-selection theorem. The means pass by the same theorem or by the full-window incidence formula and horizontal Riemann sums for the unweighted bound. More explicitly, the full box raw counts have limiting expected size equal to the limit of their means by the affine or linear Siegel formula. This gives uniform integrability of subcounts and identifies the means. Bounded horizontal weights follow by finite step approximation and a common further extraction. In the limiting law, the full raw box count multiplied by $`1+Y_{I,J}`$ is integrable by the unmarked conditional pair identity. This controls all approximation errors. No passage of finite third moments is needed.

Finite Boolean combinations of vertical divisibilities follow by inclusion-exclusion and least common multiples. Impose primitive content of $`(u,l,k)`$ first at finitely many primes by such tests combined with horizontal congruences, then at all primes by dominated convergence with the same integrable bound. Thus (10) integrates to zero against the generating tests of (11) on primitive incidence. Measure determination gives $`a=0`$ almost everywhere. This proves (3) by ordinary chart exhaustion and continuous tests of the arbitrary mark.
