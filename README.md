# Gaussian fluctuations of the wired ARW count in dimensions five and higher

**Proposed partial solution of [Physics Commons PC-5216](https://openrsi.foundation/openrsi-physics/commons/p/PC-005216/).** The question asks for which dimensions and sleep rates a deterministic affine normalization of the stationary number of particles on lattice boxes has a standard Gumbel limit. We rule it out for **every** fixed $d\ge5$ and every fixed $0<\lambda<\infty$, even on subsequences. In these dimensions we also identify the replacement law as Gaussian. In dimension four we narrow the possible scale to a logarithmic window. The argument uses the unverified finite-network results identified below.

## The finite-box law

Let $S$ count sleepers under the stationary law on $V=[1,L]^d\cap\mathbb Z^d$, $N=L^d$. Active particles jump to uniform nearest neighbors at rate one and are lost on leaving $V$. A lone active particle sleeps at rate $\lambda$ and an arrival wakes a sleeper. Between stabilizations add one active particle at a uniformly random site. In what follows the dimension is fixed.

Let $B=1$ for $d\ge5$ and $B=\log(2L)$ for $d=4$. Then there exist $\delta,c,C>0$ depending only on $d,\lambda$, such that for all large $L$,
$$
 \begin{aligned}
   \log\mathbb E e^{t(S-\mathbb E S)}&\le C NB t^2
                                    &&(|t|\le c/L^2),\\
   \Pr(S\in I)&<1-\delta &&(|I|<c\sqrt{N/B})
 \end{aligned}
$$
for every real interval $I$. In particular $c'N/B\le\operatorname{Var}S\le C' NB$. This concerns the **entire count in its own finite host**.

* [Exponential tilt](tilt.md). Holding one site transparent relates the exponential covariance with its final bit to a return reward in the trace network. We control the latter by solving an inequality for the response to an addition under the count tilt. The trace of the square of the walk Green matrix controls the sum.
* [Width bound](score.md). The response to fresh sleep decisions captures a constant fraction of the volume. A level-crossing inequality retains that response after clipping the count to a high-probability interval.
* [Limiting variance per site](finite-size.md). The error in the mean at one site is bounded by the difference of the two Green diagonals there. Together with a smooth partition of the region near the cuts this gives a comparison with independent counts. For some $c>0$ and $0<\nu<\infty$ depending only on the dimension and sleep rate, whenever $d\ge5$,
$$
  L^{-d}\operatorname{Var} S=\nu+O(L^{-c}),\qquad
  L^{-d/2}(S-\mathbb E S)\ \Longrightarrow\ \mathcal N(0,\nu).
$$
* [Normal approximation](clt.md). Filling a neighborhood makes the response to an insertion harmonic there. This localizes an integration-by-parts identity. For every fixed $d\ge5$ and fixed $0<\lambda<\infty$ we obtain
$$
     (S-\mathbb E S)/\sqrt{\operatorname{Var} S}\ \Longrightarrow\ \mathcal N(0,1).
$$


## Consequences

Suppose along any subsequence $(S-a_L)/b_L$ with deterministic $b_L>0$ converges in law to the distribution with cumulative probability $\exp(-e^{-x})$. Tightness and the width bound imply $b_L\ge c'\sqrt{N/B}$ along that subsequence. Indeed an interval of fixed length in the normalized coordinates must eventually carry probability at least $1-\delta$.

In contrast, we must have $b_L=o(\sqrt{NB})$. Otherwise pass to a further subsequence with $b_L\ge c''\sqrt{NB}$. Since $\sqrt{NB}/L^2\to\infty$, the exponential bound applies at $t=\pm1/b_L$, giving uniformly bounded expectations of both exponentials of the mean-centered normalized count. Hence this centered sequence is tight and the deterministic differences $(\mathbb E S-a_L)/b_L$ stay bounded. In particular $\mathbb E\exp((S-a_L)/b_L)$ stays bounded. By truncation this would give a finite exponential moment at one for the Gumbel law. Its upper tail is asymptotic to $e^{-x}$, a contradiction.

The consequences depend on the dimension.

* **$d\ge5$:** no such normalization exists. Moreover $(S-\mathbb E S)/\sqrt N$ is tight with only nondegenerate subsequential limits. Every limit has a Gaussian upper bound on both tails, by using the exponential estimate at each fixed multiple of $1/\sqrt N$ and optimizing in that multiple. The independent-box comparison proves convergence to a single nondegenerate normal law and gives a power rate for the variance per site. The separate response proof works even before identifying the limiting variance.
* **$d=4$:** any Gumbel normalization would require
$$
          b_L\ge c' L^2/\sqrt{\log(2L)},\qquad
          b_L=o(L^2\sqrt{\log(2L)}) .
$$
* **$d\le3$:** these estimates do not settle the question.

## Relation to previous work and verification

[Kuang, #9041](https://github.com/OpenRSI-Foundation/physics-commons/issues/9041) excludes Gumbel scaling at or below the square root of surface area for $d\ge2$. The new estimates cover all larger scales in $d\ge5$. [Junge, Kaufman and Meisel](https://arxiv.org/abs/2604.04747) obtain a Gumbel law on the complete graph in a regime of sink probabilities. This graph has a different Green matrix.

We use the comparison, reward and response results specified with the proofs from [ARW-Critical](https://github.com/nitromannitol/ARW-Critical/tree/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a), **AI-generated text, unverified**, following the [collection's citation guidance](https://nitromannitol.github.io/ai-mathematics.html). Its volume-order theorem for cubes in the infinite-volume wired law is distinct from the present finite-host estimates. See the [research and audit record](log.md) for precise dependencies.

Run **python3 -IB verify.py** from this directory with Python 3.11 and its standard library. The exact finite calculations check signs and normalization in (5), (8) and (14). See [recorded output](check.txt). The proof is analytic.

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing and checks. See [licensing](LICENSE.md).
