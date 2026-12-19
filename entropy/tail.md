# The spatial tail and the remote past

[Main results and proof index](README.md)

Use [the conditional law](defect.md#2-the-conditional-law) with its intensity $`\Theta`$ given the Pinsker factor $`\mathcal P`$. Write $`\mathcal T`$ for the completed tail outside increasing bounded time and finite mark windows, as in [Disclosure](../forecast/disclosure.md#1-statement), and $`\mathcal L`$ for the completed past tail

```math
\mathcal L=\bigcap_{n\ge1}\sigma(X\text{ on times below }-n)
```

with completion before intersection. In the definition of $`\mathcal L`$ there is no restriction on marks.

## 1. The two tails

We have

```math
\boxed{\qquad \mathcal L=\mathcal T=\mathcal P\quad
  \text{modulo null sets}.\qquad} \tag{6}
```

The inclusion $`\mathcal L\subseteq\mathcal T`$ follows from the time bounds of the windows. For $`\mathcal T\subseteq\mathcal P`$, each tail event has conditional probability zero or one given $`\mathcal P`$. Indeed under the fixed independent law in [Defect §2](defect.md#2-the-conditional-law), realize the process using one random variable per time atom and independent Poisson restrictions on the differences of successive finite windows. Each of these variables contributes finitely many points almost surely. Resampling any finite collection changes only finitely many points. The tail event has versions depending only on the exterior of each successive window. These countably many versions agree outside one null set, also under almost every conditional law. Thus such resampling leaves the event unchanged almost surely, by using a window containing all changed points. The event is independent of each finite collection of the variables and hence has probability zero or one. This proves the inclusion.

Finally any finite partition in $`\mathcal P`$ is a zero entropy observation for the process itself. By [the entropy argument of History §1](../sparse-prediction/history.md#1-no-new-information-about-the-future), each of its events is measurable in the past before every cutoff. That proof requires only time-one stationarity. Thus $`\mathcal P\subseteq\mathcal L`$.

In particular $`\Theta`$ is the natural predictable compensator. It is known before every time by (6), and it compensates the process even after initial enlargement by $`\mathcal P`$, since under each conditional law disjoint real-time increments are independent. This last assertion follows first on deterministic future intervals against tests of the earlier observations and $`\mathcal P`$, then by predictable approximation and the usual augmentation.

## 2. No diffuse time component

Take the projected process in a fixed finite ball and label window of [Cells §1](cells.md#1-entropy-of-a-ball). Its time-one entropy is finite by (2). Conditional on $`\mathcal P`$ it has independent restrictions on the integer unit intervals. For any finite partition $`V`$ of its configuration on $`[0,1)`$,

```math
H(V_{[0,n)})\ \ge\ H(V_{[0,n)}\mid\mathcal P)=n H(V\mid\mathcal P)
```

by stationarity and that conditional independence. Consequently $`H(V\mid\mathcal P)`$ is bounded by the entropy of the projected process, uniformly in $`V`$.

Take increasing generating finite partitions on the standard Borel unit-window configuration space. For a fixed conditional law the entropy on these partitions increases to the integral of the negative logarithm of the mass of the sampled singleton. Indeed the nested cells decrease to that singleton for a separating family. Monotone convergence and the uniform bound therefore give, for almost every conditioning value, an atomic conditional law with finite Shannon entropy on this window. Its conditional intensity is supported on countably many times. Take a countable exhaustion of the balls, speed labels, outside-prime denominators and time intervals. The union of the supports still has countably many times, and the full intensity $`\Theta`$ is carried by this union. Thus the diffuse Poisson part is absent. The full mark at a time may still carry infinitely many coordinates.

## 3. Conditional coverage

For a deterministic Borel window $`B`$ of finite intensity put $`b_s=\Theta(\{s\}\times B_s)`$. The conditional probability of no hit there is

```math
\prod_{s:b_s>0}(1-b_s).
```

Since $`\sum_s b_s`$ is finite almost surely, this vanishes precisely when some $`b_s=1`$. If $`X(B)\ge1`$ on an event in $`\mathcal P`$, then on that event there must be a certain time, measurable from every remote past. For instance one can choose the first time with $`b_s=1`$, since there are only finitely many. Every real-shift invariant event belongs to $`\mathcal P`$. The measurability just proved applies to the full process before any prescribed cutoff and requires neither future observations nor arbitrarily late observations near the target.
