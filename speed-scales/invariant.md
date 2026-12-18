# Conditioning on the variables fixed by real time shifts

[Main results and proof index](README.md)

There is a further consequence of the same Hilbert space argument. Use the full limiting system of ordinary observations, chosen marks and counts in [§1 of the scale comparison](velocities.md#1-taking-a-real-shift-limit). Fix a scale $`M_N\ge B_N`$, extracting all normalized rows along a subsequence. Time changes have size $`u/(N M_N)`$ for $`u\in\mathbb Q`$. Let $`\mathcal I`$ be the sigma field of invariant events, modulo null sets. In particular it contains arbitrary countably many jointly observed sparse counts on sublists of speeds $`o(M_N)`$ with the original election.

## 1. A conditional first moment

For $`v\asymp M_N`$ use the selected winner counts of [the real position representation](real.md#4-real-translations-on-the-fast-band), including the permitted affine clocks. For any one such count $`X`$ of limiting mean $`m`$,

```math
\mathbb E[X\mid Z,\mathcal I]=m. \tag{1}
```

This also holds for the original bounded interval families on that speed band. Indeed the conditional Gram formula gives the same isometric embedding used in [the one-channel argument](velocities.md#3-a-slow-primary-with-just-one-channel-at-the-largest-scale). The whole image is orthogonal to all invariant variables in $`L^2`$ since its translations converge weakly to zero. Apply this to bounded ordinary multiples of $`X-m`$ and test against arbitrary bounded invariant functions. Products of these two types of tests generate the indicated conditioning by the monotone class theorem.

## 2. A mark whose column moves

Conversely take a primary for which $`R_N\asymp M_N`$, in the dimension and layer range of [the comparison](velocities.md). At any primitive column $`c`$ on this layer chosen measurably from $`Z`$, every bounded continuous test $`r_c`$ of its horizontal mark satisfies

```math
\mathbb E[r_c\mid Z,c,\mathcal I]
  =\mathbb E[r_c\mid Z,c]. \tag{2}
```

The proof by recurrence and conditional Bessel in [§4 of the comparison](velocities.md#4-a-primary-at-the-largest-scale-and-two-slow-channels) applies verbatim to an arbitrary bounded invariant variable $`H`$. This gives (2) by testing the conditional expectation. In particular the entire horizontal mark at this column is conditionally independent of all invariant variables given the ordinary data. Under this condition on $`R_N`$ the pair identity for two slow channels holds even with arbitrary bounded invariant tests in the following sense. For each integrable invariant random variable $`Y`$,

```math
\mathbb E[Y\mid Z,c,r_c]
  =\mathbb E[Y\mid Z,c].
```

To deduce this use truncation of $`Y`$ and (2) for all continuous tests of the mark. The ordinary conditional Gram formula evaluates the right side for the ordinary pair statistic.

These two consequences only require one countable invariant extension carrying the stated joint action and retaining the ordinary conditional Gram and two-column laws. In particular no minimality of the observation system is required.
