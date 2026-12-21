# Flat projections at large individual defects

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Write $`b_v=Q/\gcd(v,Q)`$ for the denominator of $`v/Q`$ in lowest terms. A single large common factor of these defects gives an elementary restriction on the lifts of a projected center. We show that large **individual** defects suffice for cancellation even when their common divisor is one. The sizes of the original integers and the modulus are unrestricted.

## 1. The flat projection theorem

Take $`N\to\infty`$, at most $`N`$ distinct positive integer speeds $`V`$, and a positive integer $`Q`$, all allowed to vary. Use uniform time $`t`$ modulo one. Fix $`C_0>0`$ and use the count

```math
X(t)=\sum_{v\in V}\sum_{m\in\mathbb Z}
f_v(m)\,1_{I_v}(t-m/v),
  \qquad I_v\subseteq[-C_0/(Nv),C_0/(Nv)]
```

with intervals $`I_v`$ and nonnegative weights depending only on $`v`$ and $`\gcd(m,v)`$. Suppose the sum of the weights at each real center $`m/v`$ is at most one. This includes the count of hits $`\|vt\|\le1/N`$ after keeping just the widest interval at each center. The winner there depends only on the reduced denominator.

**Theorem.** Suppose all $`b_v\ge N^\epsilon`$ for a fixed $`\epsilon>0`$. Then

```math
\operatorname{Var}\big(\mathbb E[X(t)\mid Qt\bmod1]\big)
  =o(1).
```

More generally it suffices that all $`b_v\ge B`$ for some $`B=B_N\ge2`$ with

```math
\max(2,\log(\log N/\log B))
  =o(\log\log N).
```

Thus the bound holds at $`B=\exp((\log N)^{1-o(1)})`$, with arbitrary rate of approach of the exponent to one. For example $`B=N^{1/(\log\log N)^A}`$ works for every fixed $`A>0`$. Equivalently the sum of $`|\widehat X(Qk)|^2`$ over all nonzero integers $`k`$ tends to zero under the stated hypotheses.

**Limitation.** For every fixed $`\alpha<1`$ there are examples with every defect a prime at least $`\exp((\log N)^\alpha)`$, all speeds within a factor of two, and projected first absolute discrepancy bounded below. Thus one is the exact threshold in this logarithmic exponent. The theorem concerns counts with bounded total weight at each center.

## 2. Testing events

For any event $`F`$ measurable in $`Qt\bmod1`$, the conclusion gives

```math
\mathbb E[1_F X]=\Pr(F)\,\mathbb E X
  +o(\sqrt{\Pr(F)})
```

uniformly over the event, by Cauchy. In particular, suppose the speeds are partitioned into two lists, one consisting of multiples of $`Q`$ and the other satisfying the defect hypothesis. If the merged count of the latter has mean at most $`1-\delta`$ with $`\delta>0`$ fixed, the miss probability on the multiples is at most the miss of the whole list divided by $`\delta`$, plus $`o(1)`$. Indeed take $`F`$ to be the miss of the multiples and bound a hit of the remaining speeds by their merged count. No density of multiples is required here.

The result applies to a sublist retaining weights from a larger election if those weights still satisfy the hypotheses. It does not give the same conclusion for arbitrary individual intervals chosen separately at each numerator.

## 3. Proof and checks

* [The incidence law](setup.md) uses the [weighted projection estimate](../wide-grids/projection.md) to select one band. In this band two independent random integers describe the incidences and the occupied lifts.
* [The information in a spare part](scores.md) shows that one of these integers reveals a short list for the prime divisors of a quotient. A reversible walk controls very unlikely bits. The ordered conditional probabilities then control what changes after deleting one prime from the quotient. A second moment with leading constant one forces the information in the quotient to be small.
* [Divisor windows](windows.md) contradict this short list by bounding the chance that the other integer has a divisor in any one of the resulting intervals.
* [Examples](examples.md) allow several replacements in the [earlier obstruction](../center-frequency/projection-example.md). The possibility of many replacements on a single projected fiber explains the range of exponents in the limitation.

Run the finite checks with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_examples.py
python3 -IB check_incidence.py
python3 -IB check_order.py
```

The [incidence check](check_incidence.py) tests the conditional identities, the walk, the two changes of variables with the same label and the conditional three-prime probabilities. The [ordered check](check_order.py) uses the exact prefix likelihoods and both orders of prime deletion. The [example check](check_examples.py) counts the sums of removed band indices and verifies the multiplicity of central witnesses.
