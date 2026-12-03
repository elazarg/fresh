# How slowly can a Möbius mode relax?

**Question.** Can the slow fluctuation of a reversible gas carry a prescribed
real line bundle, with the same relaxation spectrum at every parameter?
How far apart can its slow and fast rates be if the equilibrium is fixed?
This transfers the real eigenline of Berry's sign-change example to a
classical relaxation mode. [Berry, 1984](https://www.physics.mcgill.ca/~keshav/551III/berryphase2.pdf)

## Model

On \(n\ge 3\) labeled sites, a generator \(Q\) acts on functions by
\((Qf)_i=\sum_{j\ne i}q_{ij}(f_j-f_i)\), with \(q_{ij}>0\).
The equilibrium probability vector \(\pi\) has positive entries and
satisfies detailed balance \(\pi_iq_{ij}=\pi_jq_{ji}\).
The required spectrum of \(-Q\) is \(0,a,b,\ldots,b\), where
\(0<a<b\) and \(a\) is simple. Write \(d=(b-a)/b\).
A line bundle is realizable if it is isomorphic to the bundle of
\(a\)-eigenlines in a continuous family of these generators.

## Fixed equilibrium [proved]

Suppose the real line bundle embeds into a trivial bundle of dimension
\(n-1\). At fixed \(\pi\), every such line bundle is realizable exactly
throughout the universal range \(0<d<d_*(\pi)\), where

\[
d_*(\pi)=\min_{i<j}\frac{2}{1+\sqrt{(1-\pi_i)(1-\pi_j)/(\pi_i\pi_j)}}.
\]

Here universal means that the range must work for every such bundle.
At or above the endpoint the tautological line on
\(\mathbb{RP}^{n-2}\) is impossible. Uniform \(\pi\) uniquely maximizes
\(d_*\), giving \(d_*=2/n\).

**Proof.** Let \(D=\operatorname{diag}(\pi)\), \(u=\sqrt{\pi}\) entrywise,
and \(\Pi=I-uu^\top\). Detailed balance makes
\(L=-D^{1/2}QD^{-1/2}\) symmetric. Its stationary unit vector is \(u\).
If \(P\) projects orthogonally onto the slow line in \(u^\perp\), the spectrum
forces \(L=b(\Pi-dP)\). Conversely this formula gives the required
spectrum and zero row sums after undoing the conjugation. Its rates are
positive precisely when \(u_i u_j+dP_{ij}>0\) for every pair. The free choice
is a line in \(u^\perp\). For context, inverse Laplacian constructions
typically prescribe the spectrum. Here the input includes a whole family of
eigenlines. [Devriendt, Lambiotte and Van Mieghem](https://arxiv.org/abs/1909.11282)

For a distinct pair \(i,j\), set \(x=\Pi e_i\), \(y=\Pi e_j\). If \(P=ww^\top\)
for a unit \(w\in u^\perp\), then \(P_{ij}= (x\cdot w)(y\cdot w)\).
The symmetric form \((xy^\top+yx^\top)/2\) acts on their span with eigenvalues
\((x\cdot y\pm\|x\|\|y\|)/2\). The two vectors are independent since all
entries of \(u\) are positive and there is a third site. Its least eigenvalue
is therefore

\[
-\frac{\sqrt{\pi_i\pi_j}+\sqrt{(1-\pi_i)(1-\pi_j)}}{2}.
\]

This proves sufficiency and gives a forbidden line at the endpoint for
any pair attaining the minimum in \(d_*\). To see why changing the
embedding cannot avoid that line, pull the proposed eigenline family on
\(\mathbb{RP}^{n-2}\) back to \(S^{n-2}\). An isomorphism with the
tautological line takes its unit generator \(v\) to a vector that, after
normalization, gives an odd continuous map \(w:S^{n-2}\to S(u^\perp)\).
If the forbidden line is omitted, projecting \(w\) orthogonally to
that line gives an odd nowhere-zero map to \(\mathbb R^{n-2}\), contradicting
Borsuk–Ulam. [Borsuk, 1933](https://www.impan.pl/en/publishing-house/journals-and-series/fundamenta-mathematicae/all/20/0/93008/drei-satze-uber-die-n-dimensionale-euklidische-sphare)

For the optimum over equilibria, take the two smallest entries \(x\le y\).
Since \(x+(n-1)y\le1\), their product of odds obeys
\[
\frac{x}{1-x}\frac{y}{1-y}\le\frac{x}{n-2+x}\le\frac1{(n-1)^2}.
\]
The second inequality is strict unless \(x=1/n\), which forces all entries
equal. Inserting this pair into the formula for \(d_*\) proves the claim.

## Moving equilibrium [proved]

Allow \(\pi\) to depend on the parameter. Every line bundle embedded in
a trivial bundle of dimension \(n-1\) is then realizable for **every**
\(0<a<b\), with the same \(n\) sites.

**Proof.** Embed the bundle into the usual mean-zero space
\(\mathbf 1^\perp\). For any local unit generator \(v\), choose \(\epsilon>0\) and set
\[
r_i=\sqrt{v_i^2+\epsilon^2},\qquad Z=\sum_i r_i,\qquad
\pi_i=r_i/Z,\qquad f_i=v_i/r_i,\qquad s=\sum_i\pi_i f_i^2.
\]
Then \(f\) is centered for \(\pi\), and \(|f_i|\le1\).
Writing \(A=\sum_i|v_i|\ge1\) gives
\[
s\ge\frac{A-n\epsilon}{A+n\epsilon}
   \ge\frac{1-n\epsilon}{1+n\epsilon}.
\]
Indeed \(r_i\le |v_i|+\epsilon\) and
\(v_i^2/r_i\ge |v_i|-\epsilon\). Choose
\(\epsilon<(1-d)/(n(1+d))\). Define
\[
q_{ij}=b\pi_j\left(1+d\,f_i f_j/s\right)\qquad(i\ne j).
\]
These rates are strictly positive since \(s>d\).
They are invariant under replacing \(v\) by \(-v\), and satisfy detailed
balance. Directly, \(-Q\) acts by zero on constants, by \(a\) on \(f\),
and by \(b\) on the \(\pi\)-orthogonal complement of both. The local maps
\(v\mapsto f\) extend fiberwise linearly and glue to the desired bundle
isomorphism. The formula also preserves smoothness for a smooth input
bundle.

## Three sites [proved and verified]

Take \(a=1/10\), \(b=1\), \(\epsilon=1/100\), and let \(v(\theta)\) run
from a unit vector to its negative along a half-circle in
\(\mathbf 1^\perp\).
\[
v(\theta)=\cos\theta\,(1,-1,0)/\sqrt2
          +\sin\theta\,(1,1,-2)/\sqrt6,\qquad 0\le\theta\le\pi.
\]
The endpoint rates agree, and the slow line is Möbius since the given
continuous unit direction changes sign. The moving construction has
\(s\ge97/103>9/10\). For fixed equilibrium the best possible threshold
is \(2/3\), so no fixed equilibrium can realize this spectrum with a
Möbius slow line on three sites.

For the gas interpretation, run \(N\ge1\) independent copies of the chain
and observe the unlabeled occupation counts \(k_i\). Their equilibrium
is multinomial with parameters \(N,\pi\), and the occupation fluctuation
\(\sum_i k_i f_i\) decays at rate \(a\). The product generator has a tensor
eigenbasis with rates obtained by adding one-site rates. The slowest
nonconstant rate is \(a\), and its permutation-invariant eigenspace is
the line spanned by that occupation fluctuation. [Zhou and Lange](https://hua-zhou.github.io/media/pdf/ZhouLange09Multinomial.pdf)

**Reproduce.** Run `../../.venv/bin/python check.py` from this folder. The
script checks rate signs at the fixed threshold by numerical
diagonalization of the pair forms, assembles generators over the
three-site loop, recovers their slow lines by diagonalization, and
checks the spectrum of a two-particle occupation generator. Across 721
samples the least jump rate is approximately \(0.00299291\) and the
tracked slow direction reverses. The loop samples supplement the
all-parameter proofs above.
