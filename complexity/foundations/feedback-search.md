# Feedback can be useful even when its message reveals nothing about the answer

[Foundations](README.md) · [Predictive states](parts.md) · [Feedback in graph search](../independent-set-search/feedback.md) · [Checks](check_feedback_search.py)

Two devices differ at one hidden point. Pressing a button reads
a bit and moves the point under inspection. With 40 buttons one
fixed experiment needs **1,099,511,627,775 presses**. Let the
reader send one 20-bit message to the person choosing the buttons
and **4,194,740 presses suffice**. The message has exactly the
same value in both devices for every starting point.

What the message changes is which **walk** is worth taking. Below,
the entire cost curve for that walk has a composition law. Two
systems with the same number of candidates and the same optimal
total travel can be separated by adjoining one hidden bit.
In [a second experiment](cascades.md) earlier answers can direct
a tester to one of just four informative queries out of $2^n$.

The button rules and the potential argument come from the companion
manuscript *Questions that change their answers* in `alien/ChangingAnswers`.
It asks how long two states of one device can agree. Here we compare
two known devices from a random hidden state, with no resets.

## FC39 · The price of directing a search

All vectors are binary with addition modulo two. Press $i$ reads
$f_i(x)$ and then moves from $x$ to $x+e_i$. Write
$D_i h(x)=h(x+e_i)+h(x)$. First impose the manuscript's rules

$$
        D_i f_i=1,\qquad D_i f_j+D_j f_i=1\quad(i\ne j).
$$

Every press flips its own answer. For any two buttons exactly
one changes the other's answer at a given point.

### What can escape every experiment missing one button?

From zero, suppose two devices agree on all words using a proper
subset of the buttons. For $n\ge3$ there is just one possible
nonzero difference,

$$
       g_i(x)=f_i(x)+D_i 1_{\{v\}}(x),\qquad v=(1,\ldots,1).
$$

Indeed, for the difference of two laws the parity along a word
is unchanged by cancelling a repeated button or interchanging
adjacent different buttons, by the two rules. It therefore depends
only on the endpoint, giving a potential whose discrete derivatives
are the differences. By hypothesis the potential is constant on
every face $x_j=0$. Their union contains every vertex except $v$,
and they share zero. Conversely the displayed difference obeys both
homogeneous rules and changes precisely the edges incident to $v$.
A shortest distinguishing word has length $n$. Even with all
buttons, the two devices agree on the **parity** of the answers
along every closed walk, from every starting point.

Take $f(x)=Mx$ linear. Its [predictive states](parts.md) from
zero are cosets of $K=\ker M$. The changed device has $2^n$
predictive states. Indeed two positions equivalent under all
future words differ by a period $a$ of the whole response vector,
since one can translate both anywhere by the same word. A period
of $g$ would make $(Ma)_i$ a constant supported on at most four
points, hence zero. It must then preserve every pair
$\{v,v+e_i\}$, forcing $a=0$.

### The experiment and the budget

Choose the initial position $X$ uniformly, independently of the
choice of device. There is one uninterrupted run. A deterministic
reader records the individual answers. It must decide the device
without error for every start. We charge worst-case presses.
Computing and storing the transcript are free.

Give the controller feedback budget $b$ if at most $2^b$ different
completed button words occur on the linear device, including
stopping times. This relaxation covers any protocol where the
reader sends at most $b$ binary decisions and no other information
through timing. The constructions send a single message at a fixed
time. At $b=0$ the baseline word is fixed. Any deviation on the
other device already requires different readings.

**Theorem.** For $n$ a positive multiple of eight there are laws
as above with $k=\dim K=n/2$. For $0\le b\le k$ the optimal budget
$T_b$ satisfies

$$
 \max\{2^{n-b}-1,4(2^k-1)\}
 \le T_b\le 2^{n-b}-1+3(2^k-1)+11n .
$$

In fact $T_0=2^n-1$. With unrestricted feedback the lower bound
$4(2^k-1)$ still holds.

**The hidden target.** Couple the two experiments with the same
start $x$. Up to the first different answer they follow the same
path. Its displacement $u$ changes by one coordinate at a time.
The first difference occurs precisely when a traversed edge
touches $v+x$ in displacement coordinates. On the baseline device
every answer is determined by the displacement and the syndrome
$s=Mx$, since the answer to $i$ is $s_i+(Mu)_i$. For perfect detection one walk
must cover every possible target for a given $s$, a translate of
$K$. Our $K$ has minimum nonzero weight four. Distinct targets
therefore take at least four steps to connect. Also $2^b$ walks
of length $T$ cover at most $2^b(T+1)$ vertices in the entire
cube. This proves both lower bounds.

**No feedback.** Traverse the cube in reflected Gray order, taking
a Hamiltonian cycle and removing one edge of its most frequent
direction. Every direction occurs at least twice on the remaining
path. Indeed the reflected path flips bit $1+\nu_2(j)$ on step
$j=1,\ldots,2^n-1$ and the closing edge flips bit $n$. Subtract
the known $(Mu)_i$ at each reading. On the baseline, readings of
each button now agree. On the changed device at least one reading
is flipped, and at most one per direction because the path is
simple. This always detects the change.

**Calibration.** For each $i$ choose distinct $j,l$ different from
$i$. Use the word

$$
                     ii\quad jiij\quad liil .
$$

Each block returns to the start. Keep the first $i$ in each block,
corrected for its displacement as above. These are three disjoint
$i$-edges, so at most one of the three votes can be wrong. Majority
recovers $s_i$ on **both** devices. The resulting message $s$
carries zero information about which device is present, even
though the raw readings might reveal it. Once $s$ is known, any
disagreement with the baseline prediction certifies the change.

**Directing the walk.** Extend a weight-four basis of $K$ to a
basis of the cube by unit vectors. The reader can compute all
complement coordinates of $v+x$ from $s$. Send $b$ of these bits.
The possible targets now form an affine space with $k-b$ free
unit directions and $k$ weight-four directions. Move to one member
in at most $n$ presses. Traverse the space by reflected Gray order,
flipping the unit directions fastest. The $2^k-1$ moves between
blocks each cost four presses, and the remaining
$2^{n-b}-2^k$ moves cost one each. The reader checks every answer
against $s$. Adding the $10n$ calibration presses proves the bound.

**Constructing the matrix.** Use disjoint blocks of eight. In each
block take the four vectors with supports

$$
                    1238,\quad1458,\quad2468,\quad1678 .
$$

They are independent (use coordinates 3, 5, 7, then 2) and their
pairwise intersections are even. All sums have weight divisible
by four, by the weight formula for a symmetric difference. Their
span $K$ has dimension $n/2$. The binary quadratic form
$Q(x)=|x|(|x|+1)/2\bmod 2$ vanishes on it. In a basis beginning
with these vectors write $Q$ as a polynomial, using squares for
linear terms. Each term contains a coordinate outside $K$. Assign
one such factor to the right argument of a bilinear form and the
other to the left. In the original coordinates its matrix $M$
has $x^tMx=Q(x)$ and $MK=0$. Testing unit vectors and pairs gives
exactly the button rules. The polar matrix $M+M^t=I+\mathbf1\mathbf1^t$
is invertible for even $n$, so $2\,\mathrm{rank}(M)\ge n$ and
the kernel is precisely $K$.

## FC40 · The cost to visit any number of candidates

Keep the linear baseline and single changed point. From here
$M$ can be **any** binary $n$ by $n$ matrix, $n\ge3$. We allow
unrestricted feedback. Write $k=\dim K$ and let

$$
 d_r(K)=\dim\operatorname{span}\{a\in K:|a|\le r\}.
$$

**Travel theorem.** With the starting position free, the fewest unit moves to
visit at least $m$ distinct members of one prescribed coset of $K$
is exactly

$$
 L_K(m)=\sum_{r=0}^{n-1}\left\lfloor\frac{m-1}{2^{d_r(K)}}\right\rfloor,
 \qquad 1\le m\le 2^k.
$$

One walk attains **every prefix optimum**. This includes codes
without a basis of minimum-weight words.

Record the first $m$ distinct visits in order. Partition the
coset by translates of the space generated by words of weight at
most $r$. Each class has $2^{d_r}$ members, so the recorded list
changes class at least $\lceil m/2^{d_r}\rceil-1$ times. Each
change requires distance greater than $r$. Summing over the integer
thresholds counts at most the sum of consecutive Hamming distances,
hence at most the travel. This is the same reasoning by components
as in [assignment spectra](../auction-relaxation-gaps/NOTES.md#computing-the-spectra-from-merge-levels).

Greedily select independent kernel vectors in increasing weight
order, obtaining weights $w_1,\ldots,w_k$. Exactly the first $d_r$
are of weight at most $r$. In reflected Gray order on this basis,
move $j$ uses vector $1+\nu_2(j)$ and costs its weight in unit
moves. It costs more than $r$ precisely when $2^{d_r}$ divides $j$.
Thus the first $m-1$ moves attain all the bounds simultaneously.
The equal-weight construction is classical, see
[van Zanten on minimal-change order](https://repository.tudelft.nl/file/File_f913e2cb-254d-40a6-b90e-1486aa2646b5?preview=1#page=1).

**Experimental consequence.** Require total variation distance
at least $\delta$ between transcript laws, $0<\delta\le1$.
For $m=\lceil\delta 2^k\rceil$ the optimal press budget satisfies

$$
                L_K(m)\le T(\delta)\le L_K(m)+11n+1.
$$

Given any syndrome, the target is uniform in its coset. A shorter
walk could hit at most $m-1$ members for **every** syndrome.
The same-start coupling bounds total variation by that hit
probability. Conversely calibrate, move to the start of the optimal
walk and follow its prefix. Take one extra incident step if the
walk has length zero. A mismatch against the recovered syndrome
has probability zero on the baseline and at least $m/2^k$ on
the other device. The additive allowance covers every press.
Finding the greedy basis can be expensive. This theorem measures
interaction with known devices, with no bound on offline planning.

## FC41 · What survives composition?

Combine two baselines on disjoint registers by block sum, keeping
one button press per tick. The changed device has **one defect at
the joint all-ones point**. The question is whether the two
registers can jointly be brought to the hidden position. This
does not model two separate faults. The block sum need not satisfy
the cross-button rule of FC39.

**Theorem.** The list of weights of a greedy kernel basis, with
multiplicities, is a complete invariant for full travel costs
under all such partners. Composition merges the two sorted lists.
The same invariant can be recovered using actual perfect-detection
times under extensions.

Indeed $d_r(K\oplus H)=d_r(K)+d_r(H)$. Project a short vector
to each component for one inclusion and lift each short generator
separately for the other. Thus the list predicts every prefix cost
after composition. To prove necessity, write

$$
 F(K)=L_K(2^k)=\sum_{i=1}^k w_i2^{k-i}
             =\sum_{r\ge0}(2^{k-d_r(K)}-1).
$$

Use a one-dimensional partner $P_t$ generated by a vector of
weight $t$, with $P_0$ denoting the trivial space. Each is a
kernel of a binary matrix. Then

$$
 F(K\oplus P_t)-F(K)=\sum_{r=0}^{t-1}2^{k-d_r(K)} .
$$

Successive differences recover first $2^k$ and then every $d_r$.
Even these partners alone separate any different lists.

For example, on five coordinates use two disjoint generators
of weights $1,4$ in one system and $2,2$ in the other. Each has
four targets and full travel six. With the same weight-two
partner the two costs become **12 and 14**. These are exact
travel costs. To expose the difference above calibration overhead,
append $a$ further independent partners of fixed weight $C$
at least the largest weight present. If the old cost is $F$,
the new one is

$$
                       2^a F+C(2^a-1).
$$

The extra allowance in FC40 grows only linearly with $a$.
Consequently subtracting the known second term from the optimal
perfect-detection time and dividing by $2^a$ converges to $F$.
For a finite test take $2^a>11(n+aC)+1$ with $n$ the length before
padding and round down. This recovers every partner test above.
Equal lists guarantee equal travel, with possible differences in
the additive cost of locating the initial coset.

## How much does partial feedback buy?

**Answered in [FC49 and FC64](message-shape.md).** Requiring
the sole bit to be a parity can add $\Theta(2^{4n/7})$
presses in the worst case. When the message omits two syndrome bits the
full-feedback invariant can miss a constant factor.

When the message may have only $b$ bits, the controller has to
cover unions of cosets. Is it always optimal, up to a linear
additive cost in $n$, to send $b$ **linear** bits of the syndrome?
Equivalently for the travel problem, can partitions of the syndrome
space into parallel affine subspaces compete with arbitrary
partitions? The proof of FC40 works inside one coset. It loses
information about short moves between different cosets.
