# Quantum context reuse

A simulator reads a prompt, keeps a memory, and later receives a question. Its answer is a sample from a distribution. What does it cost to answer that question independently many times, and can the choice of question itself be learned from sampled answers?

| Scientific question | Where to read the answer |
| --- | --- |
| What crosses the memory boundary, and how does the number of requested draws change its size? | [Model, exact encoder and audit order](context-reuse.md) |
| Why does every quantum encoder pay the stated cost, even with arbitrary computation? | [Hidden sets, short lists and the converse](reuse-converse.md) |
| Can an ordinary short question select the readout, and how does classical memory compare for one token? | [Cubic readout, circuit and classical lower bound](learned-queries.md) |
| How do ordinary output tokens teach the query map or a fresh rule for a single episode? | [Calibration, passive learning and sample complexity](query-learning.md) |
| For how many independent answers does a learned short question retain a memory advantage? | [The classical batch bound and the sublinear crossover](repeated-short-query.md) |

The full-batch guarantee controls the joint law of all the reported answers. At a fixed small constant error, the quantum memory grows from logarithmic for one answer to linear in the prompt length when the requested batch is that large. Pairwise tests at fixed error have a different consequence. A decoder can draw a finite pool of genuine samples and reuse its members indefinitely. The proof extends the resulting distinction to every audit order.

The learned readout starts from classical signs and finishes with classical tokens. Both the quantum and classical models read the explicit prompt. The quantum advantage concerns retained information between the prompt and the question. Training cost, general-language quality, post-query workspace and execution time are distinct quantities. [Resource accounts](learned-queries.md)

## Timed readout from supplied copies

The odd-multiplicity representation has a second use when the source supplies two specimens and a leading endpoint bit must be announced before matching is known. The signed parity moments give exact visibility bounds and receivers under a retained coherent dimension limit. [From parity labels to early readout](timed-readout.md)

## Reproducing the finite experiments

From the repository root, run the following with Python 3.10 or later and NumPy installed.

```sh
python verification/vision_verify.py
python verification/shortq_verify.py
python verification/check_short_query_batches.py
```

The first script checks parity-subspace dimensions, exact extraction on small sign vectors, overlap for hidden sets, a complex Fourier example and rational pairwise-TV identities. For eight signs it finds 29 labels with two copies and 64 with three. It also verifies all sixteen signed edge moments for the supplied-copy example. For weights proportional to $`(1,2,5)`$ and four pool entries the pairwise distance is exactly $`17/128`$. [Context verifier](../verification/vision_verify.py)

The second script checks the trace pairing, Gold spectrum and all pair syndromes in dimensions $`n=3,5,7`$. It reconstructs a fresh map from ordinary tokens at basis queries and checks every held-out query composition with a fresh sign prompt. For $`n=7`$ the seeded calibration uses 58 tokens and verifies 120 held-out questions. The passive recovery order and the asymptotic lower bounds follow from the proofs. [Short-query verifier](../verification/shortq_verify.py)

At field size eight the third script exhausts the prompts and questions for the distinct-output score, then checks the fourth-moment and spectral estimates on 100 seeded integer vectors. [Batch verifier](../verification/check_short_query_batches.py) · [Distributional proof](repeated-short-query.md)

## The closest prior results

Montanaro established the one-output separation for distributed Fourier sampling with an unrestricted late mask. Gilboa, Jain and McClean already showed how quantum communication can be consumed and obtained an order-$`K\log(N/K)`$ lower bound for multiple linear-regression samples from an amplitude-encoded input. Their hard construction uses different block projections. Here a single common readout of a binary sign prompt supports every requested answer, the memory law extends through saturation, and the lower bound distinguishes how many outputs an audit can inspect together. [Montanaro](https://doi.org/10.22331/q-2019-06-28-154) · [Gilboa, Jain and McClean, Lemma 21](https://doi.org/10.4230/LIPIcs.APPROX/RANDOM.2025.39)

Voronova studies consumption and replenishment when Hidden Matching requests and repeated input data arrive in a stream. In sample amplification the algorithm receives iid draws from an unknown distribution. Our encoder instead reads the classical sign description before the late question is known. Learning a query map adds another resource account to the original context-reuse question. [Voronova](https://arxiv.org/abs/2610.06727) · [Axelrod, Garg, Sharan and Valiant](https://proceedings.mlr.press/v119/axelrod20a.html) · [Related sequence-learning and finite-field results](learned-queries.md#relation-to-earlier-work)
