# A three-round bound from residue counts

With nine cards partitioned into three triples, an exact three-round encoder needs each positive seed atom mass to occur a multiple of three times. This closes the \((k,q,n)=(3,3,3)\) case of the [returned-seed experiment](seed.md). The same argument gives the full seed criterion for \((3,6,3)\) and requires multiplicities divisible by three for \((3,9,3)\).

Fix \(k=3\) and a multiple \(q\) of three. A test family is obtained from four disjoint blocks of \(q/3\) objects by taking the four cells that each omit one block. Let \(S\) be a three-round exact selector. In the [trace argument](seed_traces.md), two-round selectors have trace zero modulo three. The induction therefore gives a constant trace residue \(c\) for \(S\) on products of three test families.

Fix the first two test families and let \(p(E)\) count the selected tuples from those families whose third cell is \(E\). For every context \(M\), the sum \(\sum_{E\in M}p(E)\) is zero modulo three, by projection to a two-round selector. The context-sum calculation gives
\[
p(E)\equiv c+\sum_{x\in E}t_x\pmod 3,
\qquad
\sum_x t_x\equiv0\pmod 3.
\]
The constant term is the trace residue since each object of a test family occurs in three cells, and the family has four cells. The second identity follows by summing the first over any context, since a context has three cells and covers every object once.

Let \(a,b,h\) be the numbers of objects with weights \(0,1,2\) modulo three. Shifting all weights by the same residue leaves every cell sum unchanged because \(3\mid q\). They satisfy \(a+b+h=3q\) and \(b+2h\equiv0\pmod 3\). Since every \(p(E)\) is nonnegative, its least nonnegative residue is a lower bound for it. Counting cells by the numbers \(j,\ell\) of their weight-one and weight-two objects yields
\[
\sum_E p(E)\ge
\sum_{j,\ell}
[c+j+2\ell]_3
\binom{a}{q-j-\ell}\binom{b}{j}\binom{h}{\ell},
\]
where the bracket is the least nonnegative residue and the sum includes only feasible counts. For comparison, choose the first two test families independently by uniform relabeling. Each cell belongs to a chosen test family with probability \(4/\binom{3q}{q}\). Since \(|S|=(\binom{3q}{q}/3)^3\), the mean of \(\sum_E p(E)\) is \(16\binom{3q}{q}/27\).

| Cell size \(q\) | Minimum for \(c=1\) | Minimum for \(c=2\) | Mean |
|---:|---:|---:|---:|
| 3 | 57 | 60 | \(448/9\) |
| 6 | 13,650 | 15,015 | \(99,008/9\) |
| 9 | 3,518,724 | 3,922,512 | \(24,996,400/9\) |

The minima are over the weight counts satisfying the two displayed constraints. The [finite checker](seed_mass_check.py) enumerates those counts using integer arithmetic. In each row both minima exceed the mean even when the weights vary with the first two test families. The residue \(c\) is common to every such choice, so neither nonzero residue can occur. Thus \(c=0\) is the only possible residue, and summing the traces over all output labels in one mass class shows that three divides its multiplicity. For \(q=6\), the one-coordinate condition also gives \(6\mid 9s_\lambda\), so two divides the multiplicity. The carrying construction gives sufficiency for \(q=3\) and \(q=6\).

For every multiple \(q\ge12\) of three, the earlier obstruction from avoiding star centers already gives the three-round divisibility by three, since \(3q\ge16+4q/3\). Together the two arguments cover three-round selectors modulo three for every \(k=3\) and \(3\mid q\).

The same calculation applies at a longer length when the preceding length has zero residue for every selector. The mean per cell is then \((4/3)^{n-1}/3\). At length four this exceeds the minimum for residue one in every row, so the bound alone leaves that residue possible. For \(q=6\) and \(q=9\), the mean still lies below the minimum for residue two, so every four-round selector has residue zero or one modulo three. This partial result does not rule out residue one.
