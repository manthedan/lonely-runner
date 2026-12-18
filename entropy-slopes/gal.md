# The Gál kernel itself

[Main results and proof index](README.md)

The [entropy argument](height.md) also gives the upper bounds for classical Gál sums with their sharp leading constants. Compare [de la Bretèche and Tenenbaum, Theorem 1.1 and the following remark](https://arxiv.org/pdf/1804.01629#page=1).

For any set of $`M`$ distinct positive integers consider

```math
K(x,y)=\frac{\gcd(x,y)}{\sqrt{xy}}.
```

Then

```math
\|K\|_{2\to2}\le
  \exp\left((2\sqrt2+o(1))
\sqrt{\frac{\log M\,\log_3 M}{\log_2 M}}\right). \tag{15}
```

If all labels are squarefree one can replace $`2\sqrt2`$ by $`2`$. The sum of the entries is bounded by $`M`$ times the corresponding right side. This proof of the upper bounds uses no estimate for Gál sums as an input.

Indeed write $`a/b=x/y`$ in lowest terms. Omit entries with $`ab>M^4`$, at operator norm cost at most $`1/M`$ by row sums. For the remaining nonnegative symmetric matrix take the unit eigenvector and the law of §1 of the entropy argument, writing $`\lambda`$ for its norm, which is at least one. The law now has masses $`v_xv_y/(\lambda\sqrt{ab})`$ on allowed pairs. Thus

```math
\mathsf H(A,B)-\tfrac12(\mathsf H(A)+\mathsf H(B))
  =\log\lambda+\tfrac12\mathbb E\log(ab).
```

In particular the mutual information is at most $`\log M`$. This gives (3) there with $`R=\log M`$, since $`\sum_p(\log p)|v_p(A)-v_p(B)|=\log(ab)`$. All $`p>M^4`$ have zero contribution. Apply §§2 and 3 unchanged, with $`M^4`$ in place of $`U`$ in the reciprocal sum. This proves (15).

For squarefree labels both conditional distributions are supported on $`\{0,1\}`$. The off-diagonal sum in (4) there is now at most $`z(\sqrt{1-x_k}+\sqrt{1-y_k})\le2z\sqrt q`$, since the other index is unique. This replaces the leading constant in (5) by $`2`$, giving the stated squarefree bound.
