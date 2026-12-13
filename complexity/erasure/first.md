# The first saving is ten states

Take three letters, three ticks, no private seed, no random tape.
The question is whether the current letter is a given one.
Require error at most $1/4$ for every time, current letter and
question, averaging only over earlier independent uniform letters.

**ER20.** The exact minimum peak width is **17 states**. With
accuracy required on each fixed past as well, it is **27**.

At the first two times there are only one and three possible pasts.
A single mistake would exceed the tolerance. Thus the state reveals
the current letter. Reversibility then recovers the previous state
and hence, at tick two, the whole word so far. Use the nine two-letter
words as the old states at the third tick.

Build these seventeen destinations. A sheet lists the questions
answered yes.

| Sheets | Copies | How to use them on letter $x$ |
|---|---:|---|
| Empty | 2 | Use both |
| Each singleton | 3 each | Use the three copies of $\{x\}$ |
| Each pair | 2 each | Use the four copies containing $x$ |

For each $x$ send the nine old states bijectively to its nine
destinations in the table. Knowing $x$ permits inversion. Each
question is wrong on exactly two of the nine pasts. The two
empty sheets account for the misses and the copies of each pair
account for the false positives. No randomness was drawn.

With the stronger pointwise guarantee a deterministic mistake
has probability one on its word. Hence the machine must reveal
the last letter at every cut. Undoing the updates recovers all
three letters and storing all 27 words is optimal.

## Counting the destinations

Here is a general lower bound for a single update on $m\ge2$
letters with $N$ equally likely old states. Allow at most $f$
errors among the $N$ old states for each actual letter and question,
where $0\le f<N/2$. At one destination let $d$ be the number of
incoming letters, $h$ the number of those letters answered yes,
and $F$ the total number of false positives on the incoming paths.
Each letter can reach it from at most one old state by reversibility.
If its sheet has $k$ elements then $F=dk-h\ge h(d-1)$.

For every integer $1\le j<m$ this destination contributes at most
one to the weighted count

$$
\frac{2h}{j+1}-\frac{F}{j(j+1)}+\frac{d-h}{m}.
$$

Indeed substitute the lower bound for $F$. The result is linear
in $h$. At zero it is $d/m$, and at $h=d$ it is
$1-(d-j)(d-j-1)/(j(j+1))\le1$ because $d$ is an integer.

The total number of true positives is at least $m(N-f)$ and the
total number of false positives is at most $m(m-1)f$. The coefficient
of $h$ after collecting terms is positive. Summing yields

$$
W\ \ge\
f+\frac{2m(N-f)}{j+1}-\frac{m(m-1)f}{j(j+1)} .
$$

Taking $m=3,N=9,f=2,j=1$ gives 17.

## Exact and fractional versions

Whenever $mf\le N$, take $f$ empty sheets, $N-mf$ copies of every
singleton, and $f$ copies of every pair. Use each nonempty sheet
on exactly its members and all empty sheets on every letter.
Each letter uses $N$ slots and every error count is $f$. This
attains the bound for $j=1$.

More generally put $b=1+(m-1)f/(N-f)$ and $j=\lfloor b\rfloor$,
so $1\le j<m$. In a fractional assignment use $f$ empty sheets.
Give each letter $N-f$ correct slots divided between sizes $j$
and $j+1$ in proportions $j+1-b$ and $b-j$. Within each size
use equal multiplicities for every subset, dividing the per-letter
allocation by the number of subsets of that size containing the
letter. Each wrong letter is included $(N-f)(b-1)/(m-1)=f$
times. Every contributing destination saturates the count above.
This proves fractional optimality and gives an integer construction
when those multiplicities are integral. Otherwise round them down
and fill the missing correct slots for each letter with singletons.
This only reduces false positives and costs $O_m(1)$ extra states.

The lower bound assumes equally likely distinct old states. After
the 17-state update some destinations are three times as likely as
others. Applying this uniform formula again would lose that fact.
[ER18](source.md) keeps track of these probabilities through many
updates.
