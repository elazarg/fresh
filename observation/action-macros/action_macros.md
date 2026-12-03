# Observation granularity and reusable actions

In a finite partial-action system, revealing which of $k$ groups contains
the initial state can reduce the shortest safe plan from $2^n$ primitive
actions to $2^{\lceil n/k\rceil}$ in the worst case. In the same system,
the minimum shared dictionary that generates all the shortest plans has
exactly $2n-k$ binary concatenation definitions.

The two counts describe separate costs. Every macro expands to its full
sequence of primitive actions when executed. A dictionary can keep the
representation small even when limited observation forces a long execution.

## System and observation

Fix $n\ge 1$. There are states $(i,b)$ for $1\le i\le n$ and
$b\in\{0,1\}$, plus a goal. The actual initial state is some $(i,0)$.
An observer reveals the cell $B$ containing $i$ in a fixed partition of
$\{1,\ldots,n\}$. The observer supplies no other information before the
goal. An action is safe only if it is defined in every state currently
possible for that cell. Each cell can choose its own plan.

For $1\le j\le n$, the action $A_j$ on state $(i,b)$ behaves as follows.

| Relation | Where defined | Result |
|-----------|---------------|--------|
| $i<j$ | $b=1$ | $(i,0)$ |
| $i=j$ | $b=0$ | $(i,1)$ |
| $i>j$ | Both bit values | $(i,b)$ |

The action $F$ maps every $(i,1)$ to the goal and is undefined at each
$(i,0)$. The plan ends upon reaching the goal.

## Minimal primitive lengths

For a cell $B$, write its possible states as one current bit per index
in $B$. Pack these bits into a binary integer by ordering the indices
from least to most significant. The integer starts at zero.

Any safe $A_j$ with $j\in B$ increments the packed value by exactly one.
Its domain requires that bit $j$ be zero and every lower bit be one.
Unless all bits are one, there is exactly one such action. A safe $A_j$
with $j\notin B$ can only clear an initial segment of the packed bits.
It either decreases the integer or leaves it unchanged when that segment
is empty. Neither case can occur in a shortest successful plan. To
execute $F$ safely, a plan must first reach the value $2^{|B|}-1$, so at
least $2^{|B|}-1$ increments are necessary, followed by $F$. Increments
alone reach that bound.

If $B=\{i_1<\cdots<i_b\}$, the unique shortest word is $W_B F$, where

$$
W_{\{i_1\}}=A_{i_1},\qquad
W_B=W_{B'}A_{i_b}W_{B'},\qquad B'=B\setminus\{i_b\}.
$$

The largest bit is set once and the lower bits count to all ones on either
side of that step. A partition with largest cell size $b_{\max}$ has
worst-case length $2^{b_{\max}}$. The smallest possible $b_{\max}$ for
exactly $k$ nonempty cells is $\lceil n/k\rceil$, attained by balancing
their sizes.

## Minimal shared macro dictionary

A definition concatenates exactly two primitives or previously defined
macros. The dictionary is acyclic, with a designated output symbol for
each shortest word $W_B F$. Count all concatenation definitions,
including those at the outputs. Primitive symbols carry no cost.

The recurrence gives $W_B$ a dictionary with $2b-2$ definitions for
$b=|B|$, reusing the same macro for its two copies of $W_{B'}$.
To prove minimality, expand any dictionary for $W_B$ into its binary
derivation tree. For $b\ge 2$, the symbol $A_{i_b}$ appears once in the
interior of the output. Every gate on the path from this leaf to the root
therefore occurs once in the expansion. There are $p$ sibling subtrees
to the left along this path and $q$ to the right, with $p,q\ge 1$.
Deleting the $p+q$ path definitions preserves those subtrees. The left
subtrees concatenate, in order, to $W_{B'}$ using at most $p-1$ new
definitions, so a dictionary for $W_{B'}$ costs at least two fewer
definitions than the original dictionary. The one-letter case costs
zero, giving the lower bound $2b-2$ by induction.

Appending $F$ uses one more definition. Conversely, in any dictionary
for $W_B F$, the path from its unique final $F$ to the root consists of
$g\ge 1$ gates used once. Its $g$ left sibling subtrees concatenate to
$W_B$. Replacing those path gates by at most $g-1$ definitions proves
that $W_B F$ costs at least one more than $W_B$.

Each cell thus needs $2|B|-1$ definitions. A gate reachable from two
different outputs would have a word over the intersection of their
alphabets, which contains only $F$. Every gate produces at least two
letters, and $F$ appears once in each output, ruling out such sharing.
Summing over all cells gives $2n-k$.

For example, with six possible initial indices and one observation cell,
the shortest plan has 64 primitive actions and its dictionary has 11
definitions. Two balanced cells reduce the worst-case length to 8 while
the shared dictionary has 10 definitions. Revealing the index gives a
two-action plan per cell and six definitions in total.

## Related work and checks

The word $W_B$ is a Zimin word on the alphabet indexed by $B$. Exponential
shortest words are known in careful synchronization of partial automata.
Here safety and synchronization are imposed on the particular subset
selected by the observer. The macro model uses fixed concatenation
definitions, a restricted form of temporal abstraction compared with
options, which can execute a policy that observes the environment.
[Zimin, Blocking sets of terms](https://doi.org/10.1070/SM1984v047n02ABEH002647) ·
[Martyugin, A lower bound for the length of the shortest carefully synchronizing words](https://doi.org/10.3103/S1066369X10010056) ·
[Sutton, Precup and Singh, Between MDPs and Semi-MDPs](https://ics.uci.edu/~dechter/courses/ics-295/winter-2018/papers/Sutton-Precup-Singh-AIJ99.pdf)

Run the accompanying Python checker, action_macros_check.py, to search
small belief graphs for shortest words and enumerate parse trees for
small shared dictionaries.
