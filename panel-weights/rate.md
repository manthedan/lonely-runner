# Quantitative estimates at the output

[Main results and proof index](README.md)

## 1. Unequal levels

We first make one further rate change to [Stable Orbits, Lemma 1](../stable-orbits/rate.md). In the notation of that result, for $`\delta=1/2`$, the bound improves to

```math
O_{C,T}((\log P)^{-\sigma_0}) \tag{3}
```

for some absolute $`\sigma_0>0`$.

Here are the details of the parameter substitution. As there restrict the lost prime to $`[P,P^{9/8})`$, putting $`H=\log\log P`$. It suffices to rule out mass at least $`\exp(-\zeta H)`$ on this range for some sufficiently small absolute $`\zeta>0`$, by geometric summation. Use [its weaker earlier test (2) and Cauchy (3)](../stable-orbits/rate.md#1-the-weaker-earlier-agreement-test) with the same $`c_*>0`$. In place of $`H^D`$ in [the proof with power losses](../stable-orbits/rate.md#2-the-power-losses-in-the-proof) use

```math
Z=\exp(100\zeta H),\qquad \lambda=1/Z,\quad
B_0=P^{1/Z},\quad K=\lceil Z\rceil,
```

where $`B_0`$ is the cutoff called $`B`$ there. All other block parameters, in particular $`h\in[H/2048,H/1024]`$ and $`b=32h`$, stay unchanged. Write $`Z^{O(1)}`$ for powers with absolute exponents.

* Take $`100\zeta<1/4`$. Then $`\log\log B_0=(1-100\zeta)H>16b`$ and all comparisons separating the blocks remain valid. The displacement and logarithm cuts cost $`O(1/Z)`$ by the pair bounds. The square, two-divisible and residue cuts still save more than any exponential in $`H`$.
 The weaker test costs $`O(\exp(-cH))`$ for absolute $`c>0`$ independently of $`\zeta`$. As in the cited proof the choices of $`Y`$ and type number $`O(H)`$. Thus the mass after choosing them and projecting is at least $`\exp(-2\zeta H)`$ for a choice of $`Q`$ with $`\mathcal E_s R_s^{1/10}\le Z`$ and on $`R_s\le K`$. The two averaged moment cuts cost $`O(Z^{-1/10}+Z^{-1})`$ as fractions of reciprocal mass.
* In [the coupling](../split-anchors/truncation.md#2-a-coupling) this puts the mass (4) there at least $`\exp(-6\zeta H)`$ if even half the selected mass requires the count truncation. Estimate (5) there costs $`Z^{O(1)}(Q^{-1/2}+P^{-1/5})`$ by the polynomial dependence on $`K`$. This saves more than any exponential in $`H`$ even after multiplication by the size of $`\mathcal A`$, since $`\log Q\ge\exp(32h)`$ and $`\log|\mathcal A|\le\exp(2h)`$. Each prime in $`\mathcal A`$ outgrows every exponential in $`H`$, so the individual irregularity savings in [§3 there](../split-anchors/truncation.md#3-counting-colors-at-the-earlier-primes) absorb the new powers of $`K`$.
* In [the independent pairing](../split-anchors/recovery.md#1-pairing-two-inputs) the reference mass per label pair is $`O(Z)`$ and [the rough count](../late-primes/pairing.md#1-independent-extensions) uses $`Z^2`$ in place of $`H^{20}`$. Its first moment is at least $`\exp(-3\zeta H)`$, so the paired mass is between $`Z^{-O(1)}`$ and $`Z^{O(1)}`$. The altered radius comparison introduces at most $`O(Z^2)`$ in the output bound, just as in Stable Orbits. All the earlier separation and recovery estimates absorb these powers of $`Z`$ as in the preceding step.

Thus in both comparisons the final upper tails [used in §3 there](../stable-orbits/rate.md#3-the-shared-contradiction) have bounds $`Z^{O(1)}\exp(-c' H)`$, where $`c'>0`$ is absolute and fixed by $`c_*`$ and the block fractions. Choose $`\zeta`$ small enough that these tails are negligible relative to the respective mass lower bounds and that the earlier exponential exceptional costs are negligible as well. The contradictions prove (3).

## 2. Averaged width bounds

Use now [Last Prime, Input §2](../last-prime/input.md#2-two-window-averages) with $`L=\log N`$ and $`B`$ the largest power of two at most $`(\log L)/128`$. Thus $`Q`$ has $`\log\log Q\in[B,2B)`$, $`s=T/Q`$, and the two averages are

```math
\mathcal L_1=\frac1B\sum_Q Q^{-1}\mathcal E_s,\qquad
\mathcal L_2=\frac1B\sum_{\exp(4B)/4\le m\le4\exp(8B)}
m^{-1}\mathcal E_{s 2^{-m}} \tag{4}
```

with $`m`$ integral and $`Q`$ fixed in the second. At width $`w/N`$, $`\mathcal E_w`$ uses $`w^{-2}dt`$ summing over ordered pairs of distinct hit centers and $`\nu_w`$ uses the same measure counting individual label pairs at different centers. Write $`R_w`$ for the total number of hits.

Take the event $`E(P)`$ of [Stable Orbits, Lemma 2](../stable-orbits/windows.md) with $`U=16`$ as a lower bound on primes and upper cutoff $`\exp(\exp(B/4))`$. Thus three hits $`z,v,x`$ at different centers witness it if some prime $`P\le r`$ through the cutoff has

```math
v_r(z)>v_r(v),\qquad r\mid n_z,\qquad r\nmid D_{xz}.
```

Here $`v_r`$ denotes valuation. For some absolute $`\sigma>0`$ we have

```math
\mathcal L_2(E(P))\ll(\log P)^{-\sigma}
  \qquad(P\ge16). \tag{5}
```

Indeed in Lemma 2 use (3) to bound the width-$`T`$ event after projection. The proof there for $`\mathcal L_1`$ works with a center cutoff $`(\log P)^{\sigma_0/4}`$, giving a saving of a fixed power of $`\log P`$ even after Cauchy. The omission at the later prime there costs $`O(Q^{-1/100})`$ before averaging. The same proof works in any later block with parameter at least $`B`$. To obtain (5), group the widths with denominators $`T/w`$ in $`[2^j,2^{j+1})`$ as in [Last Prime, Average §1](../last-prime/average.md#1-uniform-moments). Each weight is $`O(1/(Bj))`$, each group has at most one term, and the reciprocal sum over primes $`Q'`$ in $`[2^{j-1},2^j)`$ is $`\gg1/j`$. The test persists at width $`T/Q'`$ by inclusion, at a factor at most 16 in the measures. All these $`Q'`$ lie in boundedly many dyadic log-log blocks of parameters at least $`B`$, as required.

At each width use the maxima over hit pairs at different centers

```math
\mathcal W=\max_{v,w}\exp\left(24\sum_{r\mid D_{vw}}1/r\right),
  \qquad
\mathcal H_P=\max_{v,w}\sum_{P\le r<P^2}1_{\{r\mid(v,n_v)\}},
```

taking zero for an empty maximum. For every fixed $`a>0`$,

```math
\mathcal L_2(\mathcal W^a+\mathcal H_P^a)\ll_a1. \tag{6}
```

Indeed under every individual-pair measure the exponential moments at arbitrary fixed parameters of either sum inside the maxima are bounded uniformly. For the first expand the exponential as a product over primes and apply the individual-pair bound for each squarefree divisor.
 This gives a convergent product with factors $`1+O_a(1/r^2)`$. For the second use [the divided pair bound](../common-factors/projection.md#1-windows-and-pair-integrals) and factors $`1+O_a(1/r)`$ over a range of bounded reciprocal sum. To pass to the maxima, below count $`R_w\le A`$ charge a witnessing individual pair with factor $`A^2`$ for the distinguished centers. For the complementary range use the bounded averaged moment of order $`1/10`$ from Last Prime. Taking $`A`$ a high power of a tail threshold and the individual moments sufficiently high gives every polynomial tail needed for (6).
