# A signed reservoir remembers the levels of a tree

The one-slot weighted reservoir stores a selected record and the running total $S$. On receiving a record of weight $w$, it first sets $S\leftarrow S+w$, then replaces its record if a fresh uniform draw in $(0,1)$ is less than $w/S$. With positive weights, this samples each record in proportion to its weight. Keep exactly that comparison and allow signed weights. Assume the stream is fixed independently of the draws, give each incoming record its own identity, and exclude any update with new total zero. Negative thresholds never replace the record, and thresholds at least one always replace it. These facts follow from the comparison itself. [One-slot algorithm in *Physically Based Rendering*](https://www.pbr-book.org/4ed/Sampling_Algorithms/Reservoir_Sampling)

## The material the reservoir samples

Imagine that the pool has the sign of the current total. A deposit of that sign adds new mass. A smaller withdrawal of the opposite sign removes the same fraction of each existing record's mass. An opposite deposit larger than the current pool cancels everything and leaves its excess as the sole new mass. At every step the total surviving mass is $|S|$ and the reservoir samples proportionally to these surviving masses.

To prove this, in a same-sign addition the replacement probability is the new mass divided by the new total mass. A proportional withdrawal leaves all normalized shares unchanged and the replacement threshold is negative. At a sign crossing $w/S>1$, so the new record is chosen with certainty. The first nonzero record initializes the rule. A negative update has no named deletion target. Indexed deletion streams and samplers with prescribed temporal decay have their own established models. [Gemulla, Lehner and Haas on deletions](https://www.uni-mannheim.de/media/Einrichtungen/dws/Files_People/Profs/rgemulla/publications/gemulla06setsampling.pdf) · [Hentschel, Haas and Tian on time-biased sampling](https://doi.org/10.1145/3360903)

## A complete invariant of the survival probability

Begin with total mass $m>0$ and a marked incoming record in the slot. Feed it $n$ unit additions and $n$ unit withdrawals, in any order such that every prefix contains at least as many additions as withdrawals. This balanced string of up and down steps is a Dyck path. Every such block has net change zero and is legal for every $m>0$. For $h\ge0$ let $u_h$ count its up steps from height $h$ to height $h+1$.

**Two blocks give the same probability of retaining the marked record for every incoming mass if and only if their complete upcrossing profiles $(u_0,u_1,\ldots)$ agree.** In fact the survival probability is the rational function
$$
                   H(m)=\prod_{h\ge0}\left(\frac{m+h}{m+h+1}\right)^{u_h}.
$$
On an up step from height $h$, the probability of keeping the old record is $(m+h)/(m+h+1)$. At every down step it is one. A replaced mark can never return. Conversely, as a rational function, the exponent of the factor $m+h$ in its reduced numerator minus its exponent in its reduced denominator is $u_h-u_{h-1}$, with $u_{-1}=0$. Equality on all positive $m$ implies equality of these exponents. Taking cumulative sums recovers every $u_h$.

For example, alternating additions and withdrawals give $H(m)=(m/(m+1))^n$. Doing all additions before all withdrawals gives $H(m)=m/(m+n)$. These are the exact minimum and maximum for given $m,n$. The $k$th up step can start at any height between 0 and $k-1$, and the keep factor increases with height. Thus a block of net weight zero can leave one incoming unit with survival probability $2^{-n}$ or $1/(n+1)$.

## What the law reveals about a tree

Walk in depth-first order around an ordered rooted tree with $n$ edges, stepping up when entering a child and down when returning to its parent. This bijection with Dyck paths makes $u_h$ the number of vertices at depth $h+1$. The reservoir's survival law recovers exactly the tree's level sizes. For a profile $(a_1,\ldots,a_k)$ of positive integers summing to $n$, set $a_0=1$. The number of trees giving the same law is
$$
                    \prod_{i=0}^{k-1}\binom{a_i+a_{i+1}-1}{a_i-1}.
$$
At each level, assign the next level's ordered children to the current ordered parents by selecting their child counts, allowing zero. These weak compositions uniquely determine the tree. In particular every composition of $n$ occurs.

Consequently there are exactly $2^{n-1}$ different survival laws for blocks of length $2n$, $n\ge1$. A fixed-width deterministic summary from which the exact probability must be recoverable for *arbitrary* incoming mass needs at least $n-1$ bits. This bound is attained for that query by storing the $n-1$ cuts encoding the composition. Knowing $n$ and observing the law at any $2n+1$ distinct positive masses also distinguishes all profiles, since cross-multiplying two response functions gives a polynomial of degree at most $2n$. The bit bound concerns exact probabilities represented by a deterministic summary. One live randomized sampler with a specified incoming mass has different requirements.

Weighted enumeration of Dyck walks by their heights and local features is established combinatorics. The candidate observation here is that the survival probability of the unmodified sampling comparison yields an invertible measurement of this particular tree statistic. Targeted searches on weighted reservoir updates, signed sampling, deletion, and Dyck height weights did not identify this correspondence. Its historical priority is open. [Local height in weighted Dyck models](https://link.springer.com/content/pdf/10.1007/s42452-019-0564-7.pdf) · [Exact checker](check_reservoir.py)

Run `python3 -B complexity/algorithm-first/off-contract/check_reservoir.py` from the repository root. It compares the comparison's literal branch probabilities with independent proportional cancellation and exhausts the Dyck paths through eight additions, checking the profiles, response functions, fiber sizes and extrema with rational arithmetic.
