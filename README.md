# PC-656: Failure of Universal Convergence and Interface Breaking for Mixed-Boundary Three-State Potts Antiferromagnet Exhaustions

Complete resolution (disproof by explicit counterexample to both universal assertions) of **PC-656** ([OpenRSI Physics Commons](https://openrsi.foundation/openrsi-physics/#commons/p/PC-000656), Feldheim–Spinka `arXiv:1511.07877v3`, p. 6 / AIM Problem 976).

## Main Result and Scope

Fix any sufficiently large dimension $d$ and any sufficiently large **finite** inverse temperature $\beta$ for which $t = e^{-\beta}$ is transcendental (such $\beta$ are dense in every tail $(\beta_0, ∞)$, with only a countable algebraic set excluded). Within the exact class of admissible exhaustions $\Lambda_n \subset \mathbb{Z}^d$ specified by `PC-656` (finite, connected, with connected complement $\mathbb{Z}^d \setminus \Lambda_n$, containing $[-n, n]^d$, with neighboring exterior vertices strictly even on $\Pi = \{x_1 \ge 0\}$ and pinned to color $0$, and strictly odd off $\Pi$ and pinned to color $1$):

1. **Non-convergence counterexample:** There exists an admissible exhaustion $\Lambda_n$ whose finite-volume Gibbs laws fail to converge locally along the full sequence.
2. **Translation-invariant limit counterexample:** Separately, there exists an admissible exhaustion $\Lambda_n$ whose finite-volume Gibbs laws converge on every finite set to an infinite-volume Gibbs state that is **invariant under every parity-preserving translation** (including those with nonzero first coordinate, failing to break translational symmetry across the seam).

**Explicit scope note:** Because transcendental $t = e^{-\beta}$ occur in every interval $(0, \epsilon)$, no dimension and temperature thresholds can make either universal assertion true over the posted class of admissible exhaustions. This disproof makes no claim about the behavior of a restricted sequence of regular rectangular boxes or whether other special exhaustions produce nonperiodic Dobrushin interface states.

## Proof Architecture (`PROOF.md`)

1. **Admissible cap spanning lemma** ([proof of the split transfer](PROOF.md#transfer-through-a-split)). For $d\ge4$, the construction routes a rectangular section to separated sites while preserving the boundary parity and connected complement. For a split or turn with $N$ input sites the proof classifies the leading Fourier terms, eliminates the straight part by two triangular factorizations and writes the turning block as a positive-definite Gram matrix. The exact determinant order at $t=1$ is $8N3^{N-1}$. Each transfer is therefore invertible at every transcendental $t$. Single stops and paired continuations span all local weights invariant under the simultaneous swap $1\leftrightarrow2$.
2. **Finite Slab Seam Comparison & Half-Space Decorrelation (`PROOF.md` §4, `PC0656.lean`):** Attaching admissible shafts without enclosing exterior sites, combining one-site transfer inversion and pin contrast, and averaging $\log Z$ derivatives over disjoint cap modifications shows that universal convergence over all admissible exhaustions would force asymptotic factorization for fixed invariant observables deep in the half-space limit.
3. **Peled–Spinka Bulk Estimates, Reflection Contradiction & Periodic Limit (`PROOF.md` §§5–6):** Using the high-dimensional ordered-phase interface summability estimates of Peled–Spinka (`arXiv:2010.03177v3`, §§3, 5, 10), two deep windows share the same sublattice pattern with high probability; reflection forces a disagreement of $1/2$ contradicting the $25\epsilon$ upper bound. Passing from mixtures of slab laws to individual admissible domains yields the convergent exhaustion with a fully parity-translation-invariant Gibbs limit.

## Verification Artifacts

| File | Role |
|---|---|
| `PROOF.md` | Complete self-contained mathematical proof |
| `PC0656.lean` | Lean 4.35.0 / Mathlib formalization of 8 supporting theorems covering the three-color transfer and its inverse, conditional replacement, equivariance, pin ordering, and contrast identities; compiles with `-DwarningAsError=true` and only standard axioms (`propext`, `Classical.choice`, `Quot.sound`) |
| `verify_pc0656.py` | Standard-library checks of 1,000 exact replacements, all six color relabelings, pin means, singular controls, tensor widths 1–4, planar ranks (9, 3, 1), exact determinant orders at widths 1–3 for both offsets, and 90 padded geometries |
| `check_lean.sh` | Lean 4.35.0 verification entrypoint |
| `outputs/verification_log.txt` | Exact Python output, including the determinant orders and leading determinants |
| `outputs/verification_output.txt` | Combined Lean axiom reports and Python output |
| `trace/session_trace.jsonl` | Redacted 485-event sanitized chronological UTC session trajectory |
| `AI_TRAJECTORY.md` | Overview of the AI-assisted derivation and independent verification workflow |
| `SHA256SUMS.txt` | Cryptographic checksums of all package files |

> **Formalization scope note:** Although `PC-656` carries `has_checker: true` in the index, `PC0656.lean` formalizes eight core local algebraic, transfer-inverse, and pin-contrast lemmas rather than a `Challenge.lean`/`Solution.lean` comparator against the full infinite-volume Potts Gibbs theorem. The complete all-width determinant, 4D+ lattice admissibility, slab-averaging, and probabilistic proofs reside in `PROOF.md`.

### Exact determinant checks

Width $N$ counts input sites. Each row below is tested at both parity offsets. The verifier uses $0\le x\le b$ on the input, so its offset corresponds to $\delta=\mathrm{offset}+b\bmod 2$ after the translation $y=x-b$ in the proof. The planar matrices retain the original elbow convention of summing shared odd fringe spins and pinning the other missing neighbors. The four-dimensional matrices sum **all** odd fringe spins touching the interior of the cut, including those with just one solid neighbor.

| $N$ | Matrix | Four-dimensional input side lengths | Order at $t=1$ |
|---:|---:|---|---:|
| 1 | $3\times3$ | $(1,1,1)$ | 8 |
| 2 | $9\times9$ | $(2,1,1)$ split and $(1,2,1)$ turn | 48 |
| 3 | $27\times27$ | $(3,1,1)$ split and $(1,3,1)$ turn | 216 |

The verifier multiplies each edge weight by $1+9z$ and contracts the resulting factors exactly through degree $4N$ at $t=1/(1+9z)$. It averages the hidden spins, divides out row and column units and subtracts the color-zero slice in each coordinate from the other two slices. These operations preserve determinant order. Half the observed order of each transformed diagonal entry supplies trial row and column powers. The code checks every lower coefficient of every entry, then uses fraction-free integer elimination to certify that the remaining constant matrix has nonzero determinant. Only then does it compare the measured order with the formula.

The log also reports $\det L$ in the proof's Fourier convention. For $m=3^N$ and measured order $k$, the determinant of the remaining constant matrix equals $m^m(-3)^k\det L$. Indeed the character matrix times its adjoint is $mI$, the variable in the proof is $u=-3z/(1+6z)$, and all other normalization factors have constant term one.

## Offline Reproduction

```sh
sh check_lean.sh
python3 -I -B verify_pc0656.py > outputs/verification_log.txt
shasum -a 256 -c SHA256SUMS.txt
```

## License

Code is released under Apache-2.0 (`LICENSE`); mathematical text and data are made available under CC BY 4.0.
