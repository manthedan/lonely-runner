# Products with two positions in one class

[Main results and proof index](README.md)

Use [Classes](classes.md) and the three problems in [Descent](descent.md#1-three-excesses). Take one class at $`b\le H^{1+o(1)}`$, with a common-divisor part T and diffuse remainder U. Include any observed selection at this class in T by the fiber calculation of Classes §3, enlarging the common K if necessary. The two conclusions needed here are as follows.

* Any product with at least two positions in this class, except for the product entirely on T, has expected score at most the product of its three actual means plus $`o(1)`$. For the third position we allow the class itself or a whole list outside it with only $`o(N)`$ labels satisfying (1) of Classes for any subpower allowances.
* The change of winning means in T on electing internally within its W labels is $`o(1)`$. Also the class as a whole has negligible election losses to the outside list. In both assertions W needs just [Descent (1)](descent.md#1-three-excesses), and all means can use the original lists and masks.

For the first conclusion require two winner positions from W and a third winner or the stated raw selection. The class is assumed maximal for its W portion as in Classes §2, so the outside condition is available on all other W labels. If this fixed class has only an observed role it cannot have two positions in the products.

## 1. Diffuse labels

On U write

```math
Q_*=\prod_{p\mid b}p^{\nu_p(G)+\nu_p(b)},\qquad
q_v=Q_* /(Q_*,v).
```

Then $`e_v(b)\mid q_v\mid e_v(b)d_v`$. In fact the exponent at each $`p\mid b`$ is the sum of the exponents in $`e_v(b)`$ and $`d_v`$ since $`(a_v,d_v)=1`$. Thus all $`q_v\le H^{o(1)}`$ and no single $`H^{o(1)}`$ integer is their multiple on a positive fraction of N labels of U.

The [conditional Poisson law](../poisson-rows/README.md#1-the-law) holds on U with $`Q_*`$ as conditioning modulus. The conclusion remains valid for any specified divisor J of $`Q_*`$ with $`Q_*/J\le H^{o(1)}`$. We give details since $`Q_*`$ can be large. It suffices to prove the result at J, where the denominator hypotheses persist by $`q_v\mid(Q_*/J)(J/(J,v))`$. The set of primes dividing J is contained among the prime factors of b. Use $`L=\log H`$ and $`z=L^{1-1/\sqrt{\log L}}`$.

In [the divisor choice](../poisson-rows/README.md#2-choosing-the-divisor) let the frequency threshold $`\theta`$ decrease sufficiently slowly that $`\log(\max q_v)=o(\theta L)`$, including 1 in this maximum. Remove the powers occurring in the relative denominators on $`\theta N`$ or more labels per prime power, and all required powers at primes through $`\theta^{-1/2}`$ as there. The log cost is $`O((\theta^{-1}+\theta^{-1/2})\log(\max q_v))=o(L)`$. For $`p\le z`$ let $`B=\lfloor\exp(\sqrt{\log L}/2)\rfloor`$. Remove every remaining power at p when its exponent is at most B, and otherwise lower the exponent by an independent uniform integer from 0 to B. This costs at most $`O(z B\log L)=o(L)`$, regardless of the initial exponents. For fixed v the inactive-prime summand at p in (3) there has expectation at most $`1/((p-1)(B+1))`$ by summing a geometric series, taking zero for a prime removed entirely. Its total over $`p\le z`$ tends to zero. The sum over larger prime divisors of b tends to zero by [Lifts (2)](lifts.md#1-normalization). Thus the full (3) of that proof holds with loss $`H^{o(1)}`$ in the conditioning modulus. Multiples of the resulting divisor in U have negligible size by diffuseness.

The marked pair estimate on the original list is given by (1) of Descent. All other steps, the projection bounds, martingale calculation and generating functions, use only the preceding facts. They give the conditional law at the smaller divisor and hence at J. In particular we have conditional independence of the **counts of different center types** in the same sense as [Poisson rows, mixed §2](../poisson-rows/mixed.md#2-colors-at-a-common-center) for any fixed family of roles on U of unit cap at each center. Its proof reads the types at the least permitted label of each center before imposing intervals, and applies the colored conditional law with zero shifts. This needs only the same hypotheses just verified. Consequently the conditional expectation of any bounded test of these type counts differs from its expectation by $`o(1)`$ in $`L^1`$, uniformly for bounded test norms. The assertion for a single count without truncation follows by its bounded second moment.

## 2. Two positions inside and one outside

Put $`e_v=e_v(b)`$ here. Outside this class we can suppose with arbitrarily small loss by the pair cap that

```math
e_w\ge H^\eta\quad\text{or}\quad
a_w/b\ge NH^\eta \tag{1}
```

for some fixed $`\eta>0`$, by the outside hypothesis with diagonalization. For any count X of unit center cap on such labels, and any bounded function F of inside counts, including their distinct-center pair counts, we have

```math
\mathbb E FX=\mathbb E F\,\mathbb E X+o(1). \tag{2}
```

At a raw position use a fixed first-k truncation in speed order if it is X. Dividing by k for a fixed weight cap causes no difficulty.

In the second case of (1), $`w/(Gb)\ge NH^{\eta-o(1)}`$, whereas inside $`v/(Gb)\le NH^{o(1)}`$. Use the smoothing calculation of [Outer §2](outer.md#2-faster-speeds) with radius $`1/(Gb N^2 H^{\eta/2})`$, so the changed measure is $`H^{-\eta/2+o(1)}`$ and the weights per center after smoothing have the same bound. This needs only that every inside count uses intervals of the stated form.

In the first case sample from the prime powers dividing b as in [the sampling lemma](../poisson-rows/shifts.md#3-a-sampling-lemma). The modification is that a sampled $`p^j`$, of probability $`\log p/\log b`$, tests the power

```math
p^{\nu_p(G)+j}.
```

For a label v the probability of failing the test is at most $`\log q_v/\log b`$, where $`q_v=Q_* /(Q_*,v)`$. For a target w in the first case it is at least $`\log e_w/\log b\ge\eta/2`$, since each missing power counted in $`e_w`$ fails. Take k independent samples, $`k\to\infty`$ sufficiently slowly that $`k\log\max q_v=o(\log H)`$ for the inside labels and $`k\le\log\log H`$. For each fixed label the probability any sampled exponent is on either of the short ranges in the sampling lemma, within a factor $`k^2`$ of its p-power at that prime, is $`O(k^3\log(2k)/\log b)=o(1)`$. Indeed only $`p\le k^2`$ can occur and the shift in exponents does not change that count.

Hence for the lcm Q of some such samples, outside $`o(N)`$ exceptions per list, every inside v is a multiple of Q with

```math
p^{\nu_p(v)-\nu_p(Q)+1}\ge k^2\quad(p\mid Q),
```

and each outside order $`Q/(Q,w)`$ is a multiple of one of at most k prescribed prime powers of size at least $`k^2`$. The latter gives the projection parameter at most $`1/k`$ by a union bound, so the projected X tends to its mean in $`L^2`$ by [Projection cuts](../projection-cuts/README.md#1-the-projection-theorem). The inside test F differs from its projection by $`o(1)`$ in mean square. Indeed remove the exceptional labels, and change each of the at most k prime coordinates in turn. Per fixed inside label and coordinate the unscaled probability of a hit whose mark changes is $`O_C(1/(Nk^2))`$ by [the inactive-prime estimate](../poisson-rows/README.md#4-the-martingale-calculation), which applies to all masks depending on the gcd. Common shifts preserve the errors and comparisons of centers. The bound on F and the second moment bound on X handle all exceptions. This proves (2).

It follows that a product with two inside roles and one outside has the product upper bound. Apply the truncation and pair calculation in [Outer §4](outer.md#4-elections-and-scored-triples), using (2) directly with the actual masks of the inside roles. This argument uses the marked pair estimate on the other two roles since one is in W. Likewise the narrowing argument of that section proves negligible election losses between the whole class and its complement, using the internal W elections. This conclusion applies also on replacing the inside class by any sublist of its W positions.

## 3. Products inside the class

Use $`b_0=b/(b,K)`$ from Classes (5), with K common for T including any observed selection in this class. Every label in T is a multiple of

```math
Q_0=\prod_{p\mid b_0}p^{\nu_p(G)+\nu_p(b_0)}.
```

Indeed $`b_0\mid a_v`$ forces $`(b_0,d_v)=1`$. U is still diffuse at $`b_0`$ since $`e_v(b)\mid (b/b_0)e_v(b_0)`$. We apply §1 **afresh at $`b_0`$**. Removing from $`Q_*`$ the primes lost on replacing b by $`b_0`$ need not have small numerical cost.

For the election comparison between U and the W part of T, apply the narrowing argument of Outer §4. The inside count on T with internal election is a function of $`Q_0 t`$, and the U count with internal election has the conditional mean conclusion of §1 at this modulus. The product expectation factors after truncation, and then without truncation by uniform integrability. The lost mass is therefore negligible, proving the remaining election assertion with §2.

For mixed or centered scores involving U we use the actual containing masks. Decrease $`Q_0`$ at each prime $`p\le z`$ by at most $`\lceil 2\log L/\log p\rceil`$ powers, taking that many if possible and removing the power entirely otherwise. The resulting J has $`Q_0/J=H^{o(1)}`$. Any bounded test of the T hits differs from its projection given $`Jt`$ by $`o(1)`$ in $`L^2`$ when using counts, center comparisons or bounded functions of these. Indeed at a label v in T the sum of the probabilities at the inactive primes, in units of $`O_C(1/N)`$, is at most

```math
z L^{-2}+\sum_{p\mid b_0,\ p>z}1/p=o(1).
```

Use the same union bound as in §2. For a count X on T of unit center cap this gives approximation in $`L^1`$ as well by summing the changes of each label separately.

With one U position, the other two are in T. Truncate their distinct-center pair count as in §2. It is approximated by its projection to J. Pair its projection against the U count, using the conditional first moment from §1. The marked pair formula on the two T roles gives the desired product upper bound. With two U positions and one T position, first cap any raw role at the first k choices at its center. Truncate the pair count of U at a fixed cutoff. Its conditional expectation given $`Jt`$ agrees up to $`o(1)`$ in $`L^2`$ with its expectation by the conditional colored law of §1 and boundedness. The T count can be replaced in $`L^1`$ by its projection, which has bounded second moment at fixed k. Apply the marked pair formula on U. All truncation errors for the original scores tend to zero in the same order as in Outer §4. With three U positions use [the center-type argument](../poisson-rows/mixed.md#2-colors-at-a-common-center) directly. It uses the law in §1, the cap and uniform integrability of the winning squares. This finishes the product bound for every indicated case.
