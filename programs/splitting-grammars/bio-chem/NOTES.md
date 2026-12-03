# Splitting with context, in biology and chemistry

Seed question: *if physical universes are split context-sensitively, what grammars do we get?*
This folder takes the reading where the thing that splits is a cell, a polymer, a molecule or a
population, and "context" is what sits next to it. (Reversible/irreversible rewriting and the
geometry of the space of worlds are in `../geometry/`, not here.)

Tags: **[known]** in the literature, with citation and URL · **[proved here]** proof in this file ·
**[verified, range]** machine-checked on the stated range · **[data]** computed only ·
**[open]** · **[speculative]**. Literature tags carry a confidence letter: (S) read in the source,
(A) abstract or bibliographic record only, (2) stated by a secondary source that was read.
"Not found" always means "not found in the searches made on 25 November 2026".

Reproduce (from this directory; every script runs in under 1.5 GB):

| script | what | time |
|---|---|---|
| `python census.py 4 10` | all 66,711 systems with ≤ 4 rules of radius ≤ 2 over {a,b}: criterion vs brute force, multiset vs positional | 13 s |
| `python census2.py unary`, `ab3`, `abc2` | three more exhaustive families for Theorem B | 9 s |
| `python search_weird.py ab 3 4000 9 1` | random radius-3 systems | 5 s |
| `python testset.py` | the 3k−1 test-set bound is attained | 7 s |
| `python counts.py` | certificate for regularity, counts of digests | 18 s |
| `python fold.py` | tree fold; the count as a matrix product learned from short words | 7 s |
| `python inverse.py` | inverse problem, trypsin-like example, Hamiltonian-path reduction | 17 s |
| `python growth.py` | growth plus cuts against the fragmentation L-system construction | 1 s |
| `python lrb.py`, `python antimatroid.py` | the two algebraic transfers | 1 s each |

(`python` = `/home/ubuntu/workspace/fresh/.venv/bin/python`; `digest.py` is the shared engine. All twelve
runs were repeated together at the end, each capped at 1.6 GB of address space: all exit 0 with the numbers
quoted below.)

---

## 1. Answer to the seed question, for biology and chemistry

Context is the requirement that two things be present together. What it buys depends on whether
the carrier can only split, or can also grow or recombine.

* **Strings that only split** (digestion, §3). Context buys *no* language class: the final
  fragments of a regular set of inputs are regular, with or without context **[proved here]**.
  What it costs is determinism. With radius-1 contexts every string has one final digest; with
  wider contexts the digest is unique iff no two recognition windows overlap in a specific way,
  which is decidable in polynomial time **[proved here]**, and otherwise one string can have
  exponentially many final cut sets (growth rate ≥ 1.618 already at radius 2) **[proved here /
  data]**. The inverse problem (is this bag of fragments a digest?) is linear-time for a fixed
  system and NP-complete when the system is part of the input **[proved here]**.
* **Strings that also grow** (cells in a filament). Without context: E0L, strictly between
  context-free and context-sensitive, membership decidable. With one-sided context: all recursively
  enumerable languages **[known]**. Fragmentation alone stays inside E0L and is incomparable with
  interaction **[known]**.
* **Strings that also recombine** (splicing). Finite sets of context rules stay strictly inside the
  regular languages; universality needs extra control (multiplicities, permitting/forbidding
  contexts, an infinite regular rule set) **[known]**.
* **Multisets** (well-mixed chemistry). One reactant per reaction: reachability NP-complete,
  dynamics linear and exactly solvable. Two reactants: reachability Ackermann-complete,
  Turing-universal up to an arbitrarily small error **[known]**.
* **Graphs** (molecules). Context-free replacement (hyperedge replacement): membership in NP,
  pumping lemma, Parikh theorem. Rules that match a pattern (double pushout, Kappa): reachability
  undecidable, and confluence undecidable even for terminating systems, so the critical-pair test
  that works for digestion fails there **[known]**.
* **Compartments** (membranes). Non-cooperative rules: Parikh images of context-free languages.
  Cooperative or two catalysts: universal. Division: exponential space bought in linear time, the
  class reached is PSPACE **[known]**.

The common jump is from *semilinear / commutative context-free* to *counter machines*: it happens
exactly when a rule may wait for a second object. Pure splitting is the one carrier where that jump
does not happen, because a cut can only remove context, never create it (§3.6).

---

## 2. Map of what is known

"Without / with" = without and with context. All rows **[known]**; confidence letter after each
citation.

| what splits or rewrites | context is | without | with | sources |
|---|---|---|---|---|
| cells in a filament (L systems) | neighbouring cells | E0L: CF ⊊ E0L ⊊ ET0L ⊆ indexed, below CS; membership decidable for ET0L, NP-complete | E(1,0)L = E(0,1)L = RE (one-sided context suffices); EPIL = CS | [L1][L2][L3][L4] |
| cells, with fragmentation (J systems) | — (break symbol `q`, `q→q`) | 0L ⊊ F0L ⊊ J0L ⊊ E0L; E0L = EJ0L = JE0L (extensions absorb fragmentation) | some J0L language is not IL and some IL language is not JT0L: fragmentation and interaction are incomparable | [J1] |
| DNA cut and rejoined (splicing) | recognition site around the cut | null-context systems: exactly the strictly locally testable languages | finite rule sets: strictly inside REG (`(aa)*` is not a splicing language); RE with multisets of multiplicity 2, permitting or forbidding contexts, or a regular rule set | [S1][S2][S3][S4][S5] |
| what remains at the end of splicing | — | — | REG = limit languages of reflexive symmetric splicing systems | [S6] |
| strings cut only | recognition site | cutting/recombination systems with markers on cut ends: REG (extended, finite) | nothing found on order-(in)dependence of cut-only digestion → §3 | [C1][C2] |
| strings with insertion and deletion | letters around the edit | context-free insertion–deletion is already universal if inserted and deleted strings are long enough; fails for lengths ≤ 2 | RE at size (1,1,1;1,1,1); insertion only with one-letter context: proper subfamily of CF | [I1][I2][I3][I4] |
| strings grown by adjoining contexts (Marcus) | selector word | external, no choice: inside CF, incomparable with REG | internal with finite selectors: contains REG and non-CF languages, below CS | [M1][M2] |
| molecules as graphs | the matched subgraph | hyperedge replacement: membership NP-complete in general, pumping lemma, Parikh theorem, no language of unbounded connectivity | double pushout / Kappa: Kappa is Turing complete (2); reachability and coverability undecidable in full Kappa (2); confluence undecidable for terminating graph rewriting, joinable critical pairs do not suffice | [G1][G2][G3][G4][G5] |
| rule-based modelling | "don't care, don't write": a rule mentions only the sites that condition it | — | reachable complexes over-approximated by radius-1 "views", exact for swap-closed rule sets | [G3][G6][G7] |
| populations (reaction networks = Petri nets) | the other reactants | one reactant per reaction (communication-free nets, commutative context-free grammars): reachability NP-complete; master equation solved analytically | general: reachability decidable, Ackermann-complete; "could this species ever be produced" decidable, "with high probability" undecidable; Turing-universal with arbitrarily small error | [P1][P2][P3][P4][P5] |
| the same, computing deterministically | | — | exactly the semilinear functions / predicates | [P6][P7] |
| nets where no reaction disables another (persistent) | | — | semilinear reachability sets | [P8] |
| cells with compartments (P systems) | co-reactants, catalysts | non-cooperative, no priority, no dissolution: exactly the Parikh sets of CF languages | cooperative: RE; two catalysts suffice | [K1][K2][K3] |
| compartments that divide | polarisation of the membrane | — | SAT in linear time, QBF in linear time; polynomial-time uniform families = PSPACE; "P conjecture" (no polarisation, no non-elementary division ⇒ no NP power) reported open | [K4][K5][K6][K7] |
| fragments to sequence (assembly) | — | sequencing by hybridisation = Eulerian path | double digest: NP-complete, strongly so; partial digest (turnpike): complexity reported unknown | [D1][D2][D3][D4] |

Sources.

* [L1] Lindenmayer 1968, *Mathematical models for cellular interactions in development* I, II, J. Theor. Biol. 18:280–315, https://doi.org/10.1016/0022-5193(68)90079-9 (A). Both parts already have interactions; the interaction-free paper is Lindenmayer 1971, J. Theor. Biol. 30:455–484 (2).
* [L2] Kari, Rozenberg, Salomaa, *L systems*, Handbook of Formal Languages vol. 1 (1997), https://csd.uwo.ca/~lkari/pdfs/L-systems.pdf (S): Thm 2.4, 2.7, §2.3, Thm 4.1.
* [L3] Vitányi 1975, CWI report IW 49/75, https://ir.cwi.nl/pub/9449/9449D.pdf (S): "ED2L = E1L = RE"; "(van Dalen 1971, Wood 1975) EP2L = CS".
* [L4] van Leeuwen 1975, *The membership question for ET0L-languages is polynomially complete*, IPL 3:138–143, https://doi.org/10.1016/0020-0190(75)90027-7 (2). E0L membership complexity: not confirmed.
* [J1] Rozenberg, Ruohonen, Salomaa, *Developmental systems with fragmentation*, DAIMI PB-36 (1974), https://tidsskrift.dk/daimipb/article/view/6457; Int. J. Comput. Math. 5:177–191, https://doi.org/10.1080/00207167608803111 (S): Thms 1, 3, 9–13. Ruohonen's two follow-up papers (Inform. Control 28, 1975; IJCM 5, 1975) were not accessible.
* [S1] Head 1987, Bull. Math. Biol. 49:737–759, https://doi.org/10.1007/BF02481771 (S). Note: Head calls a splicing system *persistent* when a site survives a splice; §3 uses the Petri-net sense of the word.
* [S2] Culik II, Harju 1991, Discrete Appl. Math. 31:261–277; Pixton 1996, DAM 69:101–124; both as cited in Kari–Kopecki, https://arxiv.org/abs/1112.4897 (2).
* [S3] Gatterdam 1989, Int. J. Comput. Math. 31:63–67 (2, via the same paper). Kari, Kopecki 2017, JCSS 84:263–287, https://doi.org/10.1016/j.jcss.2016.10.001 (S): it is decidable whether a regular language is a splicing language.
* [S4] Freund, Kari, Păun 1999, Theory Comput. Syst. 32:69–112, https://doi.org/10.1007/s002240000112 (S): Thms 1–3.
* [S5] Păun 1996, JALC 1:27–36, https://doi.org/10.25596/jalc-1996-027 (2).
* [S6] Goode, Pixton 2004, *Splicing to the limit*, LNCS 2950:189–201, https://doi.org/10.1007/978-3-540-24635-0_13 (A).
* [C1] Freund, Wachtler 1996, Computers and Artificial Intelligence 15:273–294, https://www.cai.sk/ojs/index.php/cai/article/view/689 (A).
* [C2] Freund 1998, Periodica Polytechnica El. Eng. 42:71–78, https://pp.bme.hu/ee/article/download/4373/3478 (S): Thm 5.
* [I1] Margenstern, Păun, Rogozhin, Verlan 2005, TCS 330:339–348, https://doi.org/10.1016/j.tcs.2004.06.031 (2, via https://arxiv.org/abs/1008.1651; exact size tuples not confirmed).
* [I2] Takahara, Yokomori 2003, Natural Computing 2:321–336, https://doi.org/10.1023/B:NACO.0000006769.27984.23 (2, via https://arxiv.org/abs/2309.02755).
* [I3] Kari, Thierrin 1996, Inform. Comput. 131:47–61, https://csd.uwo.ca/~lkari/pdfs/Contextual%20Insertions%20Deletions%20and%20Computability.pdf (S, abstract).
* [I4] Kari, Sosík 2008, TCS 396:264–270, https://doi.org/10.1016/j.tcs.2008.01.037 (S).
* [M1] Marcus 1969, *Contextual grammars*, COLING, https://aclanthology.org/C69-4801.pdf (S): Props 7, 9.
* [M2] Marcus, Martín-Vide, Păun 1998, Computational Linguistics 24(2), https://aclanthology.org/J98-2003.pdf (S).
* [G1] Drewes, Kreowski, Habel 1997, *Hyperedge replacement graph grammars*, Handbook of Graph Grammars vol. 1, https://www.informatik.uni-bremen.de/agbkb/lehre/rbs/kurs/her.pdf (S): Thms 4.5, 7.1, 7.2, §4.3.
* [G2] Plump 2005, *Confluence of graph transformation revisited*, https://doi.org/10.1007/11601548_16 (A).
* [G3] Danos, Feret, Fontana, Harmer, Krivine 2007, *Rule-based modelling of cellular signalling*, CONCUR, https://fontana.hms.harvard.edu/sites/fontana.hms.harvard.edu/files/documents/signaling.causality.pdf (S), §2.1: "This is the 'don't care, don't write' convention, only the information which is conditioning the triggering of a rule needs to be represented."
* [G4] Delzanno, Di Giusto, Gabbrielli, Laneve, Zavattaro 2009, *The κ-lattice*, CMSB, https://link.springer.com/chapter/10.1007/978-3-642-03845-7_11 (2, abstract level only).
* [G5] Andersen, Flamm, Merkle, Stadler 2013, J. Systems Chemistry 4:4, https://arxiv.org/abs/1208.3153 (A); MØD: https://arxiv.org/abs/1603.02481 (A). Danos, Laneve 2004, TCS 325:69–110 (A).
* [G6] Faeder, Blinov, Hlavacek 2009, Methods Mol. Biol. 500, https://link.springer.com/doi/10.1007/978-1-59745-525-1_5 (A).
* [G7] Danos, Feret, Fontana, Krivine 2008, VMCAI, https://www.di.ens.fr/~feret/publications/vmcai2008.pdf (A).
* [P1] Esparza 1997, Fundamenta Informaticae 31:13–25, https://www.doi.org/10.3233/FI-1997-3112 (A).
* [P2] Jahnke, Huisinga 2007, J. Math. Biol. 54:1–26, https://publications.imp.fu-berlin.de/41 (A).
* [P3] Mayr 1981 (STOC); Kosaraju 1982 (STOC), https://www.informatik.uni-hamburg.de/TGI/pnbib/k/kosaraju_s_r1.html (2).
* [P4] Czerwiński, Orlikowski, https://arxiv.org/abs/2104.13866 (A); Leroux, https://arxiv.org/abs/2104.12695 (A).
* [P5] Soloveichik, Cook, Winfree, Bruck 2008, Natural Computing 7:615–633, https://authors.library.caltech.edu/26115 (S). Their decidable question is coverability (Karp–Miller), not exact reachability.
* [P6] Chen, Doty, Soloveichik, https://arxiv.org/abs/1204.4176 (A).
* [P7] Angluin, Aspnes, Eisenstat, Ruppert 2007, Distributed Computing 20:279–304, https://arxiv.org/abs/cs/0608084 (A).
* [P8] Landweber, Robertson 1978, JACM 25:352–364, https://research.cs.wisc.edu/techreports/viewreport.php?report=264 (A).
* [K1] Dassow, Păun 1999, J.UCS 5:33–49, https://www.jucs.org/jucs_5_2/on_the_power_of/Dassow_J.pdf (S): Thm 7.
* [K2] Păun 2000, *Computing with membranes*, JCSS, https://doi.org/10.1006/jcss.1999.1693 (A).
* [K3] Freund, Kari, Oswald, Sosík 2005, TCS 330:251–266 (2, via https://arxiv.org/abs/1309.1267).
* [K4] Păun 2001, JALC 6:75–90, https://www.cs.auckland.ac.nz/CDMTCS/researchreports/102paun.pdf (A).
* [K5] Sosík 2003, Natural Computing 2:287–298, https://doi.org/10.1023/A:1025401325428 (A).
* [K6] Sosík, Rodríguez-Patón 2007, JCSS 73:137–152, DOI 10.1016/j.jcss.2006.10.001 (A).
* [K7] P conjecture: https://link.springer.com/10.1007/s41965-019-00024-z, https://arxiv.org/abs/2008.04993 (2).
* [D1] Pevzner 1989, J. Biomol. Struct. Dyn. 7:63–73, DOI 10.1080/07391102.1989.10507752 (2).
* [D2] Goldstein, Waterman 1987, Adv. Appl. Math. 8:194–207, https://portal.mardi4nfdi.de/wiki/Publication:1099802 (A).
* [D3] Cieliebak, Eidenbenz, Woeginger 2003, COCOON, DOI 10.1007/3-540-45071-8_52 (A).
* [D4] Turnpike / partial digest: https://algorithm-wiki.csail.mit.edu/wiki/Turnpike_problem (2); Skiena, Smith, Lemke 1990 (SoCG). No source after about 2015 was found either way.

Two things the map does not contain because they were not confirmed: semilinearity of the
reachability sets of communication-free nets as a statement of [P1], and Turing-completeness of
general double-pushout grammars from a primary source.

---

## 3. Worked problem: digestion grammars

### 3.1 Definitions

Alphabet Σ. A **cut system** is a finite set C of rules (l, r), l, r ∈ Σ*. A **site** of a string
w is a position 0 < i < |w|. Site i is **enabled** in w if some rule has l a suffix of w[:i] and
r a prefix of w[i:]; cutting replaces w by w[:i] and w[i:]. A world is a multiset of strings; a
**final digest** is a reachable world with no enabled site. The **radius** k is the longest l or r.

An empty context is shorthand: (ε, r) is equivalent to {(x, r) : x ∈ Σ}, because a site needs a
letter on each side and no other cut removes that letter from the site's fragment **[proved
here]**. So assume l, r non-empty. A rule matching at i has **window** [i−|l|, i+|r|]; a cut at j
*kills* the window iff j lies strictly inside it. For one input string the state is the set S of
cuts made, and i ∉ S is enabled iff one of its windows contains no element of S strictly inside.
Enabledness is **anti-monotone**: more cuts, fewer enabled sites. Everything below rests on this.

E(w) = set of sites enabled in the uncut string w. A **conflict** in w is a pair i, j ∈ E(w) such
that after cutting j, site i is not enabled in its fragment ("j kills i"). A system is
**persistent** if no string has a conflict (the Petri-net sense: no step disables another [P8]).

Biological reading, as far as the sources go: trypsin "cleaves at K/R in P1; Pro at P1′ blocks",
with listed exceptions that look one more residue to the left (ExPASy PeptideCutter,
https://web.expasy.org/peptide_cutter/peptidecutter_enzymes.html, citing Keil 1992) **[known]
(S)**; successive lysine/arginine residues are a reported source of missed cleavages (*Insight into
trypsin miscleavage*, https://pubmed.ncbi.nlm.nih.gov/26158323) **[known] (A)**. "K|not-P" is a
radius-1 system; the exceptions have left radius 2. Whether the full PeptideCutter table is
persistent under a faithful encoding was not computed **[open]**.

### 3.2 (a) When is the digest independent of the order of cuts?

**Radius 1 is the context-free case [proved here].** If every rule has |l| = |r| = 1, a window
contains no other site strictly inside, so nothing is ever killed: the final digest is "cut at
every site of E(w)". The same holds for one-letter contexts of the form "K but not before P".

**Theorem A (positional) [proved here].** For a cut system C the following are equivalent.

1. Every string has exactly one final *cut set*.
2. C is persistent.
3. For every pair of rules ρ₁ = (l₁, r₁), ρ₂ = (l₂, r₂) and every offset d ≠ 0 with
   −|l₁| < d < |r₁| for which the two windows, placed with ρ₂'s site d to the right of ρ₁'s, agree
   on their overlap: in the string c they spell, some rule still matches at ρ₁'s site inside the
   fragment left after cutting at ρ₂'s site (a "rescue").
4. No string of length ≤ 3k−1 has a conflict.

When they hold, the final cut set of w is E(w).

*Proof.* 2⇒1: in a persistent system no enabled site is ever disabled (every reachable fragment is
itself a string), so every order ends at E(w). 1⇒2: if j kills i in w, cut i first and finish, and
cut j first and finish; the first final set contains i, the second cannot, because a disabled site
stays disabled. 2⇒3: the string c is a string. 3⇒2: let j kill i in w; take a window of i that
contains j strictly inside and any window of j; their union is an occurrence of some c in w, and
the rescue rule's window lies in c on i's side of j, so i is still enabled in w after cutting j.
3⇔4: the strings c have length ≤ 3k−1 (offset k−1, all four contexts of length k). ∎

So for cuts, unlike for general rewriting, a critical pair is never "joinable": a conflict that is
not rescued inside the overlap itself is fatal. Persistence implies confluence for Petri nets [P8];
the converse here is special to anti-monotone systems. The statement is elementary and I expect
it is folklore in some form; it was not found for cut systems **[lit: not found]**.

*Complexity* **[proved here]**: O(|C|²·k) overlaps, each checked against |C| rules in O(k):
O(|C|³k²), polynomial in the size of the rule list. `digest.persistent`.

*Checks.* Criterion vs exhaustive search over all cut orders on all strings of length ≤ 7, for all
666 systems with ≤ 2 rules of radius ≤ 2 over {a,b}: 0 mismatches. 1500 random radius-3 systems,
strings to length 10: 0 mismatches **[verified]**.

**The bound 3k−1 is sharp for every k ≥ 2 [proved here; argument due to the Codex review, §7;
verified for k = 2..7].** Take one rule (l, r) with |l| = |r| = k and write W = l·r. With a single
rule a site has a single window, so there is never a rescue, and a conflict at distance h (0 < h < k)
is exactly two copies of W at shift h; these are consistent iff h is a period of W, and their union
has length 2k + h. So the shortest conflict string has length 2k + (least period of W below k).
Let W be the first 2k letters of (a^{k−2}b)^ω. It has period k−1. Its first b stands at position
k−2, and for 0 < h < k−1 the letter h places later lies among the a's of the second block, so no
smaller h is a period. Hence the shortest conflict string has length exactly 3k−1: the rules are
`bb|bb`, `aba|bab`, `aaba|abaa`, `aaaba|aabaa`, … (At radius 1 there is no conflict at all.)

**Theorem B (multisets) [proved here].** If C is not persistent, some string has two final digests
that differ *as multisets of fragments*. Hence "the final digest is independent of the order of
cuts" is equivalent to persistence in the multiset sense too, and Theorem A's test decides it.

This is not automatic. Under `aa|aa`, the string `aaaaa` has final cut sets {2} and {3} and one
digest {aa, aaa}; the difference shows only on `aaaaaa` ({aa,aa,aa} vs {aaa,aaa}).

*Proof.* Suppose every string has a unique final digest D(w) but conflicts exist; let c be a
shortest string with a conflict, E = E(c). All shorter strings are persistent, so each proper
factor z of c has the single final cut set E(z). Two facts are used throughout:
(M) if y occurs in z at offset o then o + E(y) ⊆ E(z); (P) if z is persistent and s ∈ E(z) then
E(z[:s]) = E(z) ∩ [1, s) and s + E(z[s:]) = E(z) ∩ (s, |z|). For s ∈ E let
F(s) = {s} ∪ E(c[:s]) ∪ (s + E(c[s:])), the final cut set reached by cutting s first.

*Extension identity (X).* If F, G are final cut sets of w with first fragments f, g, then for every
word z: D(zf) + {g} = D(zg) + {f}. (Run F's cuts in zw; the fragments are zf and the other,
irreducible, fragments of F. So D(zw) = D(zf) + D(w) − {f}; likewise for G.)

*Step 1: the leftmost enabled site e = min E is killed by nobody.* Suppose s kills e. Put
t = min(E(c[:s]) ∪ {s}). Then t ∈ E, t > e, and c[:t] is irreducible by (P); so cutting t first is a legitimate
execution, and it ends at F(t) = {t} ∪ (t + E(c[t:])) with first fragment c[:t]. Write f = c[:e]
(irreducible), g = c[:t] = fh, h ≠ ε. Uniqueness of D(c) gives
{f} + D(c[e:]) = {g} + D(c[t:]), so the persistent strings c[e:] and c[t:] have equally many
enabled sites; by (M) those of c[t:] are among those of c[e:], so they are the same sites, all
beyond t. With φ the first fragment of c[t:], the first fragment of c[e:] is hφ and the rest agree:
{f, hφ} = {fh, φ}, so φ = f and hf = fh. Now (X) with z = h: D(hf) + {g} = D(hg) + {f}. But
hf = fh = g is irreducible, so {g, g} = D(hg) + {f} and f = g. Contradiction. By symmetry
e′ = max E is killed by nobody either.

*Step 2: some v ∈ E is killed by both e and e′.* Take a conflict, s kills v, say s > v. Then
e < v. If v and s were both enabled in c[e:], s would kill v there, a conflict in a shorter
string. So e kills v or e kills s: someone, call it v, is killed by e. Apply the mirror argument
to the conflict "e kills v" inside c[:e′]: e′ kills v or e′ kills e, and the latter is excluded by
Step 1. So every window of v contains e and e′ strictly inside.

*Step 3: a commuting pair.* Let m = c[e:e′] and v′ = v − e. By (P),
F(e) = {e, e′} ∪ (e + E(m)) and F(v) = {e, v, e′} ∪ (e + X) with
X = E(m[:v′]) ∪ (v′ + E(m[v′:])) ⊆ E(m), and v′ ∉ E(m). The two digests share c[:e] and c[e′:], so
m cut at E(m) and m cut at X ∪ {v′} give the same multiset. Equal multisets have equally many
members, X ⊆ E(m) and v′ ∉ E(m); so exactly one cut is traded, X = E(m) ∖ {x₀}, whatever the
fragments are and even if some of them coincide as strings. Say
x₀ < v′ (else mirror). Every window of x₀ in m contains v′ strictly inside. If some b ∈ X lay
between x₀ and v′, b would kill x₀ in m, a conflict in a shorter string. So x₀ and v′ lie in the
same gap (a, b) of X ∪ {0, |m|}, and {m[a:x₀], m[x₀:b]} = {m[a:v′], m[v′:b]} forces
m[a:x₀] = m[v′:b] = P, m[x₀:b] = m[a:v′] = Q, PQ = QP, |P| < |Q|. By Lyndon–Schützenberger
P = u^p, Q = u^q with 1 ≤ p < q. The string y = u^{p+q} = m[a:b] is a proper factor of c, and by
(P) E(y) = {p|u|}: exactly one enabled site.

*Step 4: u^{p+q+1} has two digests.* If a site were enabled in u^j with j < p+q, then by (M) two
sites would be enabled in y; so u^j is irreducible for j < p+q. In u^{p+q+1} the sites p|u| and
(p+1)|u| are enabled, by (M) applied to the prefix and the suffix copy of y. Cutting (p+1)|u|
first ends at {u^{p+1}, u^q}. Cutting p|u| first ends at {u^p, u^{q+1}} if p ≥ 2, and at
{u, u, u^q} if p = 1 (then u^{q+1} = y). Neither equals {u^{p+1}, u^q}. Contradiction. ∎

*Corollary [proved here; the bound 4k−2 is due to the Codex review, §7].* A non-persistent system
of radius k has a string of length ≤ 4k−2 with two different final digests. The proof above only
ever uses uniqueness of the digest on c, on hc (or its mirror) and on u^{p+q+1}, so it runs under
the hypothesis "unique digest on all strings of length ≤ 4k−2":

* |c| ≤ 3k−1 by Theorem A.
* In Step 1, s lies strictly inside a window of e, so s − e ≤ k−1, and e < t ≤ s gives
  |h| = t − e ≤ k−1. Hence |hc| ≤ 4k−2.
* In Steps 2–4, e and e′ lie strictly inside one window of v, so |u^{p+q}| ≤ |m| = e′ − e ≤ 2k−2;
  with p + q ≥ 3, |u^{p+q+1}| ≤ 8(k−1)/3.

The bound is attained at k = 2: `aa|aa` has unique digests up to length 5 and two on `aaaaaa`
**[verified]**. For k = 3 and 4 the longest shortest witness seen is 8 and 11, against 10 and 14;
whether 4k−2 is attained for k ≥ 3 is **[open]**. (My first version of this corollary said 6k−4.)

*Checks* **[verified]**. Every non-persistent system in the following families has a string with two
different digests: all 59,270 non-persistent systems with ≤ 4 rules of radius ≤ 2 over {a,b}
(shortest witness always of length ≤ 6); all 9,676 with ≤ 2 rules of radius ≤ 3 over {a,b}
(≤ 8); all 2,364 with ≤ 2 rules of radius ≤ 2 over {a,b,c} (≤ 6); all 68 unary systems with
contexts ≤ 4 (≤ 10); 3,195 random radius-3 systems (≤ 8). All within 4k−2. For the 666
systems with ≤ 2 rules of radius ≤ 2 the pairs (length of first conflict, length of first
multiset witness) are: none/none 324, 3/3 18, 3/4 2, 4/4 196, 5/5 73, 5/6 53 — the reviewer's
independent implementation and `digest.py` give the same table **[verified]**. A tempting shortcut is false: 290 of the 3,195 random systems have no
string up to length 9 whose final cut sets differ in *size* **[data]**.

### 3.3 (b) How many digests, and what class of languages?

**Certificate [proved here; verified].** F is a reachable final cut set of w iff (i) every fragment
is irreducible and (ii) one can choose for each i ∈ F a window W_i of a rule matching at i such
that the digraph "i → j when j ∈ F lies strictly inside W_i" is acyclic. (An order of cuts is a
topological order of that digraph, and conversely.) Checked against exhaustive search on 3,600
(system, string) pairs of radius ≤ 3, length ≤ 9: 0 mismatches.

**Theorem C [proved here].** For every cut system the language of marked strings
{(w, F) : F a final cut set of w} ⊆ (Σ × {0,1})* is regular. Consequently:

* for regular R, the set of fragments that occur in some final digest of some w ∈ R is regular;
  so is the set of all reachable fragments;
* for R = Σ* the final fragments are the irreducible strings, a strictly locally testable language
  (strings avoiding the finitely many factors l·r), i.e. the language of a shift of finite type;
* N(w) = number of final cut sets of w is a rational series: N(w) = α·M_{w₁}⋯M_{wₙ}·β.

*Proof.* (i) is a local condition. The digraph in (ii) only joins cuts at distance < k, so a
finite automaton reading left to right can guess the windows and maintain the reachability
relation among the cuts in the last 2k positions; a cycle is detected when its rightmost vertex is
read. Fragment extraction is a rational transduction; counting uses a deterministic automaton
over Σ × {0,1}. State count 2^{O(k²)}·|Σ|^{O(k)}. ∎

So context does not move pure splitting out of REG, in line with the regularity of finite splicing
[S2] and of cutting/recombination systems [C2]; Theorem C is not a corollary of those as stated
(they recombine, and they are not about final states), but the method is the standard one. Whether
it is in the literature for cut-only systems: not found **[lit: not found]**.

**Counts.**

* Rule `a|aa`: the final cut sets of aⁿ are counted by Fibonacci, F(n−1) **[proved here]** (a
  composition of n into parts 1 and 2 is reachable iff it does not end in a part 1, except for
  n = 1); checked n ≤ 18. So radius 2 already gives growth rate (1+√5)/2. Rule `aa|aa`: growth
  1.3247 (Padovan numbers) **[data]**.
* General bound **[proved here; verified on 1,123 cases]**: N(w) ≤ number of acyclic orientations
  of the conflict graph on E(w) (§4.1).
* As multisets the count is smaller: under `a|aa`, aⁿ has ⌊n/2⌋ digests **[data, n ≤ 18]**. It
  can still be superpolynomial: with rules `ab|a`, `a|ba` and an inert letter c, the string
  aba·c·aba·cc·aba·ccc⋯ has 2^m digests at length about m²/2, because every fragment carries its
  own number of c's **[proved here]**. Over {a,b} alone the same two rules give at most
  1, 2, 2, 4, 4, 6, 8, 9, 15, 16, 24, 28, 35 digests for n = 2..14 **[data]**; the true growth
  over a fixed alphabet is **[open]**.
* The matrix form is small in practice: learned from words of length ≤ 2L and tested on all longer
  words to length 12 (binary) or 20–24 (unary), with 0 errors: rank 4 for `a|aa`, 5 for `aa|aa`,
  3 for {`ab|a`, `a|ba`}, 6 for {`aba|b`, `a|ba`, `ab|ab`} **[verified]** (`fold.py`).

### 3.4 (c) The inverse problem: which bags of fragments are a digest?

**Theorem D [proved here].** Fix a cut system. There are a finite set of fragment *types*, a
linear-time typing of irreducible strings, and a semilinear set S ⊆ ℕ^types such that a multiset M
of strings is a final digest of some string iff all its members are irreducible and its vector of
type counts lies in S. So for a fixed system the problem is solvable in linear time.

*Proof.* M is a digest iff its members can be ordered f₁…f_m so that the marked string
f₁|f₂|…|f_m lies in the regular language of Theorem C. Let η be a morphism to a finite monoid
recognising that language; the type of f is η(f). The admissible sequences of types form a regular
language over the monoid, and M is a digest iff its count vector lies in the Parikh image of that
language, which is semilinear. ∎

For radius 1 the type of f is (first letter, last letter), and the condition is a walk through the
type graph that visits each type a prescribed number of times **[proved here]**. Checked against
all strings of length ≤ 7 over {a,b,c} for 40 random radius-1 systems, 192,748 multisets, 0
mismatches **[verified]**.

*Example [proved here; verified to total length 8, 33,920 multisets].* For the trypsin-like system
"cut after K unless P follows", M is a digest iff every fragment has K only at its end or before a
P, at most one fragment does not end in K (it is last), at most one starts with P (it is first),
and if one fragment does both then M = {that fragment}. The digest never fixes the order of the
middle fragments: {K, K, K, KPK, xK} is the digest of 20 strings **[data]**. This is the formal
shadow of why assembly needs overlaps from a second digest [D1][D2].

**Theorem E [proved here].** With the alphabet and the rules as part of the input, "is M a complete
digest of some string" is NP-complete, already for radius 1.

*Proof.* In NP: guess the order and a cut order. Hard: given a digraph G, take letters x_v, y_v,
fragments x_v y_v and rules (y_u, x_v) for each arc u → v. No fragment is cuttable, and a
concatenation of all fragments has M as its digest iff consecutive fragments follow arcs, i.e. iff
it is a Hamiltonian path. ∎ Checked on 300 random digraphs with ≤ 6 vertices **[verified]**.

Related known problems are about lengths only: double digest is NP-complete [D2][D3], partial
digest is of unknown complexity [D4]. The sequence version above with a fixed enzyme is easy; it
is the uniform version that is hard. Not found in this form **[lit: not found]**; Theorem E is a
routine reduction.

Ambiguity **[data]**: the largest number of strings of length n = 2..14 with the same digest is
1, 1, 1, 2, 2, 3, 6, 6, 12, 12, 24, 30, 60 for the rule `a|b`, and 2, 2, 2, 4, 8, 8, 18, 18, 36, 48,
96, 144, 288 for {`a|b`, `b|a`}.

### 3.5 (d) Adding growth

Known frame **[known] [J1] (S)**: in a J system a break symbol q cuts the string and the pieces go
on developing. 0L ⊊ F0L ⊊ J0L ⊊ E0L; with extensions fragmentation adds nothing
(E0L = EJ0L); fragmentation and interaction are incomparable. The break symbol is a context-free
cut.

**Proposition F [proved here; verified on 400 random systems, 6 steps].** Let h be a propagating
D0L morphism and C a radius-1 cut system; one step rewrites every letter and then cuts every
enabled site. Then the fragments at time t are the pieces of a J system with the same growth:
between adjacent letters x y of each right-hand side (and of the axiom) plant a countdown marker
q_n, where n is the first time the pair (last letter of hⁿ(x), first letter of hⁿ(y)) is a rule,
with q_n → q_{n−1} and q₀ = q; erase the markers q_n, n > 0, at the end.

*Proof.* Growth is context-free, so pieces develop as they would inside the uncut string. Every
site is born inside one right-hand side, between two letters x y, and from then on its two
neighbours are the last letter of hⁿ(x) and the first letter of hⁿ(y); the first n at which they
form a rule is a function of (x, y). ∎

So D0L growth with context-of-one cuts stays inside E0L (an erasing morphic image of a J0L
language; E0L ⊋ J0L by [J1], and E0L is closed under morphisms, a standard fact I did not re-read
in [L2]). But it leaves the context-free languages at once: a → aa, b → bab with the cut `a|b`
gives the fragments {b} ∪ {b a^{2ⁿ}} **[proved here; data to n = 6]**, whereas without growth
everything is regular (Theorem C).

What is not settled:

* *Non-deterministic* 0L growth with radius-1 cuts: the countdown is no longer a function of
  (x, y), since the two neighbours choose their productions independently. Whether the fragment
  languages stay in E0L or ET0L is **[open]**.
* Radius ≥ 2 with growth: growth can re-create a killed window (under `aa|aa`, the dead fragment
  `aaa` becomes cuttable again after a → aa), so anti-monotonicity, Theorems A–C and the algebra
  of §4.1 all fail as stated **[proved here, by this example]**. Which languages arise is
  **[open]**; by [J1] Thm 12 one should not expect them to be comparable with IL in general
  **[speculative]**.

### 3.6 Why splitting alone cannot compute

A cut removes context and never creates it. In symbols: enabledness is anti-monotone in the set of
cuts. Three consequences, all **[proved here]**: every subset of a reachable cut set is reachable
(the reachable sets form a simplicial complex; `antimatroid.py`, 2,000 strings); "try again later"
never helps (§4.1); a conflict can never be repaired (Theorem A). Each of the universal formalisms
in §2 has a move that creates context: growth, rejoining, or a second reactant.

---

## 4. Transfers

### 4.1 With `programs/update-orders/`: same commutation skeleton, the other idempotent law

`programs/update-orders/` studies update schedules on a network where an update *overwrites* a node from
its neighbours; the relations are aba = bab = ba and commutation of non-adjacent nodes, and two
schedules agree iff they leave the same record trees. Digestion is an update system on the sites
of a string: t_i = "cut i if it is enabled". Tested the obvious guess that the two have the same
structure. They do not.

* **[proved here; verified on 1,123 (system, string) pairs]** The monoid generated by the t_i is
  a *left regular band*: x·x = x and x·y·x = x·y for all elements. (After t_i, site i is cut or
  dead for ever.) This is write-once memory; Hecke–Kiselman is rewritable memory.
* **[proved here; verified]** For every non-commuting pair, aba = bab fails (it would force
  ab = ba). So the Hecke–Kiselman relation holds exactly where it is trivial.
* What *is* shared: independent sites commute, and non-commuting pairs are always pairs where one
  site lies strictly inside a window of the other (0 exceptions in 1,123).
* **[proved here]** The final cut set reached by trying every site once, in some order, depends on
  that order only through the acyclic orientation it induces on the non-commutation graph G_w.
  Hence N(w) ≤ number of acyclic orientations of G_w. This is the counterpart of "record trees":
  the normal form of the free partially commutative left regular band is (support, acyclic
  orientation) — Margolis, Saliola, Steinberg, J. Eur. Math. Soc. 17 (2015), Thm 3.7,
  https://arxiv.org/abs/1205.1159 **[known] (S)**.
* **[data]** The digestion monoid is the free partially commutative left regular band on G_w in
  907 of 1,123 cases and a proper quotient otherwise (`a|aa` on a⁷: 68 elements against 89).
* Not tested **[speculative]**: whether the "one number per arrow" summary of `programs/update-orders/`
  has a counterpart here. The rational series N(w) is a commutative-looking summary of all orders,
  and it would be the natural place to look.

Direction back: in any "each node updates exactly once" schedule of a Hecke–Kiselman system the
outcome depends only on the induced acyclic orientation, which is the same count; nothing new.

### 4.2 With `programs/bit-arithmetic/`: small fixed test sets

`programs/bit-arithmetic/` decides an identity by evaluating on a fixed finite list of inputs. The same shape holds
here in three places.

* **[proved here; sharpness for all k ≥ 2 by the review's argument, §3.2; verified k = 2..7]**
  Order-independence of a radius-k system is decided by the strings of length ≤ 3k−1, and no
  shorter list of lengths suffices.
* **[proved here; bound from the review]** In the multiset sense the strings of length ≤ 4k−2
  suffice; this is attained at k = 2 **[verified]**. Whether it is attained for k ≥ 3 is **[open]**
  (seen: 8 at k = 3, 11 at k = 4).
* **[known + verified]** Two counting functions N, N′ of ranks r, r′ agree on all strings iff they
  agree on strings of length < r + r′ (equivalence of weighted automata over a field: Kiefer,
  *Notes on equivalence and minimization of weighted automata*, https://arxiv.org/abs/2009.01217
  (2)). `fold.py` reconstructs N from short words and predicts all longer ones without error.

### 4.3 With `KFOL` (set-valued folds that keep every tie-breaking)

* **[proved here; verified on 3,000 cases]** The set of final digests is a tree fold with plain
  union at every tie: D(w) = {{w}} if w is irreducible, otherwise the union over enabled sites i of
  D(w[:i]) ⊎ D(w[i:]). Owned choice biases the union toward the owner of the node; digestion has
  no owner, so nothing prunes.
* **[proved here; verified on 2,263 final cut sets]** For a fixed final cut set F, the states from
  which F is still reachable, written as the sets F∖S of cuts still to be made, form an
  *antimatroid* on F, and the cut orders producing F are its reversed maximal chains. (Site x can
  be cut once every other cut inside one of its windows is still to come: an alternative-precedence
  system in the sense of Korte–Lovász–Schrader, as cited in Berendsohn,
  https://arxiv.org/abs/2507.13994 **[known] (2)**.) The KFOL introduction meets antimatroids as
  the tables of *reset* terms; whether reset terms and digest orders are the same antimatroids is
  **[speculative]**, not tested.
* The left-to-right matrix fold of §3.3 is the compositional summary: a string is summarised by a
  matrix of size ≤ 6 in the examples, and the number of tie-breakings of a concatenation is the
  product.

---

## 5. Trust

* Theorems A and B have had a second reader: Codex read the four steps of Theorem B, confirmed
  them, and re-derived the small-system table with its own code (§7). Neither proof is
  machine-checked. Theorems C–F were written in one pass and have not been read by anyone else.
* Theorem C's proof is a sketch of a standard automaton construction; the automaton was not built.
  What was checked by machine is the certificate it rests on and the rational-series consequence.
* The literature map was assembled from two search passes; each line carries the confidence with
  which the source was actually read. Lines marked (2) or (A) should be re-read before being cited.
* "Not found" for Theorems A, B, D, E means four or five targeted searches, no more.

## 6. Open, in order of promise

1. Is the multiset bound 4k−2 attained for k ≥ 3? (Attained at k = 2; seen 8 of 10 at k = 3 and
   11 of 14 at k = 4.)
2. Growth: 0L (non-deterministic) with radius-1 cuts — inside ET0L or not?
3. Maximal growth rate of N(w) for radius k (radius 2 found: 1.618; nothing above it in a search of
   systems with ≤ 2 rules on a small sample of strings **[data]**).
4. Encode a real cleavage table (PeptideCutter) faithfully and run the persistence test.
5. Is the uniform inverse problem still NP-complete over a fixed alphabet with rules of radius
   O(log n)? Expected yes by block-coding the letters **[speculative]**.

## 7. Corrections after review (26 November 2026)

Codex read Theorem B as a second reader and reviewed the two test-set statements. I checked both
of its arguments line by line and recomputed its table; all three hold.

* **Theorem B: confirmed.** The review singled out two points as the ones that carry the
  cancellations, and they are now explicit in the proof: cutting t first is a legitimate execution
  (t is enabled in c and c[:t] is irreducible), and in Step 3 the equality of cardinalities, with
  X ⊆ E(m) and v′ ∉ E(m), forces exactly one traded cut even when fragments coincide as strings.
* **Multiset witness bound improved from 6k−4 to 4k−2** (Codex): a killer lies strictly inside a
  window of its victim, so |h| ≤ k−1 and |m| ≤ 2k−2. Attained at k = 2. Corollary to Theorem B
  and §4.2 updated.
* **Positional bound 3k−1 is sharp for every k ≥ 2** (Codex): a single rule whose 2k-letter word
  has least period exactly k−1. This replaces my "[speculative]" remark, which said only "period
  k−1" and so did not exclude a smaller period; §3.2 and §4.2 updated. Checked for k = 2..7.
* Independent finite check (Codex, own implementation): the table of first-conflict and
  first-witness lengths for the 666 small binary systems; it agrees with `digest.py`.

The review covered the abstract string model and these two equivalences only; the literature map
and Theorems C–F are outside it.
