# Arity nine support and signed ranks

At five colors the arity-nine support rank over $\mathbb F_2$ is **1,426 of 1,430**, with four independent relations of 16 terms each and pairwise disjoint supports. The signed arity-nine Fourier columns have rank **1,430 over $\mathbb C$**. The unsigned relations hold modulo two on every color alphabet. The [exact checker](arity_nine_check.py) prints all four relations as zero-based recursive tree indices.

## Support rank

An ordered full binary tree with nine leaves gives eight internal intervals. On the ten prefix vertices, the mod-two entry is 1 precisely when the endpoints of each such interval have distinct labels. The root interval is shared. If its endpoints have equal labels the entire row is zero. Otherwise call these endpoint labels 0 and 1. Each normalized support row depends only on the equality pattern, so enumerate just one representative by introducing fresh labels in the order 2, 3, and so on at first occurrence. At five colors there are 68,470 such patterns. At ten colors there are 94,828, which exhaust every equality pattern on ten vertices. Taking the bitwise intersection of each tree's inequality masks gives its column. Ordinary binary elimination gives rank 1,426 for both row sets, with the same four relations. Independently, the previous checker on all $5^8=390625$ normalized assignments gave rank 1,426.

Together with full support rank in the earlier checks through arity eight, this puts the first failure of the mod-two certificate at arity nine. The statement about all color alphabets concerns the four displayed mod-two relations. It does not assert the same rank for fewer than five colors.

## Lifting to signed rank

Let $A(x)$ denote the integer evaluation row with entries $\prod_{(i,j)}\chi(x_j-x_i)$, where $\chi$ is the quadratic character of $\mathbb F_5$ and the product uses the eight internal intervals. Its reduction modulo two is the support row. If $\pi$ is a permutation of the five labels, $A(x)$ and $A(\pi x)$ have the same support, so their half difference is an integer row in the rational span of the original evaluation rows. Use the four pairs below, with the permutation written as its values on $0,1,2,3,4$.

| $x$ | $\pi$ | Mod-two pairing with the four support relations |
|---|---|---|
| $(0,3,4,4,4,1,2,3,4,1)$ | $(0,1,3,2,4)$ | $(0,1,0,0)$ |
| $(0,4,1,3,2,0,3,2,4,1)$ | $(0,1,3,4,2)$ | $(0,1,1,0)$ |
| $(0,1,3,0,1,1,2,0,4,1)$ | $(0,1,2,4,3)$ | $(0,0,0,1)$ |
| $(0,4,1,1,3,1,0,3,0,1)$ | $(0,1,4,3,2)$ | $(1,0,0,0)$ |

The pairing matrix is invertible over $\mathbb F_2$. Thus adjoining these four rows to the genuine signed rows produces an integer matrix with full column rank after reduction mod two. It has full rank over $\mathbb Q$, and the adjoined rows lie in the rational span of the genuine signed rows. The full signed rank follows over $\mathbb Q$ and $\mathbb C$.
