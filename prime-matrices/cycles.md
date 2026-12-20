# The fourth moment on four columns

[Statement](README.md) · [Random maps](forms.md) · [Realized maps](levels.md)

## 1. The estimate

Let $`f`$ be a real function on the box $`\mathcal I`$ of [Two residue maps](forms.md#1-measures-and-maps), extended by zero on the rest of $`\mathbb Z^D`$. Suppose

```math
|f|\le1,\qquad \sup_{\theta\in\mathbb T^D}|\widehat f(\theta)|
  \le P^{2-1/(2D)},\qquad
\widehat f(\theta)=\sum_i f(i)e^{2\pi\mathrm i i\cdot\theta}. \tag{10}
```

Form the matrix $`M(u,v)=\sum_{c_p(i)=u,\ c_q(i)=v}f(i)`$. Write $`F(M)=\operatorname{tr}((M^\top M)^2)`$, the sum of fourth powers of the singular values. Averaging over the disjoint prime lists and the independent maps, for **fixed** $`f`$,

```math
\operatorname{Av}_p\operatorname{Av}_q\,\mathbb E F(M)
  \ll P^{4-1/(3D)}. \tag{11}
```

For a quadruple $`a,b,c,d`$ in the box put

```math
T_p=\Pr(a\sim_p b,\ c\sim_p d),\qquad
T'_q=\Pr(a\sim_q d,\ b\sim_q c).
```

Expanding the trace, its expectation is

```math
\sum_{a,b,c,d} f(a)f(b)f(c)f(d) T_p T'_q. \tag{12}
```

Use the same rules on each pairing.

## 2. One pairing

We give bounds for $`T_p`$. All the ranks here are modulo $`p`$. Use the following disjoint cases in order. The tuple counts are before sampling and uniform in the prime and type.

1. **Both pairs proportional**, using lifted indices. Then $`T_p\le1`$ and there are $`O(P^{4+8\eta})`$ tuples by [the pair bound](forms.md#2-proportional-and-coplanar-indices).
2. **One constraint**, comprising the following cases. Then $`T_p\ll P^{-1}`$ and there are in total $`O(P^{6+2/3+10\eta})`$ tuples.
   * One pair proportional costs $`O(P^{6+6\eta})`$ tuples.
   * For a nonconstant denominator and no proportional pair, take rank two of all four lifts. Choose the independent first pair, then both other indices in their span. This suffices in the affine setting, or in the linear setting for $`D\ge4`$. In the linear setting with $`D=3`$ use the triple count $`O(P^{5+6\eta})`$ for $`a,b,c`$, then $`O(L^2)`$ choices for $`d`$.
   * For a constant denominator and no proportional pair, take parallel differences $`a-b,c-d`$. After three choices there are $`O(L)`$ for the fourth. In this case $`T_p=(p^{D-1}-1)/(p^D-1)`$.
3. **Two constraints**, the remaining tuples. Then $`T_p\ll P^{-2}`$. Moreover $`T_p=p^{-2}+O(P^{-3})`$ apart from $`O(P^{8-1/2+10\eta})`$ tuples.

To verify the last assertion, constant denominator gives $`(p^{D-2}-1)/(p^D-1)`$, which suffices. Otherwise condition on the denominator form $`B`$. It has no zero on the four lifts with probability $`1-O(1/p)`$. In this calculation use the same letters for indices and lifts. The numerator $`A`$ must kill

```math
B(b)a-B(a)b,\quad B(d)c-B(c)d. \tag{13}
```

In rank four these are independent. For linear forms in dimension $`D\ge4`$ the probability of the two tests is $`p^{-2}+O(P^{-3})`$ since the excluded multiples of $`B`$ make up a fraction $`O(1/p)`$ or less among passing numerators. In the affine case the excluded space is spanned by $`B`$ and the final coordinate functional. Its fraction among all passing forms has the same bound unless both vectors in (13) have last entry zero. That exception requires $`B(a)=B(b)`$, of probability $`O(1/p)`$, and even then the conditional probability of both tests is $`O(P^{-2})`$.

In rank three the two planes meet in a line. The vectors in (13) can be dependent only if $`B`$ kills this intersection, of probability $`O(1/p)`$. The two cases of independent and dependent vectors therefore cost $`O(P^{-2})`$ together. These quadruples are few in the affine case or $`D\ge4`$, since one can choose three independent lifts and use the span bound from [the box counts](forms.md#2-proportional-and-coplanar-indices) for the fourth. This gives at most $`O(P^{6+3\eta}L^2)`$ in the affine case and $`O(P^{6+3\eta}L^3)`$ for $`D\ge4`$.

Finally suppose the forms are linear, $`D=3`$ and the lifts have rank three. The common kernel of $`A,B`$ is a uniform line. To pass both tests it has to be the intersection just described, and the denominator must avoid the four points. If one point lies on the intersection this is impossible. There are $`O(P^{5+6\eta}P^{2+\eta})`$ such tuples by the triple count, since this gives three lifts of rank at most two. Otherwise the denominator is nonzero there with conditional probability $`1-O(1/p)`$ at all four points. Thus $`T_p=(1+O(1/p))/(p^2+p+1)`$ as required.

## 3. Using both pairings

When both primes have two constraints, replace the coefficient by $`p^{-2}q^{-2}`$. The total absolute error is $`O(P^{4-1/2+20\eta})`$ by the counts just proved, including extending this constant to all quadruples. The resulting sum is bounded by $`P^{-4}|\widehat f(0)|^4`$. When just one prime has two constraints, the contribution in absolute values is

```math
O(P^{6+2/3+10\eta}P^{-3}+P^{4+8\eta}P^{-2}).
```

When both have fewer constraints, first consider tuples where one of the two classifications does not also hold over $`\mathbb Q`$. Then some rank has dropped at this prime. For fixed indices this happens at $`O_D(1)`$ primes. In counting tuples take the other prime first and then use this $`O(1/P)`$ factor in the average.

* For both pairs proportional at each prime the cost is $`O(P^{4+8\eta}/P)`$.
* For one constraint at each prime the cost is $`O(P^{6+2/3+10\eta}P^{-3})`$.
* With both pairs proportional at one prime and one constraint at the other, no rank-drop gain is needed. The bound is $`O(P^{4+8\eta}P^{-1})`$.

For cases that also hold rationally, both pairs proportional in both pairings gives rational rank one, costing $`O(P^{3+4\eta})`$. The mixed case in the third bullet is already bounded. Consider therefore one constraint on each side, of cost at most $`O(P^{-2})`$ per tuple.

If one pairing uses rank two over $`\mathbb Q`$ on all four lifts, the [rational rank count](forms.md#2-proportional-and-coplanar-indices) suffices. If each pairing uses a proportional pair over $`\mathbb Q`$, some three points are proportional, costing $`O(P^{2+4\eta}P^{2+\eta})`$ tuples. In the affine case, proportionality is equality. If one such equality is used and the crossing pairing uses parallel differences, all points are collinear and the same rank bound suffices.

It remains to treat two maps of constant denominator with both pairs of differences parallel rationally. Apart from collinear tuples, these are precisely

```math
a+c=b+d.
```

Indeed use $`d`$ as origin. If $`a,c`$ are independent, the two parallelism conditions force $`b=a+c`$. If dependent the tuple is collinear since $`a-b`$ is parallel to the nonzero $`c`$. Conversely every noncollinear parallelogram passes the parallelism conditions over every prime, with nonzero differences by box injectivity. Its coefficient in (12) is constant for each such pair of primes, by §2. Complete the sum by adding all collinear parallelograms, again paying only the rank bound. The full sum without coefficient is

```math
\int_{\mathbb T^D}|\widehat f|^4
  \le \|\widehat f\|_\infty^2\sum_i f(i)^2
  \ll P^{6-1/D+\eta}.
```

Multiplication by $`O(P^{-2})`$ gives the required saving. All bounds above fit (11), since $`D\ge3`$ and $`\eta=10^{-8}/D`$.
