# The qubit X gate with one heralded battery

Let the qubit have energies 0 and 1, and let its battery have exactly $`L`$ consecutive levels $`0,\ldots,L-1`$ with the same energy spacing. The supplied battery may be mixed and is independent of the qubit and its reference. One conserving instrument with a two-state energy-degenerate flag must have success map $`\Phi_s=(1-f)\mathcal X`$, where $`\mathcal X(\rho)=X\rho X`$. Write $`\delta_L(f)=\min\tfrac12\|\Phi_s+\Phi_f-\mathcal X\|_\diamond`$. The same finite ladder is the energy reservoir at input and output. Battery preparation and sector controls are unrestricted. In the ladder results elsewhere in this repository, ladder width is the number of energy gaps, so the width here is $`L-1`$.

The minimum feasible failure is $`1/\lceil L/2\rceil`$. At fixed $`c=Lf>2`$, the sharp leading error is

```math
\lim_{L\to\infty} L\delta_L(c/L)=\frac{c-\sqrt{c^2-4}}{2}.
```

This coefficient is parity independent. At exactly $`f=2/L`$, the error is $`3/(2L)`$ for every $`L\ge2`$. The right limit of the fixed-$`c>2`$ coefficient is 1, and the odd-ladder optimum at its *minimum* feasible failure has coefficient 2. The critical window in Section 4 resolves these limits.

## 1. Exact reduction and a physical instrument

Use $`p_j`$ for initial battery probabilities, and $`q_j`$ for the unnormalized battery energy probabilities on success. Outside $`0,\ldots,L-1`$ all probabilities vanish. The sector constraints (1) are

```math
\sum_j p_j=1,\quad \sum_j q_j=1-f,\quad
0\le q_j\le\min(p_{j-1},p_{j+1}),\qquad p_j\ge0.
```

In particular $`q_0=q_{L-1}=0`$. For any such profile put $`B=p_0+p_{L-1}`$ and

```math
C=\sum_{j=0}^{L-1}\sqrt{(p_{j-1}-q_j)(p_{j+1}-q_j)}.
```

Then the sharp optimization (2) is

```math
\delta_L(f)=\min_{(1)}\left[\frac f2+\frac B4-\frac C2\right].
```

**Converse.** Purify a mixed battery with an untouched register. Exact success has Choi rank one whenever $`f<1`$, so the full success vector factors as $`X|\psi\rangle\otimes|\eta\rangle`$ with the same $`\eta`$ for every input. The success weight $`q_j`$ at output battery energy $`j`$ must fit in both incoming routes, with populations $`p_{j-1}`$ and $`p_{j+1}`$. For the failure branch let $`F_0(j),F_1(j)`$ be the correct-flip amplitudes at energy $`j`$ on the two basis inputs, including all discarded degrees of freedom. Their squared norms are at most $`p_{j+1}-q_j`$ and $`p_{j-1}-q_j`$. The missing boundary flip weights are $`p_0`$ and $`p_{L-1}`$. On a normalized Bell input the failure contribution to fidelity against the pure target is $`\frac14\sum_j\|F_0(j)+F_1(j)\|^2\le(2f-B+2C)/4`$. The success contributes $`1-f`$, and the projection onto the target Bell state gives (2) as a lower bound. The same proof applies at $`f=1`$ with $`\eta=0`$.

**Attainment.** The objective in (2) is convex in $`p,q`$ by concavity of the geometric mean. It is reflection-invariant, so an optimizer can be chosen with both arrays symmetric under $`j\mapsto L-1-j`$. Prepare the single battery in

```math
\beta=|b_{\mathrm{even}}\rangle\langle b_{\mathrm{even}}|
     +|b_{\mathrm{odd}}\rangle\langle b_{\mathrm{odd}}|,
\qquad |b_\pi\rangle=\sum_{j\equiv\pi\bmod 2}\sqrt{p_j}|j\rangle.
```

For each interior total energy the sector has two columns. For either input column with battery level $`k`$, send it to its flipped qubit and shifted battery level $`j=k\pm1`$, with flag amplitudes $`\sqrt{q_j/p_k}`$ for success and $`\sqrt{1-q_j/p_k}`$ for failure. Assign any complementary amplitudes to an unoccupied column consistent with (1). The two columns in a sector have distinct flipped targets. At the two singleton sectors leave the input in place and flag failure. This defines an isometry on the initial flag subspace and extends to a unitary separately in every total-energy sector. It uses only the battery and the two-state flag.

The two flip routes from each occupied input parity produce the same successful battery vector. Wrong boundary outputs retain input parity, whereas correct flips reverse it. The mixture of the two input parities removes wrong-to-correct cross terms after tracing the battery. For $`L\ge2`$ the two wrong boundary outputs also have distinct battery energies. The channel obtained by composing the unconditional map with the ideal $`X`$ is Pauli with probabilities

```math
P_X=P_Y=B/4,\qquad P_Z=(f-B/2-C)/2,\qquad P_I=1-P_X-P_Y-P_Z.
```

The Bell test distinguishes its Pauli errors, and the triangle inequality for the channel difference gives the matching half-diamond upper bound $`1-P_I`$. At $`L=1`$ the flip is forbidden, giving $`f=\delta=1`$. Thinning $`q`$ while holding $`p`$ fixed cannot increase the objective, since the squared difference of two residual square roots increases with $`q_j`$. Thus (2) also gives the optimum for a failure budget of at most $`f`$.

## 2. Finite frontier and optimal profiles

Each input parity forms a path of probabilities $`p_i`$ at every other battery level. A path edge joins two possible inputs for one success output $`q_i`$ at their midpoint. Put $`D=4\delta`$. A path contributes squared differences $`(\sqrt{p_i-q_i}-\sqrt{p_{i+1}-q_i})^2`$ for its interior edges. Its endpoint coefficients are 2 when the endpoint is a physical battery boundary and 1 otherwise. For odd $`L`$, the long path has $`n=(L+1)/2`$ sites and two coefficients 2. The short path has $`n=(L-1)/2`$ sites and two coefficients 1.

Use two normalized profiles on an $`n`$-site path with endpoint coefficient $`b`$.

- $`U_{n,b}`$ is uniform with $`p_i=q_i=1/n`$ at all sites and interior edges respectively. Its coordinates are $`f=1/n`$, $`D=2b/n`$.
- $`P_{n,b}(t)`$ has $`p=(a,d,\ldots,d,a)`$, where $`a=(2+(n-2)t^2)^{-1}`$ and $`d=t^2a`$. Set $`q=d`$ on each edge between two central sites and zero on both outside edges. Its coordinates are $`f=1-(n-3)d`$, $`D=2ba+2(\sqrt d-\sqrt a)^2`$.

The table gives the entire lower frontier in increasing $`f`$. An arrow between distinct profiles is the straight line between the given points. It is attained by mixing the normalized profiles on the two disjoint parities, using the one instrument in Section 1. An interval in $`t`$ means that the given single-parity profile traces the curve. At the last point reduce $`q`$ on equal-population edges to reach any larger $`f`$ at the same error. Define $`t_7=(1+\sqrt{17})/2`$, $`\varphi=(1+\sqrt5)/2`$, and $`s`$ as the unique positive root of $`s^3+s^2-2s-4=0`$.

| Levels | Optimal profiles in increasing failure | Frontier points $`(f,\delta)`$ in the same order |
|---|---|---|
| 5 | $`U_{3,2}\to U_{2,1}`$, then constant | $`(1/3,1/3)`$, $`(1/2,1/4)`$ |
| 7 | $`U_{4,2}\to U_{3,1}\to P_{4,2}(t_7)`$, then $`P_{4,2}(t)`$ for $`t:t_7\downarrow1+\sqrt2`$, then constant | $`(1/4,1/4)`$, $`(1/3,1/6)`$, $`(0.566124,0.146744)`$, $`(0.573223,0.146447)`$ |
| 9 | $`U_{5,2}\to U_{4,1}\to P_{5,2}(3)`$, then $`P_{5,2}(t)`$ for $`t:3\downarrow s+1`$, then $`P_{5,2}(s+1)\to P_{4,1}(s)`$, then $`P_{4,1}(t)`$ for $`t:s\downarrow\varphi`$, then constant | $`(1/5,1/5)`$, $`(1/4,1/8)`$, $`(11/29,3/29)`$, $`(0.390779,0.102372)`$, $`(0.633256,0.095560)`$, $`(0.638197,0.095492)`$ |

The deterministic floor for any $`L`$ is $`\delta_L(1)=\sin^2(\pi/(L+1))`$. At $`q=0`$ each path minimizes a tridiagonal quadratic form in the amplitudes $`\sqrt{p_i}`$. A coefficient 1 gives a zero ghost amplitude one step beyond the endpoint. A coefficient 2 gives the negative of the adjacent amplitude at the ghost site and puts the sine node half a step beyond the endpoint. In either parity, the distance between the two nodes is $`(L+1)/2`$, giving lowest eigenvalue $`2-2\cos(2\pi/(L+1))`$ for $`D`$. For even $`L`$, reflect and mix the two symmetric copies of the minimizing profile to attain the bound.

## 3. Certificate for the finite frontier

Use a support slope $`\lambda\ge0`$ for $`D+\lambda f`$. Put $`R\ge1`$ with $`R+R^{-1}-2=\lambda`$. On an edge $`(x,y,q)`$, the inequality $`2\sqrt{(x-q)(y-q)}\le t(x-q)+t^{-1}(y-q)`$ gives the lower bound

```math
(\sqrt{x-q}-\sqrt{y-q})^2-\lambda q
\ \ge\ (1-t)x+(1-t^{-1})y\qquad (t\ge R\text{ or }0\lt t\le R^{-1}).
```

On a rising edge with $`q=0`$, choose $`t=\sqrt{y/x}\ge R`$, attaining equality. Reverse coefficients on a falling edge. On a flat edge with $`q=x=y`$, any two coefficients summing to $`-\lambda`$ and each in $`[1-R,1-R^{-1}]`$ give equality and a valid bound by convexly combining $`t=R`$ and $`t=R^{-1}`$. If every site's total coefficient, including its endpoint penalty, is $`\mu`$, the normalized path has sharp support $`\lambda+\mu`$. Non-normalized paths contribute proportionally to their mass. The smaller of the two normalized sharp supports is therefore the full sharp support.

For a uniform path, $`\mu=[2b-(n-1)\lambda]/n`$. The coefficient on the left site of edge $`i=1,\ldots,n-1`$ is $`i\mu+(i-1)\lambda-b`$, with right coefficient $`-\lambda`$ minus that value. This fits the allowed interval exactly when $`R^2-(n-2)(b-1)R-(n-1)\ge0`$. For a profile $`P_{n,b}(t)`$, set $`\mu=1+b-t`$ and choose $`t`$ by the balance equation (3)

```math
(n-2)\mu=2(1-t^{-1})-(n-3)\lambda .
```

This balances the endpoint and central coefficients. The certificate ranges for the paths used here are as follows. At each boundary both adjacent certificates are valid.

| Path $`(n,b)`$ | Uniform range | One rising edge per side $`P_{n,b}`$ | Other range |
|---|---|---|---|
| $`(2,1)`$ | all $`R`$ | | |
| $`(3,1)`$ | $`R\ge\sqrt2`$ | $`1\le R\le\sqrt2,\ t=\sqrt2`$ | |
| $`(3,2)`$ | $`R\ge2`$ | $`1\le R\le2,\ t=2`$ | |
| $`(4,1)`$ | $`R\ge\sqrt3`$ | $`1\le R\le\sqrt3,\ t^2-(1+\lambda/2)t-1=0`$ | |
| $`(4,2)`$ | $`R\ge3`$ | $`1\le R\le3,\ t^2-(2+\lambda/2)t-1=0`$ | |
| $`(5,2)`$ | $`R\ge4`$ | $`\sqrt5-1\le R\le4,\ 3t^2-(7+2\lambda)t-2=0`$ | $`1\le R\le\sqrt5-1`$: $`q=0`$, deterministic sine profile |

For $`n=3`$ there is no central edge. For $`n=4`$ the central edge coefficients are $`-\lambda/2`$, and for $`n=5`$ the coefficients on the two edges at the center site equal $`\mu/2`$. For $`n=5,b=2`$ the bounds $`t\ge R`$ and $`\mu/2\in[1-R,1-1/R]`$ are equivalent within the indicated range to the cutoffs $`R\le4`$ and $`R\ge\sqrt5-1`$, respectively. In the deterministic sine profile for this path, $`p_i\propto \sin^2((i-1/2)\pi/5)`$, $`i=1,\ldots,5`$. The two rising amplitude ratios are $`\varphi^2`$ and $`\sqrt5-1`$, so its edge certificates are valid in the remaining range.

For $`L=5`$ the two optimal supports cross at $`\lambda=2`$. For $`L=7`$ they cross at $`\lambda=(3\sqrt{17}-11)/4`$ and 4. For $`L=9`$ the crossings are $`\lambda=2(s-s^{-1}-1)`$, $`2/3`$, and 6. These follow by equating the relevant values of $`\lambda+\mu`$. To check there are no extra crossings, each smooth support's derivative is its profile's $`f`$. For $`L=7`$, the long-minus-short difference decreases while the short path has $`f=1`$, increases while the short path is uniform and the long path is $`P_{4,2}`$, and decreases once both are uniform. For $`L=9`$, the difference first increases while the long path is the deterministic sine, then decreases while both are $`P`$ profiles, increases while the short path is uniform and the long path is $`P_{5,2}`$, and decreases once both are uniform. The signs at the internal cutoffs follow from the displayed crossings and those strict slope orders. At $`\lambda=0`$ the two supports coincide with the deterministic floor. Two optimizers at a crossing remain optimal along their entire mixture segment because the supporting objective is linear in disjoint parity masses. This certifies each point and curve of the table.

## 4. Fixed scaled failure and the parity window

Include two edges from the ends of each parity path to ghost probabilities zero, with $`q=0`$ on those edges. For an edge with probabilities $`x,y`$ set $`a=(x+y)/2-q`$ and $`d=|x-y|/2`$. Now $`\sum a=f`$, $`C=\sum\sqrt{a^2-d^2}`$, and $`\sum d\ge H_0+H_1`$, the sum of the two path maxima. With $`M=\lceil L/2\rceil`$, normalization implies $`H_0+H_1\ge 1/M`$. Cauchy–Schwarz applied to the square roots of $`a-d`$ and $`a+d`$ gives the overlap bound (4)

```math
C\le\sqrt{f^2-(H_0+H_1)^2}\le\sqrt{f^2-M^{-2}} .
```

Thus $`f\ge1/M`$, with equality attained on a uniform path of length $`M`$. At fixed $`c>2`$, (4) yields the stated leading lower bound. For a matching upper bound use a longest path with a flat plateau of height $`H`$ and two geometric tapers of $`w=\lfloor\sqrt M\rfloor`$ sites. Choose a fixed ratio $`r>1`$ between neighboring taper probabilities and normalize. The endpoint weight is $`e=Hr^{-w}`$ and $`H\sim2/L`$. On the physical path edges use $`a=k d`$, where $`k=(f-e)/(H-e)\to c/2`$. Choose $`r`$ close enough to 1 that $`(r+1)/(r-1)>k`$ for large $`L`$. On equal-height edges this means $`q=x=y`$, and on taper edges the ratio bound ensures $`k d\le(x+y)/2`$, hence $`q\ge0`$. Because $`k\ge1`$ it also ensures $`q\le\min(x,y)`$. The ghost edges supply total residual mass $`e`$. The exact overlap is $`\sqrt{(f-e)^2-(H-e)^2}`$, and $`B=o(L^{-1})`$. For even $`L`$ reflect and mix across the two parities, preserving the objective. This yields the matching coefficient.

As $`Lf\to2`$ along feasible sequences, the overlap in (4) is $`o(L^{-1})`$. In this regime the endpoint mass is decisive. For $`L\ge 2`$, the least possible $`B`$ at any feasible $`f`$ is the endpoint bound (5)

```math
B_{\min}(f)=\begin{cases}
2[1-(M-1)f]_+, & L=2M-1,\\
[1-(M-1)f]_+, & L=2M.
\end{cases}
```

For odd $`L`$, only the long chain has physical endpoints. Normalization gives $`H_{\rm long}\ge1-(M-1)f`$ and $`1\le (M-2)H_{\rm long}+(M-1)H_{\rm short}+B`$, implying the first bound. For even $`L`$, each chain has one physical endpoint, so $`1\le(M-1)(H_0+H_1)+B`$. To attain the odd formula up to $`f=1/(M-1)`$, use uniform heights $`1-(M-1)f`$ and $`Mf-1`$ on long and short chains. For the even formula, use one chain with $`M-1`$ sites at height $`f`$ and the physical endpoint at $`1-(M-1)f`$, then reflect and mix. Use the minimum of the two adjacent probabilities for every interior edge's $`q`$. For higher $`f`$, a uniform path avoiding physical boundaries followed by thinning its $`q`$ gives $`B=0`$. Equations (2), (4), and (5) imply

```math
\frac f2+\frac{B_{\min}(f)}4-\frac12\sqrt{f^2-M^{-2}}
\ \le\delta_L(f)\le\ \frac f2+\frac{B_{\min}(f)}4 .
```

In particular, with $`\tau=L^2(f-2/L)`$ tending to a finite value along a feasible sequence,

| Number of levels | $`\lim L\delta_L(f)`$ in the critical window |
|---|---|
| Odd | $`1+[2-\tau]_+/4`$, feasible limiting $`\tau\ge-2`$ |
| Even | $`1+[2-\tau/2]_+/4`$, feasible limiting $`\tau\ge0`$ |

At fixed $`c<2`$ no instrument exists for all sufficiently large $`L`$. At minimum feasible failure, $`\delta_{2M-1}(1/M)=1/M`$ and $`\delta_{2M}(1/M)=3/(4M)`$ exactly. For odd $`L\ge3`$ the entire interval $`1/M\le f\le1/(M-1)`$ has $`\delta_L(f)=\bigl[1-(M-2)f\bigr]/2`$. The uniform paths share the supporting slope $`\lambda=2(M-2)`$ for $`D+\lambda f`$. The uniform certificate from Section 3 applies to both paths at that slope, and the disjoint-parity interpolation attains it. This gives the exact value $`\delta_L(2/L)=3/(2L)`$ for both parities.

Equation (4) also gives $`f\,\delta_L(f)\ge 1/(4M^2)`$. Consequently an instrument with flag-discarded error $`O(L^{-2})`$ must have failure bounded away from zero. This separates the two accuracy scales even along sequences with growing $`Lf`$.

## Reproduce the checks

From the repository root, run the finite primal and dual checks and the
independent conserving-unitary check.

```bash
python3 verification/verify_finite_frontier.py
python3 verification/verify_instrument.py --trials 30
```

The finite verifier checks 201 parameter values on every frontier segment and
1,001 support slopes per ladder length. The independent NumPy check constructs
256 conserving instruments, including the exact success and Pauli error
checks on a Bell input. It also compares the finite optima with the explicit
dilations at 219 failure values. [Verification guide](../verification/README.md)

## Inherited results and the shared conclusion

Heralded Gate Battery supplies the reference-safe exact-success sector constraint and the optimal failure threshold. Quantum Control Coherence supplies the conserving-shift overlap mechanism for an unconditional channel and the deterministic $`L^{-2}`$ error scale. The shared result constrains both quantities for the *same* instrument, through the overlap left after subtracting the common success vector in each energy sector. This yields a joint bound for exact heralding and unconditional error. [Heralded sector filter](sector-filter.md) · [Deterministic battery construction](https://github.com/GoGoKo699/Quantum-Control-Coherence/blob/dd835fe5f78c65f0607318957cd3983c35d1d079/science/battery_construction.md) · [Deterministic-error consequence](https://github.com/GoGoKo699/Quantum-Control-Coherence/blob/main/science/flagged-x-error.md)

Prior energy-preserving filters optimize state-transition fidelity and success, while smooth coherent batteries and two-step overlaps provide the deterministic precedent. The finite joint half-diamond frontier, the mixed-battery two-state realization, and the fixed-$`Lf`$ coefficient and parity window are the consequences derived here. The common learning source is John Watrous, *The Theory of Quantum Information* (Cambridge University Press, 2018), §§2.2–2.3 on channels, dilations and instruments, and §§3.1 and 3.3 on distinguishability. [Chiribella and Yang](https://arxiv.org/abs/1502.00259) · [Chiribella, Yang and Renner](https://doi.org/10.1103/PhysRevX.11.021014) · [Castellano et al.](https://arxiv.org/abs/2506.11855) · [Watrous bridge](../learning/WATROUS_BRIDGE.md#compare-accepted-and-flag-discarded-channels)
