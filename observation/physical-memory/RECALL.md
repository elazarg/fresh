# How much must a thread remember?

In all these programs the writes are constants. A thread never acts on what it has read. So its memory
matters in one place only, at the end, when all returned values are compared. What is lost if a thread
can report less than everything it read, or if it reads nothing at all?

| What each thread reports | Last values of registers seen? | What outcomes can show |
|---|---|---|
| nothing, it only writes | no | nothing |
| **one read** | no | **only that not everything is at one point** |
| nothing, it only writes | yes | whether space is a point, a line, or a tree. **Nothing beyond the plane, and no motion** |
| **one read** | yes | **everything** that programs can show |
| **two reads** | no | **everything** that programs can show |

"Everything" means that two worlds that some program tells apart are also told apart by a program of this
kind. It may be longer. The third row is not complete below the plane, see [below](#only-writes).

**Why the step from one to two?** One read says that some signal had arrived. The tests here need a
comparison: this one had arrived and that one had not. Somebody has to hold both facts. A thread with two
reads can. So can a register, since its last value says which of two writes landed later.

The rules are those of [PATTERNS](PATTERNS.md#setting). Threads and registers sit on lines of a world,
every signal arrives, and at rest the lines are points of a space.

## Statements

**Theorem 1 (one read).** Let every thread read at most once, and let only the returned values count. An
outcome that is possible in some world, with any motion, is possible at rest in every space that has more points
than the program has registers. In particular it is possible on a line, however short.

At a single point less is possible. Store buffering has one read per thread.

**Theorem 2 (only writes).** Let threads only write, and let the last value of every register count. An
outcome that is possible in some world, with any motion, is possible at rest on a circle, in the plane, and in every
Riemannian manifold of dimension two or more.

**Theorem 3 (one read and last values, or two reads).** For worlds $M$ and $M'$ these are equivalent.

1. Every outcome of every program possible in $M$ is possible in $M'$.
2. The same for programs in which every thread reads at most once, with last values seen.
3. The same for programs in which every thread reads at most twice, with read values only.

## One read

*Proof of Theorem 1.* Write $a\to b$ if $a$ is before $b$ in a thread, or $b$ is a read that returns
the write $a$ of another thread, or if a chain of such steps leads from $a$ to $b$. Three things hold in every world.

* No operation comes before itself. The steps go forward in time.
* If $a\to b$ are writes to the same register, $a$ lands first. The chain is a route for a signal, and no route from $a$ to
  the register is quicker than the direct one.
* If a read returns $w$ and $a\to$ the read for another write $a$ to the same register, then $a$ lands before $w$. Either
  $a$ is an earlier write of the reading thread, and the read would have preferred it if it landed later. Or the chain goes
  through $w$, as the thread reads nothing else. Then the second point applies.

If the read returns the initial value there is no such $a$. These are the conditions of release-acquire. Now place the registers at different points, **each reading
thread at the register that it reads**, and all other threads at one further point. Call a write *late* if it comes after
the read of its thread, and *early* otherwise.

1. Let all early writes happen in a very short time. Those from threads at the register itself land at once. The others need
   a while. Reads that return the initial value or an early write from the same place happen in that short time too. This
   concerns one register at a time. By the three points an order exists that keeps the original landing order of these writes.
2. A read that returns an early write from elsewhere happens just after that write lands. The thread's own early writes to
   the register landed long before.
3. After all this, do the late writes one by one, with long pauses, each followed by the reads that return it. A
   late write can be done when the read before it is done, and by the first point some write is always ready. $\square$

So with one read per thread the possible outcomes are the same in all spaces with enough points, and they are those of
release-acquire. Nothing about distance, dimension, curvature or motion is left.

## Only writes

*Proof of Theorem 2.* If a register ends with a write of thread $b$, it is $b$'s last write there, in every world. Put the
threads at different points of a round circle, and each register **opposite the thread that wrote its last value**. That thread
is farther from it than all others, by at least some $\delta>0$. Let all writes happen within a time shorter than $\delta$.
Then every register ends as wanted. Distances may be measured around the circle or straight across.
The comparisons are strict, so a small enough circle in a curved space works as well. $\square$

This needs a round circle. For flat spaces with other norms the question is open. The square
norm has only [four directions](DIMENSION.md) from which a write can be last.

What remains below the plane:

* **4 writes** show two places: `A: Wx2 Wy1`, `B: Wy2 Wx1`, with both registers ending at 2.
* **9 writes** exclude lines and trees. They are the [nine writes](SPACES.md#nine-writes-on-a-tree).
  Nine is minimal for this among all programs.
* **14 writes** exclude lines and are possible where three branches meet. Whether fewer writes do this is open. With reads,
  [nine operations](SPACES.md#nine-operations-for-a-triangle) do.

```
A  We2 Wa1 Wb1
B  Wa2 Wb2 Wc1 Wd1 We1
C  Wc2 Wa3 Wd2
D  Wd3 Wb3 Wc3

Final a = 2, b = 2, c = 2, d = 3, e = 2
```

*Why the fourteen work.* On a line, a thread between two others can never beat both of them on the same register if each
also beats it, or beats it by way of a third. An exact check covers all placements on a line. On three branches put A where
they meet and B, C, D at distances 1, 2, 3 from there, each on its own branch. Put $a,b,c,d,e$ at C, D, D, C, B.

**Seeing all landing orders** is much more than seeing the last values here. Eight writes then show motion:

```
A  Wx Wy Wy Wx       landing order on x: B A A B
B  Wy Wx Wx Wy       landing order on y: A B B A
```

The first half needs $Ay+Bx<Ax+By$ and the second half the opposite. So the threads must have moved. With last values
only, Theorem 2 says that no number of writes shows this.

Still, writes with landing orders see less than reads do. They compare only distances from threads to registers, and adding
the same constant to all of these changes nothing. Take points $a_1,a_2,a_3,y_1,y_2,y_3$ with $a_iy_i=1$ and
$a_iy_j=2$ for $i\ne j$. Choose 1.2, 1.5, 1.8 for the distances among the $a$ and 2.2, 2.4, 2.6 among the $y$. These six points allow every outcome of writes that
an equilateral triangle allows. But no three of them form an equilateral triangle, and
[programs with reads](COMPLETE.md#statements) can test for one.

## Registers as places, threads as messengers

*Proof of Theorem 3.* By [PATTERNS](PATTERNS.md#statements) the first statement holds exactly if every pattern of $M$ occurs in $M'$.
So we need, for every pattern, a program of the restricted kind that tests for it. The program there makes a thread
remember many reads. Now **the lines of the pattern are registers**, and an event is the landing of a value on its
register. Threads are used briefly and in any number.

Let $e$ be an event on $p$ and $f$ one on $q$. Every row uses new threads. The register $y$ is new too.

| To force | Threads | Why |
|---|---|---|
| $e$ comes after $f$ on the same register | `Rp=f Wp=e` | the write lands after what the thread saw |
| $m$ on $p$ comes after the signal from $f$ on $q$ arrives there | `Rq=f Wp=m` | the thread's detour is no quicker than the direct signal |
| $e$ misses $f$ | `Rq=f Wy0` and `Wy1 Wp=e`, with last value $y=1$ | see below |

*The last row.* Suppose the signal from $e$ reaches $q$ no later than $f$. Follow a signal that starts with `Wy1`. It can be on $p$ when $e$ lands,
on $q$ when $f$ lands, at the first thread when that thread reads $f$, and at $y$ when `Wy0` lands. The direct signal is no slower,
so the 1 lands no later than the 0. But the 1 is last.

**Many conditions at one event.** An event $e$ may have to miss several events, and to follow several signals. One
thread writes $e$. Before that it writes a 1 to one register $y$ for each condition. A signal from $d$ becomes a mark $m$ on
$p$ by the second row, and then the last row with $q=p$ and $f=m$ says that $e$ comes after $m$. The one read of the thread that
writes $e$ is left for the order along $p$, by the first row.

*If the pattern occurs*, put the registers on its lines and the messengers beside what they read, and $y$ beside the thread that writes the 0. Each messenger
acts just after the landing it waits for. All comparisons in a pattern are strict, so there is room. The last values on the
lines themselves are whatever this run gives, and no others are needed. This proves that 2 implies 1.
Conversely Lemma 7 there carries landing orders from $M$ to $M'$ along with the reads, so 1 implies 2 and 3.

*With two reads and no last values*, let the thread that writes 0 to $y$ read $y$ afterwards and return 1. It sees another thread's
write after its own, so the 1 landed later. This proves that 3 implies 1. $\square$

The program has at most $2E+5R+3S$ operations for $E$ events, $R$ pairs that reach and $S$ pairs that
miss, and $2E+6R+4S$ with two reads.

**At rest** the same threads test sums of distances directly. Walk through places $p_0,p_1,\dots,p_0$, where every step
is a message (2 operations) or a link (4). The outcome is possible exactly if

$$
\sum_{\text{links}}d(p_{i+1},p_i)>\sum_{\text{messages}}d(p_i,p_{i+1}).
$$

These are the comparisons of [COMPLETE](COMPLETE.md#the-construction), with registers as places. There a message costs 2 and a link 3.

**Short examples.** The [12 operations](ORDERS.md) for one sense of a loop being faster
have one read in each of three threads, and use last values. With their
three final reads they are 15 operations with two reads per thread. We have not looked for the shortest curvature
tests under these limits.

## Other ways to forget

* **A thread that keeps only its latest value, but can write it down.** After each read let it copy the value to a register that nobody else
  uses. The last values of these registers are the full record, and the extra writes delay nothing. So nothing is lost.
* **A thread that waits for a value before it goes on.** Then its next write shows that the value came. Its position in the
  program remembers for it. One last write "done" per thread, seen at the end, replaces all reports.
* **A thread that also forgets the order of its own operations.** Then every operation is a thread of its own, and all
  outcomes are possible at a single point: first the reads of initial values, then each write followed by its readers.

## Check

    .venv/bin/python -B observation/physical-memory/recall_check.py

It replays the schedule of Theorem 1 for all executions with up to 5 operations and for random ones with up to 28, and that of Theorem 2 for random outcomes.
It decides exactly, over all metrics that extend a given triangle, whether the outcome of a random short walk is possible. It
builds the program of random events on moving lines and replays it in floating point. The fourteen writes, the eight and the six points are checked as
stated. That a pattern is forced when parts move rests on the proof above. No person has checked the proofs.
