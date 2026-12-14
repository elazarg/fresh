# What information must survive a cut?

[Project map](../README.md) · [Literature](../LITERATURE.md#counting-and-representation) · [Full paper source](what-crosses-the-cut.tex)

A history determines a function of the future. If every future is legal, two histories can share a state exactly when those functions coincide. Counting the distinct functions gives the minimum one-way alphabet. The rest of the work asks which changes to this experiment preserve that answer.

| Change to the experiment | Where to look | Finite checks |
|---|---|---|
| Choose the cut and what the recipient already knows | [Architecture](architecture.tex) | [Width computations](cut_width.py) |
| Match every table at a fixed number of cuts and allow error on total inputs | [Compatibility across cuts](../complexity-field-test/total-cuts.md) | [Schedules and local permutations](../complexity-field-test/check_total_cuts.py) |
| Give the function by a low-degree polynomial | [Quadratic and cubic width](degree.tex) | [Degree](check_degree.py) |
| Combine several outputs by addition | [Aggregation](aggregation.tex) | [Aggregation](check_aggregation.py) |
| Reuse the same input in multiple places | [Wiring](wiring.tex) | [Wiring](check_wiring.py) |
| Allow observations that mix desired and unwanted coefficients | [Decoding](decoding.tex) | [Decoding](check_decoding.py) |
| Charge for the observations that remain to be made | [Probes](probes.tex) | [Probes](check_probes.py) |
| Vary the schedule instead of repeating one source | [Limits](limits.tex) | See the worked examples. |

Three neighboring projects change the state requirement itself. [TM1](../complexity-field-test/promise/timing.md) restricts suffixes, [RU1](../update-cost/README.md) charges for moving between states, and [ER1](../erasure/README.md#counting-copies) requires that the previous state be recoverable given the current input. The [device comparison](../structural-complexity/README.md) changes what a caller may do with a task.
