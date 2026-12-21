# Comparable speeds in the harmonic obstruction

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We strengthen the [obstruction after a prescribed deletion](../turan-box/README.md#2-two-obstructions) by requiring all speeds to lie in a fixed ratio range. This version allows some pairs of small reduced height. Even their total number divided by the number of labels tends to zero.

## 1. Statement

Use $`N=2m^2`$ with $`m\to\infty`$. For a set $`V`$ of positive integers let $`E_+(V)`$ count ordered quadruples with equal pair sums and put

```math
H(v,w)=\frac{\max(v,w)}{\gcd(v,w)},\qquad
L=\lfloor N/3\rfloor,\qquad
\Lambda(V)=\{\pm kv:v\in V,\ 1\le k<L\}.
```

**Theorem.** For every prescribed nonnegative integer budget $`s_N=o(N)`$ there are lists $`V\subset [N^4]`$ with $`|V|\le N`$, $`\max V\le2\min V`$,

```math
E_+(V)=o(N^3),\qquad
\#\{(v,w)\in V^2:v\ne w,\ H(v,w)< N^{4/3}\}=o(N), \tag{1}
```

such that for every $`W\subset V`$ with $`|V\setminus W|\le s_N`$ there is a real trigonometric polynomial $`P`$ on the probability circle with

```math
\operatorname{supp}\widehat P\subseteq\{0\}\cup\Lambda(W),\qquad
\int P=1,\quad P(0)=(1/2-o(1))N,\qquad
\|\max(0,-P)\|_2=o(1). \tag{2}
```

The errors are uniform in $`W`$. In particular the [proposed Turán inequality](../turan-box/README.md#1-the-criterion) fails on each resulting spectrum. This leaves open a deletion of $`o(N)`$ labels at a rate chosen from the list itself. All the lists constructed here have miss probability bounded away from zero.

Our main device is averaging dilations with enough small divisors to match the scales of short projected directions. The [previous construction](../turan-box/construction.md#4-labels-for-the-second-theorem) gave a uniform lower bound on all pair heights but allowed a large range of speeds.

## 2. Proof and tests

1. [Densely spaced divisors](divisors.md) selects a set of dilations of density at least a negative power of a logarithm.
2. [The labels](labels.md) assigns one label per ordinary direction and a few alternatives on the short directions. It proves (1).
3. [The polynomial](polynomial.md) matches every needed harmonic through one of these alternatives. It controls the squared cost of discarding directions through deletions and of ignoring the very shortest projections.

Run the [finite checks](check.py) using Python 3.10 or later with assertions enabled.

~~~sh
python3 -IB check.py
~~~

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
