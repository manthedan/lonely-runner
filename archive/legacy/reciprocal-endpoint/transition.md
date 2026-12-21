# Six reciprocal terms at many moduli

[Main results and proof index](README.md)

This chapter supplies the remaining argument for $`1/3<\alpha<1/2`$, $`D=NH^2`$, as well as all heights $`D>NH`$ for $`\alpha=1/2`$. We write

```math
t=1/a-1/b+1/c,\qquad
t'=1/a'-1/b'+1/c'.
```

**Lemma 2.** Fix $`\delta>0`$. There cannot be $`\gtrsim H^2`$ distinct positive integers $`d\ge H^{3+\delta}`$, each dividing the cross-multiplied numerator of $`t-t'`$ for $`\gtrsim H^4`$ ordered sextuples of positive integers $`\lesssim H`$ prime to $`d`$ for which $`t\ne t'`$.

## 1. The square-root coefficient size

Suppose $`\alpha=1/2`$, so $`H^2=N`$. At each $`y`$ from [Rows (5)](../reciprocal-pivot/rows.md#3-passing-to-units) choose any one representative $`r`$. Use its $`\gtrsim H`$ denominators, each prime to $`n`$. Take the $`\gtrsim H^3`$ triples $`a,b,c`$ of such denominators with pair gcds $`\lesssim1`$ as in [the local calculation](../reciprocal-pivot/triples.md#1-the-local-calculation). Each rational value $`t`$ occurs with subpower multiplicity by the denominator argument there.

To the triple attach the integer

```math
u(r,a)-u(r,b)+u(r,c).
```

This lies in $`\mathcal X-\mathcal X+\mathcal X`$, of size $`\lesssim N`$ by [Differences §3](../reciprocal-pivot/differences.md#3-a-bound-for-the-representatives). By Cauchy we have $`\gtrsim H^6/N=H^4`$ ordered sextuples giving the same integer for the two triples. We can exclude $`t=t'`$ as rationals at cost $`\lesssim H^3`$. On the others we have

```math
t\equiv t'\bmod n,\qquad
|t-t'|\lesssim1/(H L).
```

The residue bound follows from (5) since $`r`$ is a unit. The real bound follows from $`|r(t-t')|\lesssim n`$ since either $`L\lesssim1`$ or $`r\asymp_* H D`$ on any subsequence where $`L`$ grows by a power, as in [Differences §2](../reciprocal-pivot/differences.md#2-application-to-one-class).

There are $`\gtrsim N=H^2`$ different $`n`$ since $`n\mid y`$ with $`y/n\lesssim1`$. We may take $`L\lesssim1`$ while retaining $`\gtrsim H^2`$ such moduli. Indeed for $`L\ge N^\theta`$ with any fixed $`\theta>0`$, fixing five denominators leaves $`\lesssim 1+H N^{-\theta}`$ choices of the sixth by the real bound. Each of these sextuples with $`t\ne t'`$ supplies subpower many moduli by divisors of its nonzero cross-multiplied numerator. Thus a power-small fraction of the moduli could have $`L\ge N^\theta`$. Decrease $`\theta`$ slowly.

Now $`n\asymp_*D`$ is larger than $`H^3`$ by a fixed power since $`\mu>3/2`$. This contradicts Lemma 2, proving Theorem 1 in this case.

## 2. The transition in the divisor count

Take $`D=NH^2`$ with $`1/3<\alpha<1/2`$, hence $`NH<D<H^5`$ by powers. We use [the local calculation for sums of reciprocals](../reciprocal-pivot/triples.md#1-the-local-calculation) at $`J=3`$. Given sufficiently small $`\epsilon>0`$, we seek [the saving (10)](../reciprocal-pivot/triples.md#2-the-remaining-denominators) on $`B E(d,K)^2`$ for $`B\ge N^\epsilon`$, for $`\gtrsim N`$ of the labels $`y`$. Recall $`d\mid n`$, $`1\le K\le L`$, $`B=dK`$. Fix the common subpower bounds in that calculation, including the allowed sizes and multiplicities and the interval constant. Use $`J=3`$ throughout, so $`E`$ uses two independent triples and no other denominators.

If no fixed power saving holds on at least half the labels along the sequence, pass to a subsequence with $`\gtrsim N`$ labels each witnessing $`B E(d,K)^2\gtrsim1`$ for some allowed data. Indeed take the median over the labels of the supremum of the left side. The local bounds (9) require $`B\asymp_*H^4`$, whence $`E(d,K)\gtrsim H^{-2}`$. Exact equality of the two sums accounts for at most $`\lesssim H^{-3}`$ by the denominator argument there. Thus we have $`\gtrsim H^4`$ sextuples at each $`y`$ with

```math
t\ne t',\qquad t\equiv t'\bmod d,\qquad
|t-t'|\lesssim1/(H K).
```

As

```math
y/d\lesssim D/B\asymp_* N/H^2,
```

there are $`\gtrsim H^2`$ different $`d`$.

In fact we may require $`K\lesssim1`$ while retaining $`\gtrsim H^2`$ such $`d`$. For any fixed $`\theta>0`$ the total number of ordered sextuples satisfying the real test with $`K\ge N^\theta`$ is $`\lesssim H^5(1+H N^{-\theta})`$, fixing five entries and then using spacing for the remaining reciprocal. Each with $`t\ne t'`$ supplies subpower many divisors, so only a power-small fraction of the $`d`$ could have been obtained in this way. Decrease $`\theta`$ slowly. But now $`d\asymp_*H^4`$, contradicting Lemma 2 with $`\delta=1/2`$.

This proves the required saving after retaining at least half the labels. The rest of the proof of Theorem 1 in this case is [A random ratio](../reciprocal-pivot/ratio.md) and [Steps](../reciprocal-pivot/steps.md). As usual in that argument, apply the common bounds to the denominator sets from its dependent random choice and take $`\epsilon`$ to zero slowly after the fixed $`\epsilon`$ estimate.
## 3. Encoding the six terms

Suppose Lemma 2 fails. Retain $`\asymp_*H^2`$ moduli and the resulting $`\gtrsim H^6`$ pairs of moduli and sextuples. Each sextuple occurs with only subpower multiplicity by $`t\ne t'`$. Thus we may require that all six entries have size $`\asymp_*H`$, all pair gcds are subpower, and $`a\ne b`$. Indeed the number violating a size or gcd restriction by a power is power-small by elementary counts, and we may use diagonal choice.

Write

```math
x=\frac1{a'}-\frac1{b'}+\frac1{c'}-\frac1c,\qquad
U=\frac1a-\frac1b,\qquad
x\equiv U\bmod d. \tag{3}
```

Use reduced fractions $`x=X/Y`$, $`U=A/B`$ with positive denominators. Then

```math
\begin{gathered}
|X|\lesssim H^3,\qquad Y\asymp_*H^4,\qquad
|A|\lesssim H,\qquad B\asymp_* H^2,\\
(Y,d)=(B,d)=1.
\end{gathered}
```

The denominator sizes and subpower multiplicities of $`x,U`$ as functions of their four and two entries follow from the same pairwise gcd argument as in [the local calculation](../reciprocal-pivot/triples.md#1-the-local-calculation).

At fixed $`x,d`$ there is at most one value of $`U`$, since two eligible such values congruent modulo $`d`$ have cross-multiplied numerator difference $`O(H^{3+o(1)})<d`$. Hence we have a graph with $`\gtrsim H^6`$ edges on lists of $`\asymp_* H^4`$ values $`x`$ and $`\asymp_* H^2`$ moduli $`d`$, with one rational $`U(x,d)`$ per edge.

Call a pair $`(d,U)`$ a block. There are $`\lesssim H^4`$ blocks. Two distinct rows $`x,x'`$ occur in only $`\lesssim1`$ common blocks by the divisor bound on the numerator of $`x-x'`$. Also each block contains at most $`\lesssim H^2`$ rows. Indeed fix $`a',b'`$ and solve for $`1/c'-1/c`$ modulo $`d`$. As for $`U`$, the residue specifies this rational exactly, leaving subpower many choices by the pairwise gcd bound. These two facts apply to every subgraph.

We next give a [rational description of many edges](chart.md) and then use both block bounds in [the incidence argument](incidence.md).
