# Draft note to J.-S. Coron (not sent; the user sends it if wanted)

Subject: Small misprint in the parity factor of the B2A conversion (CHES 2017, TCHES 2018)

Dear Prof. Coron,

I believe the first-share formula in your Boolean-to-arithmetic conversion has a misprinted
parity factor. With n+1 shares there are n terms Ψ(a1, ai), and since Ψ(x, ·) is affine over
GF(2), the extra a1 is needed when n is even, so the factor should be (¬n ∧ 1) rather than (n ∧ 1).

It appears in:
* ePrint 2017/252 (CHES 2017), §4.3 step 2 and Algorithm 3, line 6;
* ePrint 2018/328 (TCHES 2018, with Bettale and Zeitoun), §3.2, the text around eq. (2), and Algorithm 2, line 5;
* ePrint 2017/879, p. 9.

Smallest example: n = 2, a = (1, 0, 0), so x = 1. As printed, b1 = Ψ(1,0) = 1, and the
decomposition gives (a2 ⊕ a3) + (b1 ⊕ Ψ(a1,a3)) = 0 + (1 ⊕ 1) = 0 ≠ 1. With (¬n ∧ 1),
b1 = 1 ⊕ 1 = 0 and the result is 0 + (0 ⊕ 1) = 1.

Your reference C code (`Psi0`: `(~n & 1) * x`) and your checkmasks script both use the correct
form, as do the public implementations derived from them, so only the printed text is affected.
The §4.1 formula of the 2017 paper (n shares, n−1 terms) is correct as printed; the factor seems to
have been kept when moving to n+1 shares.

Best regards,
[name]
