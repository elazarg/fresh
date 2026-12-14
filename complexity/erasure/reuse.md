# How many futures must one random program handle?

[Weighted classification](reuse-paths.md) · [The earlier one-word model](random-classes.md) · [Checks](check_reuse.py)

Suppose a randomized monitor will be used repeatedly. We draw its
program **once**. The caller gets only the requested answers. What
matters more, asking again later on the same input, or asking what
would happen on a different continuation?

Use the [clocked reversible model](regular-classes.md). Conditional on
the program each update is a permutation given the tick and letter.
For each of up to $b$ runs the machine starts afresh in the prescribed
initial state. No state passes between runs except the common program.
We count width per run. The caller can select up to $a$ prefix times
per word of length at most $n$. Repetitions of a word are allowed.
Observations are passive and unannounced. Demand that **all requested
reports together** are correct with probability at least $1-\epsilon$
for every fixed list. Write $W(n;a,b,\epsilon)$ for minimum width.
Here $a,b\ge1$ are integers, $0<\epsilon\le1/2$, and $a=n$ includes
the usual simultaneous requirement. The empty prefix has a known answer.

Adaptive selection from earlier reports gives the same requirement.
For a deterministic caller follow the path it takes with true answers.
Any program correct on this fixed list follows that path. Average
over any independent caller coins. The argument requires a unique
correct answer, and fails if the caller can see private machine states.

[DT152](../structural-complexity/expectation.md#dt152--a-bit-of-information-and-a-binary-message)
gives another interpretation. One run after leaking $k$ arbitrary
binary predicates of the sampled program to the input chooser has
the same worst failure probability as a list of $2^k$ runs.

## ER135 · What reuse forces on a single run

This statement applies to any finite set of deterministic strategies
at a given resource bound, with a well-defined success predicate on
each test. Let $V(\alpha)$ be the minimum resource for one test at
success $\alpha$, and $V_b(\alpha)$ for simultaneous success on $b$
tests with the same sampled strategy. Then
$$
 V(\alpha^{1/b})\ \le\ V_b(\alpha)\
 \le\ V(1-(1-\alpha)/b).
$$

For the upper bound use a union bound. For the lower, draw $b$ tests
independently from **any** distribution $\mu$. Averaging over this
list, the success of the given random strategy is
$\mathbb E_P[s_\mu(P)^b]\ge\alpha$, where $s_\mu(P)$ is the fraction
of $\mu$ solved by deterministic program $P$. Some $P$ thus solves
at least $\alpha^{1/b}$. Finite minimax gives a mixture at the same
resource bound succeeding with that probability on every single test.
This mixture may differ from the reusable one.

If a run index is supplied to the program and independent choices
for each index are free, the lower bound is attained by independent
programs. For necessity average the product of their success fractions
under $\mu$, even allowing correlated choices. Each factor is bounded
by the best deterministic success under $\mu$. In the unindexed model
the same program is replayed from the same state.

**Two runs can cost arbitrarily many extra logarithms.** Fix any
$\alpha\in(1/2,1)$. For the [fork products](fork-products.md),
the change from $\alpha$ to $\sqrt\alpha$ already costs
$\Omega_\alpha(\sqrt g)$ extra units of $\log_2 n$ by ER120, taking
$n$ large first. The upper bound gives the same order. For four
copies at $\alpha=11/16$, one run costs coefficient $11/3$ and
two runs cost exactly 4. Both $\sqrt{11/16}$ and $27/32$ lie
strictly between $11/16$ and $15/16$.

For each fixed $g$ even a constant number of runs suffices to recover
the exact degree $g+1$. Choose $b$ with $\alpha^{1/b}>1-2^{-g}$.
Alternatively put all $2^g$ arms of a fixed timing schedule in one
list. A program succeeding throughout that list succeeds on the
unique all-one label pattern in [ER126](all-jumps.md). Its final
state on that word decodes the schedule.

## ER136 · A lower bound for arbitrary regular languages

Put
$$
           T=\min(n,ab/\epsilon),\qquad
           B=\min(n,b/\epsilon).
$$
Consider the live graph of the reachable minimal DFA in [ER99](regular-classes.md).
Assume its exact degree is finite. Retain ordinary edges, add all
[delay edges](delays.md) and assign multiplicative weights.

* A delay has weight $T$. It is witnessed by $qw=pw=p$ and
  $f(qz)\ne f(pz)$ for some prefix $z$ of $w$.
* Give a weight-one crossing of ER99 weight $B$ here. It has the
  form $q\xrightarrow{x}p$ with an internal predecessor
  $s\xrightarrow{x}p$ in the destination component.
* All other edges have weight one. Parallel edges are allowed.

Write $M$ for the maximum product along a path. Then
$$
                        W(n;a,b,\epsilon)=\Omega_L(M).
$$
In particular **linear branching recovers the entire exact polynomial
degree** even with just one observation per run. For simultaneous
answers on one word, error $O(1/n)$ already suffices to force this
conclusion. At constant error a single trajectory can be much cheaper.

### Proof by choosing observations

We may request a larger list with $b'=b\lfloor1/(2\epsilon)\rfloor$
runs and require only probability $1/2$ of success. Split the list
into batches of $b$ and apply the union bound. We will use a main
word with up to $O_L(T)$ observations and $O_L(B)$ additional
single-observation continuations. The constants in these two
budgets can be made as small as needed by reducing the numbers
of choices in the construction.

Take a maximizing path. Internal edges have unit weight, so a
bounded number of phases suffices. Start on a cycle reaching the
first source and use a fixed prefix to get there. Each charged
phase starts at a state with a nonempty loop $C$ and uses a fixed
bridge $v$ to the required source $q$. For a delay use its block
$w$ as above. For a crossing, follow $x$ with a fixed path from
$p$ back to $s$ to obtain $qw=sw=s$. Use $s$ as phase endpoint
in place of $p$ and adjust the next bridge within the component.
In both cases, repeat $C,w$ to equal positive lengths. For a delay
the distinguishing prefix remains available. Choose among
$$
                   C^i v w^{m-i},\qquad 0\le i<m.
$$
Phases have fixed boundaries and fixed endpoint states. At every
possible end of the bridge in a delay phase, request the answer
on the main word after the additional prefix $z$. For a crossing
phase, take the main prefix ending at each possible bridge end
and append a fixed distinguishing suffix for $q,s$. Request the
answer there on a separate run. Such a suffix exists by minimality.

Take $m=\max(1,\lfloor c_L T\rfloor)$ on delays and the corresponding
choice with $B$ on crossings. Omit observations for singleton phases.
All lengths including distinguishing suffixes fit for sufficiently
large $n$ by taking $c_L$ small. The single-observation continuations
consume at most $b'/2$ runs since $B\le4b'$. The main observations
fit in the remaining runs by repeating the main word and dividing
the times into sets of size at most $a$, since $T\le4ab'$.
All lists are specified independently of the random program.

Two main words with different choices have a last differing phase.
At the later bridge end the later run is at $q$ and the earlier one
has completed a positive number of $w$ blocks. Their remaining main
letters coincide. Equal final states imply equal states back to that
cut by inversion. This contradicts correctness either after $z$ on
the common tail or on the two separate copies of the distinguishing
suffix starting there. Hence each program needs distinct final states
for all main words whose associated lists it solves. Average over
programs to obtain at least half the product of the choice counts,
which is $\Omega_L(M)$.

**Limits.** This lower bound can be strict, already at $a=n,b=1$
by [ER117](forks.md). The matching upper bound in
[ER137](reuse-paths.md) gives a class on which the weighted paths
alone suffice.

[Checks](check_reuse.py) · [General results](../GENERAL.md)
