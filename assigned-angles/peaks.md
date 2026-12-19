# Rational peaks and a translated progression

## 1. Statement

Write $`\lesssim`$ for an upper bound up to a factor $`H^{o(1)}`$, and $`\asymp_*`$ for the corresponding two-sided bound along a sequence $`H\to\infty`$. Use the circle with probability measure, $`e(t)=\exp(2\pi i t)`$, and $`\|t\|`$ for distance to zero on the circle.

Let $`1\le h\le H`$ and $`H^{2+\epsilon}\le N\le H^C`$ for fixed $`\epsilon>0`$ and $`C>2+\epsilon`$. Put $`Y=Nh`$. For a set $`V`$ of at most $`N`$ positive integers up to $`Y`$ take fixed complex coefficients $`|c_v|\lesssim1`$ and define

```math
F(t)=\frac1N\sum_{v\in V}c_v e(vt).
```

**Lemma 1.** Suppose there are $`\gtrsim h`$ distinct reduced fractions $`a/q`$ modulo one with

```math
q\lesssim h,\qquad
|F(a/q+u/Y)|\gtrsim1
```

for some real $`|u|\lesssim1`$ allowed to vary with the fraction. Then some integer $`r\asymp_* h`$ and one residue class modulo $`r`$ contain $`\gtrsim N`$ elements of $`V`$. In particular those elements lie in a translated arithmetic progression of length $`\lesssim N`$.

Use a mesh of spacing sufficiently small of subpower size in $`u`$. The derivative in $`u`$ has size $`\lesssim1`$. By pigeonholing we may keep $`\gtrsim h`$ fractions with one common $`u`$ and the same lower bound up to factors of two. Absorb $`e(vu/Y)`$ into the coefficients. If $`h`$ is subpower the conclusion now follows from $`|V|\gtrsim N`$ with $`r=1`$.

## 2. Differences of fractions

Keep a set $`\mathcal A`$ of $`\asymp_* h`$ fractions in one dyadic denominator band $`q\asymp R\lesssim h`$. Assume $`h`$ grows at least as a fixed positive power after taking a subsequence. There are $`\gtrsim h^2`$ ordered pairs of different fractions in $`\mathcal A`$ for which

```math
|F_0(a/q-b/r)|\gtrsim1,\qquad F_0(t)=\frac1N\sum_{v\in V} e(vt).
\tag{1}
```

Indeed sum the large values of $`F`$ with unit phase corrections to make them positive. Cauchy–Schwarz on the label sum gives

```math
h^2\lesssim \sum_{\alpha,\beta\in\mathcal A}
|F_0(\alpha-\beta)|.
```

Use $`|F_0|\le1`$ and remove the diagonal. By Parseval, $`\int|F_0|^2\le1/N`$, so all these large differences lie in $`\lesssim h`$ cells of length $`1/Y`$. To see this directly each cell with such a value contains a portion of length $`\gtrsim1/Y`$ where the value is still large, by the derivative bound $`O(Y)`$.

Take a dyadic band $`U\lesssim R^2`$ of **reduced** difference denominators retaining $`\gtrsim h^2`$ pairs in (1). Any specified difference in this band has at most

```math
\lesssim R^2/U \tag{2}
```

representations by fractions of denominators comparable to $`R`$.

Indeed write

```math
g=(q,r),\quad q=g q_0,\quad r=g r_0,\qquad
a/q-b/r=\frac{a r_0-b q_0}{g q_0 r_0}.
```

The numerator is coprime to $`q_0 r_0`$, so the reduced denominator is $`g q_0 r_0/d`$ with $`d\mid g`$. Fixing this denominator specifies $`q_0,r_0`$ up to subpower lists by divisor counting. Restrict $`g`$ to a dyadic range of size $`G`$. Then $`d\ll R^2/(G U)`$, and each choice of $`d`$ specifies $`g`$. At each $`q,r`$ there are at most $`g`$ pairs of numerators giving a specified difference modulo one by the sizes of the fibers of the difference map. This proves (2).

By spacing, each cell has at most $`O(1+U^2/Y)`$ different such fractions. Hence

```math
h \lesssim R^2/U+R^2 U/Y.
```

The second term is $`\lesssim h^4/Y=h^3/N`$, smaller than $`h`$ by a fixed power. It follows that

```math
U\lesssim R^2/h. \tag{3}
```

## 3. A common divisor

Fix $`a/q`$ in $`\mathcal A`$ with $`\gtrsim h`$ partners $`b/r`$ as in the retained pairs of §2. Fix $`g\mid q`$ and $`d\mid g`$ retaining $`\gtrsim h`$ partners. Now

```math
d\gtrsim h/g,\qquad
b q_0\equiv a r_0\bmod d,\qquad (q_0,d)=1.
```

The inequality follows from $`U\asymp g q_0 r_0/d`$ and (3). Coprimality follows also from the numerator computation for (2).

There are $`O(R/g)`$ possible $`r`$ and at most $`r/d`$ numerator choices at each, in one class modulo $`d`$. Thus

```math
h\lesssim R^2/(g d)\lesssim R^2/h,\qquad
R\asymp_* h,\qquad gd\asymp_* h.
```

We may keep $`\gtrsim h/g`$ distinct denominators $`r`$ with $`\gtrsim r/d`$ large values from this single class at each one, by dyadic selection.

At each such $`r`$, apply Parseval on that class, allowing all numerator residues in it. For a representative $`b_0`$,

```math
\frac rd\lesssim \sum_{j\bmod (r/d)}
|F(b_0/r+j/(r/d))|^2
  \lesssim \frac{r/d}{N^2}
\#\{v,w\in V:(r/d)\mid v-w\}.
```

In particular $`\gtrsim N^2`$ pairs of different labels must agree modulo $`r/d`$. These moduli are distinct, so by the divisor bound on each nonzero difference there are only subpower many of them. Thus $`g\asymp_* h`$, $`d\lesssim1`$ and $`r/d\asymp_* h`$. Fixing one of these moduli, a most populated class has $`\gtrsim N`$ labels as required.
