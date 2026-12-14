# How many payroll snapshots identify three trajectories?

Three equally weighted cohorts have pay trajectories $x_1(t),x_2(t),x_3(t)$, each a real polynomial of degree at most $r$. A survey retains just the three ordered pay values, including multiplicities. No employee identifiers link one date to the next. A schedule identifies the trajectories if the entire sequence of snapshots determines the three polynomials up to one global permutation. This is a noiseless question about observing all three empirical order statistics.

| Degree $r\ge2$ | What the survey can guarantee |
|---|---|
| Any $2r+2$ dates | Some distinct triples give the same snapshots. |
| Generic $2r+3$ dates | Every triple is identifiable. The excluded schedules lie in the zero set of a nonzero polynomial. |
| Any $3r+1$ distinct dates | Every triple is identifiable. Some set of $3r$ dates fails. |

For cubics, **every eight dates fail**. Nine consecutive dates also fail. But the nine integer dates $0,1,3,4,5,7,9,14,15$ work, and 15 is the smallest possible span for a successful nine-date integer schedule. In the failure examples both models can even have the same mean and variance for all real times. Adding the same sufficiently steep affine trend to every trajectory makes all six pay curves positive and increasing on any bounded study window.

The starting points were quantile regression, manpower systems, and canonical structure. For linear motion this is a version of discrete tomography in intercept-slope space. Symmetric measurement equations also appear in association-free tracking. The polynomial factorization below is the real-line conjugate-root ambiguity of one-dimensional phase retrieval. Those tools precede this note; priority of the sharp degree-dependent schedule counts has not been established. [Discrete X-ray bounds](https://arxiv.org/abs/1406.0781) · [Symmetric measurement equations](https://publikationen.bibliothek.kit.edu/en/1000073072) · [Conjugating roots in phase retrieval](https://doi.org/10.1007/s00605-022-01716-y)

## Two complex factors control every ambiguous schedule

The sum of the three observed values at a date determines their mean there. More than $r$ dates fix this polynomial globally. Subtract the common mean, put $\omega=e^{2\pi i/3}$, and write the centered triple as
$$
     2\Re U(t),\quad 2\Re(\omega U(t)),\quad 2\Re(\omega^2 U(t)).
$$
Every ordered centered triple has such a complex polynomial $U$ of degree at most $r$: its first component fixes the real part and the difference of the other two fixes the imaginary part. The monic cubic whose roots are the three snapshot values is
$$
    y^3-3|U(t)|^2y-2\Re(U(t)^3).
$$
Suppose two triples agree at more than $2r$ distinct dates. Their complex polynomials $U,V$ have equal squared moduli identically by degree. For a polynomial $G$ let $G^*$ conjugate its coefficients. Thus $UU^*=VV^*$. The zero triple is uniquely determined in this situation. Otherwise remove a common divisor $F=\gcd(U,V)$, leaving coprime polynomials $G,H$. Then $GG^*=HH^*$ implies $G\mid H^*$, and $G,H$ have the same degree. So $H$ differs from $G^*$ by a unit-modulus constant. Adjusting the phases of $F,G$ gives
$$
                 U=FG,\qquad V=FG^*,\qquad \deg F+\deg G\le r.
$$
Their cubic invariants differ by $\Re(F^3G^3)-\Re(F^3\overline{G^3})=-2\Im(F^3)\Im(G^3)$ on the real line. If this polynomial vanishes identically, the two monic snapshot cubics are identical in $\mathbb R[t,y]$, and unique factorization of their linear factors in $y$ gives the same trajectories up to order. Conversely, for any $F,G$ with both imaginary-cube polynomials nonzero, these formulas give distinct triples. Their complete set of agreement times is exactly
$$
              \{t:\Im(F(t)^3)=0\}\ \cup\ \{t:\Im(G(t)^3)=0\}.
$$
Thus a date belonging to a factor $F$ constrains its value to one of three real lines through zero in the complex plane, at angles $0,\pi/3,2\pi/3$.

## When every schedule fails, and when almost every schedule works

**Constructing collisions.** For any $s\ge1$, any prescribed $2s+1$ distinct dates can be covered by a degree-at-most-$s$ factor $F$ for which $\Im(F^3)$ is nonzero as a polynomial. Assign $s,s,1$ dates respectively to the three lines. The conditions $F(t_j)$ on the assigned lines give $2s+1$ homogeneous real linear equations in $2s+2$ real coefficients. Pick a nonzero solution. If $F$ lay identically in one of the three lines, it would vanish at every date assigned to either of the other lines, giving at least $s+1$ distinct zeros. This is impossible. Now take $s=1$ and $s'=r-1$, split any $2r+2$ dates into batches of $3$ and $2r-1$, and use one factor for each batch.

**Excluding collisions.** For a factor of degree at most $s$ with $\Im(F^3)$ nonzero, at most $s$ distinct dates can land on any one of the three lines. If $2s+2$ such dates are covered, consider their line assignments and the square linear system in the $2s+2$ coefficients. Its determinant vanishes. For each feasible coloring this determinant is a *nonzero polynomial* in the dates. To see this, order the $2s+2$ slots by color and pair the first half with the second half in order. No pair shares a color since each color class has at most $s$ slots. Specialize the two dates in each pair to one common value, using $s+1$ distinct values for the different pairs. At each value $F$ must lie on two different lines and hence vanish. This forces the zero polynomial, so the specialized determinant is nonzero.

If $2r+3$ dates see a collision and the factors have degrees $s,s'$ with $s+s'\le r$, then at least one covers $2s+2$ or $2s'+2$ of them, respectively. Thus a collision is confined to the zeros of finitely many nonzero determinant polynomials, allowing for all degrees, subsets, and assignments. Their product gives the stated exception set (with the empty product understood as one). In particular schedules outside this set are open and dense among distinct real dates and have full Lebesgue measure.

**Worst-case dates.** The product of the two imaginary-cube polynomials has degree at most $3r$, proving sufficiency of $3r+1$ distinct dates. To attain $3r$ coincidences choose $F=e^{i\pi/6}$ and $G=e^{i\pi/6}(t+i)^r$. As $t$ increases through the real line the unwrapped argument of $G^3$ drops strictly through an open interval of length $3r\pi$ with half-integer multiples of $\pi$ at the endpoints. Hence there are $3r$ distinct real zeros. An affine change of time moves them into any prescribed nonempty open interval.

## An exact test on nine cubic dates

If two triples of cubics agree at nine dates, every degree bound for the two factors is saturated: their degrees sum to three, one factor covers exactly three dates per degree, and their agreement dates are disjoint. A degree-$s$ factor hitting $3s$ dates must hit each line $s$ times. Write $F=A+i\sqrt3 B$ for real polynomials $A,B$. Then $\Im(F^3)=3\sqrt3 B(A-B)(A+B)$. Within a proposed block of $3s$ dates, let $q_1,q_2,q_3$ be the monic degree-$s$ polynomials formed by grouping the dates into three disjoint sets of $s$ roots. Such a block is realizable precisely when some grouping gives linearly dependent $q_1,q_2,q_3$.

Indeed each polynomial is a scalar multiple of one of $B,A-B,A+B$. Conversely, in a dependence among the three monic polynomials every coefficient is nonzero, since two distinct monic polynomials of the same degree are independent. Rescale the terms of the dependence to solve $2B+(A-B)-(A+B)=0$ with the designated three root sets, then recover $A$. Dependence is equivalent to collinearity of the coefficient vectors after dropping the common leading one. For a three-date block it is automatic. Therefore a nine-date schedule fails exactly when either some six of its dates partition into three dependent quadratics, or the nine dates partition into three dependent cubics. These are the only degree splits, $(1,2)$ and $(0,3)$, up to exchange.

For the nine consecutive dates use $Q=t(t-5)$,
$$
 F=(-5Q-24)+i\sqrt3 Q,\qquad G=1+i\sqrt3(t-7).
$$
The three line conditions for $F$ have roots $\{0,5\}$, $\{1,4\}$, $\{2,3\}$, and $G$ supplies $6,7,8$. Both triples produced by $U=FG,V=FG^*$ have integer coefficients. In fact if $U=P+i\sqrt3 S$, its three values are $2P,-P-3S,-P+3S$. At date nine the two triples differ. The checker evaluates the observed triples directly, applies the collinearity test to the successful schedule, and rules out every nine-integer schedule of smaller span by translation and exhaustive enumeration.

## What one adaptive date buys

For any known finite number of cohorts $k\ge2$ and $r\ge1$, exactly $r+2$ surveys suffice in the worst case if the last date can depend on earlier readings. Take any $r+1$ distinct dates first. Every assignment of the observed values to the $k$ trajectories produces at most one candidate tuple by ordinary interpolation, leaving finitely many unordered candidates. Two distinct candidates can coincide at only finitely many times: at least one coefficient of their two monic snapshot polynomials differs by a nonzero polynomial in time. Choose a later date outside the union of those finite sets. The last reading distinguishes every remaining candidate. For cubic triples this uses five surveys where a fixed schedule needs at least nine.

Even if all dates may be adaptive, $r+1$ surveys can fail. Run any such schedule on $k$ distinct constant trajectories. On the resulting $r+1$ distinct dates, retain the original assignments except for a transposition of two values at the last date. Interpolating gives a different tuple with identical unordered answers throughout, so the schedule would select the same dates again. Repeated dates supply no extra information. This is the polynomial analogue of successive determination in discrete tomography. [Gardner and Gritzmann](https://portal.fis.tum.de/en/publications/discrete-tomography-determination-of-finite-sets-by-x-rays/)

**Next question.** For four polynomial trajectories of degree $r$, how many generic surveys determine every quadruple up to global relabeling? The elementary symmetric coefficients give a worst-case upper bound of $4r+1$. The centered triple proof uses a single complex coordinate and its specific cubic invariant.

Run `python3 -B observation/unlabelled-polynomial-triples/check.py` from the repository root.
