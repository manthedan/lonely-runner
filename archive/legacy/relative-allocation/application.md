# The affine action on conditional counts

[Statement](README.md)

## 1. An incidence with rational vertical coordinates

First use an exact partition meeting the hypotheses. Fix a layer $`k`$ in the primary presentation. Keep its original horizontal index $`j`$ and enlarge the vertical numerator $`n`$ to range over rational numbers. Use weighted incidence in bounded windows of

```math
x=Bj,\qquad z=N((s_N j+h_N^\top k)t-n).
```

Write $`u,l`$ for the finite coordinates of $`j,n`$ respectively. It suffices to use a countable exhaustion by $`n\in D^{-1}\mathbb Z`$ at fixed $`D`$, bounded position boxes away from the origin, and fixed congruences. On this incidence the measure of the ordinary variables displayed here and $`\omega`$ is

```math
dx\,du\,dz\,dl\,d\omega,
  \quad u\in\widehat{\mathbb Z}^{\,d},\quad l\in\mathbb A_f. \tag{3}
```

In fact at $`D=1`$ this is integral incidence on all columns, from the [linear and offset formulas](../pair-incidence/fiber.md), together with independence of the other factors. At general $`D`$ replace time by $`Dt`$ and numerator by $`Dn`$ in the primary incidence. This scales $`z`$ by $`D`$ and $`l`$ by $`D`$ with reciprocal volume factors. The claims at fixed levels follow also by taking rational columns in the ordinary principal levels. The zero column at layer zero is omitted throughout. The other observations have law $`d\omega`$ after the time change, since it acts by an invertible change on the full system of levels and preserves their probability law. We use local chart exhaustion as in [the integrated incidence argument](../escaping-fiber/proof.md#3-testing-the-remaining-variables).

Keep a horizontal mark $`0\le r_N(j)\le1`$, written $`r`$ in a joint limit. Dilation and shift $`t\mapsto q t+b`$ for fixed positive rational $`q`$ and rational $`b`$ preserve $`x,u,r`$. They send $`(z,l,\omega)`$ to

```math
(qz,ql+v b,\Lambda_{q,b}\omega),\qquad v=su+h^\top k, \tag{4}
```

where $`s,h`$ are profinite limits of $`s_N,h_N`$. Use a common extraction for the changes of time and their compositions. These actions preserve the limiting joint incidence when the other count variables are changed by substitution of time. Indeed the numerator changes bijectively to $`qn+(s_N j+h_N^\top k)b`$, preserving the original horizontal index. A fixed denominator and bounded source or target error use only fixed enlarged windows and denominators on the other side. The periods of all tests of a fixed finite system divide a fixed integer for large $`N`$, as the physical polynomial evaluations ignore vertical coordinates. Thus passing between uniform time modulo $`N!`$ and its image does not affect any of these laws. With all levels the inverse operations are the inverse substitutions. For the action on the other frames and coefficients see [Channels §1](channels.md#1-the-representation).

## 2. The affine conditional Gram formula

Use all centered counts $`X_I(qt+b)-m_I`$ at fixed rational dilations and shifts. By [Slope colors, Theorem 3](../slope-colors/affine.md#1-statement), given the ordinary and polynomial observations their conditional means vanish and their conditional Gram entries are exactly the limiting unconditional contributions of common centers. This statement holds also on (3). In fact the enlarged rational incidence is read on ordinary levels and one may condition first on the full ordinary and coefficient data, then integrate out the unused primary variables. No mark $`r`$ is used in this claim.

For each group take the type and interval parameters of [Bounded groups §3](../dilation-groups/groups.md#3-realizing-the-covariance-by-radial-functions) together with the profinite value of $`b_c`$. Use a limiting measure giving mass $`1/N`$ per group before taking limits, and denote the last parameter by $`\beta`$. Use its full parameter space as the $`L^2`$ multiplicity $`\mathcal V`$. With $`A`$ the multiplier set at the given parameter, put

```math
f^I(y,a)=\sum_{h\in A}1_{\{hy\in I_h\}}
1_{\{ha\in\widehat{\mathbb Z}\}}
\prod_{\substack{h'\in A\\h'<h}}
(1-1_{\{h'a\in\widehat{\mathbb Z}\}}).
```

The interval $`I_h`$ here is the parameter at multiplier $`h`$. The conditional Gram matrix is that of the vectors

```math
f^I(q y,q a+\beta b). \tag{5}
```

To verify this, clear the fixed dilation denominators in the time variable, obtaining integer dilations $`j_1,j_2`$. For a common center of two copies with labels $`w,w'`$ in different groups,

```math
j_2(n/w-b)-j_1(n'/w'-b')=0.
```

For $`w>w'`$ this places $`D j_2 n`$ in the exceptional set for $`w`$ in [Bounded groups (1)](../dilation-groups/groups.md#1-statement) with any fixed common denominator $`D`$ of $`b,b'`$. The inverse-image proportion costs at most $`D j_2`$ times its original value. Thus the affected winners have negligible total mass since every winning hit has at most one common-center partner in the other copy. The reverse order uses $`D j_1`$. Changes to elections within groups cost negligible mass by the same hypothesis.

Within a group the finite constraints in the inner product of (5), at integer dilations, are unions of cosets modulo $`\widehat{\mathbb Z}`$. Their volume counts the allowed rational centers modulo one in the variable $`b_c t`$, by $`\mathbb A_f/\widehat{\mathbb Z}=\mathbb Q/\mathbb Z`$. The real integral is the intersection length in error units at speed $`b_c`$, giving the desired contribution after division by $`N`$. These inner products pass to the parameter limit by continuity of real intersection lengths and finite precision of the congruences. The common denominator used to clear dilations disappears by the unitary dilation on $`dy\,da`$. This proves (5).

By assumption (1) of the statement, $`\beta_p`$ is a unit almost surely at every prime above a fixed cutoff, all at once by countability. On these primes substitute $`a_p=\beta_p a'_p`$. This preserves Haar, commutes with all dilations and transforms the finite shifts on those primes to ordinary addition of $`b_p`$.

## 3. The covariance operator

On the closed span of (5) the conditional isometry onto the centered counts follows from the Gram identity. Write $`B_f`$ for the random variable associated to a vector $`f`$. For almost every $`\eta=(x,u,z,l,\omega)`$ form the bounded operator of norm at most one

```math
\langle C_\eta f,g\rangle
  =\mathbb E[r B_f\overline{B_g}\mid\eta].
```

Its measurability and boundedness follow by working first on the countable rational complex span and using conditional Cauchy–Schwarz. Extend by zero on the orthogonal complement. The full affine action on sparse vectors preserves both spaces since the family (5) includes all rational substitutions.

Fix almost any $`x,u`$ and act by multiplication by $`C_\eta`$ on the remaining coordinates with values in the sparse Hilbert space. By (4), the marked joint law is invariant under substitution of rationally changed times, and the variables $`B_f`$ transform by the matching substitutions in (5). In particular the field operator commutes with the simultaneous pullbacks. This uses the same conditional probability argument as [Marked fiber §2](../marked-fiber/proof.md#2-the-operator). Strong continuity in finite shifts extends the commutation to all $`b\in\mathbb A_f`$. Indeed for the sparse coordinate this is ordinary translation by $`\beta b`$, continuous by dominated convergence in the multiplicity variable, and the base changes are continuous as in Channels §1. After the unit substitutions above we have precisely (1) of Channels for shifts supported above the cutoff. Multiplication by functions of $`l`$ commutes with the field operator by construction.

By the separation lemma the field operator preserves sections independent of $`\omega`$. Testing on a countable dense family of sparse vectors with bounded base cutoffs gives independence of $`\omega`$ for its scalar matrix entries, almost surely. In particular

```math
\mathbb E[r(X_I-m_I)(X_J-m_J)\mid\eta]
```

depends only on $`x,u,z,l`$.

## 4. The mixed identity

Return to integral vertical coordinates. The [single-column color law](../pair-incidence/README.md#2-conditional-independence) and [the sparse first moment](../relative-colors/README.md#3-sparse-moments) show that $`\mathbb E[r\mid\eta]`$ and $`\mathbb E[r X_I\mid\eta]`$ are also independent of $`\omega`$. Indeed condition first on all frame and coefficient data. The conditional color law on the column uses only the primary presentation, and the first moment with this one color factors. A nonprimitive column uses a color on its primitive line. The unused primary data have conditional law independent of $`\omega`$ by the product law across presentations. The same holds for $`J`$ and $`I\cap J`$. Subtracting the common diagonal therefore gives independence of $`\omega`$ for $`\mathbb E[rY_{I,J}\mid\eta]`$.

Integrate at first over fixed primary boxes, with a deterministic horizontal selection and fixed error interval, allowing a condition $`m\mid n`$. The independence just proved shows that the conditional expectation of $`Y_{I,J}T_f`$ given $`\omega`$ is its unconditional value. By [Relative grid §3, item 4](../relative-grid/README.md#3-application-to-almost-covers) the latter equals $`m_I m_J\mathbb E T_f`$. Finite step approximation gives bounded weights and varying intervals. Use upper and lower meshes on the deterministic endpoints. Their excess raw length has expectation $`O(\text{mesh})`$, and the mixed bound for the excess is the same mean times $`m_I m_J`$. The full raw bounding windows times $`1+Y_{I,J}`$ are integrable in the limit by the unmarked conditional moments. This also allows exhaustion of all fixed windows.

For an election within the selection, at a center with a smaller positive competitor the latter lies in the full symmetric error window. In the limit these coincidences occur only along rational lines in the extended column coordinates, as in [the election argument](../pair-sparse/products.md#2-reading-products-on-columns). Include all rational ratios of smaller competitors with bounded numerator and denominator first. Their horizontal availability and selection depend only on the original horizontal index and the fixed layers. Their vertical conditions are divisibilities on $`n`$. Finite inclusion-exclusion gives (2) at this stage, and increasing the ratio bound gives the full election by dominated convergence. Keeping arbitrary colors in eligible auxiliary restrictions follows by [Relative colors, Theorem 1](../relative-colors/README.md#1-ordinary-and-colored-observations), because the conditional distribution of those colors uses only $`\omega`$.

Finally for the approximation version a removed list of size $`\epsilon N`$ has internal winning count in the full sparse error window of conditional second moment $`O_K(\epsilon)`$, given all frame and coefficient data. A changed center in any sparse count is witnessed there by an original winner from the removed list. Thus the $`X`$ errors are $`O_K(\sqrt\epsilon)`$ in conditional $`L^2`$ and the $`Y`$ errors are $`O_K(\sqrt\epsilon)`$ in conditional $`L^1`$ by Cauchy–Schwarz, as in [the bounded-group approximation](../marked-fiber/proof.md#4-groups-after-small-deletions). The primary full window majorizes the extra count and is ordinary with bounded mean, so integration against it and any bounded conditioning test retains an $`O(\sqrt\epsilon)`$ error. Sending $`\epsilon`$ to zero proves the theorem.
