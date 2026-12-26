# A lower bound on the width of the finite-box law

Use the notation of [the tilt proof](tilt.md) for a lattice box of side $L$ in dimension $d\ge4$. Write $s=\lambda/(1+\lambda)$, $u=1-s$ and
$$
     B=\begin{cases}\log(2L),&d=4,\\1,&d\ge5.\end{cases}
$$
There are constants $\delta,c>0$ depending only on $d,\lambda$ such that for every real interval $I$ and sufficiently large $L$
$$
 \boxed{\Pr_\pi(S\in I)\ge1-\delta\quad\Longrightarrow\quad
                      |I|\ge c\sqrt{N/B}.}                          \tag{10}
$$
The width conclusion is in probability. A lower bound on variance alone would allow the variance to be carried by a set of vanishing probability.

We adapt the sleep response of [ARW-Critical, lower, §§4–6](https://github.com/nitromannitol/ARW-Critical/blob/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a/results/04-hyperuniformity-fails-in-high-dimensions/lower.tex) to the entire finite-box count. The boundary drive is as in [volume, §5](https://github.com/nitromannitol/ARW-Critical/blob/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a/supplementary/stationary-state/volume.tex). Both are AI-generated, unverified manuscripts. We detail the cited inputs and the transfer to a truncated test.

## 1. Response and lost mass

Start from stationarity. Add a vector $h$ of active counts independent of the starting state and stacks. Write $n_i$ for the number of arrivals at $i$, including the inputs, and $\eta$ for the stationary output. For $i$ occupied, force that sleeper alone to jump, then stabilize with fresh instructions. Call the result $\eta^{(i)}$. Do nothing at a vacancy. Write $D_i=S(\eta)-S(\eta^{(i)})$, the number lost. Write $R_i(\eta)$ for the conditional expected exits on an ordinary addition at $i$.

Use the sleep-trial score $Z$ from the covariance lemma in §5 of the lower-bound manuscript, summed over all sites. In the arrival representation this is the sum of the Bernoulli sleep bits minus $s$ per arrival. At fixed $h$ the cited identities give
$$
  \mathbb E Z=0,\quad\mathbb E Z^2=su\sum_{x,j}h_xG_{xj},\qquad
  \mathbb E[Z f(\eta)]=u\sum_i\mathbb E[
          \mathbf1_{\{n_i>0\}}(f(\eta)-f(\eta^{(i)}))] .            \tag{11}
$$
They hold for every real test, with no derivative of $f$. In that proof only a last arrival can affect the final solution when the sleep bit is changed. The second lemma in the same section gives expected jump counts in the forced experiment at $j$ at least $s G_{ij}/G_{ii}$. Multiplying by the one-step killing probabilities $\kappa=(I-P)\mathbf1$ gives
$$
            \mathbb E D_i\ge s/G_{ii}\ge c_0>0 .                   \tag{12}
$$
The upper comparison used there is also pathwise for exits. In the ordinary addition one can first perform the forced stabilization with the extra particle held back, since the first compulsory jump is available. Additional legal topplings cannot reduce the number of exits from the box. In particular $\mathbb E[D_i\mid\eta]\le R_i(\eta)$.

## 2. A boundary drive with bounded cost per site

Take independent Poisson inputs of means $T\kappa_j$, $T=C_* B$. Then $\mathbb E n_i=T$ by symmetry, stationarity and $\kappa^{\mathsf T}G=\mathbf1^{\mathsf T}$. We claim that $C_*$ can be fixed large enough for
$$
                   \mathbb E[\mathbf1_{\{n_i=0\}}D_i]\le c_0/4    \tag{13}
$$
at every site. For $\tau\in(0,1/2]$ use the penalty proposition in §5 of the lower-bound manuscript with $A=V$, reward one per jump into $i$ and second reward one per exit. The two walk potentials are at most $G_{ji}$ and exactly one, respectively, and the second is zero at the sink. Multiply by $e^{-\tau h_i}$ and average over $h$. Thus
$$
   \mathbb E[e^{-\tau n_i}R_i(\eta)]
                \le\mathbb E e^{-\tau n_i}
                              +\tau\sum_jG_{ij}G_{ji}
                \le\mathbb E e^{-\tau n_i}+C\tau B .
$$
Here the free Green bound gives the row sum of squares. Choose $\tau=c_1/B$ with $c_1$ small.

For completeness freeze $i$ and count marked exits into it from $U=V\setminus\{i\}$. This undercounts arrivals beyond the direct input. Starting $U$ in its own stationary law can only increase the transform since arrivals increase with initial sleeper bits and the restricted full stationary law stochastically dominates that law. For $x\in U$ let $p_x=G_{xi}/G_{ii}$ and $H_x=\sum_{j\in U}G^U_{xj}p_j^2/p_x$, taken zero for $p_x=0$. Here $G^U$ is killed also on entering $i$. Use the marked-exit ratio theorem in §4 of the lower-bound manuscript with $\theta=1-e^{-\tau}$. For each input at $x$ it bounds the multiplication factor of the marked-exit transform by $1-\theta p_x e^{-4\theta H_x}$, uniformly in the earlier input vector. Poisson averaging therefore gives
$$
 \mathbb E e^{-\tau n_i}
 \le\exp\left[-T\theta\left(\kappa_i+
                    \sum_{x\in U}\kappa_x p_x e^{-4\theta H_x}\right)\right].
$$
The parentheses are bounded below by $1/G_{ii}-4\theta\sum_{j\in U}p_j^2$ since $\kappa^{\mathsf T}G=\mathbf1^{\mathsf T}$ and $G^U\le G$ on $U$. This is uniformly positive for $c_1$ sufficiently small. Take $C_*$ large to prove (13), using fresh forced instructions independent of the earlier record given $\eta$.

## 3. Crossing levels of the count

For each integer $k$,
$$
              \Pr(S-D_i< k\le S)\le \Pr(S=k).                     \tag{14}
$$
Indeed, let $S'$ be the new stationary count after an ordinary addition, coupled so that its exits dominate $D_i$. Then $S'\le S+1-D_i$. On the event on the left we have $S'\le k$. Also $S<k$ implies $S'\le k$. Subtracting the probability of the latter disjoint event and using stationarity gives (14).

Set $f(\eta)=\sum_{k\in I\cap\mathbb Z}\mathbf1_{\{S(\eta)\ge k\}}$. The mean loss of response from replacing $S$ by $f$ in the forced experiment is at most $\Pr(S\notin I)$, by (14) summed over omitted levels. Therefore if the hypothesis in (10) holds with $\delta=c_0/4$, (12) and (13) give
$$
        \mathbb E[Zf(\eta)]\ge u N c_0/2.
$$
But (11) gives $\mathbb E Z^2=su NT$ after averaging, and the range of $f$ is at most $|I|+1$. Cauchy–Schwarz proves (10), absorbing the additive one for large $L$.
