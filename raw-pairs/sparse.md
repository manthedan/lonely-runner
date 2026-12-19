# Sparse pairs

[Main results and proof index](README.md)

We prove [Theorem 1](README.md#1-sparse-sets-of-pairs) using [the key equality](keys.md).

## 1. Minimal height

Enlarge $`G`$ to a symmetric graph, at cost of at most a factor two. If the result fails, use a sequence of violating graphs and dyadic height bands with violations tending to the unrestricted exponent. By [the raw upper bound](../raw-relations/README.md#1-statements) we obtain $`N^{2+h+o(1)}`$ records at height exponent $`h`$, with $`(x,y)\in G`$. Indeed there are only subpower many height bands, and a band strictly below the exponent of $`L`$ would have strictly smaller count exponent.

Minimize $`h`$ for this graph condition along subsequences. This is possible by taking a diagonal choice, with all exponent errors tending to zero. We have $`h>0`$ since at height exponent zero there would be just $`N^{2-\delta+o(1)}`$ choices of the pair and coefficients, and hence of the third label too.

We may assume primitivity. On fixing the exponent $`f`$ of the coefficient gcd in a full restriction, dividing by the gcd costs at most $`N^{f+o(1)}`$ in count, leaving a critical family at height exponent $`h-f`$ by the raw upper bound. This preserves $`(x,y)\in G`$, so $`f=0`$. Take one sign. Use [the row regularization](../raw-relations/rows.md#2-rows-of-completions). There are at most $`N^{2-\delta+h+o(1)}`$ choices of row $`x,y,c`$, so its degree exponent is at least $`\delta`$. By [the row comparison](../raw-relations/rows.md#3-a-projection), all three row exponents agree at $`r\ge\delta`$. All three coefficient exponents equal $`h`$.

## 2. Keeping the pair

Take

```math
0<\ell<\min(\delta,\mu-2).
```

Pair completions at the row $`x,z,b`$, thus varying $`y`$. By [the auxiliary prime construction](../raw-relations/forced.md#1-pairing-with-an-auxiliary-prime), we can retain count exponent $`2+h+r`$ on pairs of distinct completions with a prime $`p\in[N^\ell,2N^\ell]`$ dividing $`a_1c_2-a_2c_1`$ and coprime to $`b c_1 c_2`$. This uses $`\ell<r`$. Project to

```math
A' x+Jc_2 y_1-Jc_1 y_2=0,\qquad J=(x,z),\qquad
A'=J(a_1 c_2-a_2 c_1)/b.
```

Here $`J=(x,z)`$ means the gcd. This gives $`N^{2+h+o(1)}`$ distinct records by the same row comparison. The pair $`(y_1,x)`$ still belongs to $`G`$, so §1 again gives a primitive family of height exponent $`h`$ at subpower cost. The prime $`p`$ divides only the coefficient of $`x`$, so it survives.

Now take $`y_1`$ as the first label, $`x`$ as the second and $`y_2`$ as the third. Write $`B`$ for the normalized coefficient of $`x`$. On a full restriction we may use [Theorem 2](README.md#2-collisions-of-shorter-equations) with

```math
U=|B|/p,\qquad W=1.
```

Indeed $`t=h-\ell`$ and $`2h-t=h+\ell<\mu-1`$. The number of settings is at most $`N^{2-\delta+t+o(1)}`$ by the graph restriction. Hence (6) gives $`N^{2+t+o(1)}`$ distinct records of height exponent $`t<h`$. These keep the graph condition, since both second labels in a key collision were paired with $`y_1`$ in $`G`$. This contradicts minimality and proves Theorem 1.
