# Escaping the component takes at least eight deletions

Use the component $\mathcal R$ and the five paths in [the census](NOTES.md).
For every $I\in\mathcal R$ and every five-coordinate code $T$,

$$
  |T|\ge367,\quad |I\setminus T|\le7
       \quad\Longrightarrow\quad T\in\mathcal R .
$$

In particular one can replace the single-word moves defining the census
by arbitrary moves deleting up to seven words and keeping at least 367.
The resulting component and restricted optimum are unchanged.

## One expansion problem for the entire component

Let $N$ be the common core of 357 words. The union of all codes in
$\mathcal R$ is $N$ and the five four-vertex paths. Call the remaining
16,430 words exterior. Use 357 slots for the core and two additional
slots per path. For an exterior word $x$, form a set $B(x)$ of slots.

* Include the slots of all core words confusable with $x$.
* For each path let $r$ be the minimum number of contacts with $x$
  over its three independent two-sets. Include the first $r$ slots
  of this path.

The minimum is taken **separately for each exterior word**. This makes
the union of their slots a lower bound on the deletions required.
In detail, set $Y=T\setminus\bigcup\mathcal R$ and $B(Y)=\bigcup_{x\in Y}B(x)$.
On each path, $T$ uses an independent subset that extends to some
independent two-set. If $T$ uses $j$ vertices there, at most $2-j$
vertices of this two-set can be confusable with any $x\in Y$. Thus
even the largest $r$ on this path is at most $2-j$. On the core
all the indicated slots are absent from $T$. Hence

$$
   |B(Y)|\le 367-|T\setminus Y|
       \le \min\{|I\setminus T|,|Y|\}
$$

when $|T|\ge367$. The finite check below proves that every nonempty
independent exterior set with $|B(Y)|\le7$ has $|Y|<|B(Y)|$. Thus $Y$
must be empty, forcing all of $N$ and two vertices per path.

## Finite check

Take a counterexample $Y$ to the expansion assertion of smallest
cardinality. Every individual support has size at least two, as
checked directly. Removing any word leaves a nonempty smaller set
with strictly more slots than words. Therefore $|Y|=|B(Y)|$, and
every slot occurs at least twice. The supports form a connected
intersection graph, since otherwise one component would itself
violate strict expansion.

[exchange.cpp](exchange.cpp) starts from every individual support of
size at most seven. It repeatedly takes unions with intersecting
supports that add at least one slot and keep the size at most seven.
Every connected union is reached by adding supports in a connected
order, skipping contained supports. For each union of size $k$ it
tests whether the exterior words whose supports are contained in it
include an independent $k$-set by enumerating in increasing pool order.
At size seven it can skip the test if any chosen slot has fewer than
two candidates. The program stores exact sorted slot sets through
size six. Residues modulo 64 only provide rejection tests, and all
inclusions are checked exactly.

Run from the repository root with Python 3 and a C++20 compiler.

~~~sh
python3 complexity/seven-cycle/check.py --exchanges
~~~

The visit counts for $k=2,\ldots,6$ are 310, 2,540, 17,930, 141,050
and 1,220,089. There are 81,676,265 visits at $k=7$, counted with
repetitions to save memory. No test found an independent $k$-set.
This leaves larger exchanges and the full value of $\alpha_5$ open.
