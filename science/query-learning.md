# Learning the query map from sampled tokens

Each example consists of a classical prompt, a question, and one output token. The unknown parameter $`L`$ ranges over invertible binary linear maps on $`n`$ bits, with $`n\ge3`$ odd. All field conventions and the cubic query law are public. The training and inference prompts are independent. After recovering the map, the learned model specifies the output law for every query, including sums of training directions and fresh prompts. [Definition of the output law](learned-queries.md)

## Designed calibration on a flat prompt

Set every sign to $`+1`$ and choose a nonzero question. Write $`\beta=Lq`$ and $`u=\beta^{-1/3}`$ in $`F=\mathbb F_{2^n}`$. A token $`j`$ is uniform on the affine hyperplane $`\mathrm{Tr}(ju)=1`$. To see this, square the Fourier sum and group the pairs of indices according to their difference $`d`$. The identity $`\mathrm{Tr}(ai^2)=\mathrm{Tr}(a^{2^{n-1}}i)`$ gives

```math
p_{1,\beta}(j)=N^{-1}\sum_d(-1)^{\mathrm{Tr}(jd+\beta d^3)}
\mathbb E_i(-1)^{\mathrm{Tr}([\beta d^2+(\beta d)^{2^{n-1}}]i)}.
```

The inner average vanishes except when $`d=0`$ or $`\beta d^3=1`$. Since $`n`$ is odd, cubing permutes $`F`$ and $`\mathrm{Tr}(1)=1`$. The two surviving terms give mass $`2/N`$ on the claimed hyperplane and zero elsewhere. [Gold-type Walsh transforms](https://doi.org/10.1016/j.ffa.2017.11.005)

At each of $`n`$ basis queries collect sampled labels until they span the binary dual space. Solve the equations $`\mathrm{Tr}(ju)=1`$, then compute $`\beta=u^{-3}`$ to recover that column of $`L`$. The first label is nonzero. At rank $`k`$ exactly half of the $`2^k`$ points in the current span belong to the hyperplane, giving probability $`1-2^{k-n}`$ of increasing the rank on the next draw. For one basis query the number $`T`$ of samples obeys

```math
\mathbb E T=n+\sum_{d=1}^{n-1}(2^d-1)^{-1}=n+O(1).
```

For any positive # Learning the query map from sampled tokens

Each example consists of a classical prompt, a question, and one output token. The unknown parameter $`L`$ ranges over invertible binary linear maps on $`n`$ bits, with $`n\ge3`$ odd. All field conventions and the cubic query law are public. The training and inference prompts are independent. After recovering the map, the learned model specifies the output law for every query, including sums of training directions and fresh prompts. [Definition of the output law](learned-queries.md)

## Designed calibration on a flat prompt

Set every sign to $`+1`$ and choose a nonzero question. Write $`\beta=Lq`$ and $`u=\beta^{-1/3}`$ in $`F=\mathbb F_{2^n}`$. A token $`j`$ is uniform on the affine hyperplane $`\mathrm{Tr}(ju)=1`$. To see this, square the Fourier sum and group the pairs of indices according to their difference $`d`$. The identity $`\mathrm{Tr}(ai^2)=\mathrm{Tr}(a^{2^{n-1}}i)`$ gives

```math
p_{1,\beta}(j)=N^{-1}\sum_d(-1)^{\mathrm{Tr}(jd+\beta d^3)}
\mathbb E_i(-1)^{\mathrm{Tr}([\beta d^2+(\beta d)^{2^{n-1}}]i)}.
```

The inner average vanishes except when $`d=0`$ or $`\beta d^3=1`$. Since $`n`$ is odd, cubing permutes $`F`$ and $`\mathrm{Tr}(1)=1`$. The two surviving terms give mass $`2/N`$ on the claimed hyperplane and zero elsewhere. [Gold-type Walsh transforms](https://doi.org/10.1016/j.ffa.2017.11.005)

At each of $`n`$ basis queries collect sampled labels until they span the binary dual space. Solve the equations $`\mathrm{Tr}(ju)=1`$, then compute $`\beta=u^{-3}`$ to recover that column of $`L`$. The first label is nonzero. At rank $`k`$ exactly half of the $`2^k`$ points in the current span belong to the hyperplane, giving probability $`1-2^{k-n}`$ of increasing the rank on the next draw. For one basis query the number $`T`$ of samples obeys

```math
\mathbb E T=n+\sum_{d=1}^{n-1}(2^d-1)^{-1}=n+O(1).
```

t`$ strictly below # Learning the query map from sampled tokens

Each example consists of a classical prompt, a question, and one output token. The unknown parameter $`L`$ ranges over invertible binary linear maps on $`n`$ bits, with $`n\ge3`$ odd. All field conventions and the cubic query law are public. The training and inference prompts are independent. After recovering the map, the learned model specifies the output law for every query, including sums of training directions and fresh prompts. [Definition of the output law](learned-queries.md)

## Designed calibration on a flat prompt

Set every sign to $`+1`$ and choose a nonzero question. Write $`\beta=Lq`$ and $`u=\beta^{-1/3}`$ in $`F=\mathbb F_{2^n}`$. A token $`j`$ is uniform on the affine hyperplane $`\mathrm{Tr}(ju)=1`$. To see this, square the Fourier sum and group the pairs of indices according to their difference $`d`$. The identity $`\mathrm{Tr}(ai^2)=\mathrm{Tr}(a^{2^{n-1}}i)`$ gives

```math
p_{1,\beta}(j)=N^{-1}\sum_d(-1)^{\mathrm{Tr}(jd+\beta d^3)}
\mathbb E_i(-1)^{\mathrm{Tr}([\beta d^2+(\beta d)^{2^{n-1}}]i)}.
```

The inner average vanishes except when $`d=0`$ or $`\beta d^3=1`$. Since $`n`$ is odd, cubing permutes $`F`$ and $`\mathrm{Tr}(1)=1`$. The two surviving terms give mass $`2/N`$ on the claimed hyperplane and zero elsewhere. [Gold-type Walsh transforms](https://doi.org/10.1016/j.ffa.2017.11.005)

At each of $`n`$ basis queries collect sampled labels until they span the binary dual space. Solve the equations $`\mathrm{Tr}(ju)=1`$, then compute $`\beta=u^{-3}`$ to recover that column of $`L`$. The first label is nonzero. At rank $`k`$ exactly half of the $`2^k`$ points in the current span belong to the hyperplane, giving probability $`1-2^{k-n}`$ of increasing the rank on the next draw. For one basis query the number $`T`$ of samples obeys

```math
\mathbb E T=n+\sum_{d=1}^{n-1}(2^d-1)^{-1}=n+O(1).
```

\ln 2`$, the geometric waiting times give $`\mathbb E\exp[t(T-n)]\le C_t`$, where $`C_t=\prod_{d\ge1}(1-2^{-d})/(1-e^t2^{-d})`$ is finite. Independent samples for each basis query therefore give exact recovery in $`n^2+O(n)`$ samples in expectation and at most $`n^2+O(n+\log(1/\delta))`$ with probability $`1-\delta`$. Solving field equations takes polynomial time in $`n`$ per sample. Scanning or communicating an explicitly written prompt also incurs its $`N`$-sign input cost.

Even for adaptively chosen flat-prompt queries, a nonzero question reveals at most one bit of mutual information about $`L`$. Conditional on $`L`$ its output entropy is $`n-1`$, and the output entropy before learning $`L`$ is at most $`n`$. A zero question carries no information. Since $`\log_2|\mathrm{GL}(n,2)|=n^2+O(1)`$, Fano's inequality requires $`\Omega(n^2)`$ examples for fixed-confidence exact recovery of a uniformly chosen map at a fixed sample budget.

## Passive training on independent random prompts and questions

For uniform independent $`x,q`$, let $`P_L`$ be the law of $`(x,q,j)`$. For $`L\ne L'`$, at least half the queries satisfy $`Lq\ne L'q`$. If $`\beta\ne\beta'`$, the ratio of their masks is balanced because cubing permutes $`F`$ and the trace of a nontrivial linear functional is balanced. For a fixed $`j`$, the unnormalized amplitudes for the two masks can be written as $`A+B`$ and $`A-B`$, with $`A,B`$ independent sums of $`N/2`$ uniform signs. Writing $`S_m`$ for a sum of $`m`$ signs yields

```math
\mathbb E_x\mathrm{TV}(p_{x,\beta},p_{x,\beta'})
=\frac2N(\mathbb E|S_{N/2}|)^2\ge\frac13.
```

The bound follows from $`\mathbb E|S_m|\ge\sqrt{m/3}`$ by interpolation of its second and fourth moments. Hence $`\mathrm{TV}(P_L,P_{L'})\ge1/6`$. An estimated law of mean conditional error strictly below $`1/12`$ identifies the teacher by nearest-model decoding. The Hellinger affinity of each pair is at most $`\rho=\sqrt{1-(1/6)^2}<1`$. On $`m`$ independent examples the probability that a specific wrong model attains at least the teacher likelihood is at most $`\rho^m`$, by the square-root likelihood-ratio bound. A union bound over at most $`2^{n^2}`$ maps proves recovery with $`O(n^2+\log(1/\delta))`$ samples. This passive maximum-likelihood decoder uses exhaustive search over maps.

For the converse, the fourth moment of the sign sum gives $`\mathbb E_x[N\sum_jp_{x,Lq}(j)^2]=3-2/N`$ at every fixed $`L,q`$. Shannon entropy dominates collision entropy, so Jensen's inequality gives $`\mathbb E_x H(p_{x,Lq})\ge n-\log_2(3-2/N)`$. Fresh $`x,q`$ are independent of the posterior on $`L`$ and have parameter-independent laws. Each example adds at most $`\log_2 3`$ bits of information by the chain rule, so Fano's inequality again gives $`\Omega(n^2)`$ examples at fixed confidence.

## Random prompts with designed basis questions

With fresh random signs and the $`n`$ basis queries chosen in advance, the same pairwise argument at any fixed question gives TV distance at least $`1/3`$ between different column values. Maximum likelihood over $`N-1`$ possible values per column and a union bound require $`O(n+\log(n/\delta))`$ independent examples per column, or $`\Theta(n^2)`$ in total at fixed confidence.

For an observed token $`j`$, index a vector by $`t=i^3`$ and assign $`z_t=x_i(-1)^{\mathrm{Tr}(ji)}`$. One unnormalized Walsh transform gives $`\sum_t z_t(-1)^{\mathrm{Tr}(\beta t)}`$ for every candidate $`\beta`$ at once. Squaring gives each candidate's likelihood up to $`N^2`$, a common denominator. The transform takes $`O(N\log N)`$ additions after reindexing. A product of $`m`$ integer likelihood numerators needs at most $`2nm+1`$ bits. Both arithmetic and exact comparisons are polynomial in the explicitly supplied input.

## A fresh scalar rule in each episode

Let $`Lq=\theta q`$ for one unknown nonzero $`\theta`$ per episode. With flat prompts and $`q=1`$, the first calibration procedure recovers $`\theta`$ exactly in $`n+O(1)`$ tokens in expectation. With independent uniform prompts and questions, any two candidate multipliers differ on every nonzero query. Applying the passive likelihood argument to the $`N-1`$ candidates gives $`O(n+\log(1/\delta))`$ examples, and the per-example information bound gives $`\Omega(n)`$ at fixed confidence. The Walsh likelihood evaluation tests every candidate by reading label $`\theta q`$ from the same transform.

Training workspace can scale with $`N`$. After learning, retain $`n`$ classical rule bits, then $`n`$ coherent qubits for a fresh prompt through the arrival of its question. The classical inference lower bound continues to apply if the same rule is supplied for free. [Finite calibration and held-out-query checks](../verification/shortq_verify.py)
