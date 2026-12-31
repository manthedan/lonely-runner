# The interval condition survives simultaneous residue restrictions

Supplement to sprint5_differences (“Differences” below), written against commit fd415a45.
The numerical certificate and all ordinary-row arguments stay unchanged. This proof uses THM_SPRINT5_ROUGH_DIFFERENCES,
specifically the contradiction for the constraints in Differences Steps 2–11 including the frozen tree.

**Step 1 [claim].** Keep the size, height, ordinary misses or measure, and positive distance hypotheses of Differences Step 1.
For every integer P≥3 choose for every odd prime p≤P a positive power m_p of p and a subset W_p of units mod m_p of size ≥2m_p/3.
Optionally fix a positive power m₂ of two and a subset W₂ of its odd residues of size ≥m₂/3. With no restriction take m₂=2, W₂={1}.
Let J_W(P) consist of h in (9n/8,3n/2) obeying all these residue restrictions, K_W(P) its subset with λ(h)>1−1/P.
For an absolute c>0 we have

    liminf_{P→∞} inf_{m,W} liminf_{n→∞} min(r(J_W(P)),r(K_W(P))) ≥ c.

Each modulus and each choice of subsets are fixed before taking n→∞. In particular it suffices for two-grid stability
that one such fixed set J_W(P) or K_W(P) meets V in o(n) labels, by retaining the restrictions as P increases.
For an odd prime p≥5, concentration of all but o(n) selected h in the interval on multiples of p together with at most
⌊p/3⌋−1 other classes would therefore force stability. The claim also handles simultaneous restrictions at many primes.

**Step 2 [diagonal and tails].** Suppose the J_W bound fails. Follow Differences Step 5, using arbitrary witnessing
powers and subsets with P→∞. Replace the modulus by M=∏m_p and w by the fraction of allowed odd classes,
w=(2|W₂|/m₂)∏_{p odd}|W_p|/m_p. At each stage take n arbitrarily large after fixing M, with M²/n→0 and misses o(w²n²).
No lower bound on w as a function of P is needed.
In a fixed positive-length scaled interval, the limiting mean of Σ_{p>P,p|h}1/p among the allowed labels equals
Σ_{p>P}1/p²≤1/P. Truncate at R>P, apply CRT at every p≤R beyond P and bound the remaining total by 3n/R before normalization.
Let R→∞ at fixed M. Apply this on the entire interval and choose the diagonal n large enough that the mean is ≤2/P.
Hence good omitted odd pivots with λ→1 exist near any prescribed interior point as before.

**Step 3 [conditioned pairs].** In each of the 100 rectangles of Differences Step 10 sample independent uniform
residues of d,v of their prescribed parities modulo M, conditioned on h=v±d meeting all the restrictions.
Each marginal is uniform in its parity. At odd p the local transition is the average of |W_p| permutations
v=a∓d for a in W_p. The sum over all m_p permutations vanishes on centered functions. Thus the norm of the average
on centered functions is at most (m_p−|W_p|)/|W_p|≤1/2 by summing over the complement instead.
At two, use the m₂/2 odd translations or reflections between the two parity classes and get the same bound.
The tensor argument of Differences Step 6 applies unchanged.

Given these residues sample d,v independently in their respective intervals. Any common divisor prime is >P.
For each fixed filter the limsup probability of a common prime >P is at most Σ_{p>P}1/p² by CRT up to R, then the bound
O(1/(Rw)) beyond R, exactly as for the tail in Step 2. Take the diagonal n sufficiently large simultaneously for all 100 rectangles.
Joint omissions have probability tending to zero by the same counting as in Differences Step 6.
This supplies the same nonlinear inequalities and all linear inequalities still hold by Step 2. The same 334 leaf contradictions follow.

**Step 4 [product bound].** For K_W extend the chosen restrictions to BP by taking whole unit sets on added primes,
where B is an integer greater than 4 divided by the J_W lower bound. The additional fraction retained is ≥1/B in the limit,
by multiplying 1−1/p as in Differences Step 13. At most 1/B of those retained in the limit have λ≤1−1/P by Step 2.
This proves the displayed bound, and also positive denominator densities. No assertion is made for arbitrary filters depending on n.
