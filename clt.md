# A normal limit for the stationary count

Use [the finite box notation](tilt.md) with $d\ge5$, $0<\lambda<\infty$ fixed, side $L$ and volume $N=L^d$. Write $S$ for the stationary count and $\sigma_L^2=\operatorname{Var}_\pi S$. We prove
$$
          \frac{S-\mathbb E_\pi S}{\sigma_L}
                   \ \Longrightarrow\ \mathcal N(0,1).
$$
We use the true box variance. Its order $\sigma_L^2\asymp N$ follows from [the upper estimate](tilt.md) and [the lower estimate](score.md). No limit for $\sigma_L^2/N$ is needed here.

## 1. Response to a bounded derivative

We recall some finite identities to specify the inputs from [ARW-Critical, volume, §2](https://github.com/nitromannitol/ARW-Critical/blob/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a/supplementary/stationary-state/volume.tex), an AI-generated, unverified manuscript. Denote by $\xi\sim\pi$ the initial stable bits and by $\eta_h$ the output of adding deterministic active counts $h$ to $\xi$ and stabilizing. Use $A_h=\prod_j A_j^{h_j}$ for this operation. Matrices act on columns of measures. Write $A_x$ for the one-particle operation at $x$ and $B_j$ for sending an extra particle immediately on a jump from $j$ and stabilizing, including the possibility of a direct loss. Both preserve $\pi$.

For an increasing real function $f$ of the total mass define
$$
     v_f^h(H)=\operatorname{Cov}\big(f(S(\xi)),H(\eta_h)\big).
$$
For any increasing test $H$ of the terminal bits, $v_f^h(H)$ is nonnegative and decreases weakly as $h$ increases. Indeed, as in [§1 of the tilt proof](tilt.md#1-operator-inputs), for a sufficiently large $M$, $(M-f(S))\pi$ lies in the positive cone of that proof. This cone is preserved by additions, which increase its measures in stochastic order. Adding at every site sends every initial law to $\pi$.

Let $F_q(\eta)=\sum_i q_i\eta_i$ for a real vector $q$. Put
$$
 \begin{aligned}
    D_x^h(q;f)&=v_f^h(F_q)-v_f^{h+\delta_x}(F_q),\\
    \ell_j^q(\zeta)&=q_j+F_q(\zeta)-(B_j^* F_q)(\zeta).
 \end{aligned}
$$
In $D_x^h$ and throughout, $\delta_x$ is a unit input. The definition of $\ell$ also allows signed rewards. If $q=G\delta_i$, it is the expected number of jumps from $i$ in $B_j$. If $q=\mathbf1$, it is the expected number of exits from the box in $B_j$. These follow by conservation with expected single-step reward $(I-P)q$. Both functions of $\zeta$ are increasing by the arrival representation.

Here is the identity that will be used to localize the response. Starting from $\xi$, run $B_j$ and then $A_h$. Let $J$ count exits in the first operation alone. Denote by $E$ the event that $\xi_j=1$ and neither operation delivers any particle to $j$, including external inputs of $h$. On $E$, remove the undisturbed sleeper at $j$ from the output of these two operations and call the resulting configuration $\zeta$. Then
$$
 \begin{aligned}
    D_x^h(q;f)&=\sum_j G_{xj} U_j^h(q;f),\\
    U_j^h(q;f)&=u\,\mathbb E\big[
           \mathbf1_E\big(f(S)-f(S-J)\big)\ell_j^q(\zeta)\big],
       \qquad u=1/(1+\lambda).
 \end{aligned}                                                    \tag{C1}
$$
Only values on $E$ are used and $S=S(\xi)$. To verify the identity apply $I-P$ in the $x$ index of $D^h$, obtaining
$$
    \langle F_q,(B_j-A_j) A_h(f(S)\pi)\rangle
       =-s\langle \ell_j^q,Q_j A_h(f(S)\pi)\rangle,\qquad s=1-u.
$$
This is (2) of the tilt proof, valid by linearity since the Green columns span all vectors. The one-site projection intertwines additions with additions off $j$ discarding every input or return at $j$, by the projection identity of volume, §2. On projecting $f(S)\pi$, use $Q_j\pi=0$ to write the vacant slice in terms of occupied starts, removing the sleeper and sending it on a jump without a return. Its terminal mass with the sleeper removed is $S-J$. Thus the negative projection, multiplied by $s$, has weight $u(f(S)-f(S-J))$ in this experiment. Restoring the sleeper until both operations finish has no effect on $E$. This proves (C1).

For increasing $f$ of Lipschitz constant $K$, and $q=\mathbf1$ or $G\delta_i$,
$$
          0\le U_j^h(q;f)\le K q_j .                              \tag{C2}
$$
Indeed, bound the difference by $KJ$, leave the sleeper in place in the test $\ell_j^q$, and drop the restrictions. The expectation of $J$ times this increasing test of the output after both operations is at most $q_j$. To see this condition on the immediate jump of $B_j$. For an internal destination $y$, let $S'$ denote the count after the first operation. Since $J=1+S-S'$ and that first operation preserves stationarity, the covariance of $J$ with the test of the output after both operations is
$$
             v_{\mathrm{id}}^{\delta_y+h}(\ell_j^q)
                  -v_{\mathrm{id}}^h(\ell_j^q)\le 0 ,
             \qquad \mathrm{id}(S)=S.
$$
For a sink step $J=1$. The mean of the test after both operations is always $q_j$ and the mean of $J$ is one.

## 2. Uniform truncation around one site

Write $R_{x,i}(\xi)$ for the expected number of departures at $i$ from adding one particle at $x$ to $\xi$. Then
$$
  v_f^h(R_{x,i})=D_x^h(G\delta_i;f)
                 \le K (G^2)_{xi}\le C K(1+|x-i|)^{4-d}.           \tag{C3}
$$
The equality follows by conservation, and the bounds follow from (C1)–(C2) and the convolution of the free Green estimates. For the last estimate split into the two balls of radius half the separation and dyadic shells beyond them. We will also use
$$
          \sum_{j:|x-j|>b} G_{xj} G_{ji}\le C b^{4-d}
                 \quad(b\ge 2|x-i|+2).                            \tag{C4}
$$
Both estimates are uniform up to the boundary.

Fill the sites of $V$ at distance at most $a\ge1$ from $i$ with one extra input each, writing $h_a$ for this vector. Then
$$
             0\le v_f^{h_a}(\eta_i)\le C K a^{4-d}.                \tag{C5}
$$
Here and below $\eta_i$ as a test means the bit at $i$. To prove this, the function $x\mapsto v_f^{h_a}(R_{x,i})$, extended by zero off the box, is harmonic in the filled set by (C1), since $E$ is empty if $h_j>0$. Its boundary values are bounded by (C3). Moreover $R_{i,i}(\xi)-\xi_i$ is increasing. In the common arrival lists, after $l\ge1$ arrivals at $i$ the number of departures is $l+\xi_i-\beta_i(l)$ where $\beta_i(l)$ is the fresh sleep bit at arrival $l$. The function $l-\beta_i(l)$ is nondecreasing. All arrival counts increase weakly with initial bits, and here the input itself guarantees $l\ge1$. Thus nonnegativity on increasing tests and the maximum principle give (C5).

Consequently $v_f^0(\eta_i)$ differs by at most $CK a^{4-d}$ from a sum of at most $C_d(1+a)^d$ terms $D_x^h(\delta_i;f)$ with $|x-i|\le a$, by telescoping over the sites of $h_a$. For each term one can further truncate (C1) at $|j-x|\le b$ with error at most $C K b^{4-d}$ for $b\ge 2a+6$. Indeed
$$
      \delta_i=G\delta_i-\sum_k P_{ki}G\delta_k
$$
and (C2)–(C4) apply, enlarging the bound by a fixed factor for neighbors. All errors are uniform in $L,i$. First choose $a$ large and then $b$ large depending on $a$.

## 3. Factoring a single summand

Let $W=(S-\mathbb E S)/\sigma_L$, and $g$ be a smooth real function with bounded first two derivatives. First suppose $g'$ is nonnegative and nondecreasing. Put $f(S)=\sigma_L g(W)$. For any fixed bound on the number of inputs in $h$ we prove, uniformly in all sites and such $h$,
$$
 U_j^h(\delta_i;f)=\mathbb E[g'(W)]\, U_j^h(\delta_i;\mathrm{id})+o(1).
                                                                    \tag{C6}
$$
Here $\mathrm{id}(S)=S$.

Two elementary bounds will be useful. For the stationary first operation $B_j$,
$$
                    \mathbb E J^2\le C L^2 .                       \tag{C7}
$$
Indeed $J=1+S-S'$ with $S'$ the count after $B_j$ and $S'\stackrel d=S$. Thus $\mathbb E J^2=1+2\operatorname{Cov}(S,J)$. The covariance is the average, over internal destinations $y$, of $D_y^0(\mathbf1;\mathrm{id})$ (zero contribution at the sink), at most $\max_y\sum_k G_{yk}\le C L^2$ by (C2) and the mean exit time bound.

Next change the initial law to
$$
          \pi_*=\frac{1+g'(W)}{1+\mathbb E g'(W)}\,\pi .
$$
This dominates $\pi$ by the positivity in §1. Couple $\xi_*\ge\xi$ and use the same arrival lists and directions. For any operation with at most $m$ fixed inputs, the expected increase of the number of departures at any specified site is at most $C_{g,m}/\sigma_L$. In fact it equals the sum over successive additions of
$$
          v^h_{g'(W)}(R_{x,i})/(1+\mathbb E g'(W)),
$$
where $h$ denotes preceding inputs. Use (C3) with $K=\|g''\|_\infty/\sigma_L$. The new and old cumulative departures are ordered for the common arrival lists, so this also bounds the probability they differ. Arrivals at any specified site obey the same bound up to a constant by looking at the neighboring departure counts. Initial bits differ with probability $O_g(1/\sigma_L)$ by (C3) and $R_{i,i}-\eta_i$ increasing. Terminal bits are determined by these initial bits, arrivals and departures. All these estimates apply to $B_j$ followed by $h$ by conditioning on the first independent direction. For $J_*$ and $J$ in the first operation the same coupling gives
$$
        J_*\ge J,\qquad \mathbb E(J_*-J)\le C_g L^2/\sigma_L          \tag{C8}
$$
by the argument of (C7) with $g'(W)$ in place of $\mathrm{id}$ in $D_y^0$.

For $q=\delta_i$ the factor $\mathbf1_E\ell_j^q(\zeta)$ in (C1) can be sampled by a bounded mark $M$. Set it to zero off $E$. On $E$, run one further $B_j$ from $\zeta$ obtaining $\zeta'$ and put
$$
                 M=\mathbf1_{\{i=j\}}+\zeta_i-\zeta'_i.
$$
The conditional expectation of the mark given the first two operations is exactly the required factor. We claim the old and new marks can be coupled with the same first operations as in (C8), with
$$
                  \Pr(M_*\ne M)\le C_{g,m}/\sigma_L .               \tag{C9}
$$
The preceding local bounds already control $\mathbf1_E$ and the bit $\zeta_i$. For $\zeta'_i$ the missing sleeper at $j$ needs attention. Use an auxiliary ordinary experiment $A_j$ together with the inputs $h$, conditioned on the first arrival sleep bit $\beta_j(1)=0$. This conditioning costs only $1/u$ in the discrepancy bound for the terminal bit. On starts with $\xi_j=1$ the first arrival at $j$ now sends **two** independent jumps and leaves $j$ vacant. Use the first as the initial jump of $B_j$, defer the second until the first and all of $h$ have been processed. Until any return to $j$ the lists away from $j$ are exactly those of the first two operations. When $E$ holds there has been no such return, so the resulting experiment with the deferred second jump is precisely the required further $B_j$ on the vacant state. The unused lists at $j$ after the first arrival and the second direction are fresh, as are all unused suffixes away from $j$. For clarity one can use shared lists off $j$ and a shared initial jump direction, with independent remaining lists at $j$ for the first two operations and the auxiliary experiment, each list common to the two coupled starts. Agreement of $E$ and of the relevant terminal bits in the two experiments suffices. This proves (C9).

By (C7)–(C9),
$$
 \left|\mathbb E[J_* M_*]-\mathbb E[J M]\right|
       \le C_{g,m}\left(L^2/\sigma_L+L/\sqrt{\sigma_L}\right)=o(1)
$$
since $d>4$. Undoing the change of law gives
$$
           \mathbb E[g'(W) JM]=\mathbb E[g'(W)]\,\mathbb E[JM]+o(1).
$$
Finally Taylor's theorem replaces $f(S)-f(S-J)$ by $g'(W)J$ in (C1) at cost at most $C_g\mathbb E J^2/\sigma_L=o(1)$ for this bounded mark. This proves (C6).

## 4. Normal approximation

For $f$ as in §3, use the two truncations of §2 on $v_f^0(\eta_i)$ and $v_{\mathrm{id}}^0(\eta_i)$, and (C6) on each retained summand. There are boundedly many terms for fixed $a,b$ and every Green entry is uniformly bounded. Taking $L$ large, then letting the truncation errors tend to zero, gives
$$
 \sup_{i\in V}
 \left|v_f^0(\eta_i)-\mathbb E[g'(W)]\,v_{\mathrm{id}}^0(\eta_i)\right|
                           \longrightarrow0.
$$
Sum over $i$ and divide by $\sigma_L^2\asymp N$ to get
$$
                     \mathbb E[Wg(W)]-\mathbb E[g'(W)]\to0.
$$
This holds for every smooth compactly supported $g$ by linearity. In fact one can write $g'$ as the difference of the two bounded nonnegative nondecreasing functions obtained by integrating the positive and negative parts of $g''$ from $-\infty$, and take primitives. These primitives are twice continuously differentiable with bounded first and second derivatives, which suffices throughout.

Since $\mathbb E W^2=1$, the laws are tight and every subsequential limit satisfies this identity with equality on all compactly supported smooth tests. This characterizes the standard normal law. Indeed the distributional derivative of the limiting measure equals minus its product with the coordinate, so after multiplication by $e^{x^2/2}$ the derivative is zero. Normalization gives the claimed limit.
