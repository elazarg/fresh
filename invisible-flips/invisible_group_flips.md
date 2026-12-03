# Invisible flips on groups of odd order

Let \(G\) be a finite group of odd order and \(s:G\to\{\pm1\}\) a spin configuration. For each \(g\in G\), the instrument reports

\[
C_s(g)=\sum_{x\in G}s(x)s(xg).
\]

A site is *silent* if flipping its spin leaves every reading unchanged. For a solvable group of odd order, every configuration has at most two silent sites. This covers every finite group of odd order by Feit–Thompson. Every prescribed pair can occur. With two silent sites, a sequence that always takes the flip other than the one that would undo the last move has exact period \(2d\), where \(d\) is the order of \(a^{-1}b\) for the two initial sites \(a,b\). [Elementary proof for abelian groups](invisible_flips.md) · [Feit–Thompson odd-order theorem](https://doi.org/10.2140/pjm.1963.13.775)

## Silence as a reflection

Flipping \(a\) changes \(C_s(g)\) for \(g\ne e\) by

\[
-2s(a)\bigl(s(ag)+s(ag^{-1})\bigr).
\]

The \(g=e\) reading is constant. Define \(R_a(x)=ax^{-1}a\). It interchanges \(ag\) and \(ag^{-1}\), and its only fixed point is \(a\) because an odd-order group has no nonidentity element equal to its inverse. Thus silence at \(a\) is equivalent to \(s(R_a(x))=-s(x)\) for \(x\ne a\). Pairing all sites other than \(a\) also gives \(\sum_x s(x)=s(a)\), so all silent sites have the same sign. Left translation relabels sites and preserves the readings. In particular, it can move any chosen site to \(e\).

## Why three sites are impossible

First let \(N\trianglelefteq G\). For \(q\in G/N\), write \(S(q)=\sum_{xN=q}s(x)\). Each sum is odd, so \(\operatorname{sign} S(q)\) is defined. If \(a\) is silent, \(R_a\) takes the fiber over \(q\) bijectively to the fiber over \(R_{aN}(q)\). For \(q\ne aN\), it negates every sign in that fiber, giving \(S(R_{aN}(q))=-S(q)\). In the fixed fiber \(aN\), the terms pair off except at \(a\), giving \(S(aN)=s(a)\). Hence every projected silent site is silent for the quotient spin configuration, including when several sites project to the same point.

Next suppose \(N\) is abelian, \(e,b\in N\) are distinct silent sites, and \(c\notin N\) is also silent. On \(Nc\), the composition

\[
T_b(x)=R_bR_e(x)=bxb
\]

preserves signs. Both reflections encounter sites outside \(N\) along this composition, so both reverse signs. Write \(x=nc\) and \(d=b(cbc^{-1})\in N\). Then \(T_b(nc)=ndc\). Also \(d\ne e\), since \(cbc^{-1}=b^{-1}\) would make conjugation by \(c\) alternate between \(b\) and \(b^{-1}\), whereas that automorphism has odd order. The sites \(dc\) and \(d^{-1}c\) have the same sign because they lie on one \(T_b\)-orbit. But \(R_c(nc)=n^{-1}c\), so the two sites are distinct, lie off \(c\), and must have opposite signs. This is a contradiction.

For the abelian case, normalize two sites to \(e,b\) and take \(N=\langle b\rangle\) in the preceding argument. Any third site would lie on that cyclic subgroup. In additive coordinates modulo \(m=\operatorname{ord}(b)\), normalize the centers to \(0,1\) and their signs to \(+\). Alternating the two reflections along \(0,2,-2,4,-4,\ldots,1\) gives sign \(+\) at \(0\) and at each odd index in \(1,\ldots,m-1\), and sign \(-\) at every nonzero even index. A third center must have positive sign, so its representative \(k\) is odd and at least \(3\). If \(2k<m\), the reflection at \(k\) pairs \(1\) and \(2k-1\), both positive. If \(2k>m\), it pairs \(0\) and \(2k-m\), also both positive. Since \(m\) is odd, these exhaust the possibilities.

Now induct on the order of a finite solvable odd-order group. If \(G\) is nonabelian, its last nontrivial derived subgroup is a nontrivial proper abelian normal subgroup \(N\). By induction and the quotient argument, any three silent sites project to at most two sites in \(G/N\). If they project to one site, translate the common fiber to \(N\) and restrict the configuration. The reflections at all three sites preserve \(N\), so they are still silent, contradicting the abelian case. If they project to two sites, translate the colliding pair to \(e,b\in N\). The third then lies outside \(N\), contradicting the orbit argument. Feit–Thompson makes this induction applicable to every finite group of odd order.

## Realizing a prescribed pair

Normalize the pair to \(e,b\) and put \(m=\operatorname{ord}(b)\). On \(\langle b\rangle\), choose the cyclic pattern just described or its global negative. Both reflections reverse signs off their centers on this line. Outside the line, \(T_b(x)=bxb\) has odd orbits because \(T_b^m\) is the identity. Inversion \(R_e\) conjugates \(T_b\) to its inverse, so it permutes the \(T_b\)-orbits in pairs. An inversion-stable orbit would have odd cardinality and hence contain a fixed point of inversion. The only such point is \(e\), whose orbit is \(\langle b\rangle\).

For each of the paired orbits outside \(\langle b\rangle\), assign one constant sign to one orbit and the opposite sign to the other. This makes \(T_b\) preserve the signs and \(R_e\) reverse them there. Since \(R_b=T_bR_e\), it also reverses signs there. Conversely, simultaneous silence at \(e,b\) requires exactly these conditions off the cyclic line, and the cyclic pattern is forced up to its sign. If there are \(k\) orbit pairs outside the line, there are exactly \(2^{k+1}\) configurations with the prescribed silent pair.

## The nonreversing sequence

If \(a\) is silent, flipping it changes the whole spin function to \(s'=-s\circ R_a\). The identity \(R_aR_bR_a=R_{R_a(b)}\) shows that the silent set of \(s'\) is the image under \(R_a\) of the silent set of \(s\). Thus a configuration with silent pair \(a,b\) has silent pair \(a,R_a(b)\) after flipping \(a\).

After normalizing \(a=e\), the nonreversing sequence flips the sites \(e,b^{-1},b^{-2},\ldots\), in that order. Indeed, each next site is the reflection of the previous site in the current one, and on \(\langle b\rangle\) this gives an arithmetic progression. A full circuit of \(m\) moves flips each site on that line once and leaves the remaining sites fixed. To see exactness, write a move count as \(qm+r\) with \(0\le r<m\). The first \(r\) sites have been flipped \(q+1\) times and the other \(m-r\) sites \(q\) times. All flip counts are even for the first time at \(2m\).

For a finite check given a multiplication table, a candidate silent set imposes one opposite-sign constraint for each pair \(x,R_a(x)\) with \(x\ne a\) and candidate center \(a\). Bipartiteness of this constraint graph is equivalent to simultaneous silence. The orbit construction and the exact flip period can also be checked directly against the instrument values. The [referee's finite check](group_silent_check.py) verifies the reflection criterion against direct readings on sampled signs, and exhaustively checks anchored pairs and triples in six nonabelian groups of orders 21, 27, 39, 55 and 57. All pairs are feasible with the predicted count, and all 4,514 triples are infeasible.
