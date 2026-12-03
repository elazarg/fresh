# Can a coin flip give equilibrium an arrow?

At every tick an independent coin says either erase with probability \(q\) or keep with probability \(a=1-q\), where \(0<q<1\). On an erase tick the system moves by the symmetric stochastic matrix \(B\). On a keep tick it moves by the symmetric stochastic matrix \(C\), and the recorder writes down the state it just reached. Both matrices act on the same \(n\) states, and the system starts uniform. The physical transition matrix \(qB+aC\) is symmetric. The flags alone are independent, and the state at any one fixed tick is uniform even conditional on the flags.

Nevertheless the sequence of recorded states is reversible exactly when \(BC=CB\). For \(n\ge3\), the greatest possible difference between the two conditional transition probabilities \(K_{ij}\) and \(K_{ji}\) in this sequence is

\[
\max_{B,C,\,i\ne j}|K_{ij}-K_{ji}|
= \frac{q}{1+q/(n-2)}.
\]

One attaining example isolates \(i\) in \(B\) and uses the uniform walk without loops on the other \(n-1\) states. Let \(C\) swap \(i\) and \(j\), fixing the others. The physical chain is irreducible. The recorded transition from \(i\) to \(j\) has probability one. The reverse transition has probability \(1-q/(1+q/(n-2))\). The two-state case has zero difference.

## How the recorder selects an endpoint

Put each flag on the edge traversed at its tick. For a path with given flags its probability is the initial factor \(1/n\) times a product of entries of \(qB\) and \(aC\). Reversing the edge-marked path carries each flag with its edge. Matrix symmetry then gives exactly the same probability.

If a flag with index \(t\) marks the step from vertex time \(t-1\) to time \(t\), physical time reflection \(s\mapsto-s\) carries it to edge index \(1-t\). The timestamp of a recorded arrival reflects to \(-t\), at the *departure* endpoint of that reversed edge. A recorder run in the reversed direction still selects its own arrival endpoint. Thus reversing the observed sequence gives the law of departure observations in forward time. This endpoint choice persists if all timestamps are retained. Recording each kept edge as an unordered pair, with the observation at the edge midpoint, gives a reversal-equivariant record.

Starting just after a keep tick, the next recorded state follows \(r\) erased transitions and a kept transition with probability \(q^r a\). Thus
\[
H=a(I-qB)^{-1},\qquad K=HC.
\]
The matrix \(H\) is symmetric and stochastic. Conditioning on the flags makes the time of the first record deterministic, and the state at that tick is uniform. The uniform distribution is stationary for \(K\), so the recorded sequence starts in stationarity and reversibility is equivalent to \(HC=CH\). Inverting \(H\) reduces that condition to \(BC=CB\). The departure record has kernel \(CH=K^\mathsf{T}\). Even with the waiting times available, the contribution for \(r\) erased transitions is symmetric for all \(r\) exactly when \(BC=CB\), as the term with \(r=1\) already shows.

The geometric sum is the embedded transition matrix of a discrete-time Markovian arrival process. The reversal criterion here follows from the symmetry and constant flag probabilities in this model. [Blondia, *A discrete-time batch Markovian arrival process as B-ISDN traffic model*](https://www.orbel.be/jorbel/index.php/jorbel/article/view/133)

## Sharp bound

View \(H_{ij}\) as the probability that a \(B\)-walk started at \(i\) ends at \(j\) when it stops with probability \(a\) before each proposed step. We bound off-diagonal entries and diagonal differences separately.

In row \(i\), let \(h=H_{ij}\) be the largest entry with \(j\ne i\). First-step conditioning for the probability of ending at \(i\) from \(j\), using symmetry, gives
\[
h\le q\bigl(B_{ji}H_{ii}+(1-B_{ji})h\bigr).
\]
Rearranging gives \(h\le qH_{ii}\), since \(B_{ji}/(a+qB_{ji})\le1\). As \(H_{ii}+h\le1\), we have \(h\le q/(1+q)\).

For diagonal differences, replace each transition between \(i\) and another state by self-loops at both ends, with the same probability. Write \(\bar H\) for the resulting stopping kernel, so \(\bar H_{ii}=1\). For \(k\ne i\) let \(w_k\) be the probability that the original walk hits \(i\) before stopping, and let \(W=\sum_{k\ne i}w_k\). The strong Markov property gives \(H_{ki}=w_kH_{ii}\). Symmetry and normalization give \(H_{ii}=1/(1+W)\).

Couple the walks started at \(j\ne i\) by using the same stopping coin and proposed move at every step before the original first enters \(i\). On that proposed move the modified walk stays at its current state. If the original stops without entering \(i\), their outcomes coincide. On the first-entry event, the original walk's conditional probability of eventually stopping at \(j\) is \(H_{ij}\), since the next stopping coin and subsequent moves are fresh. The modified walk's conditional probability is at most one. Consequently
\[
\bar H_{jj}-H_{jj}
\le w_j(1-H_{ij})
=\frac{w_j(1+W-w_j)}{1+W}
\le\frac{W}{1+W}=1-H_{ii}.
\]
The last inequality uses \(w_j\le1\) and \(W-w_j\ge0\). This shows \(H_{ii}-H_{jj}\le 1-\bar H_{jj}\).

On the remaining \(m=n-1\) states, let \(D\) be the modified walk matrix. Split the unit vector at \(j\) into its uniform component and its perpendicular component. The uniform component has squared length \(1/m\) and eigenvalue one. The normalized spectral weights of the perpendicular component have mean \((D_{jj}-1/m)/(1-1/m)\ge-1/(m-1)\). By Jensen's inequality for the increasing convex function \(x\mapsto a/(1-qx)\),
\[
\bar H_{jj}\ge \frac1m+\Bigl(1-\frac1m\Bigr)\frac{a}{1+q/(m-1)}.
\]
Thus \(H_{ii}-H_{jj}\le q/(1+q/(m-1))\). The loopless complete walk attains equality because all of its perpendicular eigenvalues are \(-1/(m-1)\).

Finally write \(c=C_{ij}=C_{ji}\). In \((HC)_{ij}-(HC)_{ji}\) the diagonal terms contribute \(c(H_{ii}-H_{jj})\). The remaining positive sum is at most \((1-c)q/(1+q)\), since the contributing entries of \(H\) are off diagonal and the corresponding entries of \(C\) sum to \(1-c\). The remaining negative sum can only decrease the difference. The diagonal bound is at least the off-diagonal bound for \(n\ge3\), and the transposition construction makes \(c=1\). In two states all symmetric stochastic matrices commute.

For \(n\ge3\), restricting \(B\) to be irreducible preserves the supremum by continuity: mix the attaining \(B\) with an arbitrarily small positive multiple of the uniform transition matrix, keeping the mixture stochastic. The supremum is then strict for each individual \(B\). In the off-diagonal bound \(B_{ji}<1\) for \(j\ne i\), since a symmetric irreducible matrix on at least three states cannot have an isolated transposition. This makes \(h<qH_{ii}\) for the positive maximum \(h\). In the diagonal bound all \(w_k>0\) for \(k\ne i\), and \(w_j<1\) because the walk can stop immediately. Hence \(w_j(W-w_j)<W-w_j\) and the coupling inequality is strict.

Run `python3 -B erased_arrivals_check.py` from this directory to check the attaining examples and test the inequalities on a finite collection of rational inputs. The proof handles arbitrary symmetric stochastic matrices. Priority for the sharp bound has not been verified.
