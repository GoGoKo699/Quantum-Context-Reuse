# A learned short query and its inference cost

Let $`n\ge3`$ be odd, $`N=2^n`$ and $`F=\mathbb F_{2^n}`$ in a public binary basis. The $`N`$ prompt signs are indexed by $`i\in F`$. The late query is a single $`n`$-bit element $`q`$. An invertible binary linear map $`L`$ sends it to $`\beta=Lq`$. With $`\operatorname{Tr}`$ the field trace to one bit, the output law on $`j\in F`$ is

```math
p_{x,\beta}(j)=\frac1{N^2}\left|\sum_{i\in F}x_i(-1)^{\operatorname{Tr}(\beta i^3+ji)}\right|^2.
```

Each position has a fixed key $`i^3`$. The learned query selects a phase at each position, and the Walsh transform mixes positions into a vocabulary symbol. The task provides a precise test of a single generative readout. Its grammar, training data and scoring rule are specified algebraically. [Learning the map](query-learning.md)

## An exact circuit and its resources

Prepare $`n`$ address qubits in a uniform superposition. Scan all $`N`$ signs, applying a phase to the corresponding address whenever the sign is negative. The state retained is $`N^{-1/2}\sum_i x_i|i\rangle`$. Once $`q`$ arrives, compute $`\beta=Lq`$. The binary map $`i\mapsto i^2`$ is linear and field multiplication is bilinear, so $`\operatorname{Tr}(\beta i^3)`$ has degree at most two in the address bits. A layer comprising at most $`n`$ single-qubit $`Z`$ gates and $`\binom n2`$ controlled-$`Z`$ gates suffices for the diagonal. Apply $`n`$ Hadamards and measure, then express the output in the public trace-dual labeling. These post-query gates are Clifford. A general sign prompt may require non-Clifford gates in the earlier scan.

The inference boundary costs exactly $`n`$ retained qubits for this circuit. The general map can be recorded once in $`n^2`$ classical bits shared by both models. A fresh scalar rule per episode costs $`n`$ rule bits on each side. Computing the classical mask coefficients, storing training examples, scanning the input, decoder workspace, gate synthesis and time are separate resource accounts. There is no claimed running-time separation or natural-language performance guarantee. An interactive protocol that sends the short question back to a party still holding the input changes the access model. [Full task and query timing](context-reuse.md)

## A lower bound against randomized classical caches

Here $`x`$ is uniform on sign vectors and $`q`$ is independently uniform. Error means total variation **conditional on the input and question**, averaged over their joint law. It counts differences that would disappear by averaging away the conditional law first. At mean error at most $`1/64`$, a classical simulator needs $`\Omega(\sqrt N)`$ bits for one answer. The query rule may be given to it for free.

The proof works more generally with $`t-1`$ independent field words, for $`t\ge2`$. Write

```math
v_{q,s}(i)=N^{-1/2}(-1)^{\operatorname{Tr}(si+\sum_{h=1}^{t-1}q_h i^{2h+1})},
\qquad p_x(s\mid q)=\frac{\langle x,v_{q,s}\rangle^2}{N}.
```

An invertible binary change of a uniform query coordinate leaves its law uniform, so $`L`$ may be absorbed into $`q`$. Take $`t=2`$ for the single-word model.

**Measurement moments.** For a unit real vector $`u`$ and uniform independent $`q,s`$,

```math
\mathbb E_{q,s}|\sqrt N\langle u,v_{q,s}\rangle|^{2t}\le(2t-1)!! .
```

In the expansion a tuple survives the character average only when its sums of powers $`1,3,\ldots,2t-1`$ vanish in $`F`$. Squaring yields all the even power sums up to $`2t-1`$ as well. After canceling repeated pairs, the set of entries with odd multiplicity has zero power sums of degrees $`0,\ldots,2t-1`$; the degree-zero identity uses the even size of the set. If it contained $`d>0`$ elements, its first $`d`$ sums would give a nonzero null vector for their invertible Vandermonde matrix. Thus all surviving tuples pair. Each pairing contributes at most one by $`\sum_i u_i^2=1`$. For $`t=2`$ this also follows from the unique syndrome of each distinct unordered pair $`(i,j)`$ under $`(i+j,i^3+j^3)`$.

For any deterministic output table $`s(q)`$ put $`A=\mathbb E_q[v_{q,s(q)}v_{q,s(q)}^{\mathsf T}]`$. It is positive semidefinite with trace one. For all unit $`u`$,

```math
u^{\mathsf T}Au\le\left(\sum_s\mathbb E_q|\langle u,v_{q,s}\rangle|^{2t}\right)^{1/t}
\le D_t,\qquad D_t=((2t-1)!!)^{1/t}N^{-1+1/t}.
```

**A score the output law predicts.** Put $`Z=\langle x,v_{q,s}\rangle`$ and use the score $`\min(Z^2,32)`$. With $`s`$ uniform, $`Z`$ is a normalized sum of $`N`$ independent signs. Replacing the uniform output law by the target weights each output by $`Z^2`$. Its expected score is at least

```math
\mathbb E Z^4-\mathbb E Z^6/32\ge3-2/N-15/32>2\qquad(N\ge4).
```

The simulated mean therefore exceeds $`3/2`$ at error $`1/64`$. Fixing all input-independent random coins yields at most $`2^b`$ deterministic tables for a $`b`$-bit message. For a fixed table its mean score over queries is at most $`x^{\mathsf T}Ax`$. With $`g`$ a standard Gaussian vector and $`\lambda=1/(16D_t)`$,

```math
\mathbb E_x e^{\lambda x^{\mathsf T}Ax}
=\mathbb E_{x,g} e^{\sqrt{2\lambda}\,g^{\mathsf T}A^{1/2}x}
\le\det(I-2\lambda A)^{-1/2}
\le e^{8\lambda/7}.
```

The first inequality uses $`\cosh z\le e^{z^2/2}`$ and Gaussian integration. The last uses $`2\lambda\|A\|\le1/8`$ and $`\operatorname{tr}A=1`$. Markov's inequality gives $`\Pr[x^{\mathsf T}Ax\ge5/4]\le\exp[-3/(448D_t)]`$. A union bound over tables bounds the mean score by $`5/4+32\cdot2^b\exp[-3/(448D_t)]`$, including after averaging the coins. Consequently $`b\ge3/(448D_t\ln2)-7`$. This gives $`\Omega(N^{1-1/t}/t)`$ bits when that expression grows. With one cubic query word, the classical lower bound is $`\Omega(\sqrt N)`$, and retaining all signs gives an exact $`O(N)`$ upper bound.

**Independent answers.** The compressed quantum encoder and all audit bounds apply to this short family. Its zero query realizes the all-positive mask, enough for the worst-case lower bounds. Equivalently, at any fixed question the public mask can be absorbed into a worst-case sign prompt. A separate classical batch converse gives a strict asymptotic memory advantage at every sublinear batch size and linear costs for both models at linear batch sizes under the uniform-input criterion. The exact classical interpolation within the sublinear regime remains open. [Quantum memory proof](reuse-converse.md) · [Classical batch converse](repeated-short-query.md)

## Relation to earlier work

Distributed Fourier sampling with an unrestricted late mask already separates classical and quantum memory. Compact queries in other communication problems and memory advantages for trainable quantum sequence models also precede this construction. The new comparison uses ordinary sampled training outputs, one short learned query for a fixed Fourier readout, and a memory comparison at the point where the prompt disappears. The Gold-function Walsh spectrum used for flat-prompt calibration is established mathematics. [Montanaro](https://doi.org/10.22331/q-2019-06-28-154) · [Anselm, Ding, Gilboa and Grewal](https://arxiv.org/abs/2610.05585) · [Coşgun](https://doi.org/10.1016/j.ffa.2017.11.005) · [Anschuetz et al.](https://doi.org/10.1103/PRXQuantum.4.020338) · [Anschuetz and Gao](https://doi.org/10.22331/q-2026-01-20-1976)
