# Parity compression with supplied states and an early announcement

The odd-multiplicity representation also applies when the receiver is given physical copies of a sign state. This application changes the task and the resources. The context-reuse encoder reads a classical prompt and can prepare a compressed cache for independent draws. The early-readout receiver starts with exactly two copies, announces part of one output before the query, and pays for the largest retained coherent dimension across that announcement. Classical flags are free. [Context model](context-reuse.md) · [Early Quantum Readout proof and certificates](https://github.com/GoGoKo699/Early-Quantum-Readout/blob/main/science/two-copy-readout.md)

## From two input registers to 29 labels

Number the four left sites 0 through 3 and the four right sites 4 through 7. One supplied copy is the state $`8^{-1/2}\sum_k s_k|k\rangle`$, where each sign $`s_k`$ belongs to the private preparation. An ordered pair of addresses contributes the product of its two signs.

- The eight repeated-address tuples all have sign one. Their normalized sum gives the empty parity label, with probability $`1/8`$.
- The two orders of each distinct pair have the same sign. Their symmetric sum gives one label for that pair, with probability $`1/32`$.

Thus the two-copy span has one empty label and 28 pair labels. The orthogonal change of coordinates acts directly on the supplied register. It requires neither access to the preparation's signs nor another specimen. Write $`a_A`$ for the positive square root of the label probability and $`s_A=\prod_{k\in A}s_k`$. For target relative sign $`s_e`$ on a left/right edge $`e`$, averaging the input density matrix after multiplication by $`s_e`$ gives the signed moment

```math
M_e[A,B]=a_Aa_B\,\mathbf 1\{A\mathbin{\triangle}B=e\}.
```

Indeed, the average of $`s_es_As_B`$ over independent fair site signs is one if the three label sets have empty symmetric difference and zero otherwise. For any edge $`e=\{i,j\}`$, this leaves seven links. The empty label links to $`e`$, and each of the six remaining sites $`k`$ supplies a link between $`\{i,k\}`$ and $`\{j,k\}`$. The local verifier checks all sixteen left/right edge moments by integer enumeration. [Parity compression](context-reuse.md#a-single-pass-and-an-exact-retrieval-map) · [Local verification](../verification/README.md)

## What the retained dimension controls

Before the query the receiver announces the leading bit of the left endpoint. The query then pairs all left and right addresses by an XOR shift or a field-affine permutation over $`\mathbb F_4`$. The final output contains one left address consistent with the announcement and a predicted relative sign. Its endpoint must be exactly uniform for each input and query. All trials are included, and the receiver has no further access to the source.

Let $`D`$ be the largest coherent dimension of any retained classical branch. Visibility $`V`$ is twice the probability of a correct sign minus one. Exact endpoint uniformity makes the joint TV error equal to the sign error, $`(1-V)/2`$. The visibility threshold at TV 0.06 is $`0.88`$.

| Announcement and query | Unrestricted visibility | One-level visibility | Certified receiver at TV 0.06 |
| --- | ---: | ---: | --- |
| Leading bit, XOR shift | 0.893027424 | At least 0.732376 and at most 0.758878125 | $`D=10`$, TV below 0.057817 |
| Leading bit, field affine | 0.893027424 | At most 0.7226 | $`D=13`$, TV below 0.058723 |
| Entire left endpoint, either family | $`\sqrt{31}/8`$ | Attains the unrestricted score | Classical flags attain the ceiling for this control |

The signed moments determine which label pairs an early instrument must preserve for each late measurement. The exact XOR converse bounds visibility below 0.879 for all $`D\le3`$, including arbitrary classical flags. Field-affine queries contain all XOR shifts, so that converse applies in both cases. Consequently the smallest dimension at TV 0.06 lies in the interval from 4 to 10 for XOR and from 4 to 13 for field affine. The exact minima are open. With one retained level, the explicit XOR receiver already exceeds the affine upper bound.

Parity coordinates identify the relevant input span in both experiments. The batch-sampling law further uses classical sign access and repeated extraction. The finite early-readout result further uses the query's signed moments, the announcement and the branch dimension. Early Quantum Readout gives the rank-sensitive converse, rational receiver matrices and their exact checks. [Full theorem](https://github.com/GoGoKo699/Early-Quantum-Readout/blob/main/science/two-copy-readout.md) · [Exact finite checks](https://github.com/GoGoKo699/Early-Quantum-Readout/blob/main/verification/README.md)
