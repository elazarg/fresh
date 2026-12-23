# How far can one five-coordinate construction go?

**Partial results.** The exact Shannon capacity of the seven-cycle remains
open. The following arguments have different scopes.

* [Repricing the nine-part construction](rate.md) gives a small
  conditional improvement under the published scheduling assumptions.
* [Local exchanges](exchange.md) show that even seven simultaneous
  deletions cannot leave the five-coordinate family below while
  retaining its size.
* [Distance patterns](masks.md) give necessary conditions on arbitrary
  codes approaching the Lovász bound. [A counterexample for the
  relaxation](obstruction.md) explains the limit of those conditions.
* [Fourier concentration](spectrum.md) bounds the energy of any
  weighted code on each translate of a three-frequency product.
* [The exact rate of a two-point relaxation](boxes.md) explains why
  even all code inequalities on boxes with up to 74.9% of the
  coordinates free still permit the Lovász rate. This persists for
  [joint tests on unions and on arbitrary sets](unions.md).

The bound below concerns a particular family of constructions.
No priority claim or independent review is implied.

Two words over $\mathbb Z/7$ are confusable when every difference belongs
to $\{0,1,-1\}$. This includes a word paired with itself. A code is a
set of pairwise nonconfusable distinct words. If $\alpha_n$ is its
maximum size in length $n$, the Shannon capacity is
$\Theta(C_7)=\sup_{n\ge1}\alpha_n^{1/n}$.

## The restricted optimum

Take the [Polak–Schrijver construction](https://arxiv.org/abs/1808.07438)
in dimension five, with the maximum extension chosen by `grid_completion`
in [check.py](check.py). Allow arbitrarily many replacements of one word
at a time, keeping 367 words and preserving the code property after each
step. Call this component $\mathcal R$. Allow independent coordinate
permutations, sign changes and translations of its codes.

Use any such codes as the main and auxiliary codes of a valid tuple in
the sense of [Buys, Polak and Zuiddam, §2](https://arxiv.org/abs/2607.29681)
(BPZ). Choose **one profile** and apply their four-number product along
any full binary tree with that profile on every leaf. The root's rate is
the first entry raised to $1/(5n)$ for $n$ leaves.

**Theorem.** The maximum of these rates, even allowing unbounded depth,
is the published BPZ rate $M^{1/200}$, where

~~~
M = 4089635995108338053456272492117641008738901835089431264388780413340766441486608118807897325023935704961
~~~

It lies strictly between $3.258805369885$ and $3.258805369886$. The
finite argument also allows different profiles at the leaves if all
have the same number of pairs, as explained below. This does not cover
arbitrary mixtures, other connected components, different auxiliary
sizes, or changes to the product itself. In particular,
[Tandon's heterogeneous construction](https://arxiv.org/abs/2608.30273)
already gives a higher rate. For the unrestricted problem see the
[bounds tracker](https://teorth.github.io/optimizationproblems/constants/9a.html).

## What one leaf can do

In a main code $I$, choose $b$ distinct words. Pair each chosen word
with a different word confusable with it and with no other member of
$I$. Orient each pair, obtaining two transversals $P_0,P_1$, each of
which must be a code. An auxiliary code $X$ is allowed if no word in
it contacts both transversals. A contact means confusability with some
word in the transversal. The profile is $(a,b,c,d)$ where $a=|I|$,
$c=|X|$ and $d$ counts members of $X$ with no contact. The minimum
number $e_b=c-d$ of contacts in the specified family is

| $b$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 or 10 |
|---|---|---|---|---|---|---|---|---|---|
| $e_b$ | 3 | 6 | 11 | 15 | 22 | 28 | 40 | 45 | impossible |

Here are the enumeration and its completeness argument.

1. The rounded 382-point grid in §3 of Polak–Schrijver leaves 327
   isolated words, with 71 extension candidates and 85 edges between
   them. The Python checker finds a maximum independent extension by
   branching on inclusion of a minimum-degree vertex. At degree zero
   or one, an optimum containing the vertex exists by exchange.
2. A possible replacement has exactly one neighbor in the current code,
   counting equality. Breadth-first search finds 243 codes, each maximal.
   Their intersection $N$ has size 357. The entire set of words avoiding
   $N$ induces five disjoint four-vertex paths. Index their vertices as
   $s_i,q_i,q_{i+1},s_{i+1}$ in path order for $i=0,2,4,6,8$.
   The checker verifies that the component consists of $N$ together
   with all $3^5$ choices of an independent two-set in each path.
3. Replacing a selected word by its private partner is an allowed move.
   Thus the word cannot belong to $N$, and its pair must be
   $\{s_j,q_j\}$ for some $j$. Every subset of these ten pairs is
   available simultaneously by taking the main code $N\cup\{s_j\}_j$.
   If both pairs of a path are used, their internal vertices must go to
   opposite transversals. This is the only orientation constraint inside
   the main code.
4. Apply the inverse of the main symmetry to both codes. Only the
   relative symmetry of $X$ remains. [census.cpp](census.cpp) tries all
   $5!\,2^5\,7^5=64{,}538{,}880$ choices. For each, reject a pair if its
   two ends already share a contact in the image of $N$. The histogram
   of remaining pairs, indexed from zero through ten, is

   ~~~
   57236090 6647950 595300 52650 5800 800 250 0 0 0 40
   ~~~

5. For each surviving subset, count fixed contacts and try both
   orientations per pair, subject to step 3. Reject any overlap on the
   fixed core. On each auxiliary path separately, take the cheapest of
   its three choices avoiding every double contact. These costs add
   because the paths are independent of one another. An incumbent
   prunes only when the fixed cost already reaches it, or the incumbent
   is two, the universal minimum for a nonempty choice by maximality
   of $X$ and disjointness of contacts. The Python checker reconstructs
   each attaining example and checks it using direct coordinate comparisons.

## Why no deeper tree improves the rate

Write primed letters for the other child. The BPZ product has entries

$$
 ((a-b)(a'-b')+cb'+bc',\quad bd'+db',\quad cc',\quad
 dd'+(c-d)(c'-d')).
$$

Fix $b>0$ from the table, put $e=e_b$, and set $C_n=367^n$.
At a node define $z=2d/c-1$ and $q=b_{\rm node}/c$. The product sends
$z,z'$ to $zz'$ and $q,q'$ to $[q(1+z')+q'(1+z)]/2$.
Every leaf has $|z|\le r=(367-2e)/367$. The upper endpoint follows from the contact table.
For the lower endpoint, the checker counts the neighbors of every
word in the union of all 243 codes. The largest count is 11, so
even 16 endpoints have at most 176 contacts with any auxiliary code.
In particular $d\ge191>e_b$.

Applying the recursion with the positive upper endpoints yields

$$
 c=C_n,\qquad |z|\le r^n,\qquad
 b_{\rm node}\le B_n=\frac{b}{2e}\big(367^n-(367-2e)^n\big)
 \le C_n/4.
$$

Indeed $(1-r^i)(1+r^j)+(1-r^j)(1+r^i)=2(1-r^{i+j})$.
Only the common $b$ and the bound on $|z|$ were used. A zero-pair
profile repeated alone gives $367^{1/5}$.

Bound the first entry by $U_1=367$ and, for $i+j=n$, maximize

$$
 U_i U_j + \max\{0, B_iB_j-(U_i-C_i)B_j-(U_j-C_j)B_i\}
$$

over the splits to get $U_n$. In the actual product, increasing either
first entry to its upper bound cannot decrease the answer, since each
child has at least as many words as pairs. Now the expression is
bilinear in the two pair counts and is largest at a corner of
$[0,B_i]\times[0,B_j]$. The two mixed corners do no better than
$(0,0)$ because $U_i\ge C_i$ and $U_j\ge C_j$.

Set $L=M^{1/40}$. Integer comparisons verify $U_n^{40}\le M^n$ for
$1\le n\le319$ in every row, and $4M^4\ge5\,367^{160}$.
For $n\ge320$ one child, say $i$, has at least 160 leaves.
By induction use $L^i,L^j$ as the first-entry upper bounds. Since
$L^i-C_i\ge C_i/4\ge B_i$, the entire bonus at the positive corner
is nonpositive. This proves the bound for all larger trees.
The matching construction has leaf profile $(367,8,367,322)$ and
successive subtree sizes $2=1+1$, $3=1+2$, $5=2+3$, then $10,20,40$
by doubling. The profile product gives $M$ exactly.

## Reproduction

From the repository root with Python 3 and a C++20 compiler named
`g++`, run

~~~sh
python3 complexity/seven-cycle/check.py
~~~

The temporary executable is built outside the repository. The argument
uses the published product theorem. The enumeration and tree comparisons
use integers. For [the separate polynomial argument](masks.md) the
script checks the polynomial identities in integers and runs numerical
regression tests of the inequalities on five-coordinate codes.
