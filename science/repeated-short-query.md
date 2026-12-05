# How long does the learned short-query advantage last?

The decoder receives one learned cubic query and emits a batch of independent samples from its answer law. The classical memory lower bound grows with the requested batch. As a result, the quantum cache is asymptotically smaller throughout the sublinear-batch regime, even for independent uniformly random prompts and questions. Both models require linear memory for batches of linear size.

## Theorem

Let $`N=2^n`$ for odd $`n`$, let $`X`$ be uniform on the $`N`$-sign prompts, and let $`Q`$ be an independent uniform field element. Give both models the invertible binary query map $`L`$ for free. A one-way cache keeps all prompt-dependent information after the input disappears. Independent public coins are free, and there is no preshared entanglement. Write $`p_{x,q}`$ for the Born law of the learned cubic query with coefficient $`Lq`$. Require the expectation over $`X,Q`$ of the conditional total variation distance to $`p_{X,Q}^{\otimes K}`$ to be at most $`1/64`$. The target reuses the **same** question and draws the $`K`$ symbols independently. The simulator may correlate the symbols arbitrarily.

* A classical cache requires $`\Omega(\sqrt{N\min\{K,N\}})`$ bits.
* A quantum cache requires $`\Omega(\min\{K,N\})`$ qubits under this same distributional criterion. It suffices to retain $`O(K\log_2(1+N/K))`$ qubits for exact simulation on every input.
* Consequently the quantum-to-classical memory ratio tends to zero for every $`K=o(N)`$. For $`K=\Omega(N)`$ both costs are $`\Theta(N)`$ under the uniform-input criterion as well as the worst-case criterion. The theorem locates the crossover for an asymptotically vanishing ratio. The exact classical cost within the sublinear regime remains open. The sharper *worst-case quantum* order, $`\Theta(K\log_2(1+N/K))`$, follows from the fixed-mask packing proof of the companion note.

All orders are as $`N`$ grows. Retraining, total execution time, rereading the prompt and natural-language performance are distinct resources or tasks.

## A score that charges once per distinct output

Write $`v_{q,j}(i)=N^{-1/2}(-1)^{\mathrm{Tr}((Lq)i^3+ji)}`$ and $`z_j=\langle x,v_{q,j}\rangle`$, so $`p_{x,q}(j)=z_j^2/N`$. Each query defines an orthonormal basis. Put $`k=\min\{K,\lfloor N/1024\rfloor\}`$, for $`N\ge1024`$, and retain only the first $`k`$ outputs. For a reported list $`Y`$, let $`T(Y)`$ be its distinct labels and define

```math
G(x,q,Y)=\frac1k\sum_{j\in T(Y)}\min\{z_j^2,32\}.
```

The score lies between zero and 32. For an ideal output, its expected clipped score *before* deduplication is at least $`3-2/N-15/32`$. Indeed for uniform $`X`$ and any row, $`Z=\langle X,v_{q,j}\rangle`$ is a normalized sum of independent signs, $`\mathbb E Z^4=3-2/N`$ and $`\mathbb E Z^6\le15`$. Choosing $`j`$ by the Born law size-biases by $`Z^2`$, and $`Z^2\min\{Z^2,32\}\ge Z^4-Z^6/32`$.

Deleting duplicate occurrences costs at most $`32/k`$ times the number of unordered equal pairs. Independent ideal draws therefore lose at most

```math
\frac{32}{k}\binom{k}{2}\,\mathbb E_{X,Q}\sum_j p_{X,Q}(j)^2
=16(k-1)\frac{3-2/N}{N}.
```

Marginalizing the batch to its first $`k`$ symbols contracts total variation. A simulator of mean error $`1/64`$ loses at most another $`32/64`$. In particular its expected $`G`$ is greater than $`3/2`$. Clipping and deduplication are both important: clipping makes total variation control the score, and deduplication prevents a decoder from spending its whole score repeatedly on one favorable label.

## Classical converse

Fix all protocol coins. For each of at most $`2^b`$ cache messages $`m`$, the decoder specifies a deterministic list at every $`q`$. Let $`T_m(q)`$ be its distinct labels and set

```math
A_m=\mathbb E_q\frac1k\sum_{j\in T_m(q)}v_{q,j}v_{q,j}^{\mathsf T}.
```

These matrices are positive and have trace at most one. For a real unit vector $`u`$, the cubic-query fourth-moment identity gives $`\mathbb E_q\sum_j |\langle u,v_{q,j}\rangle|^4\le3/N`$. To verify it, expand the fourth power and average over independent $`q,j`$. The surviving quadruples have zero sums of first and third powers. If the entries are $`a,b,c,a+b+c`$, the cubic condition reduces to $`(a+b)(b+c)(c+a)=0`$. Every contributing quadruple pairs. Normalization gives $`\mathbb E_{q,j}|\langle u,v_{q,j}\rangle|^4=(3-2\sum_i u_i^4)/N^2`$. Invertibility of $`L`$ preserves the uniform query.

Applying Cauchy–Schwarz to the distinct terms for each query and then Jensen's inequality gives

```math
u^{\mathsf T}A_m u
\le \frac{1}{\sqrt k}\,\mathbb E_q
   \left(\sum_j |\langle u,v_{q,j}\rangle|^4\right)^{1/2}
\le \sqrt{\frac{3}{Nk}}=:D.
```

For every positive real matrix $`A`$ with trace at most one and norm at most $`D`$, and independent uniform signs $`X`$,

```math
\Pr[X^{\mathsf T}AX\ge 5/4]\le \exp[-3/(448D)].
```

For completeness set $`\lambda=1/(16D)`$. Linearize $`e^{\lambda X^{\mathsf T}AX}`$ with a standard Gaussian vector and use $`\cosh t\le e^{t^2/2}`$ on each sign. The resulting moment generating function is at most $`\det(I-2\lambda A)^{-1/2}\le e^{8\lambda/7}`$, since $`2\lambda\|A\|\le1/8`$. Markov's inequality gives the displayed tail.

The mean over questions of the deterministic score for message $`m`$ is at most $`x^{\mathsf T}A_mx`$. Except on a set of inputs with probability at most $`2^b e^{-3/(448D)}`$, every message has mean score at most $`5/4`$. Hence the overall expected score is at most $`5/4+32\cdot 2^b e^{-3/(448D)}`$, uniformly in the fixed coins and therefore also after averaging them. Its required value above $`3/2`$ implies $`b\ge3/(448D\ln 2)-7`$, which proves the claimed order.

## Quantum converse for uniform inputs

Write $`P`$ for the true joint law of $`(X,Q,Y)`$ under the simulator and let $`P_0=P_XP_{Q,Y}`$. Since $`0\le G\le32`$ and $`\mathbb E_PG>3/2`$, the event $`E=\{G\ge5/4\}`$ has $`P(E)\ge 1/128`$. Under $`P_0`$, condition on any $`q,Y`$. The score is bounded by $`X^{\mathsf T}BX`$, with $`B=k^{-1}\sum_{j\in T(Y)}v_{q,j}v_{q,j}^{\mathsf T}`$. Orthonormality gives $`\|B\|\le1/k`$ and $`\operatorname{tr}B\le1`$. The same tail bound now gives $`P_0(E)\le e^{-3k/448}`$. Binary data processing for relative entropy in bits yields

```math
I(X;Q,Y)\ge P(E)\log_2(1/P_0(E))-1\ge\frac{3k}{128\cdot448\ln2}-1 .
```

Independent queries give $`I(X;Q,Y)=I(X;Y\mid Q)`$. If the cache has $`s`$ qubits, condition on independent public coins and the independent query. Data processing and Holevo's bound give $`I(X;Y\mid Q)\le s`$. This proves the linear-in-$`k`$ asymptotic lower bound for growing $`k`$. For bounded $`k`$ one qubit is necessary for sufficiently large $`N`$: with zero qubits $`P=P_0`$, and the expected deduplicated score is at most $`\mathbb E X^{\mathsf T}BX=\operatorname{tr}B\le1`$, contrary to the score bound.

## Consequence and scope

The exact quantum encoder stores a compressed version of $`K`$ copies of the phase state or stores all signs when that is cheaper. For $`K=o(N)`$, put $`a=K/N`$; the ratio of its upper bound to the classical lower bound is $`O(\sqrt a\log_2(1+1/a))=o(1)`$. When $`K=\Omega(N)`$ the uniform-input quantum converse gives linear memory, which storing the input attains exactly for either model. The open classical interpolation inherits the bounds $`\Omega(\sqrt{NK})`$ and $`O(N)`$ for $`K\le N`$. This proof concerns whole-batch accuracy; the pairwise or fixed-order audit model allows recycling and obeys a different law.
