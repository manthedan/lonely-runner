# Three hits on an arbitrary set of triples

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We sharpen the [raw interval estimate](../central-unbounded/README.md#2-a-raw-estimate) at unrestricted speed sizes. The threshold on reduced triple height falls from $`82418/29689+\xi`$ to $`2.7020954+\xi`$. The proof uses both the modular and real restrictions on a rational slope. A derivative of that slope must preserve a gain in each restriction.

## 1. The bound

Take three lists of $`O(N)`$ distinct positive integers each, allowing overlap between lists. For each label $`v`$ prescribe $`r_v\in[0,K]`$ with fixed $`K`$. At a common uniform time $`t`$ modulo one use hits

```math
|vt-n_v|\le r_v/N,\qquad n_v\in\mathbb Z.
```

The center is $`n_v/v`$ modulo one. On each triple $`(x,y,z)`$ with one label per list, give a measurable score $`S(x,y,z;t)\in[0,1]`$, periodic in time, positive only on three hits with different centers. At every time, fixing any two labels must bound the sum over the third by an absolute constant. Many triples may use different representatives of the same center.

**Theorem.** Assume that one of the lists $`V`$ has additive energy

```math
\#\{(a,b,c,d)\in V^4:a+b=c+d\}=o(N^3).
```

For any fixed $`\xi>0`$ and any set $`\mathcal T`$ of triples of reduced heights

```math
D=\frac{\max(x,y,z)}{\gcd(x,y,z)}>N^{2.7020954+\xi},
```

we have

```math
\sum_{(x,y,z)\in\mathcal T}\mathbb E S(x,y,z;t)
  \le \sum_{(x,y,z)\in\mathcal T}\frac{8r_xr_yr_z}{N^3}+o(1).
```

In particular $`D\ge N^{2.7021-o(1)}`$ suffices. The estimate holds uniformly over $`\mathcal T`$. Equivalently the sum of the positive parts of the individual excesses on all triples in this height range tends to zero.

If each score is supported at level zero of one prescribed primitive integral normal $`a`$ per triple, meaning

```math
a\cdot(x,y,z)=a\cdot(n_x,n_y,n_z)=0,
```

the total expectation on $`\mathcal T`$ is $`o(1)`$. In this case we may replace the energy hypothesis by divergence of the minimum normal height. Use any common lift of time in the level equation.

## 2. Proof and checks

1. [The two restrictions on a determinant](mixed-orders.md) give local equations by the [ordered-slot method](../ordered-slots/widths.md). The argument allows different exponents for the numerator and denominator.
2. [Recovery and comparison](mixed-record.md) put this input into the [short-path matrices](../central-unbounded/shorter.md). Comparing directly with one of the recorded rows saves a label in the final count. The resulting schedules prove the level-zero estimate. The [other levels](../central-unbounded/charge.md#1-two-charges-on-individual-triples) give the general conclusion.

The [arithmetic check](check_mixed.py) tests the two elementary operator identities on small boxes, deduces the order slack from the proved section bounds and checks the threshold arithmetic. It uses the Python standard library.

```sh
python3 -IB check_mixed.py
```
