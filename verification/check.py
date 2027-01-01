"""Finite checks for Delayed Basis Visibility. Run with assertions enabled."""

if not __debug__:
    raise RuntimeError("Enable Python assertions to run these checks.")

import numpy as np, math
rng = np.random.default_rng(87)
for d, m in [(12, 2), (31, 3), (55, 5), (18, 1)]:
    for repeat in range(12):
        G = (rng.normal(size=(m, d)) + 1j * rng.normal(size=(m, d))) / math.sqrt(2)
        S = np.argsort(-np.linalg.norm(G, axis=0))[:2 * m]
        U = G[:, S] / np.linalg.norm(G[:, S], axis=0)
        w, V = np.linalg.eigh(U @ U.conj().T)
        A = V / np.sqrt(w) @ V.conj().T @ U
        assert np.linalg.norm(A @ A.conj().T - np.eye(m)) < 1e-10
        K = G / math.sqrt(m)
        E = K.conj().T @ A
        D = abs(E) ** 2
        assert abs(D.sum() - np.linalg.norm(K) ** 2) < 1e-10
        correct = D[S, range(2 * m)].sum()
        P = G.conj().T @ np.linalg.solve(G @ G.conj().T, G)
        assert correct <= np.diag(P).real.max() * D.sum() + 1e-09
        assert correct + 1e-10 >= 2 * np.linalg.norm(G[:, S], axis=0).min() ** 2 / w[-1]
        if m > 1:
            assert np.linalg.norm(U @ U.conj().T / 2 - np.eye(m)) > 0.001
print('48 Gaussian branches passed normalization, frame lower bound and support upper bound. Equal weights without whitening rejected.')

# Check exact permutation and sign symmetrization for a small detector.
import itertools
d=3
m=2
g=np.array([[1,1j,.4],[.25,.8j,1]],dtype=complex)
a=[np.diag([.7,0]),np.diag([0,.2]),np.diag([.1,.2])]
raw=[g.conj().T@x@g for x in a]
output=np.zeros((d,d,d),dtype=complex)
for p in itertools.permutations(range(d)):
    for s in itertools.product((-1,1),repeat=d):
        u=np.eye(d)[:,p]@np.diag(s)
        for i in range(d):
            output[p[i]]+=u@raw[i]@u.conj().T/48
assert np.allclose(output.sum(axis=0),np.eye(d)*np.trace(sum(raw))/d)
score=sum(raw[k][k,k] for k in range(d))/d
for i in range(d):
    assert np.allclose(output[i][i,i],score)
    assert np.allclose(output[i],np.diag(np.diag(output[i])))
    assert np.isclose(output[i][(i+1)%d,(i+1)%d],output[i][(i+2)%d,(i+2)%d])
print("The full three-label signed permutation average is isotropic and preserves the basis score.")
