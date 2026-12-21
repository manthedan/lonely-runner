# Shifted centers, their assignment and a pair estimate

[Main results and proof index](README.md)

## 1. Recognizing a winner

Use finitely many copies of a list $`L`$ of at most $`CN`$ integer speeds, with a sublist in each copy. Copy $`i`$ uses centers $`\sigma_i+n/h`$ at $`h`$ in its sublist, where $`\sigma_i\in\mathbb Q/\mathbb Z`$ has denominator supported on a fixed finite prime set $`P`$. The shifts may vary with $`N`$ and may be random. At each center elect the smallest speed, breaking ties by the copy index.

For any fixed integer $`K\ge1`$ one can read this assignment, with some additional deletions, in each copy from

```math
h,\qquad g=\gcd(n,h),\qquad n/g\bmod M,\qquad
M=\prod_{p\in P}p^K. \tag{5}
```

The resulting assignments are periodic under $`n\mapsto n+h`$. The probability cost and loss of mean count at radius $`1/N`$ are each at most

```math
2Cb^2\sum_{p\in P}p^{-K} \tag{6}
```

for $`b`$ copies. These assertions hold for every choice of the shifts, assuming them known in constructing the assignment.

To prove them, put $`a=n/g,\ d=h/g`$. For a second copy $`j`$, the labels there sharing this center are the multiples of the denominator of $`a/d+\delta`$ in lowest terms, with $`\delta=\sigma_i-\sigma_j`$. At any prime $`p`$ take

```math
l=\nu_p(d),\qquad r=\nu_p(\operatorname{den}\delta).
```

If $`l\ne r`$ the new exponent is $`\max(l,r)`$, and it is zero when both are zero. For $`l=r>0`$ the exponent is

```math
(l-\nu_p(a+d\delta))_+.
```

Read this value from (5) except that we discard the candidate whenever $`l=r>K`$ and $`a+d\delta\in p^K\mathbb Z_p`$. Only primes in $`P`$ can require this decision. The condition implies

```math
n+h\delta\in p^K\mathbb Z_p,\qquad p^K\mid h.
```

Thus for this pair of copies and label it costs at most $`p^{-K}`$ of the numerators modulo $`h`$, even as $`g`$ varies. Sum over $`p,j,i,h`$ to obtain (6). All the tests used in the exponent calculation are unchanged by $`a\mapsto a+d`$, so the claimed periodicity holds. On the other candidates use the true election, including competitors even when their own masks may have been discarded. This ensures that no two surviving intervals have the same center.

## 2. Different centers

Write $`\mathcal K(d)`$ for the subgroup of order $`d`$ of the time circle. Suppose the difference between two shifts has distribution dominated by $`B`$ times uniform measure on some $`\mathcal K(d)`$, with $`B`$ fixed but $`d`$ unrestricted. The two shifts need not be independent. For labels $`v,w`$ in the respective copies count simultaneous hits of phase radius $`R/N`$ at **different** shifted centers, ignoring the assignments. The expected count over time and shifts satisfies

```math
\mathbb E[\text{count}]\le4BR^2/N^2. \tag{7}
```

Indeed use the domination after excluding zero displacement. For a uniform difference on the subgroup, the displacement distribution counted with total weight $`vw`$ is uniform on the subgroup of order $`\operatorname{lcm}(v,w,d)`$. The overlap of two centered intervals is decreasing in the absolute displacement up to half the circle, using the short intervals for large $`N`$. Omit zero and bound both sides by the integral times the mesh density as in [the distinct-center estimate](../diffuse-speeds/void.md#1-three-estimates). This proves (7), including identical shifts with $`d=1`$.

For the shifts in [Theorem 2](README.md#3-the-finite-comparison), multiplication by the common $`\kappa`$ gives the required domination with

```math
B=\prod_{p\in P}(1-1/p)^{-1}.
```

In fact each nonzero primary component of a fixed difference becomes uniform over elements of its own order, independently at the different primes. We also allow a common additional translation of each block of copies, using $`j/p_0^e`$ with $`p_0\notin P`$ fixed and $`e\ge1`$ arbitrary, independently of $`\kappa`$. Use independent $`j`$ in different blocks, uniform in distinct prescribed classes modulo $`p_0`$. The difference between these additional translations then has density at most $`p_0`$ relative to uniform on $`\mathcal K(p_0^e)`$. This multiplies the bound for $`B`$ by at most $`p_0`$, by the Chinese remainder theorem. The denominator supports now lie in $`P\cup\{p_0\}`$.

The mean number of distinct hits for any deterministic choice of sublists in (2) is independent of the units. Indeed the automorphism induced by $`\kappa`$ on $`\mathbb Q/\mathbb Z`$ sends each coset of $`\mathcal K(h)`$ to the corresponding rotated coset. The mean sums the largest lengths $`2/(Nh)`$ at each center. If each of the additional blocks just described uses labels of $`p_0`$ valuation less than $`e`$, then different blocks share no centers, since the difference of their translations has full $`p_0`$ denominator. Hence their means add exactly.
