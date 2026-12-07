# Reproduce the finite checks

Run these commands from the repository root. The first two verifiers use NumPy. The batch-score verifier uses only the Python standard library. The recorded runs used Python 3.12.16 and NumPy 2.3.5.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r verification/requirements.txt
.venv/bin/python verification/vision_verify.py
.venv/bin/python verification/shortq_verify.py
.venv/bin/python verification/check_short_query_batches.py
```

| Program | What it checks | Selected output |
|---|---|---|
| `vision_verify.py` | Sign packing in Walsh and discrete Fourier bases, parity-sector dimensions, the extraction isometry and the residual state, and the distance between a recycled pair and two independent draws | Eight addresses and two copies produce 29 labels and sixteen exact signed edge moments. Three copies produce `span=64`. Recycling four samples from the law proportional to (1, 2, 5) gives `TV=17/128`. |
| `shortq_verify.py` | Finite-field Walsh spectra, pair syndromes, recovery of the query map from sampled labels and held-out queries | For field degree 3, the 28 mask pairs over all 256 inputs give mean TV 0.562500. At degree 7 the seeded calibration uses 58 tokens and verifies 120 held-out queries. |
| `check_short_query_batches.py` | The fourth moment on 100 seeded integer input vectors, the largest selectable overlaps at four list lengths, collision probabilities and deduplicated scores over every sign prompt and query in the eight-element field | Mean scores at batch lengths 1, 2, 3 and 8 are 11/4, 65/32, 10021/6144 and 7089193259/8589934592. The last line reads `All exact arithmetic checks passed.` |

The first two programs use fixed seeds for selected examples. The two-copy check enumerates all 256 private sign strings with integer arithmetic. It checks every signed moment on the 29-dimensional parity space against the symmetric-difference rule. The [Early Quantum Readout verifiers](https://github.com/GoGoKo699/Early-Quantum-Readout/blob/main/verification/README.md) check the dimension bounds and receiver matrices for that experiment. The third independently enumerates ordered pairs and compares their score with the exact occupancy formula for all 2,048 prompt/query pairs. These checks reproduce finite identities and illustration values. The asymptotic memory and sample bounds follow from the proofs in [the scientific account](../science/).
