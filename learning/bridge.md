# From a phase query to a reusable context

John Watrous’s *The Theory of Quantum Information* (Cambridge University Press, 2018) supplies the common educational anchor for the two phase-state readouts. Section 2.1 introduces registers and states. Section 2.3 covers measurements and instruments, including how an outcome can leave a quantum state for a later measurement. Section 3.1 shows how state discrimination is controlled by a signed operator. For computational and communication background, see de Wolf’s lecture notes. [Watrous](https://johnwatrous.com/wp-content/uploads/TQI.pdf) · [de Wolf, version 5](https://arxiv.org/abs/1907.09415v5)

| Background concept | How to read it here |
| --- | --- |
| A basis string of length $`n`$ labels one of $`2^n`$ register states | Address $`i`$ labels one of $`N=2^n`$ classical prompt signs. |
| Phase changes can affect later interference | The prompt stores signs in amplitudes. The question changes those signs once more before the Walsh transform. |
| A circuit ends with a measured classical outcome | One answer is an address label $`j`$. Each run produces a single draw from the resulting probability distribution. |
| Alice sends a register to Bob | Alice’s input is the prompt. Bob’s input is the late question. The transmitted register represents everything retained at that boundary. |
| A message of $`b`$ qubits has at most $`b`$ bits of accessible information without prior entanglement | A lower bound follows when the output batch demonstrably reveals information about a hidden property of the prompt. |

## Four signs and two possible questions

Label four addresses in the order 00, 01, 10, 11, and use prompt signs $`(1,1,1,-1)`$. The two-qubit register has amplitudes equal to these signs divided by two. Reading the addresses immediately gives probability $`1/4`$ for each. A late question supplies four signs, multiplied into the corresponding amplitudes. Applying a Hadamard gate on both qubits then combines the signed contributions from all four addresses.

For the all-positive question, the four Walsh row sums on the prompt are $`2,2,2,-2`$. Dividing each by four gives the measured amplitudes, so all four answers have probability $`1/4`$. For the question $`(1,1,1,-1)`$, multiplication leaves all four input amplitudes positive. Their Walsh row sums are $`4,0,0,0`$, so the output is 00 with certainty. The question arrives after the two-qubit context was prepared. Both examples pay for reading the original four signs. [Model and encoder](../science/context-reuse.md)

## How an accurate pair can hide a recycled sample

Use the uniform answer law from the first question. A decoder generates two genuine independent tokens and stores them. Whenever someone asks for an answer it flips a fresh fair coin and returns one of the two stored tokens. A single request is exactly uniform. For two requests, with probability $`1/2`$ the coins select the same stored token, and otherwise they select independent tokens. The actual probability of equal reported values is $`1/2+(1/2)(1/4)=5/8`$. Two genuine draws agree with probability $`1/4`$. Their difference, $`3/8`$, is the total variation distance in this example because every diagonal pair gains probability and every off-diagonal pair loses it.

With a pool of $`L`$ genuine draws the same reasoning gives pairwise error $`(1-\sum_j p_j^2)/L`$. A pool with 100 draws therefore meets a 1% pairwise tolerance for every law and every requested batch length. The limit becomes visible under a stronger test. At most 100 different labels can appear in the entire reported batch. The proof must also control less conspicuous ways to introduce dependence. It does so by relating collision probabilities in small groups to the number of distinct labels in a larger batch. [Audits and the converse](../science/reuse-converse.md)

## Three copies in six qubits

Suppose the prompt has eight signs and three exact draws are needed after the question arrives. An ordered triple of addresses $`(i,j,k)`$ contributes phase $`x_i x_j x_k`$. Repeated signs cancel in pairs, so $`(2,2,5)`$ has the same phase as $`(7,7,5)`$. The only possible sets of odd-multiplicity addresses have size one or three. There are $`8+56=64`$ such sets. One normalized vector for each set suffices to represent all these three-copy inputs in six qubits. Three bare address registers use nine.

The known multiplicity of each set gives its initial amplitude. Scanning the prompt adds a sign on each set containing a negative address. After the query a public isometry splits off one address, leaving the correctly compressed state for the remaining two. Measuring the extracted register leaves those two available. This accounts for independence as well as the register size. [Compression and extraction](../science/context-reuse.md)

## Two supplied copies with an early endpoint bit

Take the same grouping rule as in the three-copy example. With two copies over eight sites, eight equal-address tuples give the empty label and each of the 28 distinct pairs has two orderings. Consider an edge between left site 0 and right site 4. The sign-weighted state average retains the link between the empty label and the pair $`\{0,4\}`$. It also retains the link between $`\{0,2\}`$ and $`\{4,2\}`$ because their common site cancels. Applying the same test to every pair gives the matrix for that edge.

In this experiment one leading endpoint bit must be public before the edge matching is disclosed. Watrous’s Section 2.3 describes the early instrument and the state it leaves. Section 3.1 provides the state-discrimination framework for the late signed readout. The context-reuse batch uses the parity coordinates to recover independent draws. The early instrument uses them to retain enough coherence for a different output law. [Worked transfer and bounds](../science/timed-readout.md)

## Learning a short question from three observed tokens

Use a field of eight elements with $`a^3=a+1`$. Label $`1,a,a^2`$ by the bit strings 001, 010, 100. Field addition is bitwise XOR. Its trace is the binary value $`\mathrm{Tr}(w)=w+w^2+w^4`$. The trace of 1 is 1, and both $`a`$ and $`a^2`$ have trace zero.

For a flat prompt (all signs positive), one fixed nonzero query has unknown coefficient $`\beta`$. Its output $`j`$ is uniform on the four labels satisfying $`\mathrm{Tr}(ju)=1`$, where $`u`$ is determined by $`\beta u^3=1`$. Suppose the first three observed labels are 001, 011 and 101. They represent $`1,1+a,1+a^2`$, three independent binary vectors. Their three trace equations therefore determine $`u`$ uniquely. Taking $`u=1`$ satisfies all three, so the recovered coefficient is $`\beta=1`$. A repeated label would simply require more draws. The learner observes tokens one at a time and does not receive their probabilities.

For a general invertible binary linear rule $`q\mapsto Lq`$, the learner repeats this operation on each of the $`n`$ basis queries. Addition of the recovered columns gives the coefficient for any new query. Designed flat calibration uses $`n^2+O(n)`$ tokens in expectation. Uniform random prompts and queries also permit recovery with order $`n^2`$ samples at fixed confidence, with a different computational cost. [Learning proofs and regimes](../science/query-learning.md)

## From an example to a lower bound

An arbitrary encoder could ignore the sign-state construction entirely. To bound *every* quantum encoder, the project hides a set of labels in a prompt. A sufficiently faithful batch reveals a substantial fraction of those labels. Section 15.2 of de Wolf’s notes now turns this recovered information into a lower bound on retained qubits. Building that sign prompt and proving enough different labels appear are the two project-specific steps. [Dense readouts and hidden sets](../science/reuse-converse.md)

The learned cubic family has only $`n`$ late query bits. Its classical lower bound uses the spread of its measurement vectors, even under uniformly random signs and queries. For batches, counting distinct outcomes strengthens the comparison. These are bounds on information crossing the time boundary. Input preparation, learning workspace and computation after the query each have a separate cost. [One-answer separation](../science/learned-queries.md) · [Repeated short queries](../science/repeated-short-query.md) · [30 milestones](milestones.md)
