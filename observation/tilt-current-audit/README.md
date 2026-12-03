# Stationary tilt current audit

A team planning measurements of steady-state occupancies can use this command to check whether agreement with a Gibbs law would rule out stationary circulation. Give it a bidirectional transition graph and the fields or rate biases the experiment can apply. It returns the exact dimension of the hidden current space, a counterexample when one exists, and a minimum set of baseline transition currents to measure directly to close the gap.

## Run it

Use Python 3.10 or later. The command uses the standard library and reads a JSON file or standard input.

```sh
python3 -B observation/tilt-current-audit/audit.py model.json
python3 -B observation/tilt-current-audit/audit.py --rates model.json
python3 -B observation/tilt-current-audit/asep4.py difference | python3 -B observation/tilt-current-audit/audit.py -
```

An input on three states could be

```json
{
  "states": ["a", "b", "c"],
  "edges": [["a", "b"], ["b", "c"], ["c", "a"]],
  "stationary": {"a": "1/2", "b": "1/4", "c": "1/4"},
  "design": [
    {"fields": [{"a": 0, "b": 0, "c": 1}]},
    {"weights": {"a": 1, "b": "3/2", "c": 2}}
  ]
}
```

- Give each edge once in the connected transition graph. Both jump rates on each edge must be positive. The listed order sets the sign of a reported current. Parallel physical channels are treated as a single edge with aggregate rates in each direction.
- Each `weights` entry is one experiment. A positive state weight `w[x]` multiplies the baseline rate from `x` to `y` by `w[y]/w[x]`. The expected occupancy of `x` is proportional to `p[x] * w[x]^2`.
- Each `fields` entry denotes a group of independently variable amplitudes. An amplitude vector `h` gives `w[x] = exp(dot(h, fields_at_x)/2)`. Omit `order` to specify agreement on an open sweep of amplitudes. To specify agreement of derivatives at zero through total order `r`, set `"order": r`. This includes every mixed partial derivative of total order at most `r`. Put individually swept fields in separate design entries if the experiment applies them one at a time.
- A design can combine all three experiment types. An empty or omitted `design` uses baseline stationarity alone. A `stationary` map must be positive and sum to one. It supplies the law used for the rate examples and defaults to uniform. Maps use all listed states. Integers, finite decimals, and quoted fractions such as `"1/3"` are exact.

`identifiable: true` means exact agreement under this design forces every baseline stationary current to vanish. `blind_dimension` counts independent currents that can survive agreement. `witness` gives one such current on the listed edges with all other currents zero. With `--rates`, `rates` contains two positive rate tables on the same graph, one reversible and one realizing the witness. Each pair of rates follows the edge direction and its reverse. Both chains have the same stated baseline law and the same reported equilibrium responses.

`minimum_monitored_edges` lists a smallest set of edges whose baseline net currents would resolve all remaining ambiguity. If all the listed currents measure zero and the tilt tests agree, every current is zero. This minimizes the number of direct measurements when every edge is eligible and each costs the same.

The inputs describe an exact test design for the specified rate calibration and full state occupancies. Experimental noise, coarse-grained occupancy observations, unmodeled transitions, and constraints on rate parameters require additional analysis.

## Four-site asymmetric simple exclusion process

Two particles hop on a four-site periodic ring. Clockwise hops have rate 2 and counterclockwise hops have rate 1. Each of the six configurations has stationary probability `1/6`, and each clockwise transition carries current `1/6`. The ring process is a four-site instance of the published periodic ASEP, with time rescaled from forward rate 1 and reverse rate 1/2. [Prolhac, *Extrapolation methods and Bethe ansatz for the asymmetric exclusion process*](https://arxiv.org/abs/1604.08843)

```sh
cd tilt-current-audit
python3 -B asep4.py difference | python3 -B audit.py --rates -
python3 -B asep4.py single_site | python3 -B audit.py -
python3 -B asep4.py difference --verify-actual
python3 -B asep4.py single_site --verify-actual
```

The difference in occupancies of opposite sites, `x[0] - x[2]`, leaves two independent hidden currents. It hides the actual driven ASEP current at every amplitude. Auditing the occupation of site 0 alone leaves zero hidden directions. Applying `w(x) = 2^x[0]` to the actual process gives a maximum absolute probability flux imbalance of `2/15` when evaluated at the Gibbs candidate. The `--verify-actual` runs apply the rate multipliers directly with rational arithmetic and check cancellation by field value for the entire sweep.

## Public water-cluster transition network

The Cambridge Wales Group supplies a PATHSAMPLE transition-state database for a GFN2 model of a 21-water cluster. The adapter reads the first column of `min.data` and the two minimum IDs in columns four and five of `ts.data`. It removes self-transitions, collapses parallel saddles to links, and selects the largest connected component. With these files it retains 136 of 140 minima and 171 links. The example applies a hypothetical calibrated field defined by the reported minimum energies or by their bin numbers. It assesses the design on the public topology. The baseline law defaults to uniform for the optional rate examples. [Wales Group data files](https://www-wales.ch.cam.ac.uk/examples/PATHSAMPLE/xtb.water21/) · [PyGT file format](https://pygt.readthedocs.io/en/latest/io.html#files-describing-minimia-and-saddle-points-of-energy-landscape)

```sh
cd tilt-current-audit
work=$(mktemp -d)
source_url=https://www-wales.ch.cam.ac.uk/examples/PATHSAMPLE/xtb.water21
curl -fsS "$source_url/min.data" -o "$work/min.data"
curl -fsS "$source_url/ts.data" -o "$work/ts.data"
python3 -B pathsample_model.py "$work/min.data" "$work/ts.data" --bin-width 0.001 |
    python3 -B audit.py -
```

| Energy field | Distinct field values | Hidden directions and direct monitors needed |
| --- | ---: | ---: |
| Reported energies | 135 | 0 |
| Bins of width 0.001 | 13 | 5 |
| Bins of width 0.01 | 2 | 35 |
| Bins of width 0.1 | 1 | 36 |

The bin widths use the source units and measure from the lowest energy. At width 0.001, one witness circulates along minima `1 → 3 → 4 → 2 → 1`. SHA-256 digests for the source files are `66bb0d41bfbcfcc3ac6b5db04309312a5f63bd0a9f1f09471c8caa7188a80f58` for `min.data` and `a6f832a3eff7d43562123749cdbd98d0ef8656b938e64bcb419943f487ccdbdc` for `ts.data`.

## Why the result is exact

For each oriented edge `x → y` write its stationary current as `J[x,y] = p[x] q[x,y] - p[y] q[y,x]`. At the Gibbs candidate for a setting `w`, the outward flux at `x` is `w[x] / Z * sum_y J[x,y] w[y]`, where `Z = sum_x p[x] w[x]^2`. The prefactor is positive. A setting supplies one homogeneous constraint per state, and the baseline supplies the same constraint at `w = 1`.

For derivatives through order `r`, the test uses the monomials up to degree `r` in the neighbor field values as weights. The irreducible tilted generator is analytic and its restriction to zero-total-mass perturbations of the law is invertible near zero. Consequently the Gibbs candidate and stationary law agree through order `r` exactly when the flux defect vanishes through that order. The code obtains a basis of the local monomial evaluation vectors by repeatedly multiplying the existing span by the field coordinates. This avoids explicit expansion of all mixed monomials.

For a full sweep, distinct neighbor field signatures give distinct exponential functions of the amplitudes. A line in a generic direction gives distinct exponents and proves their linear independence. Thus every state needs a separate balance constraint for each signature at its neighbors. The incidence graph that implements those constraints has vertices `(x, signature(y))` and `(y, signature(x))` joined for every original edge `x—y`. The hidden current space is its cycle space. A disjoint-set forest finds its dimension and direct monitors in near-linear time in the graph size, for a fixed number of fields. One chord and its return path give a concrete current. The split-graph approach comes from the workspace's [calibrated static field notes](../static-current-probes/NOTES.md).

For other designs the command stacks the exact rational equations and performs sparse row elimination. The free edge coordinates form a bijective parametrization of the remaining currents, so measuring all of them suffices. Each measurement removes at most one dimension, which proves minimum cardinality. Every signed current in the nullspace can be scaled to absolute magnitude at most 1 and realized by setting the baseline forward and reverse stationary traffic on an edge to `1 + J/2` and `1 - J/2`. Both are positive and give the advertised witness rates upon division by the respective starting-state probability.

## Related methods and verification

The finite-setting constraint matrix is the transpose of Kalai's hyperconnectivity matrix with vertex coordinates `(1, w_1[x], ..., w_k[x])`. For moment-curve cases such as one setting with distinct weights, the equivalence with bar-and-joint rigidity lets PyRigi compute the rank on the associated framework. SymPy can solve the constructed rational matrix directly. NetworkX can supply cycle and forest operations after the graph transformation. [Crespo Ruiz and Santos, Definition 1.3 and Theorem 1.1](https://arxiv.org/abs/2106.08923) · [PyRigi Framework](https://pyrigi.github.io/PyRigi/userguide/api/framework.html) · [SymPy DomainMatrix](https://docs.sympy.org/latest/modules/polys/domainmatrix.html) · [NetworkX graph components](https://networkx.org/documentation/stable/reference/algorithms/component.html)

Other perturbation families can also exhibit equilibrium-type static responses in irreversible chains. DISCOTRESS simulates and analyzes supplied jump rates, including their stationary law. This command takes the graph and controls and solves the inverse design problem, returning a direct measurement plan and rate certificates. [Owen, Gingrich and Horowitz, section V](https://arxiv.org/abs/1905.07449) · [DISCOTRESS](https://github.com/danieljsharpe/DISCOTRESS)

Run the included checks with `python3 -B observation/tilt-current-audit/check_tilt.py`. They exercise the command line, the published ASEP dynamics, and a four-state complete graph where one finite setting leaves one hidden direction and the full sweep of the same field leaves zero. The finite case checks the output rates against the physical stationary flux at the baseline and finite tilt.

## Full-sweep benchmark

The optional [benchmark](benchmark.py) compares the full-sweep solver with a NetworkX implementation that constructs the same split graph, finds a spanning forest, and returns a minimum set of edge measurements and one signed cycle. It validates both answers. On half-filled exclusion rings, the control is the difference in occupancy between opposite sites. The table gives median elapsed times over seven alternating runs on one core of an x86-64 Haswell-class VPS, using Python 3.14.4 and NetworkX 3.7.

| Ring sites | Configurations | Transitions | Hidden directions | Audit | NetworkX implementation |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 8 | 70 | 160 | 28 | 0.00039 s | 0.00083 s |
| 12 | 924 | 3,024 | 1,154 | 0.0122 s | 0.0185 s |
| 16 | 12,870 | 54,912 | 28,848 | 0.125 s | 0.290 s |
| 18 | 48,620 | 231,660 | 133,442 | 0.639 s | 1.431 s |

The timing starts with a parsed model and includes split-graph construction and both requested outputs. Input generation, JSON parsing, JSON output, and validation are outside the timer. These numbers cover the single full-sweep algorithm on this family. Both implementations use a spanning forest. Run the comparison from the workspace root with the existing NetworkX environment.

```sh
.venv/bin/python -B observation/tilt-current-audit/benchmark.py --sizes 8 12 16 18 --runs 7
```
