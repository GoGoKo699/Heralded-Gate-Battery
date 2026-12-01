# The dimension and coherence laws

For a fixed finite-dimensional system Hamiltonian $`H`$ and a fixed unitary $`U`$, write $`H|i\rangle=h_i|i\rangle`$. The active energy shifts and their rational rank are

```math
\mathcal D=\{h_j-h_i:U_{ji}\ne0\},\qquad{}
r=\dim_{\mathbb Q}\mathrm{span}_{\mathbb Q}\mathcal D.
```

The [model](model.md) uses an energy-conserving interaction and an energy-neutral success flag. The successful operation on the system is $`sU(\cdot)U^\dagger`$ on all inputs, including a system entangled with an external reference. The battery can be consumed. With failure tolerance $`\varepsilon>0`$, optimize the battery dimension and the initial relative entropy of energy coherence separately, over arbitrary finite batteries and mixed battery states. Then, for $`r>0`$,

```math
\begin{aligned}
D_{\min}(\varepsilon)&=\Theta_{H,U}(\varepsilon^{-r}),\\
C_{\min}(\varepsilon)&=r\log_2(1/\varepsilon)+O_{H,U}(1).
\end{aligned}
```

Energy coherence is $`C(\beta,H_B)=S(\Delta_{H_B}\beta)-S(\beta)`$ in bits. The dephasing $`\Delta_{H_B}`$ removes off-diagonal blocks between distinct energies. For $`r=0`$, $`U`$ preserves every system energy eigenspace and a one-dimensional battery gives $`s=1`$. The constants in the nonzero-rank result can depend on the active matrix entries of $`U`$ and the choice of generators of its active energy shifts.

## A battery and a success operation

Choose $`r`$ rationally independent real numbers in whose basis each $`d\in\mathcal D`$ has integer coordinates $`v(d)\in\mathbb Z^r`$. This is possible by clearing the denominators of the finitely many shift coordinates in a rational basis. Each lattice point labels a distinct energy.

Take the uniform pure battery on the box $`B_\ell=\{0,\ldots,\ell-1\}^r`$. A common shift of all its levels makes the energies nonnegative. The unnormalized outgoing battery is uniform with the same squared amplitude $`1/\ell^r`$ on

```math
J_\ell=\{n\in B_\ell:n+v(d)\in B_\ell\ \text{for every }d\in\mathcal D\}.
```

For any total energy $`T`$, an outgoing system label $`j`$ retained by $`J_\ell`$ can only receive amplitude from input labels $`i`$ retained by $`B_\ell`$. Indeed, if $`U_{ji}\ne0`$, the input battery energy is $`T-h_i=(T-h_j)+(h_j-h_i)`$. Let $`P_T`$ project onto the retained input labels and $`Q_T`$ onto the retained output labels. It follows that $`U^\dagger Q_T U\preceq P_T`$. These are precisely the [sector constraints](sector-filter.md) for this choice of uniform weights, so the associated contractions give a conserving implementation.

Let $`w_a`$ be the coordinate width of $`\{0\}\cup\{v(d):d\in\mathcal D\}`$ in direction $`a`$. For $`\ell>\max_a w_a`$,

```math
s=\frac{|J_\ell|}{|B_\ell|}
  =\prod_{a=1}^r(1-w_a/\ell)
  \ge 1-\frac{\sum_a w_a}{\ell}.
```

Choosing $`\ell=O_{H,U}(\varepsilon^{-1})`$ gives the dimension upper bound with $`D_B=\ell^r`$. The state is pure and all its occupied energies are distinct, so its coherence is exactly $`r\log_2\ell`$. The construction counts energy levels and coherence. Its sector contractions are allowed controls in the model.

## What exact success forces on the charge distribution

Write $`p_n`$ for the initial probability at battery energy $`n`$ and $`q_n`$ for the unnormalized residual energy distribution in the successful branch. A fixed ancillary input energy, if present, is subtracted from the residual energy label. Outside the occupied energies the distributions vanish. The scalar sector constraints are

```math
M_T=\mathrm{diag}_i(p_{T-h_i})-
    U^\dagger\mathrm{diag}_j(q_{T-h_j})U\succeq0.
```

Since $`\sum_n p_n=1`$ and $`\sum_n q_n=s`$,

```math
\sum_T\mathrm{Tr}M_T=d_S(1-s),\qquad{} d_S=\dim\mathcal H_S.
```

Each scalar entry of $`UM_T`$ is bounded in absolute value by $`\mathrm{Tr}M_T`$. For $`U_{ji}\ne0`$ the entry $`(j,i)`$ is $`U_{ji}(p_{T-h_i}-q_{T-h_j})`$. Defining $`(\tau_d q)_n=q_{n-d}`$ gives

```math
\|p-\tau_{h_j-h_i}q\|_1\le
\frac{d_S(1-s)}{|U_{ji}|}.
```

The same $`p`$ is close to every active translate of the same $`q`$. The triangle inequality makes $`p`$ approximately invariant under every difference of two active shifts.

The rational span of these differences has dimension $`r`$. Consider the undirected graph on system energy eigenvectors that joins $`i`$ and $`j`$ when $`U_{ji}\ne0`$. Within each connected component, choose a vertex with energy $`h_0`$. The offset $`h_i-h_0`$ from this vertex is in the rational span of the active shifts by following a path. Let $`v_i`$ denote its rational coordinates, using the same basis in every component. The coordinate vector of an active shift is then $`v_j-v_i`$. Since $`|U_{ji}|^2`$ is doubly stochastic, the positive weights $`|U_{ji}|^2/d_S`$ over the active entries give those coordinate vectors weighted mean zero. Their real affine span therefore contains zero, and the real span of their differences equals their real linear span. Both are spans of rational vectors, whose matrix ranks over $`\mathbb R`$ and $`\mathbb Q`$ agree.

Fix $`r`$ rationally independent differences $`g_1,\ldots,g_r`$. There is a constant $`K=K_{H,U}`$ with $`\|p-\tau_{g_a}p\|_1\le K\varepsilon`$ for each $`a`$ whenever $`1-s\le\varepsilon`$. Telescoping, every translate $`t=\sum_a m_a g_a`$, $`0\le m_a<\ell`$, then satisfies $`\|p-\tau_t p\|_1\le Kr(\ell-1)\varepsilon`$. Here and below sums over energy labels range over the finite supports that occur in the expression.

Let $`S`$ be the support of $`p`$ and choose $`\ell=\lfloor c/\varepsilon\rfloor`$ for a sufficiently small fixed $`c>0`$. Each translated distribution puts mass at least $`1/2`$ on $`S`$. For any fixed $`n\in S`$, the labels $`n-t`$ are distinct, so $`\sum_t p_{n-t}\le1`$. Summing over $`S`$ yields $`|S|\ge\ell^r/2`$. The dimension of the input battery is at least $`|S|`$, even when uncharged ancillas or a fixed ancillary charge enlarge the output Hilbert space. For $`s=1`$, the argument works with arbitrarily large $`\ell`$ and rules out a finite battery when $`r>0`$.

## Mixed batteries and coherence

The scalar bound captures the support size. Coherence also depends on how much information about energy is already held by a purifying register. The following version of the sector argument retains that information.

Purify the initial battery by a register $`R`$ with zero Hamiltonian and let the physical interaction act trivially on $`R`$. Write the initial vector as $`\sum_n|\beta_n\rangle`$, with $`|\beta_n\rangle`$ in the battery energy sector $`n`$ tensored with $`R`$. Fixed pure ancillary preparations can be included in these vectors. For $`s>0`$, exactness gives a rank-one Choi matrix for $`sU(\cdot)U^\dagger`$. The joint success contraction therefore maps the input $`|\psi\rangle|\beta\rangle`$ to $`U|\psi\rangle|\gamma\rangle`$ for a single unnormalized residual vector $`|\gamma\rangle`$. Decompose it by residual energy into $`|\gamma_n\rangle`$, keeping $`R`$ among the residual registers.

Use the conjugate Hilbert space $`\bar R`$ to form the linear maps

```math
B_n|\bar v\rangle=(I\otimes\langle v|)|\beta_n\rangle,\qquad{}
G_n|\bar v\rangle=(I\otimes\langle v|)|\gamma_n\rangle.
```

Put $`P_n=B_n^\dagger B_n`$ and $`Q_n=G_n^\dagger G_n`$. These positive operators are the complex conjugates of the corresponding unnormalized reduced states on $`R`$, with total traces $`1`$ and $`s`$. The contraction acts independently of $`R`$, so one can take the partial inner product against any $`v`$ before applying it. Collecting the resulting identities for all system inputs and all $`v`$ in sector $`T`$ gives the Gram inequality on $`\mathcal H_S\otimes\bar R`$

```math
\mathcal M_T=
\bigoplus_i P_{T-h_i}
-(U^\dagger\otimes I)\left(\bigoplus_j Q_{T-h_j}\right)(U\otimes I)
\succeq0.
```

More explicitly, if $`\mathcal B_T`$ and $`\mathcal G_T`$ are the block-diagonal maps with blocks $`B_{T-h_i}`$ and $`G_{T-h_j}`$, respectively, then the sector contraction $`W_T`$ satisfies $`W_T\mathcal B_T=\mathcal G_T(U\otimes I)`$. Taking the squared norms of these linear maps gives the inequality. Taking traces on $`\bar R`$ gives the scalar condition used above.

The $`(j,i)`$ block of $`(U\otimes I)\mathcal M_T`$ is $`U_{ji}(P_{T-h_i}-Q_{T-h_j})`$. Its trace norm is bounded by that of the whole matrix, $`\mathrm{Tr}\mathcal M_T`$. Consequently, with the notation $`\|P-\tau_d Q\|_{1,\mathrm{cq}}=\sum_n\|P_n-Q_{n-d}\|_1`$,

```math
\|P-\tau_{h_j-h_i} Q\|_{1,\mathrm{cq}}
\le\frac{d_S(1-s)}{|U_{ji}|}.
```

Let $`\rho_{X\bar R}=\sum_n|n\rangle\langle n|\otimes P_n`$ be the joint state of the classical energy label and the conjugate reference. The previous translation argument now gives

```math
\|\rho_{X\bar R}-\tau_{g_a}\rho_{X\bar R}\|_1\le K\varepsilon.
```

Purity inside each projected sector gives $`S(\Delta_{H_B}\beta)=H(X\bar R)`$, and purification gives $`S(\beta)=H(\bar R)`$. Thus $`C(\beta,H_B)=H(X|\bar R)`$.

## A logarithmic entropy bound from translation invariance

Starting at $`X_0=X`$, add independent uniformly random binary digits $`b_{j,a}`$ at each step $`0\le j\lt J`$.

```math
X_{j+1}=X_j+2^j\sum_{a=1}^r b_{j,a}g_a.
```

Let $`B_j`$ denote all $`r`$ digits at scale $`j`$. Earlier averaging commutes with translations and preserves the trace-norm translation bounds. The joint state on $`B_j X_{j+1}\bar R`$ is within trace distance $`\delta_j\le Kr\varepsilon 2^j/2`$ of the product of uniform $`B_j`$ with the unshifted state on $`X_j\bar R`$. This follows by averaging the trace-norm bounds for each digit value. Energy labels can be embedded into the union of the two finite label sets for this comparison.

Conditioned on $`B_j`$, the charge shifts just relabel the state. The conditional entropy increase is therefore

```math
H(X_{j+1}|\bar R)-H(X_j|\bar R)
=I(B_j:X_{j+1}|\bar R).
```

[Winter's conditional-entropy continuity bound](https://arxiv.org/abs/1507.07775) applies to the digit register, whose dimension is $`2^r`$. In the product state the conditional digit entropy is $`r`$. The increase is at most $`2r\delta_j+(1+\delta_j)h_2(\delta_j/(1+\delta_j))`$, where $`h_2`$ is binary entropy. Choose $`J=\lfloor\log_2(c/\varepsilon)\rfloor`$ with $`c`$ small enough. By $`\delta_j=O_{H,U}(2^{j-J})`$ and $`h_2(x)=O(x\log(1/x))`$ for small $`x`$, the sum of these entropy bounds over $`0\le j\lt J`$ is bounded independently of $`\varepsilon`$.

After the $`J`$ steps, the distribution is the uniform average of $`N=2^{rJ}`$ distinct translates. Each final block at label $`n`$ is a sum of $`N`$ distinct positive blocks $`P_{n-t}`$ divided by $`N`$, so it is bounded above by $`\rho_{\bar R}/N`$. Consequently

```math
\rho_{X_J\bar R}\preceq I_{X_J}\otimes\rho_{\bar R}/N,
\qquad{} H(X_J|\bar R)\ge\log_2 N.
```

The entropy inequality follows by operator monotonicity of the logarithm, with restriction to the support of $`\rho_{\bar R}`$ and a limit for zero eigenvalues. Subtracting the bounded entropy increase yields $`H(X|\bar R)\ge r\log_2(1/\varepsilon)-O_{H,U}(1)`$ for the original mixed battery.

The [integer ladder analysis](ladder.md) resolves the leading failure coefficient when the full allowed spectrum is fixed to consecutive integer levels.
