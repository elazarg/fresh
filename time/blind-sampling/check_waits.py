"""BS10–BS14. Direct physical matrices, with no simulated trajectories."""
from itertools import product
from math import cos, pi, sin, sqrt, tan

import mpmath as mp
import numpy as np


def valid(q):
    n = len(q)
    assert np.allclose(q.sum(axis=0), 0) and np.allclose(q.sum(axis=1), 0)
    assert np.min(q[~np.eye(n, dtype=bool)]) > 0


def erlang(q, shape, rate=1):
    return np.linalg.matrix_power(np.linalg.inv(np.eye(len(q)) - q/rate), shape)


def plane(n, frequency=1):
    phase = (np.arange(n)-0.5)*frequency*2*pi/n
    return np.sqrt(2/n)*np.array([np.cos(phase), np.sin(phase)]).T


def gamma_witness(shape):
    n = max(4, (2*shape)//(shape-2)+1)
    theta = 2*pi/n
    h = tan(pi/shape)
    c = 2*h/(sin(theta)-h*(1-cos(theta)))
    eye = np.eye(n)
    q0 = c*(np.roll(eye, 1, axis=1)-eye)+np.ones((n, n))/n-eye
    v = plane(n)[:, 0]
    delta = 1/(8*n*(1+c))
    if n == 4:
        w = (-1.)**np.arange(n)/2
        change = (eye + (cos(delta)-1)*(np.outer(v, v)+np.outer(w, w))
                  + sin(delta)*(np.outer(v, w)-np.outer(w, v)))
    else:
        change = eye + delta*np.outer(v, v)
    q = change @ q0 @ np.linalg.inv(change)
    valid(q)
    k = erlang(q, shape)
    if n == 4:
        assert np.allclose(k, k.T, atol=1e-12, rtol=0)
    else:
        assert np.allclose(k, erlang(q0, shape), atol=1e-12, rtol=0)
        reflection = (1-np.arange(n)) % n
        assert np.allclose(k, k.T[np.ix_(reflection, reflection)], atol=1e-12, rtol=0)
    # Direct physical exponentials, restricted to the two marked coordinates.
    with mp.workdps(45):
        mat = mp.matrix(q.tolist())
        a = mp.expm(mat*(0.7/c))[:2, :2]
        b = mp.expm(mat*(2.2/c))[:2, :2]
        diff = mp.fsum(a*b-b*a)/n
        assert abs(diff) > mp.mpf("1e-13")
    print(f"BS11: shape {shape}, {n} states, unsampled three-mark difference {mp.nstr(diff, 8)}")


def check_separated_clocks():
    # BS10 with L the unit step, M a rate-one exponential wait.
    # Use a pair of distinct, nonconjugate points 5+i and 5+i(1+2pi).
    length = 7
    n = 2+2*length
    eye = np.eye(n)
    a, b = 0.8, 0.81
    e = np.array([1., 1.] + [0.]*(n-2)) - 2/n
    e /= np.linalg.norm(e)
    h = (eye[0]-eye[1])/sqrt(2)
    x, y = (e+h)/sqrt(2), (e-h)/sqrt(2)
    qeq = a*(np.ones((n, n))/n-eye)+(a-b)*np.outer(y, y)
    q0 = qeq.copy()
    r, s = np.zeros(n), np.zeros(n)
    theta = 2*pi/length
    for j in range(2):
        seg = slice(2+j*length, 2+(j+1)*length)
        total = (5-a)/(1-cos(theta))
        bias = (1+j*2*pi)/sin(theta)
        assert total > bias
        local = np.eye(length)
        p = np.roll(local, 1, axis=1)
        q0[seg, seg] += (total+bias)/2*p + (total-bias)/2*p.T - total*local
        s[seg] = plane(length)[:, 0]
        r[seg] = (-1)**j*s[seg]
    change = np.outer(x, r)+np.outer(s, y)
    assert np.linalg.norm(change@change) < 1e-13
    q = (eye+0.001*change) @ q0 @ (eye-0.001*change)
    valid(q)
    with mp.workdps(40):
        sampled = mp.expm(mp.matrix(q.tolist()))
        equilibrium = mp.expm(mp.matrix(qeq.tolist()))
        for i in range(1, 10):
            assert mp.norm((sampled**i)[:2, :2]-(equilibrium**i)[:2, :2]) < mp.mpf("2e-14")
        moments = (mp.eye(n)-mp.matrix(q.tolist()))**-1
        one, two = moments[:2, :2], (moments**2)[:2, :2]
        diff = mp.fsum(one*two-two*one)/n
        assert abs(diff) > mp.mpf("1e-14")
        print("BS10: nonconjugate collision, exponential-clock difference", mp.nstr(diff, 9))


def check_mixture():
    with mp.workdps(60):
        rate = 32768
        rho = mp.mpf(1024)
        z = (rate-1)/(rho*(1-mp.j*mp.sqrt(3))/2-1)-1
        assert abs((1+z)**-3 + rate**2*(rate+z)**-3) < mp.mpf("1e-58")
        theta = 2*mp.pi/7
        total = (z.real-1)/(1-mp.cos(theta))
        bias = z.imag/mp.sin(theta)
        assert total > bias > 0
        n = 14
        eye = mp.eye(n)
        q0 = mp.ones(n)/n-eye
        perturb = mp.zeros(n)
        for start in (0, 7):
            for i in range(7):
                q0[start+i, start+i] -= total
                q0[start+i, start+(i+1)%7] += (total+bias)/2
                q0[start+i, start+(i-1)%7] += (total-bias)/2
        for i, j in product(range(7), repeat=2):
            perturb[i, 7+j] = mp.mpf(2)/7*mp.cos(theta*(i-j))
        q = q0+perturb/10
        assert mp.norm(q*mp.ones(n, 1))+mp.norm(q.T*mp.ones(n, 1)) < mp.mpf("1e-55")
        assert min(q[i, j] for i, j in product(range(n), repeat=2) if i != j) > 0
        assert mp.norm(q0*perturb-perturb*q0) < mp.mpf("1e-55")
        assert mp.norm(perturb*perturb) == 0

        def clock(mat, speed):
            return (eye-mat/speed)**-2

        def block(k):
            marks = [0, 7, 8]
            return mp.matrix([[k[i, j] for j in marks] for i in marks])

        def contrast(a, b):
            return mp.fsum(block(a)*block(b)-block(b)*block(a))/n

        k1, k2 = clock(q, 1), clock(q, rate)
        mixed = (k1+k2)/2
        original = (clock(q0, 1)+clock(q0, rate))/2
        assert mp.norm(mixed-original) < mp.mpf("1e-55")
        for name, diff in [
            ("deterministic", contrast(mp.expm(q/100), mp.expm(q/25))),
            ("rate 1", contrast(k1, k1**2)),
            ("rate 32768", contrast(k2, k2**2)),
        ]:
            assert abs(diff) > mp.mpf("1e-30")
            print("BS14:", name, "three-mark difference", mp.nstr(diff, 8))
        assert abs(contrast(mixed, mixed**2)) < mp.mpf("1e-55")
        print("BS14: full mixed transition agrees with baseline within 1e-55")


if __name__ == "__main__":
    check_separated_clocks()
    for shape in (3, 4, 5, 6, 10):
        gamma_witness(shape)
    check_mixture()
