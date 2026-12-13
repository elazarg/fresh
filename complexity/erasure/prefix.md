# What if the input stops being random?

**ER22.** Suppose the register starts deterministically. The first
$L$ letters are independent uniform trits. From then on it can
receive *any fixed word*. During the first segment use the
[uniform-past guarantee](source.md). During the rest, each fixed
continuation, time and question must meet the error bound, averaging
only over the $3^L$ possible beginnings. The choice of continuation
cannot depend on that hidden beginning. There are $n$ letters in all.
As always the updates are reversible for each letter.

For equality at quarter error, write $c$ for the three-letter rate
in nats from [ER13](three.md). To achieve $\ln M\le nc+O(\ln n)$
one needs

$$
L\ge \log_3 n-\log_3\ln n-O(1).
$$

Conversely $L=3\log_3 n+O(1)$ suffices, even answering every query
in the random segment exactly. This determines the order of the
amount of randomness needed in this experiment. The leading
coefficient of the threshold is open.

The lower bound uses the granularity of probabilities. For example,
with nine equally likely pasts an error probability at most $1/4$
is actually at most $2/9$. If there are no more random inputs, that
small improvement in accuracy is compulsory at *every* subsequent
step. It consumes memory even if the original goal was less demanding.

## An entropy charge for precision

Use [the equality score](equality.md#why-these-numbers-decide-it)
for alphabet size $m$ and tolerance $p$. Define

$$
\delta_N=p-\frac{\lfloor pN\rfloor}{N},
\qquad B=\lambda+(m-2)\mu>0.
$$

Suppose a request has at most error $p$ and all its probabilities
are multiples of $1/N$. Then the true positive rate is at least
$1-p+\delta_N$ and the expected false-positive count is at most
$(m-1)(p-\delta_N)$. The score
$g=\lambda(I-(1-p))-\mu(k-b)$ therefore has mean at least
$B\delta_N$. This uses $\lambda-\mu>0$.

Feed independent uniform letters for the lower bound, also in
the segment that must handle every continuation. For state $S_t$,

$$
H(S_t)=H(S_{t-1})+I(X_t;S_t)
\ge H(S_{t-1})+c+\mathbb E g_t .
$$

Here entropy is in nats. The equality follows from independence
of the fresh letter and injectivity given it. For the inequality,
compare the posterior given the state with the score-tilted law
of its sheet. Its log normalizer is at most $-c$, so relative
entropy to the uniform law is at least $c$ plus the conditional
mean score. Average over states.

In the first segment the mean score is nonnegative. In the second,
**before averaging over the continuation**, each error probability
is a multiple of $1/3^L$. Even if some beginnings lead to the same
state, each one still contributes a whole unit of probability.
Consequently

$$
\ln M\ge nc+(n-L)B\delta_{3^L}
\ge nc+\frac{(n-L)B}{4\cdot 3^L},
$$

since $3^L$ is odd. This yields the threshold above by considering
$L\le n/2$ and $L>n/2$ separately.

If the first segment must answer **exactly**, it retains all its
letters by reverse decoding. Replace the first term on the right
by $L\ln 3+(n-L)c$. Now the price of an exact random beginning,
optimized over $L$, is at least
$(1-c/\ln 3)\ln n-O(1)$ nats above $nc$. For $L\le n/2$ minimize
$(\ln 3-c)L+Bn/(8\cdot 3^L)$ over real $L$.
For larger $L$ the first term alone suffices.

## Sufficient randomness

For a suffix of length $l=n-L$ use the [free-tape construction](transport.md)
on $l-1$ ticks plus one independent uniform exact tick, skipped by
that construction. Store the exact letter separately. A program
now has width at most a constant times $e^{cl}$, with error at
each fixed request at most $p-p/l$. This new exact tick provides
slack for the next step, in addition to any corrections already
used inside ER15.

Sample $N$ such complete programs independently. At any request
the chance their error fraction exceeds $p$ is at most
$\exp(-2Np^2/l^2)$ by the bounded-sum estimate. There are at most
$l m^{l+1}$ requests, so $N\ge K n^3$ suffices for all of them
simultaneously, for a large fixed $K$. Fix a successful list.

Take $L=\lceil\log_3(Kn^3)\rceil$ for large $n$ and $N=3^L$.
Store the first $L$ trits exactly. The word itself indexes one
program on the list, and remains in memory throughout the suffix.
Each update is injective, including entry to the suffix since
the index stays present. The overall log width is at most

$$
L\ln 3+(n-L)c+O(1).
$$

Every fixed continuation has precisely the error fraction in
the list. Finitely many small horizons can store everything.
This completes ER22. $\square$

## A consequence for private seeds

Return to **every fixed word**, with no random input assumption.
If the initial state is uniform on $N$ **distinct** possibilities
and all subsequent operations are deterministic, the same proof
gives

$$
\boxed{\ln M\ge nc+\ln N+nB\delta_N.}
$$

The $\ln N$ term is initial entropy. Keeping a seed and later
merging it without charge would invalidate the proof. No seed
label needs to be visible in the final state for the bound.

* For three letters at quarter error and $N$ a power of three,
  optimizing the bound gives $\ln M\ge nc+\ln n-O(1)$.
  The sampled program list above, using $N$ the next power of
  three above $K n^3$, gives $\ln M\le nc+3\ln n+O(1)$.
* There are tolerances where the obstruction covers **every**
  uniform seed size. Take three letters and $p=\sqrt5-2$.
  For $a=\lfloor pN\rfloor$ the integer
  $N^2-4aN-a^2$ is positive. Factoring it gives
  $\delta_N\ge 1/(5N^2)$. Thus
  $\ln M\ge nc+\tfrac12\ln n-O(1)$, by minimizing
  $\ln N+nB/(5N^2)$. Here the two drifts are opposite.
  Indeed for three letters the difference between the size-two
  and size-one drifts is $\lambda\mu'-\mu$ for
  $\mu=\ln((2e^\lambda+1)/(e^\lambda+2))$. Its derivative
  $\lambda\mu''$ is negative for all $\lambda>0$ and the
  difference starts at zero. Hence ER15 and the list construction
  again give an upper bound of $nc+3\ln n+O(1)$.

This gives a logarithmic separation between free random programs
and counted uniform initial states in the second example. If
$N$ is divisible by four, the precision term at quarter error
vanishes. Arbitrary nonuniform initial laws also need not have
that grid of probabilities. The proof leaves [ER14](three.md#the-remaining-question)
open in full generality. [ER24](reweight.md) extends the lower
bound method to arbitrary probabilities and [ER25](balance.md)
shows which costs it can miss.
