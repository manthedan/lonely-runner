# Matching a divisor across rows of a three-term relation

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

When counting short three-term relations, prescribe a divisor of the coefficient at one label. We prove that the two opposite-row multiplicities at that label still have the same exponent. We also give a bound depending on the size of the prescribed divisor, including when the other two coefficients are only partially specified. The proof uses [the raw harmonic count](../raw-relations/README.md#1-statements) and a refinement of [the key argument](../raw-pairs/keys.md).

## 1. Rows with an additional divisor

Take a list $`V`$ of at most $`N`$ distinct positive integers with

```math
[v]=\mu>2,\qquad (v,w)\le N^{o(1)}
  \quad(v\ne w\in V). \tag{1}
```

Here $`[u]`$ denotes a uniform limit of $`\log_N |u|`$, $`(v,w)`$ denotes the gcd, and $`\mu`$ is fixed and finite. A common factor may first be divided out. A subpower bound means $`N^{o(1)}`$. On distinct labels $`x,y,z\in V`$ consider primitive relations

```math
a x+b y+c z=0,\qquad
a b c\ne0,\qquad [H]=h\in[0,1],\quad
H=\max(|a|,|b|,|c|). \tag{2}
```

Use one sign. Call a family **critical** if it has $`N^{2+h+o(1)}`$ distinct records (2). Call a restriction **full** if it retains this exponent, allowing subsequences.

On each record in a critical family prescribe a positive divisor $`T\mid a`$. We call this the mark. The choice is arbitrary and may depend on the whole record. Consider the two marked rows

```math
(x,y,c,T),\qquad (x,z,b,T).
```

The degree of a row counts its distinct completing labels.

**Theorem 1.** Suppose every occupied row of the first kind has degree $`N^{w+o(1)}`$ and every occupied row of the second kind has degree $`N^{w'+o(1)}`$. Then $`w=w'`$.

This requires no additive energy hypothesis. A full restriction with uniform degree exponents is always available for finitely many row types, as detailed in [the proof](symmetry.md#1-preparation).

**Theorem 2.** Suppose in addition

```math
\mu>5/2,\qquad E(V)\le N^{3-\kappa}\quad (\kappa>0),
  \qquad A=(\mu-1)/2, \tag{3}
```

where $`E(V)`$ counts ordered solutions of $`x_1+x_2=x_3+x_4`$ in $`V`$. For fixed $`\pi<A`$ suppose every prime factor of $`T`$ is at most $`N^\pi`$, and $`[T]=\tau`$. Then

```math
w\le \max(0,h-A-\tau). \tag{4}
```

The bound also holds for the degree exponent of the row $`(x,y,b,T)`$, using a coefficient on the observed pair in place of the opposite coefficient.

In particular let $`r`$ be the common degree exponent with the divisor forgotten. On at least one row $`(x,y,c)`$ there are at least

```math
N^{r-\max(0,h-A-\tau)-o(1)}
```

distinct marks, whenever this exponent is positive. If $`r=h-A`$ and $`0\le\tau\le r`$, one obtains the full exponent $`\tau`$ of choices.

## 2. Partial specification of the other coefficients

Choose positive divisors $`U\mid b`$ and $`W\mid c`$ and put $`t=[UW]`$. Assume

```math
0\le t\le h,\qquad 2h-t<\mu-1. \tag{5}
```

Use one choice of the three divisors $`U,W,T`$ at each record. Consider the settings

```math
(x,y,U,W,T). \tag{6}
```

**Theorem 3.** Under (3) and the mark assumptions of Theorem 2, if each occupied setting has degree $`N^{w+o(1)}`$, then

```math
w\le \max(h-t,h-A-\tau). \tag{7}
```

In particular (4) holds at all splits of exponent $`t=h`$ between the two coefficients.

**Theorem 4.** Under (1) and (2) alone, on any critical family with $`t=h`$, consider also the complementary settings

```math
(x,z,|c|/W,|b|/U,T). \tag{8}
```

If the two degree exponents in (6) and (8) are uniform they agree. Thus the symmetry of Theorem 1 also holds with $`(x,y,b,T)`$ and $`(x,z,c,T)`$, or with an arbitrary split.

For example, prescribe $`T`$ of exponent $`h-A`$ satisfying the stated prime condition. Dropping factors of combined size $`N^{d+o(1)}`$ from a setting with $`t=h`$ gives degree at most $`N^{d+o(1)}`$ in the sense of (7), provided $`d<\mu-1-h`$.

These assertions have power-saving formulations. For example, with the ranges and hypotheses of Theorem 3 and any fixed $`\epsilon>0`$, the number of primitive records satisfying (2) and admitting a setting (6) of degree at least

```math
N^{\max(h-t,h-A-\tau)+\epsilon}
```

is at most $`N^{2+h-\xi}`$ for some $`\xi>0`$ along the sequence. Here one may count **all** allowed marks and divisors in computing the degrees, with prescribed uniform exponent tolerances tending to zero. This follows by [regularization](symmetry.md#1-preparation). Likewise one may take either marked row in Theorem 2.

## 3. Mechanism

1. [Symmetry](symmetry.md) projects two completions of a single marked row. The projected equation recovers the mark up to a subpower number of choices because the mark divides a nonzero coefficient after a subpower correction. This gives Theorems 1 and 4.
2. [Matching residues](keys.md) uses a modulus enlarged by $`T`$. If $`w>h-t`$, many different settings share the enlarged residue. This supplies a family of the critical count exponent at height $`t`$ while retaining the mark.
3. [One extra prime](prime.md) forces a further divisor, a prime of adjustable positive exponent, in the same coefficient as $`T`$. The restriction to small prime factors survives division to primitive coefficients. The resulting lower bound on that coefficient proves Theorems 2 and 3.

The method does not require the settings themselves to be dense among all possible settings. The results do not settle whether critical families in (3) exist.

Run the [finite checks](checks.md) with Python 3.10 or later and assertions enabled. The scripts test arithmetic identities. The limiting arguments require proof review.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
