# Two-sided exponential tilt of the stationary count

We prove a bound for the actual finite box, with no passage to the infinite-volume wired law. Write $V=[1,L]^d\cap\mathbb Z^d$, $N=L^d$, $P$ for simple random walk killed at exit, $G=(I-P)^{-1}$ and $S$ for the total number of particles under the stationary law $\pi$. For constants $c,C>0$ we prove
$$
     \boxed{\log\mathbb E_\pi e^{t(S-\mathbb E_\pi S)}
        \le C t^2\operatorname{tr}(G^2)
          \quad\text{for } |t|\le c/L^2.}                         \tag{1}
$$
In particular $\operatorname{tr}(G^2)\le C N$ for $d\ge5$ and $\operatorname{tr}(G^2)\le C N\log(2L)$ for $d=4$. These follow from the free Green bound $G_{ij}\le C(1+|i-j|)^{2-d}$ in dimensions at least three. In lower dimensions (1) is still valid, but the trace can be of order $L^4$.

## 1. Operator inputs

We adapt the one-bit argument of [ARW-Critical, volume, §§2–3](https://github.com/nitromannitol/ARW-Critical/blob/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a/supplementary/stationary-state/volume.tex), an AI-generated, unverified manuscript. We give the tilt argument in detail. Most of it takes place on a general finite transient network, also allowing loops and labeled parallel edges. For this part $P,G,V,\pi$ refer to the current network. Let $s_i=\lambda_i/(1+\lambda_i)$ and $u_i=1-s_i$ at each site. A stable state $\eta$ consists of bits, with $S(\eta)=\sum_i\eta_i$. Matrices act on measures from the left. With $A_i$ the operation of adding one active at $i$ and stabilizing, put
$$
 B_i=\sum_j P_{ij}A_j+(1-\sum_jP_{ij})I .
$$
Thus $B_i$ first sends the added particle on a jump. Both operations preserve $\pi$, which is the terminal law from one active per site. This is the stationary sampler of [Levine and Liang](https://arxiv.org/abs/2110.14008). The same facts apply to trace walks below.

For clarity we specify the finite comparison facts from §2 of the cited volume manuscript. For a measure $\nu$ use its two slices $\nu_i^0,\nu_i^1$ on the complement of $i$, and let $e_i$ insert an empty site. Let $C_i$ send one particle on its first jump from $i$ and stabilize off $i$ with **all** outcomes returning to $i$ discarded. In particular with initial state from slice 1, the particle being routed is the removed sleeper. Set
$$
 Q_i\nu=e_i(\nu_i^0-(u_i/s_i) C_i\nu_i^1).
$$
The identities used are $Q_i\pi=0$ and $(A_i-B_i)(I-Q_i)=0$. If $\nu\ge0$ and $Q_i\nu\ge0$ entrywise at every site, then $A_j\nu$ dominates $\nu$ in stochastic order for every $j$. For any nonnegative reward on jumps with walk potential $q$ (expected total before killing), write $F_q=\sum_i q_i\eta_i$ and $\ell_j(\eta)$ for its expected total in $B_j$ from $\eta$. Then $\ell_j$ is increasing in the bits and
$$
       \langle F_q,(A_j-B_j)\nu\rangle=s_j\langle\ell_j,Q_j\nu\rangle .
                                                                    \tag{2}
$$
These are respectively the projection, increase and charge identities there. In (2) only the values of $\ell_j$ on vacant $j$ are used. Indeed on a vacancy the first sleep fills it, while compulsory jumping costs the expected reward by conservation. The mean of $\ell_j$ in stationarity is $q_j$, by the same conservation identity.

For a real nondecreasing function $f$ of the total mass write $\pi_f=f(S)\pi$. Then $Q_i\pi_f\le0$. Use $Q_i\pi=0$ and note that along any retained path of $C_i$ the initial mass, including the removed sleeper, is at least the terminal mass. Applying the positive cone comparison to $M\pi-\pi_f$ with a large constant $M$ gives
$$
               \langle H,(I-A_j)\pi_f\rangle\ge0                 \tag{3}
$$
for every increasing $H$, also with $B_j$ in place of $A_j$. In particular $\operatorname{Cov}_\pi(f(S),H)\ge0$. For this last conclusion one can directly apply the positive cone comparison successively to $M\pi-\pi_f$ since the cone is preserved by additions and adding one particle per site maps every input law to $\pi$.

## 2. A response bound for the tilted law

Take $t\ne0$, $\sigma=\operatorname{sign}t$, $f(a)=\sigma e^{ta}$, where $a$ is total occupation. Write $Z=\mathbb E_\pi e^{tS}$ and
$$
       D_j=\langle F_q,(I-A_j)\pi_f\rangle\ge0.
$$
This vector measures the covariance of the conditional mean reward of one extra addition with $f(S)$. Indeed from state $\eta$ the expected reward in $A_j$ is $q_j+F_q(\eta)-(A_j^* F_q)(\eta)$ by walk balance. Likewise
$$
          \mathbb E_\pi[e^{tS}\ell_j]=q_j Z+\sigma(PD)_j.          \tag{4}
$$
We claim the componentwise inequality
$$
                 ((I-P)D)_j\le |1-e^{-t}|\,q_j Z+(1-e^{-t}) (PD)_j.             \tag{5}
$$
By (2) its left side equals $-s_j\langle\ell_j,Q_j\pi_f\rangle$. By $Q_j\pi=0$ this is $u_j$ times the expected product, over stationary inputs occupied at $j$ and retained paths of the release operation $C_j$, of the two factors below.
$$
        f(S_{\rm before})-f(S_{\rm after}),\qquad
                   \ell_j(\eta_{\rm after}).
$$
Both are nonnegative. Leave the sleeper at $j$ in place and send an extra particle on the same jump. On the retained paths this gives exactly the same state with the sleeper restored, so the second factor can only increase. With $\xi\sim\pi$ and $\eta$ the result of $B_j$ on $\xi$, the first factor on those paths is now
$$
                   e^{-t}\big(f(S(\xi)+1)-f(S(\eta))\big).
$$
This is nonnegative on **all** paths by mass conservation. Drop both restrictions and the prefactor $u_j\le1$. Use $f(S(\xi)+1)=e^t f(S(\xi))$ and (3) for $B_j$ with the increasing function $\ell_j$. The resulting upper bound is
$$
 e^{-t}(e^t-1)\mathbb E_\pi[f(S)\ell_j]
             =(1-e^{-t})\big(\sigma q_j Z+(PD)_j\big).
$$
This proves (5). For both signs it implies
$$
                 (I-(1+b_*)P)D\le b_*\,q Z,
             \qquad b_*=|1-e^{-t}| .               \tag{6}
$$
It follows directly by bounding the signed coefficient of $PD$ above by its absolute value. No assumption on the sign of a centered reward under the tilted law is necessary.

## 3. Holding one site transparent

Return to the lattice box and fix $i$. Use the construction of §3 of the volume manuscript. Hold one active at $i$ and route every other arrival there immediately on a jump, stabilizing the complement $U$. This gives the stationary output $\xi$ on $U$ for the traced walk
$$
        \widetilde P_{jk}=P_{jk}+P_{ji}P_{ik},\qquad
        \widetilde G=G|_{U\times U}.
$$
Mark all two-step edges through $i$ and use one unit of reward per mark. The walk potential on $U$ is $q_j=G_{ji}$. The first step of a release from $i$ itself is unmarked. Write $S_0=S(\xi)$. Continue with the held particle and fresh stacks, obtaining the original box output and count $S$. We have
$$
       S\le S_0+1,\qquad
                S\ge S_{\rm tr},\quad S_{\rm tr}\stackrel{d}= S_0.       \tag{7}
$$
For the second comparison let the held particle jump, disabling sleep at $i$ throughout and continuing until stabilization. This is a stationary trace addition after the first jump, or no addition for a sink step. The actual release stops no later in the same list of excursions, so it has no more exits.

More explicitly, with the other instructions fixed let $F(k)$ count returns from $k$ outgoing jumps from $i$ with the returns held back. The transparent experiment ends at $K=\min\{k\ge1:F(k)<k\}$ with $n=K-1$ returns. The conditional probability of ending with a sleeper at $i$ is $H=1-u_i^{\#\{0\le k\le n:F(k)=k\}}$. The return counts are nondecreasing in the starting bits off $i$. Increasing these bits increases $n$, while new sleep opportunities can arise only at new indices since at each old index $F(k)\ge k$. Thus $\mathbb E[n-H\mid\xi]$ is increasing. These comparisons use the same arrival lists as in the cited proof.

By (7), with $Z_0=\mathbb E e^{tS_0}$,
$$
  \operatorname{Cov}(f(S),\eta_i)
      \le \operatorname{Cov}(f(S_0+1),H)
                   +|e^t-1|Z_0
      \le e^t\operatorname{Cov}(f(S_0),n)+|e^t-1|Z_0.              \tag{8}
$$
Indeed $0\le\eta_i\le1$ and the mean gap between $f(S_0+1)$ and $f(S)$ is bounded by the gap of expectations against $f(S_{\rm tr})$. The second step uses (3) and its covariance consequence on the trace. By conditioning on the first step, the covariance with $n$ equals $\sum_{x\in U}P_{ix}D_x$ for the marked reward on the trace, by the conditional reward identity preceding (4).

## 4. Resolvent and summation

Put $b_*=|1-e^{-t}|$. The trace matrix is symmetric, nonnegative and transient. For $|t|\le c/L^2$, $c$ small, the inverse in (6) on the trace exists and is nonnegative. Indeed $\|\widetilde G\|_{2\to2}\le\|G\|_{2\to2}\le C L^2$ by symmetry and the maximal mean exit time bound. Thus $b_*\|\widetilde G\widetilde P\|_{2\to2}\le1/2$. Writing $p_x=P_{ix}$ on $U$ gives $\widetilde G p=q$ by symmetry and the Green equation at $i$. Therefore
$$
 p^{\mathsf T}D
   \le b_* Z_0\, q^{\mathsf T}
                 (I-b_*\widetilde G\widetilde P)^{-1}q
   \le 2 b_* Z_0\sum_{j\in U}G_{ji}^2.                              \tag{9}
$$
Use $Z_0\le e^{|t|}\mathbb E e^{tS}$ from (7). Combining (8) and (9) and summing over $i$ gives
$$
       \left|\frac{d}{dt}\log\mathbb E e^{tS}-\mathbb E S\right|
             \le C |t| \sum_{i,j}G_{ij}^2 .
$$
Here $G_{ii}\ge1$ absorbs the constant per site and the covariance in (8) is nonnegative by (3). Integration from zero proves (1).
