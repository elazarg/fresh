# A modular obstruction for returned seeds

For the experiment in [seed.md](seed.md), one or two rounds admit exactly the seeds for which every positive atom mass occurs a multiple of the cell size \(q\) times. This is also the exact criterion at every finite block length when \(k>q\). In particular, with eight cards paired into four cells, an unseeded encoder cannot extract a uniform string of four-valued outputs at any finite block length.

A divisor \(d\ge 2\) of \(q\) gives a separate test. At length \(n\), it forces \(d\mid s_\lambda\) for every seed multiplicity \(s_\lambda\) whenever any of these conditions holds:

- \(k>d+1\).
- \(k=d+1\).
- \(kq\ge(d+1)^{n-1}+(d+1)q/d\).

The second condition follows directly from the necessary divisibility \(q\mid s_\lambda k^{n-1}\) in [seed.md](seed.md), since \(d\) and \(k=d+1\) are coprime. The other conditions follow from the trace argument below.

## Test families of cells

Write \(V\) for the \(kq\) objects. Fix \(d\mid q\), and choose \(d+1\) disjoint blocks in \(V\), each of size \(q/d\). Take the \(d+1\) cells obtained by omitting one block from their union. Call the resulting family \(T\). Each object in the union lies in exactly \(d\) cells of \(T\).

In one round, an **exact selector** is a family of cells that meets each context in exactly one cell. By the argument in [seed.md](seed.md), it is a star, the family of all cells containing a specified object. It therefore meets \(T\) in either zero or \(d\) cells.

In \(n\) rounds, an exact selector is a set \(S\) of cell tuples that meets each product of contexts in exactly one tuple. Its trace on test families \(T_1,\ldots,T_n\) is the integer
\[
 \bigl|S\cap(T_1\times\cdots\times T_n)\bigr|.
\]
We will show that under the first or third condition above the trace is zero modulo \(d\) for every choice of test families.

## Functions whose context sums vanish

Suppose a function \(p\) on the cells takes values modulo \(d\), and its sum in every context is zero. For distinct objects \(x,y\), write \(A+x\) for \(A\cup\{x\}\), where \(A\) is a \(q-1\)-set avoiding \(x,y\). If \(A,B\) are disjoint such sets, exchange \(x,y\) between the two cells \(A+x,B+y\) in a context. Subtracting the two context sums gives
\[
 p(A+x)-p(A+y)=p(B+x)-p(B+y).
\]
For arbitrary \(A,B\) avoiding \(x,y\), one can choose a third \(q-1\)-set disjoint from \(A\cup B\cup\{x,y\}\), since \(k\ge3\). Thus the difference depends only on \(x,y\). Write it as \(D(x,y)\). Using a common background set avoiding \(x,y,z\) gives \(D(x,y)+D(y,z)=D(x,z)\). Consequently \(D(x,y)=t_x-t_y\) for some weights \(t_x\) modulo \(d\). The function \(p(E)-\sum_{x\in E}t_x\) is unchanged by single-object exchanges, so it is a constant \(c\) on all cells. In particular, the sum of \(p\) over any test family \(T\) is
\[
 (d+1)c+d\sum_{x\in\bigcup T}t_x=c\pmod d.
\]

## Induction on the block length

Suppose every \(n-1\)-round exact selector has zero trace modulo \(d\). Fix test families in all but one coordinate of an \(n\)-round selector \(S\). For a cell \(E\) in the remaining coordinate, let \(p(E)\) be the trace with that coordinate fixed at \(E\), reduced modulo \(d\). For any context \(M\) in the remaining coordinate, project the part of \(S\) with that coordinate in \(M\) onto the other coordinates. There is at most one preimage of any projected tuple, since that tuple can be extended to a product of contexts. The projection is an \(n-1\)-round exact selector, since a product of \(n-1\) contexts together with \(M\) contains exactly one point of \(S\). The sum of \(p\) over \(M\) is therefore zero modulo \(d\).

The context-sum calculation now shows that the trace modulo \(d\) is independent of the remaining test family. The same argument applies in every coordinate, so there is a single trace residue for \(S\). Either of the following arguments gives a choice with trace zero.

- **Averaging when \(k>d+1\).** Choose the test families independently and uniformly from the images of one test family under relabeling the objects. A fixed cell belongs to a random test family with probability \((d+1)/\binom{kq}{q}\). Each cell belongs to the same number of contexts, so counting pairs of a context tuple and its selected cell tuple gives \(|S|=(\binom{kq}{q}/k)^n\). The mean trace is \(((d+1)/k)^n<1\). Since the trace is a nonnegative integer, it is zero for at least one choice.
- **Avoiding star centers when \(kq\ge(d+1)^{n-1}+(d+1)q/d\).** Fix test families in \(n-1\) coordinates. For each of their \((d+1)^{n-1}\) cell tuples, the section of \(S\) in the remaining coordinate lies in a star. To see this, extend each fixed cell to a context and project across the entire product of these contexts. This projection is a one-round exact selector and contains the section. Choose the final test family using only objects outside the at most \((d+1)^{n-1}\) resulting star centers. Its union needs \((d+1)q/d\) objects, so the bound guarantees room. The trace is zero.

The one-round star observation starts both inductions. The bound for avoiding star centers at length \(n\) also holds for all smaller lengths.

## From selectors to seeds

Fix a seed mass class of size \(s_\lambda\). For every full output label in that class, including the returned seed label, the set of cell tuples allowing that label is an exact selector. For each cell tuple exactly \(s_\lambda\) such selectors contain it, one for each input seed in the class, because the encoder is bijective on each context tuple. Thus the sum of their traces on a test product is \(s_\lambda(d+1)^n\). The traces vanish modulo \(d\) under the conditions proved above, so \(d\mid s_\lambda\).

Taking \(d=q\) gives the two-round criterion, since \(kq\ge 2(q+1)\) for \(k\ge3\) and \(q\ge2\). It also gives the all-length criterion for \(k>q\), using coprimality at \(k=q+1\) and averaging at \(k>q+1\). The carrying construction in [seed.md](seed.md) supplies sufficiency in both cases. For eight cards, \(k=4,q=2\), the test families are the three edges of a triangle and their mean trace is \((3/4)^n\). Every label has even trace on every product of triangles, whereas an unseeded code would give total trace \(3^n\).

In graph terms, let \(G\) be the Kneser graph on the \(q\)-sets of \(kq\) objects. Two different cell tuples can occur in a common context tuple exactly when they are adjacent in the strong power \(G^{\boxtimes n}\). A coloring with \(k^n\) colors would be bijective on every context tuple and hence an exact unseeded encoder. Fixing the initial slot in the carrying construction gives a proper coloring with at most \(qk^n\) colors, since the extended map is injective on every context even before the slot is fixed. Thus for \(k>q\ge2\) and \(k\ge3\),

\[
     k^n<\chi(G^{\boxtimes n})\le qk^n,\qquad
     \lim_{n\to\infty}\chi(G^{\boxtimes n})^{1/n}=k.
\]

The asymptotic rate is attained as a limit while strict excess persists at every finite length. [Witsenhausen's graph formulation](https://doi.org/10.1109/TIT.1976.1055607)

Run [seed_trace_check.py](seed_trace_check.py) with Python 3 to check the context-sum identity and the traces of explicit two-round selectors in the \((k,q)=(4,2)\) and \((3,3)\) examples.
