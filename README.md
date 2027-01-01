# How many quantum levels improve every delayed basis measurement?

One d-level system arrives before the measurement basis is chosen. A quantum memory of order log d levels is needed to improve the leading visibility of every basis measurement by a fixed factor over classical records alone.

With m fixed memory levels and click probability d raised to minus β, for fixed β≥0, the optimal conditional probability x of correctly labeling a basis vector satisfies

```math
dx=(1+\beta)\log d+(m-1)\log\log d+O_{m,\beta}(1).
```

All logarithms are natural. A single retained qubit adds log log d to the score dx up to bounded terms. At m comparable to log d the gain changes the leading coefficient. The model charges quantum dimension and allows unlimited continuous classical records.

## How it works

The encoder records a Gaussian matrix and keeps the corresponding compressed state. When the basis arrives, the decoder selects unusually long columns and normalizes their directions to make a measurement. The resulting effects simulate white noise and a state-independent no-click probability for every input.

## Read and reproduce

- [Model and main result](science/result.md)
- [A Gaussian instrument for choices made after storage](science/decoder.md)
- [Learning guide and 30 milestones](learning/README.md) · [Scientific context](references/README.md)
- [Verification guide](verification/README.md) · [Reader map](llms.txt)

Run `python3 verification/check.py` from the repository root with Python 3.10 or later and NumPy.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
