# A growth threshold for modular fractions and sparse speed lists

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

For speed lists of a common polynomial scale and small pair gcds, we obtain a fixed lower bound on the probability that all runners miss their arcs at a uniform time. The additive energy assumption only requires a vanishing ratio to the cube of the size parameter. The result includes the common-start arcs and leaves the unrestricted Lonely Runner problem open.

Write $`[u]`$ for a uniform limiting exponent $`\lim\log_N|u|`$ as $`N\to\infty`$ and call a bound $`N^{o(1)}`$ subpower. A set $`Z`$ in an additive group has **small additive growth** here if

```math
|k(Z\cup(-Z)\cup\{0\})|\le N^{1+o(1)}
  \qquad(k\ge1\text{ fixed}),
```

where $`kA`$ denotes the set of sums of $`k`$ elements, repetitions allowed. We require the bound uniformly over all sets when using this condition on families.

## 1. Modular fractions

**Theorem 1.** Let $`[M]=\mu\ge2.694`$, with $`M`$ positive integral and $`\mu`$ fixed and finite. Let $`\Omega\subset\mathbb Z/M\mathbb Z`$ consist of $`N^{\alpha+o(1)}`$ residues, $`0.952\le\alpha\le1`$. Suppose each has a representation $`A/C`$ by integers with

```math
|A|\le N^{\alpha+o(1)},\qquad C=N^{\alpha+o(1)},\qquad
(A,C)=(C,M)=1
```

using each denominator at most subpower many times. Parentheses denote gcd. Then $`\Omega`$ cannot have small additive growth.

In fact there can be no $`Z`$ of size $`N^{1+o(1)}`$ with $`|\Omega-Z|\le N^{1+o(1)}`$.

## 2. Weighted triples

Use [the weighted triple hypotheses](../three-omissions/README.md#1-weighted-triples). To recall them, on ordered triples of distinct labels from three lists of at most $`N`$ distinct polynomially bounded positive integers each, use a chosen primitive relation

```math
\begin{gathered}
ax+by+cz=0,\quad abc\ne0,\qquad h=\max(|a|,|b|,|c|),\\
G=(x,y,z),\qquad D=\max(x,y,z)/G,\qquad 0\le w(x,y,z)\le 1/h.
\end{gathered}
```

On the weighted family require the following uniformly.

* $`N^\lambda\le h\le N^{1+o(1)}`$ for fixed $`\lambda>0`$, with each absolute coefficient $`hN^{o(1)}`$.
* The two largest speeds have ratio at most $`N^{o(1)}`$ and every pair gcd is $`G N^{o(1)}`$.
* At every fixed $`x,y`$ and positive integer $`n`$, $`\sum_{z:\ n\mid c}w(x,y,z)\le N^{o(1)}/n`$, and likewise in both other positions.

**Theorem 2.** If any one list lies in a union of $`N^{o(1)}`$ sets of small additive growth, then for some $`\eta>0`$ eventually

```math
\sum_{D\ge N^{2.694-\eta}} w\le N^{2-\eta}.
```

## 3. Application to uncovered measure

Use at most $`N`$ distinct positive integer speeds $`V`$. For fixed finite $`\mu\ge2.694`$ suppose, after dividing by a common integer if desired,

```math
v=N^{\mu+o(1)},\qquad
(v,v')\le N^{o(1)}\quad (v,v'\in V,\ v\ne v')
```

uniformly. Suppose also that the ordered additive energy satisfies

```math
E(V)=\#\{a+b=c+d:\ a,b,c,d\in V\}=o(N^3).
```

**Theorem 3.** For each $`v\in V`$ take an arc $`A_v`$ inside $`[-K/N,K/N]`$ modulo one, for fixed $`K>0`$. If their lengths total at most two then for uniform $`t`$ modulo one

```math
\liminf_{N\to\infty}\Pr(vt\notin A_v\text{ for all }v\in V)
  >5\cdot10^{-17}.
```

This includes $`A_v=[-1/N,1/N]`$. The common division is immaterial by invariance of uniform time under multiplication by an integer.

## 4. Proof guide and finite checks

1. [Packing with squares](packing.md) counts tuples admitting rational matrix representations with small primitive minors. It uses the bound on representations of an integer as a sum of two squares to recover a power saving even on a proper span.
2. [The weighted determinant](jets.md) uses two costs on differential directions. This gives a local test involving two short dependencies at once.
3. [Recovery on row subsets](rows.md) uses these tests at successive primes, allowing consecutive and nonconsecutive supports. [The comparison](comparison.md) proves Theorem 1.
4. [Weighted triples](weights.md) proves Theorem 2 and records the consequence for critical shorter relations.
5. [Application to energy](application.md) uses Theorem 2 in mixed moments and on central levels. Discarding one small group in a sequence of removals proves Theorem 3.

Run these [packing](check_packing.py) and [section](check_sections.py) checks using Python 3.10 or newer, with assertions enabled.

```sh
python3 -IB check_packing.py
python3 -IB check_sections.py
```

The first checks determinant bounds, lattice sections and propagation of supports in small cases. The second uses the [rational volume routine](../ordered-slots/check_volume.py) to calculate two limiting means and checks all the numerical comparisons in the schedule. The asymptotic proofs are separate from these computations.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
