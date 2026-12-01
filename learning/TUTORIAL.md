# A heralded bit flip on a finite energy ladder

A qubit has energy zero in $`|0\rangle`$ and one in $`|1\rangle`$.
A bit flip raises the first state and lowers the second by one unit. Suppose
the device conserves total energy exactly. It needs a battery that can give
or take that unit while leaving the same residual battery state on both
alternatives. This is what lets the device flip a coherent superposition.

## One device, two accepted battery energies

Take an integer battery ladder from zero to four. Prepare the pure battery

```math
|\beta\rangle
= \frac{|0\rangle_B+|2\rangle_B+|4\rangle_B}{\sqrt{3}}.
```

At each total energy, route the listed basis components to the indicated
system and battery outputs and attach a neutral success flag. Unlisted
inputs in the table have flag “failure.” The subscript $`B`$ distinguishes
the battery from the system.

| System input | Successful battery inputs | System output | Battery outputs in the same order |
|---|---|---|---|
| $`\lvert 0\rangle`$ | $`\lvert 2\rangle_B, \lvert 4\rangle_B`$ | $`\lvert 1\rangle`$ | $`\lvert 1\rangle_B, \lvert 3\rangle_B`$ |
| $`\lvert 1\rangle`$ | $`\lvert 0\rangle_B, \lvert 2\rangle_B`$ | $`\lvert 0\rangle`$ | $`\lvert 1\rangle_B, \lvert 3\rangle_B`$ |

A row gives two energy-conserving transitions. For instance, in the first
row, system energy zero and battery energy two go to system energy one and
battery energy one. The four successful inputs are orthogonal and have
orthogonal flagged outputs. The remaining inputs can keep their energy and
be assigned to orthogonal failure outputs, so this prescription admits
an energy-preserving isometry and completion within each sector.

Write an unknown system and reference input as
$`|0\rangle|a\rangle_R+|1\rangle|b\rangle_R`$, where the reference vectors
need not be normalized or orthogonal. The accepted part is

```math
\left(|1\rangle|a\rangle_R+|0\rangle|b\rangle_R\right)
\otimes
\frac{|1\rangle_B+|3\rangle_B}{\sqrt{3}}.
```

The battery factor is independent of $`a,b`$. Its squared norm is
$`2/3`$, the success probability for every normalized system and reference
input. The conditional output on those registers is the exact bit flip.

## Why this success probability is optimal

Let $`p_n`$ be the initial battery probability at energy $`n`$ and
$`q_n`$ the unnormalized success probability at residual energy $`n`$.
The first row needs initial energy $`n+1`$ to produce $`q_n`$.
The second row needs initial energy $`n-1`$. The diagonal sector
conditions for a bit flip therefore reduce to

```math
q_n\leq \min\{p_{n-1},p_{n+1}\}.
```

Probabilities outside the ladder are zero. For $`n=1,2,3`$, these are
the adjacent-pair constraints in the chains $`0,2,4`$ and $`1,3`$.
For a chain with $`m`$ sites, the sum of adjacent minima is at most
$`(1-1/m)`$ times the total chain mass. To see this, fix a height
$`z>0`$. If $`k`$ sites have probability at least $`z`$, at most
$`k-1`$ adjacent pairs do, and $`k-1\leq(1-1/m)k`$ when
$`1\leq k\leq m`$. Integrating in $`z`$ gives the bound.
Equal weights on a full chain attain it. Placing all the probability on
the longer chain gives $`s=2/3`$ here.

On the ladder $`0,\ldots,L`$, the longest chain has
$`\lfloor L/2\rfloor+1`$ sites. The same argument gives the exact
optimum $`1-s=1/(\lfloor L/2\rfloor+1)`$.

## What changes for a gate that mixes energies

For a general gate, an input energy can contribute coherently to several
output energies in the same total-energy sector. The separate scalar
inequalities above become a positive semidefinite matrix inequality. The
[sector filter](../science/sector-filter.md) says precisely when the
successful operation is a contraction. The
[rank law](../science/rank-law.md) uses that condition to count the
number of independent rational translation directions the battery must
accommodate. The [ladder proof](../science/ladder.md) explains why the
large ladder width $`L`$ constant depends on the spectral diameter of
$`H-U^\dagger H U`$, which can require considering coherent inputs
rather than just individual energy eigenstates.

The [Watrous bridge](WATROUS_BRIDGE.md) connects these steps to channels,
dilations and entropy. The [milestone map](MILESTONES.md) leads from the
model to the proof and the [finite checks](../verification/README.md).
