# A 30-milestone map of quantum context reuse

The first ten milestones build one experiment from individual signs, gates and draws. The next twenty reconstruct the compression, the two memory lower bounds and the learning result. Begin with the [worked bridge](bridge.md), or follow the [science index](../science/README.md) directly to a proof. The common educational anchor is John Watrous’s [The Theory of Quantum Information][anchor]. The communication and algorithm background also draws on Ronald de Wolf’s [lecture notes, version 5][dewolf].

## Background and preliminaries

### M01 · Which information survives until the question?

An encoder reads one sign per address and then loses access to its input. Identify every prompt-dependent register that enters the later decoding stage. A public coin independent of the prompt adds no such information. This defines the resource that every later comparison charges. [The experiment][context]

### M02 · How can four signs fit in two qubits for this task?

A register with four addresses holds four amplitudes whose squared magnitudes sum to one. Set each amplitude to half of its prompt sign. Explain why direct measurement yields a uniform label for every prompt and how a later operation can still use their relative signs. Builds on M01 by exhibiting an actual retained state. [Watrous §2.1][anchor] · [Four-sign example][bridge]

### M03 · What does the Walsh measurement do to a character?

A Walsh character assigns sign $`(-1)^{a\cdot i}`$ to address $`i`$. Applying one Hadamard per qubit adds the character amplitudes constructively at label $`a`$ and cancels them elsewhere. Use M02 to explain how a single measurement can return the hidden label exactly in this special case. [Watrous §2.3][anchor] · [Hadamard example in de Wolf §§1.4, 2.4.2][dewolf] · [Context readout][context]

### M04 · Where does the choice of question enter?

The late sign $`y_i`$ multiplies amplitude $`x_i/\sqrt{N}`$ at address $`i`$. Track that multiplication and then the Walsh transform from M03 to derive the output probabilities. Use the two explicit masks on the same four-sign input to identify which operation changes the law. [Worked masks][bridge] · [Model][context]

### M05 · What does it mean to simulate a sampler accurately?

The total variation distance between two output laws is the largest difference in probability they assign to the same event. Compare an event such as “label 00 appears” under two candidate laws from M04. Distinguish averaging this conditional error over inputs from comparing only the unconditional output histograms. [One-answer error criterion][short]

### M06 · When do accurate individual answers form an accurate batch?

Conditional on the prompt and question, independent draws have product law. Compare two repetitions of one fair bit with two independent fair bits. Both have uniform one-bit marginals, but their probabilities of agreement are one and one-half. This uses M05 to expose an error invisible to a one-position test. [Output audits][context]

### M07 · How can the size of a subspace save memory?

An input known to lie in a $`D`$-dimensional subspace can be represented exactly using the ceiling of $`\log_2 D`$ qubits and a fixed change of coordinates. Relate this count to M02. For repeated sign states the central problem becomes counting the directions the family can occupy. [Watrous §2.1][anchor] · [Three-copy example][bridge]

### M08 · How can classical information certify a quantum memory lower bound?

With no prior entanglement, any measurement of a $`b`$-qubit message yields at most $`b`$ bits of mutual information about the sender’s random choice. Join this fact to M01 and M05. A successful lower bound must identify a random property that approximate outputs actually reveal. [Accessible information in de Wolf §15.2][dewolf] · [List information][converse]

### M09 · How does a finite field encode a question in one word?

A field of size $`2^n`$ represents each element using $`n`$ bits. The trace pairing of two elements produces one bit, and hence a sign. Use the field-of-eight calculation to compare the dot-product characters from M03 with trace characters; a public relabeling connects them. [Cubic readout][short] · [Worked field arithmetic][bridge]

### M10 · Which experiments can be compared across this memory boundary?

Put M01–M09 together. Specify the encoder’s input, time of query disclosure, permitted rereads, shared rule, requested number of draws, and accuracy measured on those draws. Explain how sending the cache to a second party implements this experiment, and why sending a short query back would change it. [Communication in de Wolf §§16.1–16.2][dewolf] · [Resource model][context] · [Short-query model][short]

## Narrative and innovation

### M11 · How does a single scan prepare the quantum context?

Initialize the address register uniformly. During the scan apply a sign change at the current address exactly when its input sign is negative. M02–M04 give the state after each step and show why the late mask and Walsh measurement produce one exact draw. Count the original $`N`$ classical sign reads. [Encoder][context]

### M12 · How many directions do independent copies occupy?

Prepare $`K`$ copies from the same known classical input. Every interchange of copies fixes this state. Count nonnegative occupancy vectors summing to $`K`$ to obtain the symmetric-subspace dimension. Apply M07 and compare with saving all $`N`$ prompt signs when $`K`$ is large. [Compression upper bound][context]

### M13 · What do binary signs let us discard from a tuple?

For a tuple of addresses the accumulated phase is a product of signs. Even occurrences cancel. Use M11–M12 to identify the allowed sets of odd multiplicities and explain the $`64`$ directions for three copies at $`N=8`$. The grouped vector lengths still depend on the multiplicities. Repeat with two physically supplied copies and obtain 29 labels. A two-site sign-weighted average keeps matrix entries whose labels differ by that pair. Use this to explain why the late matching in early readout controls which coherences matter. [Parity encoding][context] · [Six-qubit example][bridge] · [Watrous §§2.3, 3.1][anchor] · [Timed readout][timed]

### M14 · How is one exact token extracted without spoiling later draws?

Split tuples from M13 according to their final address. The ratio of the shorter and longer tuple counts gives each squared isometry coefficient. Show that distinct parity sets have disjoint images and that the extracted address factors from the residual compressed state. This is the step that proves independence. [Extraction isometry][context]

### M15 · Why do dense readouts admit hard prompts?

For a chosen hidden set $`S`$ of output labels, the converse chooses input signs that make many rows in $`S`$ interfere constructively. Explain why a lower bound on the total absolute amplitude over $`S`$ yields a subset with substantial probability mass and individual probabilities of order $`1/|S|`$. This constructs the random property required in M08. [Packing into a dense mixer][converse]

### M16 · How informative is a partly correct list?

Choose the hidden set from M15 uniformly among sets of fixed size. Under independence, a short list is unlikely to intersect a constant fraction of it. Compare this baseline to the observed overlap to obtain a mutual information lower bound. M08 then limits every prompt encoding, including ones unrelated to M11. [List information][converse]

### M17 · Where does the full-batch memory law stop growing?

Combine M12–M16 to explain the order $`K\log_2(1+N/K)`$ for small worst-case joint error. Work out its order at $`K=1`$, $`K=\sqrt N`$ and $`K=N`$. A fixed late mask suffices for the quantum converse, while classical hardness for unrestricted masks uses a mask disclosed late. [Matching memory bounds][context] · [Converse][converse]

### M18 · Why can a small pool pass every pairwise test?

Use M06 to condition on whether two independently selected pool indices match. Compute the excess probability of equal outputs and the resulting pairwise total variation distance for the uniform four-label example. Distinguish accidental equal labels among genuine samples from selecting the same pool entry twice. [Worked pair law][bridge]

### M19 · What does an audit of more positions detect?

Among $`r`$ sampled pool indices there are $`r(r-1)/2`$ pairs that might collide. Use M18 to upper-bound the error seen by a fixed set of $`r`$ positions. For the converse, relate the complementary event of few repeated moderate labels to the size of the recovered list from M16. [Audit upper bound][context] · [Audit converse][converse]

### M20 · How do audit order and precision jointly set the quantum cost?

Use M17–M19 to replace $`K`$ in the memory law by the effective count $`\min\{K,r(r-1)/\varepsilon\}`$ for $`2\le r\le K`$ and sufficiently small positive tolerance. Explain exact audits by taking the effective count to be $`K`$. A one-position audit instead permits repeating the same genuine draw indefinitely. [Audit hierarchy][converse]

### M21 · How does a short query specify all address phases?

Map $`q`$ to $`\beta=Lq`$, pair $`\beta`$ with the public key $`i^3`$ via the trace, and use the resulting bit for a sign change. Identify the single cubic query word and the nonzero coefficients allowed at a nonzero query. This combines M04, M09 and M11 into an algebraic query family. [Learned readout][short]

### M22 · Which quantum operations does the short readout require?

Squaring in characteristic two is binary linear. Multiplying the result by $`i`$ makes the traced cubic at most quadratic in the address bits. Explain the resulting $`Z`$ and controlled-$`Z`$ phases followed by Hadamards. Compare this post-query circuit to the general sign loading of M11. [Circuit costs][short]

### M23 · What does a single ordinary calibration token reveal?

For odd $`n`$ and a flat prompt, the nonzero coefficient $`\beta`$ yields tokens on the affine hyperplane $`\mathrm{Tr}(ju)=1`$ with $`\beta u^3=1`$. Use M09 and M21 to verify how the field-of-eight labels 001, 011, 101 determine the hyperplane normal. [Calibration proof][learn] · [Worked trace equations][bridge]

### M24 · Why do basis queries determine unseen questions?

Each basis query from M23 identifies one column of $`L`$ after the observed labels span the dual space. Derive the chance of gaining rank from the fraction of hyperplane labels already in the span. Explain both the expected $`n^2+O(n)`$ tokens and the linear extension to fresh queries. [Designed flat calibration][learn]

### M25 · What can be learned when both prompts and questions are random?

For two different coefficients, a balanced relative phase mask splits the random signs into two equal groups. Their independent sums give a constant separation between model laws. Use this separation for likelihood testing and the information per sample for a converse. Compare passive exhaustive search with the fast Walsh calculation for prescribed basis queries. [Random-context learning][learn]

### M26 · How much information describes a rule that changes each episode?

Restrict M21 to multiplication by one nonzero field element. M24–M25 now recover the fresh scalar using order $`n`$ demonstration tokens at fixed confidence. Explain why it costs $`n`$ additional classical bits to retain that scalar across a fresh prompt, and which resources a shared, fixed map avoids. [Episode-specific multiplier][learn]

### M27 · How does an average-case lower bound handle an arbitrary classical cache?

Fix the random coins. Each possible cache message then supplies one output table across all short queries. For the cubic family, the paired fourth-moment calculation bounds the largest eigenvalue of the table’s averaged measurement matrix. Use M05, M10 and M21 to explain how a bounded score and a union bound over messages yield the one-answer lower bound of order $`\sqrt{N}`$ bits. [Moment and score proofs][short]

### M28 · Why does the worst-case repeated-answer theorem survive short queries?

The zero query of M21 yields the all-positive mask. M15–M17 already proved the quantum converse with this mask fixed. Explain why the quantum lower bound transfers to a worst-case short-query experiment, whereas this single mask has no similar implication for a classical bound averaged over queries. [Short-query experiment][short] · [Hidden-set proof][converse]

### M29 · How much classical memory does a batch of short-query answers force?

Track distinct reported labels for the same query. A bounded score prevents a decoder from earning repeated credit for one favorable label. Compare the ideal score with that of a classical message and use M27’s row-spread estimate at batch size $`K`$. For independent uniform prompts and queries with mean conditional joint TV error at most $`1/64`$, this yields $`\Omega(\sqrt{N\min\{K,N\}})`$ retained classical bits. [Repeated short-query proof][batch]

### M30 · When does the memory advantage persist, and where does it end?

Combine M17, M22, M26 and M29. For $`K=o(N)`$ the exact quantum encoding costs asymptotically less than the classical lower bound. At $`K`$ proportional to $`N`$, the repeated-query converses force linear memory in both models. State which quantities are known only between upper and lower bounds at intermediate $`K`$, why a persistent prompt would change the comparison, and where input scanning, training and generating an answer enter the resource account. [Repeated short queries][batch] · [Scientific synthesis][science]

[anchor]: https://johnwatrous.com/wp-content/uploads/TQI.pdf
[dewolf]: https://arxiv.org/abs/1907.09415v5
[timed]: ../science/timed-readout.md
[context]: ../science/context-reuse.md
[converse]: ../science/reuse-converse.md
[short]: ../science/learned-queries.md
[learn]: ../science/query-learning.md
[batch]: ../science/repeated-short-query.md
[science]: ../science/README.md
[bridge]: bridge.md
