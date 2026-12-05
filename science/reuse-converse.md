# A lower bound for arbitrary quantum encoders

Fix the all-positive mask. The input will encode a random set of output labels. If an accurate batch discloses a constant fraction of the set, Holevo's theorem lower-bounds the size of every retained quantum memory. We prove this statement even when the only tests available inspect $`r`$ output positions. [Model and matching construction](context-reuse.md)

## Encoding a hidden set into signs

Suppose $`U`$ is unitary and $`N^{-3/2}\sum_{j,i}|U_{ji}|\ge a_0>0`$. At least $`R_0\ge a_0N/2`$ rows have $`\ell_1`$ norm at least $`a_0\sqrt N/2`$. Rows below this threshold account for at most half the required total and each remaining row contributes at most $`\sqrt N`$. Let $`R`$ be their labels and $`a=a_0/(2\sqrt6)`$.

For every $`k`$-subset $`S\subseteq R`$ there is a real sign prompt $`f`$ such that $`p_j=|(Uf)_j|^2/N`$ assigns constant mass to labels in $`S`$ whose individual probabilities are of order $`1/k`$. To construct it, draw independent uniform complex phases $`z_j`$ for $`j\in S`$. Put $`X_i=\operatorname{Re}\sum_{j\in S}z_jU_{ji}`$ and $`f_i=\operatorname{sign}(X_i)`$ with a fixed choice at zero. For $`u=Uf/\sqrt N`$,

```math
\sum_{j\in S}|u_j|\ge \frac{1}{\sqrt N}\sum_i |X_i|.
```

With $`v_i=\sum_{j\in S}|U_{ji}|^2`$, the uniform phase moments give $`\mathbb E X_i^2=v_i/2`$ and $`\mathbb E X_i^4\le3v_i^2/4`$. Interpolation gives $`\mathbb E|X_i|\ge\sqrt{v_i/6}`$. Since $`\sqrt{v_i}\ge k^{-1/2}\sum_{j\in S}|U_{ji}|`$, some choice has $`\sum_{j\in S}|u_j|\ge a\sqrt k`$. Fix its signs. Values below $`a/(4\sqrt k)`$ contribute at most $`a\sqrt k/4`$ to the sum. Those above $`4/(a\sqrt k)`$ also contribute at most $`a\sqrt k/4`$ because $`\sum_j|u_j|^2=1`$. For the intervening labels $`M\subseteq S`$, Cauchy–Schwarz gives

```math
p(M)\ge a^2/4=:\delta,\qquad
\frac{a^2}{16k}\le p_j\le \frac{16}{a^2k}=:\frac{b}{k}\quad(j\in M).
```

In particular, $`\sum_{j\in M}p_j^2\le b/k`$. The construction permits an arbitrary complex mixer and keeps the physical input alphabet real and binary.

## Information contained in a short list

Choose $`S`$ uniformly among the $`k`$-subsets of $`R`$. Suppose an output list $`T`$ contains at most $`Bk`$ distinct labels and $`\mathbb E|S\cap T|\ge\gamma k`$, for fixed $`B`$ and $`0<\gamma\le1`$. For $`h=\lceil\gamma k/2\rceil`$, the event $`E=\{|S\cap T|\ge h\}`$ has probability at least $`\gamma/2`$. Under the product of the separate laws of $`S`$ and $`T`$, condition on $`T`$ and apply a union bound to its $`h`$-subsets. In terms of falling factorials,

```math
(P_S P_T)(E)\le {\lfloor Bk\rfloor\choose h}\frac{(k)_h}{(R_0)_h}
\le\left(\frac{2eBk}{\gamma R_0}\right)^h.
```

Coarse-graining relative entropy to $`E`$ then yields

```math
I(S;T)\ge\frac{\gamma h}{2}\log_2\left(\frac{\gamma R_0}{2eBk}\right)-1
```

whenever the logarithm is positive. For $`1\le k\le cR_0`$, with $`c>0`$ sufficiently small, this is $`\Omega(k\log(R_0/k))`$. If the retained system contains $`w`$ qubits, condition on any independent shared randomness and apply Holevo's theorem and data processing to get $`I(S;T)\le w`$. Mixed encodings and arbitrary decoder measurements are covered. For a single answer the packing at $`k=1`$ gives a constant probability of disclosing the prescribed label even after a sufficiently small TV perturbation. This proves $`\Omega(\log N)`$ at order one.

## How marginal tests force many distinct hits

Take $`2\le r\le K`$ and set $`m=\min\{K,r(r-1)/\varepsilon\}`$, taking $`m=K`$ at zero error. Fix an integer $`2\le k\le\min\{m,c_0 N\}`$ and inspect the first $`k`$ reported tokens. For the signs encoding $`S`$, let $`Z`$ count appearances of labels in $`M`$ and $`D`$ count distinct such labels. One-position accuracy gives $`\mathbb E[Z/k]\ge\delta-\varepsilon`$.

Choose the smallest integer $`s\ge2`$ with $`s(s-1)\ge\varepsilon k`$. Then $`s\le\min(r,k)`$ for $`\varepsilon\le1/2`$. Write $`v=s(s-1)/k`$, so that $`\varepsilon\le v\le\max(2/k,3\varepsilon)`$. Sample $`s`$ of these positions uniformly with replacement. Let $`P`$ be the probability that a token in $`M`$ appears twice in the selected positions. The probability of choosing one position twice is at most $`v/2`$. Conditioned on distinct positions, the audit and the ideal collision union bound give

```math
P\le v/2+\varepsilon+\binom{s}{2}\sum_{j\in M}p_j^2\le Cv,\qquad C=(3+b)/2.
```

Conversely, fix the realized list and assume $`Z/k\ge u=\delta/2`$. The probability of a collision in $`M`$ is at least $`c_u\min\{1,s(s-1)/D\}`$ for some $`c_u>0`$. Indeed the number of hits among the selected positions is binomial with success probability at least $`u`$. For $`s\ge8/u`$, Chebyshev's inequality gives probability at least $`1/2`$ of at least $`su/2`$ hits. Conditional on $`\ell`$ hits, the draws in $`M`$ have a common law on $`D`$ labels. The probability of distinct labels is maximized at the uniform law by Maclaurin's inequality and is at most $`\exp[-\ell(\ell-1)/(2D)]`$. For $`2\le s<8/u`$, the first two draws alone collide in $`M`$ with probability at least $`u^2/D`$.

If $`\varepsilon\le\delta/4`$, then $`\Pr[Z/k\ge u]\ge\delta/4`$. Put $`h_0=c_u\delta/8`$, $`\alpha=h_0/(2C)`$, and $`\eta=\alpha\delta/8`$. Were $`\mathbb E D<\eta k`$, Markov's inequality would give $`\Pr[Z/k\ge u,\ D\le\alpha k]\ge\delta/8`$. This would imply $`P\ge h_0\min\{1,v/\alpha\}`$, contradicting $`P\le Cv`$ for $`v\le h_0/(2C)`$. The last condition holds for all sufficiently large $`k`$ and all sufficiently small $`\varepsilon`$, including zero. Thus $`\mathbb E D\ge\eta k`$.

The distinct reported labels give a list of size at most $`k`$ meeting the information bound with $`B=1`$ and $`\gamma=\eta`$. Take $`k=\lfloor\min(m,c_0N)\rfloor`$ with $`c_0`$ sufficiently small. This gives $`\Omega(m\log(1+N/m))`$ qubits, including the $`\Omega(N)`$ saturation, and the single-output argument covers bounded $`k`$. For a full batch set $`r=K`$ when $`K\ge2`$. Given any fixed mask in the short family, absorbing it into the signs of $`f`$ gives the same worst-case quantum converse. [Short-query implementation](learned-queries.md)
