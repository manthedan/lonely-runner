# Coefficients and sums of two dilates

[Main results and proof index](README.md)

Use the assumptions and notation of [Theorem 1](README.md#1-statement). In particular all participating labels are polynomially bounded. Fix one pair $`Y,Z`$ throughout. A restriction is called large if it still has weight $`\gtrsim N^2`$. We can take subsequences and uniform limits of exponents. For example $`N H^{t+o(1)}`$ denotes exponent $`1+\alpha t`$ to base $`N`$. A finite number of dyadic partitions of polynomially bounded positive integer quantities costs only subpower factors.

## 1. Preparation

We may require the pair gcds of the coefficients also to be subpower. Indeed, by primitivity $`(b,c)\mid x`$. At fixed $`x,y`$, having $`(b,c)>N^\epsilon`$ for fixed $`\epsilon>0`$ costs $`\lesssim N^{-\epsilon}`$ by (1) summed over divisors of $`x`$. Apply all permutations, then take $`\epsilon`$ to zero sufficiently slowly.

Write

```math
T_m(U)=\#\{(v,w)\in U^2:m\mid v-w\}.
```

In divisor and solution counts use only the participating labels. For sumset bounds in §§2–3 we can keep the original lists $`Y,Z`$, including unused labels, by the assumed difference bound. Over all positive $`m\le H N^{o(1)}`$,

```math
\sum_m T_m(U)\lesssim N^2
```

by the divisor bound off the diagonal and $`\alpha<1`$. Hence we can impose

```math
T_{|c|/(a,c)}(X),\ T_{|c|/(b,c)}(Y)\lesssim N^2/H.
```

In fact there are $`\lesssim H N^{-\epsilon}`$ exceptional moduli $`m`$ at the threshold $`N^{2+\epsilon}/H`$. Each gives at most subpower many exceptional $`|c|`$ by the bound on the coefficient gcds. For each such $`|c|`$, at fixed $`x,y`$, (1) gives weight $`\lesssim1/H`$. Send $`\epsilon`$ slowly to zero.

At fixed $`a,b,c`$ the number of solutions among these records is at most

```math
\#\{(x,y):ax\equiv-by\bmod |c|\}
  \le\sqrt{T_{|c|/(a,c)}(X)T_{|c|/(b,c)}(Y)}
  \lesssim N^2/H.
```

This is Cauchy's inequality on counts in residue classes. Thus each signed coefficient triple carries total weight $`\lesssim N^2/H^2`$.

Finally remove labels of $`X`$ with incident weight smaller than the current total weight divided by $`2N`$. This keeps a large family and ensures that any subset of $`N^{1-o(1)}`$ of these $`X`$ labels meets a large family. Keep this test relative to the present family even when making the later restrictions in this chapter. All three lists have size $`\asymp_* N`$ by (1), so each has [small additive growth](../common-residues/tools.md#2-small-sumsets) in the sense that every fixed sum of signed copies has size $`\lesssim N`$.

## 2. A large collection of coefficient triples

Pass to a dyadic range of total weights per coefficient triple retaining a large family. We may discard triples below $`N^2/H^4`$ before this restriction since there are at most $`H^{3+o(1)}`$ possible triples. Take a subsequence so the number in use is $`H^{k+o(1)}`$, with $`2\le k\le3`$ by §1. The weight per triple is $`N^2/H^{k+o(1)}`$, so the number of different solutions for it is at least $`N^2/H^{k-1+o(1)}`$ by the individual bound. Duplicate copies of a record may be combined since their combined weight still satisfies (1).

For each such coefficient triple let $`D=b\cdot Y+c\cdot Z`$. We have

```math
|a\cdot X+D|\lesssim N H^{k-1}. \tag{4}
```

The same upper bound holds for every fixed sum of signed copies of the indicated set. To see this, represent each member of the sum by $`a x'+b y'+c z'`$ for fixed signed-sum lengths on the three lists. For every solution $`(x,y,z)`$ at these coefficients record

```math
(x'+x,y'+y,z'+z).
```

For each member these tuples are distinct as the solution varies. They determine the member by the weighted sum with coefficients $`a,b,c`$, and each slot has at most $`N^{1+o(1)}`$ possibilities. Dividing the total number of tuples by the lower bound on the number of solutions proves (4) and its variants.

In particular this bound holds on any fixed sum of signed copies of $`D`$, by fixing the $`X`$ values, and with signs of $`b,c`$ changed arbitrarily in such an upper estimate. For the latter assertion each list and its negative are contained in translates of the list's difference set.

## 3. Comparison and the common multiples

For each pair $`b,c`$ in use split by dyadic ranges of $`|D|`$ and of the number of $`a`$ completing this pair in the collection of §2. Keep $`H^{k+o(1)}`$ triples. Pass to exponents

```math
\#\{(b,c)\}=H^{\lambda+o(1)},\qquad |D|=N H^{t+o(1)}.
```

The number of choices of $`a`$ per pair is $`H^{k-\lambda+o(1)}`$, at most $`H^{1+o(1)}`$. Thus

```math
0\le t\le k-1\le\lambda\le2.
```

If $`t<\lambda`$, put $`u=|b|/(b,c),\ v=|c|/(b,c)`$. There are $`H^{\lambda+o(1)}`$ distinct pairs since $`(b,c)`$ is subpower. By the sign observation in §2 we may use the bound $`|u\cdot Y+v\cdot Z|\lesssim N H^{k-1}`$. In fact we have the bound $`\lesssim N H^t`$ since $`|D-D|\lesssim|D|`$. To justify the last assertion, every difference $`d`$ has a fixed representation $`b(y_1-y_2)+c(z_1-z_2)`$. Combine this representation with the many representations of a most popular value $`b y+c z`$ in $`D`$ to inject the differences with multiplicity into $`(Y-Y+Y)\times(Z-Z+Z)`$. The size of this product is $`\lesssim N^2`$, and the multiplicity is at least $`|Y||Z|/|D|`$. This proves the claim. Take $`0<\tau<\lambda-t`$ to get (3).

At such a pair Cauchy's inequality gives at least

```math
\frac{|Y|^2|Z|^2}{N H^{\lambda-\tau}}
\gtrsim N^3 H^{-\lambda+\tau}
```

solutions of $`u(y-y')=v(z'-z)`$. The diagonal costs at most $`N^2`$, negligible by $`\alpha<1/2`$. For the rest write $`y-y'=v d,\ z'-z=u d`$ by coprimality, keeping $`d>0`$ by symmetry. Each $`d`$ contributes at most $`N^2`$ solutions. This proves the assertions about (2) in this case.

It remains to exclude

```math
t=k-1=\lambda. \tag{5}
```

Here each retained $`b,c`$ has $`H^{1+o(1)}`$ choices of $`a`$. Write $`\mathcal A`$ for those signed choices, and fix any such $`b,c`$. We have

```math
|D|\asymp_* N H^t,\qquad
|a\cdot X+D|\lesssim |D|\quad(a\in\mathcal A)
```

by (4). For each $`a`$, Cauchy's inequality gives $`\gtrsim |D|N^2`$ solutions of

```math
a(x-x')=d'-d,\qquad d,d'\in D,\quad x,x'\in X.
```

Thus at least $`N^{2-o(1)}`$ ordered pairs $`x,x'`$ have $`a(x-x')\in D-D`$. Summing over $`a`$ and fixing $`x'=x_0`$ by averaging, there is a subset $`X_1\subset X`$ of size $`N^{1-o(1)}`$ such that

```math
|\{a\in\mathcal A:a(x-x_0)\in D-D\}|\gtrsim H\quad(x\in X_1).
\tag{6}
```

We may omit $`x_0`$ itself. The [next chapter](steps.md) uses (6) to exclude (5), possibly after another restriction retaining a large family.
