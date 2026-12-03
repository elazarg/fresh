# Prior art for "complexity described by what generates it" (3 December 2026)

Purpose: a map of existing work for the design in this folder, a calculus in which a cost is an
object (a class of structures, a distribution, a poset, a tensor) and a number is a measure taken
at the end. For each line of work: the objects, the measure, the laws, one or two results with
their formulas, and what is left out. Background on the "galactic" side:
[`../galactic-hints/NOTES.md`](../galactic-hints/NOTES.md) and `SURVEY.md` section 1 there.

Tags. **[P]** = read in the source's own text this session (PDF or record page). **[S]** = authors,
title, year and the gist confirmed by a search result, an abstract page, or a later paper quoting
it; the original was not opened. **[U]** = unverified this session (stated from memory). A formula
has the tag of its row unless marked. Logs are base 2. No proof was checked. Absence claims in the
last section rest only on the searches listed at the end.

## Summary

- "Keep the object, take numbers last" already exists in five places: class → generating function
  → coefficient (section 1); query → provenance polynomial in the free semiring N[X] → any
  semiring (4); element of a preordered semiring → function on its asymptotic spectrum (5);
  program → weighted relational denotation over a semiring chosen afterwards (7); evaluation →
  cost graph → work and span (7). In the second this is a freeness theorem (every semiring
  evaluation factors through N[X]); in the third it is Strassen's duality (the values at the
  spectral points decide the asymptotic preorder).
- "log of a count" has one set of linear laws with at least four models: Shannon entropies,
  Kolmogorov complexities, log-indices of subgroups, log-sizes of sets and their sections (4).
  Each area then picks its own object to take the log of: a set of permutations, the linear
  extensions of a poset, a partition of a point set, a polymatroid (2, 3, 4).
- A distribution has a one-parameter family of consistent sizes, the Rényi entropies; different
  tasks read different orders, and for exact conversion of many copies the whole family is the
  answer (5, 6). This is the cleanest worked case of "many sizes for one object".
- Three constraints any such calculus inherits: the laws of +, ×, exponentiation have no finite
  equational basis, for numbers and for types (7), and entropy inequalities on four or more
  variables are not finitely generated (4); the measure depends on which tests are allowed (3);
  duality returns an algorithm when the resource is linear and only an existence statement when
  it is multiplicative (4, 5).

## 1. Symbolic method and combinatorial species

Objects: a combinatorial class (a set with a size function, finitely many objects of each size),
or a species (a functor from finite sets with bijections to finite sets). Measure: a generating
function, ordinary Σ a_n zⁿ or exponential Σ a_n zⁿ/n!, and from it a coefficient or its growth
rate 1/ρ (ρ the radius of convergence). Laws: a dictionary from constructions to operations on
series, A + B ↦ A(z) + B(z), A × B ↦ A(z)B(z), SEQ(A) ↦ 1/(1 − A(z)), labelled SET(A) ↦ exp A(z),
CYC(A) ↦ log 1/(1 − A(z)); for species also substitution, derivative and pointing, with equality
meaning natural isomorphism. [U for the dictionary as written; it is the standard one]

| source | statement | tag |
|---|---|---|
| Flajolet, Sedgewick, *Analytic Combinatorics*, Cambridge UP 2009 | Permutations = SET(CYC(Z)), so the series is exp(log 1/(1−z)) = 1/(1−z). Coefficient asymptotics come from singularities: the location gives ρ⁻ⁿ, the type gives the factor, e.g. [zⁿ](1−z)^(−α) ~ n^(α−1)/Γ(α). | S; transfer formula U |
| Flajolet, "Analytic combinatorics: a calculus of discrete structures", SODA 2007 | Survey; abstract: associating numbers to the atoms of structures and examining the resulting functions gives "an operational calculus of discrete structures". | P |
| Flajolet, Salvy, Zimmermann, "Automatic average-case analysis of algorithms", TCS 79 (1991) 37–109 | The ΛΥΩ system: an algebraic analyzer compiles data-type and procedure specifications over decomposable structures into generating-function equations for average cost; an analytic analyzer extracts asymptotics. (The paper's term "complexity descriptor" for the cost series: U.) | S |
| Joyal, "Une théorie combinatoire des séries formelles", Adv. Math. 42 (1981) 1–82; Bergeron, Labelle, Leroux, *Combinatorial Species and Tree-like Structures* (French 1994, English Cambridge UP 1998) | Species; combinatorial proofs of Cayley's formula and Lagrange inversion. | S |
| McBride 2001 (manuscript); Abbott, Altenkirch, Ghani, McBride, Fund. Inform. 65 (2005); Yorgey, PhD thesis, Penn 2014 | The derivative of a data type is its type of one-hole contexts; species as a theory of labelled data types. | S |
| Duchon, Flajolet, Louchard, Schaeffer, Combin. Probab. Comput. 13 (2004) 577–625 | Boltzmann model: an object a of class A is drawn with probability x^size(a)/A(x); the generating function is used as a partition function. | S |

Not covered. Costs are averages over a class of inputs; there is no account of worst case, of
lower bounds, or of the cost of a problem as opposed to a program. Classes are compared only by
equality or coefficientwise; there is no preorder "A reduces to B up to lower-order factors".
Entropy appears only as log of the growth rate, with no conditional entropy or chain rule.

## 2. Succinct data structures

Objects: a finite class U_n of objects with a query interface. Measure: ⌈log #U_n⌉ bits, the
"information-theoretic lower bound" (Navarro, *Compact Data Structures*, Cambridge UP 2016, has a
section "Worst-case entropy" [S, title only]); the redundancy is space minus this; compressed
variants replace it by an empirical entropy nH_k. Laws: implicit only (log adds over products);
bounds are written directly as log C(m,n), log n!, log of a Catalan number.

| source | statement | tag |
|---|---|---|
| Jacobson, FOCS 1989, 549–554; Munro, Raman, SIAM J. Comput. 31 (2001) 762–776 | Static trees on n nodes in 2n + o(n) bits with O(1) navigation (Munro–Raman, on a RAM; Jacobson's structures came first). The count is a Catalan number, log = 2n − Θ(log n). | S |
| Raman, Raman, Rao Satti, SODA 2002; ACM TALG 3(4) 2007 | A set of n elements from [m] in B(n,m) + o(n) + O(log log m) bits, B(n,m) = ⌈log C(m,n)⌉, with rank and select in O(1). | S |
| Pătraşcu, "Succincter", FOCS 2008, 305–313 | Rank/select in log C(u,n) + O(u/(log u / t)^t) + Õ(u^(3/4)) bits with query time O(t). | S (as quoted by later papers) |
| Munro, Raman, Raman, Rao, TCS 2012 (arXiv:1108.1983) | A permutation in ⌈log n!⌉ + o(n) bits with π^k(i) in O(log n / log log n) time; (1+ε) n log n + O(1) bits for O(1) time. | P (abstract) |
| Ferragina, Manzini, JACM 52(4) 2005, 552–581 | Text index in 5nH_k(T) + o(n) bits. | S |
| Barbay, "From time to space", Munro Festschrift 2013; Barbay, Navarro, TCS 513 (2013) 109–123 | A stated correspondence: adaptive comparison algorithms ↔ compressed encodings (search ↔ integer codes, merging ↔ strings, sorting ↔ permutations). A permutation with runs of lengths R is built in O(n(1 + H(R))). | P (abstract); S |
| Choi, Szpankowski, "Compression of graphical structures", ISIT 2009 and journal version | "Structural entropy" of an unlabelled G(n,p): C(n,2)h(p) − log n! + o(1). The n log n term is written as log n!, the relabellings divided out. | S |

Not covered. Space only; the log is taken of a class of data, not of computations. Each class is
treated on its own. Time enters only as a trade-off against redundancy.

## 3. Information-theoretic bounds and entropy-adaptive algorithms

Objects: the set Γ of answers still possible (permutations, linear extensions), or an instance
with a partition into "easy" parts. Measure: log |Γ|, or an entropy Σ (n_k/n) log(n/n_k) of the
part sizes. Laws: one comparison at most halves Γ; trees ↔ prefix codes; subadditivity of graph
entropy under union of graphs (Körner 1973 [S]).

| source | statement | tag |
|---|---|---|
| Fredman, "How good is the information theory bound in sorting?", TCS 1 (1976) 355–361 | If the order is known to lie in a set Γ of permutations, log \|Γ\| + 2n comparisons suffice. For X + Y the number of orderings is only n^O(n), yet Θ(n²) comparisons between elements of X + Y are needed and suffice (n² − 1 are needed just to certify an order of n² sums). | S; X+Y as quoted in Kane–Lovett–Moran P |
| Kane, Lovett, Moran, STOC 2018 (arXiv:1705.01720) | A + B is sorted with O(n log² n) queries if differences may be compared (8-sparse linear queries). | P |
| Kahn, Saks, "Balancing poset extensions", Order 1984; Brightwell, Felsner, Trotter 1995 | Every poset that is not a chain has x, y with 3/11 < Pr(x < y) < 8/11 over linear extensions; improved to (5 ± √5)/10. Hence O(log e(P)) comparisons. The 1/3–2/3 conjecture is open. | S |
| Kahn, Kim, "Entropy and sorting", JCSS 51 (1995) 390–399; Cardinal, Fiorini, Joret, Jungers, Munro, Combinatorica 33 (2013) 655–697 | With H(P̄) the graph entropy of the incomparability graph: log e(P) ≤ nH(P̄) ≤ min{log e(P) + n log e, c log e(P)}, c = 1 + 7 log e ≈ 11.1; improved to nH(P̄) ≤ 2 log e(P). Polynomial-time sorting with O(log e(P)) comparisons. Also nH(P̄) = n log n − nH(P). | P (in Cardinal et al.) |
| Stanley, "Two poset polytopes", Discrete Comput. Geom. 1 (1986) 9–23 | The order polytope has volume e(P)/n!. | S |
| Haeupler, Hladík, Iacono, Rozhoň, Tarjan, Tětek, SODA 2025 (arXiv:2404.04552) | Sorting from m given comparisons in O(m + log T) time and O(log T) comparisons, T the number of consistent total orders. | S |
| Munro, Spira, SIAM J. Comput. 5 (1976) 1–8 | Multisets: nH + O(n) comparisons suffice, H the entropy of the multiplicities; lower bound nH − (n − σ) log log σ − O(n). | S (secondary) |
| Munro, Wild, ESA 2018 (arXiv:1805.04154) | Runs of lengths L_1..L_r: peeksort has merge cost ≤ nH(L_1/n, …, L_r/n) + 2n − (r + 2); powersort ≤ nH + 2n. The merge tree is a nearly optimal search tree on the runs (Mehlhorn's rule, cost ≤ H + 2). | P |
| Mehlhorn, Acta Inform. 5 (1975) 287–295; Sleator, Tarjan, JACM 32 (1985) 652–686 | Optimal search-tree cost is at least H/log 3 and at most H + 2 (constants as given by secondary sources); splay trees serve m accesses in O(m + Σ q(i) log(m/q(i))). | S |
| Kirkpatrick, Seidel, SIAM J. Comput. 15 (1986) 287–299; Chan, Discrete Comput. Geom. 1996 | Planar convex hull in O(n log h), h the output size. | S |
| Afshani, Barbay, Chan, "Instance-optimal geometric algorithms", FOCS 2009; JACM 64(1) 2017 | A partition Π of S is *respectful* if each part is a singleton or lies in a simplex below the upper hull (for maxima: in an axis-aligned box below the staircase); H(Π) = Σ (\|S_k\|/n) log(n/\|S_k\|); the *structural entropy* H(S) is the minimum over respectful Π. Hull and maxima are computed in O(n(H(S) + 1)), optimal for every instance over all input orders among multilinear decision trees. With non-multilinear tests nH(S) is no longer a lower bound (their Fig. 7). | P |
| Ben-Or, STOC 1983, 80–86 | Algebraic computation trees: height Ω(log N) with N the number of connected components of the set decided. | S |
| Chung, Graham, Frankl, Shearer, JCTA 43 (1986) 23–37; surveys: Galvin, arXiv:1406.7872; Samotij, arXiv:2607.24414 (2026) | Shearer's lemma; entropy as a counting tool. | S |
| Jiang, Li, Vitányi, JACM 47 (2000) 905–911 | Incompressibility: p-pass Shellsort makes Ω(p n^(1+1/p)) moves on average. | S |
| Csiszár, "The method of types", IEEE Trans. IT 44 (1998) | Sequences are classified by empirical distribution P; a class of n-sequences has 2^(nH(P)) elements up to a polynomial factor. The standard bridge from multinomial counts to entropy. | S; statement U |

Not covered. Each result has its own entropy, defined for one problem; no rule says which
structure to take the entropy of, and nothing is said about composing algorithms. The X + Y case
and the Afshani–Barbay–Chan counterexample show that whether a count or an entropy is the true
cost depends on the class of tests allowed. Barbay's chapter "From adaptive analysis to instance
optimality" in Roughgarden (ed.), *Beyond the Worst-Case Analysis of Algorithms* (Cambridge UP
2020) [S] is a catalogue of measures, not a calculus.

## 4. Entropy and polymatroid bounds for joins; sum-product queries

Objects: a query hypergraph with relation sizes (and degree constraints), and a set function h on
subsets of the variables: the entropy of a uniformly chosen output tuple, relaxed to a
polymatroid. Measure: the largest h(all variables) under the constraints; exponents ρ* and widths.
Laws: monotonicity and submodularity (the Shannon inequalities), and linear-programming duality.

| source | statement | tag |
|---|---|---|
| Atserias, Grohe, Marx, FOCS 2008; SIAM J. Comput. 42 (2013) 1737–1767 | For every fractional edge cover (x_e): \|Q(D)\| ≤ Π_e \|R_e\|^(x_e); with all sizes N this is N^ρ*, and it is attained up to a factor depending on the query (triangle: N^(3/2)). | S; formula U |
| Ngo, Porat, Ré, Rudra, PODS 2012; JACM 65(3) 2018 | A join algorithm running within the bound above. | S |
| Gottlob, Lee, Valiant, Valiant, JACM 59(3) 2012 | Size bounds with functional dependencies, by an entropy argument. | S |
| Abo Khamis, Ngo, Suciu, PODS 2017, 429–444; "PANDA: query evaluation in submodular width", TheoretiCS 2025 | A *Shannon-flow inequality* Σ δ_(Y\|X) h(Y\|X) ≥ Σ λ_B h(B), valid for all polymatroids, has a *proof sequence*; the sequence is executed as an algorithm (PANDA) that meets the predicted bound, giving time Õ(N^subw + output). (Names of the four step types: U.) | S |
| Marx, "Tractable hypergraph properties for constraint satisfaction and conjunctive queries", JACM 2013 | Submodular width: a width taken over all edge-dominated monotone submodular functions; bounded submodular width ⇔ fixed-parameter tractable, under ETH. | S |
| Suciu, "Applications of information inequalities to database theory problems", LICS 2023 | The polymatroid bound is computable but not tight; the entropic bound is tight but not known to be computable. Zhang–Yeung (IEEE Trans. IT 44, 1998): a non-Shannon inequality on 4 variables; Matúš (ISIT 2007): infinitely many independent ones. Decidability of information inequalities is open. | S |
| Chan, Yeung, IEEE Trans. IT 48 (2002) 1992–1995; Hammer, Romashchenko, Shen, Vereshchagin, CCC 1997 / JCSS 2000; Romashchenko, Shen, Vereshchagin, ECCC TR00-026 | An information inequality is valid iff the matching inequality for subgroup indices is; the same linear inequalities hold for Shannon entropy and Kolmogorov complexity; and they translate into statements about sizes of finite sets. | S |
| Yeung, "A new outlook on Shannon's information measures", IEEE Trans. IT, May 1991; ITIP (Yeung, Yan) and successors | Shannon's measures are the values of one signed measure on the field of sets generated by the variables; Shannon-type inequalities are checked mechanically by a linear program. | S |
| Abo Khamis, Ngo, Rudra, "FAQ: questions asked frequently", PODS 2016, 13–28 | Sum-product expressions over semirings; the InsideOut algorithm; FAQ-width. | S |
| Green, Karvounarakis, Tannen, "Provenance semirings", PODS 2007, 31–40 | N[X] is the free commutative semiring: every semiring-valued evaluation of a positive query factors uniquely through its provenance polynomial. | S |

Not covered. The size of a set of tuples only, as an exponent of N, with constants and logarithmic
factors dropped. A fixed finite set of variables: no recursion and no unbounded structure, so
nothing like log n!. The calculus is provably incomplete beyond three variables.

## 5. Asymptotic spectra

Objects: a commutative semiring (sum = disjoint union or direct sum, product = tensor or strong
product) with a *Strassen preorder*. Measure: a *spectral point*, a monotone semiring homomorphism
to the nonnegative reals; an object has one value per spectral point. Laws (duality): a ≲ b, meaning
aⁿ ≤ b^(n+o(n)), iff φ(a) ≤ φ(b) for every spectral point φ; asymptotic rank = max_φ φ(a),
asymptotic subrank = min_φ φ(a). [P, in the Wigderson–Zuiddam survey]

| source | statement | tag |
|---|---|---|
| Strassen, J. reine angew. Math. 384 (1988) 102–152 (and 1987, 1991) | The theory; ω = log of the asymptotic rank of the 2 × 2 matrix multiplication tensor = max_φ log φ. | S |
| Wigderson, Zuiddam, "Asymptotic spectra: theory, applications and extensions", Bull. AMS (final version 2025) | Survey. Linear-programming duality is the semigroup case. Every totally ordered Archimedean semiring embeds in the positive reals (my reading: one number suffices when the order is total, and only then). | P (introduction, section 2.3) |
| Zuiddam, Combinatorica 39 (2019) | Shannon capacity Θ(G) = min_φ φ(G) over the spectrum of graphs; known points: Lovász theta, fractional clique cover number, complement of fractional orthogonal rank, fractional Haemers bounds. | S (abstract); formula U |
| Christandl, Vrana, Zuiddam, STOC 2018; J. AMS 36 (2023) 31–79 | Quantum functionals: the first nontrivial spectral points defined on all complex tensors. Sakabe, Doğan, Walter (arXiv:2601.21553, 2026): they equal Strassen's support functionals. Vrana, Zuiddam (arXiv:2611.34664, 2026): the spectrum of complex k-tensors is path-connected. | S (abstracts) |
| Fritz, Math. Struct. Comput. Sci. 27 (2017) 850–938; SIAM J. Appl. Algebra Geom. 7 (2023) 505–547 | Resources as ordered commutative monoids, with a rate formula. First Vergleichsstellensatz: "every semifield preorder is the intersection of its total extensions"; a second one, with homomorphisms to the tropical reals, recovers Strassen's theorem and the Krivine–Kadison–Dubois Positivstellensatz. | S (abstract) |
| Jensen, "Asymptotic majorization of finite probability distributions", IEEE Trans. IT 65 (2019) 8131–8139 | With R(P,Q) the supremum of the r such that Q^⊗⌊nr⌋ majorizes P^⊗n for large n: R(P,Q) = min over α ∈ [0,∞] of H_α(P)/H_α(Q) (Theorem 3.11; conjectured by Fritz 2017). Spectrum language: Jensen, Vrana, arXiv:1807.05130. | P |
| Mu, Pomatto, Strack, Tamuz, Econometrica 89 (2021) 475–506; Perry, Vrana, Werner, arXiv:2004.10587; Klimesh 2007, Turgut 2007, Aubrun, Nechita, Comm. Math. Phys. 278 (2008) | Comparison of experiments in large samples ⇔ Rényi divergences; pairs of states: sandwiched Rényi divergences; majorization with a catalyst: characterised by families of power-mean inequalities. | S |
| Robere, Zuiddam, FOCS 2021 (ECCC TR21-035) | For any circuit model over a finite gate set, amortized circuit complexity (m copies on the same input, divided by m) equals the pointwise maximum of the formal complexity measures of the model. Catalytic complexity is the best integer solution of a linear program. | P (abstract) |
| Alman, Li, arXiv:2509.14489 (2025) | Depth-2 linear circuits for Kronecker powers: "rebalancing" is a special case of the duality. | S (abstract) |
| Braverman, Rao, FOCS 2011; IEEE Trans. IT 60 (2014) 6058–6069 | Amortized communication complexity equals information complexity. | S |

Not covered. Only the many-copies limit, by compactness, so no sizes (the point of
`galactic-hints`). The full spectrum is known for distributions and in few other cases. Both
operations must be commutative: sequential composition and recursion have no place, and the
elements are single objects, not families indexed by n.

## 6. Guessing and Rényi entropies

Objects: a finite distribution P. Measure: H_α(P) = (1/(1 − α)) log Σ p^α, one for each task.
Laws: additive on products for every α; nonincreasing in α; a chain rule only at α = 1.

| task | order | source and statement | tag |
|---|---|---|---|
| count the support | 0 | H_0 = log of the support size | — |
| expected code length, expected search cost | 1 | H ≤ L < H + 1 | U (standard) |
| code length with exponential cost | 1/(1+t) | Campbell, Inform. Control 8 (1965) | S |
| expected number of guesses | 1/2 | Massey, ISIT 1994: E[G] ≥ 2^(H(X)−2) + 1 if H(X) ≥ 2 bits, and no upper bound in terms of H. Arikan, IEEE Trans. IT 42 (1996) 99–105: for the optimal order of guessing and ρ > 0, with α = 1/(1+ρ) and M the alphabet size, H_α − log(1 + ln M) ≤ (1/ρ) log E[G^ρ] ≤ H_α; for n independent copies (1/n) log E[G^ρ] → ρ H_α. | S |
| first collision | 2 | Collision probability of two samples is 2^(−H_2). Wiener, ePrint 2005/318: expected time to a collision is between 0.7 and 2 times 2^(H_2/2). Camarri, Pitman, Electron. J. Probab. 2000. | S |
| one guess; extractable bits | ∞ | Leftover hash lemma (Impagliazzo, Levin, Luby 1989): about H_∞ − 2 log(1/ε) bits; Bennett, Brassard, Crépeau, Maurer, IEEE Trans. IT 41 (1995), with H_2. | S |
| exact conversion of many copies | all | Jensen (section 5) | P |

Not covered. Distributions only, with no symmetry and no algorithm. For α ≠ 1 there is no single
conditional entropy. I found no analysis of adaptive sorting or searching by Rényi order.

## 7. Logic, types, and categorified counting

| line | objects, measure, laws | not covered | tag |
|---|---|---|---|
| Bounded, light, soft linear logic: Girard, Scedrov, Scott, TCS 97 (1992) 1–66; Girard 1998; Lafont 2004 | Proofs with a bounded reuse modality; polynomials inside formulas (bounded) or none (light, soft). Typable = polynomial time. | Only the class; few natural algorithms are typable. | S; S (secondary) |
| Amortized resource analysis: Hofmann, Jost, POPL 2003; Hoffmann, Aehlig, Hofmann, POPL 2011; Hoffmann, Das, Weng, POPL 2017 | Types carry potentials Σ q_i C(n,i), nonnegative combinations of binomial coefficients; inference is a linear program. | Upper bounds, polynomial; no entropy or log n!. | S |
| Graded and quantitative types: Reed, Pierce, ICFP 2010; Brunel, Gaboardi, Mazza, Zdancewic and Ghica, Smith, ESOP 2014; Atkey, LICS 2018; Orchard, Liepelt, Eades, ICFP 2019; Dal Lago, Gaboardi, LICS 2011 | Types graded by a semiring that is a parameter of the system. | Grades count uses of variables; the semirings are numeric. | S |
| Cost semantics: Blelloch, Greiner, ICFP 1996; Harper, PFPL ("Nested parallelism"); Niu, Sterling, Grodin, Harper, POPL 2022 (calf); Grodin et al., POPL 2024 (decalf); Kavvos, Morehouse, Licata, Danner, POPL 2020 | The cost of an evaluation is a series-parallel graph built by ⊕ (dependent) and ⊗ (independent); work = nodes, span = longest path; time O(w/p + d log p) on p processors. In decalf a cost bound is itself a program. Recurrences extracted as a denotation. | No comparison theory on the graphs beyond the two numbers. | S |
| Quantitative semantics: Girard, APAL 37 (1988); Ehrhard, Regnier, TCS 309 (2003); de Carvalho, MSCS 28 (2018) 1169–1203; Laird, Manzonetto, McCusker, Pagani, LICS 2013 | Programs as power series. The size of a non-idempotent intersection typing bounds the number of machine steps. Relational model weighted by a continuous semiring R: the choice of R answers "how many steps", "how many ways", "with what probability". | Upper bounds for a given program. | S |
| Categorified counting: Baez, Dolan, arXiv:math/0004133; Leinster, Doc. Math. 13 (2008) 21–49; Blass, "Seven trees in one" | Finite sets categorify N; a groupoid has cardinality Σ 1/\|Aut x\| over isomorphism classes (finite sets and bijections: e [U]); Euler characteristic of a finite category. | No inequalities, no asymptotics. | S |
| Type isomorphisms and Tarski's problem: Wilkie (1981, published 2000); Gurevič 1990; Fiore, Di Cosmo, Balat, LICS 2002 / APAL 141 (2006) 35–50 | The eleven high-school identities do not derive all identities of (N, +, ×, ^); no finite set does; smallest countermodels have 12 elements. Isomorphisms of types with product, arrow and sum are not finitely axiomatisable. | — | S |
| Entropy characterised: Baez, Fritz, Leinster, Entropy 13 (2011) 1945–1957; Bradley, Entropy 23 (2021) 1195; Baudot, Bennequin, Entropy 17 (2015) 3253–3318; Leinster, *Entropy and Diversity*, Cambridge UP 2021 | Shannon entropy is, up to a constant factor, the only functorial, convex-linear, continuous information loss; a derivation of the operad of simplices; a cohomology class. | Distributions only. | S |

Unverified but relevant [U]: sized types (Hughes, Pareto, Sabry 1996); time credits in separation
logic (Guéneau, Charguéraud, Pottier 2018); Soloviev 1983 (without sums, the high-school
identities are complete for type isomorphism).

## 8. Recurrences as structure

| source | statement | tag |
|---|---|---|
| Akra, Bazzi, Comput. Optim. Appl. 10 (1998) 195–210; Leighton, notes, 1996 | T(x) = Σ a_i T(b_i x + h_i(x)) + g(x) gives T(x) = Θ(x^p (1 + ∫_1^x g(u)/u^(p+1) du)), p the real solution of Σ a_i b_i^p = 1. | S |
| Drmota, Szpankowski, SODA 2011; JACM 60(3) 2013 | With floors and ceilings, and a driving term of lower order: T(n) ~ C n^s if the log p_j are irrationally related, and a periodic function of log n times n^s otherwise, Σ (b_j + b'_j) p_j^s = 1. In the continuous case the constant has denominator Σ b_j p_j^s log(1/p_j). | P (SODA version) |
| Dube, J. Austral. Math. Soc. Ser. B 37 (1995) 145–171 | The exponent of a divide-and-conquer recurrence is the Hausdorff dimension D of the attractor of an associated function system; finite Hausdorff measure gives Θ(n^D), otherwise Θ(n^D log^p n). | S (abstract) |
| Fomin, Grandoni, Kratsch, "A measure & conquer approach", JACM 56(5) 2009; Eppstein, SODA 2004 | Branching algorithms: the size of an instance is a weighted measure, and the weights are chosen by optimisation to minimise the proved bound. | S |
| Cole, Vishkin 1986; Linial, SIAM J. Comput. 1992 | 3-colouring an n-cycle takes ½ log* n rounds up to an additive constant, above and below. | S (secondary) |
| Fürer, SIAM J. Comput. 39 (2009); Harvey, van der Hoeven, Ann. Math. 193 (2021) 563–617 | Integer multiplication in n log n · 2^O(log* n), then O(n log n). | S |
| Tarjan 1975; Seidel, Sharir, SIAM J. Comput. 34 (2005) 515–525 | Union-find in O(m α(m,n) + n); a top-down derivation that reaches α without defining Ackermann's function. | S |
| Schmitz, ACM TOCT 8(1) 2016; Figueira, Figueira, Schmitz, Schnoebelen, LICS 2011, 269–278 | Complexity classes F_α indexed by ordinals; bounds on bad sequences in (N^k, ≤), with a guide for reading a complexity bound off a termination argument. | S |
| Hardy, *Orders of Infinity*, 1910 | The functions built from exp, log and algebraic operations have totally ordered germs: a complete calculus on the numeric side. | S |

My reading: in the Drmota–Szpankowski constant, for b_j = 1 and s = 1 the denominator is the
Shannon entropy of the split; the paper does not name it so in the theorem. In the
well-quasi-order line the object kept is an order type and the class is read off last; sums and
products of orders match natural sum and product of ordinals (de Jongh, Parikh 1977 [U]).

Not covered. Recurrences start from numbers; the shape of the recursion tree is used and then
discarded. I did not find the exponent equation Σ a_i b_i^p = 1 linked to spectral points, nor the
table in `complexity/galactic-hints/NOTES.md` (size × b, size^a, 2^size → exponent, power of log, log*)
stated as a theorem; I did not search for the latter specifically.

## 9. Explicit proposals about what should replace or refine the classes

| source | proposal | tag |
|---|---|---|
| Szeider, "The klam value revisited: finite hardness after galactic algorithms", Zenodo 10.5281/zenodo.23981772, 6 November 2026 | Keep counts, make hypotheses finite: sparse 3-SAT needs 2^(0.1n) gates for 143 ≤ n ≤ 2^40; k × k Clique needs k^(k/2) gates for 8 ≤ k ≤ 4096; uses the klam value of Downey, Fellows, Stege. The opposite of a structural description. | S (record page, fetched) |
| Kolmogorov, Probl. Peredachi Inform. 1 (1965) 3–11 | Three definitions of quantity of information: combinatorial (log of a count), probabilistic, algorithmic. | S |
| Grohe, FOCS 2003 / JACM 2007; Marx, "Can you beat treewidth?", Theory Comput. 6 (2010) 85–112 | Homomorphism problems with left side from a class C are polynomial iff C has bounded treewidth modulo homomorphic equivalence (if FPT ≠ W[1]); no algorithm in time f(G)·‖I‖^o(tw/log tw) under ETH. The exponent is an invariant of the instance's shape. | S |
| Abramsky, Dawar, Wang, LICS 2017; Abramsky, Shah, J. Logic Comput. 31 (2021) 1390–1428 | "Relating structure and power": a resource (pebbles, rounds) is a comonad; its coalgebras are the decompositions of that width or depth. | S |
| Moschovakis, *Abstract Recursion and Intrinsic Complexity*, Cambridge UP / ASL 2019 | Lower bounds valid for every algorithm from given primitives, by a homomorphism method. | S |
| Coecke, Fritz, Spekkens, arXiv:1409.5531 | Resource theories: objects of a symmetric monoidal category; numbers enter as monotones. | S |
| Lawvere, Rend. Sem. Mat. Fis. Milano 43 (1973) 135–166 | A metric is an enrichment in ([0,∞], ≥, +): a cost is a hom-object and the triangle inequality is composition. | S |
| Grossman, Komargodski, Naor, ECCC TR19-113 | Instance complexity through unlabelled certificates in decision trees. | S |
| Jaakkola, Kuusisto, Vilander, arXiv:2406.02108 | The length of the shortest first-order description of a unary structure is asymptotically an entropy. | S (abstract) |
| Litvinov, arXiv:math/0507014 | (max, +) as the limit of (+, ×) under logarithmic scaling: the algebra obeyed by exponents. | S |

Unverified [U]: Blum's machine-independent axioms (1967); descriptive complexity (Fagin 1974,
Immerman); the origin of information complexity (Chakrabarti, Shi, Wirth, Yao 2001).

## What does not seem to exist yet

Each item states what the searches returned; none is a claim of nonexistence.

1. A symbolic-method or species calculus for worst-case cost, lower bounds, or the cost of a
   problem. Found: average-case only (the ΛΥΩ line).
2. An asymptotic spectrum for comparison problems: a semiring of posets, sets of permutations or
   decision trees with spectral points. Found: tensors, graphs, distributions, Boolean circuit
   models, depth-2 linear circuits; nothing for posets or sorting.
3. A type system or program logic whose grades or potentials are classes of structures or
   entropies. Found: numeric semirings, polynomials in a binomial basis, cost graphs.
4. One definition of which the run entropy, the structural entropy of a point set, the graph
   entropy of a poset and the polymatroid bound are instances. Found: surveys that list them.
5. A reading of adaptive algorithms by Rényi order, parallel to guessing. Found: Shannon only.
6. Duality between "an inequality for every measure" and "an algorithm" at finite size for
   multiplicative resources. Found: constructive only in the linear cases (joins, loop nests,
   potentials, measure and conquer); Szeider's note takes the numeric route.
7. A stated programme of writing bounds as logs of named counts (log n! for n log n). Found: the
   practice, in succinct structures, sorting and graph compression; no statement of principle.
8. Published commentary connecting the 2026 "price" papers to any of sections 1–4 or 6–8. Found:
   none; the one search returned news items and the tensor literature.

## Searches run (web search and page fetches; 3 December 2026)

One query per cited source unless noted, each naming authors and title and asking for the statement. Queries are abbreviated; sources searched but not used above are included.

- Section 1: Flajolet–Salvy–Zimmermann automatic average-case analysis; Flajolet "calculus of discrete structures" SODA 2007; Joyal 1981 and Bergeron–Labelle–Leroux; Flajolet–Sedgewick symbolic method and transfer theorem; Yorgey thesis, McBride derivative, Abbott et al.; Boltzmann samplers and entropy of a class.
- Section 2: Raman–Raman–Rao indexable dictionaries; Pătraşcu "Succincter"; Jacobson and Munro–Raman; Munro et al. permutations; Ferragina–Manzini and Navarro's book; Barbay "From time to space" and adaptive-analysis survey; Barbay–Navarro; Choi–Szpankowski structural entropy.
- Section 3: Kahn–Kim; Cardinal et al.; Kahn–Saks and the 1/3–2/3 conjecture; Fredman 1976; Munro–Wild; Munro–Spira; Haeupler et al.; Kane–Lovett–Moran; Mehlhorn and Bayer; Sleator–Tarjan; Kirkpatrick–Seidel, Chan, Sen–Gupta; Afshani–Barbay–Chan; Körner, Fredman–Komlós, Simonyi; Ben-Or, Demaine et al., Fagin et al.; Shearer, Friedgut, Radhakrishnan; Jiang–Li–Vitányi; Morin et al., Moser–Tardos; Csiszár and Litvinov; Stanley, Shannon 1949; Roughgarden's book, Grossman–Komargodski–Naor; Lipton–Regan and Knuth on ⌈log n!⌉.
- Section 4: Atserias–Grohe–Marx; Abo Khamis–Ngo–Suciu (PANDA); FAQ; Gottlob et al.; Ngo et al.; Suciu LICS 2023; provenance semirings; Chan–Yeung, Matúš, Zhang–Yeung; Hammer et al.; Yeung's I-measure, ITIP, psitip; Marx submodular width; Aji–McEliece.
- Section 5: Strassen 1988; Wigderson–Zuiddam; Zuiddam (graphs); Fritz (two papers); Jensen; Robere–Zuiddam; Christandl–Vrana–Zuiddam; Jensen–Vrana, Mu et al.; Klimesh, Turgut, Aubrun–Nechita; Braverman–Rao; arXiv abstract pages 2601.21553, 2611.34664, 2509.14489, 2609.31021, 2004.10587.
- Section 6: Massey; Arikan (two queries); Campbell; birthday problem with unequal probabilities, Wiener; leftover hash lemma, Bennett et al.
- Section 7: calf and decalf; Hoffmann et al. and Hofmann–Jost (two queries); Girard–Scedrov–Scott, light and soft linear logic; Atkey, McBride, Orchard et al.; Reed–Pierce, Brunel et al., Ghica–Smith, Dal Lago–Gaboardi; de Carvalho; Laird et al.; Girard's normal functors, Fiore et al., Ehrhard–Regnier; Baez–Dolan; Leinster, Schanuel, Fiore–Leinster, Blass; Tarski's problem, Wilkie, Gurevič; Fiore–Di Cosmo–Balat; Baez–Fritz–Leinster, Bradley, Baudot–Bennequin, Leinster's book; Blelloch–Greiner; Harper's cost graphs; Danner et al., Kavvos et al.; Lawvere, Guéneau et al.
- Section 8: Akra–Bazzi, Leighton; Drmota–Szpankowski; Fomin–Grandoni–Kratsch, Eppstein; Schmitz, Figueira et al. (two queries); Harvey–van der Hoeven, Fürer; Seidel–Sharir, Tarjan, Linial, Cole–Vishkin (two queries); Hardy, transseries, Gruntz; master theorem with fractal or Hausdorff dimension; Dube.
- Section 9: Zenodo record 23981772 (fetched); Kolmogorov 1965; Grohe, Marx; Abramsky et al.; Moschovakis, Blum; Coecke–Fritz–Spekkens; arXiv abstract pages 2406.02108, 2409.03732, 2607.24414.
- Open queries for the last section (ten): a calculus of complexity with structures as costs, n log n as log n!; proposals to replace asymptotic classes (instance complexity, structural entropy, beyond worst case); categorification of complexity, cost as a species, bijective proofs of running time; asymptotic spectrum with sorting, decision trees, posets, linear extensions; species with lower bounds or resource analysis; type systems inferring entropy or log n! bounds; resource theory of computation and Vergleichsstellensatz; Rényi entropy with instance-optimal sorting or search; semiring of combinatorial classes with entropy as a homomorphism; commentary on the 2026 price papers and asymptotic classes.

Read in part from downloaded copies (kept in a scratch directory outside the workspace): Afshani–Barbay–Chan; Jensen; Robere–Zuiddam; Cardinal et al.; Munro–Wild; Kane–Lovett–Moran; Drmota–Szpankowski (SODA version); Flajolet (SODA 2007); Barbay 2013; Munro et al. (permutations); Wigderson–Zuiddam; Dube (arXiv version, first page).
