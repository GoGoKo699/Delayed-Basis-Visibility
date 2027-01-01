# How many quantum levels improve every delayed basis measurement?

Encode one arbitrary d-dimensional state before learning a requested orthonormal basis. Each classical branch of the encoder retains at most m quantum levels, 1≤m≤d. Allow unlimited classical records, including continuous data, and no other retained quantum systems. For every basis (eᵢ), the decoder must simulate exactly the effects

```math
E_i=\eta\left[v|e_i\rangle\langle e_i|+(1-v)I/d\right],\qquad E_{\emptyset}=(1-\eta)I.
```

The no-click outcome is counted and its probability is input independent. Write x=v+(1−v)/d for the conditional probability of correctly labeling a basis state. Maximize v. Take η=d^(−β), β≥0 fixed and L=log d, with natural logarithms. The optimal x satisfies the following laws.

* If m/L→α in [0,∞), then dx/L→z. For α=0 take z=1+β. For α>0, z is the unique value above α solving z−α−α log(z/α)=1+β.
* If m/L→∞, then dx/m→1.
* At each fixed m the more precise formula is dx=(1+β)L+(m−1) log L+O_(m,β)(1).

Thus to improve the leading visibility by a fixed factor over classical records, the retained dimension must reach order log d. Even one fixed qubit gives an unbounded additive gain of log log d in the score dx. The conclusion concerns measurement simulation. It does not claim recovery of the original state or finite encoding cost for the classical data.

## Converse for arbitrary encoders

Refine the encoding into single Kraus operators K from d to m levels, with their labels made available. Let P project onto the support of K†K. Every conclusive branch effect Fᵢ=K†Aᵢ K obeys

```math
\langle e_i|F_i|e_i\rangle\le\|Pe_i\|^2\mathrm{Tr}(F_i),\qquad\sum_i\mathrm{Tr}(F_i)\le\mathrm{Tr}(K^\dagger K).
```

Average over a Haar basis. Its maximal projection onto any support of rank at most m is stochastically bounded by the largest diagonal Y of a Haar rank-m projection. Integrating over branches, using the target trace dη and encoder trace d, gives for every t

```math
d x\le t+\frac{\mathbb E[(dY-t)_+]}{\eta}.
```

No independence of different diagonal entries is needed. Marginally d||P eᵢ||² at rank m is d times the ratio of a Gamma(m,1) sum of exponentials to a Gamma(d,1) sum including it. For ε=L/√d the probability that the denominator drops below d(1−ε) is at most exp(−L²/2) by the exponential Chernoff bound. A union bound, and dY≤d, give

```math
\mathbb E[(dY-t)_+]\le\frac{d\,\mathbb E[(R-(1-\varepsilon)t)_+]}{1-\varepsilon}+d^2 e^{-L^2/2},
```

where R has the Gamma(m,1) law and t≥0.

For m/L→α finite and y>α,

```math
\Pr(R\ge yL)=\exp\!\left(-[y-\alpha-\alpha\log(y/\alpha)+o(1)]L\right),
```

with bracket y+o(1) if α=0. Chernoff minimization gives the upper estimate. Integrating the gamma density on [yL,yL+1] and applying Stirling gives the lower estimate. Beyond this threshold the density's log derivative (m−1)/r−1 stays below a negative constant, bounding the expected excess by a constant times its tail. Choose t=yL with y>z for the converse. For m/L→∞ choose t=(1+δ)m for any fixed δ>0. The tail is exponentially small in m by the same bounds. For fixed m choose t=(1+β)L+(m−1) log L. The exact tail exp(−t) Σ_(j=0)^(m−1)t^j/j! and εt=o(1) give an O(1) remainder.

## A memory at the transition

Set β=0 and let m/log d approach one. The coefficient solves z−log z=2 with z greater than one, giving z about 3.14619. The corresponding purely classical coefficient is one. This ratio concerns large dimension and the leading score.

Continue with [a gaussian instrument for choices made after storage](decoder.md).

[Overview](../README.md) · [Model and theorem](result.md) · [A Gaussian instrument for choices made after storage](decoder.md) · [Sources](../references/README.md)
