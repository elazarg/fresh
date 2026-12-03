# Which pairs of sites can exchange one unit?

The [rounded tree](rounded_tree.md) can identify the parent edges within a known half of its wiring from yes/no responses. Select two distinct tree sites on the left and request one unit of current at one and minus one at the other. Ask whether **any integer height field** satisfies those requests while keeping every other reading in tolerance. The answer is yes exactly when the two sites are **at the same depth, or one is the other's parent**. Sites on different branches of the left tree can pass this test while a grandparent and grandchild fail it.

Here a site is the original pair of physical sensors. To request \(t_v\) units at a site, center both displays on \(2t_v\). Each physical vertex there must have imbalance within one of that center. Every terminal and all sites on the right keep their original zero centers. This is a prescribed source experiment. A separate [fault analysis](rounded_faults.md) considers an unreliable reading at an individual sensor.

There is a second way to read out the tree. If a single site has \(2^j\) terminal descendants, the complete set of feasible requested currents there is

\[
                     \{-2^{j+1},-2^j,0,2^j,2^{j+1}\}.
\]

Thus its smallest positive response identifies its height above the terminals. Once the two halves are known, the unit-transfer test across adjacent levels identifies every parent edge within either half. Without that information, an adjacent-level exchange across the two halves can give the same response as a parent edge. Both experiments require only a feasibility bit, with no direct observation of the internal heights. Feasibility here asks for existence of a static solution.

## A three-candidate test for any input pattern

Use a full binary tree of depth \(h\) on each side, with \(N=2^h\) terminals per side. For each tree site \(v\) on the left, let \(j(v)\) denote its height above the bottom tree sites, so the number of terminal descendants is \(2^{j(v)}\). Prescribe integer sources \(t_v\) on the left. A terminal current \(s_\ell\) is its terminal height minus its bottom site's height, so \(s_\ell\in\{-1,0,1\}\).

1. Try \(b=-1,0,1\). The untouched right tree has uniform terminal current \(-b\), and the left-to-right root drop is \(Nb\).
2. For each left terminal \(\ell\), take the representative in \(\{-1,0,1\}\) of the following residue modulo three:

   \[
       s_\ell=\operatorname{bal}_3\!\left(b-
           \sum_{v\text{ inclusive ancestor of }\ell}(-1)^{j(v)}t_v\right).
   \]

   The sum includes the bottom tree site incident to \(\ell\) and the root.

3. Keep the candidate precisely when the **integer** equality

   \[
                        \sum_\ell s_\ell+\sum_v t_v=Nb
   \]

   holds. Each surviving candidate gives exactly one field up to integer translation.

One traversal of the tree accumulates all the ancestor sums. The test counts all solutions in linear time in the number of sites, counting integer arithmetic operations.

## Derivation

Subtracting the two equations at physical twins cancels their prescribed common center. The equal-height argument, including the terminal cliques, is therefore unchanged. Each tree site's physical imbalance is even and within one of \(2t_v\), giving the exact coarse equation \(La(v)=t_v\). Each terminal clique still permits one of the three currents.

For sibling sites \(u,v\), let \(J_u,J_v\) be the sums of *all* sources in their respective subtrees, including the terminal currents. Conservation gives \(J_u-J_v=3(a_u-a_v)\). To impose all these congruences, work temporarily modulo three and spread each source \(t_w\) evenly among its \(2^{j(w)}\) descendant terminals. Division by \(2^{j(w)}\) is multiplication by \((-1)^{j(w)}\) in this field. Across any sibling split, a source inside either child contributes its entire value to that child's total after spreading. A source at a common ancestor contributes equally to both child totals. Thus all sibling differences of the adjusted terminal totals must vanish. Starting at the bottom and using the invertibility of two, the adjusted leaf values must all be equal. Their total is \(Nb\) by conservation, so this common residue is \(b\). This proves the formula and shows why only one integer conservation equation remains.

Conversely, for every surviving candidate the actual integer subtree sums satisfy the triangle congruences. Choose root heights with the indicated difference. For siblings \(u,v\) and their parent \(p\), set

\[
a_u-a_p=(2J_u+J_v)/3,\qquad a_v-a_p=(J_u+2J_v)/3.
\]

These are integers and satisfy the current equations. Recursing and adding the terminal steps builds the field. It is unique once the height at one root is fixed.

## A single drive and an exchange

If only one site at height \(j\) is driven, all terminals outside its subtree have current \(b\), and those inside have one common current \(c\in\{-1,0,1\}\). The integer conservation check gives \(t=2^j(b-c)\). Conversely every choice of \(b,c\) realizes that current, including when the site is the root.

Now drive one site by \(+1\) and another by \(-1\). If \(b=1\) or \(-1\), conservation forces every left terminal to take that extreme value. This contradicts the residue formula on the descendants of just one driven site, or on the outer subtree minus the inner one when they are nested. Thus \(b=0\).

- For disjoint driven subtrees, all terminal currents outside them vanish. Each entire subtree has a single nonzero current at its terminals. For the two sums to cancel, their sizes must agree. At equal size their signs are opposite by the formula, so the field exists.
- For nested subtrees with outer and inner heights \(j>k\), the outer subtree minus the inner one has one nonzero sign throughout. If \(j,k\) have the same parity, the inner terminals have zero current. If they have opposite parity, the inner terminals have the opposite sign from the outer remainder, because twice a nonzero residue has opposite balanced representative modulo three. The two contributions cancel exactly when \(2^k=2^j-2^k\), which means \(j=k+1\).

For example, a unit exchange within one tree between two distinct sites with 64 descendants each forces all 128 of those terminals to move current, with zero terminal current everywhere else and zero drop across the bridge. Each of the 128 changes has magnitude one. Moving one requested port a level can change whether *any* admissible field exists.

### One source in each half

Place \(+1\) at left height \(j\) and \(-1\) at right height \(k\). The residue argument applies separately to the two halves. In each half let \(b_L,b_R\) be its common adjusted terminal residue, represented in \(\{-1,0,1\}\), and let \(\alpha,\beta\) be the driven-subtree terminal current minus that half's baseline \(b_L,b_R\). Total conservation modulo three gives \(b_R=-b_L\). The remaining integer equation and residue conditions are
\[
2^j\alpha+2^k\beta=0,\qquad
\alpha\equiv-(-1)^j,\quad \beta\equiv(-1)^k\pmod 3.
\]
Each difference is one of \(\pm1,\pm2\). A solution therefore requires \(|j-k|\le1\). If \(j=k\), use opposite unit differences and \(b_L=b_R=0\). If the heights differ by one, use a unit difference on the higher site and the opposite double difference on the lower site. Their residues are the required ones. Opposite baselines can realize these differences: choose the lower site's baseline opposite its double difference, and the higher site's baseline to be its opposite. The two halves then satisfy all sibling congruences. Set the root-edge drop equal to the total current and source of the left half and reconstruct the heights as above. Thus the cross-half condition is exactly \(|j-k|\le1\), independent of the sites' branches.

The congruence mechanism reduces to integer currents on a cactus graph and the sum-and-difference transform on a binary tree over \(\mathbb F_3\). The exact integer conservation step uses the narrow terminal interval. Priority for the port feasibility and reconstruction conclusions is unverified. [Baker and Norine on graph Jacobians](https://arxiv.org/abs/math/0608360)

The [checker](rounded_ports_check.py) enumerates terminal assignments independently from the ancestor formula and also tests the original physical inequalities using an integer solver. It enumerates all ordered cross-tree pairs through depth three, including all 225 pairs at that depth. At depth one the solver uses the raw physical inequalities. At depth two it also uses the local equal-height lemma.
