# The energy-sector filter

A successful run must apply the same unitary to every input. Unitarity forces the battery and every discarded system to have a common success vector, regardless of the input. Conservation then turns implementability into a family of finite matrix inequalities.

## Necessity

First take a pure initial battery $\sum_n\sqrt{p_n}|n\rangle$, choosing an arbitrary normalized vector at each occupied energy. Let $K$ be the contraction for the success outcome on the system and all remaining resource degrees of freedom. It commutes with total energy. Projecting the flag and retaining any dilation environment realizes the same contraction even when the reduced success map has multiple Kraus operators.

Because the reduced success map is proportional to a unitary channel, its Choi operator has rank one when $s>0$. Every Kraus operator of that map is a scalar multiple of $U$. Thus for all inputs $|\psi\rangle$ the successful vector factors as

```math
K\bigl(|\psi\rangle|\beta\rangle\bigr)=U|\psi\rangle|\eta\rangle,
\qquad{} \langle\eta|\eta\rangle=s .
```

Let $q_n$ be the squared norm of the component of $|\eta\rangle$ at battery energy $n$. For any total energy $T$, define diagonal matrices indexed by the system energy eigenbasis,

```math
P_T=\mathrm{diag}_i(p_{T-h_i}),\qquad{}
Q_T=\mathrm{diag}_i(q_{T-h_i}).
```

A missing charge has weight zero. Restrict the input and desired output vectors to that sector. Their Gram matrices are $P_T$ and $U^\dagger Q_T U$, respectively. Since the sector contraction cannot increase the norm of any linear combination,

```math
M_T=P_T-U^\dagger Q_T U\succeq0.
```

A mixed input battery can be purified with an untouched reference of zero Hamiltonian. The same argument includes this purification in the common successful vector, yielding the scalar condition with $p_n=\mathrm{Tr}(\Pi_n\beta)$. Thus all finite mixed batteries obey the condition. The [coherence converse](rank-law.md) also resolves the purification coordinates to keep their correlations.

For initially definite-energy independent auxiliary systems, subtract the known initial auxiliary energy when defining total resource charge. A diagonal matrix element of $M_T\succeq0$ restricts which outgoing charges can have positive probability.

```math
q_n>0\ \text{and}\ U_{ji}\ne0
\quad{}\Longrightarrow\quad{} p_{n+h_j-h_i}>0 .
```

The active shifts average to zero with weights $|U_{ji}|^2/d$. If the gate changes energy, they include both signs. Hence whenever the initial battery lies on an integer ladder $0,\ldots,L$ and all the system gaps are integers, the successful residual charges also lie on that ladder, even with this auxiliary. If the gate conserves energy, every active shift vanishes and the support implication applies directly.

The resource lower bounds and the fixed ladder frontier also allow an invariant auxiliary initially independent of both the battery and the system. Decompose its initial state into definite-energy pure states. Since the overall accepted map has Choi rank one, every term with positive success is proportional to the same target, and some term succeeds with probability at least the average. The same battery is supplied to that definite-energy experiment. A resource initially correlated with the battery belongs to the charged input resource.

## Sufficiency and finite optimization

On a prescribed finite battery spectrum with no additional energy-carrying output, take $p,q$ supported there. Suppose $p,q\ge0$, $\sum_n p_n=1$, and $M_T\succeq0$ for every $T$. Use a pure battery with amplitudes $\sqrt{p_n}$. Its sector contraction acts on the occupied input columns as

```math
K_T=Q_T^{1/2} U P_T^{+1/2},
```

where $P_T^{+1/2}$ inverts the square root on its positive diagonal entries and vanishes on the kernel. If a column of $P_T$ is zero, the Gram inequality forces the corresponding column of $Q_T^{1/2}U$ to vanish. Consequently $K_TP_T^{1/2}=Q_T^{1/2}U$, and $K_T^\dagger K_T\preceq I$ on the physical sector. Complete it to an isometry with failure component $(I-K_T^\dagger K_T)^{1/2}$. A unitary completion in the same sector with a degenerate two-state flag implements that isometry from the initial flag state. The direct sum over total energies conserves energy exactly. On success the battery is $\sum_n\sqrt{q_n}|n\rangle$ before normalization and is independent of the input.

The finite semidefinite program is therefore to maximize $\sum_nq_n$ subject to the normalization, nonnegativity, and all the inequalities above. The total trace defect is

```math
\sum_T\mathrm{Tr}(M_T)=d\left(1-\sum_nq_n\right).
```

The formula uses only finitely many sectors with nonzero profiles. For a spectrum without a common integer spacing it applies directly by listing the distinct real total energies. A coherent flag projection across energies would be an additional resource and is not used here.

## How to run the construction

1. Supply the system Hamiltonian and the target gate in its energy basis. Either choose a finite battery and optimize the profiles, or use the [explicit lattice box](rank-law.md) or [ladder construction](ladder.md).
2. Prepare the pure battery with the amplitudes determined by $p$. In each total-energy sector implement the unitary completion of $K_T$ with the flag initialized.
3. Read the degenerate flag and retain the system on success. The success probability is the mass of $q$. The accepted state equals the target applied to the input even if the input was entangled with a reference.

This is a mathematical construction by energy sectors, with preparation and physical gate synthesis separate from the battery dimension bound. With a prescribed hardware control algebra, implementing all these contractions may cost additional time or be unavailable.

[Model and results](model.md) · [Optimal rank law](rank-law.md) · [Sharp ladder](ladder.md)
