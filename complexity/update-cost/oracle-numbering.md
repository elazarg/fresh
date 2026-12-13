# RU14 · How much quantification does exact numbering need?

[RU10](short.md) asks whether having small circuits for satisfiability
would suffice to number a set of known size efficiently. Here we can
solve a **membership-access version**. Even with set-dependent advice,
a fixed number of alternating blocks does not suffice in this model.
The result depends sharply on the number of unused names allowed.

## Model and result

Let $U=2^n$. A membership table $X$ of $U$ bits has exactly $U/2$
ones. Assign its members distinct numbers in $[0,U/2+D)$ for
$0\le D\le U/2$. Given a member, the encoder must produce its name.
On every used name the decoder must recover the member. Unused names
impose no condition.

Both procedures can read the same polynomial number of advice bits
depending on the table. Their fixed code cannot depend on the table.
They can make polynomially many adaptive questions per invocation.
An ordinary membership probe is allowed. A stronger question has up
to $d$ alternating blocks of existential or universal binary choices,
each of polynomial length in $n$, followed by a deterministic test
using polynomially many adaptive membership probes. At the leaves
the test can depend on all the choices. For example one existential
block allows asking if **any** member satisfies a specified test.
The answer to each question is one bit. All polynomial bounds have
fixed exponents across lengths.

Write $d$ for the largest number of blocks in any question, with
$d=0$ for membership queries only. The optimal order is
$$
       \boxed{\displaystyle
       1+d=\Theta\left(1+\frac{\log_2(U/(D+1))}{\log_2 n}\right).}
$$
More precisely every family satisfies the lower bound with a constant
depending on its polynomial budgets. A single construction achieves
the upper bound with polynomial local computation. The lower bound
allows free local computation.

| Extra names | Order of $1+d$ |
|---|---|
| Zero | $n/\log n$ |
| $2^{0.99n}$ | $n/\log n$ |
| About $2^{n-\sqrt n}$ | $\sqrt n/\log n$ |
| At least $2^n/n^c$ for fixed $c$ | Constant, membership probes alone suffice |

For the last row sizes must of course respect $D\le U/2$.
No order on the assigned names is required. The lower bound will
use only the fact that decoding reverses encoding.

## Lower bound · turn the existence of names into parity

Use unbounded fan-in AND/OR formulas with negations on input bits.
We use the [parity lower bound in Rossman, Theorem 3](https://www.math.utoronto.ca/rossman/formulas.pdf#page=1).
A depth $h+1$ formula computing parity on $m$ inputs has size
$2^{\Omega(h(m^{1/h}-1))}$. This quantitative form permits growing
depths.

Suppose first that $d\le n$, since otherwise the claimed lower bound
is automatic. Consider the predicate on arbitrary tables
$$
       B(X)=\bigvee_{\text{advice }a}\
       \bigwedge_{i=0}^{U-1}
        [\,X_i=0\ \lor\ {\rm Decode}_a({\rm Encode}_a(i))=i\,] .
$$
Interpret malformed names as failures, and enforce all query caps
even on invalid advice and unpromised tables. A passing name for a
member must be in range. Then

* $B$ is true on **every** table of weight $U/2$.
* It is false on **every** table of weight greater than $U/2+D$,
  since one name cannot decode to two different members.

The smaller weights can behave arbitrarily. Expand $B$ into a
formula of depth at most $d+O(1)$ and size $2^{\operatorname{poly}(n)}$.
A deterministic test with polynomially many membership probes has
a decision tree with at most $2^{\operatorname{poly}(n)}$ leaves,
hence a DNF of that size. Each quantifier block adds one OR or AND
layer and multiplies size by at most $2^{\operatorname{poly}(n)}$.
Adaptivity between questions costs only a further constant depth.
Enumerate all transcripts of the composed encoder and decoder and
OR the accepting transcripts, each an AND of the answer conditions
on that path. Complement a question by dualizing the formula.
Finally expand the advice and index choices. No subexpression sharing
is needed. This argument uses membership-only access to $X$.

Set $L=D+1$ and $m=\lfloor U/(2L)\rfloor$. For an $m$-bit word of
weight $w$ construct $m+1$ inputs to $B$, indexed by $0\le t\le m$.
Repeat each bit $L$ times, add $U/2-Lt$ ones and fill the rest
with zeros. This fits since $Lm\le U/2$. The resulting weight is
$U/2+L(w-t)$. Therefore all tests with $t<w$ reject and the test
at $w$ accepts. **The first accepting index is the weight**, even
though we have no guarantee on the remaining tests.

Testing whether the first acceptance has odd index costs two more
layers and at most a polynomial factor in $U$ in formula size.
This computes parity on $m$ bits. Rossman's bound forces
$m^{1/(d+O(1))}\le\operatorname{poly}(n)$, proving the lower
bound when $m\ge2$. Bounded $m$ needs only the trivial $1+d\ge1$.

## Upper bound · balance small tables and count inside one

First, a threshold test on any array of $B=2^b$ addressable bits
can be asked with $O(1+b/\log n)$ alternating blocks.
Split the array into $2^{\lfloor\log_2 n\rfloor}$ equal pieces at
each level until at most $n$ entries remain. To check that the total
is at least $k$, existentially propose nonnegative lower bounds on
the pieces summing to at least $k$. Universally select one piece and
verify its proposed lower bound recursively. Reject invalid proposals.
Each pair of blocks uses $O(n^2)$ bits or fewer. At the leaves count
directly. Completeness follows by proposing the true counts, and
soundness by summing valid lower bounds. Arrays restricted to a
prefix are obtained by masking later entries to zero.

Taking $B=U$ already solves exact numbering. Count members preceding
a given index by binary search on thresholds, and invert ranks by
binary search on positions. This uses polynomially many questions.
For slack we will instead do these searches inside one bucket.

For $D>0$ put $\delta=D/U$. Take $B$ the next power of two at
least $(16n/\delta)^2$, capped at $U$. If $B=U$, use the preceding
exact method. Otherwise write each address as $(u,v)$, with
$v$ the low $b$ bits. Use the bucket
$$
                         u\oplus g(v)
$$
and slot $v$. This is a permutation of all addresses. Given the
bucket and slot, one evaluation of $g$ finds the original address.

There exists a polynomial-length choice of $g$ for which every
bucket contains at most $\lfloor B/2+\delta B\rfloor$ members.
To see this take $2n$-wise independent uniform shifts $g(v)$.
As in [RU7](slack.md), use a polynomial of degree below $2n$ over
the field of $2^n$ elements, then project to the needed bits. The
coefficients and a field modulus can be given as advice.

In a fixed bucket the $B$ membership indicators are $2n$-wise
independent. They need not have equal means, but the sum of their
means is $B/2$, by uniform shifting of the high part and the global
weight. Let $Z$ be their centered sum. In the expansion of
$\mathbb E Z^{2n}$ all terms with a singleton index vanish.
The other tuples use at most $n$ distinct slots and there are at
most $B^n n^{2n}$ such tuples. Choose an ordered list of $n$ slots,
allowing repetitions, then assign each occurrence to a list position.
Each summand is at most one. Thus
$$
         \Pr(Z>\delta B)\le (n/(\delta\sqrt B))^{2n}\le16^{-2n}.
$$
A union bound over at most $U$ buckets gives a good choice.

Give each bucket $\lfloor B/2+\delta B\rfloor$ consecutive names.
The total fits the budget. Use the local rank in slot order.
The decoder recovers the bucket by division and uses local select
to recover the slot. If the bucket length is polynomial, scan
directly. In general $\log B=O(\log n+\log(U/(D+1)))$, giving the
claimed depth. All computations apart from the alternating choices
and table access can be done with polynomial-size circuits.

## What this says about RU10

An exact numbering algorithm cannot treat an arbitrary membership
table solely as a source of probes and bounded-alternation answers,
even with a helpful string chosen separately for every table.
The proof covers arbitrary assignments of names. Lexicographic
ranking is only an upper-bound technique.

RU10 gives the algorithm the actual small membership circuit.
There are far fewer such tables, and the circuit's description
may help. The formula argument uses correctness for every balanced
table, so it leaves the original implication open.

[Checks](check_local.py) · [Short-stream equivalence](short.md) · [Overview](README.md)
