# Unequal lengths in the fourth moment

[Main results and proof index](README.md)

We extend [the fourth moment](fourth.md) to a box of ratios with a shorter numerator range. This matters when a label and all entries of the observed row have a large common divisor.

## 1. A weighted estimate

Let $`h\ge1`$, $`\gamma\ge1`$, and use $`\mathcal Q_h,\mathcal X,L_i,V`$ as in that lemma with the single change $`V\ge\max(1,h/\gamma)`$. Give $`t=a/b\in\mathcal Q_h`$ the weight

```math
\omega(t)=\min(1,h/(\gamma|a|)).
```

For $`\zeta=1/(4096d)`$ one has

```math
\sum_{\substack{t_i\in\mathcal Q_h,\ x_i\in\mathcal X\\
\sum_i t_i x_i=0}}\prod_{i=1}^4\omega(t_i)
  \ll_d V^3 h^{4-\zeta}/\gamma. \tag{1}
```

First suppose $`\gamma\le h^{1/(1024d)}`$. Then $`L_1\ge h^{1/(2d)}`$. This suffices for the entire proof of [the box count](fourth.md#3-the-box-count), where one only needs $`L_1\ge h^{10/(256d)}`$. Dropping the weights gives $`O_d(V^3h^{4-1/(512d)})`$, which proves (1).

## 2. The stronger divisibility bound

Let $`1\le A\le2h`$. For fixed $`z_i`$ as in [the relations count](fourth.md#2-relations-between-four-fractions), impose $`|a_i|\le A`$ in addition to $`t_i=a_i/b_i\in\mathcal Q_h`$. Then

```math
\#\{(t_1,\ldots,t_4): \sum_i z_i t_i=0\}
  \ll A^2 h^{2+o(1)}. \tag{2}
```

It suffices to count additive energy, corresponding to signs $`(+,+,-,-)`$. Indeed clear all denominators of the finite set by one common integer and apply Hölder to the four exponential sums integrated over the circle. Multiplying a frequency by a fixed nonzero integer preserves the fourth norm. The same argument allows four distinct bounds $`A_i`$ with the product $`\prod_i A_i^{1/2}`$ in place of $`A^2`$ on the right.

To count energy write the first two denominators as $`b_i=g d_i`$ with $`(d_1,d_2)=1`$. Discard the zero sum temporarily. Put

```math
h_0=a_1d_2+a_2d_1,\qquad u=(g,h_0),\qquad
t_1+t_2=\frac{h_0/u}{(g/u)d_1d_2}.
```

This is reduced because $`(a_i,d_i)=1`$. Group pairs by $`g\asymp G`$, $`u\asymp U`$ and $`\max(d_1,d_2)\asymp D`$, so $`GD\ll h`$. In each group the number of pairs is

```math
\ll A^2D^2 G h^{o(1)}/U.
```

Indeed after fixing $`a_i,d_i`$ there are $`h^{o(1)}`$ possibilities for $`u\mid h_0\ne0`$, then $`O(G/U)`$ for $`g`$. At a prescribed reduced sum the two $`d_i`$ divide its denominator and have $`h^{o(1)}`$ choices. Fixing $`u`$ in its dyadic range then specifies $`g`$ and $`h_0`$. The number of possible numerators is $`O(1+A/D)`$ by solving the linear equation with coprime coefficients. Thus the multiplicity of each sum within the group is $`\ll U(1+A/D)h^{o(1)}`$.

Multiply the pair count by this multiplicity. Since $`GD(D+A)\ll h^2`$ the energy in a group is $`\ll A^2 h^{2+o(1)}`$. Cauchy across the logarithmically many dyadic parameters preserves this bound. The excluded zero sum has multiplicity $`O(Ah)`$, so (2) follows.

## 3. Completion

In the relation count sum (2) over four dyadic numerator ranges with weights $`\omega`$. In each position the additional cost is

```math
\sum_{A\le 2h,\ A\ {\mathrm{dyadic}}} A^{1/2}
\min(1,2h/(\gamma A))\ll (h/\gamma)^{1/2},
```

also if $`\gamma>h`$. Thus the weighted relation count is $`\ll h^{4+o(1)}/\gamma^2`$. Repeat (3) of [the fourth moment](fourth.md) with each tuple of fractions weighted by the product of its four weights. Charging the three minima to $`L_2`$ and $`l`$ to $`\min(L_1,\lambda_3)`$ gives

```math
\ll_d V^3 h^{4+o(1)}/\gamma^2
```

for the weighted box count, without any lower bound on $`L_1`$ except $`L_1\ge1`$. For $`\gamma>h^{1/(1024d)}`$ this implies (1), completing the proof.
