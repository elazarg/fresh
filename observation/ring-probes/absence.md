# The ring with two missing sites

A ring has $2m$ labeled sites and two hidden missing sites. You can ask whether some rotation of a pattern avoids both missing sites. If the apparatus only reports occurrence, how many marks must the pattern contain before a failed probe reveals the distance between the missing sites?

Write $G=\mathbb Z/(2m)$ with $m\ge3$. After translation the missing pair is $\{0,d\}$, where $d$ is a unit in $G$. The unknown is its sign class $\{d,-d\}$. A probe is a subset $Q\subseteq G$. It returns **present** if $Q+t\subseteq G\setminus\{0,d\}$ for some $t\in G$, and **absent** otherwise.

## The first missing patterns reveal nothing

With $I=G\setminus Q$, a pattern is present exactly when $I$ contains $x,x+d$ for some $x$. Indeed, these sites are the two holes shifted by $-t$. The edges $\{x,x+d\}$ form a cycle of length $2m$ because $d$ is a unit. Thus absence is equivalent to $I$ being independent in that cycle.

An independent set has size at most $m$. In the equality case the occupied and unoccupied sites must alternate around the cycle. Since $d$ is odd, the two choices are the parity classes of $G$. Therefore every pattern of size below $m$ is present, and the only absent size-$m$ patterns are the two parity classes for every possible $d$. For example, the separations $1$ and $3$ in the ten-site ring have identical answers through size $5$.

## One extra mark changes the experiment

At size $m+1$, an informative pattern is absent for exactly one sign class. Its presence eliminates just that class.

To prove this, write $I=A\cup B$, with $A$ even and $B$ odd, and let $E$ be the even class. A monochromatic complement is independent for every step. In the mixed case let $b=|B|$, so $1\le b\le m-2$. Absence at step $d$ requires
$$
(B+d)\cup(B-d)\subseteq E\setminus A,\qquad |E\setminus A|=b+1.
$$
The size of this union is $|B\cup(B+2d)|$. Addition of $2d$ cycles through the odd class, so this size is $b$ plus the number of blocks of $B$ in that cyclic order. It follows that $B$ is one block and $E\setminus A$ is the resulting block of length $b+1$ in the even class. That proper block contains exactly two translated blocks of length $b$, namely $B+d$ and $B-d$. Any other unit $d'$ for which the pattern is absent must send $B$ to these same blocks by $\pm d'$. A proper block has a unique start, so no nonzero even shift fixes it. Consequently $d'=\pm d$.

For each step class choose an odd $v$ and take $I=\{v\}\cup(E\setminus\{v-d,v+d\})$. The two removed even points must be exactly the neighbors of $v$, so this probe is absent precisely for the chosen class. If there are $N=\varphi(2m)/2\ge2$ candidate classes, optimal deterministic identification with size budget $m+1$ takes $N-1$ probes in the worst case. A strategy can test individual classes until it succeeds or only one remains. An adversary can answer present to each informative probe until the strategy has ruled out $N-1$ candidates.

## Probe budgets on a prime half-ring

Let $m=p$ be an odd prime and $1\le r\le p-2$. With probe size at most $p+r$, the attainable sets of absent candidate classes are exactly the entire candidate set and all its subsets of size at most $s=\lfloor(r+1)/2\rfloor$.

For a mixed complement $I=A\cup B$, let $D$ contain both signs of all the unit classes for which the probe is absent. If $D$ is nonempty, then $B+D\subseteq E\setminus A$, which is proper and has size at most $|B|+r$. Reduction modulo $p$ is one-to-one on either parity class. Cauchy–Davenport applied to the images of $B$ and $D$ gives $|B+D|\ge\min(p,|B|+|D|-1)$. The sumset is proper, so $|D|\le r+1$.

Conversely, take a sign-symmetric unit set $D$ representing a desired subset of classes and let $I=\{v\}\cup(E\setminus(v+D))$ for an odd $v$. The probe size is $p+|D|-1$, and an absent step must have both neighbors of $v$ in $v+D$, giving exactly the desired subset. The entire candidate set is already attained by either parity probe, and the empty subset is also attained by the empty pattern. At size budget $p$ or lower every probe is constant across the candidates. At $r=p-2$ every subset is available, so larger budgets give no new outcome sets. If $p=3$, the candidate is unique even before the first probe. [Davenport, *On the Addition of Residue Classes*](https://doi.org/10.1112/jlms/s1-10.37.30)

The same bound can fail on composite half-rings. Already at $m=8$, let $I=(E\setminus\{0,2,8,10\})\cup\{1,9\}$. Its complement is a ten-site probe absent exactly for the classes of 1 and 7. The classes of 3 and 5 each have a surviving even neighbor. The prime formula does hold at composite half-lengths 4, 6 and 9, as direct enumeration confirms. In the 20-site ring put $B=\{1,11\}$ and $A=E\setminus\{0,2,10,12\}$. The probe $G\setminus(A\cup B)$ has size $12=m+2$. The steps $\pm1$ and $\pm9$ have all the neighbors of $B$ in the four excluded even sites, and neither of the other two unit classes does. The absent branch has size two, whereas the prime bound at $r=2$ is one.

## What the model recovers from known mathematics

For arbitrary holes $H$, absence is equivalent to $H-Q=G$, since every shift must place at least one probe point on a hole. The first missing size is the classical minimum number of translates of $H$ needed to cover $G$. The claims above concern the incidence of individual probes across candidate hole sets, including which diagnostic partitions a probe budget permits. [Bollobás, Janson and Riordan, *On covering by translates of a set*](https://arxiv.org/abs/0910.3815)

Occurrence data gives the support of a reconstruction deck. In the ordinary deck one retains occurrence counts. In this example even the size-two pattern $\{0,x\}$, with $x\ne0$, has $2m-3$ valid shifts when $x=\pm d$ and $2m-4$ otherwise. The invalid shifts form $\{0,d,-x,d-x\}$, which has one collision exactly at those two values. Thus counts recover the unknown at size two. [Radcliffe and Scott, *Reconstructing under group actions*](https://www.math.unl.edu/~aradcliffe1/Papers/Group.pdf)

The companion script exhaustively checks rings of size 6 through 20. It computes each outcome by trying all translations, compares it against the cycle condition, verifies the two first-layer parity patterns and singleton diagnostic probes, and checks all attainable absent sets for prime half-ring probe budgets in this range.
