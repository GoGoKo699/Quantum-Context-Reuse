# Quantum Context Reuse

How many independent answers can a quantum model generate after it has read a prompt once? A prompt here is a list of signs. A question arrives after that list has been discarded. Each answer is a classical symbol drawn from a distribution determined by interference between the prompt and the question. Asking the same question again specifies a fresh draw from the same distribution.

With a **learned, logarithmic-length question**, a quantum cache uses asymptotically less memory than every classical cache for any sublinear number of independent answers. At a number of answers proportional to the prompt length, both need linear memory. This holds even when the prompt and question are independently uniform and all computation after the question arrives is free. The result concerns the memory retained across that boundary. The model reads the full prompt and uses a structured generative head with a specified output law. [Short-query batch theorem and proof](science/repeated-short-query.md)

## What is being counted?

Let $`N=2^n`$ be the number of prompt signs and $`K`$ the number of answers. For the short query, $`n`$ is odd. The learned invertible binary map is supplied to both decoders. All prompt-dependent information surviving until the question counts as memory. Shared randomness independent of the input is free. There is no prior entanglement.

| Question and accuracy requirement | Retained quantum memory | Retained classical memory |
|---|---|---|
| Any Walsh phase mask, one answer, small worst-case error | $`\Theta(\log N)`$ qubits | $`\Theta(N)`$ bits, by Montanaro |
| Any Walsh phase mask, all $`K`$ draws jointly, small worst-case error | $`\Theta(K\log_2(1+N/K))`$ qubits | $`\Theta(N)`$ bits |
| Learned cubic query, all $`K`$ draws jointly, mean conditional TV at most 1/64 | $`O(K\log_2(1+N/K))`$ qubits exactly and $`\Omega(\min(K,N))`$ necessary | $`\Omega(\sqrt{N\min(K,N)})`$ bits necessary and $`N`$ sufficient |

For example, when $`K=\sqrt N`$, the quantum construction uses order $`\sqrt N\log N`$ qubits while the short-query classical lower bound is of order $`N^{3/4}`$ bits. The exact intermediate classical cost remains open. Total variation (TV) is measured on the entire batch conditional on the prompt and question. [Model and unrestricted-mask laws](science/context-reuse.md) · [Classical and quantum converses for a short query](science/repeated-short-query.md)

## How the sampler works

The encoder scans the prompt once and writes each sign as a phase on an address register. The late query sets a second phase at each address. Hadamard gates mix their amplitudes, and a measurement emits one symbol. To answer repeatedly, the encoder can prepare a compressed state representing several copies. The decoder extracts one register at a time, leaving the remaining copies available. For a cubic query, the late quantum circuit uses only Clifford gates. General state preparation and exact compression have separate costs. [Encoding and extraction](science/context-reuse.md) · [Learned circuit and resource accounting](science/learned-queries.md)

Two distinctions matter when evaluating generated outputs.

- **Independence.** A model can sample independently 100 times, save those outputs, then make an arbitrarily long batch by resampling from that pool. Every pair of positions is within 1% TV of two independent draws. Testing whole batches changes the required memory. [Proof for tests of any order](science/reuse-converse.md)
- **Learning.** Calibration can recover the binary query map from ordinary sampled symbols. Flat prompts and basis questions take $`n^2+O(n)`$ symbols in expectation. With passive, independently uniform prompts and queries, the fixed-confidence sample complexity is $`\Theta(n^2)`$ and the stated algorithm searches over maps. [Training experiments and identifiability](science/query-learning.md)

## What changes when the source supplies copies?

With two physical copies over eight sites, the same parity coordinates give 29 labels. If one leading endpoint bit must be announced before an XOR or field-affine query, the unrestricted visibility is 0.893027424 for both families. At joint TV 0.06 the certified dimension bounds are 4–10 for XOR and 4–13 for affine. With one retained level, an XOR receiver already exceeds the affine upper bound. [Setup and comparison](science/timed-readout.md) · [Early Quantum Readout proof and exact verifiers](https://github.com/GoGoKo699/Early-Quantum-Readout/blob/main/science/two-copy-readout.md)

## Read and reproduce

- [Scientific account](science/README.md) — model, constructions, proofs and open bounds.
- [Worked introduction](learning/bridge.md) and [30 milestones](learning/milestones.md) — follow a four-sign prompt through interference and a finite-field example through calibration.
- [Verification](verification/README.md) — reproduce the extraction, calibration, collision and score checks in Python.
- [Related work and bibliography](references/README.md) — provenance of Fourier sampling, data consumption, Gold phases and learning comparisons.
- [Reader guide](llms.txt) — find the authoritative route for a specific question.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
