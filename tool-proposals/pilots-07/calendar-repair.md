# Calendars that edit their own histories

Two edits can happen in either order. They reach the same event, yet one order dates it yesterday and the other dates it today. Suppose an edit is licensed only if its destination has a unique date. Revoking an edit can restore the very agreement that would have licensed it. Which calendars survive this repair rule?

## Rule

Take a finite directed acyclic graph with a distinguished source $r$. Each arrow $e$ has a label $s_e\in\{0,1\}$ and is either permanent or guarded. The root has date $0$. In a remaining arrow set $F$, let $D_F(v)$ be the set of sums modulo two along all directed paths from $r$ to $v$. Use the empty path at $r$. Thus an event can be unreachable, uniquely dated, or reachable with both dates.

A serial step erases one guarded arrow whose head has zero or two possible dates in the current graph. Recompute all dates before the next step. A terminal graph has no such guarded arrow. A parallel round instead erases all currently illegal guarded arrows at once.

In the diamond $r\to a\to t$, $r\to b\to t$, label only $b\to t$ with $1$, leave the first arrows permanent, and guard both arrows into $t$. A serial repair forces either date at $t$, according to which arrow it erases. A parallel round erases both, leaving $t$ unreachable.

## Static test for a terminal arrow set

Let $E$ be the original arrow set, $I=D_E$ the initial date sets, and $P=D_F$ the date sets of the proposed surviving set $F\subseteq E$. Then $F$ is attainable by serial repair exactly when all these conditions hold.

1. $F$ contains every permanent arrow, and every retained guarded arrow has a uniquely dated head in $P$.
2. At a head $v$ with a unique date in $P$, any deletion of an incoming arrow requires $I(v)=\{0,1\}$.
3. At a head $v$ with $P(v)=\varnothing$, either $I(v)=\varnothing$ or some original arrow $u\to v$ has $I(u)=\{0,1\}$.

There is no additional condition at a head retaining both dates.

**Necessity.** Date sets only shrink, so a head that remains uniquely dated cannot lose an incoming arrow unless it initially had both dates. Moreover, an initially uniquely dated vertex keeps its date forever. On any original root path to it, every vertex originally has a unique date, since any two dates at an intermediate vertex would transport to two dates at the endpoint. The first deletion of an arrow on that path would have a reachable and uniquely dated head, so none occurs. Now suppose $v$ starts reachable and no incoming arrow has a tail with both dates. Every initially reachable tail of an incoming arrow is uniquely dated and stays reachable with that date forever. The last remaining arrow from one of those tails can never be deleted. Just before such a deletion the head would have exactly one date. This proves condition 3.

**Sufficiency.** Protect the arrows of $F$ throughout. Visit heads in reverse topological order. At each head erase the incoming arrows outside $F$ before moving to the next head. Every incoming tail still has its initial date sets during this stage, because none of the arrows entering it or its ancestors has been processed. Choose the within-head order as follows.

- If the head keeps both dates, the paths in $F$ keep both dates available throughout every deletion.
- If the head keeps a unique date $p$ and some arrow must be erased, the protected paths in $F$ supply $p$. Initial ambiguity supplies an incoming arrow transporting $1-p$ while its tail still has its initial dates. If that arrow is retained, erase the slated arrows in any order. Otherwise erase it last.
- If the head ends unreachable and was initially unreachable, every deletion there is legal. In the remaining case condition 3 supplies an arrow transporting both dates while its tail still has its initial dates. If that arrow is retained, erase the slated arrows in any order. Otherwise erase it last.

Each slated arrow is therefore legal when erased, and condition 1 gives terminality.

The test and the schedule take $O(|V|+|E|)$ time. Compute a topological order and propagate two-bit date sets. Each head needs at most one designated last deletion.

## Static test when only the dates are specified

Given a proposed array $P$, form $H$ from every permanent arrow and every guarded arrow $e:u\to v$ with $|P(v)|=1$ and $P(u)+s_e\subseteq P(v)$, with addition modulo two. An empty tail date set satisfies the subset condition. Then $P$ is an attainable terminal array exactly when

- $D_H=P$, and
- every initially reachable vertex prescribed to become unreachable has some original incoming arrow from an initially ambiguous tail.

To see why $H$ is canonical, any terminal graph with dates $P$ is contained in $H$. Conversely, if any such terminal graph exists, the extra arrows in $H$ only transport dates allowed by $P$. Induction along the DAG and the paths of the terminal graph then give $D_H=P$. The arrow-set test applies to $H$. Its singleton-head condition is automatic. Any omitted arrow at a singleton head must be guarded and transport at least one disallowed final date, while a protected path in $H$ supplies the prescribed date. The empty-head condition depends only on the original graph and the prescribed array.

In particular, for a total assignment of single dates with root date zero, the only tests are that every permanent arrow respects the assignment and the compatible arrows contain a root path to every vertex.

## Which events can be erased together?

Start with the initially reachable vertices that have no incoming arrow from an initially ambiguous tail. Let $M$ be their forward closure along permanent arrows. It includes the root and every initially uniquely dated event.

**A set of events can jointly end unreachable exactly when it is disjoint from $M$.** The test places no requirements on the dates or reachability of other events. In fact there is one terminal repair whose reachable set is exactly $M$.

Necessity follows from condition 3 and from reachability propagating along permanent arrows. For sufficiency, process the heads outside $M$ in reverse topological order. At each such head delete every guarded incoming arrow. If the head was initially unreachable, all its deletions are legal. Otherwise an incoming arrow initially carries two dates. Keep it for last if it is guarded. If it is permanent, it can support all the deletions at that head. The initial date set at its tail is still available during the entire visit. After these deletions, only permanent arrows enter vertices outside $M$, and none comes from inside $M$. No remaining root path can therefore reach outside $M$. Exhaust any other legal deletions to reach a terminal graph. Reachability inside $M$ is compulsory and reachability outside $M$ cannot return.

The argument, including both static tests, extends to any finite date alphabet $A$ with bijections on arrows and a fixed initial root date. The guard continues to require exactly one date. Every use of ambiguity in the proof needs only two different possible dates, and transporting them by a bijection preserves their inequality. For fixed $A$ the tests and schedules still take linear time. With explicit permutation tables and a variable alphabet, they take $O(|A|(|V|+|E|))$ time.

**All arrows guarded.** An exact reachable set $R$ is attainable if and only if it contains $M$, excludes all originally unreachable vertices, and every vertex of $R$ is reachable from $r$ in the induced graph $G[R]$. Each condition is necessary by the joint erasure theorem or by taking final paths. For sufficiency, keep a rooted spanning arborescence of $G[R]$ and all original arrows entering initially uniquely dated heads. Those heads belong to $M$, so no kept arrow enters outside $R$. Each vertex of $R$ has a path along the arborescence. Initially uniquely dated vertices still have a unique date, and each other vertex of $R$ has only its arborescence arrow entering it. Induction along the DAG therefore gives a unique date throughout $R$. Every deletion at a final singleton head is at an initially ambiguous head. Every initially reachable vertex outside $R$ has an initially ambiguous incoming tail, since it is outside $M$. The static arrow-set test therefore gives a serial repair to this graph.

## Prescribing exactly which events disappear

Allowing additional events to disappear makes the preceding test simple. Requiring a specified set to be the **exact** complement of the reachable set is NP-complete, even for two dates and even when the specified set is empty. Given a serial sequence of length at most $|E|$, one can verify its legality, terminality and final reachable set in polynomial time.

For hardness, use a 3-SAT formula. For each variable include the original guarded diamond, sharing only its root with the others. The terminal of each variable diamond must choose a single date, interpreted as its truth value. For each literal occurrence create a vertex with two permanent incoming arrows. A root arrow gives date $0$. An arrow from that literal's variable terminal has its bit chosen so that it gives $0$ exactly when the literal is true. Thus a literal vertex has the date set $\{0\}$ if true and $\{0,1\}$ otherwise. Each clause vertex has one guarded incoming arrow of label $0$ from each of its literal vertices, with no other incoming arrows.

In any terminal repair, a reachable clause vertex must have a uniquely dated head on every surviving incoming arrow, and hence must have at least one true literal. Conversely, fix a satisfying assignment by first resolving the variable diamonds. Erase all clause arrows from false literal vertices. Each is legal to erase while it is present because it still carries both dates. Some true literal arrow survives at every clause, so every vertex stays reachable. This uses simple DAGs with clause indegree at most three. The reduction also explains why checking mere reachability after omitting a prescribed set cannot certify an exact outcome. A path may require a guarded arrow that can never survive in a terminal repair.

## What the repairs can change

**Two events that can each survive, but never together.** Take the original diamond and call its tip $x$. For each $i=0,1$, give a new vertex $g_i$ two permanent incoming arrows, one from the root with label 0 and one from $x$ with label $i$. Give an event $y_i$ just one incoming arrow, guarded, from $g_i$. Once $x$ has its final date $j$, the dates at $g_j$ agree and the two dates at $g_{1-j}$ conflict. The latter's outgoing guard cannot survive. Resolving $x$ first can save either event. Erasing both outgoing guards before resolving $x$ loses both events, because both gates are still ambiguous at that point. The possible final survivor sets on these two events are exactly $\varnothing,\{y_0\},\{y_1\}$.

**Forced absence under serial repair.** Make all four arrows of the diamond permanent, rename its terminal $u$, and give $u$ one outgoing guarded arrow to a new event $v$. The diamond keeps both dates at $u$ forever. The arrow to $v$ carries both dates, and every terminal repair erases it. The ambiguity at $u$ persists while $v$ is forced to disappear. In the original diamond, by contrast, serial repair cannot erase both dates at $t$. Neither incoming arrow carries both dates by itself. This is the obstruction in condition 3.

**Same final dates, different histories.** Start with the original guarded diamond. Add a permanent $0$ arrow $r\to w$ and a guarded $0$ arrow $t\to w$. Choose $0$ at $t$ by deleting $b\to t$. If this is done first, $t\to w$ becomes legal and survives. If $t\to w$ is erased first, while $w$ has both dates, both $t$ and $w$ still end at $0$. The final arrays agree but the surviving arrow sets differ.

**A linear separation in the number of erasures.** Attach a binary tree of guarded $0$ arrows below $t$ in the original diamond. Erasing one of the two arrows entering $t$ first makes all descendants uniquely dated, completing repair in one step. A serial repair can instead erase every tree arrow in leaf-to-root order, then erase one arrow entering $t$. Each head still had both dates just before its tree arrow was erased. Thus the worst schedule can require a linear number of steps even when every indegree and outdegree is at most two.

## Relation to signed graphs

On a fixed remaining graph, having a single date everywhere reachable is signed-graph balance on the root-reachable subgraph. The unique path sums form a vertex potential with $p(r)=0$ and $p(v)=p(u)+s_e$ across every arrow there. Conversely a potential makes every root path telescope. The corresponding description by switching and cycle signs is classical. [Thomas Zaslavsky, *Signed Graphs*](https://davinci.fmph.uniba.sk/~matok1/diplomovka/sources/Zaslavsky-former.pdf)

This identifies which fixed reachable graphs have coherent dates. The head guard adds a question about which graphs or partial date arrays a legal deletion sequence can reach. The conditions above use the fact that every head can be processed while its incoming tails still have their initial date sets. A next question is whether the number of attainable date arrays can be counted efficiently under restrictions such as two-terminal series-parallel schedules.

[Exhaustive checker](calendar_repair.py)
