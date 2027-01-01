# Learning guide

## Source bridge

[John Watrous, The Theory of Quantum Information, Cambridge University Press (2018), Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf)

Sections 2.2 and 2.3 describe channels and measurements. Combine one branch operator K with a later effect A to get the input effect K†AK. The memory bound limits its support. Our construction integrates those branch operators against a Gaussian reference measure.

The first 12 milestones develop the background needed to answer “Which statistic governs the difficulty of a delayed basis?” The last 18 connect the mechanism and its limits to the question “What quantum dimension yields a leading improvement?”

## Background

| Step and dependency | Question | Understanding target and source |
|---|---|---|
| M01 · start | What is the delayed choice? | An unknown state must be compressed before a complete measurement basis is specified. [Model](../science/result.md) |
| M02 · M01 | What survives an encoder branch? | A quantum register of at most m levels and a classical record can feed the later measurement. [Source](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) |
| M03 · M02 | How do measurements pull back to the input? | Compose a decoder effect with the branch operator and its adjoint. [Source](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) |
| M04 · M03 | What condition makes the encoder physical? | The integrated squared branch operators must sum to the input identity. [Source](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) |
| M05 · M04 | How is a missed event recorded? | Use an explicit scalar no-click effect to enforce input-independent efficiency. [Model](../science/result.md) |
| M06 · M05 | What does visibility change? | White noise spreads some of the probability equally among all d labels. [Model](../science/result.md) |
| M07 · M06 | Why introduce a conditional basis score? | For an exact white-noise effect the probability on its own basis state determines visibility. [Model](../science/result.md) |
| M08 · M07 | How can the amount of memory limit an effect? | Its support lies in a subspace whose rank is no greater than the memory dimension. [Model](../science/result.md) |
| M09 · M08 | What makes a random orientation useful? | The exact detector must work on every basis and hence on a uniformly rotated basis. [Model](../science/result.md) |
| M10 · M09 | How are random projection lengths distributed? | Represent a uniform unit vector as a normalized complex Gaussian and sum squared coordinates. [Model](../science/result.md) |
| M11 · M10 | What is known with purely classical storage? | Compare the compatibility frontier with the variational characterization for arbitrary dimensions. [Context](../references/README.md) |
| M12 · M11 | Which statistic governs the difficulty of a delayed basis? | A branch can concentrate correct weight only where a basis vector has large projection onto its support. [Model](../science/result.md) |

## Research argument

| Step and dependency | Question | Understanding target and source |
|---|---|---|
| M13 · M12 | How does the converse preserve the click budget? | Charge ordinary contributions to the total conclusive trace and unusually large ones to the full encoder trace. [Model](../science/result.md) |
| M14 · M13 | Why are diagonal correlations harmless? | Use a union bound for the largest diagonal without assuming independent projection lengths. [Model](../science/result.md) |
| M15 · M14 | What controls the denominator of each ratio? | A gamma lower-tail estimate keeps total squared length near d except on negligible events. [Model](../science/result.md) |
| M16 · M15 | How does the critical equation arise? | Balance the gamma tail with d candidate columns and the reciprocal click budget. [Model](../science/result.md) |
| M17 · M16 | Why is a fixed memory different? | The final polynomial factor of an integer-shape gamma tail contributes a log log d correction. [Model](../science/result.md) |
| M18 · M17 | How can an average score reproduce exact effects? | Randomize phases and permutations of the requested basis, then restore the reported label. [Proof](../science/decoder.md) |
| M19 · M18 | What is the Gaussian instrument? | Integrate matrix branches with the normalization fixed by their second moment. [Proof](../science/decoder.md) |
| M20 · M19 | Which probability law describes the observed matrix? | The trace of the unnormalized branch output reweights the Gaussian integration measure. [Proof](../science/decoder.md) |
| M21 · M20 | How are potential labels selected? | Choose columns with unusually large squared norms while retaining independent uniform directions. [Proof](../science/decoder.md) |
| M22 · M21 | Why must the selected effects be normalized? | Their directional projectors usually fail to sum to a scalar identity in a particular branch. [Check](../verification/README.md) |
| M23 · M22 | How does a random frame deliver the leading score? | Bound its rescaled Frobenius deviation and use the top eigenvalue in the response inequality. [Proof](../science/decoder.md) |
| M24 · M23 | Why can a bounded prefix suffice at fixed m? | A finite set of directional projectors can surround the maximally mixed state in its affine space. [Proof](../science/decoder.md) |
| M25 · M24 | How does a random stopping length affect the score? | An exponential tail for the needed directions and a binomial bound on long columns give only bounded loss. [Proof](../science/decoder.md) |
| M26 · M25 | When is keeping only one label useful? | For rare clicks the longest column can supply the full conclusive response on selected branches. [Proof](../science/decoder.md) |
| M27 · M26 | What controls total accepted weight? | A uniform bound on the empirical covariance limits the trace response in every direction. [Proof](../science/decoder.md) |
| M28 · M27 | How is a prescribed efficiency enforced? | Discard an input-independent fraction of conclusive reports after symmetrization. [Proof](../science/decoder.md) |
| M29 · M28 | Why do large memories need a different scheme? | A random projected basis already reaches the leading score when m dominates log d. [Proof](../science/decoder.md) |
| M30 · M29 | What quantum dimension yields a leading improvement? | Compare sublogarithmic memory, proportional growth and the large-memory projection regime. [Model](../science/result.md) |

[Overview](../README.md) · [Scientific context](../references/README.md)
