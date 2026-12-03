# What an associative XOR–AND merge counts

Choose a register width and wire up each result bit to XOR the two corresponding input bits. Optionally XOR in the AND of a chosen left input bit and a chosen right input bit. Most such programs fail associativity. The ones that pass all compute a concrete statistic on a stream. Each result bit counts, modulo two, individual marks plus pairs of endpoint marks with a possible intervening blocker. Four bits suffice to test every word identity of every such program, and three bits sometimes give the wrong answer.

Claude's review identified a consequential choice at the output. Requiring one bit to announce “length equals 1 modulo 31” costs 30 terms. Allowing a final XOR costs five. A multiletter family separates the models by an exponential amount. [XOR readout, proof and checks](xor-readout.md)

Increasing the number of permitted AND terms changes which periods an associative merge can count, regardless of the register width. A counter of odd prime period 31 requires five terms per output in the worst coordinate. A counter of period 7 requires three. These bounds are attained even when every AND reads raw input bits.

## The census and its interpretation

All arithmetic is over the binary field. A register has $n$ labelled coordinates. Assign either no taps or a pair $D(k)=(l,r)$ to each coordinate. Set
\[
  (x*y)_k=x_k+y_k+x_l y_r
\]
at a tapped coordinate, and use plain XOR otherwise. The zero register is the identity. Fixed bit selection, XOR and AND implement this grammar. It restricts the terms examined in the proposed blind search.

| Bits | Distinct programs | Associative |
|---:|---:|---:|
| 1 | 2 | 2 |
| 2 | 25 | 12 |
| 3 | 1,000 | 104 |
| 4 | 83,521 | 1,160 |

**Wiring criterion.** For every tapped $k$ with $D(k)=(l,r)$, one of the following must hold.

1. Both $l$ and $r$ are untapped.
2. There exists $z$ with $D(l)=(l,z)$ and $D(r)=(z,r)$.

Indeed the two bracketings leave the same linear and quadratic terms. Their remaining terms at $k$ are either zero or a single cubic monomial each. On the left it is $x_{l'}y_{r'}w_r$ for $D(l)=(l',r')$. On the right it is $x_l y_{l''}w_{r''}$ for $D(r)=(l'',r'')$. Equality is precisely the criterion, since the three inputs are independent. In the second case, applying the criterion to $l$ forces $D(z)=(z,z)$, including when some of the indices coincide.

For a product of input registers $v_1\cdots v_m$, read an index $s$ as a mark at the positions $i$ with $(v_i)_s=1$. The output at $k$ equals the parity of:

* all positions marked $k$;
* for a tapped $k$, all pairs $i<j$ marked $l$ at $i$ and $r$ at $j$. In case 2 count only pairs with no $z$ mark strictly between $i$ and $j$.

A position may carry several marks. In case 2 the evolving $l$ register counts $l$ marks from the last $z$ mark onwards, since its rule is $l_{\rm new}=l_{\rm old}(1+z_{\rm input})+l_{\rm input}$. Each incoming $r$ mark increments $k$ by the parity of eligible preceding $l$ marks. Case 1 follows by retaining the cumulative $l$ parity throughout. This proves the interpretation for all input lengths.

## A one-line word program and its independent sets

Consider a fixed mask $M$ and two cyclic rotations on $n$ bits:

```
x XOR y XOR (M AND rotl(x,a) AND rotl(y,b))
```

Interpret $M$ as a set of positions and offsets modulo $n$. If both offsets vanish, every mask works, mixing coordinatewise OR and XOR. Otherwise the program is associative exactly when no active position $k$ has either $k-a$ or $k-b$ active. Indeed, the second case of the wiring criterion would require $l-a=l$ and $r-b=r$, forcing both offsets to vanish. Thus the allowed masks are precisely the independent sets of the circulant graph having edges of differences $a,b$; a zero offset produces loops and forces the empty mask. This gives all associative settings of the program at every word width.

For $a=b\ne0$ the result has an arithmetic interpretation. Each active output $k$ receives a carry from its low bit $k-a$ and serves as the high bit of a mod-four counter. The independence condition keeps these pairs disjoint. All remaining bits add modulo two, giving the group $C_4^{|M|}\times C_2^{n-2|M|}$. If $a$ and $b$ differ and a nonempty mask works, the operation instead records the parity of earlier-left/later-right pairs; exchanging the two isolated endpoint inputs at one active position proves noncommutativity.

## One small monoid tests all widths

Let $T_d$ contain the binary matrices
\[
  \begin{pmatrix}
  1&L&c\\
  0&A&R\\
  0&0&1
  \end{pmatrix},\qquad A\in M_d(\mathbb F_2),
\]
with arbitrary $L,R,c$ of matching shapes and the usual multiplication. In the one-AND case $T_1$ has sixteen elements. Each tapped coordinate of case 2 gives a homomorphism into $T_1$ by taking $(L,A,R,c)=(x_l,1+x_z,x_r,x_k)$. For case 1 set $A=1$. For an untapped coordinate set $L=R=0,A=1$. Every coordinate can be read from its matrix entry $c$, hence the product of these homomorphisms embeds the whole register monoid. Conversely, writing the middle diagonal entry as $1+x_z$ realizes all of $T_1$ on four bits in this grammar. Therefore an equality of two words in arbitrarily many variables holds universally in the grammar exactly when it holds in $T_1$.

**Four is sharp.** The identity
\[
                         abaaba=aaabba
\]
holds at every assignment in every program of widths one through three and fails at width four. Here juxtaposition denotes the associative merge. For case 1, both words have the same single-letter counts and the same ordered-pair counts modulo two (the two words each have four $a$'s and two $b$'s, with respectively 4 and 6 ordered $a,b$ pairs). For case 2, if $l,r$ both differ from $z$, the wiring criterion forces $k,l,r,z$ to be four distinct indices. In width at most three at least one endpoint therefore equals $z$. If $l=z$, every eligible $r$ after the first blocker is paired with exactly its most recent preceding blocker. If $r=z$, count $l$ marks before the last blocker. For either word the first and last letters are $a$. The prefixes before the first $b$ have odd $a$ count (one and three), and the suffixes after the last $b$ each consist of one $a$. Thus the parities agree for each possible blocker set on $\{a,b\}$ (empty, either singleton, or both). This verifies the identity.

In $T_1$ let $a$ carry just the blocker, and let $b$ carry both endpoints and no blocker. The first word has zero pairs of $b$'s with no intervening $a$, while the second has one. The top-right coordinate separates them.

## An exact cost for counting periods

Allow up to $d$ cross-input AND terms per output bit. More generally, each AND may read an XOR of left inputs and an XOR of right inputs. The law has the form $x*y=x+y+B(x,y)$ with bilinear $B$. Assume that it is associative on all binary registers. The operation is the classical circle (adjoint) multiplication: in the unitized algebra it is multiplication of $1+x$ and $1+y$ written in translated coordinates. Associativity is equivalent to $B(B(x,y),z)=B(x,B(y,z))$, by expansion. [Rump on the adjoint operation](https://www.mathnet.ru/links/605db51ec26a040aa506f9f162af650e/adm261.pdf) Thus the register space is also an associative, possibly nonunital algebra with multiplication $xy=B(x,y)$. Each output coordinate $\lambda$ has bilinear form $\beta(x,y)=\lambda(xy)$ of rank $r\le d$.

**Representation theorem.** Every such merge embeds into a direct power of $T_d$, for any register width. Conversely $T_d$ has a realization in the raw-bit grammar on $(d+1)^2$ bits with at most $d$ AND terms at each output. In particular it tests all word identities for this grammar, including the version allowing linear combinations on each side.

**Proof.** Factor $\beta(x,y)=L(x)R(y)$ through a space of dimension $r$, choosing $L$ and $R$ to have full rank. The right radical $\ker R$ is invariant under left multiplication, since $\lambda(u(xy))=\lambda((ux)y)$. Thus define a well-defined matrix $M_x$ on the quotient by $M_x R(y)=R(xy)$. The dependence on $x$ is linear, $M_{xy}=M_x M_y$, and $L(xy)=L(x)M_y$ follows by testing both sides on all $R(z)$. Now
\[
 x\longmapsto
  \begin{pmatrix}1&L(x)&\lambda(x)\\0&I+M_x&R(x)\\0&0&1\end{pmatrix}
\]
respects $*$. Use a fixed identity block of size $d-r$ on additional middle coordinates to embed $T_r$ in $T_d$. Taking the product over output coordinates gives an injection. For the converse, store the upper blocks of the matrix minus the identity. Multiplying two matrices in these coordinates yields XOR accumulation plus a product of blocks: every scalar entry of the latter is a sum of at most $d$ raw-bit cross products. This works also for $d=0$.

The quotient by the right radical in this proof is the coefficient-functional quotient of the regular representation. For arbitrary $d$ the matrix product gives an input-stream interpretation. In addition to the individual $c$ terms, sum over endpoint pairs $i<j$ the weight $L_i A_{i+1}\cdots A_{j-1}R_j$. The gap between marks is tested by a $d$-dimensional linear representation. The one-AND interpretation is its Boolean scalar case.

**Counter theorem.** Fix an odd prime power $q=\ell^s$. The smallest per-output term budget that permits an element of order $q$ in an associative merge of any width is exactly $\operatorname{ord}_q(2)$, the multiplicative order of 2 modulo $q$. The same lower bound holds if the powers of a register only have *eventual* period divisible by $q$.

Indeed, over the algebraic closure, an invertible Jordan block contributes its eigenvalue's (odd) order times a power of two to the period of its powers. Nilpotent blocks eventually vanish. The register embeds in a finite product of $T_d$, whose period is a least common multiple. Divisibility by $\ell^s$ forces some eigenvalue of one factor to have order divisible by $\ell^s$. Such an eigenvalue must come from its $d$-dimensional middle block; the outer eigenvalues are one. If the eigenvalue lies in a field of degree $e\le d$, then $q\mid 2^e-1$ and $d\ge\operatorname{ord}_q(2)$. Conversely set $d=\operatorname{ord}_q(2)$. Multiplication by a primitive $q$-th root in $\mathbb F_{2^d}$ is a $d$-dimensional binary matrix of order $q$. Place it in the middle block with all off-diagonal blocks zero. Its powers form a counter starting at the identity.

For a general odd modulus, take the largest of the costs of its distinct prime-power factors: the lower bound applies to each factor and the direct product of their registers attains the common budget. For a factor $2^s$ with $s\ge1$, the cost is $2^{s-1}-1$. Jordan blocks in a factor have size at most $d+2$, so their 2-part of the period is at most the smallest power of two at least $d+2$. A unipotent Jordan block of size $2^{s-1}+1$ lies in $T_{2^{s-1}-1}$ and attains order $2^s$. For mixed moduli the maximum rule uses a direct product of independently implemented registers. One fixed matrix factor can require a larger middle dimension to carry the even and odd parts simultaneously. These costs concern the maximum number of direct cross products at one output, not the total Boolean circuit complexity.

| Counter modulus | 3 | 5 | 7 | 9 | 15 | 16 | 31 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| Least per-output budget | 2 | 4 | 3 | 6 | 4 | 7 | 5 |

## Starting with the statistic gives the exact optimal program cost

Given a stream statistic $s:\Sigma^*\to\mathbb F_2$ with $s(\varepsilon)=0$, form its matrix of concatenation defects
\[
                   D(u,v)=s(uv)+s(u)+s(v).
\]
Assume a letter may be initialized to any constant register, empty input starts at the zero register, and the final statistic must appear in one designated register bit. Then the **least possible maximum number of AND terms at any result bit equals $\operatorname{rank}_{\mathbb F_2}D$**. An infinite rank means that no finite register of this form can compute it. The theorem holds for raw-bit AND terms. Allowing arbitrary XORs on either side of each AND gives the same minimum.

The lower bound follows from the designated output rule applied to the summaries of $u$ and $v$. Each AND is a rank-one function of these two separate arguments.

For the upper bound factor $D(u,v)=L(u)R(v)$ with rank $d<\infty$, choosing full row and column span in dimension $d$. The concatenation identity gives
\[
       (L(uv)+L(v))R(w)=L(u)(R(vw)+R(v)).
\]
For fixed $v$ define $A(v)R(w)=R(vw)+R(v)$ by linear extension. To check it is well-defined, take any linear relation among the $R(w)$ and test its proposed image against every $L(u)$. The displayed identity makes the answer zero. Consequently $L(uv)=L(v)+L(u)A(v)$, and expansion of $R(uvw)$ two ways gives $A(uv)=A(u)A(v)$. We also have $R(\varepsilon)=L(\varepsilon)=0$ and $A(\varepsilon)=I$. Thus the assignment $v\mapsto (L(v),A(v),R(v),s(v))$ is a monoid homomorphism to $T_d$. Initialize each letter with its matrix minus the identity. The entire stream is now folded by the raw-bit realization above, and its top-right entry is the requested answer. Several statistics in separate designated bits incur the maximum of their individual costs, by taking independent copies of their optimal merges.

This is a specialization of the finite-rank Hankel realization principle. The optimization here charges the largest number of cross products needed at one bit of an everywhere-associative parallel merge. Separating the two pure summands from the ordinary Hankel matrix yields its exact cost.

* **Scattered patterns.** The parity of the number of occurrences of a fixed length-$k$ word $p$ as a scattered subword costs exactly $k-1$ for $k\ge1$. A crossing occurrence splits at one of the $k-1$ interior cuts of $p$. Its count factors into the parity of a prefix pattern on $u$ and a suffix pattern on $v$. These $k-1$ prefix-count functions are independent: evaluate on successive nonempty proper prefixes of $p$, giving a triangular binary matrix with diagonal one. The suffixes obey the same argument. Thus the defect has rank $k-1$, even for repeated letters. An explicit merge can keep counts for all contiguous pattern fragments.
* **A counter and its readout.** Storing a state of exact period 31 takes five terms per output. Announcing “the length is 1 modulo 31” on a designated bit takes **30**, even if extra registers are free. More generally for modulus $m\ge2$ and any fixed nonzero residue $r$, the direct predicate costs $m-1$ for odd $m$ and $m-2$ for even $m$. Its defect depends only on the residue classes of the two lengths. Delete the zero row and column indexed by residue 0, and put index $r$ last. The matrix is $\left(\begin{smallmatrix}P&\mathbf1\\\mathbf1^t&0\end{smallmatrix}\right)$, where $P$ is the permutation matrix of $i\mapsto r-i$ on the $m-2$ remaining residues. Eliminating the final row and column against $P$ leaves the scalar $m-2$ modulo two. This proves the rank claim, including modulus two where the predicate is ordinary parity.

For a supplied deterministic finite automaton, the optimal budget is computable in polynomial time. Remove unreachable states, let $q_0$ be its initial state and $o(q)$ its binary output. For each suffix $v$ use the column $(b_v,1)$ with $b_v(q)=o(\delta(q,v))$. Prepending a letter acts linearly on these columns by precomposing $b_v$ with that letter's transition, and preserving the last coordinate. Close the span starting from $(o,1)$, adding independent vectors until the span is stable. At most one more than the number of states is needed. Apply the fixed linear map $(b,t)\mapsto (b(q)+o(q)t+b(q_0))_q$ to this span. The dimension of the image is exactly the defect rank, since its generating columns are the columns of $D$ with repeated rows identified. This computes the budget without enumerating register programs.

The [compiler](compile_merge.py) implements the equivalent direct closure on defect columns. If $d_v(q)$ is the defect for state $q$ and suffix $v$, then
\[
 d_{av}(q)=d_v(\delta(q,a))+d_v(\delta(q_0,a))+d_a(q).
\]
Start with the one-letter columns and close their span under the linear part of this recurrence. In the resulting basis, the linear part is $A(a)$ and the coordinates of $d_a$ form $R(a)$. Evaluating the basis columns at $\delta(q_0,a)$ gives $L(a)$. Thus the routine returns the optimal cost and one concrete matrix for each letter. Run `python3 -B complexity/algorithm-first/laws/compile_merge.py` to compile all 2,916 binary-output, three-state, two-letter automata with zero initial output and to check all 31 residue predicates from modulus 2 through 32. Each equivalence check traverses the reachable product of the source automaton and the compiled output rows, covering every input length.

### Width is measured by a different table

For a nonzero statistic $s$, allow free XORs as inputs to an AND. The least **summary width** is the rank of the binary table
\[
                    C((u,v),w)=s(uwv)+s(uv).
\]
Moreover the least width and the least per-bit AND budget can be attained together. With raw-bit taps the previous compiler still gives width at most $(d+1)^2$.

For the lower bound, adjoining a fixed prefix and suffix acts affinely on any candidate register, since the merge is affine in each argument separately. Subtracting its value on the zero register leaves a linear readout on the summary of $w$. Thus a width-$n$ summary forces $\operatorname{rank} C\le n$.

For the upper bound let $P(w)$ be its canonical matrix in $T_d$, and let $E$ be the binary linear span of $H_w=P(w)-I$. This is an algebra since $H_uH_v=H_{uv}-H_u-H_v$. Write its free blocks as $L_w,M_w,R_w,c_w$ with $M_w=A(w)-I$. Each context reads the top-right entry of $P(u)H_wP(v)$, namely
\[
 c_w + L_w R(v)+L(u)R_w+L(u)M_wR(v).
\]
Taking both contexts empty reads $c_w$. Taking one empty at a time accesses every component of $L_w,R_w$, because $L(u),R(v)$ span their entire spaces. Using both accesses all entries of $M_w$. Therefore the context readouts separate $E$ linearly, giving $\dim E=\operatorname{rank} C$. Store a maximal independent selection of its matrix entries, including $c_w$. Every omitted entry is a linear combination of the stored ones. Reconstructing them with XOR before the raw matrix update preserves the per-entry bound of $d$ AND terms. The compressed law is associative everywhere because the compressed coordinates parametrize the entire algebra $E$.

This context rank has a classical algebraic interpretation. Extend $s$ linearly to the free algebra $F=\mathbb F_2\langle\Sigma\rangle$. Its syntactic ideal is $J=\{h:s(uhv)=0\text{ for all words }u,v\}$. The augmentation ideal $I$ is spanned by $w-1$. The context columns are exactly the evaluations of these generators in all contexts, hence $\operatorname{rank} C=\dim(I/(I\cap J))$, the dimension of the image of $I$ in Reutenauer's syntactic algebra $F/J$. The width interpretation and simultaneous AND optimum concern the present merge model. [Reutenauer, *Séries formelles et algèbres syntactiques* (1980)](https://www.sciencedirect.com/science/article/pii/0021869380900976)

The width bound $(d+1)^2$ in terms of the optimal budget $d$ is sharp. Use every element of $T_d$ as an available input letter and take the top-right entry as the statistic. All $L$ and $R$ vectors occur, so its defect rank is $d$; all choices of the four free blocks occur, so its context rank is $(d+1)^2$. This width lower bound applies even with free XOR preprocessing.

## The first nonsolvable group costs three terms

For any nonabelian finite simple group $G$, the least term budget admitting $G$ as a subgroup of some associative merge equals the least dimension of a faithful linear representation of $G$ over the binary field. This holds even for a subgroup with its own identity idempotent. In particular, two terms per coordinate can realize only solvable subgroups, and three already realize a nonsolvable one.

To prove the lower bound for a simple group, embed the register in a product of $T_d$ as above. Any nontrivial projection of $G$ is faithful by simplicity. A matrix subgroup $H$ in one factor acts faithfully and invertibly on the image of its identity idempotent $e$, since $h=he$ for all $h$ in $H$. Intersect this image with the invariant flag of the three matrix blocks. The first and last quotients have dimension at most one and so have trivial binary invertible action. The middle quotient has dimension at most $d$. The kernel of the action on the middle quotient is a subgroup of a finite block unitriangular group, hence a 2-group. If $H$ is nonabelian simple, the kernel is trivial. For the matching upper bound put a faithful representation in the middle block of $T_d$.

When $d\le 2$, the middle invertible group embeds in $\mathrm{GL}_2(2)$, which acts faithfully on three nonzero vectors, hence is solvable. Every subgroup in a factor is therefore solvable, as is any subgroup of a finite product of such groups. At $d=3$, ordinary binary $3$-by-$3$ matrix multiplication, stored after translation by the identity, needs three products per entry. Its unit group $\mathrm{GL}_3(2)$ is already nonsolvable: elementary transvections generate it by row reduction, and for distinct $i,j,k$ the transvection $I+E_{ij}$ is the commutator of $I+E_{ik}$ and $I+E_{kj}$. This nontrivial group equals its commutator subgroup.

Nonsolvable groups are precisely the ingredient in the Barrington–Thérien connection with bounded-width programs. This gives a gate-budget threshold inside the associative-merge grammar, independently of the open complexity comparisons among standard circuit classes. [Barrington and Thérien, *Finite Monoids and the Fine Structure of NC¹*](https://web.cs.umass.edu/publication/docs/1987/UM-CS-1987-094.pdf)

## A census at every width

The wiring test also counts the labelled monoids without evaluating their tables. Partition registers into $i$ untapped indices, $g$ indices $z$ with $D(z)=(z,z)$, left and right indices with $D(l)=(l,z)$ and $D(r)=(z,r)$ respectively (excluding $z$), and $t$ remaining terminals. For each fixed $z$ let their counts be $u_z,v_z$. Each terminal has independently $i^2+\sum_z(1+u_z)(1+v_z)$ possible tap pairs. The wiring criterion proves both that these choices suffice and that each labelled rule arises exactly once. The count at width $n$ is
\[
\sum \frac{n!}{i!g!t!\prod_z u_z!v_z!}
\left(i^2+\sum_z(1+u_z)(1+v_z)\right)^t,
\]
over nonnegative counts summing to $n$ (including all $g$ distinguished indices). For each choice of the set of $g$ indices order them by their labels to index the $u_z,v_z$. Use $0^0=1$.

## Prior work and verification

Claude independently verified the designated-bit results and supplied the unary XOR-readout analysis. The compiler uses the classical forward/backward span-closure method, and the defect theorem specializes Carlyle–Paz/Fliess finite-rank realization to the centered Hankel matrix. [Fliess on rational and recognizable series](https://www.numdam.org/item/SDPP_1971-1972__13_1_A11_0.pdf)

Finite-rank realizations via translation spaces are classical in weighted automata, and modular counts of marked products with constraints on the intervening factors have established triangular-matrix descriptions. The representation proof above specializes that algebra while retaining the two exterior scalar blocks and a bound from the per-coordinate bilinear rank. Classical bilinear complexity optimizes the total number of products shared by all coordinates. Here the budget bounds each coordinate separately and is independent of total register width. [Bläser on the bilinear complexity of associative algebras](https://doi.org/10.1007/PL00001605)

The elementary one-AND wiring census and the separating width-three identity are the main priority candidates here. The counter costs specialize finite linear group element orders to this per-coordinate budget. Identities of triangular matrix monoids have an established literature. [Zhang, Li and Luo on binary triangular matrix identities](https://doi.org/10.1017/S0004972712000366) Searches for associative Boolean vector operations, bounded coordinate bilinear rank, marked subword counting, and finite-set comultiplications found related ingredients. No claim of historical priority follows from these searches. [Carlyle and Paz on finite-rank realization](https://www.sciencedirect.com/science/article/pii/S0022000071800053) · [Almeida, Margolis, Steinberg and Volkov on modular subword counting](https://cmup.fc.up.pt/cmup/jalmeida/preprints/radicalshort2.pdf) · [Ghorpade, Hasan and Kumari on finite linear group elements and Singer cycles](https://www.math.iitb.ac.in/~srg/preprints/GSM2.pdf)

Run `python3 -B complexity/algorithm-first/laws/check.py` from the project root. The script compares the wiring criterion with direct associativity through three bits, exhausts the four-bit wiring census, checks the six-letter identity on all smaller machines and tests the four-bit separator.

The direct criterion-versus-truth-table comparison in our checker stops at three bits. At four bits it compares the symbolic wiring criterion with the structural count. The counter computations in that checker enumerate small matrix factors. Claude also independently tested the wider census and all elements in middle dimensions through four.
