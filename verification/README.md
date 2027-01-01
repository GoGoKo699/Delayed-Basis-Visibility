# Finite checks

Use Python 3.10 or later and NumPy. From the repository root run

```bash
python3 verification/check.py
```

The expected result is

```text
48 Gaussian branches passed normalization, frame lower bound and support upper bound. Equal weights without whitening rejected.
The full three-label signed permutation average is isotropic and preserves the basis score.
```

For 48 seeded complex Gaussian branches, the script checks the effective measurement, its support bound and its normalized-frame guarantee. Equal weights without frame normalization are rejected in all tested dimensions above one. The [mathematical argument](../science/result.md) supplies the general guarantee. These examples test finite identities and implementation assumptions.

[Overview](../README.md) · [Source code](check.py) · [Second part of the proof](../science/decoder.md)
