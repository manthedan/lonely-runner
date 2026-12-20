# Two changes of width with specified labels

[Main results and proof index](README.md)

We use the [projection of Common Factors](../common-factors/projection.md) and its inverse, retaining which individual hits in a triple were chosen. For a pair of individual distinct-center hits the normalized measure at width $`S`$ uses $`S^{-2}dt`$. At fixed labels the integral is $`O(1/N^2)`$ by the individual pair estimate there. We only use this normalization at widths at most $`T`$. At any such width, call a hit at $`v`$ divisible at $`l`$ if $`l`$ divides both $`v`$ and $`n_v`$.

## 1. Narrowing

For a prime $`l`$ dividing $`d`$ suppose at most one hit of the triple is divisible at $`l`$. Write $`f`$ for the minimum of the three label valuations at $`l`$. It occurs at least twice. Indeed agreement with a unique minimum would force both higher hits divisible. In particular $`f`$ is read by taking the minimum at **any** two labels.

Write the original time as $`0\le t<1`$. There is a unique $`0\le i<l`$ giving

```math
n_v+i v/l^f\equiv 0\bmod l
```

at each of the three hits. It is determined by a label of level $`f`$, and works at all others by $`l\mid d`$. Take $`j`$ uniform modulo $`l^f`$ and send the time to

```math
t_0=(t+i/l^f)/l+j/l^f \pmod 1. \tag{6}
```

This produces the three hits at width $`S/l`$, with displacements and signed errors divided by $`l`$.

Suppose the original selected measure on any two of the three labels is bounded by $`C_0`$ times the individual normalized pair measure. For example take $`S=T`$ and select one triple per time on a measurable time set with measure $`T^{-2}dt`$. At the new width this domination holds with $`C_0/l`$. Indeed given the pair, both $`i`$ and $`f`$ use only that pair, and ordinary density increases by at most $`l`$. For $`f=0`$ the images of the $`l`$ possible digit branches in (6) lie in disjoint intervals of length $`1/l`$. For $`f>0`$, at a given image time and each $`i`$, exactly $`l^{f-1}`$ choices of $`j`$ can contribute before imposing any further tests, up to endpoints. This gives the same bound by the Jacobian, and the new normalization adds a factor $`1/l^2`$.

Hence we can exclude a new divisible hit among the three at cost $`O(C_0/l^2)`$ in total measure, since such a pair has normalized mass $`O(1/l)`$ by [the divisible pair bound](../gcd-digits/coordinates.md#3-divisible-hits). All three new reduced denominators are then full at $`l`$, and they are unchanged at the other primes. In particular the three ranks do not increase. If originally $`l^2`$ did not divide both a numerator and its label, that reduced denominator can only stay fixed or increase by a factor $`l`$.

## 2. Broadening

Suppose the minimum $`f`$ at $`l`$ is attained at least twice, with no condition on $`d`$. For uniform $`j\bmod l^f`$ take

```math
t_1=l t_0+j/l^f\bmod1. \tag{7}
```

All hits in the triple persist with displacements and signed errors multiplied by $`l`$, using the same real lifts for errors.

Assume no original hit in this triple is divisible at $`l`$. At each minimum label the reduced denominator stays unchanged, and at any higher label it loses exactly one factor $`l`$, after discarding $`O(1/l)`$ of the translator choices. Indeed when $`f=0`$ this is automatic. For $`f>0`$, use the numerator $`l n_v+jv/l^f`$ before translating back to the unit time interval. For a minimum label exclude the one class giving a multiple of $`l`$. For a higher label the valuation is one except possibly for one class of $`j`$ modulo $`l`$ when the label has level $`f+1`$.

Before normalizing for the new width, at fixed pair labels and specified target hits the ordinary density from (7) is bounded by $`1/l`$ times an original density bound. To check this take an input with specified hits at the two labels which will give the two target hits via (7), allowing all integer numerator lifts. At least one chosen label has level $`f`$. When $`f>0`$ its target numerator determines $`j\bmod l`$ because $`v/l^f`$ is a unit and $`v`$ itself divisible by $`l`$. After imposing this one condition use that the time map with fixed $`j`$ preserves probability. When $`f=0`$, the target numerator at the unit label determines one inverse branch out of $`l`$, since $`\nu_l(v)=0`$. At fixed target hits, the preimage numerators are specified for each branch. This argument also works at a single specified label of level $`f`$ when the exponent $`f`$ is already fixed. It permits new widths greater than $`N`$ by counting the individual real lifts.
