# The sharp coefficient on an integer ladder

Fix $`H=\mathrm{diag}(h_1,\ldots,h_d)`$ with integer energies normalized to have minimum zero and maximum $`k`$. Let the battery have levels $`0,1,\ldots,L`$ in the same energy units. Write $`s_L^*`$ for the optimal probability of the exact, reference-safe channel in the [model](model.md). Then

```math
\lim_{L\to\infty}L(1-s_L^*)=
\lambda_{\max}(H-U^\dagger H U)
-\lambda_{\min}(H-U^\dagger H U).
```

The limit fixes $`H`$ and $`U`$ while increasing $`L`$. The coefficient depends on the gate, including the degree of its mixing. For example, at qubit energies $`0,1`$ it equals $`2\sqrt b`$, where $`b=|U_{01}|^2`$ is the transition probability. A flat, uniformly clipped battery achieves the inverse-width scale. Shaping its two ends is what attains the coefficient.

Let $`A=H-U^\dagger H U`$, with extreme eigenvalues $`\lambda_+`$ and $`\lambda_-`$ and corresponding unit eigenvectors $`v_+`$ and $`v_-`$. Put

```math
\begin{aligned}
b_\pm &= \langle Uv_\pm|H|Uv_\pm\rangle,\\
a_\pm &= \langle v_\pm|H|v_\pm\rangle,\\
\Delta_A &= \lambda_+-\lambda_-.
\end{aligned}
```

Because $`A`$ is traceless, $`\lambda_-\le0\le\lambda_+`$. For $`[H,U]=0`$ the gate is directly available, so consider $`\Delta_A>0`$ below.

## Lower bound from total-energy cuts

Take any feasible initial and unnormalized outgoing battery distributions $`p_n`$ and $`q_n`$ from the [sector constraints](sector-filter.md). Write $`s=\sum_n q_n`$ and $`\varepsilon=1-s`$. For a system unit vector $`v`$ define

```math
f_v(T)=\sum_i |v_i|^2 p_{T-h_i}
       -\sum_j |(Uv)_j|^2 q_{T-h_j}.
```

Feasibility gives $`f_v(T)\ge0`$ and $`\sum_T f_v(T)=\varepsilon`$. Define cumulative sums $`F_v(m)=\sum_{T\le m}f_v(T)`$. The supports lie in $`0\le T\le L+k`$. In particular, $`F_{v_-}(m)-F_{v_+}(m)\le\varepsilon`$ for each cut.

Summing this difference over $`m=0,\ldots,L+k-1`$ gives a difference of first moments. Indeed, each $`f_v(T)`$ with $`0\le T\le L+k`$ appears $`L+k-T`$ times, so the total masses cancel. The two battery moments also cancel in the first-moment difference, leaving

```math
\begin{aligned}
\sum_{m=0}^{L+k-1}(F_{v_-}(m)-F_{v_+}(m))
&=\sum_T T(f_{v_+}(T)-f_{v_-}(T))\\
&=(a_+-a_-)-s(b_+-b_-)\\
&=\Delta_A+\varepsilon(b_+-b_-).
\end{aligned}
```

Thus for $`L>0`$ the finite lower bound is

```math
1-s_L^*\ge\frac{\Delta_A}{L+k-(b_+-b_-)}.
```

The denominator is positive since $`|b_+-b_-|\le k`$. This proves the lower limit with coefficient $`\Delta_A`$. The scalar sector inequality applies to mixed battery states, so the lower bound already covers them.

## A ramped battery attains the coefficient

Choose an integer $`m`$ growing with $`L`$ such that $`m/L\to0`$, for example $`m=\lceil\sqrt L\rceil`$. On the battery lattice define unnormalized weights

```math
\widetilde q_n
=\max\left\{0,\min\left(1,\frac{n-k}{m},\frac{L-k-n}{m}\right)\right\},\qquad{}
\widetilde p_n=\widetilde q_n+e_n.
```

All weights outside the ladder are zero. The profile has a rising ramp, a plateau and a falling ramp, with knots at $`k,k+m,L-k-m,L-k`$. For each $`n`$ within distance $`k`$ of any knot set $`e_n=k/m`$. At other points on the rising ramp set $`e_n=\lambda_+/m`$. At other points on the falling ramp set $`e_n=-\lambda_-/m`$. Set $`e_n=0`$ elsewhere. All corrections are nonnegative.

To check a sector $`T`$, first suppose $`[T-k,T]`$ lies in the ladder and touches no knot. With slope $`c`$ of the profile in this interval,

```math
U^\dagger\mathrm{diag}(\widetilde q_{T-h_j})U
-\mathrm{diag}(\widetilde q_{T-h_i})
=cA.
```

Each diagonal correction $`e_{T-h_i}`$ is at least the largest eigenvalue of $`cA`$. This follows from the ramp choice and $`|\lambda_\pm|\le k`$. If the interval touches a knot, every $`T-h_i`$ is within distance $`k`$ of a knot. The profile is Lipschitz with constant $`1/m`$, and in this interval its range is at most $`k/m`$. The difference of the two diagonal conjugates above is therefore bounded above by $`(k/m)I`$, which the uniform correction covers. If the interval spills outside the ladder, all its $`\widetilde q_{T-h_i}`$ vanish by the margins in the profile. The corresponding sector condition then holds from $`\widetilde p_n\ge0`$.

The sector inequalities are homogeneous. Divide both arrays by $`Z=\sum_n\widetilde p_n`$ to get an initial distribution and an admissible outgoing array. Each ramp contains $`m+O(k)`$ lattice points. The corners occupy $`O(k)`$ points and their corrections total $`O(k^2/m)`$. Consequently

```math
\sum_n e_n=\Delta_A+O(k^2/m),\qquad{}
Z=L+O(m+k),\qquad{}
1-s=\frac{\sum_n e_n}{Z}.
```

Keeping $`k`$ fixed and taking $`m=\lceil\sqrt L\rceil`$ proves the upper limit. The failure comes from two ramps with integrated costs $`\lambda_+`$ and $`-\lambda_-`$, while corrections at the knots vanish in the limit.

## Exact finite benchmarks

For a nonzero $`U_{ji}`$ the sector inequality on input label $`i`$ implies $`p_{n+h_j-h_i}\ge |U_{ji}|^2q_n`$. Thus the active shift extremes constrain where $`q_n`$ can have support. At the shortest ladders allowing positive success, this can leave a single outgoing level.

### Qubit rotation on levels $`0,1,2`$

Let $`H=\mathrm{diag}(0,1)`$ and $`b=|U_{01}|^2>0`$, with $`a=1-b`$. Both shifts $`+1`$ and $`-1`$ are active. For $`L<2`$ success is zero, while for $`L=2`$ only $`q_1=s`$ can be nonzero. The two relevant sector tests are rank-one inequalities and become

```math
\begin{aligned}
s(a/p_1+b/p_0)&\le1,\\
s(a/p_1+b/p_2)&\le1.
\end{aligned}
```

At the optimum one may take $`p_0=p_2`$ by reflection and averaging, or by minimizing the larger of $`1/p_0`$ and $`1/p_2`$ at fixed $`p_0+p_2`$. Cauchy–Schwarz then gives

```math
s_2^*=\frac{1}{(\sqrt{1-b}+\sqrt{2b})^2}.
```

At $`b=1`$ the formula is interpreted using $`p_1=0`$, where that level is unconstrained. At $`b=0`$ the gate conserves system energy and succeeds deterministically on any ladder. For a Hadamard gate, $`b=1/2`$ and $`s_2^*=2/(1+\sqrt2)^2`$. The large-ladder coefficient is $`2\sqrt b`$ because $`A`$ is the difference of the projectors onto $`|1\rangle`$ and $`U^\dagger|1\rangle`$, whose overlap magnitude is $`\sqrt{1-b}`$.

### Qutrit Fourier gate on levels $`0,1,2,3,4`$

Let $`H=\mathrm{diag}(0,1,2)`$ and $`U=F_3`$, the discrete Fourier transform. The active shifts include $`\pm2`$, so $`L=4`$ is the shortest allowed ladder, and only $`q_2=s`$ can be nonzero. Each sector test at $`T=2,3,4`$ is a diagonal matrix dominating a rank-one term of squared component magnitudes $`s/3`$. Equivalently, each of the three consecutive triples of initial probabilities satisfies

```math
\frac{s}{3}\left(\frac1{p_t}+\frac1{p_{t+1}}+\frac1{p_{t+2}}\right)\le1,
\qquad{} t=0,1,2.
```

For fixed $`p_2=c`$, the largest triple sum is at least the average of the two outer triple sums, which is at least $`1/c+8/(1-c)`$. Taking the four outer probabilities equal attains the bound in all three sectors. Minimizing over $`c`$ gives $`c=1/(1+\sqrt8)`$ and

```math
s_4^*=\frac{3}{(1+2\sqrt2)^2}.
```

Here $`A`$ has eigenvalues $`-\sqrt2,0,\sqrt2`$. In fact $`\mathrm{Tr}A=\mathrm{Tr}A^3=0`$ and $`\mathrm{Tr}A^2=4`$, using $`|(F_3)_{ji}|^2=1/3`$ in the mixed traces. Thus $`L(1-s_L^*)\to2\sqrt2`$.

### Energy-basis permutations

For a phased permutation in the energy basis, the sector matrices are diagonal. On a fixed finite set of input and output battery levels $`B`$, the optimal success is exactly

```math
s^*=\max_{\substack{\emptyset\ne S\subseteq B\\ S+\mathcal D\subseteq B}}
\frac{|S|}{|S+\mathcal D|},
```

with value zero when the feasible collection is empty. Here $`\mathcal D`$ is the active shift set from the [rank law](rank-law.md), and $`S+\mathcal D=\{n+d:n\in S,d\in\mathcal D\}`$. At the maximizing set one uses flat input and outgoing weights on $`S+\mathcal D`$ and $`S`$, each with amplitude $`1/\sqrt{|S+\mathcal D|}`$.

For the converse, the pointwise inequalities are $`p_n\ge\max_{d\in\mathcal D}q_{n-d}`$. Let $`S_t=\{n:q_n>t\}`$. Then $`\sum_n q_n=\int_0^\infty |S_t|\,dt`$ and $`\sum_n p_n\ge\int_0^\infty |S_t+\mathcal D|\,dt`$. Each nonempty $`S_t`$ has ratio no larger than the stated maximum, proving optimality.

For a qubit bit flip, $`\mathcal D=\{-1,+1\}`$. The allowed outgoing levels are $`1,\ldots,L-1`$. Each contiguous run of $`m`$ outgoing levels of one parity, spaced by two, expands to $`m+1`$ input levels of the other parity. The expansions of distinct runs are disjoint, so a single longest run is optimal. Its length is $`\lfloor L/2\rfloor`$, giving

```math
1-s_L^*=\frac{1}{\lfloor L/2\rfloor+1}.
```
