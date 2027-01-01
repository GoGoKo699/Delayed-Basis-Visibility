# A Gaussian instrument for choices made after storage

[Overview](../README.md) · [Model and theorem](result.md) · [A Gaussian instrument for choices made after storage](decoder.md) · [Sources](../references/README.md)

## Turning a score into exact effects

A decoder can be symmetrized at the requested basis by randomly permuting its labels and rephasing its vectors, undoing the permutation in the report. The constructions below have a right-unitarily invariant instrument, and the decoder is a rule on the matrix of columns in the requested basis. Thus rephasing and permuting columns averages the integrated effects by the corresponding conjugations and relabeling. The no-click effect becomes scalar. Each click effect becomes diagonal with one distinguished entry and all remaining entries equal. All labels have the same trace. This realizes the exact required form for every basis with the score obtained from basis inputs. Uniformly discarding clicks can reduce efficiency without changing x.

Use the continuous instrument with Kraus density K=G/√m against the probability law of an m by d standard complex Gaussian matrix G. This is a valid instrument because E G†G=mI. The realized matrix is recorded. Its outcome law on an input ρ is weighted by Tr(KρK†), so the decoder does not assume that the realized matrix has an input-independent distribution. In any requested basis the integration measure still gives independent columns g_i=√Rᵢ uᵢ, with independent gamma lengths squared and independent uniform unit vectors. For decoder effects Aᵢ let Q=Σ Aᵢ≤I. Before optional thinning the integrated efficiency and correct score obey

```math
\eta'=\frac{\mathbb E\,\mathrm{Tr}(QGG^\dagger)}{md},\qquad d\eta'x=\frac1m\mathbb E\sum_i R_i\langle u_i|A_i|u_i\rangle.
```

## No discarded trials

Suppose β=0 and α is finite. Pick k=ceil(L^5) largest columns by Rᵢ, for large d. For any y strictly between α and z the number above yL is binomial of mean growing as a positive power of d. Thus all selected columns exceed yL with probability tending to one. Their directions remain independent and uniform. For S=Σ_selected |uᵢ⟩⟨uᵢ| set Aᵢ=S⁻¹ᐟ²|uᵢ⟩⟨uᵢ|S⁻¹ᐟ² on the selected indices and zero elsewhere. Complete arbitrarily on a singular event of probability zero. Since E ||(m/k)S−I||_F²=m(m−1)/k, the largest eigenvalue is at most (1+o(1))k/m with high probability. Each selected direction has response at least 1/||S||. Hence dx≥(1−o(1))yL. Let y increase to z.

For fixed m improve this argument by using the shortest prefix of the descending list whose directional projectors contain I/m in their convex hull. Choose convex coefficients times m as the detector weights on those rays. Their sum is m and the score dx is at least the expected smallest selected length squared on successful prefixes, counting failure as zero for this lower bound. For m=1 a single ray suffices. For fixed larger m, I/m is interior to the convex hull of all pure states in the trace-one affine space. A small full-dimensional cross-polytope about I/m lies inside the state space. Decomposing its vertices spectrally supplies finitely many projectors whose convex hull contains an open neighborhood of I/m. This property persists under sufficiently small perturbations by the support function criterion. Each independent block of that finite number of random directions therefore has a fixed positive chance of success. The required prefix length J in an infinite direction sequence has an exponential tail, independent of lengths. Use an arbitrary decoder if J>d.

To check the additive constant, set t=L+(m−1)log L. For 0≤s≤t/2 the expected number of lengths above t−s is at least c_m exp(s) by the gamma tail. The expected-score loss below t is bounded by integrating the chance that this count is below J. Splitting at half the count's mean and using Chernoff plus the exponential tail of J bounds the integrand by C exp(−c exp(s)). For the remaining half use monotonicity at t/2. The integral is bounded uniformly, proving the fixed-m claim.

## Polynomially rare clicks

For β>0 and finite α choose y slightly below z but above α so that its gamma exponent lies strictly between 1 and 1+β. Mark the largest column if its squared length exceeds t=yL. Also require ||GG†/d−I||≤d^(−1/4). On marked matrices take the one click effect |uᵢ⟩⟨uᵢ| for the marked label and otherwise abstain. The covariance check fails with superpolynomially small probability. For any fixed unit vector the quadratic form is a normalized Gamma(d,1) sum, and a 1/4-net of the complex unit sphere has at most 9^(2m) elements by packing balls of radius 1/8. A Hermitian quadratic form on this net controls the operator norm within factor two by approximating a maximizing vector. Use the two-sided gamma Chernoff bound at half the tolerance. Independence of the column lengths implies that the marking probability before the covariance check is asymptotic to d Pr(R≥t), much larger than mη. Thus η'≥η and dx≥t/(1+d^(−1/4)) by the two score identities. Thin to the requested η. For fixed m instead take t=(1+β)L+(m−1) log L−C. A sufficiently large fixed C makes the marking probability exceed 2mη, proving the fixed-m refinement.

## Larger memories

For m≫L use a Haar rank-m projection and identify its range with the memory. The Kraus operator is the projection times √(d/m) in its range coordinates, integrated against Haar probability. Decode with the projected basis effects. They sum to identity on that range and x=(m+1)/(d+1) by the second moment of the beta projection length. Thin if necessary. Together with the converse this covers m all the way to d.

[Reproduction and finite checks](../verification/README.md)
