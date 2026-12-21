# Rigidity from two systems of speeds

[Main results and proof index](README.md)

Take the ordered field $`E`$ of polynomial-height rational sequences and the varieties and functions of [the descent argument](descent.md). Each factor is supplied by a list of at most $`N`$ actual labels with distinct positive integer speed values in $`[1,N^C]`$ for fixed $`C`$. Its affine coordinates are rational of polynomial height and its speed is the value of the function $`x_i`$. Suppose every nonempty principal open contains all but a power-saving fraction of the list, with the loss in exponent allowed to depend on the open. Equivalently, the zero set of each nonzero regular function contains $`O(N^{1-\eta})`$ labels for some fixed $`\eta>0`$. Use open affine charts, deleting negligible exceptional labels if needed.

On $`N^{3-o(1)}`$ edges $`(x,y,z)`$ we are given nonzero integral coefficients $`A,B,C'`$ with

```math
xA+yB+zC'=0,\qquad |A|,|B|,|C'|\le N^{1+o(1)}.
```

Suppose every pair of coefficients has gcd $`N^{o(1)}`$, uniformly, and for any fixed $`y,z`$ each value of $`|A|`$ occurs on at most $`N^{o(1)}`$ edges, and similarly in the two other modes. On these edges the values $`(G_1,G_2,G_3)`$ are nonzero scalar multiples of $`(A,B,C')`$. We use $`x,y,z`$ for both the labels and their speed functions.

**Lemma.** The rigidity assumption in [the descent proposition](descent.md#1-statement) holds.

Any nonzero regular function on two factors has a zero set containing only $`O(N^{2-\eta})`$ pairs for some $`\eta>0`$, and similarly in three factors. To verify this for a fixed polynomial expression, write it as a sum of products with the pieces on the last factor linearly independent. Outside the common vanishing of their coefficients on the other factors it is nonzero on the last factor. The power saving on that factor is uniform over such specializations. Otherwise choices of offending specializations along the ultrafilter give a nonzero regular function with $`N^{1-o(1)}`$ zeros, impossible. This proves the assertion by induction. It also shows that rational identities on any full-exponent family hold identically after clearing denominators.

## 1. Controlling the denominators

Suppose we have a second rational solution $`x',y',z'`$ given by functions of the respective factors, so

```math
x'A+y'B+z'C'=0
```

on the same edges, up to removal of the exceptional sets above. Put $`x'=x d_1`$, $`y'=y d_2`$, $`z'=z d_3`$. If any two ratios agree identically, they are equal constants by separation of variables, and the last one agrees with them by the identity. Otherwise we can discard all edges with any equal pair of ratios at a power saving. All values are rational with fixed polynomial height bounds.

Write $`m_x,m_y,m_z`$ for the positive reduced denominators of $`x',y',z'`$. For $`\delta=1/100`$ we may assume

```math
\gcd(m_x,m_y),\ \gcd(m_x,m_z),\ \gcd(m_y,m_z)\le N^\delta. \tag{1}
```

Indeed whenever a violation for one pair of modes occurs on $`N^{3-o(1)}`$ edges, first prune that family to minimum vertex degree $`N^{2-o(1)}`$ on its used labels. A threshold equal to the family size divided by $`6N`$ retains at least half of it. Say the modes are $`x,y`$. Fix one used $`y_0`$. There are at least $`N^{1-o(1)}`$ labels $`x`$ incident with $`y_0`$. Restrict to those $`x`$ but retain **all** their edges in the pruned family. This retains the exponent three. Multiply the three replacement functions by the same positive integer $`m_{y_0}`$. Every surviving denominator in the first mode drops by a factor greater than $`N^\delta`$ and the others cannot increase. Unequal ratios stay unequal. The sum of the logarithms to base $`N`$ of the three original maximal denominators bounds the number of such steps times $`\delta`$. Thus there are boundedly many steps, all data still have polynomial height, and the remaining violations can be discarded at a power saving.

## 2. Elimination

Eliminating $`B`$ gives

```math
A(x'y-xy')=C'(y'z-yz').
```

Both differences are nonzero. Thus $`A`$ divides $`C' m_x D_{yz}`$ where $`D_{yz}=m_y m_z(y'z-yz')`$ is a fixed nonzero integer of polynomial size at the pair $`y,z`$. The integer $`A/\gcd(A,m_x)`$ divides $`C'D_{yz}`$. Its gcd with $`C'`$ is subpower, so it has at most $`N^{o(1)}`$ possibilities by the divisor bound. If $`m_x<N^{1-\delta}`$ this gives at most $`N^{1-\delta+o(1)}`$ possibilities for $`A`$ at that pair. The multiplicity hypothesis removes these edges at a power saving. Repeat cyclically. We now have all three denominators at least $`N^{1-\delta}`$.

The second solution also gives $`m_x\mid A m_y m_z`$. Consequently

```math
k_x=m_x/\gcd(A,m_x)\le N^{2\delta},\qquad
  \left|\frac{A}{\gcd(A,m_x)}\right|\le N^{3\delta+o(1)}
```

by (1), and we have both analogous estimates. Each of $`A/m_x,B/m_y,C'/m_z`$ therefore has at most $`N^{5\delta+o(1)}`$ possibilities. In

```math
(x m_x)\frac{A}{m_x}
  +(y m_y)\frac{B}{m_y}
  +(z m_z)\frac{C'}{m_z}=0
```

fix $`y,z`$. The nonzero coefficients give at most $`N^{15\delta+o(1)}`$ possible integers $`x m_x`$ of polynomial magnitude. Their divisors give only $`N^{15\delta+o(1)}`$ values of $`x`$. This contradicts the retained exponent three, proving the lemma.
