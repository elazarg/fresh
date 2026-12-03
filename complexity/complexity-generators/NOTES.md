# Complexity written as what produces it (3 December 2026)

The owner's request: instead of a numerical size, a succinct description of *what* generates a
cost (log as entropy, product as independence, exponential as subsets, n log n as log n!), in a
form that can be manipulated symbolically, where a number is only a measure taken as the last
step; and the lessons of the autumn's galactic algorithms ([`../galactic-hints/`](../galactic-hints/NOTES.md))
should find a natural place in it.

Tags: **law** = an identity of the calculus, checked by `tests/test_laws.py`. **checked** = counted
here by running a procedure or listing cases. **known** = a published theorem; the reference and how
far it was verified are in [`PRIOR-ART.md`](PRIOR-ART.md) (a separate pass over the literature,
278 lines). **recalled** = from memory. **claimed** = stated in one of the unverified 2026
preprints, as recorded in `galactic-hints`. **reading** = my interpretation.

## Summary

1. **Notation.** A cost is written `demand(generator)`. A *generator* is a collection of cases
   written by how a case is chosen: `[n]` (one of n), `A + B` (or), `A × B` (and, independently),
   `(K → A)` (an A for each of K), `Sub A`, `Sub_k A`, `Ord A`, `A / G` (forgetting G), `Lev A`
   (the yes/no questions of a name for A). There are two *demands*: `name A`, tell which case is
   the actual one, and `visit A`, go through every case. A number appears only when a demand is
   measured: log₂ of the number of cases for `name`, the number of cases for `visit`.
2. **The usual formulas are measures of such expressions.** 27 are checked against counts made
   here (section 2). n log n alone has six different generators, with different lower-order terms
   and different consequences.
3. **`name` and `visit` are the two ends of one scale**: how evenly a permitted question splits
   what remains. For every comparison sort, (mean comparisons) − log₂ n! equals the mean, over
   inputs, of the sum over the questions asked of 1 − h(split), exactly (section 3).
4. **A bound is an exchange rate between two generators**: what the problem asks for, over what
   one step supplies. Exponents are ratios of two names. Every such bound carries one obligation,
   a statement of what a step can supply. Where the obligation is read off the machine (a
   comparison has two outcomes; a block holds so many bits) the bound is a theorem and has stood.
   Where it is an assumption about how procedures behave (a step handles one pair; records move
   whole) it is a hypothesis, and those are the ones that fell. Bounds of `visit` type are almost
   always of the second kind (section 7).
5. **A generator with unequal weights has a line of sizes, and each demand reads one point of
   it**: a search tree reads H₁, a list scanned from the front reads H_½, a repeated request
   reads H₂, a single guess reads H_∞ (section 5). For exchanging many copies the whole line is
   needed (known: Jensen 2019).
6. **Where the galactic results sit.** `A × B` says the parts are independent. Whether a cost is
   additive over `×` is a separate fact about the cost. It is exact for `name` and `visit` of
   plain generators. It fails for sums of products with cancellation, and the gap is closed only
   by steps that act across copies. The consistent additive measures are the "prices" of the
   autumn papers, and their exponent formula is the same exchange rate (section 6).
7. **Old and new.** Every component is standard (species, information bounds, Rényi entropies,
   asymptotic spectra). What is put together here: the two demands with their bridges, the scale
   between them, bounds typed by their obligation, the readings with checks, and a small library
   (`lib/gen.py`). Nothing here is a new theorem.

## 1. The calculus

### 1.1 Generators

| written | read as | cases |
|---|---|---|
| `[n]` | one of n | n |
| `A + B` | an A, or else a B | \|A\| + \|B\| |
| `A × B` | an A and, independently, a B | \|A\| · \|B\| |
| `A^k` | k independent A's | \|A\|^k |
| `(K → A)` | an A for each element of K | \|A\|^\|K\| |
| `Sub A`, `Sub_k A` | a subset of A; k of the elements of A | 2^\|A\|; C(\|A\|, k) |
| `Ord A` | an order of the elements of A | \|A\|! |
| `(K ↣ A)` | different A's for the elements of K | \|A\| (\|A\|−1) ⋯ |
| `A / G` | an A, with G forgotten (G acts freely) | \|A\| / \|G\| |
| `Lev A` | the yes/no questions of a name for A | log₂ \|A\| |
| `Each_k f(k)`, `Any_k f(k)` | an f(k) for every k; an f(k) for one k | product; sum |

`Lev` and `Sub` undo each other: a case of A is the set of questions answered "yes" in its name,
`Sub (Lev A) = A`. `Lev A` has a whole number of elements only when \|A\| is a power of two; the
rounding is the first place where many copies behave better than one (section 6).

### 1.2 Demands

* `name A`: tell which case of A is the actual one. Measure: log₂ \|A\| answers.
* `visit A`: do one unit of work for every case of A. Measure: \|A\| steps.

A procedure can be given both: `visit [n] · name [n]` is "for each of n items, find its place".

### 1.3 Laws

Identities between generators. Each is a bijection, and each is the skeleton of a way to organise
work. (law; 1139 instances checked)

| | identity | as a way of organising work |
|---|---|---|
| I1 | `Sub (A + B) = Sub A × Sub B` | split the ground set and treat the halves separately |
| I2 | `(A + B → C) = (A → C) × (B → C)` | split the arguments |
| I3 | `(A × B → C) = (A → (B → C))` | tabulate on one argument |
| I4 | `(A → B × C) = (A → B) × (A → C)` | split the value |
| I5 | `Sub A = (A → [2]) = Any_k Sub_k A` | a yes/no for each; or a size, then a set of that size |
| I6 | `Ord [n] = Each_{k≤n} [k]` | insert the items one at a time |
| I7 | `Ord (A + B) = Sub_{\|A\|} (A + B) × Ord A × Ord B` | merge two sorted halves; read the other way, split around a pivot |
| I8 | `Sub_k (A + B) = Any_j Sub_j A × Sub_{k−j} B` | |
| I9 | `(K ↣ A) = Sub_{\|K\|} A × Ord K` | choose, then arrange |
| I10 | `Lev (A × B) = Lev A + Lev B`, `Lev (Sub A) = A` | the questions of independent parts are separate |

Laws for the demands. (law; checked)

| | | |
|---|---|---|
| N1 | `name (A × B) = name A + name B` | independence turns into addition |
| N2 | `name (K → A) = visit K · name A` | |
| N3 | `name (Sub A) = visit A` | naming a subset is one answer per element |
| N4 | `name (A / G) = name A − name G` | forgetting is subtraction |
| N5 | `name (A + B) = h(p) + p · name A + (1 − p) · name B`, p the share of A | **the entropy law** |
| N6 | `name A = visit (Lev A)` | naming is visiting the questions |
| V | `visit (A + B) = visit A + visit B`, `visit (A × B) = visit A · visit B`, `visit (Sub A) = 2^(visit A)` | |

Here h(p) = −p log₂ p − (1−p) log₂(1−p) is the measure of one answer that is "yes" a fraction p of
the time. N5 is where "log as entropy" enters: the logarithm of a sum is not a sum, and the
correction is exactly h. N3 and N6 are the two bridges between the demands.

Two derivations, produced by `expand` in the library:

    name Sub_k [n]  =  name Ord [n] − name Ord [k] − name Ord [n − k]              (I7, N1, N4)
                    =  n h(k/n) − ½ log₂(2π (k/n)(1 − k/n) n) + small              (Stirling; checked)
    name ([3] + [5])  =  h(3/8) + 3/8 name [3] + 5/8 name [5]  =  3                (N5)

Inequalities come with a map (law; checked as numbers): an order is in particular a function
"who comes i-th" (n! ≤ nⁿ); one item from each of k equal blocks is a k-subset ((n/k)^k ≤ C(n,k));
choosing k different items in order is choosing k items ((n choose k) · k! ≤ n^k).

### 1.4 Exchange

A step of a procedure supplies a generator s: the outcomes it can report, or the cases it can
dispose of. The problem asks for a generator t. Then

    steps  ≥  name t / name s        if a step reports one of |s| outcomes,
    steps  ≥  visit t / visit s      if a step disposes of at most |s| cases.

Both are pigeonhole. The content is in the two generators and in the *obligation*: the sentence
after "if". Examples: `name [n] / name [2]` (binary search), `name [n] / name [B]` (a tree with
B-way nodes), `name (Ord [n] / (Ord [B])^(n/B)) / name Sub_B [M]` (sorting with block transfers:
orders of n records, the order inside each incoming block of B not counted, bought one choice of
B places among M at a time; this is the counting argument of Aggarwal and Vitter, recalled).

### 1.5 The library

    from gen import One, Sub, Order, Fun, Lev, name, visit, expand, approx
    import sympy as sp
    n, k = sp.symbols("n k", positive=True)
    g = Sub(One(n), k)
    g.words()            # 'k of (one of n)'
    expand(g)            # name Ord [n] - name Ord [k] - name Ord [-k + n]
    name(g).measure()    # log(binomial(n, k))/log(2)
    approx(g)            # Stirling form
    (name(One(n)) / name(One(3))).value(n=24)     # 2.89: weighings for 12 coins, heavy or light

Generators with numeric parameters can also be listed (`elements()`), which is how the laws are
checked.

In the other direction, `tools/read.py` takes a formula and lists the generators of small depth
whose measure agrees with it, exactly or in the leading term (909 demands are tried, at five
sizes up to 2^64):

    $ .venv/bin/python -B complexity/complexity-generators/tools/read.py "n*lg(n)"
       =  name ([n] -> [n])           for each of (one of n): one of n
       =  visit ([n] x Lev [n])       one of n, and independently one of the yes/no questions that name (one of n)
       =  name (Lev [n] -> Sub [n])   for each of (the questions that name one of n): a subset of (one of n)
       ~  name Ord [n]                an order of (one of n)        (-0.023 at n = 2^64)

The list is a set of questions to put to a bound (which of these is the procedure going through,
or naming?), not an answer.

## 2. What the usual formulas are

Each row was checked by running the procedure or listing the cases (`experiments/readings.py`;
the last column of its output says what was counted). "Rounded" means every factor of the
generator is rounded up separately.

| usual number | generator | relation |
|---|---|---|
| ⌈log₂(n+1)⌉, search among n sorted keys | `name [n+1]` | exact, rounded |
| Σ_{k≤n} ⌈log₂ k⌉, binary insertion, worst case | `name Each_{k≤n} [k]` | exact, rounded |
| the same sum, merge sort, worst case | `name Each_{k≤n} [k]` | exact, rounded |
| log₂ n! | `name Ord [n]`; also `name Each_{merges} Sub_{m/2} [m]` | exact |
| 2(n+1)H_n − 4n, quicksort, average | `name Ord [n] / (mean of h(split))` | exact count; leading term |
| log₂ C(m+n, m), merging | `name Sub_m [m+n]` | lower bound; the plain merge spends m+n−1 |
| n H(m₁/n, …), sorting with repeated keys | `name (Ord [n] / (Ord [m₁] × ⋯))` | leading term |
| 1.3644 n, building a heap | `name Each_{nodes v} [size of the subtree of v]` | lower bound; count of heaps exact |
| 2n − (3/2) log₂ n, bits for a binary tree | `name (Sub_n [2n+1] / [2n+1])` | exact |
| log₃(2n), weighings for one odd coin | `name ([n] × [2]) / name [3]` | bound; one coin short at every size |
| log_φ N, Euclid's algorithm, worst case | `name [N]` against words with no two ones adjacent | exact |
| (n/B) log_{M/B}(n/B), block transfers to sort | `name (Ord [n] / (Ord [B])^(n/B)) / name Sub_B [M]` | same order |
| log₂ log₂ u | `name Lev [u]` | exact |
| log* n | how many times `Lev` applies before one case is left | exact |
| n(n−1)/2, insertion sort, worst case | `visit Sub_2 [n]` | exact |
| 2ⁿ − 1, the tower puzzle | `visit Sub [n]`, less the empty set | exact |
| (n−1)(n−2) 2^(n−3), subset method for tours | `visit (([2] ↣ [n−1]) × Sub [n−3])` | exact |
| n 2^(n−1), summing over all subsets | `visit ([n] × Sub [n−1])` | exact |
| n^(log₂ 3), n^(log₂ 7), recursive products | `visit (Lev [n] → [3])`, `visit (Lev [n] → [7])` | exact |
| (n/2) log₂ n, butterflies of the Fourier transform | `visit ([n/2] × Lev [n])` = `name ([n] → [√n])` = log₂ \|det\| | exact |
| n log₂ n / h(1/3), for T(n) = T(n/3) + T(2n/3) + n | `visit [n] · name [n] / h(1/3)` | exact solution |
| xⁿ with Σ x^(−aᵢ) = 1, for T(n) = Σ T(n − aᵢ) | `visit` (ways to write n as a sequence of the steps) | exact |
| √N, samples until two agree | `visit S` where `Sub_2 S` has N cases | up to √π/2 |
| n ln ln n, the sieve | Σ over primes p of `visit [n] / visit [p]` | leading term |

Some of these say something the number does not.

* **Building a heap is linear because it names little.** A heap on n keys fixes, for each node,
  which key of its subtree is on top, and nothing else: `Each_v [s_v]`, Σ_v log₂ s_v ≈ 1.3644 n
  answers. Emptying the heap names the rest, `Ord [n] / Each_v [s_v]`. (checked: the count of
  heaps; known: the bound is Gonnet and Munro's, recalled)
* **Selection is linear for the same reason.** Splitting around the k-th item names `Sub_k [n]`,
  at most n answers, where sorting names `Ord [n]`. The true cost of the median is higher (between
  2n and 3n comparisons, recalled); see section 3 for why a name can fall short.
* **Merge sort and binary insertion have the same signature**, Σ ⌈log₂ k⌉, although one factors
  `Ord [n]` by I7 and the other by I6. (checked for n ≤ 8 over all orders, and by formula to 200)
* **The fast Fourier transform is tight for volume.** The transform stretches each of n directions
  by √n, so the volume it creates is `([n] → [√n])`, (n/2) log₂ n doublings, and each butterfly
  doubles a volume once. The number of butterflies equals log₂ \|det\| exactly. (checked, n ≤ 32;
  the bound for steps that at most double a volume is Morgenstern's, recalled)

### The same number from different generators

| generator | exact measure | occurs as | what follows |
|---|---|---|---|
| `name Ord [n]` | n log₂ n − 1.4427 n + ½ log₂ n + 1.33 | sorting by comparisons | a proved bound; becomes the name of a quotient when keys repeat or the order is partly known |
| `name ([n] → [n])` | n log₂ n | n independent searches | independent, so parallel; becomes n log h when only h targets exist |
| `visit ([n] × Lev [n])` | n log₂ n | passes of merge sort; butterflies (with n/2) | a description of one procedure; no bound follows from it |
| `name ([n] → [√n])` | ½ n log₂ n | Fourier transform, volume | a proved bound, for steps that at most double a volume |
| `name Ord [n] / mean h` | 1.386 n log₂ n | quicksort, average | uneven questions |
| Σ_k `visit [n] / visit [k]` | n ln n + 0.577 n | waiting until all n have been seen | a sum of waiting times; not a name |

The leading term is shared; the lower-order terms and the consequences are not. This is the
concrete sense in which "O(n log n)" loses what produced it.

The square root likewise: half of an independent pair (`A = B × B`, visit the halves: meet in the
middle); pairs (`Sub_2 S` must reach N: collisions); one side of a square arrangement
(`[n] = [√n] × [√n]`: balanced blocks); the spread of a sum of n independent terms (the parity
polynomial of degree √(ℓ log ℓ) in the galactic #SAT algorithm); the diagonal of a rectangle
(the exponent ½ of the galactic Fourier bound, `galactic-hints` hint 3); and amplitudes in quantum
search, which this calculus does not express.

## 3. One scale between `name` and `visit`

A question splits the cases that remain into those answering yes and those answering no. If the
yes-share is p, the answer is worth h(p). A procedure that ends knowing the case has gathered
log₂ \|A\| in all (N5 applied down the tree), so, for cases taken equally likely:

    mean number of questions  −  name A   =   mean over cases of  Σ over the questions asked (1 − h(p))

(law: the chain rule for entropy; checked on three sorting procedures at n = 5 and 7, where the
two sides agree to 10⁻⁹). Even questions give `name A`. Questions that can only split off one case
at a time give about `visit A`. Everything else lies between, and the excess is located question
by question.

When the demand asks for less than the case (an answer Y that several cases share), a second term
appears: mean questions − H(Y) = Σ_v p_v (1 − h(s_v)) + H(T | Y), where T is the record of the
questions and answers. The new term counts what was learned and then thrown away. Parity of n
bits read one at a time has perfectly even questions and costs n for a one-bit answer: all of the
excess, n − 1, is in the second term. (Codex, `../comparison-profiles/`, written in reply
to this note; the identity re-derived here: Y is a function of T, so H(T) = H(Y) + H(T | Y), and
H(T) = Σ_v p_v h(s_v) by the chain rule.)

* Quicksort's constant is the price of uneven questions: the mean of h over a uniformly random
  split is 1/(2 ln 2) = 0.7213, and 1/0.7213 = 1.386 = 2 ln 2. With the median of three the mean is
  7/(12 ln 2) = 0.8416, giving 1.188. Both are the textbook constants. (checked)
* For T(n) = T(n/3) + T(2n/3) + n the exact solution is n log₂ n / h(1/3) + C n: each pass over the
  data settles h(1/3) answers per item. (checked; in the general theorem of Drmota and Szpankowski
  the same denominator appears, known)
* Merge sort wastes 0.4426 n, all of it inside merges: a merge of m items spends m − 1 where its
  factor `Sub_{m/2} [m]` holds log₂ C(m, m/2). (checked)
* **The generator does not fix the cost; the generator with the permitted splits does.** One odd
  coin among n, heavy or light, is `[n] × [2]`; a weighing has three outcomes; `name ([n] × [2]) /
  name [3]` allows 13 coins in three weighings and 4 in two. A weighing of j against j coins can
  only split 2n cases as 2j + 2j + (2n − 4j), and the search over all plans finds 12 and 3: one
  coin short at every size. With one extra coin known to be good, the bound is met. (checked)
* Finding the largest of n keys names only `[n]`, yet costs n − 1 comparisons: a comparison
  between two unbeaten keys splits off one candidate. Here the `visit` bound is the right one,
  and it has a proof. Sorting the n² sums x_i + y_j has n^O(n) possible orders but needs about n²
  comparisons between sums; if differences may also be compared, O(n log² n) suffice (known:
  Fredman 1976; Kane, Lovett, Moran 2018).

## 4. Growth classes as shapes

`Sub` and `Lev` make a ladder: `Lev Lev [n]`, `Lev [n]`, `[n]`, `Sub [n]`, `Sub Sub [n]`. A cost T
is `visit (Sub Q)` for a set Q of yes/no questions (Q = `Lev T`), and the usual classes are
shapes of Q in terms of the input:

| class | Q | read as |
|---|---|---|
| n^k | `[k] × Lev [n]` | k names of an input position |
| n log n | `Lev [n] + Lev Lev [n]` | a position and one of its questions |
| (log n)^k | `[k] × Lev Lev [n]` | k names of a question |
| n^(log n) | `Lev [n] × Lev [n]` | a position for every question of a position |
| 2^√n | one side of `[n]` arranged as a square | |
| cⁿ | `[n]`, at log₂ c answers each | a part of an answer for every input item |

"Polynomial" is then "a fixed number of names of the input size", and the exponent is the ratio
`Q / Lev [n]`: a ratio of two names.

**Recursions.** A recursion that makes a calls on inputs b times smaller has one of a branches for
each of the `Lev_b [n]` levels: `visit (Lev_b [n] → [a])` = n^(log a / log b). The exponent is
`name [a] / name [b]`, branching gained per unit of size given up. For unequal parts the exponent
p solves Σ aᵢ bᵢ^p = 1 (Akra and Bazzi), and for T(n) = Σ T(n − aᵢ) the growth rate x solves
Σ x^(−aᵢ) = 1. These are one equation: the number of root-to-leaf paths of total length L grows
as 2^(cL), where c is the rate of a code whose symbols last aᵢ (Shannon's noiseless channel with
unequal durations, recalled), and equally the dimension of a self-similar set with pieces scaled
by bᵢ (known: Dube 1995). (checked for five step sets)

**How a fixed saving shows up.** The table in `complexity/galactic-hints/NOTES.md` ("why the crossover is
galactic") reads in this notation as: an identity saves a factor ρ per level, so the saving is
`visit (levels → [ρ])`, and the levels are `Lev_b [N]` if one more level needs b times the size
(a new exponent), `Lev_a Lev [N]` if it needs the a-th power (a power of log N), and the height
of the ladder if it needs 2^size (a factor per unit of log* N). (reading)

## 5. More than one size

Let the cases of a generator have probabilities p₁, …, p_r. Put S_α = Σ pᵢ^α and
H_α = log₂ S_α / (1 − α), with H₁ Shannon's entropy. The length of the name of case i in the best
code is its surprise −log₂ pᵢ, and H_α is one way of averaging it:
H_α = (1/t) log₂ E[2^(t · surprise)], t = 1 − α. (law; checked)

Every S_α multiplies over `×` and adds over `+` (checked), and every H_α rises when the
probabilities are spread out further (checked on 200 random cases; known: Schur concavity). They are
different consistent sizes of one generator, and different demands read different ones
(`experiments/spectrum.py`):

| demand | reads | status |
|---|---|---|
| a name that never fails | H₀ | definition |
| a name, on average; depth of the best search tree | H₁ | known; checked (Huffman, 14 copies of a 0.9 coin: 0.4719 against 0.4690) |
| visits, likeliest first, until the case is met; position in the best list | H_½ | known (Arikan 1996); checked (4000 copies: 0.6764 against 0.6781) |
| two independent draws agree | H₂ | definition; exact |
| one guess is right | H_∞ | definition; exact |

For 10,000 keys requested with frequency 1/rank: H₀ = 13.29, H_½ = 11.98, H₁ = 9.53, H₂ = 5.86,
H_∞ = 3.29; the best tree has mean depth 9.56; the best list has mean position 1022, within
Arikan's bounds around 2^11.98; one slot holding the likeliest key is hit 10.2% of the time.
(checked) So a tree, a list, a repeated request and a one-entry cache are four demands on the
same generator, reading four of its sizes.

`name` and `visit` are again two points of one family: Campbell's cost (1/t) log₂ E[2^(t · length)]
of a code is at least H_{1/(1+t)}, with equality for suitable lengths. t → 0 is naming on
average; t = 1 is visiting; t → ∞ is the name that never fails. (known: Campbell 1965; checked)

Exchange needs the whole line. Say that one weighted generator *majorizes* another when it is
less spread out. The largest r for which rn copies of Q majorize n copies of P, for large n, is
the least of H_α(P) / H_α(Q) over all α from 0 to ∞ (known: Jensen 2019, Theorem 3.11). With equally likely cases all H_α coincide, which is why the plain
information bounds of section 1.4 are ratios of two logarithms and nothing more.

The prior-art pass found Rényi orders attached to guessing, collisions and extraction, and no
reading of data structures or adaptive algorithms by Rényi order. The table above is such a
reading, obtained by applying known theorems; I have not searched further.

## 6. Where the galactic results sit

**Independence is a statement about the generator; additivity is a statement about a measure.**
`A × B` says the two parts are chosen independently. Whether a cost on `A × B` is the sum (or
product) of the costs is a separate fact. (`experiments/copies.py`)

| generator and cost | one copy | per copy, many copies | kind of gap |
|---|---|---|---|
| `name [3]`, questions about all copies at once | 2 | log₂ 3 = 1.585 | rounding; vanishes like 1/m |
| `name [3]`, questions about one copy at a time | 2 | 2 (checked for m ≤ 3 by search) | none |
| name of a 0.9 coin, on average | 1 | h(0.9) = 0.469 | a constant factor; from uneven weights |
| 2 × 2 matrix product, log₂ of the number of products | 3 by definition, 2.807 with seven products | below 2.3713 (recalled); 2.25 (claimed); at least 2 | the exponent; from cancellation |
| `name`, `visit` of plain generators | | exactly additive, multiplicative (N1, V) | none |

Three things follow, and they are the three hints of `galactic-hints` in this notation.

1. **Gains from copies need steps that act across copies.** With questions confined to one copy
   the cost of `[3]^m` is exactly 2m. Block codes, the seven-product identity used recursively,
   and combining messages on a network are all steps across copies. "Records move whole" and
   "each product involves one triple of indices" are assumptions that steps are confined, and they
   are what the refuted bounds assumed. (reading; hint 5 and survey rule R3)
2. **The consistent measures are the prices.** A measure that multiplies over `×`, adds over `+`
   and respects "can be obtained from" is what Strassen calls a spectral point and the autumn
   papers call a price. For plain generators there is one (the number of cases). For weighted
   generators there is the line of section 5. For arrays with cancellation there are many, and
   the cost per copy is the largest of them (known: Strassen). In `copies.py` the three ranks of
   the 2 × 2 product across its splits are three such measures, each equal to 4, which is where
   "at least 2" comes from. (hint 1)
3. **The exponent formula is the exchange rate of section 1.4 with a price in place of a count:**
   rate(s → t) = the largest, over prices φ, of log φ(t) / log φ(s). With one price this is
   `name t / name s`, as in log_B n or log₂ 7 / log₂ 2. With prices that are distances between
   the places where the indices live it is a ratio of lengths: perimeter over the cost of a
   three-way label for the matrix exponent, a diagonal against two sides for the Fourier bound.
   (hint 3) The equality of the best method with the largest price is proved by compactness, so
   it gives the rate and no size at which it is reached: an identity is known to exist and is not
   exhibited. (hint 4; known: only for additive resources, such as joins and loop nests, does
   duality return the method itself)

A third coordinate is then natural: *where* a generator is held. "A case of A known at both u and
v" is a wire, its cost is `name A` times a distance, and the distance is the variable. That is
the subject of `complexity/galactic-hints/SURVEY.md`; this note adds only that it is the same exchange rate.

## 7. Bounds typed by their obligation

A lower bound in this notation is a rate with an obligation attached (section 1.4). The two types
have very different records.

| bound | type | obligation | status |
|---|---|---|---|
| sorting, log₂ n! comparisons | name | a comparison has two outcomes | theorem |
| search, log₂(n+1) | name | same | theorem |
| distinctness, n log n algebraic tests | name of `Ord [n]` (the pieces of the set to be recognised) | tests have bounded degree, so the region of one outcome has few pieces | theorem (Ben-Or 1983, known) |
| space for a tree, a subset, a permutation | name | a bit has two values | theorem |
| Fourier transform, ½ n log n | name of a volume | a step at most doubles a volume: coefficients bounded | theorem with the obligation (Morgenstern, recalled); claimed N (log N)^(1/2+o(1)) without it |
| largest of n keys, n − 1 | visit | a comparison removes one candidate | theorem (the obligation is proved) |
| sorting X + Y, n² | visit | only sums are compared | theorem with the obligation; O(n log² n) without it (known) |
| integer product, n² (Kolmogorov) | visit `[n] × [n]` | every digit pair is handled | fell 1960 (recalled) |
| matrix product, n³ | visit `[n]³` | every triple is handled | fell 1969 (recalled) |
| 3SUM, n² | visit `Sub_2 [n]` | every pair is handled | fell by logarithms 2014 (recalled); exponent 1.9992 claimed |
| all-pairs shortest paths, n³ | visit `[n]³` | every triple | fell by 2^√log n 2014 (recalled); 2.9995 claimed |
| satisfiability, 2^(δn) | visit `Sub [n]` | every assignment, up to a constant in the exponent | claimed false, twice |
| block transfers to sort integers | name, with step `Sub_B [M]` | records move whole | claimed false (`complexity/galactic-hints/TRANSFER.md`) |
| tree evaluation, log² n space | holding every value on a path whole | values are held whole | fell 2024 (Cook and Mertz, recalled) |

Reading: the dividing line is whether the obligation can be read off the machine. A `name`
bound asks how many outcomes a step has. That is usually a property of the machine (two outcomes
of a comparison), and then the bound is a theorem; it is not when the outcomes were counted under
an assumption about procedures, as with "records move whole" in the row on block transfers. A
`visit` bound asks how many cases a step can dispose of, which is a statement about every
procedure that will ever be written; where it could be proved (the largest key, X + Y with sums
only) the model is very restricted. So the notation gives a test to apply to a hypothesis before
relying on it: write it as a rate, and say what its obligation is and where it comes from.

The same typing accounts for a familiar asymmetry. A `name` bound is at most
`name (outcomes) / name (step)`. For a question with a yes/no answer the outcome is one bit, so a
`name` bound has to count something in the middle of the computation: what crosses a cut between
two parties (communication complexity), or between two periods of time (the logarithmic bounds
for dynamic data structures in the cell-probe model; recalled). Those are theorems, and they are
small, because what crosses is measured against a whole word or a whole message per step. Every
large bound for a yes/no question on a general machine is therefore of `visit` type, and its
obligation is itself a statement about all procedures. That is where the unproved hypotheses
live:

| standing hypothesis (recalled; not checked against the current literature) | generator visited | the obligation, in words |
|---|---|---|
| orthogonal vectors, n^(2−o(1)) | `Sub_2 [n]` | pairs are examined a few at a time |
| edit distance, longest common subsequence, n^(2−o(1)) | `[n] × [n]` | every cell of the table matters separately |
| min-plus convolution, n^(2−o(1)) | `[n] × [n]` | no cancellation is available to merge pairs |
| k-clique, n^(ωk/3) | `Sub_k [n]`, bought three parts at a time by a matrix product | nothing is shared beyond triangles |
| online matrix-vector products, n^(3−o(1)) in total | `[n]` queries × `[n] × [n]` | work is not shared between queries: steps confined to one copy |
| matrix product by "combinatorial" methods, n^(3−o(1)) | `[n]³` | no cancellation, in a model that is not defined |

Each obligation is one of the three ways section 6 says a count can fail to be additive: a step
that acts across copies, cancellation, or an uneven weighting that a typical-case method
exploits. (reading)

## 7b. Maintaining against using

The question (from the owner): among representations that keep everything the future needs,
what trade-offs are forced between the work of maintaining them and the work of using them?

**Setting.** Updates arrive and queries follow. Two histories are equivalent when every future
query gives the same answer after both. A representation keeps everything the future needs if it
determines the class of the history. Maintaining means rewriting the representation on an update,
and using means reading it on a query. Let Q be the incidence between updates and queries, with
"query q depends on update u". Write `Dep q` for the updates a query depends on and `Infl u` for
the queries an update affects.

**Two face values.** Both are representations that keep everything.

| representation | generator kept | maintain | use |
|---|---|---|---|
| the log of updates | the history itself (more than needed) | 1 | `visit (Dep q)` |
| the table of answers | the class itself, written as `(queries → answers)` | `visit (Infl u)` | 1 |

Everything else lies between: stored values sit in a middle layer, and an update fans out to the
stored values it changes (t_u) while a query fans in from the stored values it reads (t_q). For
linear problems this is a factorisation Q = A·M: column weights of M are t_u, row weights of A are
t_q. It is a three-layer network of wires (updates → cells → queries), the setting of
`galactic-hints`.

**Four forced trade-offs, and one that is not forced.**

1. **The two works are transposes (linear representations).** If Q = A·M with costs (t_u, t_q),
   then Qᵀ = Mᵀ·Aᵀ is a representation for the transposed family with costs (t_q, t_u). So the
   frontier of a family is the mirror image of the frontier of its transpose. (proved, one line;
   checked on every solution found in `experiments/maintain_use.py`; it is the transposition
   principle of linear algorithms, and probably known for data structures.) Prefix sums are their
   own transpose after both orders are reversed, which is why their trade-off is symmetric.
2. **Across time scales, use spends depth and maintenance buys branching.** For prefix sums in the
   cell-probe model, which allows any content in a cell, t_q · lg(t_u/t_q) = Ω(lg n) and
   t_u · lg(t_q/t_u) = Ω(lg n) (Pătraşcu and Demaine 2006; recalled). B-ary trees attain both
   sides. In this notation the first is the exchange rate t_q ≥ `name [n] / name [t_u/t_q]`, the
   same as a search in a tree whose nodes have t_u/t_q children. The proof's mechanism is that
   a query must read something written at each time scale, and one read serves one scale.
   Maintenance work decides how many scales one read can cover. The bound counts information
   crossing cuts in time and assumes nothing about steps, so it is a bound whose obligation is
   read off the machine (section 7). It has stood.
3. **Keeping only the minimum costs use.** The space floor is `name` of the classes of
   histories. Coming within r bits of it slows queries: for rank queries on a bit vector,
   redundancy and query time t trade as r ≈ n / (log n)^Θ(t) (Pătraşcu 2008 above; Pătraşcu and
   Viola 2010 below; recalled).
4. **Cheap maintenance needs steps that act on many updates at once.** In external memory the
   cheap-update side (buffer trees, B^ε-trees, logarithmic merging) charges an update a fraction
   of a block transfer by carrying many pending updates in one transfer. This is the "step across
   copies" of section 6. The comparison-based trade-off for dictionaries proved under the
   assumption that keys move whole (Brodal and Fagerberg 2003) was beaten for membership queries
   by hashing (Iacono and Pătraşcu 2012; both recalled). That is the same pattern as the coded
   sorting result in `complexity/galactic-hints/TRANSFER.md`: an obligation about procedures, not about the
   machine.
5. **Not forced: a trade-off that only the lack of subtraction creates.** For "all but one"
   (query i = the sum of every input except x_i), with subtraction one stores the total and
   each input, and pays (t_u, t_q) = (2, 2) at every n. Without subtraction, at t_u = 2 the least
   t_q is 3, 3, 4, 4, 5, 5, 5 for n = 6, …, 12 (computed exactly). For prefix sums the two models
   differ only by one at a few sizes (2 against 3 at n = 6; 3 against 4 at n = 10 to 12; t_u = 2
   in both), as expected when the cell-probe bound above already holds with subtraction. The
   smallest saving is visible at n = 6: the third prefix sum is read as (sum of the first four)
   minus the fourth. This is rule R2 of `complexity/galactic-hints/SURVEY.md` inside data structures.

Exact frontiers for n = 4, …, 8 (least t_q for each t_u, both models) are printed by the script.
Reading of the whole: the forced part of the trade-off is set by how many separate time scales a
query depends on, and by whether the step model can cancel or batch. The first is a count, and
counts stand. The second is an obligation, and obligations of that kind have fallen. (reading)

## 8. What this does not do

* **It does not decide what a step can do.** The generator of the outcomes is easy to write; the
  generator of a step is the whole difficulty of lower bounds, and the calculus only makes the
  place where it enters explicit.
* **Costs that are not counts.** Arguments by adversary beyond one-case-at-a-time, amortised
  potentials, the inverse Ackermann function of union-find, circuit lower bounds, approximation
  thresholds, and anything quantum have no expression here. Parallel time and space are not
  treated; space is `name` of what crosses a moment in time, and that reading is exactly what
  catalytic computing breaks (`complexity/galactic-hints/SURVEY.md`, section 4.4).
* **No complete set of laws exists.** The identities of +, ×, exponentiation have no finite
  basis, for numbers and for types, and entropy inequalities on four or more variables are not
  finitely generated (known; `PRIOR-ART.md` sections 4 and 7). The tables in 1.3 are a working
  set, not an axiomatisation.
* **`Lev` is not canonical.** It depends on a choice of names and has a whole number of elements
  only for powers of two.
* **The readings are choices.** A number can be the measure of several generators (section 2);
  picking one is a claim about a procedure or a problem, to be justified each time.
* Everything marked "claimed" is as unverified as the preprint it comes from.

## 9. Prior work, and the other draft in this workspace

`PRIOR-ART.md` maps nine lines of work. The closest: the symbolic method and species (the
generators and their identities, with average-case cost analysis automated since 1991);
information-theoretic bounds and instance-optimal algorithms (each with its own entropy);
asymptotic spectra (section 6 is this theory); Rényi entropies and guessing (section 5); cost
semantics and graded types (programs, upper bounds). Its list of what the searches did not find
includes a calculus of this kind for worst case and lower bounds, a stated programme of writing
bounds as logs of named counts, and a Rényi reading of data structures. Those absences rest on
ten open searches and are not established.

Codex has written three drafts on the same request, all read here in their main files and all
with passing checkers: `complexity/structural-complexity/before-counting.tex`, described below;
`complexity/what-crosses-the-cut/` (what an algorithm must remember between two parts of its input,
as the table of answers it still owes; one result: the least memory of a fixed stream order is
computable in polynomial time for polynomials of degree two over F₂ and as hard as counting
projected solutions at degree three); and `complexity/comparison-profiles/`, a reply to section 10
of this note (see sections 3 and 10). The first one, `before-counting.tex`, takes a different approach: keep exactly the distinctions that some
permitted surrounding computation can detect (a quotient by contexts), worked out exactly for
three models. Its opening example, three keys each in one of three gaps costing six comparisons
where 27 answers fit in five bits, is the second row of the table in section 6 here. The two
drafts meet there and are otherwise complementary: that one fixes a model and asks what must be
kept; this one keeps the generator and asks which measure a demand reads.

## 10. Open, in order of how concrete the first step is

1. **A spectrum for comparison tasks.** For tasks on separate sets of keys, both log₂(number of
   consistent orders) and the worst-case number of comparisons are additive (the second by an
   adversary argument; checked here only for `[3]^m`). Are there others, and do they decide which
   task can be converted into which? The prior-art pass found spectra for arrays, graphs,
   distributions and circuits, none for orders. *Partly answered by Codex* in
   `../comparison-profiles/`: the whole Campbell line of section 5, applied to decision
   trees (C_t = (1/t) log₂ min over trees of E[2^(t · depth)]), is additive over independent tasks
   when each question concerns one task; mean and worst case are its two ends. For inserting keys
   into sorted lists the line is computed exactly, and two tuples of lists have the same line iff
   they have the same odd parts and the same total power of two; (5, 9, 27) and (3, 3, 135) agree
   in count, worst case and mean, and differ at t = 1. (Its checker passes here.) Still open: what
   the conversions between comparison tasks are, so that the line becomes a spectrum.
2. **Which Rényi order does a given adaptive structure read?** Lists read ½ and trees read 1.
   Move-to-front, splay trees, skip lists and hashing with chaining each have a cost that is some
   average of the surprise; the order may not be a single α.
3. **Type the standing hypotheses.** Go through the hypotheses of fine-grained complexity, write
   each as a rate with its obligation, and sort them by how the obligation could fail (a step
   acting across copies; cancellation; a volume that is not bounded).
4. **A size for the duality.** The exchange rate is reached only in the limit. For additive
   resources the dual solution is the method; for multiplicative ones nothing bounds the number
   of copies. Any bound here would turn "galactic" into a number.

## Reproduce

    .venv/bin/python -B complexity/complexity-generators/tests/test_laws.py           # laws, 2 s
    .venv/bin/python -B complexity/complexity-generators/experiments/readings.py      # 27 readings, 5 s
    .venv/bin/python -B complexity/complexity-generators/experiments/spectrum.py      # weighted generators, 6 s
    .venv/bin/python -B complexity/complexity-generators/experiments/copies.py        # many copies, 1 s
    .venv/bin/python -B complexity/complexity-generators/tools/read.py --selftest     # formula -> generators, 2 s
    .venv/bin/python -B complexity/complexity-generators/experiments/maintain_use.py  # maintain against use, 20 s
