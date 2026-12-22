# Wave 62G · A necessary concentration for late arrival and an exact outlier law

Step 1 [definitions]. For \(k\ge3\) distinct positive real speeds divide by their minimum, obtaining \(1=v_1<\cdots<v_k\).
Put \(D=k+1\), \(d=1/D\). Let \(\tau\) be the first time in minimum-speed laps with
\(\|v_i t+\beta_i\|\ge d\) for every \(i\), or infinity if none. Here the norm is distance to the integers.
All starts are zero unless specified. Rational ratios give integer examples by clearing denominators.

Step 2 [uses 1]. At zero starts the earliest possible time is \(d\). Whenever a speed fails, jump to the right end
of its current open forbidden interval. No feasible point is skipped. On the original integer list the verifier keeps
wall time \(u/(Dv)\), tests by integer remainders and multiplies the answer by the minimum speed.
For each \(7\le k\le20\) it tests geometric and perturbed powers, prime multiples, Sidon offsets, divisor grids,
two clusters, interleaved powers and perturbed progressions, plus 25000 mutations targeting current first arrivals.
The maximum across 44240 structured tests and the seeded searches is \(765625/665999\) at seven.
These finite screens leave both unrestricted growth and the exact seven-speed supremum open.

## THM_W62G_CONCENTRATION

Step 3 [algebra]. Suppose successive deletions from a finite positive measure space remove fractions
\(a_j\in[0,1]\) of what remains, starting at \(j=0\). Set negative indices to zero and stop at extinction.
Suppose \(p_j\ge a_j(1-a_{j-1})\), with negative budgets zero. Extinction forces four consecutive budgets to sum to at least one.
Indeed take the first \(i+2\) with \(a_i+a_{i+2}\ge1\). Write \((u,v,w,x,y)=(a_{i-2},\ldots,a_{i+2})\).
Then \(u+w<1\) and
\[
\sum_{j=i-1}^{i+2} p_j\ge v(1-u)+w(1-v)+x(1-w)+y(1-x)
=1+v(1-u-w)+(1-x)(w+y-1)\ge1.
\]
Four is optimal for this implication. Fractions \((1,3,8,8,10)/10\) give minimal budgets
\((10,27,56,16,20)/100\), with every triple below one.

Step 4 [uses 1]. Fix an integer \(1\le M\le\lfloor k/2\rfloor\). Define
\[
h=D-2M,\qquad r=\lceil6k/h\rceil,\qquad Q=2Dr^2,\qquad T=2/(h+3).
\]
Assume every \([b,bQ^4]\), \(b\ge1\), contains at most \(M\) speeds. Allow arbitrary starts at speeds \(v\ge Q^2\).
We prove \(\tau<T\). Start on \([0,T)\) with Lebesgue measure and delete \([0,d)\), costing \(p_0=d/T\).
The minimum speed clears the rest since \(d<T\le1/2\).

Step 5 [uses 4]. Group the remaining speeds into bands \([Q^{j-1},Q^j)\), \(j\ge1\), with counts \(m_j\), retaining empty bands.
Partition \([d,T)\) into \(nQ^j\) equal half-open cells at level \(j\), where \(n=\lceil(T-d)Dr\rceil\).
Each level refines the preceding one. At level \(j\) delete every surviving cell meeting a forbidden interval
of any speed in band \(j\). For each responsible speed the whole cell lies within the corresponding enlarged interval
of phase radius \(e=d(1+1/r)\), since \(Q^j\) times the cell length is at most \(d/r\).

Step 6 [uses 5]. In band one only positive integer centers can cause deletions, as \(vt\ge d\) and starts vanish.
On \([0,T)\) their enlarged intervals for one speed cost at most \(2eT\). Indeed in phase coordinates the fraction up to any
positive endpoint increases during each hit and decreases between hits, with peaks \(2le/(l+e)\) at \(l+e\) for \(l\ge1\).
For \(j\ge2\), consider any cell surviving through \(j-2\). In particular, after stage zero \([d,T)\) is the union of the \(n\) level-zero cells. In phase coordinates for a band \(j\) speed its length is at least
\(Q(T-d)/n\ge Q/(2Dr)=r\), since \((T-d)Dr\ge1\) by Step 4.
On any interval of length \(s\ge r\), split into full periods and at most one remainder.
The enlarged hits cost at most \(2e(s+1)\le2es(1+1/r)\), for every start, including on each level-zero cell for band two.

Step 7 [uses 3–6]. Thus the mass removed at stage \(j\ge1\) is at most
\(p_j=2dm_j(1+1/r)^2\) times the mass after stage \(j-2\), taking initial mass for stage \(-1\).
Dividing by that mass gives \(a_j(1-a_{j-1})\le p_j\) as in Step 3.
Any four positive indices in succession contain at most \(M\) speeds. The first three contain at most \(M-1\)
because the minimum was set aside. Since \(2M((1+1/r)^2-1)<3k/r\le h/2\),
four consecutive positive budgets sum to less than \((2M+h/2)/D\le1\).
With stage zero included the sum is below \(((h+3)/2+2M-2+h/2)/D<1\).
The final survivors have positive measure, proving Step 4.

Step 8 [uses 4–7]. In particular at zero starts \(\tau\ge1/2\) forces a strict majority within a ratio \(Q^4\le(72Dk^2)^4\)
by taking \(M=\lfloor k/2\rfloor\). For fixed \(0<c<1/2\), \(M=\lfloor ck\rfloor\) gives \(Q=O_c(k)\) and \(T=O_c(1/k)\).
Thus for every fixed \(\epsilon>0\), adjacent ratios at least \(k^{(8+\epsilon)/k}\) give
\(\tau=O_\epsilon(1/k)\) for all sufficiently large \(k\). Choose \(4/(8+\epsilon)<c<1/2\),
so any \(M\) consecutive ratios multiply to more than \(Q^4\).

Step 9 [uses 4–8]. The fraction one half is asymptotically sharp with the allowed fast shifts.
For \(k\ge5\), \(m=\lfloor D/2\rfloor+1\), any ratio window factor \(B\ge2\) and horizon \(H>0\),
place \(k-m\) unshifted speeds starting at one with successive ratios above \(B\).
Place the others at \(N+j/N\), starts \(j/m\), \(0\le j<m\), with \(N\) above \(Q^2\) and above \(B\) times the previous maximum.
Every factor-\(B\) window contains at most \(m\) speeds. For \(0\le t\le H\) the translated grid \(Nt+j/m\)
gives some fast distance at most \(1/(2m)+(m-1)H/N<d\) for sufficiently large \(N\).
Rational choices suffice. Sharpness here concerns the shifted extension only.

## THM_W62G_OUTLIERS

Step 10 [uses 1]. Return to zero starts. Put \(R=(k+2)/k\), \(L=(2k+1)/k\), \(U=(2k+3)/k\).
In the phase variable a single speed forbids the open intervals \((j-d,j+d)\) about positive integers after time \(d\).
Their total logarithmic length in any \([a,La]\), \(a>0\), is at most \(\log R\), counting positive centers only.
To prove this, take the first hit \(j\), if any. Slide the window to start at \(j-d\) keeping its ratio.
A rightward slide loses only empty space. A leftward slide adds a fully forbidden segment and removes at most
the same logarithmic length of hits, as the right end originally exceeded \(j-d\) and \(L>R\).

Step 11 [uses 10]. The new right end reaches \(2j-d\) since \(L=(2-d)/(1-d)\).
Divide by \(j\). Good gaps from \(j+d\) through \(2j-d\) now occupy the central fraction \(1-2d\)
of each of the \(j\) equal subintervals of \([1,2]\).
Their integral of \(1/x\) is at least that over \([1+d,2-d]\).
Indeed contract their centers toward \(3/2\) by factor \(1-2d\) without changing lengths.
They now tile that single interval. At each common internal offset, symmetric center pairs have decreased
or unchanged reciprocal sum by convexity. Thus good log length is at least
\(\log((2-d)/(1+d))=\log(L/R)\), proving the bound.
It is exact at \(a=1-d\) and fails for every larger window ratio there because the second hit begins.

Step 12 [uses 10–11]. Fix \(1\le m<k\), \(B=R^m\le L\). Suppose \(v_{k-m}\le k/B\), with no upper restriction on the last \(m\) speeds.
In scaled time \(s=Dt\), the slow block clears \([1,B]\). Each other speed costs at most \(\log R\) there
by the ratio bound after enlarging the right end if needed, so the total budget is \(\log B\).
Covering \([1,B)\) would require positive overlap between intervals or a single interval containing the whole half-open window.
The former exceeds the budget. In the latter case the open interval begins strictly below one, so its endpoint ratio
exceeds \(B\ge R\), impossible for a positive center. Hence \(\tau<B/D\).

Step 13 [uses 12]. This is the exact unattained supremum for reals and integers.
Take rational \(1<z<R\) tending to \(R\), and speeds \((k+2)/z^i\), \(1\le i\le m\),
all above \(k/B\). Choose \(k-m\) distinct rational speeds in \([1,k/B]\) including one.
The first intervals \((z^i/R,z^i)\) cover \([1,z^m)\), giving the limit.
The same construction when \(L<B<U\) beats \(B/D\) under the same speed cutoff.
Indeed \(U\le k\), and the second interval of the first listed fast speed is \((Lz/R,Uz/R)\),
which for \(z\) close enough to \(R\) starts before \(z^m\) and ends beyond \(B\).

Step 14 [uses 13]. Such failures occur infinitely often just one outlier beyond the proved range.
Write \(f(k)=\log L/\log R\). Taylor expansion at zero in \(1/k\) gives
\(f(k)=k(\log 2)/2+C+O(1/k)\) for a constant \(C\), while \(\log(U/L)/\log R\to1/2\).
For each sufficiently large integer \(m\), take the first \(k+1\) with \(f(k+1)\ge m\).
Then \(0<m-f(k)\le f(k+1)-f(k)<\log(U/L)/\log R\), and \(m<k\).
Thus \(L<R^m<U\). The replay checks 1130 cases of Step 12 and 39 strict overruns for \(3\le k\le80\).
