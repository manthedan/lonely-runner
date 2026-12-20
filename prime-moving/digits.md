# A gap of many digits at one prime

[Statements](README.md) · [Height-free inputs](height.md) · [Ranks](ranks.md)

Fix any prime $`p`$, including a possible divisor of $`m`$. Use the setup of [Theorem 2](README.md#2-a-necessary-condition-without-1). Write

```math
\beta_N(w)=\min(\nu_p(w),e_{N,p}).
```

**Lemma.** Suppose the two tested sublists $`W_L,W_H`$ have

```math
\min_{W_H}\beta_N-\max_{W_L}\beta_N\longrightarrow\infty. \tag{4}
```

Then (2) holds on them. The same is true for any further restrictions retaining the original election.

## 1. Truncation

Write $`X_L,X_H`$ for the two counts. At large $`N`$ they use disjoint labels, so their product equals the count at distinct centers. Keep only hits with $`\nu_p(n)<A`$ at each label, for a fixed integer $`A\ge1`$, writing $`X_L^A,X_H^A`$ for the restricted counts.

By [the affine conditional moments](../slope-colors/affine.md#1-statement), given the ordinary observations each count has bounded conditional second moment in the limit. Each removed count has conditional second moment $`O(p^{-A})`$ by its raw mean bound and the same-election variance formula. The implied constants here and below may use the bounded original windows. The enclosing ordinary structural count $`T^*`$, using the full box and the given vertical conditions, has bounded first moment. Thus the difference from truncating in the desired formula is $`O(p^{-A/2})`$ by conditional Cauchy–Schwarz with $`T\le T^*`$. We need only show

```math
\mathbb E[T X_H^A X_L^A]=
  \mathbb E[T X_H^A]\,\mathbb E X_L^A. \tag{5}
```

Indeed we can then send $`A`$ to infinity and use [the single conditional mean with one column mark](height.md#1-a-single-conditional-mean) on $`X_H`$ to finish.

For the passage through finite time integrals first use
$`T_0=T1_{\{T^*\le B\}}`$ with a fixed integer $`B`$, and use $`T_0`$ also in the right side of (5).

## 2. Averaging a low label

Take an integer $`t_0\ge1`$, put $`q=p^{t_0}`$ and $`M=m/p^{\nu_p(m)}`$. For a low speed $`w=p^h u`$ with $`p\nmid u`$ average over

```math
t\longmapsto t+\frac{sM}{q p^h},\qquad 0\le s<q.
```

For all sufficiently large $`N`$ these translations leave $`T_0`$ and $`X_H^A`$ unchanged. In fact $`e_{N,p}-h-t_0`$ exceeds $`\nu_p(m)`$ by (4), so structural numerators change by multiples of $`m`$. On every high label $`w'`$ the numerator changes by a multiple of $`p^A`$ and of the prime-to-$`p`$ part of $`w'`$. This preserves the truncated hits including their elections, which depend only on the gcd of numerator and label.

Let $`Z`$ be the sum of the averaged low counts, with the averaging performed separately for each label. Hence at finite size

```math
\mathbb E[T_0 X_H^A X_L^A]=\mathbb E[T_0 X_H^A Z],\qquad
\mathbb E Z=\mathbb E X_L^A. \tag{6}
```

The term $`s=0`$ gives $`X_L^A/q`$ in $`Z`$. At $`s\ne0`$ put

```math
n'=q n-s M u.
```

The new speed is $`q w`$ and the scaled error interval is multiplied by $`q`$. One has $`\nu_p(n')<t_0`$, and conversely every such $`n'`$ determines a unique nonzero $`s\bmod q`$ by $`n'\equiv-s M u\bmod q`$. The condition $`\nu_p(n)=j`$ for $`0\le j<A`$ is then a fixed residue test on $`n'`$ modulo $`p^{t_0+A}`$ depending on $`w`$. The prime-to-$`p`$ part of $`(n,w)`$ equals the prime-to-$`p`$ part of $`(n',w)`$.

## 3. One retained speed per center

For fixed $`j`$ as above use the mask at $`q w`$ that requires $`\nu_p(n')<t_0`$ and applies the original election at $`w`$ with gcd equal to

```math
p^{\min(j,h)} (n',u).
```

It has period $`q w`$ and is decreasing under numerator multiplication by any positive integer. Impose the residue specifying $`j`$ separately.

Split the transformed list by $`h\bmod t_0`$. In each part the mask alone retains at most one speed per center. Indeed a retained center $`n'/(q w)`$ has reduced denominator of $`p`$-valuation

```math
h+t_0-\nu_p(n')\in [h+1,h+t_0].
```

The interval identifies $`h`$ in the part. If two retained speeds share a center, keep the prime-to-$`p`$ part of its reduced denominator and replace the $`p`$-part by $`p^{h-\min(j,h)}`$. This new denominator divides both original labels $`w`$. At the center given by its reciprocal the original numerator gcds are exactly the ones used in the masks. Both would therefore be original winners, proving uniqueness.

Consequently the nonzero digits in $`Z`$ give $`1/q`$ times the sum of at most $`A t_0`$ counts satisfying the affine conditional moments. Each has limiting mean and variance $`O(q)`$ from the raw mean bound, uniqueness and the variance formula. The fixed dilation preserves sparseness. At fixed $`A,t_0`$ the products in (6) pass to joint limits by uniform integrability of the sparse squares and boundedness of $`T_0`$. By the triangle inequality,

```math
\|Z-\mathbb E Z\|_2\ll q^{-1}+A t_0 q^{-1/2}.
```

Sending $`t_0\to\infty`$ proves (5) at the fixed cap by Cauchy–Schwarz, since $`\|T_0 X_H^A\|_2`$ is bounded independently of $`t_0`$. Increasing $`B`$ then proves (5). All further extractions can retain the original law, so this proves the lemma.
