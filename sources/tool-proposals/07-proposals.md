# Ten ideas from a geometry that measures itself

In the [original geometry](../../time/counting-distances/witnesses.tex), a third point compares its distances to two others. The number of disagreements becomes the new distance. The prompts for this round borrowed three different things from that rule: the act of comparing two readings, the possibility that an observation changes its subject, and the idea of inhabitants making the standards by which their world is described. The questions below are research proposals. Small proofs and literature matches are identified where available.

## 1. Who gets to finish an isosceles triangle?

Two points may change their mutual distance when exactly one other point sees them as equally far away. They copy the distance that point reports. Keep all lengths in $[1,2]$ so every edit gives a metric. A legal change creates exactly one equilateral triangle and destroys none. Every sequence ends, and its length is the number of equilateral triangles gained.

Even on five points the final geometry depends on the order of edits. Set the pairs $01,03,04,12$ to length one and all other distinct pairs to length two. Let point 1 settle pair $02$ and the process stops after one edit. Let point 2 settle pair $03$ first and it takes two edits. The respective terminals have three and four equilateral triangles. On $5m$ points, for each $m\ge8$, one binary metric has exactly $2^m$ inequivalent terminals, even allowing a global exchange of the two lengths. The proof makes the five-point choices independent and proves that the final geometry remembers where each choice was made.

**Next question.** How many distinct terminal geometries can genuinely interact along the way? For instance, find the maximum on $n$ points if no pair is permanently frozen across all trajectories. The construction above has many frozen pairs. [Proof and exact check](pilots-07/unique-witness-edits.md)

## 2. Can correcting the calendar decide what yesterday was?

Take a rooted directed acyclic graph of histories, with root date 0. Each arrow preserves or exchanges two date names. A vertex inherits one possible date from each surviving path to it. Some arrows have a guard: their destination must have exactly one possible date. An illegal guarded arrow can be erased. Recompute dates after each erasure.

In a diamond let the two paths give its tip opposite dates, and guard both incoming arrows there. Erase either arrow first and the surviving history dates the event uniquely. Either date can win. Erase both at once and the event becomes unreachable. A stronger statement describes exactly which assignments $p$ with $p(\mathrm{root})=0$ can be reached with every vertex still present and coherently dated. Every permanent arrow must respect $p$, and the arrows respecting $p$ must contain a root path to every vertex. To see sufficiency, protect one such path to each vertex. Each incompatible arrow can still be erased: its head gets opposite dates via its own protected path and via the protected path to the arrow's tail. Necessity follows by reading the surviving paths.

**Next question.** Characterize the attainable *partial* calendars, in which the repair itself makes some events unreachable. This distinction matters already in the diamond. Consistent path labels on a fixed graph belong to gain-graph theory. [Zaslavsky on balance and gains](https://doi.org/10.1016/0095-8956(89)90063-4)

**Follow-up.** The partial-calendar question now has an exact criterion. There is a single repair that erases every event that can ever be erased. Keeping every event is NP-complete in the mixed permanent/guarded model. The triangle proposal above has also yielded forced relays and an exact description of the joint outcomes it can encode on named pairs. [Calendar repair](pilots-07/calendar-repair.md) · [Triangle outcomes](pilots-07/triangle-trees.md) · [Conditional relays](pilots-07/triangle-interactions.md)

## 3. Two currencies with the same price that cannot pay for each other

Inventories are vectors of nonnegative integers. Trades are reversible and require the trader to possess their inputs. Call a stockpile a *reserve* if adding it to both endpoints makes every pair of inventories whose difference is an integer combination of the trades mutually reachable. Consider four goods and these trades:

$$
A+C\leftrightarrow B+C,\qquad A+D\leftrightarrow B+D,\qquad
2C\leftrightarrow C+D\leftrightarrow 2D.
$$

A single $C$ or a single $D$ is a reserve. The first two trades clear any discrepancy within $A,B$. When a discrepancy within $C,D$ needs clearing, the initial inventory already has at least one of those goods, so adding the reserve supplies the two needed for their interchange. Without either reserve a lone $A$ cannot become $B$. Yet a lone $C$ cannot become a lone $D$. Posting the additional trade $C\leftrightarrow D$ merges these two operationally different reserves and preserves every additive price and even the integer lattice of trades.

**Next question.** With the lattice fixed, which changes to the *order of the reserves themselves* can one new trade cause? Compare stockpiles by whether one can deliver the other with goods left over. Ordinary buffered reachability has a classical interpretation through monomial saturation. [Binomial saturation and move connectivity](https://msp.org/astat/2020/11-2/astat-v11-n2-p04-p.pdf)

## 4. Can a seam change what counts as the same direction?

Fold eight equilateral paper triangles into an octahedron. Carry an arrow around a closed tour avoiding vertices, unfolding each successive face to transport it. The possible rotations form the compass of this paper world. On the octahedron, going around a vertex turns the arrow by $120^\circ$. These loops generate all rotations on the punctured sphere, so each heading has three equivalent headings counting itself.

Cut out two adjacent triangles and reassemble them along the other combinatorial diagonal of their four-sided boundary, using two equilateral triangles again. This changes the metric on the patch. Each opposite vertex gains one incident triangle, so it now turns the arrow by $60^\circ$. All turns remain multiples of $60^\circ$, and a heading now has six equivalent headings.

**Next question.** For triangulations of a fixed surface, how are the triangulations with a particular compass connected by flips *that preserve that compass at every step*? The underlying transport and its interaction with topology have a substantial literature. [Izmestiev et al. on equilateral triangulations and holonomy](https://arxiv.org/abs/1207.3605)

## 5. A missing piece of spacetime that changes range and preserves simultaneity

Keep a clock at $x=0$ in a mathematical spacetime with one spatial dimension. Signals can wait or travel at speed at most one. Date an event by the average of the latest possible departure time from the clock and earliest return time to it, taking a supremum and infimum. In empty space the event $(t,x)=(3,2)$ has endpoints $(1,5)$.

Remove the wall at $x=1$ for $1\le t\le 5/2$. To reach the event, an outbound signal must cross that line before time 1. Its latest departure moves to 0 while its earliest return stays at 5. Add the time-reflected wall at $x=1$ for $7/2\le t\le5$. Now the endpoints are $(0,6)$. The event has its original date 3 and its radar range grows from 2 to 3. Indeed **all** simultaneity comparisons on the observation region $\{x<1\}\cup\{t=3\}$ survive both walls together. Straight routes work on the clock side and reflection about time 3 pairs departures with returns on the whole slice.

**Next question.** Which excisions are invisible to simultaneity throughout a prescribed observation region while changing the round-trip times there? The choice of region is part of the problem. Including the material clock pins down the names of the time slices. [Dolby and Gull on radar time](https://geometry.mrao.cam.ac.uk/wp-content/uploads/2015/02/01RadarTime.pdf)

## 6. Can a musical interval survive a tuning that contradicts it?

Give each note a real pitch. Every interval in a three-note rising motif chooses the nearer of two prototype sizes, $1$ and $q>1$. Given those choices, refit all pitches and $q$ by least squares. Consider two motifs sharing their first note, with the three intervals in each listed as first step, second step and total rise.

One stable fit tunes both motifs to $(1,1,2)$ at $q=2$. Another keeps the first exact and tunes the second to $(5/3,2/3,7/3)$. The second motif labels those intervals long, short, long. Its two long intervals miss the shared prototype by opposite thirds, so retuning leaves $q=2$. With those labels the displayed pitches minimize the squared residual subject to the first two intervals adding to the third.

**Next question.** Can two stable tunings of a connected repertoire agree on all pitches along its boundary yet learn different values of $q$ in the interior when fitted as a whole? Alternating category assignment and least squares is familiar. The proposed constraint is that pitches shared between motifs have to agree exactly.

## 7. An event defined by the people forecasting it

Each citizen sees one of five independent fair signs $x_i$. Give them a proposed event and ask for its probability conditional on their own sign. The new event occurs when the mean of their forecasts reaches one half. Which events reproduce themselves?

For an example with no ties, let the proposed event be $3x_1+x_2+x_3+x_4+x_5>0$. It usually follows the first citizen, but unanimity among the other four can overrule them. Encoding the event by a sign $f$, its correlations with the five signs are $(7,1,1,1,1)/8$. Thus the forecast rule follows $x_1$ in every case. The purported right of unanimous dissent vanishes when residents use their own probabilities to define the event. For balanced $f$ the general single-bit computation is the sign of its first Fourier level, subject to a tie convention.

**Next question.** Give citizens overlapping sets of facts, and allow a fact to become public only when removing it would reverse the collective forecast at the actual state. What facts become public, and does their final set depend on disclosure order? The fixed-information version is close to spectral-threshold and self-predicting Boolean functions. [Weinberger and Shayevitz](https://arxiv.org/abs/1801.04103)

## 8. A shorter proof that destroys a future proof

A module contains implication rules and exposes named sockets through which other modules may be installed. Track one export $x$ with a list of allowed assumptions. After installation, compute every inclusion-minimal subset of the currently allowed assumptions sufficient to prove $x$. Permanently close unused sockets for assumptions appearing in none of those supports, and drop those assumptions from the list. Installed wires and rules persist.

Start with $u\land v\Rightarrow x$ and two sockets for $u$. Module B plugs into the first socket and supplies $v\Rightarrow u$. Module C plugs into the second and supplies the fact $v$. Install B first and the proof of $x$ now needs only $v$. Both the assumption $u$ and its unused socket disappear, so C cannot be installed. Install C first and the proof needs only $u$; its other socket stays open for B. The completed assembly proves $x$ unconditionally.

**Next question.** What is the smallest interface description that determines all consequences of future installations? Two modules can answer the same implication queries today and offer different opportunities tomorrow.

## 9. What geometries have no possible yesterday?

Invert the original rule. Given integer distances $D$ on $n$ labeled points, could they be the output of one ordinary witness update? On three points the possible sorted output triples are $(2,2,2),(2,3,3),(3,3,3)$. Thus $(2,2,3)$ is a perfectly good metric without a predecessor on those three points.

An exact reformulation paints the edges of the complete graph by the unknown old lengths. For each $i,j$, precisely $n-D(i,j)$ two-edge paths from $i$ to $j$ must use the same color twice. Any such painting can be made a metric by putting its distinct colors in $[1,2]$. The particularly appealing target $D(i,j)=n-1$ off the diagonal leads directly to the published **unique midset property**, including the optimal palette size for odd $n$.

**Next question.** For a spatially varying target, how deep can its *finite* ancestry be before there is no earlier metric on the same population? Distinguish this from having arbitrarily long ancestry, which at fixed $n$ requires a cycle among the finitely many equality patterns. [Original unique-midset characterization](https://doi.org/10.1112/S0024610799007887)

## 10. What if every triangle could vote on its third side?

Keep two lengths. Each third point votes for the length of the base that makes its triangle contain an even number of short edges. Let the majority win, retaining the current length on a tie. One-at-a-time updates strictly decrease the number of odd triangles whenever they change a length. Simultaneous updates can turn an isolated fifth point adjacent to every vertex of a four-cycle and then isolate it again, without changing any pair on the four-cycle.

**Set aside.** Encode a short edge by $-1$ and a long edge by $+1$. The preferred sign is the product of the other two signs. This gives the familiar structural-balance update, with an existing literature on synchronous cycles. It makes a useful control for idea 1: there the vote must have a unique equal-leg witness, and each successful edit increases its own triangle count by exactly one. [Synchronous Heider balance](https://doi.org/10.1103/PhysRevE.104.024307)
