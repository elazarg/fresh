# A seven-input deadline invisible to all priors

**DT8.** This small example started the search for [DT3](masked.md).
Here a deadline may depend on the hidden input itself. The
full-return caller in DT1 sees only the result, so this is a
different experiment.

The input is one of $0,\ldots,6$. Return one exactly on
$\{0,1\}$. Each binary question tests membership in one set.
The common menu consists of

$$
\{3,6\},\quad\{4\},\quad\{1,2,3\},\quad
\{2,5\},\quad\{0,3,4\},\quad\{3\}.
$$

Offer the additional test $\{1,3,5\}$. Both worst cases are
three. The only new coordinatewise minimal input-depth vector is

$$
t=(3,3,2,3,2,3,2).
$$

The two original vectors
$u=(3,3,1,2,3,1,2)$ and $v=(3,3,3,2,1,3,2)$
satisfy $(u+v)/2\le t$ coordinatewise. Thus no prior improves
its optimal mean by using the new vector, but the original
menu cannot meet deadlines $t$. Equivalently add a tail of
$3-t_x$ time units on input $x$. The optimal worst combined
cost falls from four to three. [The check](check_calls.py)
exhausts each possible first question at every restriction,
joining the two child vectors and deleting dominated rows.

A single-bit result has no such example for deadlines depending
only on the returned bit, by [DT2](calls.md#dt2--why-the-third-answer-matters).
That constraint is why the loop construction uses three answers.
