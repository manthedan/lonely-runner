# A rank reduction for the conditional sparse pair formula

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We show that a failure of the conditional sparse pair formula must already occur for a linear lattice whose speed coefficients, after removing their common divisor, are polynomially bounded. This applies even when the sparse speeds lie inside polynomial enlargements of the progression. The proof passes from a circle to a torus with one coordinate for each rational direction surviving all polynomial-size relations.

## 1. The result

Use [the setting and notation for sparse pairs](../slope-exterior/README.md#1-conditional-pairs). In particular $`W_N`$ has at most $`N`$ distinct positive integer speeds and additive energy $`o(N^3)`$. Keep the least speed at each center, possibly using a containing list, and preserve this election on sublists. Let $`Y_{I,J}`$ be the limiting count of ordered winning pairs at different centers with scaled errors in the respective bounded intervals, which may depend on the label. Write $`m_I,m_J`$ for the limiting single means and $`Z`$ for the joint ordinary lattice observations, allowing offsets, levels and countably many factors.

For a single factor write

```math
L_N(t)=\{(B j,N((b j)t+n)):j\in\mathbb Z^d,\ n\in\mathbb Z\},
  \qquad b=aB\in\mathbb Z^{1\times d},\qquad \gamma=\gcd(b).
```

Take the gcd positive. For a rational number $`x`$ let $`H(x)`$ be the larger of the absolute numerator and the positive denominator in lowest terms.

**Theorem.** If

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J \tag{1}
```

fails, then on a subsequence there are a single factor, constants $`C,D`$ and a scale $`M\ge\|a\|`$ such that

```math
\|b/\gamma\|\le N^D,\qquad
H(v/\gamma)\le N^D\quad(v\in V_N). \tag{2}
```

Here $`V_N`$ is a sublist of $`W_N\cap[M/C,CM]`$ of positive limiting winning mean at radius $`1/N`$. Formula (1) fails on $`V_N`$ for the two common intervals $`[-1,1]`$, given the limiting linear lattice of this factor at level one.

In particular (1) holds if in each factor $`\|b/\gamma\|`$ grows faster than every fixed power of $`N`$. When the common divisor is itself polynomially bounded, (2) reduces the problem to a polynomially bounded sublist with its original election. The statement imposes no size restriction on the labels outside the sublist.

For example, take $`d=2`$, $`B=N^{-1/2}\operatorname{Id}`$, $`Q=2^{N^2}`$ and

```math
b=(Q,Q^2+1),\qquad
W_N=\{\lfloor\sqrt N\rfloor(Q^2+1)+(iN^3+i^2)Q:1\le i\le N\}.
```

The coefficients are primitive and the shortest nonzero integral relation has length at least $`Q`$. The speeds are comparable to $`\|a\|`$ and all lie in the [polynomial enlargement](../slope-exterior/README.md#1-conditional-pairs). Their energy is at most $`2N^2`$ for large $`N`$ since a two-sum fixes both the sum of the indices and the sum of their squares. Formula (1) follows with no bound on the growth of $`Q`$ needed beyond growth faster than every power of $`N`$.

## 2. Proof

Apply [the enlargement theorem](../slope-exterior/README.md#1-conditional-pairs). It supplies one factor and a sublist $`V_N`$ in the indicated range on which (1) fails as stated. Every label has $`v=b x_v`$ for a rational column $`x_v`$ of polynomial height. If $`\|b/\gamma\|`$ is bounded by a power on any subsequence, the same holds for $`H(v/\gamma)`$ uniformly there, by taking a common denominator in this fixed dimension. Hence it suffices to exclude the case of superpolynomial $`\|b/\gamma\|`$.

At level one all tests in time have period one. Use $`Y_p`$ for the ordered pairs of winners on $`V_N`$ with errors at most $`1/p`$ in absolute value after scaling by $`N`$. We claim that for each fixed $`p,R\ge1`$,

```math
\limsup_N \mathbb E\left[Y_p\,1_{\{\exists (x,z)\in L_N(t)
  \setminus\{0\}:\ \|x\|\le R,\ |z|\le R/p\}}\right]
  \ll_{R,d} p^{-3}. \tag{3}
```

The [phase torus lift](lift.md) replaces the phases of the lattice and the sparse labels together by integral forms on a torus of dimension at least two. It preserves integrals of $`Y_p`$ against continuous compact lattice tests up to $`o(1)`$. This uses the numerator masks from the original list. On the torus [the narrow witness estimate](witness.md) bounds the integral in (3) by the stated quantity in upper limit. Indeed a lattice vector in the window cannot have horizontal index zero for large $`N`$, since then its vertical coordinate would be a nonzero multiple of $`N`$.

To pass back to (3), restrict the original lattices first to any compact set. Within it the event in (3) is closed by local convergence of bases and discreteness. It lies in the open event given by strict inequalities with $`2R`$ in place of $`R`$. Take a continuous compact test between zero and one equal to one on the compact part of the event and supported in this larger open event. Apply the two estimates to that test. By ordinary Haar convergence the scalar lattices are tight, and the counts $`Y_p`$ are [uniformly integrable](../cluster-pairs/README.md#1-the-theorems) at fixed $`p`$. Thus exhaustion by compacts gives (3). No tightness assumption for the lifted lattices is required.

Now use [the prime argument §§3–4](../cusp-pairs/lift.md#3-a-common-restriction-for-one-product-of-tests) for one linear factor. For a centered test $`F`$ of that lattice it reduces $`\mathbb E Y_1 F(L_N)`$, up to arbitrarily small errors, to a normalized prime average of

```math
p^2\mathbb E D_p T_p F(L_N)
```

with $`0\le D_p\le Y_p`$ the count after restriction and $`\|T_pF\|_\infty\le\|F\|_\infty`$. Outside the bounded witness event the contribution tends to zero on exhausting the window by (5) of that argument. Inside, (3) gives $`O_{R,d,F}(1/p)`$ after the $`N`$ limit. The lower prime cutoff tends to infinity at each fixed $`R`$. Thus the centered integral vanishes in the limit. By [the unconditional pair estimate](../conditional-pairs/moments.md#2-the-one-line-estimate) the limiting mean is the square of the single mean. This proves (1) on the selected sublist for the common interval, a contradiction.

## 3. Finite checks

Run on Python 3.9 or later with assertions enabled.

```sh
python3 -IB check_rank.py
```

[The checker](check_rank.py) tests a quotient of rank two on 729 columns, verifying 3,708 rational relations including 2,626 with nontrivial moving phases. It checks the content bound in 93,248 scalar projections of independent rows and a line count on 166,440 columns with nonzero image. These illustrate the finite steps. The limiting assertions are proved separately.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
