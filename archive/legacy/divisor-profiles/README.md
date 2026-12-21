# Divisor profiles and a bound on separated divisibility tests

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Let $`V=V_N`$ consist of at most $`N`$ distinct positive integers. Write $`p_N(V)`$ for the probability that at uniform time $`t`$ modulo one every $`v\in V`$ satisfies $`\|vt\|>1/N`$, where $`\|\cdot\|`$ denotes distance to the nearest integer. An almost cover has $`p_N(V)\to0`$. All sublists keep the parameter $`N`$. There is no speed bound in this note.

## 1. A consequence requiring no choice of probability law

For a positive integer $`D`$, put

```math
B(D)=\{v\in V:D\mid v\},\qquad
w(D)=\sum_{\ell\mid D,\ \ell\ \mathrm{prime}}1/\ell.
```

**Theorem 1.** There are absolute $`\eta>0`$, $`L<\infty`$ and $`N_0`$ with the following property. If $`N\ge N_0`$ and $`p_N(V)<\eta`$, then among any $`L`$ positive integers $`D`$ with $`w(D)<\eta`$, two have

```math
|B(D)\mathbin{\triangle} B(D')|
  \le (11/24-\eta)\,|V|.
\tag{1}
```

The left side counts the labels divisible by exactly one of the two integers. On minimal almost covers the bound becomes $`(4/9+\epsilon)|V|`$ for each fixed $`\epsilon>0`$ and families of sufficiently many tests with $`\max w(D)=o(1)`$. See [the packing proof](packing.md) for the quantifiers and a rigidity statement about the common prime that can occur.

The proof uses a [matroid on simultaneous returns](../divisibility-panels/README.md). We allow different labels to have different divisibility probabilities. Dependencies then occur only among equal probabilities. An expansion by subsets containing no broken circuit lets us condition on all other probabilities missing, even if their hit counts have no exponential moment.

## 2. The profile theorem

For each $`N`$ take a finite probability law on positive integers $`D`$ with $`\sup_D w(D)=o(1)`$ on its support. Define

```math
d(S)=\Pr(D\mid v\text{ for every }v\in S),\qquad
a_v=d(\{v\}).
```

Assume

```math
\sum_{v,u\in V}|d(\{v,u\})-a_v a_u|=o(N^2).
\tag{2}
```

At each rational center $`n/v`$ elect the least speed giving that center. Its interval of radius $`1/(Nv)`$ contains all competitors there. Let $`\alpha_v`$ be the fraction of numerators modulo $`v`$ won by $`v`$. Pass to a subsequence with weak limits

```math
\frac1N\sum_v\delta_{a_v}\to\nu,\qquad
  \frac2N\sum_v\alpha_v\delta_{a_v}\to\mu
```

on $`[0,1]`$. Write $`m_b=\mu(\{b\})`$. We have $`\mu\le2\nu`$ and $`\nu([0,1])\le1`$.

Say a finite set $`S\subset[0,1]`$ **suffices** if, for each fixed $`\epsilon>0`$, the original winning intervals from labels with $`\operatorname{dist}(a_v,S)<\epsilon`$ almost cover. Equivalently one can shrink the neighborhoods sufficiently slowly and retain almost coverage. There is no new election in this definition.

**Theorem 2.** There is an absolute $`c>0`$ such that on any almost cover satisfying (2) at least one of the following holds.

1. $`m_0>1+c`$.
2. $`\{1\}`$ suffices.
3. $`\{1,b\}`$ suffices for some $`b=1/Q`$, where $`Q\ge3`$ is a prime power, and $`(1-b)m_b>1+c`$.

The first case makes no assertion about coverage by the labels near zero. In the third case the labels near one may still matter. In particular the theorem does not prove [concentration on a single grid](../mixed-subcover/README.md) at arbitrary height.

## 3. Proof guide

* [Marked returns at one and two times](marks.md) gives the conditional first-moment identity from divisor sampling. It allows an arbitrary record of hits with limiting frequency one.
* [Independent tuples and absence](absence.md) proves the direct sum by frequency, the conditioning formula and the third-moment bound away from reciprocal prime powers.
* [Eliminating groups](elimination.md) applies the formulas to an almost cover. A two-time estimate deals with frequencies near zero. A cubic inequality tests the remaining heavy group.
* [Divisibility tests](packing.md) proves Theorem 1 and compares profiles on minimal almost covers.

## 4. Finite checks

Run the [exact finite tests](check.py) with Python and assertions enabled.

```sh
python3 -IB check.py
```

They illustrate the closure and cancellation identities, the comparison of two incidence matrices and the numerical inequalities in the proof. The limiting arguments are separate.
