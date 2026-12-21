# Partition-regular systems in almost covers

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Suppose the rational return intervals of at most $`N`$ positive integer speeds almost cover the time circle at radius $`1/N`$. Unless many pairs have small reduced height, **every fixed partition-regular homogeneous linear system has many monochromatic solutions in every fixed finite coloring of the speeds**. The number has the full order given by the dimension of the rational kernel.

For instance, for any fixed $`k`$ there are at least $`\delta N^k`$ choices of $`k`$ speeds for which all $`2^k-1`$ nonempty subset sums are distinct speeds of one color. There are also many monochromatic arithmetic progressions with the difference itself a speed of that color. These statements concern exact equalities among the speeds. We can impose further conditions on the rational centers at the same time.

## 1. The alternative

Write

```math
p_N(V)=\Pr_\theta(\|v\theta\|>1/N\text{ for every }v\in V),
  \qquad H(v,w)=\frac{\max(v,w)}{\gcd(v,w)},
```

with uniform time $`\theta`$ modulo one and distance to the nearest integer. Fix $`\mu>b_*`$ for the [five-prime exponent](../three-omissions/README.md#1-weighted-triples) $`b_*=2.704189443\ldots`$. In particular $`\mu=2.7042`$ is allowed.

Let $`A`$ be a fixed integer matrix with $`s\ge1`$ columns satisfying the **columns condition**. That is, there is an ordered partition $`I_1,\ldots,I_t`$ of the columns into nonempty parts such that the sum in each part belongs to the rational span of columns in earlier parts, with the first sum zero. This characterizes matrices for which every finite coloring of the positive integers admits a monochromatic solution to $`A v=0`$, by [Rado's theorem, as stated in Sanders, Theorem 2.4](https://arxiv.org/pdf/1904.07581#page=5). The proof here uses only the displayed condition. Put

```math
r=s-\operatorname{rank}_{\mathbb Q} A.
```

Call positions $`i,j`$ equivalent if $`v_i=v_j`$ for every $`v\in\ker_{\mathbb Q} A`$.

**Theorem.** Fix also a number of colors $`q\ge1`$. There exist $`\delta>0`$, $`C<\infty`$ and $`N_0`$ such that for $`N\ge N_0`$ and $`V`$ a set of at most $`N`$ distinct positive integers with $`p_N(V)<\delta`$, at least one of the following holds.

1. At least $`\delta N^2`$ ordered pairs in $`V^2`$ have height at most $`N^{\mu-\delta}`$, and for some positive integer $`g`$,

```math
|V\cap g[1,N^{\mu-\delta}]|
  \ge N\exp(-C\log N/\log\log N).
```

Here $`g[1,L]`$ denotes the positive multiples of $`g`$ up to $`gL`$.
2. For each $`q`$-coloring of $`V`$, some color contains at least $`\delta N^r`$ distinct ordered solution vectors $`v\in V^s`$ to $`A v=0`$. In each vector, entries in inequivalent positions have height greater than $`N^{\mu-\delta}`$.

The power $`r`$ is best possible as a counting exponent, since some $`r`$ coordinates determine every solution. For injective solutions one should take a system with no equivalent distinct positions.

## 2. Simultaneous refinements

Fix positive integers $`h,K`$ and any $`\eta>0`$. We can choose the constants depending also on these parameters so that the **same** second conclusion has the following additional properties.

* For the given coloring there is one integer $`1\le e\le C`$ for all the counted vectors. Every coordinate is divisible by $`h`$, and

```math
b^e v_i\in V \qquad(1\le b\le K,\ 1\le i\le s)
```

all have the one specified color.
* Across inequivalent positions every pair of these entries, even at different powers, has height greater than $`N^{\mu-\delta}`$.
* Every one of these entries wins at most an $`\eta`$ fraction of its rational centers, even in the election within that color alone. For a speed $`u`$ the centers are $`n/u`$ with $`0\le n<u`$. It wins if no smaller speed in the color gives this same center modulo one.

Only the first alternative is needed when it holds. In the second, the parameters and the color may depend on the list and coloring. There is no restriction on the size of the original speeds.

One can prescribe any finite list of such systems and obtain the same color and exponent for them all, with the stated order of magnitude for each. Apply the theorem to their block diagonal matrix. Concatenating the partitions verifies the columns condition and the nullities add. Projecting to one component loses at most the product of the trivial counting bounds from all the others.

## 3. Examples and proof

For finite sums take variables $`v_J`$ for the nonempty subsets of $`\{1,\ldots,k\}`$ and equations $`v_J=\sum_{i\in J}v_{\{i\}}`$ for $`|J|\ge2`$. The kernel has dimension $`k`$. Group by $`\min J`$ in increasing order. Setting one singleton variable to one and all others to zero shows the columns condition for its group, and the different coordinate functionals are distinct. For an arithmetic progression and its difference use the entries $`x,x+y,\ldots,x+(k-1)y,y`$ with their defining linear equations, $`k\ge2`$. Put the progression entries in the first group and $`y`$ in the second. The count is of order $`N^2`$.

The [density theorem for nilmanifold tests](../schur/profile.md#1-profile-theorem) gives a lower bound on the number of usable small multiples of an index when averaged against any such test. We use this in three steps.

* [A finite coloring argument](coloring.md) places a full-rank copy of the system inside one color of a finite list of integer linear forms. We give the word argument, including the extra independence needed for counting.
* [Multiples at an index](multiples.md) preserves a positive lower bound after adding the requirements in §2. The ingredients are the [antichain estimate](../antichain/README.md#1-a-weighted-antichain-estimate) and multidimensional Szemerédi.
* [Counting on a box](counting.md) replaces arbitrary color indicators by functions controlled by nilmanifold tests. At almost every index of a small box at least one of the replacements has a fixed positive value. The finite coloring argument then gives the count, and the inverse theorem for Gowers norms transfers it to the original indicators.

The last step applies to nonproportional linear forms. Multiples of the same form in §2 are tested together at the preceding step.

## 4. Finite checks

Run [the exact checks](check_rado.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_rado.py
```

They test the kernel completion for 465 matrices, all 32,768 two-colorings of a finite set of coefficient vectors for the Schur equation, the exponent substitutions and the scaling of winning fractions. The asymptotic conclusions use the proofs above.
