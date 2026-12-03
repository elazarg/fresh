# Where a sure-quitting base exposes a payoff gap

Let \(B\) be a set of at least two players in a finite quitting game. Suppose every behavioral profile has terminal exploitability at least \(\gamma>0\), where exploitability is the greatest gain available to a single player by deviating. Fix the players of \(B\) to quit at the initial date. Each outsider chooses Quit or Continue in the resulting finite simultaneous game. Take any mixed Nash equilibrium of that game and let \(C\) be the random subset of outsiders choosing Quit.

**Claim.** Some \(j\in B\) and some \(C\) of positive probability satisfy
\[
 r_j((B\setminus\{j\})\cup C)-r_j(B\cup C)\ \ge\ \gamma.
\]
Indeed, the game ends at the initial date even after a unilateral deviation, since at least one base player still quits. Outsiders can change only their initial choice and have no profitable deviation by the Nash condition. For a base player, every deviation mixes staying with the pure initial choice Continue. Choosing Continue gains the expectation of the displayed difference. Since the profile has exploitability at least \(\gamma\), some base player has expected gain at least \(\gamma\). At least one coalition in the finite support attains that much.

The [persistent-base theorem](../../../UniformEquilibrium/UniformEquilibrium/Diagnostics/Quitting/Collision/Toggles/PersistentBaseArbitraryCompletionEscape.lean) supplies the qualitative leave-safety criterion. The finite expectation above gives the gap on a realized coalition.

If \(B\) is a directed cycle of players, suppose each player strictly gains by joining its predecessor as the only other quitter. For the player \(j\) found above, joining its predecessor alone is profitable, while joining the background \((B\setminus\{j\})\cup C\) costs at least \(\gamma\). In a four-player game with a cycle of length four, \(C\) is empty, so the latter comparison is between the other three players quitting and all four quitting.
