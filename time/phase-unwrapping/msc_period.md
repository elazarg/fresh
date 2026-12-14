# Exact winding observability for periodically driven qubit phase

A qubit on the equator has density matrix
\[
\rho_\theta=(I+\cos\theta\,X+\sin\theta\,Y)/2.
\]
The Hamiltonian \(H(t)=\theta'(t)Z/2\), in units with \(\hbar=1\), generates this trajectory from its initial equatorial state. Consider absolutely continuous phase lifts on a period \(T>0\) with \(|\theta'|\le L\) almost everywhere and \(\theta(T)-\theta(0)\in2\pi\mathbb Z\). Repeating the control gives a periodic Hamiltonian almost everywhere. The integer \(w=(\theta(T)-\theta(0))/(2\pi)\) is the winding.

At prescribed sample times on the period circle, each observation is within circular distance \(\varepsilon\) of the true phase, with \(0\le\varepsilon<\pi/2\). There is at least one sample. Write \(\Delta\) for the largest cyclic gap. The same sampling model applies to an ordinary rotating pointer.

## Exact sampling threshold

In the worst case over phase trajectories and bounded errors, every feasible observation sequence identifies the winding uniquely if and only if
\[
LT<2\pi\qquad\text{or}\qquad L\Delta<\pi-2\varepsilon.
\]

If \(LT<2\pi\), the winding is zero. Under the second condition, subtract each observed phase from the next, including across the seam, and take each difference in \((-\pi,\pi]\). The sum divided by \(2\pi\) gives \(w\). Choose lifts of each observation within \(\varepsilon\) of the true lifted phase, with the first observation and its periodic copy assigned the same signed error. Their successive differences have magnitudes at most \(L\Delta+2\varepsilon<\pi\) and telescope to \(2\pi w\). This is Itoh phase unwrapping with an error margin of \(2\varepsilon\) for successive samples. The converse below gives an ambiguity at the exact threshold. [Itoh, *Analysis of the phase unwrapping algorithm*](https://doi.org/10.1364/AO.21.002470)

For the converse, suppose \(LT\ge2\pi\) and choose a gap of length \(\Delta\) with \(L\Delta\ge\pi-2\varepsilon\). Start the period at its left endpoint. Construct a nondecreasing relative phase \(\delta\) starting at \(2\varepsilon\) and ending at \(2\pi+2\varepsilon\), with speed at most \(2L\). Across the chosen gap let its increase be \(b=\min\{2L\Delta,2\pi\}\). Since \(b\ge2\pi-4\varepsilon\), the gap ends in the band \([2\pi-2\varepsilon,2\pi+2\varepsilon]\). Spread the remaining increase \(2\pi-b\) uniformly over the rest of the period, which has capacity \(2L(T-\Delta)\ge2\pi-b\). If the chosen gap is the entire period, the remaining increase is zero. Every sampled relative phase is now within \(2\varepsilon\) of zero modulo \(2\pi\).

The residual speed budget satisfies
\[
\int_0^T (L-\delta'(t)/2)\,dt=LT-\pi\ge\pi.
\]
Choose an absolutely continuous mean phase \(\psi\) whose derivative is a constant fraction of this nonnegative pointwise budget and whose total increase is \(\pi\). Then \(\theta=\psi+\delta/2\) and \(\phi=\psi-\delta/2\) each obey the speed bound, with total increases \(2\pi\) and \(0\). At each sample the midpoint of the shorter circular arc between their phases is a common observation within \(\varepsilon\) of both. The construction includes equality in both threshold tests and uses piecewise constant controls. Smooth controls would need a separate equality analysis.

## Certifying winding for an individual record

The worst-case threshold leaves open which windings explain a particular record when the sampling grid admits ambiguity. In turns, let $y_i$ be the recorded phases, $e_i$ their error bounds in turns, and $c_i=L\Delta_i/(2\pi)$ the maximum travel across each gap. Test each integer $w$ with $|w|\le\sum_i c_i$. The following test uses integer difference constraints and avoids enumerating the lifts of the individual observations.

For a fixed $w$, write $x_i$ for the true lifted phases and impose $|x_{i+1}-x_i|\le c_i$, with $x_n=x_0+w$. Make a directed graph of upper bounds $x_j-x_i\le h_{ij}$. Each interior gap gives an arc of cost $c_i$ in both directions. The seam gives costs $c_{n-1}-w$ from $n-1$ to 0 and $c_{n-1}+w$ in reverse. The bound on $|w|$ makes these constraints feasible (spread the total increment in proportion to the travel budgets; use zero increments when all budgets vanish). Let $D_{ij}$ be the shortest-path upper bound from $i$ to $j$.

Each observation must have an integer lift $k_i$ with $|x_i-(y_i+k_i)|\le e_i$. Such lifts and a trajectory exist exactly when the following *integer* constraints have a solution:

$$
k_j-k_i\le\left\lfloor D_{ij}+y_i-y_j+e_i+e_j\right\rfloor \qquad\text{for every }i,j.
$$

Necessity follows by comparing the lower endpoint at $j$ with the upper endpoint at $i$ plus $D_{ij}$. Conversely, given the integers, set $x_j=\min_i(y_i+k_i+e_i+D_{ij})$. This lies in the required interval at $j$ and satisfies every travel bound by the shortest-path triangle inequality. Linear interpolation, including the seam, gives the trajectory. With integer arc costs the second graph has an integer potential exactly when it has no negative cycle, so it returns lifts or a cycle ruling out $w$. This specializes the [additive potential theorem](https://github.com/elazarg/multitubes/blob/a8648f1fd0dca48108305a649b3efd9fe08d4e86/Maths/Multitubes/Additive/Potentials.lean).

For example, take gap budgets $(8,6,6)/16$ turns and error $1/16$ at each sample. The readings $(0,5,10)/16$ force winding $+1$, and $(0,0,0)$ force zero. On the very same grid $(0,8,12)/16$ admits both zero and $+1$.

## From Pauli measurements to the observation model

At each of \(N\) sample times, use \(K\) independent identically prepared copies for each of the two Pauli measurements \(X,Y\), for a total of \(2NK\) copies. Let \(v\) be the vector of the two empirical means. If each coordinate error is at most \(r\), where \(0<\sqrt{2}r<1\), then the angle of \(v\) lies within \(\arcsin(\sqrt{2}r)\) of the true phase. The perpendicular distance from the true unit vector to the ray through \(v\) is at most \(\|v-(\cos\theta,\sin\theta)\|\le\sqrt{2}r\), and the angle is acute because this bound is less than one. For outcomes in \(\{-1,1\}\), Hoeffding's inequality and a union bound give the angular certificate simultaneously at all samples with probability at least \(1-4N\exp(-Kr^2/2)\). Insert \(\varepsilon=\arcsin(\sqrt{2}r)\) into the sampling condition. The sharp threshold concerns bounded angular errors. The concentration step supplies one confidence guarantee for raw Pauli measurements.
