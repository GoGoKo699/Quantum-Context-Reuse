# Independent answers from one prompt

A prompt gives the encoder $`N=2^n`$ signs $`x_i`$. The encoder reads them before a second string of signs $`y_i`$ arrives. For a public $`N`$-dimensional unitary $`U`$, the task is to sample the law

```math
p_{x,y}(j)=\frac{1}{N}\left|\sum_{i=1}^N U_{ji}x_i y_i\right|^2.
```

Each of the $`K`$ requested answers uses **the same** $`y`$. Measuring accuracy against $`K`$ independent draws constrains correlations between the reported outputs. An order-$`r`$ audit asks for accuracy on every fixed set of $`r`$ distinct positions. The error is total variation, half the sum of the absolute probability differences. The guarantee holds for every input.

All prompt-dependent information crossing the boundary at the arrival of $`y`$ counts toward memory, including any classical records. The encoder and decoder may use unlimited computation and input-independent randomness. They share no prior entanglement. Output records, temporary post-query working space, gate complexity, input length, and training cost are separate resources.

## The memory law

Write $`F_N(t)=t\log_2(1+N/t)`$. For the normalized Walsh transform, the minimum retained quantum memory for the full joint law is $`\Theta(F_N(K))`$. The order holds for exact simulation and for any sufficiently small constant joint error. Requiring only accurate one-answer marginals costs $`\Theta(\log N)`$ qubits, since the decoder may copy an output symbol. For $`2\le r\le K`$ and $`0<\varepsilon\le\varepsilon_0`$, the minimum under the order-$`r`$ audit is

```math
\Theta(F_N(m)),\qquad m=\min\{K,r(r-1)/\varepsilon\}.
```

At zero error take $`m=K`$ for every $`r\ge2`$. The constants are uniform for sufficiently large $`N`$. The same quantum bounds hold for a sequence of unitaries with $`N^{-3/2}\sum_{j,i}|U_{ji}|`$ bounded below by a positive constant, with constants depending on that lower bound. This includes the complex discrete Fourier transform. A diagonal readout makes every output uniform for every prompt, showing the relevance of the mixing assumption. [Proof of the lower bounds](reuse-converse.md)

For unrestricted Walsh masks, Montanaro's distributed Fourier sampling theorem already gives the one-answer classical lower bound $`\Omega(N)`$ at small constant worst-case error. Marginalizing any valid batch recovers one answer. Storing the whole prompt gives an exact $`N`$-bit upper bound for any number of draws. These classical conclusions concern an unrestricted late mask. [Montanaro, *Quantum* (2019)](https://doi.org/10.22331/q-2019-06-28-154)

## A single pass and an exact retrieval map

The encoder prepares $`N^{-1/2}\sum_i x_i|i\rangle`$ by scanning the signs and applying a phase at each negative address. After receiving $`y`$, it applies the late phases, acts with $`U`$, and measures. This uses $`n`$ retained qubits and reads all $`N`$ ordinary signs. For a Walsh readout the mixing gates are $`n`$ Hadamards, up to relabeling. Gate synthesis for other mixers is a separate cost.

For $`L`$ exact draws, $`L`$ phase states lie in the symmetric subspace of dimension $`\binom{N+L-1}{L}`$. Its logarithm is $`O(F_N(L))`$ for $`L\le N`$. For $`L\ge N`$, the encoder can store the prompt in $`N`$ basis-state bits and implement fresh draws later.

Binary phases admit a direct one-pass compressed encoder. In an ordered tuple of $`L`$ addresses, let $`A`$ be the set occurring an odd number of times and $`c_L(A)`$ the number of tuples with parity set $`A`$. Equal superpositions of the tuples in each class give orthonormal labels. Their number is

```math
D_L=\sum_{\substack{0\le j\le\min(N,L)\\ j\equiv L\pmod 2}}\binom Nj.
```

Prepare known amplitudes $`\sqrt{c_L(A)/N^L}`$ in this basis. At address $`i`$, multiply the amplitude by $`x_i`$ whenever $`i\in A`$. Apply the late phases by the same membership rule. For $`z_i=x_i y_i`$, the amplitude at $`A`$ is now $`\sqrt{c_L(A)/N^L}\prod_{i\in A}z_i`$. The retrieval isometry maps a parity label to

```math
|A\rangle\longmapsto\sum_{i}\sqrt{\frac{c_{L-1}(A\mathbin{\triangle}\{i\})}{c_L(A)}}\ |A\mathbin{\triangle}\{i\}\rangle|i\rangle.
```

Omit terms with zero multiplicity. Counting the final address gives the normalization. Each pair on the right determines its unique original parity set, so different columns are orthogonal. Substitution of the amplitudes factors the image into the compressed $`(L-1)`$-copy state and one phase state for $`z`$. Apply the readout to that register and iterate. For $`N=8`$, $`L=3`$, the encoder needs 64 parity labels, or six qubits. The isometry states the operations exactly. Its optimal fault-tolerant gate cost remains open. [Finite isometry checks](../verification/vision_verify.py)

The same parity basis can represent physical specimens that a receiver is given. With two copies and eight sites it gives 29 labels. Requiring a leading endpoint bit before a late matching query creates a separate constraint on the retained branch dimension. [Supplied-copy comparison](timed-readout.md)

## A decoder for an order-limited audit

Take $`L=\min\{K,\lceil\binom r2/\varepsilon\rceil\}`$ when $`\varepsilon>0`$ and $`L=K`$ at zero. If $`L=K`$, provide independent samples directly. Otherwise, generate $`L`$ independent samples, then choose a uniform pool member independently for each reported position. At any $`r`$ positions with distinct pool indices, the token law is the desired product. The probability of an index collision is at most $`\binom r2/L`$, proving the upper bound. The histogram of the pool has at most $`\binom{N+L-1}{L}`$ possible values.

For two reported positions the distance is known exactly. With probability $`1/L`$ the indices coincide and both tokens are the same fresh draw. Otherwise the two tokens are independent. Subtracting the product law gives

```math
\mathrm{TV}=\frac{1-\sum_jp_j^2}{L}.
```

Thus 100 genuine independent draws suffice for a one-percent pairwise audit on an arbitrarily long report. Higher-order audits require more retained information. [Matching converse](reuse-converse.md) · [Exact rational checks](../verification/vision_verify.py) · [Diaconis and Freedman on finite exchangeability](https://doi.org/10.1214/aop/1176994663)

## Reading the prompt again changes the comparison

If a classical decoder keeps $`b`$ bits and can reread $`t`$ adaptively selected prompt signs after seeing an unrestricted Walsh mask, Alice can send the cache and answer each address request with one bit. This gives an interactive distributed Fourier sampling protocol and therefore

```math
b+(\lceil\log_2 N\rceil+1)t=\Omega(N).
```

Keeping the original transcript, sending it to the decoder, or retaining a classical key-value cache incurs a cost in this model. Knowing the mask before the memory boundary also changes the task because an encoder can precompute outputs. The short-query experiment requires a separate one-way lower bound. [Learned queries](learned-queries.md) · [Montanaro](https://doi.org/10.22331/q-2019-06-28-154)
