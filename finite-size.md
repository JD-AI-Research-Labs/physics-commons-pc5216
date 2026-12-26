# A limiting variance per site and Gaussian fluctuations

For every fixed $d\ge5$ and $0<\lambda<\infty$ there are $\nu=\nu(d,\lambda)\in(0,\infty)$ and $c>0$ such that the stationary count $S_L$ on the cube $[1,L]^d$ with killing at exit satisfies
$$
     \frac{\operatorname{Var} S_L}{L^d}=\nu+O(L^{-c}),\qquad
     \frac{S_L-\mathbb E S_L}{L^{d/2}}\ \Longrightarrow\ \mathcal N(0,\nu).
                                                                    \tag{F1}
$$
This strengthens the variance order and identifies a single limit. We compare the count with independent counts on smaller cubes after smoothly removing a narrow region around each cut.

Write $P_D$ for the killed walk matrix on a finite set $D$, $G_D=(I-P_D)^{-1}$ and $\pi_D$ for the wired stationary law. Omit the subscript when clear. Our inputs are the [exponential tilt](tilt.md), the [width bound](score.md), and the finite-network facts specified below from [ARW-Critical, volume](https://github.com/nitromannitol/ARW-Critical/blob/ba9ff0c6878d8b4bc0741859bd93dfb69c22888a/supplementary/stationary-state/volume.tex), an AI-generated, unverified manuscript. The first two estimates give
$$
   \operatorname{Var}S_L\asymp L^d,\qquad
   \mathbb E|S_L-\mathbb E S_L|^4\le C L^{2d},                     \tag{F2}
$$
the latter by taking the exponential parameter $\pm c_0 L^{-d/2}$.

## 1. The error at a single site

For $i\in U\subset V$,
$$
 0\le \pi_V(\eta_i)-\pi_U(\eta_i)\le G_V(i,i)-G_U(i,i).              \tag{F3}
$$
We use the comparison from volume, §2, which orders the stationary laws stochastically when internal transition probabilities increase entrywise, with killing adjusted accordingly. This comparison permits self-loops and applies to different hosts by adjoining isolated sites to the smaller one. In particular it gives the first inequality.

Use the transparent-site experiment of [§3 of the tilt proof](tilt.md#3-holding-one-site-transparent). Hold one active particle at $i$, sending every excess arrival on a jump until the complement is stable. Its law is stationary for the trace matrix with entries $P_{xy}+P_{xi}P_{iy}$ off $i$. The two trace matrices are ordered entrywise on the common sites, so couple the two trace outputs in order there. Use common fresh arrival lists and directions for the two releases, killing at exit from the respective hosts.

With the returns held back, let $F(k)$ count the returns after sending $k$ outgoing jumps from $i$ and stabilizing the complement. Then $F_V(k)\ge F_U(k)$ for every $k$, by the first-excess comparison of cumulative departures. The transparent release, in which sleep at $i$ is disabled, has
$$
       n=\min\{k\ge1:F(k)<k\}-1
$$
returns. Its mean is $G_D(i,i)-1$ in each host $D$. Indeed the first jump is followed by a stationary trace addition if it goes to an internal site, with one return counted per trace jump through $i$. Expected marked jump counts in a stationary addition agree with those of the ordinary killed walk, by stationarity and conservation.

In the actual release the conditional probability of ending with a sleeper at $i$ is
$$
             H=1-(1+\lambda)^{-\#\{0\le k\le n:F(k)=k\}} .
$$
We have $n_V\ge n_U$, and all indices $k\le n_U$ already satisfy $F_U(k)\ge k$. No new equality can arise at such an index by increasing $F$. Thus $H_V-H_U\le n_V-n_U$. Taking expectations proves (F3).

If every site of $V$ at distance less than $r$ from $i$ is included in $U$, then
$$
             \pi_V(\eta_i)-\pi_U(\eta_i)\le C r^{2-d}              \tag{F4}
$$
for $r\ge1$, by the strong Markov property at first exit from $U$ and $G_V(x,y)\le C(1+|x-y|)^{2-d}$. Exit from $V$ itself contributes zero. This last distinction permits a patch to meet an actual wall of the host.

## 2. A smooth test in a small host

Write $F_f=\sum_i f_i\eta_i$. Suppose $D$ is a finite host of diameter at most $C_0 h$, $h\ge1$, and $f$ is the restriction to $D$ of a function on $\mathbb R^d$ taking values in $[0,1]$ with first and second derivatives bounded by $C_0/h$ and $C_0/h^2$. No vanishing at the boundary is required. Then
$$
                          \operatorname{Var}_{\pi_D} F_f\le C h^d. \tag{F5}
$$
The constant may depend on $C_0$. Here and below let $\kappa=(I-P)\mathbf1$.

Start from $\xi\sim\pi_D$, add one active per site and stabilize to $\eta$. The new state is independent of the old one and has the same law, by exact sampling. Write $N_j$ for departures from $j$ during these additions. We use the reward lemma of volume, §2, and the one-bit proposition of §3, which give
$$
 0\le -\operatorname{Cov}(N_j,\eta_i)
      \le G_{ji}+\sum_{k\ne i}G_{ik}G_{ki}G_{kj}.                   \tag{F6}
$$
Indeed the departure reward at $j$ has walk potential $G_{\cdot j}$, and the input of one per site attains the saturation covariance. The walk in our host is symmetric.

Let $w=(I-P)f$. Summing $f$-drops over jumps, with $f=0$ at the sink, gives
$$
    \sum_j w_j N_j=\sum_i f_i+F_f(\xi)-F_f(\eta)+M ,
$$
where $M$ sums the centered increments $f(\text{destination})-(Pf)(\text{source})$. At $j$ their conditional second moment is at most $C(h^{-2}+\kappa_j)$ by the first derivative bound. By stationarity and conservation $\mathbb E N_j=(G\mathbf1)_j$. Orthogonality thus gives
$$
  \mathbb E M^2\le C\sum_j (G\mathbf1)_j(h^{-2}+\kappa_j)\le C h^d.
$$
Here $G\kappa=\mathbf1$ and $\|G\mathbf1\|_\infty\le C h^2$ by the exit time bound. Pairing opposite directions in the full lattice before allowing for missing neighbors gives $|w_j|\le C(h^{-2}+\kappa_j)$ by the second derivative bound. Hence $\|G|w|\|_\infty\le C$. Applying (F6) and $\sup_i\sum_k G_{ik}^2\le C$ gives
$$
 \left|\operatorname{Cov}\left(\sum_j w_j N_j,F_f(\eta)\right)\right|
 \le \sum_{i\in D}f_i\left((G|w|)_i+\sum_k G_{ik}^2(G|w|)_k\right)
 \le C h^d .
$$
Taking covariance with $F_f(\eta)$ in the drop identity and using Cauchy–Schwarz on the martingale term proves (F5).

## 3. Smooth patches on a large host

Let $r$ take values in $[0,1]$ on $\mathbb R^d$ and satisfy the same derivative bounds at scale $h$. Suppose its support in a finite host $V$ can be covered by $m$ lattice cubes of side $h$ (take $h$ integral). We claim
$$
       \mathbb E_{\pi_V}|F_r-\mathbb E_{\pi_V}F_r|
               \le C\left(\sqrt{m h^d}+m h^2\right).                \tag{F7}
$$
Take a smooth nonnegative partition of unity subordinate to cubes of radius $2h$ in maximum norm centered at $hz$, $z\in\mathbb Z^d$. For example normalize translates of a fixed smooth bump at scale $h$ which is positive on the unit cube about zero and supported in the cube of radius two. Multiply $r$ by the partition functions, obtaining at most $C m$ nonzero tests on $V$ with the derivative bounds of §2. For the patch at $hz$ use the host $D_z=V\cap\{x:\|x-hz\|_\infty\le4h\}$. Color $z$ by its coordinates modulo 12. Within each color these hosts are separated by an omitted layer.

Work separately with each color. The wired law on the union of its hosts is the product of their wired laws, and it couples below $\pi_V$ by stochastic order. At every site in a patch, all omitted sites of $V$ are at distance at least $h$. Hence by (F4) the expected change of its weighted count is bounded by $C h^d h^{2-d}=C h^2$. Centering doubles this bound at most. In the product law the variance of the sum of the tests of this color is at most $C m h^d$ by (F5) and independence. Use the triangle inequality for first absolute moments over the fixed number of colors. This proves (F7) without requiring any coupling across colors.

## 4. Two sizes and a common comparison

Fix $\theta>0$ so small that $d(1+\theta)/2<d-2$, and choose $a$ with
$$
                  \frac{d(1+\theta)}{2(d-2)}<a<1 .
$$
Compare a cube of side $T\asymp L^{1+\theta}$ with $q^d$ independent cubes of side $L$, $q=\lfloor T/L\rfloor$. Use the natural subdivision of its subcube of side $qL$. Set $h=\lfloor L^a\rfloor$. Let $Z_T=S_T-\mathbb E S_T$ and $Z_L^{(j)}$ be independent copies of $Z_L$ indexed by the small cubes. There is a coupling with
$$
     \mathbb E\Big|Z_T-\sum_j Z_L^{(j)}\Big|
        \le C T^{d/2}\left[
              \sqrt{h/L+L/T}+T^{d/2}h^{2-d}\right]
        \le C T^{d/2} L^{-c_1}                                     \tag{F8}
$$
for some $c_1>0$.

For each small cube choose a smooth cutoff in $[0,1]$ which vanishes within distance $h$ of the faces and outside the cube, and is one at distance $2h$ or more inside. Take products of one-dimensional cutoffs, with derivatives as in §2. Let $\chi$ be their sum. The two samples can be coupled so that the centered $\chi$-counts differ in $L^1$ by at most $C T^d h^{2-d}$. For example use a common lower wired sample on the union of the small cubes trimmed by one layer on every face. Its law is the product of the trimmed laws. It couples below the full sample and also below the independent small samples, using the two couplings conditionally on the lower sample. At every tested site apply (F4) to both comparisons with distance at least $h/2$ for large $L$, then center.

It remains to control the centered $1-\chi$ counts. In the full cube their support is covered by
$$
                    m\le C (T/h)^d (h/L+L/T)
$$
cubes of side $h$. Indeed there are $O(T/L)$ interfaces in each coordinate and leftover strips of width at most $L$ at the ends. Apply (F7). In the independent small cubes use the same estimate with the small cubes viewed as separated components of one host, translating them apart and translating their cutoffs with them. The cover has the same bound, since only the interfaces are needed. This proves (F8).

By (F2), the two terms being compared in (F8), divided by $T^{d/2}$, have bounded fourth moments, using independence to expand the fourth moment of the sum. Interpolation gives an $L^2$ error $O(L^{-c_1/3})$ for these normalized variables. Hence, with $v_L=L^{-d}\operatorname{Var} S_L$,
$$
                  |v_T-(qL/T)^d v_L|\le C L^{-c_1/3}.
$$
The scaling factor differs from one by $O(L/T)$. Choosing the same $T=\lfloor L^{1+\theta}\rfloor$ for all integer sides in $[L,2L]$ therefore gives $\sup_{L\le l\le 2L}|v_l-v_L|\le C L^{-c}$ for some $c>0$. The estimates are uniform for fixed comparison constants in $T\asymp l^{1+\theta}$. Summing over dyadic intervals proves convergence with this power rate, and (F2) gives $0<\nu<\infty$.

Finally for arbitrary large $T$ take $L=\lfloor T^{1/(1+\theta)}\rfloor$. The variance of the independent sum divided by $T^d$ tends to $\nu$ and the sum of its individual fourth moments divided by $T^{2d}$ is $O((L/T)^d)=o(1)$. The independent array central limit theorem and (F8) prove (F1).
