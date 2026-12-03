<!-- Exported 2026-11-25 from Google Drive, document "Ideas 2"
     https://docs.google.com/document/d/1eYI2ll0Bwy-P6ovj5KgBFqKMZMhwdw86HDokPYJdlQM
     (last modified 2026-02-17). Text as returned by the Drive connector; nothing edited.
     The numbered lines from "(merged from Ideas 1)" onward are one long list in the original. -->

Meta:

1.  Methodological and empirical re-evaluation of results
2.  אפשר להציג הבדלים בתוצאות בין למשל נשים וגברים על סרגל ואז לנסות למצוא נקודה במימד המאונך לסרגל שמאחדת את כולם לכל מין. אם יש דרך עקבית אחת, היא יכולה להראות ויזואלית שההבדל בזווית (המרחק בין נקודות ההתחלה האנכיות) בין ההבדלים האופקיים היא קטנה משמעותית מההבדלים האופקיים עצמם. 
      
    1.  זה הגיע מחלום שבו היריבים שלי הציגו את האפשרות הזאת. נצחיה היתה אחד היריבים ואני טענתי שאם אין מקרה היפותטי שבו ההבדלים כן גדולים  אז זה לא טענה אלא הנחת יסוד

DL:

1.  Train to count combinatorial numbers based on English description. 
2.  Agent tries to learn the consequences of actions. Adversary trying to find the action that the agent will predict the worst on (is it really RL?) 
      
    1.  Application:proof search
3.  Learn embeddings of patterns (trees with holes) using the context during proof search.
4.  How does logical thinking emerge in our brain? Can it be adapted to neural networks? 
5.  RL: generic objective - increase the number of actions
6.  Search for a winning strategy in a complex game-theoretical game using ML (RL?) framework. 
7.  For analysis of logical/programming constructs, which are not continuous, maybe we need different transformations. Instead of linear manipulations followed by non linear activation with continuous parameters, maybe we can have logical (sound) manipulations with discrete parameters (de-morgan, refactoring, etc.) - **but** keeping the same general layered architecture as NN. 
      
    1.  First it should be shown to at least be theoretically possible for the architecture to do useful reasoning, e.g. prove soundly many simple non-trivial claims. 
    2.  The search must be different. Maybe genetic algorithms. 
          
        1.  This replaces the gradient descent. There seems to be no equivalent to the backprop, so no way to reward specific "genes" systematically. 
    3.  Needed: a basic operation that translates to different refactorings on different hierarchical levels
8.  Generate redundancies in e.g. logical statements by flattening it while duplicating constructors or non-leaf nodes and putting them near leaf nodes along with information such as distance in the hierarchy. Hopefully this would make it amenable to visual processing or some other analog-data processing 
9.  Increasing the size of the net while training. 3 layers to saturation, then 5, the 7 eyc. With skips to allow starting from identity. Should increase learning rate. 
10. Learn to tag roots, to get word embedding - multi class classification? Might be somehow possible to extract from word embedding, by finding the different hatayot, or similarly to how debiasing finds gender axis/vector
11. Deciding which previous entity a word refers to, is a multiclass classification problem 
12. Backtracking on a low-probability sentence? Decision point is when there's a different word with slightly lower probability. 
13. Reduce a hard problem to question that is intuitive to human, then translate back the answer to the domain 
14. Dotting: use multilevel arch with the same weights in all levels, with random portion of the diacritics available as input
15. Is it easier to train a model to say for each letter whether or not it is dotted correctly, than to train it to do the dotting? 
16. Use contextual word embedding for guessing what the programmer wants to write next: f to x is like g to… 
      
    1.  Maybe implicit in language models 
17. Find wordplays using (like styles in images) constraints on the output of a language model 
18. Compute gradients by calculating two levels (or four, 8, etc.) in one go, reducing the vanishing gradients. 
19. Network that computes a representation from which a different network should perform a task. Crucially no backprop goes between the two networks. Goal: explainability to a different network. If we can make the representation have a natural language meaning, we get explainability. 

RL:

1.  A threshold for success in sub paths, above which the strategy is encapsulated and defined to be "action". Slowly augmenting the size of each "action" 
      
    1.  To be useful, it needs to be a repeated pattern to be used in many different state
    2.  Reward design
2.  Learn how to teach humans

  

Typing:

1.  Gradual typing constraints: may be, should be, must be, enforce. Like. DAG.  
    An expression might have the type Union\[A,B\] and might have the type “either A or B” (but not both)
2.  Gradual typing by error category: \[presence, absence\] X \[categories…\]. 
      
    1.  Presence means Any/Unknown are empty
    2.  Absence assumes a witness for Any/Unknown
    3.  Presence does not mean a concrete trace; SMT can be queried for an actual trace (which might not exist) from a non-Any expression, or from Any. 
    4.  User-friendly interface
          
        1.  Ordering categories, and reporting errors in the lowest level
        2.  Incremental, expression-specific query
3.  Gradual concepting and general abstract interpretation for templates
4.  Dynamic type as provenance/tainting
5.  Separate external and internal interface of a function, so the unknown type is actually 2 types, negative and positive (two “session” types?). Also good for under-commitment on standard types 
6.  (vague) relation to knowledge vs belief: I believe that I receive an integer. 
7.  Handle type errors optimistically (probably already happens in JIT engines) 
8.  Use dimensionality-reduction techniques for structural subtyping; can help with gradually moving from dynamic types to runtime subtype-assertions to tool-based checks
9.  Dependent types fit compile-time metaprogramming
10. Logic programming for C++ concepts
11. Evaporating result, for map+filter. “T+Bot”, restricting use of non-value. Expressible in dependent types? Used in ?. operator in C\# and in Scala’s pattern-matching
12. Passing capabilities (eg effect types) as objects demands assurance of secrecy (lack of access to cap) w.r.t code that doesn't get capability. Types can do secrecy too
13. Crypto as (polymorphic) type enforcement
14. Type-expressions with compile-time side-effects \[with monads?\]
15. Partial typing as resolved subset of syntactic contexts (relation to identity resolution)
16. Strong unique type allows object relocation
17. Unowned pointer allows default shallow copy; owner is deep
18. Reversed control flow as efficient abstraction for “sending code to data”, Type-dependent-language for compilation of passed block
19. Partial declaration of parameters, by name, in overriding methods
20. Cook: Type-checked makefile with kinds of paths: exists, will exist, system, generated, etc. Token based, eager
21. Temporal logic and type theory (e.g. unique pointer?)
22. Subtyping and effect types - may (in paper); what about must?
23. Subtyping (and substitutability) is w.r.t a collection of predicates
24. Subtyping and simulation relation
25. Typing rules for the act of changing the type environment - avoids repetition of variant checks in assignment/function-call etc.
26. Type-checker-debugger, allows stepping into/out/over statements and expressions. For debugging the type checker and finding source of difficult error messages 

  

Language, semantics and reasoning:

1.  Pseudo compiler - translate from languages using similar constructs, without attempting at any strict semantic guarantee
      
    1.  Then, user changes the target, and translate back to original language
2.  Metaclass as the basic extension point of a language
      
    1.  e.g. field lookup should be defined in a metaclass, not in a class
          
        1.  Maybe even lookup on the other direction: metaclass is asked for resolution, given a class, an object, and a name. The other direction of lookup is an implementation detail - a compromise for the sake of dynamic typing; it can always be implemented dynamically in a similar way (object tells class that tells metaclass; this extends to arbitrary number of meta levels)
    2.  Opportunity to define abstract+concrete interpreter together
    3.  Maybe even (localized/relative) syntax and semantics
    4.  User-defined abstract domain for classes, for abstract interpretation (related: cluosot)
3.  Relating Futamura projections (=instantiation?) to OOP
      
    1.  Specializing a compiler (class) yields an executable (object) 
    2.  Specializing an interpreter (metaclass) yields a compiler (class) 
    3.  Specializing the specializer on a language yields an interpreter (metaclass)? 
    4.  4th level has no effect
4.  Measure \~KL-divergence of concrete domains above abstract domains (lattices)
5.  Measure width of interface (for example, parameters) in terms of information. 
      
    1.  Redundancy too
6.  Equality
7.  Proof that a program is correct except for a finite number of inputs
8.  Proof that a program is correct for infinite number of inputs
9.  Use parser combinators like Lean do in the metaclass application on the class argument 
10. Runtime enforcement of new
11. Redundant programming - make errors minor
12. Library/language and code correction. Exploration language enables library design that allows error correction (e,g swapping arguments) 
13. Interactive code comprehension: Translate code to English-like pseudocode and get feedback from dev what sounds good
      
    1.  <http://plato.stanford.edu/entries/logic-action/> section 2.2: classification of verbs
    2.  Variables are nouns, so they should start with a capital letter. This allows distinguishing space-separated function names (all lower case) and arguments that are only variables. When a variable is lower case, it is implicitly a function call.
14. Querying a program, is there an x such that…
15. Puncture a hole in the scope of an object, to allow borrowing / reasoning about mutual exclusion
16. Design maintainable decompilation interface
17. Extract method with inferred pre/post condition
18. Use AI to learn branching decisions
19. Verifying safety/liveness properties of *the value functions* in multi-agent AI systems (e.g. robots will not shoot one another. Or will never *intend* to shoot one another)
20. Safety properties with knowledge operator (e.g. “Bob must not know that p holds”)
21. AI for semantic reduction
22. Unit-tests justified by Kolmogorov complexity
23. Assert(not from LABEL)
24. Constraint-based data structure. e.g. “Put and don't get it next”
25. Language-generation meta language - by language features, for exploration and unified terminology
26. Formal verification of markdown (related: [commonmark.org](http://commonmark.org/))
27. Partial order on the concretisation of abstract state, representing belief state
      
    1.  Might be useful for extracting concrete trace from abstract trace
    2.  Use multiple possible representations to express order
28. Relational domain for byte-precise machine: completes-to, e.g. These three bytes consecutively form the number 5485

  

Complexity/Crypto/Proofs:

1.  Compiling COQ to QAP: a verified verifiable verifier for verifiable computation. Succinct COQ proofs (for separate compilation)
2.  Lies w.r.t multiple verifiers. Pseudo-consistency
3.  Proofs adds assumptions to the verifier's context, which might be self. and might be added only to 'public' assumptions.
4.  PCPCC - probabilistically checkable proof carrying code. 

  

Distributed/Parallel/Cloud:

1.  Relaxing consistency automatically
2.  Genetic algorithms in the cloud
      
    1.  use chunks of existing code as starting points (base case) to avoid tackling sparsity of runtime systems 
3.  Inevitable critical section (non-atomic transaction) for wait-freedom
4.  Object-based branch prediction

  

Other:

1.  Automata with try/catch
2.  Use Machine Learning to guide search after proofs (or programs) by discovering and avoiding repetitive patterns, which likely lead to divergence. 
3.  Implement bidirectional language in python for encoding 
4.  Jit does joins on different compiled instances of functions (and code)
5.  Huge database of trivial theorems, constructed incrementally by many computers.
      
    1.  Garbage collectors try to generalize known theorems.
6.  Dating app: pose challenges to solve, and see the score, time spent, etc., of potential partners.
      
    1.  Challenges are extension point (similarly, a telegram bot posing challenges as a gatekeeper).
    2.  Core idea: challenges can be specific and require dedicated effort. Can filter jerks by not being worth it. 
7.  Dating app: feedback about real-life interaction, for rating
      
    1.  Preferably yes-no questions
8.  Reputation system for integrity of… E.g. by verification of drivers. Signed audits. 
9.  Is it easier to find a reversible inductive invariant?
10. Hash function synthesis from good/bad examples of co-location values
11. Using POW/proof of hardware, in the browser, side to avoid DOS
12. Probability quantifier Dx
13. Language for combinatorics: define generator so that by construction it also provide count
14. היטל של וקטור התקשורת על ציר האינפורמציה 
15. מ
      
    1.  פיזיקה: מנגנון מכני (אלגוריתם?), שימור מגיע מסימטריה.
    2.  חיים: מחשבות (כחוויה אישית, רפלקציה), אופטימיזציה כהתמודדות עם חוסר סימטריה (החוק השני). 
16. Sound-based chess game - play chess based on sounds only. maybe also control it with sound. 
17. ללמוד פיתרון של מרג' קונפליקט מההיסטוריה של גיטהאב
18.   
19. \============================================================
20. (merged from Ideas 1)
21. \============================================================
22.   
23. Logics:
24. \* Knowledge (+temporal?). Public announcements (PAL+C)
25.    \* From DK to CK through public announcements
26.    \* Commitment: ki kj p(j). Defines the fact that kj p(j). (maybe equivalent to conditional knowledge). 
27.    \* Perhaps it’s sound above reasonable model?
28.    \* Belief/preference as motivation?
29.    \* CK requires / equivalent to global clock
30. \* Game theory logics
31. \* Separation logic
32.    \* Instead of higher-order, change the composition operator
33.    \* Sequential games as passing ownership each turn
34. \* Separation algebra: 
35.    \* O; O  -- seperation in time (atomic)
36.    \* O; \_; O -- separation in time (non atomic)
37.       \* Loan?
38.    \* O \# O -- separation in speaker
39.    \* O \* O -- separation in resources
40.    \* Separation in bank
41. \* “Simultaneous action selection” but with no-op actions
42. Model:
43. \* Resources: kind, owning policy, exchange between owners
44. \* Mechanism design
45. \* Roles. Agents as resources? 
46. \* Valid transitions (“big step”?)
47.    \* Color intent-related edges
48. \* Abstract Model:
49.    \* A set of agents with internal infinite state
50.    \* A public billboard of infinite alphabet (possibly signed)
51.    \* A state machine over infinite alphabet
52.    \* “Run” - A list of states, where each transformation is valid according to state machine and matches a unique, concrete but arbitrary billboard-message
53.    \* https://en.wikipedia.org/wiki/Game\_theory\#Game\_types 
54.    \* Not in the model: time, money, gas, miners
55. \* “Runtime”, “os”, “library”, “application” - but don’t force it.
56. \* Pass permissions explicitly to the resource manager 
57. \* Using few assumptions on ethereum, build a couple of contracts, run exhaustive tests, and then compile high level code to a combination of them. 
58. \* What is the algebra of money? If we has it, we can say that a contract is a bank or a currency issuer. 
59. \* Stencils/neighbors - like roles but identities
60. \* Design and prove it to be conspiracy-agnostic? 
61. \* Explicit miner-controlled nondeterminism?
62.    \* Possible covert channel. e.g. hashes
63. \* Tezos looking for COQ 
64. \* Limiting maximum gas to prevent DOS only redirects this DOS
65. \* Token passing using triples around some business (closure under superset leads to inconsistency, unless transactions must be consistent. But we can allow participants only if their rules will enforce consistency). Same goes for two, with recursive rules.
66. \* Easily Turing complete
67.    \* See if we can use only up to 3 participants together, and still build arbitrary computation
68. \* Logic programming 
69. \* Ideal model (not ethereum):
70.    \* No code in the contracts, only specification
71.    \* Miners put in the block a proof that there is an execution that matches the specification.
72.    \* Transaction request might be a pre-state - final state (both partial, perhaps formula - spec by itself?). Separation is needed to ensure locality of transactions. Trivial precondition such as “see to it that I have lots of money” raise questions of accountability.
73.    \* Transaction request might be accompanied with code - algorithm for building the proof.
74.       \* The only trust needed is for avoiding DOS.
75.    \* Each proof in a multi-state protocol is a proof that there exists a suffix such that the execution matches the specification. Maybe such a proof contains the continuation?
76.    \* This model embraces the nondeterminism, together with possible drawbacks such as covert channels
77.    \* May be partially simulated on top of Ethereum using a “lawbook” contract.
78. \* \* Implementation
79.    \* Some resource managers, mapping between resources and owners
80.       \* Ownership means that the mapping does not change without permission from the owner
81.    \* A deal builder (perhaps inlined)
82.    \* A market - a place where possible deals are offered
83.       \* Each participant may place the offers in its own contract, but there should be a way to make this intentional, so we can “prove” that these are offers and not something else, mistakenly/maliciously interpreted as offer. So the market can be a dedicated contract, that collects offers.
84.    \* External clients (Dapps) find concrete deals and send transaction requests that gives the satisfying assignment together with the exact ids of offers
85.       \* Automatically, or through sql-like lookup?
86.    \* Deal initiator?
87.    \* Resource managers should trust the initiator, perhaps through a permission-granting resource manager
88.    \* Arbitrary:
89.       \* External functions
90.       \* Similar to matching board games (“set”?)
91.       \* The “head” of the horn clause is actually the permission (“Prop”)
92.       \* The guarantee is that \*if\* a deal occures, then there exists a satisfying assignment (safety, not liveness)
93. \* Maybe there is a place for infinite games
94. Verification:
95. \* Correctness of common optimizations
96. \* Preserving the amount of money (as type error?)
97. \* Verify that opponent cannot make the withdrawing function cost too much gas
98. \* Find money sinks (and general money flow patterns)
99. \* Solidity
100.    \* Changing struct elements switches semantics from value to ref?
101.    \* Send stack depth with gas (as gas - calling a test contract) 
102.    \* Secret type, cannot be put in storage
103. Languages:
104. \* C-like language: be explicit about what happens
105. \* Intermediate representation for verification
106. \* Declarative: input-\>output?
107. \* Strategies and combinators (match?, judge?, Don’t lie? Wait-free? etc.)
108.    \* Time tick as duplication of state machine
109. \* Knowledge-based language? See Logics.
110. \* Generate English description from contract (not vice versa)
111. \* Patterns and strategies (obvious too). TODO: separate contract as a convenient service vs. contract as enforcement.
112.    \* State machine
113.       \* Typed state machine
114.       \* Resetting and reverting, including money transfer. Possibly timed.
115.    \* Puzzle or PayForProofOfKnowledge
116.       \* Parametrized by a verifying algorithm and the choice to whom to send
117.    \* Two-player and n-player bets
118.       \* Match & Judge (?)
119.       \* First to reveal is temporary winner? It’s an incentive to reveal too soon
120.    \* Full knowledge games, partial knowledge games
121.       \* How do we model imperfect information? 
122.    \* Blackmail (flow: money returns to whoever owned it)
123.       \* Using a puzzle - prove you paid me some US$
124.       \* Using “timer then revert” - I will return you the money if i don’t submit the secret in X hours
125.    \* Resource allocation
126.       \* Splitting money according to some rules
127.    \* Commitment (impossible to automate from inside)
128.    \* Loan?
129.    \* Events for logging
130.    \* Mortal
131.    \* Multi owner
132.    \* Revert
133.    \* Withdraw instead of send
134.    \* Timer then lose
135.    \* Timer then revert
136.    \* Deposit
137. \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
138.    \* Transaction request:
139. To whom it may concern,
140.   
141.   
142. Please send the message “reveal(9923) for 1500 wei” to whoever lives at address 0xdeadbeef8badf00d, and follow their orders.
143.         
144. I am willing to pay 53400 wei per gas unit, up to 2300 units, depending on your efforts
145. (even if the recipient refuses to accept my message for any reason).
146.         
147. Regards,
148. External account 0x23894739857
